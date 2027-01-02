import sys; sys.path.insert(0, "stories")
from tudor import *
F = TFilm("18-garden")
O = V(0, 0, 0)
HF = O + V(-4.2, 0, -2.0)          # Henry on the bench (feet)
PF = O + V(-2.3, 0, -2.0)          # Parr on the bench
YF = O + V(2.4, 0, -0.9)           # YOU, beside the bench
SF = O + V(-5.6, 0, .6)            # Somers the jester
AF = O + V(3.4, 0, -3.4)           # Anne of Cleves, small, leaning on the hedge
ZR = 4.6                           # Rizzly's spot at the front of the lawn
RZ = V(-4.4, .12, 4.3)             # where Rizzly gets cooked (on the pan)
COOKP = V(-2.6, 0, 2.6)            # the cook, behind Rizzly
MARCH = (4.41, 7.0)                # the guards march in from the palace gate
GP = [(-2.4, 3.3, 0), (0, 3.3, 0), (2.4, 3.3, 0), (-3.0, 1.9, 1), (-1.0, 1.9, 1), (1.0, 1.9, 1), (3.0, 1.9, 1), (-1.8, .5, 2), (1.8, .5, 2)]

def world(m): garden_of_king(m, O)
def you(m, t, at=YF, yaw=0., chew=True, **kw):
    """YOU in the yellow hoodie; cheeks full of cake while chew."""
    return actor(m, t, YOU, at, yaw, wear=("ruff", *(("bulgeR", "bulgeL") if chew else ())), **kw)
def plate(m, b, bite=.7):
    """A plate with cake held in the left hand."""
    p = b.hand[-1] + V(0, .06, 0); cyl(m, p, .36, .05, "#ffffff"); cake(m, p + up * .05, bite)
def sitters(m, t, eh="smile", ep="smile"):
    """Henry and Parr on the bench."""
    h = actor(m, t, HENRY, HF, 0, seat=.98, expr=eh, hands=((-.55, 1.45, .4), (.6, 1.6, .4)))
    p = actor(m, t, PARR, PF, 0, seat=.98, expr=ep, hands=((-.45, 1.45, .35), (.45, 1.55, .5)))
    return h, p
def block(m, t, yaw=0., turn=0., bump=0., pat=False, expr="determined"):
    """The nine guards. They march in on MARCH, then stand in three rows (the front two with poles)."""
    for j, (x, z, row) in enumerate(GP):
        side = -1 if x < 0 else 1
        kw = {}; y = yaw
        if pat and j == 0:
            y = pi * (1 - ease(17.35, 17.7, t)); pk = ease(17.45, 17.6, t) * (1 - ease(17.9, 18.1, t))
            kw["hands"] = ((-.5, 1.3, .1), (.3 + .1 * sin(t * 24) * pk, 1.6 + .25 * sin(t * 24) * pk, .35 + .35 * pk))
        b = go(m, t, GUARDS[j % 3], V(x * .3, 0, z - 13), V(x + bump * -side, 0, z), *MARCH, yaw=y, turn=turn * -side, id=f"guard{j}", expr=expr, **kw)
        if row < 2: halberd(m, b.hand[1])

# 1. Next day, sunny lawn: everybody is relaxed
@F.shot(0, (view(O + V(-1.0, 1.6, -.6), 12.6, 0, .6), view(O + V(-1.0, 1.6, -.6), 11.4, 0, .6)), "sunny", ext=13)
def nextday(m, t, u):
    h = actor(m, t, HENRY, HF, 0, seat=.98, expr="smile", nod=-.3, bob=.05 * abs(sin(t * 9)), hands=((-.5, 1.4, .4), (.9, 1.9 + .2 * sin(t * 7), .4)))
    p = actor(m, t, PARR, PF, 0, seat=.98, expr="smile", hands=((-.45, 1.45, .35), (.4, 1.75, .7)))
    g = (t * .6) % 1; grape = p.hand[1] + (h.head + V(0, -.15, .35) - p.hand[1]) * g + V(0, .45 * sin(pi * g), 0)
    ball(m, grape, .05, "#6a2f8f", ink=.008, n=8, k=5)
    for i in range(3):
        v = (t * .9 + i / 3) % 1; ball(m, SF + V((i - 1) * .3, 2.0 + 1.3 * 4 * v * (1 - v), 0), .1, ("#ff4f6e", "#ffd21f", "#3a6ea8")[i], ink=.01, n=8, k=5)
    actor(m, t, SOMERS, SF, .5, expr="smile", hands=((-.5, 1.6, .3), (.5, 1.6, .3)))
    b = you(m, t, at=YF, yaw=-1.0, expr="smile", hands=((-.55, 1.75, .6), (.55, 1.45, .6))); plate(m, b)
# 2. But nobody told Rizzly. YOU stops chewing.
@F.shot(F.w("But"), (close(YF, 5.4, -8, .15, 2.45, .88), close(YF, 4.6, -8, .15, 2.5, .88)), "sunny")
def but(m, t, u):
    k = ease(F.w("But") + .3, F.w("But") + .7, t)
    b = you(m, t, at=YF, yaw=0, chew=t < F.w("But") + .5, expr="surprised", turn=.75 * k, hands=((-.55, 1.75, .6), (.25 + .2 * k, 2.3 + .15 * k, .35 + .2 * k)))
    plate(m, b)
# 3. He marches in
@F.shot(F.w("He"), (view(O + V(0, 1.9, -3.5), 10.5, 0, .8), view(O + V(0, 1.9, -3.5), 9.4, 0, .8)), "sunny", ext=13)
def he(m, t, u):
    go(m, t, RIZZLY, V(0, 0, -9.0), V(0, 0, ZR), *MARCH, expr="determined", lean=.1)
    block(m, t)
# 4. with forty guards
@F.shot(F.w("with"), (view(O + V(0, 2.2, 1.2), 9.6, 0, 5.), view(O + V(0, 2.2, 1.2), 8.6, 0, 5.)), "sunny", ext=13)
def forty(m, t, u):
    sitters(m, t, "smile", "smile")
    go(m, t, RIZZLY, V(0, 0, -9.0), V(0, 0, ZR), *MARCH, expr="determined", lean=.1)
    block(m, t)
F.stamp(F.w("with"), F.w("I") - .05, "40 GUARDS", "#e0262f", (.5, .13), .8)
# 5. I am here to arrest, Rizzly
@F.shot(F.w("I"), (close(V(0, 0, ZR), 4.2, -6, .15, 2.55, 1.05), close(V(0, 0, ZR), 3.7, -6, .15, 2.6, 1.05)), "sunny")
def arrest(m, t, u):
    b = actor(m, t, RIZZLY, V(0, 0, ZR), 0, expr="determined", lean=.1, hands=((-.55, 1.6, .5), (.3, 2.4, 1.5)))
    scroll(m, b.hand[-1], ("ARREST",), eye3, .5)
# 6. his view: the queen's court, in silence
@F.shot(F.w("the", 2), (view(O + V(-.6, 1.05, -2.0), 8.6, 0, 1.3), view(O + V(-.6, 1.05, -2.0), 7.8, 0, 1.3)), "sunny")
def pov(m, t, u):
    h, p = sitters(m, t, "surprised", "surprised")
    ball(m, p.hand[1] + V(0, .06, 0), .05, "#6a2f8f", ink=.008, n=8, k=5)
    you(m, t, at=YF, yaw=0, chew=False, expr="surprised", hands=((-.55, 1.75, .6), (.3, 1.9, .5)));
# 7. KNAVE!  Henry jumps up
def henry_up(m, t, expr="determined"):
    t0 = F.w("KNAVE"); hop = 1.1 * sin(pi * min(1, max(0, (t - t0) / .45))); k = ease(t0, t0 + .2, t)
    return actor(m, t, HENRY, HF + V(0, hop, .6 * k), 0, expr=expr, hands=((-.75, 1.45 + .2 * sin(t * 10), .35), (.6, 2.2 + .35 * sin(t * 16), .45)))
@F.shot(F.w("KNAVE"), (close(HF + V(0, 0, .6), 6.4, -8, .15, 2.45, 1.12), close(HF + V(0, 0, .6), 5.6, -8, .15, 2.5, 1.12)), "sunny")
def knave(m, t, u):
    henry_up(m, t)
F.stamp(F.w("KNAVE"), F.w("BEAST") - .05, "KNAVE!", "#ffd21f", (.22, .2), 1.)
# 8. BEAST!  the other side
@F.shot(F.w("BEAST"), (close(HF + V(0, 0, .6), 6.0, 30, .15, 2.45, 1.12), close(HF + V(0, 0, .6), 5.3, 30, .15, 2.5, 1.12)), "sunny")
def beast(m, t, u):
    henry_up(m, t)
F.stamp(F.w("BEAST"), F.w("FOOL") - .05, "BEAST!", "#ffd21f", (.78, .2), 1.)
# 9. FOOL!  Rizzly gets blown back, his cap flies off
@F.shot(F.w("FOOL"), (close(V(0, 0, ZR), 3.8, -6, .15, 2.5, 1.05), close(V(0, 0, ZR), 3.3, -6, .15, 2.55, 1.05)), "sunny")
def fool(m, t, u):
    k = ease(F.w("FOOL"), F.w("FOOL") + .45, t)
    b = actor(m, t, RIZZLY, V(0, 0, ZR), 0, expr="surprised", lean=-.35 * k, drop=("flatcap",), hands=((-.5, 2.0, .4), (.6, 2.2, .3)))
    ball(m, b.head + V(1.3 * k, .4 + 1.2 * k - 1.3 * k * k, 0), (.32, .1, .34), "#2b2a3c", rot(t * 9))
F.stamp(F.w("FOOL"), F.w("That's") - .05, "FOOL!", "#e0262f", (.5, .13), 1.)
# 10. That's the real quote: YOU holds up the history book
@F.shot(F.w("That's"), (close(YF, 6.0, 0, .15, 2.3, .88), close(YF, 5.2, 0, .15, 2.35, .88)), "sunny")
def quote(m, t, u):
    b = you(m, t, at=YF, yaw=0, expr="determined", hands=((-.35, 1.8, .5), (.3, 2.25, .75)), turn=-.3)
    book(m, b.hand[1] + V(.5, -.05, .25), eye3, .6, "#8a2b2b", "HISTORY")
F.cue(F.w("real"), "chime")
F.stamp(F.w("real"), F.w("Forty", 2) - .05, "REAL QUOTE", "#ffd21f", (.5, .13), .8)
# 11. Forty guards look at each other
@F.shot(F.w("Forty", 2), (view(O + V(0, 1.6, 1.4), 10.5, 0, 2.4), view(O + V(0, 1.6, 1.4), 9.4, 0, 2.4)), "sunny", ext=13)
def looks(m, t, u):
    actor(m, t, RIZZLY, V(0, 0, ZR), 0, expr="determined", hands=((-.6, 1.5, .3), (.6, 1.5, .3)))
    block(m, t, turn=.45)
# 12. Turn around
@F.shot(F.w("Turn"), (view(O + V(0, 1.7, 1.2), 10.0, 0, 2.5), view(O + V(0, 1.7, 1.2), 9.0, 0, 2.5)), "sunny", ext=13)
def turn(m, t, u):
    actor(m, t, RIZZLY, V(0, 0, ZR), 0, expr="surprised", hands=((-.6, 1.5, .3), (.6, 1.5, .3)))
    ta = ease(F.w("Turn"), F.w("Turn") + .8, t); bump = .3 * ease(16.95, 17.05, t) * (1 - ease(17.05, 17.3, t))
    block(m, t, yaw=pi * ta, bump=bump)
# 13. Walk of shame
@F.shot(F.w("Walk"), (view(O + V(-2.0, 1.6, 3.6), 10.5, 40, .8), view(O + V(-2.0, 1.6, 3.6), 9.6, 40, .8)), "sunny", ext=13)
def walk(m, t, u):
    block(m, t, yaw=pi, pat=True)
    go(m, t, RIZZLY, V(0, 0, ZR), RZ - V(0, .12, 0), F.w("Walk"), F.w("Rizzly", 2), expr="sad", lean=.3, nod=.5, yaw=-.5)
F.cue(F.w("Walk"), "piano:50")
# 14. Rizzly just got cooked
@F.shot(F.w("Rizzly", 2), (close(RZ, 5.6, -10, .15, 2.3, 1.05), close(RZ, 4.9, -10, .15, 2.35, 1.05)), "sunny")
def cooked(m, t, u):
    b = actor(m, t, RIZZLY, RZ, 0, expr="sad", hands=((-.6, 1.9, .4), (.5, 2.1 + .15 * sin(t * 12), .5)), bob=.03 * abs(sin(t * 8)))
    cyl(m, RZ + V(0, -.06, 0), .8, .12, "#2e2e33")
    for s in (-1, 1): flame(m, t, V(-4.4 + .95 * s, 0, 4.3), .3)
    flame(m, t, b.head + V(0, .6, 0), .2); flame(m, t, b.head + V(.4, .5, 0), .15)
    c = actor(m, t, COOK, COOKP, .5, expr="smile", bob=.1 * abs(sin(t * 8)), hands=((-.5, 1.6, .3), (.5, 1.7 + .2 * sin(t * 8), .6)))
    cyl(m, c.hand[1], .42, .05, "#3a3a3a", tilt(pi / 2))
F.cue(F.w("cooked"), "pop")
# 15. by his own boss: Henry bites the cake, the high five behind his back, Anne watches like a movie
@F.shot(F.w("by"), (view(O + V(-.3, 1.6, -1.6), 11.0, 0, .7), view(O + V(-.3, 1.6, -1.6), 10.0, 0, .7)), "sunny", ext=13)
def boss(m, t, u):
    bite = ease(20.6, 20.9, t); k = ease(20.0, 20.25, t) * (1 - ease(20.45, 20.7, t))
    h = actor(m, t, HENRY, HF, 0, seat=.98, expr="smile", hands=((-.7, 1.5, .3), (.45, 1.6 + .7 * bite, .55)))
    cake(m, h.hand[1] + V(0, .1, 0), .55)
    actor(m, t, PARR, V(-2.3, 0, -3.5), 0, expr="smile", hands=((-.35, 1.8, .2), (.3 + .6 * k, 1.8 + 1.1 * k, .2)))
    you(m, t, at=V(-.4, 0, -3.5), yaw=0, chew=False, expr="surprised" if k > .5 else "smile", hands=((-.3 - .6 * k, 1.8 + 1.1 * k, .2), (.45, 1.6, .5)))
    a = actor(m, t, CLEVES, AF, -.35, s=.55, expr="smile", lean=.15, hands=((-.4, 1.4, .3), (.45, 1.3 + .1 * sin(t * 7), .45)))
    ball(m, a.hand[1] + V(0, .2 * abs(sin(t * 5)), 0), .05, "#7a3ea0", ink=.008, n=8, k=5)
F.cue(F.w("by"), "crack")
F.cue(F.w("own"), "tap")
F.cue(F.w("with"), "thump")
F.cue(0, "thump"); F.cue(F.w("He"), "step")
for i in range(1, 6): F.cue(F.w("He") + .51 * i, "step")
F.cue(F.w("KNAVE"), "thump"); F.cue(F.w("BEAST"), "crack"); F.cue(F.w("FOOL"), "whoosh")
F.cue(F.w("Turn") + .35, "clang"); F.cue(F.w("Forty", 2), "tap")
F.days((0, 169), (.6, 168), (99, 168))
scene = F.scene(world)
