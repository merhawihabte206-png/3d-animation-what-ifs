import sys; sys.path.insert(0, "stories")
from tudor import *
F = TFilm("05-wife1")
O, G, C, S, A, W, B = V(0, 0, 0), V(100, 0, 0), V(200, 0, 0), V(300, 0, 0), V(400, 0, 0), V(500, 0, 0), V(600, 0, 0)  # hall, gallery, courtroom, study, battlefield England, winter garden, bedroom
def world(m): hall_of_king(m, O); gallery(m, G); courtroom(m, C); study(m, S); garden_of_king(m, A); garden_of_king(m, W, winter=True); bedroom(m, B)
def you(m, t, at, yaw=0, **kw): return actor(m, t, YOU, at, yaw, wear=("ruff",), **kw)
def walk(m, t, spec, a, b, t0, t1, run=True, **kw):
    """Walk from a to b, with a halberd in the hand (guards)."""
    go(m, t, spec, a, b, t0, t1, run=run, **kw); p = V(*a) + (V(*b) - V(*a)) * ease(t0, t1, t); halberd(m, p + V(.62, 1.75, .3))

# 1. Letter: YOU holds envelope 1, the blue seal breaks on "one"
E1 = S + V(0, 1.8, 1.5)
@F.shot(0, [(0, view(E1 + V(0, .3, 0), 3.9, 0, .1)), (.85, view(E1 + V(0, .3, 0), 3.4, 0, .1))], "candle")
def letter(m, t, u):
    envelope(m, E1, 1, eye3, 1.)
    you(m, t, S + V(0, 0, .6), 0, expr="surprised" if t > F.w("one") else "neutral", grab=(E1 + V(-.72, -.08, .08), E1 + V(.72, -.08, .08)))

# 2. Catherine steps out of her gold frame
fa = frame_spot(1, G)
@F.shot(F.w("Catherine"), [(F.w("Catherine"), view(fa + V(0, 2.3, 0), 7.6, 6, .3)), (F.w("Married") - .3, view(fa + V(0, 2.3, 0), 6.6, 4, .3))], "gold")
def catherine(m, t, u):
    e = ease(F.w("Catherine") + .2, F.w("Catherine") + 1.3, t)
    actor(m, t, ARAGON, fa + V(0, 0, .1 + 2.1 * e), -.1 * e, expr="determined", nod=-.15, hands=((-.5, 1.45, .25), (.5, 1.2 + .1 * sin(t * 4), .25)))

# 3. Married: arm in arm, the board counts up
@F.shot(F.w("Married"), (view(O + V(0, 2.3, 0), 8.6, 0, .2), view(O + V(0, 2.3, 0), 7.6, 0, .2)), "gold")
def married(m, t, u):
    k = t - F.w("Married")
    actor(m, t, HENRY, O + V(-.8, 0, .9), .1, expr="smile", hands=((-.3, 1.0, .25), (.6, 1.35, .5)))
    actor(m, t, ARAGON, O + V(.8, 0, .9), -.1, expr="smile", hands=((-.6, 1.35, .5), (.4, 1.0, .3)))
@F.shot(F.w("And"), (view(O + V(0, 2.2, 0), 8.0, 0, .2), view(O + V(-.4, 2.2, 0), 7.2, 0, .2)), "gold")
def sidekick(m, t, u):
    e = ease(F.w("And") + .4, F.w("And") + 1.5, t); bx = -.3 - 2.0 * e
    board(m, O + V(bx, 1.3, .3), "SIDEKICK", .6)
    actor(m, t, ARAGON, O + V(bx + 2.3, 0, 1.1), -.3, expr="determined", hands=((-1.1, 1.2, .3), (.45, 1.3, .3)))

# 5. Henry marches off to France with a flag; Aragon waves her hanky
@F.shot(F.w("When"), (view(A + V(2, 2.2, 0), 10, 0, .3), view(A + V(3, 2.2, 0), 9, 0, .3)), "sunny")
def henry_goes(m, t, u):
    a, b = A + V(-1.0, 0, -.3), A + V(8, 0, -.3); hp = lerp(a, b, ease(6.2, 8.0, t))
    go(m, t, HENRY, a, b, 6.2, 8.0, wear=("armor", "helm"), drop=("kingcoat", "crown"), expr="determined", hands=((-.3, 1.3, .3), (.6, 1.6, .25)))
    flag(m, t, hp + V(.72, 1.6, .3), 3.2)
    w = sin(t * 9); b2 = actor(m, t, ARAGON, A + V(-2.8, 0, 1.6), .1, expr="smile", hands=((-.45, 1.5, .3), (.45 + .1 * w, 2.0 + .35 * abs(w), .35)))
    box(m, b2.hand[1] + V(0, .15, .05), (.36, .3, .04), "#ffffff", ink=.01)

# 6. She runs England: sits on the throne, thumps the armrest, courtiers bow
@F.shot(F.w("SHE", 2), (view(O + V(0, 2.5, 0), 9.6, 0, .3), view(O + V(0, 2.5, 0), 8.6, 0, .3)), "gold")
def regent(m, t, u):
    bow = ease(F.w("SHE", 2) + .3, F.w("SHE", 2) + .8, t); th = abs(sin(t * 14))
    actor(m, t, ARAGON, O + V(0, .5, -3.1), 0, seat=1.78, feet=None, wear=("crown",), expr="determined", hands=((-.95, 1.9, .05), (.95, 1.9 - .15 * th, .05)))
    for i, (x, z) in enumerate(((-4.8, 1.4), (4.8, 1.4))):
        actor(m, t, COURT[i], O + V(x, 0, z), 0, nod=.55 * bow, expr="smile", id=f"bow{i}")
@F.shot(F.w("Scotland"), (view(A + V(0, 2.4, 0), 11, 0, .3), view(A + V(2, 2.4, 0), 10, 0, .3)), "sunny")
def scotland(m, t, u):
    for j in range(3):
        a, b = A + V(-10, 0, .6 + .8 * j), A + V(3, 0, .6 + .8 * j)
        walk(m, t, GUARDS[j], a, b, F.w("Scotland") + .1, F.w("Scotland") + 1.2, expr="determined")
    actor(m, t, ARAGON, A + V(-2.2, 0, -1.6), 0, wear=("helm",), expr="determined", hands=((-.4, 1.45, .25), (.6, 2.25, .6)))

# 8. Her side won: flag on a mound, confetti, soldiers cheer
@F.shot(F.w("Her"), (view(A + V(.5, 2.4, -1), 10, 0, .3), view(A + V(.5, 2.6, -1), 9, 0, .3)), "sunny")
def hill(m, t, u):
    mound = A + V(.5, 0, -1.2); ball(m, mound, (3.2, .75, 2.4), "#6b9c45", ink=.02)
    b = actor(m, t, ARAGON, mound + V(0, .75, 0), 0, wear=("helm",), expr="smile", hands=((-.5, 1.3, .3), (.35, 2.4, .2)))
    flag(m, t, b.hand[1], 3.4)
    court(m, t, [A + V(-1.7, 0, 1.6), A + V(-.6, 0, 2.4), A + V(1.6, 0, 2.6), A + V(2.6, 0, 1.6)], yaw=-.3, cheer=ease(F.w("Her"), F.w("Her") + .4, t), expr="smile")
    confetti(m, t, mound + V(0, 5, 0), F.w("Her") + .2, n=60)

# 9. Henry pushes a bag towards her and whistles
@F.shot(F.w("Then"), (view(O + V(0, 2.2, 1), 8.6, 0, .3), view(O + V(0, 2.2, 1), 7.6, 0, .3)), "gold")
def suitcase(m, t, u):
    k = ease(F.w("Then") + .1, F.w("Then") + 1.0, t); cx = -1.0 + 2.6 * k
    chest(m, O + V(cx, 0, 1.0), 0, .3, .75)
    actor(m, t, HENRY, O + V(cx - 1.3, 0, 1.0), 1.57, expr="smile", turn=.8, nod=-.25, hands=((-.5, 1.2, .9), (.5, 1.2, .9)))
    actor(m, t, ARAGON, O + V(3.0, 0, 1.0), -.35, expr="determined", hands=((-.55, 1.35, .3), (.5, 1.35, .3)))

# 10. She sews shirts in your bedroom, very calm
@F.shot(F.w("and", 2), (view(B + V(2.3, 1.7, .5), 7.0, -14, .3), view(B + V(2.3, 1.8, .5), 6.2, -12, .3)), "candle")
def sewing(m, t, u):
    sp = B + V(2.3, 0, .5); chair(m, sp, 0, .95, "#8a5a3c")
    shirt(m, sp + V(0, 1.25, .85), eye3, .8)
    actor(m, t, ARAGON, sp, 0, seat=1.01, expr="neutral", nod=.15, hands=((-.35, 1.3, .8), (.35, 1.4 + .15 * abs(sin(t * 10)), .8)))
    for i in range(3): box(m, B + V(4.3, .09 + .18 * i, .3), (.9, .18, .7), "#ffffff")

# 11. Close on YOU holding up a shirt, disbelief
@F.shot(F.w("His", 2), [(F.w("His", 2), close(B + V(.6, 0, 2.6), 4.6, 0, .15, 2.45, .88)), (F.w("SHIRTS", 2) - .2, close(B + V(.6, 0, 2.6), 4.0, 0, .15, 2.45, .88))], "candle")
def shirts(m, t, u):
    k = ease(F.w("His", 2) + .3, F.w("His", 2) + .8, t); hp = B + V(.6, 0, 2.6) + V(.45, 2.75, .75)
    b = you(m, t, B + V(.6, 0, 2.6), 0, expr="surprised", turn=.45 * (1 - k), hands=((-.5, 1.3, .2), (.45, 2.75, .75)))
    shirt(m, b.hand[1] + V(.45, -.1, 0), eye3, .6)

# 12. Trial: judges, Henry on his chair, Aragon alone in the middle
@F.shot(F.w("So"), (view(C + V(0, 2.4, 0), 15, 0, .35), view(C + V(0, 2.4, 0), 13, 0, .35)), "gold")
def trial(m, t, u):
    actor(m, t, JUDGE, C + V(-1.3, 1, -3.6), .1, expr="determined", hands=((-.6, 1.9, .3), (.6, 1.9, .3)))
    actor(m, t, JUDGE, C + V(1.3, 1, -3.6), -.1, expr="determined", hands=((-.6, 1.9, .3), (.6, 1.9, .3)), id="x2")
    actor(m, t, HENRY, C + V(-6.5, 0, -1.65), .25, seat=.63, expr="determined", hands=((-.9, .95, .3), (.9, .95, .3)))
    actor(m, t, ARAGON, C + V(0, 0, 1.0), -.05, expr="determined", hands=((-.3, 1.6, .45), (.3, 1.6, .45)))
    court(m, t, [C + V(5.6, 0, .9), C + V(7.2, 0, 1.9), C + V(8.6, 0, .2), C + V(6.6, 0, -.8)], yaw=-.3, expr="surprised", look=-.3)
# 13. She kneels and points at him on "wrong"; Henry sinks
@F.shot(F.w("she", 4), (view(C + V(-4.5, 2.0, -.8), 10, -6, .3), view(C + V(-4.5, 2.0, -.8), 9, -6, .3)), "gold")
def kneel(m, t, u):
    k = ease(F.w("wrong") - .05, F.w("wrong") + .25, t)
    actor(m, t, ARAGON, C + V(-4.3, 0, -.45), -1.3, seat=.5, expr="determined", hands=((-.2 + .05 * k, 1.3 + .2 * k, .45 + .55 * k), (.2 + .15 * k, 1.3 + .25 * k, .45 + .55 * k)))
    actor(m, t, HENRY, C + V(-6.5, 0, -1.65), .25, seat=.63 - .25 * k, expr="surprised" if k > .5 else "determined", hands=((-.9, .95 - .25 * k, .3), (.9, .95 - .25 * k, .3)))
# 14. She stands, walks to the door, heads turn
@F.shot(F.w("stood"), (view(C + V(-1, 2.4, 0), 12, 0, .35), view(C + V(3, 2.4, 0), 11, 0, .35)), "gold")
def walk_out(m, t, u):
    t0 = F.w("stood"); a = C + V(-4.3, 0, -.45); r = ease(t0, t0 + .5, t); look = lerp(-.6, .6, ease(t0 + .3, 25.7, t))
    if r < 1:
        actor(m, t, ARAGON, a, -1.3, seat=.5 * (1 - r) + .01, expr="determined", hands=((-.2, 1.3, .45), (.2, 1.3, .45)))
    else:
        go(m, t, ARAGON, a, C + V(8.5, 0, -1.4), t0 + .5, 25.72, run=True, expr="determined", hands=((-.45, 1.45, .3), (.45, 1.45, .3)))
    court(m, t, [C + V(1.5, 0, -2.7), C + V(4.5, 0, -2.9), C + V(7.5, 0, -2.5), C + V(10, 0, -2.2)], yaw=.3, expr="surprised", look=look)
    actor(m, t, HENRY, C + V(-6.5, 0, -1.65), .25, seat=.38, expr="surprised", turn=look, hands=((-.9, .7, .3), (.9, .7, .3)))
# 15. The judges call after her
@F.shot(F.w("They"), (view(C + V(0, 2.3, -3.6), 7.4, 0, .25), view(C + V(0, 2.3, -3.6), 6.6, 0, .25)), "gold")
def shout(m, t, u):
    w = sin(t * 12)
    actor(m, t, JUDGE, C + V(-1.3, 1, -3.6), .15, expr="surprised", hands=((-.9, 2.35 + .3 * w, .3), (.6, 2.3 - .3 * w, .3)))
    actor(m, t, JUDGE, C + V(1.3, 1, -3.6), -.15, expr="surprised", hands=((-.6, 2.3 - .3 * w, .3), (.9, 2.35 + .3 * w, .3)), id="x2")
# 16. Side shot: she walks towards us, small satisfied smile
@F.shot(F.w("she", 5), (view(C + V(2.4, 2.2, 0), 10.5, 48, .3), view(C + V(1.6, 2.2, 0), 9.4, 42, .3)), "gold")
def satisfied(m, t, u):
    actor(m, t, JUDGE, C + V(-1.3, 1, -3.6), .15, expr="surprised", hands=((-.9, 2.2, .3), (.9, 2.2, .3)))
    actor(m, t, JUDGE, C + V(1.3, 1, -3.6), -.15, expr="surprised", hands=((-.9, 2.2, .3), (.9, 2.2, .3)), id="x2")
    go(m, t, ARAGON, C + V(3.0, 0, -1.0), C + V(3.6, 0, 3.2), 27.0, 29.0, yaw=0, expr="smile", hands=((-.55, 1.3, .2), (.55, 1.3, .2)))
# 17+18. Iconic: hand on hip, stars, YOU claps on "correct"; SECRET ANNE reads in the corner
@F.shot(F.w("Iconic"), (view(O + V(-.6, 2.4, 1.2), 9.0, 8, .3), view(O + V(-.6, 2.4, 1.2), 8.0, 5, .3)), "gold")
def iconic(m, t, u):
    k = ease(F.w("Iconic"), F.w("Iconic") + .25, t); cl = ease(F.w("correct") - .2, F.w("correct") + .1, t) * abs(sin(t * 20))
    actor(m, t, ARAGON, O + V(-.6, 0, 1.0), -.1, expr="smile", hands=((-.55, 1.25, .15), (.75 * k + .2 * (1 - k), 1.9 + .9 * k, .25)))
    stars(m, t, O + V(.9, 3.0, 1.1), n=8, r=.9, t0=F.w("Iconic") + .15, dur=.9)
    stars(m, t, O + V(-1.5, 2.9, 1.1), n=8, r=.8, t0=F.w("Iconic") + .45, dur=.9)
    hy = lerp(-.5, -.1, cl); hz = lerp(.3, .6, cl); hh = lerp(1.3, 1.9, cl)
    you(m, t, O + V(1.8, 0, 3.0), -.15, expr="surprised" if cl > 0 else "smile", hands=((-.5, 1.3, .2), (.5, 1.3, .2)) if cl == 0 else ((hy, hh, hz), (-hy, hh, hz)))
    actor(m, t, CLEVES, O + V(4.0, 0, -.6), -.5, expr="neutral", nod=.35, hands=((-.2, 1.45, .5), (.2, 1.45, .5)))
    book(m, O + V(4.0, 1.45, -.05), eye3, .45, "#1793a5", "BY ME")
# 19. He sent her away: winter garden bench, a small portrait
@F.shot(F.w("He", 3), (view(W + V(-3.2, 2.0, -1.0), 7.4, 0, .3), view(W + V(-3.2, 1.9, -1.0), 6.6, 0, .3)), "grey")
def gentle(m, t, u):
    snow(m, t, W + V(0, 4, 2))
    bp = W + V(-3.2, 0, -2.0); br = .1 * sin(t * 2)
    actor(m, t, ARAGON, bp, br, seat=.98, expr="sad", nod=.35, turn=.2, hands=((-.4, 1.3, .6), (.4, 1.3, .6)))
    pc = bp + V(0, 1.45, .62)
    box(m, pc, (.62, .78, .06), "#d9a441", ink=.015); box(m, pc + V(0, 0, .03), (.5, .66, .07), "#f3d9a6", ink=.01); ball(m, pc + V(0, .08, .05), (.12, .16, .04), "#ffd9b8", ink=.01)
# 20. Rule one: the sheet, then the seal beside YOU's face
@F.shot(F.w("Rule"), [(F.w("Rule"), view(S + V(0, 2.3, .6), 7.5, 0, .3)), (F.w("public") - .2, close(S + V(0, 0, .6), 4.4, 0, .2, 2.5, 1.0))], "candle")
def rule(m, t, u):
    Y = S + V(0, 0, .6); k = ease(F.w("public") - .3, F.w("public") - .05, t)
    b = you(m, t, Y, 0, expr="determined", hands=((-.5 + (-.4) * k, 1.5 + .75 * k, .3 + .3 * k), (.35, 2.9, .5)))
    if k < .5: sheet(m, b.hand[1] + V(0, .45, .1), ("RULE #1",), eye3, .72)
    else: envelope(m, b.hand[-1] + V(0, 0, .05), 1, eye3, .75)
F.stamp(F.w("twenty-four"), F.w("And") - .05, "24 YEARS", "#ffd21f", (.5, .1), .8)
F.stamp(F.w("Never", 2), 36, "NEVER BEAT HIM IN PUBLIC", "#ffd21f", (.5, .13), .62)

F.stamp(F.w("SHE", 2), F.w("Scotland"), "REGENT OF ENGLAND", "#ffd21f", (.5, .13), .7)
F.stamp(F.w("So"), F.w("she", 4), "MARRIAGE ON TRIAL", "#e0262f", (.5, .12), .7)
F.stamp(F.w("Iconic"), F.w("He", 3), "ICONIC", "#ffd21f", (.8, .2), 1.0)
F.tag(F.w("Catherine"), F.w("Catherine") + 2.5, "CATHERINE OF ARAGON")
F.days((0, 334), (.6, 330), (99, 330))
F.cue(F.w("one"), "pop"); F.cue(F.w("Married"), "chime"); F.cue(F.w("SHE", 2), "thump"); F.cue(F.w("Scotland"), "whoosh"); F.cue(F.w("Her"), "cheer")
F.cue(F.w("Then"), "squeak"); F.cue(F.w("So"), "clang"); F.cue(F.w("wrong"), "thump"); F.cue(F.w("They"), "whoosh"); F.cue(F.w("Iconic"), "chime"); F.cue(F.w("Rule"), "crack")
scene = F.scene(world)
