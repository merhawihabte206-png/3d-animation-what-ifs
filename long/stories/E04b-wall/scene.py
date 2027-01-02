import sys; sys.path.insert(0, "stories")
from lift import *
F = LFilm("E04b-wall")
A, B, C, S = V(0, 0, 0), V(150, 0, 0), V(450, 0, 0), V(750, 0, 0)      # cabin, booth, second cabin (TV story), studio
ME, SM = A + V(-1.5, 0, -.3), A + V(.9, 0, -.3)                        # YOU and SAM in the cabin
ME2, SM2 = A + V(-2.6, 0, .3), A + V(2.1, 0, .3)                      # squeezed to the sides
GP, NP, LP, EP = A + V(-.9, 0, .3), A + V(.6, 0, .3), A + V(-.2, 0, -1.2), A + V(1.9, 0, -1.)   # the four old friends
HANDS = ((-.45, 1.45, .25), (.45, 1.45, .25))
QUAD = ((-2.7, GUY[1]), (-.9, LADY[0]), (.9, GUY[3]), (2.7, LADY[1]))    # the row in the second cabin
def world(m): cabin(m, A); cabin(m, C); booth(m, B); studio(m, S, "#9fd8ff", "#6fa8d8")
def every(m, t):
    liftpanel(m, t, A, "S"); hatch(m, t, A)
    liftpanel(m, t, C, "", sign="3"); hatch(m, t, C)
F.every(every)
F.letters(("S", 0))

def quad(m, t, turns, e="neutral"):
    for i, ((x, spec), a) in enumerate(zip(QUAD, turns)):
        actor(m, t, spec, C + V(x, 0, .2), 0, expr=e, turn=a, bank=.02 * sin(t * 1.3 + i), hands=HANDS)
def trio(m, t, k, e="neutral"):
    # GUY[1], LADY[0] and GUY[3] in a row (gap in the middle); k 0 = facing us, 1 = facing the wall
    for j, (x, spec) in enumerate(((-3.3, GUY[1]), (-1.8, LADY[0]), (2.2, GUY[3]))):
        actor(m, t, spec, C + V(x, 0, .2), pi * k, expr=e, hands=HANDS, bob=.012 * sin(t * 2.3 + j))
def friends(m, t, yg, yn, eg="neutral"):
    actor(m, t, GRAN, GP, yg, expr=eg, hands=HANDS, bob=.01 * sin(t * 2.1))
    actor(m, t, NANA, NP, yn, expr="neutral", hands=HANDS, bob=.01 * sin(t * 1.7 + 1))
    actor(m, t, LADY[1], LP, yn, expr="smile", hands=HANDS, bob=.01 * sin(t * 2.5 + 2))
    actor(m, t, ELDER, EP, yn, expr="neutral", hands=HANDS, bob=.01 * sin(t * 1.9 + 3))
def pair(m, t, yy, ys, yt=0., st=0., ey="neutral", es="neutral"):
    you(m, t, ME2, yy, expr=ey, turn=yt, hands=HANDS)
    actor(m, t, SAM, SM2, ys, expr=es, turn=st, hands=HANDS)

# 1. GRAN at her desk: a sly smile, one finger up, then a tap on her head on "test".
@F.shot(0, [(0, view(B + V(-1.9, 2.45, -1), 4.3, 6, .1)), (2., view(B + V(-1.9, 2.45, -1), 4., 6, .1))], "gold")
def gran_sly(m, t, u):
    tv(m, t, B, dict(expr="smile"), dict(expr="neutral"), lit="S")
    r = ease(.1, .4, t); tap = (sin(t * 11) * .5 + .5) if .5 < t < 1.9 else 0.
    actor(m, t, GRAN, B + V(-1.9, 0, -1), 0, seat=1.1, expr="smile", turn=.3, bank=.05 * sin(t * 1.5),
          hands=((-.5, 1.5, .5), (.3 + .1 * r, 2.2 + .9 * r - .2 * tap, .45 - .25 * tap)))

# 2. Four people from the front, bored, all staring at us. The cat peeks from behind the man on the right.
@F.shot(F.w("You", 2), [(F.w("You", 2), view(C + V(0, 1.9, -.3), 10.5, 0, .2)), (F.w("faces") - .05, view(C + V(0, 1.9, -.3), 9.6, 0, .2))])
def four_stare(m, t, u):
    quad(m, t, [.5 * sin(t * 2.6 + i) for i in range(4)])
    cat(m, t, C + V(.9, 0, -1.5), 0, "sit", e="smug", s=.5)

# 3. Closer: on "faces" all four heads snap to the front at the same time.
@F.shot(F.w("faces"), [(F.w("faces"), view(C + V(0, 2.1, -.3), 7.6, 0, .15)), (F.w("Nobody") - .05, view(C + V(0, 2.1, -.3), 7., 0, .15))])
def snap(m, t, u):
    k = ease(F.w("faces"), F.w("faces") + .08, t)
    quad(m, t, [a * (1 - k) for a in (.5, -.5, .45, -.4)])
F.cue(F.w("faces"), "thump")

# 4. YOU alone, shrugging with both hands up.
@F.shot(F.w("Nobody"), [(F.w("Nobody"), close(ME, 4.2, -4, .1, 2.6, .88)), (F.w("In", 2) - .05, close(ME, 3.6, -4, .1, 2.6, .88))])
def shrug(m, t, u):
    k = ease(F.w("Nobody"), F.w("Nobody") + .5, t)
    you(m, t, ME, .1, expr="neutral", turn=.2 * sin(t * 2), hands=((-.8, 1.8 + .6 * k, .35), (.8, 1.8 + .6 * k, .35)))

# 5. An old TV set in an empty studio: "1962" glowing and flickering on the glass.
@F.shot(F.w("In", 2), [(F.w("In", 2), view(S + V(0, 2.1, 0), 9.5, 0, .2)), (F.w("sent"), view(S + V(0, 2.1, 0), 8.6, 0, .2))])
def old_tv(m, t, u):
    c = S + V(0, 2., 0)
    box(m, c, (5., 3.8, 1.2), "#7a4a2a", ink=.02)
    box(m, c + V(0, 0, .62), (4.3, 3.1, .1), "#2a3a44", ink=.02)
    word3(m, c + V(0, 0, .7), "1962", .9, "#ffe36b" if sin(t * 37) > -.4 else "#ffb52e")
    rod(m, c + V(-.8, 1.9, 0), c + V(-1.8, 3.3, 0), .05, "#8b97ad", .01, 8); rod(m, c + V(.8, 1.9, 0), c + V(1.8, 3.3, 0), .05, "#8b97ad", .01, 8)
    stars(m, t, c + V(0, 0, 1.2), 8, 2.6, F.w("In", 2))

# 6. Three actors in a row with a gap in the middle: they wink at us. GUY[2] walks into the gap.
@F.shot(F.w("sent"), [(F.w("sent"), view(C + V(0, 2.0, -.3), 9., 0, .2)), (F.w("they") - .05, view(C + V(0, 2.0, -.3), 8.4, 0, .2))])
def winkers(m, t, u):
    trio(m, t, 0, "squint")
    go(m, t, GUY[2], C + V(.2, 0, 3.2), C + V(.2, 0, .2), F.w("sent") + .3, F.w("sent") + 1.2, yaw=0, expr="smile", hands=HANDS)

# 7. On "turned" the three turn around together and face the wall. GUY[2] stays facing us, confused.
@F.shot(F.w("they"), [(F.w("they"), view(C + V(0, 2.0, -.3), 8.6, 0, .2)), (F.w("And", 3) - .05, view(C + V(0, 2.0, -.3), 8.0, 0, .2))])
def turn_round(m, t, u):
    trio(m, t, ease(F.w("turned"), F.w("turned") + .6, t), "neutral")
    actor(m, t, GUY[2], C + V(.2, 0, .2), 0, expr="surprised", turn=.3 * sin(t * 3), hands=((-.55, 2.8, .3), (.5, 1.5, .45)))

# 8. Close on GUY[2]: eyes and head dart left, right, left. Sweat.
@F.shot(F.w("And", 3), (close(C + V(.2, 0, .2), 4.2, 0, .1, 2.62, .88), close(C + V(.2, 0, .2), 3.7, 0, .1, 2.62, .88)))
def darting(m, t, u):
    trio(m, t, 1)
    b = actor(m, t, GUY[2], C + V(.2, 0, .2), 0, expr="surprised", turn=.55 * sin(t * 6.5), hands=((-.55, 2.8, .3), (.5, 1.5, .45)))
    sweat(m, t, b)

# 9. Slowly, in three little steps, GUY[2] turns round to the wall too.
@F.shot(F.w("slowly"), [(F.w("slowly"), view(C + V(0, 2.0, -.3), 8.6, 0, .2)), (F.w("Because") - .05, view(C + V(0, 2.0, -.3), 8.2, 0, .2))])
def slowly(m, t, u):
    trio(m, t, 1)
    n = min(3, int(max(0., t - F.w("slowly")) / .36))
    actor(m, t, GUY[2], C + V(.2, 0, .2), pi * n / 3, expr="neutral", bank=.04 * sin(t * 4), hands=HANDS)

# 10. Four backs. GUY[2] turns his whole body round to us, ashamed, and snaps back to the wall on "weird".
@F.shot(F.w("Because"), [(F.w("Because"), close(C + V(.2, 0, .2), 5.0, 0, .1, 2.62, .88)), (F.w("weird") - .3, close(C + V(.2, 0, .2), 4.3, 0, .1, 2.62, .88))])
def peek(m, t, u):
    trio(m, t, 1)
    T = F.w("Because") + .15; W = F.w("weird")
    k = ease(T, T + .25, t)                                   # turns round to the front
    back = ease(W, W + .2, t)                                 # snaps back to the wall
    yaw = lerp(lerp(pi, .9, k), pi, back)
    b = actor(m, t, GUY[2], C + V(.2, 0, .2), yaw, expr="sad" if back < .5 else "neutral", hands=HANDS)
    sweat(m, t, b)
F.cue(F.w("weird"), "thump")

# 11. GRAN and her card club march into the elevator. YOU and SAM get squeezed to the sides.
@F.shot(F.w("So"), [(F.w("So"), view(A + V(0, 2.6, -.3), 9.8, 0, .2)), (F.w("last"), view(A + V(0, 2.6, -.3), 9.2, 0, .2))])
def march_in(m, t, u):
    k = ease(F.w("So"), F.w("So") + 1.1, t)
    go(m, t, GRAN, A + V(-.9, 0, 2.6), GP, F.w("So"), F.w("So") + 1.6, yaw=0, expr="smile", hands=HANDS)
    go(m, t, NANA, A + V(.6, 0, 2.6), NP, F.w("So") + .1, F.w("So") + 1.7, yaw=0, hands=HANDS)
    go(m, t, LADY[1], A + V(-.2, 0, 2.6), LP, F.w("So") + .15, F.w("So") + 1.8, yaw=0, expr="smile", hands=HANDS)
    go(m, t, ELDER, A + V(1.9, 0, 2.6), EP, F.w("So") + .05, F.w("So") + 1.9, yaw=0, hands=HANDS)
    fan_cards(m, GP + V(.75, 1.3, .9), ["ACE", "KING", "QUEEN"], eye3, .75)
    you(m, t, lerp(ME, ME2, k), .1, expr="surprised", bank=-.05 * k, hands=((-.6, 1.9, .4), (.3, 1.9, .5)))
    actor(m, t, SAM, lerp(SM, SM2, k), -.05, expr="surprised", hands=((-.5, 1.8, .4), (.5, 1.9, .4)))

# 12. On "faced", the four old friends turn to the back wall together. YOU and SAM look at the backs, then at us.
@F.shot(F.w("Everybody", 2), [(F.w("Everybody", 2), view(A + V(0, 2.6, -.3), 9.2, 0, .2)), (F.w("And", 4) - .05, view(A + V(0, 2.6, -.3), 8.6, 0, .2))])
def faced_wall(m, t, u):
    k = ease(F.w("faced", 2), F.w("faced", 2) + .5, t)
    friends(m, t, pi * k, pi * k)
    pair(m, t, 0, 0, yt=.45 * sin(t * 1.6), st=-.4 * sin(t * 1.3 + 1))
    fan_cards(m, GP + V(.75, 1.3, .9), ["ACE", "KING", "QUEEN"], eye3, .75) if t < F.w("faced", 2) + .3 else None

# 13. Close on YOU between the backs, puzzled.
@F.shot(F.w("And", 4), (close(ME2, 5.3, -5, .1, 2.6, .88), close(ME2, 4.6, -3, .08, 2.62, .88)))
def puzzled(m, t, u):
    friends(m, t, pi, pi)
    you(m, t, ME2, .1, expr="neutral", turn=.3 * sin(t * 2), bank=.1 + .04 * sin(t * 1.5), hands=((-.45, 1.5, .4), (.45, 1.5, .4)))
    actor(m, t, SAM, SM2, pi, expr="neutral", hands=HANDS)
    question(m, ME2 + V(.5, 3.2, .2), .8)

# 14. Wide: at the very same moment YOU and SAM turn to the wall, from "At" to "same".
@F.shot(F.w("You", 4), [(F.w("You", 4), view(A + V(0, 2.6, -.3), 9.8, 0, .2)), (F.w("second") - .05, view(A + V(0, 2.6, -.3), 9.2, 0, .2))])
def turn_all(m, t, u):
    k = ease(F.w("At"), F.w("same"), t)
    friends(m, t, pi, pi)
    pair(m, t, pi * k, pi * k)

# 15. In the row of backs, GRAN turns only her head and shoulders to us with a huge grin.
@F.shot(F.w("second"), (close(GP, 4.6, -6, .1, 2.62, .88), close(GP, 4.2, -4, .1, 2.62, .88)))
def grin(m, t, u):
    g = lerp(2.6, .5, ease(F.w("second"), F.w("second") + .6, t))
    friends(m, t, g, pi, eg="smile")
    pair(m, t, pi, pi)

# 16. Close on GRAN: she looks at us; on "yes" one big nod.
@F.shot(F.w("And", 6), (close(GP, 4., 0, .1, 2.62, .88), close(GP, 3.6, 0, .1, 2.62, .88)))
def yes_nod(m, t, u):
    d = t - F.w("yes")
    friends(m, t, .05 * sin(t * 2), pi, eg="smile")
    pair(m, t, pi, pi)
F.stamp(F.w("yes"), F.w("Said", 2), "YES.", "#ff4f6e", (.5, .14), 1.0)

# 17. The booth: GRAN shakes a hand that comes in from the right edge. Only a red sleeve is seen: the big clue.
@F.shot(F.w("Said", 2), (view(B + V(-.6, 1.8, -.2), 5.4, 0, .1), view(B + V(-.6, 1.8, -.2), 4.9, 0, .1)), "gold")
def clue_hand(m, t, u):
    tv(m, t, B, dict(expr="smile"), dict(expr="neutral"), lit="S")
    g = actor(m, t, GRAN, B + V(-1.9, 0, -1), 0, seat=1.1, expr="smile", turn=.4,
              hands=(None, (1.0, 2.0 + .12 * sin(t * 9), .9)))
    hp = g.hand[1]
    rod(m, B + V(7., 2.3, .4), hp, .16, "#e8483f", .02, 12)
    ball(m, hp + V(.12, 0, 0), (.2, .18, .2), "#e3a878", ink=.02)
    question(m, hp + V(0, .7, .5), .8)

# 18. Very close on the two shaking hands and the red sleeve.
@F.shot(F.w("Keep"), (view(B + V(-.6, 1.9, -.3), 3.8, 0, .1), view(B + V(-.6, 1.9, -.3), 3.3, 0, .1)), "gold")
def clue_close(m, t, u):
    tv(m, t, B, dict(expr="smile"), dict(expr="neutral"), lit="S")
    g = actor(m, t, GRAN, B + V(-1.9, 0, -1), 0, seat=1.1, expr="smile", turn=.4,
              hands=(None, (1.0, 2.0 + .12 * sin(t * 9), .9)))
    hp = g.hand[1]
    rod(m, B + V(7., 2.3, .4), hp, .16, "#e8483f", .02, 12)
    ball(m, hp + V(.12, 0, 0), (.2, .18, .2), "#e3a878", ink=.02)
F.stamp(F.w("Keep"), F.length, "CLUE #2", "#ffd21f", (.72, .2), 1.0)

scene = F.scene(world)
