"""Kit for "What If Your GRANDMA Secretly Trapped You in an Elevator With Your CRUSH?". `from lift import *` also gives everything in modern.py, tudor.py and kit.py.
Units: an adult is about 3.4 tall, +Y up, yaw 0 faces +Z (the camera), yaw in radians. t is always seconds in the whole PART."""
import modern as M_
from modern import *
import modern, tudor, kit

# ---------- people ----------
GRAN = who("Gran", "#f4cba2", "#7a4fc0", "#ffe28a", "#e3e5f0")                 # YOUR grandma: silver curls, round glasses, purple dress
SAM = who("Sam", "#e3a878", "#e8483f", "#fff4e0", "#4a2018")                   # your crush: red hoodie, brown bob
RAY = who("Ray", "#eab98c", "#3f6f9f", "#ffc83a", "#b9bdcc")                   # runs the building: grey moustache, blue jacket, cap
FIRE = who("Fire", "#8f5b3f", "#e8a12e", "#e8ff4a", "#170f16")                 # the firefighter
OTIS = who("Otis", "#ffd9b8", "#33405e", "#eef1f7", "#5a3423")                 # 1854, top hat
BETTY = who("Betty", "#ffdcc0", "#b8323f", "#ffe28a", "#8a4422")               # 1945, elevator operator
NICK = who("Nick", "#ffd9b0", "#7c8aa8", "#eef1f7", "#6b4a30")                 # 1999, alone in an elevator
GUY = [who("Guy0", "#ffdfbd", "#4aa8ff", "#fff4e0", "#3a2230"), who("Guy1", "#c98d62", "#49c774", "#fff4e0", "#1d1418"), who("Guy2", "#f0c090", "#ffb52e", "#27375f", "#b5602c"), who("Guy3", "#8f5b3f", "#b07fe0", "#fff4e0", "#170f16")]   # anybody
GENT = [who(f"Gent{i}", s, b, "#eef1f7", h) for i, (s, b, h) in enumerate((("#ffd9b8", "#5a4a3a", "#3a2230"), ("#e5b48c", "#3f5f4f", "#8a5a30"), ("#ffdfbd", "#6b3a4a", "#1d1418"), ("#f0c090", "#3a4a6b", "#b9bdcc")))]   # people of 1854
tudor.SIZE.update({"Gran": .88, "Sam": .97, "Ray": 1.02, "Fire": 1.1, "Betty": .96})
tudor.VOICE.update({"Gran": "G", "Sam": "M", "Ray": "R", "Fire": "F"})
kit.LOOK.update({"Gran": ("whitecurls", "glasses", "dress", "pearls"), "Sam": ("hair", "bob", "hood"), "Ray": ("hair", "stache", "cap2", "jacketopen"), "Fire": ("hair", "firehat", "jacketopen"),
    "Otis": ("hair", "beard", "tophat", "jacket"), "Betty": ("hair", "bob", "jacket", "pillbox"), "Nick": ("hair", "tuft", "jacket"), "Guy0": ("hair", "tuft"), "Guy1": ("hair", "beard"), "Guy2": ("hair", "glasses"), "Guy3": ("hair",),
    "Gent0": ("hair", "tophat", "jacket"), "Gent1": ("hair", "stache", "tophat", "jacket"), "Gent2": ("hair", "bun", "dress"), "Gent3": ("hair", "beard", "tophat", "jacket")})
modern.TIE.update({"Otis": "#c8202f", "Betty": "#ffd23c", "Nick": "#c8434f", "Gent0": "#2f7fb8", "Gent1": "#c8202f", "Gent3": "#ffc83a"})
_w2 = kit._wear
def _wear(m, names, head, H, hip, B, spec, slot, t):
    h = lambda x, y, z: head + H @ V(x, y, z); rest = []
    for a in names:
        if a == "tophat": T = H @ tilt(-.1); solid(m, h(0, .33, -.03), [.01, .72, .72, .43, .41, .46, .01], [0, 0, .06, .07, .6, .9, .9], "#26222f", T, .022, 28, .95); solid(m, h(0, .33, -.03), [.44, .435], [.1, .26], RED, T, 0, 28, .95)
        elif a == "cap2": T = H @ tilt(-.12); solid(m, h(0, .2, -.04), [.56, .58, .5, .3, .01], [0, .12, .3, .4, .42], "#2f4f78", T, .022, 28, .95); ball(m, h(0, .2, .5), (.42, .05, .26), "#24406a", T, .02); ball(m, h(0, .37, .48), (.1, .09, .03), GOLD, T, .01, 12, 8)
        elif a == "firehat": T = H @ tilt(-.1); solid(m, h(0, .17, -.06), [.78, .74, .56, .5, .34, .01], [0, .05, .1, .32, .5, .55], "#d8302c", T, .024, 30, 1.05); box(m, h(0, .48, .5), (.3, .34, .06), GOLD, T, .014); box(m, h(0, .5, .54), (.16, .18, .03), "#ffffff", T, .01)
        elif a == "pillbox": T = H @ roll(-.16); cyl(m, h(.06, .44, .02), .32, .2, "#b8323f", T, .02, 24); cyl(m, h(.06, .44, .02), .33, .06, GOLD, T, .01, 24)
        elif a == "sauce": ball(m, h(.13, -.3, .44), (.1, .065, .04), "#e0362f", H, .01, 12, 8); ball(m, h(.02, -.36, .4), (.05, .035, .03), "#e0362f", H, .008, 10, 7)
        else: rest.append(a)
    _w2(m, rest, head, H, hip, B, spec, slot, t)
kit._wear = _wear

# ---------- small things ----------
WORD = "SAMKNEW"                                                                # the seven letters, in order
STEPS = ("SAME ELEVATOR", "SCARE THEM", "FEED THEM", "NO PHONES", "QUESTIONS", "LIGHTS OUT", "")
def heard(v): 
    """1 while that voice is talking ("G" grandma, "M" Sam, "R" Ray, "F" firefighter), else 0."""
    return 1. if tudor.FILM[0] and tudor.FILM[0].voice(v, heard.t) > 0 else 0.
heard.t = 0
def jolt(t, t0, k=.25, dur=.9):
    """A shake that starts at t0 and dies out: use it as bob= or add it to a position."""
    d = t - t0; return k * sin(d * 38) * max(0, 1 - d / dur) ** 2 if 0 <= d < dur else 0.
def bigbtn(m, p, text="S", lit=1., s=1., press=0., R=eye3, col="#ffd23c"):
    """A round elevator button (radius .5 at s=1) with a letter, facing +Z of R. lit 0 = dark and empty, 1 = glows with its letter. press 0..1 pushes it in."""
    p = V(*p); q = lambda z: p + R @ V(0, 0, z * s); F_ = R @ tilt(pi / 2); cyl(m, q(0), .62 * s, .12 * s, "#e9eef6", F_, .026 * s, 32); cyl(m, q(.12 - .09 * press), .49 * s, .12 * s, C(col, True) if lit > .5 else "#56607a", F_, .02 * s, 32)
    if lit > .5: text3(m, q(.26 - .09 * press), text, .56 * s, INKY, R, .03 * s)
def paw(m, p, a, col="#2e2940"):
    """The cat's arm: comes from a (out of the picture) and its white paw touches p."""
    p, a = V(*p), V(*a); d = unit(a - p); tube(m, [a, lerp(a, p, .5) + up * .04, p + d * .1], [.17, .15, .13], col, .02, 14); ball(m, p + d * .05, (.17, .15, .17), "#ffffff", ink=.02); [ball(m, p + d * .03 + V(x * .085, .05, .1), .05, "#ffffff", ink=.012, n=10, k=7) for x in (-1, 0, 1)]
def notebook(m, p, R=eye3, s=1., done=0, peel=0., only=None):
    """Grandma's notebook page (2.9 x 3.6 at s=1), facing +Z of R. Title THE PLAN, seven steps, the first `done` ticked. Line 7 is under tape; peel 0..1 takes the tape off and shows ACT SURPRISED in somebody else's red handwriting."""
    p = V(*p); q = lambda x, y, z=0.: p + R @ (V(x, y, z) * s); box(m, q(.06, -.06, -.1), (3.05 * s, 3.75 * s, .12 * s), "#7a4fc0", R, .024); box(m, q(0, 0, 0), (2.9 * s, 3.6 * s, .08 * s), "#fff8e4", R, .016)
    [rod(m, q(x, 1.68, -.06), q(x, 1.98, .06), .035 * s, "#8b97ad", .008, 8) for x in np.linspace(-1.2, 1.2, 9)]; text3(m, q(0, 1.36, .06), "THE PLAN", .32 * s, "#7a4fc0", R, .02 * s)
    for i, w in enumerate(STEPS):
        y = .92 - .4 * i; text3(m, q(-1.18, y, .06), str(i + 1), .25 * s, "#1f1a28", R, .02 * s)
        if w: ww = tudor._rects(w)[1] * .22 * s; text3(m, p + R @ (V(-.92, y, .06) * s + V(ww / 2, 0, 0)), w, .22 * s, "#3a3450", R, .02 * s)
        if i < done: rod(m, q(1.0, y, .09), q(1.1, y - .1, .09), .035 * s, "#2fae4f", 0, 8); rod(m, q(1.1, y - .1, .09), q(1.3, y + .14, .09), .035 * s, "#2fae4f", 0, 8)
    y = .92 - 2.4
    if peel > .05: T = R @ roll(.05); ww = tudor._rects("ACT SURPRISED")[1] * .25 * s; text3(m, p + R @ (V(-.9, y, .06) * s + V(ww / 2, 0, 0)), "ACT SURPRISED", .25 * s, "#e0262f", T, .02 * s)
    if peel < .98: e = 2.3 * peel; T = R @ roll(-.03) @ rot(-.9 * peel); box(m, q(.17 + e, y + .1 * peel, .1 + 1.1 * peel), (2.2 * s, .36 * s, .02 * s), "#e0c67a", T, .012)
def fiver(m, p, R=eye3, s=1.):
    """A five-dollar bill, 1.1 x .5 at s=1."""
    p = V(*p); box(m, p, (1.1 * s, .5 * s, .02), "#8fc98a", R, .014); box(m, p + R @ V(0, 0, .012), (.98 * s, .38 * s, .012), "#c4e6b8", R, 0); ball(m, p + R @ V(0, 0, .015), (.15 * s, .15 * s, .012), "#8fc98a", R, .008, 16, 9); [text3(m, p + R @ V(x * .36 * s, 0, .03), "5", .24 * s, "#2f6f3a", R, .01) for x in (-1, 1)]
def heart(m, p, s=1., col="#ff4f6e"):
    """A heart, .8 wide at s=1."""
    p = V(*p); [ball(m, p + V(d * .135 * s, .03 * s, 0), (.17 * s, .32 * s, .1 * s), col, roll(-d * .68), .018, 16, 10) for d in (1, -1)]
def hearts(m, t, p, n=5): [heart(m, V(*p) + V(.7 * sin(i * 2.3 + t), ((t * .5 + i / n) % 1) * 1.8, .1 * i), .8 * sin(pi * ((t * .5 + i / n) % 1))) for i in range(n)]
def qcard(m, p, text="?", R=eye3, s=1., col="#ffffff", ink="#e0262f"):
    """A question card, .8 x 1.1 at s=1, with a word or a question mark."""
    box(m, p, (.8 * s, 1.1 * s, .04), col, R, .018); text3(m, V(*p) + R @ V(0, 0, .03), text, min(.55, 1.1 / max(1, len(text)) + .08) * s, ink, R, .015)
def balloons(m, t, p, n=5, h=2.6, seed=0):
    """A bunch of balloons tied at p."""
    for i in range(n): c = ("#ff4f6e", "#ffd23c", "#4aa8ff", "#49c774", "#b07fe0", "#ff8f3a")[(i + seed) % 6]; q = V(*p) + V(.62 * sin(i * 2.4 + seed) + .08 * sin(t * 1.6 + i), h + .45 * cos(i * 1.7 + seed) + .07 * sin(t * 2.1 + i), .3 * cos(i * 2.4)); rod(m, p, q - up * .4, .014, "#ffffff", .006, 6); ball(m, q, (.36, .44, .36), c)
def trumpet(m, p, R=eye3, s=1.):
    """A trumpet: the mouthpiece is at p, the bell points along +Z of R."""
    p = V(*p); q = lambda x, y, z: p + R @ (V(x, y, z) * s); rod(m, q(0, 0, 0), q(0, 0, 1.1), .045 * s, GOLD, .012, 10); solid(m, q(0, 0, .95), [.05 * s, .08 * s, .16 * s, .34 * s], [0, .15 * s, .3 * s, .42 * s], GOLD, R @ tilt(pi / 2), .016, 22); [rod(m, q(0, -.14, .35 + .14 * i), q(0, .16, .35 + .14 * i), .04 * s, GOLD, .01, 8) for i in range(3)]; rod(m, q(0, -.14, .28), q(0, -.14, .8), .035 * s, GOLD, .01, 8)
def basketrope(m, p, top, food=True, s=1.):
    """Grandma's basket on a string: p = bottom of the basket, top = where the string goes."""
    p = V(*p); basket(m, p, .5 * s, .5 * s, fill=0); rod(m, p + V(-.45 * s, .5 * s, 0), p + V(0, 1.15 * s, 0), .03, "#8a5a30", .01, 8); rod(m, p + V(.45 * s, .5 * s, 0), p + V(0, 1.15 * s, 0), .03, "#8a5a30", .01, 8); rod(m, p + V(0, 1.15 * s, 0), top, .025, "#fff3dc", .01, 8)
    if food: [dumpling(m, p + V(x * .22, .46 + .12 * (abs(x) < .5), .1) * s, .9 * s) for x in (-1, 0, 1)]

# ---------- the elevator, inside ----------
PX, PZ = 3.3, -2.28
HATCH = V(.5, 6.2, -1.45)
def btn(i, o=(0, 0, 0)): 
    """Middle of button i (0..6) on the panel."""
    return V(*o) + V(PX, 4.55 - .47 * i, PZ + .2)
def stopbtn(o=(0, 0, 0)): return V(*o) + V(PX - .33, 1.15, PZ + .25)
def closebtn(o=(0, 0, 0)): return V(*o) + V(PX + .33, 1.15, PZ + .2)
def speaker(o=(0, 0, 0)): return V(*o) + V(PX, 5.3, PZ + .1)
def cabin(m, o=(0, 0, 0)):
    """INSIDE the elevator, seen from the doors (so people who face the door face us). Floor x -4.2..4.2, z -2..2.5. YOU at o+(-1.5,0,-.3), SAM at o+(.9,0,-.3). Button panel on the back wall, right: draw it with liftpanel(m,t,o,lit) in F.every. Hatch in the ceiling: hatch(m,t,o,open). Camera yaw -25..25, dist 5..11."""
    o = V(*o); m.box(o + V(0, -.1, 2), (9, .1, 9), C("#7a3f52")); [m.box(o + V(-3.6 + 1.2 * i, -.045, -1.8 + 1.2 * j), (1.2, .03, 1.2), C("#a8566a")) for i in range(7) for j in range(7) if (i + j) % 2]
    box(m, o + V(0, 3.2, -2.5), (9, 6.5, .2), "#c9814a", ink=0)
    for x in (-3.3, -1.1, 1.1): box(m, o + V(x, 3.9, -2.38), (1.95, 3.5, .08), "#e8a763", ink=.02); box(m, o + V(x, 3.9, -2.33), (1.6, 3.15, .04), "#f0b877", ink=.012); box(m, o + V(x, 1., -2.38), (1.95, 1.5, .08), "#b36f3d", ink=.02)
    rod(m, o + V(-4.3, 1.98, -2.1), o + V(2.1, 1.98, -2.1), .08, "#f4d27a", .02, 12); [rod(m, o + V(x, 1.98, -2.1), o + V(x, 1.98, -2.4), .05, "#f4d27a", .012, 8) for x in (-3.3, -1.1, 1.1)]; box(m, o + V(0, .16, -2.34), (9, .32, .14), "#f4d27a", ink=.02)
    for d in (-1, 1): m.box(o + V(d * 10.6, 4, -2.7), (12, 16, .2), C("#3d3050")); m.box(o + V(d * 10.6, -.2, 2), (12, .2, 9), C("#2f2540"))
    m.box(o + V(0, 9.6, -2.7), (34, 6, .2), C("#3d3050"))
    for d in (-1, 1): box(m, o + V(d * 4.5, 3.2, -1.1), (.2, 6.5, 2.9), "#b9733f", ink=.02); box(m, o + V(d * 4.38, 3.2, .36), (.34, 6.5, .18), "#f4d27a", ink=.02)
    box(m, o + V(0, 6.32, -1.5), (9, .2, 1.9), "#fff1d2", ink=.02); [m.box(o + V(x, 6.2, -1.45), (1.9, .08, .9), C("#fffbe6", True)) for x in (-2.8, 2.6)]
    box(m, o + V(PX, 3.28, PZ), (1.7, 5.05, .16), "#aab4c6", ink=.026); box(m, o + V(PX, 5.3, PZ + .09), (1.25, .62, .04), "#3a4258", ink=.014); [m.ball(o + V(PX - .48 + .16 * i, 5.14 + .16 * j, PZ + .12), .038, C("#14111c"), 0, eye3, 8, 6) for i in range(7) for j in range(3)]
def liftpanel(m, t, o=(0, 0, 0), lit="", press=-1, k=1., stop=0., close_=0., sign="3 1/2"):
    """The buttons, every frame. lit="SAM" = those letters glow. press=i pushes button i in by k. stop / close_ 0..1 push the red STOP and the > < close button. The little red light by the speaker glows while grandma talks. sign = text over the panel ("" = none)."""
    o = V(*o); heard.t = t
    for i in range(7): bigbtn(m, btn(i, o) - V(0, 0, .16), WORD[i], 1 if i < len(lit) else 0, .36, k if press == i else 0)
    a = stopbtn(o); cyl(m, a - V(0, 0, .17), .25, .06, GOLD, tilt(pi / 2), .014, 24); solid(m, a - V(0, 0, .12 + .07 * stop), [.1, .1, .2, .2, .01], [0, .1, .12, .19, .24], "#e8202c", tilt(pi / 2), .016, 24)
    a = closebtn(o); cyl(m, a - V(0, 0, .12), .23, .1 - .06 * close_, "#e9eef6", tilt(pi / 2), .016, 24); z = V(0, 0, .0 - .06 * close_); [(rod(m, a + z + V(d * .15, .07, 0), a + z + V(d * .04, 0, 0), .018, INKY, 0, 6), rod(m, a + z + V(d * .15, -.07, 0), a + z + V(d * .04, 0, 0), .018, INKY, 0, 6)) for d in (-1, 1)]
    g = heard("G") or heard("R"); m.ball(o + V(PX + .7, 5.56, PZ + .12), .06, C("#ff3b30" if g else "#5a2a2a", bool(g)), 0, eye3, 10, 7)
    if sign: ledsign(m, o + V(-1.1, 5.95 - .12, -2.25), sign, .42)
def hatch(m, t, o=(0, 0, 0), open=0., light=True):
    """The little door in the ceiling, over the middle; open 0..1 swings it down."""
    c = V(*o) + HATCH; box(m, c, (1.9, .1, 1.2), "#8a93a8", ink=.02); (open > .03) and m.box(c - V(0, .06, 0), (1.6, .03, .95), C("#fff2c0" if light else "#2a3358", light)); h = c + V(.8, -.08, 0); R = roll(1.5 * open); box(m, h + R @ V(-.8, 0, 0), (1.6, .08, .95), "#c9d1de", R, .018); ball(m, h + R @ V(-1.35, -.07, .1), .07, GOLD, ink=.01, n=10, k=7)
def roof(m, o=(0, 0, 0)):
    """ON TOP of the elevator, in the shaft: the roof is the floor (x -3.6..3.6, z -2..2), hatch hole at o+(0,0,.5), thick cables go up at x -.5 and .5, z -1.3. Grandma stands at o+(-1.5,0,0). Light "gold"."""
    o = V(*o); box(m, o + V(0, -.2, 0), (8, .4, 4.4), "#8a93a8"); m.box(o + V(0, .03, .6), (1.7, .05, 1.1), C("#fff2c0", True)); box(m, o + V(0, .08, 1.22), (2., .12, .12), GOLD, ink=.012); box(m, o + V(0, .08, -.02), (2., .12, .12), GOLD, ink=.012); [rod(m, o + V(x, 0, -1.3), o + V(x, 14, -1.3), .07, "#39445e", .016, 10) for x in (-.5, -.2, .2, .5)]
    m.box(o + V(0, 5, -3.4), (22, 22, .2), C("#5b4a63")); [box(m, o + V(-9 + 2.1 * i + (j % 2), -2.5 + 1. * j, -3.28), (1.9, .8, .06), "#6b5874", ink=.01) for i in range(10) for j in range(13)]; [box(m, o + V(d * 4.9, 5, -2.9), (.35, 18, .35), "#8b97ad", ink=.02) for d in (-1, 1)]; box(m, o + V(0, .35, -1.3), (1.9, .7, .5), "#e0a83a", ink=.02); m.box(o + V(0, -1.2, 3), (22, .1, 3), C("#2a2235"))

# ---------- grandma's control room ----------
TV = V(0, 4.95, -3.75)
def booth(m, o=(0, 0, 0)):
    """Grandma's secret control room in the basement. Desk at o+(0,0,.3) (top y 1.35, x -3..3). GRAN sits at o+(-1.9,0,-1), RAY at o+(1.9,0,-1), seat=1.1, facing us. Big tv on the wall behind them: draw tv(m,t,o,...) every frame. Cupboard at o+(-6.3,0,-3.2), top y 2.9 (good place for the cat). Pipes, boiler right."""
    o = V(*o); room(m, o, 20, 8, 9, "#8fc4ae", "#5b8f7c", "#a3785a", False); longtable(m, o + V(0, 0, .3), 6.4, "#b5543c", 1.35, 1.7); [chair(m, o + V(x, 0, -1.1), 0, 1.0, "#7a4a2a") for x in (-1.9, 1.9)]
    box(m, o + V(-6.3, 1.45, -3.2), (2.4, 2.9, 1.2), "#7a4a2a"); [box(m, o + V(-6.3 + d * .6, 1.5, -2.57), (1.05, 2.4, .06), "#9a6238", ink=.014) for d in (-1, 1)]; [ball(m, o + V(-6.3 + d * .14, 1.6, -2.5), .07, GOLD, ink=.01) for d in (-1, 1)]
    cyl(m, o + V(7, 0, -2.8), 1.25, 4.2, "#c86a4a", n=30); ball(m, o + V(7, 4.2, -2.8), (1.25, .5, 1.25), "#c86a4a"); cyl(m, o + V(7, 2.6, -1.56), .34, .08, "#ffffff", tilt(pi / 2), .02, 20); rod(m, o + V(7, 4.5, -2.8), o + V(7, 9, -2.8), .3, "#d98a5a", .02, 14); [rod(m, o + V(-10, y, -3.7), o + V(-3.4, y, -3.7), .13, c, .016, 10) for y, c in ((7.6, "#d98a5a"), (8.1, "#c9d1de"))]; rod(m, o + V(3.4, 7.6, -3.7), o + V(7, 7.6, -3.7), .13, "#d98a5a", .016, 10)
    box(m, o + V(4.6, 4.4, -3.9), (1.6, 1.7, .1), "#7a4a2a"); [(rod(m, o + V(4.05 + .37 * i, 4.9 - .75 * j, -3.8), o + V(4.05 + .37 * i, 4.6 - .75 * j, -3.8), .03, GOLD, .008, 6), ball(m, o + V(4.05 + .37 * i, 4.95 - .75 * j, -3.8), .07, GOLD, ink=.008, n=10, k=7)) for i in range(4) for j in range(2)]; box(m, o + TV, (6.2, 4., .3), INKY)
def tv(m, t, o=(0, 0, 0), a=None, b=None, dark=False, lit="", show=True):
    """The big screen in booth(o): live picture of YOU (left) and SAM (right) in the elevator. a and b are dicts of actor() options for YOU and SAM (expr=, turn=, hands=, bob=...). dark=True: lights out."""
    c = V(*o) + TV; m.box(c + V(0, 0, .16), (5.7, 3.5, .04), C("#33406f" if dark else "#f3bd80", True)); [m.box(c + V(x, .3, .19), (1.5, 2.3, .02), C("#3f4d80" if dark else "#ffd29a", True)) for x in (-1.9, -.1, 1.7)]; m.box(c + V(0, -1.6, .25), (5.7, .25, .2), C("#7a3f52"))
    if show: you(m, t, c + V(-1.15, -1.5, .55), 0, **{"s": .8, **(a or {})}); actor(m, t, SAM, c + V(1.15, -1.5, .55), 0, **{"s": .8, **(b or {})})
    [m.ball(c + V(2.6, 1.3 - .3 * i, .25), .09, C("#ffd23c" if i < len(lit) else "#5d5570", i < len(lit)), 0, eye3, 10, 7) for i in range(7)]; m.ball(c + V(-2.55, 1.5, .24), .1 * (sin(t * 6) > -.3), C("#ff3b30", True), 0, eye3, 10, 7)

# ---------- the lobby: the elevator from outside ----------
LY, LS = V(-1.15, 0, -4.9), V(1.15, 0, -4.9)
def lobby(m, o=(0, 0, 0), home1=True):
    """The ground floor. Elevator in the middle of the back wall: draw liftdoors(m,t,o,open,sign) every frame; people INSIDE it stand at o+LY and o+LS (up to 4: x -1.7..1.7, z -5.6..-4.3). SAM's own front door is at o+(7.4,0,-3.1) with the sign SAM. Free floor x -9..9, z -2..5."""
    o = V(*o); [m.box(o + V(0, -.06, -2.9 + 1.1 * i), (26, .12, 1.08), C("#e9d3b0" if i % 2 else "#f4e3c6")) for i in range(10)]; W = "#6fb3c9"
    for x, w in ((-7.9, 10.2), (7.9, 10.2)): box(m, o + V(x, 4.5, -3.5), (w, 9, .3), W, ink=0); box(m, o + V(x, .75, -3.32), (w, 1.5, .08), "#3f8299", ink=.02)
    box(m, o + V(0, 7.2, -3.5), (5.7, 3.7, .3), W, ink=0); [box(m, o + V(d * 2.95, 2.75, -3.3), (.42, 5.7, .5), "#f4d27a") for d in (-1, 1)]; box(m, o + V(0, 5.5, -3.3), (6.3, .42, .5), "#f4d27a")
    m.box(o + V(0, -.05, -5.2), (5.6, .1, 3.4), C("#a8566a")); box(m, o + V(0, 2.9, -6.7), (5.8, 6, .2), "#e8a763", ink=0); [box(m, o + V(x, 3., -6.55), (1.6, 3.6, .06), "#f0b877", ink=.014) for x in (-1.85, 0, 1.85)]; [box(m, o + V(d * 2.85, 2.9, -5.2), (.2, 6, 3.), "#b9733f", ink=.014) for d in (-1, 1)]; m.box(o + V(0, 5.28, -5.2), (4.6, .08, 1.6), C("#fffbe6", True))
    box(m, o + V(3.75, 2.3, -3.28), (.5, .9, .08), "#c9d1de", ink=.014); m.ball(o + V(3.75, 2.3, -3.2), .15, C("#ffd23c", True), .014, eye3, 14, 9)
    [box(m, o + V(-7.9 + .95 * i, 3.1 - .8 * j, -3.25), (.85, .7, .16), ("#e07f5a", "#ffc83a", "#8d63c9")[(i + j) % 3], ink=.014) for i in range(4) for j in range(3)]; cyl(m, o + V(-4.5, 0, -2.4), .5, .8, "#e07f5a", n=22); [ball(m, o + V(-4.5 + .5 * sin(i * 2.4), 1.3 + .3 * i, -2.4 + .2 * cos(i * 2)), (.5, .2, .3), "#3f8f4a", roll(.8 * sin(i * 2.4)), .018, 12, 8) for i in range(6)]
    if home1: box(m, o + V(7.4, 2.35, -3.3), (2.9, 4.8, .12), "#fff6e0"); box(m, o + V(7.4, 2.2, -3.2), (2.4, 4.4, .12), "#e8483f"); ball(m, o + V(6.5, 2.1, -3.05), .12, GOLD); board(m, o + V(7.4, 3.4, -3.1), "SAM", .5); board(m, o + V(7.4, 5.4, -3.25), "FLOOR 1", .42, "#3f8299", "#ffffff")
def liftdoors(m, t, o=(0, 0, 0), open=0., sign="1", col="#c9d1de"):
    """The two sliding doors of lobby(o) and the floor sign over them; open 0..1."""
    o = V(*o)
    for d in (-1, 1): x = d * (1.37 + 2.5 * open); w = 2.74; box(m, o + V(x, 2.65, -3.72 - .02 * d), (w, 5.3, .1), col, ink=.02); box(m, o + V(x, 2.65, -3.66 - .02 * d), (w - .6, 4.6, .04), "#dfe5ee", ink=.012)
    if sign: ledsign(m, o + V(0, 6.3, -3.2), sign, .55)
def party(m, t, o=(0, 0, 0), t0=0.):
    """Balloons left and right, banner FINALLY!, table with a big cake at o+(5.6,0,-.6); confetti from t0."""
    o = V(*o); [balloons(m, t, o + V(x, .2, z), 5, 4.2, i) for i, (x, z) in enumerate(((-7.6, -1.6), (-4.9, -2.4), (4.3, -2.6), (8.6, -1.4)))]; board(m, o + V(0, 7.6, -3.0), "FINALLY!", .9, "#ff4f6e", "#ffffff", roll(.03 * sin(t * 2))); longtable(m, o + V(5.8, 0, -.6), 2.2, "#ffffff", 1.35, 1.3); cake(m, o + V(5.8, 1.35, -.6), 1.7); t > t0 and [confetti(m, t, o + V(x, 5.5, 0), t0 + .15 * i, 50, 3.5) for i, x in enumerate((-4, 0, 4))]

# ---------- places for the true stories ----------
def sway(x, t, k=1.): 
    """Height of the shaky bridge at x: put people's feet at o + V(x, sway(x,t), 0)."""
    return -.95 * (1 - (x / 9.) ** 2) + k * (.16 * sin(t * 3.1 + x * .8) + .07 * sin(t * 5.3 - x * 1.3))
def shakybridge(m, t, o=(0, 0, 0), k=1.):
    """1974: a long rope bridge high over a river, x -9..9, swaying (draw every frame; k = how much). Stand people at o+V(x, sway(x,t,k), 0)."""
    o = V(*o); m.box(o + V(0, -6, -40), (160, 90, .2), C("#9fdcf7", True)); [m.ball(o + V(-24 + 9.5 * i, 2 + 2 * sin(i * 2.1), -30), (6, 7 + 2 * sin(i), 3), C("#5fae7a"), 0, eye3, 16, 10) for i in range(7)]; m.box(o + V(0, -13, -8), (70, .2, 40), C("#3fa0d8")); [m.box(o + V(-6 + 4.3 * i + sin(t * 1.5 + i), -12.8, -4 - 2.2 * (i % 3)), (2.4, .08, .18), C("#dff4ff", True)) for i in range(6)]
    for d in (-1, 1): box(m, o + V(d * 13.4, -7.2, -1), (9, 14, 8), "#a8764a"); box(m, o + V(d * 13.4, -.1, -1), (9.2, .5, 8.2), "#6fbf5a"); fir(m, o + V(d * 11.8, .1, -3), 4.6); fir(m, o + V(d * 14.6, .1, -3.6), 6); [rod(m, o + V(d * 9.1, -.6, z), o + V(d * 9.1, 2.2, z), .14, "#7a4a2a", .02, 10) for z in (-.9, .9)]
    X = np.linspace(-9, 9, 31); [box(m, o + V(x, sway(x, t, k) - .09, 0), (.5, .12, 1.9), "#c98b45" if i % 2 else "#b5793a", roll(-.02 * x), .016) for i, x in enumerate(X)]
    for z in (-.95, .95): P = [o + V(x, sway(x, t, k) + 1.55 + .6 * (x / 9) ** 2, z) for x in X[::2]]; [rod(m, a, b, .05, "#f0d9a0", .012, 8) for a, b in zip(P, P[1:])]; [rod(m, o + V(x, sway(x, t, k), z), o + V(x, sway(x, t, k) + 1.55 + .6 * (x / 9) ** 2, z), .025, "#f0d9a0", .008, 6) for x in X[::3]]
def safebridge(m, o=(0, 0, 0)):
    """A low, solid, boring bridge over a tiny stream. Stand people at o+(x,.5,0), x -4..4."""
    o = V(*o); m.box(o + V(0, 6, -16), (80, 30, .2), C("#bfeaff", True)); ground(m, "#7fcf6a", o, 60, n=10); m.box(o + V(0, .02, -2), (3.2, .06, 26), C("#4aa8d8")); box(m, o + V(0, .3, 0), (8.6, .4, 2.6), "#b9a58c"); [box(m, o + V(0, 1.25, z), (8.6, .22, .22), "#d8c6ac") for z in (-1.2,)]; [box(m, o + V(x, .85, -1.2), (.3, .8, .3), "#d8c6ac", ink=.014) for x in (-4, -2, 0, 2, 4)]; [tree(m, o + V(x, 0, -6), 4.4) for x in (-8, -4.6, 5, 8.6)]
def expo(m, t, o=(0, 0, 0), drop=0., cut=False, swing_=0.):
    """New York, 1854: a tall open elevator in a glass hall. The platform is at y 5.2 and falls .55 when drop goes 0 to 1. OTIS stands at otis_spot(o,drop). cut=True: the rope is cut. Put a crowd at o+(x,0,2..4), backs to us (yaw pi)."""
    o = V(*o); m.box(o + V(0, 8, -9), (44, 26, .2), C("#cfeaf2", True)); [(rod(m, o + V(x, 0, -8.6), o + V(x, 16, -8.6), .14, "#3f8f8a", .02, 8)) for x in range(-18, 19, 4)]; [rod(m, o + V(-20, y, -8.6), o + V(20, y, -8.6), .1, "#3f8f8a", .016, 8) for y in (3, 6.5, 10, 13.5)]; [m.box(o + V(0, -.06, -7 + 2. * i), (44, .12, 1.96), C("#d9a066" if i % 2 else "#cf9459")) for i in range(9)]
    [banner(m, o + V(x, 9.4, -8.3), c, 1.9, 4.2, False) for x, c in ((-13, RED), (-8, "#ffc83a"), (8, "#ffc83a"), (13, RED))]; [box(m, o + V(d * 2.6, 6, -2), (.4, 12, .5), "#8a5a30") for d in (-1, 1)]; [box(m, o + V(d * 2.35, .6 + .75 * i, -2), (.14, .36, .3), "#39445e", ink=.01) for d in (-1, 1) for i in range(15)]; box(m, o + V(0, 12, -2), (6.2, .6, 1.), "#8a5a30"); cyl(m, o + V(0, 11.2, -2.2), .5, .4, GOLD, tilt(pi / 2))
    y = 5.2 - .55 * drop; box(m, o + V(0, y - .15, -2), (4.5, .3, 2.6), "#b5793a"); [rod(m, o + V(d * 2.1, y, -2), o + V(d * 2.1, y + 4.2, -2), .09, "#39445e", .016, 8) for d in (-1, 1)]; rod(m, o + V(-2.1, y + 4.2, -2), o + V(2.1, y + 4.2, -2), .12, "#39445e", .016, 8)
    if cut: P = [o + V(.5 * sin(i * .9 + t * 6) * (i / 6), 11.2 - .42 * i, -2) for i in range(7)]; [rod(m, a, b, .07, "#f0d9a0", .014, 8) for a, b in zip(P, P[1:])]; [rod(m, o + V(d * 2.1, y + .9, -1.9), o + V(d * 2.5, y + .55, -1.9), .1, "#ff5a3c", .016, 8) for d in (-1, 1) if drop > .9]
    else: rod(m, o + V(0, y + 4.2, -2), o + V(0, 11.2, -2), .07, "#f0d9a0", .014, 8)
def otis_spot(o=(0, 0, 0), drop=0.): return V(*o) + V(0, 5.2 - .55 * drop, -1.9)
def fallcab(m, t, o=(0, 0, 0), v=14.):
    """An elevator car cut open, falling down its shaft: the walls race UP past it at speed v (0 = stands still). Stand people at o+(-1.2,0,0) and o+(1.2,0,0); ceiling at y 4.9."""
    o = V(*o); m.box(o + V(0, 2, -4), (40, 40, .2), C("#3b4a78")); [m.box(o + V(d * 6.6, -8 + (i * 3.1 + t * v) % 24.8, -3.6), (4.6, .3, .2), C("#5f74b0")) for d in (-1, 1) for i in range(8)]; [m.box(o + V(d * (4.4 + .5 * (i % 3)), -8 + (i * 2.3 + t * v * 1.6) % 25.3, 1), (.07, 1.9, .05), C("#ffffff", True)) for d in (-1, 1) for i in range(11) if v > 3]
    box(m, o + V(0, -.15, 0), (6.4, .3, 3), "#f4d27a"); box(m, o + V(0, 5.05, 0), (6.4, .3, 3), "#f4d27a"); box(m, o + V(0, 2.45, -1.5), (6.4, 5., .2), "#e8a763"); [box(m, o + V(x, 2.9, -1.38), (1.7, 3.1, .05), "#f0b877", ink=.014) for x in (-2, 0, 2)]; [box(m, o + V(d * 3.15, 2.45, -.6), (.16, 5., 1.9), "#b9733f", ink=.02) for d in (-1, 1)]; [rod(m, o + V(x, 5.2, 0), o + V(x + (.3 * sin(t * 9 + x * 9) if v > 3 else 0), 7 if v > 3 else 20, 0), .06, INKY, .012, 8) for x in (-.3, .3)]
def tower(m, t, o=(0, 0, 0), fl=1., broken=False):
    """New York, 1945: a very tall tower with a glass shaft down its middle and a small red elevator in it; fl 1 = floor 75 (y 27), 0 = the ground. View like view(o+V(0,15,0), 50)."""
    o = V(*o); m.box(o + V(0, 20, -30), (200, 90, .2), C("#8fc8ea", True)); m.box(o + V(0, -.3, 0), (200, .6, 60), C("#8d8aa0")); [box(m, o + V(x, h / 2, -9), (5.5, h, 5), c) for x, h, c in ((-21, 11, "#c9a078"), (-14.5, 16, "#b58a8a"), (13.5, 13, "#a8a4c0"), (20.5, 18, "#c9a078"), (27.5, 9, "#b58a8a"), (-28, 8, "#a8a4c0"))]
    for y, w, h in ((0, 13, 8), (8, 10.5, 12), (20, 8, 9), (29, 5, 2.5)): box(m, o + V(0, y + h / 2, -3), (w, h, 5), "#e9dcc0"); [m.box(o + V(d * (1.7 + 1.1 * i), y + .9 + 1.25 * j, -.48), (.55, .75, .05), C("#5f7f9f")) for d in (-1, 1) for i in range(int((w / 2 - 1.6) / 1.1)) for j in range(int(h / 1.25))]
    rod(m, o + V(0, 31, -3), o + V(0, 38, -3), .35, "#c9d1de", .03, 12); m.box(o + V(0, 14.6, -.45), (2., 29, .1), C("#2f3a5f")); y = 1.1 + 26 * fl; box(m, o + V(0, y, -.2), (1.7, 2.2, .5), RED, ink=.06); m.box(o + V(0, y, .1), (1., 1.3, .1), C("#fff2b8", True)); (not broken) and [rod(m, o + V(x, y + 1, -.2), o + V(x, 29, -.2), .06, "#f0d9a0", 0, 6) for x in (-.3, .3)]

def stuck(m, t, o=(0, 0, 0), dy=0.):
    """The house cut open: the elevator hangs exactly BETWEEN floor 3 and floor 4 (rooms with lamps left and right). People in it stand at o+(-1.2,dy,0) and o+(1.2,dy,0). View like view(o+V(0,2.4,0), 17)."""
    o = V(*o); m.box(o + V(0, 2, -4), (60, 50, .2), C("#e9b98a")); m.box(o + V(0, 2, -3.8), (8.2, 50, .1), C("#4a3a5c"))
    for d in (-1, 1):
        box(m, o + V(d * 4.35, 2, -1.5), (.4, 50, 4.6), "#b5543c", ink=.02); x = o + V(d * 9.6, 0, 0)
        for y, c, n in ((3.1, "#8fd0c0", "4"), (-5.1, "#f0c56a", "3")): box(m, x + V(0, y, -1.5), (10.2, .5, 4.6), "#b5543c", ink=.02); m.box(x + V(0, y + 4, -3.7), (10.2, 7.6, .1), C(c)); sign(m, x + V(-d * 1.9, y + 3.3, -3.6), "FLOOR " + n, .7); box(m, x + V(d * 1.2, y + 2., -3.5), (2.2, 3.6, .2), "#7a4a2a"); ball(m, x + V(d * 1.2 - .8, y + 1.9, -3.35), .12, GOLD); cyl(m, x + V(d * 3.6, y + .25, -2.6), .4, .7, "#e07f5a"); [ball(m, x + V(d * 3.6 + .4 * sin(i * 2.4), y + 1.3 + .3 * i, -2.6), (.42, .2, .3), "#3f8f4a", roll(.8 * sin(i * 2.4)), .016, 12, 8) for i in range(4)]
    q = o + V(0, dy, 0); [rod(m, q + V(x, 5.2, 0), o + V(x, 24, 0), .06, INKY, .012, 8) for x in (-.3, .3)]; box(m, q + V(0, -.15, 0), (6.4, .3, 3), "#f4d27a"); box(m, q + V(0, 5.05, 0), (6.4, .3, 3), "#f4d27a"); box(m, q + V(0, 2.45, -1.5), (6.4, 5., .2), "#e8a763"); [box(m, q + V(x, 2.9, -1.38), (1.7, 3.1, .05), "#f0b877", ink=.014) for x in (-2, 0, 2)]; [box(m, q + V(d * 3.15, 2.45, -.6), (.16, 5., 1.9), "#b9733f", ink=.02) for d in (-1, 1)]; m.box(q + V(0, 4.86, .2), (3, .08, .8), C("#fffbe6", True))

# ---------- film ----------
class LFilm(MFilm):
    """MFilm + F.letters(("",0), ("S", F.w("..."))): the little line S A M _ _ _ _ at the top right that fills up through the film. F.step(t, 3, "FEED THEM"): the big yellow STEP 3 title for 1.7 s."""
    def letters(self, *keys):
        for i, (w, a) in enumerate(keys): b = keys[i + 1][1] if i + 1 < len(keys) else self.length; self.stamp(a, b, " ".join(w + "_" * (7 - len(w))), "#ffd21f", (.87, .07), .42)
    def step(self, t, n, text, pos=(.27, .13)): self.stamp(t, t + 1.7, f"STEP {n}: {text}", "#ffd21f", pos, .72)
    def scene(self, world, music=0):
        ev = getattr(self, "ev", None) or (lambda m, t: None)
        def e(m, t): heard.t = t; ev(m, t)
        self.ev = e; return super().scene(world, music)
