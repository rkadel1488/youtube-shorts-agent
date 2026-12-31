"""Records the lines of the daily episodes into aud/. python voices.py"""
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

B, T = "hm_omega", "hf_alpha"
LINES = {
    "e2a": (T, "Bikash, who is standing behind you?"), "e2b": (B, "Nobody. I'm alone."), "e2c": (T, "It's waving at me."),
    "e2d": (T, "Don't turn around."), "e2e": (B, "There's no one here."), "e2f": (T, "Then which one are you?"),
    "e3a": (B, "If Room Nine is open, do not close it."), "e3b": (B, "Who writes these things?"), "e3e": (B, "There. Much better."),
    "e3c": (B, "Thank you."), "e3d": (B, "Now I'm on your side."),
    "e4a": (B, "Goodnight, school."), "e4b": (B, "Goodnight, Bikash."), "e4c": (B, "Madam? Are you still here?"),
    "e4d": (T, "I'm at home, Bikash. You left before me."), "e4e": (B, "Why is this door locked?"),
    "e4f": (B, "My shift is over."), "e4g": (B, "Help me. Please. Open the door."),
}
SLOW = {"e3c": .85, "e3d": .9, "e4b": .85, "e2f": .95}  # the frightening lines keep their weight

if __name__ == "__main__":
    k = Kokoro("kokoro.onnx", "voices.bin")
    for name, (voice, text) in LINES.items():
        p = k.tokenizer.phonemize(text.replace("Bikash", "Bob"), "en-us").replace("bˈɑːb", "bɪkˈɑːʃ")
        assert ("Bikash" in text) == ("bɪkˈɑːʃ" in p), (text, p)
        a, sr = k.create(p, voice=voice, speed=SLOW.get(name, 1.1), is_phonemes=True)
        on = np.flatnonzero(np.abs(a) > .02 * np.abs(a).max())
        a = a[max(0, on[0] - 400):on[-1] + 1500]  # no dead air at either end
        sf.write(f"aud/{name}.wav", a / np.abs(a).max() * .85, sr)
        print(name, round(len(a) / sr, 2), text)
