import sys; sys.path.insert(0, "stories")
from tudor import *
F = TFilm("17-night")
K = V(0, 0, 0)                                   # Henry's private room
FIRE = K + V(-7, 0, -4.2)
DOOR = K + V(10.5, 0, -4.35)                     # dark door in the back wall
THRONE = K + V(-2.5, 0, -.7)                     # Henry's feet in the big chair
STOOL = K + V(-2.6, 0, .7)                       # footstool for the bandaged foot
PARR_SPOT = K + V(-1.5, 0, .1)                   # beside his chair
MID = K + V(3.6, 0, 1.2)
F.days((0, 170), (.6, 169), (99, 169))
F.tag(.2, 2.9, "CATHERINE PARR")
F.cue(F.w("She"), "step"); F.cue(F.w("I"), "step"); F.cue(F.w("Everybody"), "piano:45"); F.cue(F.w("smiles"), "chime")
F.cue(F.w("off"), "tap"); F.cue(F.w("Rule"), "tap"); F.cue(F.w("Then"), "chime")

def world(m):
    kings_room(m, K)
    box(m, DOOR + V(0, 2.0, 0), (2.5, 4.2, .14), "#1d1626", ink=.01)
    box(m, DOOR + V(0, 4.3, 0), (2.9, .22, .24), GOLD)
    ball(m, STOOL + V(0, .3, 0), (.5, .3, .45), "#fff6e0", ink=.02)

def fx(m, t): fireplace(m, t, FIRE)
def henry(m, t, **kw): return actor(m, t, HENRY, THRONE, kw.pop("yaw", 0), seat=1.28, **kw)
def parr(m, t, at, yaw=0, **kw): return actor(m, t, PARR, at, yaw, **kw)
def you(m, t, at, yaw=0, cheeks=False, **kw): return actor(m, t, YOU, at, yaw, wear=("ruff",) + (("bulgeL", "bulgeR") if cheeks else ()), **kw)
def puffed(m, t, spec, at, yaw=0, **kw): return actor(m, t, spec, at, yaw, wear=("bulgeL", "bulgeR"), **kw)
def cushion_on_stool(m): cushion(m, STOOL + V(0, .6, 0), .8)

# 1. She's got one night: Parr fixes her cap at the dark door, YOU gives two thumbs up behind her
@F.shot(0, [(0, view(K + V(10.4, 2.3, -2.3), 9.6, 0, .2)), (1.5, view(K + V(10.4, 2.3, -2.3), 8.5, 0, .2))], "candle")
def door(m, t, u):
    fx(m, t); k = ease(.5, 1.2, t)
    parr(m, t, K + V(10.5, 0, -2.0), -.05, expr="determined", bob=.05 * sin(t * 2.6), hands=((-.45, 1.9, .3), (.3 - .1 * k, 2.3 + .8 * k, .2)))
    you(m, t, K + V(10.3, 0, -3.1), 0, expr="surprised", bob=.06 * abs(sin(t * 6)), hands=((-1., 3.1 + .1 * sin(t * 7), .3), (1., 3.1 + .1 * sin(t * 7 + 1), .3)))

# 2. She walks in from the right; everybody's head follows
@F.shot(F.w("She"), (view(K + V(3.6, 2.5, .6), 17., 0, .6), view(K + V(3.6, 2.5, .6), 15.6, 0, .6)), "candle")
def walks(m, t, u):
    fx(m, t); t0 = F.w("She"); t1 = F.w("he") - .1; look = .55 * ease(t0, t0 + 1.0, t)
    tm = (t0 + t1) / 2; W = K + V(10.5, 0, 1.6)   # walk down the right wall, then across the floor in front of the bed
    if t < tm: go(m, t, PARR, K + V(10.5, 0, -2.0), W, t0, tm, yaw=-.5, expr="determined", hands=((-.4, 1.5, .3), (.4, 1.5, .3)))
    else: go(m, t, PARR, W, MID, tm, t1, yaw=-.5, expr="determined", hands=((-.4, 1.5, .3), (.4, 1.5, .3)))
    henry(m, t, yaw=.1, expr="determined", turn=look, hands=((-.9, 1.6, .4), (.9, 1.6, .4)))
    court(m, t, [K + V(-7.4, 0, 1.4), K + V(7.8, 0, 1.2)], expr="surprised", look=look)

# 3. He picks a fight: leaning in, finger pointing at a book
@F.shot(F.w("he"), (close(THRONE, 5.4, -6, .1, 2.95, 1.), close(THRONE, 4.6, -6, .1, 3.0, 1.)), "candle")
def fight(m, t, u):
    fx(m, t); k = ease(F.w("he"), F.w("he") + .5, t)
    BK = THRONE + V(-.8, 2.6, 1.0)
    b = henry(m, t, yaw=.05, expr="squint", lean=.2 + .1 * k, hands=((-1.0, 2.7, .9), (-.3, 2.15 + .05 * sin(t * 9), 1.7)), grab=(BK + V(-.1, 0, .1), None))
    book(m, BK, eye3, .7, "#1793a5", "BY ME")

# 4. It's bait: a real fishing rod with cake on the hook, swinging in front of Henry
@F.shot(F.w("It's"), (close(THRONE, 6.6, -6, .1, 2.9, 1.), close(THRONE, 5.7, -3, .1, 2.9, 1.)), "candle")
def bait(m, t, u):
    fx(m, t); k = ease(F.w("It's"), F.w("It's") + .6, t)
    b = actor(m, t, COURT[0], K + V(1.0, 0, 2.6), -.45, expr="smile", hands=((-.3, 1.6, .3), (.2, 2.1 + .1 * sin(t * 5), .5)))
    tip = K + V(-1.3 + .15 * k, 4.6, 1.4); hook = K + V(-1.3 + .15 * k, 3.0 + .08 * sin(t * 5), 1.4)
    rod(m, b.hand[1], tip, .045, "#7a5230"); rod(m, tip, hook, .012, "#eeeeee"); cake(m, hook + V(0, -.25, 0), .45)
    henry(m, t, yaw=-.05, expr="determined", hands=((-.7, 1.7, .3), (.3, 1.6, .3)))
F.stamp(F.w("It's"), F.w("Everybody") - .05, "BAIT", "#e0262f", (.5, .14), 1.1)

# 5. Everybody holds their breath; the camera slides along the row and ends on YOU (full cheeks, trembling)
@F.shot(F.w("Everybody"), [(F.w("Everybody"), view(K + V(.3, 2.3, 2.2), 12.8, 0, .45)), (F.w("breath"), view(K + V(-.4, 2.5, 2.6), 8.4, 0, .4)), (F.w("And", 2) - .05, close(K + V(-.6, 0, 2.7), 4.8, 0, .35, 2.55, 1.))], "candle")
def row(m, t, u):
    fx(m, t); tr = .02 * sin(t * 40) * ease(F.w("breath") - .2, F.w("breath"), t); bob = .03 * sin(t * 3)
    puffed(m, t, COURT[0], K + V(-6, 0, 1.3), .25, expr="surprised", bob=bob, hands=((-.2, 1.95, .45), (.2, 1.95, .45)))
    puffed(m, t, COURT[1], K + V(-3.2, 0, 2.3), .1, expr="surprised", bob=-bob, hands=((-.2, 1.95, .45), (.2, 1.95, .45)))
    you(m, t, K + V(-.6 + tr, 0, 2.7), 0, cheeks=True, expr="surprised", hands=((-.2, 1.95, .45), (.2, 1.95, .45)))
    puffed(m, t, DENNY, K + V(2.3, 0, 2.1), -.1, expr="surprised", bob=bob, hands=((-.2, 1.9, .45), (.2, 1.9, .45)))
    puffed(m, t, COURT[2], K + V(4.9, 0, 1.3), -.25, expr="surprised", bob=-bob, hands=((-.2, 1.95, .45), (.2, 1.95, .45)))
    guard(m, t, K + V(7.4, 0, 2.9), -.2, 0, expr="surprised", wear=("bulgeL", "bulgeR"))
    actor(m, t, CLEVES, K + V(9.6, 0, -1.0), -.2, .72, expr="neutral", hands=((-.25, 1.6, .3), (.25, 1.6, .3)))

# 7. Parr, close: a calm warm smile on "smiles"
@F.shot(F.w("And", 2), (close(MID, 4.8, -8, .1, 2.6, 1.), close(MID, 4.1, -6, .1, 2.6, 1.)), "candle")
def smile(m, t, u):
    fx(m, t); parr(m, t, MID, -.15, expr="smile" if t > F.w("smiles") else "neutral", turn=-.1, bob=.02 * sin(t * 2), hands=((-.3, 1.5, .35), (.3, 1.5, .35)))

# 8. I only argue: Parr walks beside his chair and bows lightly
@F.shot(F.w("I"), (view(K + V(-1.0, 2.5, .6), 10., 6, .4), view(K + V(-1.0, 2.5, .6), 9., 6, .4)), "candle")
def argue(m, t, u):
    fx(m, t); t0 = F.w("I")
    go(m, t, PARR, MID, PARR_SPOT, t0, t0 + 1.4, yaw=-.3, expr="determined", lean=.35 * ease(10.6, 11.2, t), hands=((-.3, 1.6, .6), (.3, 1.6, .6)))
    henry(m, t, yaw=.1, expr="determined", turn=.35 * ease(t0, t0 + 1.2, t), hands=((-.5, 1.5, .3), (.5, 1.5, .3)))

# 9. She puts a cushion under the bandaged foot; he looks down, surprised
@F.shot(F.w("off"), (view(K + V(-2.2, 1.9, .3), 7.2, -30, .1), view(K + V(-2.2, 1.9, .3), 6.4, -30, .1)), "candle")
def cushion_set(m, t, u):
    fx(m, t); k = ease(F.w("off") + .2, F.w("off") + 1.0, t)
    c0 = PARR_SPOT + V(0, 1.25, .5); c1 = STOOL + V(0, .6, 0); cp = c0 + (c1 - c0) * k
    parr(m, t, PARR_SPOT, -.2, expr="determined", lean=.55 * k, grab=(cp + V(-.45, .05, 0), cp + V(.45, .05, 0)))
    cushion(m, cp, .8)
    henry(m, t, yaw=.1, expr="surprised" if t > F.w("off") + 1.0 else "determined", nod=.45 * k, hands=((-.9, 1.6, .4), (.9, 1.6, .4)))

# 10. Parr looks up, hand on her heart, and winks on "lord"
@F.shot(F.w("And", 3), (close(PARR_SPOT, 4.0, -12, .1, 2.6, 1.), close(PARR_SPOT, 3.5, -8, .1, 2.6, 1.)), "candle")
def lord(m, t, u):
    fx(m, t); cushion_on_stool(m)
    wink = "squint" if F.w("lord") <= t <= F.w("lord") + .4 else "smile"
    parr(m, t, PARR_SPOT, -.2, expr=wink, nod=-.12, hands=((-.15, 1.95, .5), (.55, 1.45, .3)))
    henry(m, t, yaw=.1, expr="determined", hands=((-.9, 1.6, .4), (.9, 1.6, .4)))

# 11. Henry: suspicious, then his face slowly melts
@F.shot(F.w("Is", 2), (close(THRONE, 4.9, -6, .1, 3.3, 1.), close(THRONE, 4.3, -4, .1, 3.3, 1.)), "candle")
def suspicious(m, t, u):
    fx(m, t); cushion_on_stool(m); q = ease(F.w("sweetheart") - .2, F.w("sweetheart") + .5, t)
    henry(m, t, yaw=0, expr="squint" if q < .5 else "smile", lean=.12 * q, hands=((-.6, 1.6, .5), (.3 + .4 * q, 2.4 - .8 * q, .6)))

# 12. Then we are friends again: they hug, everybody breathes out, the court cheers quietly, hearts
@F.shot(F.w("Then"), (view(K + V(-1.3, 2.4, .3), 11.5, 0, .5), view(K + V(-1.3, 2.4, .3), 10.5, 0, .5)), "candle")
def hug(m, t, u):
    fx(m, t); cushion_on_stool(m)
    a = ease(F.w("Then"), F.w("Then") + .5, t); h = ease(F.w("Then") + .5, F.w("Then") + 1.2, t)
    henry(m, t, yaw=0, expr="smile", lean=.3 * h, hands=((-1.1 + .6 * h, 2.3 - .4 * h, .2 + .4 * h), (1.1 - .1 * h, 2.3 - .4 * h, .2 + .2 * h)))
    parr(m, t, PARR_SPOT, -.1, expr="smile", hands=((-.6, 2.0, .3), (.5, 2.0 - .3 * h, .2)))
    court(m, t, [K + V(-7.0, 0, 1.4), K + V(-4.6, 0, 2.3), K + V(4.6, 0, 1.4)], cheer=.3 * h, expr="smile")
    you(m, t, K + V(3.2, 0, 2.6), -.1, expr="smile", bob=-.04 * h, hands=((-.3, 1.25, .05), (.3, 1.25, .05)))
    if h > .3: hearts(m, t, K + V(-1.8, 3.0, .7), 5)

# 13. Rule six: YOU in the corner ticks the checklist with a pen
@F.shot(F.w("Rule"), (view(K + V(-7.5, 2.3, 2.6), 8., 12, .3), view(K + V(-7.5, 2.3, 2.6), 7.2, 12, .3)), "candle")
def checklist(m, t, u):
    fx(m, t); tk = ease(F.w("Rule") + .3, F.w("Rule") + 1.0, t)
    b = you(m, t, K + V(-8.4, 0, 2.7), .25, expr="determined", hands=((-.95, 1.5, .9), (.25 + .15 * sin(t * 8) * tk, 1.75 - .2 * tk, .75)))
    SC = b.hand[-1] + V(0, 0, .12)
    sheet(m, SC, ("RULE #6", "", ""), eye3, .95)
    p0 = SC + V(-.35, -.02, .06); p1 = SC + V(-.1, -.28, .06); p2 = SC + V(.38, .32, .06)
    rod(m, p0, p1, .025, "#2e9b4a")
    if tk > 0: rod(m, p1, p1 + (p2 - p1) * tk, .025, "#2e9b4a")
    actor(m, t, RIZZLY, K + V(-10.2, 0, 3.2), .5, expr="squint", hands=((-.4, 1.5, .4), (.3, 1.6, .4)))
    cushion_on_stool(m)

# 14. She lets him think he won: Henry proud, arms crossed; behind him Parr and YOU bump fists
PAR14 = K + V(.4, 0, -.9); YOU14 = K + V(1.6, 0, -.7)
@F.shot(F.w("She", 2), (view(K + V(-.2, 2.4, -.2), 12.5, 0, .5), view(K + V(-.2, 2.4, -.2), 11.4, 0, .5)), "candle")
def winner(m, t, u):
    fx(m, t); cushion_on_stool(m)
    henry(m, t, yaw=.05, expr="smile", bank=.03 * sin(t * 2), hands=((.5, 2.2, .5), (-.5, 2.2, .5)))
    parr(m, t, PAR14, -.1, expr="smile", hands=((-.4, 1.5, .35), (.6, 1.6, .5)))
    you(m, t, YOU14, -.05, expr="smile", grab=(PAR14 + V(1.12, 1.6, -.4 + .9 - .0) * V(1, 1, 1) if False else PAR14 + V(.72, 1.6, .5), None), hands=((-.5, 1.6, .4), (.6, 1.8, .4)))
F.stamp(F.w("let"), F.w("won") + 1.4, "RULE #6: DONE", "#ffd21f", (.5, .13), .8)

scene = F.scene(world)
