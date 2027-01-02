"""Tudor kit: King Henry, his six wives, YOU, the palace and every prop, on top of kit.py. `from tudor import *` gives you everything in kit.py too.
Units: an adult is about 3.4 tall, +Y up, yaw 0 faces +Z (the camera). Widescreen picture."""
from functools import lru_cache
import engine.characters as _ch
import kit
from kit import *
from engine.characters import _hair
from PIL import Image, ImageDraw, ImageFont
GOLD, RED, CREAM, WOOD = "#ffc83a", "#c8202f", "#fff3dc", "#8a5630"

# ---------- cast ----------
HENRY = who("Henry", "#ffd0ae", "#b81f2b", "#ffb429", "#e8701e", "#ff8d7b")
ARAGON = who("Aragon", "#ffd9b8", "#2b4fa8", "#ffc83a", "#b5532a")          # wife 1, blue
BOLEYN = who("Boleyn", "#f6cfa8", "#1f8a55", "#ffc83a", "#2a1a20")          # wife 2, green
SEYMOUR = who("Seymour", "#ffe3cc", "#e07f9f", "#fff3dc", "#f0c060")        # wife 3, pink
CLEVES = who("Cleves", "#ffd9b8", "#c8202f", "#ffc83a", "#a5602c")          # wife 4, red + gold ring headdress. She is the secret narrator.
HOWARD = who("Howard", "#ffdcc4", "#8d63c9", "#ffe28a", "#c9662e")          # wife 5, purple (a teenager)
PARR = who("Parr", "#ffd9b8", "#1793a5", "#ffc83a", "#c4552b")              # wife 6, teal
RIZZLY = who("Rizzly", "#f0d2b4", "#2b2a3c", "#8b8fa8", "#5b5560", "#e9a08f")   # Wriothesley, the villain: black robe, gold chain
SOMERS = who("Somers", "#f3c198", "#3f9a4f", "#e8483f", "#6b4326")          # the jester
GUARDS = [who("g0", "#f3c198", "#d3262f", "#ffc83a", "#3a2230"), who("g1", "#c98d62", "#d3262f", "#ffc83a", "#20151c"), who("g2", "#ffd9b0", "#d3262f", "#ffc83a", "#8a4a22")]
COURT = [who("k0", "#ffd9b0", "#3a6ea8", "#ffe9c4", "#5a3423"), who("k1", "#e0a878", "#a8632f", "#fff0d0", "#20151c"), who("k2", "#8f5b3f", "#4f8f6a", "#f7e6a0", "#170f16"),
         who("k3", "#ffe0c8", "#a8527f", "#fff4e0", "#b5602c"), who("k4", "#f0c090", "#6a5aa8", "#ffe0a0", "#553322"), who("k5", "#ffd2a8", "#c97a2a", "#fff4e0", "#3a2230")]
COOK = who("Cook", "#f3b98a", "#f4f1e6", "#c9c2b0", "#5a3423"); ENVOY = who("Envoy", "#e9b48a", "#39405e", "#ffc83a", "#2c2320"); DENNY = who("Denny", "#ffd2a8", "#7a5236", "#ffe0a0", "#b9b3ab")
JUDGE = who("Judge", "#ffdcc0", "#d3262f", "#fff4e0", "#d9d5d0")
WIVES = {1: ARAGON, 2: BOLEYN, 3: SEYMOUR, 4: CLEVES, 5: HOWARD, 6: PARR}
SIZE = {"Henry": 1.12, "You": .88, "Howard": .9, "Cleves": .96, "Aragon": .98, "Boleyn": .98, "Seymour": .96, "Parr": .98, "Rizzly": 1.05, "Somers": .92}
VOICE = {"Henry": "H", "Rizzly": "W", "Parr": "P"}
kit.LOOK.update({"You": ("hair", "tuft", "hoodie"), "Henry": ("kinghair", "crown", "brows", "kingbeard", "kingcoat"),
    "Aragon": ("hair", "bob", "gable", "gown", "panel", "sleeves", "crossneck"), "Boleyn": ("hair", "bob", "french", "gown", "panel", "sleeves", "bpearls"),
    "Seymour": ("hair", "gable", "gown", "panel", "sleeves", "pearls"), "Cleves": ("hair", "buns", "halo", "gown", "panel", "sleeves", "crossneck"),
    "Howard": ("hair", "bob", "french", "gown", "panel", "sleeves", "pearls"), "Parr": ("hair", "bun", "feathercap", "gown", "panel", "sleeves", "pearls"),
    "Rizzly": ("hair", "flatcap", "robe", "chain", "goatee"), "Somers": ("jester", "ruff"), "Cook": ("chef", "apron"), "Envoy": ("hair", "flatcap", "cloak", "stache"), "Denny": ("hair", "beard", "robe"), "Judge": ("cardinal", "robe"),
    "g0": ("guardhat", "tunic", "ruff"), "g1": ("guardhat", "tunic", "ruff"), "g2": ("guardhat", "tunic", "ruff", "stache"),
    "k0": ("hair", "flatcap", "ruff", "robe"), "k1": ("hair", "flatcap", "ruff", "robe", "stache"), "k2": ("hair", "bun", "gown", "ruff"), "k3": ("hair", "bob", "french", "gown"), "k4": ("hair", "gable", "gown"), "k5": ("hair", "flatcap", "ruff", "robe", "goatee")})

def panel(m, p, r, h, col, R, half, depth=.9, off=.02, n=13, ink=False):
    """Strip of a lathe facing front: radii r at heights h, +-half radians."""
    q = lathe(np.array(r) + off, h, n, 2 * half) @ rot(-half).T; q[:, :, 2] *= depth; nn = normals(q, False); m.add(q @ R.T + V(*p), C(col) if isinstance(col, str) else col, 0, nn @ R.T, q, closed=False)
def tube(m, pts, rad, col, ink=.022, n=14):
    """Tapered tube through points (puffy sleeves, horns)."""
    for (a, ra), (b, rb) in zip(zip(pts, rad), zip(pts[1:], rad[1:])):
        a, b = V(*a), V(*b); L = np.linalg.norm(b - a)
        if L < 1e-4: continue
        q = lathe([.001, ra, rb, .001], [0, 0, L, L], n); nn = normals(q); R = align(b - a); c = C(col) if isinstance(col, str) else col
        m.add(q @ R.T + a, c, 0, nn @ R.T, q); m.add((q + ink * nn) @ R.T + a, INK, 0, nn @ R.T, q)
        ball(m, b, rb * 1.01, c, ink=ink, n=12, k=8)
GR, GH = [.05, .9, .92, .7, .5, .385], [-1.33, -1.33, -1.27, -.62, -.06, .42]
_old = kit._wear; _NOW = {"talk": 0., "expr": "smile"}
def _mitten(m, hand, elbow, d, B):
    if not hasattr(m, "arms"): m.arms = {}
    m.arms[d] = (np.array(hand), np.array(elbow)); skin = C(_NOW.get("skin", "#4a2a2a"))
    for r, k in ((0, skin), (.02, INK)):
        m.ball(hand, .088 + r, k); m.ball(hand + B[:, 0] * (-.064 * d) + B[:, 2] * .039, .042 + r, k, n=10, m=7)
_ch.mitten = _mitten

def _wear(m, names, head, H, hip, B, spec, slot, t):
    h = lambda x, y, z: head + H @ V(x, y, z)
    b = lambda x, y, z: hip + B @ V(x, y, z)
    hair, e = C(spec.hair), _NOW["expr"]
    for a in names:
        if a == "hoodie":
            ball(m, b(0, 1.0, -.27), (.34, .2, .2), spec.body, B); panel(m, b(0, 0, 0), [.385, .39, .38], [.16, .3, .5], "#e89a1c", B, .62, .84, .02)
            for d in (-1, 1): m.rod(b(d * .1, .98, .29), b(d * .12, .68, .325), .018, C("#ffffff"), 0, 6)
        elif a == "ruff":
            A = np.linspace(0, 2 * pi, 41); q = np.stack([np.stack([r * np.sin(A), y + .035 * np.sin(A * 12) * k, r * .9 * np.cos(A)], 1) for r, y, k in ((.3, 1.0, 0), (.5, 1.04, 1), (.5, 1.11, 1), (.3, 1.13, 0))]); m.add(q @ B.T + hip, C("#ffffff"), closed=True); m.add((q * V(1.05, 1, 1.05) + V(0, -.02, 0)) @ B.T + hip, INK)
        elif a == "gown":
            solid(m, b(0, 0, 0), GR, GH, spec.body, B, .028, 34, .9); solid(m, b(0, 0, 0), [.9, .935, .92], [-1.33, -1.26, -1.16], spec.clothes, B, 0, 34, .9)
            solid(m, b(0, 0, 0), [.385, .41, .41, .385], [.3, .31, .4, .41], spec.clothes, B, .012, 30, .88)
        elif a == "gownsit":
            ball(m, b(0, -.02, .34), (.56, .27, .72), spec.body, B); ball(m, b(0, -.62, .84), (.58, .72, .3), spec.body, B); ball(m, b(0, -1.16, .9), (.6, .16, .34), spec.clothes, B); solid(m, b(0, 0, 0), [.385, .41, .41, .385], [.3, .31, .4, .41], spec.clothes, B, .012, 30, .88)
        elif a == "panel": panel(m, b(0, 0, 0), GR[1:], GH[1:], spec.clothes, B, .36); panel(m, b(0, 0, 0), [.37, .33], [.45, .96], spec.clothes, B, .5, .84, .025); panel(m, b(0, 0, 0), [.34, .31], [.86, .99], "#fff8ea", B, .8, .84, .04)
        elif a == "sleeves":
            for d in (-1, 1):
                hd, el = m.arms[d]; sh = b(d * .36, .86, 0); cuff = hd + unit(el - hd) * .2
                tube(m, [sh, lerp(sh, el, .5), el, cuff], [.16, .21, .23, .17], spec.body); ball(m, sh, .17, spec.body, ink=.022); ball(m, cuff, .175, spec.clothes, ink=.018, n=14, k=9)
        elif a == "halo":
            A = np.linspace(-2.45, 2.45, 27); P = [h(.62 * sin(x), .06 + .62 * cos(x), .1) for x in A]
            for i in range(26): rod(m, P[i], P[i + 1], .085, GOLD, .022, 10)
            for i in range(1, 26, 3): ball(m, P[i] + H @ V(0, 0, .085), .05, "#ffffff" if i % 2 else RED, ink=.012, n=10, k=7)
            solid(m, h(0, .66, .1), [.14, .2, .23], [0, .02, .2], GOLD, H, .018, 12); [ball(m, h(x, .9, .1), .045, RED if x == 0 else "#ffffff", ink=.01, n=8, k=6) for x in (-.18, 0, .18)]
        elif a == "buns":
            for d in (-1, 1): ball(m, h(d * .4, -.02, .2), (.15, .19, .16), hair, H)
        elif a == "gable":
            for d in (-1, 1): box(m, h(d * .25, .5, .08), (.68, .12, .62), spec.clothes, H @ roll(-d * .72), .022); box(m, h(d * .5, .06, .08), (.1, .68, .5), spec.clothes, H @ roll(d * .1), .022); box(m, h(d * .25, .47, .41), (.6, .07, .05), "#ffffff", H @ roll(-d * .72), .01)
            ball(m, h(0, .1, -.34), (.46, .55, .26), "#2b2233", H)
        elif a == "french":
            A = np.linspace(-1.75, 1.75, 19); P = [h(.56 * sin(x), .56 * cos(x) + .02, .05) for x in A]
            for i in range(18): rod(m, P[i], P[i + 1], .065, spec.body, .02, 9)
            for i in range(19): ball(m, P[i] + H @ V(0, .045, .06), .038, "#fff6e6", ink=.008, n=8, k=6)
            ball(m, h(0, -.08, -.4), (.36, .62, .2), "#2b2233", H)
        elif a == "feathercap" or a == "flatcap":
            col = "#25202f" if a == "flatcap" or 1 else 0; ball(m, h(0, .43, -.03), (.56, .17, .54), col, H); solid(m, h(0, 0, 0), [.5, .53, .52], [.27, .28, .38], GOLD if a == "feathercap" else col, H, .014)
            if a == "feathercap": tube(m, [h(.38, .46, .2), h(.55, .72, .05), h(.52, .9, -.18), h(.34, .95, -.4)], [.05, .11, .1, .03], "#ffffff", .016); ball(m, h(.38, .42, .3), .07, RED, ink=.012)
        elif a == "crown" or a == "coronet":
            k = 1 if a == "crown" else .62; o = h(0, .0 if k == 1 else .2, 0); solid(m, o, np.array([.48, .5, .55, .52]) * k, np.array([.27, .27, .5, .52]) * (1 if k == 1 else .9), GOLD, H, .024, 30)
            for i in range(8):
                x = i * pi / 4 + pi / 8; n = V(sin(x), 0, cos(x)); p = o + H @ (n * .535 * k + up * (.48 if k == 1 else .44)); solid(m, p, [.13 * k, .13 * k, .01], [-.04, .02, .2 * k], GOLD, H @ rot(x), .018, 7, .5); ball(m, p + H @ up * .22 * k, .05 * k, "#ffffff", ink=.014, n=10, k=7)
                x -= pi / 8; n = V(sin(x), 0, cos(x)); ball(m, o + H @ (n * .525 * k + up * .385 * (1 if k == 1 else .95)), .06 * k, [RED, "#2f6fe0", "#ffffff", "#2f6fe0"][i % 4], ink=.012, n=10, k=7)
        elif a == "kinghair":
            _hair(m, head, H, 16, slot); [ball(m, h(d * .47, -.08, .02), (.12, .3, .24), hair, H) for d in (-1, 1)]
        elif a == "brows":
            s = {"determined": .38, "squint": .25, "sad": -.35, "surprised": -.15}.get(e, .1); y = .2 if e in ("surprised", "sad") else .155
            for d in (-1, 1): ball(m, h(d * .17, y + .03 * (e == "surprised"), .47), (.145, .05, .06), hair, H @ roll(d * s), .014, 14, 9)
        elif a == "kingbeard":
            for x in np.linspace(-1.75, 1.75, 13): ball(m, h(.5 * sin(x), -.27 - .2 * cos(x), .1 + .33 * cos(x)), .135, hair, H, .018, 12, 9)
            ball(m, h(0, -.44, .2), (.36, .14, .22), hair, H, 0)
            for d in (-1, 1): ball(m, h(d * .125, -.135, .475), (.165, .058, .07), hair, H @ roll(-d * .28), .015, 16, 9); ball(m, h(d * .29, -.125, .42), (.07, .05, .05), hair, H @ roll(d * .6), .013, 10, 7)
        elif a in ("kingcoat", "kingcoatsit"):
            sit = a[-3:] == "sit"; ball(m, b(0, .36, .06), (.58, .55, .5), spec.body, B)
            for i, x in enumerate(np.linspace(-.56, .56, 7)): panel(m, b(0, 0, .06), [.36, .55, .58, .5, .3], [-.06, .14, .36, .66, .86], GOLD if i % 2 else spec.body, B @ rot(x), .085, .86, .012 + .006 * (i % 2), 4)
            solid(m, b(0, 0, .06), [.56, .6, .6, .56], [.2, .21, .33, .34], GOLD, B, .016, 30, .87); ball(m, b(0, .27, .6), (.13, .14, .06), RED, B, .018); ball(m, b(0, .27, .58), (.18, .19, .05), GOLD, B, .016)
            h0 = -.5 if sit else -.98; q = lathe([.95, .9, .74, .62, .5], [h0, h0 + .08, .0, .5, .95], 29, 2 * pi - 1.5) @ rot(.75).T; q[:, :, 2] *= .92; nn = normals(q, False)
            m.add(q @ B.T + hip, C("#6f4024"), 0, nn @ B.T, q, closed=False); m.add((q - .05 * nn)[:, ::-1] @ B.T + hip, C("#a3212c"), closed=False); m.add((q + .03 * nn) @ B.T + hip, INK, 0, nn @ B.T, closed=False)
            for d in (-1, 1): tube(m, [b(d * .4, .96, .27), b(d * .5, .5, .42), b(d * .6, 0, .5), b(d * .66, h0 + .04, .54)], [.13, .13, .12, .12], "#8f5a34", .02, 12)
            tube(m, [b(-.4, .96, .2), b(-.3, 1.02, -.22), b(.3, 1.02, -.22), b(.4, .96, .2)], [.14, .16, .16, .14], "#8f5a34", .02, 12)
            if sit: ball(m, b(0, -.02, .42), (.6, .26, .66), spec.body, B)
            for d in (-1, 1):
                hd, el = m.arms[d]; sh = b(d * .5, .84, .02); cuff = hd + unit(el - hd) * .2; tube(m, [sh, lerp(sh, el, .5), el, cuff], [.2, .25, .25, .17], spec.body); ball(m, sh, .2, spec.body, ink=.02); ball(m, cuff, .185, "#8f5a34", ink=.018, n=14, k=9); ball(m, sh + B @ V(d * .05, .13, 0), (.22, .1, .2), GOLD, B @ roll(-d * .35), .018); [rod(m, sh + B @ V(d * .2, .03, x), sh + B @ V(d * .25, -.14, x), .03, GOLD, .01, 6) for x in (-.13, -.045, .045, .13)]
        elif a == "robe": solid(m, b(0, 0, 0), [.05, .66, .68, .56, .46, .4, .34], [-1.3, -1.3, -1.22, -.4, .2, .7, 1.02], spec.body, B, .028, 30, .88); panel(m, b(0, 0, 0), [.66, .56, .46, .4, .35], [-1.24, -.4, .2, .7, 1.0], spec.clothes, B, .2, .88, .02); _sl(m, b, spec.body)
        elif a == "robesit": ball(m, b(0, -.02, .34), (.5, .25, .68), spec.body, B); ball(m, b(0, -.6, .84), (.5, .68, .26), spec.body, B); solid(m, b(0, 0, 0), [.46, .4, .34], [.0, .7, 1.02], spec.body, B, .028, 30, .88); _sl(m, b, spec.body)
        elif a == "tunic": solid(m, b(0, 0, 0), [.05, .6, .62, .46, .4, .36], [-.56, -.56, -.5, .05, .5, .95], spec.body, B, .026, 30, .88); solid(m, b(0, 0, 0), [.6, .635, .62], [-.56, -.5, -.42], GOLD, B, 0, 30, .88); solid(m, b(0, 0, 0), [.44, .47, .46, .43], [.1, .11, .24, .25], "#25202f", B, .01, 30, .88); panel(m, b(0, 0, 0), [.42, .38], [.3, .9], GOLD, B, .12, .88, .03); _sl(m, b, spec.body)
        elif a == "cloak": q = lathe([.75, .6, .4], [-1., 0, 1.0], 22, 2 * pi - 1.9) @ rot(.95).T; nn = normals(q, False); m.add(q @ B.T + hip, C("#1f2436"), 0, nn @ B.T, closed=False); m.add((q - .04 * nn)[:, ::-1] @ B.T + hip, C("#39405e"), closed=False)
        elif a == "chain":
            for i in range(13): x = (i / 12 - .5) * 2.1; ball(m, b(.4 * sin(x), .98 - .42 * cos(x), .1 + .33 * cos(x)), .05, GOLD, ink=.01, n=8, k=6)
            ball(m, b(0, .48, .44), (.1, .1, .04), GOLD, B, .012)
        elif a == "goatee":
            solid(m, h(0, -.3, .34), [.01, .07, .13, .1], [-.34, -.2, 0, .06], hair, H, .016, 12); [ball(m, h(d * .09, -.125, .485), (.1, .03, .04), hair, H @ roll(-d * .35), .012, 12, 7) for d in (-1, 1)]
        elif a == "crossneck": box(m, b(0, .62, .36), (.06, .24, .05), GOLD, B, .012); box(m, b(0, .67, .36), (.18, .06, .05), GOLD, B, .012); [m.ball(b(.29 * sin(x), 1.0 - .2 * cos(x), .05 + .26 * cos(x)), .028, C(GOLD), 0, B, 8, 6) for x in np.linspace(-1.2, 1.2, 11)]
        elif a == "bpearls":
            [m.ball(b(.29 * sin(x), 1.02 - .1 * cos(x), .27 * cos(x)), .042, C("#fff6e6"), 0, B, 8, 6) for x in np.linspace(-1.3, 1.3, 11)]; text3(m, b(0, .76, .36), "B", .22, GOLD, B)
        elif a == "jester":
            _hair(m, head, H, 16, slot); ball(m, h(0, .2, -.06), (.55, .4, .52), "#e8483f", H)
            for d, c in ((-1, "#e8483f"), (1, "#3f9a4f"), (0, GOLD)): w = .07 * sin(t * 7 + d); p = [h(d * .2, .46, -.05 - .2 * (d == 0)), h(d * .55, .76, -.05 - .3 * (d == 0)), h(d * .86, .6 + w, -.05 - .6 * (d == 0)), h(d * .95, .3 + w, -.05 - .8 * (d == 0))]; tube(m, p, [.24, .2, .12, .05], c); ball(m, p[-1], .085, GOLD, ink=.014, n=10, k=7)
        elif a == "guardhat": solid(m, h(0, 0, 0), [.01, .7, .72, .5, .47, .44, .01], [.25, .25, .3, .32, .5, .62, .64], "#25202f", H, .022); solid(m, h(0, 0, 0), [.5, .52, .5], [.33, .38, .43], RED, H, 0); _hair(m, head, H, 16, slot)
        elif a == "chef": _hair(m, head, H, 16, slot); solid(m, h(0, 0, 0), [.5, .5, .48], [.24, .46, .47], "#ffffff", H); [ball(m, h(.3 * cos(x), .62, .3 * sin(x)), .27, "#ffffff", H) for x in np.linspace(0, 5.2, 6)]; ball(m, h(0, .7, 0), .3, "#ffffff", H)
        elif a == "apron": panel(m, b(0, 0, 0), [.5, .43, .4, .38], [-.5, .05, .4, .8], "#ffffff", B, .8, .88, .04)
        elif a == "cardinal": ball(m, h(0, .36, 0), (.54, .2, .54), RED, H); solid(m, h(0, 0, 0), [.9, .92, .88, .3], [.3, .34, .38, .4], RED, H, .02)
        elif a == "nightcap": tube(m, [h(0, .36, 0), h(.15, .7, -.05), h(.45, .75, -.1), h(.66, .5, -.05)], [.47, .3, .17, .06], "#ffffff"); ball(m, h(.68, .42, -.05), .1, RED, ink=.015); solid(m, h(0, 0, 0), [.53, .56, .55, .5], [.18, .2, .32, .34], "#ffffff", H)
        elif a == "nightshirt": solid(m, b(0, 0, 0), [.05, .8, .82, .6, .4, .32], [-1.1, -1.1, -1.04, .1, .8, 1.04], "#fffaf0", B, .026, 30, .9); _sl(m, b, "#fffaf0")
        elif a in ("armor", "armorwide"):
            k = 1.35 if a == "armorwide" else 1.; solid(m, b(0, 0, .03), np.array([.34, .56, .6, .52, .46, .3]) * [k ** .5, k, k, k ** .5, 1, 1], [-.1, -.02, .3, .62, .9, 1.04], "#aeb9cc", B, .026, 32, .9); [solid(m, b(0, 0, .03), np.array([r, r + .03, r]) * k, [y, y + .04, y + .08], "#8793ab", B, 0, 32, .9) for r, y in ((.55, .0), (.61, .26))]
            box(m, b(0, .4, .55 * k), (.05, .7, .05), GOLD, B, .01)
            for d in (-1, 1): hd, el = m.arms[d]; sh = b(d * .48, .86, 0); tube(m, [sh, lerp(sh, el, .5), el, hd + unit(el - hd) * .1], [.17, .15, .17, .13], "#aeb9cc"); ball(m, sh, (.25, .2, .24), "#c9d3e4", B, .02); ball(m, b(d * .22, -.34, .08), (.19, .34, .2), "#aeb9cc", B, .02)
        elif a == "helm": solid(m, h(0, 0, 0), [.45, .6, .62, .58, .4, .01], [-.5, -.42, .1, .4, .62, .72], "#aeb9cc", H); [box(m, h(x, -.02, .56), (.03, .3, .1), "#39445e", H, 0) for x in (-.24, -.12, 0, .12, .24)]; tube(m, [h(0, .66, 0), h(0, .95, -.1), h(0, 1.0, -.4)], [.06, .12, .04], RED)
        elif a == "pillowhat": ball(m, h(0, .6, 0), (.4, .14, .3), "#ffffff", H)
        elif a.startswith("bulge"): d = 1 if a[-1] == "R" else -1; ball(m, h(d * .3, -.2, .36), (.17, .15, .14), spec.skin, H, .016)   # cheeks full of food
        else: _old(m, [a], head, H, hip, B, spec, slot, t)
    k = _NOW["talk"]
    if k > .02: ball(m, h(0, -.235, .415), (.105, .03 + .085 * k, .075), "#3b1022", H, .012, 16, 10); ball(m, h(0, -.25 - .05 * k, .455), (.06, .012 + .035 * k, .045), "#ff6f7f", H, 0, 12, 8)
def _sl(m, b, col):
    for d in (-1, 1): hd, el = m.arms[d]; sh = b(d * .34, .86, 0); tube(m, [sh, lerp(sh, el, .5), el, hd + unit(el - hd) * .14], [.13, .15, .17, .16], col, .02, 12); ball(m, sh, .14, col, ink=.02, n=12, k=8)
kit._wear = _wear; _actor0 = kit.actor; FILM = [None]

def actor(m, t, spec, at, yaw=0, s=None, expr=None, talk=None, wear=(), drop=(), seat=None, **kw):
    """kit.actor plus: s defaults to the character's own size; the mouth moves by itself while that character's line is spoken (talk=False stops it, talk="N" follows the narrator);
    seat=y sits them down and changes the gown/robe/coat to a sitting one."""
    s = SIZE.get(spec.name, 1.) if s is None else s; v = VOICE.get(spec.name) if talk in (None, True) else talk
    _NOW.update(expr=expr or "smile", skin=spec.skin, talk=FILM[0].voice(v, t) if v and FILM[0] else 0.)
    if seat is not None:
        for g in ("gown", "robe", "kingcoat"):
            if g in kit.LOOK.get(spec.name, ()) and g not in drop: drop, wear = (*drop, g, *(("panel",) if g == "gown" else ())), (*wear, g + "sit")
    kw.setdefault("id", None); q = _actor0(m, t, spec, at, yaw, s, expr=expr, wear=wear, drop=drop, seat=seat, **kw); _NOW["talk"] = 0.; return q
kit.actor = actor; _go0 = kit.go
def go(m, t, spec, a, b, t0, t1, s=None, **kw):
    """Walk (run=True to run) from a to b between t0 and t1, then stand. Same as kit.go."""
    return _go0(m, t, spec, a, b, t0, t1, SIZE.get(spec.name, 1.) if s is None else s, **kw)
def court(m, t, spots, yaw=0, cheer=0, expr="smile", seed=0, look=0, seat=None):
    """Courtiers at world spots. cheer 0..1 raises arms."""
    for i, p in enumerate(spots):
        j = i + seed; hs = tuple((e * (.6 + .08 * sin(t * 9 + j)), 1.45 + cheer * (1.35 + .2 * sin(t * 11 + j + e)), .3) for e in (-1, 1))
        actor(m, t + j * .3, COURT[j % 6], V(*p) + up * (cheer * abs(sin(t * 7 + j * 1.7)) * .18), yaw + .1 * sin(j * 2.1), .95, hands=hs, expr=expr, turn=look, id=f"court{j}", seat=seat)
def guard(m, t, at, yaw=0, j=0, pole=True, expr="determined", **kw):
    """A palace guard with a long axe-spear. kw as actor; walking: use go(m,t,GUARDS[j],...) and halberd() at b.hand[1]."""
    b = actor(m, t, GUARDS[j % 3], at, yaw, 1., hands=kw.pop("hands", ((-.5, 1.3, .1), (.62, 1.75, .3))), expr=expr, id=f"guard{j}", **kw)
    if pole: halberd(m, b.hand[1])
    return b

# ---------- words made of solid letters ----------
@lru_cache(None)
def _rects(text, font="Anton", rows=44):
    f = ImageFont.truetype(str(Path(kit.__file__).parents[1] / "engine/fonts" / f"{font}.ttf"), rows * 2); x0, y0, x1, y1 = f.getbbox(text); im = Image.new("L", (x1 - x0, y1 - y0)); ImageDraw.Draw(im).text((-x0, -y0), text, font=f, fill=255)
    k = rows / im.height; g = np.array(im.resize((max(1, round(im.width * k)), rows), Image.LANCZOS)) > 127; out = []; H, W = g.shape
    for y in range(H):
        x = 0
        while x < W:
            if g[y, x]:
                e = x
                while e < W and g[y, e]: e += 1
                z = y
                while z < H and g[z, x:e].all() and not (x and g[z, x - 1]) and not (e < W and g[z, e]): g[z, x:e] = False; z += 1
                if z == y: g[y, x:e] = False; z = y + 1
                out.append((((x + e) / 2 - W / 2) / H, .5 - (y + z) / 2 / H, (e - x) / H, (z - y) / H)); x = e
            else: x += 1
    return out, W / H
def text3(m, p, text, h=.5, col="#1f1a28", R=eye3, depth=.03, font="Anton"):
    """Solid letters h tall, centred at p, facing +Z (turned by R). Use for signs, seals, numbers. Keep it short."""
    p = V(*p); c = C(col) if isinstance(col, str) else col
    for x, y, w, k in _rects(text, font)[0]: m.box(p + R @ V(x * h, y * h, 0), (w * h + .002, k * h + .002, depth), c, 0, R)
def board(m, p, text, h=.5, col="#fff6e0", ink="#1f1a28", R=eye3, pad=.18):
    """A flat sign with solid letters on it, facing +Z."""
    w = _rects(text)[1] * h; box(m, p, (w + 2 * pad, h + 2 * pad * .8, .08), col, R); text3(m, V(*p) + R @ V(0, 0, .05), text, h, ink, R)

# ---------- letters, seals, box ----------
SEAL = {1: ("W", "#2b4fa8"), 2: ("I", "#1f8a55"), 3: ("N", "#e07f9f"), 4: ("D", "#c8202f"), 5: ("O", "#8d63c9"), 6: ("W", "#1793a5")}
def envelope(m, p, n, R=eye3, s=1., seal=True):
    """Folded letter n (1-6) 1.5 wide at s=1, facing +Z, with its coloured wax seal and seal letter. n=7: the empty one that says YOU."""
    p = V(*p); box(m, p, (1.5 * s, 1.0 * s, .07 * s), "#fff1d0", R, .025 * s)
    for d in (-1, 1): m.rod(p + R @ V(d * .74 * s, .48 * s, .04 * s), p + R @ V(0, -.06 * s, .05 * s), .012 * s, C("#b89a62"), 0, 6)
    if n == 7: text3(m, p + R @ V(0, -.24 * s, .05 * s), "YOU", .36 * s, "#3a2230", R)
    elif seal: ball(m, p + R @ V(0, -.05 * s, .05 * s), (.29 * s, .29 * s, .07 * s), SEAL[n][1], R, .02 * s, 24, 10); text3(m, p + R @ V(0, -.05 * s, .13 * s), SEAL[n][0], .3 * s, "#fff6e0", R, .04 * s)
def sheet(m, p, lines=(), R=eye3, s=1., col="#fff1d0", h=.62):
    """Open letter / paper 1.5 x 2 at s=1 facing +Z. lines = up to 5 short texts in solid letters; "" draws a scribble line."""
    p = V(*p); box(m, p, (1.5 * s, 2. * s, .04 * s), col, R, .022 * s); n = max(len(lines), 1)
    for i, x in enumerate(lines):
        y = (.72 - 1.44 * (i + .5) / n) * s
        if x: k = min(h, 1.3 / _rects(x)[1]) * s; text3(m, p + R @ V(0, y, .03 * s), x, k, "#3a2230", R, .02 * s)
        else: m.box(p + R @ V(-.05 * s * (i % 2), y, .025 * s), ((1.1 - .2 * (i % 3)) * s, .05 * s, .02 * s), C("#9a8560"), 0, R)
def chest(m, p, open=0., yaw=0, s=1.):
    """Wooden box 1.7 wide; p = centre of its bottom. open 0..1 lifts the lid. Letters go at p+(0,.75s,0)."""
    p, R = V(*p), rot(yaw); q = lambda x, y, z: p + R @ (V(x, y, z) * s)
    box(m, q(0, .36, 0), (1.7 * s, .72 * s, 1.1 * s), "#8a4a26", R, .03); m.box(q(0, .725, 0), (1.5 * s, .02, .9 * s), C("#3a1f14"), 0, R)
    for x in (-.62, .62): box(m, q(x, .36, 0), (.14 * s, .76 * s, 1.14 * s), GOLD, R, .012)
    L = R @ tilt(-1.9 * open); h = q(0, .74, -.53); box(m, h + L @ V(0, .11 * s, .53 * s), (1.76 * s, .22 * s, 1.14 * s), "#a35c30", L, .03); box(m, h + L @ V(0, .02 * s, 1.1 * s), (.26 * s, .3 * s, .08 * s), GOLD, L, .014)

# ---------- props ----------
def halberd(m, hand, h=4.6, R=eye3):
    p = V(hand[0], .0, hand[2]); rod(m, p + up * .02, p + up * h, .045, "#8a5630"); [box(m, p + V(.14 + .13 * i, h - .5, 0), (.14, .3 + .2 * i, .05), "#cfd8e8", eye3, .016) for i in range(3)]; solid(m, p + V(-.05, h - .5, 0), [.1, .01], [0, .32], "#cfd8e8", roll(pi / 2), .016, 8); solid(m, p + up * (h - .1), [.1, .01], [0, .6], "#cfd8e8", eye3, .018, 8)
def throne(m, p, yaw=0, s=1.):
    """Big gold and red throne; sit on it with seat=p.y+1.25*s, standing point p+(0,0,.25)."""
    p, R = V(*p), rot(yaw); q = lambda x, y, z: p + R @ (V(x, y, z) * s); S = lambda *a: tuple(k * s for k in a)
    box(m, q(0, .6, 0), S(2., 1.2, 1.5), GOLD, R); box(m, q(0, 1.2, .05), S(1.7, .18, 1.4), RED, R); box(m, q(0, 2.7, -.72), S(2., 3.2, .24), GOLD, R); box(m, q(0, 2.7, -.58), S(1.6, 2.7, .1), RED, R, .015)
    for d in (-1, 1): box(m, q(d * 1., 1.75, .0), S(.24, .22, 1.5), GOLD, R); box(m, q(d * 1., 1.45, .62), S(.2, .6, .2), GOLD, R); ball(m, q(d * .92, 4.42, -.72), .2 * s, RED)
    ball(m, q(0, 4.5, -.72), .3 * s, GOLD); ball(m, q(0, 4.5, -.5), .16 * s, RED)
def longtable(m, p, w=6., cloth=RED, h=1.35, d=1.5):
    """Table with a cloth, centre p; top at y=h."""
    p = V(*p); box(m, p + up * (h - .06), (w, .12, d), CREAM); box(m, p + V(0, h / 2, 0), (w - .1, h - .1, d - .1), cloth); m.box(p + V(0, .1, d / 2 - .04), (w - .1, .14, .03), C(GOLD))
def goblet(m, p, s=1.): solid(m, p, [.01, .16 * s, .15 * s, .04 * s, .04 * s, .16 * s, .18 * s, .15 * s], [0, 0, .04 * s, .07 * s, .22 * s, .3 * s, .5 * s, .48 * s], GOLD, ink=.014, n=16)
def pie(m, p, s=1.):
    solid(m, p, [.01, .3 * s, .42 * s, .44 * s, .3 * s, .01], [0, 0, .2 * s, .24 * s, .32 * s, .36 * s], "#d9923f", ink=.018, n=20); [ball(m, V(*p) + V(.38 * s * cos(a), .24 * s, .38 * s * sin(a)), .07 * s, "#c07a2c", ink=.008, n=8, k=6) for a in np.linspace(0, 5.7, 11)]
def cake(m, p, s=1.): cyl(m, p, .4 * s, .3 * s, "#fff0f4"); cyl(m, V(*p) + up * .3 * s, .41 * s, .07 * s, "#ff8fb0"); ball(m, V(*p) + up * .43 * s, .09 * s, RED, ink=.012)
def roast(m, p, s=1.): solid(m, p, [.01, .55 * s, .6 * s], [0, 0, .07 * s], "#c9d1de", ink=.014, n=20); ball(m, V(*p) + up * .28 * s, (.4 * s, .26 * s, .3 * s), "#b8652c"); [rod(m, V(*p) + V(d * .3 * s, .3 * s, .1 * s), V(*p) + V(d * .55 * s, .42 * s, .2 * s), .05 * s, "#fff6e0") for d in (-1, 1)]
def candle(m, t, p, h=.5, s=1.):
    p = V(*p); cyl(m, p, .07 * s, h, "#fff6e0", ink=.012, n=12); flame(m, t, p + up * (h + .12 * s), .11 * s)
def flame(m, t, p, r=.3):
    p = V(*p); w = .12 * sin(t * 17 + p[0] * 9); [solid(m, p + V(0, -r * .5, .01 * i), [.01, r * k, r * k * .8, .01], [0, r * .45 * k, r * 1.1 * k, r * (2.3 + w) * k], C(c, True), eye3, 0, 10) for i, (k, c) in enumerate(((1, "#ff6a1f"), (.62, "#ffd23c")))]
def torch(m, t, p): p = V(*p); rod(m, p, p + V(0, .7, .25), .06, "#5a3423"); flame(m, t, p + V(0, .95, .3), .22)
def cardp(m, p, text="A", R=eye3, s=1., back=False):
    """Playing card .5 x .72 at s=1."""
    box(m, p, (.5 * s, .72 * s, .025), "#2f6fe0" if back else "#ffffff", R, .016)
    if not back: text3(m, V(*p) + R @ V(0, 0, .02), text, .4 * s, RED, R, .012)
def fan_cards(m, c, texts, R=eye3, s=1., back=False):
    """A fan of cards held at world point c."""
    n = len(texts)
    for i, x in enumerate(texts): a = (i - (n - 1) / 2) * .28; cardp(m, V(*c) + R @ V(sin(a) * .62 * s, (cos(a) * .62 - .25) * s, .03 * i), x, R @ roll(-a), s, back)
def lute(m, a, b, s=1.):
    """Lute from body a to the neck end b."""
    a, b = V(*a), V(*b); R = align(b - a); ball(m, a, (.42 * s, .55 * s, .26 * s), "#c9813a", R); cyl(m, a + R @ V(0, .05, .2 * s), .13 * s, .07 * s, "#3a1f14", R @ tilt(pi / 2), 0, 14); rod(m, a + unit(b - a) * .4 * s, b, .055 * s, "#6b3d22"); [m.rod(a + R @ V(x * s, -.3 * s, .27 * s), b + R @ V(x * .5 * s, 0, .06), .009, C("#fff6e0"), 0, 5) for x in (-.06, 0, .06)]
def crown_prop(m, p, s=1., R=eye3): _NOW.update(expr="smile"); _wear(m, ["crown"], V(*p) - R @ up * .27 * s, R * s, V(*p), R, HENRY, 0, 0)
def cushion(m, p, s=1., col="#8d1f38"): ball(m, V(*p) + up * .16 * s, (.72 * s, .2 * s, .6 * s), col); [ball(m, V(*p) + V(x * .62 * s, .14 * s, z * .5 * s), .09 * s, GOLD, ink=.012) for x in (-1, 1) for z in (-1, 1)]
def scroll(m, p, lines=(), R=eye3, s=1.):
    """Official paper with rolled ends and a red seal."""
    p = V(*p); box(m, p, (1.5 * s, 1.9 * s, .04 * s), "#fff1d0", R, .02); [rod(m, p + R @ V(-.85 * s, y * s, .02), p + R @ V(.85 * s, y * s, .02), .1 * s, "#e9cf97", .016) for y in (-.98, .98)]; n = max(1, len(lines))
    for i, x in enumerate(lines): text3(m, p + R @ V(0, (.62 - 1.1 * (i + .5) / n) * s, .03 * s), x, min(.3, 1.3 / _rects(x)[1]) * s, "#3a2230", R, .02 * s)
    ball(m, p + R @ V(.45 * s, -.7 * s, .05 * s), (.17 * s, .17 * s, .05 * s), RED, R, .014)
def book(m, p, R=eye3, s=1., col="#1793a5", title="BY ME"): box(m, p, (1.0 * s, 1.35 * s, .22 * s), col, R); box(m, V(*p) + R @ V(.05 * s, 0, 0), (.98 * s, 1.24 * s, .16 * s), "#fff6e0", R, 0); text3(m, V(*p) + R @ V(0, .2 * s, .13 * s), title, min(.28, .8 / _rects(title)[1]) * s, GOLD, R)
def shirt(m, p, R=eye3, s=1.): p = V(*p); box(m, p, (1.1 * s, 1.3 * s, .1 * s), "#ffffff", R); [box(m, p + R @ V(d * .72 * s, .36 * s, 0), (.6 * s, .34 * s, .1 * s), "#ffffff", R @ roll(-d * .5)) for d in (-1, 1)]; [ball(m, p + R @ V(0, (.4 - .25 * i) * s, .07 * s), .035 * s, GOLD, ink=0, n=8, k=6) for i in range(4)]
def moneybag(m, p, s=1.): ball(m, V(*p) + up * .38 * s, (.42 * s, .4 * s, .38 * s), "#b9813f"); solid(m, V(*p) + up * .74 * s, [.14 * s, .12 * s, .24 * s], [0, .06 * s, .22 * s], "#b9813f"); cyl(m, V(*p) + V(0, .38 * s, .36 * s), .17 * s, .04 * s, GOLD, tilt(pi / 2), .012, 16)
def coins(m, t, p, t0, n=18):
    """Gold coins bursting up from p at time t0."""
    u = t - t0; g = np.random.default_rng(3)
    for i in range(n):
        a, r, v, w = g.uniform(0, 2 * pi), g.uniform(.3, 1.6), g.uniform(3, 5.5), g.uniform(4, 9)
        if 0 <= u: q = V(*p) + V(cos(a) * r * u, v * u - 4.2 * u * u, sin(a) * r * u * .6); (q[1] > .05) and cyl(m, q, .13, .035, GOLD, rot(w * u) @ tilt(w * u), .01, 12)
def baby(m, p, s=1.): ball(m, p, (.55 * s, .28 * s, .3 * s), "#ffffff"); ball(m, V(*p) + V(.42 * s, .1 * s, .06 * s), .22 * s, "#ffd9b8"); [ball(m, V(*p) + V(.38 * s + d * .07 * s, .12 * s, .27 * s), .025 * s, "#251533", ink=0, n=8, k=6) for d in (-1, 1)]
def heart(m, p, s=1., col="#ff4f6e"): p = V(*p); [ball(m, p + V(d * .14 * s, .08 * s, 0), (.2 * s, .2 * s, .09 * s), col, roll(d * .5), .02) for d in (-1, 1)]; ball(m, p - up * .1 * s, (.2 * s, .2 * s, .085 * s), col, roll(pi / 4), .0)
def hearts(m, t, p, n=5): [heart(m, V(*p) + V(.7 * sin(i * 2.3 + t), ((t * .5 + i / n) % 1) * 1.8, .1 * i), .8 * sin(pi * ((t * .5 + i / n) % 1))) for i in range(n)]
def closestool(m, p, yaw=0, s=1.):
    """The king's private toilet: velvet box seat, top at 1.15*s, lid up behind. Sit with seat=p.y+1.15*s."""
    p, R = V(*p), rot(yaw); q = lambda x, y, z: p + R @ (V(x, y, z) * s); box(m, q(0, .55, 0), (1.7 * s, 1.1 * s, 1.4 * s), "#a3212c", R); box(m, q(0, 1.12, 0), (1.8 * s, .1 * s, 1.5 * s), GOLD, R); cyl(m, q(0, 1.15, .05), .42 * s, .03, "#241528", R, 0, 20); box(m, q(0, 1.95, -.75), (1.8 * s, 1.6 * s, .14 * s), "#a3212c", R); [ball(m, q(x, .55, .71), .07 * s, GOLD, ink=.01) for x in (-.6, -.2, .2, .6)]
def bed(m, p, yaw=0, cover="#2f6f8f", canopy=RED):
    """Four poster bed 4 wide, 5 long, centre p; mattress top y=1.35; a gap under it (box fits at p+(0,0,2.4))."""
    p, R = V(*p), rot(yaw); q = lambda x, y, z: p + R @ V(x, y, z)
    box(m, q(0, 1.0, 0), (4., .35, 5.), WOOD, R); box(m, q(0, 1.28, .2), (3.8, .3, 4.5), cover, R); box(m, q(0, 1.34, -1.2), (3.84, .32, .8), "#ffffff", R); [ball(m, q(d * .9, 1.62, -1.95), (.75, .24, .42), "#ffffff", R) for d in (-1, 1)]; box(m, q(0, 2.1, -2.45), (4., 2.2, .2), WOOD, R)
    for x in (-1, 1):
        for z in (-1, 1): box(m, q(x * 1.95, 2.7, z * 2.4), (.2, 5.4, .2), WOOD, R)
    box(m, q(0, 5.4, 0), (4.4, .3, 5.3), canopy, R); [box(m, q(-1.95 + .49 * i, 5.1, 2.6), (.44, .5, .08), GOLD if i % 2 else canopy, R, .014) for i in range(9)]; [box(m, q(x * 2.02, 3.2, -1.9), (.14, 4.2, .9), canopy, R) for x in (-1, 1)]
def fireplace(m, t, p, lit=True):
    """Brick fireplace on a back wall; p = floor point at its front centre. Draw every frame for the moving fire."""
    p = V(*p); box(m, p + V(0, 1.5, -.3), (3.4, 3., .6), "#b5573c"); m.box(p + V(0, 1.1, .01), (2., 2.2, .06), C("#2a1712")); box(m, p + V(0, 3.05, -.2), (3.8, .24, .9), CREAM); [rod(m, p + V(-.6, .14 + .12 * i, .1), p + V(.6, .2 + .05 * i, .1), .1, "#6b3d22") for i in (0, 1)]
    if lit: [flame(m, t + i, p + V(x, .5, .12), r) for i, (x, r) in enumerate(((-.42, .3), (0, .42), (.42, .3)))]
def hedge(m, p, w=3., h=1.3, d=.9, roses=True):
    p = V(*p); box(m, p + up * h / 2, (w, h, d), "#3f8f4a", ink=.03); [ball(m, p + V((i + .5) * w / 9 - w / 2, h * (.35 + .5 * ((i * 7) % 3) / 2), d / 2), .1, RED if i % 2 else "#ffffff", ink=.012, n=8, k=6) for i in range(9) if roses]
def snow(m, t, c, n=90, r=9.):
    """Falling snow around world point c."""
    g = np.random.default_rng(9); q = g.uniform(-1, 1, (n, 3)); y = (q[:, 1] * 4 - t * 1.1) % 8 - 1
    for i in range(n): m.ball(V(*c) + V(q[i, 0] * r + .3 * sin(t + i), y[i], q[i, 2] * r * .6), .055, C("#ffffff"), 0, eye3, 6, 5)

# ---------- places (draw these once, in world(m)) ----------
_room0 = kit.room
def room(m, o=(0, 0, 0), w=16, d=9, h=9, wall="#f3d9a6", stripe="#e2b56f", floor=44, right=True):
    """kit.room with both side walls."""
    o = V(*o); _room0(m, o, w, d, h, wall, stripe, floor, False)
    for e in (-1, 1): m.box(o + V(e * (w / 2 + .1), h / 2, 1.5), (.2, h, d + 3), C(wall)); box(m, o + V(e * (w / 2 - .04), .75, 1.5), (.08, 1.5, d + 3), stripe, ink=.02)
def banner(m, p, col=RED, w=1.5, h=3.4, rose=True):
    p = V(*p); box(m, p, (w, h, .07), col); m.box(p - V(0, h / 2 - .2, -.04), (w, .16, .03), C(GOLD)); rod(m, p + V(-w / 2 - .15, h / 2, 0), p + V(w / 2 + .15, h / 2, 0), .06, GOLD)
    if rose: [ball(m, p + V(.27 * cos(a), .3 + .27 * sin(a), .06), (.2, .2, .05), "#ffffff", ink=.012, n=12, k=7) for a in np.linspace(.3, 5.35, 5)]; ball(m, p + V(0, .3, .1), (.17, .17, .06), GOLD, ink=.01)
def lattice(m, p, w=2.6, h=3.6, sky="#9fdcf7"):
    """Tall palace window on a back wall, centre p."""
    p = V(*p); box(m, p, (w + .36, h + .36, .16), "#d9c6a0"); m.box(p + V(0, 0, .06), (w, h, .1), C(sky, True)); [box(m, p + V(x * w / 6, 0, .13), (.07, h, .05), "#4d3a2a", ink=0) for x in (-1, 1)]; [box(m, p + V(0, h * (k / 4 - .5), .13), (w, .07, .05), "#4d3a2a", ink=0) for k in (1, 2, 3)]; box(m, p + V(0, -h / 2 - .25, .2), (w + .7, .2, .5), "#d9c6a0")
def baywindow(m, p, w=2.9, h=3.9):
    """The WINDOW that matters: big opening a person can stand in. p = floor point on the back wall. Stand someone at window_spot(p) (their waist is behind the sill)."""
    p = V(*p); m.box(p + V(0, 1.35 + h / 2, .08), (w, h, .06), C("#bfeaff", True)); box(m, p + V(0, .68, .75), (w + .5, 1.36, .24), "#d9c6a0"); box(m, p + V(0, 1.4, .8), (w + .8, .14, .5), CREAM); box(m, p + V(0, 1.5 + h, .75), (w + .8, .34, .5), "#d9c6a0")
    for d in (-1, 1): box(m, p + V(d * (w / 2 + .16), 1.35 + h / 2, .5), (.32, h + .1, .9), "#d9c6a0")
def window_spot(p): return V(*p) + V(0, .15, .32)
def hall_of_king(m, o=(0, 0, 0), chairs=True):
    """Great Hall. Throne at o+(0,.5,-3.2) on a red step (sit Henry: king_on_throne). Red carpet down the middle, side tables with food at x=+-7.5 z -1. The bay window is at o+WIN. Free floor x -5..5, z -1.5..6."""
    o = V(*o); room(m, o, 32, 12, 12, "#ecd3a0", "#8a5630", 44, False); m.box(o + V(0, .012, 2), (3.4, .03, 11), C(RED)); [m.box(o + V(d * 1.62, .02, 2), (.14, .03, 11), C(GOLD)) for d in (-1, 1)]
    box(m, o + V(0, .25, -3.8), (7, .5, 3.6), "#a3212c"); box(m, o + V(0, .12, -1.7), (7.6, .24, 1.), "#8d1f38"); throne(m, o + V(0, .5, -3.6))
    for x in (-3.4, 3.4): banner(m, o + V(x, 6.4, -5.85), RED if x < 0 else "#1f8a55")
    for x in (-8, 11.5, -12.6): lattice(m, o + V(x, 5.1, -5.9), 2.6, 4.4)
    baywindow(m, o + WIN); box(m, o + V(0, 10.6, -5.6), (32, .5, .5), "#6b3d22", ink=.02)
    for d in (-1, 1):
        p = o + V(d * 9., 0, -2.4); longtable(m, p, 5.4, "#8d1f38"); pie(m, p + V(-1.7, 1.35, .1)); roast(m, p + V(.1, 1.35, 0)); cake(m, p + V(1.7, 1.35, .1)); [goblet(m, p + V(x, 1.35, .45), .8) for x in (-2.4, -.9, 1., 2.3)]
WIN = V(6.1, 0, -5.9)
def king_on_throne(m, t, o=(0, 0, 0), **kw):
    """Henry sitting on the Great Hall throne. Returns the Body."""
    return actor(m, t, HENRY, V(*o) + V(0, .5, -3.1), kw.pop("yaw", 0), seat=.5 + 1.28, feet=None, **kw)
def secret_anne(m, t, o=(0, 0, 0), wave=0., **kw):
    """Anne of Cleves standing in the bay window of the Great Hall. wave=1 waves."""
    return actor(m, t, CLEVES, window_spot(V(*o) + WIN), kw.pop("yaw", -.25), drop=("gown", "panel"), hands=((-.45, 1.5, .3), (.62, 1.5 + 1.5 * wave, .3 + .2 * sin(t * 9) * wave) if wave else (.45, 1.5, .3)), **kw)
def bedroom(m, o=(0, 0, 0)):
    """YOUR bedroom at night. Bed centre o+(-4,0,-1.6) (foot of the bed at z=+.9, the box waits at o+(-4,0,1.5)). Window at x=1, door at o+(5.4,0,-4.4), fireplace spot o+(9,0,-4.2). Free floor x -1.5..7, z -2..5."""
    o = V(*o); room(m, o, 26, 9, 10, "#5f8f8a", "#3d5f66", 44, False); bed(m, o + V(-4, 0, -1.6)); lattice(m, o + V(1, 5., -4.4), 2.6, 3.6, "#23366e"); ball(m, o + V(1.5, 6., -4.25), (.34, .34, .04), C("#fff6c8", True), ink=0); m.box(o + V(2.4, .012, 1.6), (5.4, .03, 4.2), C("#a3212c")); m.box(o + V(2.4, .02, 1.6), (4.9, .03, 3.7), C("#c9405a"))
    box(m, o + V(5.4, 2., -4.38), (2.3, 4., .14), WOOD); [box(m, o + V(5.4, y, -4.28), (2.3, .16, .06), "#39405e", ink=.01) for y in (1., 3.)]; ball(m, o + V(4.55, 1.9, -4.2), .1, GOLD); banner(m, o + V(-7.7, 5.2, -4.4), "#1f8a55")
def kings_room(m, o=(0, 0, 0)):
    """Henry's private room at night, red and gold. Big chair at o+(-2.5,0,-1) (seat top 1.25: throne()), bed at o+(6,0,-1.8), fireplace spot o+(-7,0,-4.2), his toilet (closestool) at o+(1.7,0,-2.6)."""
    o = V(*o); room(m, o, 26, 9, 10, "#a8433f", "#6b2430", 44, False); throne(m, o + V(-2.5, 0, -1.2)); bed(m, o + V(6, 0, -1.8), 0, "#8d1f38", "#3a3f7a"); closestool(m, o + V(1.7, 0, -2.8)); banner(m, o + V(-2.5, 6.4, -4.4), "#3a3f7a"); lattice(m, o + V(1.7, 5.4, -4.4), 2., 3., "#23366e"); m.box(o + V(-1.5, .012, 2), (8, .03, 4.6), C("#3a3f7a")); m.box(o + V(-1.5, .02, 2), (7.4, .03, 4.), C("#5560a8")); banner(m, o + V(-11, 5.6, -4.4), RED)
def gallery(m, o=(0, 0, 0), order=(1, 2, 3, 4, 5, 6)):
    """Portrait hall: six tall gold frames; the i-th frame from the left is frame_spot(i, o), i=1..6 (stand people there, they can step out toward +Z). The gold number above the i-th frame is order[i-1]."""
    o = V(*o); room(m, o, 44, 7, 10, "#7a4a6a", "#4d2f4d", 44, False); m.box(o + V(0, .012, 2.2), (40, .03, 3.4), C("#a3212c"))
    for n in range(1, 7):
        p = frame_spot(n, o) + V(0, 0, -.62); box(m, p + V(0, 2.35, -.1), (2.7, 4.5, .06), "#1f5f5a"); [box(m, p + V(d * 1.45, 2.35, .25), (.34, 4.9, .6), GOLD) for d in (-1, 1)]; [box(m, p + V(0, y, .25), (3.24, .34, .6), GOLD) for y in (.1, 4.75)]; [ball(m, p + V(d * 1.45, y, .5), .25, "#ffe08a") for d in (-1, 1) for y in (.1, 4.75)]; board(m, p + V(0, 5.5, .1), str(order[n - 1]), .5, GOLD)
def frame_spot(n, o=(0, 0, 0)): return V(*o) + V((n - 3.5) * 5.2, .27, -2.6)
def courtroom(m, o=(0, 0, 0)):
    """Trial: two judges' desk at the back (judges stand at o+(+-1.3,1,-3.6)), Henry's chair at o+(-6.5,0,-1.5), spectators' benches at o+(6..9, 0, -2..1), door at the right end o+(12,0,-3.4)."""
    o = V(*o); room(m, o, 32, 9, 11, "#c9b48a", "#6b4326", 44, False); box(m, o + V(0, .9, -3.), (6., 2.6, .9), "#8a5630"); box(m, o + V(0, 2.25, -3.), (6.4, .18, 1.2), GOLD); throne(m, o + V(-6.5, 0, -1.9), .5); [lattice(m, o + V(x, 6., -4.4), 2.4, 4.) for x in (-4, 4)]; banner(m, o + V(0, 6.8, -4.4)); box(m, o + V(12.2, 2.3, -4.38), (2.8, 4.6, .14), "#6b3d22"); m.box(o + V(3, .012, 1.4), (20, .03, 2.6), C("#a3212c"))
def palace_kitchen(m, o=(0, 0, 0)):
    """Huge kitchen. Draw fireplace(m,t,o+(-5,0,-3.4)) and fireplace(m,t,o+(5,0,-3.4)) every frame. Long table of pies at o (top 1.35)."""
    o = V(*o); room(m, o, 30, 8, 9, "#c9825a", "#8f4a34", "#b8a58c", False); longtable(m, o, 11, "#8a5630"); [pie(m, o + V(x, 1.35, .3 * (-1) ** i), .9) for i, x in enumerate(np.linspace(-4.8, 4.8, 9))]
    for x in (-10, -1.3, 1.3, 10): rod(m, o + V(x, 9, -2.8), o + V(x, 6.2, -2.8), .03, "#39445e"); solid(m, o + V(x, 5.3, -2.8), [.01, .5, .6, .62], [0, 0, .3, .85], "#c98b45")
    for i in range(7): ball(m, o + V(-12 + i * .5, .35 + .3 * (i % 2), -2.9), .36, "#d9a55a")
def toilets(m, o=(0, 0, 0)):
    """The group toilet: one long bench with 7 seats; people sit at toilet_spot(i,o) i=0..6 with seat=1.1."""
    o = V(*o); room(m, o, 24, 7, 8, "#a9a08c", "#7a705c", "#8f8674", False); box(m, o + V(0, .55, -2.3), (17, 1.1, 1.5), "#a3683a"); box(m, o + V(0, 1.12, -2.3), (17.2, .1, 1.6), "#c4803f"); [cyl(m, o + V(-7.2 + 2.4 * i, 1.16, -2.2), .44, .03, "#241528", ink=0, n=18) for i in range(7)]; [lattice(m, o + V(x, 5.6, -3.4), 1.4, 1.6) for x in (-6, 0, 6)]
def toilet_spot(i, o=(0, 0, 0)): return V(*o) + V(-7.2 + 2.4 * i, 0, -2.1)
def corridor(m, o=(0, 0, 0), crosses=9):
    """Long hallway with red crosses on the wall."""
    o = V(*o); room(m, o, 30, 6, 8, "#e8d8b4", "#b99a6a", 44, False)
    for i in range(crosses): p = o + V(-10 + i * 20 / max(1, crosses - 1), 2.5 + .25 * (i % 2), -2.86); [m.box(p, (1.1, .2, .05), C(RED), 0, roll(a)) for a in (pi / 4, -pi / 4)]
    [torch(m, 0, o + V(x, 4.6, -2.95)) for x in (-7.5, 7.5)]
def palace(m, o=(0, 0, 0)):
    """Red-brick palace front, centre o, front wall at z=o.z. About 34 wide, 9 high, gate in the middle."""
    o = V(*o); br = "#b5503c"
    for d in (-1, 1): box(m, o + V(d * 10.5, 3.6, -2), (15, 7.2, 4), br, ink=.05); [box(m, o + V(d * 10.5 - 7 + i * 1.4, 7.5, -.2), (.8, .7, .5), CREAM) for i in range(11)]; [lattice(m, o + V(d * 10.5 + x, 4., .02), 1.5, 2.2) for x in (-5, -1.7, 1.7, 5)]
    box(m, o + V(0, 4.8, -1.6), (6.4, 9.6, 4.4), br, ink=.05); m.box(o + V(0, 2.1, .62), (2.8, 4.2, .06), C("#3a1f14")); box(m, o + V(0, 4.4, .66), (3.4, .4, .2), CREAM); lattice(m, o + V(0, 6.9, .62), 2.2, 2.2); cyl(m, o + V(0, 9., .3), .8, .3, GOLD, tilt(pi / 2))
    for d in (-1, 1): solid(m, o + V(d * 3.2, 0, .4), [1., 1., 1.15, 1.15, .01], [0, 10.6, 10.7, 11.4, 11.4], br, ink=.05, n=14); solid(m, o + V(d * 3.2, 11.4, .4), [1.15, .9, .3, .01], [0, .8, 1.5, 2.4], "#5b6b9a", n=14)
def garden_of_king(m, o=(0, 0, 0), winter=False):
    """Palace garden: palace behind at z -16, hedges with roses, gravel path, stone bench at o+(-3.2,0,-2.5) (top y .95). Free ground x -7..7, z -2..6."""
    o = V(*o); ground(m, "#eef4fb" if winter else "#8ccb63", o, 60, n=12); palace(m, o + V(0, 0, -17)); m.box(o + V(0, .01, 0), (24, .04, 6), C("#f4f7ff" if winter else "#ecd9ae")); m.box(o + V(0, .012, -9), (3.4, .04, 14), C("#f4f7ff" if winter else "#ecd9ae"))
    for d in (-1, 1): hedge(m, o + V(d * 5.6, 0, -4.6), 7., 1.5, roses=not winter); hedge(m, o + V(d * 10.5, 0, -7.5), 6., 1.9, roses=not winter); (fir if winter else tree)(m, o + V(d * 13, 0, -6), 7.); solid(m, o + V(d * 9.6, 0, -3.6), [1., .9, .01], [0, .3, 3.2], "#3f8f4a", n=14)
    box(m, o + V(-3.2, .85, -2.5), (3.4, .2, .9), "#cfc8d6"); [box(m, o + V(-3.2 + x, .4, -2.5), (.3, .8, .7), "#b9b2c0") for x in (-1.3, 1.3)]; clouds(m, o[2] - 42)
def castle(m, o=(0, 0, 0), moat=True):
    """Anne of Cleves's castle (Hever): cream towers, red roofs, gate at o+(0,0,0), rose bushes. Free ground x -8..8, z 1..8."""
    o = V(*o); ground(m, "#8ccb63", o, 50, n=12); st = "#ead9b8"; box(m, o + V(0, 3., -2), (11, 6., 3.5), st, ink=.05); [box(m, o + V(-5 + i * 1.25, 6.4, -.5), (.75, .8, .5), st) for i in range(9)]; m.box(o + V(0, 1.7, -.2), (2.5, 3.4, .1), C("#7a4a2a")); box(m, o + V(0, 3.6, -.2), (3., .35, .2), "#cbb78e")
    for x, h, r in ((-6.2, 9, 1.5), (6.2, 9, 1.5), (-3, 7.6, 1.), (3, 7.6, 1.)): cyl(m, o + V(x, 0, -1.4), r, h, st, ink=.05, n=20); solid(m, o + V(x, h, -1.4), [r * 1.25, .01], [0, r * 2.4], RED, ink=.05, n=20); rod(m, o + V(x, h + r * 2.2, -1.4), o + V(x, h + r * 2.2 + 1.3, -1.4), .05, "#4d3a2a"); m.box(o + V(x + .4, h + r * 2.2 + 1., -1.4), (.8, .5, .04), C(GOLD)); m.box(o + V(x, h * .55, r - 1.38), (.5, 1.1, .1), C("#2f4f8f"))
    for i, x in enumerate((-9.5, -7.3, -4.6, 4.6, 7.3, 9.5)): p = o + V(x, 0, 1.2 + .5 * (i % 2)); ball(m, p + up * .6, (1., .85, .8), "#3f8f4a"); [ball(m, p + V(.7 * cos(a), .7 + .35 * sin(a * 2), .55 + .15 * sin(a)), .13, RED if k % 2 else "#ffffff", ink=.012, n=8, k=6) for k, a in enumerate(np.linspace(.4, 2.8, 5))]
    m.box(o + V(0, .012, 6), (3., .04, 12), C("#ecd9ae")); clouds(m, o[2] - 42)
def study(m, o=(0, 0, 0)):
    """Small dark-blue writing room at night: desk at o+(0,0,-.2) (top y 1.35, 3.4 wide), window behind at x=3. Sit the writer behind it at o+(0,0,-1.3) with seat=1.1. Put candle(m,t,o+(1.2,1.35,-.3)) every frame."""
    o = V(*o); room(m, o, 16, 8, 8, "#4f6a92", "#33456b", 44, False); longtable(m, o + V(0, 0, -.2), 3.6, "#6b3d22"); lattice(m, o + V(3.3, 4.6, -3.4), 2., 3., "#23366e"); banner(m, o + V(-3.4, 5., -3.4), "#1f8a55", 1.3, 2.8); box(m, o + V(-5.6, 2.2, -3.), (2.2, 4.4, .8), WOOD); [box(m, o + V(-6.3 + .28 * i, 1.0 + 1.25 * j, -2.55), (.22, .8, .3), [RED, "#1f8a55", GOLD, "#2b4fa8"][(i + j) % 4], ink=.012) for i in range(6) for j in range(3)]
def chapel(m, o=(0, 0, 0)):
    """Quiet stone chapel: coloured glass window, two stone tombs at o+(+-1.7,0,-1.6) (top y 1.1)."""
    o = V(*o); room(m, o, 22, 8, 11, "#a8aec2", "#8087a0", "#8d93a8", False); box(m, o + V(0, 6., -3.9), (3.8, 6.6, .16), "#d9c6a0"); g = ["#ffcf4a", "#4aa8ff", "#ff6f6f", "#49c774", "#b98aff"]; [m.box(o + V(-1.2 + .8 * i, 3.6 + .9 * j, -3.78), (.72, .82, .08), C(g[(i * 2 + j * 3) % 5], True)) for i in range(4) for j in range(6)]
    for d in (-1, 1): box(m, o + V(d * 1.7, .5, -1.6), (2.2, 1., 3.2), "#c4c9d8"); box(m, o + V(d * 1.7, 1.05, -1.6), (2.5, .2, 3.5), "#dfe3ee"); solid(m, o + V(d * 7, 0, -3), [.6, .6, .4, .4, .6, .6], [0, .4, .6, 9, 9.3, 11], "#b9bfd0")

# ---------- film ----------
import engine.lighting as _li
_li.SUNS.update(candle=((-.55, .62, .56), .8, .34), moon=((-.5, .66, .56), .0, .42), grey=((-.5, .7, .5), .0, .12))
def close(p, d=4.5, yaw=0, h=.15, y=2.62, s=1.): return view(V(*p) + up * y * s, d * s, yaw, h)
def full(p, d=7.6, yaw=0, h=.4, y=1.75, s=1.): return view(V(*p) + up * y * s, d * s, yaw, h)
class TFilm(Film):
    """Film for one part of the long video. Adds 2D text drawn on the finished picture:
    F.tag(t0, t1, "ANNE OF CLEVES")            yellow name label, lower left
    F.stamp(t0, t1, "RULE #1", col, pos, size)  big tilted words; pos = (x, y) of its centre, 0..1 from the top left
    F.days((t, 335), (t2, 300))                 the day counter top right: value at each time, counts smoothly between them"""
    def __init__(self, name):
        import wave
        self.over = []; self.day = []; self.dir = Path(__file__).parent / name; self.words = json.loads((self.dir / "words.json").read_text()); self.signs = ("", "", ""); self.shots = []; self.cues = []; FILM[0] = self
        w = wave.open(str(self.dir / "voice.wav")); self.length = round(w.getnframes() / w.getframerate() * 30) / 30; self.lines = {}
        for x in self.words: a = self.lines.setdefault(x["line"], [x["s"], x["e"], x["who"]]); a[1] = x["e"]
    def voice(self, v, t):
        for a, b, w in self.lines.values():
            if w == v and a - .02 <= t <= b: return .25 + .75 * abs(sin(t * 15.5)) * (.55 + .45 * sin(t * 6.1) ** 2)
        return 0.
    def tag(self, t0, t1, text): self.over.append(("tag", t0, t1, text, None))
    def stamp(self, t0, t1, text, col="#e0262f", pos=(.5, .2), size=1.): self.over.append(("stamp", t0, t1, text, (col, pos, size)))
    def days(self, *keys): self.day = list(keys)
    def scene(self, world, music=0):
        s = super().scene(world, music); s.over, s.day, s.words = self.over, self.day, self.words; return s
