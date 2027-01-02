import sys; sys.path.insert(0, "stories")
from modern import *
F = MFilm("V5-crow")
L, P, S = V(0, 0, 0), V(150, 0, 0), V(300, 0, 0)          # lockedroom, park, studio: far apart
ME = L + V(0, 0, -1.3)                                     # YOU at the desk
CROW = crow_spot(L)                                        # the crow on the tiny window ledge
HANDS_DESK = ((-.45, 1.38, .45), (.45, 1.38, .45))
PB = P + V(-.45, 0, -1.05); CR = P + V(.3, 1.01, -1.0)    # bench: YOU and the crow beside YOU
WALLCROW = P + V(9.3, 2.71, -5.2)                          # the leader crow on the zoo wall
ROWA = [P + V(8.6 + .7 * i, 0, 2.0) for i in range(3)]    # three crows on the path
PIG = [P + V(8.55 + .75 * i, 0, 4.3) for i in range(3)]     # three pigeons, closer to us
CROWS_S = [-.75, -.25, .25, .75]                        # the crow row in the studio, in front of the scientist

def world(m): lockedroom(m, L); park(m, P); studio(m, S)
def frame(m, p, w=2.2, h=3.2):
    """Picture frame, floor point p; the person stands 1.2 behind it and you see them through the opening."""
    p = V(*p)
    for d in (-1, 1): box(m, p + V(d * (w / 2 + .12), h / 2 + .5, 0), (.24, h + .5, .22), WOOD)
    box(m, p + V(0, h + .62, 0), (w + .48, .24, .22), WOOD); box(m, p + V(0, .44, 0), (w + .48, .24, .22), WOOD)
    ball(m, p + V(w / 2 + .3, h + .95, 0), .1, C("#ff2a2a", True), ink=0)
F.every(lambda m, t: steeldoor(m, t, L, open=0.))

# 1. You. Park bench: YOU breaks the sandwich and gives half to the crow beside YOU.
@F.shot(0, (view(PB + V(.15, 2.0, 0), 5.2, -6, .3), view(PB + V(.15, 2.0, 0), 4.7, -2, .3)), "sunny")
def you_bench(m, t, u):
    a = F.w("You"); tr = ease(a + .3, a + .9, t); gv = ease(a + .9, a + 1.8, t)
    LH = P + V(-.75, 1.4, -.8); R0 = P + V(-.2, 1.4, -.8); R1 = lerp(R0, P + V(.3, 1.3, -.9), gv)
    b = you(m, t, PB, 0, seat=1.0, expr="smile", grab=(LH, R1))
    if tr < .05: sandwich(m, (LH + R0) / 2, .8)
    else: sandwich(m, LH - V(.12 * tr, 0, 0), .5); sandwich(m, R1, .5)
    bird(m, t, CR, 0, "crow", e="happy" if gv > .6 else "normal", peck=gv * (.5 + .5 * sin(t * 12)), s=.9, seed=2)

# 2. He. Close on the crow: head tilts, one eye on us.
@F.shot(F.w("He"), (view(CR + V(0, .7, 0), 4.2, 0, .1), view(CR + V(0, .7, 0), 3.9, 0, .1)), "sunny")
def he_crow(m, t, u):
    a = F.w("He")
    bird(m, t, CR, 0, "crow", e="normal", turn=.5 * ease(a, a + .6, t), nod=.05, s=.9, seed=2)

# 3. You#2 (the crow speaks). The crow lands on the tiny window ledge and stares.
@F.shot(F.w("You", 2), (view(L + LWIN + V(0, -.4, 0), 3.9, 0, .1), view(L + LWIN + V(0, -.5, 0), 3.5, 0, .1)), "candle")
def land(m, t, u):
    a = F.w("You", 2); k = ease(a, a + .8, t)
    bird(m, t, CROW + up * 1.5 * (1 - k) + V(1.3 * (1 - k), 0, .6 * (1 - k)), 0, "crow", fly=1 - k, s=.9, seed=1, talk=True)
F.cue(F.w("You", 2) + .8, "step")

# 4. Twenty. Close on YOU at the desk, shocked.
@F.shot(F.w("Twenty"), (close(ME, 6.8, 0, .1, 2.6, .88), close(ME, 6.2, -3, .1, 2.6, .88)), "candle")
def twenty(m, t, u):
    a = F.w("Twenty"); k = ease(a, a + .3, t)
    you(m, t, ME, 0, seat=1.1, expr="surprised", hands=((-.7, 1.4 + 1.3 * k, .3), (.7, 1.4 + 1.3 * k, .3)))

# 5. The. The crow with a bubble showing a sandwich.
@F.shot(F.w("The"), (view(CROW + V(0, 1.0, .3), 4.6, 0, .3), view(CROW + V(0, 1.0, .3), 4.3, 0, .3)), "candle")
def bubbles(m, t, u):
    a = F.w("The"); k = ease(a, a + .5, t); p = CROW + V(0, 1.6, .6)
    bird(m, t, CROW, 0, "crow", nod=.4 * k, e="happy" if k > .5 else "normal", talk=True, s=.9, seed=1)
    bubble(m, p, "", .24, tail=-1, w=.62, hh=.36, k=ease(a + .2, a + .6, t))
    if k > .6: sandwich(m, p + V(0, 0, .25), .45)

# 6. And#1. A scientist in a white coat; the crows in a row in front, all heads turn together.
@F.shot(F.w("And"), (view(S + V(.2, 2.0, 0), 8.2, 0, .5), view(S + V(.2, 2.0, 0), 7.8, 0, .5)), "noon")
def scientist(m, t, u):
    a = F.w("And"); k = ease(a + .3, a + .6, t)
    b = actor(m, t, SCIENTIST, S + V(.5, 0, -.4), -.2, expr="smile", hands=((-.4, 1.4, .5), (.35, 1.9, .55)))
    for x in CROWS_S: bird(m, t, S + V(x, 0, 1.5), 0, "crow", turn=.55 * k * (1 if x < 0 else -1) if x else 0., s=.9, seed=int(abs(x) * 10) % 7)

# 7. years. A crow looks at a picture frame with YOU in it, red light on the frame.
@F.shot(F.w("years"), (view(S + V(.2, 1.3, -.5), 9.4, 0, .5), view(S + V(.2, 1.3, -.5), 8.8, 0, .5)), "noon")
def frame_shot(m, t, u):
    a = F.w("years")
    frame(m, S + V(.4, 0, -1.0))
    you(m, t, S + V(.4, 0, -2.2), 0, expr="smile", hands=((-.3, 1.6, .2), (.3, 1.6, .2)))
    bird(m, t, S + V(-.6, 0, 1.3), 0, "crow", turn=.6 * ease(a, a + .6, t), s=1.3, seed=2, talk=False)

# 8. We. Extreme close on the crow: it bows slowly, more crow eyes in the window.
@F.shot(F.w("We"), (view(CROW + V(0, .7, 0), 3.6, 0, .1), view(CROW + V(0, .7, 0), 3.3, 0, .1)), "candle")
def we(m, t, u):
    a = F.w("We")
    for x, y in ((-.6, .6), (.7, .35), (-.4, -.45), (.6, -.6)):
        q = L + LWIN + V(x, y, .12); [ball(m, q + V(d * .09, 0, 0), .045, C("#ffe34d", True), ink=0, n=6, k=4) for d in (-1, 1)]
    bird(m, t, CROW, 0, "crow", nod=.15 + .35 * sin(max(0, t - a) * 2.1), e="happy", talk=True, s=.9, seed=1)

# 9. He#2 (He tells). The crow on the zoo wall speaks down to three crows on the path.
@F.shot(F.w("He", 2), (view(P + V(9.3, 1.4, 0), 8.4, -4, .4), view(P + V(9.3, 1.4, 0), 7.8, -2, .4)), "sunny")
def wall(m, t, u):
    a = F.w("He", 2)
    bird(m, t, WALLCROW, 0, "crow", nod=.25 * sin(t * 4), talk=True, s=1.3, seed=4)
    for i, p in enumerate(ROWA): bird(m, t, p, 0, "crow", turn=.45 * ease(a + .2 * i, a + .2 * i + .3, t), s=.9, seed=10 + i)

# 10. The#3 (The crows tell). Three crows speak to the pigeons, closer.
@F.shot(F.w("The", 3), (view(P + V(9.3, .9, 2.4), 6.8, 0, .4), view(P + V(9.3, .9, 2.4), 6.5, 0, .4)), "sunny")
def crows_tell(m, t, u):
    a = F.w("The", 3)
    bird(m, t, P + V(9.3, 0, 2.0), 0, "crow", talk=True, nod=.35 * ease(a, a + .3, t), turn=.3 * ease(a, a + .3, t), s=.9, seed=11)
    for i, x in enumerate((8.6, 10.0)): bird(m, t, P + V(x, 0, 2.9), 0, "pigeon", e="wide", s=.8, seed=20 + i, turn=.3 * sin(t * 3 + i))

# 11. Pigeons#2. Three pigeons stare straight at us, empty eyes.
@F.shot(F.w("Pigeons", 2), (view(P + V(9.3, .2, 4.3), 7.0, 0, .05), view(P + V(9.3, .2, 4.3), 6.2, 0, .05)), "sunny")
def stare(m, t, u):
    for i, p in enumerate(PIG):
        bird(m, t, p, 0, "pigeon", e="wide", s=.8, seed=20 + i, turn=.4 * (1 if sin(t * 4.5 + i * 1.7) > 0 else -1))

# 12. Bread. One pigeon close; its beak moves on its line.
def pig_talk(t, i):
    a = F.w("Bread", i + 1)
    return (.5 + .5 * abs(sin(t * 24))) if a <= t <= a + .75 else 0.
@F.shot(F.w("Bread"), (view(PIG[1] + V(0, .35, 0), 4.0, 0, .05), view(PIG[1] + V(0, .35, 0), 3.6, 0, .05)), "sunny")
def bread1(m, t, u):
    bird(m, t, PIG[1], 0, "pigeon", talk=pig_talk(t, 0), e="normal", s=.8, seed=21)

# 13. Bread#2. A second pigeon pops into the picture from the side, closer.
@F.shot(F.w("Bread", 2), (view(PIG[1] + V(-.2, .35, 0), 3.8, 0, .05), view(PIG[1] + V(-.2, .35, 0), 3.4, 0, .05)), "sunny")
def bread2(m, t, u):
    a = F.w("Bread", 2); k = ease(a, a + .3, t)
    bird(m, t, PIG[1] + V(-.35, 0, 0), 0, "pigeon", talk=pig_talk(t, 0), e="normal", s=.8, seed=21)
    bird(m, t, PIG[2] + V(-1.2 * (1 - k), 0, -.2 * (1 - k)), 0, "pigeon", talk=pig_talk(t, 1), e="normal", s=.8, seed=22, turn=-.3)

# 14. Bread#3. The whole picture is pigeon faces, all looking at us; the crow in the middle tilts its head like shot 2.
@F.shot(F.w("Bread", 3), (view(P + V(9.3, .6, 4.3), 5.6, 0, .05), view(P + V(9.3, .6, 4.3), 5.4, 0, .05)), "sunny")
def relay_end(m, t, u):
    a = F.w("Bread", 3)
    bird(m, t, P + V(8.8, 0, 4.3), 0, "pigeon", talk=pig_talk(t, 2), e="wide", s=.8, seed=20)
    bird(m, t, P + V(9.8, 0, 4.3), 0, "pigeon", e="wide", s=.8, seed=22, turn=-.3)
    bird(m, t, P + V(9.3, 0, 4.8), 0, "crow", e="normal", turn=.5 * ease(a, a + .6, t), s=.9, seed=1, nod=.05)

F.stamp(0, 2.5, "HE NEVER FORGOT", "#ffd21f", (.5, .14), .62)
scene = F.scene(world)
