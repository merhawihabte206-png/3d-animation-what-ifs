import sys; sys.path.insert(0, "stories")
from tudor import *
F = TFilm("08-song")
O = V(0, 0, 0)
H0, HY = O + V(1.2, .07, 1.2), -1.0                # HENRY on the gold carpet, turned to face YOU
Y0 = O + V(-1.3, 0, 2.6)                           # YOU on the chair
DOOR = O + V(-10.2, 0, -5.75)                      # the little door at the back of the hall

def world(m):
    hall_of_king(m, O, chairs=False); box(m, O + V(1.2, .02, 1.2), (2.6, .05, 2.2), "#d9a441"); chair(m, Y0, 0, .95); box(m, DOOR + V(0, 2, .06), (2.3, 4, .14), WOOD)

def bp(at, yaw, x, y, z): return V(*at) + rot(yaw) @ V(x, y, z)
def lights(m, t): torch(m, t, O + V(-6.6, 0, -.6)); torch(m, t + .37, O + V(6.6, 0, -.6))
def lute_hold(m, t, k=0., strum=0.):
    """Henry's lute (drawn in the world). k 0 = down at his belly, 1 = swung up overhead. Returns his left and right hand (body space)."""
    lb, nk = lerp(V(-.1, 1.3, .5), V(0, 3.1, .3), k), lerp(V(-.75, 2.4, .6), V(-.5, 4., .3), k)
    lh = lerp(V(-.5, 2.05, .65), V(-.4, 3.45, .3), k); rh = lerp(V(.3, 1.25, .6), V(.25, 2.9, .3), k) + V(0, strum * .08 * sin(t * 14), 0)
    lute(m, bp(H0, HY, *lb), bp(H0, HY, *nk)); return lh, rh
def henry(m, t, hands, **kw): return actor(m, t, HENRY, H0, HY, hands=hands, **kw)
def you(m, t, **kw): return actor(m, t, YOU, Y0, 0, wear=("ruff",), seat=.95, **kw)
def clap(t, j):
    c = abs(sin(t * 9 + j * 2.)); return ((-.3 + .3 * c, 1.5, .5), (.3 - .3 * c, 1.5, .5))
def crowd(m, t, hands=None, nod=0., expr="smile"):
    """Two courtiers and SOMERS behind. hands(t, j) gives each one's hands (j = 0, 1 courtiers, 2 SOMERS)."""
    for j, (spec, at, yaw) in enumerate(((COURT[0], O + V(-6., 0, -1.6), .5), (COURT[1], O + V(5.8, 0, -1.2), -.5))):
        actor(m, t + .3 * j, spec, at, yaw, hands=hands(t, j) if hands else None, expr=expr, nod=nod)
    actor(m, t, SOMERS, O + V(-3.2, 0, -2.4), .1, hands=hands(t, 2) if hands else None, expr=expr, nod=nod)
def tears(m, t, b):
    for d in (-1, 1):
        e = b.head + V(d * .15, .05, .28)
        for i in range(7):
            u = (t * 1.2 + i / 7 + (d > 0) * .5) % 1
            ball(m, e + V(d * .35 * u, .55 * u - 1.3 * u * u, .15 * u), .05 * (1 - .4 * u), "#5fb8ff", ink=.012, n=8, k=6)
def pop(t, t0, k=6.): return 1 + .25 * max(0, 1 - (t - t0) * k) if t >= t0 else 1.
LEG = (rot(HY) @ V(-.2, 0, 0), None, rot(HY)), (rot(HY) @ V(.3, .85, 1.05), None, rot(HY))

# 1. That night, the king plays you a song: he swings the lute up, the court claps politely.
@F.shot(0, (view(O + V(0, 2.6, 1.2), 11.5, 6, .5), view(O + V(0, 2.6, 1.2), 10.4, 6, .5)), "candle")
def night(m, t, u):
    lights(m, t); k = ease(.1, .9, t); lh, rh = lute_hold(m, t, k, 0)
    henry(m, t, (lh, rh), expr="determined", lean=.1 * k)
    crowd(m, t, clap, expr="smile")
    you(m, t, expr="surprised", hands=((-.5, 1.7, .5), (.5, 1.7, .5)))

# 2. the king plays: his hands on the lute, the notes rise
@F.shot(F.w("the"), (view(bp(H0, HY, -.2, 2.0, .4), 6.6, -.6, .6), view(bp(H0, HY, -.2, 2.0, .4), 6.0, -.6, .6)), "candle")
def strum(m, t, u):
    lights(m, t); lh, rh = lute_hold(m, t, 0, 1); lb = bp(H0, HY, -.1, 1.3, .5)
    henry(m, t, (lh, rh), expr="smile", lean=.05); notes(m, t, lb + V(-.9, .9, .2), n=5, spread=1., h=2.4)
    you(m, t, expr="smile", hands=((-.5, 1.7, .5), (.5, 1.7, .5)))

# 3. He really did write songs: Henry points at a big sheet of his song, TRUE
@F.shot(F.w("He", 2), (view(O + V(-1.6, 2.5, 1.5), 9.6, 10, .5), view(O + V(-1.6, 2.5, 1.5), 8.8, 6, .5)), "candle")
def sheetshow(m, t, u):
    lights(m, t); k = ease(F.w("He", 2), F.w("He", 2) + .4, t); sheet(m, O + V(-4.4, 2.3, 1.9), ("MY SONG", "", ""), eye3, 1.5)
    notes(m, t, O + V(-4.4, 3.3, 2.3), n=5, spread=1.2, h=2.2)
    henry(m, t, ((-.3, 2.3, 1.3 + .1 * k), (.35, 1.5, .4)), expr="smile", lean=.08 * k, turn=-.3)
    you(m, t, expr="smile", hands=((-.5, 1.7, .5), (.5, 1.7, .5)))
F.stamp(F.w("really"), F.w("songs") + .3, "TRUE", "#e0262f", (.2, .2), 1.0)

# 4. Ohhhh: close on Henry singing, head back, one hand out
@F.shot(F.w("Ohhhh"), (view(H0 + V(0, 2.9, 0), 6.4, -.9, .2), view(H0 + V(0, 2.9, 0), 5.8, -.9, .2)), "candle")
def sing(m, t, u):
    lh, rh = lute_hold(m, t, 0, 0)
    henry(m, t, ((-.2, 1.9, .6), (.95, 2.6 + .05 * sin(t * 8), .25)), expr="smile", nod=-.35)

# 5. my strong and noble LEG: he stretches his leg onto a stool and points at it
@F.shot(F.w("my"), (view(H0 + V(0, 1.6, 0), 8.6, -.6, .25), view(H0 + V(0, 1.6, 0), 8.0, -.6, .25)), "candle")
def leg(m, t, u):
    lights(m, t); lh, rh = lute_hold(m, t, 0, 0); cyl(m, bp(H0, HY, .3, 0, 1.05), .34, .85, "#8a5a2b")
    henry(m, t, (lh, (.45, 1.5, .95)), feet=LEG, expr="smile", lean=.08)

# 6. LEEEEG: extreme wide low camera; the leg held up proudly, notes fly, goblets shake, SOMERS covers his ears, a candle goes out
@F.shot(F.w("LEEEEG"), (view(H0 + V(0, .9, .6), 11, -.2, .05), view(H0 + V(0, .9, .6), 10, -.2, .05)), "candle")
def legup(m, t, u):
    lights(m, t); a = ease(F.w("LEEEEG"), F.w("LEEEEG") + .3, t); lh, rh = lute_hold(m, t, 0, 0)
    henry(m, t, (lh, (.9, 2.9, .3)), feet=LEG, expr="determined", lean=.12 * a)
    notes(m, t, H0 + V(0, 2.6, .3), n=7, spread=3.2, h=4.)
    TB = O + V(4.6, 0, 2.6); table(m, TB, 2.6, 1.4, 1.15)
    for i, (x, z) in enumerate(((-.9, .3), (.9, -.3))): goblet(m, TB + V(x + .05 * sin(t * 40), 1.15, z), .8)
    cp = TB + V(-.05, 1.15, 0)
    if t < F.w("LEEEEG") + .3: candle(m, t, cp, .5, 1.)
    else: cyl(m, cp, .07, .5, "#fff6e0", ink=.012, n=12); ball(m, cp + up * (.6 + .3 * (t - F.w("LEEEEG") - .3)), .12 + .1 * (t - F.w("LEEEEG") - .3), "#d8d8d8", ink=0, n=10, k=8)
    crowd(m, t, lambda t, j: ((-.3, 2.5, .1), (.3, 2.5, .1)) if j == 2 else ((-.4, 2.2, .3), (.4, 2.2, .3)), expr="surprised")
    you(m, t, expr="surprised", hands=((-.5, 1.7, .5), (.5, 1.7, .5)))

# 7. Your honest opinion, Henry: he leans in, smiling too much
@F.shot(F.w("Your"), (close(H0 + V(-.4, 0, 0), 5.2, -.7, .25, 2.6, 1), close(H0 + V(-.4, 0, 0), 4.6, -.7, .25, 2.6, 1)), "candle")
def lean(m, t, u):
    k = ease(F.w("Your") - .1, F.w("Your") + .5, t)
    henry(m, t, ((-.2, 1.9, .6), (.3, 1.9, .6)), lean=.35 * k, expr="smile")
    you(m, t, expr="surprised", hands=((-.5, 1.7, .5), (.5, 1.7, .5)))

# 8. There is no honest opinion: frozen smile, eyes go left (a guard), right (another guard)
@F.shot(F.w("There"), (close(Y0, 5.4, 0, .15, 2.62, .88), close(Y0, 4.8, 0, .15, 2.62, .88)), "candle")
def eyes(m, t, u):
    k = ease(F.w("There") + .4, F.w("There") + .8, t); turn = -.6 + 1.2 * k
    guard(m, t, O + V(-3.4, 0, 1.4), .4, 0, expr="determined"); guard(m, t, O + V(.6, 0, -.6), -.3, 1, expr="determined")
    you(m, t, expr="smile", turn=turn, hands=((-.5, 1.7, .5), (.5, 1.7, .5)))

# 9. You've got two seconds: a big red 2 behind you
@F.shot(F.w("You've"), (view(Y0 + V(0, 2.6, 0), 6.4, 0, .15), view(Y0 + V(0, 2.6, 0), 5.8, 0, .15)), "candle")
def two(m, t, u):
    text3(m, Y0 + V(1.5, 3.0, 0), "2", 2.0 * pop(t, F.w("Two", 2)), "#e0262f")
    you(m, t, expr="smile", hands=((-.5, 1.7, .5), (.5, 1.7, .5)))

# 10. One! A red 1 and sweat flying
@F.shot(F.w("One"), (close(Y0, 5.4, 0, .15, 2.62, .88), close(Y0, 4.8, 0, .15, 2.62, .88)), "candle")
def one(m, t, u):
    text3(m, Y0 + V(1.5, 2.6, 0), "1", 2.0 * pop(t, F.w("One")), "#e0262f")
    b = you(m, t, expr="surprised", hands=((-.5, 1.7, .5), (.5, 1.7, .5))); sweat(m, t, b)

# 11. You burst into tears: fountains from both eyes, arms wide
@F.shot(F.w("You", 2), (close(Y0, 5.2, 0, .15, 2.62, .88), close(Y0, 4.6, 0, .15, 2.62, .88)), "candle")
def cry(m, t, u):
    k = ease(F.w("You", 2), F.w("You", 2) + .3, t)
    b = you(m, t, expr="sad", bob=.08 * sin(t * 22) * k, hands=((-1.2, 2.4, .2), (1.2, 2.4, .2)))
    tears(m, t, b)

# 12. It's THAT good: Henry is touched, hand on his heart, wipes his own eye
@F.shot(F.w("It's"), (view(H0 + V(-.4, 2.4, 0), 7.2, -.5, .3), view(H0 + V(-.4, 2.4, 0), 6.4, -.5, .3)), "candle")
def touched(m, t, u):
    k = ease(F.w("It's") + .3, F.w("It's") + .9, t)
    henry(m, t, ((-.25, 1.95, .55), (.25 + .08 * sin(t * 16) * k, 2.6, .35)), expr="sad", lean=.05)
    b = you(m, t, expr="sad", hands=((-1.2, 2.4, .2), (1.2, 2.4, .2)))
    tears(m, t, b)

# 13. You nod, crying
@F.shot(F.w("You", 3), (close(Y0, 4.8, 0, .15, 2.62, .88), close(Y0, 4.4, 0, .15, 2.62, .88)), "candle")
def nodcry(m, t, u):
    b = you(m, t, expr="sad", nod=.18 * sin(t * 18), hands=((-.5, 1.7, .5), (.5, 1.7, .5)))
    tears(m, t, b)

# 14. Keep nodding: courtiers and guards nod too, all in sync
@F.shot(F.w("You", 4), (view(O + V(-.8, 2.5, 0), 10.6, 0, .5), view(O + V(-.8, 2.4, 0), 9.8, 0, .5)), "candle")
def nodall(m, t, u):
    n = .2 * sin(t * 18)
    crowd(m, t, lambda t, j: ((-.4, 1.5, .4), (.4, 1.5, .4)), nod=n, expr="smile")
    guard(m, t, O + V(-3.4, 0, 1.4), .4, 0, nod=n); guard(m, t, O + V(.6, 0, -.6), -.3, 1, nod=n)
    b = you(m, t, expr="sad", nod=n, hands=((-.5, 1.7, .5), (.5, 1.7, .5))); tears(m, t, b)

# 15. Nod all the way out: you walk backwards to the door, Henry bows, SECRET ANNE holds the door
@F.shot(F.w("You", 5), (view(O + V(-4.2, 2.2, -.4), 11.5, -34, .6), view(O + V(-4.2, 2.2, -.4), 10.2, -34, .6)), "candle")
def walkout(m, t, u):
    t0 = F.w("You", 5); n = .18 * sin(t * 18)
    if t < t0 + .15: b = you(m, t, expr="sad", nod=n)
    else: b = go(m, t, YOU, Y0 + V(0, 0, .6), DOOR + V(1.6, 0, 1.2), t0 + .15, t0 + 2.6, yaw=.3, expr="sad", nod=n, wear=("ruff",))
    tears(m, t, b)
    henry(m, t, ((-.5, 1.7, .4), (.5, 1.7, .4)), lean=.6 * ease(t0 + .2, t0 + .9, t), expr="smile")
    actor(m, t, CLEVES, O + V(-7.6, 0, -4.9), .2, drop=("gown", "panel"), hands=((-.3, 1.8, .4), (.6, 1.8, .3)), nod=n)

F.cue(F.w("king"), "piano:60"); F.cue(F.w("LEEEEG"), "crack"); F.cue(F.w("Your"), "whoosh"); F.cue(F.w("One"), "thump"); F.cue(F.w("Two", 2), "tap")
F.cue(F.w("You", 2), "squeak"); F.cue(F.w("It's"), "cheer"); F.cue(F.w("You", 4), "tap"); F.cue(F.w("You", 5), "whoosh")
F.days((0, 300), (.6, 299), (99, 299))
scene = F.scene(world)
