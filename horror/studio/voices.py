"""Records the lines of the daily episodes into aud/. python voices.py"""
import os

import numpy as np
import soundfile as sf

B, T = "hm_omega", "hf_alpha"
LINES = {
    "e2a": (T, "Bikash, who is standing behind you?"), "e2b": (B, "Nobody. I'm alone."), "e2c": (T, "It's waving at me."),
    "e2d": (T, "Don't turn around."), "e2e": (B, "There's no one here."), "e2f": (T, "Then which one are you?"),
    "e3a": (B, "If Room Nine is open, do not close it."), "e3b": (B, "Who writes these things?"), "e3e": (B, "There. Much better."),
    "e3c": (B, "Thank you."), "e3d": (B, "Now I'm on your side."),
    "e4a": (B, "Goodnight, school."), "e4b": (B, "Goodnight, Bikash."), "e4c": (B, "Madam? Are you still here?"),
    "e4d": (T, "I'm at home, Bikash. You left before me."), "e4e": (B, "Why is this door locked?"),
    "e4f": (B, "My shift is over."), "e4g": (B, "Help me. Please. Open the door."),
    # the longer cut
    "x2a": (T, "Then why do I see two of you?"), "x2b": (B, "Madam, your camera is broken."), "x2c": (T, "It moves when you blink."),
    "x2d": (B, "I can hear it breathing."), "x2e": (T, "Walk to the door. Slowly."), "x2f": (T, "No. It's still on my screen."),
    "x3a": (B, "Madam, did you put this note here?"), "x3b": (T, "What note?"), "x3c": (B, "It says, don't close Room Nine."),
    "x3d": (T, "Bikash. Is it open?"), "x3e": (B, "Wide open."), "x3f": (T, "Leave it open. That's how it stays inside."), "x3g": (B, "It's only the wind, madam."),
    "x3h": (T, "Bikash, what was that sound?"), "x3i": (B, "Madam, was that you?"), "x3j": (T, "I didn't say anything."),
    "x4a": (B, "No. I'm still in the corridor."), "x4b": (T, "Then who waved at me at the gate?"), "x4c": (B, "Why is it so dark here?"), "x4d": (B, "This isn't the corridor."),
    "x4e": (B, "You closed the door. Remember?"), "x4f": (B, "That's my face."), "x4g": (B, "It's my face now."), "x4h": (B, "Madam! Madam, listen to me!"), "x4i": (T, "Goodnight, Bikash. See you tomorrow."),
    # 5, the finale
    "e5a": (B, "Madam! He is not me!"), "e5b": (B, "Madam, don't listen to it."), "e5c": (T, "One question. What did the note say?"), "e5d": (B, "Never open the door."),
    "e5e": (B, "Never close the door."), "e5f": (T, "That one is real."), "e5g": (B, "Then open it, madam."), "e5h": (T, "Come out, Bikash. It's over."), "e5i": (B, "Thank you, madam."),
    "e5j": (T, "Where did the other one go?"), "e5k": (T, "Bikash, this is Principal Thapa."), "e5l": (T, "I'm in my office."), "e5m": (T, "Who is that woman beside you?"), "e5n": (T, "Goodnight, Bikash."),
}
SLOW = {"e3c": .85, "e3d": .9, "e4b": .85, "e2f": .95, "x4e": .95, "x4g": .9, "e5g": .95, "e5m": .95, "e5n": .8}  # the frightening lines keep their weight

if __name__ == "__main__":
    from kokoro_onnx import Kokoro
    k = Kokoro("kokoro.onnx", "voices.bin")
    for name, (voice, text) in LINES.items():
        if os.path.exists(f"aud/{name}.wav"): continue  # a recorded line stays as it is
        p = k.tokenizer.phonemize(text.replace("Bikash", "Bob").replace("Thapa", "Tahpa"), "en-us").replace("bˈɑːb", "bɪkˈɑːʃ")
        assert ("Bikash" in text) == ("bɪkˈɑːʃ" in p), (text, p)
        a, sr = k.create(p, voice=voice, speed=SLOW.get(name, 1.1), is_phonemes=True)
        on = np.flatnonzero(np.abs(a) > .02 * np.abs(a).max())
        a = a[max(0, on[0] - 400):on[-1] + 1500]  # no dead air at either end
        sf.write(f"aud/{name}.wav", a / np.abs(a).max() * .85, sr)
        print(name, round(len(a) / sr, 2), text)
