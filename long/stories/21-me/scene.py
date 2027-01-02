import sys; sys.path.insert(0, "stories")
from tudor import *
F = TFilm("21-me")
O, G, X, A, B = V(0, 0, 0), V(100, 0, 0), V(200, 0, 0), V(300, 0, 0), V(400, 0, 0)     # hall, gallery, castle, palace garden, bedroom
L = F.length
def world(m): hall_of_king(m, O); gallery(m, G, (1, 2, 3, 4, 5, 6)); castle(m, X); garden_of_king(m, A); bedroom(m, B)
def you(m, t, at, yaw=0, chew=False, **kw): return actor(m, t, YOU, at, yaw, wear=("ruff", *(("bulgeR", "bulgeL") if chew else ())), **kw)
def mix(a, b, k): return tuple(x + (y - x) * k for x, y in zip(a, b))
def courtiers(m, t, turn=0, expr="surprised"): court(m, t, [(O + V(x, 0, z)) for x, z in ((-6.4, .6), (-5.0, 1.9), (5.6, 1.3), (7.0, .2))], expr=expr, look=turn)
def flower(m, p, s=1.):
    p = V(*p); rod(m, p, p + up * .45 * s, .02, "#3f8f4a"); [ball(m, p + up * .5 * s + V(.11 * s * cos(a), .05 * s, .11 * s * sin(a)), .1 * s, "#ff6f9f", ink=.008) for a in (0, pi / 3, 2 * pi / 3, pi, 4 * pi / 3, 5 * pi / 3)]; ball(m, p + up * .5 * s, .07 * s, GOLD, ink=.006)
def first_frame(m, anne_wave, t):
    """The hall exactly as the first picture of the film (01-pick shot 1): everybody frozen, Anne talks."""
    king_on_throne(m, 0, O, yaw=-.1, expr="determined", hands=((-.55, 1.6, .5), (.95, 1.55, .55)), lean=0, nod=.05)
    secret_anne(m, t, O, anne_wave, yaw=-.1, talk="N")
    guard(m, 0, O + V(-4.4, 0, -2.6), .2); courtiers(m, 0)
    b = you(m, 0, O + V(-1.1, 0, 3.0), 3.0, chew=True, expr="surprised", hands=((-.55, 1.75, .6), (.6, 1.5, .4)))
    p = b.hand[-1] + V(0, .06, 0); cyl(m, p, .36, .05, "#ffffff"); cake(m, p + up * .05, .7)

# 1. Me. Hi! (YOU spins, Anne waves from close by)
@F.shot(0, (view(B + V(1.6, 2.3, 1.2), 8.6, 6, .3), view(B + V(1.6, 2.2, 1.2), 7.2, 6, .3)), "candle")
def me_hi(m, t, u):
    s = ease(.05, 1.25, t); up_ = sin(s * pi); w = ease(.7, .95, t)
    you(m, t, B + V(.3, 0, 1.3), 2 * pi * s, expr="surprised", hands=((-.55 - .45 * up_, 1.8 + .9 * up_, .2), (.55 + .45 * up_, 1.8 + .9 * up_, .2)))
    actor(m, t, CLEVES, B + V(2.9, 0, 1.0), -.45, talk="N", expr="smile", hands=((-.45, 1.5, .3), (.6, 1.5 + 1.3 * w, .3 + .15 * w * sin(t * 12))))
F.cue(0, "whoosh"); F.cue(F.w("Hi"), "chime")

# 2. Wife number four: Anne steps into frame 4 and points up at the 4
@F.shot(F.w("Wife"), (view(G + V(2.6, 2.6, -1), 8.6, 10, .3), view(G + V(2.6, 2.5, -1), 7.6, 6, .3)), "gold")
def wife_four(m, t, u):
    w = sin(t * 9) * .06
    actor(m, t, CLEVES, frame_spot(4, G) + V(0, 0, .3), .1, talk="N", expr="smile", hands=((-.6, 1.25, .1), (.8, 3.5 + w, .55)))
F.tag(F.w("Wife"), F.w("I") - .05, "ANNE OF CLEVES  WIFE #4")
F.cue(F.w("Wife"), "pop")

# 3. I got the palace: thumb over her shoulder at the palace
@F.shot(F.w("I"), (close(A + V(0, 0, 1.3), 5.4, 10, .2, 2.5), close(A + V(0, 0, 1.3), 4.7, 10, .2, 2.55)), "gold")
def got_palace(m, t, u):
    k = ease(F.w("I") + .1, F.w("I") + .6, t)
    actor(m, t, CLEVES, A + V(0, 0, 1.3), .1, talk="N", expr="smile", hands=((-.45, 1.5, .3), mix((.45, 1.5, .3), (.8, 2.35 + .04 * sin(t * 10), -.7), k)))
    coins(m, t, A + V(0, 6, 1), F.w("I") + .2)
F.cue(F.w("I"), "cheer")

# 4. I got the castle: points the other way, giant gold key over the shoulder
@F.shot(F.w("I", 2), (view(X + V(0, 2.7, 3.4), 9.2, -6, .3), view(X + V(0, 2.6, 3.4), 8.2, -6, .3)), "sunny")
def got_castle(m, t, u):
    k = ease(F.w("I", 2) + .1, F.w("I", 2) + .6, t)
    b = actor(m, t, CLEVES, X + V(0, 0, 5.2), .25, talk="N", expr="smile", hands=((-1.3 * k - .45 * (1 - k), 2.2 * k + 1.5 * (1 - k), .1 * k + .3 * (1 - k)), (.8 * k + .45 * (1 - k), 2.75 * k + 1.5 * (1 - k), .0 * k + .3 * (1 - k))))
    h = b.hand[1] + V(0, .05, 0); rod(m, h, h + V(0, -1.7, 0), .07, GOLD); ball(m, h, .3, GOLD, ink=.01); box(m, h + V(.18, -1.55, 0), (.4, .2, .08), GOLD)
F.cue(F.w("I", 2), "chime")

# 5. I outlived him: she sets a flower on his empty throne and pats it kindly
@F.shot(F.w("I", 3), (view(O + V(-1.0, 2.6, -2.6), 8.6, 12, .3), view(O + V(-1.0, 2.5, -2.6), 7.6, 8, .3)), "gold")
def outlived(m, t, u):
    k = ease(F.w("I", 3) + .2, F.w("I", 3) + .9, t); pat = .1 * sin(t * 7) * k
    seat = O + V(.35, 1.85, -3.5)
    b = actor(m, t, CLEVES, O + V(-1.6, .5, -3.3), .2, talk="N", expr="smile", hands=((-.45, 1.5, .3), mix((1.3, 1.9, .9), (1.2, 1.9 + pat, .8), k)), lean=.08 * k)
    fl = mix(tuple(b.hand[-1]), tuple(seat), k); flower(m, fl, 1.)
F.cue(F.w("I", 3), "tap")

# 6. And every other wife: the empty frames, candles, a kiss to each
@F.shot(F.w("and"), (view(G + V(-7, 2.5, -1.6), 8, 0, .3), view(G + V(7, 2.5, -1.6), 8, 0, .3)), "candle")
def every_wife(m, t, u):
    x = -7 + 14 * u; sw = sin(t * 3.2)
    for i in range(1, 7): candle(m, t, frame_spot(i, G) + V(-1.7, 0, .6), .8, 1.)
    for i in range(1, 7):
        d = abs(x - (i - 3.5) * 5.2)
        if d < 3.0: hearts(m, t, frame_spot(i, G) + V(0, 1.6, .9), 3)
    actor(m, t, CLEVES, G + V(x, 0, .9), 0, talk="N", expr="smile", bob=.05 * abs(sin(t * 10)), hands=((-.45, 1.5, .3), (.9 + .5 * sw, 2.3 + .2 * sw, 1.1)))
F.cue(F.w("and"), "squeak")

# 7. Best breakup EVER: the throne, feet up, goblets clink
@F.shot(F.w("Best"), (view(X + V(-.3, 2.7, 3.2), 9.0, 4, .3), view(X + V(-.3, 2.7, 3.2), 8.0, 4, .3)), "sunny", ext=13)
def best(m, t, u):
    tc = F.w("ever", 2) - .1; k = ease(tc - .6, tc, t)
    throne(m, X + V(-2.6, 0, 3.0))
    b = actor(m, t, CLEVES, X + V(-2.6, 0, 3.5), 0, seat=1.28, talk="N", expr="smile", lean=-.15 + .1 * k, hands=((-.7, 1.6, .5), mix((.4, 1.6, .5), (.9, 2.1, .6), k)))
    goblet(m, b.hand[1] - up * .1, 1.)
    c = you(m, t, X + V(.4, 0, 3.6), -.9, expr="smile", hands=(mix((-.6, 1.6, .2), (-.85, 2.1, .6), k), (.5, 1.6, .2)))
    goblet(m, c.hand[-1] - up * .1, 1.)
    if k > .6: hearts(m, t, X + V(-1.1, 3.6, 3.2), 5)
F.stamp(F.w("Best"), F.w("Now") - .05, "BEST BREAKUP EVER", "#ffd21f", (.5, .12), .8)
F.cue(F.w("ever", 2) - .1, "clang")

# 8. Now put those six seals together: the envelopes circle in the wrong order
@F.shot(F.w("Now"), (view(X + V(0, 3.6, 2), 11.5, 16, .4), view(X + V(0, 3.5, 2), 10.6, 12, .4)), "sunny")
def six_seals(m, t, u):
    w = ease(F.w("Now"), F.w("Now") + .4, t); a = .5 * ease(F.w("Now") + .4, F.w("and", 2) - .3, t)
    actor(m, t, CLEVES, X + V(0, 0, 2.6), 0, talk="N", expr="smile", hands=((-.9 - .2 * sin(t * 8) * w, 2.2 + .6 * w, .4), (.9 + .2 * sin(t * 8) * w, 2.2 + .6 * w, .4)))
    C = X + V(0, 5.0, 3.2)
    for n, th in zip((4, 1, 6, 2, 5, 3), (5 * pi / 6, pi / 2, pi / 6, -pi / 6, -pi / 2, -5 * pi / 6)):
        q = th + a; envelope(m, C + V(3.0 * cos(q), .9 * sin(q), .6 * sin(q)), n, eye3, .8)
F.cue(F.w("Now"), "whoosh")

# 9. And number two: she leans in and points straight at us, one eyebrow up
@F.shot(F.w("and", 2), (close(A + V(0, 0, 3.4), 4.8, -8, .2, 2.55), close(A + V(0, 0, 3.4), 4.2, -8, .2, 2.6)), "gold")
def points_at_us(m, t, u):
    k = ease(F.w("and", 2) + .1, F.w("and", 2) + .45, t)
    actor(m, t, CLEVES, A + V(0, 0, 3.4), 0, talk="N", expr="smile", lean=.22 * k, hands=((-.45, 1.5, .3), mix((.45, 1.5, .3), (.3, 2.4, 1.5), k)))

# 10. First: the very first picture of the film again, everybody frozen, the camera pushes to the bay window
@F.shot(F.w("First"), (view(O + V(1.1, 2.75, -2), 10.6, 4, .5), view(O + V(2.3, 2.75, -2.7), 9.4, 4, .5)), "gold", ext=13)
def first(m, t, u):
    first_frame(m, 0, t)
F.cue(F.w("First"), "whoosh")

# 11. I waved: close on Anne in the bay window, then the camera pulls back to the film's first picture so the video loops
@F.shot(F.w("I", 4), [(F.w("I", 4), view(O + WIN + V(-.3, 2.3, 1.6), 3.6, 0, .1)), (L - .01, view(O + V(1.1, 2.75, -2), 10.6, 4, .5))], "gold", ext=13)
def loop_end(m, t, u):
    first_frame(m, 1, t)
F.cue(F.w("I", 4), "chime")

scene = F.scene(world)
