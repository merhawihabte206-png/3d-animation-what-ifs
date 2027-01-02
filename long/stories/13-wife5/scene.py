import sys; sys.path.insert(0, "stories")
from tudor import *
F = TFilm("13-wife5")
O, G, B, S, H = V(0, 0, 0), V(100, 0, 0), V(200, 0, 0), V(300, 0, 0), V(400, 0, 0)     # hall, gallery, bedroom, study, chapel
def world(m): hall_of_king(m, O); gallery(m, G); bedroom(m, B); study(m, S); chapel(m, H)
F.days((0, 249), (.6, 230), (99, 230))
F.tag(F.w("Catherine"), F.w("teenager"), "CATHERINE HOWARD")
def you(m, t, at, yaw=0, **kw): return actor(m, t, YOU, at, yaw, wear=("ruff",), **kw)
def candle_out(m, t, p, tout, h=.6, s=1.):
    """A candle that goes out at time tout: wax and a thin smoke curl after it."""
    if t < tout: candle(m, t, p, h, s)
    else:
        p = V(*p); cyl(m, p, .07 * s, h, "#fff6e0", ink=.012, n=12)
        tube(m, [p + up * (h + .03 * s), p + up * (h + .35 * s) + V(.05 * sin(t * 3), 0, 0), p + up * (h + .7 * s) + V(.12 * sin(t * 2.3), 0, 0)], [.012, .022, .03], "#9a9aa8", .008)
def empty_chair(m, p, yaw=0):
    """The council chair with a black hat left on it."""
    chair(m, p, yaw, .95, "#6b3d22"); p = V(*p); box(m, p + V(0, 1.02, 0), (1.25, .08, 1.25), "#15121c", ink=.01); box(m, p + V(0, 1.28, 0), (.75, .46, .75), "#15121c", ink=.01)
def holding(m, t, p):
    """YOU holds the box of letters at belly height, p = its bottom centre."""
    p = V(*p); you(m, t, V(p[0], 0, p[2] - .15), .1, expr="neutral", nod=.45, grab=(p + V(-.68, .3, .2), p + V(.68, .3, .2)))
    chest(m, p, 1., 0, .8); envelope(m, p + V(-.35, 1.42, .05), 1, eye3, .5); envelope(m, p + V(.08, 1.46, -.05), 3, eye3, .5); envelope(m, p + V(.42, 1.4, .1), 6, eye3, .5)

# 1. Letter five. YOU opens it in YOUR room; the purple seal, a sheet slides up.
@F.shot(0, [(0, view(B + V(2.6, 2.0, 3.0), 6.2, 0, .1)), (1.15, view(B + V(2.6, 2.0, 3.0), 5.4, 0, .1))], "gold")
def letter(m, t, u):
    p = B + V(2.6, 1.45, 2.95); k = ease(.3, .9, t)
    you(m, t, B + V(2.6, 0, 2.4), 0, expr="surprised", grab=(p + V(-.62, 0, 0), p + V(.62, 0, 0)))
    envelope(m, p, 5, eye3, .85); sheet(m, p + V(0, .1 + .5 * k, .06), ("", ""), eye3, .8)
# 2. Catherine Howard, in her frame in the gallery. She waves shyly.
@F.shot(F.w("Catherine"), (view(G + V(7.8, 2.4, -1.6), 9.4, -8, .3), view(G + V(7.8, 2.4, -1.6), 8.4, -5, .3)), "gold")
def gallery_howard(m, t, u):
    w = sin(t * 9)
    actor(m, t, HOWARD, frame_spot(5, G) + V(0, 0, .3), .2 * sin(t * 2), expr="smile", hands=((-.35, 1.5, .3), (.25 + .2 * w, 2.2 + .35 * w, .45)), turn=.25, bob=.04 * abs(w))
# 3. She was a teenager: alone in the big hall, dancing with a ribbon.
@F.shot(F.w("She"), (view(O + V(0, 1.9, 0), 20, 8, .6), view(O + V(0, 1.9, 0), 17, 6, .6)), "gold")
def dance(m, t, u):
    q = 1 - ease(F.w("He"), F.w("He") + .3, t); s = q * sin(t * 7)
    b = actor(m, t, HOWARD, O + V(1.4, 0, 2.0), .3 * s, expr="smile" if q > .5 else "surprised", hands=((-.5 - .2 * s, 1.7 + .3 * s, .35), (.6 + .3 * s, 1.9 + .4 * s, .4)), bob=.12 * abs(s), turn=.3 * s)
    tube(m, [b.hand[1] + V(.25 * sin(t * 6 + i * .7), -.3 * i, .05 * i) for i in range(4)], [.06, .06, .05, .04], "#ff4f8a", .015)
# 4. He was forty-nine: HENRY steps in next to her. Her dance stops. A huge shadow.
@F.shot(F.w("He"), (view(O + V(-2.2, 2.3, 1), 14, -10, .5), view(O + V(-1.6, 2.3, 1), 12, -8, .5)), "gold")
def henry_steps(m, t, u):
    k = ease(F.w("He"), F.w("He", 2) - .1, t); hx = lerp(-7.5, -.9, k); hp = O + V(hx, 0, 2.2)
    q = 1 - ease(F.w("He"), F.w("He") + .2, t)
    go(m, t, HENRY, O + V(-7.5, 0, 2.2), O + V(-.9, 0, 2.2), F.w("He"), F.w("He", 2) - .1, expr="determined", hands=((-.9, 1.5, .4), (.9, 1.5, .4)))
    actor(m, t, HOWARD, O + V(1.4, 0, 2.0), -.4 * (1 - q), expr="surprised", hands=((-.5, 1.3, .3), (.5, 1.3, .3)), turn=-.4 * k, nod=.05 * k)
    ball(m, O + V(hx - .2, .012, 2.6), (1.7, .01, 1.0), "#4a3a4a", ink=0);
# 5. He married her the same day: the chapel, he beams, she looks at the floor. SECRET ANNE in the back row with a hanky.
@F.shot(F.w("He", 2), (view(H + V(.3, 2.3, .4), 9.8, 4, .4), view(H + V(.3, 2.3, .4), 9.0, 2, .4)), "gold")
def wedding(m, t, u):
    candle(m, t, H + V(-1.7, 1.1, -1.6), .6, 1.); candle(m, t, H + V(1.7, 1.1, -1.6), .6, 1.)
    actor(m, t, HENRY, H + V(-1.9, 0, .5), .35, expr="smile", hands=((-.5, 1.5, .3), (.9, 1.6, .6)), bob=.03 * sin(t * 4))
    actor(m, t, HOWARD, H + V(.3, 0, .7), -.35, expr="neutral", nod=.45, hands=((-.7, 1.6, .5), (.35, 1.5, .3)))
    box(m, H + V(4.6, .28, -2.7), (2.6, .56, .7), "#6b5a7a")
    b = actor(m, t, CLEVES, H + V(4.6, 0, -2.7), -.3, seat=.56, expr="neutral", hands=((-.5, 1.2, .2), (.35, 1.25, .45)), turn=.2)
    ball(m, b.hand[1] + V(0, .05, .1), (.12, .05, .1), "#ffffff", ink=.01)
# 6. The council table: an empty chair with a black hat, one candle goes out.
@F.shot(F.w("his"), (view(O + V(0, 2.2, 1.5), 9.0, -8, .6), view(O + V(0, 2.1, 1.5), 8.2, -6, .6)), "candle")
def empty_table(m, t, u):
    longtable(m, O + V(0, 0, 2.6), 4.6, "#8d1f38"); empty_chair(m, O + V(0, 0, 1.0))
    candle_out(m, t, O + V(-1.4, 1.35, 2.6), F.w("executed"), .7, 1.1); candle(m, t, O + V(1.6, 1.35, 2.6), .7, 1.1)
# 7. That was the vibe: bells and confetti at the left, guards take the empty chair away at the right.
@F.shot(F.w("That"), (view(O + V(0, 3.2, 1.5), 21, 3, .7), view(O + V(0, 3.0, 1.5), 19, 1, .7)), "candle")
def bells(m, t, u):
    k = ease(F.w("That") + .4, F.w("Nobody") - .2, t); cp = lerp(O + V(0, 0, 1.0), O + V(6.5, 0, 1.4), k)
    box(m, O + V(-5.5, 7.6, 1.0), (5.6, .3, .3), "#6b3d22"); notes(m, t, O + V(-5.5, 8.3, 1.0))
    for i in range(3):
        x = -7.4 + 1.9 * i; sw = .25 * sin(t * 5 + i * 1.3) * ease(F.w("That"), F.w("That") + .3, t)
        rod(m, O + V(x, 7.4, 1.0), O + V(x + sw, 6.6, 1.0), .02, "#444444"); solid(m, O + V(x + sw, 6.0, 1.0), [.6, .6, .45, .25, .08], [0, .08, .55, .85, .98], GOLD, ink=.015, n=14)
    confetti(m, t, O + V(-5.5, 6.0, 1.5), F.w("That"), 60, 3.)
    guard(m, t, cp + V(-.9, 0, .4), 0, 0, pole=False); guard(m, t, cp + V(.9, 0, .4), 0, 1, pole=False); empty_chair(m, cp)
    actor(m, t, HOWARD, O + V(-.6, 0, 2.0), 0, expr="surprised", turn=.7 * sin(t * 1.6), hands=((-.5, 1.3, .3), (.5, 1.3, .3)))
# 8. Nobody looked out for her: the courtiers turn their backs, one after another.
@F.shot(F.w("Nobody"), (view(O + V(0, 2.0, .6), 9.4, -4, .6), view(O + V(0, 2.9, .6), 12.6, -4, 3.0)), "candle")
def turn_backs(m, t, u):
    T0 = F.w("Nobody") + .2
    for i, (x, z) in enumerate(((-4.6, .6), (-3.4, 2.6), (3.6, 2.8), (4.6, .6), (-1.1, 3.9))):
        y = pi * (1 - ease(T0 + .45 * i, T0 + .45 * i + .35, t))
        actor(m, t, COURT[i], O + V(x, 0, z), y, .95, expr="smile", hands=((-.4, 1.5, .3), (.4, 1.5, .3)), id=f"k{i}")
    actor(m, t, HOWARD, O + V(0, 0, .6), 0, expr="neutral", nod=.2, hands=((-.3, 1.3, .2), (.3, 1.3, .2)))
# 9. People went digging: RIZZLY and two courtiers search the study, papers fly.
@F.shot(F.w("People"), (view(S + V(0, 2.0, 1.0), 12, -6, .6), view(S + V(0, 2.0, 1.0), 11.2, -4, .6)), "candle")
def digging(m, t, u):
    candle(m, t, S + V(1.2, 1.35, -.3), .55, 1.3); open_ = .5 + .5 * sin(t * 4)
    chest(m, S + V(2.9, 0, 1.9), open_, -.4, .9)
    actor(m, t, RIZZLY, S + V(-.2, 0, 1.9), .25, expr="determined", lean=.35, hands=((-.4, 1.4 + .3 * sin(t * 9), .5), (.5, 1.5 + .3 * cos(t * 9), .7)))
    actor(m, t, COURT[0], S + V(-3.0, 0, 1.2), .6, expr="surprised", lean=.2, hands=((-.3, 1.3, .4), (.5, 1.2 + .25 * sin(t * 7), .6)), id="d0")
    actor(m, t, COURT[1], S + V(5.0, 0, 1.0), -.6, expr="determined", lean=.2, hands=((-.3, 1.4, .4), (.4, 1.9 + .4 * sin(t * 8), .6)), id="d1")
    for i in range(6): v = (t * .6 + i / 6) % 1; sheet(m, S + V(-1.0 + .7 * i, 1.2 + 3.2 * v, 1.0 + .4 * sin(i + t)), ("", ""), rot(t * 3 + i), .45)
# 10. And they found one letter: RIZZLY holds one small sheet to the candle; a big shadow on the wall.
@F.shot(F.w("And"), (view(S + V(.6, 2.3, 0), 9, -6, .4), view(S + V(.6, 2.3, 0), 8.2, -4, .4)), "candle")
def found(m, t, u):
    k = ease(F.w("And") + .2, F.w("One", 2) - .2, t); candle(m, t, S + V(1.2, 1.35, -.3), .55, 1.3)
    Pp = S + V(.95, 1.45 + .75 * k, 1.95)
    b = actor(m, t, RIZZLY, S + V(.4, 0, 1.5), .1, expr="determined", hands=((-.45, 1.5, .3), (.9, 2.0, .5)), grab=(S + V(-.25, 1.5, 1.3), Pp + V(.3, -.3, -.05)))
    sheet(m, Pp, ("", ""), eye3, .75)
    box(m, S + V(.6 + .5 * k, 2.6 + .5 * k, -3.85), (1.1, 1.25, .02), "#0a0e22", ink=0)
# 11. One small letter, with a small heart on it.
@F.shot(F.w("One", 2), (view(S + V(0, 1.8, .3), 3.8, 0, .2), view(S + V(0, 1.8, .3), 3.3, 0, .2)), "candle")
def small_letter(m, t, u):
    candle(m, t, S + V(1.2, 1.35, -.3), .55, 1.3); sheet(m, S + V(0, 1.35, .3), ("", ""), eye3, 1.2); heart(m, S + V(.25, 1.72, .33), .32, "#e0262f")
# 12. It's still in the National Archives today: the same sheet under glass. STILL EXISTS.
@F.shot(F.w("It's"), (view(G + V(1.6, 1.9, 1.0), 8.6, -8, .4), view(G + V(1.4, 1.9, 1.0), 7.8, -6, .4)), "gold")
def archives(m, t, u):
    p = G + V(2.4, 0, .4)
    box(m, p + V(0, .45, 0), (1.5, .9, 1.1), "#5b3d2a"); box(m, p + V(0, 1.85, 0), (1.6, .06, 1.2), "#7a5a3a", ink=.01)
    for x in (-.75, .75):
        for z in (-.55, .55): rod(m, p + V(x, .9, z), p + V(x, 1.82, z), .03, "#7a5a3a")
    sheet(m, p + V(0, 1.33, 0), ("", ""), eye3, 1.4);
    you(m, t, G + V(1.4, 0, 2.0), .6, expr="surprised", grab=(G + V(1.0, 1.5, 2.0), G + V(2.3, 1.4, 1.0)), turn=.1 * sin(t * 2))
F.stamp(F.w("still"), F.w("She", 3) - .1, "STILL EXISTS", "#ffd21f", (.2, .2), .6)
# 13. She never got to grow up: the frame 5 with a purple cushion, a small crown, a candle, petals falling. Slow push.
@F.shot(F.w("She", 3), (view(G + V(7.8, 2.35, -2), 9.0, -4, .3), view(G + V(7.8, 2.35, -2), 8.2, -2, .3)), "candle")
def grow_up(m, t, u):
    p = frame_spot(5, G); box(m, p + V(0, .45, .1), (.9, .9, .7), "#4d3a5a"); cushion(m, p + V(0, .9, .1), 1, "#7b4fb0"); crown_prop(m, p + V(0, 1.42, .1), .72, rot(t * .4))
    candle(m, t, p + V(-.9, 0, .5), .9, 1.4)
    for i in range(9): v = (t * .35 + i / 9) % 1; ball(m, p + V(1.1 * sin(i * 2.2 + t), 3.6 * (1 - v), .9 + .3 * cos(i * 3.)), (.07, .03, .05), "#ffb3c7", rot(t * 2 + i), .008, 8, 5)
F.cue(F.w("She", 3), "piano:57")
# 14. Rule five: YOU, quiet, holds the sheet. NEVER WRITE IT DOWN.
@F.shot(F.w("Rule"), (close(B + V(1.6, 0, 2.6), 5.8, 0, .15, 2.3), close(B + V(1.6, 0, 2.6), 5.2, 0, .15, 2.3)), "candle")
def rule(m, t, u):
    b = you(m, t, B + V(1.6, 0, 2.6), .05, expr="neutral", hands=((-.6, 1.6, .5), (.6, 1.65, .6)))
    sheet(m, b.hand[1] + V(0, .7, .12), ("RULE #5", ""), eye3, .7)
F.stamp(F.w("Never", 2), F.w("You"), "NEVER WRITE IT DOWN", "#ffd21f", (.5, .13), .68)
# 15. You are holding a box full of six letters.
@F.shot(F.w("You"), (view(B + V(-4, 1.9, 3), 7.6, -4, .3), view(B + V(-4, 1.9, 3), 6.8, -2, .3)), "candle")
def box_held(m, t, u):
    holding(m, t, B + V(-4, .7, 3.05))
# 16. Close on YOU, surprised. Seal letter 5 on top of the box. A hat's shadow grows on the wall behind.
@F.shot(F.w("of"), (view(B + V(-3.8, 2.2, 3), 6.0, 0, .2), view(B + V(-3.8, 2.2, 3), 5.4, 0, .2)), "candle")
def caught(m, t, u):
    k = ease(F.w("of"), F.w("of") + 1.6, t); p = B + V(-4, .7, 3.05)
    holding(m, t, p); envelope(m, p + V(0, 1.3, .15), 5, eye3, .6)
    hp = B + V(-3.6, 3.3, -4.3); box(m, hp + V(0, .0, 0), (2.4 * k + .01, .14, .02), "#0e0b16", ink=0); box(m, hp + V(0, .8 * k, 0), (1.4 * k + .01, 1.6 * k + .01, .02), "#0e0b16", ink=0)
F.cue(0, "thump"); F.cue(F.w("He"), "thump"); F.cue(F.w("He", 2), "thump"); F.cue(F.w("That"), "clang"); F.cue(F.w("Nobody"), "whoosh"); F.cue(F.w("executed"), "pop"); F.cue(F.w("People"), "whoosh"); F.cue(F.w("still"), "chime"); F.cue(F.w("Rule"), "chime"); F.cue(F.w("Never", 2), "tap")
scene = F.scene(world)
