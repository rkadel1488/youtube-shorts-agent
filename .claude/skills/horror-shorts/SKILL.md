---
name: horror-shorts
description: Plan, write, check, make and post 3D animated horror Shorts with the fixed Room 9 cast. Use for a new horror episode or story, horror titles, what to post next, what works in horror Shorts, or why viewers left.
---

# Horror Shorts

One idea to a finished, posted episode with the same faces every time. Pick the job from the request; for "make the next episode", do jobs 1 to 4 in order.

Read `bible.md` first, every time: cast, voices, world rules, what already happened. Never contradict it. Openings to choose from are in `openings.md`; what the big ones in this niche have in common is in `research.md`.

`check.py` runs on plain Python 3. Its limits are rules of thumb, not a prediction of views; say so when you quote a result.

```bash
python3 check.py story story.txt
python3 check.py title "The Voice in Room 9" --cover "WHO IS INSIDE?"
python3 check.py outliers videos.json --min 2
python3 check.py retention retention.csv --length 56 --subs subs.ass
```

## 1. Story

1. Offer three one-line ideas, each on a different opening from `openings.md`. Inside a series, answer the last episode's open question. Let the user pick.
2. Write it as a script, in the form of `example_story.txt`: a heading per place, action lines, `NAME: words`, `NAME (O.S.): words` for a voice we do not see.
3. Run `check.py story` and fix what it flags. Then answer these yourself, because no script can:
   - Is something wrong within the first three seconds, seen or heard?
   - Does one fact change the meaning of what came before? If it can be cut without loss, there is no turn.
   - Does the last image raise a question instead of answering it?
   - Can every shot be made with the sets and moves that exist? Name anything new that must be built.
4. **A series is 5 episodes, and every episode is at least 35 seconds** (aim for 36 to 45). Plan all five before writing the first: each ends on a question, the fifth turns the whole series over.
5. Keep the pace fast inside that length: the first line inside half a second, a new shot every 2 to 3 seconds, no walking or waiting that adds nothing. More length means more story, not slower shots. The owner found episode 1 too slow.
6. Fear comes from sound, waiting and a wrong detail. No gore, no harm to children, no real people or real tragedies.
7. Show the whole script and wait for a yes before rendering, unless the user already asked for finished episodes.

## 2. Title and cover

Write eight titles, run each through `check.py title` with its cover words, show the best three with what is wrong with each. The cover words say something the title does not. Never give away the turn. End the title with `Part 2` and so on.

The cover is `cover.jpg`, 1080x1920, made with `covers.py`: one or two large faces with the scare in plain sight above the words, 2 to 4 words in Anton, red, yellow or white with a black edge, a red PART label, nothing that matters in the top or bottom 250 pixels. Look at `python covers.py draft <name>` first. The workflow sets it on YouTube, Instagram and Facebook. Write the description so its first line works alone.

## 3. Film

Work in `horror/studio/` of the youtube-shorts-agent repo (`horror/README.md` has the setup). If the repo is not here, use the Room_9_character_kit zip, or ask for one of the two.

- `cast.py` holds the faces. Import it; do not edit `LOOK`, or the characters stop matching earlier episodes. A new character is a new entry.
- Copy `rules.py`: a series is one table, a row per shot (look, voice, Hindi, English, options), plus `COVERS`. The looks are in `kit.py`. Run `<series>.py voices`, `photos` if it has pictures, `plan`, `still`, `covers draft`. Changing the order of rows renames the recordings, so delete that episode's `aud/` files and record again. `film.py`, `episodes.py` and `lost_box.py` hold the sets, props and camera helpers.
- Places besides the corridor and the office: staircase, classroom with a blackboard that writes, school yard with a stone statue (`places.py`; copy `stairs.py`, `board.py` or `statue.py`).
- **The owner wants every new film to end with somebody asking, in Hindi, to follow or subscribe:** the last row is `NEXT(part, look, ...)`, in part 5 `LAST(look, ...)`, both in `places.py`. The cliffhanger is the row before it.
- From series 2 on the lines are Hindi (Devanagari) with English subtitles, in the moods of `suspense.py`: `uneasy` Bikash, `cold` Thapa, `thing` and `her` whatever is not human. The owner wants suspense at a medium pace; slow was too slow. Never change series 1.
- Render one still per shot and look at each before the full render. Then push a branch and run **Render Horror Episodes** on it with the series file: about 15 minutes for five episodes. Do not push to that branch while it runs.
- Check the finished film: speech against the script, subtitles, first and last frame.

Save it as `horror/episodes/<name>/final.mp4` with `cover.jpg` and `meta.json` (title, description, tags, hashtags; copy the shape of `sign_here`: English, hook first, then `Part n | Hindi Horror Story #shorts`), and add `<name>` to `horror/queue.json`.

## 4. Post

Never post without a yes to that episode, that privacy setting and those platforms. **Post Horror Episode** posts the next episode in `horror/queue.json` twice a day, at 07:32 and 19:02 Nepal time, publicly, to YouTube, Instagram and Facebook. Adding an episode to the queue is therefore publishing it: get the yes first. The channel also has kids' cartoons; the owner knows and chose to post there, so do not ask again, but keep `MADE_FOR_KIDS` false.

Hashtags: three to five that describe the video, because hashtags and tags label a video and do not make it spread. The title, the first two seconds and people watching to the end matter more.

After posting, add the episode and its open question to `bible.md`.

## 5. What works in the niche

Collect at least four recent videos from each of three or more horror Shorts channels, from public pages only:
`yt-dlp --flat-playlist -J https://www.youtube.com/@CHANNEL/shorts`
Make a list of `{"channel","title","views","url"}` and run `check.py outliers`. It ranks each video against its own channel's median, so a big channel does not win by size. Report the top five, the one thing they share, and one idea the current cast could film. Take the pattern, never another creator's story.

## 6. Why viewers left

Ask for the audience-retention export from YouTube Studio. Run `check.py retention` with the episode's subtitles so each drop shows the line being spoken. Name the single biggest leak and one change for the next episode.

## 7. Week plan

Ask how many hours there are. Rendering a series takes GitHub about 15 minutes; the writing, stills and checks are the work. Two posts a day use up a series of 5 in two and a half days, so a week is 14 episodes: say plainly when the queue runs dry and what filling it costs. Give a table: day, episode, opening used, what must be built.

Never invent a number, a view count or a result.
