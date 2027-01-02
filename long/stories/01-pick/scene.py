import sys; sys.path.insert(0, "stories")
from tudor import *
F = TFilm("01-pick")
O, G, W, D = V(0, 0, 0), V(100, 0, 0), V(200, 0, 0), V(300, 0, 0)     # hall, gallery, winter palace, writing room
ORD = (1, 4, 2, 5, 3, 6)                                               # queens sorted by what happened to them
def world(m): hall_of_king(m, O); gallery(m, G, ORD); garden_of_king(m, W, winter=True); study(m, D)
P = O + V(-1.1, 0, 3.0)                                                # where YOU stand
def you(m, t, at=P, yaw=2.75, chew=True, **kw):
    """YOU with both cheeks full of cake."""
    return actor(m, t, YOU, at, yaw, wear=("ruff", *(("bulgeR", "bulgeL") if chew else ())), **kw)
def plate(m, b, bite=.7):
    """A plate with cake held in the left hand."""
    p = b.hand[-1] + V(0, .06, 0); cyl(m, p, .36, .05, "#ffffff"); cake(m, p + up * .05, bite)
def courtiers(m, t, turn=0, expr="surprised"): court(m, t, [(O + V(x, 0, z)) for x, z in ((-6.4, .6), (-5.0, 1.9), (5.6, 1.3), (7.0, .2))], expr=expr, look=turn)

# 1. THAT one!  The secret: Anne of Cleves waves from the bay window behind everything.
@F.shot(0, [(0, view(O + V(1.1, 2.75, -2), 10.6, 4, .5)), (1.15, view(O + V(1.1, 2.75, -2), 9.7, 4, .5))], "gold", ext=13)
def that_one(m, t, u):
    k = ease(0, .32, t); king_on_throne(m, t, O, yaw=-.1, expr="determined", hands=((-.55 - .55 * k, 1.6 + .75 * k, .5 + .95 * k), (.95, 1.55 + .1 * sin(t * 9), .55)), lean=.16 * k, nod=.05)
    secret_anne(m, t, O, 1, yaw=-.1); guard(m, t, O + V(-4.4, 0, -2.6), .2); courtiers(m, t)
    b = you(m, t, yaw=3.0, expr="surprised", hands=((-.55, 1.75, .6), (.6, 1.5 + .3 * k, .4)), bob=.1 * ease(.3, .45, t) * (1 - ease(.45, .7, t))); plate(m, b)
@F.shot(F.w("Number"), (close(O + V(0, .18, -3.1), 5.4, -12, -.1, 3.0), close(O + V(0, .18, -3.1), 4.5, -12, -.1, 3.05)), "gold")
def number_seven(m, t, u):
    j = .12 * abs(sin(t * 13)); king_on_throne(m, t, O, yaw=-.12, expr="determined", hands=((-1.0, 1.9, .4), (.35, 2.35 + j, 1.5)), lean=.12 + j * .3, nod=.05)
# 2. That's you.
@F.shot(F.w("That's"), (close(P, 6.6, 8, .1, 2.35, .88), close(P, 5.6, 8, .1, 2.42, .88)), "gold")
def thats_you(m, t, u):
    b = you(m, t, yaw=.1, expr="surprised", hands=((-.55, 1.8, .6), (.35 + .1 * sin(t * 20), 2.25, .55)), arrow=.62); plate(m, b); courtiers(m, t, 0); king_on_throne(m, t, O, expr="determined")
# 3. Henry the Eighth just picked wife number seven
@F.shot(F.w("Henry"), (view(O + V(0, 2.9, -3), 7.6, 24, .0), view(O + V(0, 2.9, -3), 6.6, 16, .1)), "gold")
def henry(m, t, u):
    a = ease(F.w("picked") - .1, F.w("picked") + .2, t); w = .25 * sin(t * 8)
    king_on_throne(m, t, O, yaw=.15, expr="determined" if a < .5 else "smile", hands=((-.9 - .5 * a, 1.5 + 1.5 * a + w * a, .5), (.9 + .5 * a, 1.5 + 1.5 * a - w * a, .5))); guard(m, t, O + V(-3.6, 0, -2.4), .2); guard(m, t, O + V(3.6, 0, -2.4), -.2, 1)
    if a > .3: confetti(m, t, O + V(0, 5.6, -2.4), F.w("picked"), 50, 3.)
# 4. and he's pointing at YOU: from the side, everybody steps away
@F.shot(F.w("and"), (view(O + V(-.2, 2.3, .4), 11.5, 58, .6), view(O + V(-.5, 2.2, 1.2), 9.8, 50, .4)), "gold", ext=13)
def pointing(m, t, u):
    j = .08 * abs(sin(t * 12)); actor(m, t, HENRY, O + V(-.3, .25, -1.6), -.12, expr="determined", hands=((-.95, 1.55, .1), (.1, 2.3 + j, 1.75)), lean=.1); b = you(m, t, P, 2.9, expr="surprised", hands=((-.55, 1.8, .6), (.55, 1.5, .5)), turn=-.6); plate(m, b)
    for i, (x, z) in enumerate(((-2.6, 2.4), (-3.9, 3.2), (-2.8, 4.6))): go(m, t, COURT[i], O + V(x, 0, z), O + V(x - 1.9, 0, z + .3), F.w("pointing"), F.w("YOU") + .3, .95, yaw=1.2, expr="surprised", id=f"c{i}")
# 5. You still have cake in your mouth.
@F.shot(F.w("You", 3), (close(P, 4.4, -14, .0, 2.5, .88), close(P, 3.5, -14, .0, 2.55, .88)), "gold")
def cake_mouth(m, t, u):
    c = abs(sin(t * 7)); b = you(m, t, yaw=-.1, expr="neutral" if t < F.w("mouth") else "surprised", hands=((-.62, 1.95, .62), (.5, 1.9 + .25 * c, .6)), nod=.05 * c, turn=.12 * sin(t * 2.5)); plate(m, b)
    for i in range(7): v = (t * 1.3 + i / 7) % 1; i or king_on_throne(m, t, O, expr="determined"); ball(m, b.head + V(.2 * sin(i * 2.4), -.28 - 1.2 * v * v, .5 + .15 * v), .035, "#fff0f4", ink=.008, n=7, k=5)
# 6. Quick recap. Six wives so far: fly along the frames
@F.shot(F.w("Quick"), [(F.w("Quick"), view(G + V(-9.5, 2.6, -2), 11, -22, .5)), (F.w("Six") - .05, view(G + V(-6.5, 2.6, -2), 11.5, -14, .5)), (F.w("Two"), view(G + V(7.2, 2.6, -2), 12, 16, .5))], "gold", ext=17)
def recap(m, t, u):
    for i, n in enumerate(ORD): w = ease(F.w("Six") + i * .15, F.w("Six") + .15 + i * .15, t); actor(m, t, WIVES[n], frame_spot(i + 1, G), 0, hands=((-.45, 1.55, .35), (.55 + .25 * w, 1.55 + 1.3 * w, .3 + .15 * sin(t * 10 + i) * w)))
# 7. Two dumped.
@F.shot(F.w("Two"), (view(G + V(-10.4, 2.35, -2), 8.8, 0, .2), view(G + V(-10.4, 2.35, -2), 8.2, 0, .2)), "gold")
def dumped(m, t, u):
    for i, n in ((1, 1), (2, 4)):
        d = ease(F.w("dumped") - .05 + .12 * i, F.w("dumped") + .15 + .12 * i, t); p = frame_spot(i, G); actor(m, t, WIVES[n], p + V(0, 0, .1), 0, hands=((-.75, 1.75, .6), (.75, 1.75, .6)), expr="surprised" if n == 1 else "smile"); moneybag(m, p + V(.75, 5 * (1 - d) ** 2, .95), .9 * min(1, d * 3 + .01))
# 8. Two beheaded: nobody in the frames any more, only a crown on a cushion
@F.shot(F.w("Two", 2), (view(G + V(0, 2.35, -2), 8.8, 0, .2), view(G + V(0, 2.35, -2), 8.0, 0, .2)), "candle")
def beheaded(m, t, u):
    for i in (3, 4): p = frame_spot(i, G); cushion(m, p + V(0, .9, .1)); box(m, p + V(0, .45, .1), (.9, .9, .7), "#4d3a5a"); crown_prop(m, p + V(0, 1.42 + .03 * sin(t * 3 + i), .1), .72, rot(t * .5 + i)); candle(m, t, p + V(-.85, 0, .5), .9, 1.4); candle(m, t + 2, p + V(.85, 0, .5), .9, 1.4)
# 9. One died.
@F.shot(F.w("One", 2), (view(G + V(7.8, 2.35, -2), 8.0, 10, .2), view(G + V(7.8, 2.35, -2), 7.2, 4, .2)), "candle")
def died(m, t, u):
    p = frame_spot(5, G); box(m, p + V(0, .45, .1), (.9, .9, .7), "#4d3a5a"); cushion(m, p + V(0, .9, .1), 1, "#e07f9f"); crown_prop(m, p + V(0, 1.42, .1), .72, rot(t * .4)); [candle(m, t + i, p + V(x, 0, z), h, 1.4) for i, (x, z, h) in enumerate(((-.9, .5, 1.1), (.9, .5, 1.1), (-1.5, 1., .7), (1.5, 1., .7)))]
    for i in range(9): v = (t * .35 + i / 9) % 1; ball(m, p + V(1.1 * sin(i * 2.2 + t), 3.6 * (1 - v), .9 + .3 * cos(i * 3.)), (.07, .03, .05), "#ffb3c7", rot(t * 2 + i), .008, 8, 5)
# 10. And number six? the frame is empty
@F.shot(F.w("And", 2), (view(G + V(12.1, 2.9, -.5), 10.2, -16, .3), view(G + V(12.1, 2.8, -.5), 9.2, -10, .3)), "gold")
def empty(m, t, u):
    a = ease(F.w("six", 2) - .05, F.w("six", 2) + .25, t); b = actor(m, t, YOU, G + V(11.2, 0, .2), lerp(2.6, .35, a), wear=("ruff",), expr="neutral" if a < .5 else "surprised", hands=((-.5, 1.4, .3), (.45 + .45 * a, 1.6 + .75 * a, .5))); question(m, b.top + V(.1, .35 + .08 * sin(t * 6), 0), 1. * max(.05, a))
# 11. She's standing right behind you.
@F.shot(F.w("She's"), [(F.w("She's"), close(P + V(.35, 0, 0), 6.0, 6, .1, 2.45)), (F.w("behind"), close(P + V(.35, 0, 0), 5.6, 4, .1, 2.5)), (F.w("He's", 2), close(P + V(.35, 0, -.3), 4.5, -2, .1, 2.62))], "gold")
def behind(m, t, u):
    r = ease(F.w("She's"), F.w("right") + .1, t); king_on_throne(m, t, O, turn=.1); k = ease(F.w("you", 4) - .05, F.w("you", 4) + .2, t)
    actor(m, t, PARR, P + V(3.6 - 2.7 * r, 0, -1.25), -.12, expr="determined", hands=((-.35, 1.85, .5), (.35, 1.95, .55)), turn=-.25, talk=False); b = you(m, t, yaw=.05, expr="neutral" if r < .6 else "surprised", hands=((-.6, 1.8, .6), (.5, 1.6, .5)), turn=.75 * k); plate(m, b)
# 12. He's still MARRIED to her.
@F.shot(F.w("He's", 2), (view(O + V(.1, 2.5, -1), 9.6, -18, .7), view(O + V(.1, 2.5, -1), 8.8, -10, .6)), "gold", ext=13)
def married(m, t, u):
    k = ease(F.w("MARRIED") - .05, F.w("MARRIED") + .15, t); king_on_throne(m, t, O, yaw=.2, expr="surprised" if k > .5 else "smile", hands=((-.9, 1.5 + .75 * k, .7), (.9, 1.5 + .75 * k, .7)), turn=.35 * k)
    actor(m, t, PARR, O + V(3.1, 0, -.6), -.85, expr="determined", hands=((-.5, 1.7, .2), (.35, 1.6 + 1.0 * k, .9 + .1 * sin(t * 15) * k)), talk=False); b = you(m, t, O + V(-3.1, 0, .2), 1.1, expr="surprised", hands=((-.55, 1.8, .6), (.5, 1.5, .5)), turn=-.3); plate(m, b)
F.stamp(F.w("MARRIED"), F.w("And", 3) - .05, "STILL MARRIED", "#ffd21f", (.5, .17), .95)
# 13. And this part is real.
@F.shot(F.w("And", 3), (close(P, 5.4, 18, .2, 2.3, .88), close(P, 4.4, 10, .1, 2.4, .88)), "gold")
def real(m, t, u):
    b = you(m, t, yaw=.15, expr="surprised", hands=((-.55, 1.8, .6), (.75, 2.3 + .1 * sin(t * 12), .5)), turn=.1 * sin(t * 9)); plate(m, b); courtiers(m, t, 0); king_on_throne(m, t, O)
F.stamp(F.w("real") - .1, F.w("February") - .1, "TRUE STORY", "#e0262f", (.21, .2), .85)
# 14. February 1546
@F.shot(F.w("February"), (view(W + V(0, 3.2, -4), 17, -14, 2.2), view(W + V(0, 2.8, -2), 13, -6, 1.4)), "grey", ext=16)
def february(m, t, u):
    snow(m, t, W + V(0, 4, 2)); go(m, t, ENVOY, W + V(3.6, 0, .6), W + V(-.6, 0, 1.0), F.w("February") - .5, F.w("writes") + .5, expr="neutral"); guard(m, t, W + V(-2.6, 0, -6.6), 0); guard(m, t, W + V(2.6, 0, -6.6), 0, 1)
F.stamp(F.w("February"), F.w("An") - .05, "FEBRUARY 1546", "#ffffff", (.5, .16), .9)
# 15. An ambassador writes home
@F.shot(F.w("An"), (view(D + V(0, 2.1, -1), 6.4, 20, .6), view(D + V(0, 2.1, -1), 5.4, 10, .5)), "candle")
def writes(m, t, u):
    q = D + V(-.25 + .3 * sin(t * 5), 1.42, -.15); actor(m, t, ENVOY, D + V(0, 0, -1.35), 0, seat=1.1, expr="neutral", nod=.3, grab=(D + V(-.75, 1.42, -.2), q + V(.08, .12, -.05))); m.box(D + V(-.1, 1.38, -.1), (1.1, .03, .85), C("#fff1d0")); [m.box(D + V(-.15, 1.4, -.38 + .12 * i), (.75 - .1 * (i % 2), .01, .035), C("#8a7350")) for i in range(5)]; tube(m, [q, q + V(.14, .35, -.05), q + V(.34, .7, -.1)], [.015, .07, .02], "#ffffff", .012); candle(m, t, D + V(1.2, 1.35, -.3), .55, 1.3)
F.tag(F.w("ambassador"), F.w("there's") - .1, "AMBASSADOR")
# 16. there's a rumor the king wants a new queen: the whisper runs along the line
@F.shot(F.w("there's"), (view(O + V(-3.9, 2.4, 1.5), 8.6, 8, .2), view(O + V(-2.9, 2.4, 1.5), 7.6, 0, .2)), "gold")
def rumor(m, t, u):
    t0 = F.w("there's")
    for i in range(4):
        k = ease(t0 + .35 * i, t0 + .35 * i + .2, t) * (1 - ease(t0 + .35 * i + .55, t0 + .35 * i + .8, t)); g = ease(t0 + .35 * i - .1, t0 + .35 * i + .15, t)
        actor(m, t + i, COURT[i], O + V(-6.2 + 1.45 * i, 0, 1.4), .2 + .9 * k, .95, bank=-.16 * k, turn=.3 * k, expr="surprised" if g > .5 else "neutral", hands=((-.45, 1.5, .3), (.3 + .2 * k, 1.5 + 1.0 * k, .45)), id=f"r{i}")
@F.shot(F.w("king"), (close(O + V(0, .18, -3.1), 6.2, 14, .1, 3.0), close(O + V(0, .18, -3.1), 5.0, 6, .1, 3.05)), "gold")
def new_queen(m, t, u):
    k = ease(F.w("new") - .1, F.w("new") + .15, t); b = king_on_throne(m, t, O, yaw=.1, expr="neutral" if k < .5 else "smile", hands=((-.6, 1.5, .5), (.3 + .2 * k, 2.15 + .1 * sin(t * 6), .75)), turn=.45 * sin(t * 2.2)); hearts(m, t, b.head + V(0, .8, .3), 5) if k > .5 else None
# 17. So. How do you get out of this with your head still on?
@F.shot(F.w("So", 2), (view(O + V(-1.1, 2.2, 2), 8.4, 10, .9), view(O + V(-1.1, 2.2, 2), 7.0, 4, .7)), "gold")
def so(m, t, u):
    for j, (x, z) in enumerate(((-3.3, 1.6), (1.1, 1.6))): d = -1 if x < -1 else 1; g = ease(F.w("So", 2), F.w("How"), t); guard(m, t, P * V(1, 0, 0) + V((x + 1.1) * (1.5 - .5 * g), 0, z), -d * .5, j, turn=-d * .3)
    king_on_throne(m, t, O); b = actor(m, t, YOU, P, .05, wear=("ruff",), expr="surprised", hands=((-.5, 1.7, .5), (.5, 1.7, .5)), turn=.5 * sin(t * 5)); sweat(m, t, b)
@F.shot(F.w("with"), (close(P, 4.3, -10, .1, 2.62, .88), close(P, 3.4, -4, .05, 2.7, .88)), "gold")
def head_on(m, t, u):
    k = ease(F.w("head") - .1, F.w("head") + .15, t); w = .06 * sin(t * 22) * k; king_on_throne(m, t, O); b = actor(m, t, YOU, P, 0, wear=("ruff",), expr="determined" if k < .5 else "surprised", hands=((-.45 - .1 * k, 2.1 + .75 * k, .35), (.45 + .1 * k, 2.1 + .75 * k, .35)), turn=w * 3, bank=w); sweat(m, t, b)
F.cue(0, "thump"); F.cue(F.w("Number"), "thump"); F.cue(F.w("That's") - .05, "whoosh"); F.cue(F.w("picked"), "cheer"); F.cue(F.w("pointing"), "whoosh"); F.cue(F.w("cake"), "squeak"); F.cue(F.w("Quick"), "whoosh"); F.cue(F.w("dumped") + .1, "clang"); F.cue(F.w("beheaded"), "thump"); F.cue(F.w("died"), "piano:57"); F.cue(F.w("six", 2), "pop"); F.cue(F.w("behind"), "thump"); F.cue(F.w("MARRIED"), "crack"); F.cue(F.w("real"), "thump"); F.cue(F.w("new"), "chime"); F.cue(F.w("So", 2), "clang"); F.cue(F.w("head"), "squeak")
scene = F.scene(world)
