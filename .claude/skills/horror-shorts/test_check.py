"""python3 test_check.py"""
from pathlib import Path

from check import cues, outliers, retention, story, title

r = story((Path(__file__).parent / "example_story.txt").read_text())
assert 52 <= r["seconds"] <= 59 and r["notes"] == [] and r["speakers"] == ["BIKASH", "THAPA"] and len(r["places"]) == 2, r
r = story("INT. A - NIGHT\n" + "He waits.\n" * 3 + "BOB: " + "word " * 15 + "\nBob wakes up. It was a dream.")
assert len(r["notes"]) == 4, r  # short, late first words, long line, resolved ending
assert story("")["notes"]

assert title("The Voice in Room 9", "WHO IS INSIDE?")["notes"] == []
assert len(title("The SCARIEST Horror CARTOON EVER for kids", "scariest cartoon")["notes"]) == 5

v = [{"channel": "big", "title": str(i), "views": n} for i, n in enumerate((900, 1000, 1100, 1000))]
v += [{"channel": "small", "title": str(i), "views": n} for i, n in enumerate((10, 10, 10, 50, None))]
r = outliers(v + [{"channel": "thin", "title": "x", "views": 9}])
assert [(o["channel"], o["times_median"]) for o in r["outliers"]] == [("small", 5.0)] and r["skipped_under_4_videos"] == ["thin"], r

ass = "Dialogue: 0,0:00:25.15,0:00:28.26,S,Bikash, you walked in.\n"
srt = "1\n00:00:25,150 --> 00:00:28,260\nBikash, you walked in.\n\n2\n00:00:30,000 --> 00:00:31,000\nNo.\n"
assert cues(ass) == [(25.15, 28.26, "Bikash, you walked in.")] and cues(srt)[0] == cues(ass)[0], (cues(ass), cues(srt))
shares = [(i / 50, 100 - i * .2 - (20 if i >= 25 else 0)) for i in range(51)]
for rows in (shares, [(x * 100, y) for x, y in shares], [(x * 56, y) for x, y in shares]):
    d = retention(rows, 56, cues(ass))["biggest_drops"][0]
    assert d == {"lost": 20.2, "at_s": 26.9, "line": "Bikash, you walked in."}, d
print("ok")
