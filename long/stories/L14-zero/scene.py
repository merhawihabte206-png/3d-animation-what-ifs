import sys; sys.path.insert(0, "stories")
from modern import *
F = MFilm("L14-zero"); H = V(0, 0, 0)
DOGR = H + V(1.5, 0, 1.3)          # dog's rest spot on the rug
ME = H + V(0, 0, 1.1)              # you, sitting on the floor
D5 = H + V(5.2, 0, -2.5)           # dog alone in front of the closed door
D6 = H + V(2.4, 0, -3.3)           # dog lying at the door
DOORP = H + V(4.4, 0, -2.6)        # you in the doorway
C9 = H + V(4.6, 0, -1.6)           # middle of the room, for the spin
def world(m): home(m, H)
def bag(m, p): box(m, p, (.5, .6, .25), "#2fa08d")
def dopen(t):                      # the door: you go out (shot 3), come back in (shot 8), shut again after "spin"
    a = sat((t - 2.9) / .4) * (1 - sat((t - 3.6) / .35))
    b = sat((t - F.w("come")) / .5) * (1 - sat((t - 9.9) / .05))
    return max(a, b)
def pk(t):                         # your gift: full at the start, weaker after "You", flickers on "Ten", gone at "Zero"
    k = 1 - .5 * ease(F.w("You"), F.w("when"), t)
    if t > F.w("Ten") - .05: k = .5 * (1 + .35 * sin(t * 17))
    return k * (1 - ease(F.w("Zero"), F.w("Zero") + .7, t))

F.every(lambda m, t: frontdoor(m, t, H, dopen(t), 0))   # drawn in every shot
F.clock((0, 1, "MINUTE"), (F.w("Ten"), 10, "SECOND"), (F.w("You", 5), 9, "SECOND"), (F.w("love"), 7, "SECOND"), (F.w("I", 2), 6, "SECOND"), (F.w("You", 7), 4, "SECOND"), (F.w("snacks"), 2, "SECOND"), (F.w("Zero"), 0, "SECOND"), (99, 0, "SECOND"))

# 1. Both sit side by side on the rug, seen from the front, leaning on each other.
@F.shot(0, (view(H + V(.75, 1.8, .7), 8.2, 0, .3), view(H + V(.75, 1.85, .7), 7.4, 0, .3)), "gold")
def sit_side(m, t, u):
    b = you(m, t, ME, .05, seat=.35, expr="smile", turn=.25, bob=.02 * sin(t * 2), hands=((-.4, 1.0, .7), (.4, 1.0, .7)))
    power(m, t, b, pk(t))
    dog(m, t, DOGR, -.05, "sit", "normal", turn=.08 * sin(t * 1.4), tilt_=.14, ears=.3, wag=.35)

# 2. YOU asks, looking at him. The sparks are already weaker.
@F.shot(F.w("You"), (view(ME + V(0, 1.7, .25), 4.2, -6, .1), view(ME + V(0, 1.7, .25), 3.6, -4, .1)), "gold")
def ask(m, t, u):
    k = ease(F.w("You"), F.w("You") + .4, t)
    b = you(m, t, ME, .05, seat=.35, expr="neutral" if t < F.w("ask") + .4 else "smile", turn=.5 * k,
            hands=((-.4, 1.0, .7), (.5 + .1 * sin(t * 4), 1.0 + 1.0 * k, .75 + .1 * k)))
    power(m, t, b, pk(t))
    dog(m, t, DOGR, -.05, "sit", "normal", ears=.3, wag=.35)

# 3. Home, small picture: YOU goes out of the door with a bag. DOG watches from the rug.
@F.shot(F.w("when"), (view(H + V(3.6, 2.3, -1.6), 13, 8, .8), view(H + V(3.6, 2.3, -1.4), 12, 6, .8)), "gold")
def leave(m, t, u):
    w = F.w("when")
    if t < w + 1.0:
        b = go(m, t, YOU, ME, DOORP + V(-.3, 0, .6), w + .02, w + 1.0, expr="smile", hands=((-.4, 1.4, .3), (.4, 1.2, .5)))
        bag(m, b.hand[1] - up * .35)
    dog(m, t, DOGR, -.35, "sit", "normal", turn=.5 * ease(w + .5, w + 1.2, t), ears=.2, wag=.2)

# 4. DOG, close: looks at the floor, sad, ears down.
@F.shot(F.w("I"), view(DOGR + V(0, 1.75, .2), 4.2, -6, .05), "gold")
def sad_dog(m, t, u):
    dog(m, t, DOGR, -.1, "sit", "sad", nod=.3, ears=-.8, wag=0)

# 5. Forever. Wide, dusk: DOG alone in front of the closed door, tiny, long shadow. Slow pull back.
@F.shot(F.w("forever"), (view(D5 + V(0, 1.2, -.2), 9, 6, .3), view(D5 + V(0, 1.2, -.2), 11, 6, .3)), "dusk")
def forever(m, t, u):
    dog(m, t, D5, -.05, "sit", "sad", nod=.12, ears=-.6, wag=0)

# 6. Every time: same place, another angle. He lies down with his nose at the door.
@F.shot(F.w("Every"), view(H + V(3.4, 1.0, -2.8), 6.4, 26, .35), "dusk")
def every_time(m, t, u):
    dog(m, t, D6, 1.3, "lie", "sad", ears=-.6 + .25 * sin(t * 3), wag=.35, nod=.05 + .06 * sin(t * 2), turn=.2 * sin(t * 1.6))

# 7. And: close DOG. An ear goes up. He listens.
@F.shot(F.w("And"), view(D6 + V(0, 1.75, .2), 4.3, -10, .05), "dusk")
def listens(m, t, u):
    dog(m, t, D6, -.1, "sit", "normal", turn=.3 + .08 * sin(t * 2.2), tilt_=.15 * sin(t * 2.2), ears=-.7 + 1.5 * ease(F.w("And"), F.w("And") + .25, t), wag=0)

# 8. Come: the door opens, light comes in, YOU in the doorway arms wide. DOG runs to YOU and is in the air on BACK.
@F.shot(F.w("come"), view(H + V(5.6, 2.2, -2.6), 9.5, 4, .6), "sunny")
def come(m, t, u):
    E8 = DOORP + V(-.9, 0, .25); w = F.w("BACK") - .2; s_ = sat((t - w) / .6)
    you(m, t, DOORP, 0, expr="surprised" if t < F.w("come") + .4 else "smile", hands=((-1.3, 2.3, .3), (1.3, 2.3, .3)))
    if 0 < s_ < 1:
        dv = E8 - D6; p = lerp(D6, E8, s_); dog(m, t, p, atan2(dv[0], dv[2]), "stand", "happy", walk=dv[0] * s_ + .01, hop=1.1 * sin(pi * s_), tongue=True, ears=1, wag=.9)
    else:
        dog(m, t, E8 if s_ >= 1 else D6, -.1, "sit", "happy" if s_ >= 1 else "normal", ears=1, wag=.9)

# 9. You#4: DOG spins round YOU (on a circle), YOU laughs, hearts, confetti.
@F.shot(F.w("You", 4), (view(H + V(4.6, 2.2, -1.2), 10, 0, .3), view(H + V(4.6, 2.3, -1.2), 9, 0, .3)), "gold")
def spin(m, t, u):
    b = go(m, t, YOU, DOORP, C9, F.w("You", 4), F.w("You", 4) + .7, expr="smile", hands=((-.9, 2.6, .4), (.9, 2.6, .4)))
    hearts(m, t, b.head + V(0, .7, 0)); confetti(m, t, C9 + V(0, 3, 0), F.w("You", 4) + .1)
    a = pi / 2 + 2.7 * (t - F.w("You", 4) - .1)
    if t < 9.3:
        P = C9 + V(1.6 * sin(a), 0, 1.6 * cos(a)); dog(m, t, P, atan2(cos(a), -sin(a)), "stand", "happy", walk=1.6 * (t - 8) + .01, hop=.15 * abs(sin(a * 2)), ears=.8, wag=.9, tongue=True)
    else:
        a = pi / 2 + 2.7 * (9.3 - F.w("You", 4) - .1)
        P = C9 + V(1.6 * sin(a), 0, 1.6 * cos(a)); dogrun(m, t, P, DOGR, 9.3, 9.95, e="happy", wag=.9, ears=.8)

# 10. Ten: back on the rug. YOUR sparks flicker, both look up at them. Close. (The counter runs.)
@F.shot(F.w("Ten"), (view(H + V(.75, 2.0, .7), 7.0, 0, .3), view(H + V(.75, 2.05, .7), 6.4, 0, .3)), "gold")
def ten(m, t, u):
    b = you(m, t, ME, 0, seat=.35, expr="smile", nod=-.2, hands=((-.4, 1.0, .7), (.4, 1.0, .7)))
    power(m, t, b, pk(t))
    dog(m, t, DOGR, -.1, "sit", "happy", nod=-.35, ears=.4, wag=.5)

# 11. You#5: close two-shot. YOU takes his head in both hands.
@F.shot(F.w("You", 5), (view(H + V(.8, 1.9, .6), 5.6, -6, .2), view(H + V(.8, 1.95, .6), 5.0, -4, .2)), "gold")
def hands_head(m, t, u):
    d = dog(m, t, DOGR, -.1, "sit", "wide", tilt_=.15, ears=.5, wag=.3)
    dh = d.head
    b = you(m, t, ME, 0, seat=.35, expr="smile", grab=(dh + V(-.35, -.05, .3), dh + V(.35, -.05, .3)))
    power(m, t, b, pk(t))

# 12. love: extreme close YOU. Eyes wet, smile.
@F.shot(F.w("love"), view(ME + V(0, 1.7, .2), 2.9, 3, .1), "gold")
def love(m, t, u):
    b = you(m, t, ME, 0, seat=.35, expr="smile", turn=-.15, bob=.015 * sin(t * 2))
    power(m, t, b, pk(t))
    tear = b.head + V(.2, -.12, .45); ball(m, tear, .05, "#9fd8ff", eye3, .01, 10, 7); ball(m, tear + V(-.45, 0, 0), .05, "#9fd8ff", eye3, .01, 10, 7)

# 13. I#2: close DOG. Calm, wise, small smile.
@F.shot(F.w("I", 2), view(DOGR + V(0, 1.75, .2), 4.0, -6, .05), "gold")
def wise_dog(m, t, u):
    dog(m, t, DOGR, -.1, "sit", "normal", ears=.5, tilt_=.18, wag=.2)

# 14. You#7: a hand with a bone comes into the picture. DOG looks at it, then at YOU.
@F.shot(F.w("You", 7), view(DOGR + V(1.2, 1.6, .2), 6.6, -8, .05), "gold")
def bone_hand(m, t, u):
    k = ease(F.w("You", 7), F.w("You", 7) + .6, t)
    b = you(m, t, DOGR + V(2.3, 0, .3), 0, expr="smile", hands=((-.5 - .8 * k, 1.0 + .7 * k, .6 + .3 * k), None))
    bone(m, b.hand[-1] + V(-.35, 0, .1), 1.0)
    dog(m, t, DOGR, -.1, "sit", "normal", turn=.45 * ease(F.w("You", 7) + .4, F.w("You", 7) + .8, t), nod=-.12 * ease(F.w("You", 7) + 1.3, F.w("You", 7) + 1.6, t), ears=.6 - .3 * k, wag=.3, tongue=True)

# 15. Zero: the last gold sparks fall like dust and go out. Silence. Both still. The cat peeks.
@F.shot(F.w("Zero"), (view(H + V(.75, 1.9, .7), 7.0, 0, .3), view(H + V(.75, 1.95, .7), 6.6, 0, .3)), "gold")
def zero(m, t, u):
    b = you(m, t, ME, 0, seat=.35, expr="neutral", hands=((-.4, 1.0, .7), (.4, 1.0, .7)))
    power(m, t, b, pk(t))
    for i in range(9):
        f = ((t - F.w("Zero")) * 1.3 + i * .11) % 1.
        m.box(ME + V(-1.3 + .33 * i, 2.7 - 2.2 * f, .3), (.05, .05, .02), C("#ffe14d", True), 0, roll(t * 3 + i))
    dog(m, t, DOGR, -.1, "sit", "normal", ears=.3, wag=0)
    cat(m, t, cat_behind_sofa(H), 0, "peek", e="smug", s=.75)

# 16. And#2: DOG barks: one short hop, mouth open, cheerful. Dusk.
@F.shot(F.w("And", 2), (view(H + V(.75, 1.9, .7), 7.0, 0, .3), view(H + V(.75, 1.95, .7), 6.6, 0, .3)), "gold")
def bark(m, t, u):
    q = (t - F.w("And", 2)) / .4
    dog(m, t, DOGR, -.1, "sit", "happy", hop=.35 * sin(pi * q) if 0 < q < 1 else 0, tongue=True, ears=.7, wag=.9)

# 17. It's#3: close YOU. Listens, waits, nothing. The smile drops a little.
@F.shot(F.w("It's", 3), view(ME + V(0, 1.7, .25), 3.9, -10, .1), "gold")
def waits(m, t, u):
    you(m, t, ME, 0, seat=.35, expr="smile" if t < F.w("bark") + .2 else "neutral", turn=.3 + .1 * sin(t * 1.3), nod=.05, hands=((-.4, 1.0, .7), (.4, 1.0, .7)))
    dog(m, t, DOGR, -.1, "sit", "happy", ears=.4, wag=.1)

# 18. You#8: YOU laughs softly, forehead to his. Hearts. Wide, slow pull back. The cat peeks.
@F.shot(F.w("You", 8), (view(H + V(.75, 1.9, .7), 6.4, 0, .3), view(H + V(.75, 2.0, .7), 9.0, 0, .4)), "gold")
def last(m, t, u):
    k = ease(F.w("You", 8), F.w("You", 8) + .6, t)
    d = dog(m, t, DOGR, -.1, "sit", "happy", tilt_=.25 * k, nod=.12 * k, ears=.3, wag=.6); dh = d.head
    b = you(m, t, ME, 0, seat=.35, expr="smile", lean=.25 * k, turn=.5 * k, bob=.02 * sin(t * 5) * k, hands=((-.4, 1.0, .7), (.4, 1.0, .7)),
            grab=(dh + V(-.35, -.05, .3), dh + V(.35, -.05, .3)) if k > .5 else None)
    hearts(m, t, V(.75, 2.6, .7), n=5)
    cat(m, t, cat_behind_sofa(H), 0, "peek", e="smug", s=.75)

scene = F.scene(world)
