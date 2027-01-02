import sys; sys.path.insert(0, "stories")
from modern import *
import numpy as np
F = MFilm("L12-park")
P, S, CITY = V(0, 0, 0), V(150, 0, 0), V(300, 0, 0)     # park, studio, city: 150 apart
CB = P + V(-8, 1.1, -1.4)                                 # the flower bed: where the dance happens
TX = lambda t: -18 + 8.75 * (t - 19.14)                   # the truck's x in the city (road z 5)
def world(m): park(m, P); studio(m, S); city(m, CITY)

def run1(m, t, **kw):   # YOU runs along the path from the left (shots 2-5), then stands at -3
    kw.setdefault("expr", "determined"); kw.setdefault("yaw", .7)
    return go(m, t, YOU, P + V(-16, 0, 1.5), P + V(-3, 0, 1.5), 1.3, 4.63, run=True, **kw)
def run2(m, t, **kw):   # YOU runs on past the zoo wall (shots 6-9)
    kw.setdefault("expr", "smile"); kw.setdefault("yaw", .7)
    return go(m, t, YOU, P + V(-3, 0, 1.5), P + V(17, 0, 1.5), 7.5, 12.6, run=True, **kw)
def fig8(t):            # the waggle dance: a figure of eight around the flowers
    th = t * 2.2; return CB + V(.9 * sin(th), 0, .55 * sin(2 * th))
def pop(m, p, t, tp, tail=-1):   # a little speech bubble with squiggles, popping in at time tp
    k = ease(tp - .15, tp + .12, t); bubble(m, p, "", .38, tail=tail, k=k)
    if k > .05: glyphs(m, p + V(0, 0, .15), rows=1, cols=3, s=.11 * k)
def ring(m, t, a, b, t0):   # sound rings travelling from a to b
    for j in range(3):
        k = sat((t - t0 - .16 * j) / .5)
        if 0 < k < 1:
            p = lerp(V(*a), V(*b), k); d = V(*b) - V(*a); d = d / np.linalg.norm(d)
            whoosh(m, p, p + d * .6, .05, "#ffffff")

# 1. Sunrise behind the trees.
@F.shot(0, [(0, view(P + V(-16, 1.6, 1.5), 9, -3, .5)), (.6, view(P + V(-16, 1.6, 1.5), 9, -3, .5)), (1.24, view(P + V(-6, 4, -9), 26, 0, .3))], "dawn")
def sunrise(m, t, u):
    sun(m, P + V(-4, 7 + 5 * ease(0, 1, u), -30), 2.4)
    go(m, t, YOU, P + V(-23, 0, 1.5), P + V(-16, 0, 1.5), 0, 1.3, run=True, expr="determined", yaw=.7)
# 2. YOU runs left to right along the path; the camera runs with YOU.
@F.shot(F.w("You"), (view(P + V(-13.5, 1.6, 1.5), 12, -4, .5), view(P + V(-10.5, 1.6, 1.5), 11, -4, .5)), "dawn")
def run_start(m, t, u): run1(m, t)
F.cue(F.w("You"), "whoosh")
# 3. Everything has a little bubble, and they pop up as YOU passes.
@F.shot(F.w("and"), (view(P + V(-6.6, 1.9, .5), 8.5, 0, 0), view(P + V(-5.4, 1.9, .5), 7.8, 0, 0)), "sunny")
def around(m, t, u):
    run1(m, t)
    b = bird(m, t, P + V(-9.5, 0, -.4), 0, "pigeon", s=.8, turn=.35, peck=.5 + .5 * sin(t * 7))
    pop(m, b.top + up * 1.05, t, 2.9)
    pop(m, P + V(-8, 2.0, -1.6), t, 3.3)
    bee(m, t, P + V(-8.6, 1.2, -1.2), .7, seed=1); bee(m, t, P + V(-7.3, 1.4, -1.9), .7, seed=2)
    pop(m, P + V(-7.9, 2.35, -1.0), t, 3.6)
    q = squirrel(m, t, P + V(-4.4, 0, -.6), 0, 1.0, e="happy")
    pop(m, q.top + up * 1.0, t, 4.2)
F.cue(2.9, "pop"); F.cue(3.3, "pop"); F.cue(3.6, "pop"); F.cue(4.2, "pop")
# 4. Flowers: five bees, one dances a figure of eight, the others watch.
@F.shot(F.w("The", 4), (view(CB + V(0, .1, 0), 7.5, 0, .6), view(CB + V(0, .1, 0), 6.8, 0, .6)), "sunny")
def flowers(m, t, u):
    run1(m, t)
    bee(m, t, fig8(t), .9, seed=0)
    for j, (dx, dz) in enumerate(((-1.5, -.4), (1.3, -.7), (-.7, -1.0), (.5, .3))):
        bee(m, t, CB + V(dx, .25 * sin(t * 3 + j), dz), .85, seed=j + 1)
# 5. Closer: a gold dotted line draws the figure of eight, then an arrow to a flower.
@F.shot(F.w("other"), (view(CB + V(0, .2, 0), 6.0, 0, .9), view(CB + V(0, .3, 0), 5.3, 0, .9)), "sunny")
def draw8(m, t, u):
    run1(m, t)
    bee(m, t, fig8(t), .9, seed=0)
    for j in range(40):
        if j / 40 < u * 1.3:
            th = 2 * pi * j / 40 / 2.2; ball(m, CB + V(.9 * sin(th), 0, .55 * sin(2 * th)), .07, GOLD, ink=0, n=8, k=6)
    if u > .5: red_arrow(m, t, P + V(-6.4, .9, -1.7), .5)
F.cue(F.w("other"), "chime")
# 6. YOU runs, looks back over the shoulder, finger up.
@F.shot(F.w("That's"), (close(P + V(-1, 0, 1.5), 6, 12, .2, 2.4, .88), close(P + V(.5, 0, 1.5), 5.2, 12, .2, 2.4, .88)), "sunny")
def real(m, t, u): run2(m, t, turn=0, hands=((-.45, 1.5, .2), (.3, 3.05, .1)))
F.stamp(F.w("That's"), F.w("Behind") - .05, "REAL", "#e0262f", (.5, .13), 1.1)
# 7. Behind the zoo wall: elephant 0 lifts its trunk and calls; rings travel to elephant 1.
@F.shot(F.w("Behind"), (view(P + ZOO + V(0, 2.4, 0), 16, -4, 1.3), view(P + ZOO + V(0, 2.4, 0), 14, -4, 1.3)), "sunny")
def behind(m, t, u):
    run2(m, t)
    k = ease(F.w("elephant") - .1, F.w("calls") + .1, t)
    el0 = elephant(m, t, elephant_spot(0, P), 0, 1., trunk=.1 + .9 * k, e="happy", ears=.3 + .7 * k)
    el1 = elephant(m, t, elephant_spot(1, P), 0, 1., trunk=.2, e="normal", ears=.3)
    cat(m, t, P + ZOO + V(0, 2.5, 1.0), 0, "loaf", e="smug", s=.5)
    ring(m, t, el0.trunk, el1.head, F.w("calls") + .05)
F.cue(F.w("calls"), "whoosh")
# 8. Elephant 1 turns an ear and lifts its head: ELEPHANTS USE NAMES, and a bubble with ? then !.
@F.shot(F.w("By", 2), (view(P + V(15.5, 3.2, -6.2), 10, -4, .8), view(P + V(15.5, 3.2, -6.2), 9.3, -4, .8)), "sunny")
def names(m, t, u):
    run2(m, t)
    k = ease(F.w("By", 2) + .05, F.w("By", 2) + .3, t)
    el1 = elephant(m, t, elephant_spot(1, P), -.2 * k, 1., trunk=.2 + .6 * k, e="smug", ears=.3 + .7 * k)
    elephant(m, t, elephant_spot(0, P), 0, 1., trunk=.1, ears=.3)
    p = el1.top + up * 1.0
    bubble(m, p, "?" if t < F.w("name") else "!", .9, tail=-1, k=ease(F.w("By", 2), F.w("By", 2) + .15, t))
F.tag(F.w("By", 2), F.w("name"), "ELEPHANTS USE NAMES")
# 9. Both elephants wave trunks; YOU waves back while running past the wall.
@F.shot(F.w("Also"), (view(P + V(13.5, 2.6, -6.2), 18, 0, 1.2), view(P + V(13.5, 2.6, -6.2), 17, 0, 1.2)), "sunny")
def also(m, t, u):
    run2(m, t, hands=((-.45, 1.5, .2), (.45 + .15 * sin(t * 12), 3.0, .1)))
    elephant(m, t, elephant_spot(0, P), 0, 1., trunk=.6 + .4 * sin(t * 7), ears=.6)
    elephant(m, t, elephant_spot(1, P), 0, 1., trunk=.6 + .4 * sin(t * 7 + 2), ears=.6)
F.stamp(F.w("Also"), F.w("They"), "ALSO REAL", "#e0262f", (.5, .13), 1.0)
# 10. Studio: a scientist with headphones beside a small elephant, a notebook.
@F.shot(F.w("They"), (view(S + V(0, 1.9, 0), 9.5, 0, .9), view(S + V(0, 1.9, 0), 8.6, 0, .9)), "sunny")
def science(m, t, u):
    b = actor(m, t, SCIENTIST, S + V(-1.4, 0, 0), 0, hands=((-.45, 1.45, .4), (.5, 1.9, .2)), expr="smile", wear=("headphones",))
    sheet(m, b.hand[-1] + V(0, 0, .2), ("", ""), eye3, .55)
    elephant(m, t, S + V(1.6, 0, 0), -.35, .6, trunk=.3 + .25 * sin(t * 3), ears=.5)
F.stamp(F.w("twenty"), F.w("The", 6) - .1, "2024", "#e0262f", (.5, .13), 1.3)
# 11. A squirrel on the path, very close, furious.
@F.shot(F.w("The", 6), (view(P + V(3.2, .75, 1.1), 3.1, 0, .35), view(P + V(3.2, .75, 1.1), 2.6, 0, .35)), "sunny")
def furious(m, t, u): squirrel(m, t, P + V(3.2, 0, 1.1), 0, 1.0, arm=.6 + .4 * sin(t * 14), e="angry")
# 12. Three squirrels behind the bench bang on it; papers fly.
@F.shot(F.w("Lawsuits"), (view(P + V(0, 1.7, -1.4), 6.4, 0, .5), view(P + V(0, 1.7, -1.4), 5.8, 0, .5)), "sunny")
def lawsuits(m, t, u):
    for i, x in enumerate((-1.3, 0, 1.3)):
        squirrel(m, t, P + V(x, 1.0, -1.4), 0, .95, e="angry", arm=.5 + .5 * sin(t * 11 + i * 2))
    for j in range(4):
        sheet(m, P + V(-1.8 + 1.2 * j, 2.6 + 1.6 * u - 2 * u * u, -.6), ("", ""), roll(3 * u * (1 if j % 2 else -1)), .22)
F.cue(F.w("Lawsuits"), "thump")
# 13. YOU runs past; a squirrel holds up a sheet: I WILL / SUE. YOU is shocked.
@F.shot(F.w("It's"), (view(P + V(-3.5, 1.6, 1.5), 10, -3, .6), view(P + V(2.5, 1.6, 1.5), 10, -3, .6)), "sunny")
def sue(m, t, u):
    go(m, t, YOU, P + V(-8, 0, 1.5), P + V(3.5, 0, 1.5), 16.9, 20.0, run=True, yaw=.7, expr="surprised" if t > F.w("It's") + .6 else "determined")
    Q = P + V(3.3, 0, .6)
    squirrel(m, t, Q, 0, 1.0, arm=1., e="angry")
    sheet(m, Q + V(.32, 1.05, .3), ("I WILL", "SUE"), eye3, .5)
# 14. City: the truck drives from left to right through the picture; YOU stops and stares.
@F.shot(F.w("And", 2), (view(CITY + V(-4, 2.0, 2), 19, 0, 1.4), view(CITY + V(-4, 2.0, 2), 18.5, 0, 1.4)), "sunny")
def truck_in(m, t, u):
    you(m, t, CITY + V(-9, 0, -.5), 0, expr="surprised", turn=.5, hands=((-.5, 1.45, .2), (.5, 1.45, .2)))
    truck(m, t, CITY + V(TX(t), 0, 5), "SOFÁ")
F.cue(F.w("And", 2), "whoosh")
F.stamp(F.w("word"), F.w("on") + .5, "WORD 4", "#ffd21f", (.22, .2), .9)
# 15. Close on the truck's word as it passes; the camera travels with it.
@F.shot(F.w("on"), (view(CITY + V(TX(20.53) - 1, 2.7, 5), 9.5, 0, .9), view(CITY + V(TX(21.35) - 1, 2.7, 5), 9.5, 0, .9)), "sunny")
def truck_close(m, t, u):
    tr = CITY + V(TX(t), 0, 5)
    truck(m, t, tr, "SOFÁ")
    red_arrow(m, t, tr + V(-1, 4.2, 1.3), .8)
# 16. Close on YOU: counting on the fingers, four tiles pop up.
@F.shot(F.w("That's", 2), (close(CITY + V(-9, 0, -.5), 5.0, 8, .1, 3.0, .88), close(CITY + V(-9, 0, -.5), 4.6, 8, .1, 3.1, .88)), "sunny")
def counting(m, t, u):
    b = you(m, t, CITY + V(-9, 0, -.5), 0, expr="smile", hands=((-.5, 1.6, .3), (.45, 1.6 + .6 * abs(sin(t * 9)), .3)))
    for i in range(4):
        k = ease(F.w("That's", 2) + .05 + .12 * i, F.w("That's", 2) + .2 + .12 * i, t)
        if k > .05:
            p = b.top + V(-2.3 + .7 * i, .45, 0)
            box(m, p, (.6 * k, .6 * k, .08), "#ffffff"); word3(m, p + V(0, 0, .07), str(i + 1), .45 * k)
F.cue(F.w("That's", 2), "pop")
# 17. Keep running: YOU runs straight at us; the squirrel, a pigeon and two bees follow.
def zY(t): return 1. + 3. * sat((t - F.w("Keep")) / .7)
@F.shot(F.w("Keep"), (view(P + V(0, 1.4, 2.6), 8, 0, .4), view(P + V(0, 1.4, 3.6), 7.2, 0, .4)), "sunny")
def keep(m, t, u):
    go(m, t, YOU, P + V(.2, 0, 1.), P + V(.2, 0, 4.), F.w("Keep"), F.w("Keep") + .7, run=True, expr="smile")
    z = zY(t)
    squirrel(m, t, P + V(-1.0, 0, z - 1.3), 0, .9, e="angry")
    bird(m, t, P + V(1.0, 0, z - 1.9), 0, "pigeon", s=.8, turn=-.3)
    bee(m, t, P + V(-2.3, 2.3, z - 1.0), .7, seed=1); bee(m, t, P + V(2.3, 1.9, z - 1.4), .7, seed=2)

F.clock((0, 1, "HOUR"), (F.w("The", 6), 30, "MINUTE"), (99, 30, "MINUTE"))
scene = F.scene(world)
