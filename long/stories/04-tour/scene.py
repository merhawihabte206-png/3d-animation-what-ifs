import sys; sys.path.insert(0, "stories")
from tudor import *
F = TFilm("04-tour")
K, C, T = V(0, 0, 0), V(100, 0, 0), V(200, 0, 0)          # palace kitchen, corridor with red crosses, group toilet
F.days((0, 335), (.5, 335), (1.2, 334), (99, 334))
def world(m): palace_kitchen(m, K); corridor(m, C, 9); toilets(m, T)
def clamp(x): return min(1., max(0., x))
def you(m, t, at, yaw=0, **kw): return actor(m, t, YOU, at, yaw, wear=("ruff",), **kw)
def flag(m, b):
    h = b.hand[1]; rod(m, h, h + up * 1.3, .035, "#6b4326"); box(m, h + up * 1.05 + V(.38, 0, 0), (.75, .5, .04), "#e8483f")
def fire(m, t): fireplace(m, t, K + V(-5, 0, -3.4)); fireplace(m, t, K + V(5, 0, -3.4))
def cooks(m, t, toss=False):
    for i, x in enumerate((-3.6, 0, 3.6)):
        k = sin(t * 22 + i * 2.1)
        hs = ((-.6, 1.7 + .3 * k, .6), (.6, 1.7 - .3 * k, .6)) if not toss else ((-.7, 2.3, .3), (.6, 2.2 + .9 * abs(sin(t * 6 + i)), .5))
        actor(m, t, COOK, K + V(x, 0, -1.3), 0, hands=hs, expr="determined", id=f"cook{i}")
def belt(m, t, speed):
    for i in range(8):
        v = (t * speed / 11 + i / 8) % 1; pie(m, K + V(-5.5 + 11 * v, 1.9 + 1.3 * sin(pi * v), .3), .8)
WALK = ((COURT[0], -7.0), (COURT[1], -5.7), (YOU, -4.4), (COURT[2], -3.1))
def line_up(m, t):
    """Somers' tour group: three courtiers and YOU walk in a line, then stand."""
    for spec, x in WALK: go(m, t, spec, C + V(x, 0, .6), C + V(x + 1.5, 0, .6), 0, .85, expr="smile", **(dict(wear=("ruff",)) if spec is YOU else {}))
def guide(m, t, hands=((-1.35, 2.35, .2), (1.35, 2.35, .2)), bob=0.):
    b = actor(m, t, SOMERS, C + V(3.3, 0, .6), 0, hands=hands, expr="smile", bob=bob); flag(m, b); return b
def row(m, t, wave=False, cols=("#1793a5", "#8d1f38", "#1f8a55", "#e07f9f", "#6a5aa8")):
    """Five courtiers on the group toilet: reading (books) or waving in sync."""
    for i in range(5):
        hs = ((-.45, 1.45, .3), (.85, 2.5 + .9 * sin(t * 9), .3)) if wave else ((-.35, 1.45, .55), (.35, 1.45, .55))
        b = actor(m, t, COURT[i], toilet_spot(i, T), 0, seat=1.1, hands=hs, expr="smile" if wave else "neutral", turn=0 if wave else .4 * sin(t * 1.7 + i * 1.3), id=f"row{i}")
        if not wave: book(m, (b.hand[-1] + b.hand[1]) / 2 + V(0, .05, .1), eye3, .45, cols[i])

# 1. Somers the jester leads the tour
@F.shot(0, (view(C + V(-.6, 2.5, 0), 13.5, 0, .45), view(C + V(-.2, 2.5, 0), 12.5, 0, .45)), "gold")
def tour_open(m, t, u):
    line_up(m, t); guide(m, t, bob=.06 * abs(sin(t * 6)))
F.tag(F.w("Day"), F.w("Palace"), "SOMERS THE JESTER")
# 2. PALACE TOUR! Somers hops, flag up
@F.shot(F.w("Palace"), (view(C + V(.8, 2.4, 0), 10.5, 0, .45), view(C + V(.8, 2.4, 0), 9.6, 0, .45)), "gold")
def palace_tour(m, t, u):
    line_up(m, t); guide(m, t, hands=((-1.35, 2.35, .2), (.9, 3.2, .2)), bob=.35 * abs(sin(t * 9)))
F.stamp(F.w("Palace"), F.w("This"), "PALACE TOUR!", "#ffd21f", (.5, .13), 1.)
# 3. This kitchen: cooks work like crazy, YOU comes in amazed
@F.shot(F.w("This"), (view(K + V(0, 2.6, 0), 14, 0, .5), view(K + V(0, 2.6, 0), 13, 0, .5)), "gold")
def kitchen_in(m, t, u):
    fire(m, t); cooks(m, t)
    go(m, t, YOU, K + V(8.5, 0, 1.6), K + V(3.6, 0, 1.6), F.w("This"), F.w("about"), wear=("ruff",), yaw=-.6, expr="surprised", hands=((-.5, 2.0, .5), (.5, 2.6, .3)))
# 4. About 450 people: pies fly along the table like a belt, cooks toss them
@F.shot(F.w("about"), (view(K + V(0, 2.6, 0), 12, 0, .45), view(K + V(0, 2.5, 0), 11, 0, .45)), "gold")
def pies_belt(m, t, u):
    fire(m, t); cooks(m, t, toss=True); belt(m, t, 1.6)
    you(m, t, K + V(3.6, 0, 1.6), -.6, expr="surprised", hands=((-.5, 2.0, .5), (.5, 2.6, .3)))
F.stamp(F.w("four"), F.w("twice"), "450 PEOPLE", "#ffd21f", (.8, .2), .8)
# 5. Twice as fast: YOU catches a pie; SECRET ANNE takes a goblet, calm
@F.shot(F.w("twice"), (view(K + V(0, 2.5, 0), 12, 0, .45), view(K + V(0, 2.5, 0), 11, 0, .45)), "gold")
def pies_catch(m, t, u):
    fire(m, t); cooks(m, t, toss=True); belt(m, t, 2.6)
    c = clamp((t - F.w("twice") - .35) / .35); st = clamp((t - F.w("twice") - .3) / .3)
    b = you(m, t, K + V(3.6, 0, 1.6), -.6, expr="surprised", hands=((-.6, 2.0, .3), (.6, 2.0, .3)), lean=-.22 * st)
    held = (b.hand[-1] + b.hand[1]) / 2; p = lerp(K + V(4.1, 2.9, -.8), held, c) + up * 1.2 * sin(pi * c)
    if c < 1: pie(m, p, .9)
    else: pie(m, held + up * .1, .9)
    hand = K + V(-4.9, 1.5, -1.0); g = clamp((t - F.w("twice") - .3) / .8)
    goblet(m, lerp(K + V(-4.9, 1.35, -.9), hand - up * .25, g), .8)
    actor(m, t, CLEVES, K + V(-5.3, 0, -2.3), .15, expr="neutral", hands=((-.45, 1.5, .3), None), grab=(None, tuple(hand)), id="anne")
# 6. Quick walk past the red crosses, curious
@F.shot(F.w("This", 2), (view(C + V(0, 2.5, 0), 12.5, 25, .45), view(C + V(0, 2.5, 0), 11.5, 25, .45)), "gold")
def hallway_walk(m, t, u):
    go(m, t, YOU, C + V(-1.6, 0, .6), C + V(.9, 0, .6), F.w("This", 2), F.w("so"), wear=("ruff",), expr="neutral", turn=.45 * sin(t * 2.5), nod=-.3)
# 7. Pointing at a cross, then it sinks in: peeing
@F.shot(F.w("so"), (close(C + V(-.6, 0, .6), 4.6, -10, .15, 2.62, .88), close(C + V(-.6, 0, .9), 4.0, -10, .15, 2.62, .88)), "gold")
def peeing_point(m, t, u):
    k = clamp((t - F.w("peeing") + .15) / .5)
    you(m, t, C + V(-.6, 0, .6 + .5 * k), -.05, expr="neutral" if t < F.w("peeing") else "surprised",
        hands=((-.5, 1.7 + .5 * k, .4), (.55 - .15 * k, 3.05 - 1.0 * k, .95 - .6 * k)), nod=.55 * k, lean=-.12 * k, turn=.2 * k)
# 8. A courtier whistles at the far cross, facing the wall; YOU and Somers look away, eyes covered
@F.shot(F.w("It"), (view(C + V(1.6, 2.6, 0), 13, -2, .45), view(C + V(1.6, 2.6, 0), 12, -2, .45)), "gold")
def whistler(m, t, u):
    actor(m, t, COURT[3], C + V(8.4, 0, -1.6), pi, expr="smile", hands=((-.5, 1.4, .3), (.5, 1.5, .3)), bob=.04 * sin(t * 7))
    notes(m, t, C + V(8.4, 3.3, -1.6), 4, 1.2, 2.0)
    eyes = ((-.25, 2.9, .65), (.25, 2.9, .65))
    actor(m, t, SOMERS, C + V(-3.9, 0, .9), -.4, expr="squint", hands=eyes, turn=-.7)
    you(m, t, C + V(-1.4, 0, .6), -.4, expr="squint", hands=eyes, turn=-.7)
# 9. Wide: the group toilet, five courtiers reading and chatting
@F.shot(F.w("And", 2), (view(T + V(0, 2.5, 0), 16, 0, .5), view(T + V(0, 2.5, 0), 15, 0, .5)), "gold")
def group_toilet(m, t, u):
    row(m, t)
# 10. Push in on YOU in front of the row; one eye twitches (merged with the close-up)
@F.shot(F.w("Group", 2), (close(T + V(-1.3, 0, 1.6), 6.4, 0, .15, 2.6, .88), close(T + V(-1.3, 0, 1.6), 5.2, 0, .15, 2.6, .88)), "gold")
def group_push(m, t, u):
    row(m, t); you(m, t, T + V(-1.3, 0, 1.6), -.05, expr="squint" if t > F.w("Toilet", 2) else "neutral", hands=((-.5, 1.8, .4), (.5, 1.8, .4)))
F.cue(F.w("Toilet", 2), "thump")
# 12. Everybody waves; SECRET ANNE waves from the last seat; YOU waves back, small
@F.shot(F.w("Everybody"), (view(T + V(0, 2.5, 0), 16, 0, .5), view(T + V(0, 2.5, 0), 15, 0, .5)), "gold")
def everybody_waves(m, t, u):
    row(m, t, wave=True)
    actor(m, t, CLEVES, toilet_spot(6, T), 0, seat=1.1, expr="smile", hands=((-.45, 1.45, .3), (.85, 2.5 + .9 * sin(t * 9), .3)), id="anne")
    you(m, t, T + V(-1.3, 0, 1.6), -.05, expr="smile", hands=((-.5, 1.8, .4), (.5, 2.6 + .6 * sin(t * 9), .4)))
# 13. Okay: YOU runs along the corridor hugging the chest, looking back
@F.shot(F.w("Okay"), (view(C + V(-1, 2.3, 0), 12, 12, .5), view(C + V(0, 2.3, 0), 11, 12, .5)), "gold")
def run_letter(m, t, u):
    t0, t1 = F.w("Okay"), F.w("Before"); k = clamp((t - t0) / (t1 - t0)); x = -4.5 + 6 * k
    go(m, t, YOU, C + V(-4.5, 0, .6), C + V(1.5, 0, .6), t0, t1, run=True, wear=("ruff",), expr="surprised", turn=-.7, hands=((-.35, 1.55, .75), (.35, 1.55, .75)))
    chest(m, C + V(x + .7, 1.2, .6), 0, pi / 2, .9)
# 14. Before: Henry turns the corner behind YOU, calling; YOU speeds up; on "you" they freeze and look
@F.shot(F.w("Before"), (view(C + V(-2.5, 2.4, 0), 14, 8, .45), view(C + V(-1.5, 2.4, 0), 12.5, 8, .45)), "gold")
def henry_calls(m, t, u):
    fz = F.w("you"); k = clamp((t - fz + .1) / .25)
    go(m, t, HENRY, C + V(-11, 0, .6), C + V(-6, 0, .6), F.w("Before"), fz, yaw=.35, expr="smile", hands=((-1.2, 2.3, .3), (1.2, 2.3, .3)), turn=.6 * k)
    go(m, t, YOU, C + V(1.8, 0, .6), C + V(4.0, 0, .6), F.w("Before"), fz, run=True, wear=("ruff",), expr="surprised", turn=-.8 * k - .2 * (1 - k), hands=((-.5, 1.8, .5), (.5, 1.8, .5)))
F.cue(F.w("Palace"), "chime")
F.cue(F.w("about"), "whoosh"); F.cue(F.w("twice"), "whoosh"); F.cue(F.w("twice") + .6, "thump")
F.cue(F.w("peeing"), "clang"); F.cue(F.w("It"), "tap"); F.cue(F.w("Everybody"), "cheer")
F.cue(F.w("Okay"), "whoosh"); F.cue(F.w("you"), "crack")
scene = F.scene(world)
