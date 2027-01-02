import sys; sys.path.insert(0, "stories")
from modern import *
F = MFilm("L16-tag"); H = V(0, 0, 0)
ME = H + V(-.6, 0, 1.2)                      # YOU standing in the room (as in L01)
YD = H + V(3.0, 0, -3.9)                     # YOU at the door, in profile (faces +x)
DOG = H + V(1.9, 0, 1.3)                     # DOG by the rug (as in L01)
SUIT_D = H + HDOOR + V(0, 0, .5)             # SUIT in the doorway
CEN = H + V(.3, 0, 1.2)                      # centre of the half circle on the rug
YOU_S, SUIT_S, DOG_S = CEN + V(-2.1, 0, -1.16), CEN + V(2.1, 0, -1.16), CEN + V(0, 0, -2.4)   # sit at the arc; x spread 4.2
BOX_A, BOX_B = H + V(-.4, 0, 1.9), H + V(1.0, 0, 1.9)                               # open dumpling boxes
CAT_BACK = H + HSOFA + V(-1.9, 2.15, -.68)   # CAT on the sofa back (her feet on its top edge)
SOFA_BACK_END = H + HSOFA + V(.9, 2.15, -.68)
LAMP = H + V(2.75, 5.0, -3.5)                # top of the lamp shade: the crow
PLANT = H + V(7.9, 0, -3.6)                 # the far-right plant, the cat peeks from behind it
FIND = F.w("find")

def dopen(t): return ease(F.w("open") - .05, F.w("open") + .5, t) * (1 - ease(F.w("Click") - .3, F.w("Click") + .4, t))   # the door closes on the end card
def knob(t): return H + HDOOR + V(1.3, 0, .1) + rot(dopen(t) * 1.9) @ V(-2.35, 2.05, .2)

def plant(m, p):
    p = V(*p); solid(m, p, [.01, .34, .45, .4], [0, 0, .7, .7], "#e07f5a")
    [ball(m, p + V(.55 * sin(i * 2.4), 1.35 + .33 * i, .2 * cos(i * 2)), (.5, .2, .3), "#3f8f4a", roll(.8 * sin(i * 2.4)), .018, 12, 8) for i in range(6)]
def every(m, t):
    frontdoor(m, t, H, dopen(t))
F.every(every)                                # the front door, in every shot
def world(m): home(m, H)

def gaze(t, keys, v0=0.):
    """Head turn that steps to each (time, value) in keys, a quarter second per step."""
    v = v0
    for t0, val in keys: v = v + (val - v) * ease(t0, t0 + .25, t)
    return v

def pigeons(m, t, b, peck=True):
    """Four pigeons: one on the head, two on the shoulders and arms, one pecking the shades."""
    bird(m, t, b.top + V(0, -.05, 0), .2, "pigeon", s=.8, seed=1, e="squint")
    bird(m, t, b.head + V(-.62, -.62, 0), -.4, "pigeon", s=.8, seed=2)
    bird(m, t, b.head + V(.7, -.9, 0), .5, "pigeon", s=.8, seed=3, hop=.05 * abs(sin(t * 5)))
    bird(m, t, b.head + V(-.78, -.18, .12), .9, "pigeon", s=.8, seed=4, peck=(.5 + .5 * sin(t * 9)) if peck else 0.)

def cush(m, p): cushion(m, p, .9, "#8d1f38")

def feathers(m, b):
    [ball(m, b.head + V(x, y, z), (.1, .04, .06), "#e8e2d8", ink=.01, n=10, k=7) for x, y, z in ((.5, .55, .1), (-.55, .45, .2), (.1, .7, -.1))]

# 1. YOU open the door. The dog and the cat watch from the room (the cat on the sofa back).
@F.shot(0, (view(H + V(2.6, 2.2, -2.0), 9.4, 25, .3), view(H + V(2.6, 2.2, -2.0), 8.6, 22, .3)), "gold")
def s01(m, t, u):
    kk = ease(F.w("open") - .1, F.w("open") + .3, t)
    you(m, t, YD, 1.57, expr="surprised" if t > F.w("open") else "neutral", turn=-.2,
        hands=((-.4, 1.5, .3), tuple(lerp(V(.26, 2.05, 1.45), V(.5, 1.2, .7), kk))))
    dog(m, t, DOG, -.5, "sit", "wide", ears=.2, wag=.3, turn=-.3)
    cat(m, t, CAT_BACK, 0, "sit", "smug", turn=.2 * sin(t * 1.3))

# 2. It's: the gray suit stands stiff in the doorway, covered in pigeons.
@F.shot(F.w("It's"), (view(SUIT_D + V(0, 2.6, 0), 8.4, -6, .2), view(SUIT_D + V(0, 2.6, 0), 7.0, -4, .2)), "gold")
def s02(m, t, u):
    b = actor(m, t, SUIT, SUIT_D, 0, expr="determined", hands=((-.7, 1.1, .15), (.7, 1.1, .15)))
    pigeons(m, t, b)

# 3. He's covered in pigeons: close on the suit, one pigeon pecks his shades.
@F.shot(F.w("He's"), (close(SUIT_D, 5.0, -5, .1, 3.0, .88), close(SUIT_D, 4.6, -3, .1, 3.0, .88)), "gold")
def s03(m, t, u):
    b = actor(m, t, SUIT, SUIT_D, 0, expr="determined", hands=((-.7, 1.1, .15), (.7, 1.1, .15)), turn=.1 * sin(t * 2))
    pigeons(m, t, b); feathers(m, b)

# 4. You forgot your dumplings: he holds out a tower of boxes, out of breath, two wobble.
@F.shot(F.w("You", 2), (view(SUIT_D + V(0, 2.4, 1.0), 10.5, -10, .2), view(SUIT_D + V(0, 2.4, 1.0), 9.6, -8, .2)), "gold")
def s04(m, t, u):
    tower = SUIT_D + V(0, .95, 1.2)
    b = actor(m, t, SUIT, SUIT_D, 0, expr="determined", lean=.08, grab=(tower + V(-.6, .7, 0), tower + V(.6, .7, 0)), turn=.1 * sin(t * 3))
    pigeons(m, t, b)
    boxstack(m, tower, 18, .38, 3, t=t)

# 5. There were nineteen boxes: close on YOU, counting with one finger, eyes going up.
@F.shot(F.w("There"), (close(ME, 4, 10, .1, 2.6, .88), close(ME, 3.8, 8, .1, 2.6, .88)), "gold")
def s05(m, t, u):
    you(m, t, ME, .2, expr="neutral", nod=-.15, turn=.25 * sin(t * 3), hands=((-.5, 1.4, .2), (.3, 2.9 + .35 * abs(sin(t * 6)), .9)))

# 6. There are eighteen now: close on the suit, cheeks full, a dumpling in his hand, frozen.
@F.shot(F.w("There", 2), (close(SUIT_D, 4.6, -6, .1, 2.9, .88), close(SUIT_D, 4.4, -4, .1, 2.9, .88)), "gold")
def s06(m, t, u):
    b = actor(m, t, SUIT, SUIT_D, 0, expr="surprised", talk=False, wear=("bulgeL", "bulgeR"), hands=((-.5, 1.4, .2), (.25, 2.35, .7)))
    dumpling(m, b.hand[1] + V(0, 0, .1), .55)
    pigeons(m, t, b)

# 7. Nobody says anything: a wide, silent picture. Only eyes and heads move.
@F.shot(F.w("Nobody"), (view(H + V(2.2, 2.6, -.9), 10.5, -4, .2), view(H + V(2.4, 2.6, -.9), 9.6, -3, .2)), "gold")
def s07(m, t, u):
    g = gaze(t, [(F.w("Nobody") + .3, 1.0), (F.w("Nobody") + 1.3, -.3), (F.w("Nobody") + 2.1, .7)])
    you(m, t, ME, .1, expr="neutral", turn=g * .7, hands=((-.5, 1.4, .2), (.5, 1.4, .2)))
    dog(m, t, DOG, -.3, "sit", "normal", turn=g * .6, ears=-.2, wag=0)
    b = actor(m, t, SUIT, SUIT_D, 0, expr="determined", turn=-.6 + .5 * g, hands=((-.7, 1.1, .15), (.7, 1.1, .15)))
    pigeons(m, t, b)
    cat(m, t, CAT_BACK, 0, "sit", "smug", turn=g * .5)
    bird(m, t, LAMP, -.3, "crow", s=1.3, e="normal", turn=g * .3)

# 8. So everybody eats: all sit on the rug round the open boxes, steam rising. Slow push in.
@F.shot(F.w("So"), (view(H + V(.3, 2.1, .9), 6.1, 0, .3), view(H + V(.3, 2.1, .9), 5.4, 0, .3)), "gold")
def s08(m, t, u):
    you(m, t, YOU_S + V(0, -1.45, 0), .6, expr="neutral", hands=((-.35, 1.0, 1.0), (.35, 1.0, 1.0)))
    dog(m, t, DOG_S, 0, "sit", "normal", ears=.1, wag=.4)
    b = actor(m, t, SUIT, SUIT_S + V(0, -1.45, 0), -.6, expr="determined", hands=((-.45, 1.1, .9), (.45, 1.1, .9)))
    pigeons(m, t, b)
    for p in (BOX_A, BOX_B): dumplingbox(m, p, 1., open=True); steam(m, t, p + V(0, 1.1, 0), 4, 1.)

# 9. The dog: a dumpling flies into his mouth, happy, tail going.
@F.shot(F.w("The", 2), (close(DOG_S, 4.2, -8, .0, 1.75, .88), close(DOG_S, 4.0, -6, .0, 1.75, .88)), "gold")
def s09(m, t, u):
    q = dog(m, t, DOG_S, -.1, "sit", "happy", ears=.4, wag=.9, tongue=True, nod=.05 * sin(t * 14))
    t0, t1 = F.w("The", 2) + .1, F.w("The", 2) + .7; k = sat((t - t0) / (t1 - t0))
    if k < 1: dumpling(m, lerp(BOX_A + V(0, 1.0, -1.0), q.mouth, k) + up * .9 * sin(pi * k) * (1 - k) * 2, .7)
    for p in (BOX_A, BOX_B): dumplingbox(m, p, 1., open=True)

# 10. The suit: shades pushed up on his forehead, and he smiles for the first time.
@F.shot(F.w("The", 3), (close(SUIT_S, 4.4, -6, .1, 2.2, .88), close(SUIT_S, 4.0, -4, .1, 2.2, .88)), "gold")
def s10(m, t, u):
    b = actor(m, t, SUIT, SUIT_S + V(0, -1.45, 0), -.3, expr="smile" if t > F.w("suit", 2) + .1 else "neutral", drop=("shades",),
              hands=((-.45, 1.1, .9), (.45, 1.1, .9)))
    glasses3(m, b.head + V(0, .2, .36), .8)
    pigeons(m, t, b)

# 11. Even the crow: a close shot of the crow on the suit's shoulder, a dumpling in its beak.
@F.shot(F.w("Even"), (view(SUIT_S + V(.3, 1.8, .3), 4.4, -8, .1), view(SUIT_S + V(.3, 1.8, .3), 4.0, -6, .1)), "gold")
def s11(m, t, u):
    b = actor(m, t, SUIT, SUIT_S + V(0, -1.45, 0), -.3, expr="smile", drop=("shades",), hands=((-.45, 1.1, .9), (.45, 1.1, .9)))
    glasses3(m, b.head + V(0, .2, .36), .8)
    q = bird(m, t, b.head + V(.62, -.62, 0), .5, "crow", s=1.3, e="happy", talk=True, seed=5)
    dumpling(m, q.mouth + V(0, -.1, .15), .6)
    pigeons(m, t, b, peck=False)

# 12. And: everybody laughs in a warm wide shot, a few hearts, the window glows.
@F.shot(F.w("And"), (view(H + V(-1.3, 2.1, .6), 8.4, 0, .3), view(H + V(-1.3, 2.1, .6), 7.8, 0, .3)), "gold")
def s12(m, t, u):
    bob = .04 * abs(sin(t * 7))
    you(m, t, YOU_S + V(0, -1.45 + bob, 0), .6, expr="smile", bob=.03 * abs(sin(t * 8)), hands=((-.35, 1.0, 1.0), (.35, 1.0, 1.0)))
    dog(m, t, DOG_S, 0, "sit", "happy", ears=.4, wag=1, hop=.1 * abs(sin(t * 7)))
    b = actor(m, t, SUIT, SUIT_S + V(0, -1.45 + bob, 0), -.6, expr="smile", drop=("shades",), hands=((-.45, 1.1, .9), (.45, 1.1, .9)))
    glasses3(m, b.head + V(0, .2, .36), .8)
    bird(m, t, b.head + V(.62, -.62, 0), .5, "crow", s=1.3, e="happy", seed=5)
    pigeons(m, t, b, peck=False)
    hearts(m, t, H + V(0, 3.6, .4), 4)
    for p in (BOX_A, BOX_B): dumplingbox(m, p, 1., open=True); steam(m, t, p + V(0, 1.1, 0), 4, 1.)
    m.box(H + HWIN + V(0, 3.5, .25), (3.2, 3.8, .05), C("#fff3b0", True))

# 13. Oh: the camera slides to the sofa. The cat alone on the sofa back, paw under her chin.
@F.shot(F.w("Oh"), [(F.w("Oh"), view(H + V(.5, 2.6, -.5), 11, 0, .3)), (F.w("Oh") + 1.2, view(CAT_BACK + V(.6, 1.3, 0), 6.2, -4, .2)), (F.w("Oh") + 2.4, view(CAT_BACK + V(.6, 1.35, 0), 5.6, -3, .2))], "gold")
def s13(m, t, u):
    cat(m, t, CAT_BACK, 0, "sit", "smug", talk=True, wave=.35 + .05 * sin(t * 2))

# 14. Every single one: the cat walks along the sofa back, ducks behind it, only the tail sticks out.
@F.shot(F.w("Every", 2), (view(H + HSOFA + V(0, 2.4, -.6), 9, -4, .2), view(H + HSOFA + V(.6, 2.4, -.6), 8.4, -2, .2)), "gold")
def s14(m, t, u):
    T0, D0 = F.w("Every", 2) + .05, F.w("Every", 2) + .7; k = ease(D0, D0 + .4, t)
    if t < D0: catwalk(m, t, CAT_BACK, SOFA_BACK_END, T0, D0, talk=True, end="peek")
    elif t < D0 + .4: cat(m, t, SOFA_BACK_END + V(0, -1.2 * k, -.45 * k), 0, "peek", talk=True)
    base = H + HSOFA + V(.9, 2.05, -1.1)
    if t >= D0 + .3:
        w = sin(t * 8) * .1
        tube(m, [base, base + V(.15 + w, .45, 0), base + V(.25 + w, .85, 0), base + V(.05, 1.1, 0)], [.11, .1, .08, .06], "#2e2940", .02, 10)

# 15. Click: the room, the cat's place empty. On "find" her ears and eyes rise very slowly behind the plant.
@F.shot(F.w("Click"), (view(H + V(3.2, 2.5, -1.0), 17, -3, .2), view(H + V(3.4, 2.5, -1.0), 16, -2, .2)), "gold")
def s15(m, t, u):
    rise = ease(FIND, FIND + 2.6, t); duck = ease(F.length - .7, F.length - .3, t)
    plant(m, PLANT)
    if t > FIND - .1: cat(m, t, PLANT + V(0, 1.9 + .7 * rise - 1.6 * duck, -.4), -.2, "peek", talk=False, e="smug")

scene = F.scene(world)
