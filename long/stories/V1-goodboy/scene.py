import sys; sys.path.insert(0, "stories")
from modern import *
F = MFilm("V1-goodboy"); O = V(0, 0, 0)
DOG = O + V(1.9, 0, 1.3)
KN = O + V(.55, -.9, 1.3)            # YOU kneeling beside the dog (feet below the floor)
SITF = O + V(.4, -1.45, 1.6)         # YOU sitting on the rug, next to him
SITB = O + V(1.25, -1.45, 1.75)      # YOU sitting close in front of him, heads together
def world(m): home(m, O)
F.every(lambda m, t: frontdoor(m, t, O, open=1 - ease(0, 1.5, t)))   # drawn in every shot
F.stamp(0, 2.5, "YOUR DOG ASKS", "#ffd21f", (.5, .14), .62)
def face(): return DOG + V(0, 1.6, .2)        # camera aim: a little below his face
def still(): return DOG + V(0, 1.75, .2)

# 1. If your dog could talk: the dog sits big, tilts his head, ears up, looks at us. Push in.
@F.shot(0, (view(DOG + V(0, 1.5, .2), 6.6, -4, .1), view(DOG + V(0, 1.5, .2), 5.6, -3, .1)), "gold")
def ask(m, t, u):
    dog(m, t, DOG, -.05, "sit", "normal", tilt_=.35 * ease(.3, .9, t), ears=1, wag=.3)

# 2. Ten minutes: YOU kneel beside him, both look at each other, sparks round YOU.
@F.shot(F.w("ten"), (view(O + V(1.1, 1.45, 1.3), 8.0, 0, .15), view(O + V(1.1, 1.45, 1.3), 7.3, -3, .15)), "gold")
def ten(m, t, u):
    a = F.w("ten")
    b = you(m, t, V(.3, 0, 1.2), .6, expr="smile", turn=-.1,
            hands=((-.35, 1.1, .15), (.45, 1.9 + .35 * sin(t * 7), .3)))
    dog(m, t, DOG, -1.0, "sit", "happy", turn=.2, ears=.5, tilt_=-.2, wag=.8)

# 3. Me first! The dog begs, paws waving, hops, happy.
@F.shot(F.w("me"), (view(face(), 7.0, -6, .1), view(face(), 6.4, -5, .1)), "gold")
def me1(m, t, u):
    dog(m, t, DOG, -.2, "beg", "happy", hop=.12 * abs(sin(t * 12)), ears=.9, wag=1, tongue=True)

# 4. Me first! again, closer, from the other side.
@F.shot(F.w("me", 2), (view(face(), 6.0, 25, .1), view(face(), 5.6, 22, .1)), "gold")
def me2(m, t, u):
    dog(m, t, DOG, .3, "beg", "happy", hop=.12 * abs(sin(t * 12)), ears=.9, wag=1, tilt_=.15 * sin(t * 8))

# 5. WHO'S A GOOD BOY? Extreme close on the dog, eyes wide, very serious.
@F.shot(F.w("who's"), (view(face(), 4.8, -5, .1), view(face(), 4.4, -4, .1)), "gold")
def urgent(m, t, u):
    dog(m, t, DOG, -.2, "sit", "wide", ears=.9, wag=1, hop=.04 * abs(sin(t * 9)))

# 6. What? YOU face, blank stare, one slow blink.
@F.shot(F.w("what", 2), (view(KN + V(0, 2.6, 0), 4.4, 0, .1), view(KN + V(0, 2.6, 0), 4.0, -3, .1)), "gold")
def blank(m, t, u):
    a = F.w("what", 2)
    you(m, t, KN, 0, seat=.55, expr="blink" if .5 < t - a < .85 else "neutral", turn=-.1,
        hands=((-.35, 1.1, .15), (.35, 1.1, .15)))

# 7. You ask me EVERY DAY! The dog walks toward us, angry face.
@F.shot(F.w("you", 2), (view(DOG + V(0, 1.6, .9), 5.2, -4, .1), view(DOG + V(0, 1.6, 1.9), 4.4, -3, .1)), "gold")
def angry(m, t, u):
    a = F.w("you", 2); k = ease(a, a + 1.8, t)
    dog(m, t, lerp(DOG, DOG + V(0, 0, 1.6), k), -.1, "stand", "angry", walk=(t - a) * 3.5, ears=.4, wag=.5)

# 8. Who's a good boy? The dog plays YOU: silly happy face, head side to side.
@F.shot(F.w("who's", 2), (view(face(), 5.4, 18, .1), view(face(), 5.0, 16, .1)), "gold")
def silly(m, t, u):
    dog(m, t, DOG, -.1, "sit", "happy", tilt_=.45 * sin(t * 8), ears=.6, wag=1, tongue=True)

# 9. Same, other side, closer. YOU behind him, embarrassed.
@F.shot(F.w("who's", 3), (view(DOG + V(-.4, 2.3, .1), 6.0, -22, .1), view(DOG + V(-.4, 2.3, .1), 5.6, -20, .1)), "gold")
def silly2(m, t, u):
    dog(m, t, DOG, -.3, "sit", "happy", tilt_=-.45 * sin(t * 8), ears=.6, wag=1)
    you(m, t, V(1.5, 0, -.7), .5, expr="sad", nod=.2, turn=.3,
        hands=((-.3, 2.5, .3), (.4, 2.0, .3)))

# 10. And then you never TELL me! The dog sad, ears down.
@F.shot(F.w("and"), (view(DOG + V(0, 1.7, .2), 6.6, -12, .1), view(DOG + V(0, 1.7, .2), 6.2, -10, .1)), "gold")
def sad(m, t, u):
    dog(m, t, DOG, -.1, "sit", "sad", ears=-.9, nod=.25, wag=.05)

# 11. Six YEARS! Wide: the dog begs, arms up in despair.
@F.shot(F.w("six"), (view(DOG + V(0, 1.1, 0), 9.4, -6, .3), view(DOG + V(0, 1.1, 0), 8.8, -5, .3)), "gold")
def six(m, t, u):
    dog(m, t, DOG, -.2, "beg", "sad", ears=-.4, hop=.05 * abs(sin(t * 7)), wag=.7)
F.stamp(F.w("six"), F.w("who"), "6 YEARS", "#ffd21f", (.5, .2), .8)
F.cue(F.w("six"), "clang")

# 12. WHO IS IT? Extreme close on the dog, desperate, eyes huge, shaking a little.
@F.shot(F.w("who"), (view(DOG + V(0, 1.85, .2), 4.2, 0, .05), view(DOG + V(0, 1.85, .2), 3.8, 0, .05)), "gold")
def desperate(m, t, u):
    dog(m, t, DOG + V(.025 * sin(t * 55), 0, 0), 0, "sit", "wide", ears=-.6, wag=.2)

# 13. You get down on the floor: YOU sits down next to him.
@F.shot(F.w("you", 4), (view(O + V(1.15, 1.0, 1.3), 7.6, 12, .2), view(O + V(1.15, 1.0, 1.3), 7.2, 10, .2)), "gold")
def sit_down(m, t, u):
    k = ease(F.w("you", 4), F.w("you", 4) + 1.1, t)
    you(m, t, lerp(KN, SITF, k), .4 + .5 * k, seat=.3, expr="neutral", turn=.2, hands=((-.35, 1.0, .2), (.35, 1.0, .2)))
    dog(m, t, DOG, -1.0, "sit", "normal", wag=.6, turn=-.2)

# 14. It's you, buddy: YOU face, warm smile, hand on his head.
@F.shot(F.w("it's"), (view(O + V(1.15, 1.35, 1.4), 7.6, 6, .1), view(O + V(1.15, 1.35, 1.4), 7.2, 5, .1)), "gold")
def warm(m, t, u):
    you(m, t, SITF, .6, seat=.3, expr="smile", grab=(None, DOG + V(-.1, 2.0, .2)))
    dog(m, t, DOG, -.3, "sit", "happy", tilt_=.2, ears=.3, wag=.6)

# 15. It was always you: both heads together, hearts.
@F.shot(F.w("it", 2), (view(O + V(1.6, 1.4, 1.4), 7.4, 12, .2), view(O + V(1.6, 1.4, 1.4), 6.8, 10, .2)), "gold")
def heads(m, t, u):
    you(m, t, SITB, .5, seat=.3, expr="smile", turn=.35, nod=.1)
    dog(m, t, DOG, -.3, "sit", "happy", tilt_=.4, nod=.1, wag=.6)
    hearts(m, t, DOG + V(-.3, 2.0, .3), 3)

# 16. It's... ME?: close on the dog, frozen, eyes wide.
@F.shot(F.w("its", 2), (view(face(), 4.4, -10, .1), view(face(), 4.0, -8, .1)), "gold")
def frozen(m, t, u):
    dog(m, t, DOG, -.1, "sit", "wide", ears=.9, wag=0)

# 17. ME: closer, tears, smile, tail fast.
@F.shot(F.w("me", 5), (view(DOG + V(0, 1.3, .2), 3.9, -4, .1), view(DOG + V(0, 1.3, .2), 3.6, -3, .1)), "gold")
def tears(m, t, u):
    a = F.w("me", 5); k = sat((t - a) / .5)
    dog(m, t, DOG, -.1, "sit", "happy", nod=.2, ears=.3, wag=1)
    for d in (-1, 1):
        for j in range(2): ball(m, DOG + V(d * .3, 1.72 - .2 * k - .16 * j, .62), .07, "#4aa8ff", ink=.015, n=10, k=7)

# 18. He: the dog lies down, paw over his eyes, YOU strokes him; he lifts his head and looks at us.
@F.shot(F.w("he", 2), [(F.w("he", 2), view(DOG + V(0, .55, .6), 5.6, -2, .1)), (F.length - .1, view(DOG + V(0, 1.5, .2), 6.6, -4, .1))], "gold")
def goodboy(m, t, u):
    a = F.w("he", 2); k = ease(a, a + .5, t); lift = ease(F.length - .7, F.length - .25, t)
    lying = k > .5 and lift < .5
    dog(m, t, DOG, 0, "lie" if lying else "sit", "happy" if lift > .5 else "sad", turn=.15, tilt_=.3 * k, wag=.2 + .6 * k + .4 * lift)
    if lying: ball(m, DOG + V(0, .92, 1.12), .2, "#fff1d8", ink=.015, n=10, k=8)
    you(m, t, V(2.7, -.9, 1.4), -.8, seat=.55, expr="smile", turn=.2, grab=(None, DOG + V(.08 * sin(t * 4), .85, .7)))
    stars(m, t, DOG + V(0, 1.8, .4), n=6, r=.6, t0=a + .4)

scene = F.scene(world)
