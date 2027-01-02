"""What-if kit: cast, props, rooms, camera and red arrow on top of the animation engine.
Units: an adult is about 3.4 tall. +Y up, characters at yaw 0 face +Z (toward the usual camera). Seconds everywhere."""
import json, sys
from math import atan2, cos, pi, sin, radians
from pathlib import Path
import numpy as np
from engine.core import (Mesh, V, align, cuben, cube, cubei, ease, eye3, lathe, lerp, normals, roll, rot, roundmesh, sat, tilt, unit, up)
from engine.scene import Scene
from engine.camera import Shot
from engine.characters import CharacterSpec, pose, _hair, _material
from engine.animation import steps
from engine.effects import Air

# ---------- colour ----------
def C(h, glow=False):
    h = h.lstrip("#"); r, g, b = (round(int(h[i:i + 2], 16) / 255 * 63) for i in (0, 2, 4))
    return (400000 if glow else 100000) + (r << 12 | g << 6 | b)
INK = 3

# ---------- outlined solids ----------
def box(m, p, size, col, R=eye3, ink=.028):
    p, size = V(*p), V(*size); col = C(col) if isinstance(col, str) else col
    m.box(p, size, col, 0, R)
    if ink: m.box(p, size + 2 * ink, INK, 0, R)
def ball(m, p, r, col, R=eye3, ink=.025, n=22, k=14):
    p = V(*p); r = V(r, r, r) if np.isscalar(r) else V(*r); col = C(col) if isinstance(col, str) else col
    m.ball(p, r, col, 0, R, n, k)
    if ink: m.ball(p, r + ink, INK, 0, R, n, k)
def rod(m, a, b, r, col, ink=.02, n=12):
    a, b = V(*a), V(*b); col = C(col) if isinstance(col, str) else col
    m.rod(a, b, r, col, 0, n)
    if ink:
        d = unit(b - a) * ink; m.rod(a - d, b + d, r + ink, INK, 0, n)
def solid(m, p, r, h, col, R=eye3, ink=.025, n=30, depth=1):
    """Lathe: radii r at heights h."""
    p = V(*p); col = C(col) if isinstance(col, str) else col
    q = lathe(r, h, n); q[:, :, 2] *= depth; nn = normals(q)
    m.add(q @ R.T + p, col, 0, nn @ R.T, q)
    if ink: m.add((q + ink * nn) @ R.T + p, INK, 0, nn @ R.T, q)
def cyl(m, p, r, h, col, R=eye3, ink=.025, n=30):
    solid(m, p, [.001, r, r, .001], [0, .0, h, h], col, R, ink, n)

# ---------- cast ----------
def who(name, skin="#ffd9b0", body="#ffb52e", trim="#27375f", hair="#3a2230", cheek="#ff8d7b", style="plain"):
    return CharacterSpec(name, style, skin, body, trim, hair=hair, cheek=cheek, ratio=1.05, band=(1.0, 1.1))
YOU = who("You")                                             # the hero of every video: yellow top, brown hair
DAD = who("Dad", body="#2f7fb8", trim="#1d2c4c", hair="#2c1b22")
MOM = who("Mom", body="#e2557b", trim="#ffe3c2", hair="#8a3b22")
GRANDMA = who("Grandma", "#ffdcc0", "#8d63c9", "#f7e6ff", "#e9e6f2", "#ff9aa0")
GRANDPA = who("Grandpa", "#ffd2a8", "#4f9a57", "#6b4326", "#f3f1ee", "#ff8d7b")
STRONG = who("Strong", "#f3b98a", "#d8373f", "#2a2533", "#1f1620")
CHAMP = who("Champ", "#ffd0a6", "#f4f4fa", "#b9c3d8", "#d9a441")
SARGE = who("Sarge", "#e9b48a", "#56703f", "#2f3d25", "#2c2320")
CROWD = [who("c0", "#ffd9b0", "#38a08d", "#ffe9c4", "#2f2130"), who("c1", "#c98d62", "#e8703a", "#fff0d0", "#20151c"),
         who("c2", "#8f5b3f", "#5a7be0", "#f7e6a0", "#170f16"), who("c3", "#ffe0c8", "#d85f9c", "#fff4e0", "#b5602c"),
         who("c4", "#f0c090", "#7fae3f", "#2b3a55", "#553322")]
LOOK = {"You": ("hair", "tuft"), "Dad": ("hair", "stache"), "Mom": ("hair", "bob", "bow", "dress"),
        "Grandma": ("hair", "bun", "glasses", "pearls", "dress"), "Grandpa": ("cap", "beard"),
        "Strong": ("headband", "muscle"), "Champ": ("hair", "tuft"), "Sarge": ("helmet",),
        "c0": ("hair",), "c1": ("hair", "bob"), "c2": ("hair",), "c3": ("hair", "bun"), "c4": ("hair", "tuft")}

def _wear(m, names, head, H, hip, B, spec, slot, t):
    h = lambda x, y, z: head + H @ V(x, y, z)
    b = lambda x, y, z: hip + B @ V(x, y, z)
    hair = C(spec.hair)
    for a in names:
        if a == "hair": _hair(m, head, H, 16, slot)
        elif a == "tuft":
            for d in (-1, 1): m.ball(h(d * .17 + .05, .4 - .03 * d, .2), (.27, .13, .21), 6, slot, H @ roll(-d * .4), 26, 14)
        elif a == "bun":
            ball(m, h(0, .56, -.1), (.25, .22, .25), hair, H)
        elif a == "bob":
            for d in (-1, 1): ball(m, h(d * .47, -.1, -.1), (.16, .36, .26), hair, H @ roll(d * .16))
            ball(m, h(0, -.05, -.34), (.42, .42, .22), hair, H)
        elif a == "bow":
            for d in (-1, 1): ball(m, h(.28 + d * .12, .47, .16), (.13, .09, .06), "#ffd44a", H @ roll(d * .5))
        elif a == "glasses":
            for d in (-1, 1):
                A = np.linspace(0, 2 * pi, 15)
                for i in range(14):
                    p, q = (h(d * .15 + .13 * cos(A[j]), -.02 + .13 * sin(A[j]), .52 - .05 * abs(d * .15 + .13 * cos(A[j]))) for j in (i, i + 1))
                    m.rod(p, q, .016, C("#c0392b"), 0, 6)
            m.rod(h(-.03, .0, .53), h(.03, .0, .53), .015, C("#c0392b"), 0, 6)
        elif a == "stache":
            for d in (-1, 1): ball(m, h(d * .09, -.115, .5), (.11, .045, .05), hair, H @ roll(-d * .3), .014)
        elif a == "beard":
            ball(m, h(0, -.42, .26), (.33, .3, .25), hair, H)
            for d in (-1, 1):
                ball(m, h(d * .1, -.12, .49), (.12, .05, .06), hair, H @ roll(-d * .3), .014)
                ball(m, h(d * .42, -.2, .14), (.12, .26, .18), hair, H)
        elif a == "cap":
            solid(m, h(0, 0, 0), [.01, .53, .53, .46, .3, .01], [.2, .2, .3, .42, .5, .53], "#8a5a34", H)
            ball(m, h(0, .24, .42), (.34, .05, .26), "#6f4526", H)
        elif a == "headband":
            solid(m, h(0, 0, 0), [.45, .5, .49, .43], [.2, .2, .32, .32], "#ffffff", H)
        elif a == "helmet":
            solid(m, h(0, 0, 0), [.55, .61, .6, .53, .38, .2, .01], [.08, .08, .2, .4, .55, .63, .655], "#4c6b39", H)
        elif a == "mask":   # fencing mask: hides the whole face
            ball(m, h(0, .0, .03), (.57, .57, .57), "#2b3245", H, .03, 30, 20)
            for i in range(-4, 5):
                w = .53 * (1 - (i / 5.2) ** 2) ** .5
                m.box(h(0, i * .1, .0) + H @ V(0, 0, .57 * (1 - (i * .1 / .57) ** 2) ** .5), (w * 1.1, .014, .03), C("#aeb9d2"), 0, H)
                m.box(h(i * .1, 0, 0) + H @ V(0, 0, .575 * (1 - (i * .1 / .57) ** 2) ** .5), (.014, w * 1.1, .03), C("#aeb9d2"), 0, H)
        elif a == "pearls":
            for i in range(9):
                q = (i / 8 - .5) * 2.3; m.ball(b(.29 * sin(q), 1.02 - .1 * cos(q), .26 * cos(q)), .042, C("#fff6e6"), 0, B, 8, 6)
        elif a == "dress":
            solid(m, b(0, 0, 0), [.05, .66, .67, .5, .37], [-.5, -.5, -.44, .0, .5], spec.body, B, .028, 34, .88)
            solid(m, b(0, 0, 0), [.66, .685, .67], [-.5, -.45, -.36], spec.clothes, B, 0, 34, .88)
        elif a == "gi":     # training belt + collar
            solid(m, b(0, 0, 0), [.385, .4, .4, .385], [.3, .3, .42, .42], "#1f2233", B, .012, 34, .86)
        elif a == "leotard":
            solid(m, b(0, 0, 0), [.36, .385, .37], [.55, .62, .69], "#ffd44a", B, 0, 34, .86)
        elif a == "muscle":
            for d in (-1, 1): ball(m, b(d * .36, .86, .02), (.21, .19, .19), spec.skin, B)
        elif a == "pack":   # huge army backpack
            box(m, b(0, .62, -.72), (1.0, 1.35, .8), "#5d7440", B); box(m, b(0, 1.42, -.7), (1.1, .34, .5), "#8a6b3d", B)
            box(m, b(0, .45, -1.18), (.62, .5, .2), "#4b5f33", B)
        elif a == "medal":
            m.ball(b(0, .62, .36), (.11, .11, .03), 48, 0, B); m.rod(b(-.16, 1.0, .3), b(0, .7, .35), .02, C("#d8373f")); m.rod(b(.16, 1.0, .3), b(0, .7, .35), .02, C("#d8373f"))
        else: raise ValueError(a)

class Body:
    """What actor() returns, in world space: .head, .H (head axes), .hand[-1|1], .hip, .top (just above the head)."""

def actor(m, t, spec, at, yaw=0, s=1., hands=None, grab=None, feet=None, expr=None, wear=(), drop=(), arrow=False,
          R=None, pivot=(0, 1.9, 0), id=None, seat=None, **kw):
    """Draw one character standing at world `at`.
    hands=((x,y,z)|None,(x,y,z)|None): body space, left(-x) then right(+x); y up from the ground, z in front; shoulders are at y 2.2, x +-.33.
    grab=(world|None, world|None): the same two hands in WORLD space (use it to hold a prop). s = size (.62 child, .85 teen, 1 adult).
    seat=y: sit on a seat whose top is at world height y (feet on `at`'s ground). R,pivot: turn the whole body (flips).
    other: turn (head yaw), nod (+ looks down), lean (+ forward), bank, bob."""
    at, A = V(*at), rot(yaw); sub = Mesh(); sub.materials = m.materials
    base = at.copy(); hh = [None, None]
    if seat is not None:
        base[1] = seat - 1.3 * s
        if feet is None: feet = [(A @ V(.2 * d, (at[1] - base[1]) / s, .78), None, A) for d in (-1, 1)]
    for i in (0, 1):
        if hands is not None and hands[i] is not None: hh[i] = A @ V(*hands[i])
        if grab is not None and grab[i] is not None: hh[i] = (V(*grab[i]) - base) / s
    piv = A @ V(*pivot); eye = (V(*m.eye) - base) / s; sub.eye = eye if R is None else (eye - piv) @ R + piv
    if expr is None: expr = "smile"
    if expr in ("smile", "neutral", "determined") and (t * .37 + hash(spec.name) % 97 * .013 + (id is not None) * .21) % 1 < .045: expr = "blink"
    head, H = pose(sub, t, spec, V(0, 0, 0), yaw, feet=feet, hands=hh, expression=expr, id=id or spec.name, **kw)
    B = A @ roll(kw.get("bank", 0)) @ tilt(kw.get("lean", 0)); hip = head - B @ V(0, 1.49, .082)
    _, slot = _material(sub, spec, expr)
    _wear(sub, [w for w in (*LOOK.get(spec.name, ()), *wear) if w not in drop], head, H, hip, B, spec, slot, t)
    def out(p):
        p = np.asarray(p, float)
        if R is not None: p = (p - piv) @ R.T + piv
        return p * s + base
    for v in sub.v:
        v = v.copy(); v[:, :3] = out(v[:, :3])
        if R is not None: v[:, 3:6] = v[:, 3:6] @ R.T
        m.v.append(v)
    m.i += [i + m.count for i in sub.i]; m.count += sub.count
    m.soles += [(out(a), out(b)) for a, b in sub.soles]
    if R is None and seat is None: m.contacts += [(n, d, k, out(a), out(b)) for n, d, k, a, b in sub.contacts]
    q = Body(); q.head = out(head); q.H = H if R is None else R @ H; q.hip = out(hip); q.s = s; q.B = B
    q.hand = {-1: out(hh[0]) if hh[0] is not None else out(hip + B @ V(-.5, .06, .1)), 1: out(hh[1]) if hh[1] is not None else out(hip + B @ V(.5, .06, .1))}
    q.top = q.head + up * .62 * s
    if arrow: red_arrow(m, t, q.top + up * .22, 1. if arrow is True else arrow)
    return q

def go(m, t, spec, a, b, t0, t1, s=1., run=False, yaw=None, hands=None, ground=None, stride=None, **kw):
    """Walk (or run) from world a to b between times t0 and t1 with planted feet, then stand. ground(x,z)->y for slopes and stairs."""
    a, b = V(*a), V(*b); d = b - a; L = np.linalg.norm(d[[0, 2]]); face = atan2(d[0], d[2]); yaw = face if yaw is None else yaw
    n = max(1, round(L / ((1.0 if run else .8) * s if stride is None else stride))); u = sat((t - t0) / (t1 - t0)); ph = u * n; A = rot(face)
    g = ground or (lambda x, z: a[1] + d[1] * sat(((x - a[0]) * d[0] + (z - a[2]) * d[2]) / max(L * L, 1e-6)))
    here = a + d * u; here[1] = g(here[0], here[2]) if ground is None else lerp(g(*(a + d * max(0, u - .5 / n))[[0, 2]]), g(*(a + d * min(1, u + .5 / n))[[0, 2]]), .5)
    def at(j, e):
        p = a + d * (j + .5) / n + A @ V(.17 * e * s, 0, 0); p[1] = g(p[0], p[2]); return (p - here) / s
    feet = steps(ph, at, contact=.69 if run else 1.)
    feet = [(f[0], f[1], A) for f in feet]
    if t > t1 or t < t0:
        w = ease(t1, t1 + .25, t) if t > t1 else 1.
        feet = [(lerp(f[0], rot(yaw) @ V(.194 * e, 0, .056 * e), w), 900 + (t > t1) if w >= 1 else None, rot(yaw) if w > .5 else A) for f, e in zip(feet, (-1, 1))]
    sw = cos(ph * pi) * (1 if 0 < u < 1 else 0)
    if hands is None: hands = [None, None]
    dflt = [(.476 * e, 1.52 + .3 * run + .13 * sw ** 2, .12 + e * sw * (.62 if run else .48)) for e in (-1, 1)]
    if 0 < u < 1: hands = [h if h is not None else k for h, k in zip(hands, dflt)]
    mv = 1 if 0 < u < 1 else 0
    kw.setdefault("lean", (.2 if run else .045) * mv); kw.setdefault("bank", .054 * sw)
    return actor(m, t, spec, here, yaw, s, hands=hands, feet=feet, bob=(.14 if run else .07) * sin(ph * pi) ** 2, **kw)

def crowd(m, t, spots, yaw=0, cheer=0, look=0, s=1., expr="smile", seed=0):
    """spots: list of (x,y,z). cheer 0..1 raises arms and hops."""
    for i, p in enumerate(spots):
        j = i + seed; hop = cheer * abs(sin(t * 7 + j * 1.7)) * .22
        hs = tuple((e * (.62 + .1 * sin(t * 9 + j)), 1.5 + cheer * (1.45 + .2 * sin(t * 11 + j + e)), .25) for e in (-1, 1))
        actor(m, t + j * .3, CROWD[j % 5], V(*p) + up * hop, yaw + .12 * sin(j * 2.1), s * (.94 + .1 * ((j * 7) % 5) / 5), hands=hs, expr=expr, turn=look, id=f"crowd{j}")

# ---------- the red arrow ----------
def red_arrow(m, t, tip, s=1.):
    """Big red arrow pointing down at `tip`; bounces."""
    p = V(*tip) + up * (.1 + .12 * abs(sin(t * 5.2))) * s; red = C("#ff2020", True)
    solid(m, p, [.001, .4 * s, .4 * s, .001], [0, .5 * s, .52 * s, .52 * s], red, eye3, .05 * s, 24)
    cyl(m, p + up * .5 * s, .17 * s, .62 * s, red, eye3, .05 * s, 20)

# ---------- small effects ----------
def sweat(m, t, b):
    for i in range(3):
        u = (t * 1.6 + i / 3) % 1; d = -1 if i % 2 else 1
        ball(m, b.head + V(d * (.5 + .35 * u), .35 + .5 * u - .9 * u * u, .25) * b.s, V(.05, .08, .05) * b.s * (1.2 - u), "#7fd4ff", ink=.012, n=10, k=8)
def stars(m, t, p, n=8, r=1., t0=0, dur=.8, col="#ffd23c"):
    u = (t - t0) / dur
    if 0 <= u < 1:
        for i in range(n):
            a = i * 2 * pi / n + .3; q = V(*p) + V(cos(a), sin(a), .15) * r * ease(0, 1, u) ** .6; w = .13 * (1 - u) + .02
            for k in (0, pi / 4): m.box(q, (w, w, .03), C(col, True), 0, roll(k + t))
def confetti(m, t, p, t0, n=60, r=3.):
    u = t - t0
    if u < 0: return
    g = np.random.default_rng(5); cols = ["#ff5252", "#ffd23c", "#49c774", "#4aa8ff", "#e06bff"]
    for i in range(n):
        x, z, v, w = g.uniform(-1, 1), g.uniform(-.6, .6), g.uniform(2.2, 4.6), g.uniform(2, 9)
        q = V(*p) + V(x * r * min(1, u * 1.2 + .2), v * u - 1.6 * u * u + g.uniform(0, 2), z * r)
        if q[1] > .02: m.box(q, (.1, .14, .015), C(cols[i % 5]), 0, rot(w * u) @ tilt(w * u + i))
def note(m, t, p, s=1., col="#27375f"):
    p = V(*p); ball(m, p, (.13 * s, .1 * s, .06 * s), col, roll(.4), .015); rod(m, p + V(.11 * s, .02, 0), p + V(.11 * s, .55 * s, 0), .022 * s, col, .012)
    box(m, p + V(.2 * s, .5 * s, 0), (.2 * s, .09 * s, .03), col, roll(-.5), .012)
def notes(m, t, p, n=5, spread=1.4, h=2.2):
    cols = ["#e8483f", "#2f7fb8", "#49a35c", "#8d63c9", "#e88a1c"]
    for i in range(n):
        u = (t * .55 + i / n) % 1; note(m, t, V(*p) + V(sin(i * 2.4 + u * 3) * spread * (.4 + u), u * h, .2), .9 * sin(pi * u) + .15, cols[i % 5])
def whoosh(m, a, b, w=.03, col="#ffffff"):
    m.rod(V(*a), V(*b), w, C(col, True), 0, 6)

def swing(m, t, spec, o, ang, x=0., **kw):
    """Character holding both parallel bars of bars(o) at bar position x, body swinging by `ang` radians (0 = upright support, +-1.2 = big swing, pi = handstand). Side view for a camera at +Z."""
    return actor(m, t, spec, V(*o) + V(x, 3.2 - 1.75, 0), pi / 2, 1., R=roll(ang), pivot=(0, 1.75, 0), hands=((-.57, 1.78, 0), (.57, 1.78, 0)), feet=[(rot(pi / 2) @ V(.12 * d, .02, .05), None, rot(pi / 2)) for d in (-1, 1)], **kw)
def flip(m, t, spec, a, b, h, u, turns=1, yaw=pi / 2, s=1., **kw):
    """Somersault through the air from a to b (ground points under the feet), peak height h, u=0..1. Lands upright at b."""
    p = lerp(V(*a), V(*b), u) + up * 4 * h * u * (1 - u); tuck = sin(pi * u) * .55; A = rot(yaw)
    return actor(m, t, spec, p, yaw, s, R=roll(-2 * pi * turns * ease(0, 1, u)), pivot=(0, 1.7, 0), hands=((-.5, 1.5 + (1 - sin(pi * u)) * 1.6, .5), (.5, 1.5 + (1 - sin(pi * u)) * 1.6, .5)), feet=[(A @ V(.17 * d, tuck, .7 * tuck), None, A) for d in (-1, 1)], **kw)
def fall_back(m, t, spec, p, yaw, u, s=1., **kw):
    """Topple over backwards onto the back; u 0 standing, 1 lying."""
    k = ease(0, 1, u) ** 2; ax = rot(yaw) @ tilt(-1.45 * k) @ rot(yaw).T
    return actor(m, t, spec, V(*p) + up * .38 * k * s, yaw, s, R=ax, pivot=(0, 0, 0), hands=((-.8, 2.2 + .8 * k, .3), (.8, 2.2 + .8 * k, .3)), **kw)
def mask_prop(m, p, H=eye3):
    """The fencing mask on its own, centred at p (e.g. being lifted off)."""
    _wear(m, ["mask"], V(*p), H, V(*p), H, YOU, 0, 0)
def question(m, p, s=1., col="#ffffff"):
    p = V(*p); a = np.linspace(pi * 1.05, -pi * .32, 12); q = [p + V(.25 * cos(x), .25 * sin(x) + .14, 0) * s for x in a] + [p + V(.0, -.2, 0) * s, p + V(0, -.34, 0) * s]
    for i in range(len(q) - 1): rod(m, q[i], q[i + 1], .065 * s, col, .035)
    ball(m, p + V(0, -.58, 0) * s, .085 * s, col, ink=.035)

# ---------- props (all return nothing; positions are world) ----------
def mop(m, top, bot, label=False, s=1.):
    """Mop from handle end `top` to head `bot`. label=50 or 51 hangs that film sign (signs=("", "32 KG", "64 KG")) on the handle."""
    top, bot = V(*top), V(*bot); d = unit(top - bot); R = align(d)
    rod(m, bot + d * .2 * s, top, .055 * s, "#c98a4a"); ball(m, top, .075 * s, "#d8373f")
    solid(m, bot + d * .12 * s, [.06 * s, .24 * s, .26 * s, .1 * s], [-.0, .02 * s, .14 * s, .26 * s], "#5b6b86", R)
    for i in range(14):
        a = i * 2 * pi / 14; e = V(cos(a), 0, sin(a))
        q = bot + d * .12 * s + R @ (e * .18 * s); z = V(bot[0], max(bot[1] - .0, .0), bot[2]) + V(e[0] * .42 * s, .05 * s, e[2] * .42 * s)
        rod(m, q, z, .055 * s, "#f3efe2" if i % 2 else "#dcd5c0", .012, 7)
    if label: tag(m, lerp(bot, top, .5) + V(0, 0, .16 * s), label, 1.25 * s)
def tag(m, p, k, w=1.3, R=eye3):
    """Sign board: k=50 shows signs[1] on red, k=51 shows signs[2] on brown. Faces +Z."""
    p = V(*p); m.box(p, (w, w * .42, .06), k, 0, R); m.box(p - R @ V(0, 0, .012), (w + .1, w * .42 + .1, .07), C("#fff6e0"), 0, R); m.box(p - R @ V(0, 0, .02), (w + .17, w * .42 + .17, .08), C("#241528"), 0, R)
def bucket(m, p, s=1.):
    solid(m, p, [.01, .34 * s, .46 * s, .43 * s, .4 * s], [0, 0, .62 * s, .62 * s, .5 * s], "#f2c230"); cyl(m, V(*p) + up * .46 * s, .4 * s, .04, "#8fd3ee", ink=0)
def stick(m, a, b, r=.045): rod(m, a, b, r, "#a8683a")
def sword(m, hilt, tip):
    hilt, tip = V(*hilt), V(*tip); d = unit(tip - hilt); rod(m, hilt - d * .16, hilt + d * .1, .05, "#7a2f2a"); ball(m, hilt + d * .14, (.17, .05, .17), "#ffcf4a", align(d)); rod(m, hilt + d * .16, tip, .028, "#e6eefc", .014)
def potato(m, p, r=.17): ball(m, p, (r * 1.2, r * .85, r), "#c99655", rot(p[0] * 9), .016, 12, 9)
def basket(m, p, r=.5, h=.75, R=eye3, fill=9):
    """Woven back basket; p = its bottom centre."""
    p = V(*p); solid(m, p, [.01, r * .72, r * .8, r * .95, r * 1.05, r * .96, r * .9], [0, 0, h * .3, h * .7, h, h, h * .8], "#c98b45", R)
    for j in range(1, 5): solid(m, p, [r * (.74 + .07 * j), r * (.8 + .07 * j), r * (.74 + .07 * j)], [h * (.2 * j - .03), h * .2 * j, h * (.2 * j + .03)], "#8f5a28", R, 0)
    for i in range(fill):
        a = i * 2.4; q = r * .6 * ((i % 4) / 4 + .1); potato(m, p + R @ V(q * cos(a), h * (.98 + .12 * (i % 3)), q * sin(a)), .17 * r / .5)
def worn_basket(m, b, size=1., fill=9):
    """Basket on the back of Body b (from actor/go). size 1 = normal, 2 = huge."""
    s = b.s * size; c = b.hip + b.B @ V(0, .25 * b.s, -.42 * b.s - .45 * s); basket(m, c, .5 * s, .85 * s, b.B, fill)
    for d in (-1, 1):
        q = [b.hip + b.B @ (V(*k) * b.s) for k in ((d * .27, .1, -.3), (d * .3, .1, .27), (d * .27, .95, .3), (d * .26, 1.06, -.1), (d * .27, .9, -.4))]
        for i in range(1, 4): rod(m, q[i], q[i + 1], .045 * b.s, "#7a4a22", .01, 8)
def gymbag(m, p, s=1., k=None, R=eye3):
    """Duffel bag centred at p; k=50/51 prints that film sign on its side."""
    p = V(*p); solid(m, p - R @ V(.75 * s, 0, 0), [.01, .36 * s, .42 * s, .42 * s, .36 * s, .01], [0, 0, .1 * s, 1.4 * s, 1.5 * s, 1.5 * s], "#d8373f", R @ roll(-pi / 2))
    for d in (-1, 1): rod(m, p + R @ V(d * .32 * s, .38 * s, 0), p + R @ V(d * .2 * s, .74 * s, 0), .04 * s, "#241d30", .01)
    rod(m, p + R @ V(-.22 * s, .74 * s, 0), p + R @ V(.22 * s, .74 * s, 0), .05 * s, "#241d30", .01)
    if k: tag(m, p + R @ V(0, 0, .46 * s), k, 1. * s, R)
def handbag(m, p, s=1., R=eye3):
    p = V(*p); box(m, p, (.62 * s, .44 * s, .26 * s), "#b8324a", R); box(m, p + R @ V(0, .1 * s, .14 * s), (.64 * s, .2 * s, .05 * s), "#8f2438", R, .01); ball(m, p + R @ V(0, .02 * s, .18 * s), .05 * s, "#ffcf4a", R, .01, 10, 8)
    q = [(-.2, .22), (-.16, .46), (0, .54), (.16, .46), (.2, .22)]
    for a, b in zip(q, q[1:]): rod(m, p + R @ V(a[0] * s, a[1] * s, 0), p + R @ V(b[0] * s, b[1] * s, 0), .03 * s, "#8f2438", .012, 8)
def dumbbell(m, p, s=1., R=eye3):
    p = V(*p); rod(m, p - R @ V(.3 * s, 0, 0), p + R @ V(.3 * s, 0, 0), .05 * s, "#c9d1de")
    for d in (-1, 1): cyl(m, p + R @ V(d * .3 * s - .09 * s, 0, 0), .21 * s, .18 * s, "#2a2c3e", R @ roll(-pi / 2))
def barbell(m, p, plates=3, R=eye3):
    p = V(*p); rod(m, p - R @ V(1.7, 0, 0), p + R @ V(1.7, 0, 0), .05, "#c9d1de"); cols = ["#d8373f", "#2f7fb8", "#f2c230"]
    for d in (-1, 1):
        for i in range(plates): cyl(m, p + R @ V(d * (1.05 + .16 * i) - .07, 0, 0), .52 - .07 * i, .14, cols[i % 3], R @ roll(-pi / 2))
def pancakes(m, p, s=1.):
    p = V(*p); solid(m, p, [.01, .3 * s, .56 * s, .54 * s, .01], [0, 0, .09 * s, .1 * s, .06 * s], "#f4f7ff")
    for i in range(5): solid(m, p + V(.02 * sin(i * 3), (.09 + .1 * i) * s, 0), [.01, .38 * s, .42 * s, .38 * s, .01], [0, 0, .05 * s, .1 * s, .1 * s], "#e2a04c" if i % 2 else "#d98f3a", ink=.014)
    solid(m, p, [.01, .3 * s, .33 * s, .2 * s, .01], [.58 * s, .58 * s, .6 * s, .64 * s, .64 * s], "#8a3f12", ink=0); box(m, p + up * .68 * s, (.16 * s, .09 * s, .16 * s), "#ffe57a", rot(.5), .012)
def table(m, p, w=3.4, d=1.6, h=1.15, col="#c4803f"):
    p = V(*p); box(m, p + up * h, (w, .16, d), col)
    for x in (-1, 1):
        for z in (-1, 1): box(m, p + V(x * (w / 2 - .18), h / 2 - .04, z * (d / 2 - .18)), (.16, h - .1, .16), "#9a5f2c")
def chair(m, p, yaw=0, h=.95, col="#3f8f8a"):
    p, R = V(*p), rot(yaw); box(m, p + up * h, (.95, .12, .85), col, R); box(m, p + R @ V(0, h + .75, -.4), (.95, .95, .1), col, R)
    for x in (-1, 1):
        for z in (-1, 1): rod(m, p + R @ V(x * .38, 0, z * .34), p + R @ V(x * .38, h, z * .34), .045, "#6f4526")
def tape_keys(m, p, n=9, w=2.4, y=1.24, d=.75, shown=99):
    """Paper-tape piano keys on a table whose centre is p."""
    p = V(*p); a = w / n
    for i in range(min(n, shown)): m.box(p + V((i - (n - 1) / 2) * a, y, 0), (a * .9, .02, d), C("#ffffff"))
    for i in range(n - 1 if shown > n else 0):
        if i % 7 not in (2, 6): m.box(p + V((i - (n - 2) / 2) * a, y + .015, -d * .2), (a * .55, .03, d * .58), C("#1f1a28"))
def piano(m, p, yaw=0, press=()):
    """Upright piano, keys facing local +Z at height 1.62, z +.62; body 4 wide, 3 tall. The player sits at local z +1.55 facing -Z (yaw+pi). press = pressed key numbers 0..20."""
    p, R = V(*p), rot(yaw); q = lambda x, y, z: p + R @ V(x, y, z)
    box(m, q(0, 1.5, -.1), (4.0, 3.0, .8), "#7a2e24", R); box(m, q(0, 3.06, -.08), (4.2, .14, 1.0), "#5d1f1a", R); box(m, q(0, 1.42, .6), (4.0, .22, .9), "#5d1f1a", R)
    for d in (-1, 1): box(m, q(d * 1.9, .72, .85), (.2, 1.4, .24), "#5d1f1a", R); box(m, q(d * 1.92, 1.62, .6), (.18, .28, .86), "#7a2e24", R)
    for d in (-1, 1): box(m, q(d * 1.1, 2.35, .32), (1.2, .85, .06), "#8f3a2c", R, .015)
    for i in range(21): m.box(q((i - 10) * .172, 1.58 - (.05 if i in press else 0), .62), (.16, .08, .74), C("#fffdf4"), 0, R)
    for i in range(20):
        if i % 7 not in (2, 6): m.box(q((i - 9.5) * .172, 1.66, .46), (.095, .1, .44), C("#1b1622"), 0, R)
def bench(m, p, yaw=0, w=2.2, h=1.0, col="#6f4526"):
    p, R = V(*p), rot(yaw); box(m, p + up * h, (w, .16, .7), col, R)
    for d in (-1, 1): box(m, p + R @ V(d * (w / 2 - .2), h / 2, 0), (.14, h, .5), "#4d2f1a", R)
def bars(m, p, L=5., h=3.2, gap=1.15):
    """Parallel bars running along X; bar tops at height h, z = +-gap/2."""
    p = V(*p)
    for z in (-gap / 2, gap / 2):
        rod(m, p + V(-L / 2, h, z), p + V(L / 2, h, z), .07, "#e9b36a")
        for x in (-L * .33, L * .33): rod(m, p + V(x, 0, z), p + V(x, h, z), .075, "#8b97ad")
    for x in (-L * .33, L * .33): box(m, p + V(x, .08, 0), (.4, .16, gap + 1.1), "#3a4763")
    box(m, p + V(0, .06, 0), (L + 3.4, .12, 3.4), "#2f7fb8")
def flag(m, t, p, h=4., col="#e8483f"):
    p = V(*p); rod(m, p, p + up * h, .06, "#f3efe2"); a = np.linspace(0, 1, 12); z = .16 * np.sin(a * 7 - t * 8) * a
    q = np.stack([np.stack([p[0] + a * 1.7, p[1] + h - .1 - 1.05 * k - .05 * a, p[2] + z], 1) for k in (0, 1)], 1); m.add(q, C(col), closed=False); m.add(q[:, ::-1], C(col), closed=False)
def trophy(m, p, s=1.): solid(m, p, [.01, .3 * s, .3 * s, .08 * s, .07 * s, .3 * s, .38 * s, .36 * s], [0, 0, .14 * s, .2 * s, .42 * s, .6 * s, 1.0 * s, 1.0 * s], 48)

# ---------- scenery ----------
def ground(m, col="#7fbf5a", o=(0, 0, 0), size=60, h=None, n=60):
    x, z = np.meshgrid(np.linspace(-size, size, n) + o[0], np.linspace(-size, size, n) + o[2]); y = (np.vectorize(h)(x, z) if h else 0 * x) + o[1]
    q = np.stack([x, y, z], 2); m.add(q, C(col), n=-normals(q, False))
def tree(m, p, h=4., col="#4f9f4a", trunk="#7a4a2a"):
    p = V(*p); rod(m, p, p + up * h * .5, .09 * h * .5, trunk)
    for a, b, r in ((0, .62, .27), (-.17, .52, .2), (.18, .55, .21), (.02, .82, .19)): ball(m, p + V(a * h, b * h, .04 * h * (a > 0)), r * h, col, ink=.04, n=16, k=10)
def fir(m, p, h=5., col="#2f7d57"):
    p = V(*p); rod(m, p, p + up * h * .3, .04 * h, "#6b4326")
    for j in range(4): solid(m, p + up * h * (.16 + .2 * j), [.01, h * (.25 - .05 * j), h * (.24 - .05 * j), .01], [0, 0, .03 * h, h * .3], col, ink=.035, n=12)
def rock(m, p, r=1., col="#8d93a8"): ball(m, p, (r * 1.2, r * .75, r), col, rot(p[0] * 3), .035, 9, 7)
def cloud(m, p, s=1.):
    for x, y, r in ((0, 0, 1), (-1, -.15, .7), (1.05, -.12, .75), (.45, .4, .7)): m.ball(V(*p) + V(x, y, 0) * s, V(r, r * .7, .5) * s, C("#ffffff"), 0, eye3, 14, 10)
def house(m, p, w=6, h=5, d=5, col="#f0c27a", roof="#c4503f", door="#2f7fb8"):
    p = V(*p); box(m, p + up * h / 2, (w, h, d), col, ink=.04)
    for e in (-1, 1): box(m, p + V(e * w * .27, h + w * .17, 0), (w * .68, .25, d + .9), roof, roll(-e * .62), .04)
    for j in range(6): box(m, p + up * (h + (j + .4) * w * .058), (w * (1 - (j + .4) / 6.1), w * .06, d * .98), col, ink=0)
    box(m, p + V(0, 1.45, d / 2 + .03), (1.35, 2.9, .12), door); ball(m, p + V(.45, 1.4, d / 2 + .14), .07, "#ffcf4a", ink=.01)
    for x in (-w * .32, w * .32):
        box(m, p + V(x, h * .55, d / 2 + .03), (1.15, 1.25, .1), "#fff6e0"); m.box(p + V(x, h * .55, d / 2 + .09), (.95, 1.05, .06), C("#8fd3ee")); m.box(p + V(x, h * .55, d / 2 + .13), (.07, 1.05, .03), C("#fff6e0")); m.box(p + V(x, h * .55, d / 2 + .13), (.95, .07, .03), C("#fff6e0"))
def church(m, p):
    p = V(*p); house(m, p, 7, 6, 8, "#fbf4e6", "#5b6b9a", "#7a4a2a"); box(m, p + V(0, 5.2, 4.2), (2.8, 10.4, 2.8), "#fbf4e6", ink=.04)
    box(m, p + V(0, 1.5, 5.66), (1.5, 3., .12), "#7a4a2a"); solid(m, p + V(0, 10.4, 4.2), [2.1, .01], [0, 4.2], "#5b6b9a", rot(pi / 4), .05, 5)
    box(m, p + V(0, 15.5, 4.2), (.16, 1.7, .16), "#ffcf4a"); box(m, p + V(0, 15.7, 4.2), (.9, .16, .16), "#ffcf4a"); cyl(m, p + V(0, 7.6, 5.62), .75, .08, "#8fd3ee", tilt(pi / 2))
def clouds(m, z=-45, y=17, n=6):
    for i in range(n): cloud(m, V((i - n / 2) * 15 + 5 * sin(i * 3), y + 4 * sin(i * 2.1), z), 2.6 + sin(i))
def room(m, o=(0, 0, 0), w=16, d=9, h=9, wall="#f3d9a6", stripe="#e2b56f", floor=44, right=True):
    """Floor + back wall at z=-d/2 (+ right wall). Camera looks from +Z. Open on the left for the light."""
    o = V(*o); n = 12
    for i in range(n): m.box(o + V(0, -.06, (i + .5) * (d + 6) / n - d / 2), (w, .12, (d + 6) / n - .02), floor if isinstance(floor, int) else C(floor), (i * .37) % 1)
    box(m, o + V(0, h / 2, -d / 2 - .1), (w, h, .2), wall, ink=0); box(m, o + V(0, .75, -d / 2 + .04), (w, 1.5, .08), stripe, ink=.02); box(m, o + V(0, .15, -d / 2 + .1), (w, .3, .1), "#fff3dc", ink=.02)
    if right: box(m, o + V(w / 2 + .1, h / 2, 0), (.2, h, d), wall, ink=0); box(m, o + V(w / 2 - .04, .75, 0), (.08, 1.5, d), stripe, ink=.02)
def window(m, p, w=2.4, h=2.4):
    p = V(*p); box(m, p, (w, h, .12), "#fff6e0"); m.box(p + V(0, 0, .05), (w - .3, h - .3, .08), C("#9fdcf7", True)); box(m, p + V(0, 0, .1), (.1, h - .3, .06), "#fff6e0", ink=0); box(m, p + V(0, 0, .1), (w - .3, .1, .06), "#fff6e0", ink=0); box(m, p + V(0, -h / 2 - .1, .15), (w + .4, .16, .4), "#fff6e0")
def poster(m, p, w=1.6, h=2.1, col="#e8483f", inner="#ffcf4a"):
    p = V(*p); box(m, p, (w, h, .06), col); m.ball(p + V(0, .15 * h, .05), (w * .26, w * .26, .03), C(inner), 0, eye3, 20, 10); m.box(p + V(0, -.3 * h, .04), (w * .7, h * .07, .03), C("#fff6e0"))
def gym(m, o=(0, 0, 0)):
    """Weights gym. Free floor: x -5..5, z -1.5..5."""
    o = V(*o); room(m, o, 18, 9, 9, "#5fb3b3", "#2e6f7e"); window(m, o + V(-5.6, 4.9, -4.4), 3.2, 2.6); window(m, o + V(5.6, 4.9, -4.4), 3.2, 2.6)
    poster(m, o + V(-2.6, 4.7, -4.42)); poster(m, o + V(2.6, 4.7, -4.42), col="#8d63c9", inner="#ff8d5a")
    for y in (.9, 1.75): box(m, o + V(0, y, -3.7), (6.6, .12, .8), "#39445e"); [dumbbell(m, o + V(x, y + .28, -3.6), 1.05, rot(pi / 2)) for x in np.linspace(-2.8, 2.8, 7)]
    for x in (-3.2, 3.2): box(m, o + V(x, 1.1, -3.7), (.14, 2.2, .7), "#39445e")
    barbell(m, o + V(6., .55, -2.2)); barbell(m, o + V(-6., .55, -2.2), 2)
    rod(m, o + V(-7, 9, -2.6), o + V(-7, 5.2, -2.6), .04, "#39445e"); solid(m, o + V(-7, 2.2, -2.6), [.01, .5, .55, .55, .5, .01], [0, 0, .2, 2.8, 3., 3.], "#d8373f")
    for x in (-4.4, 4.4): solid(m, o + V(x, 0, -3.4), [.01, .34, .36, .12, .1], [0, 0, .5, .62, .7], "#2a2c3e")
def kitchen(m, o=(0, 0, 0)):
    """Kitchen; put the table at o. Free floor in front."""
    o = V(*o); room(m, o, 15, 8, 8, "#ffe2a8", "#7fc3b0", "#e8b98a"); window(m, o + V(-2.6, 4.7, -3.9), 2.8, 2.4)
    box(m, o + V(3.6, 1.0, -3.4), (5.4, 2., 1.1), "#e8703a"); box(m, o + V(3.6, 2.06, -3.35), (5.6, .14, 1.25), "#fff3dc"); [box(m, o + V(x, 1.05, -2.82), (1.15, 1.5, .06), "#f08a4e") for x in (1.6, 2.95, 4.3, 5.6)]
    box(m, o + V(3.9, 5.1, -3.6), (4.6, 1.9, .7), "#e8703a"); [box(m, o + V(x, 5.1, -3.22), (1.35, 1.6, .06), "#f08a4e") for x in (2.4, 3.9, 5.4)]
    solid(m, o + V(2.6, 2.14, -3.3), [.01, .4, .42, .4], [0, 0, .5, .5], "#d8373f"); box(m, o + V(-5.7, 2.1, -3.2), (1.9, 4.2, 1.4), "#f4f7ff", ink=.035); box(m, o + V(-5.05, 2.6, -2.45), (.08, .9, .08), "#8b97ad")
    rod(m, o + V(0, 8, -.6), o + V(0, 5.9, -.6), .03, "#4d3a2a"); solid(m, o + V(0, 5.3, -.6), [.75, .2, .05], [0, .55, .6], "#d8373f"); m.ball(o + V(0, 5.3, -.6), .24, C("#fff2b8", True))
def station(m, o=(0, 0, 0)):
    """Train platform: red-brown piano goes at o+(0,0,-1.6). Free floor x -7..7, z -.5..6."""
    o = V(*o); room(m, o, 26, 8, 10, "#e9d3b0", "#b96a4a", "#cfc8d6", False)
    for x in (-8.4, -3.6, 3.6, 8.4): solid(m, o + V(x, 0, -3.1), [.5, .5, .3, .28, .3, .5, .5], [0, .3, .4, 4, 7, 7.2, 7.6], "#3f7f8f"); box(m, o + V(x, .2, -3.1), (1.2, .4, 1.2), "#2e5f6e")
    for x in (-6, 6): window(m, o + V(x, 5., -3.9), 3.2, 3.6)
    cyl(m, o + V(0, 6.4, -3.9), 1.05, .16, "#fff6e0", tilt(pi / 2), .06); rod(m, o + V(0, 6.4, -3.68), o + V(0, 7.1, -3.68), .05, "#241d30", 0); rod(m, o + V(0, 6.4, -3.68), o + V(.48, 6.2, -3.68), .05, "#241d30", 0)
    bench(m, o + V(-9.5, 0, -1.6), 0, 2.6); box(m, o + V(8.2, .75, -1.6), (1.2, 1.5, .7), "#2f7fb8"); box(m, o + V(9.6, .55, -1.5), (1., 1.1, .7), "#e88a1c")
def arena(m, o=(0, 0, 0)):
    """Sword tournament: sand ring radius 5 at o, stands behind. Crowd spots: arena_spots(o)."""
    o = V(*o); ground(m, "#8fc46a", o, 45, n=12); cyl(m, o + V(0, -.3, 0), 6.6, .34, "#d8373f", n=48); cyl(m, o + V(0, -.3, 0), 6.1, .37, "#f3d9a0", n=48)
    for j in range(3): box(m, o + V(0, .45 + .9 * j, -7.4 - 1.5 * j), (22, .9 + .9 * j, 1.5), ["#c4803f", "#b3702f", "#a46428"][j])
    for x in np.linspace(-10.5, 10.5, 8):
        rod(m, o + V(x, 0, -12), o + V(x, 9.4, -12), .09, "#f3efe2")
        c = ["#e8483f", "#2f7fb8", "#f2c230", "#8d63c9"][int(round(x + 10.5)) % 4]; m.box(o + V(x + .72, 8.5, -12), (1.3, 1.6, .05), C(c)); box(m, o + V(x + .72, 8.5, -12), (1.3, 1.6, .05), c)
    for i in range(7): tree(m, o + V(-24 + 8 * i, 0, -19 - (i % 2) * 4), 8 + i % 3)
    clouds(m, o[2] - 42)
def arena_spots(o=(0, 0, 0), n=11, rows=2): return [V(*o) + V((i - (n - 1) / 2) * 1.75 + .6 * (j % 2), .9 + .9 * j, -7.3 - 1.5 * j) for j in range(rows) for i in range(n)]
def garden(m, o=(0, 0, 0)):
    """Grandma's garden at sunrise: cottage behind, fence, trees. Free ground x -4..4, z -2..6."""
    o = V(*o); ground(m, "#8ccb63", o, 45, n=12); house(m, o + V(2.6, 0, -9), 7, 5, 5, "#fff0cf", "#8d63c9", "#e8483f"); cyl(m, o + V(0, -.05, .8), 3.6, .1, "#f0d9a4", n=40)
    for i in range(-9, 10):
        if abs(i * 1.1 - 2.6) > 1.2: box(m, o + V(i * 1.1, .7, -4.6), (.22, 1.4, .1), "#fffaf0")
    box(m, o + V(0, .95, -4.68), (20, .14, .08), "#fffaf0")
    for x, z, h in ((-6, -7, 6.5), (-10, -11, 8), (9, -8, 7), (13, -12, 9), (-3, -15, 9), (6, -17, 10)): tree(m, o + V(x, 0, z), h)
    for i in range(14): ball(m, o + V(-6.5 + i, .22, -4.1 + .2 * sin(i * 3)), .15, ["#ff7aa8", "#ffd23c", "#ff5f4a"][i % 3], ink=.015, n=10, k=8)
    clouds(m, o[2] - 42)
def street(m, o=(0, 0, 0)):
    """Village street along X: pavement z -1..2.5, church at x=8, red-door gym hall at x=24, houses elsewhere (all fronts face +Z at about z=-3)."""
    o = V(*o); ground(m, "#8ccb63", o, 60, n=12); box(m, o + V(10, -.05, 1.), (90, .14, 4.2), "#e4d4bd", ink=0); box(m, o + V(10, -.08, 6), (90, .1, 6), "#77798c", ink=0)
    for i in range(24): m.box(o + V(-32 + i * 3.6, -.02, 6), (1.6, .03, .16), C("#fff6e0")); m.box(o + V(-32 + i * 3.6, .025, 1.), (.05, .01, 4.2), C("#c4b399"))
    house(m, o + V(-9, 0, -5.8), 6.4, 5, 5, "#ffd98a", "#c4503f", "#3f8f8a"); house(m, o + V(-.6, 0, -5.8), 6, 5.4, 5, "#a9d8e6", "#8d4a7a", "#e88a1c"); church(m, o + V(8.5, 0, -8.4))
    box(m, o + V(23, 3.4, -5.8), (12, 6.8, 5), "#c96a4a", ink=.05); box(m, o + V(23, 6.9, -5.7), (12.6, .4, 5.6), "#5d2f38"); box(m, o + V(23, 1.9, -3.24), (3.1, 3.8, .16), "#fff3dc")
    for d in (-1, 1): window(m, o + V(23 + d * 4, 3.4, -3.25), 2, 2.2)
    for x, z, h in ((-4.8, -4.5, 5), (3.4, -4.6, 5.6), (14.6, -4.4, 5.6), (31, -5, 6), (-15, -6, 6.5)): tree(m, o + V(x, 0, z), h)
    for x in (-13, 2.4, 15.8, 30): rod(m, o + V(x, 0, 2.9), o + V(x, 4.6, 2.9), .07, "#39445e"); m.ball(o + V(x, 4.8, 2.9), .26, C("#fff2b8", True))
    clouds(m, o[2] - 50)
def red_doors(m, o=(0, 0, 0), open=0.):
    """The big red double door of street(o); draw it every frame. open 0..1 swings it inwards. Door spot: o+(23,0,-3)."""
    o = V(*o); m.box(o + V(23, 1.85, -3.2), (2.7, 3.6, .1), C("#ffe9a8", True))
    for d in (-1, 1):
        R = rot(-d * open * 1.45); h = o + V(23 + d * 1.32, 1.85, -3.1); box(m, h + R @ V(-d * .65, 0, 0), (1.28, 3.6, .14), "#f02a2a", R); ball(m, h + R @ V(-d * 1.12, 0, .13), .09, "#ffcf4a", ink=.012)
def hall(m, o=(0, 0, 0)):
    """Gymnastics hall; parallel bars at o. Crowd on benches: hall_spots(o)."""
    o = V(*o); room(m, o, 20, 11, 10, "#f7c98a", "#d8373f"); [window(m, o + V(x, 6., -5.4), 3., 2.6) for x in (-6, 0, 6)]
    for i in range(12): m.box(o + V(-8.8 + i * 1.6, 8.6 - .5 * abs(sin(i * 1.05)), -5.2), (.7, .7, .03), C(["#e8483f", "#2f7fb8", "#f2c230", "#49a35c"][i % 4]), 0, roll(pi / 4))
    for j in range(2): box(m, o + V(0, .35 + .55 * j, -4.1 - .9 * j), (17, .7 + .5 * j, .9), "#a46428")
    bars(m, o)
def hall_spots(o=(0, 0, 0), n=8): return [V(*o) + V((i - (n - 1) / 2) * 2., .72, -4.05) for i in range(n)]
def hill(x, z):   # mountain profile: climbs along -Z from z=0 (height 0) to the summit plateau at z<=-60 (height 30)
    return 30 * ease(0, 1, sat(-z / 60)) if abs(x) > 1e9 else 30 * sat(-z / 60)
def stair_y(x, z):  # top of the stone steps on the mountain path, x -1.3..1.3
    return .5 * np.ceil(sat(-z / 60) * 60 - 1e-6)
def mountain(m, o=(0, 0, 0)):
    """Mountain at o: grass foot at z>0, a straight stone staircase (use ground=stair_y) climbing along -Z, summit plateau y=30 for z<-60 with a flag spot at (2.4,30,-64)."""
    f = lambda x, z: 30 * sat(-(z) / 60) - (.35 if -61 < z < 0 else 0) + (1.4 * sin(x * .9 + z * .31) + .9 * cos(z * .7)) * sat((abs(x) - 2.) / 6) * (0 if z > 0 else 1) * (0.25 if z < -60 else 1) - max(0, -z - 78) * 1.2
    ground(m, "#86c561", (0, 0, -30), 62, f, 90)
    for i in range(60): m.box(V(0, .5 * (i + 1) - .3, -i - .5), (2.7, .6, 1.02), C("#cfc6b8" if i % 2 else "#bfb5a6")); m.box(V(0, .5 * (i + 1) - .02, -i - .06), (2.8, .1, .08), C("#8d8478"))
    for i in range(34):
        z = -2 - i * 1.75; e = 1 if i % 2 else -1; x = e * (3.6 + (i * 37 % 10) * .55)
        (fir if i % 3 else rock)(m, V(x, f(x, z) - .1, z), (3.4 + i % 4) if i % 3 else .8)
    for i in (0, 1, 2, 3, 5, 6, 7, 8): fir(m, V(-22 + i * 5.4, f(-22 + i * 5.4, -14 - 3 * (i % 3)) - .2, -14 - 3 * (i % 3)), 6 + i % 3)
    for x, h in ((-34, 34), (30, 40), (-12, 30)): solid(m, V(x, -6, -118), [h * .95, h * .34, .01], [0, h * .8, h * 1.25], "#8fa6c9", ink=0, n=9); solid(m, V(x, -6, -118), [h * .35, .01], [h * .8, h * 1.27], "#ffffff", ink=0, n=9)
    clouds(m, -100, 44); clouds(m, -70, 14, 4)
def camp(m, o=(0, 0, 0)):
    """Army camp: tents, flag, fence. Free ground x -5..5, z -1..6."""
    o = V(*o); ground(m, "#b9b06a", o, 45, n=12)
    for x, z in ((-6, -5.5), (0, -7.5), (6.4, -5.5)):
        p = o + V(x, 0, z)
        for e in (-1, 1): box(m, p + V(e * 1.15, 1.6, 0), (.12, 4., 4.4), "#6f8a4a", roll(e * .62), .04)
        m.box(p + V(0, .9, 1.7), (1.5, 1.8, .06), C("#2d3a22"))
    for i in range(9): fir(m, o + V(-20 + i * 5, 0, -14 - 2 * (i % 2)), 7 + i % 3)
    for i in range(5): box(m, o + V(8.6, .4 + .02 * i, -1.5 + i * 1.15), (1., .8, 1.), "#8a6b3d")
    clouds(m, o[2] - 42)

# ---------- camera + film ----------
def view(target, dist, yaw=0, h=.5, fov=36, bank=0):
    """Camera looking at world `target` from `dist` away. yaw in degrees (0 = from +Z, + = from the right), h = camera height above the target.
    Tall frame: visible height = .65*dist at fov 36 and width = .37*dist. Full adult: dist 7.5 target y 1.6. Head and shoulders: dist 3.4 target y head-0.35."""
    q = V(*target); a = radians(yaw); return (tuple(q + V(sin(a) * dist, h, cos(a) * dist)), tuple(q), fov, bank)
class Film:
    def __init__(self, name, signs=()):
        self.dir = Path(__file__).parent / name; self.words = json.loads((self.dir / "words.json").read_text()); self.signs = signs; self.shots = []; self.cues = []
        import subprocess
        from engine.audio import ffmpeg
        import re
        d = re.search(r"Duration: (\d+):(\d+):([\d.]+)", subprocess.run([ffmpeg(), "-i", str(self.dir / "voice.mp3")], capture_output=True, text=True).stderr); self.length = round((int(d[2]) * 60 + float(d[3]) + .35) * 30) / 30
    def w(self, word, n=1):
        """Start time of the n-th time `word` is said."""
        k = 0; z = lambda q: "".join(c for c in q.lower() if c.isalnum())
        for x in self.words:
            if z(x["w"]) == z(word):
                k += 1
                if k == n: return x["s"]
        raise KeyError(f"{word!r} #{n} is not in the script")
    def shot(self, start, cams, light="sunny", center=None, ext=11, name=None, fast=()):
        """Decorator. cams = one view, two views (slow move from first to second) or [(time, view), ...]. The function gets (m, t, u) with u = 0..1 through the shot."""
        def deco(fn): self.shots.append(dict(start=0 if not self.shots else start - .06, cams=cams, light=light, center=center, ext=ext, name=name or fn.__name__, fn=fn, fast=fast)); return fn
        return deco
    def cue(self, t, *names):
        for n in names: self.cues.append((max(0, t), n))
    def scene(self, world, music=1.):
        S, out, fns = self.shots, [], {}
        for i, s in enumerate(S):
            a, b = s["start"], S[i + 1]["start"] if i + 1 < len(S) else self.length; c = s["cams"]
            if isinstance(c, tuple) and len(c) == 4 and isinstance(c[0], tuple) and not isinstance(c[2], tuple): c = (c, c)
            if isinstance(c, tuple): c = [(a, c[0]), (b, c[1])]
            keys = [(t, *v) for t, v in c]; (t0, *p), (t1, *q) = keys[0], keys[1]; (t2, *r), (t3, *z) = keys[-2], keys[-1]
            ex = lambda t, ta, A, tb, B: (t, *[tuple(lerp(V(*x), V(*y), (t - ta) / (tb - ta))) if isinstance(x, tuple) else lerp(x, y, (t - ta) / (tb - ta)) for x, y in zip(A, B)])
            keys = [ex(t0 - .8, t0, p, t1, q), *keys, ex(t3 + .8, t2, r, t3, z)]
            ctr = s["center"] or c[0][1][1]; fns[s["name"]] = (s["fn"], a, b)
            out.append(Shot(s["name"], a, keys, light=s["light"], shadow=(tuple(ctr), s["ext"]), sd=.16, fast=s["fast"]))
        def animate(m, t):
            fn, a, b = fns[m.shot]; fn(m, t, sat((t - a) / (b - a)))
        cues = [(t, n) for t, n in sorted(self.cues) if t < self.length - .1]
        return Scene(length=self.length, shots=out, world=world, animate=animate, cast=(YOU,), cues=cues, signs=self.signs, music=music)
