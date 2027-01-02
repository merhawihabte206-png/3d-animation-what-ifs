import sys; sys.path.insert(0, "stories")
from modern import *
F = MFilm("V2-forever"); H = V(0, 0, 0)
DOGR = H + V(1.5, 0, 1.3)          # dog's rest spot on the rug
ME = H + V(0, -1.45, 1.1)          # you, sitting on the floor (feet below the floor, no seat)
MEK = H + V(0, -.9, 1.1)           # you, kneeling on the floor
D5 = H + V(5.2, 0, -2.5)           # dog alone in front of the closed door
D6 = H + V(3.3, 0, -3.2)           # dog lying, nose toward the door
DOORP = H + V(4.4, 0, -2.6)        # you in the doorway
E8 = DOORP + V(-1.3, 0, .1)        # dog jumping up, beside you (not in front of your face)
P1 = H + V(3.6, 0, -1.9)           # you standing by the door at the start
DOGBACK = H + V(3.0, 0, .2)     # dog sitting in front, back of his head to us, looking up at you
DARK = "moon"                      # evening light for the dark shots (see below)
END = 16.3                         # the part ends (voice 16.53 s, last word 15.86 s)

def cam(face, dist, yaw=0., h=.3, fy=.35):
    """Camera on a face: the face sits at fraction fy from the top of the picture (vertical frame)."""
    f = V(*face); return view(f + V(0, -(.5 - fy) * .65 * dist, 0), dist, yaw, h)
def dopen(t):                      # the door: open at the start, YOU goes out, shut (1.0-1.35); BACK: flies open, shut after "You#4"
    a = (1 - sat((t - 1.0) / .35)) if t < 1.6 else 0.
    b = sat((t - 8.0) / .3) * (1 - sat((t - 12.0) / .35))
    return max(a, b)
def world(m): home(m, H)
F.every(lambda m, t: frontdoor(m, t, H, dopen(t), 0))   # drawn in every shot
F.stamp(0, 2.5, "YOU LEAVE", "#ffd21f", (.5, .14), .62)

# 1. You: YOU stands by the door, waves with the bag hand, goes out; the door shuts behind him. DOG is in front of us, looks after YOU.
@F.shot(0, (view(P1 + V(0, 1.9, 0), 10.5, 0, .3), view(P1 + V(0, 1.9, 0), 9.8, 0, .3)), "gold")
def leave(m, t, u):
    w = F.w("You") + .35
    wave = 2.9 + .22 * sin(t * 9)
    b = go(m, t, YOU, P1, H + V(5.0, 0, -4.9), w, w + .9, yaw=0, expr="smile",
           hands=((-1.0 + .15 * sin(t * 9), wave if t < w + .9 else 1.0, .25), (.4, 1.2, .6)))
    if t < w + .9: box(m, b.hand[1] - up * .35, (.5, .6, .25), "#2fa08d")   # the bag
    dog(m, t, DOGBACK, pi, "sit", "sad", nod=-.3, ears=.5, wag=.2)

# 2. And: close DOG, turns to us slowly, sad eyes.
@F.shot(F.w("And"), (cam(DOGR + V(0, 1.75, .2), 4.8, -6, .3), cam(DOGR + V(0, 1.75, .2), 4.3, -6, .3)), "gold")
def sad_look(m, t, u):
    dog(m, t, DOGR, -.1, "sit", "sad", turn=.5 * (1 - ease(F.w("And"), F.w("And") + 1.2, t)), nod=.15, ears=-.8, wag=0)

# 3. I: DOG alone in front of the closed door, sitting, seen from a little above. Dusk.
@F.shot(F.w("I"), (cam(D5 + V(0, 1.75, .2), 9, 6, 1.3), cam(D5 + V(0, 1.75, .2), 8.3, 6, 1.3)), DARK)
def alone(m, t, u):
    dog(m, t, D5, -.05, "sit", "sad", nod=.12 + .04 * sin(t * 1.5), ears=-.6, wag=0)

# 4. forever: closer, ears down.
@F.shot(F.w("forever"), (cam(D5 + V(0, 1.75, .2), 5.4, -4, .3), cam(D5 + V(0, 1.75, .2), 4.8, -4, .3)), DARK)
def forever(m, t, u):
    dog(m, t, D5, -.05, "sit", "sad", nod=.18, ears=-.9, wag=0)

# 5. Every: DOG lies down, nose at the door.
@F.shot(F.w("Every"), (cam(V(4.2, .8, -2.9), 6.2, 60, .45, .4), cam(V(4.2, .8, -2.9), 5.6, 60, .45, .4)), DARK)
def every_time(m, t, u):
    dog(m, t, D6, 1.3, "lie", "sad", ears=-.6 + .25 * sin(t * 3), wag=.35, nod=.05 + .06 * sin(t * 2), turn=.2 * sin(t * 1.6))

# 6. And#2: his ears shoot up.
@F.shot(F.w("And", 2), (cam(V(4.2, .85, -2.9), 4.6, 60, .2, .4), cam(V(4.2, .85, -2.9), 4.1, 60, .2, .4)), DARK)
def ears_up(m, t, u):
    dog(m, t, D6, 1.3, "lie", "normal", ears=-.6 + 1.6 * ease(F.w("And", 2), F.w("And", 2) + .25, t), wag=.35, nod=.05, turn=.25 * sin(t * 2))

# 7. BACK: the door flies open, bright, YOU in the doorway with arms wide, DOG jumps up to YOU.
@F.shot(F.w("BACK"), (cam(V(3.8, 2.45, -2.6), 8.4, -8, .3), cam(V(3.8, 2.45, -2.6), 7.8, -8, .3)), "gold")
def back(m, t, u):
    k = sat((t - F.w("BACK")) / .6)
    you(m, t, DOORP, 0, expr="smile", hands=((-1.3, 2.3, .3), (1.3, 2.3, .3)))
    if 0 < k < 1:
        dv = E8 - D6; p = lerp(D6, E8, k); dog(m, t, p, atan2(dv[0], dv[2]), "stand", "happy", walk=dv[0] * k + .01, hop=1.1 * sin(pi * k), tongue=True, ears=1, wag=.9)
    else:
        dog(m, t, D6 if k <= 0 else E8, 1.3 if k <= 0 else -.1, "lie" if k <= 0 else "sit", "happy", ears=1, wag=.9)

# 8. ALWAYS: close DOG, overjoyed, tongue, tail.
@F.shot(F.w("ALWAYS"), (cam(E8 + V(0, 1.75, .2), 4.8, -6, .3), cam(E8 + V(0, 1.75, .2), 4.3, -6, .3)), "gold")
def always(m, t, u):
    dog(m, t, E8, -.1, "sit", "happy", tilt_=.15 * sin(t * 3), tongue=True, ears=1, wag=.9)

# 9. You#4: DOG begs at YOU on his hind legs, licking; hearts, confetti.
@F.shot(F.w("You", 4), (cam(V(3.9, 2.0, -2.5), 7.6, -4, .3), cam(V(3.9, 2.0, -2.5), 7.0, -4, .3)), "gold")
def beg(m, t, u):
    you(m, t, DOORP, 0, expr="smile", hands=((-1.0, 2.5, .4), (1.0, 2.5, .4)))
    dog(m, t, E8, -.2, "beg", "happy", tongue=True, ears=1, wag=.9)
    hearts(m, t, V(3.9, 3.3, -2.5)); confetti(m, t, V(3.9, 4.2, -2.5), F.w("You", 4) + .05)

# (the short "You#5" shot is removed: "beg" runs on until "love")

# 11. love: close YOU. Smile, small tears under the eyes.
@F.shot(F.w("love"), cam(ME + V(0, 2.0, 0), 4.4, 3, .1, .5), "gold")
def love(m, t, u):
    b = you(m, t, ME, 0, expr="smile", turn=-.15, bob=.015 * sin(t * 2), hands=((-.4, 1.0, .7), (.4, 1.0, .7)))
    for x in (.13, -.13): ball(m, b.head + V(x, -.14, .5), .05, "#9fd8ff", eye3, .01, 10, 7)

# 12. I#2: close DOG, calm, wise smile.
@F.shot(F.w("I", 2), (cam(DOGR + V(0, 1.75, .2), 4.8, -6, .3), cam(DOGR + V(0, 1.75, .2), 4.3, -6, .3)), "gold")
def wise_dog(m, t, u):
    dog(m, t, DOGR, -.1, "sit", "normal", ears=.5, tilt_=.18, wag=.2)

# 13. snacks: YOU gives him a bone; he looks at the bone, at YOU, grins. Last half second: YOU stands up and turns to the door.
@F.shot(F.w("snacks"), (cam(V(.75, 1.8, 1.3), 8.6, 0, .3), cam(V(.75, 1.8, 1.3), 8.0, 0, .3)), "gold")
def snacks(m, t, u):
    k = ease(F.w("snacks"), F.w("snacks") + .6, t)          # the bone goes to his mouth
    stand = ease(END - .5, END, t)                          # YOU stands up and turns to the door
    b = you(m, t, ME, 2.2 * stand, expr="smile", hands=((-.4, 1.0, .7), (1.0 + .2 * k, 1.7 - .2 * k, .9)))
    d = dog(m, t, DOGR, -.1, "sit", "happy" if t > F.w("snacks") + .7 else "normal", turn=.4 * ease(F.w("snacks") + .3, F.w("snacks") + .9, t), ears=.6, wag=.8, tongue=True)
    bone(m, b.hand[1] + (d.mouth - b.hand[1]) * k, 1.0)

scene = F.scene(world)
