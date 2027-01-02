import sys; sys.path.insert(0, "stories")
from lift import *
F = LFilm("E04-ray"); F.letters(("S", 0))
A, B, S, N = V(0, 0, 0), V(150, 0, 0), V(300, 0, 0), V(450, 0, 0)       # the cabin, grandma's booth, the lamp studio, the notebook studio
ME, SM = A + V(-1.5, 0, -.3), A + V(.9, 0, -.3)                           # YOU and SAM in the cabin
GP, RP = B + V(-1.9, 0, -1), B + V(1.9, 0, -1)                            # grandma and Ray, seated behind the desk
BILL = B + V(1.0, 1.42, .45)                                               # the five-dollar bill on the desk
HIT_SLAP = F.w("five"); SKIN = "#f0c090"
def world(m): cabin(m, A); booth(m, B); studio(m, S, "#9fd8c8", "#5fae98"); studio(m, N, "#8d63c9", "#6f4aa8")
def every(m, t):
    liftpanel(m, t, A, "S"); hatch(m, t, A)
    tv(m, t, B, dict(id="x2", expr="neutral"), dict(id="x2", expr="neutral"), lit="S")
F.every(every)
def gran(m, t, **kw): return actor(m, t, GRAN, GP, 0, seat=1.1, **kw)
def ray(m, t, yaw=0., **kw): return actor(m, t, RAY, RP, yaw, seat=1.1, **kw)
def lamp(m, p, col, on):
    p = V(*p); rod(m, p, p + V(0, 2.5, 0), .05, "#39445e", .01, 10); cyl(m, p + V(0, .06, 0), .5, .12, "#39445e", ink=.01, n=24)
    solid(m, p + V(0, 2.3, 0), [.01, .5, .6, .42, .01], [0, 0, .5, .8, .82], C(col, on), eye3, .02, 28)
    ball(m, p + V(0, 2.1, 0), .2, C("#fff3b0", True) if on else "#56607a")

# 1. Nana: Ray turns to grandma with open hands; she keeps stirring her tea.
@F.shot(0, (view(B + V(0, 2.3, -.8), 10.5, 0, .3), view(B + V(0, 2.3, -.8), 9.4, 4, .3)), "gold")
def nana(m, t, u):
    k = ease(.3, 1.3, t); soup(m, t, B + V(-1.0, 1.42, .5), .8); steam(m, t, B + V(-1.0, 1.9, .5))
    gran(m, t, expr="smile", turn=-.05, grab=(None, B + V(-1.0 + .18 * cos(t * 5), 1.75, .5 + .18 * sin(t * 5))))
    ray(m, t, yaw=-.45 * k, expr="determined", hands=((-1.15, 1.75 + .06 * sin(t * 3), .45), (1.0, 1.6 + .05 * sin(t * 3), .45)))

# 2. Thirty years: thumb on his chest, grumpy and proud.
@F.shot(F.w("Thirty"), (close(RP, 4.2, -8, .1, 2.9, .88), close(RP, 4.0, -6, .1, 2.9, .88)), "gold")
def thirty(m, t, u):
    ray(m, t, yaw=-.45, expr="determined", nod=-.08, hands=(None, (.25, 1.75 + .03 * sin(t * 4), .35)))

# 3. This is never gonna work: arms crossed, shaking his head.
@F.shot(F.w("This", 2), (close(RP, 5.6, -4, .1, 2.6, .88), close(RP, 5.2, -2, .1, 2.6, .88)), "gold")
def this_(m, t, u):
    ray(m, t, yaw=-.3, expr="determined", turn=.35 * sin(t * 9), hands=((.35, 1.6, .5), (-.35, 1.6, .5)))

# 4. Look: over his shoulder at the big screen; the camera goes to the screen.
@F.shot(F.w("Look"), (view(B + V(0, 2.6, -.8), 9.5, 0, .3), view(B + TV + V(0, .6, 0), 5.2, 0, 0)), "gold")
def look(m, t, u):
    gran(m, t, expr="neutral", turn=-.1, grab=(None, B + V(-1.0, 1.75, .5)))
    ray(m, t, yaw=-.25, expr="determined", turn=.5, hands=(None, (.55, 2.4, -.5)))

# 5. Two lamps side by side, and you and Sam stand like lamps. On "lamps" both switch on.
@F.shot(F.w("They're"), (view(S + V(0, 2.3, 0), 9.6, 0, .3), view(S + V(0, 2.3, 0), 8.8, 0, .3)), "gold")
def lamps(m, t, u):
    on = t > F.w("lamps")
    lamp(m, S + V(-1.3, 0, -.6), "#ffd23c", on); lamp(m, S + V(1.3, 0, -.6), "#e8483f", on)
    you(m, t, S + V(-2.9, 0, 0), 0, expr="neutral", hands=((-.45, 1.0, 0), (.45, 1.0, 0)))
    actor(m, t, SAM, S + V(2.9, 0, 0), 0, expr="neutral", hands=((-.45, 1.0, 0), (.45, 1.0, 0)))

# 6. Raymond: close on grandma, not looking, holding a dumpling out to the right.
@F.shot(F.w("Raymond"), (view(GP + V(.5, 2.3, 0), 5.6, 8, .1), view(GP + V(.5, 2.3, 0), 5.0, 6, .1)), "gold")
def raymond(m, t, u):
    b = gran(m, t, expr="neutral", turn=-.35, hands=(None, (1.0, 1.7, 1.0 + .05 * sin(t * 3))))
    dumpling(m, b.hand[1], .9)

# 7. Eat: the dumpling is in Ray's mouth; grandma pats the desk.
@F.shot(F.w("Eat"), (view(B + V(0, 2.5, -.8), 7.4, 0, .3), view(B + V(0, 2.5, -.8), 6.8, 2, .3)), "gold")
def eat(m, t, u):
    b = ray(m, t, yaw=-.35, expr="sad", wear=("bulgeL", "bulgeR"), hands=(None, (.25, 1.9, .4)))
    dumpling(m, b.head + V(0, -.5, .62) * b.s, 1.0)
    gran(m, t, expr="neutral", hands=(None, (.9, 1.5 + .05 * abs(sin(t * 6)), 1.2)))

# 8. That's Ray: two fingers at his cap, chewing. Tag: RAY.
@F.shot(F.w("That's"), (close(RP, 4.5, -5, .1, 2.9, .88), close(RP, 4.2, -3, .1, 2.9, .88)), "gold")
def thats(m, t, u):
    ray(m, t, yaw=-.3, expr="smile", wear=("bulgeL", "bulgeR"), bob=.02 * sin(t * 12), nod=.03 * sin(t * 10), hands=(None, (.45 + .1 * sin(t * 10), 3.25, -.05)))
F.tag(F.w("That's"), F.w("He's") - .05, "RAY")

# 9. He's got five dollars: Ray slaps the bill on the desk (seen from above).
@F.shot(F.w("He's"), (view(BILL + V(.2, .5, -.5), 6.2, 0, 3.2), view(BILL + V(.2, .4, -.5), 5.6, 0, 2.9)), "gold")
def slap(m, t, u):
    hy = 2.4 - .95 * ease(HIT_SLAP - .3, HIT_SLAP, t) + .75 * ease(HIT_SLAP + .3, HIT_SLAP + .9, t)
    ray(m, t, yaw=0, expr="determined", grab=(None, V(BILL[0], hy, BILL[2])))
    gran(m, t, expr="neutral", hands=(None, (.9, 1.5, 1.2)))
    fiver(m, BILL, tilt(-1.45), 1.)
    if t > HIT_SLAP: stars(m, t, BILL + V(0, .2, 0), 9, .7, HIT_SLAP, .7)
F.cue(HIT_SLAP, "thump")

# 10. That: Ray leans back, grins, shakes his head, finger wagging: no, no, no.
@F.shot(F.w("that"), (close(RP, 4.4, -6, .1, 2.9, .88), close(RP, 4.1, -4, .1, 2.9, .88)), "gold")
def no_no(m, t, u):
    ray(m, t, yaw=-.25, expr="smile", lean=-.05, turn=.35 * sin(t * 2.4), hands=(None, (.6 + .1 * sin(t * 7), 2.6, 1.0)))

# 11. Not: you and Sam back to back, then slide apart to the walls.
@F.shot(F.w("Not"), (view(A + V(-.1, 2.75, -1), 10, 2, .2), view(A + V(-.1, 2.75, -1), 9, -1, .2)), "sunny")
def not_(m, t, u):
    k = ease(F.w("Not", 2) - .15, F.w("Not", 2) + .25, t)
    you(m, t, A + V(-.7 - 1.7 * k, 0, -.3), -.9, expr="neutral", turn=-.2)
    actor(m, t, SAM, A + V(.7 + 1.3 * k, 0, -.3), .9, expr="neutral", turn=.2)

# 12. Watch those five dollars: very close on the bill, a red arrow and a slow gleam.
@F.shot(F.w("Watch"), (view(BILL, 3.4, 0, 1.5), view(BILL, 3.0, 0, 1.4)), "gold")
def watch(m, t, u):
    fiver(m, BILL, tilt(-1.45), 1.)
    red_arrow(m, t, BILL + V(0, .35, 0), .3)
    for k in range(3): stars(m, t, BILL + V(-.3, .3, 0), 8, .7, F.w("Watch") + .3 + k * .7, .6)

# 13. And subscribe: the cat's paw (secret) presses the big button; chime.
@F.shot(F.w("And"), (view(S + V(0, 2.6, 0), 7.4, 0, .3), view(S + V(0, 2.6, 0), 6.6, -4, .3)), "sunny")
def subscribe_(m, t, u):
    HIT = F.w("subscribe"); press = ease(HIT, HIT + .2, t); k = ease(HIT - .6, HIT, t)
    touch = S + V(1.3, 2.15, .22 - .16 * press)
    paw(m, lerp(S + V(2.4, 1.2, .8), touch, k), S + V(6.5, .9, 2.6))
    subscribe(m, t, S + V(0, 2.6, 0), press)
    if t > HIT: stars(m, t, S + V(0, 2.6, .5), 14, 3.2, HIT, 1.2)
F.cue(F.w("subscribe"), "chime")

# 14. When we rip that tape off: very close on line 7; two fingers pull the tape corner and let go.
@F.shot(F.w("when"), (view(N + V(0, 2.2, 0), 7, 0, .3), view(N + V(0, .5, 0), 2.6, 0, .05)), "sunny")
def when(m, t, u):
    P0 = F.w("when") + .2; P1 = P0 + .35
    pull = ease(P0, P1, t) - ease(P1, P1 + .1, t)
    notebook(m, N + V(0, 2.2, 0), eye3, 1., 6, .04 * pull)
    C_ = N + V(1.1, .72, .06)
    for dy in (.12, -.12): ball(m, C_ + V(.2 * pull, dy, .1), (.13, .13, .13), SKIN, ink=.012, n=14, k=9)
F.cue(F.w("when") + .55, "pop")

scene = F.scene(world)
