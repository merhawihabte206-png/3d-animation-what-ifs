import sys; sys.path.insert(0, "stories")
from modern import *
F = MFilm("L13-goodboy"); O = V(0, 0, 0)
DOG, ME = O + V(1.9, 0, 1.3), O + V(-.6, 0, 1.2)
KNEEL = O + V(.55, 0, 1.3)          # YOU on your knees, facing the dog (cameras)
KN = O + V(.55, -.9, 1.3)           # kneeling body: feet below the floor, legs hidden
SITF = O + V(.05, -1.45, 1.6)       # sitting on the rug: feet below the floor
LIE = O + V(-.2, 0, 1.0)             # YOU lying on the floor, facing the dog
def world(m): home(m, O)
F.every(lambda m, t: frontdoor(m, t, O, open=1 - ease(0, 1.5, t)))   # drawn in every shot
F.clock((0, 10, "MINUTE"), (F.w("You", 6), 7, "MINUTE"), (99, 7, "MINUTE"))
def sofacat(m, t, pose="loaf", e="sleepy"): cat(m, t, O + HSOFA + V(-.8, 1.0, -.2), 0, pose, e, s=.9)   # the secret cat, on the sofa
def leaves(m, b):
    for a in (.4, 1.1, 1.9): ball(m, V(*b.head) + V(.3 * cos(a), .6 + .1 * sin(a), -.1 * sin(a)), .1, "#3f8f4a", ink=.015, n=10, k=7)
def still_sit(): return DOG + V(0, 1.75, .2)

# 1. YOU bursts in from the door, out of breath, leaves in the hair.
@F.shot(0, [(0, view(O + V(1.2, 1.8, .6), 9.5, 0, .2)), (1.8, view(O + V(.6, 1.9, .8), 8.2, -4, .2))], "gold")
def burst(m, t, u):
    run = 1 - ease(1.0, 1.4, t)
    p = lerp(V(6.9, 0, -.56), ME, ease(0, 1.3, t))
    b = you(m, t, p, -1.0 * run, expr="surprised", bob=.06 * sin(t * 16) * run, turn=.2 * (1 - run),
            hands=((-.5, 1.6 + .25 * sin(t * 16), .25), (.5, 1.6 - .25 * sin(t * 16), .25)) if run > .5 else ((-.3, 1.4, .2), (.3, 1.4, .2)))
    leaves(m, b)
    dog(m, t, DOG, -.05, "sit", "normal", wag=.8)
F.cue(.3, "whoosh")

# 2. Your dog sits in the same spot, still as a statue. Only the tail wags.
@F.shot(F.w("your"), (view(still_sit(), 5.6, -8, .1), view(still_sit(), 4.6, -5, .1)), "gold")
def statue(m, t, u):
    dog(m, t, DOG, -.05, "sit", "normal", wag=1, ears=-.1)
    sofacat(m, t)

# 3. YOU slides on the knees towards him, face to face.
@F.shot(F.w("you", 2), (view(O + V(1.2, 1.9, .9), 6.4, 12, .2), view(O + V(1.2, 1.9, .9), 5.4, 8, .2)), "gold")
def knees(m, t, u):
    k = ease(F.w("you", 2), F.w("you", 2) + .7, t)
    you(m, t, lerp(ME, KN, k), 1.2 * k, expr="neutral", hands=((-.35, 1.1, .15), (.35, 1.1, .15)), turn=.2 * k)
    dog(m, t, DOG, -1.0, "sit", "normal", wag=.6)

# 4. Close on YOU: thinks hard, hand on the chin, finger up.
@F.shot(F.w("so"), (close(KNEEL, 4.0, 4, .1, 2.6, .88), close(KNEEL, 3.6, 2, .1, 2.6, .88)), "gold")
def think(m, t, u):
    you(m, t, KNEEL, .3, seat=.55, expr="squint", turn=.25, hands=((-.35, 1.1, .15), (.2, 2.05, .3)))

# 5. The dog interrupts: jumps into the picture, paws up, tail wild.
@F.shot(F.w("me"), (view(O + V(.65, 2.0, .9), 8.5, -6, .1), view(O + V(.65, 2.0, .9), 7.8, -4, .1)), "gold")
def interrupt(m, t, u):
    k = ease(F.w("me"), F.w("me") + .5, t)
    dog(m, t, lerp(V(5.6, 0, 1.6), DOG, k), -.6, "beg", "happy", wag=1, ears=.6, hop=.45 * sin(pi * k) * (k < 1), tongue=True)
    you(m, t, KN, .6, expr="surprised", hands=((-.35, 1.1, .15), (.35, 1.1, .15)), turn=-.2)
F.cue(F.w("me"), "whoosh")

# 6. Extreme close on the dog, very urgent: nearer on GOOD and BOY.
@F.shot(F.w("who's", 1), [(F.w("who's", 1), view(still_sit(), 4.6, -5, .1)), (F.w("good", 1), view(still_sit(), 3.5, -5, .1)), (F.w("boy", 1), view(still_sit(), 2.9, -5, .1))], "gold")
def urgent(m, t, u):
    dog(m, t, DOG, -.2, "sit", "wide", ears=.9, wag=1, hop=.04 * abs(sin(t * 9)), tilt_=.1 * sin(t * 6))

# 7. Close on YOU: blank face, blinks.
@F.shot(F.w("what", 2), (close(KNEEL, 4.0, -3, .1, 2.6, .88), close(KNEEL, 3.7, -3, .1, 2.6, .88)), "gold")
def blank(m, t, u):
    you(m, t, KNEEL, 0, seat=.55, expr="blink" if (t - F.w("what", 2)) % .6 < .15 else "neutral", hands=((-.35, 1.1, .15), (.35, 1.1, .15)), turn=-.25)

# 8. The dog walks up and down like a lawyer; YOUR head follows him.
@F.shot(F.w("you", 4), (view(O + V(1.2, 2.0, .9), 8.6, -4, .1), view(O + V(1.2, 2.0, .9), 8.2, -2, .1)), "gold")
def lawyer(m, t, u):
    x = 2.6 + .3 * sin(t * 6)
    dog(m, t, V(x, 0, 1.3), -.5, "stand", "normal", walk=t * 3.5, ears=1, wag=.6, turn=-.35)
    you(m, t, V(-.6, 0, 1.2), .5, expr="surprised", turn=.2, hands=((-.35, 1.1, .15), (.35, 1.1, .15)))

# 9. The dog stops, ears up, angry-funny: stamps his front paw on EVERY DAY.
@F.shot(F.w("every"), (view(still_sit(), 4.8, -5, .1), view(still_sit(), 4.2, -5, .1)), "gold")
def every(m, t, u):
    hop = .12 * max([0] + [1 - (t - F.w("every") - .25 * i) / .18 for i in range(6) if 0 <= t - F.w("every") - .25 * i < .18])
    dog(m, t, DOG, -.1, "stand", "angry", ears=1, wag=.2, hop=hop)
for i in range(6): F.cue(F.w("every") + .25 * i, "thump")

# 10. The dog imitates YOU: on his hind legs, head tilted left, sweet smile.
@F.shot(F.w("who's", 2), (view(DOG + V(0, 1.9, .2), 5.6, -5, .1), view(DOG + V(0, 1.9, .2), 5.0, -4, .1)), "gold")
def imitate(m, t, u):
    dog(m, t, DOG, -.2, "beg", "happy", tilt_=-.35, ears=.5, wag=1)

# 11. Same, head tilted right, even sweeter. YOU ashamed in the background.
@F.shot(F.w("who's", 3), (view(O + V(.4, 1.9, .2), 7.4, -3, .1), view(O + V(.4, 1.9, .2), 7.0, -2, .1)), "gold")
def ashamed(m, t, u):
    dog(m, t, DOG, -.2, "beg", "happy", tilt_=.4, ears=.9, wag=1)
    you(m, t, V(-1.3, 0, .3), 0, expr="sad", nod=.35, turn=.3, hands=((-.3, 1.1, .15), (.3, 1.1, .15)))

# 12. Close on the dog: his face falls, wide to sad. On TELL he comes near.
@F.shot(F.w("and"), [(F.w("and"), view(still_sit(), 4.6, -6, .1)), (F.w("tell"), view(still_sit(), 3.6, -6, .1))], "gold")
def fall(m, t, u):
    k = ease(F.w("and"), F.w("and") + .5, t)
    dog(m, t, DOG, -.1, "sit", "wide" if k < .5 else "sad", ears=.7 - 1.2 * k, wag=.3 * (1 - k), nod=.1 * k, tilt_=.08)

# 13. Wide: the dog alone in the middle of the rug, paws up. "6 YEARS".
@F.shot(F.w("six"), (view(O + V(1.5, 2.0, .6), 11, 0, .3), view(O + V(1.5, 2.0, .6), 10, 0, .3)), "gold")
def six(m, t, u):
    dog(m, t, DOG, -.2, "beg", "angry", ears=-.3, hop=.05 * abs(sin(t * 7)), wag=.7)
    sofacat(m, t, "loaf", "smug")
F.stamp(F.w("six"), F.w("who"), "6 YEARS", "#ffd21f", (.5, .13), .9)

# 14. Extreme close: both eyes huge, shaking a little. Desperate.
@F.shot(F.w("who"), (view(still_sit(), 3.2, 0, .05), view(still_sit(), 3.0, 0, .05)), "gold")
def desperate(m, t, u):
    dog(m, t, DOG + V(.025 * sin(t * 55), 0, 0), 0, "sit", "wide", ears=-.6, wag=.2)

# 15. YOU lies down on the floor, facing him, eye to eye. Floor-level camera. Quiet.
@F.shot(F.w("you", 6), (view(O + V(.8, 1.2, 1.0), 7.0, 6, .05), view(O + V(.8, 1.2, 1.0), 6.4, 4, .05)), "gold")
def lie_down(m, t, u):
    you(m, t, SITF, .6, expr="smile", turn=.2, hands=((-.35, .8, .5), (.35, .8, .5)))
    dog(m, t, DOG, -.1, "lie", "normal", tilt_=.2, wag=.5)

# 16. Close on YOU: soft smile, hand on his head.
@F.shot(F.w("it's"), (view(O + V(.7, 1.5, 1.3), 5.8, 10, .1), view(O + V(.7, 1.5, 1.3), 5.4, 8, .1)), "gold")
def warm(m, t, u):
    you(m, t, KN, .8, expr="smile", grab=(None, DOG + V(-.1, .9, .75)))
    dog(m, t, DOG, -.1, "lie", "normal", tilt_=.2, wag=.5)

# 17. Two-shot from the side, still, very few hearts.
@F.shot(F.w("it", 2), (view(O + V(.6, 1.0, 1.3), 8.5, 45, .3), view(O + V(.6, 1.0, 1.3), 8.2, 42, .3)), "gold")
def twoshot(m, t, u):
    you(m, t, KN, .8, expr="smile", grab=(None, DOG + V(-.1, .9, .75)))
    dog(m, t, DOG, -.1, "lie", "happy", tilt_=.2)
    hearts(m, t, DOG + V(0, 1.3, .3), 2)

# 18. Close on the dog: ears slowly rise, eyes grow, looks at his own chest.
@F.shot(F.w("its", 2), (view(still_sit(), 3.6, -4, .1), view(still_sit(), 3.3, -4, .1)), "gold")
def rise(m, t, u):
    k = ease(F.w("its", 2), F.w("its", 2) + .8, t)
    dog(m, t, DOG, -.1, "sit", "normal" if k < .6 else "wide", ears=-.3 + 1.3 * k, nod=.35 * k, wag=.05)
F.cue(F.w("its", 2), "squeak")

# 19. The dog: tears, trembling mouth, tail starts.
@F.shot(F.w("me", 5), (view(still_sit(), 3.6, -4, .1), view(still_sit(), 3.4, -4, .1)), "gold")
def tears(m, t, u):
    a = F.w("me", 5); k = sat((t - a) / .5)
    dog(m, t, DOG, -.1, "sit", "sad", nod=.35, ears=.4, wag=.15 + .85 * ease(a, a + .4, t), hop=.012 * sin(t * 40))
    for d in (-1, 1):
        if k > 0: ball(m, DOG + V(d * .24, 1.8 - 1.0 * k, .58), .06, "#4aa8ff", ink=.015, n=10, k=7)

# 20. He lies down; paw over his eyes; YOU strokes him; stars and hearts. Cat rolls her eyes.
@F.shot(F.w("he"), (view(DOG + V(-.4, .9, .5), 3.8, -6, .1), view(DOG + V(-.4, .9, .5), 3.6, -4, .1)), "gold")
def goodboy(m, t, u):
    k = ease(F.w("he"), F.w("he") + .3, t)
    dog(m, t, DOG, -.1, "lie" if k > .5 else "sit", "sad" if k < .5 else "happy", tilt_=.3 * k, wag=.2 + .6 * k)
    if k > .5: ball(m, DOG + V(0, .92, 1.12), .2, "#fff1d8", ink=.015, n=10, k=8)
    you(m, t, KN, 1.2, expr="smile", turn=-.2, grab=(None, DOG + V(.08 * sin(t * 4), .85, .7)))
    hearts(m, t, DOG + V(0, 1.9, .3), 3)
    stars(m, t, DOG + V(0, 1.8, .4), n=6, r=.6, t0=F.w("he") + .4)
    sofacat(m, t, "loaf", "sleepy")

scene = F.scene(world)
