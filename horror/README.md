# Horror episodes

Short 3D animated horror films with a fixed cast. Rendered in Blender, posted with this repo's own YouTube and Meta agents.

**Daily:** Post Horror Episode posts the next episode in `horror/queue.json` twice a day, from 07:32 and from 19:02 Nepal time (GitHub starts these runs at odd hours; one that comes up to 5.5 hours early waits for the slot, a late one posts at once), publicly, to YouTube, Instagram, Facebook and TikTok. When the queue is empty it posts nothing and leaves a warning. To stop it: Actions > Post Horror Episode > ... > Disable workflow.

**Post one by hand:** Actions > Post Horror Episode > Run workflow. By hand it starts as unlisted on YouTube only; tick Instagram, Facebook or TikTok to add them. TikTok goes through Buffer: connect the account there and save its API key (with the `assets:write` scope) as the `BUFFER_API_KEY` secret. A re-run skips platforms that already have the episode (`state/horror_posted.json`).

**TikTok thumbnail:** TikTok takes a frame of the video, not a picture, so `tiktok_agent.py` shows `cover.jpg` in the last half second of the TikTok copy and picks that frame.

**Add one:** put `final.mp4` (1080x1920), `cover.jpg` (1080x1920) and `meta.json` in `horror/episodes/<name>/`, then its name in `horror/queue.json`.

**Make one:** `horror/studio/`. `cast.py` builds Bikash and Principal Thapa with the same faces every time; `film.py` holds the sets, shots and camera of Room 9 and is the starting point for the next film. `episodes.py`, `voices.py` and `mix.py` make episodes 2 to 5 at the faster pace. A series is 5 episodes of at least 35 seconds; `episodes.py` refuses a shorter one.

    pip install bpy kokoro-onnx soundfile scipy
    # kokoro-v1.0.onnx (save as kokoro.onnx) and voices-v1.0.bin (save as voices.bin):
    # github.com/thewh1teagle/kokoro-onnx, release model-files-v1.0
    cd horror/studio
    python tts.py && python film.py render && python sound.py && python join.py     # Room 9
    python voices.py && python episodes.py cctv && python episodes.py render two_guards && python episodes.py finish two_guards

`photo.py`, `camera5.py`, `rules.py` (series 4 to 6), `stairs.py`, `board.py` and `statue.py` (series 7 to 9) are tables of shots built with `kit.py`; series 7 to 9 also use the staircase, classroom and yard in `places.py`. Jobs: `voices`, `photos`, `plan`, `still`, `covers`. `lost_box.py` (series 2) and `register.py` (series 3) work like `episodes.py`, with their lines in `lines_lost_box.py` and `lines_register.py`: Hindi, English subtitles, voices from `suspense.py`. `python register.py covers draft` makes thumbnails.

**Plan and write one:** the `horror-shorts` skill in `.claude/skills/`. In Claude Code, open this repo and type `/horror-shorts` with what you want ("three ideas for episode 2"). It holds the series bible, ten openings, and `check.py` for scripts, titles, niche outliers and retention exports. Its shape was inspired by [youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) (MIT); the text and code here are our own.

**Render:** Actions > Render Horror Episodes, with the episode names and the series file (`lost_box`). It splits the frames over 20 machines and commits `final.mp4` to the branch you run it on, about 15 minutes for five episodes. On 2 CPU cores here it is 45 minutes an episode.
