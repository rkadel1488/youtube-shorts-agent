"""Post a finished horror episode to YouTube, and optionally Instagram / Facebook.

    python horror/post_episode.py room_9 --dry-run
    python horror/post_episode.py room_9 --privacy public --instagram --facebook
    python horror/post_episode.py next ...      # the first episode in queue.json that YouTube has not had

An episode is a folder in horror/episodes/ with final.mp4 and meta.json.
state/horror_posted.json remembers each platform, so a re-run only does what is missing.
"""
import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
EPISODES = ROOT / "horror" / "episodes"
STATE = ROOT / "state" / "horror_posted.json"


def post(episode: str, privacy: str, platforms: list[str], upload, crosspost, state_path: Path = STATE) -> dict:
    meta = json.loads((EPISODES / episode / "meta.json").read_text(encoding="utf-8"))
    video = EPISODES / episode / "final.mp4"
    state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {}
    done = state.setdefault(episode, {})

    def save():  # after every platform, so a later failure can't cause a double post
        state_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")

    errors = {}
    if "youtube" not in done:
        try:
            done["youtube"] = upload(video_path=video, category_id="1", privacy_status=privacy, **meta)
            save()
        except Exception as exc:
            errors["youtube"] = str(exc)
    caption = f"{meta['title']}\n\n{' '.join(meta['hashtags'])}"
    for name in platforms:
        if name in done:
            continue
        try:
            r = crosspost(video, caption, access_token=os.getenv("IG_ACCESS_TOKEN", ""),
                          post_to_instagram=name == "instagram", post_to_facebook=name == "facebook")
            if r.get(name) != "posted":
                raise RuntimeError(r.get(name, "nothing was posted"))
            done[name] = r[f"{name}_id"]
            save()
        except Exception as exc:
            errors[name] = str(exc)
    return {"posted": done, "errors": errors}


def next_episode(queue: list[str], state: dict) -> str | None:
    """Only YouTube decides, so a broken Instagram login can't block the queue."""
    return next((e for e in queue if "youtube" not in state.get(e, {})), None)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("episode", choices=["next", *sorted(d.parent.name for d in EPISODES.glob("*/meta.json"))])
    p.add_argument("--privacy", choices=["unlisted", "private", "public"], default="unlisted")
    p.add_argument("--instagram", action="store_true")
    p.add_argument("--facebook", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args()
    if a.episode == "next":
        a.episode = next_episode(json.loads((ROOT / "horror" / "queue.json").read_text(encoding="utf-8")),
                                 json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {})
        if a.episode is None:
            print("::warning::The horror queue is empty: nothing was posted today. Add an episode to horror/queue.json.")
            sys.exit(0)
    platforms = [n for n in ("instagram", "facebook") if getattr(a, n)]
    if a.dry_run:
        def fake_upload(**k): print("YouTube:", k); return "dry-run"
        def fake_cross(video, caption, **k): print("Meta:", caption); return {n: "posted" for n in platforms} | {f"{n}_id": "dry-run" for n in platforms}
        import tempfile
        with tempfile.TemporaryDirectory() as t:
            result = post(a.episode, a.privacy, platforms, fake_upload, fake_cross, Path(t) / "s.json")
    else:
        from agents.instagram_agent import crosspost
        from agents.upload_agent import upload_video
        result = post(a.episode, a.privacy, platforms, upload_video, crosspost)
    print(json.dumps(result, indent=2))
    sys.exit(1 if result["errors"] else 0)
