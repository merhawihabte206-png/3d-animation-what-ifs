import sys; sys.path.insert(0, "stories")
from modern import *
F = MFilm("L15-cat")
H, OUT, PK, ST = V(0, 0, 0), V(150, 0, 0), V(300, 0, 0), V(450, 0, 0)    # every place has its own origin
DOG, ME = H + V(1.9, 0, 1.3), H + V(-.6, 0, 1.2)                           # same spots as L01
DOG2, YOU2 = H + V(4.4, 0, -1.9), H + V(1.6, 0, .9)                        # by the open door
SOFA_CAT = H + HSOFA + V(0, 1.05, .35)                                     # middle of the sofa seat
ARM_CAT = H + HSOFA + V(2.22, 1.45, .1)                                    # on the right sofa arm
FLOOR_CAT = H + V(.7, 0, 3.0)                                              # in front of you and the dog

HOMEN = {"s01_door", "s02_dog", "s03_you_dog", "s05_dog_no", "s06_gap", "s08_plant", "s09_insult", "s10_cat_sofa", "s11_hi", "s12_im", "s13_stand",
         "s14_fridge", "s14b_sill", "s15_arm", "s16_english", "s17_meow", "s18_your", "s19_peek", "s20_understand", "s21_interesting", "s25_now", "s26_open"}
OUTN, PARKN, STUDION = {"s04_suit", "s07_cat_out"}, {"s14c_park"}, {"s22_four", "s23_put", "s24_and"}

def world(m): pass                                    # places are drawn per shot in every(), see below

def dopen(t): return .6 * ease(F.w("Every") + .1, F.w("Every") + .5, t) * (1 - ease(F.w("Now") - .3, F.w("Now") - .05, t))
KN = [F.w("door", 4) + x for x in (0, .2, .4)]
def kn(t): return max([0.] + [1 - (t - a) / .14 for a in KN if 0 <= t - a < .14])
def every(m, t):
    n = m.shot                                        # the place of this shot, drawn in every frame of it
    if n in HOMEN: home(m, H); frontdoor(m, t, H, dopen(t), kn(t))
    elif n in OUTN: outside(m, OUT)
    elif n in PARKN: park(m, PK)
    elif n in STUDION: studio(m, ST, "#ffd27a", "#ff9a5c")
F.every(every)                                        # the front door, drawn in every home shot

# the four boards of the studio: (text, height, kind, colour, ink)
BOARDS = [("MIRA", .55, "led", "#ffb52e", None), ("DERRIÈRE", .5, "sign", "#2f7fb8", "#ffffff"), ("DIE", .6, "led", "#5dff8f", None), ("SOFÁ", .55, "sign", "#ffffff", "#c8202f")]
R = [T_._rects(t)[1] for t, *_ in BOARDS]                  # text width per unit of height
GRID = [V(-4, 5.5, -4.5), V(4, 5.5, -4.5), V(-4, 1.6, -4.5), V(4, 1.6, -4.5)]   # s22: two rows of two
GRID_H = [min(2.3, 7.0 / r) for r in R]                   # each board about 7.4 wide
ROW_H = (12.9 - 1.6) / sum(R)                              # s23: one line, 80 percent of the width of the picture
WIDTH = [r * ROW_H + .4 for r in R]
ROW_X = [-sum(WIDTH) / 2 + sum(WIDTH[:i]) + WIDTH[i] / 2 for i in range(4)]
def board_draw(m, i, p, h):
    text, _, kind, col, ink = BOARDS[i]
    (ledsign(m, p, text, h, col) if kind == "led" else sign(m, p, text, h, col, ink or INKY))
def grid_boards(m, t, t0):                               # s22: big signs pop in one by one
    for i in range(4):
        a = t0 + .35 * i
        if t >= a: board_draw(m, i, ST + GRID[i], GRID_H[i] * max(ease(a, a + .2, t), .02))
def row_boards(m, t, k):                                 # s23/s24: k 0 = grid, 1 = one line
    for i in range(4):
        end = V(ROW_X[i], 5.0, -4.5)
        board_draw(m, i, ST + GRID[i] + (end - GRID[i]) * k, GRID_H[i] + (ROW_H - GRID_H[i]) * k)
def frame(m, p, k=1.):                                   # the first picture of the film, k = size
    q = lambda x, y, z: p + V(x * k, y * k, z * k)
    box(m, q(0, 0, 0), (3.6 * k, 2.7 * k, .12 * k), "#3a2a20"); box(m, q(0, 0, .07 * k), (3.2 * k, 2.3 * k, .05 * k), "#ffd23c"); box(m, q(0, -.45 * k, .1 * k), (2.6 * k, .9 * k, .04 * k), "#4aa85c")
    ball(m, q(-.7, -.4, .12), .35 * k, "#d98a3d"); box(m, q(1.0, .05, .1), (.6 * k, 1.8 * k, .04 * k), "#c8202f")

# 1. The closed red door, straight on. DOG's ears at the bottom of the picture.
@F.shot(0, (view(H + V(3.4, 3.2, -4.36), 10, 0, .1), view(H + V(3.4, 3.2, -4.36), 9, 0, .1)), "gold")
def s01_door(m, t, u):
    dog(m, t, DOG, -.05, "sit", "normal", ears=-.3, wag=0)
# 2. Why: the dog stares at the door, wide eyes, ears down.
@F.shot(F.w("Why"), (view(DOG + V(0, 1.75, .2), 4.2, 12, .1), view(DOG + V(0, 1.75, .2), 3.6, 14, .1)), "gold")
def s02_dog(m, t, u):
    dog(m, t, DOG, .6, "sit", "wide", turn=.25, ears=-.9, wag=0)
# 3. He: YOU scratches your head, looks from the dog to the door.
@F.shot(F.w("he"), (view(H + V(.65, 2.3, 1.25), 7.5, 0, .2), view(H + V(.65, 2.3, 1.25), 6.8, -4, .2)), "gold")
def s03_you_dog(m, t, u):
    sc = .12 * sin(t * 13)
    you(m, t, ME, .2, expr="neutral", turn=.5 - .3 * u, hands=((-.6, 1.5, .2), (.4 + sc, 3.0, .1)), nod=.05)
    dog(m, t, DOG, -.2, "sit", "normal", ears=0, wag=.3)
# 4. He#2: outside, the suit man with three pigeons on his head, he knocks.
@F.shot(F.w("He", 2), (view(OUT + V(1.6, 2.4, 1.2), 12, 0, .2), view(OUT + V(1.6, 2.4, 1.2), 11, 4, .2)), "gold")
def s04_suit(m, t, u):
    b = actor(m, t, SUIT, OUT + V(4.5, .27, 1.6), 0, expr="determined", hands=((-.5, 1.4, .3), (.4, 2.5 + .3 * abs(sin(t * 14)), .9)), turn=.1 * sin(t * 3))
    for i, (dx, dy) in enumerate(((0, 0), (-.5, .15), (.45, .1))): bird(m, t, b.top + V(dx, dy - .1, 0), (i - 1) * .3, "pigeon", fly=.25 + .1 * sin(t * 9 + i), s=.8, seed=i)
# 5. Of: the dog is calm beside you and shakes his head: no.
@F.shot(F.w("of"), (view(H + V(.65, 2.3, 1.25), 7.5, 0, .2), view(H + V(.65, 2.3, 1.25), 6.8, -4, .2)), "gold")
def s05_dog_no(m, t, u):
    you(m, t, ME, .2, expr="neutral", hands=((-.5, 1.4, .2), (.5, 1.4, .2)), turn=.15)
    dog(m, t, DOG, -.15, "sit", "normal", turn=.4 * sin(t * 10), ears=-.3, wag=0)
# 6. Every time that door opens: the gap, and a black shadow shoots out.
@F.shot(F.w("Every"), (view(H + V(2.0, 2.4, 0), 12, -6, .2), view(H + V(2.2, 2.4, 0), 11, -4, .2)), "gold")
def s06_gap(m, t, u):
    t0, t1 = F.w("Every") + .25, F.w("Every") + .95
    if t0 < t < t1: catwalk(m, t, H + V(-6, 0, 2.6), H + V(10, 0, 2.6), t0, t1, talk=True)
# 7. Somebody runs out: the cat walks proudly away along the grass.
@F.shot(F.w("somebody"), (view(OUT + V(2.0, 1.4, 4.6), 10, -70, .3), view(OUT + V(3.0, 1.4, 4.6), 10, -70, .3)), "gold")
def s07_cat_out(m, t, u):
    catwalk(m, t, OUT + V(-3, 0, 4.6), OUT + V(6, 0, 4.6), F.w("somebody") + .1, F.w("And") - .05, talk=True)
# 8. And: the dog sits in front of the open door, a sock beside him, you wag a finger at him.
@F.shot(F.w("And"), (view(H + V(3.6, 2.3, -.6), 9.5, -10, .2), view(H + V(3.6, 2.3, -.6), 8.5, -8, .2)), "gold")
def s08_plant(m, t, u):
    sock(m, H + V(2.8, .02, -1.3), .7, rot(.2), "#ff7aa8")
    dog(m, t, DOG2, -.2, "sit", "normal", ears=-.9, wag=0)
    you(m, t, YOU2, -.3, expr="determined", hands=((-.5, 1.4, .3), (.8 + .1 * sin(t * 12), 2.3, 1.7)))
# 9. He#3: close on the dog, deeply insulted.
@F.shot(F.w("HE", 3), (view(DOG2 + V(0, 1.75, .2), 4.0, 0, .1), view(DOG2 + V(0, 1.75, .2), 3.6, 0, .1)), "gold")
def s09_insult(m, t, u):
    dog(m, t, DOG2, 0, "sit", "angry", ears=-1, wag=0, turn=.1 * sin(t * 5))
# 10. Me: hard cut, the cat alone in the middle of the sofa.
@F.shot(F.w("Me"), [(F.w("Me"), view(H + HSOFA + V(0, 2.2, 0), 8.5, 0, .2)), (F.w("Me") + .7, view(H + HSOFA + V(0, 2.2, 0), 8.5, 0, .2)), (F.w("Me") + 1.2, view(H + HSOFA + V(0, 2.3, 0), 5.0, 0, .2))], "gold")
def s10_cat_sofa(m, t, u):
    cat(m, t, SOFA_CAT, 0, "sit", "smug", talk=True)
F.cue(F.w("Me"), "piano:48")
F.cue(F.w("Every") + .3, "whoosh")
# 11. Hi: close on the cat, she lifts a paw.
@F.shot(F.w("Hi"), (view(SOFA_CAT + V(0, 1.35, .1), 4.4, 8, .1), view(SOFA_CAT + V(0, 1.35, .1), 3.9, 6, .1)), "gold")
def s11_hi(m, t, u):
    cat(m, t, SOFA_CAT, 0, "sit", "smug", wave=.5 + .5 * sin(t * 9), talk=True)
# 12. I'm: the other angle, tag THE CAT.
@F.shot(F.w("I'm"), (view(SOFA_CAT + V(0, 1.35, .1), 4.2, -28, .1), view(SOFA_CAT + V(0, 1.35, .1), 3.8, -24, .1)), "gold")
def s12_im(m, t, u):
    cat(m, t, SOFA_CAT, .25, "sit", "normal", turn=-.2, talk=True)
F.tag(F.w("I'm") + .1, F.w("I") - .05, "THE CAT")
# 13. I: she stands on the back of the sofa, tail swaying, room behind.
@F.shot(F.w("I"), (view(H + HSOFA + V(0, 3.2, 0), 9.5, -10, .3), view(H + HSOFA + V(0, 3.2, 0), 9, -6, .3)), "gold")
def s13_stand(m, t, u):
    cat(m, t, H + HSOFA + V(0, 2.15, -.68), 0, "stand", "smug", tail=1.5, talk=True)
# 14. I've: three quick memories, each with a red arrow to her.
@F.shot(F.w("I've"), (view(H + HFRIDGE + V(0, 4.3, 0), 10.5, -8, .2), view(H + HFRIDGE + V(0, 4.3, 0), 9.5, -8, .2)), "gold")
def s14_fridge(m, t, u):
    c = H + HFRIDGE + V(0, 4.6, 0)
    cat(m, t, c, -.1, "sit", "smug", talk=True); red_arrow(m, t, c + V(0, 2.1, 0), .8)
@F.shot(F.w("I've") + .76, (view(H + HWIN + V(0, 2.9, 0), 9.5, 10, .2), view(H + HWIN + V(0, 2.9, 0), 8.6, 10, .2)), "gold")
def s14b_sill(m, t, u):
    c = H + HWIN + V(0, 1.7, .3)
    cat(m, t, c, 0, "sit", "smug", talk=True); red_arrow(m, t, c + V(0, 2.0, 0), .8)
@F.shot(F.w("I've") + 1.52, (view(PK + V(-2.5, 1.8, 4.0), 9, 0, .2), view(PK + V(-2.5, 1.8, 4.0), 8, 4, .2)), "gold")
def s14c_park(m, t, u):
    c = PK + V(-2.5, 0, 4.3)
    cat(m, t, c, 0, "sit", "smug", talk=True); red_arrow(m, t, c + V(0, 2.0, 0), .8)
# 15. And#2: on the sofa arm, paw on her chest, offended and proud.
@F.shot(F.w("And", 2), (view(H + HSOFA + V(1.5, 2.2, 0), 9.5, -6, .2), view(H + HSOFA + V(1.5, 2.3, 0), 8.6, -4, .2)), "gold")
def s15_arm(m, t, u):
    cat(m, t, ARM_CAT, -.25, "sit", "smug", wave=.6 + .2 * sin(t * 5), nod=-.05, talk=True)
# 16. English: close on the cat, sleepy, shaking her head.
@F.shot(F.w("English"), (view(ARM_CAT + V(0, 1.35, .1), 4.5, 0, .1), view(ARM_CAT + V(0, 1.35, .1), 4.0, 0, .1)), "gold")
def s16_english(m, t, u):
    cat(m, t, ARM_CAT, -.25, "sit", "sleepy", turn=.3 * sin(t * 7), talk=True)
# 17. That#3: a bubble full of MEOW.
@F.shot(F.w("That", 3), (view(SOFA_CAT + V(.6, 2.3, 0), 9, 0, .2), view(SOFA_CAT + V(.6, 2.3, 0), 8.4, 0, .2)), "gold")
def s17_meow(m, t, u):
    cat(m, t, SOFA_CAT, 0, "sit", "smug", nod=-.05, talk=True)
    bubble(m, SOFA_CAT + V(1.8, 3.0, .2), "MEOW MEOW MEOW", .42, tail=-1, k=ease(F.w("That", 3), F.w("That", 3) + .3, t))
F.cue(F.w("That", 3), "pop")
# 18. Your: close on you, the sparks are gone, hands feel above the head.
@F.shot(F.w("Your"), (close(ME, 3.8, 6, .1, 2.6, .88), close(ME, 3.6, 6, .1, 2.6, .88)), "gold")
def s18_your(m, t, u):
    k = 1 - ease(F.w("Your"), F.w("Your") + .5, t); lift = ease(F.w("Your"), F.w("Your") + .6, t)
    b = you(m, t, ME, .1, expr="surprised", hands=((-.4 + .05 * sin(t * 9), 2.4 + .7 * lift, .3), (.4 - .05 * sin(t * 9), 2.4 + .7 * lift, .3)))
    if k > .02: power(m, t, b, k)
# 19. So#2: her head slides in from the bottom of the picture, close, tilted.
@F.shot(F.w("So", 2), (view(ME + V(.3, .3, 1.4), 4.0, 0, .2), view(ME + V(.3, .3, 1.4), 3.6, 0, .2)), "gold")
def s19_peek(m, t, u):
    k = ease(F.w("So", 2), F.w("So", 2) + .6, t)
    cat(m, t, lerp(ME + V(2.6, 0, 2.6), ME + V(.3, 0, 2.0), k), -.3, "peek", "smug", nod=.25, turn=-.3, talk=True)
# 20. Understand: you and the dog stare at her, open mouths.
@F.shot(F.w("understand"), (view(H + V(.45, 2.0, 1.9), 9.5, 0, .3), view(H + V(.45, 2.0, 1.9), 8.5, 0, .3)), "gold")
def s20_understand(m, t, u):
    you(m, t, ME, .35, expr="surprised", turn=.3, hands=((-.6, 3.0, .3), (.6, 3.0, .3)))
    dog(m, t, DOG, -.45, "sit", "wide", turn=.2, ears=.2, wag=0, tongue=True)
    cat(m, t, H + V(-3.4, 0, 3.0), .3, "sit", "smug", s=.7, talk=True)
# 21. Interesting: extreme close, her eyes narrow.
@F.shot(F.w("Interesting"), (view(FLOOR_CAT + V(0, 1.35, .1), 2.6, 0, .05), view(FLOOR_CAT + V(0, 1.35, .1), 2.3, 0, .05)), "gold")
def s21_interesting(m, t, u):
    cat(m, t, FLOOR_CAT, 0, "sit", "smug", talk=True)
# 22. Four: the bright yellow studio, four big signs pop in one by one, two rows of two.
@F.shot(F.w("Four"), (view(ST + V(0, 2.6, -4.5), 14, 0, .3), view(ST + V(0, 2.6, -4.5), 13.5, 0, .3)), "noon")
def s22_four(m, t, u):
    grid_boards(m, t, F.w("Four") + .1)
# 23. Put: the signs slide into one line, 80 percent of the picture width; the cat walks under them, big.
@F.shot(F.w("Put"), (view(ST + V(0, 2.6, -4.5), 14, 0, .3), view(ST + V(0, 2.6, -4.5), 13.5, 0, .3)), "noon")
def s23_put(m, t, u):
    row_boards(m, t, ease(F.w("Put"), F.w("Put") + .6, t))
    catwalk(m, t, ST + V(-8.5, 0, -2.2), ST + V(0, 0, -2.2), F.w("Put") + .1, F.w("Put") + .7, talk=True, s=1.7)
# 24. and#3: she points up with a paw, big, beside the big picture of the first picture of the film.
@F.shot(F.w("and", 3), (view(ST + V(0, 2.6, -4.5), 14, 0, .3), view(ST + V(0, 2.6, -4.5), 13.5, 0, .3)), "noon")
def s24_and(m, t, u):
    row_boards(m, t, 1)
    frame(m, ST + V(2.6, 1.9, -3.4), 1.5)
    cat(m, t, ST + V(-1.8, 0, -1.0), -.3, "sit", "smug", wave=.9 + .1 * sin(t * 6), s=1.7, talk=True)
# 25. Now: you and the dog on the rug like the first scene, she walks behind the sofa.
@F.shot(F.w("Now"), (view(H + V(.7, 2.2, .6), 11, 0, .2), view(H + V(.7, 2.2, .6), 10, 0, .2)), "gold")
def s25_now(m, t, u):
    you(m, t, ME, .1, expr="neutral", hands=((-.5, 1.4, .2), (.5, 1.4, .2)))
    dog(m, t, DOG, -.05, "sit", "normal", wag=.3, ears=0)
    t0, t1 = F.w("Now") + .05, F.w("Open", 2) - .05
    if t < t1: catwalk(m, t, H + V(6.0, 0, -3.6), H + V(-3.9, 0, -3.6), t0, t1, talk=True)
# 26. Open#2: the same camera as the first shot of the film, she peeks over the sofa, the door knocks.
BASE = F.w("Open", 2)
@F.shot(BASE, [(BASE, view(H + V(.75, 1.75, .9), 7.4, 9, .1)), (BASE + 1.15, view(H + V(1.2, 1.72, 1.), 6.3, 7, .1)), (BASE + 2.14, view(H + V(1.55, 1.7, 1.), 4.9, 5, .05))], "gold")
def s26_open(m, t, u):
    tt = t - BASE
    dog(m, t, DOG, -.05, "sit", "wide", turn=.55 * ease(BASE + 1.6, BASE + 1.8, t), ears=-.9, wag=0, tongue=False, nod=.06 * sin(t * 22) * (tt < 1.7))
    cat(m, t, cat_behind_sofa(H, -.75), .25, "peek", "smug", s=1.15, talk=True)
for a in KN: F.cue(a, "thump")

scene = F.scene(world)
