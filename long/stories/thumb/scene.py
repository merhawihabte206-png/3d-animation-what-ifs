import sys; sys.path.insert(0, "stories")
from tudor import *
F = TFilm("thumb")
O, G = V(0, 0, 0), V(100, 0, 0)
def world(m): hall_of_king(m, O); gallery(m, G, (1, 2, 3, 4, 5, 6))
def plate(m, b, bite=.9): p = b.hand[-1] + V(0, .06, 0); cyl(m, p, .36, .05, "#ffffff"); cake(m, p + up * .05, bite)
def cross(m, p, s=1.): [rod(m, V(*p) + V(-d * 1.1 * s, -1.25 * s, 0), V(*p) + V(d * 1.1 * s, 1.25 * s, 0), .17 * s, RED) for d in (-1, 1)]
T = V(300, 0, 0)
def mini(m, t, n, x, y, s=.62):
    p = T + V(x, y, -3.6); box(m, p + V(0, 2.1 * s, -.1), (2.9 * s, 4.1 * s, .06), "#1f5f5a"); [box(m, p + V(d * 1.5 * s, 2.1 * s, .1), (.34 * s, 4.4 * s, .5), GOLD) for d in (-1, 1)]; [box(m, p + V(0, v * s, .1), (3.3 * s, .34 * s, .5), GOLD) for v in (-.05, 4.25)]
    actor(m, t, WIVES[n], p + V(0, -.25 * s, .12), 0, s=s * 1.12, expr=("surprised", "sad", "smile")[n % 3], hands=((-.5 * s, 1.6 * s, .4 * s), (.5 * s, 1.6 * s, .4 * s)))
    [rod(m, p + V(-d * 1.35 * s, .25 * s, .75), p + V(d * 1.35 * s, 3.95 * s, .75), .17, "#ff1f2e") for d in (-1, 1)]
def base(m, t, yk=0., hk=0.):
    for n in range(1, 7): mini(m, t, n, (n - 3.5) * 2.36, 3.15)
    actor(m, t, HENRY, T + V(2.35, -.1, 1.1), -.42, s=1.42, expr="determined", hands=((-1.75, 2.45, 1.75), (1.2, 1.5, .5)), lean=.14, nod=-.05, turn=-.12)
    b = actor(m, t, YOU, T + V(-1.75, -.15, 2.4), .28, s=1.12, expr="surprised", wear=("ruff", "bulgeL", "bulgeR"), hands=((-.95, 2.1, .7), (.8, 1.75, .75)), turn=.05); plate(m, b, .85)
def world(m): hall_of_king(m, O); room(m, T, 30, 9, 12, "#2f4fa0", "#22397c", 44)
@F.shot(0, (view(T + V(.0, 2.68, 1.), 7.9, 0, -.5), view(T + V(.0, 2.68, 1.), 7.8, 0, -.5)), "gold")
def a(m, t, u): base(m, t)
@F.shot(3, (view(T + V(.1, 3.1, 1.), 7.0, 5, -.9), view(T + V(.1, 3.1, 1.), 6.9, 5, -.9)), "gold")
def b(m, t, u): base(m, t)
@F.shot(6, (view(T + V(.3, 2.9, 1.), 8.4, -8, -.3), view(T + V(.3, 2.9, 1.), 8.3, -8, -.3)), "gold")
def c(m, t, u): base(m, t)
scene = F.scene(world)
