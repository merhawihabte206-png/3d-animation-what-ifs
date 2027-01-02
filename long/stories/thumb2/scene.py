import sys; sys.path.insert(0, "stories")
from modern import *
F = MFilm("thumb2"); O = V(0, 0, 0)
def world(m): home(m, O)
def base(m, t, dg, me, s=1.55, bub=None):
    frontdoor(m, t, O, 0, .6)
    dog(m, t, dg, -.28, "sit", "wide", turn=-.05, ears=-.9, wag=0, talk=False, s=s, tongue=True)
    you(m, t, me, .42, expr="surprised", hands=((-.62, 2.55, .75), (.62, 2.55, .75)), s=1.3)
@F.shot(0, (view(O + V(2.2, 2.55, 1.2), 7.0, 2, -.3), view(O + V(2.2, 2.55, 1.2), 6.9, 2, -.3)), "gold")
def a(m, t, u):
    base(m, t, V(4.05, -.75, 2.2), V(.25, -1.95, 2.5), 1.72); cat(m, t, cat_behind_sofa(O, .85), .35, "peek", s=1.2)
@F.shot(3, (view(O + V(2.2, 2.55, 1.2), 7.0, -6, -.3), view(O + V(2.2, 2.55, 1.2), 6.9, -6, -.3)), "gold")
def b(m, t, u):
    base(m, t, V(4.0, -.9, 2.5), V(.5, -2.2, 2.9), 1.8); cat(m, t, cat_behind_sofa(O, 1.0), .35, "peek", s=1.2)
scene = F.scene(world)
