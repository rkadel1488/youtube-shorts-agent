"""
Posts a video publicly to TikTok through Buffer (https://developers.buffer.com).

TikTok's own API keeps posts private until an app passes an audit, and tools that
post to your own account are not accepted. Buffer's app is already approved.

BUFFER_API_KEY needs the assets:write scope, chosen when the key is created.
"""
import base64
import subprocess
import tempfile
import time
from pathlib import Path

import imageio_ffmpeg
import requests

from utils.logger import get_logger

log = get_logger(__name__)

API = "https://api.buffer.com"
UPLOADS = "https://uploads.buffer.com/uploads"

CREATE_POST = """mutation($input: CreatePostInput!) { createPost(input: $input) {
  ... on PostActionSuccess { post { id } }
  ... on MutationError { message }
} }"""


def _query(api_key: str, query: str, **variables) -> dict:
    r = requests.post(API, headers={"Authorization": f"Bearer {api_key}"},
                      json={"query": query, "variables": variables}, timeout=60)
    try:
        body = r.json()
    except ValueError:
        body = {}
    if not r.ok or body.get("errors") or not body.get("data"):
        raise RuntimeError(f"Buffer refused the request ({r.status_code}): {body.get('errors') or r.text[:300]}")
    return body["data"]


def _find_channel(api_key: str) -> tuple[str, str]:
    """Return (organization id, channel id) of the one connected TikTok account."""
    found = []
    for org in _query(api_key, "{ account { organizations { id } } }")["account"]["organizations"]:
        channels = _query(api_key, "query($org: OrganizationId!) { channels(input: {organizationId: $org}) "
                                   "{ id name service isDisconnected } }", org=org["id"])["channels"]
        found += [(org["id"], c) for c in channels if c["service"] == "tiktok"]
    if len(found) != 1:
        raise RuntimeError(f"Expected 1 TikTok account in Buffer, found {len(found)}: {[c['name'] for _, c in found]}")
    org_id, channel = found[0]
    if channel["isDisconnected"]:
        raise RuntimeError(f"Buffer lost its connection to TikTok account {channel['name']}: reconnect it in Buffer")
    return org_id, channel["id"]


def _upload(api_key: str, org_id: str, video_path: Path) -> str:
    # shortcut: one request carries at most 100 MB, switch to a tus client for bigger videos
    data = video_path.read_bytes()
    encode = lambda s: base64.b64encode(s.encode()).decode()
    r = requests.post(UPLOADS, data=data, timeout=300, headers={
        "Authorization": f"Bearer {api_key}",
        "Tus-Resumable": "1.0.0",
        "Content-Type": "application/offset+octet-stream",
        "Upload-Length": str(len(data)),
        "Upload-Metadata": f"filename {encode(video_path.name)},organizationId {encode(org_id)}",
    })
    if r.status_code in (401, 403):
        raise RuntimeError(f"Buffer refused the upload ({r.status_code}). Does BUFFER_API_KEY have the assets:write scope? {r.text[:300]}")
    if r.status_code != 201:
        raise RuntimeError(f"Buffer upload failed ({r.status_code}): {r.text[:300]}")
    return r.json()["id"]


def _with_cover(video_path: Path, cover_path: Path, out: Path) -> int:
    """TikTok takes no cover picture, only a frame of the video: show the cover in the black half second
    that ends every episode. Returns the time of that frame in milliseconds."""
    limited = "scale=out_range=tv,format=yuv420p"  # episodes come in both colour ranges, mixing them washes the cover out
    _, seconds = imageio_ffmpeg.count_frames_and_secs(str(video_path))
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-y", "-i", str(video_path), "-i", str(cover_path), "-filter_complex",
                    f"[0:v]{limited}[v];[1:v]{limited}[c];[v][c]overlay=enable='gte(t,{seconds - .45:.3f})'", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
                    "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", str(out)], check=True, timeout=600)
    return int(seconds * 1000) - 200


def post_tiktok(video_path: Path, caption: str, api_key: str, cover_path: Path, wait=time.sleep) -> str:
    """Publish now, labelled as AI-generated. Returns the Buffer post id."""
    if not api_key:
        raise RuntimeError("BUFFER_API_KEY is not set")
    org_id, channel_id = _find_channel(api_key)
    with tempfile.TemporaryDirectory() as tmp:
        covered = Path(tmp) / video_path.name
        offset = _with_cover(video_path, cover_path, covered)
        asset_id = _upload(api_key, org_id, covered)
    result = _query(api_key, CREATE_POST, input={
        "channelId": channel_id, "text": caption[:2200], "assets": [{"video": {"id": asset_id, "metadata": {"thumbnailOffset": offset}}}],
        "schedulingType": "automatic", "mode": "shareNow", "needsApproval": False,
        "metadata": {"tiktok": {"isAiGenerated": True}},
    })["createPost"]
    if "post" not in result:
        raise RuntimeError(f"Buffer did not accept the post: {result.get('message', result)}")
    post_id = result["post"]["id"]

    for _ in range(30):
        wait(10)
        try:
            post = _query(api_key, "query($id: PostId!) { post(input: {id: $id}) "
                                   "{ status externalLink error { message } } }", id=post_id)["post"]
        except (RuntimeError, requests.RequestException) as exc:
            log.warning("Could not check the TikTok post, trying again: %s", exc)
            continue
        if post["status"] == "sent":
            log.info("TikTok video published: %s", post["externalLink"])
            return post_id
        if post["status"] == "error":
            raise RuntimeError(f"TikTok refused the video: {(post['error'] or {}).get('message')}")
    # Buffer has the post, so count it as done: a retry could publish it twice
    log.warning("TikTok post %s was still not confirmed after 5 minutes: check it in Buffer", post_id)
    return post_id
