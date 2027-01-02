import sys; sys.path.insert(0, "stories")
from tudor import *
F = TFilm("03-box")
B, G = V(100, 0, 0), V(200, 0, 0)                      # YOUR bedroom (night), the gallery of wives
YP = B + V(2.0, 0, 1.6)                                # where YOU stand in the room
def world(m): bedroom(m, B); gallery(m, G)
def mix(a, b, k): return tuple(x + (y - x) * k for x, y in zip(a, b))
def you(m, t, at, yaw=0, **kw):
    """YOU in night clothes (nightcap, nightshirt) and the yellow ruff."""
    return actor(m, t, YOU, at, yaw, wear=("ruff", "nightcap", "nightshirt"), **kw)

# 1. That night: YOU on the edge of the bed, yawning. The box glows under the bed.
@F.shot(0, (view(B + V(-2.4, 1.3, 0), 10.5, 8, -.7), view(B + V(-2.4, 1.3, 0), 9.5, 6, -.7)), "moon")
def that_night(m, t, u):
    k = ease(.1, .75, t)
    ball(m, B + V(-4, .45, -.5), .32, C("#ffd86b", True), ink=0)
    chest(m, B + V(-4, 0, -.5))
    you(m, t, B + V(-4, 0, 1.0), 0, seat=1.35, expr="squint", nod=-.35 * k,
        hands=(mix((-.6, 1.6, .4), (-1.0, 3.1, .3), k), mix((.6, 1.6, .4), (1.0, 3.1, .3), k)))

# 2. There's a box: YOU leans down to look under the bed, the chest slides out.
@F.shot(F.w("there's"), (view(B + V(-1.6, 1.5, .8), 9.0, 12, -.7), view(B + V(-1.7, 1.5, 1.2), 8.2, 10, -.7)), "moon")
def box_out(m, t, u):
    s = ease(F.w("there's") + .3, F.w("there's") + 1.5, t)
    chest(m, B + V(-4, 0, -.5 + 2 * s))
    you(m, t, B + V(.2, 0, 3.0), -1.0, lean=.7, nod=.9, expr="surprised" if s > .5 else "squint",
        hands=((-.6, 1.2, .6), (.6 + .1 * sin(t * 6), 1.0, .8)), turn=-.3)

# 3. No name on it: YOU holds a candle over the closed chest and shrugs.
@F.shot(F.w("No"), (view(B + V(-2.8, 1.6, 1.4), 8, 8, .3), view(B + V(-2.8, 1.6, 1.4), 7.2, 6, .3)), "candle")
def no_name(m, t, u):
    sh = .5 + .5 * sin(t * 4)
    chest(m, B + V(-4, 0, 1.5))
    b = you(m, t, B + V(-1.0, 0, 2.6), -.6, expr="neutral", turn=.5 * sin(t * 2.5),
            hands=((-.3, 1.8, 1.2), (.8, 1.9 + .3 * sh, .3)))
    candle(m, t, b.hand[-1] - up * .2, .5)

# 4. Inside: the lid opens and six letters float up out of the box.
@F.shot(F.w("Inside"), (view(B + V(-3.2, 2.6, 1.0), 9.6, 6, .2), view(B + V(-3.2, 2.9, 1.0), 8.8, 4, .2)), "candle")
def inside(m, t, u):
    o = ease(F.w("Inside"), F.w("Inside") + .5, t)
    chest(m, B + V(-4, 0, 1.5), open=o)
    you(m, t, B + V(-3.2, 0, -.2), .05, seat=1.35, expr="surprised" if o > .3 else "neutral", hands=((-.7, 1.7, .5), (.6, 1.6, .6)))
    for n in range(1, 7):
        k = ease(F.w("Inside") + .35 + .3 * (n - 1), F.w("Inside") + .9 + .3 * (n - 1), t)
        p = mix(B + V(-4, .8, 1.5), B + V(-4 + (n - 3.5) * 1.0, 4.0 + .4 * (n % 2), 1.6), k)
        envelope(m, p, n, roll((n - 3.5) * .12), .6)

# 5. One for every wife: six wives in their frames, each holds her letter.
@F.shot(F.w("One"), (view(G + V(-6.8, 2.4, -1), 11.5, 0, .3), view(G + V(6.8, 2.4, -1), 10.8, 0, .3)), "candle")
def wives_letters(m, t, u):
    for n in range(1, 7):
        b = actor(m, t, WIVES[n], frame_spot(n, G) + V(0, 0, .25), 0, expr="smile",
                  hands=((-.45, 1.5, .6), (.45, 1.5 + .05 * sin(t * 4 + n), .75)))
        envelope(m, b.hand[1], n, eye3, .5)

# 6. One rule in each: close on YOU pulling a sheet out of the envelope.
@F.shot(F.w("One", 2), (close(YP, 6.4, 8, .1, 2.0, .88), close(YP, 5.8, 8, .1, 2.0, .88)), "candle")
def rule_sheet(m, t, u):
    k = ease(F.w("One", 2) + .1, F.w("One", 2) + .9, t)
    b = you(m, t, YP, 0, expr="surprised" if k > .5 else "determined", hands=((-.5, 1.3, .7), (.9, 1.3 + .5 * k, .6)))
    envelope(m, b.hand[-1], 1, eye3, .8)
    sheet(m, b.hand[1] + V(.35 * k, .15 + .25 * k, .05), ("RULE", "#1", ""), eye3, .7)

# 7. Break: the sheet tears in two and flies apart, a guard taps YOU on the shoulder on "next".
@F.shot(F.w("Break"), (view(B + V(2.2, 2.4, 1.6), 9, 8, .3), view(B + V(2.2, 2.4, 1.6), 8.2, 6, .3)), "candle")
def tear(m, t, u):
    k = ease(F.w("Break") + .3, F.w("Break") + 1.0, t)
    b = you(m, t, YP, 0, expr="surprised", hands=((-.6, 1.5, .5), (.6, 1.5, .5)))
    for d, h in ((-1, b.hand[-1]), (1, b.hand[1])):
        box(m, h + V(d * k * .9, k * .3, 0), (.75, 1.9, .05), "#fff1d0", roll(d * k * .6))
    nx = F.w("next")
    if t > nx - .5:
        guard(m, t, mix(B + V(4.6, 0, .4), B + V(2.9, 0, .3), ease(nx - .5, nx + .2, t)), -.3,
              hands=((-.4, 1.4, .2), (-.3, 2.3 + .1 * sin(t * 20), .5)))

# 8. And look at the seals: VERY close on envelope 1, its seal turns to us.
@F.shot(F.w("And", 2), (view(B + V(1.6, 2.3, .6), 3.6, 0, .1), view(B + V(1.6, 2.3, .6), 3.0, 0, .1)), "candle")
def seal_close(m, t, u):
    k = ease(F.w("And", 2) + .1, F.w("And", 2) + 1.0, t)
    envelope(m, B + V(1.6, 2.3, .6), 1, rot((1 - k) * 2.2), 1.3)

# 9. Every seal has one letter on it: six envelopes in a grid, each seal pops in turn.
GRID = ((4, 1, 6), (2, 5, 3))
@F.shot(F.w("Every", 2), (view(B + V(2.5, 2.3, .2), 8.6, 0, .2), view(B + V(2.5, 2.3, .2), 8.0, 0, .2)), "candle")
def grid(m, t, u):
    for r, row in enumerate(GRID):
        for c, n in enumerate(row):
            t0 = 14.6 + .3 * (n - 1)
            bump = max(0., 1. - abs(t - t0) / .3)
            envelope(m, B + V(2.5 + (c - 1) * 2.6, 3.2 - 1.6 * r, .6), n, eye3, .95 + .4 * bump)

# 10. One word: gold letters turn, six seal balls circle them, YOU scratches the head.
@F.shot(F.w("one", 4), (view(B + V(2, 3.6, 1.6), 10.5, -6, .3), view(B + V(2, 3.6, 1.6), 9.6, -4, .3)), "candle")
def one_word(m, t, u):
    c = B + V(2, 5.0, 1.3)
    text3(m, c, "1 WORD", 1.1, "#fff6e0", rot(.5 * sin(t * 2.2)))
    for n in range(1, 7):
        a = t * 1.1 + n * pi / 3
        ball(m, c + V(2.6 * cos(a), .7 * sin(a), .6 * sin(a)), .3, SEAL[n][1], ink=.02)
    you(m, t, YP, 0, expr="neutral", turn=.3 * sin(t * 2),
        hands=((-.6, 1.6, .4), (.3 + .1 * sin(t * 25), 2.9, .2)))

# 11. Collect: YOU hugs six envelopes in both arms.
@F.shot(F.w("Collect"), (view(YP + V(0, 2.4, 0), 7.4, 6, .15), view(YP + V(0, 2.4, 0), 6.8, 4, .15)), "candle")
def collect(m, t, u):
    you(m, t, YP, 0, expr="smile", hands=((.3, 1.5, 1.0), (-.3, 1.5, 1.0)))
    for n in range(1, 7):
        envelope(m, YP + V(((n - 1) % 3 - 1) * .5, 1.25 + .45 * ((n - 1) // 3), .95 + .06 * n), n, roll((n - 3.5) * .08), .5)

# 12. Drop the word: a speech bubble of question marks pops above YOU.
@F.shot(F.w("drop"), (view(B + V(2, 2.8, 1.6), 9.8, -6, .3), view(B + V(2, 2.8, 1.6), 9.0, -4, .3)), "candle")
def comment(m, t, u):
    k = ease(F.w("drop"), F.w("drop") + .3, t)
    you(m, t, YP, 0, expr="surprised", hands=((-.8, 2.3, .4), (.8, 2.3, .4)))
    c = YP + V(0, 4.1, 0); s = .2 + .8 * k
    box(m, c, (3.0 * s, 1.3 * s, .08), "#ffffff")
    ball(m, c + V(-.4, -.8, 0) * s, .18 * s, "#ffffff", ink=.02)
    for i in range(6): question(m, c + V(-1.25 + i * .5, 0, .06) * s, .6 * s, "#1f1a28")
F.stamp(F.w("drop"), F.w("explain") - .05, "COMMENT THE WORD", "#ffd21f", (.5, .13), .8)

# 13. Explain nothing: one finger on the lips, a slow wink. Shhh.
@F.shot(F.w("explain"), (close(YP, 4.6, -8, .1, 2.7, .88), close(YP, 4.0, -8, .1, 2.75, .88)), "candle")
def shh(m, t, u):
    wink = ease(F.w("explain") + .6, F.w("explain") + .9, t)
    you(m, t, YP, -.1, expr="squint" if wink > .5 else "smile", turn=.1 * sin(t * 2),
        hands=((-.6, 1.6, .4), (.15, 2.72, .65)))

# 14. There's a seventh: YOU looks into the box and lifts out envelope 7.
@F.shot(F.w("There's", 2), (view(B + V(-3.2, 2.3, 1.6), 8.6, -6, .3), view(B + V(-3.2, 2.3, 1.6), 7.8, -3, .3)), "candle")
def peek_box(m, t, u):
    k = ease(F.w("There's", 2) + .6, F.w("There's", 2) + 1.4, t)
    chest(m, B + V(-4, 0, 1.5), open=1)
    b = you(m, t, B + V(-2.2, 0, 2.9), -.9, lean=.6 * (1 - .4 * k), nod=.7 * (1 - k), expr="surprised" if k > .5 else "neutral",
            hands=((-.6, 1.6, .5), (.8, 1.5 + .4 * k, .5)))
    envelope(m, mix(B + V(-4, 1.2, 1.5), b.hand[1], k), 7, eye3, 1.0)

# 15. It has your name on it: envelope 7 fills the frame, YOU's eyes look over its top edge.
@F.shot(F.w("It", 3), (view(B + V(2.0, 2.1, 2.4), 5.0, 0, .2), view(B + V(2.0, 2.1, 2.4), 4.6, 0, .2)), "candle")
def its_you(m, t, u):
    you(m, t, YP, 0, expr="surprised", lean=.1, hands=((-.5, 1.2, .2), (.5, 1.2, .2)))
    envelope(m, B + V(2.0, 1.6, 2.45), 7, eye3, 1.1)

# 16. And it's empty: YOU turns it upside down and shakes it. One tiny moth flies out.
@F.shot(F.w("And", 4), (view(B + V(2, 2.6, 1.6), 8.6, 6, .3), view(B + V(2, 2.6, 1.6), 7.8, 4, .3)), "candle")
def upside(m, t, u):
    k = ease(F.w("And", 4) + .1, F.w("And", 4) + .6, t); shake = .12 * sin(t * 28) * k
    b = you(m, t, YP, 0, expr="surprised", hands=((-.6, 1.6, .4), (1.0, 1.9, .6)))
    envelope(m, b.hand[1], 7, roll(pi * k + shake), 1.2)
    mt = t - F.w("And", 4) - .9
    if mt > 0:
        M = b.hand[1] + V(.3 * sin(mt * 3), .9 + 1.2 * mt, .3)
        flap = .9 * sin(t * 40)
        ball(m, M, .06, "#5a4a3a", ink=.01)
        for d in (-1, 1): ball(m, M + V(d * .1, 0, 0), (.1, .04, .02), "#e8dcc8", roll(d * (.6 + flap)), .005)

# 17. Wait: extreme close on YOU, frozen.
@F.shot(F.w("Wait"), (close(YP, 4.1, 4, .15, 2.7, .88), close(YP, 3.9, 4, .15, 2.7, .88)), "candle")
def wait(m, t, u):
    you(m, t, YP, 0, expr="squint" if sin(t * 3) > .7 else "surprised", hands=((-.5, 1.2, .3), (.5, 1.2, .3)))

# 18. Four of these women are dead: four frames empty (puff, candles), only 4 and 6 stay.
GONE = {1: 29.7, 2: 29.95, 3: 30.2, 5: 30.45}
@F.shot(F.w("Four"), (view(G + V(0, 2.4, -2), 25, 0, .4), view(G + V(0, 2.4, -2), 23.5, 0, .4)), "candle")
def empty_frames(m, t, u):
    for n in range(1, 7):
        p = frame_spot(n, G)
        if n not in GONE or t < GONE[n]:
            actor(m, t, WIVES[n], p + V(0, 0, .25), 0, expr="neutral" if n == 4 else "smile",
                  turn=.6 * sin(t * 1.5) if n == 4 else 0., hands=((-.4, 1.3, .3), (.4, 1.3, .3)))
        else:
            u2 = t - GONE[n]
            for j in range(9):
                a = j * .7; r = .2 + .5 * min(u2, .6) * (1 + j % 3 * .3)
                ball(m, p + V(cos(a) * r, 1.6 + sin(a) * r * .8, .4), .18 + .2 * min(u2, .5), "#f4f0ea", ink=.01) if u2 < .7 else None
        candle(m, t, p + V(-.9, 0, .6), .9, 1.4); candle(m, t + 2, p + V(.9, 0, .6), .9, 1.4)

# 19. So who wrote the letters? YOU on the bed among the letters; SECRET ANNE passes the window.
@F.shot(F.w("So"), (view(B + V(-1.0, 2.6, -1), 9.6, 6, -.3), view(B + V(-1.0, 2.6, -1), 8.8, 4, -.3)), "candle")
def so_who(m, t, u):
    for (x, z), n in zip(((-5.2, -2.5), (-2.9, -3.0), (-4.6, -.1), (-2.6, .4)), (1, 2, 3, 4)):
        envelope(m, B + V(x, 1.42, z), n, tilt(-pi / 2), .85)
    go(m, t, CLEVES, V(-.8, 3.2, -4.0) + B, V(2.8, 3.2, -4.0) + B, F.w("So") + .2, F.w("So") + 2.2, s=.6, yaw=0, expr="smile")
    you(m, t, B + V(-4, 0, -.7), 0, seat=1.35, expr="neutral" if t < F.w("So") + 1.5 else "smile", turn=.8 * (1 - ease(F.w("So"), F.w("So") + 1.6, t)),
        hands=((-.6, 1.5, .3), (.6, 1.5, .3)))

# 20. Hold: YOU slams the chest shut and sits on it, smiling nervously.
@F.shot(F.w("Hold"), (view(B + V(-4.0, 1.1, 1.5), 6.6, 30, .3), view(B + V(-4.0, 1.1, 1.5), 6.0, 26, .3)), "candle")
def hold(m, t, u):
    k = ease(F.w("Hold") + .05, F.w("Hold") + .3, t)
    chest(m, B + V(-4, 0, 1.5), open=1 - k)
    b = you(m, t, B + V(-4, 0, 2.0), 0, seat=.74, expr="smile", hands=((-.6, 1.3, .4), (.6, 1.3, .4)))
    sweat(m, t, b)

F.cue(F.w("there's"), "squeak"); F.cue(F.w("Inside"), "chime"); F.cue(F.w("One"), "whoosh"); F.cue(F.w("Break"), "crack")
F.cue(F.w("next"), "tap"); F.cue(F.w("drop"), "pop"); F.cue(F.w("Wait"), "thump"); F.cue(F.w("Four"), "pop"); F.cue(F.w("Hold"), "clang")
F.days((0, 335), (99, 335))
scene = F.scene(world)
