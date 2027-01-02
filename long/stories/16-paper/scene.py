import sys; sys.path.insert(0, "stories")
from tudor import *
F = TFilm("16-paper")
A, O, C, D = V(0, 0, 0), V(100, 0, 0), V(200, 0, 0), V(300, 0, 0)     # garden, hall, corridor, study
BENCH = A + V(-3.2, 0, -2.0)                                           # Henry's stone bench (seat top .98)
def world(m): garden_of_king(m, A); hall_of_king(m, O); corridor(m, C, crosses=0); study(m, D)
F.days((0, 195), (.9, 170), (99, 170))

def you(m, t, at, yaw=2.75, **kw):
    """YOU: small, yellow hoodie, ruff."""
    return actor(m, t, YOU, at, yaw, wear=("ruff",), **kw)
def butterfly(m, t, p, col, ph=0.):
    """A small flapping butterfly, two wings and a body."""
    a = .25 + .9 * abs(sin(t * 16 + ph)); p = V(*p)
    for d in (-1, 1): box(m, p + V(d * .07, 0, 0), (.13, .11, .012), col, rot(d * a))
    ball(m, p, (.02, .06, .02), "#2a1f2e", ink=.006)
def king_bench(m, t, expr="determined", **kw):
    """Henry on the garden bench, one foot up on a stool with a big white bandage."""
    hb = actor(m, t, HENRY, BENCH, 0, seat=.98, expr=expr, hands=kw.pop("hands", ((-.7, 1.45, .4), (.5, 1.6, .45))), **kw)
    box(m, A + V(-3.2, .4, -1.0), (.9, .8, .6), "#8a5a2b")                 # stool
    rod(m, A + V(-3.2, .95, -1.75), A + V(-3.2, .9, -1.1), .16, "#e8701e")   # his leg up
    box(m, A + V(-3.2, .9, -1.0), (.62, .16, .55), "#ffffff", ink=.02)     # the bandage
    return hb
def courtiers(m, t, turn=0, expr="surprised"):
    court(m, t, [(O + V(x, 0, z)) for x, z in ((-6.4, .6), (-5.0, 1.9), (5.6, 1.3), (7.0, .2))], expr=expr, look=turn)

# 1. Summer: a walk in the sun, then the grumpy king on his bench
@F.shot(0, (view(A + V(-1.2, 2.2, 0), 12.5, 8, .5), view(A + V(-3.2, 1.3, -2.2), 8.2, 4, .5)), "sunny")
def summer(m, t, u):
    go(m, t, YOU, A + V(-2.4, 0, 3.4), A + V(.6, 0, 3.0), 0, 2.9, yaw=.25, wear=("ruff",))
    go(m, t, PARR, A + V(2.2, 0, 4.2), A + V(.6, 0, 3.9), 0, 2.9, yaw=.25, expr="smile")
    hb = king_bench(m, t, expr="determined", hands=((-.5, 1.8, .4), (.35 + .25 * sin(t * 6), 2.2, .5)))
    box(m, hb.hand[1] + V(0, .3, 0), (.5, .42, .02), "#ffd21f", rot(.7 * sin(t * 6)), .012)
    for i, (x, z) in enumerate(((-4.6, 1.5), (-1.2, 2.1), (2.6, 0.4))):
        butterfly(m, t, A + V(x + .6 * sin(t * 1.3 + i), 1.6 + .4 * sin(t * 2 + i), z + .5 * cos(t + i)), ("#ff8fb0", "#ffd21f", "#7ad7ff")[i], i)

# 2. Catherine debates: Parr explains with a book, the king looks bored
@F.shot(F.w("Catherine"), (view(A + V(-2.3, 2.3, -.4), 8.4, 22, .5), view(A + V(-2.6, 2.2, -.3), 7.4, 18, .5)), "sunny")
def catherine(m, t, u):
    king_bench(m, t, expr="squint", hands=((-.7, 1.45, .4), (.6, 1.5, .45)))
    b = actor(m, t, PARR, A + V(-1.1, 0, .9), .45, expr="determined", hands=((-.45, 1.75 + .2 * sin(t * 8), .45), (.45 + .25 * sin(t * 6), 2.05 + .35 * sin(t * 9), .7)))
    book(m, b.hand[-1], rot(.45), .6, "#1793a5", "LAW")

# 3. ...one too many times: the king goes red, grips the armrests
@F.shot(F.w("one"), (view(O + V(-1.3, 2.5, -1.0), 9.8, 10, .5), view(O + V(-1.5, 2.3, -1.0), 8.6, 8, .5)), "gold")
def one(m, t, u):
    k = ease(F.w("one"), F.w("one") + 1., t)
    king_on_throne(m, t, O, yaw=.05, expr="determined", hands=((-.9, 1.5, .35), (.9, 1.5, .35)), bob=.03 * k * sin(t * 30), turn=-.15 * k)
    actor(m, t, PARR, O + V(.9, 0, 2.0), -.2, expr="determined", hands=((-.4, 1.7, .4), (.6 + .2 * sin(t * 7), 2.0, .6)))
    courtiers(m, t, 0, expr="neutral")

# 4. And he points at... Rizzly pops up beside the king's ear
@F.shot(F.w("And", 2), (view(O + V(-.6, 2.9, -2.6), 8.6, -12, .5), view(O + V(-.6, 2.9, -2.6), 7.6, -8, .5)), "gold")
def rizzly(m, t, u):
    k = ease(F.w("And", 2), F.w("And", 2) + .5, t)
    king_on_throne(m, t, O, yaw=.05, expr="surprised" if k < .3 else "smile", turn=-.45 * k, hands=((-.9, 1.5, .35), (.9, 1.5, .35)))
    actor(m, t, RIZZLY, O + V(-1.6, 0, -2.75), 1.3, expr="smile", lean=.2 * k, bob=.15 * ease(F.w("And", 2) - .1, F.w("And", 2) + .35, t),
          hands=((-.25 + .08 * sin(t * 16), 1.45, .5), (.25 - .08 * sin(t * 16), 1.45, .5)))

# 5. Paper to arrest the queen: the king holds the scroll and stamps the red seal
@F.shot(F.w("A", 2), (close(O + V(0, .18, -3.1), 6.6, 0, .1, 2.8), close(O + V(0, .18, -3.1), 5.8, 0, .1, 2.85)), "gold")
def arrest(m, t, u):
    s = ease(F.w("arrest") - .35, F.w("arrest"), t); seal = ease(F.w("arrest"), F.w("arrest") + .15, t)
    b = king_on_throne(m, t, O, yaw=0, expr="determined", hands=((-.55, 1.85, .5), (.55, 2.6 - .8 * s, .5 + .2 * s)))
    M = (b.hand[-1] + b.hand[1]) / 2 + V(0, .45, .7)
    scroll(m, M, ("ARREST", "THE", "QUEEN"), eye3, .62)
    ball(m, M + V(.35, -.55, .05), (.2 * seal, .2 * seal, .05 * seal), RED, eye3, .012)

# 6. Now, this is how the story was really told: a study, a big old history book
@F.shot(F.w("Now"), (view(D + V(0, 2.5, -.6), 6.6, -4, .6), view(D + V(0, 2.2, -.7), 5.6, -2, .5)), "candle")
def study_book(m, t, u):
    k = ease(F.w("Now") + .3, F.w("Now") + 1.1, t)
    book(m, D + V(0, 1.36, -.25), rot(0), 1.35, "#6b3d22", "HISTORY")                       # the big old history book
    actor(m, t, YOU, D + V(-.9, 0, .6), 1.0, wear=("ruff",), expr="determined", hands=((-.45, 1.8, .45), None), grab=(None, D + V(.05 + .2 * k, 1.9, -.2)))
    candle(m, t, D + V(1.2, 1.35, -.3), .55, 1.3)

# 7. Somebody dropped that paper: Rizzly struts past, the scroll slips out of his robe
@F.shot(F.w("Somebody"), (view(C + V(0, 2.5, 0), 11.5, -6, .5), view(C + V(0, 2.3, 0), 10.5, -2, .5)), "gold")
def dropped(m, t, u):
    S = F.w("Somebody")
    go(m, t, RIZZLY, C + V(-8.5, 0, 1.6), C + V(6.5, 0, 1.6), S, S + 1.9, expr="smile", hands=((-.4, 1.3, .2), (.4, 1.3, .2)))
    if t > S + .9:
        fall = ease(S + .9, S + 1.7, t); p = V(-1.45 + 1.2 * fall, .06 + 1.25 * (1 - fall) ** 2, 1.3)
        scroll(m, p, ("ARREST", "THE", "QUEEN"), roll(.3 * sin(t * 10) * (1 - fall)) @ tilt(fall * pi / 2), .55)

# 8. Somebody found it: a low camera by the paper, YOU's feet arrive and the hand reaches down
PP = C + V(-.25, .06, 1.3)
@F.shot(F.w("Somebody", 2), (view(PP + V(0, .3, 0), 4.6, 12, .7), view(PP + V(0, .3, 0), 4.0, 8, .6)), "gold")
def found(m, t, u):
    k = ease(F.w("found") - .05, F.w("found") + .35, t)
    scroll(m, PP, ("ARREST", "THE", "QUEEN"), tilt(pi / 2), .55)
    you(m, t, C + V(-.8, 0, 2.6), 2.2, expr="surprised", hands=((-.5, 1.7, .4), None), grab=None if k < .01 else (None, PP + V(0, .1, 0)))

# 9. And got to the queen: Parr reads the scroll, a hand over her mouth, and she sits down
@F.shot(F.w("And", 3), (view(O + V(0, 2.5, 0), 9.5, 10, .5), view(O + V(0, 2.3, 0), 8.5, 6, .5)), "gold")
def reads(m, t, u):
    seated = t > F.w("And", 3) + .6; at = O + V(0, 0, 1.0)
    if seated: chair(m, at, -.3, .95)
    b = actor(m, t, PARR, at, -.3, expr="surprised", seat=1.01 if seated else None, hands=((-.45, 1.75, .5), (.2, 2.75, .35)))
    scroll(m, b.hand[-1] + V(.3, .15, .35), ("ARREST", "THE", "QUEEN"), rot(-.3), .45)
    courtiers(m, t, 0)

# 10. History never wrote down who: the name is covered up
@F.shot(F.w("History"), (view(D + V(0, 2.0, -.5), 6.6, 6, .3), view(D + V(0, 1.9, -.5), 5.6, 3, .3)), "candle")
def history(m, t, u):
    box(m, D + V(0, 1.55, -.85), (.25, .4, .25), "#6b3d22")
    board(m, D + V(0, 1.72, -.5), "BY: ? ? ?", .8)
    candle(m, t, D + V(1.9, 1.35, -.3), .55, 1.3)
    question(m, D + V(-2.2, 2.7 + .12 * sin(t * 4), -.2), 1.3)

# 11. It was you: YOU turns slowly to the camera holding the paper, the red arrow on YOU
@F.shot(F.w("It", 3), (view(O + V(0, 2.5, 1.3), 7.6, 0, .45), view(O + V(0, 2.4, 1.3), 6.6, 0, .45)), "gold")
def it_was_you(m, t, u):
    k = ease(F.w("It", 3), F.w("It", 3) + 1.2, t)
    b = you(m, t, O + V(0, 0, 1.1), yaw=3.0 - 3.0 * k, hands=((-.45, 1.9, .55), (.45, 1.9, .55)), arrow=.62)
    scroll(m, (b.hand[-1] + b.hand[1]) / 2 + V(0, .05, .35), ("ARREST", "THE", "QUEEN"), eye3, .5)

# 12. RUN: YOU runs at the camera with the paper over the head, Rizzly turns round at the far end,
#     Secret Anne holds out a cup of water from the side
@F.shot(F.w("RUN"), (view(C + V(-.6, 2.3, 1.0), 8.2, -8, .5), view(C + V(-.4, 2.2, .6), 7.0, -6, .5)), "gold")
def run(m, t, u):
    b = go(m, t, YOU, C + V(-1.6, 0, -1.2), C + V(.6, 0, 3.6), F.w("RUN"), F.w("RUN") + .95, run=True, wear=("ruff",),
           hands=((-.3, 3.1, .35), (.3, 3.1, .35)), expr="surprised")
    scroll(m, b.hand[1] + V(.15, .25, .15), ("ARREST", "THE", "QUEEN"), eye3, .42)
    actor(m, t, RIZZLY, C + V(4.3, 0, -2.0), lerp(3.14, 0, ease(F.w("RUN") + .3, F.w("RUN") + 1., t)), expr="determined")
    W = C + V(-3.3, 1.0, -2.0)
    c = actor(m, t, CLEVES, C + V(-4.6, 0, -2.6), .5, s=.6, expr="smile", grab=(None, W), hands=((-.3, 1.6, .3), None))
    goblet(m, W + V(0, .05, 0), .2)

F.tag(F.w("Catherine"), F.w("one") - .1, "CATHERINE PARR")
F.tag(F.w("And", 2), F.w("A", 2) - .05, "RIZZLY")
F.stamp(F.w("really"), F.w("Somebody") - .05, "REALLY TOLD THIS WAY", "#e0262f", (.5, .13), .6)
F.cue(0, "chime"); F.cue(F.w("one"), "thump"); F.cue(F.w("And", 2), "whoosh"); F.cue(F.w("arrest"), "thump")
F.cue(F.w("Now"), "tap"); F.cue(F.w("dropped") + .6, "tap"); F.cue(F.w("found"), "chime"); F.cue(F.w("History"), "piano:57")
F.cue(F.w("It", 3), "chime"); F.cue(F.w("RUN"), "whoosh")
scene = F.scene(world)
