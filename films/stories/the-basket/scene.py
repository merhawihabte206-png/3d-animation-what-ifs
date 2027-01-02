import sys; sys.path.insert(0, "stories")
from kit import *
F = Film("the-basket")
O = V(0, 0, 0)          # the mountain
K = V(200, 0, 0)        # the army camp

def world(m):
    mountain(m, O)
    camp(m, K)

def basket_top(b, size=1.):
    """World point of the top rim of worn_basket(m, b, size)."""
    st = b.s * size
    c = b.hip + b.B @ V(0, .25 * b.s, -.42 * b.s - .45 * st)
    return c + b.B @ V(0, .85 * st * .95, 0)

def drop(m, t, t0, src, dst, dur=.45):
    u = (t - t0) / dur
    if 0 <= u < 1: potato(m, lerp(V(*src), V(*dst), u * u), .17)

# 1 @0: Grandpa puts the basket on YOU and points up the mountain
@F.shot(0, (view(V(.05, 1.7, 2), 10.5, 0, -1.0, 44), view(V(.05, 1.7, 2), 9.8, 0, -1.0, 44)))
def hook(m, t, u):
    b = actor(m, t, YOU, V(-.8, 0, 2), .5, .62, turn=.3, hands=((-.2, 1.5, .2), (.4, 1.9, .4)), arrow=True, expr="smile")
    worn_basket(m, b, 1)
    actor(m, t, GRANDPA, V(1.0, 0, 2), -.5, hands=((-1.0, 3.3 + .15 * sin(t * 3), .2), (.5, 1.5, .4)), turn=-.3)

# 2 @"and": Grandpa smiles, hand at mouth, winks, then salutes at "soldier"
@F.shot(F.w("and"), (view(V(0, 2.5, 0), 4.2, -12, .3), view(V(0, 2.5, 0), 3.8, 8, .3)))
def wink(m, t, u):
    s = ease(F.w("soldier"), F.w("soldier") + .3, t)
    actor(m, t, GRANDPA, V(0, 0, 0), 0, 1, hands=((-.3, 1.7, .3), (.12 + .38 * s, 2.7 + .3 * s, .35 + .15 * s)),
          expr="squint" if 3.4 < t < 3.7 else "smile")

# 3 @"You're": child close, surprised, arrow fully in frame
@F.shot(F.w("You're"), (view(V(0, 2.0, 0), 7, 15, .3), view(V(0, 2.0, 0), 6.6, 5, .3)))
def gulp(m, t, u):
    b = actor(m, t, YOU, V(0, 0, 0), .35, .62, hands=((-.15, 1.6, .3), (.3, 1.7, .25)), nod=-.4 + .1 * sin(t * 3), expr="surprised", arrow=True)
    worn_basket(m, b, 1)

# 4 @"One": child climbs the steps, camera tracks at the face
@F.shot(F.w("One"), (view(V(0, stair_y(0, -2) + 1.3, -2), 8, 180, 6.5), view(V(0, stair_y(0, -6) + 1.3, -6), 8, 180, 6.5)))
def climb(m, t, u):
    b = go(m, t, YOU, V(0, 0, -2), V(0, 0, -6), 6.9, 7.7, .62, ground=stair_y, yaw=pi, expr="squint")
    worn_basket(m, b, 1)
    sweat(m, t, b)

# 5 @"a" (2nd): wide from behind, tiny child climbing the endless stairs
@F.shot(F.w("a", 2), (view(V(0, 9, -14), 26, 18, 6, 44), view(V(0, 9, -14), 24, 18, 6, 44)))
def far(m, t, u):
    b = go(m, t, YOU, V(0, 0, -6), V(0, 0, -12), 7.7, 9.0, .62, ground=stair_y, yaw=pi, expr="squint")
    worn_basket(m, b, 1)

# 6-8 @"every"(2nd), 10.0, 10.6: same camera, child and basket grow, potatoes drop in
def beat(m, t, s, size, drops, lean=0., bob=0., expr="smile"):
    b = actor(m, t, YOU, V(-.6, 0, 3), .6, s, hands=((-.2, 1.1, .3), (.2, 1.2, .3)), lean=lean, bob=bob, expr=expr)
    worn_basket(m, b, size)
    top = basket_top(b, size)
    g = actor(m, t, GRANDPA, V(1.1, 0, 2.2), -.6, grab=(top + V(0, .35, 0), top + V(.25, .35, 0)), expr="smile")
    for t0 in drops: drop(m, t, t0, g.hand[1], top)

CAM_BEAT = (view(V(.1, 1.7, 3), 10, 0, .8), view(V(.1, 1.7, 3), 10, 0, .8))

@F.shot(F.w("every", 2), CAM_BEAT)
def beat1(m, t, u): beat(m, t, .62, 1., (9.3, 9.6))

@F.shot(10.0, CAM_BEAT)
def beat2(m, t, u): beat(m, t, .72, 1.35, (10.2,))

@F.shot(10.6, CAM_BEAT)
def beat3(m, t, u): beat(m, t, .82, 1.7, (10.9,), lean=.12 * (1 - ease(10.8, 11.3, t)), bob=-.08 * ease(10.6, 10.9, t), expr="squint")

# 9 @"you" (3rd): teen close, whole potato and hand in frame, smile then squint, shrug
@F.shot(F.w("you", 3), (view(V(0, 2.0, 1.0), 4.6, 10, .3), view(V(0, 2.0, 1.0), 4.6, -6, .3)))
def teen(m, t, u):
    sh = ease(12.0, 12.5, t)
    b = actor(m, t, YOU, V(0, 0, 1.0), .15, .85, hands=((-.3 - .2 * sh, 1.7 + .2 * sh, .3), (.45, 2.3, .5)), expr="smile" if t < 12.0 else "squint")
    worn_basket(m, b, 1.7)
    potato(m, b.hand[1] + V(.1, 0, .15), .17)

# 10 @"At": camp salute, YOU smiling, arrow fully in frame
@F.shot(F.w("At"), (view(K + V(0, 2.1, 0), 11, 0, .6), view(K + V(0, 2.1, 0), 11, -6, .6)))
def salute(m, t, u):
    actor(m, t, YOU, K + V(-1.0, 0, 0), .5, .95, wear=("helmet",), drop=("tuft",), hands=((-.4, 1.5, .1), (.5, 2.75, .8)), arrow=True, expr="smile")
    actor(m, t, SARGE, K + V(1.0, 0, .2), -1.1, hands=((-.6, 1.5, .1), (.55, 1.5, .4)), expr="smile", turn=.3)
    flag(m, t, K + V(3.0, 0, -2.5), 6)

# 11 @"They": three people only, Sarge walks behind the row so he does not hide YOU
@F.shot(F.w("They"), (view(K + V(0, 1.9, 0), 14.5, 0, .8), view(K + V(0, 1.9, 0), 14.5, 6, .8)))
def line(m, t, u):
    for spec, x in ((CROWD[0], -1.75), (CROWD[1], 1.75)):
        actor(m, t, spec, K + V(x, 0, 0), 0, .95, wear=("helmet", "pack"), bob=.03 * sin(t * 28), expr="surprised")
    actor(m, t, YOU, K + V(0, 0, 0), 0, .95, wear=("helmet", "pack"), drop=("tuft",), expr="squint")
    go(m, t, SARGE, K + V(-5, 0, -1.6), K + V(5, 0, -1.6), 14.5, 16.2, 1.0, expr="smile")

# 12 @"everyone"(2nd): both recruits tip back one after the other, YOU stays up, arrow above YOU
@F.shot(F.w("everyone", 2), (view(K + V(0, 1.9, 0), 14.5, 0, .8), view(K + V(0, 1.9, 0), 14.5, -6, .8)))
def fall(m, t, u):
    for spec, x, t0 in ((CROWD[0], -1.75, 16.5), (CROWD[1], 1.75, 17.0)):
        fall_back(m, t, spec, K + V(x, 0, 0), 0, sat((t - t0) / .5), .95, wear=("helmet", "pack"))
    actor(m, t, YOU, K + V(0, 0, 0), 0, .95, wear=("helmet", "pack"), drop=("tuft",), turn=.8 * sin(t * 2.2), expr="surprised", arrow=True)

# 13 @"you" (5th): YOU with pack, question mark; Sarge jaw dropped
@F.shot(17.8, (view(K + V(0, 2.4, 0), 11, 0, .5), view(K + V(0, 2.4, 0), 11, -6, .5)))
def question_shot(m, t, u):
    b = actor(m, t, YOU, K + V(-.9, 0, 0), .25, .95, wear=("helmet", "pack"), drop=("tuft",), hands=((-.4, 1.3, .2), (.95, 2.4, .3)), turn=-.4, expr="surprised")
    actor(m, t, SARGE, K + V(1.05, 0, 0), -.5, hands=((-.5, 1.6, .3), (.4, 1.6, .4)), turn=.3, expr="surprised")
    question(m, b.top + V(.3, .6, 0), 1.)

# 14 @"Then": YOU runs up the stairs, camera at the face; two recruits crawl far below
@F.shot(F.w("Then"), (view(V(0, stair_y(0, -5) + 1.7, -5), 9, 180, 6.5), view(V(0, stair_y(0, -13) + 1.7, -13), 9, 180, 6.5)))
def run(m, t, u):
    go(m, t, YOU, V(0, 0, -4), V(0, 0, -14), 19.2, 21.0, .95, run=True, ground=stair_y, wear=("pack",), expr="squint")
    go(m, t, CROWD[3], V(-.4, 0, -1), V(-.4, 0, -3), 19.3, 21.0, .62, ground=stair_y, expr="squint")
    go(m, t, CROWD[4], V(.5, 0, -1), V(.5, 0, -3), 19.3, 21.0, .62, ground=stair_y, expr="squint")

# 15 @"first": YOU at the summit by the flag, arms up, whole arrow in frame
@F.shot(20.7, (view(V(0, 31.5, -66), 11, 0, .6), view(V(0, 31.5, -66), 11, 6, .6)))
def summit(m, t, u):
    actor(m, t, YOU, V(-.6, 30, -66), 0, .95, wear=("pack",), hands=((-.7, 3.8, .1), (.7, 3.8, .1)), arrow=True, expr="smile")
    flag(m, t, V(0.7, 30, -67), 4.5)
    stars(m, t, V(0, 32.6, -66), n=8, r=1.2, t0=20.7)

# 16 @"Except": YOU's face close, smile turns to surprise
@F.shot(21.8, (view(V(-.6, 32.3, -66), 3.6, 20, .2), view(V(-.6, 32.3, -66), 3.6, -5, .2)))
def face(m, t, u):
    actor(m, t, YOU, V(-.6, 30, -66), 0, .95, wear=("pack",), expr="smile" if t < 22.4 else "surprised", turn=.5 if t > 22.4 else 0.)

# 17 @"It's" (2nd): Grandpa waves on the summit, face in frame, basket not yet obvious
@F.shot(F.w("It's", 2), (view(V(1.2, 32.4, -66), 4.6, 0, .3), view(V(1.2, 32.4, -66), 4.4, 6, .3)))
def grandpa_top(m, t, u):
    b = actor(m, t, GRANDPA, V(1.2, 30, -66), 0, 1, hands=((-.3, 1.7, .2), (.6, 3.0 + .3 * sin(t * 9), .4)), expr="smile")
    worn_basket(m, b, 1)

# 18 @24.4 twist: ONE steady camera, giant basket, both faces in frame
@F.shot(24.4, (view(V(.4, 32.1, -63.9), 13, 8, .8), view(V(.4, 32.1, -63.9), 14.5, 8, .8)))
def twist(m, t, u):
    g = actor(m, t, GRANDPA, V(-.6, 30, -64), .35, 1, hands=((-.3, 1.7, .2), (1.0, 3.2 + .3 * sin(t * 6), .5)), expr="smile")
    red_arrow(m, t, V(-.6, 34.5, -64), 1.0)
    worn_basket(m, g, 2.4, 16)
    actor(m, t, YOU, V(1.7, 30, -62.8), -.8, .95, turn=.3, wear=("pack",), hands=((-.9, 2.6, .2), (.9, 2.6, .2)), expr="surprised")

F.cue(F.w("grandpa"), "chime")
F.cue(9.5, "thump"); F.cue(9.8, "thump"); F.cue(10.2, "thump"); F.cue(10.9, "thump")
F.cue(16.5, "thump"); F.cue(17.0, "thump")
F.cue(20.7, "cheer"); F.cue(F.w("It's", 2), "chime"); F.cue(24.4, "piano:60")
scene = F.scene(world)
