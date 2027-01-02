import sys; sys.path.insert(0, "stories")
from lift import *
F = LFilm("E03-button")
A, B, L, N, S = V(0, 0, 0), V(150, 0, 0), V(300, 0, 0), V(450, 0, 0), V(600, 0, 0)   # cabin, booth, hall, notebook, studio
ME, SM = A + V(-1.5, 0, -.3), A + V(.9, 0, -.3)          # YOU and SAM in the cabin
YP, SP = V(2.6, 0, -1.3), A + V(1.2, 0, -.2)             # by the panel (shots 17-19): YOU, SAM beside
CB = closebtn(A)                                         # the little close button
T = F.w("watching") + .75                                # the letter S lights up
SKIN = "#e8b48a"
HANDS = ((-.45, 1.45, .2), (.45, 1.45, .2))

def cb(t):                                               # how far the close button is pushed
    if 13.5 <= t < 15.2: return abs(sin(t * 14))
    if 28.9 <= t < 29.6: return sin(pi * (t - 28.9) / .7) ** 2
    return 0.
def dop(t):                                              # hall doors: open, shut 2.8-3.3, open again on "doors"
    return max(ease(6.3, 6.9, t), 1 - ease(2.8, 3.3, t))
def every(m, t):
    liftpanel(m, t, A, "S" if t >= T else "", close_=cb(t), sign="5")
    hatch(m, t, A)
    liftdoors(m, t, L, open=dop(t), sign="5")
    if t >= F.w("decoration"):                           # the close button wears a tiny red bow
        heart(m, CB + V(0, .3, .12), .24, "#e0262f"); ball(m, CB + V(0, .27, .14), .06, "#e0262f", ink=.01)
F.every(every)

def world(m):
    cabin(m, A); booth(m, B); lobby(m, L, False); studio(m, N, "#8d63c9", "#6f4aa8"); studio(m, S, "#ffb3a7", "#f28a7e")
def hero(m, p, R, bow=0.):
    """The close button as a giant hero: a white disc with > < on it, and a red bow when bow goes 0..1."""
    p = V(*p); cyl(m, p, 1.9, .3, "#e9eef6", R @ tilt(pi / 2), .02, 48)
    for d in (-1, 1):
        rod(m, p + R @ V(d * 1.1, .55, .18), p + R @ V(d * .3, 0, .18), .12, INKY, .02, 10)
        rod(m, p + R @ V(d * 1.1, -.55, .18), p + R @ V(d * .3, 0, .18), .12, INKY, .02, 10)
    if bow > .02:
        heart(m, p + R @ V(-.4 * bow, 2.0, .3), .8 * bow, "#e0262f"); heart(m, p + R @ V(.4 * bow, 2.0, .3), .8 * bow, "#e0262f")
        ball(m, p + R @ V(0, 2.0, .35), .2 * bow, "#e0262f", R, .01)
        for i in range(6):
            a = i * pi / 3 + .3; ball(m, p + R @ V(cos(a) * 2.6, sin(a) * 2.6, .1), .3 * bow, ["#ffd23c", "#ff8fb1"][i % 2], R, .01)
def pot(m):
    cyl(m, S + V(0, .55, 4.9), .55, 1.1, "#c86a4a", n=24)
    for i, (x, y) in enumerate(((-.3, 2.0), (.25, 2.35), (0, 2.7))):
        rod(m, S + V(0, 1.1, 4.9), S + V(x, y, 4.9), .03, "#49c774", .01, 6); ball(m, S + V(x, y, 4.9), .3, ("#ff6fa0", "#ffd23c", "#ff8f3a")[i], ink=.012, n=14, k=10)
def plug(m, t, swing=1.):
    P = S + V(0, 1.5 + .12 * cos(t * 4) * swing, 3.8 + .45 * sin(t * 3.2) * swing); top = P + V(0, .38, 0)
    tube(m, [S + V(0, 1.45, 0), S + V(0, .5, 1.4), top], [.05, .05, .05], "#2e2940", .02, 10)
    box(m, P, (.42, .55, .3), "#e9eef6", eye3, .02); [rod(m, P + V(x, -.32, 0), P + V(x, -.58, 0), .03, "#8a93a8", .01, 6) for x in (-.1, .1)]

# ---------- the cues and words on screen ----------
F.cue(F.w("doors"), "chime"); F.cue(F.w("nothing"), "thump"); F.cue(T, "chime"); F.cue(F.w("decoration"), "cheer"); F.cue(29.25, "pop")
for n in range(40):
    tt = (pi / 2 + n * pi) / 14
    if 13.5 <= tt < 15.2: F.cue(tt, "pop")
F.step(F.w("Step"), 1, "SAME ELEVATOR")
F.letters(("", 0), ("S", T))
F.stamp(F.w("eight"), F.w("Remember"), "8:14 AM", "#e0262f", (.2, .16), .9)
F.stamp(F.w("Already", 2), F.w("You", 2), "ALREADY INSIDE", "#e0262f", (.5, .13), .9)
F.stamp(F.w("does"), F.w("That's"), "DOES NOTHING", "#e0262f", (.5, .13), .9)
F.stamp(F.w("That's"), F.w("The", 4) - .05, "THAT'S REAL", "#2fae4f", (.25, .2), 1.)
F.stamp(F.w("decoration"), F.w("You've"), "DECORATION", "#e0262f", (.5, .13), .9)

# 1. The notebook: step one, the same elevator.
@F.shot(0, (view(N + V(0, 2.2, 0), 6.6, 0, .1), view(N + V(0, 3.0, 0), 3.6, 0, .1)))
def notebook_(m, t, u):
    p = N + V(0, 2.2, 0); notebook(m, p, eye3, 1., 0)
    ww = tudor._rects("SAME ELEVATOR")[1] * .22
    if t > .4: box(m, p + V(-.92 + ww / 2, .92, .045), (ww + .3, .36, .02), "#ffe36b", eye3, 0)

# 2. Get them in the same elevator: YOU walks in, SAM makes room.
@F.shot(F.w("Get"), view(L + V(0, 2.9, -1), 11.5, 0, .3))
def get(m, t, u):
    go(m, t, YOU, L + V(-4.6, 0, 1.6), L + LY, F.w("Get") + .1, F.w("Get") + 1.6, expr="neutral")
    actor(m, t, SAM, L + LS + V(.45 * ease(F.w("Get") + .5, F.w("Get") + 1.4, t), 0, 0), 0, expr="neutral", nod=-.45)

# 3. Easy. Grandma in the booth.
@F.shot(F.w("Easy"), close(B + V(-1.9, 1.1, -1), 3.8, 6, .1, 2.3, .9), "gold")
def easy(m, t, u):
    actor(m, t, GRAN, B + V(-1.9, 0, -1), 0, expr="smile", seat=1.1, bob=.015 * sin(t * 2), hands=(None, (.45, 2.6 + .12 * sin(t * 14), .35)))
    tv(m, t, B, {"expr": "smile"}, {"expr": "neutral"})

# 4. She timed you: the stopwatch, pressed on "timed".
@F.shot(F.w("She"), close(B + V(-1.9, 1.1, -1), 4.6, -4, .1, 2.2, .9), "gold")
def she(m, t, u):
    k = ease(F.w("timed") - .2, F.w("timed") + .05, t)
    b = actor(m, t, GRAN, B + V(-1.9, 0, -1), 0, expr="smile", seat=1.1, hands=(None, (.5, 2.0, .7)))
    W = b.hand[1] + V(0, 0, .12)
    cyl(m, W, .3, .1, GOLD, tilt(pi / 2), .02, 28); cyl(m, W + V(0, 0, .05), .24, .04, "#ffffff", tilt(pi / 2), .01, 28)
    a = t * 2.5; rod(m, W + V(0, 0, .1), W + V(sin(a) * .2, cos(a) * .2, .1), .02, RED, 0, 6)
    cyl(m, W + V(0, .33 - .06 * k, 0), .07, .08, GOLD, eye3, .01, 12)
    tv(m, t, B, {"expr": "smile"}, {"expr": "neutral"})

# 5a. Every morning: the doors open, SAM is already inside.
@F.shot(F.w("Every"), view(L + V(0, 2.9, -1), 11, 0, .3))
def every_(m, t, u):
    you(m, t, L + V(-4.6, 0, 1.6), 2.4, expr="neutral", turn=.3 + .15 * ease(6.3, 6.9, t), hands=HANDS)
    actor(m, t, SAM, L + LS, 0, expr="neutral", hands=HANDS)

# 5b. Sam waves on "already".
@F.shot(F.w("Sam"), view(L + V(0, 2.7, -1), 9.6, 0, .3))
def sam_wave(m, t, u):
    wave = t > F.w("Already") - .05
    you(m, t, L + V(-4.6, 0, 1.6), 2.4, expr="neutral", turn=.45, hands=HANDS)
    actor(m, t, SAM, L + LS, 0, expr="smile" if wave else "neutral", hands=(None, (.6, 2.55 + (.3 * sin(t * 10) if wave else 0), .35)))

# 6. Remember: the camera jumps closer to Sam. Clue number one.
@F.shot(F.w("Remember"), view(L + LS + V(0, 2.5, 0), 6.2, 0, .1))
def remember(m, t, u):
    actor(m, t, SAM, L + LS, 0, expr="smile", hands=(None, (.6, 2.6 + .15 * sin(t * 9), .3)))
    if t > F.w("Already", 2): red_arrow(m, t, L + LS + V(0, 3.8, 0), .9)

# 7. You steps in beside Sam. Silence. Sweat. The secret cat.
@F.shot(F.w("You", 2), view(A + V(-.3, 2.5, -.3), 7.6, 0, .1))
def step_in(m, t, u):
    p = lerp(ME + V(0, 0, 1.3), ME, ease(F.w("You", 2), F.w("You", 2) + .6, t))
    b = you(m, t, p, 0, expr="neutral", hands=HANDS)
    sweat(m, t, b)
    actor(m, t, SAM, SM, 0, expr="neutral", bob=.01 * sin(t * 2), hands=HANDS)
    cat(m, t, A + V(-3.55, 0, -1.55), .5, "sit", e="smug", s=.62)

# 8. You#3: panic.
@F.shot(F.w("You", 3), close(ME, 4.3, 4, .1, 2.6, .88))
def panic(m, t, u):
    b = you(m, t, ME, 0, expr="surprised", turn=.5 * sin(t * 16), hands=((-.6, 2.7, .3), (.6, 2.7, .3)))
    sweat(m, t, b)

# 9. And: a hand hits the close button again and again.
@F.shot(F.w("And", 2), view(CB + V(-.1, -.2, 0), 2.4, -4, .05))
def hit(m, t, u):
    k = cb(t); H = CB + V(-.08, -.12, .25 - .12 * k)
    rod(m, H + V(-1.6, -1.5, 1.5), H, .14, GOLD, .02, 10); ball(m, H, .17, SKIN, ink=.02, n=12, k=8)

# 10. Again: from behind, YOU hammers the button; Sam watches from the left.
@F.shot(F.w("again"), view(A + V(.2, 2.3, -.6), 7.0, -22, .1))
def hammer(m, t, u):
    k = cb(t); P = CB + V(-.08, -.12, .25 - .12 * k)
    you(m, t, V(2.6, 0, -1.3), 2.27, expr="determined", grab=(None, P))
    actor(m, t, SAM, A + V(-1.2, 0, -.3), 0, expr="neutral", turn=.5)

# 11. About that button: the giant hero, a red question mark.
@F.shot(F.w("About"), view(S + V(0, 3.3, 0), 7.2, 0, .1))
def about(m, t, u):
    hero(m, S + V(0, 3.3, 0), rot(.3 * sin(t)))
    text3(m, S + V(3.3, 4.2, .3), "?", 2.6, "#e0262f", eye3, .2)

# 12. In most elevators it does nothing: the wire to a plug, from the side.
@F.shot(F.w("it"), view(S + V(0, 2.7, 1.5), 10, -90, .2))
def nothing(m, t, u):
    hero(m, S + V(0, 3.3, 0), eye3)
    tube(m, [S + V(0, 1.45, 0), S + V(0, .55, 1.2), S + V(0, .7, 2.6), S + V(0, 1.5, 3.6)], [.05] * 4, "#2e2940", .02, 12)
    box(m, S + V(0, 1.5, 3.8), (.42, .55, .3), "#e9eef6", eye3, .02)
    pot(m)

# 13. That's real: the plug swings.
@F.shot(F.w("That's"), view(S + V(0, 1.7, 3.7), 3.9, -60, .1))
def real(m, t, u):
    P = S + V(0, 1.5 + .12 * cos(t * 4), 3.8 + .45 * sin(t * 3.2))
    tube(m, [S + V(0, 1.45, 0), S + V(0, .5, 1.4), P + V(0, .38, 0)], [.05] * 3, "#2e2940", .02, 10)
    box(m, P, (.42, .55, .3), "#e9eef6", eye3, .02); [rod(m, P + V(x, -.32, 0), P + V(x, -.58, 0), .03, "#8a93a8", .01, 6) for x in (-.1, .1)]
    pot(m)

# 14. The doors wide open: the elder walks in, the guy holds the door, the kid runs in after.
@F.shot(F.w("The", 4), view(L + V(0, 2.9, -1), 11, 0, .3))
def elder_(m, t, u):
    t0 = F.w("The", 4)
    b = go(m, t, ELDER, L + V(7.6, 0, 2.2), L + V(-1.15, 0, -4.7), t0, t0 + 2.5, hands=(None, (.45, 1.35, .3)), expr="smile")
    h = b.hand[1]; rod(m, h, V(h[0], 0, h[2]), .05, "#8a5a30", .01, 8)
    actor(m, t, GUY[0], L + V(1.3, 0, -4.8), 0, expr="smile", grab=(None, L + V(2.35, 2.3, -3.8)))
    go(m, t, KID, L + V(6.4, 0, 2.0), L + V(.05, 0, -5.6), t0 + .9, t0 + 2.4, run=True, expr="smile")

# 15. So: YOU looks at the button, hopeful.
@F.shot(F.w("so", 2), close(ME, 4.8, 8, .1, 2.55, .88))
def hopeful(m, t, u):
    you(m, t, ME, 0, expr="smile", turn=.5 + .05 * sin(t * 2), nod=-.05, hands=HANDS)

# 16. That: the giant button gets a big red bow and confetti.
@F.shot(F.w("that", 3), view(S + V(0, 3.3, 0), 6.6, 12, .1))
def decorate(m, t, u):
    bow = ease(F.w("decoration") - .05, F.w("decoration") + .3, t)
    hero(m, S + V(0, 3.3, 0), rot(.25 * sin(t)), bow)
    confetti(m, t, S + V(0, 3.3, 0), F.w("decoration"), 60, 3.5)

# 17. You've been punching a decoration: tongue out, tired on "months".
@F.shot(F.w("You've"), view(A + V(2.1, 2.5, -.7), 5.4, -14, .1))
def punch(m, t, u):
    k = cb(t); P = CB + V(-.08, -.12, .25 - .12 * k)
    b = you(m, t, YP, 1.0, expr="determined" if t < F.w("months") else "squint", grab=(None, P))
    ball(m, b.head + rot(1.0) @ V(0, -.3, .5) * b.s, V(.08, .07, .06) * b.s, "#ff7a9a", eye3, .01)
    if k > .3: [whoosh(m, P + V(.3 + .2 * i, .4 - .4 * i, .3), P + V(.9 + .2 * i, .5 - .4 * i, .5), .025, "#ffffff") for i in range(3)]
    sweat(m, t, b)
    actor(m, t, SAM, SP, 0, expr="neutral", turn=.3, hands=HANDS)

# 18. And Sam has watched everything: hand over the mouth; on "watching" YOU turns to Sam.
@F.shot(F.w("And", 4), view(A + V(1.9, 2.5, -.7), 6.6, -6, .1))
def caught(m, t, u):
    tw = ease(F.w("watching") - .2, F.w("watching") + .6, t)
    you(m, t, YP, 1.0, expr="surprised" if t > F.w("watching") else "squint", turn=-.55 * tw, hands=HANDS)
    actor(m, t, SAM, SP, 0, expr="smile", turn=.3, bob=.02 * sin(t * 14), hands=(None, (.25, 2.85, .45)))

# 19. Letter moment: the top button lights up with S.
@F.shot(T - .15, view(btn(0, A) + V(-1.2, -.5, 0), 5.5, -6, .1))
def letter(m, t, u):
    you(m, t, YP, 1.0, expr="surprised", turn=-.55, hands=HANDS)
    actor(m, t, SAM, SP, 0, expr="smile", turn=.3, hands=(None, (.25, 2.85, .45)))
    stars(m, t, btn(0, A) + V(0, 0, .3), 9, .8, T, .6)

scene = F.scene(world)
