import sys; sys.path.insert(0, "stories")
from modern import *
from tudor import _rects
F = MFilm("L09-suit")
C, M, S = V(0, 0, 0), V(150, 0, 0), V(300, 0, 0)          # city, summit, 1956 studio
BOXC = "#c8a070"
LIS_SPEC = [LADY[0], BIGGUY, STAFF[0], MUM]; LIS_X = [6.8, 9.2, 11.6, 14.0]

def world(m):
    city(m, C); summit(m, M); studio(m, S, "#ffd27a", "#ff9a5c"); sign(m, M + V(9.2, 5.5, -5.2), "DERRIÈRE", .62)
F.clock((0, 14, "HOUR"), (F.w("So"), 13, "HOUR"), (99, 13, "HOUR"))

def car(m, t):
    if F.w("Black") - .05 < t < F.w("Two") - .05: blackcar(m, t, C + V(lerp(-20, 18, ease(F.w("Black"), F.w("Big") + .5, t)), 0, 4.5))
def summit_every(m, t):
    bigwindow(m, t, M, open=ease(F.w("open", 2), F.w("open", 2) + .9, t)); flagpole(m, t, M + V(-5.5, 0, -4.6)); flagpole(m, t, M + V(5.5, 0, -4.6))
F.every(lambda m, t: (summit_every(m, t), car(m, t)))
def city_flags(m, t): flagpole(m, t, C + V(-9, 0, -2.6), h=5.); flagpole(m, t, C + V(13, 0, -2.6), h=5.)

def sheet2(m, p, lines, R=eye3, s=1., col="#fff1d0"):
    """Paper with lines at ONE shared size (the longest line sets it)."""
    p = V(*p); box(m, p, (1.5 * s, 2. * s, .04 * s), col, R, .022 * s); k = min(.62, 1.3 / _rects(max(lines, key=len))[1]) * s
    for i, x in enumerate(lines): text3(m, p + R @ V(0, (.72 - 1.44 * (i + .5) / len(lines)) * s, .03 * s), x, k, "#3a2230", R, .02 * s)

def listeners(m, t, expr="neutral", **kw):
    a = F.w("Terrifying"); k = sat((t - a) / .3); hop = .42 * sin(pi * sat((t - a) / .45)); fr = a <= t < a + 1.2
    for spec, x in zip(LIS_SPEC, LIS_X):
        actor(m, t, spec, S + V(x, hop, -.6 * k), -.25, expr=expr if t < a else "surprised", lean=-.25 * k if fr else 0,
              hands=((-.7, 2.9, .25), (.7, 2.9, .25)) if fr else None, **kw)

# 1. And: YOU walks in carrying boxes; SUIT stands there.
SUIT_P = C + V(1.6, 0, -.4)
@F.shot(0, [(0, view(C + V(-2.6, 1.9, -.4), 9.5, 8, .1)), (1.1, view(C + V(-1.6, 1.9, -.4), 7.3, 4, .1))], "sunny")
def walks(m, t, u):
    b = go(m, t, YOU, C + V(-7.5, 0, 0), C + V(-2.2, 0, 0), .05, 1.0, hands=((-.3, 1.6, .6), (.3, 1.6, .6)))
    mid = (b.hand[-1] + b.hand[1]) / 2; box(m, mid, (.9, .8, .8), BOXC, eye3, .02); box(m, mid + up * .8, (.8, .7, .8), "#d8b080", eye3, .02)
    actor(m, t, SUIT, SUIT_P, 0, expr="smile", hands=((-.5, 1.2, .1), (.5, 1.2, .1)))

# 2. finds: close SUIT over YOU's shoulder, he lifts one finger.
@F.shot(F.w("finds"), close(SUIT_P, 9.0, -72, .6, 2.6, 1.08), "sunny")
def finds(m, t, u):
    you(m, t, C + V(-2.2, 0, 0), pi / 2, expr="neutral")
    actor(m, t, SUIT, SUIT_P, -1.3, expr="smile", hands=((-.45, 1.3, .1), (.45, 3.0, .2)))

# 3. Black: the black car drives past the houses.
@F.shot(F.w("Black"), [(F.w("Black"), view(C + V(-4, 2.6, 2), 30, 0, 1.)), (F.w("Big"), view(C + V(2, 2.6, 2), 30, 0, 1.))], "sunny")
def black(m, t, u): city_flags(m, t)

# 4. Big: the car stops, camera low, looks up at the great white building.
@F.shot(F.w("Big"), (view(C + V(21, 6, -6), 24, 18, -4.5), view(C + V(21, 6, -6), 22, 15, -4.5)), "sunny")
def big(m, t, u): city_flags(m, t)

# 5. Two: presidents turned away from each other, arms crossed; YOU between them, very small.
@F.shot(F.w("Two"), (view(M + V(0, 2.4, -1), 14.4, 0, 1.), view(M + V(0, 2.4, -1), 13.2, 0, 1.)), "gold")
def two(m, t, u):
    actor(m, t, PRES[0], pres_spot(0, M), -1.57, seat=1.15, expr="determined", hands=((.25, 1.6, .55), (-.25, 1.6, .55)))
    actor(m, t, PRES[1], pres_spot(1, M), 1.57, seat=1.15, expr="determined", hands=((.25, 1.6, .55), (-.25, 1.6, .55)))
    you(m, t, M + V(0, 0, -1.5), 0, seat=1.25, wear=("headphones",), expr="neutral")
    cat(m, t, M + V(-2.3, 1.65, -5.3), 0, "sit", "smug", s=.6)

# 6. not: both presidents back to back, determined, steam from both heads.
@F.shot(F.w("not"), (view(M + V(0, 2.6, 0), 11.5, 0, .5), view(M + V(0, 2.6, 0), 10.5, 0, .5)), "gold")
def not_(m, t, u):
    b0 = actor(m, t, PRES[0], pres_spot(0, M), 0, seat=1.15, expr="determined", turn=-.5, lean=-.1, hands=((.2, 1.3, .5), (-.2, 1.3, .5)))
    b1 = actor(m, t, PRES[1], pres_spot(1, M), 0, seat=1.15, expr="determined", turn=.5, lean=-.1, hands=((.2, 1.3, .5), (-.2, 1.3, .5)))
    steam(m, t, b0.top + up * .2, 6, 1.1); steam(m, t, b1.top + up * .2, 6, 1.1)

# 7. Everybody: the staff in a row, sweating; one faints slowly.
@F.shot(F.w("Everybody"), (view(M + V(0, 2.6, -3.6), 16, 0, .6), view(M + V(0, 2.6, -3.6), 14, 0, .6)), "gold")
def everybody(m, t, u):
    for i, x in enumerate((-3.9, -1.3, 1.3, 3.9)):
        b = actor(m, t, STAFF[i], M + V(x, 0, -3.6), 0, expr="sad", wear=("headphones",) if i != 2 else (),
                  bank=(1.15 * ease(5.9, 7.3, t) if i == 3 else 0), hands=((-.45, 1.6, .1), (.45, 1.6, .1)))
        sweat(m, t, b)

# 8. You: close SUIT leans in from the right and points at us.
@F.shot(F.w("You", 2), (close(M + V(3.2, 0, 2.8), 3.3, -8, .1, 2.62, 1.08), close(M + V(3.2, 0, 2.8), 2.9, -8, .1, 2.62, 1.08)), "gold")
def you_point(m, t, u):
    actor(m, t, SUIT, M + V(lerp(9., 3.2, ease(F.w("You", 2), F.w("You", 2) + .35, t)), 0, 2.8), -.2, expr="determined", lean=.12, hands=((-.3, 1.6, .2), (.3, 2.4, 1.5)))

# 9. What: SUIT behind YOU's chair whispers; YOU gulps.
@F.shot(F.w("What"), (view(M + V(0, 2.9, -1.5), 7.5, 22, .3), view(M + V(0, 2.9, -1.5), 6.8, 20, .3)), "gold")
def what(m, t, u):
    g = max(0, 1 - abs(t - F.w("say") - .25) / .15)
    you(m, t, M + V(0, 0, -1.5), 0, seat=1.25, wear=("headphones",), expr="surprised", nod=.18 * g)
    actor(m, t, SUIT, M + V(-2.6, 0, -2.6), 1.17, expr="determined", lean=.3)

# 10. The: extreme close SUIT, shades fill the picture, slow on "exact words".
@F.shot(F.w("The", 2), (close(M + V(0, 0, 2.4), 2.6, 0, .1, 2.62, 1.08), close(M + V(0, 0, 2.4), 2.1, 0, .1, 2.62, 1.08)), "gold")
def the2(m, t, u):
    actor(m, t, SUIT, M + V(0, 0, 2.4), 0, expr="determined", turn=.25 * sin(t * 1.3), hands=((-.2, 1.0, .3), (.2, 1.0, .3)))

# 11. Because: close YOU, sweat, adjusts the headphones, eyes to both sides.
@F.shot(F.w("Because"), (view(M + V(0, 3.6, -1.5), 4.0, 0, .2), view(M + V(0, 3.6, -1.5), 3.6, 0, .2)), "gold")
def because(m, t, u):
    b = you(m, t, M + V(0, 0, -1.5), 0, seat=1.25, wear=("headphones",), expr="neutral", turn=.5 * sin(t * 8), hands=((-.62, 2.85, .05), (.62, 2.85, .05)))
    sweat(m, t, b)

# 12. wrong: a domino row, the first tile says WORD, each one pushes a bigger one over.
TILES = [1.1, 1.4, 1.75, 2.2, 2.7, 3.3]
def domino(m, t):
    x = -2.2
    for i, h in enumerate(TILES):
        w, d = .6 * h, .3 * h; P = S + V(x, 0, 0)
        R = roll(-(pi / 2) * ease(F.w("wrong") + .3 + .25 * i, F.w("wrong") + .55 + .25 * i, t)); c = P + R @ V(0, h / 2, 0)
        box(m, c, (w, h, d), ["#ffd23c", "#ff8f3a", "#4aa8ff", "#49c774", "#ff7aa8", "#8d63c9"][i], R, .02)
        if i == 0: text3(m, c + R @ V(0, 0, d / 2 + .01), "WORD", .2 * h, INKY, R)
        x += .5 * h + .1
@F.shot(F.w("wrong"), view(S + V(2.2, 1.6, 0), 8.3, 0, .8), "noon")
def wrong(m, t, u): domino(m, t)

# 13. Nineteen: 1956, a speaker at a lectern with a fist up; listeners at the side.
@F.shot(F.w("Nineteen"), view(S + V(-1.1, 2.6, 0), 7.7, 0, .5), "noon")
def nineteen(m, t, u):
    table(m, S + V(-3, 0, .1), 2.8, 1.0, 1.0, "#c4803f"); mic(m, S + V(-3, 1.0, .1), .7)
    pump = .35 * abs(sin(t * 4.2))
    actor(m, t, STAFF[1], S + V(-3, 0, -.8), 0, expr="determined", hands=((-.45, 1.1, .6), (.55, 2.7 + pump, .25)))
    b = actor(m, t, STAFF[2], S + V(.9, 0, -.8), 0, expr="neutral", hands=((-.35, 1.3, .6), (.3, 1.05, 1.0)))
    table(m, S + V(.9, 0, .1), 2.0, 1.0, 1.0, "#c4803f")
    listeners(m, t)
F.stamp(F.w("Nineteen"), F.w("The", 3) - .2, "1956", "#e0262f", (.5, .13), 1.0)

# 14. and: an interpreter at a small desk writes, then freezes.
@F.shot(F.w("and", 2), view(S + V(.9, 2.6, 0), 5.2, 0, .4), "noon")
def and2(m, t, u):
    w = t < F.w("and", 2) + 1.1
    actor(m, t, STAFF[2], S + V(.9, 0, -.8), 0, expr="determined", hands=((-.35, 1.3, .6), (.3 + (.05 * sin(t * 30) if w else 0), 1.05, 1.0)), turn=.12 * sin(t * 3))
    table(m, S + V(.9, 0, .1), 2.0, 1.0, 1.0, "#c4803f")

# 15. we: a sheet flies in and fills the picture.
@F.shot(F.w("we"), view(S + V(2.5, 3.5, 0), 6.8, 0, .8), "noon")
def we(m, t, u):
    k = ease(F.w("we"), F.w("we") + .35, t)
    sheet(m, lerp(S + V(14, 4.5, .5), S + V(2.5, 3.6, .8), k), ("WE WILL", "BURY YOU"), roll(.05 + .5 * (1 - k)), lerp(1.2, 1.7, k))

# 16. Terrifying: four listeners all jump back at once.
@F.shot(F.w("Terrifying"), (view(S + V(11.2, 2.6, 0), 10.5, 0, .6), view(S + V(11.2, 2.6, 0), 9.5, 0, .6)), "noon")
def terrify(m, t, u): listeners(m, t, expr="surprised")

# 17. A: a scientist with glasses and a big book, shakes his head, finger up, calm.
@F.shot(F.w("A", 2), view(S + V(-6.5, 2.7, 0), 7.7, 8, .5), "noon")
def scientist(m, t, u):
    b = actor(m, t, SCIENTIST, S + V(-6.5, 0, -.6), .1, expr="neutral", turn=.3 * sin(t * 5.2), hands=((-.95, 1.5, .55), (.5, 3.1, .15)))
    openbook(m, b.hand[-1] + V(0, -.1, .3), eye3, .85, 0, "plant", "star")

# 18. we'll: a new sheet lands over the old one; the listeners breathe out.
@F.shot(F.w("we'll"), (view(S + V(7.5, 3.0, 0), 13, 0, .8), view(S + V(7.5, 3.0, 0), 12, 0, .8)), "noon")
def wellsheet(m, t, u):
    k = ease(F.w("we'll"), F.w("we'll") + .3, t)
    sheet(m, S + V(3.6, 3.6, .8), ("WE WILL", "BURY YOU"), roll(.05), 1.7)
    sheet2(m, lerp(S + V(3.6, 9.5, 1.3), S + V(3.6, 3.6, 1.1), k), ("WE'LL OUTLAST", "YOU"), roll(-.04), 1.7)
    listeners(m, t, expr="smile", bob=.06 * sin(t * 2.6))

# 19. So: close YOU closes the eyes, holds the headphones, sparks.
@F.shot(F.w("So"), (close(M + V(0, 0, -1.5), 4.6, -6, .2, 3.0, 1.), close(M + V(0, 0, -1.5), 4.2, -6, .2, 3.0, 1.)), "gold")
def so(m, t, u):
    b = you(m, t, M + V(0, 0, -1.5), 0, seat=1.25, wear=("headphones",), expr="blink", hands=((-.62, 2.9, .05), (.62, 2.9, .05)))
    power(m, t, b, k=sat((t - F.w("So")) / .3))

# 20. They: PRES0 stands and slams both fists on the table; everyone jumps.
@F.shot(F.w("They"), (view(M + V(0, 2.5, -1.5), 12, 0, .9), view(M + V(0, 2.5, -1.5), 10.8, 0, .9)), "gold")
def they(m, t, u):
    a = F.w("They"); k = ease(a + .15, a + .35, t); hop = .4 * max(0, sin(pi * sat((t - a - .35) / .45)))
    hy = lerp(2.9, 1.55, k)
    actor(m, t, PRES[0], M + V(-4.9, 0, -1.6), 0, expr="determined", hands=((-.45, hy, .6 + .5 * k), (.45, hy, .6 + .5 * k)))
    actor(m, t, PRES[1], pres_spot(1, M), -1.2, seat=1.15 + hop, expr="surprised")
    you(m, t, M + V(0, 0, -1.5), 0, seat=1.25 + hop, wear=("headphones",), expr="surprised")
    for i, x in enumerate((-3.9, -1.3, 1.3, 3.9)):
        actor(m, t, STAFF[i], M + V(x, hop, -3.6), 0, expr="surprised", wear=("headphones",) if i != 2 else (), hands=((-.6, 2.6, .2), (.6, 2.6, .2)))

# 21. BOILING: PRES0 red-hot, steam, whoosh lines.
@F.shot(F.w("BOILING"), (close(M + V(-4.9, 0, -1.6), 3.3, -8, .2, 2.9, 1.), close(M + V(-4.9, 0, -1.6), 2.9, -8, .2, 2.9, 1.)), "gold")
def boiling(m, t, u):
    b = actor(m, t, PRES[0], M + V(-4.9, 0, -1.6), 0, expr="determined", hands=((-.5 + .04 * sin(t * 40), 2.4, .9), (.5 + .04 * sin(t * 41), 2.4, .9)))
    steam(m, t, b.top + up * .1, 7, 1.3); sweat(m, t, b)
    for a in (.5, .9, 2.25, 2.65): c = b.head; whoosh(m, c + V(1.2 * cos(a), 1.2 * sin(a), 0), c + V(1.7 * cos(a), 1.7 * sin(a), 0), .05, "#ff7a3a")
F.stamp(F.w("BOILING"), F.w("He", 3), "RAGE?!", "#e0262f", (.5, .13), 1.0)

# 22. He: close YOU, opens one eye: wait.
@F.shot(F.w("He", 3), (close(M + V(0, 0, -1.5), 4.4, 0, .2, 3.0, 1.), close(M + V(0, 0, -1.5), 4.0, 0, .2, 3.0, 1.)), "gold")
def he3(m, t, u):
    you(m, t, M + V(0, 0, -1.5), 0, seat=1.25, wear=("headphones",), expr="smile", hands=((-.62, 2.9, .05), (.62, 2.9, .05)))

# 23. boiling: PRES0 fans himself with a sheet, pulls his collar.
@F.shot(F.w("boiling", 2), (view(M + V(-4.9, 2.6, -1.6), 7.5, -12, .2), view(M + V(-4.9, 2.6, -1.6), 6.8, -8, .2)), "gold")
def boiling_fan(m, t, u):
    b = actor(m, t, PRES[0], M + V(-4.9, 0, -1.6), 0, expr="determined", hands=((-.25, 2.25, .25), (1.0, 2.5 + .35 * sin(t * 9), .2)))
    sheet(m, b.hand[1] + V(.4, .35, .1), ("", ""), roll(.5 * sin(t * 9)), .55); sweat(m, t, b)

# 24. He'd: PRES0 points politely at the big window; YOU turns toward it.
@F.shot(F.w("He'd"), (view(M + V(-1.5, 4.6, -2), 15, 0, .8), view(M + V(-1.5, 4.6, -2), 14, 0, .8)), "gold")
def hed(m, t, u):
    actor(m, t, PRES[0], M + V(-4.9, 0, -1.6), 2.2, expr="smile", turn=.3, hands=((-.3, 2.1, .3), (.3, 2.3, 1.5)))
    you(m, t, M + V(0, 0, -3.9), pi * ease(F.w("He'd") + .3, F.w("He'd") + 1., t), expr="neutral")
    red_arrow(m, t, M + V(0, 7.9, -5.3), 1.)

# 25. You: YOU at the window pushes it open, curtains blow, papers fly.
@F.shot(F.w("You", 6), (view(M + V(4.0, 3.4, -4.6), 8, -60, .5), view(M + V(4.0, 3.4, -4.6), 7.2, -58, .5)), "gold")
def push(m, t, u):
    a = F.w("You", 6); p = ease(a, a + .6, t)
    you(m, t, M + V(5.6, 0, -4.9), -pi / 2, expr="determined", hands=((-.45, 2.2, .9 + .6 * p), (.45, 2.2, .9 + .6 * p)))
    for i in range(3): sheet(m, M + V(-1.5 - 3.5 * max(0, t - a) * (i + 1), 3.5 + 1.2 * i + .5 * sin(t * 4 + i), -2.9 - .3 * i), ("", ""), roll(.5 * t + i), .6)
    cat(m, t, M + V(2.0, 1.65, -5.3), 0, "sit", "smug", s=.6)

# 26. World: PRES0 and PRES1 shake hands; the staff cheer; confetti.
@F.shot(F.w("World"), view(M + V(0, 2.6, -2.5), 11.4, 0, .8), "gold")
def world_saved(m, t, u):
    a = F.w("World")
    go(m, t, PRES[0], M + V(-4.9, 0, -1.6), M + V(-1.1, 0, -1.6), a, a + .6, yaw=pi / 2, hands=((-.3, 1.6, .5), (.45, 1.65, 1.4)))
    go(m, t, PRES[1], M + V(4.9, 0, -1.6), M + V(1.1, 0, -1.6), a, a + .6, yaw=-pi / 2, hands=((-.3, 1.6, .5), (.45, 1.65, 1.4)))
    for i, x in enumerate((-3.9, -1.3, 1.3, 3.9)):
        hop = .25 * abs(sin(t * 7 + i))
        actor(m, t, STAFF[i], M + V(x, hop, -3.6), 0, expr="smile", wear=("headphones",) if i != 2 else (), hands=((-.7, 2.9, .2), (.7, 2.9, .2)))
    you(m, t, M + V(0, 0, -3.9), 0, expr="smile", hands=((-.7, 2.9, .2), (.7, 2.9, .2)))
    confetti(m, t, M + V(0, 7, -2.5), a + .1, n=90, r=5.)
F.cue(F.w("World"), "cheer")

# 27. You're: close YOU: a small bow, a wink.
@F.shot(F.w("You're"), (close(M + V(0, 0, -3.9), 5.6, 0, .1, 3.0, 1.), close(M + V(0, 0, -3.9), 5.2, 0, .1, 3.0, 1.)), "gold")
def youre(m, t, u):
    a = F.w("You're"); up_ = ease(a, a + .5, t)
    you(m, t, M + V(0, 0, -3.9), 0, expr="smile", hands=((-.6 * up_ - .1 * (1 - up_), 1.5 + 1.7 * up_, .1), (.6 * up_ + .1 * (1 - up_), 1.5 + 1.7 * up_, .1)))

# 28. Word: the door with the sign, SUIT beside it, red arrow to the sign.
@F.shot(F.w("Word", 2), view(M + V(8.5, 3.6, -3.8), 9, 0, .6), "gold")
def word2(m, t, u):
    actor(m, t, SUIT, M + V(5.2, 0, -3.0), .3, expr="determined", hands=((-.3, 1.2, .2), (.4, 2.9, .6)))
    sign(m, M + V(9.2, 5.6, -4.9), "DERRIÈRE", 1.4)
    red_arrow(m, t, M + V(9.2, 7.3, -4.9), .9)
F.stamp(F.w("Word", 2), F.w("And", 3), "WORD 2", "#e0262f", (.2, .15), 1.0)

# 29. And: close YOU, looks at the sign, giggles, hand before the mouth.
@F.shot(F.w("And", 3), (close(M + V(0, 0, -3.9), 4.6, 0, .1, 2.9, 1.), close(M + V(0, 0, -3.9), 4.2, -6, .1, 2.9, 1.)), "gold")
def and3(m, t, u):
    you(m, t, M + V(0, 0, -3.9), 0, turn=.45 * sin(t * 9), expr="squint", hands=(None, (.2, 2.75, .5)), bob=.04 * sin(t * 22))

# 30. It: close SUIT, deadly serious, slowly shakes his head.
@F.shot(F.w("It", 2), (close(M + V(0, 0, 2.4), 3.6, 0, .1, 2.62, 1.08), close(M + V(0, 0, 2.4), 3.2, 0, .1, 2.62, 1.08)), "gold")
def it2(m, t, u):
    actor(m, t, SUIT, M + V(0, 0, 2.4), 0, expr="determined", turn=.45 * sin(2. * (t - F.w("It", 2))), hands=((-.2, 1.0, .3), (.2, 1.0, .3)))

F.cue(F.w("Black"), "whoosh"); F.cue(F.w("wrong"), "clang"); F.cue(F.w("They"), "thump"); F.cue(F.w("Terrifying"), "pop"); F.cue(F.w("open", 2), "squeak")
scene = F.scene(world)
