import sys; sys.path.insert(0, "stories")
from tudor import *
F = TFilm("12-okay")
O = V(0, 0, 0)                                                   # the palace garden, sunny
HF, YF = O + V(-4.1, 0, -2.0), O + V(-2.5, 0, -2.0)              # Henry and YOU on the stone bench
def world(m): garden_of_king(m, O)
F.days((0, 250), (.5, 249), (99, 249))

def guards(m, t):
    guard(m, t, O + V(-6.4, 0, -1.0), .4, 0); guard(m, t, O + V(5.6, 0, -.6), -.4, 1)
def you(m, t, at=YF, yaw=0, seat=.98, **kw):
    """YOU in a yellow hoodie with a ruff (seat=None stands)."""
    return actor(m, t, YOU, at, yaw, seat=seat, wear=("ruff",), **kw)
def you_hides(m, t, **kw):
    """YOU on the bench with the OKAY sheet hidden behind the back."""
    b = you(m, t, hands=((-.6, 1.7, .4), (.35, 1.0, -.5)), **kw)
    sheet(m, b.hand[1] + V(0, 0, -.3), ("OKAY", ""), rot(pi), .6)
    return b
def henry(m, t, at=HF, yaw=0, seat=.98, **kw):
    return actor(m, t, HENRY, at, yaw, seat=seat, **kw)

# 1. You (get to use it): YOU hides the OKAY sheet; HENRY walks up with a big sigh.
@F.shot(0, (view(O + V(-2.6, 2.3, -1.0), 9.6, 10, .6), view(O + V(-2.6, 2.3, -1.0), 8.7, 10, .6)), "sunny")
def ok1(m, t, u):
    guards(m, t)
    you_hides(m, t, expr="neutral", turn=.1 * sin(t * 2))
    go(m, t, HENRY, O + V(-6.3, 0, 3.4), HF + V(0, 0, .35), .2, 1.95, expr="sad", hands=((-.4, 1.5, .2), (.4, 1.5, .2)), nod=-.25 * ease(1.3, 1.95, t))

# 2. I (have been thinking): HENRY sits down heavily, looks at the sky, hand on the chest.
@F.shot(F.w("I"), (view(O + V(-3.3, 2.45, -1.4), 8.0, 6, .5), view(O + V(-3.3, 2.45, -1.4), 7.2, 4, .5)), "sunny")
def ok2(m, t, u):
    guards(m, t)
    you_hides(m, t, expr="neutral", turn=.1 * sin(t * 2))
    henry(m, t, seat=.98 + .25 * (1 - ease(F.w("I"), F.w("I") + .55, t)), expr="sad", nod=-.3, hands=((-.3, 1.85, .5), (.75, 1.45, .15)))

# 3. Perhaps (I do not WANT): HENRY turns away, back of hand on forehead, peeks through his fingers.
@F.shot(F.w("Perhaps"), (view(O + V(-3.2, 2.5, -1.6), 7.6, 20, .5), view(O + V(-3.2, 2.5, -1.6), 6.6, 16, .5)), "sunny")
def ok3(m, t, u):
    guards(m, t)
    you_hides(m, t, expr="sad", nod=.15)
    henry(m, t, expr="sad", turn=-.8 + .8 * ease(4.2, 5.0, t), hands=((-.12, 3.05, .3), (.75, 1.45, .15)))

# 4. a (seventh wife) + 5. Okay: YOU's face lights up, then thumbs up and the sheet goes up.
@F.shot(F.w("a"), [(F.w("a"), close(YF, 4.6, -6, .1, 2.95, .88)), (F.w("Okay"), close(YF, 4.1, -4, .1, 2.98, .88))], "sunny")
def ok4(m, t, u):
    guards(m, t)
    a = ease(F.w("Okay") - .05, F.w("Okay") + .2, t)
    b = you(m, t, expr="smile" if t > F.w("a") + .5 else "surprised", nod=-.05 * a,
            hands=((-.7 - .1 * a, 1.8 + .6 * a, .45), (.5 + .5 * a, 1.5 + 1.2 * a, .45 + .2 * a)))
    sheet(m, b.hand[1] + V(-.1, .35, .15), ("OKAY", ""), rot(-.15 * a), .36 * a + .01)
F.stamp(F.w("Okay"), F.w("Okay", 2), "OKAY!", "#ffd21f", (.5, .15), 1.1)

# 6. Okay? (Henry): close on HENRY, neutral, a long slow hold with a slow push.
@F.shot(F.w("Okay?", 2), (close(HF, 4.6, -6, .1, 2.95, .88), close(HF, 4.0, -3, .1, 3.0, .88)), "sunny")
def ok6(m, t, u):
    guards(m, t)
    henry(m, t, expr="neutral", turn=.25 * sin(t * 2.2), nod=.04)

# 7. Nobody (says okay): HENRY leans in nose to nose, side view; the guards grip their spears.
@F.shot(F.w("Nobody"), (view(O + V(-3.0, 2.3, -1.9), 7.6, 0, .4), view(O + V(-3.0, 2.3, -1.9), 6.6, 8, .4)), "sunny")
def ok7(m, t, u):
    guards(m, t)
    k = ease(F.w("Nobody"), F.w("Nobody") + .7, t)
    henry(m, t, at=HF + V(.35 * k, 0, 0), yaw=1.45, lean=.2 * k, expr="determined", hands=((-.4, 1.4, .2), (.3, 1.5, .4)))
    you(m, t, YF, -1.45, expr="surprised", lean=-.15 * k, hands=((-.45, 1.5, .3), (.35, 1.4, .3)))

# 8. Uh (oh): extreme close on YOU, the smile freezes.
@F.shot(F.w("Uh"), (close(YF, 3.2, -4, .05, 2.98, .88), close(YF, 2.8, -2, .05, 3.0, .88)), "sunny")
def ok8(m, t, u):
    guards(m, t)
    you(m, t, expr="smile", hands=((-.5, 1.7, .5), (.5, 1.7, .5)))

# 9. He's (smiling): HENRY's moustache rises, a huge warm smile; the hearts begin. Scary music.
@F.shot(F.w("He's"), (close(HF, 4.9, -4, .1, 2.9, .88), close(HF, 4.3, -2, .1, 2.95, .88)), "sunny")
def ok9(m, t, u):
    guards(m, t)
    k = ease(F.w("He's") + .3, F.w("He's") + .9, t)
    b = henry(m, t, expr="smile", nod=-.05 * k, hands=((-.45, 1.5, .3), (.45, 1.5, .3)))
    hearts(m, t, b.head + V(1.05, -.9, .5), 5) if k > .2 else None
F.cue(F.w("He's"), "piano:45")

# 10. Nobody#2 (has said okay in six years): wide, HENRY dances: hugs the sheet to his chest and spins.
@F.shot(F.w("Nobody", 2), (view(O + V(-2.8, 2.4, -.5), 11.0, -8, .5), view(O + V(-2.8, 2.4, -.5), 9.8, -6, .5)), "sunny")
def ok10(m, t, u):
    guards(m, t)
    spin = 2 * pi * ease(F.w("Nobody", 2) + .2, F.w("Nobody", 2) + 1.7, t)
    b = henry(m, t, at=O + V(-5.0, 0, .6), yaw=spin, seat=None, expr="smile", bob=.12 * abs(sin(t * 10)),
              hands=((-.75, 1.7, .5), (.75, 1.7, .5)))
    sheet(m, (b.hand[-1] + b.hand[1]) * .5 + V(0, 0, .12), ("OKAY", ""), rot(spin), .6)
    you(m, t, expr="surprised" if t < F.w("Nobody", 2) + 1 else "smile", hands=((-.8, 2.4 + .3 * sin(t * 10), .3), (.8, 2.4 + .3 * sin(t * 10 + 1), .3)))
F.cue(F.w("Nobody", 2), "whoosh")

# 11. Now (he likes you MORE): HENRY hangs an arm around YOU and squeezes; hearts everywhere; cheer on MORE.
@F.shot(F.w("Now"), [(F.w("Now"), view(O + V(-3.3, 2.5, -1.6), 9.6, 0, .5)), (F.w("MORE") - .05, view(O + V(-3.0, 2.5, -1.6), 7.6, -4, .5)), (19.0, view(O + V(-2.9, 2.5, -1.6), 7.0, -5, .5))], "sunny")
def ok11(m, t, u):
    guards(m, t)
    k = ease(F.w("Now") + .5, F.w("MORE") + .3, t)
    henry(m, t, seat=.98 + .25 * (1 - ease(F.w("Now"), F.w("Now") + .5, t)), expr="smile", hands=((-.4, 1.45, .35), (1.35 - .3 * k, 2.05, .35)), nod=-.05 * k)
    you(m, t, YF + V(-.25 * k, 0, .1), 0, expr="surprised" if k < .5 else "smile", lean=.15 * k, bank=-.18 * k,
        hands=((-.5, 1.6, .4), (.3 + .1 * k, 1.5, .4)))
    hearts(m, t, O + V(-3.3, 2.9, .5), 4)
    hearts(m, t, O + V(-1.2, 3.2, .6), 4) if k > .5 else None
F.cue(F.w("MORE"), "cheer")

# 12. The (letters did not cover this): YOU alone, flips through all the letters at high speed.
@F.shot(F.w("The"), (view(O + V(-.2, 2.3, .4), 9.0, 0, .6), view(O + V(-.2, 2.3, .4), 8.2, 0, .6)), "sunny")
def alone(m, t, u):
    top = O + V(1.0, 1.0, .9)
    chest(m, O + V(1.0, 0, .9), open=1, yaw=-.3)
    for i in range(6):
        v = (t * 1.6 + i / 6) % 1
        envelope(m, top + V(2.6 * (i / 6 - .4) + .8 * sin(v * pi) * (1 if i % 2 else -1), 3.2 * v * (1 - v) * 4, .3 * cos(i * 2)), i + 1, rot(t * 2 + i), .55)
    r = ease(.72, .95, u)
    b = actor(m, t, YOU, O + V(-.5, 0, 1.0), -.35 * (1 - r), wear=("ruff",), expr="determined" if r > .5 else "surprised", nod=.25 * (1 - r), turn=.1 * (1 - r),
              hands=((-.5, 1.5, .6), (.45 + .25 * sin(t * 14), 1.4 + .2 * sin(t * 9), .6)))
    actor(m, t, CLEVES, O + V(-4.6, 0, -6.6), .4, drop=("gown", "panel"), expr="surprised", hands=((-.45, 1.5, .3), (.3, 3.0, .3)))
F.cue(F.w("The"), "whoosh"); F.cue(F.w("cover"), "thump")

scene = F.scene(world)
