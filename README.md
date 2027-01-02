# 3d-animation-what-ifs

Five vertical "What if you…" Shorts as 3D cartoons. Every character, set and move is made in code. No real people and no AI-generated pictures or clips.

| # | Short | Story |
|---|---|---|
| 1 | The mop | Dad never told you what the mop weighs |
| 2 | The stick dance | Grandma's morning dance was sword practice |
| 3 | The basket | Grandpa's shopping made you a soldier |
| 4 | The kitchen table | Mom's tapping game was piano practice |
| 5 | Grandma's secret | She never went to church on Sundays |

## The films (current version)

Everything is in `films/`. They are drawn with the [NoCodeHack animation engine](https://github.com/nocodehack/animation-engine) (Apache 2.0) at one fixed commit, with our own changes on top.

```
cd films && ./setup.sh                                  # gets the engine, adds our changes, kit and stories
cd engine && .venv/bin/python render.py the-mop 4       # full size with voice, sound effects and music
```

You need Python 3.10+, ffmpeg and a virtual screen (`xvfb`). Each story folder also needs its `voice.mp3` (Brittany, recorded in Everygen), which is not in this repository. The pop-up captions ("faceless-challenge") are added in Everygen afterwards.

- `films/stories/`: one folder per Short with its scene, storyboard, script and word times
- `films/kit.py`: the cast, props, sets and red arrow
- `films/BRIEF.md`: how to build one Short from start to end
- `films/look.py`, `films/still.sh`: quick pictures of a scene
- `films/render.py`, `films/splice.py`: the full video, or only the part that changed
- `films/engine-changes.patch`: what we changed in the engine (colours, lights, faces and sounds)

## The long films and their Shorts (new)

Everything is in `long/`: widescreen films of 8 to 10 minutes, and vertical Shorts cut from the same stories.

| Film | Length | Scenes |
|---|---|---|
| What If Henry VIII Picked YOU as Wife #7? | 9:42 | `01-pick` to `21-me` |
| What If You Understood EVERY Language (Even Your Dog)? | 8:12 | `L01-door` to `L16-tag`, Shorts `V1` to `V6` |
| What If Your GRANDMA Secretly Trapped You in an Elevator With Your CRUSH? | 8:34 | `E01-stuck` to `E17-paw` |

- `long/stories/`: one folder per scene (`scene.py` and the second every word is said), the kits (`tudor.py`, `modern.py`, `lift.py`), the guides and the shot lists
- `long/scripts/`: the scripts, and the source for every fact
- `long/publish/`: titles, descriptions, chapters, pinned comments and the posting plan
- `long/rend.py`, `soundtrack.py`, `modern_music.py`, `join.sh`: picture, our own music and sound, and the finished film
- `long/setup.sh`: gets the engine and adds our changes. The voice recordings (`voice.wav`) are not in this repository.

## First version (three.js, no longer used)

You need Node, Python 3 with numpy, ffmpeg, and Playwright with Chromium.

```
npm ci
node render.mjs scenes/1.js --sheet 18   # quick look: out/1-sheet.jpg
node render.mjs scenes/1.js --video      # full size with sound effects: out/1.mp4
```

The voice (Brittany) and the pop-up captions are added afterwards in Everygen.

## What is where

- `kit.js`: the cast, props, sets, camera and red arrow
- `scenes/`: one file per Short, plus `example.js`
- `story/`: the storyboard for each Short
- `voice/`: each script, and the second every word is said
- `sfx.py`: makes the sound effects
- `render.mjs`: draws the pictures and the video
- `BRIEF.md`: how to build one Short from start to end
- `page/`: the page that plays all five side by side
- `research/`: the channel skyline page and the scripts behind it
