"""python horror/test_post_episode.py - a failed platform is retried, a posted one never repeats."""
import json
import tempfile
from pathlib import Path

from post_episode import EPISODES, ROOT, next_episode, post

calls = []
def upload(**k): calls.append("youtube"); assert k["privacy_status"] == "unlisted" and k["video_path"].exists(); return "yt1"
def broken(*a, **k): calls.append("ig-fail"); return {"instagram": "failed: token expired"}
def works(*a, **k): calls.append("ig-ok"); return {"instagram": "posted", "instagram_id": "ig1"}

with tempfile.TemporaryDirectory() as t:
    s = Path(t) / "state.json"
    r = post("room_9", "unlisted", ["instagram"], upload, broken, s)
    assert r == {"posted": {"youtube": "yt1"}, "errors": {"instagram": "failed: token expired"}}, r
    r = post("room_9", "unlisted", ["instagram"], upload, works, s)
    assert r == {"posted": {"youtube": "yt1", "instagram": "ig1"}, "errors": {}}, r
    post("room_9", "unlisted", ["instagram"], upload, works, s)
assert calls == ["youtube", "ig-fail", "ig-ok"], calls
queue = json.loads((ROOT / "horror" / "queue.json").read_text())
assert next_episode(["a", "b"], {}) == "a" and next_episode(["a", "b"], {"a": {"youtube": "1"}}) == "b"
assert next_episode(["a", "b"], {"a": {"instagram": "1"}}) == "a" and next_episode(["a"], {"a": {"youtube": "1"}}) is None
for e in queue:  # everything queued can really be posted
    assert (EPISODES / e / "final.mp4").stat().st_size > 1_000_000 and json.loads((EPISODES / e / "meta.json").read_text())["title"], e
print("ok")
