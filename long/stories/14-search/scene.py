import sys; sys.path.insert(0, "stories")
from tudor import *
from math import atan2
F = TFilm("14-search")
B, K = V(100, 0, 0), V(200, 0, 0)                      # YOUR bedroom, the king's room
def world(m): bedroom(m, B); kings_room(m, K)
def fire_b(m, t): fireplace(m, t, B + V(9, 0, -4.2))
def fire_k(m, t): fireplace(m, t, K + V(-7, 0, -4.2))
def win(a, b, t): return min(1., max(0., (t - a) / (b - a)))
def crate(m, p, yaw=0., s=.6, open=0.):
    """The box of letters (a chest), centre of its bottom at p. Not cached, so it draws every frame."""
    p, R = V(*p), rot(yaw); q = lambda x, y, z: p + R @ (V(x, y, z) * s)
    box(m, q(0, .36, 0), (1.7 * s, .72 * s, 1.1 * s), "#8a4a26", R, .03); m.box(q(0, .725, 0), (1.5 * s, .02, .9 * s), C("#3a1f14"), 0, R)
    for x in (-.62, .62): box(m, q(x, .36, 0), (.14 * s, .76 * s, 1.14 * s), GOLD, R, .012)
    L = R @ tilt(-1.9 * open); h = q(0, .74, -.53); box(m, h + L @ V(0, .11 * s, .53 * s), (1.76 * s, .22 * s, 1.14 * s), "#a35c30", L, .03); box(m, h + L @ V(0, .02 * s, 1.1 * s), (.26 * s, .3 * s, .08 * s), GOLD, L, .014)
def hold(m, t, feet, yaw=0., front=.62, lift=1.1, expr="surprised", finger=False, **kw):
    """YOU in both arms with the box: chest bottom `lift` above his feet, `front` ahead of him."""
    R = rot(yaw); p = V(*feet) + R @ V(0, 0, front) + up * lift
    if finger:
        kw.setdefault("grab", (p + R @ V(-.56, .28, 0), None)); kw.setdefault("hands", (None, (.45, 3.3, .3)))
    g = kw.pop("grab", (p + R @ V(-.56, .28, 0), p + R @ V(.56, .28, 0)))
    b = actor(m, t, YOU, feet, yaw, wear=("ruff",), expr=expr, grab=g, **kw); crate(m, p, yaw); return b
def rz(m, t, at, yaw=0, **kw): return actor(m, t, RIZZLY, at, yaw, **kw)

# 1. And guess who's at the door. Two knocks on the door.
@F.shot(0, (view(B + V(1.5, 2.3, -1.2), 12, 10, .4), view(B + V(1.5, 2.3, -1.2), 10.8, 10, .4)), "candle")
def knock(m, t, u):
    fire_b(m, t); hold(m, t, B + V(1., 0, .4), .35, expr="surprised")
    amp = sum(win(t0, t0 + .12, t) * (1 - win(t0 + .12, t0 + .5, t)) for t0 in (F.w("guess") + .05, F.w("door") + .05))
    shake = .07 * amp * sin(t * 60)
    box(m, B + V(5.4 + shake, 2.0, -4.3), (2.3, 4., .14), WOOD, roll(.03 * amp * sin(t * 60)))
    [box(m, B + V(5.4 + shake, y, -4.2), (2.3, .16, .06), "#39405e", roll(.03 * amp * sin(t * 60)), .01) for y in (1., 3.)]
    for t0 in (F.w("guess") + .05, F.w("door") + .05): stars(m, t, B + V(5.4, 2.6, -3.7), n=6, r=.8, t0=t0, dur=.45)
# 2. The#2 king's enforcer: low camera, RIZZLY in the doorway, two guards behind him.
@F.shot(F.w("The", 2), (view(B + V(4.6, 2.3, -2.6), 7.2, 20, -1.2), view(B + V(4.6, 2.3, -2.6), 6.3, 20, -1.3)), "candle")
def enforcer(m, t, u):
    fire_b(m, t); rz(m, t, B + V(5.4, 0, -2.6), 0, expr="determined", nod=-.15, hands=((-.45, 1.3, .2), (.45, 1.3, .2)))
    guard(m, t, B + V(3.4, 0, -3.6), .15, 0, expr="determined"); guard(m, t, B + V(7.4, 0, -3.6), -.15, 1)
    hold(m, t, B + V(1., 0, .4), .35, expr="surprised")
# 3. His name is spelled like THIS: a long board, too wide at THIS.
@F.shot(F.w("His"), (view(B + V(1.6, 2.6, -1.6), 11.5, 8, .3), view(B + V(1.6, 2.6, -1.6), 10.5, 8, .3)), "candle")
def his_name(m, t, u):
    fire_b(m, t); k = ease(F.w("THIS") - .05, F.w("THIS") + .35, t); c = B + V(5.4, 3.9 + .05 * k * sin(t * 14), -2.7)
    rz(m, t, B + V(5.4, 0, -3.1), 0, expr="determined" if k < .5 else "squint", grab=(c + V(-1.4 - .2 * k, 0, .35), c + V(1.4 + .2 * k, 0, .35)))
    board(m, c, "WRIOTHESLEY", .5 + .15 * k)
    hold(m, t, B + V(1., 0, .4), .35, expr="surprised")
# 4. You (say it Rizzly): YOU reads the board with a finger; a RIZZLY board pops under it.
@F.shot(F.w("You"), (view(B + V(3.6, 2.6, -1.9), 9.6, 20, .3), view(B + V(3.6, 2.6, -1.9), 8.8, 20, .3)), "candle")
def read_it(m, t, u):
    fire_b(m, t); c = B + V(5.4, 3.9, -2.7); board(m, c, "WRIOTHESLEY", .55)
    rz(m, t, B + V(5.4, 0, -3.1), 0, expr="smile", grab=(c + V(-1.5, 0, .35), c + V(1.5, 0, .35)))
    if t > F.w("Rizzly") - .05: board(m, B + V(5.4, 2.55, -2.7), "RIZZLY", .5)
    P = V(lerp(3.9, 6.6, ease(5.8, 6.8, t)), 3.9, -2.6)
    actor(m, t, YOU, B + V(3.2, 0, -1.0), -.3, wear=("ruff",), expr="determined", grab=(None, P), turn=.6 * (P[0] - 5.3) / 1.6)
# 5. He (has no rizz): a wink and a finger-gun at a lady who walks away.
@F.shot(F.w("He"), (view(B + V(1.8, 2.3, -1.3), 10, 16, .4), view(B + V(1.8, 2.3, -1.3), 9.2, 16, .4)), "candle")
def wink(m, t, u):
    fire_b(m, t); rz(m, t, B + V(5.4, 0, -3.1), 0, expr="squint", hands=((-1.0, 2.3, .9), (.45, 1.3, .2)), bob=.03 * sin(t * 4))
    if t < F.w("Search") - .25: go(m, t, COURT[2], B + V(2.6, 0, -1.3), B + V(-1.6, 0, 4.4), F.w("He") + .5, F.w("Search") - .4, expr="neutral", yaw=.3, id="lady")
    hold(m, t, B + V(.8, 0, -1.2), .35, expr="surprised")
# 6. Search: RIZZLY commands, arm stretched.
@F.shot(F.w("Search"), (close(B + V(5.4, 0, -3.1), 5.6, -16, .2, 2.7, .88), close(B + V(5.4, 0, -3.1), 4.9, -16, .2, 2.7, .88)), "candle")
def search(m, t, u):
    fire_b(m, t); rz(m, t, B + V(5.4, 0, -3.1), 0, expr="determined", hands=((-.45, 1.4, .25), (-1.25, 2.05, .9)))
# 7. Ten (seconds): guards lift pillows; countdown; YOU runs in a circle with the box.
@F.shot(F.w("Ten"), (view(B + V(1.5, 2.3, -.8), 13, -6, .6), view(B + V(1.5, 2.3, -.8), 12, -6, .6)), "candle")
def ten(m, t, u):
    fire_b(m, t); a = t * 3.2; c = B + V(1.0, 0, .4)
    hold(m, t, c + V(1.8 * sin(a), 0, 1.8 * cos(a)), atan2(cos(a), -sin(a)), expr="surprised", bob=.12 * abs(sin(t * 18)))
    b = guard(m, t, B + V(-4.0, 0, 2.7), 0, 0, expr="determined", hands=((-.5, 2.9, .2), (.5, 2.9, .2)))
    cushion(m, b.head + V(0, .2, 0), .6, "#e07f9f")
    guard(m, t, B + V(3.7, 0, -2.8), .3, 1, expr="determined", hands=((-.5, 1.6, .4), (.6, 1.6 + .5 * sin(t * 6), .35)))
    guard(m, t, B + V(-.6, 0, -3.2), -.2, 2, expr="surprised", hands=((-.5, 2. + .5 * sin(t * 5), .3), (.5, 1.7, .3)))
# 8. Under (the bed): YOU pushes the box under the bed; a guard lies there looking out.
@F.shot(F.w("Under"), (view(B + V(-3.8, .9, .6), 10.5, -16, -.3), view(B + V(-3.8, .9, .6), 9.6, -16, -.3)), "candle")
def under(m, t, u):
    fire_b(m, t); zc = lerp(1.5, -.35, ease(F.w("Under") + .15, F.w("Up") - .2, t)); p = B + V(-4, 0, zc)
    crate(m, p, 0.)
    actor(m, t, YOU, B + V(-4, 0, zc + 1.0), pi, wear=("ruff",), expr="determined", lean=.6, grab=(p + V(-.5, .45, .36), p + V(.5, .45, .36)))
    actor(m, t, GUARDS[0], B + V(-4.6, 0, -2.6), .4, s=.3, expr="surprised", hands=((-.3, .3, .3), (.3, .3, .3)))
# 9. Up (the chimney): YOU lifts the box to the fireplace; flames jump; smoke; YOU jumps back and blows on it.
@F.shot(F.w("Up"), (view(B + V(4.2, 2.5, -1.6), 10.4, 8, .4), view(B + V(4.2, 2.5, -1.6), 9.5, 8, .4)), "candle")
def chimney(m, t, u):
    fire_b(m, t); s = F.w("Up"); a = ease(s - .1, s + .9, t)
    feet = lerp(B + V(-2.2, 0, 1.4), B + V(7.4, 0, -3.3), a) + V(-1.0, 0, .6) * win(s + 1.25, s + 1.45, t)
    bob = .55 * sin(pi * win(s + 1.25, s + 1.65, t)); k = win(s + .9, s + 1.1, t)
    hold(m, t, feet, .6, lift=1.1 + .5 * win(s + .2, s + .9, t), expr="determined" if k < .5 else "surprised", bob=bob, lean=.25 * k)
    flame(m, t, B + V(9, .5, -4.0), .3 + .3 * k)
    if k > 0:
        corner = feet + V(0, 1.1 + .5 * win(s + .2, s + .9, t) + .43, 0) + rot(.6) @ V(.5, 0, 1.1)
        flame(m, t, corner, .06 + .14 * k)
        for i in range(4): v = (t * .9 + i / 4) % 1; ball(m, corner + V(.1 * sin(i * 2.1 + t * 3), .5 * v, .05), .05 + .12 * v, "#cfcfcf", ink=.01)
# 10. So (you hide the box): finger up, then runs out of the door.
@F.shot(F.w("So"), (view(B + V(5.0, 2.4, -2.2), 10, -6, .4), view(B + V(5.0, 2.4, -2.2), 9.2, -6, .4)), "candle")
def idea(m, t, u):
    fire_b(m, t); s = F.w("So"); run = ease(s + .45, s + .95, t)
    if t < s + 1.0: hold(m, t, lerp(B + V(7.4, 0, -3.3), B + V(5.6, 0, -4.0), run), .6, lift=1.0, expr="determined" if run < .1 else "surprised", finger=True, bob=.12 * abs(sin(t * 16)) * run)
# 11. the#7 (one place nobody wants to check): YOU on tiptoe in the king's room.
@F.shot(F.w("the", 7), (view(K + V(.3, 2.3, -1.), 11, 6, .4), view(K + V(.3, 2.3, -1.), 10, 6, .4)), "candle")
def tiptoe(m, t, u):
    fire_k(m, t); a = ease(F.w("the", 7) + .1, F.w("the", 8) - .1, t)
    hold(m, t, lerp(K + V(4.2, 0, 2.4), K + V(2.8, 0, -.9), a), -.35, expr="determined", bob=.03 * sin(t * 9))
# 12. The#8 (king's toilet): reveal in golden light; YOU drops the box beside it.
@F.shot(F.w("The", 8), (view(K + V(1.9, 1.3, -2.6), 8.6, -12, .5), view(K + V(1.9, 1.3, -2.6), 7.6, -12, .5)), "gold")
def toilet(m, t, u):
    fire_k(m, t); d = ease(F.w("The", 8) + .5, F.w("He", 2) - .2, t)
    stars(m, t, K + V(1.7, 2.0, -2.8), n=10, r=1.6, t0=F.w("The", 8) + .2, dur=1.1)
    cyl(m, K + V(1.7, .02, -2.8), 1.6, .04, GOLD)
    hold(m, t, lerp(K + V(2.8, 0, -.9), K + V(3.2, 0, -1.92), d), 0., lift=1.1 * (1 - d), lean=.7 * d, expr="determined")
# 13. He#2 (own throne): HENRY on a throne in an idea-bubble above YOU, crown and sceptre.
@F.shot(F.w("He", 2), (view(K + V(.6, 2.7, .2), 10, -6, .4), view(K + V(.6, 2.7, .2), 9, -6, .4)), "candle")
def dream(m, t, u):
    fire_k(m, t); c = K + V(.6, 0, .4)
    actor(m, t, YOU, c, 0, wear=("ruff",), expr="surprised", hands=((-.5, 1.8, .6), (.45, 2.6, .55)), turn=.3)
    bc = K + V(.6, 4.5, -.2)
    for i in range(9): a = i / 9 * 2 * pi; ball(m, bc + V(1.6 * cos(a), .9 * sin(a), 0), .75, "#ffffff", ink=.02)
    ball(m, K + V(.8, 3.4, .0), .24, "#ffffff", ink=.02); ball(m, K + V(.6, 3.1, .2), .14, "#ffffff", ink=.02)
    base = K + V(.6, 3.45, .9); throne(m, base, 0, .55)
    h = actor(m, t, HENRY, base, 0, s=.55, seat=3.45 + 1.28 * .55, expr="determined", hands=((-.7, 1.3, .6), (.6, 2.6, .6)))
    rod(m, h.hand[1], h.hand[1] + up * 1.1, .035, GOLD); ball(m, h.hand[1] + up * 1.15, .1, GOLD, ink=.01)
# 14. And#2 (Groom of the Stool): DENNY proud, towel on the arm, medal.
@F.shot(F.w("And", 2), (view(K + V(-1.3, 2.3, -.5), 9, -10, .3), view(K + V(-1.3, 2.3, -.5), 8.2, -10, .3)), "candle")
def groom(m, t, u):
    fire_k(m, t); b = actor(m, t, DENNY, K + V(-.6, 0, -1.3), -.25, expr="smile", lean=-.12, hands=((-.7, 1.45, .45), (.45, 1.6, .35)))
    box(m, b.hand[-1] + V(0, .3, 0), (.5, 1.1, .1), "#ffffff", ink=.02); ball(m, b.head + V(0, -.85, .35), .12, GOLD, ink=.012)
F.tag(F.w("And", 2), F.w("One", 2) - .1, "GROOM OF THE STOOL")
# 15. One#2 (most powerful jobs): three lords bow to DENNY, he nods.
@F.shot(F.w("One", 2), (view(K + V(.2, 2.3, -.5), 12.5, -6, .5), view(K + V(.2, 2.3, -.5), 11.6, -6, .5)), "candle")
def lords(m, t, u):
    fire_k(m, t); s = F.w("One", 2); bow = ease(s + .1, s + .6, t)
    for i, (x, z, sp) in enumerate(((-7.0, 1.4, COURT[0]), (-6.3, -.4, COURT[1]), (-7.6, -1.9, COURT[4]))):
        actor(m, t + i * .1, sp, K + V(x, 0, z), atan2(-.6 - x, -1.3 - z), expr="smile", lean=.75 * bow, hands=((-.3, 1.2, .3), (.3, 1.2, .3)), id=f"lord{i}")
    actor(m, t, DENNY, K + V(-.6, 0, -1.3), -.25, expr="smile", nod=.12 + .12 * sin(t * 7), hands=((-.7, 1.45, .45), (.45, 1.6, .35)))
# 16. Nothing (here): RIZZLY lifts the last pillow in the bedroom, disappointed.
@F.shot(F.w("Nothing"), (view(B + V(1.0, 2.3, -.2), 10, -14, .5), view(B + V(1.0, 2.3, -.2), 9.2, -14, .5)), "candle")
def nothing(m, t, u):
    fire_b(m, t); s = F.w("Nothing"); a = ease(s + .2, s + 1.2, t); cp = lerp(B + V(2.9, 0, -1.0), B + V(2.3, 2.9, -.2), a)
    b = rz(m, t, B + V(2.2, 0, -.2), 0, expr="sad", lean=.7 * (1 - a), grab=(cp + V(-.4, .15, 0), cp + V(.4, .15, 0)))
    cushion(m, cp, .7, "#e07f9f"); question(m, b.head + V(.7, .6, 0), .9)
# 17. They#2 (leave, you're safe): RIZZLY and the guards march out; YOU wipes his forehead by the bedpost.
@F.shot(F.w("They", 2), (view(B + V(2.0, 2.3, -1.2), 11, 12, .4), view(B + V(2.0, 2.3, -1.2), 10, 12, .4)), "candle")
def leave(m, t, u):
    fire_b(m, t); s = F.w("They", 2)
    if t < s + 2.0: go(m, t, RIZZLY, B + V(2.6, 0, -.2), B + V(5.4, 0, -3.6), s, s + 2.0, expr="determined")
    for j, (x0, x1) in enumerate(((1.6, 4.0), (3.0, 6.8))):
        if t < s + 2.0: b = go(m, t, GUARDS[j], B + V(x0, 0, .2), B + V(x1, 0, -3.9), s + .05 * j, s + 2.0, expr="determined"); halberd(m, b.hand[1]) if b is not None else None
    actor(m, t, YOU, B + V(-1.2, 0, .7), 0, bank=-.22, wear=("ruff",), expr="neutral", hands=((-.45, 1.6, .3), (.3, 2.75, .3)))
# 18. And#3 (the king has to go): HENRY hurries with small steps, hands on his belly; YOU's face falls.
@F.shot(F.w("And", 3), (view(B + V(.6, 2.4, 0), 14, 0, .3), view(B + V(.6, 2.4, 0), 13, 0, .3)), "candle")
def hurry(m, t, u):
    fire_b(m, t); s = F.w("And", 3)
    if t < s + 2.4: go(m, t, HENRY, B + V(-4.6, 0, 2.6), B + V(6.0, 0, 2.6), s + .2, s + 2.4, expr="determined", hands=((-.35, 1.45, .35), (.35, 1.45, .35)))
    actor(m, t, YOU, B + V(-1.2, 0, .7), 0, bank=-.22, wear=("ruff",), expr="smile" if t < F.w("king") - .05 else "sad", hands=((-.45, 1.6, .3), (.3, 2.75, .3)))
# 19. EVERYBODY (Henry): HENRY shouts by the closed stool; everyone runs.
@F.shot(F.w("EVERYBODY"), (view(K + V(.8, 2.4, -.8), 10, -10, .4), view(K + V(.8, 2.4, -.8), 9.2, -10, .4)), "candle")
def everybody(m, t, u):
    fire_k(m, t); s = F.w("EVERYBODY")
    actor(m, t, HENRY, K + V(1.0, 0, -.6), -.15, expr="determined", hands=((-.5, 1.4, .3), (1.0, 2.6, .6)))
    go(m, t, DENNY, K + V(-.6, 0, -1.3), K + V(-9, 0, -1.3), s + .1, s + .95, run=True, expr="surprised")
    for i, (x, z, sp) in enumerate(((-4.6, 1.6, COURT[0]), (-3.2, .6, COURT[1]))):
        go(m, t, sp, K + V(x, 0, z), K + V(-10 - i, 0, z), s + .1 + .05 * i, s + .95, run=True, expr="surprised", id=f"run{i}")
# 20. You'll (never hug that box again): YOU holds the box at arm's length, smell lines; SECRET ANNE walks by holding her nose.
@F.shot(F.w("You'll"), (view(K + V(.6, 2.3, -.4), 9.5, 12, .4), view(K + V(.6, 2.3, -.4), 8.6, 12, .4)), "candle")
def smell(m, t, u):
    fire_k(m, t); s = F.w("You'll")
    b = hold(m, t, K + V(.9, 0, -.7), 0, front=1.35, lift=1.05, expr="squint", turn=.9)
    ctr = K + V(.9, 0, -.7) + V(0, 2.3, 1.35)
    for i in range(3):
        pts = [ctr + V(-.5 + .5 * i + .12 * sin(t * 8 + j + i), .15 * j, 0) for j in range(1, 6)]
        tube(m, pts, [.03] * len(pts), "#7fe36b", .01, 12)
    if t < s + 2.6: go(m, t, CLEVES, K + V(-6.5, 0, -3.9), K + V(6.5, 0, -3.9), s + .2, s + 2.6, expr="squint", hands=((-.35, 1.5, .3), (.05, 2.55, .3)))
F.tag(F.w("His"), F.w("rizz"), "THOMAS WRIOTHESLEY")
F.stamp(F.w("Ten"), F.w("Ten") + .45, "10", "#ffd21f", (.8, .2), 1.2)
F.stamp(F.w("Ten") + .45, F.w("Ten") + .73, "9", "#ffd21f", (.8, .2), 1.2)
F.stamp(F.w("Ten") + .73, F.w("Under") - .02, "8", "#ffd21f", (.8, .2), 1.2)
F.stamp(F.w("The", 8) + .1, F.w("He", 2) - .1, "THE KING'S TOILET", "#ffd21f", (.5, .13), .75)
F.days((0, 230), (.5, 215), (99, 215))
F.stamp(F.w("guess") - .05, F.w("door") + .6, "KNOCK KNOCK", "#e0262f", (.74, .2), .8)
F.cue(F.w("guess"), "thump"); F.cue(F.w("door"), "thump"); F.cue(F.w("The", 2), "thump")
F.cue(F.w("Ten"), "tap"); F.cue(F.w("Ten") + .45, "tap"); F.cue(F.w("Ten") + .73, "tap")
F.cue(F.w("Under"), "whoosh"); F.cue(F.w("Up"), "whoosh"); F.cue(F.w("Up") + 1.0, "pop")
F.cue(F.w("So"), "chime"); F.cue(F.w("the", 7), "step"); F.cue(F.w("The", 8), "chime"); F.cue(F.w("He", 2), "chime")
F.cue(F.w("And", 2), "click"); F.cue(F.w("One", 2), "pass"); F.cue(F.w("Nothing"), "whoosh"); F.cue(F.w("They", 2), "step")
F.cue(F.w("And", 3), "clang"); F.cue(F.w("EVERYBODY"), "cheer"); F.cue(F.w("You'll"), "squeak")
scene = F.scene(world)
