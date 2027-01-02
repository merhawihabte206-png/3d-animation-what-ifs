import sys; sys.path.insert(0, "stories")
from tudor import *
import random
F = TFilm("19-zero")
A, WN, K, CO = V(0, 0, 0), V(100, 0, 0), V(200, 0, 0), V(300, 0, 0)    # autumn garden, winter garden with palace, Henry's room, corridor
PAL = WN + V(0, 0, -17)                                                # palace front in the winter garden
LIT = PAL + V(8.8, 4.0, .1)                                            # the one lit window
BED, STOOL, KNEEL, HAND = K + V(6, 0, -2.6), K + V(9.4, 0, -2.6), K + V(4.0, 0, -2.4), K + V(5.5, 1.45, -2.1)
FIRE, ANNE, TABLE = K + V(-7, 0, -4.2), K + V(-.4, 0, -3.2), K + V(3.4, 0, 1.0)
def world(m): garden_of_king(m, A); garden_of_king(m, WN, winter=True); kings_room(m, K); corridor(m, CO); box(m, CO + V(0, 2.2, -2.8), (2.4, 4.4, .3), WOOD)
def leaves(m, t, c, n=30):
    """Orange autumn leaves falling slowly over the garden."""
    r = random.Random(7)
    for i in range(n):
        x, z, y0 = r.uniform(-6, 5), r.uniform(-1, 5), r.uniform(0, 7)
        ball(m, c + V(x + .5 * sin(t * 1.3 + i), (y0 - t * .9) % 7, z), (.16, .05, .12), "#e0742a" if i % 2 else "#c8541c", rot(t * 2 + i), .006, 8, 5)
def bed_props(m, t):
    """Things in Henry's room that stay put: fire, bed cover, the crown on its cushion."""
    fireplace(m, t, FIRE, lit=True)
    box(m, BED + V(0, 1.5, .5), (2.6, .4, 1.6), "#5a2a3a")
    box(m, STOOL + V(0, .45, 0), (.9, .9, .7), "#4d3a5a"); cushion(m, STOOL + V(0, .9, 0)); crown_prop(m, STOOL + V(0, 1.42, 0), .72)
def henry(m, t, expr="sad", cough=0., **kw):
    """Henry sitting up in bed, nightcap and nightshirt, no crown. cough 0..1."""
    c = cough * max(0., sin(t * 11)) ** 6
    kw.setdefault("nod", .12 + .15 * c)
    if "grab" not in kw: kw.setdefault("hands", ((-.5, 1.7, .3), (.35, 2.0 + .15 * c, .3)))
    return actor(m, t, HENRY, BED, 0, seat=1.4, drop=("crown", "kingcoat"), wear=("nightcap", "nightshirt"), expr=expr, **kw)
def denny(m, t):
    """DENNY walks to the bed from the front, then kneels on the cushion and holds Henry's hand."""
    if t < F.w("One") + .9:
        return go(m, t, DENNY, K + V(-.5, 0, 2.8), KNEEL, F.w("One"), F.w("One") + .9, expr="sad")
    return actor(m, t, DENNY, KNEEL, .1, expr="sad", lean=.75, turn=.7, grab=(KNEEL + V(.4, 1.3, .5), HAND))
def glow(m):
    """The one lit window of the palace: warm, bright, bigger than the others."""
    box(m, LIT, (1.7, 2.4, .08), "#fff0a0"); box(m, LIT + V(0, 0, .04), (1.3, 1.9, .06), "#ffe070")
def guards(m, t):
    guard(m, t, CO + V(-2.2, 0, -1.2), .2, 0, expr="sad")
    guard(m, t, CO + V(2.2, 0, -1.2), -.2, 1, expr="sad", pole=False, hands=((-.5, 1.3, .1), (.25, 2.3, .4)))

# 1. Autumn: the garden, leaves falling, empty bench.
@F.shot(0, (view(A + V(-3.2, 1.7, -2.0), 8.2, 8, .6), view(A + V(-3.2, 1.7, -2.0), 7.2, 6, .6)), "dusk")
def autumn(m, t, u):
    leaves(m, t, A)
    actor(m, t, YOU, A + V(-3.2, 0, -2.45), 0, seat=.98, wear=("ruff",), expr="surprised", turn=.2 * sin(t * 1.5), hands=((-.45, 1.5, .6), (.25 + .15 * sin(t * 7), 1.9 + .2 * sin(t * 7), .5)))
# 2. Winter: the same camera, snow.
@F.shot(F.w("Winter"), (view(WN + V(-3.2, 1.7, -2.0), 8.2, 8, .6), view(WN + V(-3.2, 1.7, -2.0), 7.2, 6, .6)), "grey")
def winter(m, t, u):
    snow(m, t, WN + V(0, 4, 0))
    b = actor(m, t, YOU, WN + V(-3.2, 0, -2.45), 0, seat=.98, wear=("ruff",), expr="sad", bob=.015 * sin(t * 30), turn=.1 * sin(t * 2), hands=((-.5, 1.4, .5), (.5, 1.4, .5)))
    for i in range(5): ball(m, b.head + V(.25 * sin(i * 2.1), .22 + .05 * (i % 2), .1 * cos(i)), .09, "#ffffff", eye3, 0, 6, 5)
# 3. The king gets sicker: smaller in his bed, pale, coughing.
@F.shot(F.w("The"), (view(BED + V(0, 1.4, 0), 13, 6, .6), view(BED + V(0, 1.4, 0), 12, 4, .6)), "candle")
def sick(m, t, u):
    bed_props(m, t); henry(m, t, expr="sad", cough=1.)
# 4. Everybody can see it: courtiers at the foot of the bed, hats in hand. Anne, small, in the dark corner.
@F.shot(F.w("and"), (view(K + V(5.5, 1.8, 0), 11, 4, .6), view(K + V(5.5, 1.6, .2), 10, 2, .6)), "candle")
def everybody(m, t, u):
    bed_props(m, t); henry(m, t, expr="sad", cough=.6)
    actor(m, t, CLEVES, ANNE, .6, s=.8, nod=.5, expr="neutral", talk=False, hands=((-.3, 1.3, .3), (.3, 1.3, .35)))
    for i, (x, z) in enumerate(((2.6, 1.6), (4.9, .9), (7.8, 1.2), (10.0, 1.9))):
        actor(m, t, COURT[i], K + V(x, 0, z), 0, expr="surprised", hands=((-.45, 1.3, .3), (.45, 1.3, .3)), turn=.5 * sin(t * .9 + i), id=f"c{i}")
# 5. Nobody's allowed to say it: one opens the mouth, the next puts a hand over it.
@F.shot(F.w("And", 2), (close(K + V(6.2, 0, 1.0), 5.2, -6, .1, 2.45, 1.0), close(K + V(6.2, 0, 1.0), 4.4, -6, .1, 2.45, 1.0)), "candle")
def hush(m, t, u):
    actor(m, t, COURT[0], K + V(4.0, 0, 1.6), .2, expr="neutral", hands=((-.45, 1.3, .3), (.45, 1.3, .3)), turn=.4, id="h0")
    actor(m, t, COURT[1], K + V(5.6, 0, .9), -.1, expr="surprised", hands=((-.45, 1.3, .3), (.45, 1.3, .3)), turn=-.2, id="h1")
    actor(m, t, COURT[2], K + V(6.9, 0, .7), -.25, expr="determined", grab=(K + V(6.1, 2.4, 1.1), K + V(7.4, 1.45, .6)), turn=-.3, id="h2")
# 6. Three days, two days: the big candle almost burned down, Henry turns to the crown on its cushion.
@F.shot(F.w("Three"), (view(K + V(1.6, 1.6, -.6), 8.6, 10, .5), view(BED + V(1.6, 1.8, 0), 8.2, 6, .5)), "candle")
def days_left(m, t, u):
    k = ease(F.w("Two") - .2, F.w("Two") + .3, t)
    bed_props(m, t); candle(m, t, K + V(1.6, 0, -.6), .3, 2.2)
    henry(m, t, expr="sad", turn=.7 * k, nod=.1)
# 7. One man finally tells him: Denny comes to the bed, kneels, takes his hand.
@F.shot(F.w("One"), (view(K + V(5.2, 1.6, -2.3), 7.6, 4, .5), view(K + V(5.2, 1.6, -2.3), 6.8, 2, .5)), "candle")
def tells(m, t, u):
    bed_props(m, t); henry(m, t, expr="sad", grab=(BED + V(-.6, 1.45, .9), HAND)); denny(m, t)
F.tag(F.w("One"), F.w("truth"), "SIR ANTHONY DENNY")
# 8. The truth: Henry understands, nods slowly, calm.
@F.shot(F.w("the", 2), (close(BED, 4.4, -8, .1, 2.5, 1.0), close(BED, 3.8, -6, .1, 2.45, 1.0)), "candle")
def truth(m, t, u):
    bed_props(m, t); henry(m, t, expr="neutral", nod=.14 * sin(t * 2.2), grab=(BED + V(-.6, 1.45, .9), HAND)); denny(m, t)
# 9. Hold: Denny's sad face, the hands on the cover.
@F.shot(F.w("One", 2), (close(KNEEL, 4.6, 8, .1, 1.9, 1.0), close(KNEEL, 4.0, 8, .1, 1.9, 1.0)), "candle")
def hold(m, t, u):
    bed_props(m, t); henry(m, t, expr="neutral", grab=(BED + V(-.6, 1.45, .9), HAND)); denny(m, t)
# 10. January: the palace in the snow, one lit window, slow push.
@F.shot(F.w("January"), (view(WN + V(0, 4.6, -13), 22, 0, .4), view(LIT, 13, 0, .3)), "moon")
def palace_snow(m, t, u):
    snow(m, t, WN + V(0, 4, 0)); glow(m)
F.stamp(F.w("January"), F.w("Zero"), "28 JANUARY 1547", "#ffffff", (.5, .14), .75)
# 11. Zero: the window light goes out. Silence, snow, long slow push.
@F.shot(F.w("Zero"), (view(LIT, 13, 0, .3), view(LIT, 10.5, 0, .3)), "moon")
def light_out(m, t, u):
    snow(m, t, WN + V(0, 4, 0))
    if t < F.w("Zero") + .3: glow(m)
# 12. They kept it secret: two guards at the door, one finger on the lips; Rizzly and a lord whisper.
@F.shot(F.w("They"), (view(CO + V(1, 2.4, -1), 12.5, 8, .5), view(CO + V(.4, 2.3, -1.2), 11, 6, .5)), "candle")
def secret(m, t, u):
    guards(m, t)
    actor(m, t, RIZZLY, CO + V(3.4, 0, 1.8), .5, expr="smile", lean=.28, talk=False, hands=((-.3, 1.6, .6), (.35, 2.0, .6)), turn=-.3)
    actor(m, t, COURT[0], CO + V(4.8, 0, 1.0), -.6, expr="neutral", lean=.28, talk=False, hands=((-.4, 1.4, .4), (.4, 1.4, .4)), turn=.3, id="lord")
# 13. The story goes: a cook with a tray of roast, a trumpet player, walk past the guards.
@F.shot(F.w("The", 3), (view(CO + V(-2, 2.3, -1), 12, 6, .5), view(CO + V(-1, 2.2, -1.2), 10, 4, .5)), "candle")  # the cook's tray in front, the guards beyond
def walk(m, t, u):
    guards(m, t)
    cook = go(m, t, COOK, CO + V(-6.4, 0, 1.3), CO + V(0, 0, -.9), F.w("The", 3), F.w("they", 2), expr="sad", hands=((-.6, 1.4, .8), (.6, 1.4, .8)))
    tray = (cook.hand[-1] + cook.hand[1]) * .5
    box(m, tray, (1.3, .08, .9), "#b9813f"); roast(m, tray + V(0, .06, 0), .55)
    tr = go(m, t, COURT[2], CO + V(-5.6, 0, 2.4), CO + V(-.8, 0, .4), F.w("The", 3) + .25, F.w("they", 2), expr="sad", hands=((-.4, 1.4, .3), (.45, 1.6, .4)), id="trumpet")
    h = tr.hand[1]; tube(m, [h, h + V(.6, .25, .1), h + V(1.1, .5, .2)], [.03, .05, .14], "#e2b13c", .012)
# 14. In the quiet room the tray is put down next to the closed bed. YOU looks at the camera, unsure.
@F.shot(F.w("they", 2), (view(K + V(2.4, 1.6, 1.8), 9.4, 8, .5), view(K + V(2.4, 1.6, 1.4), 8.4, 6, .5)), "candle")
def tray_down(m, t, u):
    bed_props(m, t)
    box(m, TABLE + V(0, .5, 0), (1.2, 1.0, 1.0), "#8a5630"); box(m, TABLE + V(0, 1.02, 0), (1.3, .08, .9), "#b9813f"); roast(m, TABLE + V(0, 1.08, 0), .55)
    actor(m, t, COOK, K + V(2.5, 0, 2.2), -.3, expr="neutral", lean=.3, hands=((-.45, 1.3, .9), (.45, 1.3, .9)))
    actor(m, t, YOU, K + V(.6, 0, 2.8), 0, wear=("ruff",), expr="neutral", turn=.1, hands=((-.5, 1.6, .3), (.5, 1.6, .3)))

F.cue(F.w("One"), "step"); F.cue(F.w("Zero"), "click"); F.cue(F.w("The", 3), "step"); F.cue(F.w("they", 2), "clang")
F.days((0, 168), (1.2, 90), (2.4, 20), (8.0, 3), (9.2, 3), (9.35, 2), (12.7, 2), (12.85, 1), (17.2, 1), (17.3, 0), (99, 0))
scene = F.scene(world)
