import sys; sys.path.insert(0, "stories")
from kit import *
F = Film("grandmas-secret", ("", "YOU", "YOU"))
O = V(0, 0, 0)                       # street
P = V(200, 0, 0)                     # gym hall
GG = who("Grandma", "#ffdcc0", "#8d63c9", "#ffd44a", "#e9e6f2", "#ff9aa0")   # grandma in leotard
LEO = dict(drop=("dress",), wear=("leotard",))
G0 = V(-.7, 0, .6)                   # grandma's spot in front of the house
GP = V(1.15, 0, 1.9)                 # hall: where she hands over the bag
YP = V(-1.15, 0, 2.1)                # hall: where YOU stands

def world(m):
    street(m, O); hall(m, P)

def bag_centre(b, jump=0.):
    return b.hand[1] - V(0, .5, 0) + V(0, jump, 0)

# ---- 1 hook (0): grandma with the handbag waves to YOU
@F.shot(0, (view(V(-1.7, 1.9, 0), 11.5, 0, .6), view(V(-1.7, 1.9, 0), 10.5, 0, .6)))
def hook(m, t, u):
    b = actor(m, t, GRANDMA, G0, -.35, hands=((-.45, 1.6, .25), (.6, 2.75 + .25 * sin(t * 9), .4)),
              nod=.3 * sin(u * pi), arrow=True)
    handbag(m, b.hand[-1] - V(0, .5, 0))
    actor(m, t, YOU, V(-2.9, 0, .4), .5, .8, hands=((-.5, 1.2, .2), (.5, 2.5 + .3 * sin(t * 10), .4)))

# ---- 2 "and" (3.6): head and shoulders, looks left, right, then determined and flexes
@F.shot(3.6, (view(V(-.6, 2.45, .6), 4.6, 0, .3), view(V(-.6, 2.45, .6), 4.6, 0, .3)))
def head(m, t, u):
    actor(m, t, GRANDMA, G0, -.35, turn=.5 * sin(u * 2 * pi), bank=.1 * sin(u * 2 * pi),
          expr="determined" if u > .4 else "smile",
          hands=((-.45, 1.25, .2), (.62, 2.5 + .25 * sin(u * pi * 2), .5)))

# ---- 3 "Nice" (5.7): full body twirl, dress swings
@F.shot(5.7, (view(V(-.7, 1.75, .6), 8.5, -25, .6), view(V(-.7, 1.75, .6), 8.0, 25, .6)))
def twirl(m, t, u):
    b = actor(m, t, GRANDMA, G0, -.35 + 2 * pi * ease(5.7, 6.8, t), hands=((-.8, 1.9, .3), (.8, 1.9, .3)), expr="smile")
    handbag(m, bag_centre(b))

# ---- 4 "Little" (6.8): close on the small handbag swinging from her hand
@F.shot(6.8, (view(V(-.02, .7, 1.64), 4.4, 0, .3), view(V(-.02, .7, 1.64), 4.4, 0, .3)))
def little(m, t, u):
    b = actor(m, t, GRANDMA, G0, -.35, hands=((-.45, 1.25, .2), (1.0 + .1 * sin(t * 6), 1.35, .75)), expr="smile")
    handbag(m, bag_centre(b), 1., roll(.3 * sin(t * 6)))

# ---- 5 "Bye" (7.9): grandma walks off right, waves back; YOU at the door waves
@F.shot(7.9, (view(V(-.2, 1.9, .6), 9, 0, .6), view(V(.7, 1.9, .6), 9, 0, .6)))
def bye(m, t, u):
    b = go(m, t, GRANDMA, G0, V(.9, 0, .9), 7.9, 8.7, hands=((-.6, 2.5 + .3 * sin(t * 10), .4), (.85, 1.5, .2)))
    handbag(m, bag_centre(b))
    actor(m, t, YOU, V(-2.9, 0, .4), .5, .8, hands=((-.5, 1.2, .2), (.5, 2.5 + .3 * sin(t * 10), .4)))

# ---- 6 "But" (8.7): close on the bouncing bag; CLANK at 9.8, it jumps, dumbbell end pops out
@F.shot(8.7, (view(V(4.6, 1.6, 1.0), 9, 20, .6), view(V(6.0, 1.6, 1.0), 9, 20, .6)))
def but(m, t, u):
    b = go(m, t, GRANDMA, V(4.2, 0, 1.0), V(6.0, 0, 1.0), 8.7, 10.6, yaw=.6, turn=-.3,
           expr="surprised" if 9.8 <= t < 10.3 else "smile", hands=((-.6, 2.2, .4), (.85, 1.5, .2)))
    jump = .35 * sin(pi * (t - 9.8) / .6) if 9.8 <= t < 10.4 else 0.
    c = bag_centre(b, jump)
    handbag(m, c, 1., roll(.3 * sin(t * 5) * (t > 9.8)))
    if t > 9.8:
        dumbbell(m, c + V(.05, .3, 0), .6, roll(.35))
        stars(m, t, c + V(0, .5, .2), n=8, r=.7, t0=9.8, dur=.9)

# ---- 7 "So" (10.7): grandma walks in front, YOU sneaks on tiptoe behind, arrow on YOU
@F.shot(10.7, (view(V(6.0, 1.7, 0), 13, 0, .7), view(V(6.4, 1.7, 0), 13, 0, .7)))
def sneak(m, t, u):
    b = go(m, t, GRANDMA, V(6.0, 0, 1.0), V(7.8, 0, 1.0), 10.7, 12.9, hands=((-.6, 2.2, .4), (.85, 1.5, .2)))
    handbag(m, bag_centre(b))
    go(m, t, YOU, V(4.6, 0, -.3), V(5.8, 0, -.3), 10.7, 12.9, s=.8, stride=.45, lean=.3, yaw=.8, turn=-.3, arrow=True)

# ---- 8 "She" (12.9): wide side view, she walks right past the church
@F.shot(12.9, (view(V(8.5, 8.0, -1.0), 24, 30, .6, 40), view(V(9.5, 8.0, -1.0), 24, 30, .6, 40)))
def church(m, t, u):
    red_doors(m, O, 0.)
    b = go(m, t, GRANDMA, V(7.8, 0, 1.0), V(11.5, 0, 1.0), 12.9, 14.5, turn=-.4, hands=((-.6, 2.2, .4), (.85, 1.5, .2)))
    handbag(m, bag_centre(b))
    go(m, t, YOU, V(5.0, 0, -.3), V(7.6, 0, -.3), 12.9, 14.5, s=.8, stride=.45, lean=.3, yaw=.8, turn=-.3)

# ---- 9 "and" (14.5): she walks to the big red doors, they swing open, YOU watches surprised
@F.shot(14.5, (view(V(22.25, 2.0, -.5), 13, 0, .8, 36), view(V(22.25, 2.0, -.5), 13, 0, .8, 36)))
def doors(m, t, u):
    red_doors(m, O, ease(14.8, 15.9, t))
    b = go(m, t, GRANDMA, V(23.0, 0, .6), V(23.0, 0, -2.2), 14.5, 16.2, hands=((-.6, 2.2, .4), (.85, 1.5, .2)))
    handbag(m, bag_centre(b))
    actor(m, t, YOU, V(21.5, 0, 1.8), .5, .8, expr="surprised", hands=((-.2, 2.6, .25), (.45, 2.1, .25)))

# ---- 10 "And" (16.3): hall, grandma swings on the parallel bars
@F.shot(16.3, (view(P + V(0, 3.1, 0), 12.5, 0, .8), view(P + V(0, 3.1, 0), 12, 0, .8)))
def swing_a(m, t, u):
    crowd(m, t, hall_spots(P), cheer=.5)
    swing(m, t, GG, P, 1.15 * sin((t - 16.3) * 4.2), arrow=t < 17.6, expr="smile", **LEO)

# ---- 11 "parallel" (18.1): low camera, bigger swing up to a handstand
@F.shot(18.1, (view(P + V(.5, 2.6, 0), 12, 0, -.3), view(P + V(.5, 2.6, 0), 12, 0, -.3)))
def swing_b(m, t, u):
    crowd(m, t, hall_spots(P), cheer=.7)
    ang = -.8 + 1.6 * ease(18.1, 19.3, t)
    swing(m, t, GG, P, ang, expr="smile", **LEO)

# ---- 12 "She" (19.3): the flip off the bars onto the mat
@F.shot(19.3, (view(P + V(1.5, 4.0, 0), 13, 0, .6), view(P + V(2.8, 4.0, 0), 13, 0, .6)))
def flipper(m, t, u):
    crowd(m, t, hall_spots(P), cheer=.7)
    flip(m, t, GG, P + V(0, 3.0, 0), P + V(3.2, .12, 1.6), 1.4, sat((t - 19.3) / 1.1), turns=1, yaw=.3, expr="smile", **LEO)
    if t > 19.3: whoosh(m, P + V(-1, 3.6, 0), P + V(-1.6, 3.9, .4))

# ---- 13 "lands" (20.2): landing on the blue mat, arms up, stars and confetti
@F.shot(20.2, (view(P + V(3.2, 1.2, 1.6), 9, 0, .6), view(P + V(3.2, 1.2, 1.6), 9, 0, .6)))
def land(m, t, u):
    crowd(m, t, hall_spots(P), cheer=1)
    if t < 20.4:
        flip(m, t, GG, P + V(0, 3.0, 0), P + V(3.2, .12, 1.6), 1.4, sat((t - 19.3) / 1.1), turns=1, yaw=.3, expr="smile", **LEO)
    else:
        actor(m, t, GG, P + V(3.2, .12, 1.6), .2, hands=((-.3, 3.5, .1), (.3, 3.5, .1)), expr="smile",
              bob=-.12 * (1 - ease(20.4, 21.0, t)), **LEO)
        stars(m, t, P + V(3.2, 3.2, 1.6), n=10, r=1.2, t0=20.4, dur=.9)
        confetti(m, t, P + V(3.2, 2.8, 1.6), 20.4, n=60, r=3.)

# ---- 14 (21.2): the room goes wild, YOU jaw dropped, hands on cheeks
@F.shot(21.2, (view(P + V(0, 2.4, 0), 12, 0, .6), view(P + V(0, 2.4, 0), 12, 0, .6)))
def wild(m, t, u):
    crowd(m, t, hall_spots(P), cheer=1)
    go(m, t, GG, P + V(3.2, 0, 1.6), P + GP, 21.4, 22.9, **LEO)
    actor(m, t, YOU, P + YP, .5, .8, hands=((-.2, 2.85, .3), (.2, 2.85, .3)), expr="surprised")

# ---- 15 "Then" (23.1): grandma holds out the red gym bag, it passes to YOU
@F.shot(23.1, (view(P + V(0, 1.8, 0), 15, 0, .6), view(P + V(0, 1.8, 0), 15, 0, .6)))
def bagpass(m, t, u):
    crowd(m, t, hall_spots(P), cheer=.3)
    k = ease(23.7, 24.1, t)
    gpos, ypos = P + V(.95, 0, 1.9), P + V(-.95, 0, 2.1)
    pG = gpos + V(0, 1.25, .4)
    pY = ypos + V(0, 1.25, .4)
    p = lerp(pG, pY, k)
    hold = lambda c: (p + V(-.22, .74, 0), p + V(.22, .74, 0)) if c else None
    actor(m, t, GG, gpos, -.5, grab=hold(t < 23.95), expr="smile", **LEO)
    actor(m, t, YOU, ypos, .5, .8, grab=hold(t > 23.9), expr="surprised" if t > 24.0 else "smile")
    gymbag(m, p, 1., None)

# ---- 16 "It already has your name on it" (24.6): close on the bag tag
@F.shot(24.6, (view(P + V(-1.15, 1.0, 3.56), 6, 0, .3), view(P + V(-1.15, 1.0, 3.56), 6, 0, .3)))
def tag(m, t, u):
    pY = P + YP + V(0, 1.0, .5)
    turn_ = rot(pi * (1 - ease(24.9, 25.5, t)))
    actor(m, t, YOU, P + YP, .5, .8, grab=(pY + V(-.22, .74, 0), pY + V(.22, .74, 0)),
          expr="surprised" if t < 25.3 else "smile")
    gymbag(m, pY, 1., 50 if t >= 25.2 else None, turn_)

# ---- 17 twist (26.0): YOU holds the bag, grandma's arm round him, thumbs up, bars behind
@F.shot(26.0, (view(P + V(0, 2.0, 0), 15, 0, .5), view(P + V(0, 2.0, 0), 15, 0, .5)))
def twist(m, t, u):
    pY = P + V(-.95, 0, 2.1) + V(0, 1.3, .5)
    actor(m, t, YOU, P + V(-.95, 0, 2.1), .3, .8, grab=(pY + V(-.22, .74, 0), pY + V(.22, .74, 0)),
          expr="surprised" if t < 26.2 else "smile", arrow=True)
    gymbag(m, pY, 1., 50)
    pat = .05 * sin(t * 9) if t > 26.2 else 0.
    actor(m, t, GG, P + V(1.0, 0, 2.4), -.3, hands=((-1.6, 2.05 + pat, .25), (.6, 3.2, .35)),
          expr="blink" if 26.4 <= t < 26.65 else "smile", **LEO)

F.cue(9.8, "clang")
F.cue(19.3, "whoosh")
F.cue(20.4, "thump")
F.cue(21.2, "cheer")
F.cue(24.6, "pop")
F.cue(26.0, "chime")
scene = F.scene(world)
