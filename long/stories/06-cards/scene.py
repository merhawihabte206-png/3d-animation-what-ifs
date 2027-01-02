import sys; sys.path.insert(0, "stories")
from tudor import *
F = TFilm("06-cards")
O = V(0, 0, 0)
HP, YP = V(-2.3, 0, 1.3), V(2.3, 0, 1.3)                  # Henry and YOU, either side of the card table
TABLE = V(0, 0, 1.2)
SOM = V(-2.9, 0, 3.6)                                      # SOMERS with the board (front left)
SOM2 = V(4.9, 0, -.4)                                      # SOMERS at the back right, sharpening his pencil
COURT_BACK = [V(.2, 0, -.9), V(3.6, 0, -.2), V(-4.3, 0, 2.6), V(4.4, 0, 2.6)]
def world(m):
    hall_of_king(m, O); longtable(m, TABLE, 3.2, "#1f8a55"); chair(m, HP, .9, 1.1); chair(m, YP, -.9, 1.1)
def henry(m, t, yaw=.5, expr="smile", **kw): return actor(m, t, HENRY, HP, yaw, seat=1.1, expr=expr, **kw)
def you(m, t, at=YP, yaw=-.9, expr="neutral", sit=True, wear=(), **kw):
    return actor(m, t, YOU, at, yaw, seat=1.1 if sit else None, expr=expr, wear=("ruff", *wear), **kw)
def courtiers(m, t, spots=COURT_BACK, cheer=0, expr="smile", look=0): court(m, t, spots, 0, cheer=cheer, expr=expr, look=look)
def arc(m, t, a, b, n=4, rate=1.3, h=.9, s=1.):
    """Cards flying in an arc from a to b, back sides up."""
    for i in range(n):
        u = (t * rate + i / n) % 1; cardp(m, a + (b - a) * u + up * h * sin(pi * u), "", roll(t * 4 + i), s, True)
def fan_hold(m, b, texts=("A", "K", "Q", "J", "10"), s=1.5, drop=.0):
    c = (b.hand[-1] + b.hand[1]) / 2 + V(0, .05 - drop, .35); fan_cards(m, c, list(texts), eye3, s); return c

# 1. Next (morning): YOU walks in, Henry already shuffling
@F.shot(0, (view(O + V(0, 2.1, 1.0), 11.5, 0, .5), view(O + V(0, 2.1, 1.0), 10.4, 0, .5)), "gold")
def next_morning(m, t, u):
    h = henry(m, t, expr="determined", hands=((-.7, 1.5 + .15 * sin(t * 8), .6), (.7, 1.5 - .15 * sin(t * 8), .6)), lean=.1)
    arc(m, t, h.hand[-1], h.hand[1])
    go(m, t, YOU, V(6.8, 0, 3.8), YP, .15, 1.25, yaw=-.9, expr="smile", wear=("ruff",))
    courtiers(m, t, COURT_BACK[:2]); guard(m, t, V(-5.6, 0, -1.6), .3)
# 2. to (play cards): close on Henry dealing
@F.shot(F.w("to"), (close(HP, 5.2, -20, .1, 2.25, 1), close(HP, 4.6, -20, .1, 2.25, 1)), "gold")
def dealing(m, t, u):
    h = henry(m, t, yaw=.35, expr="smile", lean=.18, hands=((-.75, 1.5, .6), (.45 + .5 * sin(t * 7), 1.5, .9 + .2 * sin(t * 7))))
    arc(m, t, h.hand[1], YP + V(-.6, 1.5, .4), n=2, rate=.9, h=.6, s=1.)
    you(m, t, expr="neutral", hands=((-.5, 1.5, .5), (.3, 1.5, .5)))
# 3. The (whole court): slow camera along the court, all leaning in
@F.shot(F.w("The", 2), (view(O + V(0, 2.2, .6), 11, -22, .5), view(O + V(0, 2.2, .6), 10, 22, .5)), "gold")
def court_watch(m, t, u):
    courtiers(m, t, COURT_BACK[:2], expr="surprised", look=.5); guard(m, t, V(-5.6, 0, -1.0), .3)
    actor(m, t, SOMERS, SOM, .4, expr="smile", hands=((-.45, 2.0, .5), (.45, 2.0, .5)), grab=(SOM + V(-.8, 2.3, .6), SOM + V(.8, 2.3, .6)))
    board(m, SOM + V(0, 2.3, .6), "BETS", .5)
    henry(m, t, expr="determined", lean=.15, hands=((-.7, 1.5, .6), (.7, 1.5, .6)))
    you(m, t, expr="surprised", hands=((-.5, 1.5, .6), (.5, 1.5, .6)), lean=.15)
# 4. You (look at your hand): the fan toward the camera
@F.shot(F.w("You"), (view(YP + V(0, 2.0, 0), 5.2, -6, .1), view(YP + V(0, 2.0, 0), 4.8, -6, .1)), "gold")
def look_hand(m, t, u):
    b = you(m, t, yaw=-.2, expr="smile", hands=((-.45, 2.2, .5), (.45, 2.2, .5)))
    fan_hold(m, b, s=.85, drop=.25)
# 5. Oh (no): extreme close on YOU
@F.shot(F.w("Oh"), (close(YP, 2.9, -8, .05, 2.4, 1), close(YP, 2.6, -8, .05, 2.4, 1)), "gold")
def oh_no(m, t, u):
    you(m, t, expr="surprised", turn=.08 * sin(t * 30), hands=((-.5, 1.9, .5), (.5, 2.0, .5)))
# 6. It's (perfect): the fan glows
@F.shot(F.w("It's"), (close(YP, 4.4, -6, .1, 2.0, 1), close(YP, 3.9, -6, .1, 2.0, 1)), "gold")
def perfect(m, t, u):
    b = you(m, t, yaw=-.2, expr="surprised", hands=((-.45, 1.9, .5), (.45, 1.9, .5)))
    c = fan_hold(m, b)
    stars(m, t, c, n=8, r=1.1, t0=.05, dur=1.5)
F.stamp(F.w("perfect") - .05, F.w("You", 2) - .1, "PERFECT HAND", "#ffd21f", (.5, .13), .8)
# 7. You (can't lose): slides down behind the cards, sweat, Somers sharpens his pencil
@F.shot(F.w("You", 2), (view(YP + V(1.0, 1.8, 0), 7.6, -10, .5), view(YP + V(1.0, 1.8, 0), 7.0, -10, .5)), "gold")
def cant_lose(m, t, u):
    d = ease(0, .5, t); b = you(m, t, expr="determined", nod=.5 * d, lean=.2 * d, hands=((-.3, 1.5, .7), (.3, 1.5, .7)))
    fan_cards(m, b.head + V(0, -.7, .6), ["A", "K", "Q"], eye3, 1.4); sweat(m, t, b)
    s = actor(m, t, SOMERS, SOM2, -.6, expr="smile", hands=((-.5, 1.5, .4), (.5 + .1 * sin(t * 20), 1.6, .5)))
    rod(m, s.hand[1], s.hand[1] + V(.02, .25, 0), .02, "#3a2230")
# 8. Well (Henry): close on Henry leaning at the camera, one eyebrow up
@F.shot(F.w("Well"), (close(HP + V(0, 0, .6), 5.2, -6, .1, 2.3, 1), close(HP + V(0, 0, .6), 4.6, -6, .1, 2.3, 1)), "gold")
def well(m, t, u):
    henry(m, t, yaw=.3, expr="squint", lean=.5, bank=.08 * sin(t * 4), hands=((-.6, 1.5, .6), (.6, 1.5, .6)))
# 9. Rule (one): YOU thinking, RULE #1 floats up beside the head
@F.shot(F.w("Rule"), (close(YP, 4.3, -10, .1, 2.3, 1), close(YP, 4.0, -10, .1, 2.3, 1)), "gold")
def rule_one(m, t, u):
    b = you(m, t, expr="neutral", nod=.15, hands=((-.5, 1.9, .5), (.2, 2.4, .45)))
    sheet(m, b.head + V(.95, -.15 + .08 * sin(t * 4), .1), ("RULE #1",), roll(.1 * sin(t * 2)), .42)
# 10. Rule (two): push in, eyes go to the cards, then Henry, then the camera
def card_to_mouth(m, b, k):
    """Big white card (.3 wide): held beside the face on the camera side, then goes into the mouth as k goes 0..1."""
    beside = b.head + V(.45, -.2, .5); mouth = b.head + V(0, -.25, .6)
    if k < 1: cardp(m, beside + (mouth - beside) * k, "A", eye3, .6 * (1 - .5 * k))

@F.shot(F.w("Rule", 2), (close(YP, 4.0, -8, .1, 2.2, 1), close(YP, 3.4, -8, .1, 2.25, 1)), "gold")
def rule_two(m, t, u):
    s = t - F.w("Rule", 2); k = ease(.6, 1.2, s)
    tv = -.25 if s < .5 else (-.9 if s < 1.0 else 0); nd = .35 if s < .5 else 0
    b = you(m, t, expr="neutral", turn=tv, nod=nd, hands=((-.5, 1.9, .5), (lerp(.5, .1, k), lerp(1.6, 2.35, k), .6)))
    card_to_mouth(m, b, k)
# 11. So (you eat a card): the A card goes into the mouth
@F.shot(F.w("So"), (close(YP, 3.8, -8, .1, 2.2, 1), close(YP, 3.3, -8, .1, 2.25, 1)), "gold")
def eat_card(m, t, u):
    s = t - F.w("So"); k = ease(.45, 1.0, s)
    b = you(m, t, expr="determined", wear=("bulgeL",) if k > .9 else (), hands=((-.5, 1.6, .5), (lerp(.5, .1, k), lerp(1.5, 2.35, k), .6)))
    card_to_mouth(m, b, k)
# 12. You (eat ALL): three cards fly into the mouth, faster and faster
@F.shot(F.w("You", 4), (close(YP, 4.6, -6, .1, 2.2, 1), close(YP, 4.2, -6, .1, 2.2, 1)), "gold")
def eat_all(m, t, u):
    s = t - F.w("You", 4)
    b = you(m, t, expr="surprised", wear=(("bulgeL",) if s > .2 else ()) + (("bulgeR",) if s > .55 else ()), hands=((-.5, 1.9, .5), (.4, 1.9, .5)))
    mouth = b.head + V(0, -.3, .7); start = b.hand[1] + V(0, 0, .3)
    courtiers(m, t, COURT_BACK[:2], expr="surprised")
    for i, t0 in enumerate((.08, .36, .6)):
        v = ease(t0, t0 + .18, s)
        if v < 1: cardp(m, start + (mouth - start) * v + up * .4 * sin(pi * v), "A", roll(t * 10 + i), 1. - .4 * v)
# 13. cards (two): YOU lays down the last card, a 2, and smiles with full cheeks
@F.shot(F.w("cards", 2), (view(YP + V(-.5, 1.6, 0), 5.8, -8, 3.0), view(YP + V(-.5, 1.6, 0), 5.2, -8, 2.8)), "gold")
def last_card(m, t, u):
    s = t - F.w("cards", 2); k = ease(.05, .5, s)
    b = you(m, t, expr="smile", wear=("bulgeL", "bulgeR"), hands=((-.5, 1.9, .5), (lerp(.5, .6, k), 1.9 - .6 * k, .5 + .7 * k)))
    cardp(m, V(.6, 1.42, 1.2), "2", tilt(-pi / 2), 1.2)
# 14. HA: HENRY jumps up, arms in the air
@F.shot(F.w("HA"), (view(O + V(-.6, 3.3, .5), 11.6, 0, .5), view(O + V(-.6, 3.3, .5), 10.6, 0, .5)), "gold")
def ha(m, t, u):
    s = t - F.w("HA")
    J = 1.1 * abs(sin(t * 5.5)) * ease(0, .2, s)
    actor(m, t, HENRY, HP + up * (1.1 + J), .5, expr="smile", hands=((-1.1, 3.2, .3), (1.1, 3.2, .3)))
    you(m, t, expr="surprised", hands=((-.5, 2.1, .5), (.4, 2.2, .5)))
    courtiers(m, t, COURT_BACK[:2], expr="surprised")
# 15. I (ALWAYS win): Henry dances on his chair, confetti, the court cheers
@F.shot(F.w("I", 2), (view(O + V(0, 3.0, .6), 11, -6, .5), view(O + V(0, 3.0, .6), 10, 4, .5)), "gold")
def always_win(m, t, u):
    actor(m, t, HENRY, HP + up * 1.1, .9, expr="smile", bob=.12 * abs(sin(t * 9)), hands=((-1.2, 2.9 + .3 * sin(t * 9), .2), (1.2, 2.9 - .3 * sin(t * 9), .2)))
    courtiers(m, t, COURT_BACK[:3], cheer=1, expr="smile")
    you(m, t, expr="surprised", hands=((-.5, 2.1, .5), (.4, 2.2, .5)))
    confetti(m, t, O + V(0, 5.4, -1.2), F.w("I", 2), 50, 3.)
# 16. He (wins): wide, Henry still dancing behind, YOU small in front
@F.shot(F.w("He"), (view(O + V(0, 2.3, 1.5), 12, 0, .5), view(O + V(0, 2.3, 1.5), 11.2, 0, .5)), "gold")
def he_wins(m, t, u):
    actor(m, t, HENRY, HP + up * 1.1, .9, expr="smile", bob=.12 * abs(sin(t * 9)), hands=((-1.2, 2.9 + .3 * sin(t * 9), .2), (1.2, 2.9 - .3 * sin(t * 9), .2)))
    courtiers(m, t, COURT_BACK[:3], cheer=.6, expr="smile")
    you(m, t, at=V(.8, 0, 3.4), yaw=.2, sit=False, expr="neutral", hands=((-.5, 1.7, .5), (.5, 1.7, .5)))
    confetti(m, t, O + V(0, 5.4, -1.2), F.w("I", 2), 50, 3.)
# 17. You (live): YOU wipes the forehead
@F.shot(F.w("You", 5), (close(V(.8, 0, 3.4), 4.6, -6, .1, 2.0, 1), close(V(.8, 0, 3.4), 4.2, -6, .1, 2.0, 1)), "gold")
def wipe(m, t, u):
    b = you(m, t, at=V(.8, 0, 3.4), yaw=.2, sit=False, expr="determined", hands=((-.5, 1.7, .5), (.25 + .25 * sin(t * 12), 2.6, .6)))
    sweat(m, t, b)
# 18. You (chew): slow chewing, card corner in the mouth, SECRET ANNE claps in the bay window
@F.shot(F.w("You", 6), (view(V(1.2, 1.9, 3.4), 6.6, -4, .3), view(V(1.2, 1.9, 3.4), 6.0, -2, .3)), "gold", ext=3)
def chew(m, t, u):
    c = sin(t * 7)
    secret_anne(m, t, O, wave=.5 + .3 * abs(sin(t * 9)))
    b = you(m, t, at=V(.8, 0, 3.4), yaw=.2, sit=False, expr="neutral", wear=("bulgeL",) if c > 0 else ("bulgeR",), hands=((-.5, 1.7, .5), (.4, 1.9, .6)))
    box(m, b.head + V(.12, -.36, .42), (.24, .11, .03), "#ffffff", eye3, .01)

F.days((0, 330), (.6, 329), (99, 329))
F.cue(0, "step"); F.cue(F.w("to"), "chime"); F.cue(F.w("The", 2), "whoosh"); F.cue(F.w("You"), "tap"); F.cue(F.w("Oh"), "pop")
F.cue(F.w("It's"), "chime"); F.cue(F.w("You", 2), "clang"); F.cue(F.w("Well"), "thump"); F.cue(F.w("Rule"), "whoosh")
F.cue(F.w("eat"), "squeak"); F.cue(F.w("eat", 2), "tap"); F.cue(F.w("cards", 2), "click"); F.cue(F.w("HA"), "thump")
F.cue(F.w("I", 2), "cheer"); F.cue(F.w("He"), "chime"); F.cue(F.w("You", 5), "pop"); F.cue(F.w("You", 6), "squeak")
scene = F.scene(world)
