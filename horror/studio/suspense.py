"""Voices that hold their breath, at a medium pace. say(kokoro, text, mood) -> samples at 48 kHz.

uneasy  Bikash: close, a whisper under the voice, a breath before he speaks
cold    Thapa: low and exact
thing   whatever is not human (her: the same with Thapa's voice): two voices, one far below the other, a whisper around both, an echo that arrives before the word
"""
import re

import numpy as np
from scipy.linalg import solve_toeplitz
from scipy.signal import butter, fftconvolve, lfilter, resample, resample_poly, sosfilt

SR, K = 48000, 24000  # out, Kokoro
rng = np.random.default_rng(9)
MOODS = {  # voice blend, speed, pause between phrases, whisper, semitones
    "uneasy": ({"hm_omega": .75, "am_onyx": .25}, 1.08, .16, .28, -.7),
    "cold": ({"hf_alpha": .7, "bf_emma": .3}, 1.04, .20, .14, -1.0),
    "thing": ({"hm_omega": .8, "am_onyx": .2}, 1.0, .24, .42, -2.0),
    "her": ({"hf_alpha": .8, "bf_emma": .2}, 1.0, .24, .42, -2.0),  # the thing with Thapa's face
}


def whisper(x, order=26, n=720):
    """The same mouth, no vocal cords: each slice's resonances driven by noise."""
    out, win = np.zeros(len(x) + n), np.hanning(n)
    for i in range(0, len(x) - n, n // 2):
        f = x[i:i + n] * win; e = np.sqrt((f ** 2).mean())
        if e < 1e-4: continue
        r = np.correlate(f, f, "full")[n - 1:n + order]; r[0] *= 1.0005
        a = solve_toeplitz(r[:-1], r[1:]); y = lfilter([1], np.r_[1, -a], rng.standard_normal(n)) * win
        out[i:i + n] += y * e / (np.sqrt((y ** 2).mean()) + 1e-9)
    return sosfilt(butter(2, 700, "high", fs=K, output="sos"), out[:len(x)]) * 1.5


def lower(x, semitones):
    """Deeper and slower together, like a tape running down."""
    return resample(x, int(len(x) / 2 ** (semitones / 12)))


def breath(sec=.45):
    u = np.arange(int(sec * K)) / K
    return sosfilt(butter(2, [900, 5200], "band", fs=K, output="sos"), rng.standard_normal(len(u))) * np.sin(np.pi * u / sec) ** 2 * .05


def room(x, sec, wet):
    n = int(sec * K); ir = rng.standard_normal(n) * np.exp(-np.arange(n) / K * 6.9 / sec); ir = sosfilt(butter(2, 3200, fs=K, output="sos"), ir); ir /= np.sqrt((ir ** 2).sum())
    return np.r_[x, np.zeros(n - 1)] + wet * fftconvolve(x, ir)


def say(k, text, mood, lang="en-us", spell=lambda p: p, inhale=False):
    blend, speed, pause, air, semi = MOODS[mood]
    style = sum(k.get_voice_style(v) * w for v, w in blend.items())
    bits = []
    for part in re.findall(r"[^.,?!।…]+[.,?!।…]*", text):  # each phrase on its own, then silence
        if not part.strip(): continue
        a, _ = k.create(spell(k.tokenizer.phonemize(part.strip(), lang)), voice=style, speed=speed / 2 ** (-semi / 12), is_phonemes=True)
        on = np.flatnonzero(np.abs(a) > .02 * np.abs(a).max()); a = a[max(0, on[0] - 300):on[-1] + 900]
        bits += [a / np.abs(a).max(), np.zeros(int(pause * K * (.5 if part.rstrip().endswith(",") else 1)))]
    x = lower(np.concatenate(bits[:-1]), semi)
    y = x + air * whisper(x)
    if mood in ("thing", "her"):
        deep = lower(resample(x, int(len(x) * .72)), -5.7)[:len(x)]; y[:len(deep)] += .40 * deep  # the second voice, five semitones down, same length
        y = room(y, 1.1, .20); pre = room(whisper(x)[: int(.7 * K)][::-1], .5, .4)[: int(.7 * K)]  # the echo comes first
        y = np.r_[np.zeros(int(.22 * K)), y]; y[:len(pre)] += pre * np.linspace(0, .28, len(pre))
    else:
        y = room(y, .7, .07)
        if inhale: y = np.r_[breath(), y]
    y = np.tanh(y / np.abs(y).max() * 1.3); return resample_poly(y / np.abs(y).max() * .85, SR // K, 1)


def record(lines):
    """lines: {cue: (mood, Hindi, English subtitle)} -> aud/<cue>.wav; a recorded line stays as it is"""
    import os
    import soundfile as sf
    from kokoro_onnx import Kokoro
    k = Kokoro("kokoro.onnx", "voices.bin")
    for cue, (mood, hindi, _) in lines.items():
        if os.path.exists(f"aud/{cue}.wav"): continue
        a = say(k, hindi, mood, "hi", inhale=mood == "uneasy" and "।" in hindi[:-1])
        sf.write(f"aud/{cue}.wav", a, SR, subtype="PCM_16"); print(cue, round(len(a) / SR, 2), flush=True)
