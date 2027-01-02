import sys; sys.path.insert(0, "stories")
from modern import *
F = MFilm("L04-bus"); B = V(0, 0, 0)
ME = B + V(0, 0, 1.4)                                   # YOU in the aisle, holding a strap
Y3, Y10, Y11 = B + V(-1.3, 0, 2.3), B + V(-1.2, 0, 1.4), B + V(-2.6, 0, .3)
BG = B + V(.4, 0, 2.5)                                  # BIGGUY, up from his seat, in the aisle from shot 11
SEATS = ((1, LADY[0]), (2, LADY[1]), (4, BIGGUY), (6, TEEN[0]), (7, TEEN[1]), (8, TEEN[2]))
def world(m): bus(m, B); ledsign(m, B + BSIGN, "MIRA", .55)
F.every(lambda m, t: bus_view(m, t, B))                 # the street outside, drawn in every shot

def sitter(m, t, who, i, **kw):
    kw.setdefault("expr", "smile")
    return actor(m, t, who, bus_seat(i, B), 0, seat=1.15, **kw)
def strap(): return ((-.45, 1.35, .1), (.6, 3.4, -.2))  # YOU holding the strap with the right hand
def on_phone(m, b):
    phone(m, mid(b.hand[-1], b.hand[1]) + V(0, 0, .06), eye3, .62)
def peekcat(m, t, e="smug"): cat(m, t, V(-6.4, 2.6, -2.45), 0, "peek", e=e, s=1.)
def pop(t0, t=None): return ease(t0, t0 + .18, t)

# 1. First stop, the bus. Wide: everybody sways, YOU steps in from the right.
@F.shot(0, [(0, view(B + V(0, 2.6, -1), 13, 4, .6)), (2.3, view(B + V(0, 2.6, -1), 12, 0, .6))], "sunny")
def first(m, t, u):
    sw = .05 * sin(t * 3)
    sitter(m, t, LADY[0], 1, bank=sw, hands=((-.5, 1.1, .2), (.4, 1.3, .3)), turn=.12)
    sitter(m, t, LADY[1], 2, bank=sw, hands=((-.4, 1.2, .3), (.5, 1.1, .2)), turn=-.1)
    sitter(m, t, BIGGUY, 4, bank=sw, expr="determined", hands=((-.3, 1.1, .3), (.3, 1.1, .3)))
    for i, who in ((6, TEEN[0]), (7, TEEN[1]), (8, TEEN[2])): sitter(m, t, who, i, bank=sw, bob=.03 * sin(t * 7 + i))
    peekcat(m, t)
    go(m, t, YOU, B + V(8.5, 0, 1.4), ME, .2, 1.7, hands=strap(), bank=.02 * sin(t * 3))

# 2. YOU, nervous, eyes left and right.
@F.shot(F.w("You"), (close(ME, 4, 0, .1, 2.6, .88), close(ME, 3.8, 0, .1, 2.6, .88)), "sunny")
def nervous(m, t, u):
    you(m, t, ME, 0, expr="surprised", turn=.5 * sin(t * 3.2), hands=strap())

# 3. Between the two ladies: they lean in and whisper behind a hand.
@F.shot(F.w("Two"), (view(B + V(-4, 2.5, 0), 9, 0, .5), view(B + V(-4, 2.5, 0), 8, 0, .5)), "sunny")
def whisper(m, t, u):
    k = pop(F.w("Two"), t)
    sitter(m, t, LADY[0], 1, expr="smile", turn=.35 * k, bank=.16 * k, hands=((-.5, 1.3, .2), (.3, 2.25, .45)))
    sitter(m, t, LADY[1], 2, expr="smile", turn=-.35 * k, bank=-.16 * k, hands=((-.3, 2.25, .45), (.5, 1.3, .2)))
    sitter(m, t, BIGGUY, 4, expr="determined", turn=.2 * sin(t * 2))
    you(m, t, Y3, 0, expr="surprised", turn=-.3, hands=strap())

# 4. Close on the two ladies: a bubble of scribble pops up over each.
@F.shot(F.w("switch"), (view(B + V(-4, 3.0, -1.35), 7, 0, .3), view(B + V(-4, 3.0, -1.35), 6.4, 0, .3)), "sunny")
def switch(m, t, u):
    sitter(m, t, LADY[0], 1, expr="smile", turn=.3, nod=.05 * sin(t * 9))
    sitter(m, t, LADY[1], 2, expr="smile", turn=-.3, nod=.05 * sin(t * 9 + 1))
    sitter(m, t, BIGGUY, 4, expr="neutral")
    for x, side in ((-5.6, -1), (-2.4, 1)):
        p = B + V(x, 4.6, -1.3); k = pop(F.w("switch") + .1 * (side > 0), t)
        bubble(m, p, "", .5, tail=side, k=k)
        if k > .5: glyphs(m, p + V(0, 0, .2), 2, 3, .24, INKY, eye3, 1 if side > 0 else 0)
F.cue(F.w("switch"), "pop")

# 5. Me? Sweat, shrinking, hand on my own chest.
@F.shot(F.w("and"), (close(ME, 4, 0, .1, 2.6, .88), close(ME, 3.6, 0, .1, 2.6, .88)), "sunny")
def me(m, t, u):
    k = ease(F.w("and"), F.w("and") + .3, t)
    b = you(m, t, ME, 0, s=1 - .08 * k, expr="surprised", hands=((-.3, 1.85, .45), (.6, 3.4, -.2)), turn=-.2 * k)
    sweat(m, t, b)

# 6. Today you finally find out: sparks, grin, rubbing hands, leaning in on "find out".
@F.shot(F.w("Today"), (close(ME, 4.2, 0, .1, 2.6, .88), close(ME, 3.8, 0, .1, 2.6, .88)), "sunny")
def today(m, t, u):
    k = ease(F.w("Today"), F.w("Today") + .3, t); rub = sin(t * 12); l = ease(F.w("find"), F.w("find") + .3, t)
    b = you(m, t, ME, 0, expr="smile", lean=.14 * l, hands=((-.25 + .08 * rub, 1.35, .5), (.25 - .08 * rub, 1.35, .5)))
    power(m, t, b, k)

# 7. Two ladies, talking with their hands. Spanish.
@F.shot(F.w("Two", 2), (view(B + V(-4, 2.6, -1.35), 8.6, 0, .4), view(B + V(-4, 2.6, -1.35), 7.8, 0, .4)), "sunny")
def talk_hands(m, t, u):
    sitter(m, t, LADY[0], 1, expr="smile", turn=.25 * sin(t * 2.2), nod=.06 * sin(t * 5),
           hands=((-.45, 1.7 + .35 * sin(t * 5), .45), (.25 + .2 * sin(t * 4), 1.9 + .4 * sin(t * 4 + 1), .6)))
    sitter(m, t, LADY[1], 2, expr="smile", turn=-.25 * sin(t * 2.2 + 1), nod=.06 * sin(t * 5 + 2),
           hands=((-.25 - .2 * sin(t * 4 + 2), 1.9 + .4 * sin(t * 4 + 3), .6), (.45, 1.7 + .35 * sin(t * 5 + 1), .45)))
    sitter(m, t, BIGGUY, 4, expr="neutral")
F.tag(F.w("Spanish"), F.w("Looking") - .05, "SPANISH")

# 8. Both ladies stare straight at us.
@F.shot(F.w("Looking"), (view(B + V(-4, 2.7, -1.35), 6.4, 0, .2), view(B + V(-4, 2.7, -1.35), 5.6, 0, .2)), "sunny")
def stare(m, t, u):
    sitter(m, t, LADY[0], 1, expr="determined", turn=0)
    sitter(m, t, LADY[1], 2, expr="determined", turn=0)
    sitter(m, t, BIGGUY, 4, expr="neutral")

# 9. Slow push in on YOU, worried, biting nails.
@F.shot(F.w("They're", 2), (close(ME, 4.4, 0, .1, 2.6, .88), close(ME, 3.5, 0, .1, 2.6, .88)), "sunny")
def worried(m, t, u):
    you(m, t, ME, 0, expr="sad", hands=((-.2, 2.15 + .02 * sin(t * 10), .45), (.18, 2.2 + .02 * sin(t * 10 + 1), .5)))

# 10. The ladies are happy: arms in the air, SOPA over them with a soup bowl. YOU beside them.
@F.shot(F.w("soup"), (view(B + V(-3, 3.6, -1), 10, 0, .4), view(B + V(-3, 3.6, -1), 9.5, 0, .4)), "sunny")
def soup_happy(m, t, u):
    k = pop(F.w("soup"), t)
    sitter(m, t, LADY[0], 1, expr="smile", hands=((-.6, 3.3, .2), (.6, 3.3, .2)), bob=.08 * abs(sin(t * 8)))
    sitter(m, t, LADY[1], 2, expr="smile", hands=((-.6, 3.3, .2), (.6, 3.3, .2)), bob=.08 * abs(sin(t * 8 + 1)))
    sitter(m, t, BIGGUY, 4, expr="neutral")
    p = B + V(-4.4, 4.6, 1.6); bubble(m, p, "SOPA", .5, hh=1.9, tail=0, k=k)
    if k > .3: soup(m, t, p + V(0, -.62, .2), .45 * k)
    you(m, t, Y10, 0, expr="neutral", hands=((-.5, 1.3, .1), (.5, 1.3, .1)), nod=.12)
F.cue(F.w("soup"), "pop")

# 11. Big guy, up in the aisle, fills the picture. YOU is small behind him.
@F.shot(F.w("Big"), (view(B + V(-.3, 2.9, 1.2), 7.6, 0, .3), view(B + V(-.3, 2.9, 1.2), 7, 0, .3)), "sunny")
def big(m, t, u):
    actor(m, t, BIGGUY, BG, 0, expr="determined", turn=.2 * sin(t * 2), hands=((-.4, 1.2, .2), (.5, 2.0, .6)))
    you(m, t, Y11, 0, s=.72, expr="surprised", hands=((-.45, 1.35, .1), (.5, 1.4, .2)))
F.tag(F.w("Arabic"), F.w("He") - .05, "ARABIC")

# 12. Close on BIGGUY: phone at his mouth, head shakes. FURIOUS: camera bumps in, whoosh lines.
@F.shot(F.w("He"), [(F.w("He"), close(BG, 4, 0, .1, 3.0, 1.14)), (F.w("FURIOUS"), close(BG, 3.6, 0, .1, 3.0, 1.14)), (F.w("He's") - .02, close(BG, 3.9, 0, .1, 3.0, 1.14))], "sunny")
def furious(m, t, u):
    b = actor(m, t, BIGGUY, BG, 0, s=1.14, expr="determined", turn=.3 * sin(t * 9), hands=((-.35, 1.9, .3), (.6, 2.75, .5)))
    phone(m, b.head + V(.95, -.45, .35), eye3, 1., face="call")
    if t > F.w("FURIOUS"):
        for a in (.4, 1.4, 2.5, 3.6, 4.7, 5.7):
            whoosh(m, BG + V(1.3 * cos(a), 3.3 + 1.3 * sin(a), .2), BG + V(2.2 * cos(a), 3.3 + 2.2 * sin(a), .2), .04, "#ffffff")
F.cue(F.w("FURIOUS"), "thump")

# 13. BIGGUY speaks into the phone held out in front; YOU peeks from the side.
@F.shot(F.w("He's"), (view(B + V(-1, 2.7, 1.0), 8.2, 0, .3), view(B + V(-1, 2.7, 1.0), 7.6, 0, .3)), "sunny")
def speaks(m, t, u):
    b = actor(m, t, BIGGUY, BG, 0, expr="determined", hands=((-.35, 1.6, .2), (.6, 2.75, .5)), nod=.06 * sin(t * 6))
    phone(m, b.head + V(.95, -.45, .35), eye3, 1., face="call")
    you(m, t, Y11, .6, expr="surprised", lean=.08, hands=((-.45, 1.35, .1), (.5, 1.4, .2)))

# 14. Close on YOU: translating, sparks, one finger up.
@F.shot(F.w("He", 2), (close(Y11, 4, 0, .1, 2.6, .88), close(Y11, 3.5, 0, .1, 2.6, .88)), "sunny")
def finger(m, t, u):
    k = pop(F.w("He", 2), t); b = you(m, t, Y11, 0, expr="determined", turn=.15 * sin(t * 4), hands=((-.45, 1.35, .1), (.75, 2.75, .55)))
    power(m, t, b, k)

# 15. BIGGUY melts. Hand on heart, blinks, bubble of Arabic with hearts.
@F.shot(F.w("love"), (view(BG + V(0, 3.3, 0), 7.2, 0, .2), view(BG + V(0, 3.3, 0), 6.6, 0, .2)), "sunny")
def melt(m, t, u):
    k = pop(F.w("love"), t)
    actor(m, t, BIGGUY, BG, 0, expr="blink" if (t * 1.8) % 1 < .15 else "smile", hands=((-.3, 2.0, .5), (.5, 1.5, .1)), lean=.08 * k)
    p = BG + V(-1.5, 4.7, 0); bubble(m, p, "بحبك", .5, lang="ar", tail=1, k=k)
    hearts(m, t, BG + V(1.3, 3.5, .5), 5)
F.cue(F.w("love"), "pop")

# 16. BIGGUY, one finger up, strict and sweet. Bubble: onion.
@F.shot(F.w("buy"), (view(BG + V(0, 3.3, 0), 7.2, 0, .2), view(BG + V(0, 3.3, 0), 6.6, 0, .2)), "sunny")
def onions(m, t, u):
    k = pop(F.w("buy"), t)
    actor(m, t, BIGGUY, BG, 0, expr="determined" if u < .5 else "smile", hands=((-.4, 1.3, .1), (.3, 3.25, .45)))
    p = BG + V(-1.5, 4.7, 0); bubble(m, p, "بصل", .5, lang="ar", tail=1, k=k)
    if k > .5: onion(m, p + V(.95, -.1, .25), .6)

# 17. The three teens, bent over laughing. Korean.
@F.shot(F.w("Three"), (view(B + V(4.8, 2.6, -1.35), 9.5, 0, .3), view(B + V(4.8, 2.6, -1.35), 8.4, 0, .3)), "sunny")
def teens(m, t, u):
    for i, who in ((6, TEEN[0]), (7, TEEN[1]), (8, TEEN[2])):
        sitter(m, t, who, i, expr="smile", lean=.3, nod=.25 + .1 * sin(t * 9 + i), bob=.06 * sin(t * 9 + i))
F.tag(F.w("Korean"), F.w("crying") - .05, "KOREAN")

# 18. Close on TEEN1 crying, TEEN0 leaning on him. Tears, and a bouncing bubble.
@F.shot(F.w("crying"), (view(B + V(5.1, 3.0, -1.35), 5.4, -45, .1), view(B + V(5.1, 3.0, -1.35), 4.9, -45, .1)), "sunny")
def crying(m, t, u):
    sitter(m, t, TEEN[0], 6, expr="smile", bank=-.22, hands=((-.3, 1.0, .1), (.2, 1.5, .3)))
    b = sitter(m, t, TEEN[1], 7, expr="smile", hands=((-.3, 1.3, .1), (.3, 2.6, .5)), bob=.03 * sin(t * 8))
    for i in range(3):
        u2 = (t * 1.4 + i / 3) % 1
        for d in (-1, 1): ball(m, b.head + V(d * .25, -.05 - 1.1 * u2, .42), .055, "#7fd4ff", ink=.012, n=10, k=7)
    bubble(m, b.head + V(-1.0, .95 + .12 * abs(sin(t * 9)), 0), "ㅋㅋㅋ", .42, lang="ko", tail=-1, k=pop(F.w("crying"), t))
F.cue(F.w("crying"), "squeak")

# 19. Close on YOU: checks own hoodie, then hair, then the back of the trousers. Is it me?
@F.shot(F.w("It"), (close(ME, 4, 0, .1, 2.6, .88), close(ME, 3.7, 0, .1, 2.6, .88)), "sunny")
def checks(m, t, u):
    a = ease(F.w("It"), F.w("It") + .3, t); h2 = ease(F.w("It") + .4, F.w("It") + .7, t); c = ease(F.w("It") + .9, F.w("It") + 1.2, t)
    you(m, t, ME, 0, expr="surprised", turn=.45 * sin(t * 3.2) * h2, hands=((-.3, 1.35 + .45 * a * (1 - h2), .1 + .35 * a * (1 - h2)), (.6 - .3 * h2, 3.4 + .35 * h2, -.2 + .2 * h2)))

# 20. The phone with a pigeon on it, in front of the three teens. All three look at it.
@F.shot(F.w("It's"), (view(B + V(4.8, 2.65, -.2), 7.6, 0, .3), view(B + V(4.8, 2.65, -.2), 7.0, 0, .3)), "sunny")
def pigeon(m, t, u):
    p, w, h = B + V(4.8, 0, -.15), 3.6, 3.8
    box(m, p + V(0, h / 2 + .5, -.45), (w, h, .05), "#3aa0ff", eye3, 0)          # bright blue screen, right behind the opening
    for d in (-1, 1): box(m, p + V(d * (w / 2 + .17), h / 2 + .5, 0), (.34, h + .68, .3), INKY)
    for y in (.5 - .17, h + .5 + .17): box(m, p + V(0, y, 0), (w, .34, .3), INKY)
    bird(m, t, B + V(4.8, .5, -.1), 0, "pigeon", s=2.6, e="happy", turn=.35 * sin(t * 5), peck=.5 + .5 * sin(t * 9), hop=.25 * abs(sin(t * 7)), talk=False)
F.cue(F.w("pigeon"), "squeak")

# 21. Nobody. Everybody looks at their own thing. YOU alone in the middle, arms hanging, tiny.
@F.shot(F.w("Nobody"), [(F.w("Nobody"), view(B + V(0, 2.6, -1), 12, 0, .6)), (F.w("Nobody", 2), view(B + V(0, 2.6, -1), 15, 0, .6))], "sunny")
def nobody(m, t, u):
    peekcat(m, t)
    for i, who in ((1, LADY[0]), (2, LADY[1]), (6, TEEN[0]), (7, TEEN[1]), (8, TEEN[2])):
        b = sitter(m, t, who, i, expr="neutral", nod=.5, hands=((-.25, 1.85, .45), (.25, 1.85, .45)))
        on_phone(m, b)
    on_phone(m, sitter(m, t, BIGGUY, 4, expr="neutral", nod=.5, hands=((-.25, 1.85, .45), (.25, 1.85, .45))))
    you(m, t, ME, 0, expr="neutral", hands=((-.5, 1.4, .1), (.5, 1.4, .1)))

# 22. Slow zoom out from YOU. Nobody looks. NOBODY. EVER.
@F.shot(F.w("Nobody", 2), [(F.w("Nobody", 2), close(ME, 3.4, 0, .1, 2.6, .88)), (F.w("It's", 2), view(B + V(0, 2.6, -1), 12.5, 0, .6))], "sunny")
def ignore(m, t, u):
    for i, who in ((1, LADY[0]), (2, LADY[1]), (6, TEEN[0]), (7, TEEN[1]), (8, TEEN[2])):
        b = sitter(m, t, who, i, expr="neutral", nod=.5, turn=-.3 if i < 4 else .3, hands=((-.25, 1.85, .45), (.25, 1.85, .45)))
        on_phone(m, b)
    on_phone(m, sitter(m, t, BIGGUY, 4, expr="neutral", nod=.5, hands=((-.25, 1.85, .45), (.25, 1.85, .45))))
    you(m, t, ME, 0, expr="neutral", hands=((-.5, 1.4, .1), (.5, 1.4, .1)))
F.stamp(F.w("EVER"), F.w("It's", 2) - .05, "NOBODY. EVER.", "#ffd21f", (.5, .13), .8)
F.cue(F.w("EVER"), "whoosh")

# 23. Close on YOU: offended, hands on hips, looks at us.
@F.shot(F.w("It's", 2), (close(ME, 4.2, 0, .1, 2.6, .88), close(ME, 3.7, 0, .1, 2.6, .88)), "sunny")
def offended(m, t, u):
    you(m, t, ME, 0, expr="determined", hands=((-.75, 1.25, -.1), (.75, 1.25, -.1)), nod=.05 * sin(t * 3))

F.clock((0, 23, "HOUR"), (99, 23, "HOUR"))
scene = F.scene(world)
