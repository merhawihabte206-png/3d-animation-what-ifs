"""Own modern music for the 'What if' films: electric piano, round bass, marimba, kick, snaps, hats. Same call shape as soundtrack.py pieces: fn(bed, t0, t1, beat=, v=, tr=)."""
import numpy as np
from functools import lru_cache
from scipy.signal import butter, sosfilt
SR = 48000
hz = lambda n: 440 * 2 ** ((n - 69) / 12)
def _env(n, a=.004, d=3.): u = np.arange(n) / SR; return np.minimum(1, u / a) * np.exp(-u * d) * np.minimum(1, (n - np.arange(n)) / 1500)
@lru_cache(None)
def ep(n, sec=1.8):
    """Electric piano (two small FM pairs)."""
    f, N = hz(n), int(SR * sec); u = np.arange(N) / SR; y = np.sin(2 * np.pi * f * u + 1.1 * np.exp(-u * 3) * np.sin(2 * np.pi * f * u)) + .18 * np.exp(-u * 9) * np.sin(2 * np.pi * f * 7 * u); y *= 1 + .1 * np.sin(2 * np.pi * 5.1 * u); return y * _env(N, .005, 1.9)
@lru_cache(None)
def mar(n, sec=.7): f, N = hz(n), int(SR * sec); u = np.arange(N) / SR; return (np.sin(2 * np.pi * f * u) * np.exp(-u * 7) + .35 * np.sin(2 * np.pi * f * 3.93 * u) * np.exp(-u * 22)) * _env(N, .002, 1.)
@lru_cache(None)
def bas(n, sec=.34): f, N = hz(n), int(SR * sec); u = np.arange(N) / SR; y = np.tanh(1.6 * (np.sin(2 * np.pi * f * u) + .45 * np.sin(4 * np.pi * f * u) * np.exp(-u * 9))); return y * np.minimum(1, u / .006) * np.minimum(1, (sec - u) / .06) * np.exp(-u * 1.6)
@lru_cache(None)
def pizz(n, sec=.5): f, N = hz(n), int(SR * sec); u = np.arange(N) / SR; return sum(np.sin(2 * np.pi * f * k * u) * np.exp(-u * (7 + 5 * k)) / k for k in range(1, 7)) * _env(N, .002, 1.)
@lru_cache(None)
def pad(n, sec=4.): f, N = hz(n), int(SR * sec); u = np.arange(N) / SR; y = sum(np.sin(2 * np.pi * f * (1 + d) * u * k) / k ** 2 for d in (-.0016, 0, .0017) for k in (1, 2, 3)); return y * np.minimum(1, u / .9) * np.minimum(1, (sec - u) / 1.2) / 3
@lru_cache(None)
def kick(): u = np.arange(int(.26 * SR)) / SR; return np.sin(2 * np.pi * np.cumsum(48 + 110 * np.exp(-u * 45)) / SR) * np.exp(-u * 12)
@lru_cache(None)
def snap():
    N = int(.16 * SR); u = np.arange(N) / SR; g = np.random.default_rng(4).normal(size=N); y = sosfilt(butter(2, [1500, 4200], fs=SR, btype="band", output="sos"), g); return y * (np.exp(-u * 60) + .8 * np.exp(-np.maximum(u - .011, 0) * 48) * (u > .011)) * .9
@lru_cache(None)
def hat(): N = int(.06 * SR); u = np.arange(N) / SR; return sosfilt(butter(2, 7500, fs=SR, btype="high", output="sos"), np.random.default_rng(9).normal(size=N)) * np.exp(-u * 85)
def _steps(b, t0, t1, beat, fn):
    k = 0
    while t0 + k * beat < t1 - .02: fn(t0 + k * beat, k); k += 1
def _drums(b, t, k, v, busy=1):
    s = k % 8
    if s in ((0, 3) if busy > 1 else (0,)) or (s == 5 and (k // 8) % 2): b.put(t, kick(), .55 * v)
    if s == 4: b.put(t, snap(), .34 * v, .1)
    if s % 2 == 0 or (busy > 1 and k % 16 == 15): b.put(t, hat(), (.06 if s % 4 else .09) * v, -.25)
C = {"C": (48, 60, 64, 67, 71), "Am": (45, 57, 60, 64, 67), "F": (41, 57, 60, 65, 69), "G": (43, 55, 59, 62, 65), "Dm": (50, 57, 62, 65, 69), "Em": (40, 55, 59, 64, 67), "E": (40, 56, 59, 62, 64), "Cm": (48, 60, 63, 67, 70), "Ab": (44, 56, 60, 63, 67), "Fm": (41, 56, 60, 63, 65), "G7": (43, 55, 59, 62, 65)}
def bounce(b, t0, t1, beat=.25, v=1., tr=0):
    """Happy, curious: marimba tune over hopping bass and snaps."""
    ch = ["C", "Am", "F", "G"]; M = [[72, 0, 76, 79, 0, 76, 72, 0], [69, 0, 72, 76, 0, 72, 69, 71], [72, 0, 69, 72, 0, 77, 76, 0], [74, 0, 71, 67, 0, 71, 74, 0], [79, 0, 76, 0, 72, 76, 79, 0], [81, 0, 76, 0, 72, 0, 76, 0], [77, 0, 76, 0, 72, 0, 69, 0], [71, 72, 74, 0, 79, 0, 0, 0]]
    def f(t, k):
        bar, s = k // 8, k % 8; c = C[ch[bar % 4]]; n = M[bar % 8][s]
        if s in (0, 3, 6): b.put(t, bas(c[0] + tr + (7 if s == 6 else 0)), .36 * v)
        if s in (2, 5): [b.put(t, pizz(z + tr), .1 * v, .3) for z in c[1:4]]
        if n: b.put(t, mar(n + tr), .3 * v, -.25)
        _drums(b, t, k, .8 * v)
    _steps(b, t0, t1, beat, f)
def groove(b, t0, t1, beat=.27, v=1., tr=0):
    """Lo-fi city groove: electric piano, lazy drums."""
    ch = ["F", "Em", "Dm", "C"]
    def f(t, k):
        bar, s = k // 8, k % 8; c = C[ch[bar % 4]]; sw = .05 * (k % 2)
        if s in (0, 5): [b.put(t + sw + .008 * i, ep(z + tr), .13 * v, -.3 + .2 * i) for i, z in enumerate(c[1:])]
        if s in (0, 3, 7): b.put(t + sw, bas((c[0] if s != 7 else c[0] + 2) + tr), .36 * v)
        if bar % 2 and s in (2, 4, 6): b.put(t + sw, mar((76, 74, 72)[s // 2 - 1] + tr), .16 * v, .35)
        _drums(b, t + sw, k, .8 * v, 2)
    _steps(b, t0, t1, beat, f)
def spy(b, t0, t1, beat=.24, v=1., tr=0):
    """The man in the gray suit: tiptoe bass, finger snaps."""
    L = [48, 0, 48, 51, 0, 53, 54, 53, 48, 0, 46, 43, 0, 46, 47, 0]
    def f(t, k):
        n = L[k % 16]; n and b.put(t, bas(n - 12 + tr), .42 * v); n and b.put(t, pizz(n + 12 + tr), .15 * v, .25)
        if k % 8 == 4: b.put(t, snap(), .36 * v, -.2)
        if k % 32 == 0: [b.put(t, ep(z + tr, 2.6), .1 * v, .2) for z in (60, 63, 67, 71)]
        if k % 32 == 22: [b.put(t + .1 * i, mar(z + tr), .2 * v, .4) for i, z in enumerate((79, 78, 75))]
        if k % 2 == 0: b.put(t, hat(), .05 * v)
    _steps(b, t0, t1, beat, f)
def drive(b, t0, t1, beat=.155, v=1., tr=0):
    """Running: fast arpeggio, full drums."""
    ch = ["Am", "F", "C", "G"]
    def f(t, k):
        c = C[ch[(k // 16) % 4]]; b.put(t, mar(c[(1, 3, 2, 4)[k % 4]] + tr + 12), .24 * v, -.4 + .8 * (k % 2)); k % 2 == 0 and b.put(t, bas(c[0] + tr, .22), .34 * v)
        if k % 4 == 0: b.put(t, kick(), .5 * v)
        if k % 8 == 4: b.put(t, snap(), .32 * v)
        if k % 2: b.put(t, hat(), .08 * v, .3)
    _steps(b, t0, t1, beat, f)
def soft(b, t0, t1, beat=.46, v=1., tr=0):
    """Warm and quiet: electric piano broken chords on a pad."""
    ch = ["F", "C", "Am", "G", "F", "C", "G", "C"]
    def f(t, k):
        c = C[ch[(k // 6) % 8]]; s = k % 6
        if s == 0: [b.put(t, pad(z + tr, 6 * beat + 1.2), .045 * v, -.4 + .25 * i) for i, z in enumerate(c[1:])]; b.put(t, ep(c[0] + tr, 2.6), .24 * v)
        b.put(t, ep((c[1], c[2], c[3], c[4], c[3], c[2])[s] + tr + (12 if s == 3 else 0), 2.6), .2 * v, -.3 + .12 * s)
    _steps(b, t0, t1, beat, f)
B7 = ((53, 57, 60, 64, 67), (52, 55, 59, 62, 66), (50, 53, 57, 60, 64), (43, 53, 59, 62, 69), (48, 55, 59, 64, 67), (45, 55, 61, 64, 67), (50, 53, 57, 60, 65), (43, 53, 57, 62, 65))
def bossa(b, t0, t1, beat=.235, v=1., tr=0):
    """Real elevator music: bossa nova electric piano, root and fifth bass, rim click, a lazy tune."""
    M = [76, 0, 0, 74, 0, 72, 0, 69, 71, 0, 0, 74, 0, 0, 67, 0, 69, 0, 0, 72, 0, 76, 0, 77, 74, 0, 0, 71, 0, 0, 0, 0]
    def f(t, k):
        bar, s = k // 8, k % 8; c = B7[bar % 8]
        if s in (0, 3, 4, 7): b.put(t, bas((c[0] if s in (0, 7) else c[0] + (7 if c[0] < 48 else -5)) + tr - (12 if c[0] > 50 else 0), .3), (.36 if s in (0, 4) else .2) * v)
        if (k % 16) in (0, 3, 6, 10, 13): [b.put(t + .006 * i, ep(z + tr, 1.2), .1 * v, -.3 + .2 * i) for i, z in enumerate(c[1:])]; b.put(t, snap(), .11 * v, .3)
        b.put(t, hat(), (.045 if s % 2 else .075) * v, -.3)
        n = M[k % 32]; n and (k // 32) % 2 == 0 and b.put(t + .02, mar(n + tr), .2 * v, .3)
    _steps(b, t0, t1, beat, f)
MUSIC = {"L01-door": [(("That", 2), ("And", 1), spy, {}), (("Seven", 1), ("Wait", 1), spy, {}), (("He's", 1), None, bounce, dict(beat=.21))],
  "L02-wake": [(0, ("There's", 1), bounce, {}), (("There's", 1), ("Twenty-four", 1), spy, {}), (("Twenty-four", 1), ("And", 2), groove, {}), (("And", 2), ("Hit", 1), spy, {}), (("Hit", 1), None, bounce, dict(beat=.22))],
  "L03-game": [(0, ("Now", 1), bounce, dict(beat=.22, tr=2)), (("Now", 1), ("It's", 2), drive, {})],
  "L04-bus": [(0, ("You", 9), groove, {}), (("Nobody", 2), None, soft, dict(v=.8))],
  "L05-baby": [(0, ("Scientists", 1), groove, {}), (("Scientists", 1), ("So", 1), bounce, dict(beat=.26)), (("So", 1), ("You", 1), spy, {}), (("You", 1), ("That's", 2), bounce, dict(beat=.21)), (("That's", 2), None, spy, {})],
  "L06-kitchen": [(0, ("He's", 2), drive, dict(beat=.17)), (("He's", 3), ("So", 1), bounce, dict(beat=.23)), (("So", 1), ("The", 2), groove, {}), (("Eleven", 1), ("You", 4), soft, {}), (("You", 4), None, bounce, dict(beat=.2))],
  "L07-grandma": [(0, ("You", 1), soft, dict(beat=.42)), (("You", 1), ("She", 3), bounce, {}), (("She", 3), ("And", 2), soft, dict(tr=3)), (("They", 3), None, bounce, dict(beat=.22, tr=3))],
  "L08-bench": [(0, None, soft, dict(beat=.52))],
  "L09-suit": [(0, ("Nineteen", 1), spy, {}), (("Nineteen", 1), ("we'll", 1), spy, dict(beat=.3, tr=-3)), (("we'll", 1), ("They", 1), groove, {}), (("They", 1), ("He", 3), drive, dict(tr=-3)), (("He'd", 1), ("Word", 2), bounce, dict(beat=.2)), (("Word", 2), None, spy, {})],
  "L10-book": [(0, ("You", 3), spy, dict(beat=.27)), (("You", 3), ("What", 1), spy, dict(beat=.22, tr=2)), (("It's", 2), ("Lock", 1), bounce, {}), (("Lock", 1), None, spy, dict(tr=-3))],
  "L11-birds": [(0, ("You", 2), spy, dict(beat=.3, tr=-2)), (("You", 2), ("We", 1), soft, dict(beat=.4)), (("He", 1), ("Bread", 1), groove, {}), (("So", 1), ("BREAD", 4), spy, dict(beat=.2)), (("Five", 2), ("Word", 2), drive, {}), (("Word", 2), None, spy, {})],
  "L12-park": [(0, None, drive, dict(beat=.165))],
  "L13-goodboy": [(0, ("What", 2), bounce, {}), (("You", 4), ("Six", 1), bounce, dict(beat=.21)), (("You", 6), None, soft, {})],
  "L14-zero": [(0, ("Ten", 1), soft, {}), (("Ten", 1), ("Zero", 1), soft, dict(beat=.5, v=.8)), (("You", 8), None, soft, dict(tr=3))],
  "L15-cat": [(0, ("Me", 1), spy, {}), (("Hi", 1), ("Your", 1), groove, dict(beat=.25)), (("Your", 1), ("Four", 1), spy, {}), (("Four", 1), ("Now", 1), drive, {}), (("Now", 1), None, spy, {})],
  "L16-tag": [(0, ("Nobody", 1), spy, {}), (("So", 1), None, groove, dict(beat=.24))],
  "V1-goodboy": [(0, ("What", 2), bounce, {}), (("You", 3), ("Six", 1), bounce, dict(beat=.21)), (("get", 1), None, soft, {})],
  "V2-forever": [(0, ("BACK", 1), soft, {}), (("BACK", 1), ("tell", 1), bounce, dict(beat=.21)), (("tell", 1), None, soft, dict(tr=3))],
  "V3-bus": [(0, ("You", 2), bounce, dict(beat=.22)), (("You", 2), ("EVER", 1), groove, {}), (("EVER", 1), None, bounce, dict(beat=.22))],
  "V4-grandma": [(0, ("But", 1), soft, dict(beat=.42)), (("But", 1), ("laugh", 1), bounce, {}), (("laugh", 1), ("eating", 1), soft, dict(tr=3)), (("They", 2), None, bounce, dict(beat=.22, tr=3))],
  "V5-crow": [(0, ("And", 1), spy, {}), (("And", 1), ("We", 1), groove, {}), (("tells", 1), ("Bread", 1), spy, dict(beat=.22))],
  "V6-baby": [(0, ("Scientists", 1), groove, {}), (("Scientists", 1), ("So", 1), bounce, dict(beat=.26)), (("So", 1), ("find", 1), spy, {}), (("find", 1), None, bounce, dict(beat=.21))]}
MUSIC.update({
  "E01-stuck": [(.35, ("An", 2), bossa, {}), (("An", 2), ("THE", 2), spy, {}), (("THE", 2), ("You've", 1), soft, dict(beat=.3)), (("You've", 1), ("floor", 1), bossa, {})],
  "E02-plan": [(0, ("Step", 1), spy, {}), (("The", 3), ("And", 1), soft, dict(v=.8)), (("And", 1), None, bounce, dict(beat=.22))],
  "E03-button": [(0, ("And", 1), bossa, {}), (("Remember", 1), ("again", 1), spy, {}), (("About", 1), ("You've", 1), groove, {}), (("You've", 1), ("And", 4), drive, dict(beat=.17))],
  "E04-ray": [(0, ("Raymond", 1), groove, {}), (("That's", 1), None, bounce, dict(beat=.235))],
  "E04b-wall": [(0, ("In", 2), bossa, {}), (("In", 2), ("So", 1), spy, {}), (("So", 1), ("Said", 2), bounce, {}), (("Said", 2), None, spy, dict(tr=-2))],
  "E05-bridge": [(0, ("The", 1), spy, {}), (("And", 1), ("On", 2), groove, {}), (("On", 2), ("Scientists", 2), bounce, {}), (("Scientists", 2), ("And", 3), spy, {}), (("And", 3), None, soft, dict(beat=.34))],
  "E06-otis": [(0, ("And", 2), bounce, dict(beat=.26, tr=3)), (("And", 2), ("cut", 1), spy, dict(beat=.3, tr=-3)), (("His", 1), ("So", 1), bounce, dict(beat=.23, tr=3)), (("So", 1), ("is", 1), bossa, {})],
  "E06b-jump": [(0, ("If", 1), bounce, {}), (("If", 1), ("No", 1), drive, {}), (("You", 2), ("The", 3), groove, {}), (("The", 3), ("You", 5), soft, {}), (("You", 5), ("jump", 2), spy, {})],
  "E07-food": [(0, ("ONE", 2), bounce, dict(beat=.24)), (("One", 3), ("So", 2), groove, {}), (("So", 2), ("That's", 1), bossa, {}), (("That's", 1), None, soft, dict(beat=.34, tr=3))],
  "E08-quiet": [(0, ("And", 1), spy, {}), (("That's", 1), ("You", 1), groove, dict(v=.7)), (("Forty", 2), ("Wait", 1), bounce, dict(beat=.21)), (("And", 4), None, bounce, dict(beat=.2, tr=2))],
  "E09-floor": [(0, ("This", 1), soft, {}), (("This", 1), ("You", 1), drive, dict(beat=.15)), (("You", 2), ("Sam", 2), bossa, {}), (("REMEMBERS", 1), None, bounce, dict(beat=.2, tr=3))],
  "E10-cards": [(0, ("When", 1), groove, {}), (("This", 1), ("Oh", 2), bounce, dict(beat=.22)), (("The", 6), None, bounce, dict(beat=.25, tr=3))],
  "E11-sing": [(0, ("I'm", 1), bounce, dict(beat=.2)), (("I'm", 1), None, soft, dict(tr=3))],
  "E11b-rescue": [(0, ("knocks", 1), bounce, dict(beat=.2)), (("Fire", 1), ("One", 2), drive, {}), (("One", 2), ("And", 4), soft, {}), (("And", 5), None, bossa, {})],
  "E12-dark": [(0, ("In", 1), spy, {}), (("In", 1), ("And", 1), soft, dict(beat=.56, tr=-3)), (("And", 1), None, soft, dict(beat=.5))],
  "E13-first": [(0, ("First", 2), soft, dict(beat=.56, v=.8)), (("First", 2), ("Sam", 2), spy, {}), (("Sam", 2), ("With", 1), groove, dict(beat=.24)), (("With", 1), None, soft, dict(tr=3))],
  "E14-say": [(0, ("And", 3), soft, dict(beat=.4, tr=3)), (("You", 3), ("Maybe", 1), drive, {}), (("Maybe", 1), None, spy, {})],
  "E15-doors": [(.2, ("Eleven", 1), bounce, dict(beat=.19, tr=3)), (("Eleven", 1), ("Ray", 1), soft, dict(tr=3)), (("Ray", 1), None, bounce, dict(beat=.21, tr=3))],
  "E16-seven": [(0, ("Act", 1), spy, {}), (("That's", 1), ("You", 3), spy, dict(tr=-3)), (("It", 2), ("And", 2), groove, dict(beat=.235)), (("Don't", 1), None, bossa, {})],
  "E17-paw": [(0, ("Watch", 1), spy, {}), (("Watch", 1), ("That's", 1), bossa, {}), (("That's", 1), ("Hi", 1), spy, {}), (("Hi", 1), None, bossa, dict(beat=.22))]})
# recorded sounds: part -> (time or word, shift in seconds, file, from, to, volume)
SOUNDS = {"E11b-rescue": [(("knocks", 1), -.1, "knock", .25, 1.4, 2.4), (("From", 1), .1, "knock", .25, 1.4, 2.6)], "L01-door": [(1.62, 0, "knock", .25, 1.4, 2.4), (("And", 1), 0, "knock", .25, 1.4, 2.6), (("And", 1), 1.2, "knock", .25, 1.4, 2.6)], "L03-game": [(("go", 1), -.3, "bark", .25, .62, .9)],
  "L09-suit": [(("Word", 2), -.4, "flock", .5, .6, 0.)], "L11-birds": [(("And", 1), .6, "caw", .45, 1.25, .5), (("Five", 2), -.1, "flock", .4, 2.4, 2.6), (("One", 2), 0, "flock", .4, 2.4, 1.8)],
  "L12-park": [(("calls", 1), .1, "elephant", .6, 1.8, .35), (("By", 2), .0, "elephant", 2.35, 3.3, .25)], "L14-zero": [(("barks", 1), .42, "bark", .25, .62, 1.1)],
  "L15-cat": [(("meowing", 1), .42, "meow", .05, .55, 1.6), (("door", 4), -.02, "knock", .25, 1.4, 2.4)], "L16-tag": [(("pigeons", 1), .5, "flock", .4, 1.4, .9), (("dog", 1), .45, "bark", .25, .62, .7), (("crow", 1), .5, "caw", .45, 1.1, .3)],
  "V2-forever": [(("back", 2), .3, "bark", .25, .62, .7)], "V5-crow": [(("forgot", 1), .25, "caw", .45, 1.25, .5)]}
