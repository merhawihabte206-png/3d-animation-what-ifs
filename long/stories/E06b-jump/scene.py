import sys; sys.path.insert(0, "stories")
from lift import *
F = LFilm("E06b-jump")
A, S, J, T = V(0, 0, 0), V(150, 0, 0), V(300, 0, 0), V(450, 0, 0)     # the cabin, a studio, the falling cabin, the tower
ME, SM = A + V(-1.5, 0, -.3), A + V(.9, 0, -.3)                       # YOU and SAM inside the cabin

def world(m): cabin(m, A); studio(m, S, "#6fb3c9", "#3f8299")
LAMP = 33.9                                                           # the landing: the lamps wobble after it
def lamp(t): return 0 if LAMP < t < LAMP + .7 and sin(t * 41) > .2 else 1
def every(m, t):
    liftpanel(m, t, A, "SA", sign="3 1/2"); hatch(m, t, A)
    lamp(t) or [box(m, A + V(x, 6.14, -1.45), (2., .1, 1.), "#5a4a52", ink=0) for x in (-2.8, 2.6)]
F.every(every)
F.letters(("SA", 0))

def fall(t):
    """How far the falling cab has really dropped by t (seconds at speed 14): it stops for 'No.' (6.36 to 7.0), and it hangs still from 'Plus' on."""
    if t < 6.36: return max(0., t - 3.08)
    if t < 7.0: return 3.28
    return min(5.84, 3.28 + t - 7.0)
def hop(t):
    """YOU's feet in the falling cab: crouch, jump high, hang in the air, land and kneel on the floor."""
    if t < 4.64: return -.5 * ease(4.2, 4.64, t)
    if t < 5.4: return -.5 + 1.6 * ease(4.64, 5.4, t)
    if t < 6.36: return 1.1 - .5 * ease(5.4, 6.36, t)
    if t < 7.0: return .6
    return .6 * (1 - ease(7.0, 7.3, t)) - .9 * ease(7.3, 7.7, t)
def jump2(t):
    """Both of them in the cabin at the end: crouch, jump on 'jump', land with a thump at LAMP."""
    if t < 32.6: return -.5 * ease(31.88, 32.6, t)
    if t < 33.04: return -.5
    if t < 33.45: return -.5 + 1.4 * ease(33.04, 33.45, t)
    if t < LAMP: return .9 - .9 * ease(33.45, LAMP, t)
    return 0.
def tower_fl(t):
    """The little red elevator: top of the tower, then down the glass shaft to the ground floor."""
    return 1. - .95 * ease(18.76, 20.06, t)
def arrow(m, tip, L, col):
    """An arrow pointing down at tip, L tall in all."""
    p = V(*tip); solid(m, p, [.001, .4, .4, .001], [0, .5, .52, .52], col, eye3, .05, 24); cyl(m, p + up * .5, .17, L - .5, col, eye3, .05, 20)

# 1. YOU alone in the cabin: the floor, the ceiling, us, a finger on the chin.
@F.shot(0, (close(ME, 4.2, 3, .1, 2.6, .88), close(ME, 3.8, -3, .1, 2.6, .88)))
def and_(m, t, u):
    a = ease(.3, .6, t); b = ease(.9, 1.2, t); nod = .35 * (1 - a) - .4 * a * (1 - b)
    you(m, t, ME, .1, expr="neutral", nod=nod, hands=(None, (.15, 2.6, .5)))

# 2. Five people outside, all thinking the same.
@F.shot(F.w("because"), (view(S + V(0, 2.4, 0), 13, 0, .3), view(S + V(0, 2.4, 0), 12, 0, .3)))
def because(m, t, u):
    k = ease(F.w("everybody"), F.w("everybody") + .2, t)
    for i, (spec, x) in enumerate(((GUY[0], -5.6), (LADY[0], -2.8), (BIGGUY, 0), (NANA, 2.8), (KID, 5.6))):
        b = actor(m, t, spec, S + V(x, 0, 0), 0, expr="neutral", turn=.25 * sin(t * 1.3 + i), nod=.22 * k * sin((t - F.w("everybody")) * 9 + i), hands=(None, (.15, 2.6, .5)))
        question(m, b.top + V(.5, .35, 0), 1.)

# 3. The cab drops. YOU and SAM hold their hair up.
@F.shot(F.w("If"), (view(J + V(0, 2.4, 0), 10, 0, .2), view(J + V(0, 2.4, 0), 9.2, 0, .2)))
def if_fall(m, t, u):
    fallcab(m, fall(t), J, 14)
    you(m, t, J + V(-1.2, .25, 0), 0, expr="surprised", turn=.15 * sin(t * 9), bob=.04 * sin(t * 16), hands=((-.75, 3.3, .2), (.75, 3.3, .2)))
    actor(m, t, SAM, J + V(1.2, .25, 0), 0, expr="surprised", bob=.04 * sin(t * 16 + 1), hands=((-.75, 3.3, .2), (.75, 3.3, .2)))

# 4. YOU has a clever idea: crouch, jump high.
@F.shot(F.w("should"), (view(J + V(0, 2.5, 0), 10, 0, .2), view(J + V(-.3, 2.5, 0), 8.6, 0, .2)))
def should(m, t, u):
    fallcab(m, fall(t), J, 14)
    k = ease(4.64, 5.2, t); you(m, t, J + V(-1.2, hop(t), 0), 0, expr="smile", turn=-.25, nod=-.1 * k, hands=((-.6 - .2 * k, 1.5 + 1.6 * k, .2), (.6 + .2 * k, 1.5 + 1.6 * k, .2)))
    actor(m, t, SAM, J + V(1.2, 0, 0), 0, expr="neutral", turn=-.3)
F.cue(F.w("jump"), "whoosh")

# 5. Frozen in the air. NO.
@F.shot(F.w("No"), (view(J + V(0, 2.5, 0), 10, 0, .2), view(J + V(0, 2.5, 0), 9.4, 0, .2)))
def no(m, t, u):
    fallcab(m, fall(t), J, 14)
    you(m, t, J + V(-1.2, hop(t), 0), 0, expr="determined", hands=((-1.0, 2.4, .3), (1.0, 2.4, .3)))
    actor(m, t, SAM, J + V(1.2, 0, 0), 0, expr="surprised", hands=((-.8, 2.5, .3), (.8, 2.5, .3)))
F.stamp(F.w("No"), F.w("You", 2), "NO.", "#e0262f", (.5, .16), 1.3); F.cue(F.w("No"), "thump")

# 6. YOU kneels, knocks on the floor, shrugs at 'time'.
@F.shot(F.w("You", 2), (view(J + V(0, 1.6, 0), 9, 0, .2), view(J + V(-.6, 1.4, 0), 8, 0, .2)))
def kneel(m, t, u):
    fallcab(m, fall(t), J, 14)
    k = ease(8.7, 9., t); tap = .12 * max(0, sin(t * 11)) if 7.7 < t < 8.7 else 0
    hands = (None, (.3, .95 + tap, .5)) if t < 8.7 else ((-1., 1.5 + .4 * k, .3), (1., 1.5 + .4 * k, .3))
    b = you(m, t, J + V(-1.2, hop(t), 0), 0, expr="sad" if t > 8.7 else "determined", nod=.5 * ease(7.2, 7.7, t) - .15 * k, hands=hands)
    question(m, b.top + V(.7, .3, 0), 1.)
    actor(m, t, SAM, J + V(1.2, 0, 0), 0, expr="neutral", turn=-.3, hands=(None, (.15, 2.6, .5)) if t < 8.7 else None)

# 7. A little elevator falls fast; YOU fall almost as fast.
@F.shot(F.w("And", 2), (view(S + V(0, 3.6, 0), 14, 0, .2), view(S + V(0, 3.8, 0), 12.5, 0, .2)))
def compare(m, t, u):
    box(m, S + V(-3.5, 1.1, 0), (1.8, 2.2, .4), GOLD); box(m, S + V(-3.5, 1.1, .22), (1.3, 1.9, .05), "#c9d1de")
    arrow(m, S + V(-3.5, 2.4, 0), 3.6, RED)
    L = 1. + 1.9 * ease(F.w("almost"), F.w("fast"), t)
    arrow(m, S + V(3.5, 2.2, 0), L, "#ffd23c")
    you(m, t, S + V(3.5, .4 + .15 * abs(sin(t * 4)), 0), 0, s=.6, expr="determined", hands=((-1., 3.3, .2), (1., 3.3, .2)))
    sign(m, S + V(-3.5, 6.4, 0), "ELEVATOR", .55); sign(m, S + V(3.5, 5.4, 0), "YOU", .55)

# 8. Plus: YOU jumps in the still cab and the head hits the ceiling.
@F.shot(F.w("Plus"), (view(J + V(0, 2.6, 0), 9.6, 0, .2), view(J + V(0, 2.9, 0), 8.8, 0, .2)))
def plus(m, t, u):
    fallcab(m, fall(t), J, 14)
    y = 1.7 * ease(F.w("Plus"), F.w("head"), t) - 1.7 * ease(F.w("head"), F.w("head") + .5, t)
    j = jolt(t, F.w("head"), .15, .7)
    b = you(m, t, J + V(-1.2 + j, y, 0), 0, expr="surprised" if t > F.w("head") else "determined", hands=((-.8, 3.3, .2), (.8, 3.3, .2)))
    stars(m, t, b.top + V(0, -.2, .25), 9, .9, F.w("head"), .7)
    actor(m, t, SAM, J + V(1.2, 0, 0), 0, expr="surprised", nod=-.3, hands=(None, (.15, 2.7, .5)))
F.cue(F.w("head"), "thump")

# 9. The tall tower: the little red elevator at the very top.
@F.shot(F.w("The", 3), [(F.w("The", 3), view(T + V(0, 15, 0), 50, 0, .3)), (F.w("was"), view(T + V(0, 21, 0), 34, 0, .3))])
def tower_top(m, t, u): tower(m, t, T, 1.)

# 10. The red elevator glides down the glass shaft; the camera goes with it.
@F.shot(F.w("was"), [(F.w("was"), view(T + V(0, 22, 0), 34, 0, .3)), (F.w("New"), view(T + V(0, 9, 0), 30, 0, .3))])
def glide(m, t, u): tower(m, t, T, tower_fl(t))
F.stamp(F.w("seventy-five"), F.w("New"), "75 FLOORS", "#e0262f", (.24, .16), 1.)

# 11. The whole tower, calm and gold.
@F.shot(F.w("New"), [(F.w("New"), view(T + V(0, 15, 0), 52, 0, .3)), (F.w("A"), view(T + V(0, 15, 0), 46, 0, .3))], "gold")
def new_york(m, t, u): tower(m, t, T, tower_fl(t))
F.stamp(F.w("New"), F.w("Her"), "NEW YORK, 1945", "#e0262f", (.5, .1), 1.)

# 12. The top of the tower at dusk. Quiet.
@F.shot(F.w("A"), [(F.w("A"), view(T + V(0, 27, 0), 24, 0, .3)), (F.w("Her"), view(T + V(0, 28, 0), 21, 0, .3))], "dusk")
def the_top(m, t, u):
    tower(m, t, T, tower_fl(t))
    cloud(m, T + V(-7 + .8 * (t - F.w("A")), 30, 6), 1.4); cloud(m, T + V(8 - .5 * (t - F.w("A")), 24, 5), 1.)

# 13. BETTY, next to a gold door.
@F.shot(F.w("Her"), (view(S + V(0, 2.3, 0), 9, 0, .2), view(S + V(0, 2.5, 0), 7.8, -4, .2)), "gold")
def betty(m, t, u):
    box(m, S + V(2.2, 2.3, -1.2), (2.4, 4.6, .25), GOLD)
    actor(m, t, BETTY, S + V(-.6, 0, 0), 0, expr="smile", turn=.1 * sin(t * 1.2), hands=((-.3, 1.4, .45), (.3, 1.4, .45)))
F.tag(F.w("Betty"), F.w("Oliver"), "BETTY LOU OLIVER")

# 14. Closer: a small smile, she touches her hat.
@F.shot(F.w("She"), (close(S + V(-.6, 0, 0), 4.3, 0, .1, 2.6, .88), close(S + V(-.6, 0, 0), 3.8, 0, .1, 2.6, .88)), "gold")
def betty_close(m, t, u):
    k = ease(F.w("She") + .3, F.w("She") + .8, t)
    actor(m, t, BETTY, S + V(-.6, 0, 0), 0, expr="smile", bob=.02 * sin(t * 5), hands=(None, (.3, 1.5 + 1.55 * k, .35 + .05 * k)))

# 15. BETTY holds the big gold trophy. Hearts and stars.
@F.shot(F.w("She", 2), (view(S + V(-.6, 2.4, 0), 8.6, 0, .2), view(S + V(-.6, 2.4, 0), 7.6, 0, .2)), "gold")
def trophy_hold(m, t, u):
    tp = S + V(-.6, 1.4, .6)
    actor(m, t, BETTY, S + V(-.6, 0, 0), 0, expr="smile", grab=(S + V(-1.05, 2., .55), S + V(-.15, 2., .55)))
    trophy(m, tp, 1.2); hearts(m, t, S + V(-.6, 3.7, 0), 4); stars(m, t, tp + V(0, 2.8, 0), 12, 1.2, F.w("record"), .9)
F.stamp(F.w("still", 2), F.w("You", 5), "STILL THE RECORD", "#e0262f", (.5, .12), 1.)
F.cue(F.w("record"), "cheer")

# 16. Close on both: the heads turn to each other, slowly.
@F.shot(F.w("You", 5), (view(A + V(-.3, 2.3, -.3), 6.8, 0, .1), view(A + V(-.3, 2.3, -.3), 6., 0, .1)))
def eyes(m, t, u):
    k = ease(F.w("You", 5), F.w("And", 5), t)
    you(m, t, ME, .1, expr="smile", turn=.55 * k)
    actor(m, t, SAM, SM, -.1, expr="smile", turn=-.55 * k)

# 17. Both jump at the same time. The cat hops too.
@F.shot(F.w("And", 5), (view(A + V(-.2, 2.4, -.3), 10, 0, .2), view(A + V(-.2, 2.6, -.3), 9, 0, .2)))
def jump_together(m, t, u):
    y = jump2(t); arm = min(1, max(0, (y + .5) / 1.4)); j = jolt(t, LAMP, .15, .7); sh = ease(33.72, 34., t)
    hands = ((-1., 1.5 + 1.5 * arm + .2 * sh, .3), (1., 1.5 + 1.5 * arm + .2 * sh, .3))
    you(m, t, ME + V(j, y, 0), .1, expr="smile" if t < 33.72 else "neutral", turn=.55, hands=hands)
    actor(m, t, SAM, SM + V(-j, y, 0), -.1, expr="smile" if t < 33.72 else "neutral", turn=-.55, hands=hands)
    cat(m, t, A + V(-3.55, 0, -1.55), .5, "sit", e="smug", s=.6, hop=max(0, y) * .8)
F.cue(LAMP, "thump"); F.cue(LAMP + .08, "clang")

scene = F.scene(world)
