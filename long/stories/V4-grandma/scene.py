import sys; sys.path.insert(0, "stories")
from modern import *
F = MFilm("V4-grandma")
N = V(60, 0, 0)                          # NANA's studio: the big phone, the drawings on the wall
PX, KX, KZ, YX, YZ = .7, -.5, 1.5, -1.8, .3   # NANA's phone; the KID in front; YOU behind and to the left
KIDF = N + V(KX, 0, KZ)                  # the kid's feet
CX = N[0]                                # x of the studio centre
F.stamp(0, 2.5, "THEY JUST WAVE", "#ffd21f", (.5, .14), .62)
F.stamp(F.w("Six"), F.w("But"), "6 YEARS", "#ffd21f", (.5, .14), .45)

def world(m): studio(m, N, "#ffd27a", "#ff9a5c")
def spoon(m, p):
    """A spoon held in a hand at p: handle going up and out, silver bowl on top."""
    p = V(*p); rod(m, p, p + V(.3, .55, .15), .04, "#c9c9d6", 0, 6); ball(m, p + V(.3, .7, .15), (.14, .2, .06), "#c9c9d6", ink=.02)
def aim(face, d, yaw=0, h=.15):
    """Camera for a face at world point `face`: the face sits about 35% down from the top of the picture."""
    return view(V(*face) - V(0, .1 * d, 0), d, yaw, h)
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

# 1. The giant phone: NANA waves big, the KID in front waves back. Both move. (Shot 16 pulls back to this same picture.)
@F.shot(0, (view(V(CX + .25, 1.95, 0), 7.3, 0, .2), view(V(CX + .25, 1.95, 0), 6.7, -3, .2)), "gold")
def shot_wave(m, t, u):
    p = callphone(m, PX)
    actor(m, t, NANA, p, 0, expr="smile", bob=.04 * sin(t * 8), hands=((-.5, 2.2, .3), (.6, 2.7 + .45 * sin(t * 8), .45)))
    actor(m, t, KID, KIDF, 0, expr="smile", bob=.05 * sin(t * 8), hands=((-.4, 2.0, .3), (.45, 2.6 + .5 * sin(t * 8 + 1), .4)))

# 2. She: close on NANA, she talks, glyphs float out of the phone, up and away from her face.
@F.shot(F.w("She"), (aim(N + V(PX, 2.65, -1), 6, 0), aim(N + V(PX, 2.65, -1), 5.3, -3)), "gold")
def shot_talks(m, t, u):
    p = callphone(m, PX)
    actor(m, t, NANA, p, 0, expr="smile", hands=((-.6, 2.1, .3), (.6, 2.3 + .3 * sin(t * 9), .4)))
    for i in range(3):
        k = (t * .5 + i / 3) % 1
        q = lerp(N + V(PX + .7, 2.5, .3), N + V(PX + .9, 4.0, .3), k)
        glyphs(m, q, 1, 3, .2, INKY, eye3, seed=i)

# 3. He: close on the KID, he shrugs, a little smile.
@F.shot(F.w("He"), (aim(N + V(KX, 2.0, KZ), 6, -6), aim(N + V(KX, 2.0, KZ), 5.3, -3)), "gold")
def shot_shrug(m, t, u):
    w_ = sin(t * 5)
    actor(m, t, KID, KIDF, 0, expr="smile", bob=.03 * w_, hands=((-.85, 1.75 + .15 * w_, .45), (.85, 1.75 + .15 * w_, .45)))

# 4. So: a two-shot, both wave, slower.
@F.shot(F.w("So"), (view(V(CX + .1, 1.95, 0), 7.6, 0, .2), view(V(CX + .1, 1.95, 0), 7.0, -3, .2)), "gold")
def shot_both_wave(m, t, u):
    p = callphone(m, PX)
    actor(m, t, NANA, p, 0, expr="smile", turn=-.2, hands=((-.5, 2.1, .3), (.55, 2.5 + .4 * sin(t * 4), .45)))
    actor(m, t, KID, KIDF, 0, expr="smile", turn=.15, hands=((-.3, 2.0, .3), (.4, 2.5 + .4 * sin(t * 4 + 1), .4)))

# 5. Six: close on the KID: he waves, a little sad. The small stamp says 6 YEARS.
@F.shot(F.w("Six"), (aim(KIDF + V(0, 2.0, 0), 4.6, -4), aim(KIDF + V(0, 2.0, 0), 4.0, -2)), "gold")
def shot_six(m, t, u):
    actor(m, t, KID, KIDF, 0, expr="sad", hands=((-.3, 2.0, .3), (.45, 2.6 + .35 * sin(t * 7), .5)))

# 6. But: YOU looks up, and the gold sparks come.
@F.shot(F.w("But"), (aim(N + V(YX, 2.45, YZ), 6.5, 0), aim(N + V(YX, 2.45, YZ), 6, -3)), "gold")
def shot_but(m, t, u):
    b = you(m, t, N + V(YX, 0, YZ), 0, expr="surprised", nod=-.3, hands=((-.6, 2.1, .3), (.6, 2.1, .3)))
    power(m, t, b, ease(F.w("But") + .1, F.w("But") + .5, t))

# 7. You: YOU sits down on the floor next to the KID, hand up.
@F.shot(F.w("You"), (view(V(CX - 1.25, 1.2, .5), 8.0, 0, .2), view(V(CX - 1.25, 1.2, .5), 7.4, -3, .2)), "gold")
def shot_sit(m, t, u):
    k = ease(F.w("You"), F.w("You") + 1.0, t)
    actor(m, t, KID, KIDF, 0, expr="smile", turn=.15, hands=((-.3, 2.0, .3), (.3, 2.0, .3)))
    you(m, t, N + V(YX, lerp(0, -1.45, k), YZ), .4, expr="smile", lean=.12 * k,
        hands=((-.5, 1.3, .4), (.45, 3.3 - .2 * k, .3)))

# 8. And: NANA talks very fast, hands flying, glyphs pour up and out; YOU and the KID are blown back.
@F.shot(F.w("And"), (view(V(CX - .75, 2.0, 0), 11, 0, .2), view(V(CX - .75, 2.0, 0), 10.4, -2, .2)), "gold")
def shot_fast(m, t, u):
    a = F.w("And"); w_ = sin(t * 12); blow = ease(a, a + .6, t)
    p = callphone(m, PX)
    actor(m, t, NANA, p, 0, expr="smile", nod=.1 * w_, bob=.04 * w_, hands=((-1.0, 2.6 + .7 * w_, .3), (1.0, 2.6 - .7 * w_, .3)))
    actor(m, t, KID, KIDF, 0, expr="surprised", lean=-.3 * blow, hands=((-.3, 2.0, .3), (.3, 2.0, .3)))
    you(m, t, N + V(YX, 0, YZ), .4, expr="surprised", lean=-.3 * blow, hands=((-.6, 2.1, .3), (.6, 2.1, .3)))
    for i in range(4):
        k = (t * .45 + i / 4) % 1
        q = lerp(N + V(PX - .6, 3.4, .3), N + V(-2.6, 3.4, .3), k)
        glyphs(m, q, 1, 3, .28, INKY, eye3, seed=i)
F.cue(F.w("And"), "whoosh")

# 9. You#3: YOU turns to the KID.
@F.shot(F.w("You", 3), (view(V(CX - 1.15, 2.0, .6), 7.4, 0, .2), view(V(CX - 1.15, 2.0, .6), 6.9, -3, .2)), "gold")
def shot_turn(m, t, u):
    actor(m, t, KID, KIDF, 0, expr="smile", turn=.15, hands=((-.3, 2.0, .3), (.3, 2.0, .3)))
    you(m, t, N + V(YX, 0, YZ), .4 + .6 * ease(F.w("You", 3), F.w("You", 3) + .6, t), expr="smile", hands=((-.5, 2.0, .3), (.5, 2.0, .3)))

# 10. you#4: the KID laughs, and NANA laughs the same way.
@F.shot(F.w("you", 4), (view(V(CX + .1, 1.95, 0), 7.6, 0, .2), view(V(CX + .1, 1.95, 0), 7.0, -3, .2)), "gold")
def shot_laugh(m, t, u):
    w_ = sin(t * 16)
    p = callphone(m, PX)
    actor(m, t, NANA, p, 0, expr="smile", bob=.07 * w_, nod=-.35, hands=((-.5, 1.9, .5), (.5, 1.9, .5)))
    actor(m, t, KID, KIDF, 0, expr="smile", bob=.07 * w_, nod=-.35, hands=((-.5, 1.9, .5), (.5, 1.9, .5)))

# 11. She#4: NANA holds up a child's drawing; many drawings behind her on the wall.
@F.shot(F.w("She", 4), (aim(N + V(PX, 2.65, -1), 6.5, 0), aim(N + V(PX, 2.65, -1), 6.0, -3)), "gold")
def shot_drawing(m, t, u):
    p = callphone(m, PX)
    for i, (x, y) in enumerate(((-.7, 3.5), (.9, 3.2), (2.5, 3.6))):
        s_ = F.w("She", 4) + .25 * i; k = ease(s_, s_ + .4, t)
        if k > .03:
            q = N + V(x, y, -4.7); sheet(m, q, (), roll(.05 * (i - 1)), s=1.4 * k); childdraw(m, q + V(0, 0, .12), i, k)
    b = actor(m, t, NANA, p, 0, expr="smile", hands=((-.5, 2.0, .3), (1.0, 2.3, .6)))
    sheet(m, b.hand[1] + V(.3, .1, .2), (), eye3, s=.75)
    childdraw(m, b.hand[1] + V(.3, .1, .35), 2, .5)

# 12. And#2: NANA comes very close to the screen, squints: are you eating?
@F.shot(F.w("And", 2), (aim(N + V(PX, 2.65, -.6), 4.8, 0), aim(N + V(PX, 2.65, -.6), 4.4, -3)), "gold")
def shot_eating(m, t, u):
    p = callphone(m, PX, lerp(-.9, -.6, ease(F.w("And", 2), F.w("And", 2) + .8, t)))
    b = actor(m, t, NANA, p, 0, expr="determined" if t - F.w("are") < .8 else "smile", hands=((-.5, 2.0, .3), (.9, 2.3, .6)))
    spoon(m, b.hand[1])

# 13. They#3: three grandmas look at us and ask the same: NANA, LADY with white hair, NANA again.
@F.shot(F.w("They", 3), (view(V(N[0], 1.9, -1), 11, 0, .2), view(V(N[0], 1.9, -1), 10.3, -3, .2)), "gold")
def shot_row(m, t, u):
    for spec, x, id_, wear in ((NANA, -1.15, None, ()), (LADY[0], 0., None, ("whitecurls",)), (NANA, 1.15, "x2", ())):
        b = actor(m, t, spec, N + V(x, 0, -1), 0, expr="smile", id=id_, wear=wear, hands=(None, (.8, 2.6 + .1 * sin(t * 6), .4)))
        spoon(m, b.hand[1])

# 14. Seven: the globe turns and many small bubbles float round it.
@F.shot(F.w("Seven"), (view(V(0, 3.5, -1.5), 12, 0, .2), view(V(0, 3.5, -1.5), 11, -4, .2)), "gold")
def shot_globe(m, t, u):
    globe(m, t, V(0, 4.2, -1.5), 1.9)
    for i in range(8):
        a = i * pi / 4 + .5 * t
        ball(m, V(2.9 * cos(a), 4.2 + 2.9 * sin(a), -1.5), .2, "#cdeeff", ink=.02)
for i in range(4): F.cue(F.w("Seven") + .25 + .35 * i, "pop")

# 15. Every#4: NANA, the KID and YOU all eat a dumpling, cheeks full.
@F.shot(F.w("Every", 4), (view(V(CX - .35, 1.9, 0), 10, 0, .2), view(V(CX - .35, 1.9, 0), 9.2, -2, .2)), "gold")
def shot_eat(m, t, u):
    w_ = sin(t * 9)
    nb = actor(m, t, NANA, callphone(m, PX), 0, expr="smile", wear=("bulgeL", "bulgeR"), hands=(None, (.5, 2.4 + .2 * w_, .9)))
    kb = actor(m, t, KID, KIDF, 0, expr="smile", wear=("bulgeL", "bulgeR"), hands=((-.3, 2.0, .3), (.3, 2.3 + .2 * w_, .9)))
    yb = you(m, t, N + V(YX + .3, 0, YZ), .4, expr="smile", wear=("bulgeL", "bulgeR"), hands=((-.5, 2.0, .3), (.4, 2.3 - .2 * w_, .9)))
    dumpling(m, nb.hand[1] + V(0, .1, .45), .5); dumpling(m, kb.hand[1] + V(0, .1, .45), .5); dumpling(m, yb.hand[1] + V(0, .1, .45), .5)
F.cue(F.w("Every", 4), "cheer")

# 16. Same: the KID and NANA wave again, big smile. Pulls back to exactly the picture of shot 1, so the loop is seamless.
@F.shot(F.w("Same"), (view(V(CX + .25, 1.95, 0), 6.7, -3, .2), view(V(CX + .25, 1.95, 0), 7.3, 0, .2)), "gold")
def shot_again(m, t, u):
    p = callphone(m, PX)
    actor(m, t, NANA, p, 0, expr="smile", bob=.04 * sin(t * 8), hands=((-.5, 2.2, .3), (.6, 2.7 + .45 * sin(t * 8), .45)))
    actor(m, t, KID, KIDF, 0, expr="smile", bob=.05 * sin(t * 8), hands=((-.4, 2.0, .3), (.45, 2.6 + .5 * sin(t * 8 + 1), .4)))

scene = F.scene(world)
