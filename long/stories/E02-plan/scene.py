import sys; sys.path.insert(0, "stories")
from lift import *
F = LFilm("E02-plan"); A, B, N, S = V(0, 0, 0), V(150, 0, 0), V(300, 0, 0), V(450, 0, 0)     # the cabin, grandma's booth, the notebook page, the studio for ideas
ME, SM = A + V(-1.5, 0, -.3), A + V(.9, 0, -.3)                                            # YOU and SAM in the cabin
PAGE = N + V(0, 2.2, 0)                                                                    # the notebook page, centre
def line(i): return PAGE + V(0, .92 - .4 * i, 0)                                           # centre of step line i+1 (i = 0..6)
def world(m): cabin(m, A); booth(m, B); studio(m, N, "#8d63c9", "#6f4aa8"); studio(m, S, "#ffd0e8", "#f3a6c8")
def every(m, t):
    liftpanel(m, t, A, "", sign="3 1/2"); hatch(m, t, A)
    tv(m, t, B, dict(expr="neutral", turn=-.45), dict(expr="neutral", turn=.45))           # the live picture on grandma's screen
F.every(every)
F.letters(("", F.w("letter")))
F.stamp(F.w("seven"), F.w("Six"), "7 STEPS", "#ff4f6e", (.2, .14), 1.)
F.stamp(F.w("taped"), F.w("shut.") + .4, "TAPED SHUT", "#ff4f6e", (.5, .05), .9)

# 1. The reveal: the screen first, then the room. GRAN and RAY at the desk, the screen shows YOU and SAM, stiff, looking away.
@F.shot(0, (view(B + TV, 6.2, 0, 0), view(B + V(0, 2.7, -.6), 8, 0, .2)), "gold")
def reveal(m, t, u):
    actor(m, t, GRAN, B + V(-1.9, 0, -1), 0, seat=1.1, expr="smile", bob=.02 * sin(t * 5), hands=((-.45 + .12 * sin(t * 9), 1.5, .8), (.45 - .12 * sin(t * 9), 1.5, .8)))
    actor(m, t, RAY, B + V(1.9, 0, -1), 0, seat=1.1, expr="smile", turn=-.1, hands=((-.3, 1.5, .7), (.3, 1.5, .7)))
    cat(m, t, B + V(-3.3, 1.35, .3), .3, "loaf", e="smug", s=.6)

# 2. GRAN holds up the notebook.
@F.shot(F.w("Your"), (view(B + V(-2.5, 2.5, -1), 4.6, 6, .1), view(B + V(-2.5, 2.5, -1), 4.2, 4, .1)), "gold")
def hold(m, t, u):
    c = B + V(-3.6, 3.0, -.2)
    box(m, c, (1.1, 1.4, .15), "#7a4fc0"); text3(m, c + V(0, 0, .09), "PLAN", .34, "#fff8e4", eye3, .02)
    nod = .2 * sin(pi * ease(F.w("notebook") - .1, F.w("notebook") + .4, t))
    actor(m, t, GRAN, B + V(-1.9, 0, -1), 0, seat=1.1, expr="smile", nod=nod, turn=.1, grab=(c + V(-.55, 0, 0), c + V(.55, 0, 0)))
F.cue(F.w("notebook"), "chime")

# 3. The whole page. Line 7 is taped.
@F.shot(F.w("In"), (view(PAGE, 9, 0, 0), view(PAGE, 7.6, 0, 0)), "gold")
def page(m, t, u): notebook(m, PAGE, eye3, 1., 0)

# 4. A yellow bar jumps down the lines from "seven" to the end of "steps".
@F.shot(F.w("The", 2), (view(PAGE, 7.6, 0, 0), view(PAGE + V(0, -.2, 0), 6.6, 0, 0)), "gold")
def bar_jump(m, t, u):
    notebook(m, PAGE, eye3, 1., 0)
    if t > F.w("seven"): i = min(6, int((t - F.w("seven")) / .075)); box(m, line(i) + V(0, 0, .045), (2.7, .36, .02), "#ffe36b", ink=0)
for i in range(7): F.cue(F.w("seven") + i * .075, "tap")

# 5. Closer: the camera slides down the lines 1 to 6, all ticked.
@F.shot(F.w("Six"), (view(line(0), 4.6, 0, 0), view(N + V(0, 2.4, 0), 4.6, 0, 0)), "gold")
def slide(m, t, u):
    notebook(m, PAGE, eye3, 1., 6)
    stars(m, t, N + V(1.3, 2.9, .4), 3, .5, F.w("Six"), .6)

# 6. Very close on line 7: the tape lifts a tiny bit and slaps back.
@F.shot(F.w("Step"), (view(line(6), 2.3, 0, 0), view(line(6), 2.3, 0, 0)), "gold")
def taped(m, t, u):
    d = t - F.w("taped")
    pk = .04 * sin(pi * min(1, max(0, d / .45))) if d > 0 else 0.
    notebook(m, PAGE, eye3, 1., 6, peel=pk)
    if t > F.w("taped") + .1: question(m, N + V(.6, 1.08, .5), .28)
F.cue(F.w("taped"), "tap")

# 7. GRAN leans to the mic, one finger up. RAY looks sideways at her.
@F.shot(F.w("The", 3), (view(B + V(0, 2.4, -1), 7.4, 0, .2), view(B + V(0, 2.4, -1), 6.4, 0, .2)), "gold")
def step_seven(m, t, u):
    k = ease(F.w("The", 3), F.w("after"), t)
    actor(m, t, GRAN, B + V(-1.9, 0, -1), 0, seat=1.1, expr="smile" if t < F.w("after") else "determined", lean=.2 * k, turn=.1,
          hands=((-.45, 1.5, .8), (.55, 2.9 + .1 * sin(t * 6), .45)))
    actor(m, t, RAY, B + V(1.9, 0, -1), 0, seat=1.1, expr="neutral", turn=-.45, hands=((-.3, 1.5, .7), (.3, 1.5, .7)))

# 8. YOU and SAM look up at the speaker. YOU gulps.
@F.shot(F.w("Not", 2), (view(A + V(.6, 2.9, -.3), 9.5, 2, .2), view(A + V(.6, 2.9, -.3), 8.5, 2, .2)), "sunny")
def look_up(m, t, u):
    you(m, t, ME, .1, expr="surprised", nod=-.3, bob=jolt(t, F.w("Not", 2) + .7, .04, .6), hands=((-.75, 1.95, .25), (.8, 1.95, .25)))
    actor(m, t, SAM, SM, .05, expr="surprised", nod=-.3, turn=.3, hands=((-.95, 1.9, .25), (.9, 2.05, .25)))

# 9. The camera glides down the seven buttons.
@F.shot(F.w("And"), (view(btn(0, A), 3.0, -5, .05), view(btn(6, A), 3.0, -5, .05)), "sunny")
def glide(m, t, u): pass

# 10. One big button. It lights up with a question mark on "lights".
BP = S + V(0, 2.3, 0)
@F.shot(F.w("Every"), (view(BP, 6., 0, .2), view(BP, 5.2, 0, .2)), "sunny")
def lights(m, t, u):
    on = t > F.w("lights")
    bigbtn(m, BP, "?", 1 if on else 0, 2.2 + .15 * ease(F.w("letter") - .1, F.w("letter") + .25, t))
    if on: stars(m, t, BP + V(0, 0, .9), 9, 1.9, F.w("lights"), .6)
F.cue(F.w("lights"), "chime")

# 11. Seven big buttons pop in one after the other, then all light up.
@F.shot(F.w("Seven", 4), (view(S + V(0, 2.3, 0), 12.5, 0, .2), view(S + V(0, 2.3, 0), 11.5, 0, .2)), "sunny")
def row(m, t, u):
    for i in range(7):
        a = F.w("Seven", 4) + .18 * i
        if t > a: bigbtn(m, S + V((i - 3) * 1.8, 2.3, 0), "?", 1 if t > F.w("letters") else 0, max(.05, 1.2 * ease(a, a + .2, t)))
for i in range(7): F.cue(F.w("Seven", 4) + .18 * i, "pop")
F.cue(F.w("letters"), "chime")

# 12. The seven slide close together, then a thump.
@F.shot(F.w("Put"), (view(S + V(0, 2.3, 0), 11.5, 0, .2), view(S + V(0, 2.3, 0), 10, 0, .2)), "sunny")
def together(m, t, u):
    k = ease(F.w("Put"), F.w("together"), t); sp = 1.8 + (1.35 - 1.8) * k; yj = jolt(t, F.w("together"), .08, .5)
    for i in range(7): bigbtn(m, S + V((i - 3) * sp, 2.3 + yj, 0), "?", 1, 1.2)
F.cue(F.w("together"), "thump")

# 13. YOU squints at SAM. SAM whistles up at the ceiling, very innocent. The push in on SAM lasts to the end.
@F.shot(F.w("you'll"), (view(A + V(-.3, 2.2, -.3), 7.2, 0, .1), view(SM + V(-.6, 2.35, 0), 5.0, 0, .1)), "sunny")
def sneaky(m, t, u):
    k = ease(F.w("you'll"), F.w("you'll") + 3., t)
    you(m, t, ME, .1, expr="squint", turn=.55 * k, hands=((-.3, 1.55, .6), (.3, 1.55, .6)))
    b = actor(m, t, SAM, SM, .1, expr="smile", turn=.55, nod=-.35, hands=(None, (.5, 1.9, .4)))
    notes(m, t, b.head + V(.7, .5, 0))

scene = F.scene(world)
