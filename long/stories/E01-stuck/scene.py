import sys; sys.path.insert(0, "stories")
from lift import *
F = LFilm("E01-stuck"); A, B, S = V(0, 0, 0), V(150, 0, 0), V(300, 0, 0)        # the cabin, the house cut open, the pink dream
ME, SM = A + V(-1.5, 0, -.3), A + V(.9, 0, -.3)
def world(m): cabin(m, A); studio(m, S, "#ff9fc0", "#f07fa6")
HIT = .3                                                                          # the moment the button goes in
def lamp(t): return 0 if HIT < t < 1.9 and sin(t * 41) > .2 else 1
def every(m, t):
    liftpanel(m, t, A, "", stop=ease(HIT - .1, HIT, t) - .55 * ease(.5, .7, t), sign="3" if t < HIT else "3 1/2"); hatch(m, t, A)
    lamp(t) or [box(m, A + V(x, 6.14, -1.45), (2., .1, 1.), "#5a4a52", ink=0) for x in (-2.8, 2.6)]
F.every(every)

# 1. THE first second: a paw on the stop button. Nobody will notice. The last part asks everybody to look again.
@F.shot(0, [(0, view(stopbtn(A) + V(-.15, .42, 0), 3.6, -6, .1)), (HIT, view(stopbtn(A) + V(-.1, .36, 0), 3.2, -5, .1)), (1., view(stopbtn(A) + V(-.1, .4, 0), 3.05, -5, .1))])
def the_paw(m, t, u):
    k = ease(.02, HIT, t) - ease(.5, .85, t); p = stopbtn(A) + V(-.02, .0, .2 - .1 * k); paw(m, lerp(p + V(-1.5, -1.3, .7), p, k), p + V(-3.2, -2.2, 1.6)); t > HIT and stars(m, t, p + V(0, .1, .25), 9, 1., HIT, .55)
F.cue(HIT, "clunk" if False else "thump"); F.cue(HIT + .08, "clang")
# 2. The elevator jerks. Two people who are not looking at each other.
@F.shot(.98, (view(A + V(-.1, 2.75, -1), 10.4, 4, .2), view(A + V(-.1, 2.7, -1), 9.5, 1, .2)))
def jerk(m, t, u):
    j = jolt(t, .9, .2, 1.1); k = ease(1.25, 1.6, t)
    you(m, t, ME + V(j, 0, 0), .1, expr="surprised", bank=j * .9, turn=.35 * k, nod=-.28 * k, hands=((-1.1, 1.9 + j, .3), (1.05, 2.1 - j, .3))); actor(m, t, SAM, SM + V(j * .8, 0, 0), .05, expr="surprised", bank=-j * .8, turn=.5 * k, nod=-.22 * k, hands=((-1., 2. - j, .3), (1.1, 1.9 + j, .3)))
    cat(m, t, A + V(-3.55, 0, -1.55), .5, "sit", e="smug", s=.62)
# 3. The voice comes out of the wall.
@F.shot(F.w("That's"), (view(speaker(A) + V(-.75, -.35, 0), 6., -10, .05), view(speaker(A) + V(-.4, -.25, 0), 4.6, -6, .05)))
def speaker_(m, t, u):
    actor(m, t, SAM, A + V(1.75, 0, -.55), .9, expr="surprised", turn=.25, nod=-.3); p = speaker(A) + V(0, 0, .15)
    for i in range(3): a = (t * 1.6 + i / 3) % 1; [whoosh(m, p + V(c * (.7 + a), s * (.45 + .6 * a), 0), p + V(c * (.85 + a), s * (.55 + .6 * a), 0), .05, "#ffd23c") for c, s in ((-1, .6), (-1.05, 0), (-1, -.6))]
F.tag(F.w("grandma") - .05, F.w("Of") - .1, "YOUR GRANDMA")
# 4. YOU understand where that voice is coming from.
@F.shot(F.w("Of"), (close(ME, 4.6, -6, .1, 2.6, .88), close(ME, 3.7, -3, .08, 2.66, .88)))
def of_an(m, t, u): k = ease(F.w("elevator") - .05, F.w("elevator") + .15, t); you(m, t, ME, .1, expr="neutral" if k < .5 else "surprised", turn=.45 - .4 * k, nod=-.25 + .25 * k, hands=((-.55 - .2 * k, 1.5 + .75 * k, .4), (.55 + .2 * k, 1.5 + .75 * k, .4)))
# 5. Cut the house open: between floor 3 and floor 4.
@F.shot(F.w("An", 2), (view(B + V(0, 2.9, 0), 20, 0, .6), view(B + V(0, 2.6, 0), 13.5, 0, .4)), ext=16)
def between(m, t, u):
    d = 1.5 * (1 - ease(F.w("An", 2), F.w("stopped"), t)) + .35 * jolt(t, F.w("stopped") + .05, 1, .8); stuck(m, t, B, d); q = B + V(0, d, 0)
    you(m, t, q + V(-1.2, 0, 0), 0, expr="surprised", turn=.4 * sin(t * 3), hands=((-.9, 1.9, .3), (.9, 1.9, .3))); actor(m, t, SAM, q + V(1.2, 0, 0), 0, expr="neutral", turn=-.35 * sin(t * 2.2))
F.cue(F.w("stopped"), "clang")
# 6. With YOU in it.
@F.shot(F.w("with"), (close(ME, 5.2, 12, .1, 2.45, .88), close(ME, 4.5, 8, .1, 2.5, .88)))
def with_you(m, t, u): you(m, t, ME, 0, expr="neutral", hands=((-.3, 1.55, .6), (.3, 1.55 + .05 * sin(t * 9), .6)), turn=.1 * sin(t * 4), nod=.05)
# 7. Slowly to the right... Sam.
@F.shot(F.w("And"), [(F.w("And"), close(ME, 4.6, 4, .1, 2.55, .88)), (F.w("next"), close(ME, 4.6, 3, .1, 2.55, .88)), (F.w("Sam") - .05, view(SM + V(0, 2.5, 0), 4.5, 0, .1)), (F.w("THE", 2), view(SM + V(0, 2.55, 0), 3.9, 0, .1))])
def next_to(m, t, u):
    k = ease(F.w("next") - .1, F.w("you...", 3), t); you(m, t, ME, .1 * k, expr="neutral" if t < F.w("next") else "surprised", turn=.55 * k, hands=((-.3, 1.55, .6), (.3, 1.55, .6)))
    s = ease(F.w("Sam") - .25, F.w("Sam") + .1, t); actor(m, t, SAM, SM, 0, expr="smile", turn=-.5 * s + .15, bank=-.06 * s, hands=(None, (.5 + .5 * s, 1.5 + .9 * s, .45)))
F.tag(F.w("Sam"), F.w("THE", 2) - .05, "SAM")
# 8. THE Sam: how YOU see Sam.
@F.shot(F.w("THE", 2), (view(S + V(0, 2.3, 0), 6.6, -14, .1), view(S + V(0, 2.5, 0), 5.1, 6, .0)), "gold")
def the_sam(m, t, u): actor(m, t, SAM, S, -.7 + 1.1 * ease(F.w("THE", 2), F.w("You've") - .3, t), expr="smile", turn=.3 * sin(t * 1.6), bank=.08 * sin(t * 2), hands=((-1.25, 2.6 + .1 * sin(t * 3), .2), (1.25, 2.6 - .1 * sin(t * 3), .2))); [hearts(m, t + i, S + V(x, 1.2, -1), 4) for i, x in enumerate((-2.6, 2.6, -1.5, 1.6))]; stars(m, t, S + V(0, 2.8, -.8), 14, 3.2, F.w("THE", 2), 1.2)
F.cue(F.w("THE", 2), "chime")
# 9. Eleven months of looking sideways.
@F.shot(F.w("You've"), (view(A + V(-.3, 2.35, -.3), 7.4, -7, .1), view(A + V(-.35, 2.4, -.3), 6.5, -3, .1)))
def eleven(m, t, u):
    k = .5 + .5 * sin(t * 3.2); you(m, t, ME, .1, expr="smile", turn=.55 * k, nod=.08, hands=((-.3, 1.6, .6), (.3, 1.6, .6)), bob=.02 * sin(t * 8)); hearts(m, t, ME + V(.1, 3.1, -.2), 4)
    actor(m, t, SAM, SM, .1, expr="neutral", turn=.25, hands=(None, (.45, 1.5, .5)))
F.stamp(F.w("eleven") - .05, F.w("So") - .05, "11 MONTHS", "#ff4f6e", (.6, .12), .85); F.cue(F.w("eleven"), "pop")
# 10. YOU try to talk.
@F.shot(F.w("So"), (close(ME, 4.4, 6, .1, 2.55, .88), close(ME, 3.5, 2, .08, 2.62, .88)))
def try_(m, t, u): b = you(m, t, ME, .1, expr="surprised" if sin(t * 9) > 0 else "neutral", turn=.35, lean=.06 * sin(t * 6), hands=((-.5, 1.9 + .15 * sin(t * 8), .6), (.5, 1.9 - .15 * sin(t * 8), .6))); sweat(m, t, b)
# 11. And the word was.
@F.shot(F.w("The", 3), [(F.w("The", 3), view(A + V(-.3, 2.6, -.3), 7.6, 0, .1)), (F.w("floor") - .05, view(A + V(-.3, 2.7, -.3), 7.2, 0, .1)), (F.w("floor") + .2, view(A + V(-.4, 2.75, -.3), 6.4, 0, .1)), (F.length, view(A + V(-.4, 2.75, -.3), 6.1, 0, .1))])
def the_word(m, t, u):
    k = ease(F.w("floor") - .05, F.w("floor") + .2, t); you(m, t, ME, .35, expr="neutral" if k < .5 else "surprised", turn=.4, lean=.12 * k, hands=((-.5, 1.5, .4), (.5 + .2 * k, 1.5 + .5 * k, .6)))
    bubble(m, A + V(-.35, 4.15, .1), "FLOOR.", .55, tail=-1, k=k); actor(m, t, SAM, SM, -.2, expr="neutral" if k < .5 else "surprised", turn=-.45 * k, bank=-.12 * k, hands=(None, (.5, 1.5, .5)))
F.cue(F.w("floor"), "pop")
scene = F.scene(world)
