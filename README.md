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
