# Horror episodes

Short 3D animated horror films with a fixed cast. Rendered in Blender, posted with this repo's own YouTube and Meta agents.

**Post one:** Actions > Post Horror Episode > Run workflow. It starts as unlisted on YouTube only; tick Instagram or Facebook to add them. A re-run skips platforms that already have the episode (`state/horror_posted.json`).

**Add one:** put `final.mp4` (1080x1920) and `meta.json` in `horror/episodes/<name>/`.

**Make one:** `horror/studio/`. `cast.py` builds Bikash and Principal Thapa with the same faces every time; `film.py` holds the sets, shots and camera of Room 9 and is the starting point for the next film.

    pip install bpy kokoro-onnx soundfile scipy
    # kokoro-v1.0.onnx (save as kokoro.onnx) and voices-v1.0.bin (save as voices.bin):
    # github.com/thewh1teagle/kokoro-onnx, release model-files-v1.0
    cd horror/studio && python tts.py && python film.py render && python sound.py && python join.py

Rendering takes about an hour on 2 CPU cores, so it is done before posting, not in the workflow.

**Plan and write one:** the `horror-shorts` skill in `.claude/skills/`. In Claude Code, open this repo and type `/horror-shorts` with what you want ("three ideas for episode 2"). It holds the series bible, ten openings, and `check.py` for scripts, titles, niche outliers and retention exports. Its shape was inspired by [youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) (MIT); the text and code here are our own.
