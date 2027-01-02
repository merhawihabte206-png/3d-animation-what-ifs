import sys; sys.path.insert(0, "stories")
from lift import *
F = LFilm("E05-bridge")
A, B, K, W, S, N = V(0, 0, 0), V(150, 0, 0), V(300, 0, 0), V(450, 0, 0), V(600, 0, 0), V(750, 0, 0)   # cabin, booth, shaky bridge, safe bridge, studio, notebook studio
ME, SM = A + V(-1.5, 0, -.3), A + V(.9, 0, -.3)                # YOU and SAM in the cabin
GR = B + V(-1.9, 0, -1)                                        # GRAN in the booth
NB = N + V(0, 2.6, 0); LINE2 = NB + V(0, .52, 0)               # the notebook page and its line 2
T = F.w("Sam") + .75                                           # the moment the letter A lights up

def world(m):
    cabin(m, A); booth(m, B); safebridge(m, W); studio(m, S, "#8fd0ff", "#5a9fe0"); studio(m, N, "#8d63c9", "#6f4aa8")

def every(m, t):
    L = "S" if t < T else "SA"
    liftpanel(m, t, A, L, press=1 if T - .15 < t < T + .3 else -1, k=ease(T - .15, T, t) * (1 - ease(T + .05, T + .3, t)))
    hatch(m, t, A)
    tv(m, t, B, {}, {}, lit=L)
F.every(every)
F.letters(("S", 0), ("SA", T))

def brain(m, t, p, dx=0., dy=0., wide=1.):
    """A pink brain: six pink balls and two little eyes that look where dx, dy say."""
    p = V(*p) + V(0, .1 * sin(t * 2.0), 0)
    for x, y, z, r in ((-.6, .3, 0, .62), (.6, .3, 0, .62), (0, .85, 0, .6), (-.45, -.18, .25, .55), (.45, -.18, .25, .55), (0, -.05, -.35, .6)):
        ball(m, p + V(x, y, z), r, "#ff8fc0", ink=.014, n=14, k=9)
    for d in (-1, 1):
        e = p + V(d * .36, .1, .9)
        ball(m, e, .17 * wide, "#ffffff", ink=.01, n=10, k=7)
        ball(m, e + V(dx * .08, dy * .08, .12), .08, "#17121a", ink=.005, n=8, k=6)

# 1. The notebook page: step 2, SCARE THEM.
F.step(F.w("Step"), 2, "SCARE THEM")
@F.shot(0, (view(NB, 6.5, 0, .2), view(LINE2 + V(0, -.35, 0), 3.1, 0, .2)))
def notebook_page(m, t, u):
    notebook(m, NB, eye3, 1., done=1)
    if t > F.w("Scare") - .1: box(m, LINE2 + V(0, 0, .045), (2.7, .36, .02), "#ffe36b", ink=0)

# 2. GRAN: a little (thumb and finger), a wink, then her hand goes to the big lever.
@F.shot(F.w("Just"), (close(GR, 4, -6, .1, 2.7, .88), close(GR, 3.4, -3, .1, 2.7, .88)), "gold")
def gran_lever(m, t, u):
    g = ease(3.2, 3.7, t)
    b = actor(m, t, GRAN, GR, 0, seat=1.1, expr="squint", turn=-.12 + .1 * sin(t * 3), nod=.05,
              hands=((-.18, 2.3, .85), tuple(lerp(V(.18, 2.3, .85), V(.8, 1.9, .6), g))))
    rod(m, B + V(-1.05, 1.4, .4), b.hand[1], .06, "#8b97ad", .012, 8)
    ball(m, b.hand[1], .2, "#e8202c", ink=.02)

# 3. The elevator jerks; both grab the handrail.
@F.shot(F.w("The"), (view(A + V(-.1, 2.75, -1), 10.4, 4, .2), view(A + V(-.1, 2.7, -1), 9.5, 1, .2)))
def jerk(m, t, u):
    j = jolt(t, F.w("jerks"), .25, 1.1); k = ease(F.w("jerks") + .1, F.w("jerks") + .4, t)
    you(m, t, ME + V(j, 0, 0), .1, expr="surprised", bank=j * .9, turn=.2 * k, nod=-.2 * k, hands=((-.35, 1.98, -1.7), (.35, 1.98, -1.7)))
    actor(m, t, SAM, SM + V(j * .8, 0, 0), .05, expr="surprised", bank=-j * .8, turn=-.2 * k, nod=-.2 * k, hands=((-.35, 1.98, -1.7), (.35, 1.98, -1.7)))
F.cue(F.w("jerks"), "clang")

# 4. The lights flicker: four very short shots, both look at the ceiling.
def flick_cam(): return view(A + V(-.1, 2.75, -1), 10, 2, .2)
def make_flick(i):
    def flick(m, t, u):
        you(m, t, ME, .1, expr="surprised", turn=.2, nod=-.4)
        actor(m, t, SAM, SM, .05, expr="surprised", turn=-.2, nod=-.4)
    return flick
for i, (t0, lt) in enumerate(((F.w("The", 2), "moon"), (F.w("The", 2) + .33, "sunny"), (F.w("The", 2) + .66, "moon"), (F.w("The", 2) + 1., "sunny"))):
    F.shot(t0, flick_cam(), lt, name="flick%d" % i)(make_flick(i))

# 5. YOUR heart goes crazy.
@F.shot(F.w("Your"), (close(ME, 4.4, 4, .1, 2.6, .88), close(ME, 3.7, 2, .1, 2.62, .88)))
def heart_pump(m, t, u):
    you(m, t, ME, .1, expr="surprised", hands=(None, (.3, 1.85, .4)))
    heart(m, ME + V(0, 1.7, .95), 1 + .25 * abs(sin(t * 9)))
for i in range(4): F.cue(F.w("Your") + .3 + i * .45, "thump")

# 6. GRAN leans in and taps her temple: clever.
@F.shot(F.w("And"), (close(GR, 4, -4, .1, 2.7, .88), close(GR, 3.5, -2, .1, 2.7, .88)), "gold")
def gran_temple(m, t, u):
    k = ease(8.9, 9.3, t)
    actor(m, t, GRAN, GR, 0, seat=1.1, expr="smile", turn=-.2 - .1 * sin(t * 6), lean=.25 * k, hands=(None, (.3, 2.75 + .05 * sin(t * 9) * k, .25 + .1 * k)))

# 7. In 1974, a long bridge high over a river, one tiny person.
F.stamp(F.w("In"), F.w("two", 2), "1974", "#ffd21f", (.5, .13), 1.2)
@F.shot(F.w("In"), (view(K + V(0, 3, -2), 24, 0, .5), view(K + V(0, 3, -2), 21, 0, .5)), ext=16)
def wide_bridge(m, t, u):
    shakybridge(m, t, K, 1.)
    actor(m, t, LADY[0], K + V(0, sway(0, t, 1.), 0), 0, expr="surprised", hands=((-.7, 2.3 + .05 * sin(t * 6), .2), (.7, 2.3 - .05 * sin(t * 6), .2)))

# 8. Two scientists on the left cliff with clipboards wave LADY onto the bridge.
@F.shot(F.w("two", 2), (view(K + V(-6, 2.5, 0), 17, 0, .4), view(K + V(-6.5, 2.5, 0), 15, 0, .4)), ext=16)
def cliff(m, t, u):
    shakybridge(m, t, K, 1.)
    sc = actor(m, t, SCIENTIST, K + V(-11.5, .15, .6), .2, expr="smile", talk=None, hands=((-.45, 1.9, .5), (.55, 2.9 + .25 * sin(t * 9), .3)))
    sheet(m, sc.hand[-1], ("", ""), eye3, .45)
    g2 = actor(m, t, GUY[2], K + V(-10, .15, .6), .2, expr="neutral", wear=("labcoat", "glasses"), hands=((-.45, 1.9, .5), (.55, 1.9, .5)))
    sheet(m, g2.hand[-1], ("", ""), eye3, .45)
    actor(m, t, LADY[0], K + V(-7, sway(-7, t, 1.), 0), 0, expr="surprised", hands=((-.35, 1.95, .3), (.4, 2.6 + .15 * sin(t * 7), .4)))

# 9. LADY in the middle, arms out, the bridge sways a lot.
@F.shot(F.w("a", 3), (view(K + V(0, 1.5, 0), 9, 0, .3), view(K + V(0, 1.5, 0), 8, -3, .3)), ext=16)
def lady_mid(m, t, u):
    shakybridge(m, t, K, 1.6)
    actor(m, t, LADY[0], K + V(0, sway(0, t, 1.6), 0), 0, expr="surprised", bob=.03 * sin(t * 9),
          hands=((-1., 2.2 + .15 * sin(t * 7), .1), (1., 2.2 - .15 * sin(t * 7), .1)))

# 10. Very high, looking down at her.
@F.shot(F.w("high"), view(K + V(0, 0, 0), 20, 15, 16), ext=16)
def high(m, t, u):
    shakybridge(m, t, K, 1.6)
    actor(m, t, LADY[0], K + V(0, sway(0, t, 1.6), 0), 0, expr="surprised", bob=.03 * sin(t * 9),
          hands=((-1., 2.2 + .15 * sin(t * 7), .1), (1., 2.2 - .15 * sin(t * 7), .1)))

# 11. GUY walks shakily from the right; LADY holds up her hand: stop.
@F.shot(F.w("She"), (view(K + V(4, 2.6, 0), 14, 0, .3), view(K + V(4, 2.6, 0), 13, 0, .3)), ext=16)
def stop_hand(m, t, u):
    shakybridge(m, t, K, 1.2)
    w = ease(15.37, 16.5, t); x = 9. + (3. - 9.) * w
    g = actor(m, t, GUY[0], K + V(x, sway(x, t, 1.2), 0), -1.3 * (1 - ease(16.2, 16.7, t)), expr="surprised" if t > 16.3 else "neutral",
              bob=.05 * abs(sin(t * 10)) * (1 - w), hands=((-.35, 1.9, .3), (.35, 1.9, .3)))
    r = ease(15.4, 15.9, t)
    actor(m, t, LADY[0], K + V(0, sway(0, t, 1.2), 0), 0, expr="determined", hands=((-.35, 1.9, .3), tuple(lerp(V(.35, 1.9, .3), V(.5, 3.2, .1), r))))

# 12. Closer: she gives him a paper, both hands hold it.
@F.shot(F.w("and", 2), (view(K + V(1, 1.7, 0), 8, 0, .3), view(K + V(1, 1.6, 0), 6.8, 0, .3)), ext=16)
def paper(m, t, u):
    shakybridge(m, t, K, 1.2)
    gx = lerp(3., 1.6, ease(17.13, 17.6, t))
    l = actor(m, t, LADY[0], K + V(0, sway(0, t, 1.2), 0), 0, expr="determined", hands=((-.35, 1.9, .3), (.9, 1.9, .9)))
    g = actor(m, t, GUY[0], K + V(float(gx), sway(float(gx), t, 1.2), 0), 0, expr="surprised", hands=((-.9, 1.9, .7), (.35, 1.9, .3)))
    sheet(m, (l.hand[1] + g.hand[-1]) / 2, ("CALL", "ME"), eye3, .5)

# 13. Four men in a row: on "half", two lift phones. Scary bridge.
F.stamp(F.w("On", 2) + .2, F.w("On", 3) - .2, "SCARY BRIDGE", "#e0262f", (.5, .12), 1.0)
@F.shot(F.w("On", 2), (view(S + V(0, 2.3, 0), 15, 0, .2), view(S + V(0, 2.3, 0), 13.5, 0, .2)))
def scary(m, t, u):
    lift_ = ease(19.5, 20.1, t)
    for i, x in enumerate((-4.5, -1.5, 1.5, 4.5)):
        rest = ((-.85, 1.6 + .1 * sin(t * 3 + i), .45), (.85, 1.6 + .1 * sin(t * 3 + i), .45))
        if i in (0, 2):
            b = actor(m, t, GUY[i], S + V(x, 0, 0), 0, expr="smile" if lift_ > .5 else "neutral", hands=(rest[0], tuple(lerp(V(.35, 1.55, .3), V(.45, 2.75, .05), lift_))))
            phone(m, b.hand[1], eye3, .6)
            hearts(m, t, b.top + V(0, .3, 0), 4) if lift_ > .5 else None
        else:
            actor(m, t, GUY[i], S + V(x, 0, 0), 0, expr="neutral", hands=rest)

# 14. A safe bridge: GUY gives the same paper back, yawns, drops it on "nobody". SECRET CAT on the rail.
F.stamp(F.w("On", 3) + .2, F.w("Scientists", 2) - .3, "SAFE BRIDGE", "#49c774", (.5, .12), 1.0)
@F.shot(F.w("On", 3), (view(W + V(0, 2.3, 0), 11, 0, .3), view(W + V(0, 2.4, 0), 10, -3, .3)), ext=16)
def safe(m, t, u):
    D = F.w("nobody") - .1
    l = actor(m, t, LADY[1], W + V(1., .5, 0), 0, expr="smile", hands=((-1., 1.9, .7), (.35, 1.9, .3)))
    g = actor(m, t, GUY[3], W + V(-.9, .5, 0), 0, expr="squint", nod=.12 * sin(t * 2) + .1, hands=((-.25, 2.45, .45), (1., 1.9, .7)))
    P0 = (l.hand[-1] + g.hand[1]) / 2
    P = P0 if t < D else lerp(P0, W + V(-.9, .7, -1.4), ease(D, D + .7, t))
    sheet(m, P, ("", ""), eye3, .5)
    cat(m, t, W + V(-3.6, 1.36, -1.2), 0, "loaf", "smug", s=.6)

# 15. Two scientists nose to nose, waving papers, talking at once.
@F.shot(F.w("Scientists", 2), (view(S + V(0, 2.4, 0), 7.2, 0, .2), view(S + V(0, 2.4, 0), 6.4, 0, .2)))
def nose(m, t, u):
    a = actor(m, t, SCIENTIST, S + V(-1.05, 0, 0), .7, expr="determined", lean=.05, talk="N",
              hands=((-.45, 1.8, .5), (.7, 2.0 + .2 * sin(t * 9), .75)))
    sheet(m, a.hand[1], ("", ""), eye3, .5)
    b = actor(m, t, GUY[2], S + V(1.05, 0, 0), -.7, expr="determined", lean=.05, talk="N", wear=("labcoat", "glasses"),
              hands=((.45, 1.8, .5), (-.7, 2.0 + .2 * sin(t * 9 + 1), .75)))
    sheet(m, b.hand[-1], ("", ""), eye3, .5)

# 16. YOU in an empty blue studio: a pink brain floats above your head and looks left and right.
@F.shot(F.w("But"), (view(S + V(0, 2.7, 0), 10.4, 0, .2), view(S + V(0, 2.8, 0), 9.2, 0, .2)))
def brain_appears(m, t, u):
    you(m, t, S, 0, expr="surprised", turn=.45 * sin(t * 2.4), hands=((-.45, 1.6, .3), (.45, 1.6, .3)))
    brain(m, t, S + V(0, 3.9, 0), dx=sin(t * 2.4), dy=0)

# 17. Closer: the heart pumps in front of YOU, the brain looks down at it, shocked.
@F.shot(F.w("Your", 2), (close(S, 5.2, 0, .1, 2.9, .88), close(S, 4.6, 0, .1, 2.9, .88)))
def heart_brain(m, t, u):
    you(m, t, S, 0, expr="surprised", hands=(None, (.3, 1.85, .4)))
    heart(m, S + V(0, 1.7, .95), 1 + .25 * abs(sin(t * 9)))
    brain(m, t, S + V(0, 3.9, 0), dx=0, dy=-1., wide=1.3)

# 18. Close: YOUR head goes left... right... up. Searching. The brain is not here.
@F.shot(F.w("Your", 3), close(ME, 4.6, 8, .1, 2.6, .88))
def searching(m, t, u):
    up = ease(30.9, 31.5, t)
    you(m, t, ME, .1, expr="neutral", turn=.5 * sin(t * 3.0) * (1 - up), nod=-.35 * up)

# 19. YOU turns to SAM; the camera pans with the look. On "Sam" SAM turns to us with a smile.
@F.shot(F.w("And", 3), [(F.w("And", 3), view(ME + V(0, 2.5, 0), 4.6, 4, .1)), (F.w("Sam"), view(A + V(-.3, 2.5, 0), 6.6, -2, .1))])
def look_sam(m, t, u):
    you(m, t, ME, .1, expr="neutral", turn=.55 * ease(31.67, 32.2, t), hands=((-.3, 1.55, .6), (.3, 1.55, .6)))
    s = ease(F.w("Sam") - .25, F.w("Sam") + .25, t)
    actor(m, t, SAM, SM, 1.0 * (1 - s), expr="smile" if s > .5 else "neutral", hands=(None, (.5, 1.5, .5)))
    if t > F.w("Sam") + .1:
        hearts(m, t, SM + V(0, 2.8, .3), 4)
        stars(m, t, SM + V(0, 2.9, .2), 10, 1.6, F.w("Sam"), 1.2, "#ff8fd0")

# 20. LETTER MOMENT: the A button lights up.
F.cue(T, "chime")
@F.shot(T - .15, (view(btn(1, A), 2.6, -5, .05), view(btn(1, A), 2.2, -5, .05)))
def letter_a(m, t, u):
    if t > T: stars(m, t, btn(1, A) + V(0, 0, .3), 9, .8, T, .6)

scene = F.scene(world)
