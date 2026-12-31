"""python horror/test_tiktok_agent.py - post_tiktok against a fake Buffer, nothing is sent."""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageChops, ImageStat

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from agents import tiktok_agent as t

TIKTOK = {"id": "c1", "name": "me", "service": "tiktok", "isDisconnected": False}


class Reply:
    def __init__(self, status, body): self.status_code, self.ok, self.body, self.text = status, status < 400, body, str(body)
    def json(self): return self.body


def run(channels=(TIKTOK,), upload=201, created=None, statuses=("sending", "sent")):
    sent, left = [], list(statuses)
    def fake(url, headers, timeout, json=None, data=None):
        assert headers["Authorization"] == "Bearer key"
        if url == t.UPLOADS:
            assert headers["Upload-Length"] == "5" and data == b"video"
            return Reply(upload, {"id": "a1"})
        q = json["query"]
        if "organizations" in q: d = {"account": {"organizations": [{"id": "o1"}]}}
        elif "channels(" in q: d = {"channels": [{"service": "youtube"}, *channels]}
        elif "createPost(" in q:
            sent.append(json["variables"]["input"])
            d = {"createPost": created or {"post": {"id": "p1"}}}
        else:
            s = left.pop(0) if len(left) > 1 else left[0]
            if s == "down": return Reply(502, {})
            d = {"post": {"status": s, "externalLink": "x", "error": {"message": "too long"} if s == "error" else None}}
        return Reply(200, {"data": d})
    t.requests.post = fake
    with tempfile.TemporaryDirectory() as d:
        video = Path(d) / "final.mp4"
        video.write_bytes(b"video")
        try:
            return t.post_tiktok(video, "x" * 3000, "key", Path("cover.jpg"), wait=lambda s: None), sent
        except RuntimeError as exc:
            return str(exc), sent


# the real cover step: the frame TikTok is told to use must be the cover picture, and the clip keeps its length
episode = Path(__file__).resolve().parent / "episodes" / "my_badge"  # full colour range, the harder kind
with tempfile.TemporaryDirectory() as d:
    out, frame = Path(d) / "out.mp4", Path(d) / "frame.png"
    ms = t._with_cover(episode / "final.mp4", episode / "cover.jpg", out)
    seconds = [t.imageio_ffmpeg.count_frames_and_secs(str(f))[1] for f in (episode / "final.mp4", out)]
    subprocess.run([t.imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-ss", str(ms / 1000), "-i", str(out), "-frames:v", "1", str(frame)], check=True)
    small = [Image.open(f).convert("L").resize((54, 96)) for f in (frame, episode / "cover.jpg")]
    assert ImageStat.Stat(ImageChops.difference(*small)).mean[0] < 6 and abs(seconds[0] - seconds[1]) < .1, (ms, seconds)

t._with_cover = lambda video, cover, out: out.write_bytes(video.read_bytes()) and 1234
result, sent = run()
assert result == "p1" and len(sent) == 1, result
assert sent[0]["assets"] == [{"video": {"id": "a1", "metadata": {"thumbnailOffset": 1234}}}] and sent[0]["channelId"] == "c1" and len(sent[0]["text"]) == 2200
assert sent[0]["metadata"] == {"tiktok": {"isAiGenerated": True}}
assert run(statuses=["down", "sent"])[0] == "p1"      # a failed check is not a failed post
assert run(statuses=["sending"])[0] == "p1"           # slow, but Buffer has it: no second post
assert "too long" in run(statuses=["error"])[0]
assert "bad" in run(created={"message": "bad"})[0]
for kw, words in [({"channels": ()}, "found 0"), ({"channels": (TIKTOK, TIKTOK)}, "found 2"),
                  ({"channels": ({**TIKTOK, "isDisconnected": True},)}, "reconnect"), ({"upload": 403}, "assets:write")]:
    result, sent = run(**kw)
    assert words in result and not sent, result
print("ok")
