import sys; sys.path.insert(0, "stories")
from kit import *
F = Film("the-mop", ("", "32 KG", "64 KG"))
O = V(0, 0, 0)

def world(m): gym(m, O)
def P(a, b, f): return lerp(V(*a), V(*b), f)          # point f of the way from a to b
def U(t, t0, t1): return sat((t - t0) / (t1 - t0))
def mtag(m, top, bot, k=50, f=.93): tag(m, P(bot, top, f) + V(0, 0, .25), k, 1.2)

# 1  0.0  hook: child strains happily and rocks with the mop; Dad in frame on the right
@F.shot(0, view(O + V(.1, 1.9, 0), 11, 0, .6))
def hook(m, t, u):
    top, bot = V(-.1, 3.7, -.3), V(-.5, .05, -.5)
    mop(m, top, bot)
    rock = sin(t * 5)
    b = actor(m, t, YOU, V(-.9, 0, .3), .25, .62,
              grab=(P(bot, top, .45) + V(0, .05 * rock, 0), P(bot, top, .3) - V(0, .05 * rock, 0)),
              arrow=True, expr="squint" if t < 1.5 else "smile", lean=.12 * rock, bob=abs(.05 * rock))
    actor(m, t, DAD, V(1.2, 0, -1.0), -.3, expr="smile", hands=((-.5, 1.3, .3), (.5, 2.3, .45)))
    sweat(m, t, b)

# 2  3.0  "and": Dad head and shoulders, glance, hand to mouth, wink
@F.shot(3.0, view(V(2.1, 2.6, -.9), 3.8, -15, .2))
def secret(m, t, u):
    expr = "squint" if 3.6 < t < 4.0 else "smile"
    actor(m, t, DAD, V(2.1, 0, -.9), -.5, expr=expr, turn=-.25, hands=(None, (.3, 2.75, .5)))

# 3  4.1  "weighed": mop alone, tag 32 KG grows on "32"
@F.shot(4.1, view(O + V(0, 2.1, 0), 8, 0, .6))
def weighed(m, t, u):
    mop(m, V(0, 3.7, 0), V(0, .05, 0))
    tag(m, V(0, 2.75, .25), 50, .15 + 1.05 * ease(4.1, 4.4, t))
    stars(m, t, V(0, 2.75, .6), n=8, r=1.3, t0=4.4, dur=.8)

# 4  5.6  "You're eight": child beside the tall mop, looks up at it
@F.shot(5.6, view(O + V(0, 2.0, 0), 9, 0, .6))
def youre(m, t, u):
    mop(m, V(.4, 3.7, 0), V(.4, .05, 0)); mtag(m, V(.4, 3.7, 0), V(.4, .05, 0))
    actor(m, t, YOU, V(-1.1, 0, 0), .8, .62, arrow=True, nod=-.4, expr="surprised")

# 5  6.4  "You can't even lift it": child strains, mop does not move
@F.shot(6.4, view(O + V(0, 1.8, 0), 8.5, 25, .6))
def strain(m, t, u):
    top, bot = V(.4, 3.7, 0), V(.4, .05, 0)
    mop(m, top, bot); mtag(m, top, bot)
    shake = .025 * sin(t * 40)
    b = actor(m, t, YOU, V(-.3, 0, 0), .8, .62, grab=(P(bot, top, .45), P(bot, top, .3)),
              expr="squint", lean=.3, bob=shake)
    sweat(m, t, b)

# 6  7.7  "Dad just smiles": Dad head and shoulders, low side angle, arms crossed
@F.shot(7.7, view(V(2.1, 2.5, -.9), 4.6, 25, -.3))
def dad_smiles(m, t, u):
    actor(m, t, DAD, V(2.1, 0, -.9), -.4, expr="smile", turn=.2, hands=((.3, 1.85, .45), (-.3, 1.85, .45)))

# 7  9.1  "So you drag it": child walks in the frame from x -.9 to .9, no sign
@F.shot(9.1, (view(O + V(-.9, 1.9, .4), 9, 0, .6), view(O + V(.9, 1.9, .4), 9, 0, .6)))
def drag(m, t, u):
    a, b = V(-.9, 0, .4), V(.9, 0, .4)
    hx = lerp(a, b, U(t, 9.1, 10.1))
    top, bot = hx + V(0, 2.5, 0), hx + V(-.9, .05, 0)
    mop(m, top, bot)
    go(m, t, YOU, a, b, 9.1, 10.1, .62, yaw=.8, stride=.9, lean=.12 * sin(t * 6), grab=(P(bot, top, .5), P(bot, top, .8)), expr="squint")

# 8  10.2  "Then you push it": child runs from x .9 to -.9, pushes the mop ahead, no sign
@F.shot(10.2, (view(O + V(.9, 1.9, .4), 8, 0, .6), view(O + V(-.9, 1.9, .4), 8, 0, .6)))
def push(m, t, u):
    a, b = V(.9, 0, .4), V(-.9, 0, .4)
    hx = lerp(a, b, U(t, 10.2, 11.2))
    top, bot = hx + V(-.5, 2.6, 0), hx + V(-.9, .05, 0)
    mop(m, top, bot)
    go(m, t, YOU, a, b, 10.2, 11.2, .75, run=True, yaw=-.8, lean=.12 * sin(t * 6), grab=(P(bot, top, .6), P(bot, top, .85)), expr="squint")

# 9  11.4  "Then you swing it with one hand": mop swings in a full circle above the head, no sign
@F.shot(11.4, view(O + V(0, 2.4, .3), 11, 0, .6))
def swing_mop(m, t, u):
    P0 = V(0, 3.5, .3); a = t * 6
    bot = P0 + V(1.8 * cos(a), -2.2, 1.8 * sin(a))
    mop(m, P0, bot)
    actor(m, t, YOU, V(0, 0, .3), 0, .88, grab=(None, P0), hands=((-.45, 1.0, .05), None), expr="smile")

# 10  13.6  "Ten years later": grown YOU mops with the mop held to the side, no sign in front of the face
@F.shot(13.6, view(O + V(0, 2.3, .3), 10, 0, .6))
def ten_years(m, t, u):
    bot = V(-.1 + .3 * sin(t * 2.6), .05, .6)
    top = bot + V(.3, 2.9, -.4)
    mop(m, top, bot)
    actor(m, t, YOU, V(-.9, 0, .5), .15, grab=(P(bot, top, .72), P(bot, top, .9)), arrow=True, expr="smile")
    crowd(m, t, [V(-3.4, 0, -1.6), V(3.2, 0, -1.6), V(4.4, 0, -1.1)], 0, cheer=.2)

# 11  14.8  STRONG walks in from the right, stops at x 1.1 with his face visible
@F.shot(14.8, (view(O + V(.2, 2.0, .3), 10, 0, .6), view(O + V(-.2, 2.0, .3), 10, 0, .6)))
def strong_walks(m, t, u):
    mop(m, V(0, 3.7, .4), V(0, .05, .4)); mtag(m, V(0, 3.7, .4), V(0, .05, .4))
    actor(m, t, YOU, V(-1.0, 0, 1.6), .4, expr="smile")
    go(m, t, STRONG, V(3.6, 0, .5), V(1.1, 0, .5), 14.8, 16.1, 1., yaw=-.7, turn=.35, expr="determined")

# 12  17.2  STRONG takes the handle in both hands, mop still, face surprised
@F.shot(17.2, view(O + V(.25, 2.4, .4), 8.0, 0, .6))
def pulls(m, t, u):
    top, bot = V(0, 3.7, .4), V(0, .05, .4)
    mop(m, top, bot); mtag(m, top, bot)
    actor(m, t, STRONG, V(1.1, 0, .5), -.7, expr="surprised", turn=.35,
          grab=(P(bot, top, .7), P(bot, top, .6)), lean=-.1)

# 13  18.4  "He pulls harder": leans far back, both hands, shaking, sweat, squint
@F.shot(18.4, view(O + V(.25, 2.4, .4), 8.0, 0, .6))
def lean_back(m, t, u):
    top, bot = V(0, 3.7, .4), V(0, .05, .4)
    mop(m, top, bot); mtag(m, top, bot)
    b = actor(m, t, STRONG, V(1.1, 0, .5), -.7, expr="squint", turn=.35,
              grab=(P(bot, top, .78), P(bot, top, .6)), lean=-.45, bob=.03 * sin(t * 30))
    sweat(m, t, b)

# 14  19.7  "Nothing.": lets go, hands on knees, tired puffing face, mop unchanged
@F.shot(19.7, view(O + V(.25, 2.2, .4), 8.0, 0, .6))
def puffing(m, t, u):
    mop(m, V(0, 3.7, .4), V(0, .05, .4)); mtag(m, V(0, 3.7, .4), V(0, .05, .4))
    b = actor(m, t, STRONG, V(1.1, 0, .5), -.7, expr="squint", turn=.35,
              hands=((-.25, 1.05, .25), (.25, 1.05, .25)), lean=.35, bob=.03 * sin(t * 6) ** 2)
    sweat(m, t, b)

# 15  20.7  "The whole gym goes quiet": row of gym people frozen, heads turned to the mop
@F.shot(20.7, (view(O + V(0, 2.1, 0), 14, 0, .6), view(O + V(0, 2.1, 0), 11.5, 0, .6)))
def quiet(m, t, u):
    mop(m, V(0, 3.7, .4), V(0, .05, .4)); mtag(m, V(0, 3.7, .4), V(0, .05, .4))
    for i, (x, z, tn) in enumerate(((-2.1, -1.4, .5), (-.9, -1.9, .4), (1.0, -1.9, -.4), (2.1, -1.4, -.5))):
        actor(m, t, CROWD[i], V(x, 0, z), 0, expr="surprised", turn=tn, hands=((-.35, 2.4, .4), (.35, 2.4, .4)))

# 16  22.3  MOST IMPORTANT: YOU lifts the mop with one arm, whole mop off the floor, STRONG jaw dropped
@F.shot(22.3, view(O + V(.1, 2.2, .3), 12, 0, .6))
def lift(m, t, u):
    L = ease(22.3, 23.0, t)
    bounce = .12 * sin(max(0., t - 23.0) * 9) * sat((t - 23.0) / .2)
    bot = lerp(V(0, .05, .4), V(.3, 1.3, .6), L) + V(0, bounce, 0)
    top = lerp(V(0, 3.7, .4), V(-1.1, 4.9, .3), L) + V(0, bounce, 0)
    mop(m, top, bot); mtag(m, top, bot)
    c = sat((t - 23.2) / .3)
    actor(m, t, YOU, V(-.9, 0, .4), .35, expr="smile", grab=(P(bot, top, .6), None), hands=(None, (.45, 1.1, .1)))
    actor(m, t, STRONG, V(1.1, 0, .5), -.6, expr="surprised", hands=((-.6, 2.0 + .9 * c, .3), (.6, 2.0 + .9 * c, .3)))
    crowd(m, t, [V(.9, 0, -1.7), V(2.2, 0, -1.7)], 0, cheer=c, expr="surprised" if t < 23.2 else "smile")
    stars(m, t, V(0, 4.2, .8), n=10, r=2.4, t0=23.2, dur=.9)

# 17  24.1  Dad walks in carrying a shiny new mop, smiling; YOU on the right looks at him
@F.shot(24.1, view(O + V(-.1, 2.1, .2), 11, 0, .6))
def new_mop(m, t, u):
    a, b = V(-1.9, 0, .6), V(-.6, 0, .6)
    hx = lerp(a, b, U(t, 24.1, 25.3))
    top, bot = hx + V(.35, 3.7, 0), hx + V(.35, .2, 0)
    mop(m, top, bot)
    go(m, t, DAD, a, b, 24.1, 25.3, 1., yaw=.7, expr="smile", grab=(P(bot, top, .45), P(bot, top, .6)))
    actor(m, t, YOU, V(1.2, 0, .4), -.6, expr="smile")

# 18  26.1  twist: 64 KG sign pops in between the two faces on "64"; held to the end
@F.shot(26.1, view(O + V(0, 2.3, .2), 12, 0, .5))
def twist(m, t, u):
    top, bot = V(0, 3.7, .3), V(0, .05, .3)
    mop(m, top, bot)
    if t > 26.7:
        tag(m, V(0, 3.0, .55), 51, 1.3 * ease(26.7, 26.9, t) + .01)
    actor(m, t, DAD, V(-1.3, 0, -.4), .4, expr="smile", grab=(P(bot, top, .6), None))
    actor(m, t, YOU, V(1.3, 0, .2), -.4, expr="surprised", arrow=True)

F.cue(F.w("32"), "clang")
F.cue(F.w("You", 3), "thump")
F.cue(F.w("swing"), "whoosh")
F.cue(17.2, "thump")
F.cue(23.2, "cheer")
F.cue(F.w("64"), "chime")

scene = F.scene(world)
