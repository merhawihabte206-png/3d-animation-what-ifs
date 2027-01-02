"""Modern kit for "What If You Understood EVERY Language (Even Your Dog)?". `from modern import *` also gives everything in tudor.py and kit.py.
Units: an adult is about 3.4 tall, +Y up, yaw 0 faces +Z (the camera), yaw in radians. t is always seconds in the whole PART."""
import tudor as T_
from tudor import *
import kit
LIME, TEAL, ORANGE, INKY = "#b6f23c", "#1793a5", "#f08a2e", "#1f1a28"

# ---------- people ----------
SUIT = who("Suit", "#f0cdaa", "#7c8496", "#eef1f7", "#3a3440")                 # the man in the gray suit
LADY = [who("Lady0", "#eab98c", "#d8434f", "#ffe9c4", "#6b3a2a"), who("Lady1", "#d9a070", "#8d63c9", "#ffe9c4", "#2a1a20")]     # Spanish ladies on the bus
BIGGUY = who("BigGuy", "#c98d62", "#33405e", "#8b97ad", "#1d1418")             # looks furious, buys onions
TEEN = [who("Teen0", "#ffdfbd", "#ff7aa8", "#fff4e0", "#20151c"), who("Teen1", "#ffd9b0", "#49c774", "#fff4e0", "#3a2230"), who("Teen2", "#f6cfa8", "#4aa8ff", "#fff4e0", "#17121a")]
MUM = who("Mum", "#ffd9b8", "#2fa08d", "#fff4e0", "#a5502c")                   # holds the baby
CHEF = who("Chef", "#ffd9a8", "#f4f1e6", "#d8434f", "#20151c")                 # the yelling cook
KID = who("Kid", "#ffd9a8", "#ff8f3a", "#fff4e0", "#20151c"); NANA = who("Nana", "#f6cfa0", "#b0538f", "#ffe28a", "#eceaf2")   # great-grandson, great-grandma
ELDER = who("Elder", "#6b4430", "#e2803a", "#ffe28a", "#f1eff5")               # the old woman on the bench
PRES = [who("Pres0", "#ffd9b8", "#27375f", "#eef1f7", "#dfe3ee"), who("Pres1", "#b97c52", "#7a2f3a", "#eef1f7", "#241a20")]
SCIENTIST = who("Sci", "#8f5b3f", "#f4f7ff", "#4aa8ff", "#170f16")
STAFF = [who("s0", "#ffd9b0", "#39445e", "#eef1f7", "#5a3423"), who("s1", "#8f5b3f", "#4d3f66", "#eef1f7", "#170f16"), who("s2", "#f0c090", "#2f5f6e", "#eef1f7", "#b5602c"), who("s3", "#d9a070", "#5a4a3a", "#eef1f7", "#2a1a20")]
T_.SIZE.update({"Suit": 1.08, "BigGuy": 1.14, "Kid": .62, "Nana": .84, "Elder": .88, "Teen0": .84, "Teen1": .88, "Teen2": .86, "Chef": 1.0})
T_.VOICE.update({"Suit": "S"})
kit.LOOK.update({"Suit": ("hair", "jacket", "shades", "earpiece"), "Lady0": ("hair", "bun", "dress", "pearls"), "Lady1": ("hair", "bob", "dress"), "BigGuy": ("hair", "beard", "jacketopen"),
    "Teen0": ("hair", "bob", "bow"), "Teen1": ("hair", "tuft", "headphones"), "Teen2": ("hair", "bun", "hood"), "Mum": ("hair", "bob", "dress"), "Chef": ("chef", "apron", "stache", "neckerchief"), "Kid": ("hair", "tuft", "hood"),
    "Nana": ("hair", "bun", "glasses", "dress", "pearls"), "Elder": ("whitecurls", "dress", "beads"), "Pres0": ("hair", "jacket"), "Pres1": ("hair", "bun", "jacket", "pearls"), "Sci": ("hair", "labcoat", "glasses"),
    "s0": ("hair", "jacket"), "s1": ("hair", "bun", "jacket"), "s2": ("hair", "tuft", "jacket", "headphones"), "s3": ("hair", "stache", "jacket")})
TIE = {"Suit": "#1f1a28", "Pres0": "#c8202f", "Pres1": "#ffc83a", "s0": "#2f7fb8", "s1": "#e07f9f", "s2": "#ffc83a", "s3": "#49a35c"}
_w0 = kit._wear
def _wear(m, names, head, H, hip, B, spec, slot, t):
    h = lambda x, y, z: head + H @ V(x, y, z); b = lambda x, y, z: hip + B @ V(x, y, z); hair = C(spec.hair); rest = []
    for a in names:
        if a == "jacket":
            solid(m, b(0, 0, 0), [.05, .5, .52, .45, .42, .4, .33], [-.22, -.22, -.16, .2, .55, .85, 1.02], spec.body, B, .026, 32, .9)
            panel(m, b(0, 0, 0), [.47, .43, .41, .36], [.28, .55, .8, .98], "#ffffff", B, .42, .9, .012); col = TIE.get(spec.name, RED)
            for d in (-1, 1): box(m, b(d * .165, .68, .355), (.13, .62, .05), spec.body, B @ roll(d * .3), .014)
            solid(m, b(0, .3, .4), [.01, .085, .1, .045, .055], [0, .1, .16, .58, .66], col, B, .012, 8, .5); [ball(m, b(.0, y, .45), .03, INKY, ink=0, n=8, k=6) for y in (.16, .02)]
            _sl2(m, b, spec.body, "#ffffff")
        elif a == "jacketopen":
            solid(m, b(0, 0, 0), [.05, .52, .54, .48, .44, .41, .33], [-.16, -.16, -.1, .2, .55, .85, 1.02], spec.body, B, .026, 32, .92); panel(m, b(0, 0, 0), [.53, .47, .43, .37], [-.1, .3, .65, .98], "#d9dfe8", B, .4, .92, .012); _sl2(m, b, spec.body, spec.body)
        elif a == "labcoat":
            solid(m, b(0, 0, 0), [.05, .56, .58, .46, .41, .33], [-.6, -.6, -.52, .2, .8, 1.02], "#ffffff", B, .026, 32, .9); panel(m, b(0, 0, 0), [.4, .38, .34], [.5, .75, .98], spec.clothes, B, .4, .9, .012); _sl2(m, b, "#ffffff", "#ffffff")
        elif a == "shades":
            for d in (-1, 1): ball(m, h(d * .2, .0, .44), (.19, .135, .1), "#14111c", H @ rot(d * .28), .012, 20, 12); m.box(h(d * .2 - .05, .05, .535), (.09, .025, .02), C("#aebbd6", True), 0, H @ rot(d * .28) @ roll(.5))
            rod(m, h(-.06, .03, .51), h(.06, .03, .51), .025, "#14111c", 0, 8); [rod(m, h(d * .38, .03, .36), h(d * .53, .04, -.05), .022, "#14111c", 0, 8) for d in (-1, 1)]
        elif a == "earpiece": ball(m, h(.53, -.08, .02), .055, "#f4f7ff", ink=.01, n=10, k=7); q = [h(.55 + .03 * sin(i * 2.4), -.14 - .09 * i, -.03 - .03 * i) for i in range(6)]; [m.rod(x, y, .016, C("#f4f7ff"), 0, 6) for x, y in zip(q, q[1:])]
        elif a == "headphones":
            A = np.linspace(-1.35, 1.35, 15); P = [h(.58 * sin(x), .1 + .56 * cos(x), -.02) for x in A]; [rod(m, x, y, .05, "#27375f", .014, 8) for x, y in zip(P, P[1:])]; [ball(m, h(d * .55, .0, .02), (.1, .19, .19), ORANGE, H) for d in (-1, 1)]
        elif a == "hood":
            ball(m, b(0, 1.0, -.27), (.36, .22, .22), spec.body, B); [m.rod(b(d * .1, .98, .29), b(d * .12, .68, .325), .018, C("#ffffff"), 0, 6) for d in (-1, 1)]; panel(m, b(0, 0, 0), [.385, .39, .38], [.16, .3, .5], spec.clothes, B, .62, .84, .02)
        elif a == "neckerchief": solid(m, b(0, 0, 0), [.34, .4, .36], [.9, .98, 1.06], RED, B, .012, 26, .9); ball(m, b(0, .9, .36), (.09, .12, .05), RED, B, .012)
        elif a == "whitecurls":
            g = np.random.default_rng(4)
            for i in range(44):
                v = g.normal(size=3); v /= np.linalg.norm(v)
                if v[1] < .12 and v[2] > -.1: v = V(v[0], abs(v[1]) + .35, -abs(v[2]) * .6); v /= np.linalg.norm(v)
                if v[2] > .55 and v[1] < .62: continue
                ball(m, h(*(v * V(.47, .45, .46) + V(0, .09, -.03))), .145, spec.hair, H, .014, 10, 7)
        elif a == "beads":
            for r, y, c in ((.3, 1.02, "#ffffff"), (.37, .93, RED), (.43, .82, "#ffd23c")): [ball(m, b(r * sin(x), y - .16 * cos(x), .07 + r * .8 * cos(x)), .04, c, ink=.008, n=8, k=6) for x in np.linspace(-1.5, 1.5, 15)]
        elif a == "pjs":   # striped pyjama top
            for y in (.1, .32, .54, .76): solid(m, b(0, 0, 0), [.4, .415, .4], [y, y + .05, y + .1], "#ffffff", B, 0, 28, .88)
        elif a == "sash": panel(m, b(0, 0, 0), [.42, .4, .38], [.3, .55, .85], "#ffd23c", B, .3, .9, .03)
        elif a == "crowngold": T_._NOW.update(expr="smile"); rest.append("crown")
        else: rest.append(a)
    _w0(m, rest, head, H, hip, B, spec, slot, t)
def _sl2(m, b, col, cuffcol):
    for d in (-1, 1):
        hd, el = m.arms[d]; sh = b(d * .36, .84, 0); e = hd + unit(el - hd) * .13; tube(m, [sh, lerp(sh, el, .5), el, e], [.14, .145, .14, .12], col, .02, 12); ball(m, sh, .145, col, ink=.02, n=12, k=8); ball(m, e, .115, cuffcol, ink=.014, n=10, k=7)
kit._wear = _wear
def you(m, t, at, yaw=0, **kw):
    """YOU, the viewer: yellow hoodie. Everything actor() takes."""
    return actor(m, t, YOU, at, yaw, **kw)
def mid(a, b, k=.5): return V(*a) * (1 - k) + V(*b) * k

# ---------- animals ----------
class Beast:
    """Where an animal's parts are (world): .head .top (above the head) .mouth .back .paw, .s size"""
def _talk(who_, t, talk):
    F = T_.FILM[0]
    return talk if isinstance(talk, (int, float)) and not isinstance(talk, bool) else (F.voice(who_, t) if F and talk is not False else 0.)
def _eyes(m, h, H, e, t, seed, dx, y, z, r, white="#ffffff", pupil="#17121a", slit=False):
    """Two cartoon eyes on a head frame. e: normal wide happy sad angry smug sleepy"""
    if e in ("normal", "sad", "smug", "angry") and (t * .31 + seed) % 1 < .04: e = "happy"
    for d in (-1, 1):
        c = h(d * dx, y, z)
        if e == "happy": P = [h(d * dx + r * .95 * cos(a), y + r * .75 * sin(a) - r * .2, z + r * .55) for a in np.linspace(.25, pi - .25, 7)]; [m.rod(p, q, r * .2, C(pupil), 0, 7) for p, q in zip(P, P[1:])]; continue
        k = 1.28 if e == "wide" else 1.; ball(m, c, (r * k, r * 1.12 * k, r * .62), white, H, .014, 18, 12)
        pr = .36 if e == "wide" else .66; ball(m, h(d * (dx - r * .1), y - r * .05, z + r * .5), (r * (pr * .42 if slit and e != "wide" else pr), r * pr * 1.18, r * .24), pupil, H, 0, 14, 9); m.ball(h(d * (dx - r * .1) + r * .2, y + r * .28, z + r * .72), r * .16, C("#ffffff", True), 0, eye3, 8, 6)
def _lids(m, h, H, e, dx, y, z, r, col):
    for d in (-1, 1):
        if e == "smug" or e == "sleepy": ball(m, h(d * dx, y + r * (.75 if e == "smug" else .45), z + r * .1), (r * 1.16, r * .62, r * .74), col, H, 0, 16, 9)
        elif e == "sad": ball(m, h(d * dx, y + r * 1.0, z + r * .1), (r * 1.25, r * .5, r * .7), col, H @ roll(-d * .42), 0, 16, 9)
        elif e == "angry": ball(m, h(d * dx, y + r * .95, z + r * .1), (r * 1.25, r * .55, r * .74), col, H @ roll(d * .45), 0, 16, 9)
def _leg(m, a, b, r, col, foot=None, R=eye3): rod(m, a, b, r, col, .02, 12); ball(m, V(*b) + R @ V(0, .0, r * .5), (r * 1.25, r * .85, r * 1.6), foot or col, R, .02, 14, 9)
def dog(m, t, at, yaw=0, pose="sit", e="normal", turn=0., nod=0., tilt_=0., wag=.5, ears=0., talk=None, s=1., walk=0., hop=0., look="#d98a3d", tongue=False):
    """YOUR DOG: golden-brown, white muzzle, red collar. pose: sit stand lie beg (front paws up). e: normal wide happy sad angry. wag 0..1 tail speed and size. ears -1 (back, scared) .. 1 (up).
    walk = distance walked so far (use dogrun for moving). turn/nod/tilt_ move the head. His mouth moves by itself on his own lines ("D"). Size: sits 2.3 tall."""
    at = V(*at) + up * hop; A = rot(yaw); g = lambda x, y, z: at + A @ (V(x, y, z) * s); dark, cream = "#a85f26", "#fff1d8"; k = _talk("D", t, talk); q = Beast(); S_ = lambda *v: tuple(x * s for x in v)
    w = sin(t * (6 + 12 * wag)) * (.25 + .75 * wag)
    if pose in ("sit", "beg"):
        bz = .25 if pose == "beg" else 0; ball(m, g(0, .72, -.12), S_(.44, .6, .46), look, A @ tilt(-.18)); ball(m, g(0, .86, .16), S_(.3, .44, .26), cream, A, 0)
        for d in (-1, 1):
            ball(m, g(d * .36, .36, -.06), S_(.24, .34, .42), look, A); ball(m, g(d * .42, .1, .38), S_(.15, .11, .22), cream, A)
            if pose == "sit": _leg(m, g(d * .2, .85, .24), g(d * .2, .1, .42), .125 * s, look, cream, A)
            else: _leg(m, g(d * .25, 1.0, .25), g(d * .28, 1.15 + .12 * sin(t * 9 + d), .62), .115 * s, look, cream, A)
        H0, hc, tb = A, V(0, 1.72 + .03 * sin(t * 3), .16), V(0, .28, -.5)
    elif pose == "lie":
        ball(m, g(0, .38, -.25), S_(.46, .38, .78), look, A); ball(m, g(0, .3, .3), S_(.34, .26, .3), cream, A, 0); [_leg(m, g(d * .26, .25, .3), g(d * .28, .11, .85), .12 * s, look, cream, A) for d in (-1, 1)]; [ball(m, g(d * .44, .2, -.55), S_(.2, .2, .32), look, A) for d in (-1, 1)]
        H0, hc, tb = A, V(0, .72 + .02 * sin(t * 2), .62), V(0, .35, -1.0)
    else:
        ph = walk * 2.6; b = .05 * abs(sin(ph)) * (walk != 0); ball(m, g(0, .98 + b, -.15), S_(.42, .42, .8), look, A); ball(m, g(0, .95 + b, .34), S_(.33, .38, .32), cream, A, 0)
        for d in (-1, 1):
            for z0, o in ((.38, 0), (-.68, pi)):
                a = sin(ph + o + (d > 0) * pi) * .42 * (walk != 0); lift = max(0, cos(ph + o + (d > 0) * pi)) * .16 * (walk != 0); _leg(m, g(d * .24, .85 + b, z0), g(d * .25, .1 + lift, z0 + a), .12 * s, look, cream, A)
        H0, hc, tb = A, V(0, 1.72 + b, .62), V(0, 1.15 + b, -.9)
    P = [g(*(tb + V(w * .42 * u ** 1.3, .62 * u * (1 if pose != "lie" else .35) + .1 * sin(u * 3), -.34 * u))) for u in np.linspace(0, 1, 6)]; tube(m, P, [x * s for x in (.13, .14, .14, .13, .11, .07)], look, .02, 10); ball(m, P[-1], .1 * s, cream, ink=.018, n=10, k=8)
    H = A @ rot(turn) @ tilt(nod) @ roll(tilt_); hp = at + A @ (hc * s); h = lambda x, y, z: hp + H @ (V(x, y, z) * s)
    rod(m, at + A @ ((hc - V(0, .62, .18 if pose != "lie" else .3)) * s), hp, .3 * s, look, .02, 14); solid(m, at + A @ ((hc - V(0, .5, .1)) * s), [x * s for x in (.33, .37, .37, .33)], [x * s for x in (-.07, -.05, .05, .07)], RED, A, .016, 22); ball(m, at + A @ ((hc - V(0, .6, -.27)) * s), .085 * s, GOLD, ink=.012, n=10, k=8)
    ball(m, hp, S_(.56, .5, .5), look, H, .026, 26, 16); ball(m, h(0, .1, .34), S_(.15, .4, .2), cream, H @ tilt(-.5), 0)
    for d in (-1, 1):
        fl = .12 * sin(t * (4 + 10 * wag)) * wag; er = H @ roll(-d * (.25 + fl + max(0, ears) * 1.25 - min(0, ears) * -.35)); ball(m, h(d * (.5 + .05 * max(0, ears)), .2 + .2 * max(0, ears), -.06 + .12 * min(0, ears)) + er @ V(0, -.24 * s, 0), S_(.13, .38, .24), dark, er, .022, 16, 11)
    op = .05 + .2 * k + (.12 if tongue or e == "happy" else 0)
    ball(m, h(0, -.27 - op * .45, .4), S_(.2, .1 + op * .35, .22), "#5b1530", H, .016, 16, 10)
    if op > .1: ball(m, h(0, -.3 - op * .75, .52), S_(.11, .05 + .1 * op, .15), "#ff6f7f", H @ tilt(.3), .008, 12, 8)
    ball(m, h(0, -.13, .47), S_(.29, .19, .28), cream, H, .02, 20, 12); ball(m, h(0, -.01, .72), S_(.115, .085, .08), "#1a1420", H, .012, 14, 9); m.ball(h(-.03, .03, .78), .022 * s, C("#ffffff", True), 0, eye3, 7, 5)
    ss = lambda x, y, z: h(x, y, z); _eyes(m, ss, H, e, t, .17, .23, .13, .4, .125 * (1 if s > .5 else 1.1)) if s == 1 else _eyes(m, lambda x, y, z: h(x / s, y / s, z / s), H, e, t, .17, .23 * s, .13 * s, .4 * s, .125 * s)
    _lids(m, lambda x, y, z: h(x / s, y / s, z / s), H, e, .23 * s, .13 * s, .4 * s, .125 * s, look)
    br = {"sad": .45, "angry": -.45, "wide": .2}.get(e, .08); up_ = .045 if e == "wide" else 0; [ball(m, h(d * .23, .335 + up_, .335 - up_), S_(.1, .035, .05), dark, H @ roll(-d * br), .006, 10, 7) for d in (-1, 1)]
    q.head, q.H, q.s, q.top, q.mouth, q.back, q.paw = hp, H, s, hp + up * .62 * s, h(0, -.2, .75), g(0, 1.3, -.3), {d: g(d * .2, .1, .42) for d in (-1, 1)}; q.hand = q.paw; return q
def dogrun(m, t, a, b, t0, t1, **kw):
    """The dog runs from a to b between t0 and t1, then sits (or end=pose)."""
    a, b = V(*a), V(*b); u = sat((t - t0) / (t1 - t0)); d = b - a; L = np.linalg.norm(d); end = kw.pop("end", "sit"); y1 = kw.pop("yaw", atan2(d[0], d[2]))
    return dog(m, t, a + d * u, atan2(d[0], d[2]), "stand", walk=L * u + .01, hop=.12 * abs(sin(L * u * 2.6)), **kw) if 0 < u < 1 else dog(m, t, a if u <= 0 else b, y1, "stand" if u <= 0 else end, **kw)
def cat(m, t, at, yaw=0, pose="sit", e="smug", turn=0., nod=0., talk=False, s=1., walk=0., tail=1., wave=0., hop=0., col="#2e2940"):
    """THE CAT (secretly the narrator): black, white bib, yellow eyes, bell. pose: sit stand loaf peek (only head and two paws, for behind things: at = where the paws rest). e: smug normal wide happy sleepy angry.
    talk=True only in part L15 (moves the mouth with the narrator). wave 0..1 lifts a paw. Sits 1.75 tall at s=1."""
    at = V(*at) + up * hop; A = rot(yaw); g = lambda x, y, z: at + A @ (V(x, y, z) * s); S_ = lambda *v: tuple(x * s for x in v); wh = "#ffffff"; k = _talk("N", t, True) if talk is True else _talk("N", t, talk); q = Beast(); sw = sin(t * 1.9) * tail
    if pose == "sit":
        solid(m, at, [x * s for x in (.05, .42, .46, .4, .27, .2)], [x * s for x in (0, .02, .18, .5, .95, 1.1)], col, A, .022, 24, .95); ball(m, g(0, .68, .19), S_(.19, .33, .16), wh, A, 0)
        for d in (-1, 1):
            lift = wave if d > 0 else 0; a = g(d * .16, .75, .2); b = g(d * (.14 + .28 * lift), .09 + 1.15 * lift + .1 * sin(t * 10) * lift, .38 + .1 * lift); rod(m, a, b, .09 * s, col, .016, 10); ball(m, b, S_(.12, .09, .15), wh, A, .016, 12, 8)
        P = [g(.35 + .3 * sin(u * 2.4), .1 + .5 * u * u + .05 * sw, -.25 + .5 * u + .18 * sw * u) for u in np.linspace(0, 1, 7)]; hc = V(0, 1.34, .1)
    elif pose == "loaf": ball(m, g(0, .32, -.1), S_(.42, .33, .62), col, A); [ball(m, g(d * .17, .09, .42), S_(.12, .08, .14), wh, A, .014, 12, 8) for d in (-1, 1)]; P = [g(.38, .1, -.5 + .9 * u) + V(0, .04 * sw * u, 0) for u in np.linspace(0, 1, 6)]; hc = V(0, .68, .42)
    elif pose == "peek": [ball(m, g(d * .36, .02, .1), S_(.13, .1, .13), wh, A, .016, 12, 8) for d in (-1, 1)]; P = [g(.7 + .1 * sw * u, -.1 + .95 * u, -.25) + V(.15 * sin(u * 4 + t * 2) * s, 0, 0) for u in np.linspace(0, 1, 7)]; hc = V(0, .34, -.05)
    else:
        ph = walk * 3.4; ball(m, g(0, .72, -.1), S_(.29, .3, .62), col, A)
        for d in (-1, 1):
            for z0, o in ((.3, 0), (-.5, pi)): a = sin(ph + o + (d > 0) * pi) * .26 * (walk != 0); _leg(m, g(d * .16, .62, z0), g(d * .16, .07 + .09 * max(0, cos(ph + o + (d > 0) * pi)) * (walk != 0), z0 + a), .08 * s, col, wh, A)
        P = [g(.06 * sw * u * 3, .85 + .95 * u, -.66 - .25 * sin(u * 2.6) + .12 * u) for u in np.linspace(0, 1, 7)]; hc = V(0, 1.2, .55)
    tube(m, P, [x * s for x in np.linspace(.1, .075, len(P))], col, .018, 10)
    H = A @ rot(turn) @ tilt(nod); hp = at + A @ (hc * s); h = lambda x, y, z: hp + H @ (V(x, y, z) * s)
    if pose != "peek": solid(m, at + A @ ((hc - V(0, .36, .03)) * s), [x * s for x in (.22, .25, .22)], [-.05 * s, 0, .05 * s], RED, A, .012, 18); ball(m, at + A @ ((hc - V(0, .42, -.24)) * s), .08 * s, GOLD, ink=.012, n=10, k=8)
    ball(m, hp, S_(.47, .4, .4), col, H, .024, 24, 15)
    for d in (-1, 1): er = H @ roll(-d * (.32 + .06 * sin(t * 2.3 + d))); o = h(d * .27, .25, -.02); solid(m, o, [.17 * s, .13 * s, .01], [-.04 * s, .1 * s, .37 * s], col, er, .018, 9, .6); solid(m, o + er @ V(0, 0, .065 * s), [.1 * s, .07 * s, .01], [-.0, .09 * s, .27 * s], "#ff9fb0", er, 0, 8, .5)
    u_ = lambda x, y, z: h(x / s, y / s, z / s); _eyes(m, u_, H, e, t, .61, .19 * s, .06 * s, .31 * s, .125 * s, "#ffe34d", "#17121a", True); _lids(m, u_, H, e, .19 * s, .06 * s, .31 * s, .125 * s, col)
    if k > .02: ball(m, h(0, -.25, .34), S_(.09, .03 + .1 * k, .07), "#5b1530", H, .01, 12, 8)
    [ball(m, h(d * .085, -.13, .36), S_(.115, .09, .09), wh, H, .01, 14, 9) for d in (-1, 1)]; ball(m, h(0, -.055, .445), S_(.05, .035, .035), "#ff8fa3", H, .008, 10, 7)
    [m.rod(h(d * .17, -.12 - .03 * i, .4), h(d * .56, -.04 - .1 * i, .34), .009 * s, C("#ffffff"), 0, 5) for d in (-1, 1) for i in (0, 1)]
    q.head, q.H, q.s, q.top, q.mouth, q.back = hp, H, s, hp + up * .7 * s, h(0, -.2, .45), g(0, .9, -.2); q.hand = {1: g(.14, .1, .4), -1: g(-.14, .1, .4)}; return q
def catwalk(m, t, a, b, t0, t1, **kw):
    """The cat strolls from a to b between t0 and t1, then sits."""
    a, b = V(*a), V(*b); u = sat((t - t0) / (t1 - t0)); d = b - a; y1 = kw.pop("yaw", atan2(d[0], d[2])); end = kw.pop("end", "sit")
    return cat(m, t, a + d * u, atan2(d[0], d[2]), "stand", walk=np.linalg.norm(d) * u + .01, **kw) if 0 < u < 1 else cat(m, t, a if u <= 0 else b, y1, "stand" if u <= 0 else end, **kw)
def bird(m, t, at, yaw=0, kind="pigeon", fly=0., e="normal", turn=0., nod=0., talk=False, s=1., seed=0, peck=0., hop=0., bread=False):
    """kind pigeon | crow | sparrow. fly 0 = standing, 1 = flapping in the air (at = middle of the body then). talk=True moves the beak with its own voice (crow "C", pigeon "P"). Stands 1 tall at s=1: pigeons look right at s .8, the crow at s 1.3."""
    at = V(*at) + up * hop; A = rot(yaw); c = kind == "crow"; body, wing, neck, beak, leg = {"crow": ("#50507a", "#37375a", "#5b5b8c", "#a39db8", "#6a6684"), "pigeon": ("#9aa6bd", "#77839d", "#3fa08a", "#ff9f5a", "#ff7a6b"), "sparrow": ("#c98d5a", "#8a5630", "#f4dfc0", "#ffb52e", "#8a5630")}[kind]
    S_ = lambda *v: tuple(x * s for x in v); k = _talk("C" if c else "P", t, True if talk is True else talk); y0 = .42 * (1 - fly); TT = A @ tilt(.9 * peck * abs(sin(t * 7 + seed))); g = lambda x, y, z: at + A @ (V(x, y, z) * s); v = lambda x, y, z: at + up * y0 * s + TT @ (V(x, y, z) * s)
    if fly < .5: [(m.rod(v(d * .11, -.1, .02), g(d * .11, .03, .05), .025 * s, C(leg), 0, 6), [m.rod(g(d * .11, .03, .05), g(d * .11 + x, .02, .05 + z), .02 * s, C(leg), 0, 5) for x, z in ((-.07, .13), (0, .16), (.07, .13))]) for d in (-1, 1)]
    ball(m, v(0, .05, -.02), S_(.27, .26, .38), body, TT @ tilt(-.35), .02, 18, 11); box(m, v(0, -.0, -.47), S_(.2, .05, .34), wing, TT @ tilt(.3), .014); ball(m, v(0, .28, .2), S_(.18, .25, .17), neck, TT @ tilt(.25), .014, 14, 10)
    f = sin(t * 17 + seed * 1.7)
    for d in (-1, 1):
        if fly > .02: w = TT @ roll(-d * (f * .85 + .1)); ball(m, v(d * .2, .16, -.02) + w @ V(d * .42 * s, 0, 0), S_(.46, .045, .24), wing, w, .016, 14, 7)
        else: ball(m, v(d * .24, .05, -.08), S_(.07, .2, .34), wing, TT @ tilt(-.3), .014, 14, 9)
    H = TT @ rot(turn) @ tilt(nod); hp = v(0, .56, .27); h = lambda x, y, z: hp + H @ (V(x, y, z)); ball(m, hp, S_(.2, .19, .2), body, H, .018, 16, 11); _eyes(m, h, H, e, t + seed * 3, seed * .13, .1 * s, .05 * s, .13 * s, .062 * s, "#ffcf3a" if c else "#ffffff", "#17121a"); _lids(m, h, H, e, .1 * s, .05 * s, .13 * s, .062 * s, body)
    L = .3 if c else .17; [solid(m, h(0, (-.035 - .0 * d) * s, .17 * s), [(.075 if c else .05) * s, .05 * s, .006], [0, L * .5 * s, L * s], beak, H @ tilt(pi / 2 + (.06 + .55 * k) * (1 if d else -.25)), .01, 9, .8) for d in (0, 1)]
    if bread: box(m, h(0, -.06 * s, (L + .22) * s), S_(.3, .2, .12), "#e9b76a", H, .012)
    q = Beast(); q.head, q.H, q.s, q.top, q.mouth = hp, H, s, hp + up * .32 * s, h(0, 0, (L + .2) * s); return q
def flock(m, t, c, n=14, r=4., kind="pigeon", s=.8, circle=1.2, seed=0, e="normal"):
    """n birds flying around the world point c."""
    for i in range(n): a = i * 2.399 + t * circle * (1 if i % 2 else .8); q = r * (.45 + .55 * ((i * 37 % 11) / 10)); bird(m, t, V(*c) + V(q * cos(a), 1.1 * sin(i * 1.9 + t * 1.3), q * .55 * sin(a)), atan2(-sin(a), .55 * cos(a)), kind, 1., e, s=s, seed=i + seed)
def squirrel(m, t, at, yaw=0, s=1., tie=True, e="angry", arm=0., col="#c4652e"):
    """Tiny furious lawyer squirrel, 1 tall. arm 0..1 raises a paw holding papers."""
    A = rot(yaw); g = lambda x, y, z: V(*at) + A @ (V(x, y, z) * s); S_ = lambda *v: tuple(x * s for x in v); ball(m, g(0, .34, 0), S_(.2, .3, .18), col, A); ball(m, g(0, .32, .1), S_(.13, .22, .1), "#ffe3c2", A, 0)
    P = [g(.04 * sin(t * 5 + u * 3), .1 + 1.15 * u, -.22 - .36 * sin(u * 2.6)) for u in np.linspace(0, 1, 7)]; tube(m, P, [x * s for x in (.08, .15, .2, .22, .22, .19, .1)], "#a84f22", .018, 10)
    H = A @ tilt(.05 * sin(t * 13)); hp = g(0, .78, .05); h = lambda x, y, z: hp + H @ V(x, y, z); ball(m, hp, S_(.23, .2, .2), col, H, .018); [ball(m, h(d * .14 * s, .2 * s, 0), S_(.05, .11, .05), col, H, .012, 10, 7) for d in (-1, 1)]; ball(m, h(0, -.05 * s, .15 * s), S_(.12, .08, .1), "#ffe3c2", H, .008, 12, 8); ball(m, h(0, 0, .25 * s), .03 * s, INKY, ink=0, n=8, k=6)
    _eyes(m, h, H, e, t, .4, .09 * s, .05 * s, .15 * s, .055 * s); _lids(m, h, H, e, .09 * s, .05 * s, .15 * s, .055 * s, col); k = abs(sin(t * 13)); ball(m, h(0, -.12 * s, .2 * s), S_(.04, .012 + .035 * k, .03), "#5b1530", H, 0, 8, 6)
    for d in (-1, 1): a = arm if d > 0 else 0; p = g(d * (.22 + .1 * a), .36 + .55 * a + .05 * sin(t * 13) * a, .2); rod(m, g(d * .15, .5, .04), p, .045 * s, col, .01, 8); ball(m, g(d * .1, .05, .12), S_(.07, .05, .12), "#a84f22", A, .012, 10, 7); (box(m, p + A @ V(0, .1 * s, .02), S_(.26, .34, .02), "#ffffff", A @ roll(.2 * sin(t * 13)), .01) if a > .3 else None)
    if tie: solid(m, g(0, .3, .2), [.01, .05 * s, .025 * s], [0, .08 * s, .26 * s], "#2f4fa8", A, .008, 7, .4)
    q = Beast(); q.head, q.top, q.s = hp, hp + up * .4 * s, s; return q
def bee(m, t, p, s=1., yaw=pi / 2, seed=0):
    p = V(*p); A = rot(yaw) @ roll(.12 * sin(t * 20 + seed)); g = lambda x, y, z: p + A @ (V(x, y, z) * s); ball(m, p, (.16 * s, .15 * s, .24 * s), "#ffc83a", A, .014, 16, 10); [solid(m, g(0, 0, z), [.1 * s, r * s, .1 * s], [-.035 * s, 0, .035 * s], INKY, A @ tilt(pi / 2), 0, 16) for z, r in ((-.06, .165), (.07, .158))]
    _eyes(m, lambda x, y, z: p + A @ V(x, y, z), A, "normal", t, seed * .2, .07 * s, .04 * s, .2 * s, .045 * s); f = sin(t * 60 + seed); [ball(m, g(d * .17, .17, -.02), (.16 * s, .02 * s, .09 * s), "#dff4ff", A @ roll(d * (.6 + .5 * f)), .008, 12, 6) for d in (-1, 1)]
def elephant(m, t, at, yaw=0, s=1., trunk=.5, e="normal", ears=.5, mouth=0., body=True):
    """Big friendly elephant; at = ground. Head centre 3.4 high at s=1, so a 2.4 high wall hides the body. trunk 0 = hanging, 1 = raised and trumpeting."""
    A = rot(yaw); g = lambda x, y, z: V(*at) + A @ (V(x, y, z) * s); S_ = lambda *v: tuple(x * s for x in v); c = "#8f9bb3"; H = A @ tilt(-.15 * trunk)
    if body: ball(m, g(0, 2.3, -1.7), S_(1.5, 1.5, 1.9), c, A); [cyl(m, g(x, 0, z), .42 * s, 1.5 * s, c) for x in (-.8, .8) for z in (-.6, -2.6)]
    hp = g(0, 3.4, 0); h = lambda x, y, z: hp + H @ V(x, y, z); ball(m, hp, S_(.95, .95, .85), c, H, .035)
    for d in (-1, 1): f = .35 + .45 * ears * (.5 + .5 * sin(t * 5)); R = H @ rot(-d * f); o = h(d * .8 * s, .15 * s, -.15 * s); ball(m, o + R @ V(d * .62 * s, -.05 * s, 0), S_(.72, .92, .1), c, R, .03); ball(m, o + R @ V(d * .6 * s, -.08 * s, .07 * s), S_(.52, .7, .07), "#f0b3bd", R, 0)
    P = [h(.12 * sin(t * 2 + u * 3) * u * s, (-.3 - (1.9 * u - 3.3 * trunk * u ** 1.6)) * s, (.75 + .75 * sin(u * 2.2)) * s) for u in np.linspace(0, 1, 8)]; tube(m, P, [x * s for x in np.linspace(.36, .17, 8)], c, .025, 12); [solid(m, h(d * .42 * s, -.45 * s, .65 * s), [.1 * s, .09 * s, .01], [0, .3 * s, .75 * s], "#fff6e0", H @ tilt(1.9), .016, 10) for d in (-1, 1)]
    _eyes(m, h, H, e, t, .3, .42 * s, .2 * s, .7 * s, .14 * s); q = Beast(); q.head, q.top, q.s, q.trunk = hp, hp + up * 1.1 * s, s, P[-1]; return q

# ---------- words in other scripts ----------
def word3(m, p, text, h=.5, col=INKY, R=eye3, lang="", depth=.03):
    """Solid letters in any language: lang "" (Latin), "ko" Korean, "ar" Arabic, "zh" Chinese. col may be a colour or C(colour, True) for glowing."""
    text3(m, p, text, h, col, R, depth, {"ko": "BlackHanSans-Regular", "ar": "Lalezar-Regular", "zh": "ZCOOLKuaiLe-Regular"}.get(lang, "Anton"))
def wordw(text, h=1., lang=""): return _rects(text, {"ko": "BlackHanSans-Regular", "ar": "Lalezar-Regular", "zh": "ZCOOLKuaiLe-Regular"}.get(lang, "Anton"))[1] * h
_rects = T_._rects
def bubble(m, p, text="", h=.4, lang="", col="#ffffff", ink=INKY, tail=-1, R=eye3, w=None, hh=None, k=1.):
    """Speech bubble centred at p, facing the camera; its tail points down to the left (tail=-1), right (1), middle (0) or is absent (None). k = pop-in 0..1 (use ease). Leave text "" and draw a prop in front of it at p+(0,0,.15)."""
    if k < .03: return
    p = V(*p); w = (w or (wordw(text, h, lang) if text else 1.2) + .55) * k; y = (hh or h + .45) * k
    for e, z, c in ((.035, 0, INK), (0, .03, C(col))):
        o = p + R @ V(0, 0, z); r = .2 * k; m.box(o, (w - 2 * r + 2 * e, y + 2 * e, .06), c, 0, R); m.box(o, (w + 2 * e, y - 2 * r + 2 * e, .06), c, 0, R); [m.ball(o + R @ V(a * (w / 2 - r), b * (y / 2 - r), 0), (r + e, r + e, .03), c, 0, R, 18, 7) for a in (-1, 1) for b in (-1, 1)]
        if tail is not None: solid(m, o + R @ V(tail * w * .28, -y / 2 + .03, 0), [(.17 + e) * k, .004], [0, (.42 + e) * k], col if e == 0 else INKY, R @ roll(pi - tail * .35), 0, 4, .25)
    if text: word3(m, p + R @ V(0, 0, .08), text, h * k, ink, R, lang)
GLY = [[(0, 0, 0, 1), (0, 1, .6, .7), (0, .5, .6, .2)], [(0, 0, .6, 1), (.6, 0, 0, 1), (.3, .5, .3, 1.1)], [(0, .2, .6, .2), (.3, .2, .3, 1), (0, .7, .3, 1), (.6, .7, .3, 1)], [(0, 0, .3, 1), (.3, 1, .6, 0), (.1, .4, .5, .4), (.3, 0, .3, .4)], [(0, 0, 0, .8), (0, .8, .6, .8), (.6, .8, .6, 0), (.3, .3, .3, 1.1)], [(0, .5, .6, .5), (.15, .1, .15, .9), (.45, .1, .45, .9)]]
def glyphs(m, p, rows=3, cols=6, s=.3, col=INKY, R=eye3, seed=0, glow=False):
    """Mysterious symbols nobody can read, rows x cols, centred at p."""
    for i in range(rows):
        for j in range(cols):
            o = V(*p) + R @ V((j - (cols - 1) / 2) * s * 1.05 - .3 * s, ((rows - 1) / 2 - i) * s * 1.45 - .5 * s, .03); [m.rod(o + R @ V(a * s, b * s, 0), o + R @ V(c * s, d * s, 0), .055 * s, C(col, glow), 0, 6) for a, b, c, d in GLY[(i * 7 + j * j + j + i * j + seed) % 6]]
def ledsign(m, p, text, h=.5, col="#ffb52e", w=None):
    """Glowing electronic sign (bus, exit). Faces +Z."""
    w = w or wordw(text, h) + .6; box(m, p, (w, h + .4, .16), "#1b1722"); text3(m, V(*p) + V(0, 0, .1), text, h, C(col, True))
def sign(m, p, text, h=.5, col="#2f7fb8", ink="#ffffff", R=eye3): board(m, p, text, h, col, ink, R, .2)

# ---------- small things ----------
def power(m, t, b, k=1., r=.95):
    """YOUR gift: small gold sparks circling the head of actor b. k 0..1 (fades out at the end)."""
    for i in range(7): a = t * 2.2 + i * 2 * pi / 7; q = b.head + V(cos(a) * r, .25 * sin(a * 2 + t) + .1, sin(a) * r * .8) * b.s; z = (.085 + .03 * sin(t * 9 + i)) * k; (k > .03) and [m.box(q, (z * 2, z * .55, .02), C("#ffe14d", True), 0, roll(x + t)) for x in (0, pi / 2)]
def steam(m, t, p, n=5, s=1.):
    for i in range(n): u = (t * .45 + i / n) % 1; m.ball(V(*p) + V(.13 * sin(u * 7 + i * 2), u * 1.1, 0) * s, .11 * s * sin(pi * u) + .01, C("#ffffff"), 0, eye3, 9, 6)
def soup(m, t, p, s=1., col="#f2a03d", hot=True):
    """Bowl of soup; p = bottom."""
    solid(m, p, [.01, .24 * s, .26 * s, .5 * s, .58 * s, .54 * s], [0, 0, .06 * s, .24 * s, .42 * s, .42 * s], "#d8434f", ink=.018, n=26); cyl(m, V(*p) + up * .33 * s, .5 * s, .05 * s, col, ink=0, n=26); [ball(m, V(*p) + V(.27 * cos(a), .4, .27 * sin(a)) * s, (.1 * s, .05 * s, .1 * s), c, ink=.008, n=10, k=7) for a, c in ((.4, "#49a35c"), (2.3, "#fff1d8"), (4.4, "#fff1d8"), (5.5, "#e8483f"))]
    if hot: steam(m, t, V(*p) + up * .5 * s, 5, s)
def dumpling(m, p, s=1.): p = V(*p); ball(m, p + up * .13 * s, (.25 * s, .15 * s, .16 * s), "#fff1d8", ink=.014, n=14, k=9); [ball(m, p + V(x * .1, .24 - .05 * abs(x), .0) * s, .05 * s, "#f3dcb4", ink=.006, n=8, k=6) for x in (-1.6, -.8, 0, .8, 1.6)]
def dumplingbox(m, p, s=1., open=False, R=eye3):
    """Takeaway box (.9 wide at s=1) with a dumpling on it; p = bottom centre."""
    p = V(*p); box(m, p + up * .3 * s, (.9 * s, .6 * s, .7 * s), "#ffffff", R, .02); m.box(p + R @ V(0, .3 * s, .36 * s), (.5 * s, .3 * s, .02), C(RED), 0, R); ball(m, p + R @ V(0, .29 * s, .38 * s), (.15 * s, .09 * s, .03 * s), "#fff1d8", R, .008, 12, 8)
    if open: [dumpling(m, p + V(x, .55, 0) * s, s * .9) for x in (-.25, 0, .25)]
    else: box(m, p + up * .63 * s, (.96 * s, .08 * s, .76 * s), "#f4e9d8", R, .016)
def boxstack(m, p, n=19, s=.6, cols=3, t=None):
    """n dumpling boxes piled up, cols next to each other; wobbles if t is given."""
    for i in range(n): r = i // cols; dumplingbox(m, V(*p) + V((i % cols - (cols - 1) / 2) * .98 * s + (0 if t is None else .05 * r * sin(t * 4) * s), r * .7 * s, .06 * sin(i * 3)), s)
def sock(m, p, s=1., R=eye3, col="#4aa8ff"): q = [V(*p) + R @ (V(*a) * s) for a in ((0, .5, 0), (0, .05, 0), (.06, -.12, 0), (.34, -.2, 0))]; tube(m, q, [x * s for x in (.17, .17, .18, .14)], col, .018, 12); [solid(m, V(*p) + R @ V(0, y * s, 0), [.18 * s, .2 * s, .18 * s], [-.05 * s, 0, .05 * s], "#ffffff", R, .01, 16) for y in (.46, .2)]
def onion(m, p, s=1.): solid(m, p, [.01, .2 * s, .3 * s, .27 * s, .12 * s, .04 * s, .01], [0, .02 * s, .18 * s, .34 * s, .5 * s, .62 * s, .78 * s], "#d98ac0", ink=.016, n=18); [rod(m, V(*p) + V(x * .1, .6, 0) * s, V(*p) + V(x * .25, .95, 0) * s, .03 * s, "#49a35c", .01, 7) for x in (-1, 0, 1)]
def sandwich(m, p, s=1., R=eye3): [box(m, V(*p) + R @ V(0, y * s, 0), (w * s, hh * s, .5 * s), c, R, .014) for y, w, hh, c in ((-.14, .74, .13, "#e9b76a"), (-.05, .8, .05, "#7fc24f"), (.0, .78, .06, "#e8483f"), (.06, .8, .05, "#ffd23c"), (.15, .74, .14, "#e9b76a"))]
def bone(m, p, s=1., R=eye3, col="#e9b76a"): p = V(*p); rod(m, p - R @ V(.22 * s, 0, 0), p + R @ V(.22 * s, 0, 0), .07 * s, col, .014, 10); [ball(m, p + R @ V(x * .25 * s, y * .07 * s, 0), .1 * s, col, ink=.014, n=12, k=8) for x in (-1, 1) for y in (-1, 1)]
def phone(m, p, R=eye3, s=1., col="#8fd3ee", face=None):
    """Phone .6 x 1.1 at s=1; face: a text or "call" (green) on the lit screen."""
    p = V(*p); box(m, p, (.6 * s, 1.1 * s, .08 * s), INKY, R, .014); m.box(p + R @ V(0, 0, .045 * s), (.5 * s, .94 * s, .02), C("#49c774" if face == "call" else col, True), 0, R); (face and face != "call") and text3(m, p + R @ V(0, 0, .065 * s), face, min(.3, .44 / wordw(face)) * s, INKY, R, .01)
def bigphone(m, p, w=4.2, h=5.2):
    """Giant phone frame standing in front of somebody, so it looks like a video call: p = floor point, opening w x h starts at y .5; stand the person 1.2 behind it. Red hang-up button below."""
    p = V(*p); t_ = .34; [box(m, p + V(d * (w / 2 + t_ / 2), h / 2 + .5, 0), (t_, h + 2 * t_, .3), INKY) for d in (-1, 1)]; box(m, p + V(0, .5 - t_ / 2, 0), (w, t_, .3), INKY); box(m, p + V(0, h + .5 + t_ / 2, 0), (w, t_, .3), INKY); ball(m, p + V(0, h + .5 + t_ / 2, .16), .07, "#4a4656", ink=0); [ball(m, p + V(x, .95, .12), (.3, .3, .08), c, ink=.02) for x, c in ((-.9, "#e8e8f2"), (0, "#e8303a"), (.9, "#e8e8f2"))]
def glasses3(m, p, s=1., R=eye3): [ball(m, V(*p) + R @ V(d * .2 * s, 0, 0), (.19 * s, .14 * s, .05 * s), "#14111c", R, .012) for d in (-1, 1)]; rod(m, V(*p) + R @ V(-.05 * s, .03 * s, 0), V(*p) + R @ V(.05 * s, .03 * s, 0), .025 * s, "#14111c", 0)
def mic(m, p, h=.7): p = V(*p); cyl(m, p, .13, .05, INKY, ink=.01, n=14); rod(m, p, p + V(0, h, .08), .025, "#39445e", .008, 8); ball(m, p + V(0, h + .05, .1), (.09, .12, .09), INKY, ink=.01, n=12, k=8)
def openbook(m, p, R=eye3, s=1., page=0, left="plant", right="glyphs"):
    """The big old open book (2.6 wide at s=1), pages facing +Z of R (lay it on a table with R=tilt(-1.1)). left/right: "plant" "glyphs" "soup" "star" or "" blank."""
    p = V(*p); q = lambda x, y, z=0.: p + R @ (V(x, y, z) * s); box(m, q(0, 0, -.1), (2.75 * s, 1.95 * s, .1 * s), "#7a4a26", R); [box(m, q(d * .65, 0, 0), (1.28 * s, 1.8 * s, .12 * s), "#f2dfae", R @ rot(-d * .06), .016) for d in (-1, 1)]; rod(m, q(0, -.9, .02), q(0, .9, .02), .035 * s, "#c9a86a", 0, 8)
    for d, k in ((-1, left), (1, right)):
        c = q(d * .65, 0, .08)
        if k == "glyphs": glyphs(m, c, 5, 5, .2 * s, "#5a3423", R, seed=page + 2)
        elif k == "plant": rod(m, q(d * .65, -.7, .1), q(d * .65 + .05, .35, .1), .03 * s, "#3f8f4a", 0, 7); [ball(m, q(d * .65 + x, y, .1), (.2 * s, .09 * s, .02), "#4f9f4a", R @ roll(x * 3), .008, 12, 6) for x, y in ((-.2, -.3), (.24, -.1), (-.2, .12))]; [ball(m, q(d * .65 + .05 + .15 * cos(a), .5 + .15 * sin(a), .11), (.11 * s, .11 * s, .03), ["#8d63c9", "#e07f9f"][page % 2], R, .008, 10, 6) for a in np.linspace(0, 5.2, 6)]; ball(m, q(d * .65 + .05, .5, .14), (.08 * s, .08 * s, .03), GOLD, R, .006, 10, 6)
        elif k == "star": [m.rod(q(d * .65, 0, .1), q(d * .65 + .5 * cos(a), .5 * sin(a), .1), .018 * s, C("#2f4fa8"), 0, 6) for a in np.linspace(0, 2 * pi, 13)]; ball(m, q(d * .65, 0, .11), (.2 * s, .2 * s, .03), GOLD, R, .01, 16, 7)
        elif k == "soup": ball(m, q(d * .65, -.1, .1), (.45 * s, .28 * s, .05), "#d8434f", R, .016, 20, 8); m.box(q(d * .65, .07, .12), (.9 * s, .12 * s, .1), C("#f2a03d"), 0, R); [rod(m, q(d * .65 + x, .2, .12), q(d * .65 + x + .07, .5, .12), .025 * s, "#8a5630", 0, 6) for x in (-.25, 0, .25)]
def globe(m, t, p, r=1., spin=.4):
    """Planet Earth."""
    R = tilt(.25) @ rot(t * spin); ball(m, p, r, "#3a8fd8", ink=.035, n=34, k=20)
    for a, b, w, h in ((.2, .35, .5, .34), (.5, -.25, .3, .42), (1.9, .45, .8, .3), (2.5, .1, .4, .3), (3.3, -.45, .32, .2), (4.3, .5, .45, .32), (4.8, -.2, .3, .46), (5.6, .7, .25, .15)): n = V(sin(a) * cos(b), sin(b), cos(a) * cos(b)); Q = align(n); ball(m, V(*p) + R @ n * r * .9, (w * r * .8, .16 * r, h * r * .9), "#5cb85a", R @ Q, 0, 16, 9)
def flagpole(m, t, p, cols=("#2f7fb8", "#ffffff", "#ffc83a"), h=4.6):
    """Flag of a made-up country (three stripes) on a pole."""
    p = V(*p); rod(m, p, p + up * h, .05, GOLD); ball(m, p + up * (h + .08), .1, GOLD); [box(m, p + V(.72 + .02 * sin(t * 3), h - .3 - .33 * i, .03 * sin(t * 4 + i)), (1.4, .33, .04), c, rot(.08 * sin(t * 2.4)), .012) for i, c in enumerate(cols)]
def subscribe(m, t, p, press=0., s=1.):
    """Big red SUBSCRIBE button; press 0..1 pushes it in."""
    p = V(*p); R = tilt(-.12); box(m, p - V(0, 0, .16 * s), (4.3 * s, 1.35 * s, .2 * s), "#ffffff", R, .04); box(m, p - V(0, 0, .16 * s * press), (4. * s, 1.1 * s, .3 * s), "#ff2b2b", R, .03); text3(m, p + R @ V(0, 0, (.17 - .16 * press) * s), "SUBSCRIBE", .58 * s, "#ffffff", R)
def sun(m, p, r=1.6): m.ball(V(*p), r, C("#ffd23c", True), 0, eye3, 26, 16)

# ---------- vehicles (drawn every frame; x = centre on the floor; d=1 drives right, -1 left) ----------
def _wheels(m, p, xs, r, z, t, v): [(cyl(m, V(*p) + V(x, r, e * z) - V(0, 0, .14 if e < 0 else 0), r, .26, "#23202c", tilt(pi / 2), .02, 22), cyl(m, V(*p) + V(x, r, e * z + .15 * e), r * .5, .14, "#c9d1de", tilt(pi / 2), .01, 14)) for x in xs for e in (-1, 1)]
def citybus(m, t, p, d=1, s=1., col="#e8483f", word=""):
    """City bus seen from the side, 9 long, 3.9 high. word = its front sign."""
    p = V(*p) + up * .03 * abs(sin(t * 9)); q = lambda x, y, z: p + V(x * d, y, z) * s; box(m, q(0, 2.1, 0), (9 * s, 3.3 * s, 2.6 * s), col, ink=.05); box(m, q(0, 1.15, 0), (9.06 * s, .3 * s, 2.66 * s), "#fff3dc", ink=0); [box(m, q(-3.3 + 1.55 * i, 2.75, 1.31), (1.3 * s, 1.15 * s, .06), C("#bfeaff", True), ink=.02) for i in range(4)]; box(m, q(3.2, 2.1, 1.31), (1.3 * s, 2.6 * s, .08), "#5a6b86"); box(m, q(4.45, 2.7, 0), (.16 * s, 1.4 * s, 2.2 * s), C("#bfeaff", True)); _wheels(m, p, (-2.7 * s, 2.5 * s), .55 * s, 1.18 * s, t, 1)
    if word: ledsign(m, q(-.6, 3.62, 1.36), word, .34 * s)
def truck(m, t, p, word="SOFÁ", d=1, s=1., col="#ffffff", ink="#c8202f"):
    """Delivery truck seen from the side, 8 long, with a huge word on it."""
    p = V(*p) + up * .03 * abs(sin(t * 11)); q = lambda x, y, z: p + V(x * d, y, z) * s; box(m, q(-1., 2.45, 0), (6. * s, 3.5 * s, 2.6 * s), col, ink=.05); text3(m, q(-1., 2.5, 1.36), word, min(1.9, 5.2 / wordw(word)) * s, ink); box(m, q(3.1, 1.75, 0), (1.9 * s, 2.3 * s, 2.5 * s), "#2f7fb8", ink=.05); box(m, q(3.5, 2.2, 1.27), (.9 * s, .9 * s, .06), C("#bfeaff", True)); _wheels(m, p, (-2.8 * s, 2.9 * s), .58 * s, 1.15 * s, t, 1)
def blackcar(m, t, p, d=1, s=1., col="#22202c"):
    """Long black government car, 6 long, seen from the side."""
    p = V(*p) + up * .02 * abs(sin(t * 12)); q = lambda x, y, z: p + V(x * d, y, z) * s; box(m, q(0, .95, 0), (6. * s, .9 * s, 2.3 * s), col, ink=.045); box(m, q(-.3, 1.75, 0), (3.5 * s, .8 * s, 2.05 * s), col, ink=.045); [box(m, q(x, 1.78, 1.03), (1.35 * s, .52 * s, .05), "#5a6b86", ink=.012) for x in (-1.1, .5)]; ball(m, q(2.98, 1., .7), .16 * s, C("#fff2b8", True)); ball(m, q(-2.98, 1., .7), .13 * s, C("#ff3a3a", True)); _wheels(m, p, (-1.95 * s, 1.95 * s), .5 * s, 1.05 * s, t, 1); rod(m, q(2.5, 1.4, .9), q(2.5, 2.1, .9), .02, GOLD, 0); m.box(q(2.25, 1.95, .9), (.45 * s, .28 * s, .02), C("#4aa8ff"))

# ---------- places (draw once, in world(m)) ----------
_lat = T_.lattice; glass = lambda m, p, w, h, sky="#9fdcf7": (box(m, p, (w + .3, h + .3, .14), "#fff6e0"), m.box(V(*p) + V(0, 0, .05), (w, h, .1), C(sky, True)))
def sofa(m, p, yaw=0, w=4.2, col="#2fa08d"):
    """Sofa facing +Z: seat top y 1.0, back top y 2.15 (.55 deep back at z -.6). p = floor centre."""
    p, R = V(*p), rot(yaw); q = lambda x, y, z: p + R @ V(x, y, z); box(m, q(0, .55, .1), (w, .6, 1.7), col, R); [box(m, q(x * w / 4.4, .92, .2), (w / 2.3, .26, 1.5), "#39b8a2", R) for x in (-1, 1)]; box(m, q(0, 1.25, -.68), (w, 1.8, .45), col, R)
    for d in (-1, 1): box(m, q(d * (w / 2 + .12), .85, .1), (.42, 1.2, 1.75), col, R); ball(m, q(d * w * .33, 1.35, -.2), (.42, .36, .2), "#ffc83a", R @ roll(d * .3)); [cyl(m, q(d * w * .44, 0, z), .07, .26, WOOD, ink=.01, n=10) for z in (-.6, .7)]
HDOOR, HWIN, HFRIDGE, HSOFA = V(5.6, 0, -4.36), V(-7.2, 0, -4.4), V(10.2, 0, -3.5), V(-.9, 0, -2.5)
def home(m, o=(0, 0, 0)):
    """YOUR living room. Front door at o+HDOOR (draw frontdoor() every frame), sofa at o+HSOFA facing us: the cat hides behind it with cat(m,t,cat_behind_sofa(o),pose="peek"). Low window at o+HWIN, fridge at o+HFRIDGE (note on its door at fridge_note(o)), round rug at o+(2,0,1.2), lamp, plant, tv. Free floor x -6..8, z -.8..5."""
    o = V(*o); room(m, o, 28, 9, 9, "#ffd9a0", "#e8a25a", 44, False); sofa(m, o + HSOFA); cyl(m, o + V(2., -.04, 1.3), 2.9, .07, "#7fb8d8", ink=.02, n=44); cyl(m, o + V(2., -.03, 1.3), 2.2, .07, "#fff3dc", ink=0, n=44); w = o + HWIN; glass(m, w + V(0, 3.5, 0), 3., 3.6)
    box(m, w + V(0, 1.62, .25), (3.6, .16, .6), "#fff6e0"); [box(m, w + V(d * 2.05, 3.6, .15), (.75, 4.4, .16), "#e07f5a") for d in (-1, 1)]; rod(m, w + V(-2.7, 5.85, .2), w + V(2.7, 5.85, .2), .06, GOLD); f = o + HFRIDGE; box(m, f + V(0, 2.3, 0), (2.3, 4.6, 1.7), "#eef3fb", ink=.04); box(m, f + V(0, 3.15, .87), (2.16, 2.7, .06), "#f8fbff"); box(m, f + V(0, .95, .87), (2.16, 1.5, .06), "#f8fbff"); [box(m, f + V(-.85, y, .95), (.09, hh, .09), "#8b97ad", ink=.012) for y, hh in ((3., 1.2), (1.2, .6))]
    box(m, o + V(12.9, 1.05, -3.6), (2.8, 2.1, 1.4), "#e8703a"); rod(m, o + V(2.75, 0, -3.5), o + V(2.75, 4.4, -3.5), .05, "#39445e"); solid(m, o + V(2.75, 4.2, -3.5), [.7, .4], [0, .8], "#fff2b8"); cyl(m, o + V(2.75, 0, -3.5), .4, .08, "#39445e"); poster(m, o + V(-.9, 5.1, -4.4), 2.3, 1.7, "#2f7fb8", "#ffcf4a"); d = o + HDOOR; box(m, d + V(0, 2.25, -.06), (3.2, 4.7, .16), "#fff6e0")
    solid(m, o + V(-4.3, 0, -3.4), [.01, .34, .45, .4], [0, 0, .7, .7], "#e07f5a"); [ball(m, o + V(-4.3 + .55 * sin(i * 2.4), 1.35 + .33 * i, -3.4 + .2 * cos(i * 2)), (.5, .2, .3), "#3f8f4a", roll(.8 * sin(i * 2.4)), .018, 12, 8) for i in range(6)]; cyl(m, o + V(2.9, 0, -2.1), .72, .2, "#8d63c9", n=26); cyl(m, o + V(2.9, .12, -2.1), .55, .1, "#ffd9e6", ink=0, n=26)
def cat_behind_sofa(o=(0, 0, 0), x=-1.1): return V(*o) + HSOFA + V(x, 2.2, -1.02)
def fridge_note(o=(0, 0, 0)): return V(*o) + HFRIDGE + V(.15, 3.35, .95)
def frontdoor(m, t, o=(0, 0, 0), open=0., knock=0., col="#c8202f"):
    """The red front door of home(o): open 0..1 swings in; knock 0..1 shakes it. Handle on its left."""
    d = V(*o) + HDOOR + V(1.3, 0, .1); R = rot(open * 1.9 + .03 * knock * sin(t * 60)); m.box(V(*o) + HDOOR + V(0, 2.2, .03), (2.6, 4.4, .04), C("#fff2c0", True)) if open > .02 else None
    q = lambda x, y, z: d + R @ V(x, y, z); box(m, q(-1.3, 2.2, 0), (2.6, 4.4, .14), col, R); [box(m, q(-1.3, y, .08), (1.8, 1.5, .05), "#d8434f", R, .012) for y in (1.25, 3.15)]; ball(m, q(-2.35, 2.05, .2), .12, GOLD); ball(m, q(-1.3, 3.3, .13), .07, INKY, ink=.02, n=12, k=8)
def outside(m, o=(0, 0, 0)):
    """In front of YOUR house: cream wall, red front door with a step at o+(4.5,0,0) (stand at o+(4.5,.3,1.4)), YOUR open window low on the left at o+(-3.5,1.3..4,0) (climb out through x -3.5), round bush under it at o+(-3.5,0,1.5), path, mailbox, trees. Free ground x -7..8, z 2..7."""
    o = V(*o); ground(m, "#8ccb63", o, 50, n=12); box(m, o + V(0, 4.5, -2), (18, 9, 4), "#fff0cf", ink=.05); box(m, o + V(0, 9.1, -1.7), (19, .5, 5.2), "#8d4a7a", ink=.04); box(m, o + V(4.5, 2.4, .04), (2.9, 4.4, .14), "#fff6e0"); box(m, o + V(4.5, 2.3, .12), (2.3, 4., .1), RED); ball(m, o + V(3.65, 2.2, .25), .1, GOLD); box(m, o + V(4.5, .13, 1.1), (3.4, .28, 2.), "#cfc8d6")
    w = o + V(-3.5, 2.7, 0); box(m, w, (3.3, 3.1, .2), "#fff6e0"); m.box(w + V(0, 0, .08), (2.8, 2.6, .1), C("#ffe2a8", True)); [box(m, w + V(d * 2., 0, .5), (.16, 2.7, 1.1), "#fff6e0", rot(d * .9)) for d in (-1, 1)]; box(m, w + V(0, -1.6, .25), (3.5, .16, .6), "#fff6e0"); [ball(m, o + V(-3.5 + x, .55, 1.5 + z), (.95, .75, .7), "#3f8f4a", ink=.03) for x, z in ((-1.1, 0), (0, .25), (1.1, 0))]
    for x in (-.2, 7.6): glass(m, o + V(x, 6.4, .02), 1.8, 1.9)
    glass(m, o + V(-5.6, 6.4, .02), 1.8, 1.9); m.box(o + V(4.5, .012, 6), (2.4, .03, 9), C("#ecd9ae")); rod(m, o + V(7.3, 0, 2.6), o + V(7.3, 1.5, 2.6), .07, WOOD); box(m, o + V(7.3, 1.75, 2.6), (.6, .5, .9), "#2f7fb8"); tree(m, o + V(-11.5, 0, -1), 7.5); tree(m, o + V(12, 0, -1.5), 8.5); clouds(m, o[2] - 42)
BSIGN = V(0, 5.75, -2.2)
def bus(m, o=(0, 0, 0)):
    """Inside the city bus, camera on the +z side. One long row of seats along the windows: sit people at bus_seat(i,o), i=0..8 (i=4 is the middle), yaw 0, seat=1.15. Aisle to stand in: z .3..2.5, x -8..8. Yellow poles at x -5.1,-1.7,1.7,5.1 (z -.75). Draw bus_view(m,t,o) every frame for the moving street; the electronic sign is at o+BSIGN: ledsign(m,o+BSIGN,"MIRA",.55)."""
    o = V(*o); [m.box(o + V(0, -.06, i * .8 - 2), (22, .12, .78), C("#77808f" if i % 2 else "#6c7584")) for i in range(9)]; box(m, o + V(0, 1.25, -2.5), (22, 2.5, .3), "#2f8f9f"); box(m, o + V(0, 7.2, -2.5), (22, 4.5, .3), "#fff3dc"); [box(m, o + V(x, 3.7, -2.5), (.34, 2.6, .34), "#fff3dc") for x in (-10.2, -6.8, -3.4, 0, 3.4, 6.8, 10.2)]; box(m, o + V(0, 2.5, -2.35), (22, .14, .5), "#8b97ad")
    for i in range(9): x = -6.4 + 1.6 * i; box(m, o + V(x, .95, -1.55), (1.46, .36, 1.3), ORANGE); box(m, o + V(x, 1.85, -2.15), (1.46, 1.5, .22), ORANGE)
    box(m, o + V(0, .4, -1.7), (14.6, .7, .9), "#39445e"); [rod(m, o + V(x, 0, -.75), o + V(x, 6.9, -.75), .055, "#ffd23c") for x in (-5.1, -1.7, 1.7, 5.1)]; rod(m, o + V(-10, 5.9, -.4), o + V(10, 5.9, -.4), .05, "#c9d1de")
    for d in (-1, 1): box(m, o + V(d * 10.9, 3.4, -.2), (.3, 6.9, 4.8), "#2f8f9f")
def bus_seat(i, o=(0, 0, 0)): return V(*o) + V(-6.4 + 1.6 * i, 0, -1.35)
def bus_view(m, t, o=(0, 0, 0), speed=6., straps=True):
    """Street sliding past the bus windows + swinging handles. speed 0 = the bus has stopped."""
    o = V(*o); m.box(o + V(0, 4., -14), (60, 12, .1), C("#9fdcf7", True)); m.box(o + V(0, -.5, -9), (60, 1., 8), C("#9a94a8"))
    for i in range(9): x = (i * 5.2 - t * speed * .7) % 46.8 - 23.4; h = 5 + (i * 7 % 5); m.box(o + V(x, h / 2, -12), (4.3, h, 2), C(["#e8a25a", "#d8736a", "#7fb8d8", "#c9a0d8", "#f0c96a"][i % 5])); [m.box(o + V(x + a, y, -10.95), (.7, .8, .05), C("#fff2c0", True)) for a in (-1.2, 0, 1.2) for y in np.arange(2.6, h - .5, 1.5)]
    for i in range(5): x = (i * 7.3 + 3 - t * speed) % 36.5 - 18; m.ball(o + V(x, 3.7, -7), (1.4, 1.5, 1.), C("#4f9f4a"), 0, eye3, 14, 9); m.rod(o + V(x, 0, -7), o + V(x, 3, -7), .2, C("#7a4a2a"), 0, 7)
    if straps: [(rod(m, o + V(x, 5.9, -.4), o + V(x + .12 * sin(t * 2.6 + x), 5.2, -.4), .03, "#39445e", .008, 7), ball(m, o + V(x + .13 * sin(t * 2.6 + x), 5.05, -.4), (.17, .17, .05), "#ffd23c", ink=.014, n=14, k=7)) for x in (-7, -3.4, 3.4, 7)]
def restaurant(m, o=(0, 0, 0)):
    """Dumpling restaurant. Open kitchen at the left behind a counter (top y 1.9): the cook stands at cook_spot(o). YOUR table (top y 1.35) at o+(1.5,0,.6): sit at o+(1.5,0,-.55), seat=1.0. The kid's table at o+(7,0,.6): sit at o+(7,0,-.55) (kid seat=1.25). Red lanterns. Door at the far right."""
    o = V(*o); room(m, o, 30, 9, 9, "#f2b46a", "#a3312c", "#c98d5a", False); box(m, o + V(-6.3, 4.1, -4.42), (8.6, 3.6, .1), "#8a5630"); m.box(o + V(-6.3, 4.1, -4.35), (8.1, 3.1, .06), C("#ffeec0", True)); [box(m, o + V(-6.3, y, -4.1), (8., .1, .6), "#c9d1de", ink=.014) for y in (3.5, 4.7)]; [solid(m, o + V(-9.5 + i * 1.05, y, -4.1), [.01, .25, .32, .3], [0, 0, .3, .34], c, ink=.014, n=14) for i, (y, c) in enumerate(((3.55, "#d8434f"), (4.75, "#ffffff"), (3.55, "#4aa8ff"), (3.55, "#ffffff"), (4.75, "#d8434f"), (3.55, "#ffc83a"), (4.75, "#4aa8ff")))]
    box(m, o + V(-6.3, .92, -1.6), (8.6, 1.84, 1.1), "#a3312c"); box(m, o + V(-6.3, 1.9, -1.6), (8.9, .14, 1.4), "#fff3dc"); [box(m, o + V(-9.6 + 2.2 * i, .95, -1.02), (1.7, 1.2, .05), "#c8434a", ink=.012) for i in range(4)]
    for x in (1.5, 7.): longtable(m, o + V(x, 0, .6), 3.2, "#c98b45", 1.35, 1.5); bench(m, o + V(x, 0, -.75), 0, 2.4, .92)
    for x in (-3.2, 1.5, 7., 11.4): rod(m, o + V(x, 9, -1.6), o + V(x, 7.1, -1.6), .03, INKY, 0); ball(m, o + V(x, 6.5, -1.6), (.62, .55, .62), C("#ff4a3a", True), ink=.03); [cyl(m, o + V(x, y, -1.6), .3, .12, GOLD, ink=.012, n=16) for y in (5.88, 7.)]; rod(m, o + V(x, 5.9, -1.6), o + V(x, 5.3, -1.6), .05, GOLD, .01, 6)
    box(m, o + V(4.2, 5., -4.4), (2.6, 2.1, .1), RED); word3(m, o + V(4.2, 5., -4.3), "好味", .95, "#ffd23c", eye3, "zh"); glass(m, o + V(9.4, 4.4, -4.4), 3.2, 2.8); cyl(m, o + V(-8.6, 1.97, -1.6), .5, .55, "#c9d1de", n=20)
def cook_spot(o=(0, 0, 0), x=-6.3): return V(*o) + V(x, .35, -2.9)
PWIN = V(0, 0, -5.4)
def summit(m, o=(0, 0, 0)):
    """Grand meeting room. Long table along x at o (top y 1.35, 8 wide): the two presidents sit at pres_spot(0,o) (left, yaw 1.2) and pres_spot(1,o) (right, yaw -1.2), seat=1.15. YOU sit in the middle behind it: o+(0,0,-1.5), seat=1.25. Huge window behind YOU: draw bigwindow(m,t,o,open). Double door at the right, o+(9.2,0,-5.3), the sign goes above it: sign(m,o+V(9.2,5.5,-5.2),"DERRIÈRE",.62). Flags: flagpole(m,t,o+(-5.5,0,-4.6)), (5.5,...). Staff stand along z -3.6, x -8..-3 and 3..7."""
    o = V(*o); room(m, o, 30, 11, 11, "#7fa6c9", "#3a5f8f", 44, False); m.box(o + V(0, .012, 1), (19, .03, 9), C("#a3212c")); m.box(o + V(0, .016, 1), (18, .03, 8), C("#c8434a")); longtable(m, o, 8., "#6b3d22", 1.35, 2.)
    for x in (-11.5, -6.7, 13.): solid(m, o + V(x, 0, -4.9), [.62, .62, .45, .42, .42, .45, .62, .62], [0, .4, .5, 2, 7, 8.4, 8.5, 9], "#fff6e0", n=22)
    d = o + V(9.2, 0, -5.42); box(m, d + V(0, 2.4, 0), (3.9, 5., .2), GOLD); [(box(m, d + V(e * .87, 2.3, .1), (1.68, 4.6, .12), "#8a5630"), ball(m, d + V(e * .2, 2.2, .24), .1, GOLD), [box(m, d + V(e * .87, y, .18), (1.1, 1.5, .04), "#a06a3c", ink=.012) for y in (1.2, 3.3)]) for e in (-1, 1)]; [mic(m, o + V(x, 1.35, .35)) for x in (-2.9, 0, 2.9)]; solid(m, o + V(0, 11, 1), [.05, 1.3, 1.2, .05], [-2.2, -1.9, -1.6, -.9], GOLD, n=26)
def pres_spot(i, o=(0, 0, 0)): return V(*o) + V((-4.9, 4.9)[i], 0, -.1)
def bigwindow(m, t, o=(0, 0, 0), open=0., dawn=False):
    """The tall window of summit(o) behind YOU; open 0..1 swings both halves in, curtains blow."""
    w = V(*o) + PWIN; m.box(w + V(0, 4.4, 0), (4.6, 5.6, .1), C("#ffd9a0" if dawn else "#bfeaff", True)); [box(m, w + V(d * 2.45, 4.4, .1), (.3, 6., .3), CREAM) for d in (-1, 1)]; [box(m, w + V(0, y, .1), (5.2, .3, .4), CREAM) for y in (1.5, 7.3)]
    for d in (-1, 1): R = rot(-d * 1.5 * open); h = w + V(d * 2.3, 4.4, .2); [box(m, h + R @ V(-d * x, y, 0), sz, CREAM, R, .012) for x, y, sz in ((.1, 0, (.16, 5.6, .1)), (2.2, 0, (.16, 5.6, .1)), (1.15, 2.7, (2.2, .16, .1)), (1.15, -2.7, (2.2, .16, .1)), (1.15, 0, (2.2, .1, .08)))]; P = [w + V(d * (2.9 + .15 * sin(t * 2 + u * 3) - .0 * u), 7.4 - 6.2 * u, .5 + open * (.9 * u + .35 * u * sin(t * 5 + u * 4))) for u in np.linspace(0, 1, 6)]; tube(m, P, [.28, .34, .4, .44, .46, .44], "#d8434f", .02, 10)
LWIN, LDOOR = V(-3.4, 4.5, -3.9), V(4.6, 0, -3.95)
def lockedroom(m, o=(0, 0, 0)):
    """Grey locked room: desk at o (top y 1.35), YOU sit behind it at o+(0,0,-1.3), seat=1.1, hanging lamp; TINY window at o+LWIN with a ledge: the crow stands at crow_spot(o). Steel door at o+LDOOR: draw steeldoor(m,t,o,open); above it the green exit sign: ledsign(m,o+LDOOR+V(0,5.2,.1),"DIE",.6,"#5dff8f"). Free floor x -5..5, z .8..5."""
    o = V(*o); room(m, o, 17, 8, 8.5, "#8f9bb0", "#5f6c86", "#7a8296", False); longtable(m, o, 3.8, "#5a4a3a", 1.35, 1.6); rod(m, o + V(0, 8.5, .2), o + V(0, 6.3, .2), .03, INKY, 0); solid(m, o + V(0, 5.8, .2), [.8, .25, .05], [0, .5, .55], "#3f8f8a"); m.ball(o + V(0, 5.8, .2), .24, C("#fff2b8", True)); w = o + LWIN; box(m, w, (1.9, 1.7, .2), "#39445e"); m.box(w + V(0, 0, .08), (1.6, 1.4, .1), C("#ffcfa0", True)); box(m, w + V(0, -.86, .3), (2.2, .14, .7), "#39445e")
    [box(m, o + V(x, y, -3.98), (1.5, .9, .03), "#98a4b8", ink=.01) for x, y in ((-6.4, 5.8), (1.1, 6.4), (-.6, 3.1), (7.2, 3.5))]; box(m, o + V(-6.6, 1., -3.2), (1.9, 2., 1.2), "#5f6c86"); [box(m, o + V(-6.6, y, -2.58), (1.7, .55, .04), "#7a8699", ink=.01) for y in (.4, 1., 1.6)]; box(m, o + LDOOR + V(0, 2.3, 0), (3., 4.8, .14), "#39445e")
def crow_spot(o=(0, 0, 0)): return V(*o) + LWIN + V(0, -.79, .35)
def steeldoor(m, t, o=(0, 0, 0), open=0.):
    d = V(*o) + LDOOR + V(1.25, 0, .12); R = rot(open * 1.9); q = lambda x, y, z: d + R @ V(x, y, z); (open > .02) and m.box(V(*o) + LDOOR + V(0, 2.3, .09), (2.5, 4.5, .02), C("#fff2c0", True)); box(m, q(-1.25, 2.25, 0), (2.5, 4.5, .18), "#6b7890", R); [ball(m, q(-1.25 + x * 1.05, 2.25 + y * 2., .1), .07, "#c9d1de", ink=.01, n=8, k=6) for x in (-1, 1) for y in (-1, -.33, .33, 1)]; box(m, q(-1.25, 3.3, .1), (1., .5, .04), "#22202c", R, .012); box(m, q(-2.2, 2.1, .16), (.22, .5, .16), "#c9d1de", R, .012)
def skyline(m, o, n=13, z=-34, seed=2, gap=5.4):
    for i in range(n): h = 8 + (i * 7 + seed * 3) % 9; x = (i - n / 2) * gap; box(m, V(*o) + V(x, h / 2, z - (i % 3) * 3), (4.2, h, 3), ["#8fb4d8", "#a9a0d0", "#7fa6c9", "#b8c9e0"][i % 4], ink=0)
ZOO = V(13.5, 0, -6.2)
def park(m, o=(0, 0, 0)):
    """Sunny city park. Path along x (z 0..3). Bench at o+(0,0,-1.4), seat top y 1.0: sit at o+(x,0,-1.05), x -1.2..1.2, seat=1.0. Trees behind, lamp posts, flower bed with bees at o+(-8,0,-1.6), pond at o+(-15,0,-3), zoo: brick wall 2.5 high from o+(9.5) to (18), elephants stand at elephant_spot(0|1,o). Free ground x -12..18, z -.3..6. To run: go(m,t,YOU,o+(-6,0,1.5),o+(4,0,1.5),t0,t1,run=True) and move the camera along."""
    o = V(*o); ground(m, "#86c85e", o, 70, n=14); skyline(m, o); m.box(o + V(2, .012, 1.5), (80, .03, 3.4), C("#ecd9ae")); [m.box(o + V(2, .016, 1.5 + d * 1.75), (80, .05, .14), C("#cdb98a")) for d in (-1, 1)]
    b = o + V(0, 0, -1.4); [box(m, b + V(0, .96, z), (3.9, .1, .28), "#c4803f", ink=.016) for z in (-.3, .05, .4)]; [box(m, b + V(0, y, -.55), (3.9, .3, .09), "#c4803f", ink=.016) for y in (1.4, 1.85)]; [(box(m, b + V(x, .48, 0), (.14, .96, 1.), "#39445e", ink=.014), box(m, b + V(x, 1.5, -.48), (.14, 1.2, .12), "#39445e", ink=.014)) for x in (-1.6, 1.6)]
    for x, z, h in ((-4.6, -4.5, 7.5), (4.4, -4.8, 8.), (-11, -7, 9), (0, -9, 9.5), (7.6, -9.5, 9), (-18, -5, 8), (21, -5, 8.5), (-6, -13, 10), (26, -8, 10)): tree(m, o + V(x, 0, z), h)
    for x in (-3., 6.7, -13.): rod(m, o + V(x, 0, -.9), o + V(x, 4.5, -.9), .07, "#39445e"); m.ball(o + V(x, 4.75, -.9), .28, C("#fff2b8", True))
    for i in range(16): x, z = -8 + 2. * sin(i * 2.4) * (i / 16) ** .5, -1.9 + .75 * cos(i * 2.4) * (i / 16) ** .5; rod(m, o + V(x, 0, z), o + V(x, .7, z), .03, "#3f8f4a", 0, 6); [ball(m, o + V(x + .13 * cos(a), .78 + .13 * sin(a), z), (.1, .1, .05), ["#ff7aa8", "#ffffff", "#ff8f3a", "#b98aff"][i % 4], ink=.01, n=8, k=6) for a in np.linspace(0, 5, 5)]; ball(m, o + V(x, .78, z + .05), .07, GOLD, ink=0, n=8, k=6)
    cyl(m, o + V(-15, -.03, -3.5), 3.6, .05, "#5ab4e8", ink=.06, n=40); w = o + ZOO; box(m, w + V(0, 1.25, 1.), (9.5, 2.5, .5), "#c4694a", ink=.04); box(m, w + V(0, 2.6, 1.), (9.9, .22, .8), "#fff3dc"); [m.box(w + V(-4.2 + (i % 10) * .95 + .4 * (i // 10 % 2), .35 + .42 * (i // 10), 1.26), (.8, .05, .02), C("#a3502f")) for i in range(50)]; clouds(m, o[2] - 55)
def elephant_spot(i, o=(0, 0, 0)): return V(*o) + ZOO + V((-2.3, 2.5)[i], 0, -.3)
def city(m, o=(0, 0, 0)):
    """City street along x: pavement z -2.5..1.5, road z 2..8 (cars at z 4.5), tall coloured houses behind, bus stop at o+(-3,0,-1.2), and the GREAT WHITE BUILDING with columns at o+(22,0,-9) (its stairs end at z -3.5). Free pavement x -12..30."""
    o = V(*o); ground(m, "#b9b2c6", o, 70, n=10); m.box(o + V(8, .01, 5), (120, .03, 6.4), C("#6c7080")); [m.box(o + V(-46 + i * 3.6, .03, 5), (1.7, .02, .16), C("#fff6e0")) for i in range(32)]; box(m, o + V(8, .04, 1.65), (120, .2, .3), "#e8e2ee", ink=.01); skyline(m, o, 20, -30)
    for i, (w, h, c) in enumerate(((6, 9, "#e8a25a"), (5.4, 12, "#7fb8d8"), (6.2, 8, "#d8736a"), (5.2, 11, "#f0c96a"), (5.6, 9.5, "#9fcf9a"))):
        x = -17 + i * 6.1; p = o + V(x, 0, -5.4); box(m, p + up * h / 2, (w, h, 5), c, ink=.045); [glass(m, p + V(a * w * .26, y, 2.53), 1.1, 1.25) for a in (-1, 1) for y in np.arange(4.9, h - .6, 2.2)]; box(m, p + V(0, 3.55, 2.9), (w * .92, .3, 1.1), ["#d8434f", "#2f7fb8", "#49a35c", "#8d63c9", "#e88a1c"][i], tilt(.25)); glass(m, p + V(-.9, 1.75, 2.53), 2.3, 2.1); box(m, p + V(1.55, 1.5, 2.55), (1.25, 3., .12), WOOD)
    s = o + V(-3, 0, -1.2); [rod(m, s + V(x, 0, -.5), s + V(x, 4., -.5), .06, "#39445e") for x in (-1.7, 1.7)]; box(m, s + V(0, 4.05, 0), (4., .16, 1.6), "#2f8f9f"); m.box(s + V(0, 2.2, -.55), (3.2, 2.6, .05), C("#cfe9f4")); box(m, s + V(0, .9, -.2), (2.8, .14, .7), ORANGE); [box(m, s + V(x, .45, -.2), (.14, .8, .5), "#39445e", ink=.012) for x in (-1.1, 1.1)]; rod(m, s + V(2.6, 0, .6), s + V(2.6, 3.7, .6), .05, "#39445e"); box(m, s + V(2.6, 3.9, .6), (1., .8, .1), "#2f7fb8"); text3(m, s + V(2.6, 3.9, .68), "BUS", .4, "#ffffff")
    b = o + V(22, 0, -9); box(m, b + V(0, 4.6, -3), (18, 9.2, 5), "#fbf7ee", ink=.05); [solid(m, b + V(x, 1.2, .7), [.6, .6, .45, .42, .45, .6, .6], [0, .3, .4, 3, 5.9, 6., 6.4], "#ffffff", ink=.03, n=20) for x in (-7.2, -4.3, -1.5, 1.5, 4.3, 7.2)]; box(m, b + V(0, 8., .5), (17.4, 1., 2.6), "#fbf7ee", ink=.04); solid(m, b + V(0, 8.5, .3), [9.4, .01], [0, 3.2], "#fbf7ee", eye3, .05, 4, .2); [box(m, b + V(0, .2 + .2 * i, 3.6 - .75 * i), (17 - .6 * i, .4 + .1 * i, 2.4), "#e8e2ee", ink=.02) for i in range(5)]; box(m, b + V(0, 3., -.42), (2.6, 3.8, .1), WOOD); clouds(m, o[2] - 55)
def studio(m, o=(0, 0, 0), wall="#4aa8d8", floor="#3a86b0"):
    """Empty bright set for ideas (globe, words, comparisons): smooth wall and floor in one colour family."""
    o = V(*o); m.box(o + V(0, 7, -5), (46, 18, .2), C(wall)); m.box(o + V(0, -.06, 10), (46, .12, 30), C(floor)); [ball(m, o + V(-9 + i * 4.6, 7.2 + 1.3 * sin(i * 2), -4.85), (1. + .3 * (i % 2), 1. + .3 * (i % 2), .03), C("#ffffff") if i % 3 == 0 else C(wall), ink=0) for i in range(0)]

# ---------- film ----------
class MFilm(TFilm):
    """TFilm + F.clock((t, 24, "HOUR"), (t2, 23, "HOUR")): the red counter top right, "23 HOURS LEFT"; units HOUR, MINUTE, SECOND. Same unit on both sides = it counts smoothly; to jump, write two keys .01 apart."""
    def shot(self, start, cams, light="sunny", **k):
        """"noon" shines almost along the back walls and turns every wall brown: modern films use "sunny" in its place."""
        return super().shot(start, cams, "sunny" if light == "noon" else light, **k)
    def clock(self, *keys):
        k = []
        for a in keys:
            if k and k[-1][2] != a[2]: k.append((a[0] - .002, k[-1][1], k[-1][2]))
            k.append(tuple(a))
        self.day = k
    def every(self, fn):
        """fn(m, t) is drawn in EVERY shot before the shot's own things: use it for the front door, the bus window view, flags, lanterns."""
        self.ev = fn
    def scene(self, world, music=0):
        if getattr(self, "ev", None):
            for s in self.shots: s["name"], s["fn"] = s["name"], (lambda m, t, u, f=s["fn"]: (self.ev(m, t), f(m, t, u)))
        return super().scene(world, music)
