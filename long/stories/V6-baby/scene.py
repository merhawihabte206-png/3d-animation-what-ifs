import sys; sys.path.insert(0, "stories")
from modern import *
F = MFilm("V6-baby")
B = V(0, 0, 0)                          # the bus
S = V(200, 0, 0)                        # the studio, far to the side
ME = B + V(2.6, 0, 1.4)                 # YOU, in the aisle
ME9 = B + V(2.2, 0, .9)                 # YOU, leaning in to the baby
MUMF = bus_seat(6, B)                   # MUM's feet, on her seat
LAP = MUMF + V(0, 1.5, .4)              # the baby's middle, on MUM's lap
HEAD = LAP + V(.42, .1, .06)            # the baby's head
TY = 1.15                               # table top
SC = S + V(0, 0, -1.0)                  # the SCIENTIST, behind the table
CRATE = S + V(.45, TY + .45, -.1)       # a crate on the table; the German baby sits on it
MIC_H = S + V(.28, 1.32, .7)            # the mic's head, in front of the baby's mouth

def world(m):
    bus(m, B); ledsign(m, B + BSIGN, "MIRA", .55)
    studio(m, S); table(m, S, w=6.6)
F.every(lambda m, t: bus_view(m, t, B))
F.stamp(0, 2.5, "WITH AN ACCENT", "#ffd21f", (.5, .07), .62)

def cam(p, d, yaw=0., h=.1, dx=0.):
    """Face shot: the point p is the face; the picture centre sits a little below it, so the face lands near 40% from the top."""
    return view(V(*p) + V(dx, -.07 * d, 0), d, yaw, h)

def pair(d, yaw=0., y=1.9, h=.1):
    """MUM and the baby together on the seat: her head is in the top part, the baby in the middle."""
    return view(MUMF + V(.2, y, 0), d, yaw, h)

def smile(m, H, s=1.):
    """The happy mouth (from L05): ONE closed curve of three rods, corners up, middle low."""
    Q = [H + V(x, y, z) * s for x, y, z in ((-.12, -.05, .2), (-.06, -.11, .22), (.06, -.11, .22), (.12, -.05, .2))]
    for a, b in zip(Q, Q[1:]): rod(m, a, b, .02, "#251533", ink=0, n=6)

def smile_soft(m, H):
    """Studio babies: a soft thin curve of 5 short pieces, lower on the face, with two pink cheeks."""
    xs = [-.09 + .036 * i for i in range(6)]
    Q = [H + V(x, -.14 - .04 * (1 - (x / .09) ** 2), .19) for x in xs]
    for a, b in zip(Q, Q[1:]): rod(m, a, b, .01, "#251533", ink=0, n=6)
    for d in (-1, 1): ball(m, H + V(d * .14, -.05, .13), .05, "#ff8fb1", ink=0, n=8, k=6)

def face(m, t, p, mood, s=1.):
    """Baby's mouth and tears. p = the baby's middle. mood: smile, open (singing, wide), cry (with tears)."""
    p = V(*p); H = p + V(.42 * s, .1 * s, .06 * s)
    if mood == "cry":
        ball(m, H + V(0, -.1, .21) * s, (.06 * s, .075 * s, .03), "#5a1028", ink=0, n=10, k=6)
        for d in (-1, 1):
            u = (t * 1.3 + (d + 1) / 4) % 1
            ball(m, H + V(-.04 + d * .09, .05 + .6 * u - 1.2 * u * u, .24) * s, .03 * s, "#7fd4ff", ink=.01, n=8, k=6)
    elif mood == "open":
        ball(m, H + V(0, -.1, .21) * s, (.09 * s, .12 * s, .03), "#5a1028", ink=0, n=10, k=6)
    else:
        smile(m, H, s)

def baby_lap(m, t, mood="smile", bob=0., kick=0., dx=0.):
    """The baby in MUM's arms, with one bare foot."""
    p = LAP + up * bob + V(dx, 0, 0)
    baby(m, p, 1.)
    ball(m, p + V(-.55, .12 + kick, .05), .11, "#ffd9b8", ink=.02, n=12, k=8)
    face(m, t, p, mood)
    return p

def mum(m, t, expr="neutral", hands=None, bob=0., turn=0., nod=0.):
    hs = hands or ((-.4, 1.5 + bob, .5), (.4, 1.5 + bob, .5))
    return actor(m, t, MUM, MUMF, 0, hands=hs, expr=expr, turn=turn, nod=nod, seat=1.15)

def baby_front(m, t, x, mood="smile", col="#ffffff", lift=0., hat=None):
    """A baby lying on the table (lift=.9: on the crate), face to us, in a blanket of colour col. It sways. hat: "beret" or "green"."""
    sw = .05 * sin(t * 3.5)
    p = S + V(x + sw, TY + .26 + lift, -.1); ball(m, p, (.32, .26, .5), col); H = p + V(0, .12, .4)
    ball(m, H, .22, "#ffd9b8")
    if hat == "beret":
        ball(m, H + V(0, .2, -.02), (.2, .06, .19), "#2f5fc8", ink=.012, n=14, k=8)
        ball(m, H + V(.03, .27, -.02), .035, "#2f5fc8", ink=.01, n=8, k=6)
    elif hat == "green":
        ball(m, H + V(0, .13, 0), (.23, .13, .23), "#3fae4a", ink=.012, n=14, k=8)
        ball(m, H + V(0, .28, 0), .05, "#ffffff", ink=.01, n=8, k=6)
    for d in (-1, 1): ball(m, H + V(d * .08, .03, .2), .03, "#251533", ink=0, n=8, k=6)
    if mood == "cry": ball(m, H + V(0, -.1, .2), (.06, .075, .03), "#5a1028", ink=0, n=10, k=6)
    else: smile_soft(m, H)

def notes_small(m, t, p, dy=.12, n=3, spread=.12, col=None):
    """Small notes, no taller than .5: they rise (dy > 0) or fall (dy < 0) from p."""
    cols = ["#e8483f", "#2f7fb8", "#49a35c", "#8d63c9", "#e88a1c"]
    for i in range(n):
        u = (t * .5 + i / n) % 1
        note(m, t, V(*p) + V(sin(i * 2.4 + u * 3) * spread, dy * u, .2), .5 * sin(pi * u) + .12, col or cols[i % 5])

def notes_down(m, t, p, n=5, spread=.25, h=1.8):
    """Musical notes that fall from p (the opposite of notes(), which rise)."""
    cols = ["#e8483f", "#2f7fb8", "#49a35c", "#8d63c9", "#e88a1c"]
    for i in range(n):
        u = (t * .55 + i / n) % 1
        note(m, t, V(*p) + V(sin(i * 2.4 + u * 3) * spread * (.4 + u), -u * h, .2), .9 * sin(pi * u) + .15, cols[i % 5])

def confetti_big(m, t, p, t0, n=60, r=3.):
    """confetti() with pieces big enough to see from the far bus camera."""
    u = t - t0
    if u < 0: return
    g = np.random.default_rng(5); cols = ["#ff5252", "#ffd23c", "#49c774", "#4aa8ff", "#e06bff"]
    for i in range(n):
        x, z, v, w = g.uniform(-1, 1), g.uniform(-.6, .6), g.uniform(2.2, 4.6), g.uniform(2, 9)
        q = V(*p) + V(x * r * min(1, u * 1.2 + .2), v * u - 1.6 * u * u + g.uniform(0, 2), z * r)
        if q[1] > .02: m.box(q, (.34, .46, .05), C(cols[i % 5]), 0, rot(w * u) @ tilt(w * u + i))

def confetti_top(m, t, p, t0, n=60, r=1.6):
    """Small confetti that only falls in the top half of the picture (never below y 3.1)."""
    u = t - t0
    if u < 0: return
    g = np.random.default_rng(7); cols = ["#ff5252", "#ffd23c", "#49c774", "#4aa8ff", "#e06bff"]
    for i in range(n):
        x, z, ph, w = g.uniform(-1, 1), g.uniform(-.5, .5), g.uniform(0, 1), g.uniform(2, 9)
        q = V(*p) + V(x * r, 4.6 - 1.5 * ((u * .45 + ph) % 1), z * r * .5)
        m.box(q, (.18, .24, .03), C(cols[i % 5]), 0, rot(w * u) @ tilt(w * u + i))

CLAP_ROW = [(LADY[0], -1.15, "smile"), (BIGGUY, 0., "smile"), (TEEN[0], 1.15, "smile")]
CLAP_CAM = view(B + V(0, 2.3, -.6), 9.8, 0, .3)

# 1. The baby in MUM's arms, big, crying; MUM worried; tears fly, one foot bare.
@F.shot(0, (pair(6.5, 0, 2.0), pair(6.0, 0, 2.0)), "sunny")
def this(m, t, u):
    bo = .08 * abs(sin(t * 7))
    baby_lap(m, t, "cry", bo, kick=.05 * abs(sin(t * 9)))
    mum(m, t, "sad", bob=bo)

# 2. Closer: the mouth wide open, singing; musical notes come out; MUM listens.
@F.shot(F.w("accent"), (pair(5.5, 0), pair(5.2, 0)), "sunny")
def accent(m, t, u):
    baby_lap(m, t, "open", .03 * abs(sin(t * 9)))
    notes(m, t, HEAD + V(.45, -.1, .3), n=4, spread=.1, h=.9)
    mum(m, t, "neutral")
F.cue(F.w("accent"), "pop")

# 3. The SCIENTIST nods, headphones on.
@F.shot(F.w("That's"), (cam(SC + up * 2.6, 6.0, 0, .1), cam(SC + up * 2.6, 5.3, -4, .1)), "sunny")
def thats(m, t, u):
    actor(m, t, SCIENTIST, SC, 0, hands=((-.45, 1.6, .5), (.45, 1.6, .5)), expr="smile", wear=("headphones",), nod=.2 * abs(sin(t * 6)))
F.cue(F.w("That's"), "chime")

# 4. The SCIENTIST holds a mic to a baby on the table.
@F.shot(F.w("Scientists"), (view(S + V(.1, 1.8, 0), 5.0, 0, .1), view(S + V(.1, 1.8, 0), 4.6, 3, .1)), "sunny")
def scientists(m, t, u):
    baby_front(m, t, 0.)
    RW = S + V(.62, 1.85, .25); LW = S + V(-.4, 1.9, -.5)         # the hands: the right holds the mic's handle
    rod(m, RW, MIC_H, .025, "#39445e", .008, 8)
    ball(m, MIC_H, (.09, .12, .09), INKY, ink=.01, n=12, k=8)
    actor(m, t, SCIENTIST, SC, 0, grab=(LW, RW), expr="smile", wear=("headphones",), turn=.2 * sin(t * 1.5))

# 5. FRENCH: a baby in a little blue blanket and a beret; small notes go UP.
@F.shot(F.w("French"), (cam(S + V(-.6, 1.55, .3), 3.6, 0, .1), cam(S + V(-.6, 1.55, .3), 3.0, 0, .1)), "sunny")
def french(m, t, u):
    baby_front(m, t, -.6, "smile", col="#4aa8ff", hat="beret")
    notes_small(m, t, S + V(-.92, 1.8, .4), dy=.12, col="#2f7fb8")

# 6. GERMAN: a baby in a little red blanket and a green hat; small notes go DOWN.
@F.shot(F.w("German"), (cam(S + V(.6, 1.55, .3), 3.6, 0, .1), cam(S + V(.6, 1.55, .3), 3.0, 0, .1)), "sunny")
def german(m, t, u):
    baby_front(m, t, .6, "smile", col="#e8483f", hat="green")
    notes_small(m, t, S + V(.85, 2.0, .4), dy=-.12, col="#e8483f")

# 7. Both, one above the other (GERMAN sits on the crate); notes both ways.
@F.shot(F.w("cry"), (view(S + V(0, 1.75, 0), 5.2, 0, .1), view(S + V(0, 1.75, 0), 4.7, 0, .1)), "sunny")
def cry_both(m, t, u):
    box(m, CRATE, (1.0, .9, 1.0), "#c4803f")
    baby_front(m, t, -.45, "cry", col="#4aa8ff")
    baby_front(m, t, .45, "cry", col="#e8483f", lift=.9)
    cols = ["#e8483f", "#2f7fb8", "#49a35c"]
    for i in range(3):                                           # small notes rise from between the babies ...
        u = (t * .5 + i / 3) % 1
        note(m, t, S + V(-.05 + .1 * sin(i * 2.4 + u * 3), 1.75 + .9 * u, .5), .5 * sin(pi * u) + .12, cols[i])
    for i in range(2):                                           # ... and small ones fall from above the red baby
        u = (t * .6 + i / 2) % 1
        note(m, t, S + V(.2 + .08 * sin(i * 2.4 + u * 3), 2.95 - .6 * u, .5), .45 * sin(pi * u) + .12, cols[i + 1])

# 8. YOU leans in close to the crying baby, hand behind your ear; sparks.
@F.shot(F.w("So"), (view(B + V(2.9, 1.9, 0), 8.5, 8, .2), view(B + V(2.9, 1.9, 0), 8.0, 4, .2)), "sunny")
def so(m, t, u):
    k = ease(F.w("So"), F.w("So") + .6, t)
    b = you(m, t, ME9, .6, expr="smile", turn=.3, lean=.35 * k, hands=((-.5, 1.4, .1), (.42, 2.8, .05)))
    power(m, t, b, k, r=1.1)
    baby_lap(m, t, "cry")
    mum(m, t, "sad")
F.cue(F.w("So"), "whoosh")

# 9. He's: the bubble opens; the SOCK appears in it on SOCK, big enough to fill the bubble.
@F.shot(F.w("He's"), (view(HEAD + V(0, .27, 0), 5.2, 0, .1), view(HEAD + V(0, .27, 0), 4.6, -3, .1)), "sunny")
def bubble_sock(m, t, u):
    a = F.w("He's"); kk = ease(a, a + .3, t); ks = ease(F.w("SOCK"), F.w("SOCK") + .25, t)
    shake = .05 * sin(t * 42) * (t > F.w("SOCK"))
    baby_lap(m, t, "open")
    q = HEAD + V(shake, .95, .15)                              # bubble centre: above the head, same x
    bubble(m, q, "", .4, tail=-1, w=1.3, hh=1.2, k=kk)
    if ks > .02: sock(m, q + V(-.1, -.115, .25) * ks, .7 * ks, eye3, "#4aa8ff")   # sock bbox centred in the bubble, ~60% of its height
F.cue(F.w("He's"), "pop")

# 10. Where: the baby outraged, mouth open and shaking; MUM worried.
@F.shot(F.w("Where"), (pair(5.5, 0), pair(5.2, 0)), "sunny")
def where(m, t, u):
    baby_lap(m, t, "open", dx=.03 * sin(t * 34), kick=.08 * abs(sin(t * 10)))
    mum(m, t, "sad")

# 11. You: bent low under the seat, pulls out the sock, holds it up like a trophy.
@F.shot(F.w("You"), (cam(ME + up * 2.4, 5.6, 6, .1), cam(ME + up * 2.4, 5.0, -4, .1)), "sunny")
def you_sock(m, t, u):
    a = F.w("You"); k = ease(a + .2, a + .9, t)
    b = you(m, t, ME, .1, expr="surprised", lean=.45 * (1 - k), hands=((-.5, 1.4, .1), (lerp(.35, .6, k), lerp(.9, 2.4, k), lerp(.7, .2, k))))
    sock(m, b.hand[1] + V(0, -.15, 0), .5, eye3, "#4aa8ff")
    for j in range(3): stars(m, t, b.hand[1] + up * .35, n=8, r=.8, t0=a + .95 + .6 * j, dur=.8)
F.cue(F.w("You"), "tap")

# 12. He stops: silent, smiling, the sock back on his foot; MUM smiles.
@F.shot(F.w("He", 2), (pair(5.5, 0), pair(5.2, 0)), "sunny")
def he_stops(m, t, u):
    baby_lap(m, t, "smile", bob=.02 * sin(t * 4))
    sock(m, LAP + V(-.45, .1, .15), .32, eye3, "#4aa8ff")
    mum(m, t, "smile")

# 13. Three people clap in a row, smiling, small confetti in the top half.
@F.shot(F.w("The", 2), CLAP_CAM, "sunny")
def clap(m, t, u):
    c = (1 + sin(t * 14)) / 2                                    # hands meet on each clap, in front of each own chest
    for spec, x, ex in CLAP_ROW:
        hs = ((lerp(-.5, -.05, c), 1.7, .6), (lerp(.5, .05, c), 1.7, .6))
        actor(m, t, spec, B + V(x, 0, -.6), 0, s=.85, hands=hs, expr=ex, turn=.1 * sin(t * 2 + x))
    confetti_top(m, t, B + V(0, 0, 1.0), F.w("The", 2) + .05, n=70)
F.cue(F.w("The", 2), "cheer")

# 14. The loop: the picture slides from the claps to MUM and the baby, who opens to cry; the last frame is shot 1's first frame.
@F.shot(F.length - .9, (CLAP_CAM, pair(6.5, 0, 2.0)), "sunny")
def home(m, t, u):
    bo = .08 * abs(sin(t * 7))
    baby_lap(m, t, "cry", bo, kick=.05 * abs(sin(t * 9)))
    mum(m, t, "sad", bob=bo)

scene = F.scene(world)
