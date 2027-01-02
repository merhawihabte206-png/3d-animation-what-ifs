import sys; sys.path.insert(0, "stories")
from modern import *
F = MFilm("L01-door"); O = V(0, 0, 0)
DOG, ME = O + V(1.9, 0, 1.3), O + V(-.6, 0, 1.2)
def world(m): home(m, O)
KN = [1.72, 1.9, 2.08] + [F.w("And") + x for x in (.05, .22, .39, 1.15, 1.32, 1.49)]
def kn(t): return max([0.] + [1 - (t - a) / .14 for a in KN if 0 <= t - a < .14])
def mug(m, p, R=eye3): cyl(m, p, .17, .32, "#4aa8ff", R, .016, 16); rod(m, V(*p) + R @ V(.17, .16, 0), V(*p) + R @ V(.28, .16, 0), .05, "#4aa8ff", .012, 8)

F.every(lambda m, t: frontdoor(m, t, O, 0, kn(t)))   # drawn in every shot

# 1. The dog, straight into our face. Behind the sofa: the cat, for exactly one second.
@F.shot(0, [(0, view(O + V(.75, 1.75, .9), 7.4, 9, .1)), (1.15, view(O + V(1.2, 1.72, 1.), 6.3, 7, .1)), (2.14, view(O + V(1.55, 1.7, 1.), 4.9, 5, .05))], "gold")
def dont(m, t, u):
    k = ease(.95, 1.2, t); k < .99 and cat(m, t, cat_behind_sofa(O, -.75) - up * 1.1 * k, .25, "peek", e="smug", s=1.15)
    dog(m, t, DOG, -.05, "sit", "wide", turn=.55 * ease(1.6, 1.8, t), ears=-.9, wag=0, tongue=False, nod=.06 * sin(t * 22) * (t < 1.7))
# 2. YOU, mid-coffee. The head turns to the dog, slowly.
@F.shot(F.w("That", 2), (view(O + V(.7, 1.9, .9), 8.2, -8, .3), view(O + V(.7, 2., .9), 7.2, -4, .3)), "gold")
def your_dog(m, t, u):
    b = you(m, t, ME, .25, expr="neutral" if t < F.w("dog") else "surprised", turn=.5 - .0 * u + .45 * ease(F.w("was"), F.w("dog"), t), hands=((-.55, 1.25, .1), (.35, 2.05, .75)), nod=.1); mug(m, b.hand[1] - up * .1)
    dog(m, t, DOG, -.75, "sit", "wide", ears=-.6, wag=0)
# 3. The mug drops.
@F.shot(F.w("Your", 2), (close(ME, 4.6, 14, .1, 2.6, .88), close(ME, 3.5, 8, .1, 2.68, .88)), "gold")
def talked(m, t, u):
    d = t - F.w("TALKED") - .05; b = you(m, t, ME, .2, expr="surprised", turn=.35 * (1 - ease(F.w("TALKED"), F.w("TALKED") + .2, t)), hands=((-.5 - .2 * u, 1.5 + .6 * ease(0, .3, d), .4), (.45, 2.05, .75)), bob=.03 * sin(t * 30) * (d > 0))
    mug(m, b.hand[1] - up * (.1 + 7 * max(0, d) ** 2), roll(-2.2 * max(0, d)))
F.cue(F.w("TALKED") + .42, "crack")
# 4. The door jumps in its frame.
@F.shot(F.w("And"), (view(O + HDOOR + V(-.2, 2.3, 0), 7.6, -16, .1), view(O + HDOOR + V(0, 2.4, 0), 6., -10, .1)), "gold")
def knocking(m, t, u):
    k = kn(t); [whoosh(m, O + HDOOR + V(1.9 * cos(a), 2.4 + 1.9 * sin(a), .5), O + HDOOR + V((2.2 + .3 * k) * cos(a), 2.4 + (2.2 + .3 * k) * sin(a), .5), .045, "#ffd23c") for a in (.5, .9, 2.25, 2.65) if k > .1]
for a in KN: F.cue(a, "thump")
F.stamp(F.w("knocking") - .05, F.w("knocking") + .95, "KNOCK KNOCK", "#ffd21f", (.3, .16), .8)
# 5. Seven in the morning.
@F.shot(F.w("Seven"), (view(O + V(.6, 2.5, -1), 13.6, 6, .8), view(O + V(.6, 2.4, -.6), 12., 3, .7)), "gold")
def seven(m, t, u):
    you(m, t, ME, .1, expr="surprised", hands=((-.6, 1.4, .2), (.6, 1.4, .2)), turn=.3 * sin(t * 2.5)); dog(m, t, DOG, -.3, "sit", "wide", ears=-.4, turn=-.35 * sin(t * 2.5), wag=0)
F.stamp(F.w("Seven") + .1, F.w("You're") - .08, "7:00 AM", "#ffffff", (.5, .15), .8)
# 6. In your socks (they do not match).
@F.shot(F.w("You're"), (view(ME + V(0, .42, .1), 3.4, 12, .12), view(ME + V(0, .38, .1), 2.9, 4, .12)), "gold")
def socks(m, t, u):
    you(m, t, ME, 0, feet=[(V(-.24, .02, .05), None, rot(-.25)), (V(.24, .02 + .1 * abs(sin(t * 8)), .05), None, rot(.25))])
    for d, c in ((-1, "#4aa8ff"), (1, "#ff7aa8")): sock(m, ME + V(d * .215, .24 + (.09 * abs(sin(t * 8)) if d > 0 else 0), .03), .72, rot(-pi / 2 + .25 * d), c)
# 7. You look at your dog.
@F.shot(F.w("You"), (close(ME, 4.4, -20, .1, 2.55, .88), close(ME, 3.9, -24, .1, 2.6, .88)), "gold")
def you_look(m, t, u): you(m, t, ME, .15, expr="squint" if t > F.w("dog", 3) else "neutral", turn=.55 * ease(F.w("look"), F.w("dog", 3), t), nod=.12 * ease(F.w("look"), F.w("dog", 3), t), hands=((-.5, 1.4, .1), (.5, 1.4, .1)))
# 8. Your dog looks at you.
@F.shot(F.w("Your", 5), (view(DOG + V(0, 1.75, .2), 4.3, 14, .0), view(DOG + V(0, 1.78, .2), 3.7, 18, .0)), "gold")
def dog_looks(m, t, u): k = ease(F.w("looks"), F.w("at", 2) + .2, t); dog(m, t, DOG, -.1, "sit", "normal" if t < F.w("looks") + .1 else "wide", turn=-.42 * k, tilt_=.35 * ease(F.w("you", 2), F.w("you", 2) + .25, t), ears=.2 - .5 * k, wag=0)
# 9. You can HEAR me?
@F.shot(F.w("Wait"), [(F.w("Wait"), view(DOG + V(0, 1.75, .3), 3.6, -6, .05)), (F.w("HEAR"), view(DOG + V(0, 1.75, .3), 3.3, -3, .05)), (F.w("HEAR") + .18, view(DOG + V(0, 1.72, .3), 2.35, 0, .02)), (F.w("He's"), view(DOG + V(0, 1.72, .3), 2.15, 0, .02))], "gold")
def hear(m, t, u): k = ease(F.w("HEAR") - .05, F.w("HEAR") + .12, t); dog(m, t, DOG, 0, "sit", "wide", turn=-.25 * (1 - k), ears=-.5 - .5 * k, wag=0, nod=.05 * sin(t * 20) * k)
F.cue(F.w("HEAR"), "whoosh")
# 10. He jumps into your arms. He is not a small dog.
@F.shot(F.w("He's"), (view(O + V(.1, 1.9, .9), 8.4, 4, .3), view(O + V(-.35, 2.1, .9), 6.4, 0, .3)), "gold")
def jumps(m, t, u):
    a = F.w("He's") + .1; k = sat((t - a) / .42); c = ME + V(.72, .78, .5); p = lerp(DOG, c, k) + up * 1.6 * k * (1 - k) * 2; sh = .035 * sin(t * 34) * (k >= 1)
    you(m, t, ME + V(sh, 0, 0), 0, expr="surprised" if t < F.w("scared") + .2 else "neutral", turn=-.3, lean=-.12 * k, grab=(p + V(-.42, .25, .42), p + V(.5, .25, .42)) if k > .8 else (ME + V(-.9, 1.9, .4), ME + V(.9, 1.9, .4)))
    dog(m, t, p + V(sh, 0, 0), -.9 + .75 * k, "sit" if k > .9 or k <= 0 else "stand", "wide", ears=-1, wag=0, s=1 - .24 * k, turn=.35 * sin(t * 5) * (k >= 1), walk=.6 * k)
F.cue(F.w("He's") + .1, "whoosh"); F.cue(F.w("He's") + .52, "squeak")
scene = F.scene(world)
