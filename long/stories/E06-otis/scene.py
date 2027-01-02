import sys; sys.path.insert(0, "stories")
from lift import *
F = LFilm("E06-otis")
A, X = V(0, 0, 0), V(300, 0, 0)                                   # the cabin, New York 1854
ME, SM = A + V(-1.5, 0, -.3), A + V(.9, 0, -.3)                   # YOU (left), SAM (right)
PEOPLE = [(GENT[0], None), (GENT[1], None), (GENT[2], None), (GENT[3], None), (GENT[0], "a1"), (GENT[1], "a2"), (GENT[2], "a3")]
XS7 = (-6.6, -4.4, -2.2, 0, 2.2, 4.4, 6.6)

def world(m): cabin(m, A)
def every(m, t): liftpanel(m, t, A, "SA", sign="3 1/2"); hatch(m, t, A)
F.every(every)
F.letters(("SA", 0))

def crowd(m, t, xs=XS7, z=3., yaw=pi, kw=lambda i: {}):
    """The 1854 crowd: GENT 0..3 plus copies a1..a3 (one person each picture)."""
    for i, (x, (spec, pid)) in enumerate(zip(xs, PEOPLE)):
        actor(m, t, spec, X + V(x, 0, z), yaw, id=pid, **kw(i))

# 1. YOU clings to the handrail in the corner; on "no" SAM shakes the head kindly.
@F.shot(0, (view(A + V(-.3, 2.5, -.3), 7.6, 0, .1), view(A + V(-.3, 2.5, -.3), 7., 0, .1)))
def clings(m, t, u):
    you(m, t, ME, .1, expr="surprised", bob=.025 * sin(t * 36), nod=.3, hands=((-.7, 1.9, .35), (.6, 1.6, .35)))
    k = t > F.w("no")
    actor(m, t, SAM, SM, 0, expr="smile" if k else "neutral", turn=.4 * sin((t - F.w("no")) * 9) if k else 0, hands=(None, (.5, 1.5, .5)))

# 2. Close on YOU: eyes wide, breathing. Green stamp on "can't".
@F.shot(F.w("You"), (close(ME, 3.6, 4, .1, 2.6, .88), close(ME, 3.3, 3, .1, 2.63, .88)))
def you_cant(m, t, u):
    you(m, t, ME, .1, expr="surprised", bob=.02 * sin(t * 5), hands=((-.5, 1.6, .35), (.5, 1.6, .35)), turn=.15 * sin(t * 3))
F.stamp(F.w("can't") - .05, F.w("fall") + .5, "YOU CAN'T FALL", "#5dff8f", (.5, .13), .9)

# 3. The great hall: OTIS high on his platform, seven backs in front of him, the cat on the platform.
@F.shot(F.w("In"), (view(X + V(0, 6, -1), 27, 0, .6), view(X + V(0, 6.4, -1), 24, 0, .6)))
def hall(m, t, u):
    expo(m, t, X, 0, False)
    actor(m, t, OTIS, otis_spot(X), 0, expr="determined", hands=((-.8, 2.3 + .1 * sin(t * 2), .45), (.85, 2.4, .3)), bob=.02 * sin(t * 2))
    cat(m, t, X + V(1.5, 5.2, -1.6), 0, "sit", e="smug", s=.5)
    crowd(m, t, kw=lambda i: dict(bob=.02 * sin(t * 3 + i), turn=.15 * sin(t * 1.5 + i)))
F.stamp(F.w("New") - .05, F.w("high") - .1, "NEW YORK, 1854", "#ffd21f", (.5, .1), .9)

# 4. Closer to OTIS: hat tip, bow on his name.
@F.shot(F.w("a"), (view(otis_spot(X) + V(0, 1.9, 0), 7.4, 0, .1), view(otis_spot(X) + V(0, 1.9, 0), 6.8, -3, .1)))
def otis_name(m, t, u):
    expo(m, t, X, 0, False)
    k = ease(F.w("Elisha") - .1, F.w("Elisha") + .3, t)
    actor(m, t, OTIS, otis_spot(X), 0, expr="determined", lean=.45 * k, hands=((-.6, 2.2, .35), (.35, 3.0 + .2 * k, .35)))
F.tag(F.w("Elisha") - .05, F.w("Otis") + .6, "ELISHA OTIS")

# 5. From behind and below the crowd: heads look up, one man points.
@F.shot(F.w("high"), (view(X + V(0, 4.6, 0), 19, 12, -2.5), view(X + V(0, 4.6, 0), 18, 10, -2.5)))
def look_up(m, t, u):
    expo(m, t, X, 0, False)
    crowd(m, t, kw=lambda i: dict(nod=-.3 - .05 * sin(t * 2 + i), bob=.02 * sin(t * 3 + i), hands=((-.3, 2.6, .0), (.35, 3.1 + .1 * sin(t * 4), .1)) if i == 2 else None))

# 6. The crowd from the front: hats in hand, worried, looking up.
@F.shot(F.w("And", 2), (view(X + V(0, 2.6, 3), 13.2, 0, .5), view(X + V(0, 2.6, 3), 11.5, 0, .5)))
def worried(m, t, u):
    expo(m, t, X, 0, False)
    crowd(m, t, xs=(-5.5, -3.3, -1.1, 1.1, 3.3, 5.5), z=3., yaw=0,
          kw=lambda i: dict(nod=-.25, expr="sad", bob=.02 * sin(t * 4 + i), hands=((-.45, 3.0, .35), (.45, 3.0, .35))))

# 7. Close on the rope above the platform. On "cut" the rope is cut, a white line crosses, crack.
@F.shot(F.w("had"), (view(X + V(0, 9.8, -2), 6), view(X + V(0, 9.8, -2), 5.6)))
def rope(m, t, u):
    cut = t > F.w("cut")
    expo(m, t, X, 0, cut)
    if F.w("cut") - .05 < t < F.w("cut") + .25: whoosh(m, X + V(-3.5, 10.9, -1.4), X + V(3.5, 8.9, -1.4), .06, "#ffffff")
F.cue(F.w("cut"), "crack")

# 8. Three faces close: mouths open, hands on the cheeks.
@F.shot(F.w("cut") + .45, (view(X + V(0, 2.7, 3), 5.4, 0, .1), view(X + V(0, 2.7, 3), 5.0, 0, .1)))
def three_faces(m, t, u):
    expo(m, t, X, 0, True)
    for i, x in enumerate((-1.7, 0, 1.7)):
        actor(m, t, GENT[i], X + V(x, 0, 3), 0, expr="surprised", hands=((-.3, 2.75, .35), (.3, 2.75, .35)), bob=.03 * sin(t * 8 + i), turn=(-.2, 0, .2)[i])

# 9. OTIS full figure: the platform falls on "dropped", he bounces, whoosh.
@F.shot(F.w("It"), (full(X + V(0, 5.2, -1.9), 7.6), full(X + V(0, 5.2, -1.9), 7.2)))
def falls(m, t, u):
    d = ease(F.w("dropped"), F.w("dropped") + .18, t)
    expo(m, t, X, d, True)
    actor(m, t, OTIS, otis_spot(X, d), 0, expr="surprised", bob=jolt(t, F.w("dropped") + .18, .25, .9),
          hands=((-1.1, 2.5 + .3 * sin(t * 7), .3), (1.1, 2.7 - .3 * sin(t * 7), .3)))
    if F.w("dropped") < t < F.w("dropped") + .35: [whoosh(m, X + V(x, 6.2, 1.5), X + V(x, 3.8, 1.5), .05, "#ffffff") for x in (-2.8, 2.8)]
F.cue(F.w("dropped"), "whoosh")

# 10. "stopped": clang, red brakes stick out. OTIS looks down, looks at us, spreads his arms.
@F.shot(F.w("And", 3), (full(X + V(0, 5.2, -1.9), 7.6), full(X + V(0, 5.2, -1.9), 7.3)))
def stopped(m, t, u):
    expo(m, t, X, 1., True)
    look = ease(F.w("stopped") + .3, F.w("stopped") + .6, t); spread = ease(F.w("stopped") + .4, F.w("stopped") + .85, t)
    actor(m, t, OTIS, otis_spot(X, 1.), 0, expr="determined" if look > .5 else "surprised", nod=.35 * (1 - look), bob=jolt(t, F.w("stopped"), .12, .6),
          hands=((-1.2 * spread - .2, 2.3 + .3 * spread, .2), (1.2 * spread + .2, 2.3 + .3 * spread, .2)))
F.cue(F.w("stopped"), "clang")

# 11. Close on the right brake in the toothed rail, sparks.
@F.shot(F.w("His"), (view(X + V(2.3, 5.3, -1.8), 3.4, -8), view(X + V(2.3, 5.3, -1.8), 3.2, -7)))
def brake(m, t, u):
    expo(m, t, X, 1., True)
    stars(m, t, X + V(2.5, 5.0, -1.6), 10, .6, F.w("His") + .3, .9)
F.stamp(F.w("brake") - .05, F.w("Elevators") - .1, "SAFETY BRAKE", "#ff4f6e", (.4, .14), .9)

# 12. Everybody throws their arms up, confetti; OTIS waves.
@F.shot(F.w("Elevators"), (view(X + V(0, 6, -1), 26, 0, .5), view(X + V(0, 6.4, -1), 23, 0, .5)))
def cheer(m, t, u):
    expo(m, t, X, 1., True)
    crowd(m, t, kw=lambda i: dict(bob=.05 * abs(sin(t * 7 + i)), hands=((-.45, 3.2 + .15 * sin(t * 8 + i), .2), (.45, 3.2 - .15 * sin(t * 8 + i), .2))))
    actor(m, t, OTIS, otis_spot(X, 1.), 0, expr="smile", hands=((-.8, 2.5, .3), (1.0, 3.0 + .35 * sin(t * 9), .3)), bob=.04 * abs(sin(t * 5)))
    confetti(m, t, X + V(0, 7.5, 1), F.w("Elevators") + .1)
F.cue(F.w("Elevators") + .1, "cheer")

# 13. YOU lets go of the handrail, wipes the forehead, breathes out, smiles.
@F.shot(F.w("So"), (close(ME, 4., 4, .1, 2.6, .88), close(ME, 3.7, 3, .1, 2.62, .88)))
def relief(m, t, u):
    w = ease(F.w("So") + .1, F.w("So") + .5, t)
    you(m, t, ME, .1, expr="smile" if t > F.w("So") + .5 else "surprised", bob=.03 * sin(t * 3), turn=.3 * w,
        hands=((-.7 + .25 * w, 1.9 - .5 * w, .35), (.25 + .1 * sin(t * 12) * w, 1.9 + 1.0 * w, .3)))

# 14. Both side by side: they look at us, at the floor, at us.
@F.shot(F.w("you", 2), (view(A + V(-.3, 2.4, -.3), 7, 0, .1), view(A + V(-.3, 2.4, -.3), 6.6, 0, .1)))
def side_by_side(m, t, u):
    you(m, t, ME, .1, expr="smile", nod=.4 * max(0, sin(t * 4)), turn=.3 * sin(t * 2), bob=.02 * sin(t * 4), hands=((-.4, 1.5, .5), (.4, 1.5, .5)))
    actor(m, t, SAM, SM, 0, expr="smile", nod=.4 * max(0, sin(t * 4 + 1)), turn=-.3 * sin(t * 2), bob=.02 * sin(t * 4 + 1), hands=(None, (.5, 1.5, .5)))

# 15. Dramatic zoom on YOU's terrified face. Red SMALL TALK on "small", thump, SAM opens the mouth.
@F.shot(F.w("is"), [(F.w("is"), close(ME, 4.6, 3, .1, 2.6, .88)), (F.w("small") + .3, close(ME, 3.7, 2, .08, 2.62, .88))])
def small_talk(m, t, u):
    you(m, t, ME, .1, expr="surprised", bob=.03 * sin(t * 30), hands=((-.45, 2.2, .35), (.45, 2.2, .35)), turn=.15 * sin(t * 8))
    actor(m, t, SAM, SM, -.2, expr="surprised" if t > F.w("small") - .1 else "neutral", lean=.12 if t > F.w("small") else 0, hands=(None, (.5, 1.9, .5)))
F.stamp(F.w("small") - .05, F.length, "SMALL TALK", "#e0262f", (.5, .1), 1.)
F.cue(F.w("small"), "thump")

scene = F.scene(world)
