# How to make your Short (read all of this first)
You write ONE file: `stories/<name>/scene.py`. Work only in your own story folder. Never edit kit.py or engine/.
Read `stories/kit.py` once (it has every prop, room, character and helper, with comments) and `stories/test/scene.py` (a working example).

## Shape of scene.py
```python
import sys; sys.path.insert(0, "stories")
from kit import *
F = Film("the-mop", ("", "32 KG", "64 KG"))      # name, optional sign texts: k=50 shows the 2nd, k=51 the 3rd
O = V(0, 0, 0)
def world(m): gym(m, O)                            # things that never move; second place goes at V(200,0,0)
@F.shot(0, (view(O + V(0,1.9,0), 9, 0, .6), view(O + V(0,1.9,0), 8, 4, .6)))   # slow push-in
def hook(m, t, u):                                 # t = film seconds, u = 0..1 through this shot
    b = actor(m, t, YOU, O + V(-.9,0,.4), .3, .62, expr="determined", grab=(...world...), arrow=True)
@F.shot(F.w("and"), view(...))                     # start each shot on a spoken word: F.w("mop", 2) = 2nd "mop"
def dad(m, t, u): ...
F.cue(F.w("mop"), "thump")                         # sounds: step chime pass click thump crack whoosh clang pop tap squeak cheer piano:60 (any midi note)
scene = F.scene(world)
```
## Framing (tall 9:16 picture, fov 36)
- Visible height = .65 x dist, visible width = .37 x dist, `target` is the exact centre. A full adult (3.5 tall + arrow) needs dist about 8 with target y 1.9. Two people side by side 2 apart need dist 9-10. Head and shoulders: dist 3.6, target y = head height - .45.
- BIG CAPTIONS cover the band from 64% to 80% down the picture. Faces, signs and the key action must be ABOVE 60%. So put the target a bit BELOW the action.
- Never crop a face, hat, sign or arrow. Nothing between camera and face. Change the view on every shot (wide, close, side yaw 25-50, low h -.6, high h 3).
- People look at each other, not past each other: yaw 0 faces the camera, pi/2 faces right (+x), -pi/2 faces left. A talking pair: left one yaw .5, right one yaw -.5. Use turn= for the head.
## Acting (this is what makes it good)
- Something moves in EVERY shot: arms, head, prop, camera. Use sin(t*..) for effort, ease(a,b,t) for a move from time a to b, go() for walking/running. Lean into effort. Change expr at the right word: smile neutral surprised determined sad squint blink.
- Hands always really hold the prop: put the prop first, then grab=(left world point, right world point) at points ON the prop; or give hands= and draw the prop from the returned b.hand[-1], b.hand[1].
- Everything touches the floor (y=0) unless it jumps. No one stands inside a prop or wall. Hero "YOU" is always the yellow top: child s=.62, teen .85, grown 1.0. Arrow=True on the person to watch in the first shot, at every time jump ("ten years later") and at the twist; not in every shot.
- Only show what the words say, at the moment they are said. The last shot is the twist and must be obvious with the sound off. Do not show the twist earlier.
- Warm and funny, nobody humiliated.
## Check your work
`stories/../still.sh <name> t1 t2 t3 ...` (run from /home/user/round3/engine: `./still.sh the-mop 1 3.5 5`) draws those moments (1-2 seconds each) into `stories/<name>/out/grid.jpg`; open it with the Read tool and LOOK. Captions shown there are only stand-ins at the right height.
Work in two or three passes: write ALL shots, draw one frame per shot (at most 10 times per call), fix what is wrong, then draw 2 frames per shot (start and end) and fix again. Be critical: is each action readable, is the hand on the prop, is any face cut, hidden or behind the caption, is the frame empty, is anybody floating or half inside something?
Do NOT render the video. Do not use Everygen yet. When every shot is good, stop and reply with one line per shot: name, start time, what is on screen. No other report.
