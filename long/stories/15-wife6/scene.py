import sys; sys.path.insert(0, "stories")
from tudor import *
F = TFilm("15-wife6")
O, B, D = V(0, 0, 0), V(100, 0, 0), V(300, 0, 0)                      # hall, YOUR bedroom, study
def world(m): hall_of_king(m, O); bedroom(m, B); study(m, D)
def you(m, t, at, yaw=0, **kw): return actor(m, t, YOU, at, yaw, wear=("ruff",), **kw)

# 1. The letter. Envelope 6, teal W seal, and the paper slides out of it.
P1 = B + V(1.0, 0, 1.8); E1 = P1 + V(0, 1.55, 1.05)
@F.shot(0, (close(P1, 6.0, -6, .1, 1.9, .88), close(P1, 5.4, -6, .1, 1.9, .88)), "gold")
def letter(m, t, u):
    k = ease(.3, .9, t)
    you(m, t, P1, 0, expr="neutral", grab=(E1 + V(-.62, 0, .1), E1 + V(.62, 0, .1)))
    sheet(m, E1 + V(0, .1 + .55 * k, -.05), ("", ""), eye3, .8)
    envelope(m, E1, 6, eye3, .9)

# 2. Because: YOU reads, confused, lowers the letter. PARR is right behind, reading the same way.
P2 = B + V(.6, 0, 1.6); Q2 = B + V(2.2, 0, .2)
@F.shot(F.w("because"), (view(B + V(1.4, 2.3, 1.0), 8.2, 0, .25), view(B + V(1.4, 2.3, 1.0), 7.4, 0, .25)), "gold")
def confused(m, t, u):
    k = ease(F.w("because") + .6, F.w("because") + 1.5, t)
    lt = P2 + V(0, lerp(2.45, 1.6, k), .95); lp = Q2 + V(0, 2.4, .95)
    actor(m, t, PARR, Q2, -.2, expr="squint", grab=(lp + V(-.5, 0, -.1), lp + V(.5, 0, -.1)))
    you(m, t, P2, 0, expr="squint" if k < .5 else "neutral", grab=(lt + V(-.5, 0, -.1), lt + V(.5, 0, -.1)))
    sheet(m, lt, ("", ""), eye3, .7)
    sheet(m, lp, ("", ""), eye3, .7)
F.cue(F.w("Letter"), "whoosh"); F.cue(F.w("because"), "pop")

# 3. She's right there: YOU jumps, PARR waves.
Y3 = B + V(.4, 0, 1.6); Q3 = B + V(2.1, 0, .2)
@F.shot(F.w("She's"), (view(B + V(1.3, 2.3, .9), 8.0, 0, .25), view(B + V(1.3, 2.3, .9), 7.3, 0, .25)), "gold")
def right_there(m, t, u):
    you(m, t, Y3, 0, expr="surprised", bob=.35 * abs(sin(t * 6)), hands=((-.6, 2.7, .3), (.6, 2.7, .3)))
    actor(m, t, PARR, Q3, -.2, expr="smile", hands=((-.4, 1.8, .5), (.6 + .15 * sin(t * 10), 2.3 + .3 * sin(t * 10), .4)), arrow=.62)
F.cue(F.w("She's"), "whoosh")

# 4. Catherine Parr, hands on hips.
H4 = B + V(.8, 0, .9)
@F.shot(F.w("Catherine"), (close(H4, 4.5, 12, .15, 2.3, 1.), close(H4, 4.0, 12, .15, 2.3, 1.)), "gold")
def hero(m, t, u):
    actor(m, t, PARR, H4, -.1, expr="determined", hands=((-.62, 1.55, -.05), (.62, 1.55, -.05)), bob=.03 * sin(t * 4))
F.tag(F.w("Catherine"), F.w("If") - .1, "CATHERINE PARR")

# 5. First queen to publish a book. Queue of courtiers, stack of books, printing press behind.
H5 = O + V(.3, 0, 1.3); c5 = H5 + V(0, 2.95, .75)
@F.shot(F.w("First"), (view(O + V(1.5, 2.4, .8), 8.6, 6, .3), view(O + V(1.5, 2.4, .8), 7.8, 4, .3)), "gold")
def book_shot(m, t, u):
    box(m, O + V(-3.2, 1.2, -2.4), (2.4, 2.4, 1.4), "#5b3b22")
    for i, col in enumerate(("#c8202f", "#1793a5", "#ffd21f", "#8d63c9")): box(m, O + V(-3.9 + .3 * i, .1 + .2 * i, -1.3), (1.1, .2, .8), col)
    court(m, t, [O + V(3.2, 0, 2.0), O + V(4.6, 0, 1.3), O + V(5.9, 0, .5)], yaw=-1.1, expr="smile", cheer=.3)
    actor(m, t, PARR, H5, 0, expr="determined", grab=(c5 + V(-.55, -.5, .25), c5 + V(.55, -.5, .25)))
    book(m, c5, eye3, 1., "#1793a5", "BY ME")
F.stamp(F.w("First"), F.w("She") - .05, "1ST QUEEN WITH HER OWN BOOK", "#ffd21f", (.5, .12), .5)

# 6. She leans over and whispers.
Y6 = B + V(.3, 0, 1.6); Q6 = B + V(1.9, 0, 1.6)
@F.shot(F.w("She"), (view(B + V(1.1, 2.35, 1.6), 6.6, 0, .2), view(B + V(1.1, 2.35, 1.6), 6.0, 0, .2)), "gold")
def whisper(m, t, u):
    you(m, t, Y6, 0, expr="neutral", turn=.35, hands=((-.6, 1.6, .3), (.6, 1.6, .3)))
    actor(m, t, PARR, Q6, 0, expr="smile", lean=.35, bank=-.25, turn=-.6, hands=((-.45, 2.45, .35), (.6, 1.55, .2)))

# 7. If they get rid of me: close on PARR, RIZZLY walks past behind her.
Q7 = B + V(1.8, 0, 1.5)
@F.shot(F.w("If"), (close(Q7, 4.4, -8, .1, 2.3, 1.), close(Q7, 3.8, -8, .1, 2.35, 1.)), "gold")
def threat(m, t, u):
    go(m, t, RIZZLY, B + V(7.2, 0, -1.6), B + V(-1.4, 0, -1.6), F.w("If") - .1, F.w("you") + .4)
    actor(m, t, PARR, Q7, .05, expr="determined", hands=((-.5, 1.6, .3), (.5, 1.6, .3)))
F.cue(F.w("If"), "crack")

# 8. You are next: YOU gulps, PARR's hand on his shoulder.
Y8 = B + V(-.3, 0, 1.6); Q8 = B + V(.95, 0, 1.6)
@F.shot(F.w("you"), (close(Y8 + V(.35, 0, 0), 6.2, -6, .1, 2.7, .88), close(Y8 + V(.35, 0, 0), 5.6, -6, .1, 2.75, .88)), "gold")
def next_one(m, t, u):
    b = you(m, t, Y8, 0, expr="surprised", nod=.08 * abs(sin(t * 9)), hands=((-.6, 1.5, .3), (.55, 1.5, .3)))
    sweat(m, t, b)
    actor(m, t, PARR, Q8, -.1, expr="determined", hands=((-.95, 2.05, .0), (.5, 1.5, .2)))

# 9. So let's make sure: both lean over the desk with a plan.
@F.shot(F.w("So"), (view(D + V(0, 1.75, 0), 7.2, 0, 1.4), view(D + V(0, 1.75, 0), 6.5, 0, 1.3)), "candle")
def plan(m, t, u):
    board(m, D + V(0, 1.72, .45), "PLAN SEVEN", .28, "#fff1d0", "#1f1a28")
    cardp(m, D + V(-.6, 1.45, .35), "K", tilt(-pi / 2), .7); cardp(m, D + V(.6, 1.45, .3), "Q", tilt(-pi / 2), .7)
    you(m, t, D + V(-.95, 0, -.45), 0, expr="determined", lean=.35, grab=(D + V(-1.35, 1.45, .25), D + V(-.45, 1.45, .25)))
    actor(m, t, PARR, D + V(.95, 0, -.45), 0, expr="determined", lean=.35, grab=(D + V(.45, 1.45, .25), D + V(1.35, 1.45, .25)))

# 10. Never: PARR holds out her hand, they shake firmly.
Y10 = B + V(-.6, 0, 1.5); Q10 = B + V(1.6, 0, 1.5); H10 = B + V(.5, 1.45, 1.95)
@F.shot(F.w("never"), (view(B + V(.5, 2.3, 1.6), 7.2, 0, .25), view(B + V(.5, 2.3, 1.6), 6.4, 0, .25)), "gold")
def handshake(m, t, u):
    you(m, t, Y10, 0, expr="smile", grab=(Y10 + V(-.9, 1.5, 0), H10))
    actor(m, t, PARR, Q10, 0, expr="smile", grab=(H10, Q10 + V(.9, 1.5, 0)))

# 11. Best teammate EVER: heroes side by side, arms crossed, stars and confetti.
@F.shot(F.w("Best"), (view(O + V(0, 2.4, .6), 8.8, 0, .3), view(O + V(0, 2.4, .6), 8.0, 0, .3)), "gold")
def teammate(m, t, u):
    you(m, t, O + V(-.75, 0, 1.0), -.7, expr="determined", hands=((.4, 1.9, .5), (-.4, 1.8, .5)))
    actor(m, t, PARR, O + V(.75, 0, 1.0), .7, expr="determined", hands=((.4, 1.9, .5), (-.4, 1.8, .5)))
    stars(m, t, O + V(0, 3.4, 1.2), t0=F.w("Best"))
    confetti(m, t, O + V(0, 5.6, .5), F.w("Best"), 50, 3.)
F.stamp(F.w("Best"), F.w("That's") - .05, "BEST TEAMMATE", "#ffd21f", (.5, .13), .8)
F.cue(F.w("Best"), "cheer")

# 12. That's how you win: YOU taps his head, the idea bulb lights up.
Y12 = O + V(0, 0, 1.0)
@F.shot(F.w("That's"), (close(Y12, 6.4, 0, .1, 2.95, .88), close(Y12, 5.6, -4, .1, 3.0, .88)), "gold")
def idea(m, t, u):
    k = ease(F.w("That's") + .2, F.w("That's") + .8, t)
    b = you(m, t, Y12, 0, expr="determined", hands=((-.6, 1.5, .3), (.25, 2.5, .35)))
    c = b.top + V(0, .6, 0)
    ball(m, c, .18, "#7a7a8a")
    ball(m, c, .05 + .2 * k, "#ffe14d")
    stars(m, t, c + V(0, .3, 0), t0=F.w("That's") + .8)
F.cue(F.w("That's"), "chime")

# 13. As long as there's a number six: six gold boards, PARR guards the 6, the 7 is dark.
@F.shot(F.w("As"), (view(O + V(1.0, 2.4, .3), 12.0, -4, .4), view(O + V(1.0, 2.3, .3), 11.0, -2, .4)), "gold")
def numbers_shot(m, t, u):
    for i in range(6): board(m, O + V(-4.6 + 1.5 * i, 1.2, -.3), str(i + 1), 1.2, "#e8b93a", "#1f1a28")
    board(m, O + V(4.4, 1.2, -.3), "7", 1.2, "#3a2f4a", "#1a1622")
    actor(m, t, PARR, O + V(2.9, 0, 1.3), 0, expr="determined", hands=((-.45, 1.8, .4), (.45, 1.8, .4)))
F.cue(F.w("As"), "pop")

# 14. There's no number seven: YOU pushes the 7 over, it falls flat.
@F.shot(F.w("there's", 2), (view(O + V(3.6, 2.1, .4), 9.8, -6, .4), view(O + V(3.6, 2.1, .4), 8.6, -4, .4)), "gold")
def push7(m, t, u):
    a = ease(F.w("number", 3) - .2, F.w("number", 3) + .6, t); R7 = tilt(a * pi / 2 * .98)
    board(m, O + V(4.4, 0, -.3) + R7 @ V(0, .75, 0), "7", 1.2, "#3a2f4a", "#1a1622", R7)
    actor(m, t, PARR, O + V(2.9, 0, 1.3), 0, expr="determined", hands=((-.45, 1.8, .4), (.45, 1.8, .4)))
    you(m, t, O + V(4.4, 0, -.9), 0, expr="smile", grab=(O + V(3.9, 1.6, -.3), O + V(4.9, 1.6, -.3)))
F.cue(F.w("number", 3), "thump")

# 15. Rule: PARR and YOU hold the sheet RULE #6.
@F.shot(F.w("Rule"), (view(O + V(0, 2.4, 1.2), 8.4, 0, .3), view(O + V(0, 2.4, 1.2), 7.6, 0, .3)), "gold")
def rule(m, t, u):
    sheet(m, O + V(0, 1.35, 1.5), ("RULE #6", ""), eye3, .85)
    you(m, t, O + V(-.6, 0, 1.0), 0, expr="determined", grab=(O + V(-.68, 1.45, 1.5), O + V(-.12, 1.45, 1.5)))
    actor(m, t, PARR, O + V(.6, 0, 1.0), 0, expr="smile", grab=(O + V(.12, 1.45, 1.5), O + V(.68, 1.45, 1.5)))
F.stamp(F.w("Let"), F.w("And", 2) - .05, "LET HIM THINK HE WON", "#ffd21f", (.5, .13), .66)
F.cue(F.w("Rule"), "click")

# 16. And that's all six seals: six envelopes in a grid, mixed order, slow push.
@F.shot(F.w("And", 2), (view(O + V(0, 1.9, 1.5), 10.4, 0, .3), view(O + V(0, 1.9, 1.5), 9.0, 0, .3)), "gold")
def seals(m, t, u):
    for r, row in enumerate(((4, 1, 6), (2, 5, 3))):
        for c, n in enumerate(row): envelope(m, O + V(-2 + 2 * c, 2.6 - 1.4 * r, 1.5), n, eye3, .95)
F.cue(F.w("And", 2), "chime")

# 17. Got the word yet? Both shush the camera; SECRET ANNE taps the glass behind.
@F.shot(F.w("Got"), (view(O + V(.2, 2.4, -.5), 9.2, 0, .3), view(O + V(.2, 2.4, -.5), 8.2, 0, .3)), "gold")
def secret(m, t, u):
    secret_anne(m, t, O, 1)
    you(m, t, O + V(-.9, 0, 1.3), .2, expr="determined", hands=((-.6, 1.5, .3), (.2, 2.25, .45)))
    actor(m, t, PARR, O + V(.9, 0, 1.3), -.2, expr="determined", hands=((-.2, 2.3, .45), (.6, 1.5, .3)))
F.cue(F.w("Got"), "whoosh")

F.days((0, 215), (.6, 195), (99, 195))
scene = F.scene(world)
