# How to direct your part of the film
The film: "What If Henry VIII Picked YOU as Wife #7?", 9 min 42, widescreen 16:9, 3D cartoon, made of 21 parts. The voice is finished. You write the PICTURES for ONE part: the file `stories/<part>/scene.py`. Touch nothing else (never tudor.py, kit.py, engine/, other parts).
Folder: `/home/user/long/eng`. Work from there.

## Steps
1. Read `stories/01-pick/scene.py`: finished, and exactly the quality and style wanted. Copy its way of working.
2. `python3 words.py <part>` prints every spoken word with its time and its number: `and#2@14.10` means `F.w("and", 2)`. A word without # is number 1. Capital letters and punctuation do not matter, so "So" and "so" count together: always use the # number you see.
3. Write ALL the shots from your shot list. 4. `./see.sh <part>` draws 2 pictures of every shot into `stories/<part>/out/see-1.jpg`, `see-2.jpg` ... Open EVERY file with the Read tool and really look. `./see.sh <part> 3.2 5.1` draws only those moments, bigger when 4 or fewer.
5. Fix what is wrong, draw again. Do 3 or 4 rounds. Look for: a face cut off, hidden, or behind the caption; a hand not touching what it holds; someone floating, sunk in the floor, or inside furniture; an empty or boring frame; people looking the wrong way; words on screen covering a face. Then stop.

## Shape
```python
import sys; sys.path.insert(0, "stories")
from tudor import *
F = TFilm("<part>")
O, B = V(0,0,0), V(100,0,0)                       # every place gets its own spot, 100 apart
def world(m): hall_of_king(m, O); bedroom(m, B)   # only things that never move
@F.shot(0, (close(...), close(...)), "gold")      # two cameras = slow move from the first to the second. First shot starts at 0.
def name(m, t, u): ...                            # t = seconds in this part, u = 0..1 through the shot. Draw all people and moving props here, every shot.
@F.shot(F.w("king"), (view(...), view(...)), "gold")   # every other shot starts on a spoken word
F.cue(F.w("king"), "thump")                       # sounds: step chime pass click thump crack whoosh clang pop tap squeak cheer piano:60
scene = F.scene(world)                            # last line
```
Shots last 1 to 4 seconds. Change place, distance or angle at every cut. Shot start words must go forward in time.

## Camera (degrees for yaw)
`view(point, dist, yaw, h)`: looks at a world point; visible height = .65*dist, visible width = 1.15*dist; yaw 0 = from the front, +30 = from the right; h = camera height above the point.
`close(feet, d, yaw, h, y, s)`: face shot; point = feet + y*s up. d 3.5 = head and shoulders, 4.5 = to the waist, 6 = to the knees. `full(feet, d)`: whole body with d 7.6.
Two people 2 apart: view(middle + (0,2.3,0), 7.5). Keep a push-in on nearly every shot (second camera 8-15% closer).
Captions sit at the bottom (82% to 95% of the height): keep faces and the action above that. Leave a little air over hats and crowns. Rooms have a back wall and side walls, no front wall: the camera always stays on the +z side (yaw between -60 and 60).

## People (yaw in radians: 0 faces the camera, 1.57 faces right, -1.57 faces left)
`actor(m, t, WHO, feet, yaw, hands=(left, right), expr=, turn=, nod=, lean=, bank=, bob=, seat=, grab=, wear=, drop=, arrow=, talk=)` returns b with b.head, b.top, b.hand[-1], b.hand[1] (world points).
- hands: body space (x, y, z): left hand x<0, right hand x>0 (his own, as we see him from the front: -x is on the LEFT of the picture). Shoulder height y 2.2, belly 1.5, over the head 3.2. z = forward. Arm length about 1.5. Example both up: ((-1,3.1,.3),(1,3.1,.3)). Pointing at the camera: (.3,2.4,1.5).
- grab=(world point, world point): same, in world space: use it to hold a thing. Or draw the thing at b.hand[1].
- expr: smile neutral surprised determined(angry) sad squint. turn = head left/right (-.9..+.9), nod + = looks down, lean + = forward.
- seat=y: sits on something whose top is at height y. The mouth moves by itself when Henry, Rizzly or Parr speak. talk=False stops that.
- Sizes are automatic. YOU is the viewer: small, yellow hoodie: always add wear=("ruff",). Full cheeks: wear "bulgeL","bulgeR". Night clothes: wear=("nightcap","nightshirt") (Henry: also drop=("crown","kingcoat")). Armour: wear=("armor",) or ("armorwide",), helmet "helm" (Henry: drop=("kingcoat","crown")).
- WHO: YOU HENRY ARAGON BOLEYN SEYMOUR CLEVES HOWARD PARR RIZZLY(the villain) SOMERS(jester) GUARDS[0..2] COURT[0..5] COOK ENVOY DENNY(old friend) JUDGE. WIVES[1..6].
- `go(m, t, WHO, a, b, t0, t1, run=False, **same)` walks from a to b between t0 and t1, then stands. `guard(m, t, feet, yaw, j)` guard with axe-spear. `court(m, t, [spots], yaw, cheer=0..1, expr=, look=, seat=)` a row of courtiers. Each person once per picture (their name is their identity); copies need id="x2".
- At most about 7 people and 18 different colours of people-skin/clothes in one picture.
Acting is everything: hands, head or body move in EVERY shot, with sin(t*..) or ease(t0, t1, t) (0 to 1 between two times). Something changes on the key word. Big clear gestures, comic timing, people look at each other.

## Places (call in world(m)); "o" is the place's origin
hall_of_king(o): great hall. `king_on_throne(m,t,o,**actor things)` Henry sitting; `secret_anne(m,t,o,wave=1)` Anne in the bay window; free floor x -5..5, z -1..6; camera like view(o+V(0,2.5,-2), 10).
bedroom(o): YOUR room: bed at o+(-4,0,-1.6), box waits at o+(-4,0,1.5), window x=1, door o+(5.4,0,-4.4), free floor x -1.5..7, z -2..5. kings_room(o): throne chair at o+(-2.5,0,-1.2) (sit: feet o+(-2.5,0,-.7), seat=1.28), his toilet closestool at o+(1.7,0,-2.8) (sit: feet o+(1.7,0,-2.6), seat=1.25), bed at right, fire spot o+(-7,0,-4.2).
gallery(o, order): six gold frames; people stand at frame_spot(i, o), i=1..6 from the left. courtroom(o). palace_kitchen(o). toilets(o): toilet_spot(i, o), i=0..6, seat=1.1. corridor(o, crosses): red crosses on the wall. garden_of_king(o, winter=False): palace, hedges, bench at o+(-3.2,0,-2.5) top y .95 (sit: feet o+(-3.2,0,-2.0), seat=.98). castle(o): Anne's castle. chapel(o): coloured window, two tombs. study(o): writing desk at night.
Moving things, every frame: fireplace(m,t,spot), candle(m,t,p,h), flame, torch(m,t,p), snow(m,t,centre), hearts(m,t,p), coins(m,t,p,t0), confetti(m,t,p,t0), sweat(m,t,b), question(m,p), stars(m,t,p,t0=), notes(m,t,p) (music), red_arrow(m,t,tip,s).
## Props (p = world point)
envelope(m,p,n,R,s): letter n=1..6 with its coloured seal and seal letter, n=7 the empty one saying YOU (1.5 wide at s=1, faces +z). sheet(m,p,("LINE","LINE"),R,s): open paper with big words, "" = scribble line. scroll(...) official paper with red seal. chest(m,p,open=0..1,yaw,s) the box of letters (p = its bottom). text3(m,p,"OKAY",h,col,R) solid letters. board(m,p,"TEXT",h) sign. cardp(m,p,"A",R,s), fan_cards(m,p,["A","K","Q"],R,s,back=False). lute(m,bodypoint,neckend,s). crown_prop(m,p,s). cushion(m,p). throne(m,p,yaw). longtable(m,p,w). goblet pie cake roast (m,p,s). book(m,p,R,s,col,"BY ME"). shirt(m,p,R,s). moneybag(m,p,s). baby(m,p). heart(m,p,s). halberd(m,hand). Also from kit: box(m,p,(w,h,d),col,R), ball(m,p,r or (rx,ry,rz),col), rod(m,a,b,r,col), cyl(m,p,r,h,col), table, chair.
R turns a prop: rot(a) left/right, tilt(a) back/forward (tilt(-.4) leans its top back), roll(a) in the picture plane; combine with @. Facing the camera = eye3.
## Words on screen (captions are automatic, do not add them)
F.tag(t0,t1,"ANNE BOLEYN") yellow name label lower left, when someone new appears. F.stamp(t0,t1,"RULE #1",colour,(x,y),size): big tilted words; keep them off faces: usually (.5,.13), or a corner (.2,.2) / (.8,.2); size 1 fits about 16 letters across two thirds of the picture, .6 for longer lines. At most 2 at a time. F.days((t,335),(t2,334)) day counter top right: put it in as your list says.
## Lights
"gold" indoors by day, "candle" indoors at night (the darkest allowed), "moon" blue night, "sunny" outdoors, "grey" winter, "noon", "dusk". Never "night".
## Rules of taste
Only show what the voice says, when it says it. It must be fun and clear with the sound off. Nobody is humiliated. No blood, no execution, no axe near a neck: when someone dies show an empty frame, a crown on a cushion, candles, falling petals. Anne of Cleves (CLEVES) is secretly the narrator: if your list says "SECRET ANNE", she stands small in the background of that shot, calmly doing something, and nobody notices her.
## Finish
When it is right, reply with one line: part, number of shots, done. Nothing else. Do not render video, do not start other agents, do not use the internet.
