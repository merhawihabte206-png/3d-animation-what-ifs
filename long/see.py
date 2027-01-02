"""see.py <part> [t1 t2 ...]  Draws those moments (or, with no times, 2 pictures of every shot) with captions into stories/<part>/out/see-N.jpg and prints one line per shot."""
import os, sys, runpy, numpy as np, cv2 as cv
R = os.path.dirname(os.path.abspath(__file__)); os.chdir(R); sys.path[:0] = [R, R + "/stories"]
if sys.argv[1].startswith("V"): os.environ["VERT"] = "1"
from engine.renderer import Renderer
from overlay import Overlay
n = sys.argv[1]; s = runpy.run_path(f"stories/{n}/scene.py")["scene"]; os.makedirs(f"stories/{n}/out", exist_ok=True); N = len(s.frames()); B = [x.start for x in s.shots] + [s.length]; ts = [float(x) for x in sys.argv[2:]]; auto = not ts
if auto: ts = [v for a, b in zip(B, B[1:]) for v in (a + min(.35, (b - a) * .25), b - min(.3, (b - a) * .2))]
VT = "VERT" in os.environ; r = Renderer(s, 540, []); ov = Overlay(s, 540); ims = []
for t in ts:
    f = min(round(t * 30), N - 1); im = ov.draw(r.draw(f, still=True).copy(), f / 30); L = f"{t:.1f}s {s.shot(f).name}"; cv.putText(im, L, (8, 24), 0, .7, (0, 0, 0), 4); cv.putText(im, L, (8, 24), 0, .7, (255, 255, 255), 2); ims.append(im if len(ts) <= 4 else cv.resize(im, (360, 640) if VT else (640, 360), interpolation=cv.INTER_AREA))
for p in [x for x in os.listdir(f"stories/{n}/out") if x.startswith("see-")]: os.remove(f"stories/{n}/out/{p}")
c, per = (4, 8) if VT else (2, 8)
for k in range(0, len(ims), per):
    g = ims[k:k + per]; g += [np.zeros_like(ims[0])] * (-len(g) % c); cv.imwrite(f"stories/{n}/out/see-{k // per + 1}.jpg", np.vstack([np.hstack(g[i:i + c]) for i in range(0, len(g), c)]), [cv.IMWRITE_JPEG_QUALITY, 86])
print(f"{n}: {s.length:.1f}s, {len(s.shots)} shots, {len(ims)} pictures in {(len(ims) + per - 1) // per} files: stories/{n}/out/see-1.jpg ...")
if auto:
    for i, (x, a, b) in enumerate(zip(s.shots, B, B[1:])):
        w = []; 
        if b - a > 4.4: w.append("TOO LONG: split it or change the camera")
        if b - a < .7: w.append("TOO SHORT")
        if np.abs(ims[2 * i].astype("i2") - ims[2 * i + 1]).mean() < 2.2: w.append("ALMOST NOTHING MOVES")
        print(f"  {a:6.2f}-{b:6.2f} {x.name:<16} {' | '.join(w) or 'ok'}")
