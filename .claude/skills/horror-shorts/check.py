#!/usr/bin/env python3
"""Checks for a horror Short. Plain Python 3, no installs.

    check.py story story.txt
    check.py title "The Voice in Room 9" --cover "WHO IS INSIDE?"
    check.py outliers videos.json --min 2
    check.py retention retention.csv --length 56 --subs subs.ass

Rules of thumb, not a prediction of views.
"""
import argparse
import csv
import json
import re
import statistics
from pathlib import Path

LINE = re.compile(r"^([A-Z][A-Z .']*?)\s*(?:\(([^)]*)\))?\s*:\s*(.+)$")
WORD = re.compile(r"[\w']+")
# shortcut: timing fitted by hand to the fast cut of episodes 2 to 4, refit when the pace changes
WORDS_PER_S, GAP_S, ACTION_S = 3.3, 0.35, 1.4


def story(text):
    places, cast, t, first, notes, last = [], set(), 0.0, None, [], None
    for raw in filter(None, map(str.strip, text.splitlines())):
        if re.match(r"^(INT|EXT)\b", raw):
            place = re.sub(r"\s+-\s+\w+$", "", raw)
            if place not in places:
                places.append(place)
            continue
        m = LINE.match(raw)
        last = raw
        if not m:
            t += ACTION_S
            continue
        cast.add(m[1])
        n = len(WORD.findall(m[3]))
        first = t if first is None else first
        if n > 9:
            notes.append(f"{n} words in one line, keep it under 10 at this pace: {m[3]}")
        t += n / WORDS_PER_S + GAP_S
    if last is None:
        return {"seconds": 0, "notes": ["the story is empty"]}
    if t > 30:
        notes.append(f"about {t:.0f} s long, the owner wants it fast: cut {t - 25:.0f} s")
    elif t < 10:
        notes.append(f"about {t:.0f} s long, too short for a turn and an ending")
    if first is None:
        notes.append("nobody speaks: fine if the pictures carry it, but the first sound must be wrong")
    elif first > 2:
        notes.append(f"first words at about {first:.0f} s, something must already be wrong before that")
    if len(cast) > 3:
        notes.append(f"{len(cast)} speakers, viewers hold two or three")
    if len(places) > 2:
        notes.append(f"{len(places)} places, each one costs build time and a cut")
    if re.search(r"\b(the end|a dream|wakes? up|it turns out|because)\b", last, re.I):
        notes.append(f"the last moment explains or resolves: {last}")
    return {"seconds": round(t), "speakers": sorted(cast), "places": places, "notes": notes}


def title(text, cover=""):
    notes, low = [], set(WORD.findall(text.lower()))
    small = set("a an and are for i in is it my of on or s that the this to who with you your".split())
    if len(text) > 60:
        notes.append(f"{len(text)} characters, long titles are cut near 60")
    if len(text) > 40:
        notes.append(f"a phone may only show: {text[:40].rsplit(' ', 1)[0]}...")
    if empty := low & set("scary scariest creepy terrifying horrifying insane crazy shocking unbelievable".split()):
        notes.append(f"{', '.join(sorted(empty))}: name the wrong thing instead of the feeling")
    if kids := low & set("kids children toddler baby nursery family".split()):
        notes.append(f"{', '.join(sorted(kids))}: reads as made for children, do not use on horror")
    if sum(w.isupper() and len(w) > 2 for w in text.split()) > 2:
        notes.append("more than two words in capitals reads as spam")
    if cover:
        words = WORD.findall(cover.lower())
        if same := (low & set(words)) - small:
            notes.append(f"the cover repeats the title: {', '.join(sorted(same))}")
        if len(words) > 4:
            notes.append(f"{len(words)} words on the cover, use four or fewer")
    return {"characters": len(text), "notes": notes}


def outliers(videos, least=2.0):
    by = {}
    for v in videos:
        if v.get("views"):  # listings leave views empty for some videos
            by.setdefault(v["channel"], []).append(v)
    found, skipped = [], sorted({v["channel"] for v in videos} - {c for c, vs in by.items() if len(vs) >= 4})
    for channel, vs in by.items():
        if channel in skipped:
            continue
        mid = statistics.median(v["views"] for v in vs)
        found += [{**v, "times_median": round(v["views"] / mid, 1)} for v in vs if v["views"] >= least * mid]
    return {"outliers": sorted(found, key=lambda v: -v["times_median"]), "skipped_under_4_videos": skipped}


def seconds(stamp):
    h, m, s = stamp.replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def cues(text):
    """Subtitle cues from .ass or .srt as (start, end, words)."""
    ass = re.findall(r"^Dialogue:[^,]*,([\d:.]+),([\d:.]+),(?:[^,\n]*,){1,6}?([^,\n].*)$", text, re.M)
    srt = re.findall(r"([\d:]+,\d+) --> ([\d:]+,\d+)[^\n]*\n(.+?)(?:\n\s*\n|\Z)", text, re.S)
    return [(seconds(a), seconds(b), " ".join(c.split())) for a, b, c in ass or srt]


def retention(rows, length, subs=()):
    """rows: (position, percent watching). Positions up to 1 or 100 are shares of the length."""
    top = max(x for x, _ in rows)
    scale = length if top <= 1 else length / 100 if 99 <= top <= 100 and length < 95 else 1
    pts = sorted((x * scale, y) for x, y in rows)
    lost = lambda a, b: round(a[1] - b[1], 1)
    early = [p for p in pts if p[0] <= 3] or pts[:1]
    drops = sorted(((lost(a, b), a[0], b[0]) for a, b in zip(pts, pts[1:]) if a[0] >= 3 and a[1] > b[1]), reverse=True)[:3]
    said = lambda a, b: " / ".join(w for s, e, w in subs if s <= b and e >= a)
    return {"lost_in_first_3s": lost(pts[0], early[-1]), "still_watching_at_end": pts[-1][1],
            "biggest_drops": [{"lost": d, "at_s": round(a, 1), "line": said(a, b)} for d, a, b in drops]}


def read_csv(path):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        for r in csv.reader(f):
            try:
                rows.append((float(r[0].strip(" %")), float(r[1].strip(" %"))))
            except (ValueError, IndexError):
                continue  # header or blank row
    if len(rows) < 5:
        raise SystemExit("Fewer than 5 rows of numbers: is this the audience-retention export?")
    return rows


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="job", required=True)
    s.add_parser("story").add_argument("file")
    q = s.add_parser("title"); q.add_argument("text"); q.add_argument("--cover", default="")
    q = s.add_parser("outliers"); q.add_argument("file"); q.add_argument("--min", type=float, default=2.0)
    q = s.add_parser("retention"); q.add_argument("file"); q.add_argument("--length", type=float, required=True); q.add_argument("--subs")
    a = p.parse_args()
    read = lambda f: Path(f).read_text(encoding="utf-8")
    out = (story(read(a.file)) if a.job == "story" else title(a.text, a.cover) if a.job == "title"
           else outliers(json.loads(read(a.file)), a.min) if a.job == "outliers"
           else retention(read_csv(a.file), a.length, cues(read(a.subs)) if a.subs else ()))
    print(json.dumps(out, indent=2, ensure_ascii=False))
