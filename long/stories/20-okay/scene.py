import sys; sys.path.insert(0, "stories")
from tudor import *
F = TFilm("20-okay")
O, A, B, G = V(0, 0, 0), V(100, 0, 0), V(200, 0, 0), V(300, 0, 0)     # hall, garden, bedroom, gallery
def world(m): hall_of_king(m, O); garden_of_king(m, A); bedroom(m, B); gallery(m, G)
def you(m, t, at, yaw=0, **kw): return actor(m, t, YOU, at, yaw, wear=("ruff",), **kw)
def kf(t, *keys):
    """Key poses (time, value): eased between neighbouring keys, held before and after."""
    for (ta, va), (tb, vb) in zip(keys, keys[1:]):
        if t <= tb: s = ease(ta, tb, t); return tuple(lerp(x, y, s) for x, y in zip(va, vb))
    return keys[-1][1]
def courtiers(m, t, cheer=0, expr="smile", look=0):
    court(m, t, [O + V(x, 0, z) for x, z in ((-3.6, .2), (-4.3, 1.9), (3.7, .4), (4.2, 1.9))], cheer=cheer, expr=expr, look=look)

# 1. You did it! YOU jumps on the red carpet, confetti, courtiers cheer.
@F.shot(0, (view(O + V(0, 2.7, 2), 9.5, 0, .5), view(O + V(0, 2.7, 2), 8.6, 0, .5)), "gold", ext=13)
def you_did_it(m, t, u):
    hop = abs(sin(t * 8)) * .55 * ease(0, .15, t)
    you(m, t, O + V(0, 0, 2.3), 0, expr="smile", bob=hop, hands=((-1, 3.1 + .15 * sin(t * 16), .3), (1, 3.1 + .15 * sin(t * 16 + 1), .3)))
    courtiers(m, t, cheer=1, expr="smile")
    confetti(m, t, O + V(0, 6.2, 2.4), .1, 70, 3.2)
F.cue(F.w("did"), "cheer")

# 2. Three hundred and thirty-five days: YOU throws the board with 335 into the air.
@F.shot(F.w("Three"), (view(O + V(0, 3.1, 2.3), 10.5, 8, .4), view(O + V(0, 3.1, 2.3), 9.4, 4, .4)), "gold")
def three_hundred(m, t, u):
    k = ease(F.w("Three") + .2, F.w("Three") + .7, t)
    fl = sat((t - F.w("Three") - .7) / 1.5)
    b = you(m, t, O + V(0, 0, 2.3), 0, expr="determined", hands=((-.5, 1.8, .4), (.5, 1.6 + 1.7 * k, .4)))
    S = b.hand[1]; T = O + V(.8, 4.7, 2.3)
    p = S + (T - S) * fl + up * 2.2 * sin(pi * fl)
    courtiers(m, t, cheer=.3)
F.stamp(F.w("Three"), F.w("You", 2) - .05, "335 / 335", "#1f8a55", (.5, .13), .95)

# 3. You never became number seven: the gold 7 falls when YOU kicks it lightly.
@F.shot(F.w("You", 2), (view(O + V(0, 2.5, -.6), 8.6, 12, .5), view(O + V(0, 2.5, -.6), 7.8, 8, .5)), "gold")
def seven(m, t, u):
    K0 = 4.4; fall = ease(K0, K0 + .45, t); H = 2.6 + .288
    R = roll(-fall * 1.45); P0 = O + V(0, .24, -1.7)
    board(m, P0 + R @ V(0, H / 2, 0), "7", 2.6, "#ffd21f", "#1f1a28", R)
    kick = ease(K0 - .3, K0 + .1, t) * (1 - ease(K0 + .3, K0 + .7, t))
    you(m, t, O + V(.4, 0, .6), .3, expr="determined", lean=.3 * kick, hands=((-.6, 1.6, .3), (.6, 1.9 + .3 * kick, .4)))
    courtiers(m, t, expr="surprised")
F.cue(4.4, "tap")

# 4. Number two: six walked out alive. PARR walks into the sun with a suitcase; YOU waves.
@F.shot(F.w("Number", 2), (view(A + V(-.5, 2.4, -2.5), 13.5, 14, .6), view(A + V(-.5, 2.4, -2.5), 12.5, 10, .6)), "sunny", ext=13)
def parr_out(m, t, u):
    a, b = A + V(0, 0, -5.6), A + V(-1.2, 0, .2)
    t0, t1 = F.w("Number", 2) + .2, F.w("And", 2) - .2
    go(m, t, PARR, a, b, t0, t1, expr="smile", hands=((-.45, 1.6, .3), (.5, 1.2, .35)))
    pos = lerp(a, b, ease(t0, t1, t))
    box(m, pos + V(.55, .9, .3), (1.1, .75, .4), "#8a4a26")
    you(m, t, A + V(2.4, 0, -.6), 0, expr="smile", hands=((-.5, 1.7, .3), (.5, 2.9 + .25 * sin(t * 13), .35)))
F.tag(F.w("Number", 2), F.w("And", 2) - .05, "CATHERINE PARR")

# 5. And your head is still on: YOU touches his head, then holds it.
P = O + V(0, 0, 2.6)
@F.shot(F.w("And", 2), (close(P, 4.6, -12, .0, 2.55, .88), close(P, 3.8, -12, .0, 2.6, .88)), "gold")
def still_on(m, t, u):
    L = kf(t, (7.9, (-.8, 1.9, .5)), (8.3, (-.62, 2.72, .1)), (9.6, (-.64, 2.78, .1)))
    R = kf(t, (8.4, (.8, 1.9, .5)), (8.75, (.62, 2.72, .1)), (8.95, (0, 3.45, .05)), (9.4, (.6, 2.8, .1)))
    you(m, t, P, 0, expr="determined", lean=.05, hands=(L, R))
F.cue(F.w("head"), "squeak"); F.cue(F.w("still"), "chime")

# 6. The jester bet on a week: SOMERS sinks down behind the 1 WEEK board.
JB = O + V(2.6, 1.6, 2.9)
@F.shot(F.w("The"), (view(O + V(2.4, 2.2, 2.6), 8.4, 4, .3), view(O + V(2.4, 2.0, 2.6), 7.6, 2, .3)), "gold")
def jester(m, t, u):
    s = ease(F.w("jester") + .3, F.w("Pay") - .2, t); seat = lerp(2.1, 1.3, s)
    for x in (JB[0] - 1.7, JB[0] + 1.7): rod(m, V(x, 0, 2.9), V(x, JB[1] - .79, 2.9), .05, "#6b4326")
    board(m, JB, "1 WEEK", 1.3, "#ffd21f", "#e0262f")
    box(m, V(2.6, seat / 2, 1.9), (1.1, seat, 1.1), "#6b4326")
    actor(m, t, SOMERS, V(2.6, 0, 1.9), 0, seat=seat, expr="smile", hands=((-.5, 1.6, .3), (.5, 1.6, .3)))
F.tag(F.w("jester"), F.w("Pay") - .05, "THE JESTER")

# 7. Pay up, buddy: SOMERS pours a moneybag of coins into YOU's open hand.
@F.shot(F.w("Pay"), (view(O + V(.6, 2.4, 2.2), 8.6, 6, .3), view(O + V(.6, 2.3, 2.2), 7.8, 4, .3)), "gold")
def pay(m, t, u):
    b = actor(m, t, SOMERS, O + V(2.2, 0, 2.0), -.3, expr="smile", hands=((-.3, 2.0, .3), (.9, 2.3, .8)))
    bag = b.hand[1]; moneybag(m, bag + V(0, .25, 0), .9)
    coins(m, t, bag + V(0, .6, 0), F.w("Pay") + .3, 26)
    you(m, t, O + V(-.6, 0, 2.6), .3, expr="smile" if t > F.w("buddy") else "surprised", hands=((-.5, 1.6, .3), (1.3, 1.5, .9)))
F.cue(F.w("Pay"), "clang")

# 8. And that seventh envelope: the chest opens by itself in the dark bedroom.
@F.shot(F.w("And", 3), (view(B + V(-3, 1.9, 1.2), 8.2, 12, .5), view(B + V(-3, 1.9, 1.2), 7.4, 8, .5)), "candle", ext=12)
def chest_opens(m, t, u):
    op = ease(F.w("And", 3) + .4, F.w("And", 3) + 1.3, t)
    chest(m, B + V(-4, 0, 1.5), op, 0, 1.0)
    if op > .05: box(m, B + V(-4, .95, 1.5), (1.45 * op + .05, .03, .9), C("#fff6c8", True), ink=0)
    you(m, t, B + V(-1.0, 0, 2.9), -.7, expr="surprised", turn=-.5, hands=((-.5, 1.7, .5), (.5, 1.5, .5)))

# 9. It isn't empty anymore: a paper corner sticks out of envelope 7 in YOU's hands.
@F.shot(F.w("It", 2), (close(B + V(-1.8, 0, 2.8), 7.0, 0, .2, 2.1, .88), close(B + V(-1.8, 0, 2.8), 6.6, 0, .2, 2.1, .88)), "candle")
def not_empty(m, t, u):
    b = you(m, t, B + V(-1.8, 0, 2.8), 0, expr="surprised", hands=((-.45, 1.3, .5), (.45, 1.3, .6)))
    E = (b.hand[-1] + b.hand[1]) / 2 + V(0, 0, .05); k = ease(F.w("It", 2), F.w("It", 2) + .8, t)
    sheet(m, E + V(0, .33 + .06 * k, -.05), ("",), eye3, .45)
    envelope(m, E, 7, eye3, 1.0)

# 10. One word: YOU pulls the sheet out; we see only its blank back.
@F.shot(F.w("One"), (view(B + V(-1.8, 1.8, 2.8), 6.4, 0, .2), view(B + V(-1.8, 1.8, 2.8), 5.6, 0, .2)), "candle")
def one_word(m, t, u):
    k = ease(F.w("One"), F.w("One") + .7, t)
    b = you(m, t, B + V(-1.8, 0, 2.8), 0, expr="surprised", hands=((-.45, 1.3, .5), (.75, 1.3 + .5 * k, .6)))
    envelope(m, b.hand[-1] + V(0, 0, .05), 7, eye3, .8)
    sheet(m, b.hand[1] + V(.55, .6, -.05), ("",), rot(pi), .9)

# 11. Okay: the sheet turns to the camera with OKAY on it.
@F.shot(F.w("Okay"), (view(B + V(-1.8, 2.4, 2.8), 5.6, 0, .2), view(B + V(-1.8, 2.3, 2.8), 5.0, 0, .2)), "candle")
def okay(m, t, u):
    k = ease(F.w("Okay") - .05, F.w("Okay") + .35, t)
    b = you(m, t, B + V(-1.8, 0, 2.8), 0, expr="surprised", hands=((-.45, 1.3, .5), (.75, 1.8, .6)))
    sheet(m, b.hand[1] + V(.55, .6, -.05), ("OKAY",), rot(pi * (1 - k)), 1.0)
F.cue(F.w("Okay"), "piano:60"); F.cue(F.w("Okay"), "pop")

# 12. So, who wrote the letters? YOU thinks; six letters lie on the floor.
SPOTS6 = ((.6, .2, 1.0, 1), (1.2, 2.8, 2.0, 2), (4.2, .1, 3.0, 3), (4.6, 2.6, 1.0, 4), (2.0, -.8, 3.0, 5), (3.6, 3.6, 3.4, 6))
@F.shot(F.w("So"), (view(B + V(2.6, 2.2, 1.3), 8.2, 10, .4), view(B + V(2.6, 2.1, 1.3), 6.8, 6, .4)), "candle", ext=12)
def thinking(m, t, u):
    for x, z, _, n in SPOTS6: envelope(m, B + V(x, .03, z), n, tilt(-1.15), .85)
    you(m, t, B + V(2.6, 0, 1.3), 0, expr="determined", turn=.3, hands=((-.5, 1.6, .5), (.28, 2.4, .3)))

# 13. Four of those wives were gone: gallery, candles in the empty frames.
@F.shot(F.w("Four"), (view(G + V(-7.8, 2.4, -1.2), 12.5, 0, .5), view(G + V(7.8, 2.4, -1.2), 12.5, 0, .5)), "candle", ext=12)
def gone(m, t, u):
    for n in (1, 2, 3, 5): candle(m, t, frame_spot(n, G) + V(0, 0, .9), 1.1, 1.3)

# 14. Number three: PARR in frame 6 shakes her head: not me.
@F.shot(F.w("Number", 3), (view(G + V(11, 2.9, -1.2), 10.5, -4, .4), view(G + V(11, 2.8, -1.2), 9.6, -6, .4)), "candle", ext=12)
def not_me(m, t, u):
    w = ease(F.w("Number", 3) + .2, F.w("Number", 3) + .5, t)
    actor(m, t, PARR, frame_spot(6, G) + V(0, 0, .7), 0, expr="determined", turn=.5 * sin(t * 11) * w, hands=((-.6, 2.0, .35), (.6, 2.0, .35)))

# 15. So that only leaves one: frame 4 is empty; her gold-cuffed hand taps YOU's shoulder; her face is never shown.
@F.shot(F.w("So", 2), (view(G + V(1.6, 2.8, -2.2), 13, 0, .5), view(G + V(2.0, 2.6, -2.0), 9.5, 0, .4)), "gold", ext=12)
def so_one(m, t, u):
    Y = G + V(-.3, 0, -1.6)
    you(m, t, Y, .15, expr="surprised", hands=((-.5, 1.7, .4), (.5, 1.7, .4)))
    k = ease(F.w("So", 2) + .6, F.w("So", 2) + 1.2, t)
    C_ = G + V(2.3, 0, .1)
    b = actor(m, t, CLEVES, C_, pi, expr="neutral", hands=((-.5, 1.6, .3), (-.2, 2.0, .6)), grab=(None, Y + V(.35, 2.1, .1)) if k > .5 else None)
    ball(m, b.hand[-1], .13, GOLD, ink=.01)
F.cue(F.w("So", 2), "clang")

F.days((0, 0), (3, 0))
scene = F.scene(world)
