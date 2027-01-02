"""2D text on a finished 16:9 picture: word captions, name tags, stamps, the day counter."""
from functools import lru_cache
from math import sin
import numpy as np
from PIL import Image, ImageDraw, ImageFont
A, FR = "/home/user/long/fonts/Anton.ttf", "/home/user/long/eng/engine/fonts/Fredoka.ttf"
VC = {"N": "#ffffff", "H": "#ffd21f", "W": "#ff8a5c", "P": "#5df2c6", "D": "#ffd21f", "S": "#ff8a5c", "C": "#c9a6ff", "G": "#ffd21f", "M": "#ff9a8a", "R": "#8fd0ff", "F": "#d4ff6a"}
@lru_cache(None)
def font(p, n):
    f = ImageFont.truetype(p, n)
    if p == FR: f.set_variation_by_axes([700] if len(f.get_variation_axes()) == 1 else [700, 100])
    return f
@lru_cache(600)
def text(s, n, col, path, stroke, angle=0, bg=None, pad=0):
    f = font(path, n); x0, y0, x1, y1 = f.getbbox(s, stroke_width=stroke); a, d = f.getmetrics(); w, h = x1 - x0 + 2 * pad + 4, (a + d if path == FR else y1 - y0) + 2 * pad + 4
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    if bg: dr.rounded_rectangle((2, 2, w - 3, h - 3), max(4, pad // 2), fill=bg, outline="#1a1420", width=max(3, n // 14))
    dr.text((pad + 2 - x0, pad + 2 - (0 if path == FR else y0)), s, font=f, fill=col, stroke_width=stroke, stroke_fill="#1a1420")
    if angle: im = im.rotate(angle, Image.BICUBIC, expand=True)
    return im
def put(img, im, cx, cy, k=1.):
    if abs(k - 1) > .01: im = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.BILINEAR)
    H, W = img.shape[:2]; x, y = round(cx - im.width / 2), round(cy - im.height / 2); a = np.asarray(im); x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + im.width), min(H, y + im.height)
    if x1 <= x0 or y1 <= y0: return
    a = a[y0 - y:y1 - y, x0 - x:x1 - x].astype("f4"); al = a[..., 3:] / 255; r = img[y0:y1, x0:x1]; r[:] = (r * (1 - al) + a[..., 2::-1] * al + .5).astype("u1")
def groups(words):
    """1-4 words per caption: breaks at punctuation, at pauses and at about 17 letters."""
    G, g = [], []
    for i, w in enumerate(words):
        if g and (w["line"] != g[-1]["line"] or w["s"] - g[-1]["e"] > .35 or len(" ".join(x["w"] for x in g)) + len(w["w"]) > 17 or len(g) == 4 or g[-1]["w"].rstrip('"')[-1] in ".,!?…:;—"): G.append(g); g = []
        g.append(w)
    if g: G.append(g)
    return G
pop = lambda u, d=.12: 1. if u >= d else .72 + .28 * sin(1.5708 * u / d) + .1 * sin(3.1416 * u / d)
class Overlay:
    def __init__(self, scene, h=1080, caps=True):
        self.s, self.k, self.G = scene, h / 1080, groups(scene.words) if caps else []
        self.T = [(g[0]["s"] - .03, (self.G[i + 1][0]["s"] - .03 if i + 1 < len(self.G) and self.G[i + 1][0]["s"] - g[-1]["e"] < .45 else g[-1]["e"] + .22), g) for i, g in enumerate(self.G)]
    def draw(self, img, t):
        k = self.k; H, W = img.shape[:2]; vt = H > W; n = lambda v: max(6, round(v * k))
        for a, b, kind, tx, ex in [(o[1], o[2], o[0], o[3], o[4]) for o in self.s.over]:
            if not a <= t < b: continue
            u = min(t - a, 9); z = pop(u) * (1 if b - t > .08 else (b - t) / .08 * .6 + .4)
            if kind == "tag": im = text(tx, n(62), "#1a1420", A, 0, 2, "#ffd21f", n(20)); put(img, im, W * .05 + im.width / 2, H * (.6 if vt else .73), z)
            elif kind == "stamp": col, pos, size = ex; im = text(tx, n(118 * size), col, A, n(12 * size), 4 if pos[0] <= .5 else -4); put(img, im, W * pos[0], H * pos[1], z)
        D = self.s.day
        if D and t >= D[0][0]:
            v = np.interp(t, [d[0] for d in D], [d[1] for d in D]); i = int(np.ceil(v - 1e-6)); mv = any(a[0] <= t < b[0] and a[1] != b[1] for a, b in zip(D, D[1:]))
            un = [x[2] if len(x) > 2 else "DAY" for x in D if x[0] <= t][-1]; im = text(f"{i} {un}{'S' if i != 1 else ''} LEFT", n(58 if not mv else 66), "#ffffff" if not mv else "#ffd21f", A, 0, 0, "#c8202f", n(18)); put(img, im, W / 2 if vt else W * .965 - im.width / 2, H * (.13 if vt else .075), 1)
        for a, b, g in self.T:
            if a <= t < b: tx = " ".join(x["w"] for x in g); put(img, text(tx, n(92), VC[g[0]["who"]], FR, n(9)), W / 2, H * (.7 if vt else .885), pop(t - a, .09))
        return img
