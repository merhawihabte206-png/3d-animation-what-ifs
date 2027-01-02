import sys; sys.path.insert(0, "stories")
from tudor import *
F = TFilm("11-wife4")
O, G, D, A, X = V(0, 0, 0), V(100, 0, 0), V(200, 0, 0), V(300, 0, 0), V(400, 0, 0)   # hall, gallery, study, garden, castle
P = O + V(-1.1, 0, 3.0)                                                               # YOU in the hall (shot 4)
P2 = O + V(-2.8, 0, 2.6)                                                              # YOU in the hall (shots 5, 6, 22)
def world(m): hall_of_king(m, O); gallery(m, G); study(m, D); garden_of_king(m, A); castle(m, X)
def you(m, t, at=P, yaw=0, **kw): return actor(m, t, YOU, at, yaw, wear=("ruff",), **kw)
def cle(m, t, at, yaw=0, **kw): return actor(m, t, CLEVES, at, yaw, talk="N", **kw)   # Anne is the narrator: her mouth moves with the voice
def rose(m, p, s=1.):
    p = V(*p); ball(m, p, (.16 * s, .16 * s, .12 * s), RED, ink=.012); rod(m, p, p + V(0, -.7 * s, 0), .03 * s, "#3f8f4a", .01); ball(m, p + V(.12 * s, -.3 * s, 0), (.14 * s, .06 * s, .05 * s), "#3f8f4a", roll(.5), .01)
def key(m, p, s=1.):
    """A giant gold key: ring on top, shaft down to p (where the hand holds it), two teeth."""
    p = V(*p); ring = [p + V(.3 * s * cos(a), 1.15 * s + .3 * s * sin(a), 0) for a in np.linspace(0, 2 * pi, 12)]
    tube(m, ring, [.05 * s] * len(ring), GOLD, .012, 8); rod(m, p + V(0, .85 * s, 0), p, .05 * s, GOLD, .012); box(m, p + V(.14 * s, .22 * s, 0), (.28 * s, .1 * s, .06 * s), GOLD, eye3, .012); box(m, p + V(.1 * s, .1 * s, 0), (.18 * s, .08 * s, .06 * s), GOLD, eye3, .012)

# 1. Letter four: the red D seal breaks open.
@F.shot(0, (view(D + V(0, 1.9, .3), 6.2, 0, .5), view(D + V(0, 1.9, .3), 5.4, 0, .5)), "candle", ext=11)
def letter_four(m, t, u):
    p = D + V(0, 1.9, .3); candle(m, t, D + V(1.3, 1.35, -.3), .55, 1.3)
    if t < .4: envelope(m, p + V(0, .04 * sin(t * 30), 0), 4, s=1.5)
    else: sheet(m, p + V(0, .05 * ease(.4, .9, t), .1), ("", "", ""), eye3, 1.5 * ease(.4, .7, t) + .02)
    stars(m, t, p + V(0, 0, .3), n=8, r=1.3, t0=.4, dur=.6)
F.cue(.42, "pop")

# 2. Anne steps out of her frame like a star and blows a kiss.
@F.shot(F.w("Anne"), (view(G + V(2.4, 2.4, .5), 9.6, -8, .4), view(G + V(2.4, 2.4, .5), 8.6, -4, .4)), "gold", ext=13)
def anne_steps_out(m, t, u):
    s0 = F.w("Anne"); k = ease(s0 + .1, s0 + .9, t); fr = frame_spot(4, G); blow = ease(s0 + 1.0, s0 + 1.45, t); at = fr + V(0, 0, 2.7 * k)
    b = cle(m, t, at, 0, expr="smile", hands=((-.5, 1.5, .3), (.25 + .35 * blow, 2.3 - .4 * blow, .6 + .9 * blow)))
    stars(m, t, at + V(0, 2.6, .4), n=10, r=1.8, t0=s0 + .1, dur=1.4)
    if blow > .5: hearts(m, t, at + V(1.4, 2.6, 1.6), 4)
F.cue(F.w("Anne"), "whoosh")

# 3. Six months: stiff wedding photo, and six calendar boards fly off behind.
@F.shot(F.w("Six"), (view(O + V(0, 2.3, 1.4), 9.4, 0, .4), view(O + V(0, 2.3, 1.4), 8.4, 0, .4)), "gold", ext=13)
def six_months(m, t, u):
    s0 = F.w("Six")
    actor(m, t, HENRY, O + V(-1.1, 0, 1.4), 0, expr="squint", hands=((-.5, 1.3, .25), (.5, 1.3, .25)))
    cle(m, t, O + V(1.2, 0, 1.4), 0, expr="smile", hands=((-.3, 1.5, .5), (.3, 1.5, .5)))
    for i, lab in enumerate(("JAN", "FEB", "MAR", "APR", "MAY", "JUN")):
        k = ease(s0 + .15 + .25 * i, s0 + .35 + .25 * i, t)
        if k > 0: board(m, O + V(-4.3 + 1.7 * i, 4.35, 1.4), lab, .42 * (.3 + .7 * k))
F.cue(F.w("Six"), "thump")

# 4. And her letter is one word: YOU unfolds a very big sheet, turns it round.
@F.shot(F.w("And"), (view(P + V(-.6, 2.3, 0), 9.4, -6, .4), view(P + V(-.6, 2.3, 0), 8.4, -3, .4)), "gold", ext=13)
def her_letter(m, t, u):
    s0 = F.w("And"); k = ease(s0 + .05, s0 + .7, t); sc = 1.5 * (.3 + .7 * k); a = 0; R = rot(a)
    c = P + V(-2.1, 2.3, 1.3); hw, hh = .75 * sc, sc
    b = you(m, t, P, .0, expr="surprised", grab=(c + R @ V(-hw, hh * .95, .05), c + R @ V(hw, hh * .95, .05)), turn=.4 * sin(t * 2.2))
    sheet(m, c, (), R, sc)

# 5. Okay: the sheet faces the camera, OKAY in big letters, pop.
@F.shot(F.w("Okay"), (view(O + V(-.5, 2.3, 1.5), 9, -3, .4), view(O + V(-.5, 2.3, 1.5), 8, -2, .4)), "gold", ext=13)
def okay(m, t, u):
    s0 = F.w("Okay"); kk = ease(s0, s0 + .22, t); sc = 1.35 * (.15 + .85 * kk) * (1 + .12 * sin(pi * kk))
    you(m, t, P2, .2, expr="smile", hands=((-.75, 1.7, .5), (.75, 1.7, .5)))
    sheet(m, O + V(.2, 2.5, 1.5), ("OKAY",), eye3, sc)
F.cue(F.w("Okay"), "pop")

# 6. That's it. YOU looks behind the sheet, nothing there, shakes the empty envelope, shrugs.
@F.shot(F.w("That's"), (view(O + V(-.5, 2.3, 1.5), 9, -3, .4), view(O + V(-.5, 2.3, 1.5), 8, -2, .4)), "gold", ext=13)
def that_is_it(m, t, u):
    s0 = F.w("That's"); a = ease(s0, s0 + .6, t) * 1.3
    b = you(m, t, P2, .2, expr="surprised" if t > s0 + .5 else "neutral", turn=.9 * ease(s0 + .3, s0 + .9, t), hands=((-.75, 1.7 - .2 * ease(s0 + .8, s0 + 1.2, t), .5), (.55, 2.1, .6)))
    envelope(m, b.hand[1] + V(0, .05, .05), 7, roll(.3 * sin(t * 22)), .7)
    sheet(m, O + V(.2, 2.5, 1.5), ("OKAY",), R=rot(a), s=1.35)
F.cue(F.w("That's"), "whoosh")

# 7. She met the king: Henry comes in, arms wide, holding a rose. Anne looks him up and down.
@F.shot(F.w("She"), (view(O + V(-.4, 2.3, 1.8), 9.6, -6, .4), view(O + V(-.4, 2.3, 1.8), 8.6, -2, .4)), "gold", ext=13)
def met_king(m, t, u):
    s0 = F.w("She"); w = ease(s0, s0 + .9, t)
    h = go(m, t, HENRY, O + V(4.6, 0, 3.6), O + V(.6, 0, 2.3), s0, s0 + .9, expr="smile", hands=((-1.0, 2.2, .35), (1.0, 2.2, .35)))
    rose(m, h.hand[1] + V(0, .05, 0), .8)
    cle(m, t, O + V(-1.6, 0, 2.0), 0, expr="squint", turn=.6 * w, nod=.12 * sin(t * 2.4))
F.cue(F.w("She"), "step")

# 8. Close on Anne: she wasn't impressed. Half a smile, back to her goblet.
@F.shot(F.w("she", 2), (close(O + V(-1.6, 0, 2.0), 5.2, -6, .15, 2.62), close(O + V(-1.6, 0, 2.0), 4.5, -4, .15, 2.66)), "gold", ext=13)
def not_impressed(m, t, u):
    s0 = F.w("she", 2); g = ease(s0 + .6, s0 + 1.0, t)
    b = cle(m, t, O + V(-1.6, 0, 2.0), 0, expr="squint", hands=((-.5, lerp(1.3, 2.0, g), .4), (.4, 1.5, .5)))
    goblet(m, b.hand[-1] + V(0, -.05, 0), .8)

# 9. He sulked: Henry on the throne steps, chin in hands, back half turned.
@F.shot(F.w("he"), (view(O + V(0, 2.1, -1.2), 8.2, 14, .5), view(O + V(0, 2.1, -1.2), 7.3, 10, .5)), "gold", ext=13)
def sulk(m, t, u):
    actor(m, t, HENRY, O + V(0, 0, -1.3), .7, seat=.24, expr="sad", hands=((-.35, 2.55, .5), (.35, 2.6, .55)), nod=.12, bob=.03 * sin(t * 9))

# 10. He wanted out: Henry peeks round the corner with a scroll marked DIVORCE, scared of the answer.
@F.shot(F.w("he", 2), (view(O + V(-2.2, 2.4, -1.8), 8.2, -6, .4), view(O + V(-2.2, 2.4, -1.8), 7.4, -4, .4)), "gold", ext=13)
def peek(m, t, u):
    s0 = F.w("he", 2); k = ease(s0, s0 + .5, t)
    b = actor(m, t, HENRY, O + V(-3.3, 0, -2.3), .6, expr="surprised", turn=-.5 + .2 * sin(t * 6), hands=((-.4, 2.0, .4), (.4 + .3 * k, 2.3 + .5 * k, .6)))
    scroll(m, b.hand[1] + V(.2, .2, .25), ("DIVORCE",), eye3, .6)

# 11. Wife number one had fought him for years: Aragon's raised finger, Henry hiding, years fly past.
@F.shot(F.w("Wife"), (view(O + V(0, 2.6, 0), 10, 0, .4), view(O + V(0, 2.6, 0), 9, 0, .4)), "gold", ext=13)
def wife_one(m, t, u):
    s0 = F.w("Wife")
    actor(m, t, ARAGON, O + V(-1.6, 0, 1.6), .15, expr="determined", hands=((-.5, 1.5, .3), (.35, 2.7 + .25 * sin(t * 9), .55)))
    actor(m, t, HENRY, O + V(-1.0, 0, -2.6), .2, expr="surprised", hands=((-.45, 2.3, .5), (.45, 2.3, .5)))
    for i, yr in enumerate(("1530", "1534", "1538", "1542", "1546")):
        x = 6.5 - ((t - s0) * 1.9 + i * 2.6) % 13.0; board(m, O + V(x, 4.9 + .6 * sin(i * 1.7), -1.8), yr, .55)

# 12. This one just said okay: Anne takes the scroll, doesn't read it, signs in one move.
@F.shot(F.w("This"), (close(O + V(.4, 0, 2.1), 6.0, 0, .15, 2.55), close(O + V(.4, 0, 2.1), 5.2, 0, .15, 2.6)), "gold", ext=13)
def signs(m, t, u):
    s0 = F.w("This"); sg = sin(pi * ease(s0 + .3, s0 + .9, t))
    b = cle(m, t, O + V(.4, 0, 2.1), 0, expr="neutral", hands=((-.5, 1.7, .6), (.45 + .2 * sg, 2.0 - .5 * sg, .7)))
    scroll(m, b.hand[-1] + V(-.2, .9, .3), ("DIVORCE",), eye3, .55)

# 13. Okay! thumbs up; then Henry melts with relief, hugs her and lifts her up.
@F.shot(F.w("okay", 2), [(F.w("okay", 2), close(O + V(.4, 0, 2.1), 5.0, 0, .15, 2.9)), (18.6, view(O + V(0, 2.8, 2.2), 9.0, 0, .4))], "gold", ext=13)
def thumbs_hug(m, t, u):
    s0 = F.w("okay", 2); lift = ease(18.6, 19.1, t); up_ = ease(s0 + .3, s0 + .6, t); hp = lerp(O + V(-4.0, 0, 2.9), O + V(-.6, 0, 2.2), ease(17.8, 18.6, t))
    b = cle(m, t, O + V(.4, .55 * lift, 2.1), 0, expr="smile", hands=((-.5, 1.6, .5), (.45, lerp(1.5, 3.0, up_), .35)))
    ball(m, b.hand[1] + V(0, .25, 0), .08, "#f3c198", eye3, .012)
    actor(m, t, HENRY, hp, 1.0, expr="smile", hands=((-.9, 2.0, .5), (.9 * (1 - .4 * lift), 2.0, .5)))
F.cue(F.w("okay", 2), "chime")

# 14. He gave her a palace: in the garden, a giant gold key.
@F.shot(F.w("he", 4), (view(A + V(0, 2.5, 1.0), 10.5, 0, .4), view(A + V(0, 2.5, 1.0), 9.3, 0, .4)), "sunny", ext=11)
def palace_key(m, t, u):
    s0 = F.w("he", 4); k = ease(s0 + .35, s0 + .9, t)
    h = actor(m, t, HENRY, A + V(-2.6, 0, 1.1), .55, expr="smile", hands=((-.35, 2.2, .35), (.3 + 1.1 * k, 1.7 + .3 * k, 1.1 + .5 * k)))
    key(m, h.hand[1] + V(0, -.1, 0), 1.2)
    cle(m, t, A + V(1.7, 0, .8), -.4, expr="surprised" if k < .6 else "smile", hands=((-.3, 2.3, .6), (.3, 2.3, .6)))
F.cue(F.w("he", 4), "chime")

# 15. Then a castle: another key. She already holds three. Coins.
@F.shot(F.w("Then"), (view(X + V(0, 2.6, 3.0), 11, 0, .5), view(X + V(0, 2.6, 3.0), 10, 0, .5)), "sunny", ext=11)
def castle_key(m, t, u):
    s0 = F.w("Then"); k = ease(s0 + .2, s0 + .9, t)
    c = cle(m, t, X + V(-1.1, 0, 3.7), 0, expr="smile", hands=((-.7, 1.1, .7), (.7, 1.1, .7)))
    for i, x in enumerate((-.6, 0, .6)): key(m, X + V(-1.1 + x, .7 + .12 * i, 4.4), .8)
    h = actor(m, t, HENRY, X + V(2.8, 0, 3.6), -.7, expr="smile", hands=((-.3, 2.0, .3), (-.4 - .9 * k, 2.0 + .4 * k, .3 + .7 * k)))
    key(m, h.hand[1] + V(0, -.1, 0), .9)
    coins(m, t, X + V(0, 0, 3.3), s0 + .3)

# 16. Anne Boleyn's family castle, which is messy: she reads the name board, looks at us, grimaces.
@F.shot(F.w("Anne", 2), [(F.w("Anne", 2), close(X + V(-1.0, 0, 3.6), 6.4, -12, .15, 2.62)), (F.w("messy") - .3, close(X + V(-1.0, 0, 3.6), 5.6, -6, .15, 2.62))], "sunny", ext=11)
def boleyn_castle(m, t, u):
    s0 = F.w("Anne", 2)
    cle(m, t, X + V(-1.0, 0, 3.6), 0, expr="squint" if t > F.w("messy") - .3 else "neutral", turn=-.7 * (1 - ease(s0 + .8, s0 + 1.3, t)))
    rod(m, X + V(-2.9, 0, 3.0), X + V(-2.9, 1.3, 3.0), .06, WOOD); board(m, X + V(-2.9, 2.0, 3.0), "BOLEYN", .55)

# 17. Plus money, every single year: moneybags fall round her, thump thump.
@F.shot(F.w("Plus"), (view(X + V(0, 1.9, 3.2), 12.5, 0, .5), view(X + V(0, 1.9, 3.2), 11.5, 0, .5)), "sunny", ext=11)
def money(m, t, u):
    s0 = F.w("Plus")
    cle(m, t, X + V(0, 0, 3.4), 0, expr="smile", hands=((-.9, 1.8, .4), (.9, 1.8, .4)))
    for i, x in enumerate((-2.7, -1.4, 1.4, 2.7)):
        t0 = s0 + .1 + .15 * i; d = ease(t0, t0 + .45, t)
        if t >= t0: moneybag(m, X + V(x, 6.5 * (1 - d) ** 2, 4.6), .9)
    coins(m, t, X + V(0, 0, 3.6), s0 + .5)
F.cue(F.w("Plus") + .55, "thump"); F.cue(F.w("Plus") + .7, "thump"); F.cue(F.w("Plus") + .85, "thump"); F.cue(F.w("Plus") + 1.0, "thump")

# 18. And she kept her head: she pats her headdress, sits in a garden chair with a goblet.
@F.shot(F.w("And", 3), (view(A + V(0, 1.9, 1.0), 10.5, -6, .4), view(A + V(0, 1.9, 1.0), 9.5, -4, .4)), "sunny", ext=11)
def kept_head(m, t, u):
    s0 = F.w("And", 3); pat = ease(s0, s0 + .35, t) * (1 - ease(s0 + .6, s0 + .9, t)); wob = .12 * sin(t * 14) * pat
    chair(m, A + V(0, 0, 1.0), 0, .95, "#e07f9f")
    b = cle(m, t, A + V(0, 0, 1.0), 0, seat=.95, expr="smile", hands=((-.45, lerp(1.4, 2.9, pat) + wob, .3), (.45, lerp(1.4, 2.9, pat) - wob, .3)))
    if t > s0 + .9: goblet(m, b.hand[-1] + V(0, -.05, 0), .8)

# 19. She sounds smart: YOU reads, nodding.
@F.shot(F.w("She", 4), (view(A + V(-.6, 2.3, 1.6), 8.6, -4, .4), view(A + V(-.6, 2.3, 1.6), 7.6, -2, .4)), "sunny", ext=11)
def reading(m, t, u):
    at = A + V(-1.6, 0, 2.2)
    you(m, t, at, .2, expr="determined", hands=((-.5, 2.0, .7), (.45, 2.0, .7)), nod=.18 + .08 * sin(t * 5))
    sheet(m, at + V(.95, 2.0, .9), ("", "", "", ""), eye3, .9)
F.cue(F.w("She", 4), "tap")

# 20. She really smart: YOU slowly looks up from the letter, suspicious, looks round for the voice.
@F.shot(F.w("She", 5), (view(A + V(-.6, 2.3, 1.6), 8.6, -4, .4), view(A + V(-.6, 2.3, 1.6), 7.6, -2, .4)), "sunny", ext=11)
def suspicious(m, t, u):
    s0 = F.w("She", 5); k = ease(s0, s0 + .9, t); at = A + V(-1.6, 0, 2.2)
    b = you(m, t, at, .2, expr="surprised" if k > .6 else "determined", nod=.18 * (1 - k) - .22 * k, turn=.75 * sin(t * 2.6) * k, hands=((-.5, 1.9 - .1 * k, .7), (.45, 1.9, .7)))
    sheet(m, at + V(.95, 2.0 - .5 * k, .9), ("", "", "", ""), eye3, .9)
    question(m, b.top + V(.4, .3, 0), ease(s0 + .7, s0 + 1.0, t))

# 21. And pretty: Anne poses, hand under her chin, roses, hearts, sunshine.
@F.shot(F.w("And", 4), (view(A + V(0, 2.4, 1.2), 8.2, -6, .35), view(A + V(0, 2.4, 1.2), 7.2, -4, .35)), "sunny", ext=11)
def pose(m, t, u):
    s0 = F.w("And", 4); k = ease(s0 + .1, s0 + .5, t); at = A + V(0, 0, 1.4)
    cle(m, t, at, 0, expr="smile", hands=((-.55, 1.5, .3), (lerp(.55, .2, k), lerp(1.5, 2.55, k), lerp(.3, .45, k))))
    if k > .5: hearts(m, t, at + V(1.3, 2.6, .4), 4)
F.cue(F.w("And", 4), "chime")

# 22. Anyway: she hurries out and comes back to hold the door. Rule four: HOLD THE DOOR. Henry walks out happily.
@F.shot(F.w("Anyway"), (view(O + V(-.6, 2.4, 1.6), 10, -4, .4), view(O + V(-.6, 2.4, 1.6), 9, -2, .4)), "gold", ext=13)
def rule(m, t, u):
    s0 = F.w("Anyway"); run = ease(s0, s0 + .5, t); back = ease(s0 + 1.2, s0 + 1.8, t)
    door = O + V(4.6, 0, 1.6); hingeX = 5.6
    box(m, door + V(0, 2.2, -.05), (.12, 4.4, .12), "#5b3a22", eye3, .02)
    box(m, door + V(-.05, 2.2, 0), (2.0, 4.4, .12), WOOD, rot(-.9), .02)
    cle(m, t, O + V(2.8 + 2.8 * run * (1 - back), 0, 2.0 + .3 * back), -.3, expr="smile" if back > .5 else "surprised", hands=((-.3, 2.1, .4), (.5, 2.2, .5)))
    you(m, t, P2, .2, expr="squint" if t < F.w("Rule") + .1 else "determined", hands=((-.75, 1.7, .5), (.55, 2.1, .6)))
    sheet(m, O + V(.2, 2.5, 1.5), ("RULE #4",), eye3, 1.35)
    h = actor(m, t, HENRY, O + V(4.6 - 2.0 * ease(F.w("Rule") + .4, F.w("Rule") + 2.0, t), 0, 4.0 - 1.0 * ease(F.w("Rule") + .4, F.w("Rule") + 2.0, t)), -.6, expr="smile", hands=((-.5, 1.9, .3), (.4 + .3 * sin(t * 8), 2.6, .5)))
    if t > F.w("If") - .05: envelope(m, P2 + V(-1.05, 3.0, .6), 4, eye3, .8)
F.cue(s := F.w("Anyway"), "whoosh"); F.cue(F.w("Rule"), "pop")
F.stamp(F.w("If"), F.length, "HOLD THE DOOR", "#ffd21f", (.5, .13), .9)

F.tag(F.w("Anne"), F.w("Six"), "ANNE OF CLEVES")
F.days((0, 270), (.6, 250), (99, 250))
scene = F.scene(world)
