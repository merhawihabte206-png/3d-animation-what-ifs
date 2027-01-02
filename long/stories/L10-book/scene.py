import sys; sys.path.insert(0, "stories")
from modern import *
F = MFilm("L10-book"); L, S = V(0, 0, 0), V(200, 0, 0)
YS = L + V(0, 0, -1.3)                         # YOU's seat behind the desk (desk top y 1.35)
BK = L + V(0, 1.48, .4)                        # the book on the desk
BR = tilt(-1.15)                               # lies on a table, cover toward us
GOLDC = "#ffd23c"
T_Six, T_Nobody, T_Not = F.w("Six"), F.w("Nobody"), F.w("Not")
T_Not2, T_Not3, T_You3 = F.w("Not", 2), F.w("Not", 3), F.w("You", 3)
T_open, T_never = F.w("open"), F.w("never")

def world(m): lockedroom(m, L); ledsign(m, L + LDOOR + V(0, 5.3, .1), "DIE", .6, "#5dff8f"); studio(m, S)

def book_closed(m, p, R=BR):
    box(m, p, (2.75, 1.95, .26), "#7a4a26", R)
    glyphs(m, V(*p) + R @ V(0, 0, .14), 3, 5, .22, GOLDC, R)

def dust(m, t, p, t0):
    """small grey balls puffing up off the desk when the book lands"""
    k = sat((t - t0) / .35)
    for i in range(9):
        a = i * 2.4; q = V(*p) + V(cos(a) * (.3 + k * (.7 + .25 * (i % 3))), .04 + k * .18 * (1 + .3 * (i % 2)) * (1 - .4 * k), sin(a) * (.3 + k * .5))
        (0 < t - t0 < .9) and ball(m, q, .06 + .02 * (i % 2), "#a7a7ad", eye3, .012, 10, 6)

def secret_cat(m, t): cat(m, t, crow_spot(L), 0, "peek", e="smug", s=.55)

# ---- 1. But: YOU walks to the steel door to leave, SUIT steps in front, flat hand: no ----
@F.shot(0, (view(L + V(1.4, 2.2, -1.2), 11, 8, .9), view(L + V(1.7, 2.2, -1.5), 10, 4, .9)), "candle")
def but(m, t, u):
    steeldoor(m, t, L, 0)
    go(m, t, YOU, YS, L + V(2.4, 0, -2.6), .2, 1.4, expr="determined", turn=.3)
    go(m, t, SUIT, L + V(6.2, 0, -1.6), L + V(3.5, 0, -2.6), .1, 1.3, expr="determined", turn=-.2,
       hands=((-1.0, 2.0, .9), (.5, 1.5, .1)))

# ---- 2. They bring you a book: two staff carry it on a cushion, slow and solemn ----
PC = L + V(0, 1.75, 1.9)                       # the book while carried
@F.shot(F.w("They", 2), (view(L + V(0, 2.4, -.8), 11, 0, 1.1), view(L + V(0, 2.3, -.5), 9.5, 0, 1.0)), "candle")
def carry(m, t, u):
    steeldoor(m, t, L, 0)
    k = sat((t - F.w("They", 2)) / (F.w("book") - F.w("They", 2)))
    c = PC + V(0, -.05 * sin(k * pi), 0)
    go(m, t, STAFF[1], L + V(-2.7, 0, 3.6), L + V(-1.5, 0, 2.0), F.w("They", 2), F.w("book") - .05,
       grab=(c + V(-1.38, .0, .3), c + V(-1.38, .0, -.3)), expr="determined", yaw=0, turn=.2)
    go(m, t, STAFF[2], L + V(2.7, 0, 3.6), L + V(1.5, 0, 2.0), F.w("They", 2), F.w("book") - .05,
       grab=(c + V(1.38, .0, .3), c + V(1.38, .0, -.3)), expr="determined", yaw=0, turn=-.2)
    book_closed(m, c, BR)
    if t < 3.0: go(m, t, YOU, L + V(2.4, 0, -2.6), YS, F.w("They", 2), 3.0, expr="neutral", turn=-.15)
    else: you(m, t, YS, 0, seat=1.1, expr="neutral")
    steeldoor(m, t, L, 0)

# ---- 3. book: it lands on the desk, dust, YOU coughs ----
@F.shot(F.w("book"), (view(L + V(0, 2.5, -.5), 10, 0, 1.0), view(L + V(0, 2.2, -.3), 9, -4, .9)), "candle")
def land(m, t, u):
    steeldoor(m, t, L, 0)
    k = ease(F.w("book"), F.w("book") + .4, t)
    p = lerp(PC, BK, k)
    go(m, t, STAFF[1], L + V(-1.5, 0, 2.0), L + V(-2.9, 0, 3.4), F.w("book") + .35, F.w("book") + 1.0, expr="determined", turn=.25)
    go(m, t, STAFF[2], L + V(1.5, 0, 2.0), L + V(2.9, 0, 3.4), F.w("book") + .35, F.w("book") + 1.0, expr="determined", turn=-.25)
    book_closed(m, p, BR)
    dust(m, t, BK + V(0, -.05, 0), F.w("book") + .35)
    cough = sin(sat((t - F.w("book") - .6) / .5) * pi) * (t > F.w("book") + .6)
    you(m, t, YS, 0, seat=1.1, expr="squint" if cough else "neutral", hands=((-.5, 1.6, 1.3), (.25 + .1 * cough, 2.35 + .2 * cough, .45)), nod=.12 * cough)
F.cue(F.w("book") + .35, "thump")

# ---- 4. And: close on the book, plants and glyphs on its cover ----
@F.shot(F.w("And"), (view(BK + V(0, .2, 0), 4.6, -10, 2.4), view(BK + V(0, .2, 0), 3.9, 14, 2.9)), "candle")
def close_book(m, t, u):
    steeldoor(m, t, L, 0)
    book_closed(m, BK, BR)
    dust(m, t, BK + V(0, -.05, 0), F.w("book") + .35)

# ---- 5. The: VOYNICH MANUSCRIPT, YOU and the book from the front ----
@F.shot(F.w("The"), (view(L + V(0, 1.9, -.4), 9.5, 0, .9), view(L + V(0, 2.0, -.5), 8.5, 0, .9)), "candle")
def voynich(m, t, u):
    steeldoor(m, t, L, 0)
    book_closed(m, BK, BR)
    you(m, t, YS, 0, seat=1.1, expr="neutral", hands=((-.5, 1.6, 1.5), (.5, 1.6, 1.5)), bob=.02 * sin(t * 3))
F.stamp(F.w("The"), F.w("Six") - .05, "VOYNICH MANUSCRIPT", "#ffd21f", (.5, .13), .7)

# ---- 6. Six: studio, the book on a pedestal, six tiles light up ----
@F.shot(F.w("Six"), (view(S + V(0, 2.2, 0), 9.1, 0, .9), view(S + V(0, 2.4, 0), 8.4, 0, 1.2)), "noon")
def six(m, t, u):
    box(m, S + V(0, .55, 0), (2.2, 1.1, 2.2), "#eef1f7")
    book_closed(m, S + V(0, 1.23, 0), BR)
    for i in range(6):
        lit = t > F.w("Six") + .3 * i
        box(m, S + V(-4 + 1.6 * i, .05, 3.2), (1.2, .1, 1.2), C(GOLDC, True) if lit else "#39445e")
F.stamp(F.w("Six"), F.w("Nobody") - .05, "600 YEARS OLD", "#ffd21f", (.5, .13), .8)

# ---- 7. Nobody: thinkers scratch their heads at the glyphs on the wall ----
@F.shot(F.w("Nobody"), (view(S + V(0, 2.6, 0), 10.5, 0, .8), view(S + V(0, 2.7, 0), 9.8, 0, .8)), "noon")
def nobody(m, t, u):
    glyphs(m, S + V(0, 7.4, -4.6), 4, 9, .55, INKY)
    for i, (who, x, wear) in enumerate(((SCIENTIST, -4.5, ()), (PRES[0], -1.5, ()), (LADY[1], 1.5, ("glasses",)), (STAFF[3], 4.5, ()))):
        w = sin(t * 2.5 + i * 1.3) * .12
        actor(m, t, who, S + V(x, 0, 0), 0, expr=("sad", "squint")[i % 2], turn=w, wear=wear, id=f"th{i}",
              hands=((-.6, 1.9 + .1 * w, .45), (.6, 1.9 - .1 * w, .45)))

# ---- 8. Not: one man at a wall of letters gives up and throws the papers ----
@F.shot(F.w("Not"), (view(S + V(-1.5, 2.6, 0), 7, -5, .8), view(S + V(-1.5, 2.7, .2), 6.3, -2, .8)), "noon")
def not_(m, t, u):
    glyphs(m, S + V(-1.5, 4.6, -4.6), 4, 9, .45, INKY)
    k = sat((t - F.w("Not")) / .9)
    for i, dx in enumerate((-2.6, 2.6, -1.0)):
        q = S + V(-1.5 + dx * k, 1.0 + 1.3 * sin(pi * k) - .6 * k * (i != 1), -.4 + .3 * k)
        sheet(m, q, ("", ""), roll(.6 * k * (i - 1)) @ rot(.4 * k * (1 - i)), .55)
    actor(m, t, STAFF[0], S + V(-1.5, 0, 0), 0, expr="determined", turn=.3 * sin(t * 6),
          hands=((-.45, 2.25 + .6 * k, .5 + .3 * k), (.5, 2.1 - .6 * k, .5 + .3 * k)))

# ---- 9. Not#2: an old computer smokes and dies, X X face ----
@F.shot(T_Not2, (view(S + V(3, 2.3, 0), 7.5, -6, .9), view(S + V(3, 2.4, 0), 6.8, -3, .9)), "noon")
def computer(m, t, u):
    table(m, S + V(3, 0, .3), 3.2, 1.6, 1.15)
    box(m, S + V(3, 1.95, .1), (1.7, 1.4, .5), "#39445e")
    dead = t > T_Not2 + .6
    scr = "#22202c" if dead else C("#5dff8f", True)
    box(m, S + V(3, 1.95, .37), (1.35, 1.05, .02), scr)
    if not dead: glyphs(m, S + V(3, 1.95, .4), 2, 4, .18, "#1f5f2f", eye3)
    else:
        for d in (-1, 1):
            c = S + V(3 + d * .36, 2.18, .42); rod(m, c + V(-.14, .14, 0), c + V(.14, -.14, 0), .04, "#5dff8f", 0, 6); rod(m, c + V(-.14, -.14, 0), c + V(.14, .14, 0), .04, "#5dff8f", 0, 6)
        rod(m, S + V(3, 1.55, .42), S + V(3, 1.4, .42), .05, "#5dff8f", 0, 6)
    steam(m, t, S + V(3, 2.7, .1), 5, 1.)

# ---- 10. Not#3: SUIT in the locked room, shakes his head slowly ----
@F.shot(T_Not3, (close(L + V(0, 0, 3.0), 4.6, -4, .1, 2.6, .88), close(L + V(0, 0, 3.0), 4.2, 2, .1, 2.6, .88)), "candle")
def not3(m, t, u):
    steeldoor(m, t, L, 0)
    actor(m, t, SUIT, L + V(0, 0, 3.0), 0, expr="determined", turn=.5 * sin((t - T_Not3) * 2.2), hands=((-.4, 1.5, .3), (.4, 1.5, .3)))

# ---- 11. You#3: YOU opens the cover; light from the book on the face; cat at the window ----
@F.shot(T_You3, (view(L + V(0, 2.6, -1.5), 10, -4, .9), view(L + V(0, 2.5, -1.6), 9, 4, .9)), "candle")
def open_book(m, t, u):
    steeldoor(m, t, L, 0)
    secret_cat(m, t)
    k = ease(T_open - .1, T_open + .35, t)
    if k < .5: book_closed(m, BK, BR)
    else: openbook(m, BK, BR, 1., 0, "plant", "glyphs")
    for i in range(6):
        a = t * 2.3 + i * pi / 3; q = BK + V(cos(a) * .95, .6 + .3 * sin(a * 2), sin(a) * .4)
        (k > .6) and ball(m, q, .05, C(GOLDC, True), eye3, 0, 8, 6)
    you(m, t, YS, 0, seat=1.1, expr="surprised" if k > .6 else "neutral", hands=((-.5, 1.6, 1.4), (.45, 1.6 + .1 * sin(t * 3), 1.5)))

# ---- 12. You#4: close on page one, the glyphs glow gold ----
@F.shot(F.w("You", 4), (view(BK + V(0, .2, 0), 4.2, 0, 2.8), view(BK + V(0, .2, 0), 3.6, -6, 2.6)), "candle")
def page_one(m, t, u):
    openbook(m, BK, BR, 1., 0, "plant", "")
    glyphs(m, BK + BR @ V(.65, 0, .1), 5, 5, .2, GOLDC, BR, glow=True)

# ---- 13. You#5: close YOU, a gasp, hands on the cheeks ----
@F.shot(F.w("You", 5), (close(YS, 4.0, 0, .1, 2.62, .88), close(YS, 3.6, 3, .1, 2.62, .88)), "candle")
def gasp(m, t, u):
    you(m, t, YS, 0, seat=1.1, expr="surprised", nod=-.1, hands=((-.33, 2.45, .3), (.33, 2.45, .3)))

# ---- 14. You#6: close on page two, the star ----
@F.shot(F.w("You", 6), (view(BK + V(0, .2, 0), 3.8, 10, 2.6), view(BK + V(0, .2, 0), 3.4, 14, 2.4)), "candle")
def page_two(m, t, u):
    openbook(m, BK, BR, 1., 1, "star", "glyphs")

# ---- 15. You#7: YOU stands, sways, sinks down on the chair, hand on the forehead ----
@F.shot(F.w("You", 7), (view(L + V(0, 2.2, -1.2), 8.5, 0, .9), view(L + V(0, 2.2, -1.2), 8, 0, .9)), "candle")
def sways(m, t, u):
    sit = t >= 22.9
    sway = .12 * sin(t * 3.5) * (1 - sit)
    you(m, t, YS + V(sway, 0, 0), 0, seat=1.1 if sit else None, expr="surprised",
        hands=((-.5, 1.5, .1), (.33, 2.9, .3)) if t > 22.5 else ((-.5, 1.5, .1), (.5, 1.5, .1)),
        bob=-.35 * sat((t - 22.9) / .4), lean=-.16 * sin(t * 3.5) * (1 - sit))

# ---- 16. What: SUIT leans over the desk from the right, nervous, lifts his shades ----
@F.shot(F.w("What"), (view(L + V(.8, 2.2, -.8), 8.2, -12, .9), view(L + V(.8, 2.2, -.8), 7.2, -6, .8)), "candle")
def what(m, t, u):
    lift = ease(F.w("What"), F.w("What") + .5, t)
    actor(m, t, SUIT, L + V(2.6, 0, 1.2), -.5, expr="surprised", turn=-.3, lean=.18 * lift,
          wear=("shades",), hands=((-.4, 1.9, .2), (.45, 2.6 + .3 * lift, .5)))
    you(m, t, YS, 0, seat=1.1, expr="surprised", hands=((-.5, 1.6, 1.4), (.5, 1.6, 1.4)))

# ---- 17. It's: extreme close, YOU whispers, dead serious ----
@F.shot(F.w("It's"), (close(YS, 2.9, 0, .1, 2.6, .88), close(YS, 2.7, 0, .1, 2.6, .88)), "candle")
def whisper(m, t, u):
    you(m, t, YS, 0, seat=1.1, expr="neutral", turn=.1, lean=.15, hands=((-.5, 1.6, 1.4), (.5, 1.6, 1.4)))

# ---- 18. soup: a book page with SOUP, big, with steam ----
@F.shot(F.w("soup"), (view(BK + V(0, .25, 0), 3.3, 0, 2.6), view(BK + V(0, .25, 0), 3.0, 4, 2.5)), "gold")
def soup_page(m, t, u):
    openbook(m, BK, BR, 1., 0, "soup", "glyphs")
    steam(m, t, BK + V(-.65, .6, .1), 5, 1.)

# ---- 19. It's#2: YOU reads happily, finger on the page, a soup bowl beside the book ----
@F.shot(F.w("It's", 2), (view(L + V(0, 2.5, -.5), 9, 0, 1.1), view(L + V(0, 2.5, -.5), 8.2, 0, 1.1)), "candle")
def reads(m, t, u):
    openbook(m, BK, BR, 1., 0, "soup", "glyphs")
    soup(m, t, L + V(2.3, 1.35, .35), .9)
    you(m, t, YS, 0, seat=1.1, expr="smile", hands=((-.5, 1.6, 1.4), (.45, 1.75, 1.5)), nod=.08 * sin(t * 4))

# ---- 20. Everybody: studio, one long table, soup bowls, all talk at once ----
@F.shot(F.w("Everybody"), (view(S + V(0, 2.4, -1.3), 9.45, 0, 1.4), view(S + V(0, 2.5, -1.3), 8.75, 0, 1.3)), "noon")
def everybody(m, t, u):
    longtable(m, S + V(0, 0, 0), 14., "#6b3d22", 1.35, 2.)
    people = ((LADY[0], -5.2, ()), (BIGGUY, -2.6, ()), (YOU, 0, None), (LADY[1], 2.6, ()), (NANA, 5.2, ()))
    for i, (who, x, wear) in enumerate(people):
        z = -1.6; at = S + V(x, 0, z)
        if who is YOU:
            you(m, t, at, 0, seat=1.1, expr="smile", hands=((-.5, 1.6, 1.3), (.5, 1.6, 1.3)))
            continue
        bob = .03 * sin(t * 7 + i * 1.9)
        actor(m, t + i * .2, who, at, 0, seat=1.1, talk=True, expr="smile" if i % 2 == 0 else "surprised", bob=bob,
              hands=((-.45, 1.6 + .2 * sin(t * 9 + i), 1.2), (.5, 1.6 + .2 * cos(t * 8 + i), 1.2)), id=f"t{i}")
        soup(m, t, S + V(x, 1.35, -.5), .55)
    actor(m, t, CHEF, S + V(7.6, 0, -1.6), -.4, talk=True, expr="surprised", hands=((-.3, 2.3, .3), (.5, 1.9, .5)))

# ---- 21. Lock: close on SUIT, cold, shades off, finger to the door ----
@F.shot(F.w("Lock"), (close(L + V(2.2, 0, .6), 4.8, 22, .1, 2.95, .88), close(L + V(2.2, 0, .6), 4.5, 26, .1, 2.95, .88)), "candle")
def lock(m, t, u):
    steeldoor(m, t, L, 0)
    actor(m, t, SUIT, L + V(2.2, 0, .6), 0, expr="determined", drop=("shades",),
          hands=((-.35, 1.8, .3), (.4, 2.3, -1.1)))

# ---- 22. This#2: the steel door shuts on "never" with a clang; YOU small at the desk ----
@F.shot(F.w("This", 2), (view(L + V(0, 2.3, -1.6), 12, -3, 1.0), view(L + V(0, 2.2, -1.5), 11, 3, 1.0)), "candle")
def shut(m, t, u):
    k = ease(T_never - .45, T_never + .02, t)
    steeldoor(m, t, L, .8 * (1 - k))
    secret_cat(m, t)
    you(m, t, YS, 0, seat=1.1, expr="neutral", hands=((-.5, 1.6, 1.4), (.5, 1.6, 1.4)))
F.cue(T_never, "clang")

F.clock((0, 11, "HOUR"), (F.w("You", 3), 10, "HOUR"), (99, 10, "HOUR"))
scene = F.scene(world)
