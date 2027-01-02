import sys; sys.path.insert(0, "stories")
from tudor import *
from math import atan2
F = TFilm("02-clock")
O = V(0, 0, 0)                                   # the great hall
P = O + V(-1.1, 0, 3.0)                          # where YOU stand
S0 = O + V(-5.6, 0, -.3)                         # Somers' stool
BG = [O + V(x, 0, z) for x, z in ((-7.4, -.6), (-6.1, 1.3), (5.8, -.5), (7.2, .9))]   # courtiers by the food tables
def world(m): hall_of_king(m, O)
def you(m, t, at=P, yaw=0, **kw):
    kw.setdefault("expr", "neutral")
    return actor(m, t, YOU, at, yaw, wear=("ruff",), **kw)
def face(p, q): return atan2(q[0] - p[0], q[2] - p[2])      # yaw that turns a person at p towards point q
def pulse(a, b, t): return sin(pi * (t - a) / (b - a)) if a < t < b else 0
def chatter(m, t, spots, first=0, expr="smile", look=None):
    for i, p in enumerate(spots):
        j = first + i; yaw = face(p, look) if look is not None else (1.0 if p[0] < 0 else -1.0)
        actor(m, t + j * .3, COURT[j], p, yaw, hands=((-.42, 1.5, .3), (.42 + .08 * sin(t * 9 + j), 1.6 + .2 * sin(t * 7 + j * 2), .35)), expr=expr, turn=.2 * sin(t * 2 + j), id=f"c{j}")
def gold_ring(m, p, r=.26, R=eye3):
    """A big gold ring facing the camera, with a blue jewel on top."""
    for i in range(14): a = 2 * pi * i / 14; ball(m, V(*p) + R @ V(r * cos(a), r * sin(a), 0), .07, GOLD, R, .012, 10, 8)
    ball(m, V(*p) + R @ V(0, r + .1, .05), .1, C("#5ad0ff"), R, .01)
def ruff_falls(m, t, s0):
    """YOU's white ruff floating slowly down to the floor after YOU has gone."""
    f = ease(s0, s0 + 1.7, t); p = V(.15 * sin(t * 4) * f, lerp(2.3, .12, f), 2.5)
    for i in range(14): a = 2 * pi * i / 14; ball(m, p + roll(1.2 * f) @ V(cos(a) * .32, sin(a) * .32, 0), .085, "#ffffff", eye3, .012, 10, 8)
def puff(m, t, p, s0):
    k = t - s0
    if k < 0 or k > .9: return
    for i in range(10): a = i * 2 * pi / 10; d = .15 + .7 * min(1, k * 2.5); ball(m, V(*p) + V(cos(a) * d, .2 * sin(a * 3) + .3 * k, sin(a) * d * .5), .3 * (1 - k / .9), "#ffffff", ink=.01, n=10, k=8)

# 1. Here's what nobody in this room knows.  YOU whispers to the camera.
@F.shot(0, (view(O + V(-.3, 2.4, -.5), 9.6, 4, .5), view(O + V(-.3, 2.4, -.5), 8.7, 4, .5)), "gold")
def whisper(m, t, u):
    lean = .25 * ease(F.w("nobody") - .2, F.w("nobody") + .25, t)
    king_on_throne(m, t, O, yaw=-.1, expr="smile", hands=((-.95, 1.5, .5), (.6, 1.75 + .25 * sin(t * 10), .35)), bob=.05 * abs(sin(t * 8)))
    chatter(m, t, BG)
    you(m, t, P, 0, lean=lean, hands=((-.6, 1.45, .35), (.3, 2.3, .75)), turn=.45 * sin(t * 3.4))

# 2. The king has three hundred and thirty-five days to live: he laughs, then coughs.
@F.shot(F.w("The"), (close(O + V(0, .18, -3.1), 6.2, -8, -.1, 3.0), close(O + V(0, .18, -3.1), 5.2, -4, -.1, 3.05)), "gold")
def laughing(m, t, u):
    cough = pulse(3.3, 3.9, t)
    b = king_on_throne(m, t, O, yaw=-.1, expr="smile", hands=((-.95, 1.6, .5), (.45, 2.45 + .12 * sin(t * 9), .9)), nod=.2 * cough, bob=.05 * abs(sin(t * 9)))
    goblet(m, b.hand[1] - V(0, .15, 0), .8)

# 3. Henry's crown slips, and he does not notice. A candle burns down beside him.
@F.shot(F.w("to"), (close(O + V(0, .18, -3.1), 5.0, -6, -.1, 3.2), close(O + V(0, .18, -3.1), 4.4, -3, -.1, 3.2)), "gold")
def crown_slip(m, t, u):
    s = ease(F.w("to"), F.w("to") + .9, t)
    b = king_on_throne(m, t, O, yaw=-.1, drop=("crown",), expr="smile", hands=((-.95, 1.55, .5), (.7, 1.75, .35)), turn=.08 * sin(t * 1.3))
    crown_prop(m, b.top - V(0, .22, 0), .75, roll(-.5 * s))
    candle(m, t, O + V(2.4, 0, -2.6), .95 - .25 * u, 1.0)

# 4. YOU: both hands over the mouth, eyes wide, shaking the head.
@F.shot(F.w("And", 2), (close(P, 4.6, -10, .05, 2.45, .88), close(P, 3.9, -6, .05, 2.5, .88)), "gold")
def hands_mouth(m, t, u):
    you(m, t, P, 0, hands=((-.25, 2.45, .75), (.25, 2.45, .75)), turn=.5 * sin(t * 13), expr="surprised")

# 5. A courtier lifts a finger to speak. On "die" two guards slide in from both sides.
@F.shot(F.w("Saying"), (view(O + V(-2.6, 2.3, .6), 10.5, 10, .5), view(O + V(-2.6, 2.3, .6), 9.6, 10, .5)), "gold")
def saying(m, t, u):
    said = F.w("die"); talking = t < said + .1
    chatter(m, t, BG, first=1)
    actor(m, t, COURT[0], O + V(-4.4, 0, .4), .9, hands=((-.45, 1.5, .3), (.25, 2.5 + .1 * sin(t * 6), .55)), expr="surprised" if talking else "smile")
    go(m, t, GUARDS[0], O + V(-8.2, 0, 1.6), O + V(-3.3, 0, 1.6), said - .5, said + .6, yaw=1.57)
    go(m, t, GUARDS[1], O + V(8.2, 0, 1.6), O + V(3.6, 0, 1.6), said - .5, said + .6, yaw=-1.57)
    king_on_throne(m, t, O, expr="determined")

# 6. Tighter: the guards lean in. TREASON.
@F.shot(F.w("treason"), (view(O + V(-2.6, 2.3, .6), 8.6, 10, .5), view(O + V(-2.6, 2.3, .6), 7.6, 8, .5)), "gold")
def treason(m, t, u):
    lean = .22 + .05 * sin(t * 5)
    guard(m, t, O + V(-3.3, 0, 1.5), .8, 0, lean=lean, expr="determined")
    guard(m, t, O + V(3.3, 0, 1.5), -.8, 1, lean=lean, expr="determined")
    actor(m, t, COURT[0], O + V(-4.4, 0, .4), .9, hands=((-.45, 1.5, .3), (.25, 2.5, .55)), expr="smile")
    chatter(m, t, BG, first=1)
    king_on_throne(m, t, O, expr="determined")
F.stamp(F.w("treason"), F.w("That's") - .05, "TREASON", "#e0262f", (.5, .14), 1.0)

# 7. A guard holds up the official scroll: NO SAYING THAT.
@F.shot(F.w("That's"), (view(O + V(0, 2.9, 1.2), 8.4, 0, .4), view(O + V(0, 2.9, 1.2), 7.6, 0, .4)), "gold")
def law(m, t, u):
    guard(m, t, O + V(0, 0, .6), 0, 0, pole=False, expr="determined", hands=((-.6, 2.7, .5), (.6, 2.7, .5)))
    scroll(m, O + V(0, 1.85, 1.35), ("NO", "SAYING", "THAT"), eye3, .8)
F.stamp(F.w("actual"), F.w("So") - .05, "REAL LAW", "#e0262f", (.2, .2), .7)

# 8. So: YOU alone on the red carpet; the whole hall looks at you; 335 hangs over the throne.
@F.shot(F.w("So"), (view(O + V(0, 2.2, 0), 15.5, 0, 2.5), view(O + V(0, 2.2, 0), 14.3, 0, 2.5)), "gold", ext=13)
def alone(m, t, u):
    you(m, t, O + V(0, 0, 4.6), 0, hands=((-1.0, 2.0 + .1 * sin(t * 5), .3), (1.0, 2.0 + .1 * sin(t * 5 + 1), .3)), expr="surprised", bob=.05 * abs(sin(t * 7)))
    board(m, O + V(0, 5.6, -4.7), "335", 1.6, "#fff6e0", "#1f1a28")
    king_on_throne(m, t, O, expr="surprised")
    chatter(m, t, BG, look=O + V(0, 2.4, 3.0), expr="surprised")

# 9. Don't get married: YOU jumps back from the ring; Henry kneels (on a cushion) with it.
@F.shot(F.w("Don't"), (view(O + V(-.2, 2.2, 1.4), 10.2, 4, .5), view(O + V(-.2, 2.2, 1.4), 9.2, 4, .5)), "gold")
def ring_scene(m, t, u):
    j = ease(F.w("Don't") - .05, F.w("Don't") + .3, t); a = ease(F.w("Don't") + .2, F.w("Don't") + .5, t)
    cushion(m, O + V(1.4, 0, 1.8), .8)
    hk = actor(m, t, HENRY, O + V(1.4, 0, 1.8), -.5, seat=.36, expr="smile", hands=((-.6, 1.6, .3), (.5, 2.6, .9)))
    gold_ring(m, hk.hand[1], .26)
    you(m, t, O + V(-1.2 - 1.3 * j, 0, 2.6), .5, bob=.5 * sin(pi * j), hands=((-.6 + .95 * a, 1.9, .55), (.6 - .95 * a, 1.9, .55)), expr="surprised")
F.cue(F.w("Don't"), "pop")

# 10. Don't get arrested: YOU tiptoes past two sleeping guards.
@F.shot(F.w("Don't", 2), (view(O + V(-.6, 2.0, 1.6), 10.6, 18, .5), view(O + V(-.6, 2.0, 1.6), 9.6, 14, .5)), "gold")
def tiptoe(m, t, u):
    guard(m, t, O + V(-1.6, 0, .9), .3, 0, expr="squint", nod=.45, lean=.22)
    guard(m, t, O + V(2.2, 0, .9), -.3, 1, expr="squint", nod=.45, lean=.22)
    go(m, t, YOU, O + V(-3.6, 0, 2.9), O + V(3.4, 0, 2.9), F.w("Don't", 2), 19.0, yaw=1.57, expr="neutral", wear=("ruff",))

# 11. Keep your head: YOU presses the hair down with both hands, proud.
@F.shot(F.w("Keep"), (close(P, 4.4, -6, .05, 2.75, .88), close(P, 3.7, -3, .05, 2.8, .88)), "gold")
def keep(m, t, u):
    j = .035 * sin(t * 26)
    you(m, t, P, 0, hands=((-.3, 2.95 + j, .25), (.3, 2.95 + j, .25)), expr="smile", turn=.05 * sin(t * 3), nod=-.05)

# 12. The court jester: Somers on a stool with BETS, coins, courtiers holding out money.
@F.shot(F.w("The", 5), (view(O + V(-.6, 2.3, 0), 12, 12, .5), view(O + V(-.6, 2.3, 0), 11, 10, .5)), "gold")
def bets(m, t, u):
    box(m, S0 + up * .275, (.9, .55, .9), "#6f4526")
    sm = actor(m, t, SOMERS, S0, 1.1, seat=.55, expr="smile", hands=((-.6, 1.9, .3), (.55, 2.2 + .1 * sin(t * 7), .45)))
    board(m, S0 + V(1.0, 1.35, .75), "BETS", .42, "#fff6e0", "#1f1a28")
    coins(m, t, O + V(-5.6, 4.2, -.3), F.w("bets") - .1)
    for i, (x, z) in enumerate(((3.6, -.6), (5.2, .9), (6.8, -.2))):
        b = actor(m, t + i * .2, COURT[i + 1], O + V(x, 0, z), -1.0, hands=((-.4, 1.5, .3), (.55, 1.75 + .1 * sin(t * 8 + i), .95)), expr="smile", id=f"m{i}")
        cyl(m, b.hand[1] + V(0, .05, 0), .12, .03, GOLD)
F.tag(F.w("court"), F.w("Nobody", 2) - .05, "WILL SOMERS, JESTER")

# 13. Nobody gives you more than a week: Somers shakes his head; YOU peeks in, offended.
@F.shot(F.w("Nobody", 2), (close(S0, 4.7, 14, .1, 1.95, .95), close(S0, 4.1, 10, .1, 1.95, .95)), "gold")
def weekly(m, t, u):
    box(m, S0 + up * .275, (.9, .55, .9), "#6f4526")
    sm = actor(m, t, SOMERS, S0, 1.1, seat=.55, expr="determined", turn=.5 * sin(t * 11), hands=((-.6, 1.9, .3), (.55, 2.3, .6)))
    board(m, S0 + V(.95, 1.95, .9), "1 WEEK", .4, "#fff6e0", "#1f1a28")
    you(m, t, S0 + V(2.1, 0, .2), -.5, hands=((-.7, 1.4, .2), (.7, 1.4, .2)), expr="determined")

# 14. Hit subscribe: YOU points down at a big red board on the floor, bouncing.
@F.shot(F.w("Hit"), (view(O + V(0, 1.6, 2.8), 8.2, 0, .3), view(O + V(0, 1.6, 2.8), 7.3, 0, .3)), "gold")
def subscribe(m, t, u):
    for x in (-1.2, 1.2): rod(m, O + V(x, 0, 3.45), O + V(x, 1.0, 3.45), .06, "#5a3423")
    board(m, O + V(0, 1.15, 3.5), "SUBSCRIBE", .5, "#e0262f", "#ffffff")
    you(m, t, O + V(0, 0, 2.5), 0, bob=.18 * abs(sin(t * 9)), hands=((-.3, 1.05, 1.0), (.3, 1.05, 1.0)), expr="smile")
F.cue(F.w("Hit"), "chime")

# 15. so: YOU is suddenly gone. Only the ruff falls; the sign stays; Anne looks in from the window.
@F.shot(F.w("so", 2), (view(O + V(0, 1.6, 2.8), 8.2, 0, .3), view(O + V(0, 1.6, 2.8), 7.3, 0, .3)), "gold")
def vanish(m, t, u):
    s = F.w("so", 2)
    rod(m, O + V(-1.2, 0, 3.45), O + V(-1.2, 1.0, 3.45), .06, "#5a3423"); rod(m, O + V(1.2, 0, 3.45), O + V(1.2, 1.0, 3.45), .06, "#5a3423")
    board(m, O + V(0, 1.15, 3.5), "SUBSCRIBE", .5, "#e0262f", "#ffffff")
    ruff_falls(m, t, s); puff(m, t, O + V(0, 1.3, 2.5), s)
    secret_anne(m, t, O, 0)
F.cue(F.w("so", 2), "whoosh")

F.cue(F.w("hundred"), "tap"); F.cue(F.w("die"), "thump"); F.cue(F.w("treason"), "thump"); F.cue(F.w("That's"), "whoosh"); F.cue(F.w("bets"), "cheer")
F.days((F.w("Three"), 335), (99, 335))
scene = F.scene(world)
