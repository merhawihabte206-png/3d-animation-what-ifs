import sys; sys.path.insert(0, "stories")
from modern import *
F = MFilm("L02-wake")
H, O, S = V(0, 0, 0), V(150, 0, 0), V(300, 0, 0)          # home, outside, studio: 150 apart
W = F.w
DOGH = H + V(2.3, 0, 1.3)                                  # the dog asleep on the rug
YP = H + V(-1.3, 0, 1.6)                                   # YOU standing in the living room
NOTE = fridge_note(H)                                      # the note on the fridge
DOGS = S + V(2.6, 0, .8)                                   # the dog in the studio
SUITO = O + V(4.5, .3, 1.4)                                # the suit on the step
SOFA_SEAT = H + HSOFA + V(0, 0, .95)

def world(m): home(m, H); outside(m, O); studio(m, S)
F.every(lambda m, t: frontdoor(m, t, H, ease(W("Indoors") - .3, W("Indoors") + .25, t)))   # the door opens at "Indoors"
F.clock((W("Twenty-four"), 24, "HOUR"), (99, 24, "HOUR"))
F.stamp(W("seven"), W("Plus"), "7,000+ LANGUAGES", "#ffd21f", (.5, .13), 1.)
F.stamp(W("three"), W("years") + .2, "3,000 YEARS", "#ffd21f", (.5, .13), 1.)
F.tag(W("He"), W("Hit"), "HE KNOWS")
F.cue(W("every"), "pop"); F.cue(W("language"), "pop"); F.cue(W("on"), "pop"); F.cue(W("All"), "pop")
F.cue(W("any"), "pop"); F.cue(W("language", 2), "pop"); F.cue(W("subscribe") + .15, "thump")
F.cue(W("Twenty-four"), "clang")

def note(m, t, s=1., lines=None, gl=True, glow=False, rows=4, cols=3):
    """The paper on the fridge: a sheet of symbols (gl) or words (lines)."""
    sheet(m, NOTE, lines or (), s=s)
    if gl: glyphs(m, NOTE + V(0, 0, .05 * s), rows, cols, .2 * s, "#ffd23c" if glow else "#5a3423", eye3, 0, glow)

# 1. YOU asleep on the sofa, DOG asleep on the rug.
LIE = H + HSOFA + V(-.3, -.45, -.1)                    # YOU lying along the sofa, head to the right
SITB = H + HSOFA + V(0, -.2, .95)                      # base of YOU sitting on the sofa (seat=1.1)
FRAME = (view(V(.6, 1.0, -.4), 6.6, -4, .4), view(V(.6, 1.0, -.4), 6.0, -3, .4))
@F.shot(0, FRAME, "gold")
def asleep(m, t, u):
    you(m, t, LIE, 0, R=roll(-pi / 2), expr="squint", hands=((-.4, 1.3, .5), (.4, 1.3, .5)))
    cushion(m, H + HSOFA + V(1.0, 1.0, -.15), 1.0, col="#ffc83a")
    dog(m, t, DOGH, -.3, "lie", "normal", wag=0, ears=-.2)

# 2. YOU wakes, arms up, the gold sparks start.
@F.shot(W("You"), FRAME, "gold")
def wakes(m, t, u):
    k = ease(W("You"), W("You") + .9, t)
    hands = ((-.45 - .6 * k, 1.3 + 1.7 * k, .35 - .2 * k), (.45 + .6 * k, 1.3 + 1.7 * k, .35 - .2 * k))
    if k < 1:
        b = you(m, t, lerp(LIE, SITB, k), 0, R=roll(-pi / 2 * (1 - k)), expr="squint" if k < .5 else "surprised", hands=hands)
    else:
        b = you(m, t, SOFA_SEAT, 0, seat=1.1, expr="surprised", hands=hands)
    power(m, t, b, ease(W("You") + .6, W("You") + 1.2, t))
    cushion(m, H + HSOFA + V(1.0, 1.0, -.15), 1.0, col="#ffc83a") if k < .5 else None
    dog(m, t, DOGH, -.3, "lie", "normal", wag=0, ears=-.2)

# 3. The globe in the studio, YOU beside it, the bubbles pop one by one.
@F.shot(W("and"), (view(S + V(-.4, 3.0, 0), 12.5, 0, .6), view(S + V(-.4, 3.0, 0), 11.5, 0, .6)), "noon")
def globe_pops(m, t, u):
    globe(m, t, S + V(0, 3.1, -.5), 2., .6)
    bubble(m, S + V(-3.7, 5.3, .2), "SOPA", .5, "", tail=-1, k=ease(W("every"), W("every") + .18, t))
    bubble(m, S + V(3.6, 5.6, .2), "ㅋㅋㅋ", .5, "ko", tail=1, k=ease(W("language"), W("language") + .18, t))
    bubble(m, S + V(3.8, 2.3, .2), "بحبك", .6, "ar", tail=1, k=ease(W("on"), W("on") + .18, t))
    bubble(m, S + V(-4.6, 2.4, .2), "食多碗!", .5, "zh", tail=-1, k=ease(W("All"), W("All") + .18, t))
    b = you(m, t, S + V(-2.4, 0, 1.0), .7, expr="surprised", hands=((-.55, 1.9, .2), (.45, 2.0 + .3 * sin(t * 5), .35)))
    power(m, t, b, ease(W("and") + .2, W("and") + .8, t))

# 4. Same globe, closer. All four bubbles are there. YOU turns from one to the next, arms open.
@F.shot(W("All"), (view(S + V(0, 3.6, 0), 10.5, 0, .6), view(S + V(0, 3.5, 0), 9.8, 0, .6)), "noon")
def all_of_them(m, t, u):
    globe(m, t, S + V(0, 3.1, -.5), 2., .6)
    bubble(m, S + V(-3.7, 5.3, .2), "SOPA", .5, "", tail=-1)
    bubble(m, S + V(3.6, 5.6, .2), "ㅋㅋㅋ", .5, "ko", tail=1)
    bubble(m, S + V(3.8, 2.3, .2), "بحبك", .6, "ar", tail=1)
    bubble(m, S + V(-4.6, 2.4, .2), "食多碗!", .5, "zh", tail=-1)
    k = ease(W("All"), W("All") + .5, t)
    b = you(m, t, S + V(-2.4, 0, 1.0), .7, expr="smile", turn=-.5 + 1.0 * k, hands=((-.9, 2.1, .3), (.9, 2.1, .3)))
    power(m, t, b, .8)

# 5. "7,000+ LANGUAGES": YOU tiny in front of a huge globe, looking up.
@F.shot(W("That's"), (view(S + V(0, 4.6, 0), 27, 0, .5), view(S + V(0, 4.7, 0), 25, 0, .5)), "sunny")
def huge(m, t, u):
    globe(m, t, S + V(0, 6.0, .5), 5., .3)
    you(m, t, S + V(0, 0, 1.5), 0, expr="surprised", nod=-.3, hands=((-.5, 1.5, .1), (.5, 1.5, .1)))

# 6. Close on YOU: proud, hands on hips, then slowly looks to the side at the dog.
@F.shot(W("Plus"), (close(S, 5.6, 8, .1, 2.3, .88), close(S, 5.2, 6, .1, 2.35, .88)), "noon")
def proud(m, t, u):
    you(m, t, S, 0, expr="smile", nod=-.12, turn=.55 * ease(W("dog"), W("dog") + .35, t), hands=((-.5, 1.25, -.05), (.5, 1.25, -.05)))

# 7. Close on the DOG: a big grin.
@F.shot(W("dog"), (view(DOGS + V(0, 1.75, .2), 4.3, 12, 0), view(DOGS + V(0, 1.78, .2), 3.7, 16, 0)), "noon")
def dog_grins(m, t, u):
    dog(m, t, DOGS, -.4, "sit", "happy", wag=1, ears=1, turn=-.2 + .1 * u)

# 8. The note on the fridge. YOU leans in from the left. SECRET CAT on top of the fridge.
@F.shot(W("There's"), (view(NOTE + V(-1.2, -.3, 0), 7.6, 0, .3), view(NOTE + V(-1.0, -.3, 0), 7.0, 0, .3)), "gold")
def note_far(m, t, u):
    note(m, t)
    you(m, t, H + V(8.6, 0, -.6), 0, expr="surprised", turn=.6, lean=.1, hands=((-.3, 1.2, .2), (.35, 1.3, .35)))
    cat(m, t, H + HFRIDGE + V(-.5, 4.6, .35), 0, "loaf", e="smug", s=.55)

# 9. Very close on the note: the symbols fill the picture, the camera slides along them.
@F.shot(W("its"), (view(NOTE + V(-.6, 0, 0), 2.6, 0, .05), view(NOTE + V(.5, 0, 0), 2.6, 0, .05)), "gold")
def symbols(m, t, u):
    note(m, t, s=2., rows=3, cols=5)

# 10. The scientist in the studio, a huge pile of paper, desperate.
@F.shot(W("three"), (view(S + V(0, 2.0, .2), 7.6, 0, .6), view(S + V(0, 2.0, .2), 6.8, 0, .6)), "noon")
def scientist(m, t, u):
    table(m, S + V(0, 0, 1.2))
    for i in range(6): box(m, S + V(-.3 + .12 * (i % 2), 1.2 + .08 * i, 1.1), (1.0, .07, .8), "#f4f1e6", rot(.05 * i - .1))
    b = actor(m, t, SCIENTIST, S + V(0, 0, -.6), 0, expr="sad", hands=((-.5, 3.0 + .1 * sin(t * 8), .3), (.5, 3.0 - .1 * sin(t * 8), .2)))
    sweat(m, t, b)

# 11. Close: YOU reads the note, sparks, the symbols light up gold.
@F.shot(W("You", 3), (view(H + V(8.9, 2.4, -1.0), 5.4, 0, .4), view(H + V(8.9, 2.4, -1.0), 4.8, 0, .4)), "gold")
def reads(m, t, u):
    you(m, t, H + V(8.0, 0, -1.0), .2, expr="smile", turn=.45, nod=.15, grab=(None, NOTE + V(-1.0, -.6, .9)), hands=((-.3, 1.6, .3), None))
    note(m, t, glow=t > W("You", 3) + .25)

# 12. The note close: it says ONE DAY, word by word.
@F.shot(W("it", 2), (view(NOTE + V(0, -.35, 0), 5.6, 0, .05), view(NOTE + V(0, -.35, 0), 5.2, 0, .05)), "gold")
def one_day(m, t, u):
    lines = ("ONE", "DAY") if t >= W("day") else (("ONE",) if t >= W("one") else ())
    note(m, t, s=1.2, lines=lines, gl=t < W("one") - .05, rows=4, cols=3)

# 13. YOU holds the note, turns, looks at us, shocked. The clock appears.
@F.shot(W("Twenty-four"), (view(YP + V(.3, 2.3, 0), 8.2, 0, .4), view(YP + V(.3, 2.3, 0), 7.4, 0, .4)), "gold")
def holds(m, t, u):
    P = YP + V(0, 1.35, 1.0)
    k = ease(W("Twenty-four"), W("Twenty-four") + .6, t)
    you(m, t, YP, 0, expr="surprised", turn=.7 * (1 - k), grab=(P + V(-.56, 0, -.05), P + V(.56, 0, -.05)))
    sheet(m, P, ("ONE", "DAY"), s=.75)
    cat(m, t, H + HFRIDGE + V(-.5, 4.6, .35), 0, "loaf", e="smug", s=.55)

# 14. Close: the gold sparks flicker round YOUR head, YOU tries to hold them.
@F.shot(W("Then"), (close(YP, 4.4, 0, .1, 2.6, .88), close(YP, 4.0, 0, .1, 2.65, .88)), "gold")
def flicker(m, t, u):
    b = you(m, t, YP, 0, expr="surprised", hands=((-.55, 2.75, .25), (.55, 2.75, .25)))
    power(m, t, b, .6 + .4 * sin(t * 23))

# 15. YOU folds the note, determined. The DOG sits next to YOU and nods.
@F.shot(W("Use"), (view(H + V(-.3, 2.3, 1.5), 8.6, 0, .4), view(H + V(-.3, 2.3, 1.5), 8.0, 0, .4)), "gold")
def fold(m, t, u):
    k = ease(W("Use"), W("Use") + .35, t); sc = .75 * (1 - .35 * k)
    P = YP + V(0, 1.35, 1.0)
    you(m, t, YP, 0, expr="determined", grab=(P + V(-.56 * (1 - .35 * k), 0, -.05), P + V(.56 * (1 - .35 * k), 0, -.05)))
    sheet(m, P, ("ONE", "DAY"), s=sc)
    dog(m, t, H + V(.7, 0, 1.8), -.4, "sit", "normal", turn=-.4, nod=.15 + .15 * sin(t * 9), wag=.3)

# 16. Outside YOUR house: the gray suit stands on the step, stiff, tiny head turns.
@F.shot(W("And", 2), (view(O + V(4.5, 2.6, 1.4), 13, 0, .5), view(O + V(4.5, 2.5, 1.4), 9.5, 0, .5)), "sunny")
def suit_step(m, t, u):
    actor(m, t, SUIT, SUITO, 0, expr="neutral", turn=.2 * sin(t * 2.6), hands=((-.35, 1.2, .1), (.35, 1.2, .1)))

# 17. Close on the suit: he pushes up his shades with one hand.
@F.shot(W("Sunglasses"), (close(SUITO, 4.6, 0, .1, 2.9, .88), close(SUITO, 4.3, 0, .1, 2.9, .88)), "sunny")
def shades(m, t, u):
    k = ease(W("Sunglasses"), W("Sunglasses") + .5, t)
    actor(m, t, SUIT, SUITO, 0, expr="neutral", hands=((-.35, 1.2, .1), (.28, 1.2 + 1.5 * k, .1 + .3 * k)))

# 18. Indoors: the door opens, the suit stands in the doorway, still in his shades, leans in.
@F.shot(W("Indoors"), (view(H + HDOOR + V(-1.2, 2.5, .8), 11, -10, .6), view(H + HDOOR + V(-1.0, 2.4, .8), 9, -8, .6)), "gold")
def indoors(m, t, u):
    actor(m, t, SUIT, H + HDOOR + V(0, 0, .9), 0, expr="neutral", lean=.15 * ease(W("Indoors") + .2, W("Indoors") + .7, t), hands=((-.5, 1.3, .1), (.5, 1.3, .1)))

# 19. Extreme close on the suit: his head tilts, one eyebrow up.
@F.shot(W("He"), (close(H + HDOOR + V(0, 0, .9), 4.2, 0, .1, 3.0, .88), close(H + HDOOR + V(0, 0, .9), 3.9, 0, .1, 3.05, .88)), "gold")
def he_knows(m, t, u):
    actor(m, t, SUIT, H + HDOOR + V(0, 0, .9), 0, expr="squint", turn=.25, bank=.15)

# 20. The studio: a huge SUBSCRIBE button. YOU hits it, it goes in, confetti.
@F.shot(W("Hit"), (view(S + V(0, 3.0, 0), 10, 0, .5), view(S + V(0, 3.0, 0), 9.2, 0, .5)), "noon")
def subscribe_hit(m, t, u):
    press = ease(W("subscribe") - .05, W("subscribe") + .2, t)
    subscribe(m, t, S + V(0, 4.0, 0), press, 1.6)
    k = ease(W("subscribe") - .3, W("subscribe"), t)
    rest, hit = S + V(.5, 1.4, .6), S + V(.6, 3.5, .35)
    you(m, t, S + V(0, 0, .7), 0, expr="determined", lean=.2 * k, grab=(None, lerp(rest, hit, k)))
    if t > W("subscribe") + .15: confetti(m, t, S + V(0, 4.0, 1.5), W("subscribe") + .15)

# 21. YOU beside the button, waves: HOLA, then CIAO, the bubbles pop on "any" and "language".
@F.shot(W("Say"), (view(S + V(.3, 2.7, 0), 9.0, 0, .5), view(S + V(.3, 2.7, 0), 8.6, 0, .5)), "noon")
def say(m, t, u):
    subscribe(m, t, S + V(2.0, 3.0, 0), 1., .9)
    you(m, t, S + V(-2.4, 0, .7), .2, expr="smile", hands=((-.55, 2.3, .2), (.55, 2.7 + .5 * sin(t * 9), .6)))
    bubble(m, S + V(-2.6, 4.3, 0), "HOLA", .55, "", tail=-1, k=ease(W("any"), W("any") + .18, t))
    bubble(m, S + V(.8, 4.6, 0), "CIAO", .55, "", tail=1, k=ease(W("language", 2), W("language", 2) + .18, t))

# 22. Close on YOU: a warm smile, a hand on the heart.
@F.shot(W("I'll"), (close(S, 4.0, 0, .1, 2.6, .88), close(S, 3.6, 0, .1, 2.65, .88)), "noon")
def heart(m, t, u):
    you(m, t, S, 0, expr="smile", nod=.1, hands=((-.28, 1.9, .5), (.45, 1.25, .25)))

scene = F.scene(world)
