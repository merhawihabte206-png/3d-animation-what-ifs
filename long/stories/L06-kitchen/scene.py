import sys; sys.path.insert(0, "stories")
from modern import *
F = MFilm("L06-kitchen"); O = V(0, 0, 0)
YS = O + V(1.5, 0, -.55)          # YOUR chair at the table
YF = O + V(-3.4, 0, -.35)         # YOU at the counter front (later)
KS = O + V(7, 0, -.55)            # kid's chair at the back table
CS = cook_spot(O)                 # chef behind the counter
GB = [O + V(x, 0, 2.05) for x in (-4.5, -3.6, -2.7)]   # guests on the front-left bench
MS = O + V(4.3, 0, 2.05)          # MUM on the front-right bench
TSOUP = O + V(1.5, 1.35, .35)     # YOUR soup on the table
CAT = O + V(-9.9, 1.9, -1.6)      # the secret cat on the far end of the counter
MSOUP = O + V(4.3, 1.35, 2.4)     # MUM's half-eaten bowl

def world(m):
    restaurant(m, O)
    for x in (-3.6, 4.3): longtable(m, O + V(x, 0, 2.6), 3.2, "#c98b45", 1.35, 1.5); bench(m, O + V(x, 0, 1.85), 0, 2.4, .92)

def walk(m, t, spec, segs, **kw):
    """Walk through segments (t0, t1, a, b); before and after, stand at the ends."""
    s = segs[0]
    for q in segs:
        if t >= q[0]: s = q
    return go(m, t, spec, s[2], s[3], s[0], s[1], **kw)

def toward(p, q): return .5 * (1 if q[0] > p[0] else -1)   # head turn towards point q

# 1. Lunch: the soup lands in front of YOU.
@F.shot(0, (close(YS, 3.9, 12, .1, 2.2, .88), close(YS, 3.4, 8, .1, 2.3, .88)), "gold")
def lunch(m, t, u):
    e = ease(0, .4, t); soup(m, t, TSOUP + V(1.2 * (1 - e), .6 * (1 - e), 0), .75, hot=False); steam(m, t, TSOUP + V(.9, .3, 0), 4, .45)
    b = you(m, t, YS, 0, seat=1.0, expr="smile", grab=(None, V(1.45, 1.5, .45)), nod=.03 * sin(t * 4))
    rod(m, b.hand[1], b.hand[1] + V(.2, .55, -.1), .025, "#c9d1de", .01, 6)

# 2. The whole restaurant: the chef yells, pots jump, everybody ducks.
@F.shot(F.w("There's"), (view(O + V(-2.5, 2.6, 0), 16, 0, .6), view(O + V(-2.5, 2.5, 0), 14, 0, .6)), "gold")
def yelling_room(m, t, u):
    for x, k in ((-5.4, 0), (-4.3, 1.7)): cyl(m, V(x, 1.9 + .3 * abs(sin(t * 9 + k)), -1.7), .3, .35, "#5a5f6e")
    cat(m, t, CAT, 0, "loaf", e="smug", s=.9)
    actor(m, t, CHEF, CS, 0, expr="determined", hands=((-.55, 3.05 + .1 * sin(t * 14), .1), (.55, 3.05 + .1 * sin(t * 14 + 1), .1)))
    you(m, t, YS, 0, seat=1.0, expr="surprised", bob=-.3)
    actor(m, t, KID, KS, 0, seat=1.25, expr="surprised", bob=-.3)
    actor(m, t, MUM, MS, 0, seat=.92, expr="surprised", bob=-.3)
    for spec, p in zip((LADY[0], TEEN[1], BIGGUY), GB): actor(m, t, spec, p, 0, seat=.92, expr="surprised", bob=-.3)

# 3. Close on the chef: "食多碗!"
@F.shot(F.w("yelling"), (close(CS, 5.0, 0, .1, 2.9, .88), close(CS, 4.5, 0, .1, 2.95, .88)), "gold")
def yell(m, t, u):
    b = actor(m, t, CHEF, CS, 0, expr="determined", hands=((-.6, 3.0, .1), (.6, 3.0, .1)), bob=.02 * sin(t * 10))
    bubble(m, b.head + V(-1.1 + .05 * sin(t * 40), -.35, 0), "食多碗!", .42, "zh", tail=1, k=ease(F.w("yelling"), F.w("yelling") + .2, t))
    for a in (-.6, -.3, 0.): whoosh(m, b.head + V(cos(a), sin(a), .1), b.head + V(cos(a), sin(a), .1) * 1.5, .03)

# 4. Three guests hide behind their menus.
@F.shot(F.w("Everybody"), (view(O + V(-3.6, 1.9, 2.05), 6.6, 0, .4), view(O + V(-3.6, 1.9, 2.05), 5.6, 0, .4)), "gold")
def hide(m, t, u):
    for spec, p in zip((LADY[0], TEEN[1], BIGGUY), GB):
        b = actor(m, t, spec, p, 0, seat=.92, expr="surprised", hands=((-.35, 2.1, .55), (.35, 2.1, .55)))
        sheet(m, b.head + V(0, -.6, .5), ("", ""), eye3, .6)

# 5. Close on YOU: calm, listening, sparks begin.
@F.shot(F.w("He's", 2), (close(YS, 3.9, -6, .1, 2.2, .88), close(YS, 3.4, -4, .1, 2.3, .88)), "gold")
def calm(m, t, u):
    b = you(m, t, YS, 0, seat=1.0, expr="smile", grab=(V(1.0, 1.4, .35), V(2.0, 1.4, .35)), nod=.04 * sin(t * 2))
    power(m, t, b, ease(F.w("He's", 2), F.w("He's", 2) + .6, t))
    soup(m, t, TSOUP, .75, hot=False); steam(m, t, TSOUP + V(.9, .3, 0), 4, .45)

# 6. The chef holds up his half-full bowl and points into it, shocked.
@F.shot(F.w("He's", 3), (close(CS, 5.6, 0, .1, 3.2, .88), close(CS, 5.2, 0, .1, 3.25, .88)), "gold")
def bowl_up(m, t, u):
    bowl = V(-5.45, 2.3, -2.3) + V(.03 * sin(t * 30), 0, 0)
    actor(m, t, CHEF, CS, 0, expr="surprised", grab=(V(-5.8, 2.2, -2.3), V(-5.1, 2.2, -2.3)))
    soup(m, t, bowl, .7)

# 7. MUM with her half-eaten bowl, patting her belly.
@F.shot(F.w("she"), (close(MS, 4.0, 0, .1, 2.2, .88), close(MS, 3.5, 0, .1, 2.25, .88)), "gold")
def mum(m, t, u):
    actor(m, t, MUM, MS, 0, seat=.92, expr="smile", hands=((-.1, 1.6, .4), (.25, 1.6 + .04 * sin(t * 9), .5)))
    soup(m, t, MSOUP, .75)

# 8. The chef, worried sick.
@F.shot(F.w("Is"), (close(CS, 5.6, 0, .1, 3.2, .88), close(CS, 5.2, 0, .1, 3.25, .88)), "gold")
def worried(m, t, u):
    actor(m, t, CHEF, CS, 0, expr="sad", hands=((-.38, 2.5, .25), (.38, 2.5, .25)), bob=.02 * sin(t * 4))

# 9. He points; a dumpling box flies over the counter onto MUM's table. YOU walks to the counter.
@F.shot(F.w("Send"), (view(O + V(-1.0, 2.6, 1.0), 14, 0, .6), view(O + V(-.5, 2.5, 1.0), 12, 0, .6)), "gold")
def send(m, t, u):
    fly = sat((t - F.w("Send") - .25) / .9)
    actor(m, t, CHEF, CS, 0, expr="determined", hands=(None, (.8, 2.3, .8)))
    if t < F.w("Send") + .35: you(m, t, YS, 0, seat=1.0, expr="surprised")
    else: walk(m, t, YOU, [(F.w("Send") + .35, F.w("So") - .25, YS, YF)], expr="surprised")
    actor(m, t, MUM, MS, 0, seat=.92, expr="surprised")
    soup(m, t, MSOUP, .75)
    if fly > 0:
        a, b = V(-5.9, 2.6, -2.4), V(4.9, 1.35, 2.45)
        dumplingbox(m, lerp(a, b, fly) + up * 3.4 * fly * (1 - fly), .8, open=fly >= 1)
F.cue(F.w("Send") + .25, "whoosh")

# 10. Two-shot: YOU leans on the counter, talks to the chef.
@F.shot(F.w("So"), (view(V(-4.85, 2.35, -1.2), 8., 0, .45), view(V(-4.85, 2.35, -1.2), 7.2, 0, .45)), "gold")
def two(m, t, u):
    actor(m, t, CHEF, CS, 0, expr="smile")
    you(m, t, YF, 0, expr="smile", grab=(V(-4.3, 1.95, -.95), V(-2.9, 1.95, -.95)), turn=-.3)

# 11. Close on YOU: sparks bright, chest out, finger up.
@F.shot(F.w("in", 3), (close(YF, 4.8, -10, .1, 2.7, .88), close(YF, 4.2, -6, .1, 2.75, .88)), "gold")
def confident(m, t, u):
    b = you(m, t, YF, 0, expr="smile", hands=((-.5, 1.3, .2), (.35, 3.05, .15)), bob=.02 * sin(t * 5))
    power(m, t, b, ease(F.w("in", 3), F.w("in", 3) + .3, t))

# 12. "好味" grows big between them, with the soup bowl under it, hearts.
@F.shot(F.w("that"), (view(V(-4.85, 2.8, -1.2), 8., 0, .45), view(V(-4.85, 2.8, -1.2), 7.2, 0, .45)), "gold")
def bubble_shot(m, t, u):
    actor(m, t, CHEF, CS, 0, expr="surprised")
    you(m, t, YF, 0, expr="smile", grab=(V(-4.3, 1.95, -.95), V(-2.9, 1.95, -.95)))
    soup(m, t, V(-4.85, 1.9, -1.6), .7)
    bubble(m, V(-4.85, 4.0, -1.0), "好味", .7, "zh", tail=1, k=ease(F.w("that"), F.w("that") + .4, t))
    hearts(m, t, V(-4.85, 4.7, -.6), 4)

# 13. Everything stops: the ladle in the air, one drop.
@F.shot(F.w("The", 2), (view(V(-4.9, 2.5, -1.2), 9., 0, .35), view(V(-4.9, 2.5, -1.2), 8.3, 0, .35)), "gold")
def frozen(m, t, u):
    tf = F.w("The", 2)
    hand = V(-5.45, 3.25, -2.4)
    actor(m, tf, CHEF, CS, 0, expr="surprised", grab=(None, hand))
    rod(m, hand, V(-5.1, 3.9, -2.4), .03, "#5a3423", .01, 6)
    ball(m, V(-5.05, 4.0, -2.4), (.22, .15, .18), "#c9d1de", ink=.014, n=12, k=8)
    you(m, tf, YF, 0, expr="smile", grab=(V(-4.3, 1.95, -.95), V(-2.9, 1.95, -.95)))
    soup(m, tf, V(-4.85, 1.9, -1.6), .7)
    dd = max(0, t - (F.w("The", 2) + .7))
    ball(m, V(-5.05, max(2.0, 3.75 - 9 * dd * dd), -2.4), (.06, .09, .05), "#f2a03d", ink=.01, n=8, k=6)

# 14. Wide and still: every head turns to YOU at the same moment. Only the steam moves.
@F.shot(F.w("silent"), (view(O + V(-2.0, 2.5, .6), 17, 0, .6), view(O + V(-2.0, 2.5, .6), 16, 0, .6)), "gold")
def silent(m, t, u):
    ts = F.w("silent"); k = ease(ts, ts + .25, t)
    cat(m, ts, CAT, 0, "loaf", e="smug", s=.9)
    actor(m, ts, CHEF, CS, 0, expr="surprised", turn=k * toward(CS, YF))
    you(m, ts, YF, 0, expr="smile")
    for spec, p in zip((LADY[0], TEEN[1], BIGGUY), GB): actor(m, ts, spec, p, 0, seat=.92, expr="surprised", turn=k * toward(p, YF))
    actor(m, ts, MUM, MS, 0, seat=.92, expr="surprised", turn=k * toward(MS, YF))
    actor(m, ts, KID, KS, 0, seat=1.25, expr="surprised", turn=k * toward(KS, YF))
    soup(m, t, MSOUP, .75)

# 15. The chef alone at the pot, stirring, quiet.
@F.shot(F.w("Eleven"), (view(V(-6.3, 2.2, -2.6), 7.2, 50, .5), view(V(-6.3, 2.2, -2.6), 6.4, 44, .5)), "gold")
def eleven(m, t, u):
    a = t * 3.
    hand = V(-5.9 + .12 * cos(a), 2.45 + .05 * sin(a), -2.3 + .12 * sin(a))
    cyl(m, V(-6.6, 1.9, -1.8), .42, .38, "#5a5f6e")
    rod(m, hand, V(-6.6, 2.3, -1.8), .03, "#5a3423", .01, 6)
    actor(m, t, CHEF, CS, 0, expr="neutral", grab=(None, hand), nod=.1)
F.stamp(F.w("Eleven") + .2, F.w("here"), "11 YEARS", "#ffd21f", (.25, .72), 1.0)

# 16. Nobody says a word: people take their bowls and walk away; the chef looks after them.
@F.shot(F.w("Nobody"), (close(CS, 4.2, 0, .1, 2.9, .88), close(CS, 3.7, 0, .1, 2.95, .88)), "gold")
def nobody(m, t, u):
    t0 = F.w("Nobody")
    bh = ((-.3, 1.6, .5), (.3, 1.6, .5))
    b = walk(m, t, LADY[1], [(t0, t0 + 1.6, V(-12, 0, -.6), V(7, 0, -.6))], hands=bh, expr="neutral")
    soup(m, t, (b.hand[-1] + b.hand[1]) / 2 - up * .3, .55, hot=False)
    b = walk(m, t, STAFF[0], [(t0 + .5, t0 + 2.1, V(-12, 0, -.6), V(7, 0, -.6))], hands=bh, expr="neutral")
    soup(m, t, (b.hand[-1] + b.hand[1]) / 2 - up * .3, .55, hot=False)
    actor(m, t, CHEF, CS, 0, expr="sad", nod=.35)

# 17. Close on the chef: eyes wet, hand on heart.
@F.shot(F.w("in", 4), (close(CS, 5.4, 0, .1, 3.1, .88), close(CS, 5.0, 0, .1, 3.15, .88)), "gold")
def wet(m, t, u):
    b = actor(m, t, CHEF, CS, 0, expr="sad", hands=((-.2, 1.9, .35), (.5, 1.4, .1)))
    for s_ in (-1, 1):
        v = ((t - F.w("in", 4)) * 1.1 + .5 * (s_ > 0)) % 1
        ball(m, b.head + V(.2 * s_, .35 - .6 * v, .7), .06, "#7fd4ff", ink=.012, n=8, k=6)

# 18. He runs round the counter and hugs YOU; YOU's feet leave the floor.
@F.shot(F.w("He"), (view(V(-2.9, 2.5, -.35), 5.1, 0, .5), view(V(-2.9, 2.5, -.35), 4.5, 0, .5)), "gold")
def hug(m, t, u):
    t0 = F.w("He")
    lift = .6 * ease(t0 + .8, t0 + 1.2, t)
    you(m, t, YF + up * lift, .5, expr="smile", grab=((-1.9, 1.6 + lift, -.3), (-1.9, 1.3 + lift, .2)))
    walk(m, t, CHEF, [(t0, t0 + .45, CS, V(-1.4, 0, -2.9)), (t0 + .45, t0 + .85, V(-1.4, 0, -2.9), V(-2.3, 0, -.35))], run=True, yaw=-.5, expr="smile",
         grab=((-3.8, 1.6 + lift, -.3), (-3.8, 1.3 + lift, .2)))
    hearts(m, t, V(-2.9, 3.0 + lift, -.35), 4)

# 19. YOU under a tower of 19 boxes; the chef puts one more on top.
@F.shot(F.w("You", 4), (view(V(-3.6, 2.4, .4), 8.5, -26, .5), view(V(-3.6, 2.4, .4), 7.6, -22, .5)), "gold")
def tower(m, t, u):
    boxstack(m, V(-3.4, 0, .7), 19, .6, 3, t)
    you(m, t, V(-5.3, 0, .05), 0, expr="surprised", grab=(V(-4.35, 1.6, .7), V(-4.35, 1.1, .7)), bob=.03 * sin(t * 6))
    e = ease(F.w("boxes"), F.w("boxes") + .5, t)
    hold, top = V(-1.6, 3.4, .9), V(-3.4, 3.0, .7)
    p = lerp(hold, top, e)
    actor(m, t, CHEF, V(-1.1, 0, .9), 0, expr="smile", grab=(p + V(-.3, .1, .1), p + V(.3, .1, .1)))
    dumplingbox(m, p - up * .3, .6)
F.stamp(F.w("nineteen") + .2, F.w("boxes") + 1.0, "19 BOXES", "#ffd21f", (.25, .2), .9)

F.clock((0, 19, "HOUR"), (F.w("He"), 18, "HOUR"), (99, 18, "HOUR"))
scene = F.scene(world)
