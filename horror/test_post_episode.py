"""python horror/test_post_episode.py - a failed platform is retried, a posted one never repeats."""
import tempfile
from pathlib import Path

from post_episode import post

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
print("ok")
