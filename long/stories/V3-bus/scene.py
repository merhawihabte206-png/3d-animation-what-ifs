import sys, math; sys.path.insert(0, "stories")
from modern import *
F = MFilm("V3-bus"); B = V(0, 0, 0)
SIT = bus_seat(4, B)                                    # YOU sits in the middle seat, between the two ladies
ME = B + V(0, 0, 1.4)                                   # YOU standing in the aisle
Y11 = B + V(-1.2, 0, .6)                                # YOU small in the aisle, in front of a pole
BG = B + V(.4, 0, 2.5)                                  # BIGGUY, up in the aisle from shot 8
def world(m): bus(m, B); ledsign(m, B + BSIGN, "MIRA", .55)
F.every(lambda m, t: bus_view(m, t, B))                 # the street outside, drawn in every shot
F.stamp(0, 2.5, "ONE DAY", "#ffd21f", (.5, .13), .62)

def sitter(m, t, who, i, cam=0, dx=0, **kw):            # cam = camera yaw in degrees (person turns to face the lens); dx = shift across the seat
    kw.setdefault("expr", "smile")
    return actor(m, t, who, bus_seat(i, B) + V(dx, 0, 0), math.radians(cam), seat=1.15, **kw)
def pop(t0, t=None): return ease(t0, t0 + .18, t)
def on_phone(m, b): phone(m, mid(b.hand[-1], b.hand[1]) + V(0, 0, .06), eye3, .62)
def seated_close(d, y=2.05, yaw=0, s=.88): return close(SIT, d, yaw, .1, y, s)

# 1. YOU on the bus seat, big. Sparks explode round the head, eyes wide.
@F.shot(0, [(0, close(SIT, 6.2, 0, .1, 2.0, 1.0)), (2.0, close(SIT, 5.6, 0, .1, 2.0, 1.0))], "sunny")
def first(m, t, u):
    k = ease(0, .3, t)
    b = you(m, t, SIT, 0, seat=1.15, expr="surprised", hands=((-.35, 1.5, .25), (.35, 1.5, .25)))
    power(m, t, b, k)

# 2. YOU squeezed between two talking LADIES; bubbles of scribbles at the left and right.
@F.shot(F.w("You", 2), (view(B + V(0, 2.55, -1.3), 8.0, 0, .5), view(B + V(0, 2.55, -1.3), 7.6, 0, .5)), "sunny")
def squeezed(m, t, u):
    sitter(m, t, LADY[0], 3, dx=.5, expr="smile", turn=.3, lean=.06, hands=((-.45, 1.2, .2), (.3, 1.3, .3)))
    sitter(m, t, LADY[1], 5, dx=-.5, expr="smile", turn=-.3, lean=.06, hands=((-.3, 1.3, .3), (.45, 1.2, .2)))
    you(m, t, SIT, 0, seat=1.15, expr="surprised", hands=((-.3, 1.35, .25), (.3, 1.35, .25)))
    for x, side in ((-1.0, -1), (1.0, 1)):                  # one bubble over each lady, between the poles
        p = B + V(x, 4.3, -1.3); k = pop(F.w("You", 2) + .2 * (side > 0), t)
        bubble(m, p, "", .32, tail=side, k=k)
        if k > .5: glyphs(m, p + V(0, 0, .2), 2, 3, .15, INKY, eye3, 1 if side > 0 else 0)
F.cue(F.w("You", 2), "pop")

# 3. Close on YOU: eyes go left, then right.
@F.shot(F.w("and"), (close(SIT, 5.5, 0, .1, 2.0, .88), close(SIT, 5.0, 0, .1, 2.0, .88)), "sunny")
def eyes(m, t, u):
    you(m, t, SIT, 0, seat=1.15, expr="surprised", turn=.5 * sin(t * 3.2), hands=((-.35, 1.5, .25), (.35, 1.5, .25)))

# 4. Everybody on the bus turns toward YOU at once.
@F.shot(F.w("they're"), (view(B + V(0, 2.55, -1.3), 8.0, 0, .5), view(B + V(0, 2.55, -1.3), 7.6, 0, .5)), "sunny")
def turnall(m, t, u):
    k = pop(F.w("they're"), t)
    sitter(m, t, LADY[0], 3, dx=.5, expr="smile", turn=.5 * k)
    sitter(m, t, LADY[1], 5, dx=-.5, expr="smile", turn=-.5 * k)
    you(m, t, SIT, 0, seat=1.15 - .3 * k, expr="surprised", hands=((-.35, 1.5 - .3 * k, .25), (.35, 1.5 - .3 * k, .25)))

# 5. The two LADIES lean together and look at YOU.
@F.shot(F.w("Two", 2), (view(B + V(0, 2.55, -1.3), 8.0, 0, .5), view(B + V(0, 2.55, -1.3), 7.6, 0, .5)), "sunny")
def lean(m, t, u):
    k = pop(F.w("Two", 2), t)
    sitter(m, t, LADY[0], 3, dx=.5 + .1 * k, expr="smile", turn=.35 * k, lean=.15 * k, hands=((-.45, 1.3, .2), (.3, 2.25, .45)))
    sitter(m, t, LADY[1], 5, dx=-.5 - .1 * k, expr="smile", turn=-.35 * k, lean=.15 * k, hands=((-.3, 2.25, .45), (.45, 1.3, .2)))
    you(m, t, SIT, 0, seat=1.15, expr="surprised", hands=((-.35, 1.5, .25), (.35, 1.5, .25)))

# 6. Close on LADY, squinting at us.
@F.shot(F.w("Looking"), [(F.w("Looking"), close(bus_seat(3, B), 6.0, 60, .1, 2.8, .88)), (F.w("Looking") + 1.4, close(bus_seat(3, B), 5.4, 60, .1, 2.8, .88))], "sunny")
def looking(m, t, u):
    sitter(m, t, LADY[0], 3, cam=60, expr="smile", turn=.25 * sin(t * 3), lean=.06 + .05 * sin(t * 6), bob=.03 * abs(sin(t * 6)),
           hands=((-.35, 1.7 + .3 * sin(t * 5), .45), (.3 + .2 * sin(t * 4), 1.9 + .4 * sin(t * 4 + 1), .6)))

# 7. SOPA bubble with a soup bowl in front, LADY dreamy.
@F.shot(F.w("soup"), (view(B + V(-1.6, 2.6, -1.35), 7.6, 60, .3), view(B + V(-1.6, 2.6, -1.35), 7.0, 60, .3)), "sunny")
def soup_dream(m, t, u):
    k = pop(F.w("soup"), t)
    sitter(m, t, LADY[0], 3, cam=60, expr="smile", turn=.3, lean=.06, bob=.05 * abs(sin(t * 4)))
    p = B + V(-.9, 4.4, -1.3)
    bubble(m, p, "SOPA", .5, hh=1.9, tail=0, k=k)
    if k > .3: soup(m, t, p + V(-.85, -.5, .3), .6 * k, hot=False)   # bowl left of the bubble, no steam
F.cue(F.w("soup"), "pop")

# 8. BIGGUY, huge, up in the aisle, shouting into a phone. YOU shrinks behind him. Slow push in.
@F.shot(F.w("Big"), [(F.w("Big"), view(B + V(.1, 2.7, 1.2), 12.5, 0, .3)), (F.w("He") - .05, view(B + V(.1, 2.7, 1.2), 11.5, 0, .3))], "sunny")
def big(m, t, u):
    b = actor(m, t, BIGGUY, BG, 0, expr="determined", turn=.2 * sin(t * 2), hands=((-.4, 1.2, .2), (.5, 2.0, .6)))
    phone(m, b.head + V(.95, -.45, .35), eye3, 1., face="call")
    you(m, t, Y11, 0, s=.72, expr="surprised", hands=((-.45, 1.35, .1), (.5, 1.4, .2)))

# 9. Close on BIGGUY: angry brows, bubble in Arabic.
@F.shot(F.w("He's"), (close(BG, 7, 0, .1, 2.3, 1.14), close(BG, 6.3, 0, .1, 2.3, 1.14)), "sunny")
def angry(m, t, u):
    b = actor(m, t, BIGGUY, BG, 0, s=1.14, expr="determined", turn=.3 * sin(t * 9), hands=((-.35, 1.9, .3), (.6, 2.75, .5)))
    phone(m, b.head + V(.55, -.45, .35), eye3, 1., face="call")
    p = BG + V(-.4, 4.4, 0); bubble(m, p, "لا", .5, lang="ar", tail=-1, k=pop(F.w("He's"), t))

# 10. He melts: smile, hearts.
@F.shot(F.w("I"), (close(BG, 5.5, 0, .1, 2.4, 1.14), close(BG, 5.0, 0, .1, 2.4, 1.14)), "sunny")
def melt(m, t, u):
    actor(m, t, BIGGUY, BG, 0, s=1.14, expr="smile", lean=.08, hands=((-.3, 2.0, .5), (.5, 1.5, .1)))
    hearts(m, t, BG + V(1.2, 3.0, .5), 5)
F.cue(F.w("I"), "pop")

# 11. Onions float in his bubble.
@F.shot(F.w("buy"), (view(BG + V(0, 3.0, 0), 8, 0, .2), view(BG + V(0, 3.0, 0), 7.5, 0, .2)), "sunny")
def onions(m, t, u):
    k = pop(F.w("buy"), t)
    actor(m, t, BIGGUY, BG, 0, expr="determined" if u < .5 else "smile", hands=((-.4, 1.3, .1), (.3, 3.25, .45)))
    p = BG + V(-.4, 4.6, 0); bubble(m, p, "بصل", .5, lang="ar", tail=1, k=k)
    if k > .5: onion(m, p + V(.95, -.1, .25), .6)

# 12. Three TEENS in a row, crying with laughter, pushing in on the middle one.
@F.shot(F.w("Three"), [(F.w("Three"), view(B + V(4.8, 2.5, -1.35), 11, -45, .5)), (F.w("crying") - .1, view(B + V(4.8, 2.6, -1.35), 10.6, -45, .5))], "sunny")
def teens(m, t, u):
    for i, who in ((6, TEEN[0]), (7, TEEN[1]), (8, TEEN[2])):
        sitter(m, t, who, i, cam=-45, expr="smile", lean=.3, nod=.25 + .1 * sin(t * 9 + i), bob=.06 * sin(t * 9 + i))

# 13. YOU, red face, pulls the hands up to hide.
@F.shot(F.w("It"), (close(SIT, 5.4, 0, .1, 2.0, .88), close(SIT, 5.0, 0, .1, 2.0, .88)), "sunny")
def hides(m, t, u):
    a = ease(F.w("It"), F.w("It") + .4, t)
    you(m, t, SIT, 0, seat=1.15, expr="surprised", turn=.2 * a, hands=((-.2 + .05 * a, 2.0 + .5 * a, .35 + .1 * a), (.2 - .05 * a, 2.0 + .5 * a, .35 + .1 * a)))

# 14. The phone fills the picture: a pigeon bobbing on the screen.
@F.shot(F.w("pigeon"), (view(B + V(4.8, 2.65, -.2), 11, 0, .3), view(B + V(4.8, 2.65, -.2), 10.2, 0, .3)), "sunny")
def pigeon(m, t, u):
    p, w, h = B + V(4.8, 0, -.15), 3.6, 3.8
    box(m, p + V(0, h / 2 + .5, -.45), (w, h, .05), "#3aa0ff", eye3, 0)          # bright blue screen
    for d in (-1, 1): box(m, p + V(d * (w / 2 + .17), h / 2 + .5, 0), (.34, h + .68, .3), INKY)
    for y in (.5 - .17, h + .5 + .17): box(m, p + V(0, y, 0), (w, .34, .3), INKY)
    bird(m, t, B + V(4.8, .5, -.1), 0, "pigeon", s=2.6, e="happy", turn=.35 * sin(t * 5), peck=.5 + .5 * sin(t * 9), hop=.25 * abs(sin(t * 7)), talk=False)
F.cue(F.w("pigeon"), "squeak")

# 15. Wide: nobody looks at YOU. Everybody on a phone.
@F.shot(F.w("Nobody"), [(F.w("Nobody"), view(B + V(0, 2.55, -1.3), 8.0, 0, .5)), (F.w("Nobody", 2), view(B + V(0, 2.55, -1.3), 7.6, 0, .5))], "sunny")
def nobody(m, t, u):
    for i, who, dx in ((3, LADY[0], .5), (5, LADY[1], -.5)):
        b = sitter(m, t, who, i, dx=dx, expr="neutral", nod=.5, hands=((-.25, 1.85, .45), (.25, 1.85, .45)))
        on_phone(m, b)
    you(m, t, SIT, 0, seat=1.15, expr="neutral", turn=.5 * sin(t * 2.5), hands=((-.35, 1.5, .25), (.35, 1.5, .25)))

# 16. Close on YOU: relief.
@F.shot(F.w("EVER"), (close(SIT, 5.2, 0, .1, 2.0, .88), close(SIT, 4.8, 0, .1, 2.0, .88)), "sunny")
def relief(m, t, u):
    you(m, t, SIT, 0, seat=1.15, expr="smile", bob=.03 * sin(t * 4), hands=((-.3, 1.9, .3), (.3, 1.9, .3)))

# 17. Close on YOU: offended, arms crossed. Last moment: eyes wide like shot 1.
@F.shot(F.w("honestly"), (close(SIT, 5.4, 0, .1, 2.0, .88), close(SIT, 5.0, 0, .1, 2.0, .88)), "sunny")
def offended(m, t, u):
    you(m, t, SIT, 0, seat=1.15, expr="surprised" if u > .7 else "determined", turn=.5 * u, nod=-.12 * u, hands=((-.45, 1.75, .75), (.45, 1.9, .75)))

scene = F.scene(world)
