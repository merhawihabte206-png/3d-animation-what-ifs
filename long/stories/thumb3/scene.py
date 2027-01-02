import sys; sys.path.insert(0, "stories")
from lift import *
F = LFilm("thumb3"); O = V(0, 0, 0)
def world(m): cabin(m, O)
@F.shot(0, (view(O + V(.2, 2.55, 1.), 7.6, 0, -.25), view(O + V(.2, 2.55, 1.), 7.5, 0, -.25)), "sunny")
def a(m, t, u):
    b = you(m, t, V(-2.7, -1.75, 1.9), .3, expr="surprised", s=1.22, turn=.1, hands=((-.72, 2.45, .7), (.72, 2.45, .7))); sweat(m, t, b)
    actor(m, t, SAM, V(-.35, -1.5, 1.2), -.12, expr="smile", s=1.16, turn=-.3, bank=-.06, hands=((-.18, 1.9, .62), (.18, 1.95, .62))); [heart(m, V(x, y, .3), s) for x, y, s in ((-1.35, 2.95, .8), (-1.0, 2.4, .45), (.95, 2.95, .6))]
    g = V(2.45, -1.95, 2.1); actor(m, t, GRAN, g, -.38, expr="smile", s=1.56, turn=.0, nod=.08, hands=((-.16, 1.75, .85), (.16, 1.85, .85)), talk=False)
scene = F.scene(world)
