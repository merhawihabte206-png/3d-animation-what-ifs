import sys; sys.path.insert(0, "stories")
from modern import *
F = MFilm("L11-birds")
L, P, S = V(0, 0, 0), V(150, 0, 0), V(300, 0, 0)          # lockedroom, park, studio: far apart
ME = L + V(0, 0, -1.3)                                     # YOU at the desk
CROW = crow_spot(L)                                        # the crow on the tiny window ledge
DOOR = L + LDOOR; SIGN = DOOR + V(0, 5.3, .1); Y0 = L + V(-3.4, 0, -2.3)
HANDS_DESK = ((-.45, 1.38, .45), (.45, 1.38, .45))
WALL_CROW = P + ZOO + V(-2.5, 2.71, 1.0)                   # the leader crow on the zoo wall
ROW = [P + V(2. + 1.5 * i, 0, 1.6) for i in range(5)]      # pigeons / crows in a row on the path
CROWS_S = [-4.2, -2.8, -1.4, 2.6, 4.0]                     # crows in the studio, x from S

def world(m): lockedroom(m, L); park(m, P); studio(m, S)
F.every(lambda m, t: (steeldoor(m, t, L, open=ease(F.w("Five", 2), F.w("Five", 2) + 1.2, t)), ledsign(m, SIGN, "DIE", .6, "#5dff8f")))
F.clock((0, 2, "HOUR"), (99, 2, "HOUR"))

# 1. Five. YOU asleep on the desk, 19 boxes beside, the suit asleep at the door.
@F.shot(0, (view(ME + V(.4, 2.3, 0), 8.2, -4, .3), view(ME + V(.4, 2.2, 0), 7.2, -2, .3)), "candle")
def five(m, t, u):
    you(m, t, ME, 0, seat=1.1, expr="squint", nod=.95, lean=.3, hands=HANDS_DESK)
    boxstack(m, L + V(3.4, 0, -.6), 19, .6, 3)
    actor(m, t, SUIT, L + V(2.4, 0, -2.4), -.3, expr="blink", hands=((-.3, 1.0, .3), (.3, 1.0, .3)))

# 2. Two. Close: YOU lifts the head, tired.
@F.shot(F.w("Two"), (close(ME, 4.4, 0, .1, 2.6, .88), close(ME, 4.2, -3, .1, 2.65, .88)), "candle")
def two(m, t, u):
    k = ease(F.w("Two"), F.w("Two") + .9, t)
    you(m, t, ME, 0, seat=1.1, expr="squint" if k < .6 else "neutral", nod=.95 * (1 - k), lean=.3 * (1 - k), hands=HANDS_DESK, bob=.015 * sin(t * 2))

# 3. Locked. High up: a tiny YOU in the big empty room.
@F.shot(F.w("Locked"), (view(L + V(0, 2.8, -1), 17, 6, 5), view(L + V(0, 2.6, -1), 14, 3, 4.5)), "candle")
def locked(m, t, u):
    you(m, t, ME, 0, seat=1.1, expr="neutral", hands=HANDS_DESK)

# 4. Tiny. The window, bars of light on the floor.
@F.shot(F.w("Tiny"), (view(LW := L + LWIN + V(0, -.1, 0), 5.4, 0, .1), view(LW, 4.4, 0, .1)), "candle")
def tiny(m, t, u):
    m.box(L + V(-3.4, .015, -2.6), (2.2, .02, 3.2), C("#ffe6a0", True))
    for x in (-.75, 0, .75): box(m, L + LWIN + V(x, 0, .1), (.1, 1.5, .08), "#39445e")

# 5. And. The crow lands on the ledge, folds its wings.
@F.shot(F.w("And"), (view(L + LWIN + V(0, -.4, 0), 3.9, 0, .1), view(L + LWIN + V(0, -.5, 0), 3.5, 0, .1)), "candle")
def land(m, t, u):
    k = ease(F.w("And") + .2, F.w("And") + 1.1, t)
    bird(m, t, CROW + up * 1.5 * (1 - k) + V(1.3 * (1 - k), 0, .6 * (1 - k)), 0, "crow", fly=1 - k, s=.9, seed=1, talk=True)
F.cue(F.w("And") + 1.1, "step")

# 6. You. Extreme close on the crow: head turned, one eye on us, then it snaps round.
@F.shot(F.w("You"), (view(CROW + V(0, .8, 0), 2.6, 0, 0), view(CROW + V(0, .8, 0), 2.2, 0, 0)), "candle")
def eye(m, t, u):
    a = F.w("You")
    bird(m, t, CROW, 0, "crow", e="normal", turn=.55 if t < a + .45 else 0., talk=True, s=.9, seed=1, nod=.05)

# 7. Twenty. YOU, confused, points at own chest, below the window.
@F.shot(F.w("Twenty"), (close(L + V(-3.4, 0, -2.3), 4.6, -8, .1, 2.6, .88), close(L + V(-3.4, 0, -2.3), 4.2, -4, .1, 2.6, .88)), "candle")
def twenty(m, t, u):
    you(m, t, L + V(-3.4, 0, -2.3), 0, expr="squint", turn=.25 * sin(t * 2.2), nod=.1, hands=((-.45, 1.3, .2), (.2, 2.0, .45)))

# 8. The#3. The crow leans in, dramatic; a sandwich pops up in a bubble.
@F.shot(F.w("The", 3), (view(CROW + V(.5, 1.3, .3), 6.6, 0, .3), view(CROW + V(.5, 1.3, .3), 6.0, 0, .3)), "candle")
def bubbles(m, t, u):
    a = F.w("The", 3); k = ease(a, a + .5, t); p = CROW + V(1.3, 1.9, .6)
    bird(m, t, CROW + V(0, 0, .3 * k), 0, "crow", nod=.4 * k, e="happy" if k > .5 else "normal", talk=True, s=.9, seed=1)
    bubble(m, p, "", .4, tail=-1, k=ease(a + .2, a + .6, t))
    if k > .6: sandwich(m, p + V(0, 0, .25), .75)

# 9. You#2. Park, memory: YOU on the bench tears a sandwich and gives half to the crow.
PB = P + V(-.55, 0, -1.05); CR = P + V(.7, 1.01, -1.1)
@F.shot(F.w("You", 2), (view(P + V(0, 2.3, -1), 10, -10, .4), view(P + V(0, 2.3, -1), 9, -6, .4)), "gold")
def memory(m, t, u):
    a = F.w("You", 2); tr = ease(a + .5, a + 1.0, t); gv = ease(a + 1.4, a + 2.3, t)
    LH = P + V(-.9, 1.4, -.8); R0 = P + V(-.1, 1.4, -.8); R1 = lerp(R0, P + V(.55, 1.45, -.8), gv)
    b = you(m, t, PB, 0, seat=1.0, expr="smile", grab=(LH, R1))
    if tr < .05: sandwich(m, (LH + R0) / 2, .8)
    else: sandwich(m, LH - V(.12 * tr, 0, 0), .5); sandwich(m, R1, .5)
    bird(m, t, CR, 0, "crow", e="happy" if gv > .6 else "normal", peck=gv * (.5 + .5 * sin(t * 12)), s=.9, seed=2)

# 10. And#2. Studio: SCIENTIST in a mask, the crows look at her.
@F.shot(F.w("And", 2), (view(S + V(0, 2.4, 0), 8.4, 0, .6), view(S + V(0, 2.4, 0), 7.7, 0, .6)), "noon")
def scientist(m, t, u):
    b = actor(m, t, SCIENTIST, S + V(.5, 0, -.4), -.2, expr="determined", hands=((-.4, 1.4, .5), (.35, 1.9, .55)))
    box(m, b.head + V(0, -.12, .32), (.72, .34, .07), "#ffffff")
    for x in CROWS_S: bird(m, t, S + V(x, 0, 1.3), 0, "crow", turn=.8 if x < .5 else -.8, s=.9, seed=int(x * 10) % 7)

# 11. a#3. Close crow; a big frame with YOU standing behind it; FOR YEARS.
@F.shot(F.w("a", 3), (view(S + V(-.4, 2.0, 0), 5.3, 10, .3), view(S + V(-.4, 2.0, 0), 4.9, 6, .3)), "noon")
def face(m, t, u):
    bigphone(m, S + V(1.2, 0, -.9), 3.0, 3.4)
    you(m, t, S + V(1.2, 0, -2.1), 0, expr="smile", hands=((-.3, 1.6, .2), (.3, 1.6, .2)))
    bird(m, t, S + V(-1.3, 0, 1.0), 0, "crow", turn=.5, s=.9, seed=2, talk=False)
F.stamp(F.w("years"), F.w("years") + 1.2, "FOR YEARS", "#ffd21f", (.5, .13), 1.0)

# 12. Scientists. She writes on the board, takes off the mask: all five crows turn at once.
@F.shot(F.w("Scientists"), (view(S + V(0, 2.4, 0), 8.4, 0, .6), view(S + V(0, 2.4, 0), 7.7, 0, .6)), "noon")
def board_scene(m, t, u):
    a = F.w("Scientists"); k = ease(a, a + .4, t)
    box(m, S + V(-1.6, 3.2, -4.75), (4.2, 2.6, .1), "#2f5f4f")
    glyphs(m, S + V(-1.6, 3.2, -4.68), 3, 5, .3, "#ffffff", eye3, seed=2)
    b = actor(m, t, SCIENTIST, S + V(.5, 0, -.4), -.6, expr="determined", hands=((-.4, 1.4, .5), (.35, 2.2 + .15 * sin(t * 9), .6)))
    if t < a + .35: box(m, b.head + V(0, -.12 + .6 * k, .32), (.72, .34, .07), "#ffffff")
    for x in CROWS_S: bird(m, t, S + V(x, 0, 1.3), 0, "crow", turn=(.8 if x < .5 else -.8) * k, s=.9, seed=int(x * 10) % 7)

# 13. Good. Close on YOU in the cell: wipes the forehead, relieved.
@F.shot(F.w("Good"), (close(ME, 4.0, 0, .1, 2.6, .88), close(ME, 3.7, -6, .1, 2.65, .88)), "candle")
def good(m, t, u):
    you(m, t, ME, 0, seat=1.1, expr="smile", hands=((-.5, 1.5, .2), (.25 + .15 * sin(t * 8), 2.85, .25)))

# 14. We. Extreme close on the crow, slow nod; more crow eyes behind him in the window.
@F.shot(F.w("We"), (view(CROW + V(0, .8, 0), 2.6, 0, 0), view(CROW + V(0, .8, 0), 2.3, 0, 0)), "candle")
def we(m, t, u):
    for x, y in ((-.6, .6), (.7, .35), (-.4, -.45), (.6, -.6)):
        q = L + LWIN + V(x, y, .12); [ball(m, q + V(d * .09, 0, 0), .045, C("#ffe34d", True), ink=0) for d in (-1, 1)]
    bird(m, t, CROW, 0, "crow", nod=.3 * sin(t * 2.6) + .15, e="happy", talk=True, s=.9, seed=1)

# 15. He. Park at dawn: the leader crow on the zoo wall talks to a row of crows.
@F.shot(F.w("He"), (view(P + V(5, .5, 1.6), 6.8, 0, .3), view(P + V(5, .5, 1.6), 6.6, 0, .3)), "sunny")
def he(m, t, u):
    a = F.w("He")
    bird(m, t, ROW[0], 0, "crow", nod=.2 * sin(t * 4), talk=True, s=.9, seed=4)
    for i, p in enumerate(ROW[1:5]): bird(m, t, p, 0, "crow", turn=.45 * ease(a + .2 * i, a + .2 * i + .3, t), s=.9, seed=10 + i)

# 16. The#5. The crows tell the pigeons: heads turn one after another.
@F.shot(F.w("The", 5), (view(P + V(5, .5, 1.6), 6.8, 0, .3), view(P + V(5, .5, 1.6), 6.6, 0, .3)), "sunny")
def relay(m, t, u):
    a = F.w("The", 5)
    for i, p in enumerate(ROW): bird(m, t, p, 0, "pigeon", s=.8, turn=.5 * ease(a + .25 * i, a + .25 * i + .2, t), seed=20 + i)

# 17. Pigeons#2. Close on three pigeons: empty stares, heads jerk.
@F.shot(F.w("Pigeons", 2), (view(P + V(5, .8, 1.6), 4.8, 0, .05), view(P + V(5, .8, 1.6), 4.2, 0, .05)), "sunny")
def stare(m, t, u):
    for i, x in enumerate((3.5, 5., 6.5)):
        bird(m, t, P + V(x, 0, 1.6), 0, "pigeon", e="wide", s=.8, seed=20 + i, turn=.4 * (1 if sin(t * 4.5 + i * 1.7) > 0 else -1))

# 18. Bread. Each pigeon says it in turn; the third one very close.
def pig_talk(t, i):
    a = F.w("Bread", i + 1)
    return (.5 + .5 * abs(sin(t * 24))) if a <= t <= a + .75 else 0.
@F.shot(F.w("Bread"), [(F.w("Bread"), view(P + V(5, .8, 1.6), 4.8, 0, .05)), (F.w("Bread", 3) - .5, view(P + V(6.5, .8, 1.6), 3.6, 0, .05)), (F.w("Bread", 3) + .3, view(P + V(6.5, .75, 1.6), 1.9, 0, 0))], "sunny")
def bread(m, t, u):
    for i, x in enumerate((3.5, 5., 6.5)):
        bird(m, t, P + V(x, 0, 1.6), 0, "pigeon", talk=pig_talk(t, i), e="normal", s=.8, seed=20 + i)

# 19. So. YOU under the window lifts the tower of 19 boxes over the head.
@F.shot(F.w("So"), (view(Y0 + V(0, 2.6, 0), 9.5, -6, .6), view(Y0 + V(0, 2.8, 0), 8.5, -3, .6)), "gold")
def lift(m, t, u):
    a = F.w("So"); k = ease(a, a + 1.4, t)
    pb = lerp(L + V(-3.4, 0, -1.3), Y0 + V(0, 3.1, 0), k) + up * 1.2 * sin(pi * k)
    you(m, t, Y0, 0, expr="determined", nod=-.3 * k, hands=((-.45, 1.1 + 2.1 * k, .1 + .0 * k), (.45, 1.1 + 2.1 * k, .1)))
    boxstack(m, pb, 19, .6, 3)

# 20. and#3. Close: deep breath, sparks, hands as a funnel; on BREAD the mouth opens wide.
@F.shot(F.w("and", 3), (close(Y0, 5.2, 0, .1, 3.0, .88), close(Y0, 4.7, 0, .1, 3.0, .88)), "gold")
def yell(m, t, u):
    a = F.w("and", 3)
    b = you(m, t, Y0, 0, expr="surprised", hands=((-.75, 2.55, .9), (.75, 2.55, .9)))
    power(m, t, b, k=ease(a, a + .6, t))
    boxstack(m, Y0 + V(0, 3.1, 0), 19, .6, 3)
F.stamp(F.w("BREAD", 4) - .1, F.w("Five", 2) - .05, "BREAD!", "#ffd21f", (.5, .14), 1.2)

# 21. Five#2. The room fills: a flock of pigeons bursts through the small window; the suit spins.
@F.shot(F.w("Five", 2), (view(L + V(0, 2.8, -1), 13, 8, 4), view(L + V(0, 2.8, -1), 11, 3, 3.5)), "gold")
def burst(m, t, u):
    a = F.w("Five", 2); k = ease(a, a + 1.6, t); c = lerp(L + LWIN + V(0, -.2, .9), L + V(0, 2.6, -.6), ease(a, a + .9, t))
    flock(m, t, c, 26, 1.2 + 2.6 * k, "pigeon", .8, 1.6, seed=0)
    for i in range(14): ball(m, c + V(cos(i * 1.7 + t * 3) * (1.8 + k), sin(i * 2.3 + t * 2) * 1.2, sin(i) * .6), .05, "#ffffff", ink=0, n=6, k=4)
    actor(m, t, SUIT, L + V(2.4, 0, -2.4), 2 * pi * (t - a) if t > a else 0., expr="surprised")
    you(m, t, Y0, 0, expr="surprised", hands=((-.5, 3.0, .1), (.5, 3.0, .1)))

# 22. Zero. The suit and two staff lie on the floor under pigeons; the cat walks past; YOU steps over them to the open door.
@F.shot(F.w("Zero"), (view(L + V(0, 1.7, .6), 10, 0, 3), view(L + V(0, 1.6, .6), 9, -4, 3)), "gold")
def zero(m, t, u):
    a = F.w("Zero"); hd = ((-.3, .9, .5), (.3, .9, .5))
    s1 = actor(m, t, SUIT, L + V(-1.7, -1.45, 2.3), .15, bank=.15, expr="blink", hands=hd)
    s2 = actor(m, t, STAFF[0], L + V(0, -1.45, 1.7), 0, bank=-.2, expr="blink", hands=hd)
    s3 = actor(m, t, STAFF[1], L + V(1.7, -1.45, 2.5), -.15, bank=.1, expr="blink", hands=hd)
    for i, s in enumerate((s1, s2, s3)): bird(m, t, s.head + up * .45, 0, "pigeon", s=.7, seed=50 + i, peck=.3 * sin(t * 3 + i))
    bird(m, t, L + V(-3.2, 0, 1.9), .5, "pigeon", s=.8, seed=61, peck=.2 * sin(t * 4))
    bird(m, t, L + V(-.8, 0, 3.6), -.4, "pigeon", s=.8, seed=62, peck=.2 * sin(t * 4 + 1))
    you(m, t, L + V(3.4, 0, 1.2), -.25, expr="smile", hands=((-.5, 3.1, .1), (.5, 3.1, .1)), bob=.03 * sin(t * 4))
    catwalk(m, t, L + V(-4.6, 0, -3.3), L + V(3.2, 0, -3.3), a, a + 3.2, s=.5)

# 23. Word#2. Close on the green sign over the open door; a pigeon sits on it.
@F.shot(F.w("Word", 2), (view(SIGN + V(0, .5, 0), 5.6, -10, .1), view(SIGN + V(0, .3, 0), 5.0, -6, .1)), "gold")
def sign_bird(m, t, u):
    bird(m, t, DOOR + V(-.3, 5.8, .2), 0, "pigeon", s=.8, seed=30, turn=.3 * sin(t * 2))
F.stamp(F.w("Word", 2), F.w("It", 3), "WORD 3", "#ffd21f", (.2, .2), 1.0)

# 24. It#3. Letters D, I, E light up bigger one by one; YOU below, frightened.
LET = (("D", -2.1), ("I", 0.), ("E", 2.1))
@F.shot(F.w("It", 3), (view(L + V(0, 4.0, -1.6), 10, 0, 1.2), view(L + V(0, 4.0, -1.6), 9.4, 0, 1.2)), "gold")
def letters(m, t, u):
    you(m, t, L + V(0, 0, -2.2), 0, expr="surprised", hands=((-.4, 2.0, .3), (.4, 2.0, .3)), bob=.02 * sin(t * 30))
    for ch, x in LET:
        a = F.w(ch); k = ease(a, a + .25, t)
        if k > .02: word3(m, L + V(x, 4.3, -1.9), ch, 1.6 * k, C("#ffd21f", True), eye3)

# 25. Relax. YOU breathes out and smiles; the crow on the shoulder nods.
@F.shot(F.w("Relax"), (close(L + V(0, 0, -2.2), 4.4, 0, .1, 2.6, .88), close(L + V(0, 0, -2.2), 4.0, -4, .1, 2.6, .88)), "gold")
def relax(m, t, u):
    b = you(m, t, L + V(0, 0, -2.2), 0, expr="smile", hands=((-.45, 1.6, .1), (.45, 1.6, .1)), bob=.015 * sin(t * 3))
    bird(m, t, b.head + V(.38, -.72, 0), 0, "crow", nod=.35 * sin(t * 4), talk=True, s=.9, seed=5)

scene = F.scene(world)
