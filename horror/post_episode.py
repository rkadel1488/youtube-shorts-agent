"""Post a finished horror episode to YouTube, and optionally Instagram / Facebook / TikTok.

    python horror/post_episode.py room_9 --dry-run
    python horror/post_episode.py room_9 --privacy public --instagram --facebook --tiktok
    python horror/post_episode.py next ...      # the first episode in queue.json that YouTube has not had
    python horror/post_episode.py due           # due=true when this half of the day still needs its post
    python horror/post_episode.py wait          # the same, but waits first when the next slot is less than 5.5 hours away

An episode is a folder in horror/episodes/ with final.mp4, cover.jpg and meta.json.
state/horror_posted.json remembers each platform, so a re-run only does what is missing.
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
EPISODES = ROOT / "horror" / "episodes"
STATE = ROOT / "state" / "horror_posted.json"


def post(episode: str, privacy: str, platforms: list[str], upload, crosspost, state_path: Path = STATE,
         tiktok=None) -> dict:
    meta = json.loads((EPISODES / episode / "meta.json").read_text(encoding="utf-8"))
    video, cover = EPISODES / episode / "final.mp4", EPISODES / episode / "cover.jpg"
    # Instagram fetches the cover from an address: this repo is public, so its own copy will do
    where = os.getenv("GITHUB_REPOSITORY"), os.getenv("GITHUB_SHA")
    cover_url = f"https://raw.githubusercontent.com/{where[0]}/{where[1]}/horror/episodes/{episode}/cover.jpg" if all(where) else None
    state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {}
    done = state.setdefault(episode, {})

    def save():  # after every platform, so a later failure can't cause a double post
        state_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")

    errors = {}
    if "youtube" not in done:
        try:
            done["youtube"] = upload(video_path=video, category_id="1", privacy_status=privacy, **meta)
            done["at"] = int(time.time())
            save()
        except Exception as exc:
            errors["youtube"] = str(exc)
    caption = f"{meta['title']}\n\n{meta['description']}\n\n{' '.join(meta['hashtags'])}"
    for name in platforms:
        if name in done:
            continue
        try:
            if name == "tiktok":
                done[name] = tiktok(video, caption, os.getenv("BUFFER_API_KEY", ""), cover)
                save()
                continue
            r = crosspost(video, caption, access_token=os.getenv("IG_ACCESS_TOKEN", ""),
                          post_to_instagram=name == "instagram", post_to_facebook=name == "facebook",
                          cover_path=cover, cover_url=cover_url)
            if r.get(name) != "posted":
                raise RuntimeError(r.get(name, "nothing was posted"))
            done[name] = r[f"{name}_id"]
            save()
        except Exception as exc:
            errors[name] = str(exc)
    return {"posted": done, "errors": errors}


def set_covers(queue: list[str], set_cover, state_path: Path = STATE, wait=time.sleep) -> list[str]:
    """Give every posted Short its cover, older ones too. Returns the episodes YouTube refused.

    YouTube keeps a Short's cover only once it has processed the video, and our login may only
    upload, not ask how far that is.
    shortcut: a fixed 5 minutes, enough for a Short; ask processingDetails if the login ever gets a read scope
    """
    state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {}
    todo = [e for e in queue if "youtube" in state.get(e, {}) and "cover" not in state[e]]
    if todo:
        wait(300)
    refused = []
    for e in todo:
        if set_cover(state[e]["youtube"], EPISODES / e / "cover.jpg"):
            state[e]["cover"] = True
            state_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
        else:
            refused.append(e)
    return refused


def next_episode(queue: list[str], state: dict) -> str | None:
    """Only YouTube decides, so a broken Instagram login can't block the queue."""
    return next((e for e in queue if "youtube" not in state.get(e, {})), None)


def is_due(state: dict, now: float) -> bool:
    """GitHub starts scheduled runs hours late, so it asks all day long: is there a slot that has no post yet?
    Slots open at 07:32 and 19:02 in Nepal (UTC+5:45) and close at 19:02 and midnight."""
    clock = (now + 5.75 * 3600) % 86400
    opened = next((s for s in ((19 * 60 + 2) * 60, (7 * 60 + 32) * 60) if clock >= s), None)
    return opened is not None and max((s.get("at", 0) for s in state.values()), default=0) < now - (clock - opened)


def until_slot(now: float) -> float:
    """A run that GitHub starts early waits for the slot: the seconds to the next one, 0 if that is over 5.5 hours away (a job may run 6)."""
    clock = (now + 5.75 * 3600) % 86400
    wait = min((s - clock) % 86400 for s in ((7 * 60 + 32) * 60, (19 * 60 + 2) * 60))
    return wait + 5 if wait <= 5.5 * 3600 else 0  # 5 s more, so the clock is surely past the slot


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("episode", choices=["wait", "due", "next", *sorted(d.parent.name for d in EPISODES.glob("*/meta.json"))])
    p.add_argument("--privacy", choices=["unlisted", "private", "public"], default="unlisted")
    p.add_argument("--instagram", action="store_true")
    p.add_argument("--facebook", action="store_true")
    p.add_argument("--tiktok", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args()
    queue = json.loads((ROOT / "horror" / "queue.json").read_text(encoding="utf-8"))
    state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}
    if a.episode == "wait" and not is_due(state, time.time()):
        time.sleep(until_slot(time.time()))
    if a.episode in ("wait", "due"):
        print(f"due={str(is_due(state, time.time())).lower()}")
        sys.exit(0)
    if a.episode == "next":
        a.episode = next_episode(queue, state)
        if a.episode is None:
            print("::warning::The horror queue is empty: nothing was posted today. Add an episode to horror/queue.json.")
            sys.exit(0)
    platforms = [n for n in ("instagram", "facebook", "tiktok") if getattr(a, n)]
    if a.dry_run:
        def fake_upload(**k): print("YouTube:", k); return "dry-run"
        def fake_cross(video, caption, **k): print("Meta:", caption); return {n: "posted" for n in platforms} | {f"{n}_id": "dry-run" for n in platforms}
        def fake_tiktok(video, caption, key, cover): print("TikTok:", caption); return "dry-run"
        import tempfile
        with tempfile.TemporaryDirectory() as t:
            result = post(a.episode, a.privacy, platforms, fake_upload, fake_cross, Path(t) / "s.json", fake_tiktok)
    else:
        from agents.instagram_agent import crosspost
        from agents.tiktok_agent import post_tiktok
        from agents.upload_agent import upload_thumbnail, upload_video
        result = post(a.episode, a.privacy, platforms, upload_video, crosspost, tiktok=post_tiktok)
        for e in set_covers(queue, upload_thumbnail):
            print(f"::warning::YouTube did not take the cover of {e}. Custom covers need a phone-verified channel: youtube.com/verify")
    print(json.dumps(result, indent=2))
    sys.exit(1 if result["errors"] else 0)
