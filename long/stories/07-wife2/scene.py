import sys; sys.path.insert(0, "stories")
import numpy as np
from tudor import *
F = TFilm("07-wife2")
O, G, A, WG, S, H, L = V(0, 0, 0), V(100, 0, 0), V(200, 0, 0), V(600, 0, 0), V(300, 0, 0), V(400, 0, 0), V(500, 0, 0)  # hall, gallery, summer garden, winter garden, study, chapel, Vatican library
P = O + V(-1.1, 0, 3)                                                                                                 # where YOU stand in the hall
def fwd(yaw): return V(sin(yaw), 0, cos(yaw))                                                                          # the direction a person at this yaw faces
def world(m):
    hall_of_king(m, O); gallery(m, G, (1, 2, 3, 4, 5, 6)); garden_of_king(m, A); garden_of_king(m, WG, winter=True)
    study(m, S); chapel(m, H); library(m, L)
def library(m, o):
    o = V(*o); room(m, o, 24, 8, 10, "#efe6d2", "#b9a47e", 44, False)
    for x in (-8.5, -4.5, -.5, 3.5, 7.5):
        box(m, o + V(x, 3.6, -3.6), (2.6, 6.4, .6), "#7a5a3a")
        for r in range(5):
            for k in range(4): box(m, o + V(x - .9 + .6 * k, .95 + 1.1 * r, -3.2), (.4, .85, .25), ["#b8322f", "#1f8a55", "#2b4fa8", "#e0a040", "#8d63c9"][(k + r) % 5], ink=.01)
    for x in (-6.5, 6.5): cyl(m, o + V(x, 0, -1.6), .5, 8, "#f4f1ea", ink=.012)
    box(m, o + V(0, 9.4, -3.7), (24, .5, .5), "#6b3d22", ink=.02)
# ---------- people and props ----------
def hedge_anne(m, t):
    """Anne of Cleves, small, behind the hedge, watering a rose."""
    a = A + V(-5.6, 0, -6.3); actor(m, t, CLEVES, a, .3, expr="smile", hands=((-.3, 1.5, .2), (.5, 1.25 + .15 * sin(t * 5), .7)), talk=False)
    can = a + V(.9, 1.45 + .15 * sin(t * 5), .75); box(m, can, (.3, .26, .22), "#3a9fd8", ink=.014)
    for i in range(5): ball(m, can + V(-.25 - .15 * i, -.2 - .18 * i, .0), .035, "#9fe0ff", ink=0, n=8, k=6)
def bouquet(m, hp):
    for i, c in enumerate(("#ff4f6e", "#ffffff", "#ffd23c", "#ff8fb0", "#b98aff")): ball(m, hp + V(.12 * sin(i * 2.1), .22 + .1 * (i % 2), .05 * cos(i)), .12, c, ink=.012, n=10, k=7)
    rod(m, hp, hp + V(0, -.55, 0), .025, "#3f8f4a")
def paper_balls(m, t, c, t0, spots):
    for i, (x, z) in enumerate(spots):
        k = ease(t0 + .1 * i, t0 + .1 * i + .25, t)
        if k > .01: ball(m, c + V(x, .14 * k, z), .15 * k, "#ffffff", ink=.012, n=10, k=7)
def heart_falls(m, t, p, t0, n=5):
    for i in range(n):
        v = min(1., max(0., (t - t0 - .12 * i) / 1.1)); heart(m, p + V(.5 * cos(i * 1.7), 1.1 - 1.3 * v, .12 * i), .55 * (1 - .4 * v))

# ---------- letter 2 ----------
@F.shot(0, (view(S + V(0, 1.85, -.2), 4.6, 0, .6), view(S + V(0, 1.85, -.2), 4.0, 0, .6)), "candle")
def letter(m, t, u):
    p = S + V(0, 1.9, -.2)
    envelope(m, p, 2, s=1.3)
    sh = ease(.62, 1.05, t); sheet(m, p + V(0, .1 + .55 * sh, .14), ("DEAR HENRY", "I LOVE YOU"), eye3, .7 * max(.01, sh), h=.4)
F.tag(F.w("Anne"), F.w("He"), "ANNE BOLEYN")
# ---------- 2: she steps out of her frame ----------
@F.shot(F.w("Anne"), (view(G + V(-7.8, 2.4, -1), 10, 0, .5), view(G + V(-7.8, 2.4, -1), 9, 0, .5)), "gold")
def anne(m, t, u):
    s0 = G + V(-7.8, .27, -2.6); e = ease(1.6, 2.2, t); go(m, t, BOLEYN, s0, s0 + V(.4, 0, 2.0), 1.6, 2.2, yaw=0, hands=((-.25, 1.9, .5), (.5, 1.45, .3)))
    c = s0 + V(.4 * e, 1.9, 2.0 * e + .25); text3(m, c, "B", .2, GOLD, eye3, .03)
# ---------- 3: the chase in the summer garden ----------
@F.shot(F.w("He"), (view(A + V(0, 2.3, 0), 12.5, 0, .5), view(A + V(0, 2.3, 0), 11.5, 0, .5)), "sunny")
def chase(m, t, u):
    k1 = ease(F.w("He"), F.w("He") + .5, t); k2 = ease(F.w("He") + .5, F.w("He") + 1.15, t); hx = 4.2 - 2.0 * k1 - .75 * k2
    go(m, t, BOLEYN, A + V(1.0, 0, .6), A + V(-.9, 0, .6), F.w("He"), 4.0, yaw=-1.57, expr="smile")
    go(m, t, HENRY, A + V(4.2, 0, .6), A + V(2.2, 0, .6), F.w("He"), F.w("He") + .5, run=True, yaw=-1.57, expr="determined")
    go(m, t, HENRY, A + V(2.2, 0, .6), A + V(1.45, 0, .6), F.w("He") + .5, F.w("He") + 1.15, yaw=-1.57, expr="determined")
    bouquet(m, A + V(hx, 0, .6) + fwd(-1.57) * .5 + V(0, 1.45, 0)); hedge_anne(m, t)
# ---------- 4: winter, seven years ----------
@F.shot(F.w("YEARS"), (view(WG + V(0, 2.2, 0), 12, 50, .5), view(WG + V(0, 2.2, 0), 11, 44, .5)), "grey")
def years(m, t, u):
    bx = .9 - 1.6 * ease(F.w("YEARS"), F.w("He", 2), t)
    go(m, t, BOLEYN, WG + V(.9, 0, .6), WG + V(-.7, 0, .6), F.w("YEARS"), F.w("He", 2), yaw=-1.57, hands=((-.3, 1.6, .35), (.3, 1.6, .35)))
    book(m, WG + V(bx, 1.45, .6) + fwd(-1.57) * .45, R=eye3, s=.55, col="#1793a5", title="LAW")
    go(m, t, HENRY, WG + V(4.2, 0, .6), WG + V(3.3, 0, .6), F.w("YEARS"), F.w("He", 2), yaw=-1.57, lean=.15, hands=((-.25, 1.3, .6), (.25, 1.3, .6)))
    stamp_y = 0
F.stamp(F.w("YEARS"), F.w("He", 2), "7 YEARS", "#ffd21f", (.5, .13), 1.1)
# ---------- 5: Henry writes love letters at night ----------
@F.shot(F.w("He", 2), (view(S + V(0, 2.2, -1), 7.6, 0, .5), view(S + V(0, 2.2, -1), 6.6, 0, .5)), "candle")
def writes(m, t, u):
    w = .25 * sin(t * 22)
    actor(m, t, HENRY, S + V(0, 0, -1.3), 0, seat=1.1, expr="determined", wear=("nightcap", "nightshirt"), drop=("crown", "kingcoat"), talk=False, nod=.12 + .04 * sin(t * 9),
          grab=(S + V(-.5, 1.4, -.45), S + V(.25 + .12 * w, 1.4, -.4)))
    paper_balls(m, t, S, F.w("He", 2) + .4, ((-2.0, .6), (-1.3, 1.3), (1.6, 1.0), (2.3, .3), (-2.6, -.2), (.1, 2.0), (2.6, 1.7), (-.9, 2.3)))
    hearts(m, t, S + V(1.0, 2.9, -.4), 5); candle(m, t, S + V(1.2, 1.35, -.3), .45, 1.3)
# ---------- 6: seventeen envelopes ----------
@F.shot(F.w("and"), (view(O + V(0, 1.6, 3.2), 10, 0, .5), view(O + V(0, 1.7, 3.2), 9, 0, .5)), "gold")
def seventeen(m, t, u):
    actor(m, t, YOU, P, 0, wear=("ruff",), expr="smile", hands=((-.55, 1.8, .6), (.35 + .25 * sin(t * 3), 1.8, 1.1)))
    idx = 0
    for z, n in ((4.3, 6), (5.1, 6), (5.9, 5)):
        for i in range(n):
            x = (i - (n - 1) / 2) * 1.35; t0 = F.w("and") + .1 + .11 * idx; k = ease(t0, t0 + .25, t); idx += 1
            if k > .01: box(m, V(x, .3 * k, z), (.95 * k, .6 * k, .06), "#fff1d0", ink=.012); heart(m, V(x, .3 * k, z + .05), .3 * k)
# ---------- 7: the Vatican library ----------
@F.shot(F.w("They're"), (view(L + V(0, 2.3, 0), 11, 8, .5), view(L + V(0, 2.3, 0), 10, 8, .5)), "gold")
def vatican(m, t, u):
    k = ease(F.w("They're") + .1, F.w("They're") + .7, t); c = L + V(1.4, 0, -1.0)
    actor(m, t, JUDGE, L + V(-1.9, 0, .6), .45, expr="smile", hands=((-.5, 1.5, .3), (.5 + .2 * k, 1.6 + .5 * k, .5 + .4 * k)), talk=False)
    chest(m, c, open=k, yaw=-.25, s=.9)
    if k > .1:
        ball(m, c + V(0, 2.3, 0), (.9 * k, .55 * k, .35), C("#ffe7a0", True), ink=0)
        for i in range(4): envelope(m, c + V(.45 * (i - 1.5), 2.0 + .2 * sin(t * 2 + i), -.9), i + 1, eye3, .55 * k)
    stars(m, t, c + V(0, 2.3, 0), 8, 1.2, F.w("They're") + .5)
F.stamp(F.w("Vatican"), F.w("The", 2), "VATICAN LIBRARY", "#ffd21f", (.5, .12), .7)
# ---------- 8: the love letter ----------
@F.shot(F.w("The", 2), (view(L + V(-1.9, 2.6, 0), 7.2, 6, .5), view(L + V(-1.9, 2.6, 0), 6.4, 6, .5)), "gold")
def letter_read(m, t, u):
    cov = ease(F.w("The", 2) + 1.4, F.w("The", 2) + 2.0, t); sc = L + V(-1.9, 2.05 + .5 * cov, .9)
    b = actor(m, t, JUDGE, L + V(-1.9, 0, 0), 0, expr="smile" if cov < .5 else "surprised", hands=((-.75, 2.2, .35), (.75, 2.2, .35)), talk=False,
              grab=(sc + V(-.5, -.15, -.25), sc + V(.5, -.15, -.25)))
    sheet(m, sc, ("MISS U", "", "HENRY"), eye3, .7)
    for d in (-1, 1): ball(m, b.head + V(d * .28, -.12, .2), .12, "#ff6f8f", ink=0, n=10, k=7)
    hearts(m, t, b.head + V(0, .7, 0), 3)
# ---------- 9: Henry tears up the Church ----------
@F.shot(F.w("Henry"), (view(H + V(0, 2.6, 0), 9.4, -6, .5), view(H + V(0, 2.6, 0), 8.6, -6, .5)), "gold")
def tear(m, t, u):
    tt = ease(F.w("Henry") + .6, F.w("Henry") + 1.0, t); sc = H + V(0, 0, .4) + V(0, 1.75, .55)
    go(m, t, HENRY, H + V(-.2, 0, .4), H + V(1.6, 0, .4), F.w("Henry") + 1.4, F.w("to") - .2, yaw=0, expr="determined" if tt < .5 else "surprised", hands=((-.7, 1.7, .6), (.7, 1.7, .6)))
    if tt < .01: sheet(m, sc, ("", "", ""), eye3, 1.0)
    else:
        sheet(m, sc + V(-.45 * tt, -.35 * tt, .05), ("", ""), eye3, .5 * (1 - .3 * tt)); sheet(m, sc + V(.45 * tt, -.35 * tt, .05), ("", ""), eye3, .5 * (1 - .3 * tt))
    box(m, H + V(.5, .02, .6), (.8, .02, .6), "#fff1d0", ink=.01); box(m, H + V(.9, .02, .1), (.6, .02, .5), "#fff1d0", ink=.01)
    court(m, t, [H + V(-4.4, 0, -.6), H + V(4.3, 0, -.3), H + V(5.6, 0, .9)], expr="surprised")
# ---------- 10: the crown ----------
@F.shot(F.w("to"), (view(O + V(.2, 2.7, 0), 8.2, 0, .5), view(O + V(.2, 2.7, 0), 7.4, -4, .5)), "gold")
def crown_on(m, t, u):
    k = ease(F.w("to") + .3, F.w("And", 2) - .15, t); b = actor(m, t, BOLEYN, O + V(1.0, 0, .2), -.15, expr="smile", hands=((-.45, 1.5, .3), (.45, 1.5, .3)), talk=False)
    cp = b.head + V(0, .42 + .7 * (1 - k), 0)
    actor(m, t, HENRY, O + V(-.35, 0, .2), 0, expr="smile", talk=False, hands=((-.45, 1.6, .3), (.9, 2.4, .2)), grab=(O + V(-.6, 1.7, .3), cp + V(0, -.05, 0)))
    crown_prop(m, cp, .7); confetti(m, t, O + V(1, 5.6, 0), F.w("to") + .6, 60, 3.)
# ---------- 11-15: the argument ----------
@F.shot(F.w("And", 2), (view(O + V(.6, 2.5, 1.0), 9.6, 0, .5), view(O + V(.6, 2.5, 1.0), 8.8, 0, .5)), "gold")
def lecture(m, t, u):
    b = actor(m, t, BOLEYN, O + V(1.9, 0, 1.6), -.45, expr="smile", hands=((-.2, 1.5, .45), (.4, 2.75, .45)), talk=False)
    book(m, b.hand[-1], eye3, .6, "#1793a5", "LAW")
    king_on_throne(m, t, O, expr="determined")
    for i, (x, z) in enumerate(((-4.5, 1.0), (-3.2, .5), (4.6, 1.2), (5.6, .4))):
        actor(m, t + .1 * i, COURT[i], O + V(x, 0, z), (.25 if x < 0 else -.25), .95, expr="smile", nod=.18 * abs(sin(t * 4 + i)), id=f"lec{i}")
@F.shot(F.w("She", 2), (view(O + V(.6, 2.4, 1.0), 9.4, 0, .5), view(O + V(.6, 2.4, 1.0), 8.6, 0, .5)), "gold")
def laugh(m, t, u):
    actor(m, t, BOLEYN, O + V(1.9, 0, 1.6), -.45, expr="smile", hands=((-.2, 1.9, .45), (.5, 2.2, .45)), talk=False)
    king_on_throne(m, t, O, expr="smile", hands=((-.45, 1.45, .55), (.45, 1.45, .55)), nod=-.2 + .05 * sin(t * 22), bob=.05 * abs(sin(t * 11)))
    court(m, t, [O + V(-4.5, 0, 1.0), O + V(-3.2, 0, .5), O + V(4.6, 0, 1.2), O + V(5.6, 0, .4)], expr="smile", cheer=.18 + .05 * sin(t * 12))
@F.shot(F.w("She", 3), (view(O + V(0, 2.7, 0), 7.8, 0, .5), view(O + V(0, 2.7, 0), 7.0, 0, .5)), "gold")
def nose(m, t, u):
    """She wags a finger at him; he leans back."""
    k = ease(F.w("She", 3), F.w("She", 3) + .5, t)
    actor(m, t, HENRY, O + V(-1.3, 0, 0), .6, expr="determined", talk=False, lean=-.15 * k, hands=((-.4, 1.6, .3), (.4, 1.9, .5)))
    actor(m, t, BOLEYN, O + V(1.3, 0, 0), -.6, expr="determined", talk=False, lean=.08, hands=((-.3, 1.6, .3), (.35 + .1 * sin(t * 12), 2.4 + .2 * sin(t * 12), .9)))
@F.shot(F.w("At"), (view(O + V(0, 2.7, 0), 7.8, 0, .5), view(O + V(0, 2.7, 0), 7.0, 0, .5)), "gold")
def at_first(m, t, u):
    """He smiles, hearts around him."""
    h = actor(m, t, HENRY, O + V(-1.3, 0, 0), .6, expr="smile", talk=False, hands=((-.4, 1.6, .3), (.4, 1.9, .5)))
    actor(m, t, BOLEYN, O + V(1.3, 0, 0), -.6, expr="smile", talk=False, hands=((-.3, 1.6, .3), (.35, 1.6, .5)))
    hearts(m, t, h.head + V(0, .5, 0), 5)
@F.shot(F.w("Then"), (view(O + V(0, 2.7, 0), 7.8, 0, .5), view(O + V(0, 2.7, 0), 7.0, 0, .5)), "gold")
def then(m, t, u):
    """Hearts gone; he crosses his arms, angry."""
    actor(m, t, HENRY, O + V(-1.3, 0, 0), .6, expr="determined", talk=False, hands=((.3, 1.9, .55), (-.3, 1.9, .55)))
    actor(m, t, BOLEYN, O + V(1.3, 0, 0), -.6, expr="smile", talk=False, hands=((-.3, 1.6, .3), (.35, 2.4, .9)))
F.cue(F.w("Then"), "thump")
# ---------- 16: the empty frame ----------
@F.shot(F.w("Three"), (view(G + V(-7.8, 2.3, -1), 9, 0, .3), view(G + V(-7.8, 2.3, -1), 8.2, 0, .3)), "gold")
def empty_frame(m, t, u):
    p = G + V(-7.8, 0, -2.3)
    box(m, p + V(0, .45, .1), (.9, .9, .7), "#4d3a5a"); cushion(m, p + V(0, .9, .1), 1, "#e07f9f"); crown_prop(m, p + V(0, 1.42 + .03 * sin(t * 3), .1), .72, rot(t * .5))
    candle(m, t, p + V(-.9, 0, .5), .9, 1.4); candle(m, t + 2, p + V(.9, 0, .5), .9, 1.4)
    for i in range(9):
        v = (t * .3 + i / 9) % 1; ball(m, p + V(1.1 * sin(i * 2.2 + t), 4.2 * (1 - v), .9 + .3 * cos(i * 3.)), (.07, .03, .05), "#ffb3c7", rot(t * 2 + i), .008, 8, 5)
# ---------- 17-18: the charges ----------
@F.shot(F.w("A"), (view(S + V(0.3, 2.3, .2), 12.0, 0, .5), view(S + V(0.3, 2.3, .2), 11.0, 0, .5)), "candle")
def scholars(m, t, u):
    b = actor(m, t, YOU, S + V(2.9, 0, .9), -.35, wear=("ruff",), expr="neutral", talk=False, hands=((-.25, 1.75, .55), (.3, 1.75, .6)))
    book(m, (b.hand[-1] + b.hand[1]) / 2 + V(0, .05, .15), eye3, .7, "#8d63c9", "LOVE")
    for k in range(4): box(m, S + V(4.4, .3 + .5 * k, .9), (.9, .5, .7), ["#b8322f", "#1f8a55", "#2b4fa8", "#e0a040"][k], ink=.012)
    for i, (x, z) in enumerate(((-3.0, 1.3), (-4.4, .4), (-1.6, 2.0))):
        s = actor(m, t + .2 * i, COURT[i], S + V(x, 0, z), .5, .95, expr="surprised", talk=False, turn=.5 * sin(t * 8 + i), hands=((-.4, 1.4, .4), (.45, 1.45, .5)), id=f"sch{i}")
        box(m, s.hand[1], (.5, .62, .12), ["#1f8a55", "#d3262f", "#2b4fa8"][i], ink=.012)
@F.shot(F.w("made"), (view(S + V(2.9, 2.2, .6), 7.0, 0, .5), view(S + V(2.9, 2.2, .6), 6.2, 0, .5)), "candle")
def dust(m, t, u):
    e = ease(F.w("made") + .35, F.w("made") + .9, t); b = actor(m, t, YOU, S + V(2.9, 0, .9), 0, wear=("ruff",), expr="surprised", talk=False, hands=((-.55, 1.75, .6), (.55, 1.75, .6)))
    mid = (b.hand[-1] + b.hand[1]) / 2 + V(0, 0, .15)
    if e < .05: scroll(m, mid, ("CHARGES",), eye3, .6)
    rng = np.random.default_rng(3)
    for i in range(30):
        x, y, z = rng.uniform(-.5, .5), rng.uniform(-.2, .6), rng.uniform(-.1, .1)
        if e > 0: box(m, mid + V(x * (1 + e), y * (1 + e) + 1.1 * e, z), (.07, .07, .02), "#fff1d0", ink=0)
F.cue(F.w("made"), "whoosh")
# ---------- 19: the rule ----------
@F.shot(F.w("Rule"), (view(O + V(-1.1, 2.5, 3), 8.5, 0, .5), view(O + V(-1.1, 2.5, 3), 7.6, 0, .5)), "gold")
def rule(m, t, u):
    b = actor(m, t, YOU, P, 0, wear=("ruff",), expr="determined", hands=((-.55, 1.8, .6), (.55, 1.9, .6)))
    mid = (b.hand[-1] + b.hand[1]) / 2 + V(0, 0, .1)
    sheet(m, mid, ("RULE #2", ""), eye3, .62)
    k = ease(F.w("argument") + .1, F.w("argument") + .4, t)
    if k > .01: envelope(m, b.head + V(.55, -.15, .25), 2, eye3, .5 * k)
F.stamp(F.w("Never"), F.w("argument") + 1., "NEVER WIN THE ARGUMENT", "#ffd21f", (.5, .13), .66)
# ---------- cues and scene ----------
F.days((0, 329), (.6, 300), (99, 300))
F.cue(0, "thump"); F.cue(F.w("He"), "whoosh"); F.cue(F.w("and"), "pop"); F.cue(F.w("They're"), "squeak"); F.cue(F.w("Henry"), "crack")
F.cue(F.w("to"), "chime"); F.cue(F.w("Three"), "piano:60"); F.cue(F.w("Rule"), "click"); F.cue(F.w("Never"), "clang")
scene = F.scene(world)
