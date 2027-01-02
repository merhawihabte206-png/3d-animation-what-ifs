import sys; sys.path.insert(0, "stories")
from modern import *
F = MFilm("L03-game")
S, H, O = V(0, 0, 0), V(150, 0, 0), V(300, 0, 0)          # studio, home, outside: 150 apart
ME = S + V(0, 0, .6)                                       # YOU in the studio
DOG = H + V(1.9, 0, 1.3)                                   # the dog, at home
GR = [who(f"Gr{i}", sk, "#8a8f9c", "#5c6270", hr) for i, (sk, hr) in enumerate((("#ffd9b0", "#3a3a44"), ("#c98d62", "#20151c"), ("#f0c090", "#5a4a3a"), ("#8f5b3f", "#170f16"), ("#eab98c", "#2a1a20")))]
GPOS = [S + V(x, 0, z) for x, z in ((-4.6, -1.5), (-2.2, -3.0), (1.9, -4.2), (3.5, -3.0), (4.8, -1.4))]

def world(m):
    studio(m, S, "#8d63c9", "#5b3f8f"); home(m, H); outside(m, O)

# ---------- the four boards (studio) ----------
BH = 1.5
def bw(txt, h=BH): return T_._rects(txt)[1] * h + .4
WQ = bw("?")                                               # width of one board, so they touch
ROW = [S + V((i - 1.5) * 2.8, 4.6, -1.5) for i in range(4)]
TOUCH = [S + V((i - 1.5) * WQ, 4.6, -1.5) for i in range(4)]
GRID = [S + V(x, y, -1.5) for y in (4.6, 2.2) for x in (-2.3, 2.3)]
NUMT = [F.w("Four", 2) + .04, F.w("Four", 2) + .27, F.w("Four", 3) + .04, F.w("Four", 3) + .24]   # when each number shows
COLS = ["#2f7fb8", "#ff5a7a", "#49c774", "#ff8f3a"]
def boards(m, t):
    a, b, c = F.w("Four"), F.w("you'll"), F.w("Four", 2)
    if t >= F.w("nobody") or (b <= t < c): return
    if a <= t < b:                                         # row -> 2x2 grid, each board wobbles and jumps in turn
        k = ease(a, a + .3, t)
        for i in range(4):
            j = t - (a + .3 + .22 * i); dy = .5 * sin(pi * j / .45) if 0 <= j < .45 else 0.
            sign(m, lerp(ROW[i], GRID[i], k) + up * dy, "?", lerp(BH, 2., k), COLS[i], R=roll(.12 * sin(t * 16 + i)))
        return
    push = ease(F.w("Put"), F.w("you'll", 2), t) if t >= F.w("Put") else 0.
    for i in range(4):
        p = lerp(ROW[i], TOUCH[i], push); pop = max(0, 1 - (t - NUMT[i]) / .25) if t >= NUMT[i] - .1 else 0.
        text = str(i + 1) if t >= NUMT[i] else "?"
        sign(m, p + up * .4 * pop, text, BH, COLS[i])
F.every(lambda m, t: (boards(m, t), frontdoor(m, t, H)))

# ---------- 1-2: game show, four boards ----------
@F.shot(0, (view(S + V(0, 3.2, 0), 9.5, 0, .4), view(S + V(0, 3.3, 0), 8.7, 0, .4)), "noon")
def one(m, t, u):
    you(m, t, ME, 0, expr="smile", hands=((-.7, 2.9 + .3 * abs(sin(t * 9)), .2), (.7, 2.9 + .3 * abs(sin(t * 9 + 1)), .2)))
    confetti(m, t, S + V(0, 7.5, 0), 0, n=70, r=5.)
F.stamp(.3, F.w("Four") - .1, "ONE GAME", "#ffd21f", (.2, .6), .9)
F.cue(F.w("One") + .2, "pop")

@F.shot(F.w("Four"), (view(S + V(0, 3.8, 0), 10, 0, .3), view(S + V(0, 3.8, 0), 9.2, 0, .3)), "noon")
def four(m, t, u):
    pass                                                   # the boards do it all (drawn in every shot)

# ---------- 3: the sign, and YOU walks past it ----------
@F.shot(F.w("you'll"), (view(S + V(4.6, 3.2, 0), 11, 0, .4), view(S + V(4.8, 3.3, 0), 10, 0, .4)), "noon")
def walk(m, t, u):
    rod(m, S + V(3.5, 0, -1.2), S + V(3.5, 5.0, -1.2), .12, "#39445e")
    sign(m, S + V(3.5, 5.6, -1.2), "?", 1.6, "#2f7fb8")
    t1 = F.w("you'll") + 1.0
    go(m, t, YOU, S + V(-1, 0, 1), S + V(7, 0, 1), F.w("you'll"), t1, turn=-.55 * ease(t1, t1 + .22, t), expr="surprised" if t > t1 else "smile")
F.cue(F.w("you'll"), "whoosh")

# ---------- 4: NOT, arms crossed, finger wags ----------
@F.shot(F.w("and"), (close(ME, 4.6, 0, .1, 2.5, .88), close(ME, 4.3, 0, .1, 2.5, .88)), "noon")
def shake(m, t, u):
    you(m, t, ME, 0, expr="determined", turn=.5 * sin(t * 9), hands=((.35, 1.55, .6), (.75 + .25 * sin(t * 10), 2.7, .3)))
    c = ME + V(0, 1.95, .95); red = "#e8202f"
    rod(m, c + V(-.27, .27, 0), c + V(.27, -.27, 0), .09, red, .02); rod(m, c + V(.27, .27, 0), c + V(-.27, -.27, 0), .09, red, .02)
F.cue(F.w("and") + .3, "tap")

# ---------- 5-6: numbers appear, then the boards push together ----------
@F.shot(F.w("Four", 2), (view(S + V(0, 3.2, 0), 9.5, 0, .3), view(S + V(0, 3.3, 0), 8.7, 0, .3)), "noon")
def numbers(m, t, u):
    you(m, t, ME, 0, expr="smile", hands=((-.45, 2.9 + .2 * abs(sin(t * 8)), .2), (.45, 2.9 + .2 * abs(sin(t * 8 + 1)), .2)))
F.cue(F.w("Four", 2), "pop"); F.cue(F.w("Four", 3), "pop")

# ---------- 6: YOU pushes the boards together ----------
@F.shot(F.w("Put"), (view(S + V(0, 3.2, 0), 9.5, 0, .3), view(S + V(0, 3.3, 0), 8.7, 0, .3)), "noon")
def put(m, t, u):
    push = ease(F.w("Put"), F.w("you'll", 2), t)
    you(m, t, ME, 0, expr="determined", hands=((-.6 + .25 * push, 2.9 - .15 * push, .3), (.6 - .25 * push, 2.9 - .15 * push, .3)))
F.cue(F.w("Put") + .2, "squeak")

# ---------- 7: magnifying glass, comes very close ----------
@F.shot(F.w("you'll", 2), (close(ME, 5.2, 0, .1, 2.6, .88), close(ME, 4.4, 0, .1, 2.6, .88)), "noon")
def glass(m, t, u):
    k = ease(F.w("you'll", 2), F.w("nobody"), t); at = ME + V(0, 0, 1.0 * k)
    G = at + V(1.35, 3.0, .2); H_ = at + V(1.0, 1.9, .3)     # beside the head, away from the face
    you(m, t, at, 0, expr="surprised", turn=-.2, grab=(None, H_))
    cyl(m, G, .27, .08, "#f2c230", tilt(pi / 2), .02, 30); cyl(m, G + V(0, 0, .02), .2, .04, "#cfeeff", tilt(pi / 2), 0, 30)
    rod(m, G + V(-.08, -.27, 0), H_, .05, "#7a4a2a", .012, 8)
F.cue(F.w("you'll", 2) + .2, "click")

# ---------- 8: alone under a spotlight, nobody sees ----------
@F.shot(F.w("nobody"), (view(S + V(0, 1.8, 0), 9.5, 0, 1.), view(S + V(0, 1.9, 0), 9, -4, 1.)), "noon")
def alone(m, t, u):
    cyl(m, S + V(0, .03, 0), 3.4, .03, C("#fff3b0", True), ink=0); rod(m, S + V(0, 13, -.5), S + V(0, 11.8, -.5), .05, "#39445e"); ball(m, S + V(0, 11.5, -.5), .5, "#fff3b0", ink=0)
    for i, (spec, p) in enumerate(zip(GR, GPOS)):
        b = actor(m, t, spec, p, .15 * sin(i * 2.3), hands=((-.25, 1.95, .75), (.25, 1.95, .75)), nod=.5, expr="neutral", id=f"gr{i}")
        phone(m, mid(b.hand[-1], b.hand[1]), eye3, .9, "#8fd3ee")
    you(m, t, ME, 0, expr="smile" if t < F.w("did") else "determined", hands=(None, (.75, 2.45, 1.4) if t > F.w("did") else None))
F.cue(F.w("nobody"), "whoosh")

# ---------- 9-11: home. GO! and YOU runs to the door ----------
@F.shot(F.w("Now"), (view(DOG + V(0, 1.75, .2), 4.3, 0, .1), view(DOG + V(0, 1.75, .2), 3.8, 0, .1)), "gold")
def bark(m, t, u):
    dog(m, t, DOG, 0, "sit", "angry", ears=1., wag=0, nod=.12 * sin(t * 24))
F.stamp(F.w("go") - .02, F.w("Not", 2) + .1, "GO!", "#ffd21f", (.5, .13), 1.4)
F.cue(F.w("go"), "pop")

@F.shot(F.w("Not", 2), (view(H + V(-.6, 2.3, -.4), 11, 5, .6), view(H + V(-.2, 2.3, -.5), 10.4, 4, .6)), "gold")
def run(m, t, u):
    t0, t1 = F.w("Not", 2), F.w("Not", 2) + .72; brake = t > t1 - .05
    dog(m, t, H + V(1., 0, -.9), -.2, "stand", "angry", turn=.35 * sin(t * 16), ears=.6, wag=0)
    go(m, t, YOU, H + V(-4, 0, 2.4), H + V(.2, 0, -.2), t0, t1, run=True, expr="surprised" if brake else "determined",
       hands=((-.9, 2.0, .3) if brake else None, (.9, 2.0, .3) if brake else None))
F.cue(F.w("Not", 2) + .1, "whoosh")

@F.shot(F.w("The", 2), (view(H + V(-3.0, 3.6, -.8), 14, -4, .6), view(H + V(-3.0, 3.7, -.8), 13, -3, .6)), "gold")
def look(m, t, u):
    p = ease(F.w("The", 2), F.w("The", 2) + .25, t)
    you(m, t, H + V(.2, 0, -.2), 0, expr="determined", turn=-.35 * p, hands=((-.5 - 1.5 * p, 2.0 + .7 * p, .3), None))
    dog(m, t, H + V(1., 0, -.9), -.2, "stand", "normal", turn=-.55 * p, ears=.3, wag=0)
    if t > F.w("window") - .1: red_arrow(m, t, H + HWIN + V(0, 6.3, 0), 1.)

# ---------- 13-14: outside, the cat and the bush ----------
@F.shot(F.w("first"), (view(O + V(-2.8, 2.3, .5), 16, 6, .9), view(O + V(-2.8, 2.4, .5), 15, 4, .9)), "sunny")
def wait(m, t, u):
    dog(m, t, O + V(1., 0, 4.4), -.25, "stand", "normal", ears=.5, wag=.7)
    cat(m, t, O + V(-2.2, 1.18, .45), 0, "sit", "smug", s=.7)

@F.shot(F.w("It's", 2), (view(O + V(-2.8, 1.9, 1.5), 10, 8, .5), view(O + V(-2.8, 1.9, 1.5), 9, 5, .5)), "sunny")
def fall(m, t, u):
    k = ease(F.w("It's", 2), F.w("It's", 2) + .35, t); B = O + V(-3.5, .9, 1.5)
    actor(m, t, YOU, B + V(0, .2, 0), 0, R=tilt(2.7 * k), pivot=(0, 1.5, 0), expr="surprised", hands=((-.8, 1.6, .2), (.8, 1.6, .2)))
    cat(m, t, O + V(-2.2, 1.18, .45), 0, "peek", "smug", s=.7)
    for i in range(9):
        ph = (t - F.w("It's", 2) - .05 * i) % 1.2
        if 0 < ph < 1: ball(m, B + V(cos(i * .9) * (.5 + 1.6 * ph), 1.1 + 2.0 * ph - 2.2 * ph * ph, sin(i * .9) * .6), .1, "#3f8f4a", ink=.02, n=8, k=6)
F.cue(F.w("It's", 2) + .1, "whoosh"); F.cue(F.w("It's", 2) + .35, "thump")

F.clock((0, 24, "HOUR"), (99, 24, "HOUR"))
scene = F.scene(world)
