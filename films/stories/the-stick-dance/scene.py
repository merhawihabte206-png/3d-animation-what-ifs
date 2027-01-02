import sys; sys.path.insert(0, "stories")
from kit import *
F = Film("the-stick-dance")
O = V(0, 0, 0); P = V(200, 0, 0)                      # garden at O, arena at P
GW = who("Grandma", "#ffdcc0", "#f4f4fa", "#d8373f", "#e9e6f2", "#ff9aa0")   # unmasked: white dress, grey hair, glasses
MASKED = who("Masked", "#ffdcc0", "#f4f4fa", "#d8373f")
HOLD = ((-.42, 1.55, .75), (.42, 1.55, .75))          # both hands on a stick in front of the chest
STEP_H = ((-.42, 1.55, .95), (.42, 1.55, .95))        # stick held forward
CHAMP_H = ((-.3, 1.9, .6), (.8, 2.4, .3))             # champion: sword held out to his side
def world(m): garden(m, O); arena(m, P)

def hold(m, b, L=None):
    """Long stick centred between the two hands of b. Default total length 2.6 x size; L = total length."""
    d = unit(b.hand[1] - b.hand[-1]); c = (b.hand[-1] + b.hand[1]) / 2; h = (1.3 * b.s if L is None else L / 2)
    stick(m, c - d * h, c + d * h)

def side_step(m, t, spec, at, yaw, s, t0, side=(1, 0, 0), **kw):
    """Big side step from t0: body moves to `side` and the stance widens, then comes back."""
    k = ease(t0, t0 + .25, t) - ease(t0 + .55, t0 + .85, t); A = rot(yaw)
    feet = [(A @ V(-.25 - .3 * k, 0, 0), None, A), (A @ V(.25 + .3 * k, 0, 0), None, A)]
    return actor(m, t, spec, V(*at) + V(*side) * .7 * k, yaw, s, hands=STEP_H, feet=feet, **kw)

def swing_a(t, t0, dur=.4):
    """Sword blade angle: up (pi/2) to forward (0) to slightly down (-.6)."""
    return pi / 2 - (pi / 2 + .6) * ease(t0, t0 + dur, t)

def blade(m, hilt, a, L=1.6):
    d = V(-cos(a), sin(a), 0) * L; sword(m, hilt, hilt + d)

# ---------- garden: the hook and the practice ----------
@F.shot(0, (view(O + V(0, 1.9, 0), 11, 0, .6), view(O + V(0, 1.9, 0), 10.5, 6, .6)), light="gold")
def hook(m, t, u):
    hop = .12 * abs(sin(t * 7)); sw = .22 * sin(t * 5)
    y = .75 + .75 * (1 + sin(t * 6))                  # hands go from hip height up to head height, together
    H = ((-.42, y, .75), (.42, y, .75))
    a = actor(m, t, YOU, O + V(-1.05, hop * .62, .4), sw, .62, hands=H, expr="smile", bank=.25 * sin(t * 5), arrow=True); hold(m, a)
    b = actor(m, t, GRANDMA, O + V(.95, hop, 0), sw, hands=H, expr="smile", bank=-.25 * sin(t * 5)); hold(m, b, L=2.0)

@F.shot(F.w("and"), view(O + V(.35, 2.7, 0), 8.5, -12, .3), light="gold")
def gran_talk(m, t, u):
    tr = ease(4.5, 4.9, t); wink = 3.4 < t < 3.7
    hr = (.54 + .45 * tr, 2.5 - .15 * tr, .75)           # right hand by the mouth; after the sword cue it moves out to the side, clear of the eye
    b = actor(m, t, GRANDMA, O, -.3, hands=((-.5, 1.9, .2), hr), turn=.45 * sin(t * 3), expr="blink" if wink else "smile")
    if tr > 0:
        tip = b.hand[1] + unit(V(.28, 1, -.1)) * 1.8 * tr  # stick raised like a sword, out to the side of the face
        stick(m, b.hand[1], tip)
        if 0 < tr < 1: whoosh(m, b.hand[1] + V(-.2, .1, 0), tip)

@F.shot(F.w("You're"), view(O + V(0, 2.1, 0), 9, 15, .4), light="gold")
def proud(m, t, u):
    b = actor(m, t, YOU, O, .15 * sin(t * 2), .62, hands=HOLD, lean=-.08, nod=-.2, expr="smile", arrow=True); hold(m, b)

@F.shot(F.w("Step"), view(O + V(0, 1.5, 0), 6.5, 40, .4), light="gold")
def step(m, t, u):
    b = side_step(m, t, YOU, O + V(-.6, 0, 0), 0, .62, 6.3); hold(m, b)

@F.shot(F.w("Spin"), view(O + V(0, 1.5, 0), 6.5, 0, .4), light="gold")
def spin(m, t, u):
    b = actor(m, t, YOU, O + V(0, 0, 0), 2 * pi * ease(6.9, 7.3, t), .62, hands=HOLD, expr="smile"); hold(m, b)

@F.shot(F.w("Duck"), view(O + V(.6, 1.9, 0), 10.5, -10, .5), light="gold")
def duck(m, t, u):
    k = ease(7.7, 7.95, t) * (1 - ease(8.5, 8.8, t))
    a = actor(m, t, YOU, O + V(-.4, 0, 0), .3, .62, hands=((-.42, 1.2, .9), (.42, 1.2, .9)), lean=.5 * k, bob=-.5 * k, expr="smile"); hold(m, a)
    sw = -.25 - 1.0 * ease(7.8, 8.5, t)              # Grandma's stick sweeps over the head
    g = actor(m, t, GRANDMA, O + V(1.1, 0, 0), sw, hands=((-.45, 2.1, .9), (.45, 2.1, .9)), expr="smile"); hold(m, g)

@F.shot(8.7, (view(O + V(0, 1.9, 0), 9, -30, .6), view(O + V(0, 1.9, 0), 9, 30, .6)), light="gold")
def practice(m, t, u):
    dt = t - 8.7; ph = 2 * pi * (2.5 * dt + 1.5 * dt * dt)   # clashes get faster
    hy = .3 * sin(ph)
    a = actor(m, t, YOU, O + V(-.9, 0, 0), .9, .62, hands=((-.42, 1.6 + hy, .8), (.42, 1.6 - hy, .8)), turn=-.3, expr="smile"); hold(m, a)
    g = actor(m, t, GRANDMA, O + V(.9, 0, 0), -.9, hands=((-.42, 1.6 - hy, .8), (.42, 1.6 + hy, .8)), turn=.3, expr="smile"); hold(m, g)
for k in range(1, 22):                                     # click on every clash, closer and closer
    F.cue(8.7 + (-2.5 + (6.25 + 3 * k) ** .5) / 3, "click")

# ---------- the teen blocks ----------
@F.shot(F.w("By"), view(O + V(0, 2.2, 0), 10, -20, .6), light="gold")
def teen(m, t, u):
    sw = .3 * sin(t * 4)                              # sticks stay low, between the two, below the faces
    a = actor(m, t, YOU, O + V(-.6, 0, 0), .9, .85, hands=((-.45, 1.5, .8), (.45, 1.5, .8)), turn=-.3, expr="blink", arrow=t < 12.5); hold(m, a)
    g = actor(m, t, GRANDMA, O + V(1.2, 0, 0), -.9, hands=((-.45, 1.2 + sw, .9), (.45, 1.2 + sw, .9)), turn=.3, expr="smile"); hold(m, g)

# ---------- arena ----------
@F.shot(F.w("Then"), view(P + V(0, 2.4, 0), 13, 0, 1.2), light="sunny")
def champ_in(m, t, u):
    crowd(m, t, arena_spots(P), cheer=1)
    b = go(m, t, CHAMP, P + V(-1.2, 0, 0), P + V(.2, 0, 0), 13.7, 15.6, yaw=.5, hands=CHAMP_H)
    sword(m, b.hand[1], b.hand[1] + V(0, 1.5, 0))

@F.shot(F.w("and", 2), view(P + V(-.4, 2.2, 0), 12, 10, 1.2), light="sunny")
def beaten(m, t, u):
    crowd(m, t, arena_spots(P), cheer=.6)
    f = P + V(-1.4, 0, .8)
    a = actor(m, t, CROWD[1], f, .25, seat=0., hands=((-.5, 1.0, .5), (.5, 1.0, .5)), expr="squint", lean=-.15)
    stars(m, t, a.top + V(0, .1, 0), n=8, r=.6, t0=t - (t % .8), dur=.8)
    c = actor(m, t, CHAMP, P + V(.2, 0, .4), .3, hands=((-.5, 1.6, .2), CHAMP_H[1]), nod=-.25, expr="smile")
    sword(m, c.hand[1], c.hand[1] + V(0, 1.5, 0))

@F.shot(17.4, view(P + V(0, 2.0, 0), 10, 0, .8), light="sunny")
def strike(m, t, u):
    crowd(m, t, arena_spots(P), cheer=.4)
    c = actor(m, t, CHAMP, P + V(1.2, 0, 0), -.9, hands=CHAMP_H, turn=.3, expr="determined")
    blade(m, c.hand[1], swing_a(t, 17.4))
    y = actor(m, t, YOU, P + V(-1.1, 0, 0), .9, .95, hands=HOLD, turn=-.3, expr="smile"); hold(m, y)
F.cue(17.4, "whoosh")

@F.shot(18.5, view(P + V(0, 2.0, 0), 10, -20, .8), light="sunny")
def step_fight(m, t, u):
    crowd(m, t, arena_spots(P), cheer=.4)
    c = actor(m, t, CHAMP, P + V(1.2, 0, 0), -.9, hands=CHAMP_H, turn=.3, expr="determined")
    blade(m, c.hand[1], swing_a(t, 18.5))
    y = side_step(m, t, YOU, P + V(-1.1, 0, 0), .9, .95, 18.5, side=(0, 0, 1), turn=-.3); hold(m, y)
F.cue(18.6, "whoosh")

@F.shot(19.4, view(P + V(0, 2.2, 0), 10, 30, .8), light="sunny")
def spin_fight(m, t, u):
    crowd(m, t, arena_spots(P), cheer=.4)
    c = actor(m, t, CHAMP, P + V(1.2, 0, 0), -.9, hands=CHAMP_H, turn=.3, expr="determined")
    blade(m, c.hand[1], swing_a(t, 19.5))
    y = actor(m, t, YOU, P + V(-1.1, 0, 0), .9 + 2 * pi * ease(19.4, 19.9, t), .95, hands=HOLD, expr="smile"); hold(m, y)
F.cue(19.6, "whoosh")

@F.shot(20.4, view(P + V(0, 1.9, 0), 10, 0, .8), light="sunny")
def duck_fight(m, t, u):
    crowd(m, t, arena_spots(P), cheer=.4)
    c = actor(m, t, CHAMP, P + V(1.2, 0, 0), -.9, hands=CHAMP_H, turn=.3, expr="determined")
    blade(m, c.hand[1], swing_a(t, 20.5))
    k = ease(20.4, 20.65, t) * (1 - ease(21.2, 21.4, t))
    y = actor(m, t, YOU, P + V(-1.1, 0, 0), .9, .95, hands=((-.42, 1.2, .9), (.42, 1.2, .9)), lean=.5 * k, bob=-.5 * k, turn=-.3, expr="smile"); hold(m, y)
F.cue(20.7, "whoosh")

@F.shot(21.5, view(P + V(0, 3.2, 0), 11, 0, 1.2), light="sunny")
def knock(m, t, u):
    crowd(m, t, arena_spots(P), cheer=.3)
    c = actor(m, t, CHAMP, P + V(1.2, 0, 0), -.9, hands=((-.45, 1.5, .5), (.8, 2.2, .3)), turn=.3, nod=-.35, expr="surprised")
    hit = ease(21.5, 21.9, t) * (1 - ease(21.9, 22.4, t))   # left hand rises to the knock, then drops away from the face
    y = actor(m, t, YOU, P + V(-1.1, 0, 0), .9, .95, hands=((-.42, 1.55 + 1.3 * hit, .75), (.42, 1.55 + .3 * ease(21.5, 21.9, t), .75)),
              turn=-.3, nod=-.35 * ease(21.9, 22.4, t), expr="smile")
    stick(m, y.hand[-1] - V(0, .2, 0), y.hand[1] + V(0, .8, 0) * ease(21.5, 21.9, t))
    if t < 21.9: blade(m, c.hand[1], -.6)
    else:
        v = t - 21.9; spin_a = 10 * v; pos = P + V(-.1, 2.3, .4) + V(-1.2 * v, 4.6 * v - 2.6 * v * v, 0)
        d = V(cos(spin_a), sin(spin_a), 0) * .8; sword(m, pos - d, pos + d)
F.cue(21.9, "clang")

@F.shot(23.3, view(P + V(0, 3.0, 0), 12, 0, 1.2), light="sunny")
def crowd_wild(m, t, u):
    crowd(m, t, arena_spots(P), cheer=1)
    y = actor(m, t, YOU, P + V(0, 0, 1.6), 0, .95, hands=((-.42, 2.9, .1), (.42, 2.9, .1)), expr="smile", arrow=True); hold(m, y)
    confetti(m, t, P + V(0, 6, 0), 23.3, n=60, r=3.)
F.cue(23.3, "cheer")

@F.shot(25.0, view(P + V(0, 2.2, 0), 11.5, 0, 1.2), light="sunny")
def masked_in(m, t, u):
    crowd(m, t, arena_spots(P), cheer=0)
    y = actor(m, t, YOU, P + V(-1.0, 0, 0), .6 * ease(25.0, 25.5, t), .95, hands=HOLD, turn=.2, expr="surprised"); hold(m, y)
    b = go(m, t, MASKED, P + V(1.9, 0, 0), P + V(1.0, 0, 0), 25.0, 25.5, wear=("dress", "mask"), hands=(None, (.42, 1.8, .9)))
    stick(m, b.hand[1] - V(0, 1.0, 0), b.hand[1] + V(0, 1.6, 0))   # staff in his right hand
F.cue(25.0, "tap")

@F.shot(F.w("The", 2), view(P + V(1.0, 3.1, 0), 5.6, 0, .3), light="sunny")
def unmask(m, t, u):
    c = P + V(1.0, 0, 0); lift = ease(27.0, 27.6, t)
    if t < 27.0:
        actor(m, t, MASKED, c, 0, hands=((-.6, 2.2, .2), (.6, 2.2, .2)), wear=("dress", "mask"), expr="determined")
    else:
        b = actor(m, t, GW, c, 0, hands=((-.62, 2.2 + .9 * lift, .3), (.62, 2.2 + .9 * lift, .3)), expr="smile")
        mask_prop(m, b.head + up * .85 * lift + b.H @ V(0, 0, .35 * lift), b.H)
F.cue(27.0, "pop")

@F.shot(F.w("And", 4), view(P + V(0, 2.4, 0), 11.5, 0, .8), light="sunny")
def twist(m, t, u):
    c = P + V(.95, 0, 0)
    nod = .2 + .15 * sin(t * 5)                       # Grandma nods along
    b = actor(m, t, GW, c, -.5, hands=((-.45, 1.6, .2), (.5, 1.5, 1.0)), expr="smile", nod=nod, arrow=True)
    if t >= 29.0:
        mid = (b.hand[-1] + b.hand[1]) / 2
        pancakes(m, mid - up * .15, 1.4)
        stars(m, t, mid + up * 1.6, n=6, r=.5, t0=t - (t % .8), dur=.8)   # a few stars around the pancakes
    jump = .5 * abs(sin(t * 4)) * ease(28.7, 29.0, t)  # jumps for joy
    y = actor(m, t, YOU, P + V(-1.05, 0, .6) + up * jump, .6, .95, hands=((-.45, 1.1, .1), (.45, 1.1, .1)), expr="smile"); hold(m, y)
F.cue(F.w("pancakes"), "chime")

scene = F.scene(world)
