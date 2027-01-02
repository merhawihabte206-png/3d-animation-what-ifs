import sys; sys.path.insert(0, "stories")
from kit import *
F = Film("the-kitchen-table")
K = V(0, 0, 0)                      # kitchen + table
P = V(200, 0, 0)                    # train station
PIANO = P + V(0, 0, -1.6)           # upright piano against the wall
BENCH = P + V(0, 0, -.1)            # piano bench
SEAT_Y = 1.08                       # bench top height
TEEN_SEAT = P + V(-.5, 0, -.1)      # YOU at the piano
MOM_SEAT = P + V(.6, 0, -.1)        # Mom next to YOU
KEYS_Y = 1.72
KEYS_Z = -.35                       # tape keys row on the table (centre of the strip)
MEL = [60, 64, 67, 72, 71, 67, 64, 65, 69, 72]

def tap_y(t, times, base=1.25, lift=.3):
    d = min([abs(t - x) for x in times] or [9.])
    return base + lift * min(1., d / .2)
def tb(x, y, z=-.25): return K + V(x, y, z)          # point on the kitchen table top
def pt(x, y=KEYS_Y, z=.62): return PIANO + V(x, y, z)  # point on the piano keys
def kidx(x): return int(min(20, max(0, round((x - PIANO[0]) / .172 + 10))))
def draw_piano(m, press=()): piano(m, PIANO, 0, press)
def play(m, t, sx):
    """Seated player at x=sx: both hands dance on the keys. Returns (grab, press)."""
    L = sx - .25 + .16 * sin(t * 6.1); R = sx + .25 + .16 * sin(t * 7.3 + 1.)
    return (pt(L), pt(R)), (kidx(L), kidx(R))
def walk(m, t, spec, a, b, t0, t1, s=1., end_yaw=0., **kw):
    a, b = V(*a), V(*b); face = atan2(b[0] - a[0], b[2] - a[2])
    yaw = face if t <= t1 else lerp(face, end_yaw, ease(t1, t1 + .5, t))
    return go(m, t, spec, a, b, t0, t1, s, yaw=yaw, **kw)

# ---- world: static scenery
def world(m):
    kitchen(m, K); table(m, K)
    station(m, P); bench(m, BENCH, 0, 2.4)

# ---- sound
F.cue(F.w("tap"), "tap")
for x in (6.3, 6.6, 7.0): F.cue(x, "tap")
for x, n in zip((10.6, 10.9, 11.2, 11.5), (72, 74, 76, 77)): F.cue(x, "tap", f"piano:{n}")
k = 0
while 19.2 + .25 * k < 26.0: F.cue(19.2 + .25 * k, f"piano:{MEL[k % len(MEL)]}"); k += 1
for k, n in enumerate([48, 52, 55, 48, 52, 55]): F.cue(26.0 + .5 * k, f"piano:{n}")
F.cue(F.w("its"), "chime")

# ---- shot 1: hook. YOU smiles and taps with big up-and-down hands on the table top; Mom beside
@F.shot(0, view(K + V(.05, 1.5, 0), 10, 0, .6))
def hook(m, t, u):
    L = [.2 + .4 * j for j in range(10)]; R = [x + .2 for x in L]
    actor(m, t, YOU, K + V(-.75, 0, -1.0), 0, .62, grab=(tb(-.95, tap_y(t, L, lift=.45)), tb(-.55, tap_y(t, R, lift=.45))), arrow=True, expr="smile")
    actor(m, t, MOM, K + V(.85, 0, -1.2), -.2, nod=.12 + .08 * sin(t * 7.8))

# ---- shot 2: Mom head and shoulders, warm smile, hand beside the mouth, squint wink for .3 s, notes float up
M2 = K + V(.85, 0, -1.2)
@F.shot(3.2, view(M2 + V(0, 2.4, 0), 6.6, 0, .6))
def mom_wink(m, t, u):
    actor(m, t, MOM, M2, -.2, hands=(None, (.45, 2.55, .25)), expr="blink" if 4.9 < t < 5.15 else "smile", turn=-.2)
    if t > 4.6: notes(m, t, M2 + V(-1.0, 2.9, -.3), n=3, spread=.35, h=1.0)

# ---- shot 3: child closer, chin over the table, smile, arrow fully in frame
@F.shot(5.4, view(K + V(-.5, 1.7, -1.0), 8, 0, .5))
def chin(m, t, u):
    actor(m, t, YOU, K + V(-.5, 0, -1.0), 0, .62, grab=(tb(-.8, 1.25), tb(-.2, 1.25)), lean=.45, nod=.2, arrow=True, expr="smile")

# ---- shot 4: close on both hands tapping the table (6.3, 6.6, 7.0)
@F.shot(6.3, view(K + V(-.5, 1.35, -.2), 4.2, 30, 1.8))
def taps(m, t, u):
    actor(m, t, YOU, K + V(-.5, 0, -1.0), 0, .62, grab=(tb(-.8, tap_y(t, [6.3, 7.0])), tb(-.2, tap_y(t, [6.6]))), expr="smile")

# ---- shot 5: child laughs, arms up with hands at head height (not stretched)
@F.shot(7.3, view(K + V(-.5, 1.9, -1.0), 6.5, -10, .5))
def laugh(m, t, u):
    up = ease(7.3, 7.9, t)
    gl = lerp(tb(-.8, 1.25), K + V(-.95, 1.95, -1.0), up); gr = lerp(tb(-.2, 1.25), K + V(-.05, 1.95, -1.0), up)
    actor(m, t, YOU, K + V(-.5, 0, -1.0), 0, .62, grab=(gl, gr), expr="smile", bob=.05 * sin(t * 16) * up)

# ---- shot 6: YOU at the left (x -1.2). Mom walks behind the table from -.2 to 1.2; keys appear under her hand
@F.shot(8.5, view(K + V(-.2, 1.5, 0), 11.5, 0, .7))
def lay(m, t, u):
    prog = sat((t - 8.6) / 1.6); mx = lerp(-.2, 1.2, prog)
    n = 9 if prog >= 1 else sum(1 for i in range(9) if (i - 4) * .267 <= mx + .15)
    tape_keys(m, K + V(0, 0, KEYS_Z), shown=n)
    hand = K + V(mx, 1.27, -.75)
    walk_end = K + V(1.2, 0, -1.3)
    go(m, t, MOM, K + V(-.2, 0, -1.3), walk_end, 8.6, 10.2, 1.0, yaw=0, grab=(None, hand), lean=.5, expr="smile")
    actor(m, t, YOU, K + V(-1.2, 0, -1.0), 0, .62, grab=(tb(-1.35, 1.25), tb(-1.05, 1.25)), expr="surprised", turn=.5)

# ---- shot 7: high camera, smiling YOU plays the keys, one key per beat (white, black, white, black)
@F.shot(10.6, view(K + V(-.2, 1.3, 0), 7.5, 0, 6.0))
def fingers(m, t, u):
    tape_keys(m, K + V(0, 0, KEYS_Z), shown=99)
    TL = [10.6, 11.2]; TR = [10.9, 11.5]
    lx = -1.07 if t < 11.2 else -.8
    rx = -.53 if t < 11.5 else -.27
    actor(m, t, YOU, K + V(-.5, 0, -1.0), 0, .62,
          grab=(tb(lx, tap_y(t, TL, 1.27, .3), -.3), tb(rx, tap_y(t, TR, 1.27, .3), -.3)), expr="smile")

# ---- shot 8: station wide, YOU walks in alone, whole body and whole piano in frame, arrow fully in frame
@F.shot(12.5, view(P + V(-1.0, 2.0, -.4), 15, 0, 1.0))
def station_wide(m, t, u):
    draw_piano(m)
    walk(m, t, YOU, P + V(-2.5, 0, .6), P + V(-2.2, 0, .6), 12.5, 14.2, .9, arrow=True, expr="smile")

# ---- shot 9: YOU walks in, stops, double take (quick turn to the piano and back), camera pushes in
@F.shot(14.4, [(14.4, view(P + V(-2.2, 2.1, .6), 10, 40, 1.0)),
               (16.2, view(P + V(-2.2, 2.2, .6), 6.5, 30, .8))])
def stop_turn(m, t, u):
    draw_piano(m)
    turn = .9 * ease(14.4, 14.7, t) - .9 * ease(15.1, 15.4, t) + .9 * ease(15.6, 15.9, t)
    actor(m, t, YOU, P + V(-2.2, 0, .6), lerp(pi / 2, .5, ease(14.4, 15.0, t)), .9, turn=turn,
          expr="surprised" if 14.5 < t < 16.0 else "smile")

# ---- shot 10: YOU's face close: looks at the piano, then down at his hands, unsure
@F.shot(16.2, view(P + V(-2.2, 2.25, .6), 3.6, 25, .2))
def face_unsure(m, t, u):
    draw_piano(m)
    w = ease(16.6, 17.0, t)
    actor(m, t, YOU, P + V(-2.2, 0, .6), .5, .9, turn=.9 * (1 - w), nod=.3 * w, hands=((-.3, 1.9, .6), (.3, 1.9, .6)), expr="neutral")

# ---- shot 11: YOU sits down on the bench, raises both hands over the keys
@F.shot(17.4, view(P + V(-.7, 1.9, -.6), 8, 62, 1.2))
def sit(m, t, u):
    draw_piano(m)
    if t < 18.1:
        walk(m, t, YOU, P + V(-1.3, 0, .5), TEEN_SEAT, 17.4, 18.1, .9, end_yaw=pi, expr="neutral")
    else:
        w = ease(18.3, 19.0, t)
        lapL = TEEN_SEAT + V(-.3, 1.1, .15); lapR = TEEN_SEAT + V(.3, 1.1, .15)
        actor(m, t, YOU, TEEN_SEAT, pi, .9, seat=SEAT_Y, grab=(lerp(lapL, pt(-.75), w), lerp(lapR, pt(-.25), w)), expr="smile")

# ---- shot 12: side view (yaw -60): smiling profile of YOU, head turned toward the camera, hands on the keys, notes fly up
@F.shot(18.8, view(PIANO + V(-.5, 1.9, 1.0), 6, -60, .8))
def dance(m, t, u):
    grab, press = play(m, t, -.5)
    draw_piano(m, press=press)
    turn = 1.4 * ease(18.8, 19.4, t)
    actor(m, t, YOU, TEEN_SEAT, pi, .9, seat=SEAT_Y, grab=grab, turn=turn, expr="smile")
    notes(m, t, PIANO + V(-2.1, 2.2, -.2), n=4, spread=.5, h=1.6)

# ---- shot 13: two travellers walk in and stop to the LEFT and RIGHT of YOU (never in front), faces partly visible
@F.shot(20.8, view(P + V(0, 2.0, -.2), 15, 0, 1.0))
def travellers(m, t, u):
    draw_piano(m, press=play(m, t, -.5)[1])
    grab, _ = play(m, t, -.5)
    actor(m, t, YOU, TEEN_SEAT, pi, .9, seat=SEAT_Y, grab=grab, expr="smile")
    walk(m, t, CROWD[0], P + V(-3.0, 0, -.3), P + V(-1.7, 0, -.3), 20.8, 21.6, 1.0, end_yaw=.7, expr="surprised" if t > 21.6 else "smile")
    walk(m, t, CROWD[1], P + V(3.0, 0, -.3), P + V(1.7, 0, -.3), 20.8, 21.6, 1.0, end_yaw=-.7, expr="surprised" if t > 21.6 else "smile")

# ---- shot 14: wide, YOU plays, people to the left and right sway and smile, notes everywhere
@F.shot(22.2, view(P + V(-.2, 2.0, -.2), 17, 0, 1.2))
def audience(m, t, u):
    draw_piano(m, press=play(m, t, -.5)[1])
    grab, _ = play(m, t, -.5)
    actor(m, t, YOU, TEEN_SEAT, pi, .9, seat=SEAT_Y, grab=grab, expr="smile", bob=.03 * sin(t * 6))
    crowd(m, t, [P + V(-1.95, 0, .2), P + V(-1.75, 0, 1.1), P + V(-1.5, 0, -.7)], .7, cheer=.2, expr="smile", seed=0)
    crowd(m, t, [P + V(1.95, 0, .2), P + V(1.75, 0, 1.1), P + V(1.5, 0, -.7)], -.7, cheer=.2, expr="smile", seed=3)
    notes(m, t, P + V(0, 2.4, -.3), n=8, spread=3.4, h=3.5)

# ---- shot 15: camera behind, YOU fully in frame at the left; Mom walks in from the right, sits, seen only from behind
@F.shot(23.6, view(P + V(.2, 1.6, .2), 11, 0, -.6))
def newcomer(m, t, u):
    grab, press = play(m, t, -.5)
    draw_piano(m, press=press)
    actor(m, t, YOU, TEEN_SEAT, pi, .9, seat=SEAT_Y, grab=grab, expr="smile")
    if t < 24.8:
        walk(m, t, MOM, P + V(2.4, 0, 3.0), P + V(.9, 0, -.1), 23.6, 24.8, 1.0, end_yaw=pi, expr="smile", drop=("bow",))
    else:
        actor(m, t, MOM, MOM_SEAT, pi, 1.0, seat=SEAT_Y, expr="smile", drop=("bow",))

# ---- shot 16: side camera (yaw -60, not from above), close on four hands moving on the keys; faces cut
@F.shot(25.8, view(PIANO + V(0, 1.7, .62), 1.2, 0, 5.5))
def four_hands(m, t, u):
    gT, pT = play(m, t, -.5); gM, pM = play(m, t, .6)
    draw_piano(m, press=pT + pM)
    actor(m, t, YOU, TEEN_SEAT, pi, .9, seat=SEAT_Y, grab=gT, expr="smile")
    actor(m, t, MOM, MOM_SEAT, pi, 1.0, seat=SEAT_Y, grab=gM, expr="smile", drop=("bow",))

# ---- shot 17: the twist: both turn their heads on "Mom", big smiles, hands keep playing, notes and stars, held to the end
@F.shot(27.6, view(P + V(.05, 2.1, .1), 10.5, 0, .9))
def twist(m, t, u):
    draw_piano(m, press=play(m, t, -.5)[1] if t < 27.6 else ())
    tn = ease(27.6, 28.1, t); wv = ease(28.1, 28.5, t); hold = ease(27.6, 27.9, t)
    yaw = lerp(pi, 0, tn)
    gT, _ = play(m, t, -.5); gM, _ = play(m, t, .6)
    lapT = (TEEN_SEAT + V(-.3, 1.1, .15), TEEN_SEAT + V(.3, 1.1, .15))
    upT = (TEEN_SEAT + V(-.6, 2.9, .1), TEEN_SEAT + V(-.05, 2.9, .1))
    wave = MOM_SEAT + V(.55, 2.6 + .15 * sin(t * 10), .25)
    yL = lerp(lerp(gT[0], lapT[0], hold), upT[0], wv)
    yR = lerp(lerp(gT[1], lapT[1], hold), upT[1], wv)
    mL = lerp(gM[0], MOM_SEAT + V(-.3, 1.1, .15), hold)
    mR = lerp(lerp(gM[1], MOM_SEAT + V(.3, 1.1, .15), hold), wave, wv)
    actor(m, t, YOU, TEEN_SEAT, yaw, .9, seat=SEAT_Y, grab=(yL, yR), expr="smile", turn=.35 * tn)
    actor(m, t, MOM, MOM_SEAT, yaw, 1.0, seat=SEAT_Y, grab=(mL, mR), expr="smile", turn=-.4 * tn, arrow=True)
    notes(m, t, P + V(0, 2.9, -.8), n=5, spread=1.6, h=2.0)
    stars(m, t, P + V(-1.6, 3.2, -.2), n=6, r=1.0, t0=28.4, dur=.9)
    stars(m, t, P + V(1.4, 3.4, -.2), n=6, r=1.0, t0=28.9, dur=.9)

scene = F.scene(world)
