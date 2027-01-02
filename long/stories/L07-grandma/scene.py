import sys; sys.path.insert(0, "stories")
from modern import *
F = MFilm("L07-grandma")
R, N = V(0, 0, 0), V(60, 0, 0)          # the restaurant (YOU, the KID), NANA's studio
KIDT = R + V(7, 0, -.55)                 # the kid's seat
PX, KX, YX = 1.7, -1.9, -3.4             # studio: NANA's phone, the KID, YOU (just behind the kid)
def world(m): restaurant(m, R); studio(m, N, "#ffd27a", "#ff9a5c")
F.clock((0, 18, "HOUR"), (99, 18, "HOUR"))
F.tag(F.w("She"), F.w("He"), "VIETNAMESE"); F.tag(F.w("He"), F.w("So"), "ENGLISH")
F.stamp(F.w("Six"), F.w("They", 2), "6 YEARS", "#ffd21f", (.5, .13), 1.)
F.stamp(F.w("They", 3), F.w("Seven"), "ARE YOU EATING?", "#ffd21f", (.5, .13), .9)

def kidphone(m): phone(m, R + V(8.1, 1.45, .45))     # lowered and to the side: the kid's face stays clear
def phoneframe(m, p, w=4.2, h=5.2):
    """The big phone frame of bigphone(), without the buttons that covered NANA."""
    p = V(*p); t_ = .34
    [box(m, p + V(d * (w / 2 + t_ / 2), h / 2 + .5, 0), (t_, h + 2 * t_, .3), INKY) for d in (-1, 1)]
    box(m, p + V(0, .5 - t_ / 2, 0), (w, t_, .3), INKY); box(m, p + V(0, h + .5 + t_ / 2, 0), (w, t_, .3), INKY)
    ball(m, p + V(2.7, .6, .12), .22, "#e8303a", ink=.02)
def callphone(m, x, z=-1.0):
    """NANA's phone frame at studio x; NANA stands just behind it (z). Returns her feet."""
    phoneframe(m, N + V(x, .2, 0)); return N + V(x, .2, z)
def photo(m, p, t):
    """Framed picture of an old man on the wall: he laughs with NANA."""
    p = V(*p); box(m, p, (1.7, 2.1, .1), "#8d5a2b"); box(m, p + V(0, 0, .06), (1.4, 1.8, .08), "#f3e4c8")
    ball(m, p + V(0, .15, .12), (.42, .5, .1), "#d9a070", ink=.012); ball(m, p + V(0, .45, .14), (.45, .26, .1), "#e8e8ee", ink=.012)
    box(m, p + V(0, -.62, .1), (1.0, .6, .08), "#5a6b86"); rod(m, p + V(-.2, .22, .2), p + V(-.08, .2, .2), .03, "#14111c", 0, 6); rod(m, p + V(.08, .2, .2), p + V(.2, .22, .2), .03, "#14111c", 0, 6)
    m.box(p + V(0, -.3 - .05 * abs(sin(t * 10)), .2), (.35, .1 + .1 * abs(sin(t * 10)), .05), C("#7a2f3a"), 0)
def childdraw(m, p, kind, k):
    """A child's drawing made of props, in front of a sheet at p: 0 yellow sun, 1 red heart, 2 brown dog of 3 balls."""
    p = V(*p)
    if kind == 0: ball(m, p, .45 * k, "#ffd23c", ink=.02)
    elif kind == 1: heart(m, p, 1.3 * k, "#e8303a")
    else:
        ball(m, p + V(0, -.15, 0), (.5 * k, .32 * k, .2 * k), "#8a5630", ink=.02)
        ball(m, p + V(.45 * k, .25 * k, .04), .24 * k, "#8a5630", ink=.02)
        ball(m, p + V(-.55 * k, .2 * k, 0), .12 * k, "#8a5630", ink=.02)

# 1. YOU carries the box tower past, looks at the KID's table.
@F.shot(0, (view(R + V(1.0, 2.2, 1), 12.5, 0, .4), view(R + V(1.0, 2.2, 1), 11.5, -3, .4)), "gold")
def shot_next(m, t, u):
    p = V(lerp(-4.5, 3.5, ease(0, 1.3, t)), 0, 2.)
    kidphone(m); actor(m, t, KID, KIDT, 0, seat=1.25, expr="neutral", hands=(None, (.3, 2.3, .4)))
    you(m, t, p, 0, expr="smile", turn=.45 * ease(.9, 1.37, t), hands=((-.6, 3.1, .2), (.6, 3.1, .2)), grab=(p + V(-.72, 3.35, .2), p + V(.72, 3.35, .2)))
    boxstack(m, p + V(0, 3.75, .2), n=9, s=.6, cols=3)

# 2. A: the KID at his table, chin in the hand, small wave. Face fully visible.
@F.shot(F.w("A"), (view(R + V(7.2, 1.9, .2), 6.6, -6, .3), view(R + V(7.2, 1.9, .2), 6.0, -3, .3)), "gold")
def shot_kid_call(m, t, u):
    kidphone(m)
    actor(m, t, KID, KIDT, 0, seat=1.25, expr="neutral", hands=((-1.0, 2.3 + .35 * sin(t * 8), .3), (.32, 2.9, .5)))

# 3. NANA in the big phone, very close, then she moves back.
@F.shot(F.w("great-grandma"), (close(N + V(PX, .2, -.4), 3., 0, .1, 2.45), close(N + V(PX, .2, -1.2), 3.9, 0, .1, 2.45)), "noon")
def shot_nana_close(m, t, u):
    z = lerp(-.4, -1.2, ease(F.w("great-grandma"), F.w("great-grandma") + 1.0, t))
    p = callphone(m, PX, z)
    actor(m, t, NANA, p, 0, expr="smile", lean=.1 * (1 - u), hands=((-.5, 2.0, .3), (.55 + .1 * sin(t * 8), 2.7 + .35 * sin(t * 8), .45)))

# 4. She talks, bubble upper left, and the SECRET CAT next to the phone.
@F.shot(F.w("She"), (view(N + V(PX - .8, 2.6, -.5), 4.4, 0, .2), view(N + V(PX - .9, 2.6, -.5), 4.0, -4, .2)), "noon")
def shot_nana_talks(m, t, u):
    p = callphone(m, PX)
    actor(m, t, NANA, p, 0, expr="smile", hands=((-.6, 2.1, .3), (.6, 2.3 + .3 * sin(t * 9), .4)))
    cat(m, t, N + V(PX - 2.9, 0, -2.6), .3, "loaf", e="sleepy", s=.75)
    bubble(m, N + V(1.0, 3.6, -.3), "ĂN CƠM CHƯA?", .3, "", tail=1, k=ease(F.w("She") + .1, F.w("She") + .4, t))

# 5. He: close on the KID, shrugs.
@F.shot(F.w("He"), (close(KIDT, 4.6, -8, .1, 2.6), close(KIDT, 4.0, -4, .1, 2.6)), "gold")
def shot_kid_shrug(m, t, u):
    kidphone(m)
    actor(m, t, KID, KIDT, 0, seat=1.25, expr="sad", hands=((-.7, 2.5 + .2 * sin(t * 5), .3), (.7, 2.5 + .2 * sin(t * 5), .3)))
    bubble(m, KIDT + V(-1.5, 3.3, .3), "???", .42, "", tail=1, k=ease(F.w("He") + .1, F.w("He") + .35, t))

# 6. So: split feeling, the KID on the left, NANA's phone on the right, they look at each other.
@F.shot(F.w("So"), (view(N + V(.9, 2.0, 0), 6.8, 0, .2), view(N + V(.9, 2.0, 0), 6.4, -4, .2)), "noon")
def shot_split(m, t, u):
    p = callphone(m, PX)
    actor(m, t, NANA, p, 0, expr="smile", turn=-.45, hands=((-.5, 2.0, .4), (.5, 2.0, .4)))
    actor(m, t, KID, N + V(KX, 0, .8), .5, expr="neutral", turn=.3, hands=((-.3, 2.0, .3), (.3, 2.0, .3)))

# 7. they: both wave at the same time, a little sad.
@F.shot(F.w("they"), (view(N + V(.9, 2.0, 0), 6.6, 4, .2), view(N + V(.9, 2.0, 0), 6.4, 0, .2)), "noon")
def shot_they_wave(m, t, u):
    p = callphone(m, PX); w_ = sin(t * 7)
    actor(m, t, NANA, p, 0, expr="smile", turn=-.45, hands=((-.5, 2.0, .4), (.5, 2.6 + .35 * w_, .5)))
    actor(m, t, KID, N + V(KX, 0, .8), .5, expr="sad", turn=.3, hands=((-.3, 2.0, .3), (.4, 2.6 + .35 * w_, .4)))

# 8. Six: calendar pages fall between them.
@F.shot(F.w("Six"), (view(N + V(.9, 2.3, 0), 6.8, 0, .4), view(N + V(.9, 2.3, 0), 6.4, 3, .4)), "noon")
def shot_six(m, t, u):
    p = callphone(m, PX)
    actor(m, t, NANA, p, 0, expr="sad", turn=-.45, hands=((-.5, 2.0, .4), (.5, 2.0, .4)))
    actor(m, t, KID, N + V(KX, 0, .8), .5, expr="sad", turn=.3, hands=((-.3, 2.0, .3), (.3, 2.0, .3)))
    for i, w in enumerate(("JAN", "FEB", "MAR", "APR")):
        s_ = F.w("Six") + .2 + .35 * i
        if t > s_:
            k = sat((t - s_) / .9); sheet(m, N + V(-1.0 + .9 * i, lerp(5.6, .6, k * k), .2), (w, ""), roll(.4 * sin(i + 2 * k)), s=.9)

# 9. They: close on the KID's small hand, slow wave, it sinks.
@F.shot(F.w("They", 2), (view(N + V(KX, 1.9, .8), 4.4, -10, .2), view(N + V(KX, 1.9, .8), 4.0, -6, .2)), "noon")
def shot_small_hand(m, t, u):
    actor(m, t, KID, N + V(KX, 0, .8), 0, expr="sad", turn=.3, hands=((-.3, 2.0, .3), (.5, 2.9 + .25 * sin(t * 3.5) - .7 * u, .4)))

# 10. You: leans in beside the KID, sparks, hand raised: I can help.
@F.shot(F.w("You"), (view(N + V(.0, 2.2, 0), 7.6, 0, .3), view(N + V(.0, 2.2, 0), 7.2, -2, .3)), "noon")
def shot_you_help(m, t, u):
    x = lerp(-7.6, YX, ease(F.w("You"), F.w("You") + .6, t))
    p = callphone(m, PX)
    actor(m, t, NANA, p, 0, expr="smile", hands=((-.5, 2.0, .4), (.5, 2.0, .4)))
    actor(m, t, KID, N + V(KX, 0, .8), 0, expr="neutral", turn=.3, hands=((-.3, 2.0, .3), (.3, 2.0, .3)))
    b = you(m, t, N + V(x, 0, .3), .4, lean=.12, expr="smile", hands=(None, (.45, 3.3, .3)))
    power(m, t, b, ease(F.w("You") + .2, F.w("You") + .6, t))

# 11. And: NANA explodes with joy; bubbles with hearts and props fly out of the phone.
@F.shot(F.w("And"), (view(N + V(PX, 2.4, -1.2), 4.0, 0, .2), view(N + V(PX, 2.5, -1.2), 3.8, -4, .2)), "noon")
def shot_nana_joy(m, t, u):
    p = callphone(m, PX); w_ = sin(t * 12)
    actor(m, t, NANA, p, 0, expr="smile", nod=.12 * w_, bob=.04 * w_, turn=.15 * sin(t * 7), hands=((-1.0, 2.6 + .7 * w_, .3), (1.0, 2.6 - .7 * w_, .3)))
    cat(m, t, N + V(-.2, 0, -2.6), -.3, "loaf", e="sleepy", s=.6)
    for i in range(4):
        s_ = F.w("And") + .35 * i + .2; k = ease(s_, s_ + .5, t)
        if k > .03:
            q = lerp(N + V(PX - .6, 2.6, -.3), N + V(.4 + 1.0 * i, 3.0 + .4 * (i % 2), -.3), k)
            bubble(m, q, "", .2, tail=None, k=k)
            dumpling(m, q + V(0, 0, .2), .2 * k) if i % 2 else heart(m, q + V(0, 0, .2), .26 * k)

# 12. without: NANA talks on and on, glyphs stream out of the phone, YOU and the KID lean back.
@F.shot(F.w("without"), (view(N + V(-.2, 2.6, 0), 8.6, 0, .3), view(N + V(-.2, 2.6, 0), 8.2, -3, .3)), "noon")
def shot_listen(m, t, u):
    callphone(m, PX)
    actor(m, t, NANA, N + V(PX, .2, -1.0), 0, expr="smile", bob=.05 * sin(t * 9), hands=((-.7, 2.3 + .3 * sin(t * 6), .4), (.7, 2.3 + .3 * sin(t * 6 + 1), .4)))
    actor(m, t, KID, N + V(KX, 0, .8), 0, expr="neutral", turn=.3, lean=-.12, hands=((-.3, 2.0, .3), (.3, 2.0, .3)))
    you(m, t, N + V(YX, 0, .3), .4, expr="surprised", lean=-.15, turn=.45 * sin(t * (2 + 3 * u)), bob=.03 * sin(t * (5 + 8 * u)), hands=((-.6, 2.1, .3), (.6, 2.1, .3)))
    for i in range(6):
        k = (t * .5 + i / 6) % 1
        q = lerp(N + V(PX - .5, 2.6, .3), N + V(-4.6, 2.6 + .7 * sin(i * 2.1), .3), k)
        glyphs(m, q, 2, 4, .3, INKY, eye3, seed=i)

# 13. You#2: YOU turns to the KID and kneels to his height. Soft push in.
@F.shot(F.w("You", 2), (view(N + V(-2.6, 1.9, .5), 6.4, -4, .3), view(N + V(-2.8, 1.9, .5), 5.8, -2, .3)), "noon")
def shot_kneel(m, t, u):
    actor(m, t, KID, N + V(KX, 0, .8), 0, expr="neutral", turn=-.45, hands=((-.3, 2.0, .3), (.3, 2.0, .3)))
    you(m, t, N + V(YX, 0, .3), .9, s=.7, lean=.18, expr="smile", turn=.6, hands=((-.6, 1.6, .5), (.6, 1.6, .5)))

# 14. She#3: close on the KID, he looks up.
@F.shot(F.w("She", 3), (close(N + V(KX, 0, .8), 3.4, -6, .1, 1.9), close(N + V(KX, 0, .8), 3.0, -3, .1, 1.9)), "noon")
def shot_kid_up(m, t, u):
    actor(m, t, KID, N + V(KX, 0, .8), 0, expr="neutral", turn=.35 * ease(0, .8, t), nod=-.2 * u, hands=((-.3, 2.0, .3), (.3, 2.0, .3)))

# 15. you#3: NANA laughs, head thrown back; the old man in the picture laughs the same.
@F.shot(F.w("you", 3), (view(N + V(2.0, 2.6, -1.2), 4.4, 0, .2), view(N + V(2.0, 2.6, -1.2), 4.0, -3, .2)), "noon")
def shot_laugh(m, t, u):
    p = callphone(m, PX); w_ = sin(t * 16)
    actor(m, t, NANA, p, 0, expr="smile", bob=.07 * w_, nod=-.35, hands=((-.5, 1.9, .5), (.5, 1.9, .5)))
    photo(m, N + V(4.0, 3.3, -4.7), t)

# 16. exactly: the KID laughs in exactly the same way: smile, head thrown back, fast bob.
@F.shot(F.w("exactly"), (close(N + V(KX, 0, .8), 3.4, -4, .1, 1.9), close(N + V(KX, 0, .8), 3.0, 0, .1, 1.9)), "noon")
def shot_kid_laugh(m, t, u):
    w_ = sin(t * 16)
    actor(m, t, KID, N + V(KX, 0, .8), 0, expr="smile", bob=.07 * w_, nod=-.35, hands=((-.5, 1.9, .5), (.5, 1.9, .5)))

# 17. She#4: NANA points proudly at three big child drawings on the wall.
@F.shot(F.w("She", 4), (view(N + V(-1.6, 3.0, -1), 10.5, 0, .2), view(N + V(-1.6, 3.0, -1), 9.8, -3, .2)), "noon")
def shot_drawings(m, t, u):
    p = callphone(m, PX)
    actor(m, t, NANA, p, 0, expr="smile", hands=((-1.4, 2.7, .3), (.5, 2.2, .4)))
    for i, x in enumerate((-6.0, -3.6, -1.2)):
        s_ = F.w("She", 4) + .35 * i; k = ease(s_, s_ + .4, t)
        if k > .03:
            q = N + V(x, 3.2, -4.7); sheet(m, q, (), roll(.05 * (i - 1)), s=1.3 * k); childdraw(m, q + V(0, 0, .12), i, k)

# 18. every#2: close on the KID: small smile, tears of joy, hand on the mouth.
@F.shot(F.w("every", 2), (close(N + V(KX, 0, .8), 3.3, 0, .1, 1.9), close(N + V(KX, 0, .8), 3.0, -3, .1, 1.9)), "noon")
def shot_tears(m, t, u):
    b = actor(m, t, KID, N + V(KX, 0, .8), 0, expr="smile", hands=(None, (.3, 2.95, .5)))
    for d in (-1, 1): ball(m, b.head + V(d * .17, -.05 - .45 * u, .28), .035, "#8fd3ee", ink=0)

# 19. And#2: NANA raises one hand, loving and serious, and comes close to the camera.
@F.shot(F.w("And", 2), (close(N + V(PX, .2, -.6), 4.2, 0, .1, 2.6), close(N + V(PX, .2, -.6), 3.6, 0, .1, 2.6)), "noon")
def shot_finger(m, t, u):
    p = callphone(m, PX, lerp(-1.0, -.5, ease(F.w("And", 2), F.w("And", 2) + .8, t)))
    actor(m, t, NANA, p, 0, expr="squint", hands=((-.5, 2.0, .3), (.45, 3.2, .5)))

# 20. are: the bubble with the soup bowl; on "eating" she points at us.
@F.shot(F.w("are"), (view(N + V(1.0, 2.6, -1), 4.4, 0, .2), view(N + V(1.0, 2.6, -1), 4.0, -3, .2)), "noon")
def shot_soup(m, t, u):
    p = callphone(m, PX); k = ease(F.w("eating") - .2, F.w("eating") + .2, t)
    hand = tuple(a + (b - a) * k for a, b in zip((.45, 2.0, .6), (.3, 2.4, 1.5)))
    b = actor(m, t, NANA, p, 0, expr="squint", hands=((-.5, 2.0, .6), hand))
    soup(m, t, b.hand[-1], .5)
    bubble(m, N + V(1.0, 3.4, -.6), "ĂN CƠM CHƯA?", .3, "", tail=1, k=ease(F.w("are") + .1, F.w("are") + .4, t))

# 21. They#3: a row of five grandmas raise the same finger at the same time.
@F.shot(F.w("They", 3), (view(N + V(0, 2.4, 0), 13.5, 0, .3), view(N + V(0, 2.4, 0), 12.5, -4, .3)), "noon")
def shot_row(m, t, u):
    for spec, x, id_, wear in ((NANA, -6., None, ()), (NANA, -3., "x2", ()), (NANA, 0., "x3", ()), (ELDER, 3., None, ()), (LADY[0], 6., None, ("whitecurls",))):
        actor(m, t, spec, N + V(x, 0, 0), 0, expr="determined", id=id_, wear=wear, hands=(None, (.45, 3.5, .3)))

# 22. Seven: the studio globe turns, little soup bowls go round it, endless.
@F.shot(F.w("Seven"), (view(N + V(0, 3.4, -1), 16, 0, .3), view(N + V(0, 3.4, -1), 15, -4, .3)), "noon")
def shot_globe(m, t, u):
    globe(m, t, N + V(0, 4.2, -1.5), 2.0)
    for i in range(6):
        a = i * pi / 3 + .6 * t
        soup(m, t, N + V(4.2 * cos(a), 4.2 + 3.0 * sin(a), -1.5), .8)

# 23. Every#3: the KID and NANA lift a dumpling to each other; YOU wipes a tear; hearts.
@F.shot(F.w("every", 3), (view(N + V(-.2, 2.4, 0), 7.6, 0, .3), view(N + V(-.2, 2.4, 0), 7.2, -3, .3)), "noon")
def shot_last(m, t, u):
    nb = actor(m, t, NANA, callphone(m, PX), 0, expr="smile", hands=(None, (.5, 2.4, 1.0)))
    kb = actor(m, t, KID, N + V(KX, 0, .8), 0, expr="smile", hands=((-.3, 2.0, .3), (.35, 2.6, .9)))
    dumpling(m, kb.hand[1], .5); dumpling(m, nb.hand[1], .5)
    you(m, t, N + V(YX, 0, .3), .35, expr="smile", hands=((-.35 + .1 * sin(t * 9), 2.9, .45), (.5, 2.3, .3)))
    hearts(m, t, N + V(-.3, 1.3, .5))

F.cue(F.w("And"), "cheer")
for i in range(4): F.cue(F.w("And") + .2 + .35 * i, "pop")
for i in range(4): F.cue(F.w("Six") + .2 + .35 * i, "pop")
scene = F.scene(world)
