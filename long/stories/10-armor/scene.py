import sys, math; sys.path.insert(0, "stories")
from tudor import *
F = TFilm("10-armor")
O, S = V(0, 0, 0), V(200, 0, 0)                 # the great hall; the study (measuring shot)
YP = O + V(-.6, 0, 2.7)                          # where YOU stand
HS = O + V(1.4, 0, 1.3)                          # HENRY, in his tight armour
ARM = O + V(2.6, 1.0, -1.2)                      # the real 52-inch armour, on its stand (feet on top of it)
def world(m): hall_of_king(m, O); study(m, S)
def you(m, t, yaw=.2, **kw): return actor(m, t, YOU, YP, yaw, wear=("ruff",), **kw)
def jump(t, t0, h=.6): d = t - t0; return h * math.sin(math.pi * d / .6) if 0 <= d < .6 else 0.
def henry_armour(m, t, at=HS, yaw=0, expr="smile", hands=None, **kw):
    """HENRY in his tight armour, belly bulging out under the plates, straps across."""
    b = actor(m, t, HENRY, at, yaw, wear=("armor",), drop=("kingcoat",), expr=expr, hands=hands, **kw)
    ball(m, at + V(0, 1.35, .24), (.46, .3, .36), "#f2c4a0", ink=.012)
    for y in (.72, 1.08): box(m, at + V(0, y, .5), (.95, .06, .05), "#5a3423")
    return b
def food(m, t):
    longtable(m, O + V(-2.6, 0, 2.7), 3.2)
    ball_hop = lambda t0: jump(t, t0, .12)
    goblet(m, O + V(-3.4, 1.35 + ball_hop(F.w("Then")), 2.7), .9)
    pie(m, O + V(-2.5, 1.35 + ball_hop(F.w("walks")), 2.7), .9)
    roast(m, O + V(-1.7, 1.35 + ball_hop(F.w("Then")), 2.7), .9)
def armour_pile(m, p):
    ball(m, p + V(0, .35, 0), (.5, .42, .32), "#aeb9cc", ink=.012)
    ball(m, p + V(.25, .72, .1), (.2, .2, .2), "#8793ab", ink=.01)
    ball(m, p + V(-.28, .18, .15), (.3, .2, .28), "#8793ab", ink=.01)
GL, GR = O + V(-4.0, 0, .6), O + V(4.0, 0, .6)  # the two guards at the sides (shots 6 to 8)

# 1. Easy. YOU leans on the food table, hands behind the head, then shrugs.
@F.shot(0, (view(O + V(-1.4, 2.3, 1.8), 10.2, 9, .5), view(O + V(-1.4, 2.3, 1.8), 9.3, 9, .5)), "gold")
def easy(m, t, u):
    food(m, t); k = ease(1.3, 2.1, t)
    L = (lerp(-.6, -.95, k), lerp(3.1, 1.55, k), lerp(.2, .5, k)); R = (-L[0], L[1], L[2])
    you(m, t, .35, hands=(L, R), bank=-.1, bob=.05 * k, expr="neutral")
# 2. Then he walks in: the hall shakes, HENRY squeezes in from the right with stiff robot steps.
@F.shot(F.w("Then"), (view(O + V(1.6, 2.5, 1.2), 11.6, -8, .6), view(O + V(1.2, 2.5, 1.2), 10.6, -4, .6)), "gold")
def walks_in(m, t, u):
    food(m, t)
    you(m, t, .35, hands=((-.6, 1.6, .4), (.6, 1.6, .4)), expr="surprised", turn=.15 * jump(t, F.w("Then"), 1.))
    go(m, t, HENRY, O + V(6.4, 0, 1.6), HS, F.w("walks") - .1, F.w("old") - .25, yaw=-1.2, wear=("armor",), drop=("kingcoat",), expr="determined", hands=((-.4, 1.5, .35), (.4, 1.5, .35)))
# 3. old armour: tilt up from the belly to a proud face; a rivet flies off.
@F.shot(F.w("old"), (close(HS, 6.4, 0, .15, 1.3), close(HS, 5.2, 0, .15, 2.72)), "gold")
def belly_face(m, t, u):
    henry_armour(m, t, HS, 0, expr="smile", hands=((-.9, 1.25, .35), (.9, 1.25, .35)), lean=-.06)
    v = ease(F.w("old") + .3, F.w("old") + 1.0, t)
    if v > 0: ball(m, HS + V(.25 + 3.5 * v, 1.6 + 1.2 * v - 2. * v * v, .4 + 6.5 * v), .09, "#ffd21f", ink=.01)
F.cue(F.w("old") + .3, "pop")
# 4. Do I look BIG: HENRY turns left and right in front of a mirror, hands on hips, and faces us on BIG.
@F.shot(F.w("Do"), (view(HS + V(0, 2.5, 0), 8.6, 0, .4), view(HS + V(0, 2.5, 0), 7.6, 0, .4)), "gold")
def mirror(m, t, u):
    k = 1 - ease(F.w("BIG") - .1, F.w("BIG") + .25, t)
    yaw = .95 * math.sin((t - F.w("Do")) * 4.2) * k
    henry_armour(m, t, HS, yaw, expr="smile", hands=((-.8, 1.35, .3), (.8, 1.35, .3)), lean=-.04)
# 5. That's a trap! YOU, eyes wide.
@F.shot(F.w("That's"), (close(YP, 5.6, -6, .1, 2.4, .88), close(YP, 4.8, -6, .1, 2.45, .88)), "gold")
def trap(m, t, u):
    you(m, t, -.1, expr="surprised", hands=((-.45, 2.45, .35), (.45, 2.45, .35)), bob=.02 * math.sin(t * 40))
F.stamp(F.w("That's"), F.w("Say") - .02, "IT'S A TRAP", "#e0262f", (.5, .13), .9)
F.cue(F.w("trap"), "crack")
# 6. Say yes: YOU opens the mouth; behind on the left a guard raises the axe-spear and looks at you.
@F.shot(F.w("Say"), (view(O + V(-1.6, 2.4, 2.4), 8.4, 12, .5), view(O + V(-1.8, 2.4, 2.4), 7.8, 12, .5)), "gold")
def left_guard(m, t, u):
    k = ease(F.w("Say") + .1, F.w("Say") + .5, t)
    you(m, t, .0, expr="surprised", hands=((-.5, 1.7, .4), (.4, 1.6, .4)), bob=.02 * k)
    guard(m, t, GL, 1.2, 0, expr="determined", turn=.45, hands=((-.45, 1.3, .1), (.3 + .35 * k, 1.75 + 1.3 * k, .3)))
F.cue(F.w("Say"), "whoosh")
# 7. Say no: the other side, another guard does the same.
@F.shot(F.w("Say", 2), (view(O + V(-.6, 2.4, 2.4), 8.4, -12, .5), view(O + V(-.6, 2.4, 2.4), 7.8, -12, .5)), "gold")
def right_guard(m, t, u):
    k = ease(F.w("Say", 2) + .1, F.w("Say", 2) + .5, t)
    you(m, t, .0, expr="surprised", hands=((-.4, 1.6, .4), (.5, 1.7, .4)))
    guard(m, t, GR, -1.2, 1, expr="determined", turn=-.45, hands=((.45, 1.3, .1), (-.3 - .35 * k, 1.75 + 1.3 * k, .3)))
F.cue(F.w("Say", 2), "whoosh")
# 8. Also dead: both guards step closer, YOU between them, very small smile.
@F.shot(F.w("Also"), (view(O + V(0, 2.4, 2.4), 8.4, 0, .5), view(O + V(0, 2.4, 2.4), 7.6, 0, .5)), "gold")
def both(m, t, u):
    k = ease(F.w("Also"), F.w("Also") + .7, t)
    gl = O + V(lerp(-4.0, -2.3, k), 0, lerp(.6, 1.2, k)); gr = O + V(lerp(4.0, 2.3, k), 0, lerp(.6, 1.2, k))
    guard(m, t, gl, 1.1, 0, expr="determined", hands=((-.45, 1.3, .1), (.6, 1.75, .3)))
    guard(m, t, gr, -1.1, 1, expr="determined", hands=((-.6, 1.75, .3), (.45, 1.3, .1)))
    you(m, t, 0, expr="smile", hands=((-.4, 1.4, .3), (.4, 1.4, .3)))
# 9. His real armour: in the museum, a modern visitor YOU looks up at it.
@F.shot(F.w("His", 2), (view(O + V(.9, 2.4, 1.0), 9.8, 10, .5), view(O + V(.6, 2.4, 1.0), 8.8, 8, .5)), "gold")
def museum(m, t, u):
    box(m, O + V(2.6, .5, -1.2), (1.3, 1.0, 1.3), "#6b4a2b")
    actor(m, t, HENRY, ARM, -.25, id="arm", wear=("helm", "armorwide"), drop=("kingcoat", "crown"), expr="neutral", talk=False, hands=((-.6, 1.9, .3), (.6, 1.9, .3)))
    you(m, t, .25, nod=-.22, turn=.2, expr="surprised", hands=((-.55, 1.35, .35), (.55, 1.35, .35)))
F.stamp(F.w("fifty-two"), F.w("They") - .02, "52 INCH WAIST", "#e0262f", (.25, .2), .7)
# 10. They measured it: in the study, two people pull a yellow tape round the armour's waist; one runs out of tape.
@F.shot(F.w("They"), (view(S + V(0, 1.5, 0), 8.6, 14, .5), view(S + V(0, 1.5, 0), 7.6, 14, .5)), "gold")
def measure(m, t, u):
    e = ease(F.w("They") + .9, F.w("They") + 1.6, t)
    actor(m, t, HENRY, S, -.05, id="arm", wear=("helm", "armorwide"), drop=("kingcoat", "crown"), expr="neutral", talk=False)
    cook = actor(m, t, COOK, S + V(-2.5 - 1.3 * e, 0, 1.8), .5, expr="surprised" if e > .9 else "determined", hands=((-.4, 1.3, .3), (.35, 1.2, .55)))
    court_b = actor(m, t, COURT[0], S + V(2.4, 0, 1.9), -.5, expr="determined", hands=((-.5, 1.3, .3), (.3, 1.2, .5)), id="tape")
    L, R = cook.hand[1], court_b.hand[-1]
    a0, a1 = math.atan2(L[2] - S[2], L[0] - S[0]), math.atan2(R[2] - S[2], R[0] - S[0])
    ring = [S + V(.95 * math.cos(a), 1.0, .95 * math.sin(a)) for a in [a0 + (a1 - a0) * i / 12 for i in range(13)]]
    pts = [L] + ring + [R]
    if e < .95: tube(m, pts, [.018] * len(pts), "#ffd21f", .006)
    else:
        pts = [L] + ring[:8]; tube(m, pts, [.018] * len(pts), "#ffd21f", .006)
        tail = [L, L + V(.2, -.6, .3), L + V(.45, -1.2, .5)]; tube(m, tail, [.018] * 3, "#ffd21f", .006)
F.cue(F.w("They"), "squeak")
# 11. Think: an extreme close-up of YOU, sweating, eyes darting left and right.
@F.shot(F.w("Think"), (close(YP, 3.9, 0, .1, 2.6, .88), close(YP, 3.3, 0, .1, 2.62, .88)), "gold")
def think(m, t, u):
    b = you(m, t, .05, expr="determined", hands=((-.4, 1.7, .4), (.25, 2.45, .5)), turn=.7 * math.sin(t * 14)); sweat(m, t, b)
for x in (.2, .45): F.cue(F.w("Think") + x, "tap")
for x in (.1, .35): F.cue(F.w("Think", 2) + x, "tap")
# 12. You say: the finger goes up, then YOU points at the armour with both hands; everybody freezes.
@F.shot(F.w("You"), [(F.w("You"), close(YP, 4.6, -4, .1, 2.35, .88)), (F.w("the", 2) - .2, view(O + V(.6, 2.0, .9), 9.6, 8, .5))], "gold")
def point_armour(m, t, u):
    k = ease(F.w("You"), F.w("You") + .6, t); p = ease(F.w("the", 2) - .15, F.w("the", 2) + .1, t)
    Lh = (lerp(-.5, -.45, p), lerp(1.6, 2.25, p), lerp(.3, 1.1, p)); Rh = (lerp(.3, .75, p), lerp(2.0 + .7 * k, 2.25, p), lerp(.45 + .1 * k, 1.35, p))
    you(m, t, lerp(-.05, .35, p), hands=(Lh, Rh), expr="surprised")
    henry_armour(m, t, HS, -.05, expr="surprised", hands=((-.6, 1.6, .3), (.6, 1.6, .3)))
    actor(m, t, HENRY, ARM, -.25, id="arm", wear=("helm", "armorwide"), drop=("kingcoat", "crown"), expr="neutral", talk=False)
    guard(m, t, O + V(-3.6, 0, -1.4), .35, 0, expr="surprised", pole=False)
    guard(m, t, O + V(4.6, 0, -1.6), -.3, 1, expr="surprised")
    court(m, t, [O + V(-3.6, 0, .9), O + V(-1.9, 0, -.5)], expr="surprised", look=0)
F.cue(F.w("the", 2), "whoosh")
# 13. I KNEW it: HENRY close, eyes big, then furious at his own armour; he points down at it.
@F.shot(F.w("I", 2), (close(HS, 4.3, 0, .15, 2.3, 1.0), close(HS, 3.9, 0, .15, 2.4, 1.0)), "gold")
def knew(m, t, u):
    angry = t > F.w("KNEW") + .25
    henry_armour(m, t, HS, 0, expr="determined" if angry else "surprised", hands=((-.6, 1.4, .3), (.25, 1.05, .8)), turn=.05 * math.sin(t * 20))
F.cue(F.w("KNEW"), "thump")
# 14. Guards! HENRY pulls the armour off, throws it on the floor, points at it; the guards jump on ARREST.
@F.shot(F.w("Guards"), (view(O + V(.2, 2.4, .9), 10.4, -6, .5), view(O + V(.2, 2.3, .7), 9.2, -8, .5)), "gold")
def pull_off(m, t, u):
    g0 = F.w("Guards"); v = ease(g0 + .4, g0 + .85, t); P0, P1 = HS + V(0, 1.9, .3), HS + V(.95, 0, 1.3)
    if t < g0 + .4: henry_armour(m, t, HS, 0, expr="determined", hands=((-.35, 2.9, .3), (.35, 2.9, .3)), bob=.04 * math.sin(t * 30))
    else: actor(m, t, HENRY, HS, 0, wear=("nightshirt",), drop=("kingcoat", "crown", "armor"), expr="surprised", hands=((-.5, 1.3, .3), (.5, 1.3, .3)))
    pile = lerp(P0, P1, v) + V(0, .9 * math.sin(math.pi * v), 0) if v < 1 else P1
    if t >= g0 + .4: armour_pile(m, pile)
    if t >= F.w("ARREST") - .1:
        point = ease(F.w("ARREST") - .1, F.w("ARREST") + .15, t)
        actor(m, t, HENRY, HS, 0, id="pt", wear=("nightshirt",), drop=("kingcoat", "crown", "armor"), expr="determined", hands=((-.4, 1.3, .3), (lerp(.5, .6, point), lerp(1.5, 1.05, point), lerp(1.6, 1.3, point))))
    a = F.w("ARREST")
    guard(m, t, O + V(-3.4, jump(t, a, .6), -.4), .5, 0, expr="surprised", hands=((-.5, 1.4, .1), (.6, 2.0 + 0.2 * jump(t, a, .6), .3)))
    guard(m, t, O + V(3.6, jump(t, a, .6), .0), -.5, 1, expr="surprised")
F.cue(F.w("Guards"), "clang"); F.cue(F.w("ARREST"), "thump")
# 15. They arrest the armour: two guards carry the empty armour away to the left, a third points a spear at it;
#     HENRY in his shirt nods with arms crossed; YOU exhales; SECRET ANNE salutes it by the bay window.
@F.shot(F.w("They", 2), (view(O + V(-1.4, 2.4, 1.8), 12.4, 12, .5), view(O + V(-1.8, 2.4, 1.8), 11.2, 12, .5)), "gold")
def carry(m, t, u):
    c = ease(F.w("They", 2) + .35, 25.3, t); A = lerp(O + V(2.2, 0, 1.6), O + V(-4.6, 0, 2.6), c)
    secret_anne(m, t, O, wave=.6)
    guard(m, t, A + V(0, 0, .95), -1.45, 0, expr="determined", pole=False, hands=((.1, 1.2, .5), (.2, 1.4, .9)))
    guard(m, t, A + V(0, 0, -.95), -1.45, 1, expr="determined", pole=False, hands=((-.1, 1.2, .4), (.2, 1.4, .8)))
    guard(m, t, O + V(-5.6, 0, 1.0), .35, 2, expr="determined", hands=((-.4, 1.2, .2), (.7, 1.4, 1.2)))
    actor(m, t, HENRY, A, -1.45, id="arm2", wear=("armor", "helm"), drop=("kingcoat", "crown"), expr="neutral", talk=False)
    actor(m, t, HENRY, O + V(3.0, 0, 1.4), -.2, wear=("nightcap", "nightshirt"), drop=("kingcoat", "crown"), expr="smile", nod=.16 * math.sin(t * 4), hands=((.35, 1.6, .55), (-.35, 1.6, .55)))
    actor(m, t, YOU, O + V(-3.3, 0, -.9), .1, wear=("ruff",), expr="neutral", hands=((-.4, 1.5, .3), (.4, 1.5, .3)), bob=.03 * math.sin(t * 2.5))
F.cue(F.w("They", 2), "whoosh"); F.cue(F.w("They", 2) + .3, "squeak")
F.days((0, 280), (.6, 270), (99, 270))
F.cue(0, "thump"); F.cue(F.w("Then"), "clang"); F.cue(F.w("walks"), "clang"); F.cue(F.w("BIG"), "cheer")
F.cue(F.w("They"), "piano:57"); F.cue(F.w("KNEW"), "chime")
scene = F.scene(world)
