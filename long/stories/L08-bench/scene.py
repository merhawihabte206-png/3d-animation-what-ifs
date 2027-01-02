import sys; sys.path.insert(0, "stories")
from modern import *
F = MFilm("L08-bench")
P = V(0, 0, 0)                                   # the park
ST = V(150, 0, 0)                                # the studio for the globe
EL = P + V(-.8, 0, -1.05)                        # ELDER on the bench (seat 1)
YO = P + V(.9, 0, -1.05)                         # YOU's place on the bench
MID = P + V(.05, 0, -1.05)                       # between them
HAND = P + V(.05, 1.25, -.95)                    # the two hands meet here
BOXGS = P + V(2.5, .3, 1.4)                      # where the boxes go down: at YOU's feet
GC = ST + V(0, 2.4, 0)                           # globe centre
LIGHTS = [GC + V(2.5 * cos(i * 2 * pi / 14), 2.5 * sin(i * 2 * pi / 14), .2) for i in range(14)] + \
         [GC + V(3.3 * cos(i * 2 * pi / 16 + .2), 3.3 * sin(i * 2 * pi / 16 + .2), -.3) for i in range(16)]
OFF = [9.45 + .12 * i for i in range(len(LIGHTS) - 1)]   # the lights go out one after another; the last one stays on
Q0 = P + V(2.3, 0, .9)                           # YOU steps in here with the boxes

def boxes(m, p): box(m, p, (1.0, .6, .6), "#c9975b")

def world(m):
    park(m, P)
    studio(m, ST, "#27406e", "#1b2c50")

F.every(lambda m, t: boxes(m, BOXGS) if t >= 16.95 else None)   # the boxes, down on the path

F.clock((0, 15, "HOUR"), (F.w("Best", 1), 14, "HOUR"), (99, 14, "HOUR"))
F.tag(F.w("Boa"), F.w("language"), "BOA SENIOR")

# 1. Four o'clock. Wide park, long shadows. YOU walks in from the left with boxes.
@F.shot(0, (view(P + V(-1.5, 1.2, -1.0), 10.6, 0, .2), view(P + V(-1.5, 1.2, -1.0), 9.8, 0, .2)), "gold")
def wide(m, t, u):
    q = go(m, t, YOU, P + V(-11, 0, 1.6), P + V(-5, 0, 1.6), 0, 2.3, hands=((-.5, 1.45, .5), (.5, 1.45, .5)), turn=.15)
    boxes(m, mid(q.hand[-1], q.hand[1]) - up * .3)
    actor(m, t, ELDER, EL, 0, seat=1.0, expr="smile", turn=-.2 + .1 * sin(t * .9), hands=((-.6, 1.2 + .1 * sin(t * 2), .5), (.6, 1.3, .3)))
    for x, z, k in ((-1.6, -.2, "sparrow"), (.6, .3, "pigeon")): bird(m, t, P + V(x + .1 * sin(t), 0, z), .6 * u, k, peck=.3 + .3 * sin(t * 6), seed=x)

# 2. An old woman on the bench, talking to the birds.
@F.shot(F.w("An"), (view(EL + V(.3, 1.3, .2), 9.5, 10, .5), view(EL + V(.3, 1.4, .2), 8.5, 6, .5)), "gold")
def talk_birds(m, t, u):
    b = actor(m, t, ELDER, EL, 0, seat=1.0, expr="smile", turn=-.2, hands=((-.7, 1.35 + .25 * sin(t * 4), .6), (.6 + .15 * sin(t * 3), 1.6 + .2 * sin(t * 4 + 1), .55)), nod=.04 * sin(t * 2.6))
    bird(m, t, EL + V(-.7, 0, .7), 0, "pigeon", peck=.5 + .5 * sin(t * 7), seed=1, turn=.3)
    bird(m, t, EL + V(.5, 0, .9), .4, "sparrow", s=.7, peck=.5 + .5 * sin(t * 9 + 2), seed=2, hop=.1 * abs(sin(t * 3)))
    bird(m, t, EL + V(-1.3, 0, .1), .2, "sparrow", s=.7, peck=.5 + .5 * sin(t * 8 + 4), seed=3)
    bird(m, t, P + V(.25, 2.0, -1.95), 0, "pigeon", s=.8, peck=.3 * sin(t * 2.3) ** 2, seed=4)

# 3. She turns to a sparrow on her hand.
@F.shot(F.w("to"), (close(EL, 3.9, 6, .1, 2.9, .88), close(EL, 3.5, 2, .1, 2.9, .88)), "gold")
def sparrow_hand(m, t, u):
    k = ease(F.w("to"), F.w("to") + .8, t)
    b = actor(m, t, ELDER, EL, 0, seat=1.0, expr="smile", turn=.45 * k, hands=((-.6, 1.3, .3), (.75, 1.45, .7)), nod=.08 * k)
    bird(m, t, b.hand[1] - up * .05, -.3, "sparrow", s=.5, peck=.3 * sin(t * 9) ** 2, seed=5, turn=-.6)

# 4. YOU stands at a distance, takes it in.
@F.shot(F.w("This"), (view(P + V(-2.6, 1.4, -.5), 12, 0, .8), view(P + V(-2.6, 1.45, -.5), 11, 0, .8)), "gold")
def stands(m, t, u):
    b = actor(m, t, YOU, P + V(-5, 0, 1.6), 0, expr="neutral", turn=.3 * ease(F.w("This"), F.w("This") + .7, t), hands=((-.5, 1.45, .5), (.5, 1.45, .5)), nod=.05 * sin(t * 1.5))
    boxes(m, mid(b.hand[-1], b.hand[1]) - up * .3)
    actor(m, t, ELDER, EL, 0, seat=1.0, expr="smile", turn=-.2, hands=((-.6, 1.2, .3), (.6, 1.3, .3)))

# 5. Her portrait. Soft light, slow push in.
@F.shot(F.w("Her"), (close(EL, 4.6, -8, .1, 2.9, .88), close(EL, 3.7, -5, .1, 2.9, .88)), "gold")
def portrait(m, t, u):
    actor(m, t, ELDER, EL, 0, seat=1.0, expr="smile", turn=-.3 + .2 * u, hands=((-.6, 1.3 + .2 * sin(t * 3), .5), (.7, 1.35, .5)), nod=.06 * sin(t * 2))

# 6. The studio. Many little lights around the globe; they go out one after another until ONE is left.
@F.shot(F.w("She"), (view(GC, 8.5, 12, .3), view(GC, 7.8, 8, .3)), "gold")
def lights(m, t, u):
    globe(m, t, GC, 1.2)
    for i, p in enumerate(LIGHTS):
        on = t < OFF[i] if i < len(OFF) else True
        ball(m, p, .17, C("#ffd23c", True) if on else C("#3b3f5c"), ink=.01, n=12, k=8)

# 7. The last light, close, warm. It lands beside ELDER's head.
@F.shot(F.w("who"), (close(EL, 3.6, 12, .1, 2.9, .88), close(EL, 3.3, 9, .1, 2.9, .88)), "gold")
def last_light(m, t, u):
    k = ease(F.w("who") + .1, F.w("who") + .9, t)
    p = lerp(P + V(-2.6, 4.2, -.4), P + V(-1.45, 2.45, -.6), k)
    ball(m, p, .2, C("#ffd23c", True), ink=.01, n=14, k=10)
    actor(m, t, ELDER, EL, 0, seat=1.0, expr="smile", turn=-.25 * k, hands=((-.6, 1.3, .3), (.6, 1.3, .3)))
F.cue(F.w("who"), "chime")

# 8. Wide from far: ELDER alone on the long empty bench. A leaf falls. SECRET CAT in the grass.
@F.shot(F.w("And"), (view(P + V(-.4, 1.2, -1.0), 10.6, 0, .2), view(P + V(-.4, 1.2, -1.0), 9.8, 0, .2)), "gold")
def alone(m, t, u):
    actor(m, t, ELDER, EL, 0, seat=1.0, expr="neutral", turn=.2 * sin(t * .7), hands=((-.6, 1.25, .3), (.6, 1.25, .3)))
    v = (t - F.w("And")) / 1.6; lf = P + V(2.6, 4.3 - 2.9 * v, -.6 + .35 * sin(v * 6))
    box(m, lf, (.5, .06, .35), "#6aa84f", roll(6 * v) @ tilt(3 * v))
    cat(m, t, P + V(-6.4, 0, -1.2), .7, "sit", "smug", turn=.3 * sin(t * .5))

# 9. The empty place beside her on the bench.
@F.shot(F.w("to", 3), (view(P + V(.6, 1.5, -1.05), 5.2, -6, .2), view(P + V(.6, 1.5, -1.05), 4.6, -4, .2)), "gold")
def empty_place(m, t, u):
    actor(m, t, ELDER, EL, 0, seat=1.0, expr="neutral", turn=.5, hands=((-.6, 1.25, .3), (.6, 1.25, .3)))

# 10. ELDER lifts her head. Sparrows land around her. She smiles.
@F.shot(F.w("she", 2), (view(EL + V(0, 1.3, .5), 6.6, 0, .6), view(EL + V(0, 1.35, .5), 5.8, -4, .6)), "gold")
def birds_land(m, t, u):
    k = ease(F.w("she", 2), F.w("she", 2) + .9, t)
    actor(m, t, ELDER, EL, 0, seat=1.0, expr="smile" if k > .5 else "neutral", turn=.35 * (1 - k) - .2 * k, nod=-.12 * (1 - k), hands=((-.6, 1.25, .3), (.6, 1.25, .3)))
    for i, (g, a) in enumerate(((EL + V(-1.3, 0, .4), 0), (EL + V(.2, 0, .6), 1), (EL + V(-.2, 0, -.2), 2))):
        s_ = ease(F.w("she", 2) + .15 * i, F.w("she", 2) + .9 + .15 * i, t)
        air = g + V(-3 + i, 5 - .5 * i, -1.5)
        p = lerp(air, g, s_)
        bird(m, t, p, -.5 if i % 2 else .5, "sparrow", s=.7, fly=1 - s_, peck=.2 * s_ * sin(t * 6 + i), seed=10 + i, turn=-.5 * s_ if i % 2 == 0 else .5 * s_)

# 11. YOU puts the boxes down and walks to the bench.
def yo_walk(m, t):
    if t < 18.0:
        q = go(m, t, YOU, Q0, YO, 16.95, 18.0, yaw=0)
        return q
    k = ease(18.0, 18.5, t)
    return you(m, t, YO, 0, seat=1.35 - .35 * k, expr="smile", turn=-.4)

@F.shot(F.w("So"), (view(P + V(0, 1.3, -.3), 13, -6, 1.0), view(P + V(0, 1.3, -.3), 12, -3, 1.0)), "gold")
def putdown(m, t, u):
    k = ease(16.6, 16.95, t); c = lerp(Q0 + V(0, 1.45, .55), BOXGS, k)
    if t < 16.95:
        you(m, t, Q0, 0, grab=(c + V(-.5, 0, 0), c + V(.5, 0, 0)), expr="neutral", bob=-.1 * k, lean=.3 * k, nod=.35 * k)
        boxes(m, c)
    else:
        yo_walk(m, t)
    actor(m, t, ELDER, EL, 0, seat=1.0, expr="smile", turn=-.2, hands=((-.6, 1.25, .3), (.6, 1.25, .3)))

# 12. YOU sits down beside her. Both in the picture from the front, a shy look.
@F.shot(F.w("down"), (view(P + V(.05, 1.4, -1.05), 10.5, 0, .7), view(P + V(.05, 1.4, -1.05), 9.5, 2, .7)), "gold")
def sits(m, t, u):
    b = yo_walk(m, t)
    actor(m, t, ELDER, EL, 0, seat=1.0, expr="smile", turn=.3, hands=((-.6, 1.25, .3), (.6, 1.25, .3)))

# 13. Close on YOU: a few sparks, a slow breath.
@F.shot(F.w("And", 2), (close(YO, 3.6, -10, .1, 2.9, .88), close(YO, 3.3, -6, .1, 2.9, .88)), "gold")
def breath(m, t, u):
    b = you(m, t, YO, 0, seat=1.0, expr="neutral", turn=-.1, bob=.04 * sin(t * 2.2), hands=((-.4, 1.05, .35), (.4, 1.05, .35)))
    power(m, t, b, .5)

# 14. Two-shot: YOU says good afternoon. A bubble with only a heart in it. ELDER's head turns slowly.
@F.shot(F.w("good"), (view(MID + V(0, 2.2, 0), 6.4, 0, .3), view(MID + V(0, 2.2, 0), 5.8, -2, .3)), "gold")
def good(m, t, u):
    k = ease(F.w("good"), F.w("good") + .35, t)
    you(m, t, YO, 0, seat=1.0, expr="smile", turn=-.25, nod=.05 * sin(t * 5) * k, hands=((-.4, 1.05, .35), (.4, 1.05, .35)))
    actor(m, t, ELDER, EL, 0, seat=1.0, expr="smile", turn=.45 * ease(F.w("good"), F.w("good") + 1.2, t), hands=((-.6, 1.25, .3), (.6, 1.25, .3)))
    bp = YO + V(.85, 3.3, 0)
    bubble(m, bp, "", .4, tail=1, k=k)
    heart(m, bp + V(0, 0, .2), .75 * k)

# 15. Close on ELDER: eyes open wide, hand to the mouth, one tear, then the smile.
@F.shot(F.w("She", 3), (close(EL, 3.3, -4, .1, 2.9, .88), close(EL, 3.0, -2, .1, 2.9, .88)), "gold")
def tear(m, t, u):
    d = t - F.w("She", 3); k = sat(d / .55)
    b = actor(m, t, ELDER, EL, 0, seat=1.0, expr="surprised" if k < .75 else "smile", turn=.1, hands=(None, (.25, 2.3, .55)))
    ball(m, b.head + V(.36, -.05 - .9 * sat(d / .6), .42) * b.s, (.07, .11, .05), "#7fd4ff", ink=.012, n=10, k=8)

# 16. They hold hands on the bench. Close on the hands, then the faces.
@F.shot(F.w("that", 2), (view(HAND + V(0, .05, 0), 4.2, 0, .1), view(MID + V(0, 2.1, 0), 6.8, 0, .2)), "gold")
def hands(m, t, u):
    you(m, t, YO, 0, seat=1.0, expr="smile", turn=-.2, grab=(HAND, None))
    actor(m, t, ELDER, EL, 0, seat=1.0, expr="smile", turn=.2, grab=(None, HAND))

# 17. Wide from behind the birds: both talk and laugh, birds listen in a half circle. SECRET CAT listens too.
@F.shot(F.w("You've"), (view(MID + V(0, 1.0, -.6), 12, 0, 1.6), view(MID + V(0, 1.0, -.6), 11, 3, 1.5)), "gold")
def talking(m, t, u):
    laugh = .5 + .5 * sin(t * 7)
    you(m, t, YO, 0, seat=1.0, expr="squint" if laugh > .6 else "smile", turn=-.3, bob=.03 * sin(t * 9), hands=((-.4, 1.05 + .2 * sin(t * 6), .4), (.7, 1.3 + .3 * sin(t * 5 + 1), .7)))
    actor(m, t, ELDER, EL, 0, seat=1.0, expr="squint" if laugh > .6 else "smile", turn=.25, bob=.03 * sin(t * 9 + 1), hands=((-.7, 1.3 + .3 * sin(t * 5), .6), (.5, 1.05 + .2 * sin(t * 6 + 2), .4)))
    for i, a in enumerate((-1.3, -.65, 0, .65, 1.3)):
        sp = MID + V(3.4 * sin(a), 0, 3.4 * cos(a))
        bird(m, t, sp, pi, "crow" if i == 2 else ("pigeon" if i % 2 else "sparrow"), s=.8 if i != 2 else 1.1, peck=.2 * sin(t * 4 + i) ** 2, seed=20 + i)
    cat(m, t, P + V(-6.4, 0, -1.2), .7, "sit", "smug", turn=.3)

# 18. Side view: they share a dumpling box, the sun is low, feet swing.
@F.shot(F.w("and", 3), (view(MID + V(0, 1.7, 0), 9.5, 50, .8), view(MID + V(0, 1.75, 0), 8.5, 45, .8)), "gold")
def share(m, t, u):
    BX = MID + V(0, 1.0, -.2)
    actor(m, t, ELDER, EL, 0, seat=1.0, expr="smile", turn=.2, feet=[(V(-.2, .3, .78 + .12 * sin(t * 3 - .5)), None, rot(0)), (V(.2, .3, .78 + .12 * sin(t * 3 + .8)), None, rot(0))], grab=(None, BX + V(.3, .35, .25)))
    you(m, t, YO, 0, seat=1.0, expr="smile", turn=-.2, feet=[(V(-.2, .3, .78 + .12 * sin(t * 3 + 1.1)), None, rot(0)), (V(.2, .3, .78 + .12 * sin(t * 3 + 2.2)), None, rot(0))], grab=(BX + V(-.3, .35, .25), None))
    dumplingbox(m, BX, 1., open=True)
    sun(m, P + V(-13, 4.5, -12), 1.6)

# 19. Best hour of the day: both laugh with closed eyes. A few hearts. The cat listens.
@F.shot(F.w("Best"), (view(MID + V(0, 2.2, 0), 6.9, 0, .3), view(MID + V(0, 2.2, 0), 6.3, 0, .3)), "gold")
def best(m, t, u):
    bob = .04 * abs(sin(t * 9))
    you(m, t, YO, 0, seat=1.0, expr="smile", turn=-.2, bank=-.12, bob=bob, hands=((-.4, 1.05, .35), (.7, 1.3, .7)))
    actor(m, t, ELDER, EL, 0, seat=1.0, expr="smile", turn=.2, bank=.12, bob=bob, hands=((-.7, 1.3, .6), (.6, 1.05, .35)))
    hearts(m, t, MID + V(0, 3.1, -.2), n=3)

scene = F.scene(world)
