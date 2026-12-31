"""python horror/test_post_episode.py - a failed platform is retried, a posted one never repeats."""
import json
import tempfile
from pathlib import Path

from post_episode import EPISODES, ROOT, next_episode, post, set_covers, too_soon

calls = []
def upload(**k): calls.append("youtube"); assert k["privacy_status"] == "unlisted" and k["video_path"].exists(); return "yt1"
def broken(*a, **k): calls.append("ig-fail"); return {"instagram": "failed: token expired"}
def works(*a, **k): calls.append("ig-ok"); assert k["cover_path"].exists(); return {"instagram": "posted", "instagram_id": "ig1"}

with tempfile.TemporaryDirectory() as t:
    s = Path(t) / "state.json"
    r = post("room_9", "unlisted", ["instagram"], upload, broken, s)
    assert r["posted"].pop("at") > 1.7e9
    assert r == {"posted": {"youtube": "yt1"}, "errors": {"instagram": "failed: token expired"}}, r
    r = post("room_9", "unlisted", ["instagram"], upload, works, s)
    assert r["posted"].pop("at") > 1.7e9
    assert r == {"posted": {"youtube": "yt1", "instagram": "ig1"}, "errors": {}}, r
    post("room_9", "unlisted", ["instagram"], upload, works, s)
    waits, sent = [], []
    assert set_covers(["room_9", "two_guards"], lambda v, c: False, s, waits.append) == ["room_9"]  # refused: tried again next time
    assert set_covers(["room_9", "two_guards"], lambda v, c: sent.append((v, c.exists())) or True, s, waits.append) == []
    assert set_covers(["room_9", "two_guards"], lambda v, c: 1 / 0, s, waits.append) == []  # done: nothing sent, no waiting
    assert sent == [("yt1", True)] and waits == [300, 300], (sent, waits)
    r = post("room_9", "unlisted", ["instagram", "tiktok"], upload, works, s, lambda *a: 1 / 0)
    assert "tiktok" in r["errors"] and "tiktok" not in r["posted"], r
    for _ in range(2):  # the second run must not post again
        r = post("room_9", "unlisted", ["tiktok"], upload, works, s, lambda *a: calls.append("tt") or "tt1")
    assert r["posted"]["tiktok"] == "tt1" and not r["errors"], r
assert calls == ["youtube", "ig-fail", "ig-ok", "tt"], calls
queue = json.loads((ROOT / "horror" / "queue.json").read_text())
assert next_episode(["a", "b"], {}) == "a" and next_episode(["a", "b"], {"a": {"youtube": "1"}}) == "b"
assert next_episode(["a", "b"], {"a": {"instagram": "1"}}) == "a" and next_episode(["a"], {"a": {"youtube": "1"}}) is None
assert too_soon({"a": {"at": 1000}, "b": {}}, 8, 1000 + 7 * 3600) and not too_soon({"a": {"at": 1000}}, 8, 1000 + 9 * 3600) and not too_soon({}, 8, 1e9) and not too_soon({"a": {"at": 1000}}, 0, 1001)
for e in queue:  # everything queued can really be posted
    assert (EPISODES / e / "final.mp4").stat().st_size > 1_000_000 and json.loads((EPISODES / e / "meta.json").read_text())["title"], e
    assert 10_000 < (EPISODES / e / "cover.jpg").stat().st_size < 2_000_000, e
print("ok")
