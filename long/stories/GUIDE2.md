# How to direct your part of the modern film
The film: "What If You Understood EVERY Language (Even Your Dog)?", 7 min 38, widescreen 16:9, 3D cartoon, 15 parts. The voice is finished. You write the PICTURES for ONE part: the file `stories/<part>/scene.py`. Touch nothing else (never modern.py, tudor.py, kit.py, engine/, other parts). Folder: `/home/user/long/eng`. Work from there. No internet, no other agents.

## Steps
1. Read `stories/L01-door/scene.py`: finished, exactly the quality and style wanted. Copy its way of working. Open `stories/L01-door/out/see-1.jpg` to see how it looks. Need a prop's or place's exact numbers? `grep -n "def NAME" -A8 stories/modern.py`.
2. `python3 words.py <part>` prints every spoken word with its time and number: `and#2@14.10` means `F.w("and", 2)`. A word without # is number 1. Capitals and punctuation do not count: always use the # you see.
3. Write ALL shots of your shot list in one go. 4. `./see.sh <part>` draws 2 pictures of every shot into `stories/<part>/out/see-1.jpg`, `see-2.jpg`... Open EVERY file with the Read tool and really look. `./see.sh <part> 3.2 5.1` draws only those moments, bigger when 4 or fewer.
5. Fix, draw again. 3 or 4 rounds. Look for: a face cut off, turned away, hidden by a prop, or behind the caption; a hand not touching what it holds; someone floating, sunk or inside furniture; empty or boring frames; words covering a face. Then stop.

## Two traps
- `t` is seconds in the whole PART, never seconds in the shot. For a movement inside a shot use `ease(F.w("dog"), F.w("dog") + .3, t)` (0 to 1) or `u` (0 to 1 through the shot).
- Every position starts with the place's origin: `BUS + V(1, 0, 2)`, never `V(1, 0, 2)`, also in cameras.

## Shape
```python
import sys; sys.path.insert(0, "stories")
from modern import *
F = MFilm("<part>")
H, P = V(0,0,0), V(150,0,0)                       # every place has its own origin, 150 apart
def world(m): home(m, H); park(m, P)              # only things that never move
F.every(lambda m, t: frontdoor(m, t, H))          # moving things that belong to a place, drawn in every shot (home: frontdoor; bus: bus_view)
@F.shot(0, (close(...), close(...)), "gold")      # two cameras = slow move from the first to the second; or a list [(time, view), ...]. First shot starts at 0.
def name(m, t, u): ...                            # draw all people, animals and moving props here, in every shot
@F.shot(F.w("bus"), (view(...), view(...)), "sunny")   # every other shot starts on a spoken word; start times go forward
F.cue(F.w("bus"), "pop")                          # sounds: step chime pass click thump crack whoosh clang pop tap squeak cheer piano:60
scene = F.scene(world)                            # last line
```
Shots last 1 to 4 seconds. Change place, distance or angle at every cut.

## Camera (yaw in degrees)
`view(point, dist, yaw, h)`: looks at a world point; visible height = .65*dist, width = 1.15*dist; yaw 0 = from the front, +30 = from the right; h = camera height above the point.
`close(feet, d, yaw, h, y, s)`: face shot of a person standing at feet; d 3.5 = head and shoulders, 4.5 = to the waist, 6 = to the knees. For YOU: `close(ME, 4, 10, .1, 2.6, .88)`. `full(feet, d)`: whole body, d 7.6. Dog's face: `view(DOG + V(0,1.75,.2), 4)`. Crow's face: point .8 above its feet.
Two people 2 apart: view(middle + (0,2.3,0), 7.5). Push in slowly on nearly every shot. Captions sit at 82-95% of the height: keep faces and action above. Rooms have no front wall: the camera stays on the +z side (yaw -60..60).

## People (actor yaw in radians: 0 faces us, 1.57 faces right, -1.57 left)
`you(m, t, feet, yaw, ...)` is YOU, the viewer, yellow hoodie. Others: `actor(m, t, WHO, feet, yaw, hands=(left, right), expr=, turn=, nod=, lean=, bank=, bob=, seat=, grab=, wear=, drop=, talk=)`; returns b with b.head, b.top, b.hand[-1], b.hand[1] (world points).
- hands: body space (x,y,z); -x is on the LEFT of the picture when he faces us; shoulder y 2.2, belly 1.5, over the head 3.2; z forward; reach about 1.5. Pointing at us: (.3,2.4,1.5). grab=(world point, world point) = same in world space, to hold things; or draw the thing at b.hand[1].
- expr: smile neutral surprised determined(angry) sad squint blink. turn = head left/right, keep within -.6..+.6 or the face disappears. nod + = looks down. seat=y: sits on something whose top is at height y.
- WHO: SUIT (the man in the gray suit, his mouth moves by itself) LADY[0..1] BIGGUY TEEN[0..2] MUM CHEF KID NANA(great-grandma) ELDER(old woman on the bench) PRES[0..1] SCIENTIST STAFF[0..3]. Extra wear: "headphones" "glasses" "shades" "sash" "bulgeL","bulgeR" (full cheeks). Each person once per picture; a copy needs id="x2".
- `go(m, t, WHO, a, b, t0, t1, run=False, **same)` walks from a to b, then stands. baby(m, p, s) a baby in a blanket.
- At most 7 people per picture. Animals do not count.
Acting is everything: hands, head or body move in EVERY shot (sin(t*..) or ease). Something changes on the key word. Big clear gestures, comic timing, they look at each other.

## Animals (all return .head .top .mouth .s)
`dog(m,t,at,yaw, pose, e, turn=, nod=, tilt_=, wag=0..1, ears=-1 scared..1 up, hop=, s=, tongue=)` pose sit stand lie beg; e normal wide happy sad angry. Sits 2.3 tall. His mouth moves by itself on his lines. `dogrun(m,t,a,b,t0,t1)` runs, then sits.
`cat(m,t,at,yaw, pose, e, turn=, wave=0..1, s=)` pose sit stand loaf peek (head and paws only: for hiding behind things; at = the edge the paws rest on); e smug normal wide happy sleepy. Sits 1.75 tall. `catwalk(m,t,a,b,t0,t1)`.
`bird(m,t,at,yaw,kind,fly=0..1,e=,turn=,talk=True,s=,peck=0..1,hop=,seed=,bread=True)` kind "pigeon" (s .8) "crow" (s 1.3) "sparrow". `flock(m,t,centre,n,r,kind)` circling birds. `squirrel(m,t,at,yaw,s,arm=0..1)` angry little lawyer with a tie. `bee(m,t,p,s,yaw,seed=)`. `elephant(m,t,ground,yaw,s,trunk=0..1,ears=0..1)`.
## The cat's secret
The cat is secretly the narrator; nobody in the film notices her. Where your list says SECRET CAT, she is small in the background, calm and smug, never in the middle, never mentioned.

## Places ("o" = origin). Exact spots: read the def in modern.py
home(o): living room. Sofa at o+HSOFA facing us (sit: feet o+HSOFA+V(0,0,.55), seat=1.1), red front door at o+HDOOR (draw with frontdoor(m,t,o,open=0..1,knock=0..1)), window o+HWIN, fridge o+HFRIDGE, note on it at fridge_note(o), rug o+(2,0,1.2). cat_behind_sofa(o) for pose="peek". Free floor x -6..8, z -.8..5. View like view(o+V(1,2.4,-1), 13).
outside(o): in front of YOUR house: open window at o+(-3.5,1.1..4.2,0) with a bush under it, red door and step at o+(4.5,.3,1.4). Free x -7..8, z 2..7.
bus(o): inside the bus, a row of seats facing us: bus_seat(i,o) i=0..8 (4 = middle, 1.6 apart), yaw 0, seat=1.15. Aisle z .3..2.5. Always F.every(lambda m,t: bus_view(m,t,o)). Sign above the windows: ledsign(m,o+BSIGN,"MIRA",.55). View like view(o+V(0,2.6,-1), 11).
restaurant(o): cook behind the counter at cook_spot(o); YOUR table at o+(1.5,0,.6), top y 1.35, sit at o+(1.5,0,-.55), seat=1.0; kid's table at o+(7,0,.6), kid sits at o+(7,0,-.55), seat=1.25.
summit(o): two presidents at pres_spot(0,o) yaw 1.2 and pres_spot(1,o) yaw -1.2, seat=1.15; YOU between them behind the table o+(0,0,-1.5), seat=1.25, wear=("headphones",). Draw bigwindow(m,t,o,open=0..1) and flagpole(m,t,o+V(-5.2,0,-4.6),cols) in F.every. Door at o+(9.2,0,-5.3), its sign: sign(m,o+V(9.2,5.5,-5.2),"DERRIÈRE",.62). Staff stand at z -3.6.
lockedroom(o): desk at o, YOU sit behind it at o+(0,0,-1.3), seat=1.1; tiny window o+LWIN, crow stands at crow_spot(o) (s=.9); steeldoor(m,t,o,open=0..1) in F.every; green sign ledsign(m,o+LDOOR+V(0,5.3,.1),"DIE",.6,"#5dff8f"). Free x -5..5, z .8..5.
park(o): bench at o+(0,0,-1.4): sit at o+(x,0,-1.05), x -1.2..1.2, seat=1.0. Path z 0..3. Flowers with bees o+(-8,0,-1.6). Zoo wall on the right, elephant_spot(0 or 1, o). Free x -12..18, z -.3..6. To run: go(..., run=True) and move the camera along with a list of cameras.
city(o): pavement z -2.5..1.5, road (cars at z 4.5), bus stop o+(-3,0,-1.2), great white building with columns at o+(22,0,-9), stairs end z -3.5.
studio(o, wall, floor): empty bright set for ideas.
Vehicles (from the side, every frame): citybus(m,t,p,d=1,word="9"), blackcar(m,t,p), truck(m,t,p,"SOFÁ"). d=1 drives right.
## Props (p = world point)
bubble(m,p,"SOPA",h,lang="",tail=-1|1|0|None,k=pop 0..1,w=,hh=) speech bubble, tail points to the speaker (-1 down left, 1 down right); empty text = put a prop in front of it at p+V(0,0,.2). word3(m,p,text,h,col,R,lang) solid letters. lang: "" Latin and Vietnamese, "ko" Korean, "ar" Arabic, "zh" Chinese. Use ONLY foreign words written in your list. glyphs(m,p,rows,cols,s,col,R) unreadable symbols. sign(m,p,text,h,col). ledsign(m,p,text,h,col).
power(m,t,b,k) gold sparks circling b's head: YOUR gift; put it on YOU when YOU understand something (b = what you() returned).
soup(m,t,p,s) steam(m,t,p) dumpling(m,p,s) dumplingbox(m,p,s,open=) boxstack(m,p,n,s,cols,t) sock(m,p,s,R,col) onion(m,p,s) sandwich(m,p,s,R) bone(m,p,s) phone(m,p,R,s,col,face="call") bigphone(m,p,w,h) (giant phone frame; stand the person 1.2 behind it) mic(m,p) openbook(m,p,R,s,page,left,right) (pages "plant" "glyphs" "star" "soup" ""; on a table R=tilt(-1.15), p .2 above the top) globe(m,t,p,r) flagpole subscribe(m,t,p,press) sun(m,p,r) glasses3(m,p,s,R) sheet(m,p,("LINE","LINE"),R,s) paper with words, "" = scribble. moneybag cake pie goblet cushion heart(m,p,s).
Effects: hearts(m,t,p), confetti(m,t,p,t0), stars(m,t,p,t0=), sweat(m,t,b), question(m,p), notes(m,t,p), red_arrow(m,t,tip,s), coins(m,t,p,t0), whoosh(m,a,b,w,col) a speed line.
Basics: box(m,p,(w,h,d),col,R) ball(m,p,r or (rx,ry,rz),col) rod(m,a,b,r,col) cyl(m,p,r,h,col) table chair bench. R turns a prop: rot(a) left/right, tilt(a) back/forward, roll(a) in the picture plane, combined with @; eye3 = facing us.
## Words on screen (captions are automatic, never add them)
F.tag(t0,t1,"NAME") yellow label lower left. F.stamp(t0,t1,"7,164 LANGUAGES",colour,(x,y),size) big tilted words, off the faces: usually (.5,.13) or a corner (.22,.2); size 1 fits about 16 letters over two thirds of the picture. F.clock(...) the red counter top right: copy the line from your list.
## Lights
"gold" warm room, "sunny" outdoors and bus, "noon" bright, "dusk" evening, "dawn" sunrise, "candle" dark room, "moon" blue night. Never "night".
## Taste
Only show what the voice says, when it says it. Warm and funny, clear with the sound off. Nobody is made fun of for a language, a job or a body. No weapons, no blood, no real politicians, no real flags.
## Finish
When it is right, reply with one line: part, number of shots, done. Do not render video.

## Sitting or kneeling on the floor
Put the feet BELOW the floor, y = -1.45 to sit and y = -.9 to kneel: the floor hides the legs and the body rests on the ground. Never seat= without something to sit on.
expr "blink" (> <) reads as pain or shock: never use it for laughing or happy people, use "smile" with bob and a tilted head.
