import sys; sys.path.insert(0, "stories")
from tudor import *
import numpy as np
F = TFilm("09-wife3")
O, G, B, H, S = V(0, 0, 0), V(100, 0, 0), V(200, 0, 0), V(300, 0, 0), V(400, 0, 0)   # hall, gallery, bedroom, chapel, study
JANE_FRAME = frame_spot(3, G)                                                           # Jane Seymour's gold frame is number 3
def world(m): hall_of_king(m, O); gallery(m, G); bedroom(m, B); chapel(m, H); study(m, S)
YOU_P = B + V(2.6, 0, 1.0)                                                              # YOU in your room

def ring(m, p):
    """A gold ring with a diamond, lying in the plane of the picture."""
    p = V(*p); pts = [p + V(.15 * cos(a), .15 * sin(a), 0) for a in np.linspace(0, 2 * pi, 11)]; tube(m, pts, [.03] * 11, GOLD, .012, 8); ball(m, p + up * .2, .09, "#9fe8ff", ink=.012)
def bloom(m, p, s=1.):
    """A flower on the floor: five pink petals, a gold heart, a green stem."""
    p = V(*p); [ball(m, p + V(.13 * s * cos(a), .03, .13 * s * sin(a)), (.12 * s, .04, .09 * s), "#ff8fb0", roll(0), .01, 10, 6) for a in np.linspace(0, 2 * pi, 6)[:5]]; ball(m, p + V(0, .05, 0), .06 * s, GOLD, ink=.01); rod(m, p, p + V(.55 * s, .0, -.25 * s), .025 * s, "#3f8f4f")
def sway(t, k=1.): return k * sin(t * 2.6)

# 1. Letter three: a pink envelope on the desk, the seal breaks and a letter rises out of it.
@F.shot(0, (view(S + V(0, 1.9, .35), 4.4, 6, .3), view(S + V(0, 1.9, .35), 3.9, 6, .3)), "candle")
def letter(m, t, u):
    p = S + V(0, 1.86, .35); k = ease(F.w("three") - .05, F.w("three") + .4, t)
    envelope(m, p, 3, eye3, 1., seal=k < .6)
    if k > .01: sheet(m, p + up * (.05 + .42 * k) + V(0, 0, .12), ("JANE", "SEYMOUR"), eye3, .5 * min(1, k * 2), h=.3)

# 2. Jane: she steps out of her gold frame, hands folded, and curtseys.
@F.shot(F.w("Jane"), (view(G + V(-2.6, 2.3, -1.2), 8.6, 2, .4), view(G + V(-2.6, 2.3, -1.2), 7.8, -2, .4)), "gold")
def jane(m, t, u):
    w0 = F.w("Jane"); cs = ease(w0 + .9, w0 + 1.2, t) * (1 - ease(w0 + 1.7, w0 + 2.1, t))
    actor(m, t, SEYMOUR, G + V(-2.6, 0, -2.5), 0, hands=((-.25, 1.5, .4), (.25, 1.5, .4)), expr="smile", nod=.35 * cs) if t < w0 + .8 else \
        go(m, t, SEYMOUR, G + V(-2.6, 0, -2.5), G + V(-2.6, 0, -.7), w0, w0 + .8, hands=((-.25, 1.5, .4), (.25, 1.5, .4)), expr="smile", nod=.35 * cs)

# 3. He got engaged: Henry on one knee holds up a ring to Seymour.
@F.shot(F.w("He"), (view(O + V(.1, 2.3, 0), 8.6, -6, .4), view(O + V(.1, 2.3, 0), 7.6, -4, .4)), "gold")
def engaged(m, t, u):
    k = ease(F.w("engaged") - .1, F.w("engaged") + .35, t)
    cushion(m, O + V(-1.0, 0, .9), .7, "#8d1f38")
    b = actor(m, t, HENRY, O + V(-1.0, 0, .9), .35, seat=.3, expr="determined" if k < .5 else "smile", hands=((-.35, 1.5, .3), (.35 + .25 * k, 1.9 + 1.2 * k, .8)), lean=.22)
    actor(m, t, SEYMOUR, O + V(1.3, 0, .9), -.35, expr="surprised" if k < .5 else "smile", hands=((-.25, 1.5, .4), (.25, 1.5, .4)), nod=.05 * sin(t * 3))
    ring(m, b.hand[1] + V(0, .05, .05))

# 4. Day after: the calendar flips from 19 May to 20 May, the pair still there.
@F.shot(F.w("one"), (view(O + V(.1, 2.6, .2), 9.4, -4, .4), view(O + V(.1, 2.6, .2), 8.5, -2, .4)), "gold")
def calendar(m, t, u):
    k = ease(F.w("after") - .1, F.w("after") + .4, t); H = .74; piv = V(0, 4.07, 1.8)
    board(m, O + V(0, 3.7, 1.75), "20 MAY", .45, "#fff6e0", "#1f1a28", eye3)
    R = tilt(k * 1.35); board(m, piv + R @ V(0, -H / 2, 0), "19 MAY", .45, "#fff6e0", "#1f1a28", R)
    cushion(m, O + V(-1.0, 0, .9), .7, "#8d1f38")
    actor(m, t, HENRY, O + V(-1.0, 0, .9), .35, seat=.3, expr="smile", hands=((-.35, 1.5, .3), (.6, 2.7, .8)), lean=.08)
    actor(m, t, SEYMOUR, O + V(1.3, 0, .9), -.35, expr="smile", hands=((-.25, 1.5, .4), (.25, 1.5, .4)))

# 5. One day: YOU slowly lowers the letter, the smile going.
@F.shot(F.w("One", 2), (close(YOU_P, 4.6, -6, .1, 2.6, .88), close(YOU_P, 4.0, -6, .1, 2.6, .88)), "candle")
def lowers(m, t, u):
    l = ease(F.w("One", 2), F.w("Day", 2), t)
    b = actor(m, t, YOU, YOU_P, 0, wear=("ruff",), expr="surprised" if l < .5 else "neutral", hands=((-.45, 1.7, .5), (.75, 1.95 - .6 * l, .4)))
    sheet(m, b.hand[1] + V(0, .2, .1), ("JANE", "SEYMOUR"), eye3, .42, h=.3)

# 6. YOU looks straight at the camera, one finger up.
@F.shot(F.w("Day", 2), (close(YOU_P, 4.6, 0, .1, 2.6, .88), close(YOU_P, 4.0, 0, .1, 2.6, .88)), "candle")
def finger(m, t, u):
    k = ease(F.w("Day", 2), F.w("Day", 2) + .25, t)
    b = actor(m, t, YOU, YOU_P, 0, wear=("ruff",), expr="determined", hands=((-.45, 1.6, .4), (.3 + .1 * k, 2.3 + .7 * k, .5)))
    hp = b.hand[1]; rod(m, hp, hp + up * .42, .035, "#ffd0ae", .01, 8)
F.cue(F.w("Day", 2), "thump")

# 7. Jane never argued: Henry waves his arms and talks without end, she nods and smiles.
@F.shot(F.w("Jane", 2), (view(O + V(0, 2.4, 0), 9.6, 0, .3), view(O + V(0, 2.4, 0), 8.6, 0, .3)), "gold")
def talks(m, t, u):
    a = 1.0 + .35 * sin(t * 8)
    actor(m, t, HENRY, O + V(-1.5, 0, .7), .42, expr="determined", hands=((-a, 2.2 + .35 * sin(t * 8), .4), (a, 2.2 - .35 * sin(t * 8), .4)), lean=.05)
    actor(m, t, SEYMOUR, O + V(1.6, 0, .6), -.42, expr="smile", nod=.12 * sin(t * 5), hands=((-.3, 1.6, .3), (.3, 1.6, .3)))

# 8. Her motto: Seymour holds the board with both hands: BOUND TO OBEY AND SERVE.
@F.shot(F.w("Her", 2), (view(O + V(0, 2.1, .8), 7.4, 0, .3), view(O + V(0, 2.1, .8), 6.6, 0, .3)), "gold")
def motto(m, t, u):
    P = O + V(0, 1.7, 1.25); sway_y = .04 * sin(t * 2.5)
    sheet(m, P + V(0, sway_y, 0), ("BOUND TO", "OBEY", "AND SERVE"), eye3, .75, h=.3)
    actor(m, t, SEYMOUR, O + V(0, 0, .75), 0, expr="smile", nod=.05 * sin(t * 2), grab=(P + V(-.62, sway_y, -.05), P + V(.62, sway_y, -.05)))

# 9. She gave him the son: in your bedroom Seymour rocks the baby by candlelight.
@F.shot(F.w("She"), (view(B + V(-.4, 2.3, .4), 7.4, 6, .3), view(B + V(-.4, 2.3, .4), 6.6, 4, .3)), "candle")
def rocks(m, t, u):
    w = sway(t, .05); c = B + V(.4, 1.5, 1.25)
    actor(m, t, SEYMOUR, B + V(.4, 0, .6), -.2, expr="smile", bank=w, hands=((-.55, 1.7, .5), (.55, 1.7, .5)))
    baby(m, c + V(w * 3, 0, .1), .8)

# 10. The son he'd wanted: Henry lifts the baby high, the guards cheer, Anne of Cleves calmly watches at the back.
@F.shot(F.w("almost"), (view(O + V(0, 2.6, .8), 12.6, 0, .3), view(O + V(0, 2.7, .8), 9.6, 0, .3)), "gold", ext=13)
def lift(m, t, u):
    up_k = ease(F.w("almost") + .05, F.w("almost") + .75, t); hug = ease(F.w("years") - .2, F.w("years") + .2, t); c = .5 + .5 * sin(t * 9)
    hy = 1.45 + 1.5 * up_k - .5 * hug                      # height of his hands (the baby is held between them)
    court(m, t, [O + V(x, 0, z) for x, z in ((-5.4, 2.0), (5.2, 2.0), (-2.9, 3.2), (3.0, 3.4))], 0, cheer=up_k)
    actor(m, t, CLEVES, O + V(3.3, 0, -2.3), -.25, s=.6, expr="neutral", talk=False, hands=((-.3, 1.7, .5), (.3, 1.7, .5)))
    guard(m, t, O + V(-3.6, 0, -.6), .2, 0, expr="smile", hands=((-.9, 2.7 + .3 * c, .3), (.9, 2.7 - .3 * c, .3)))
    guard(m, t, O + V(3.6, 0, -.6), -.2, 1, expr="smile", hands=((-.9, 2.7 - .3 * c, .3), (.9, 2.7 + .3 * c, .3)))
    actor(m, t, HENRY, O + V(0, 0, .4), 0, expr="squint" if hug > .5 else "surprised" if up_k < .5 else "smile", hands=((-.55, hy, .3), (.55, hy, .3)), lean=.1 * hug, bob=.05 * sin(t * 5) * up_k)
    baby(m, O + V(0, hy + .05, 1.0), .8)
    if up_k > .2:
        for i in range(10): v = (t * .4 + i / 10) % 1; ball(m, O + V(2.4 * sin(i * 2.1 + t), 5.6 - 5.6 * v, 1.0), (.08, .04, .05), "#ffd1dc" if i % 2 else "#ffe36b", rot(t + i), .008, 8, 5)
F.cue(F.w("almost"), "cheer")

# 11. And twelve days later: the same bed, made and empty, a pink cushion with a small crown, petals falling.
@F.shot(F.w("And", 2), (view(B + V(-4, 1.6, -.6), 7.8, 12, .5), view(B + V(-4, 1.6, -.6), 7.0, 10, .5)), "candle", ext=12)
def empty_bed(m, t, u):
    p = B + V(-4, 1.36, -1.0)
    cushion(m, p, .9, "#e07f9f"); crown_prop(m, p + V(0, .54, 0), .8, rot(.25 * sin(t)))
    candle(m, t, B + V(2.2, 0, -1.0), 1.0, 1.15)
    for i in range(10):
        v = (t * .22 + i / 10) % 1; ball(m, B + V(-4 + 2.2 * sin(i * 2.4), 4.2 - 3.6 * v, .1 + .9 * cos(i * 3.1)), (.08, .03, .05), "#ffb3c7", rot(t * 2 + i), .008, 8, 5)
F.cue(F.w("died", 2), "piano:60")

# 12. She did everything right: her empty frame in the gallery, YOU lays down a flower.
@F.shot(F.w("She", 3), (view(G + V(-2.6, 2.1, -1.6), 9.2, -4, .4), view(G + V(-2.6, 2.1, -1.6), 8.2, -2, .4)), "gold")
def flower(m, t, u):
    k = ease(F.w("right") - .6, F.w("right") + .1, t)
    floor_p = G + V(-2.6, 0, -1.25)
    b = actor(m, t, YOU, G + V(-2.6, 0, -1.9), 0, wear=("ruff",), expr="sad", hands=((-.45, 1.6, .4), (.35 + .05 * k, 1.9 - 1.3 * k, .5 + .3 * k)), nod=.1)
    if k < .05: bloom(m, b.hand[1] + V(0, .05, 0), 1.0)
    else: bloom(m, V(*lerp(b.hand[1], floor_p, k)) if k < 1 else floor_p, 1.5)

# 13. Sad: close on YOU, head down, a hand on her frame.
@F.shot(F.w("It"), (close(G + V(-1.4, 0, -1.9), 4.8, 6, .1, 2.6, .88), close(G + V(-1.4, 0, -1.9), 4.1, 4, .1, 2.6, .88)), "gold")
def sad(m, t, u):
    k = ease(F.w("It") + .2, F.w("It") + .8, t)
    b = actor(m, t, YOU, G + V(-1.4, 0, -1.9), .2, wear=("ruff",), expr="sad", nod=.35 + .05 * sin(t * 2), hands=((-.45, 1.5, .4), (.3, 1.8, .2)), grab=(None, G + V(-1.15, 1.5 - .1 * k, -2.45)))

# 14. When Henry got buried: two tombs side by side in the chapel, moonlight.
@F.shot(F.w("When"), (view(H + V(0, 1.6, -.8), 10.6, 0, .5), view(H + V(0, 1.6, -.8), 9.6, 0, .5)), "moon")
def tombs(m, t, u):
    snow(m, t, H + V(0, 5, 0))
    box(m, H + V(-1.7, 0, -1.6), (2.2, 1.0, 3.2), "#c4c9d8"); box(m, H + V(-1.7, 1.05, -1.6), (2.5, .2, 3.5), "#dfe3ee")
    box(m, H + V(1.7, 0, -1.6), (2.2, 1.0, 3.2), "#c4c9d8"); box(m, H + V(1.7, 1.05, -1.6), (2.5, .2, 3.5), "#dfe3ee")
    crown_prop(m, H + V(-1.7, 1.33 + .02 * sin(t * 2), -1.6), 1.0, rot(.25 * sin(t)))
    cushion(m, H + V(1.7, 1.2, -1.6), 1.0, "#e07f9f")

# 15. Next to her: a slow push on both tombs, light from the window.
@F.shot(F.w("next"), (view(H + V(0, 1.3, -1.2), 7.6, 0, .3), view(H + V(0, 1.3, -1.2), 6.6, 0, .3)), "moon")
def tombs_close(m, t, u):
    snow(m, t, H + V(0, 5, 0))
    box(m, H + V(-1.7, 0, -1.6), (2.2, 1.0, 3.2), "#c4c9d8"); box(m, H + V(-1.7, 1.05, -1.6), (2.5, .2, 3.5), "#dfe3ee")
    box(m, H + V(1.7, 0, -1.6), (2.2, 1.0, 3.2), "#c4c9d8"); box(m, H + V(1.7, 1.05, -1.6), (2.5, .2, 3.5), "#dfe3ee")
    crown_prop(m, H + V(-1.7, 1.33, -1.6), 1.0, rot(.25))
    cushion(m, H + V(1.7, 1.2, -1.6), 1.0, "#e07f9f")

# 16. Rule three: YOU holds the sheet, Just agree with him.
@F.shot(F.w("Rule"), (close(S + V(-.4, 0, 1.3), 5.0, -6, .15, 2.35, .88), close(S + V(-.4, 0, 1.3), 4.4, -6, .15, 2.35, .88)), "candle")
def rule(m, t, u):
    P = S + V(-.4, 1.62, 1.6); sway_y = .03 * sin(t * 3)
    b = actor(m, t, YOU, S + V(-.4, 0, 1.3), -.08, wear=("ruff",), expr="determined", grab=(P + V(-.5, sway_y, -.05), P + V(.5, sway_y, -.05)), turn=.1 * sin(t * 2))
    sheet(m, P + V(0, sway_y, 0), ("RULE #3", "", ""), eye3, .66, h=.3)
    k = ease(F.length - 1.0, F.length - .45, t)
    envelope(m, b.head + V(.9, -.1, .05), 3, eye3, .42 * max(.01, k))
F.stamp(F.w("Just"), F.length, "JUST AGREE WITH HIM", "#ffd21f", (.5, .13), .7)
F.tag(F.w("Jane"), F.w("He") - .1, "JANE SEYMOUR")
F.days((0, 299), (.6, 280), (99, 280))
F.cue(0, "thump"); F.cue(F.w("engaged"), "chime"); F.cue(F.w("Day", 2), "thump"); F.cue(F.w("almost"), "cheer"); F.cue(F.w("died", 2), "piano:60"); F.cue(F.w("Rule"), "click")
scene = F.scene(world)
