"""Sound, subtitles and the final file for the daily episodes. Every sound is synthesised here."""
import subprocess

import numpy as np
import soundfile as sf
from scipy.signal import butter, fftconvolve, resample_poly, sosfilt

from voices import LINES

SR = 48000
PHONE, ECHO = {"e2c", "e2d", "e4d"}, {"e3c", "e3d", "e4b", "e4f", "e4g", "e4e"}
TAIL = .5
rng = np.random.default_rng(5)
u_ = lambda s: np.arange(int(s * SR)) / SR
bp = lambda x, lo, hi: sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), x)
lp = lambda x, f: sosfilt(butter(2, f, fs=SR, output="sos"), x)


def verb(x, sec, wet):
    ir = lp(rng.standard_normal(int(sec * SR)) * np.exp(-u_(sec) * 6.9 / sec), 3500); ir /= np.sqrt((ir ** 2).sum())
    return np.concatenate([x, np.zeros(len(ir) - 1)]) + wet * fftconvolve(x, ir)


def hit():
    u = u_(1.8); return np.sin(2 * np.pi * (40 * u + 9 * (1 - np.exp(-u * 9)))) * np.exp(-u * 2.6) + lp(rng.standard_normal(len(u)), 900) * np.exp(-u * 14) * .5
def sting(sec=1.3):
    u = u_(sec); return sum(np.sin(2 * np.pi * f * h * u * (1 + .001 * np.sin(33 * u))) / h for f in (311, 330, 466, 494) for h in range(1, 6)) * np.exp(-u * 2.2) * np.minimum(1, u * 90) * .12
def rise(sec):
    u = u_(sec); e = (u / sec) ** 2 * np.minimum(1, (sec - u) * 40); return lp(sum(np.sin(2 * np.pi * f * h * u) / h for f in (233, 247, 262) for h in range(1, 6)), 2600) * e * .10
def slam():
    u = u_(1.0); return verb(np.sin(2 * np.pi * 62 * u) * np.exp(-u * 16) + bp(rng.standard_normal(len(u)), 200, 2500) * np.exp(-u * 45), 1.6, .35)
def rattle():
    x = np.zeros(int(1.5 * SR))
    for t in np.cumsum(rng.uniform(.05, .11, 16)):
        i = int(t * SR); n = min(2400, len(x) - i)
        if n > 0: x[i:i + n] += bp(rng.standard_normal(2400), 900, 4500)[:n] * np.exp(-u_(.05)[:n] * 90)
    return x
def step():
    u = u_(.16); return verb(np.sin(2 * np.pi * 85 * u) * np.exp(-u * 45) + bp(rng.standard_normal(len(u)), 700, 3500) * np.exp(-u * 75) * .5, 1.1, .2)


def effects(ep, at, end):
    """(sound, second, loudness); at = start second of each shot"""
    if ep == "two_guards":
        return [(hit(), 0, .35), (rise(at["g5"] - at["g3"]), at["g3"], 1), (hit(), at["g3"], .30), (step(), at["g5"] + .2, .2), (step(), at["g5"] + .5, .2), (rise(at["g7"] - at["g6"]), at["g6"], 1), (hit(), at["g7"], .7), (sting(2), at["g7"], .8)]
    if ep == "do_not_close_it":
        return [(hit(), 0, .35), (slam(), at["d3"] + .6, .9), (rise(at["d6"] - at["d5"]), at["d5"], 1.1), (hit(), at["d6"] + .1, .7), (sting(1.6), at["d6"] + .1, .7), (hit(), end - .15, .6)]
    return [(hit(), at["h2"], .45), (rise(at["h5"] - at["h4"]), at["h4"], 1), (hit(), at["h5"], .6), (rattle(), at["h5"] + .1, .35), *[(step(), at["h6"] + .1 + .38 * i, .24) for i in range(5)], (rattle(), at["h7"] + 1.0, .3), (sting(1.8), at["h7"], .5), (hit(), end - .15, .6)]


def stamp(x): return f"0:{int(x // 60):02d}:{x % 60:05.2f}"


def finish(ep, shots, end, fps):
    n = int((end + TAIL) * SR); t = np.arange(n) / SR; bed, voice = np.zeros(n), np.zeros(n)
    def add(track, x, at, g):
        i = int(at * SR); x = x[:max(0, n - i)]; track[i:i + len(x)] += x * g
    bed += sum(np.sin(2 * np.pi * f * t + p + 1.5 * np.sin(.44 * t + p)) for f, p in ((41.2, 0), (43.6, 1), (61.7, 2), (82.4, 3))) * .035 + bp(rng.standard_normal(n), 180, 700) * .025
    b = 0  # heartbeat, quicker towards the end
    while b < end:
        for o, a in ((0, 1), (.18, .7)): add(bed, np.sin(2 * np.pi * 54 * u_(.22)) * np.exp(-u_(.22) * 18), b + o, .24 * a)
        b += .85 - .35 * b / end
    for x, at, g in effects(ep, {f.__name__: s / fps for f, s, *_ in shots}, end): add(bed, x, at, g)
    subs = []
    for i, (_, first, frames, cue, at) in enumerate(shots):
        if not cue: continue
        a, sr = sf.read(f"aud/{cue}.wav"); a = resample_poly(a, 2, 1)
        a = verb(np.tanh(bp(a, 350, 3200) * 2.2) * .8, .4, .05) if cue in PHONE else verb(a, 1.6, .25) if cue in ECHO else verb(a, .6, .07)
        add(voice, a / np.abs(a).max(), at, .7 if cue in PHONE else .85)
        subs.append(f"Dialogue: 0,{stamp(at)},{stamp((first + frames) / fps)},S,,0,0,0,,{LINES[cue][1].replace('Nine', '9')}")
    bed *= 1 - .45 * np.clip(np.convolve(np.abs(voice), np.ones(4800) / 4800, "same") / .06, 0, 1)
    fade = np.clip((end + TAIL - t) / .3, 0, 1); out = np.tanh((bed + voice) * 1.15) * fade; out *= .89 / np.abs(out).max()
    sf.write(f"{ep}.wav", np.stack([out, out], 1), SR)
    with open(f"{ep}.ass", "w", encoding="utf-8") as f:
        f.write("[Script Info]\nPlayResX: 1080\nPlayResY: 1920\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\n"
                "Style: S,DejaVu Sans,68,&H00FFFFFF,&H00000000,&H80000000,-1,1,6,2,2,80,80,330\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n" + "\n".join(subs) + "\n")
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-framerate", str(fps), "-i", f"frames/{ep}/%04d.jpg", "-i", f"{ep}.wav", "-vf",
        f"tpad=stop_duration={TAIL}:color=black,eq=gamma=1.16:saturation=1.05,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,ass={ep}.ass,fps=30", "-c:v", "libx264", "-crf", "24", "-maxrate", "5M", "-bufsize", "10M",
        "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", f"../episodes/{ep}/final.mp4"])
