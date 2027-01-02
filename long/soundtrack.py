"""soundtrack.py out.wav part [part...]: one continuous sound track: voices + sound effects of every part + our own lute music, ducked under the voices, -14 LUFS."""
import inspect, json, os, runpy, sys, wave
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.io.wavfile import write
from scipy.ndimage import maximum_filter1d, uniform_filter1d
from scipy.signal import butter, lfilter, sosfilt, resample_poly
R = Path(__file__).parent; os.chdir(R); sys.path[:0] = [str(R), str(R / "stories")]
import engine.audio as EA
SR = 48000
src = inspect.getsource(EA.mix); i = src.index("    # Short pizzicato waltz."); ns = dict(vars(EA)); exec(src[:i].replace("def mix(scene, voice, frames, path):", "def foley(scene):") + "    return out\n", ns); foley = ns["foley"]
hz = lambda n: 440 * 2 ** ((n - 69) / 12)
@lru_cache(None)
def pluck(n, sec=2.2, bright=.5):
    """Gut string (Karplus-Strong) with a small wooden body."""
    f = hz(n); N = int(SR / f); g = np.random.default_rng(int(n * 7)); x = np.zeros(int(SR * sec)); b = g.uniform(-1, 1, N); b = lfilter([1 - .55 * (1 - bright)], [1, -.55 * (1 - bright)], b); b -= b.mean(); x[:N] = b
    d = .5 ** (1 / (f * (.55 + 60 / f))); y = lfilter([1], np.r_[1, np.zeros(N - 1), -d * .5, -d * .5], x)
    y = y + .25 * sosfilt(butter(2, [180, 420], fs=SR, btype="band", output="sos"), y); y *= np.minimum(1, np.arange(len(y)) / 60) * np.minimum(1, (len(y) - np.arange(len(y))) / 4000); return y / np.abs(y).max()
class Bed:
    def __init__(self, sec): self.o = np.zeros((int(sec * SR) + SR * 4, 2))
    def put(self, t, s, v=1., pan=0.):
        i = int(t * SR); 
        if i < 0 or i >= len(self.o): return
        s = s[:len(self.o) - i]; self.o[i:i + len(s)] += v * s[:, None] * np.sqrt([.5 - .4 * pan, .5 + .4 * pan])
    def drum(self, t, v=.5, f=70): u = np.arange(int(.35 * SR)) / SR; self.put(t, np.sin(2 * np.pi * np.cumsum(f * (1 + 1.2 * np.exp(-u * 40))) / SR) * np.exp(-u * 11), v)
    def tam(self, t, v=.12): u = np.arange(int(.12 * SR)) / SR; g = np.random.default_rng(int(t * 100) % 999); self.put(t, sosfilt(butter(2, [5200, 11000], fs=SR, btype="band", output="sos"), g.normal(size=len(u))) * np.exp(-u * 38), v, .3)
GS = [(69,1),(72,2),(74,1),(76,1.5),(77,.5),(76,1),(74,2),(71,1),(67,1.5),(69,.5),(71,1),(72,2),(69,1),(69,1.5),(68,.5),(69,1),(71,2),(68,1),(64,2),(69,1),(72,2),(74,1),(76,1.5),(77,.5),(76,1),(74,2),(71,1),(67,1.5),(69,.5),(71,1),(72,1.5),(71,.5),(69,1),(68,1.5),(66,.5),(68,1),(69,3),(69,3),
      (79,3),(79,1.5),(78,.5),(76,1),(74,2),(71,1),(67,1.5),(69,.5),(71,1),(72,2),(69,1),(69,1.5),(68,.5),(69,1),(71,2),(68,1),(64,3),(79,3),(79,1.5),(78,.5),(76,1),(74,2),(71,1),(67,1.5),(69,.5),(71,1),(72,1.5),(71,.5),(69,1),(68,1.5),(66,.5),(68,1),(69,3),(69,2)]
AM, G_, E_, C_, F_, DM = [45,52,57,60,64], [43,50,55,59,62], [40,47,52,56,59], [48,55,60,64,67], [41,48,53,57,60], [38,45,50,53,57]
GC = [AM,G_,AM,E_,AM,G_,"ae",AM,C_,G_,AM,E_,C_,G_,"ae",AM]
def greensleeves(b, t0, t1, beat=.3, v=1., tr=0, drums=False):
    """6/8, beat = one eighth-note-group third."""
    t, k = t0 - beat, 0
    while t < t1:
        n, d = GS[k % len(GS)]
        if t >= t0 - .01: b.put(t, pluck(n + tr, 2.4, .7), .5 * v, -.25)
        t += d * beat; k += 1
    t, k = t0, 0
    while t < t1:
        ch = GC[k % 16]
        for half in (0, 1):
            c = (AM if half == 0 else E_) if ch == "ae" else ch
            for j, z in enumerate((0, 2, 3)): 
                x = t + (half * 3 + j) * beat
                if x < t1: b.put(x, pluck(c[z] + tr, 2., .35), (.34 if j == 0 else .2) * v, .3)
            if drums and t + half * 3 * beat < t1: b.drum(t + half * 3 * beat, .35 * v); b.tam(t + (half * 3 + 2) * beat, .07 * v)
        t += 6 * beat; k += 1
def dance(b, t0, t1, beat=.2, v=1., tr=0, seed=1):
    """Our own little court dance, 4/4, plucked and bouncy."""
    G, F, C, D, E = [43,50,55,59,62], [41,48,53,57,60], [48,52,55,60,64], [38,45,50,54,57], [40,47,52,55,59]
    ch = [G, F, C, G, E, C, D, G]; mel = [[67,None,71,74,None,71,67,None],[65,None,69,72,None,69,65,None],[64,None,67,72,71,69,67,None],[67,69,71,67,62,None,62,None],[64,None,67,71,None,67,64,None],[72,None,71,69,67,None,64,None],[66,67,69,66,62,None,66,None],[67,None,62,None,55,None,None,None]]
    t, k = t0, 0
    while t < t1:
        c, m = ch[k % 8], mel[k % 8]
        for j in range(8):
            x = t + j * beat
            if x >= t1: break
            if j % 4 == 0: b.put(x, pluck(c[0] + tr, 1.4, .3), .38 * v, .1); b.drum(x, .22 * v)
            if j % 4 == 2: [b.put(x + .008 * q, pluck(z + tr, .8, .4), .13 * v, .35) for q, z in enumerate(c[2:])]; b.tam(x, .06 * v)
            if m[j]: b.put(x, pluck(m[j] + tr + (12 if (k // 8) % 2 and j % 4 == 0 else 0), 1.2, .75), .4 * v, -.3)
        t += 8 * beat; k += 1
def tender(b, t0, t1, beat=.42, v=1., tr=0):
    ch = [AM, F_, C_, G_, AM, F_, E_, AM]; t, k = t0, 0
    while t < t1:
        c = ch[k % 8]
        for j, z in enumerate((0, 2, 3, 4, 3, 2)):
            if t + j * beat < t1: b.put(t + j * beat, pluck(c[z] + tr + (12 if j == 3 else 0), 3., .35), (.4 if j == 0 else .26) * v, -.3 + .12 * j)
        t += 6 * beat; k += 1
def tension(b, t0, t1, beat=.34, v=1., tr=0):
    n = int((t1 - t0) * SR); u = np.arange(n) / SR; dr = sum(np.sin(2 * np.pi * hz(33 + tr + o) * u * (1 + .0008 * o)) / (1 + o / 12) for o in (0, 7, 12)) * (.6 + .4 * np.sin(u * .9)) * np.minimum(1, np.minimum(u / .8, (u[-1] - u) / .6)); b.put(t0, dr, .07 * v)
    t, k = t0, 0
    while t < t1:
        b.put(t, pluck([45, 45, 48, 45, 44, 45, 41, 44][k % 8] + tr, .7, .2), .3 * v, -.1)
        if k % 4 == 0: b.drum(t, .5 * v, 52); b.drum(t + .2, .3 * v, 48)
        t += beat; k += 1
def chase(b, t0, t1, beat=.13, v=1., tr=0):
    t, k = t0, 0; ch = [AM, AM, G_, E_]
    while t < t1:
        c = ch[(k // 8) % 4]; b.put(t, pluck(c[[0, 2, 3, 2, 4, 3, 2, 3][k % 8]] + tr + (12 if k % 8 in (4,) else 0), .6, .6), (.34 if k % 4 == 0 else .22) * v, -.3 + .6 * (k % 2))
        if k % 4 == 0: b.drum(t, .4 * v, 62)
        if k % 2: b.tam(t, .05 * v)
        t += beat; k += 1
# part -> list of (from, to, piece, kwargs); times in seconds or a spoken word ("word", n)
MUSIC = {"01-pick": [(1.0, ("February", 1), dance, {}), (("February", 1), ("So", 2), tension, {}), (("So", 2), None, chase, {})], "02-clock": [(0, ("That's", 1), tension, {}), (("That's", 1), None, dance, {})], "03-box": [(0, ("There's", 2), tender, {}), (("There's", 2), None, tension, {})],
  "04-tour": [(0, None, dance, dict(beat=.17))], "05-wife1": [(0, ("Then", 1), greensleeves, dict(beat=.22, drums=True)), (("Then", 1), ("He", 3), dance, {}), (("He", 3), None, tender, {})], "06-cards": [(0, ("HA", 1), tension, {}), (("HA", 1), None, dance, dict(beat=.16))],
  "07-wife2": [(0, ("Three", 1), dance, dict(tr=2)), (("Three", 1), None, tender, {})], "08-song": [(0, ("Ohhhh", 1), greensleeves, dict(beat=.3)), (("Your", 1), ("You", 2), tension, {}), (("You", 2), None, dance, dict(beat=.16))], "09-wife3": [(0, ("When", 1), tender, dict(tr=3)), (("When", 1), None, tender, {})],
  "10-armor": [(0, ("Do", 1), dance, {}), (("That's", 1), ("You", 1), tension, {}), (("KNEW", 1), None, chase, {})], "11-wife4": [(0, None, greensleeves, dict(beat=.21, tr=3, drums=True))], "12-okay": [(0, ("Okay", 2), dance, {}), (("Nobody", 1), ("Nobody", 2), tension, {}), (("Nobody", 2), None, dance, dict(beat=.17))],
  "13-wife5": [(0, None, tender, dict(beat=.46))], "14-search": [(0, ("Search", 1), tension, {}), (("Search", 1), ("The", 8), chase, {}), (("The", 8), ("Nothing", 1), greensleeves, dict(beat=.26)), (("Nothing", 1), None, dance, {})], "15-wife6": [(0, ("Best", 1), dance, dict(tr=2)), (("Best", 1), None, greensleeves, dict(beat=.2, drums=True))],
  "16-paper": [(0, ("And", 2), dance, {}), (("And", 2), ("RUN", 1), tension, {}), (("RUN", 1), None, chase, {})], "17-night": [(0, ("Is", 2), tension, {}), (("Then", 1), None, tender, dict(tr=3))], "18-garden": [(0, ("He", 1), dance, {}), (("He", 1), ("KNAVE", 1), tension, dict(beat=.25)), (("That's", 1), None, dance, dict(beat=.16))],
  "19-zero": [(0, ("Zero", 1), tender, dict(beat=.5)), (("They", 1), None, tender, dict(beat=.5, tr=-2))], "20-okay": [(0, ("And", 3), dance, dict(beat=.16)), (("And", 3), None, tension, {})], "21-me": [(.1, None, greensleeves, dict(beat=.2, tr=3, drums=True))]}
import modern_music as MM
MUSIC.update(MM.MUSIC)
@lru_cache(None)
def sound(n):
    from scipy.io import wavfile
    return wavfile.read(f"/home/user/long/voice/sfx/{n}.wav")[1] / 32768
def main(out, parts, stems=False):
    S = {n: runpy.run_path(f"stories/{n}/scene.py")["scene"] for n in parts}; L = [round(s.length * 30) for s in S.values()]; T = np.r_[0, np.cumsum(L)] / 30; N = int(round(T[-1] * SR)); vo, fx = np.zeros(N), np.zeros((N, 2)); bed = Bed(T[-1])
    for n, t0, ln in zip(parts, T, L):
        w = wave.open(f"stories/{n}/voice.wav"); a = np.frombuffer(w.readframes(w.getnframes()), "<i2") / 32768; a = resample_poly(a, 160, 147); i = int(round(t0 * SR)); k = min(len(a), int(ln / 30 * SR), N - i); vo[i:i + k] += a[:k]
        f = foley(S[n]); k = min(len(f), N - i); fx[i:i + k] += f[:k]; W = json.load(open(f"stories/{n}/words.json")); z = lambda q: "".join(c for c in q.lower() if c.isalnum())
        def at(x):
            if x is None: return ln / 30
            if not isinstance(x, tuple): return x
            return [q["s"] for q in W if z(q["w"]) == z(x[0])][x[1] - 1] - .05
        for a0, sh, nm, c0, c1, v in MM.SOUNDS.get(n, []):
            q = sound(nm)[int(c0 * SR):int(c1 * SR)] * v; q = q * np.minimum(1, np.minimum(np.arange(len(q)) / 200, (len(q) - np.arange(len(q))) / 1800)); j = int((t0 + at(a0) + sh) * SR); q = q[:max(0, N - j)]; fx[j:j + len(q)] += q[:, None]
        for a0, a1, fn, kw in MUSIC.get(n, []): fn(bed, t0 + at(a0), t0 + at(a1), **kw)
    m = bed.o[:N]; r = lambda x: np.sqrt(np.mean(x[np.abs(x).max(-1) > 1e-4] ** 2)) if x.ndim > 1 else np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)); m = m * (r(vo) * 10 ** (-13 / 20) / r(m))
    env = uniform_filter1d(np.maximum(maximum_filter1d(np.abs(vo), 9601), 0), 7201); duck = 1 - .58 * np.clip(env / .12, 0, 1); m = m * duck[:, None]; y = vo[:, None] + fx * .95 + m
    for a in range(3):
        lv, _ = EA._meter(["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-"], y.astype("<f4").tobytes())
        if a and abs(lv + 14) < .4: break
        y *= 10 ** ((-14 - lv) / 20); pk = maximum_filter1d(np.abs(y).max(1), 1201); y *= uniform_filter1d(np.minimum(1, .8 / np.maximum(pk, 1e-4)), 741)[:, None]
    write(out, SR, (y * 32767).astype("<i2")); print(out, round(T[-1], 2), "s", "voice/music dB", round(20 * np.log10(r(vo) / r(m)), 1), "loudness", lv)
if __name__ == "__main__": main(sys.argv[1], sys.argv[2:])
