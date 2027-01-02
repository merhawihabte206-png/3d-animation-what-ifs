import sys; sys.path.insert(0, "stories")
from modern import *
F = MFilm("L05-baby")
B = V(0, 0, 0)                          # the bus
S = V(200, 0, 0)                        # the studio, far to the side
ME = B + V(2.6, 0, 1.4)                 # YOU, in the aisle
ME9 = B + V(2.2, 0, .9)                 # YOU, leaning in to the baby
MUMF = bus_seat(6, B)                   # MUM's feet
LAP = MUMF + V(0, 1.5, .4)              # the baby's middle, on MUM's lap
HEAD = LAP + V(.42, .1, .06)            # the baby's head
CATP = B + V(3.7, 2.6, -2.3)            # SECRET CAT, peeking over the seat back
TY = 1.15                               # table top
def world(m):
    bus(m, B); ledsign(m, B + BSIGN, "MIRA", .55)
    studio(m, S); table(m, S, w=6.6)
F.every(lambda m, t: bus_view(m, t, B))
F.clock((0, 22, "HOUR"), (99, 22, "HOUR"))

def face(m, t, p, mood, s=1.):
    """Baby's mouth and tears. p = the baby's middle."""
    p = V(*p); H = p + V(.42 * s, .1 * s, .06 * s)
    if mood == "cry":
        ball(m, H + V(0, -.1, .21) * s, (.06 * s, .075 * s, .03), "#5a1028", ink=0, n=10, k=6)
        for d in (-1, 1):
            u = (t * 1.3 + (d + 1) / 4) % 1
            ball(m, H + V(-.04 + d * .09, .05 + .6 * u - 1.2 * u * u, .24) * s, .03 * s, "#7fd4ff", ink=.01, n=8, k=6)
    else:
        Q = [H + V(x, y, z) * s for x, y, z in ((-.12, -.05, .2), (-.06, -.11, .22), (.06, -.11, .22), (.12, -.05, .2))]
        for a, b in zip(Q, Q[1:]): rod(m, a, b, .02, "#251533", ink=0, n=6)

def lap_baby(m, t, mood="smile", bob=0.):
    p = LAP + up * bob
    baby(m, p, 1.); face(m, t, p, mood)
    return p

def mum(m, t, expr="neutral", hands=None, bob=0., turn=0., nod=0.):
    hs = hands or ((-.4, 1.5 + bob, .5), (.4, 1.5 + bob, .5))
    return actor(m, t, MUM, MUMF, 0, hands=hs, expr=expr, turn=turn, nod=nod, seat=1.15)

RIDERS = [(LADY[0], 0, "surprised"), (TEEN[0], 2, "neutral"), (BIGGUY, 4, "determined"), (LADY[1], 8, "smile")]
def riders(m, t, clap=0., nod=0., expr=None):
    for i, (spec, seat, ex) in enumerate(RIDERS):
        a = .5 + .5 * sin(t * 11 + i * 1.3)
        hs = ((lerp(-.45, -.3 + .25 * a, clap), lerp(1.35, 1.7, clap), lerp(.45, .5, clap)),
              (lerp(.45, .3 - .25 * a, clap), lerp(1.35, 1.7, clap), lerp(.45, .5, clap)))
        actor(m, t, spec, bus_seat(seat, B), 0, seat=1.15, hands=hs, expr=expr or ex, nod=nod, turn=.15 * sin(t * 2 + i))

def baby_front(m, t, x, mood="smile"):
    """A baby lying on the table with the face turned to us."""
    p = S + V(x, TY + .26, -.1); ball(m, p, (.3, .26, .5), "#ffffff"); H = p + V(0, .12, .4)
    ball(m, H, .22, "#ffd9b8")
    for d in (-1, 1): ball(m, H + V(d * .08, .03, .2), .03, "#251533", ink=0, n=8, k=6)
    if mood == "cry": ball(m, H + V(0, -.1, .2), (.06, .075, .03), "#5a1028", ink=0, n=10, k=6)
    else:
        for d in (-1, 1): rod(m, H + V(d * .06, -.1, .2), H + V(d * .12, -.05, .19), .02, "#251533", ink=0, n=6)
def babies(m, t, mood="smile"):
    for x in (-2.2, 2.2): baby_front(m, t, x, mood)

def tone(m, t, t0, pts, col="#ffd23c"):
    """Gold balls that draw on one after another along a tone curve (pts are studio-relative)."""
    for i, p in enumerate(pts):
        k = sat((t - t0 - .08 * i) / .12)
        if k > 0: ball(m, S + V(*p), .11 * k, col, ink=.015, n=12, k=8)
FRENCH_UP = [(-3.4 + .4 * i, 2.6 + .2 * i, .3) for i in range(7)]
GERMAN_DOWN = [(1.1 + .4 * i, 3.8 - .2 * i, .3) for i in range(7)]

# 1. MUM bounces the baby at the back of the bus; YOU in the aisle; the cat peeks.
@F.shot(0, (view(ME + V(0, 2.3, 0), 10, 14, .3), view(MUMF + V(0, 2.4, 0), 8, -8, .3)), "sunny")
def start(m, t, u):
    bo = .08 * abs(sin(t * 7))
    cat(m, t, CATP, .2, "peek", e="smug", s=.9)
    mum(m, t, "neutral", bob=bo)
    lap_baby(m, t, "smile", bo)
    you(m, t, ME, .15, expr="neutral", turn=.35, hands=((-.5, 1.4, .1), (.5, 1.4, .1)), bob=.02 * sin(t * 6))

# 2. He's crying. MUM shushes him, worried.
@F.shot(F.w("He's"), (view(LAP + V(.3, .45, 0), 4.0, -8, .1), view(LAP + V(.3, .45, 0), 3.4, -4, .1)), "sunny")
def crying(m, t, u):
    bo = .05 * abs(sin(t * 9))
    lap_baby(m, t, "cry", bo)
    mum(m, t, "sad", bob=bo, hands=((-.4, 1.5 + bo, .5), (.25, 2.45, .55)))

# 3. YOU squints and listens, power sparks.
@F.shot(F.w("with"), (close(ME, 4, 10, .1, 2.6, .88), close(ME, 3.5, 6, .1, 2.6, .88)), "sunny")
def listen(m, t, u):
    you(m, t, ME, .15, expr="surprised", turn=.35, hands=((-.5, 1.4, .1), (.42, 2.5, -.05)))

# 4. YOU turns to us, finger up.
@F.shot(F.w("That's"), (close(ME, 4.6, 0, .1, 2.6, .88), close(ME, 4.1, -5, .1, 2.6, .88)), "sunny")
def real(m, t, u):
    k = ease(F.w("That's"), F.w("That's") + .3, t)
    you(m, t, ME, .1, expr="determined", turn=.35 * (1 - k), hands=((-.5, 1.4, .1), (.45, 2.6 + .7 * k, .15)))
F.stamp(F.w("real") - .05, F.w("real") + .75, "REAL SCIENCE", "#ffd21f", (.5, .13), .8)

# 5. The studio: a scientist with headphones and a mic, two babies on a table.
@F.shot(F.w("Scientists"), (view(S + V(0, 2.0, 0), 7.2, 0, .6), view(S + V(0, 2.1, 0), 6.2, 0, .6)), "noon")
def scientists(m, t, u):
    mic(m, S + V(0, TY, .3))
    babies(m, t)
    actor(m, t, SCIENTIST, S + V(0, 0, -1.5), 0, hands=((-.45, 1.55 + .05 * sin(t * 5), .6), (.5, 1.6, .7)), expr="smile", wear=("headphones",), turn=.2 * sin(t * 1.5))

# 6. Left baby: FRENCH, the tone goes UP.
@F.shot(F.w("and", 2), (view(S + V(-2.2, 1.9, 0), 3.8, -6, .4), view(S + V(-2.2, 2.0, 0), 3.5, -4, .4)), "noon")
def french(m, t, u):
    baby_front(m, t, -2.2)
    sign(m, S + V(-2.2, 2.45, 0), "FRENCH", .5, "#2f7fb8")
    tone(m, t, F.w("French"), FRENCH_UP)

# 7. Right baby: GERMAN, the tone goes DOWN.
@F.shot(F.w("German"), (view(S + V(2.2, 1.9, 0), 3.8, 6, .4), view(S + V(2.2, 2.0, 0), 3.5, 4, .4)), "noon")
def german(m, t, u):
    baby_front(m, t, 2.2)
    sign(m, S + V(2.2, 2.45, 0), "GERMAN", .5, "#e8483f")
    tone(m, t, F.w("German"), GERMAN_DOWN)

# 8. Both babies, both curves, the scientist points at both.
@F.shot(F.w("different"), (view(S + V(0, 2.2, 0), 6.5, 0, .5), view(S + V(0, 2.3, 0), 6.0, 0, .5)), "noon")
def both(m, t, u):
    babies(m, t)
    sign(m, S + V(-2.2, 2.05, 0), "FRENCH", .34, "#2f7fb8")
    sign(m, S + V(2.2, 2.05, 0), "GERMAN", .34, "#e8483f")
    tone(m, t, F.w("different"), FRENCH_UP)
    tone(m, t, F.w("different"), GERMAN_DOWN)
    actor(m, t, SCIENTIST, S + V(0, 0, -1.5), 0, hands=((-1.2, 1.7 + .05 * sin(t * 6), .7), (1.2, 1.7 + .05 * sin(t * 6), .7)), expr="determined", wear=("headphones",), turn=-.2 * sin(t * 2))

# 9. YOU bends down to the baby, sparks.
@F.shot(F.w("So"), (view(B + V(2.9, 2.0, 0), 7.5, 12, .2), view(B + V(3.1, 2.0, 0), 6., 6, .2)), "sunny")
def so(m, t, u):
    k = ease(F.w("So"), F.w("So") + .6, t)
    b = you(m, t, ME9, .6, expr="smile", turn=.3, lean=.35 * k, hands=((-.5, 1.4, .1), (.45, 1.25, .7)))
    power(m, t, b, k, r=1.1)
    lap_baby(m, t, "cry")
    mum(m, t, "sad")

# 10. Face to face; the baby waves one bare foot.
@F.shot(F.w("He's", 2), (view(B + V(3.0, 1.9, 0), 6, 4, .2), view(B + V(3.0, 1.9, 0), 5.2, 0, .2)), "sunny")
def waves(m, t, u):
    you(m, t, ME9, .6, expr="surprised", lean=.45, turn=.5, hands=((-.5, 1.4, .1), (.45, 1.25, .7)))
    p = lap_baby(m, t, "smile")
    ball(m, p + V(-.55, .12 + .1 * sin(t * 10), .05), .11, "#ffd9b8", ink=.02, n=12, k=8)
    mum(m, t, "smile")

# 11. Extreme close: a bubble with the sock in it; the bubble shakes on SOCK.
@F.shot(F.w("my"), (view(HEAD + V(.1, .35, 0), 2.4, -8, .1), view(HEAD + V(.1, .35, 0), 2.2, -4, .1)), "sunny")
def bubble_sock(m, t, u):
    shake = .05 * sin(t * 42) * (t > F.w("SOCK"))
    lap_baby(m, t, "smile")
    q = HEAD + V(shake + .45, .72, .15)
    bubble(m, q, "", .4, tail=0, w=1.5, hh=.9)
    sock(m, q + V(0, -.07, .25), .5, eye3, "#4aa8ff")
F.cue(F.w("my"), "pop")

# 12. Everybody on the bus looks under the seats at once.
@F.shot(F.w("Where"), (view(B + V(0, 1.6, -1), 11, 0, .3), view(B + V(0, 1.5, -1), 10, 6, .3)), "sunny")
def under(m, t, u):
    k = ease(F.w("Where"), F.w("Where") + .35, t)
    riders(m, t, nod=.6 * k)
    mum(m, t, "sad", turn=.2 * k, nod=.6 * k)
    lap_baby(m, t, "smile")

# 13. YOU holds up the tiny sock like a trophy.
@F.shot(F.w("You"), (close(ME, 4.2, 6, .1, 2.6, .88), close(ME, 3.8, -4, .1, 2.6, .88)), "sunny")
def trophy(m, t, u):
    k = ease(F.w("You"), F.w("You") + .3, t)
    b = you(m, t, ME, .1, expr="smile", hands=((-.45, 1.4, .1), (.35 * (1 - k) + .6 * k, 2.4 + .5 * k, .2)))
    sock(m, b.hand[1] + V(0, -.15, 0), .5, eye3, "#4aa8ff")
    for j in range(3): stars(m, t, b.hand[1] + up * .35, n=8, r=.8, t0=F.w("You") + .25 + .6 * j, dur=.8)
F.cue(F.w("You"), "tap")

# 14. Quiet, smiling baby, sock on the foot; hearts.
@F.shot(F.w("He", 2), (view(LAP + V(.2, .55, 0), 3.6, -6, .1), view(LAP + V(.2, .55, 0), 3.1, -3, .1)), "sunny")
def smile(m, t, u):
    lap_baby(m, t, "smile")
    sock(m, LAP + V(-.6, .12, .1), .32, eye3, "#4aa8ff")
    for i in range(3): u = (t * .6 + i / 3) % 1; heart(m, LAP + V(1.2 + .25 * sin(i * 2), .1 + 1.6 * u, .5), .9 * sin(pi * u) + .05)
    mum(m, t, "smile")

# 15. The whole bus claps; the cat peeks; confetti.
@F.shot(F.w("The", 4), (view(B + V(0, 2.8, -1), 12, 0, .3), view(B + V(0, 2.8, -1), 11, -4, .3)), "sunny")
def clap(m, t, u):
    a = .5 + .5 * sin(t * 11)
    riders(m, t, clap=1., expr="smile")
    mum(m, t, "smile")
    lap_baby(m, t, "smile", bob=.05 * abs(sin(t * 9)))
    you(m, t, ME, .1, expr="smile", hands=((-.3 + .25 * a, 1.7, .5), (.3 - .25 * a, 1.7, .5)))
    cat(m, t, CATP, .2, "peek", e="smug", s=.9)
    confetti(m, t, B + V(0, 6.5, -.5), F.w("The", 4) + .05, n=70, r=4.)
F.cue(F.w("The", 4), "cheer")

# 16. YOU bows, then points up at the sign.
@F.shot(F.w("And", 4), (view(ME + V(0, 1.8, 0), 7.5, 0, .2), view(ME + V(0, 1.9, 0), 7.0, 0, .2)), "sunny")
def bow(m, t, u):
    t0 = F.w("And", 4); k = sat((t - t0) / .22); p = sat((t - t0 - .22) / .18)
    you(m, t, ME, .1, expr="smile", lean=.55 * sin(pi * k) * (1 - p), hands=((-.5, 1.4, .1), (.3 + .1 * p, 2.3 + 1. * p, .15)))

# 17. Close on the sign MIRA; YOU looks up at it; red arrow.
@F.shot(F.w("that"), (view(B + V(1.0, 3.0, -2.2), 13, 0, -1.0), view(B + V(1.0, 3.2, -2.2), 12.5, 0, -1.1)), "sunny")
def look_up(m, t, u):
    you(m, t, ME, .1, expr="surprised", turn=0, nod=-.3, hands=((-.5, 1.4, .1), (.5, 1.4, .1)))
    red_arrow(m, t, B + BSIGN + up * .45, 1.)
F.cue(F.w("that"), "chime")

# 18. The sign and a tile "1" beside it.
@F.shot(F.w("That's", 2), (view(B + V(.9, 5.75, -2.2), 4.2, 0, -1.75), view(B + V(.9, 5.75, -2.2), 3.9, 0, -1.6)), "sunny")
def tile(m, t, u):
    sign(m, B + V(2.1, 5.4, -2.0), "1", .75, "#e8483f")
F.stamp(F.w("That's", 2) + .1, F.w("I") - .05, "WORD 1", "#ffd21f", (.2, .2), .8)

# 19. Close on YOU: zips the mouth, shrugs, smiles.
@F.shot(F.w("I"), (close(ME, 4.0, 8, .1, 2.6, .88), close(ME, 3.6, 3, .1, 2.6, .88)), "sunny")
def zip_(m, t, u):
    t0 = F.w("I"); z = ease(t0, t0 + .5, t); sh = ease(t0 + .55, t0 + .9, t)
    you(m, t, ME, .1, expr="smile", hands=((-.45 - .35 * sh, 1.45 + .35 * sh, .1), (lerp(.35, -.35, z), 2.45, .45)), bob=.02 * sin(t * 6))
F.cue(F.w("I"), "click")

scene = F.scene(world)
