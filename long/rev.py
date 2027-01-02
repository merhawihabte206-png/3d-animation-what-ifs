"""rev.py <part>: one sheet with one picture per shot (at 60% of the shot) -> stories/<part>/out/rev.jpg"""
import os, sys, runpy, numpy as np, cv2 as cv
R = os.path.dirname(os.path.abspath(__file__)); os.chdir(R); sys.path[:0] = [R, R + "/stories"]
VT = sys.argv[1].startswith("V")
if VT: os.environ["VERT"] = "1"
from engine.renderer import Renderer
from overlay import Overlay
for n in sys.argv[1:]:
    s = runpy.run_path(f"stories/{n}/scene.py")["scene"]; N = len(s.frames()); B = [x.start for x in s.shots] + [s.length]
    r = Renderer(s, 540, []); ov = Overlay(s, 540); ims = []
    for a, b in zip(B, B[1:]):
        f = min(round((a + .62 * (b - a)) * 30), N - 1); im = cv.resize(ov.draw(r.draw(f, still=True).copy(), f / 30), (360, 640) if VT else (640, 360), interpolation=cv.INTER_AREA); L = f"{f/30:.1f} {s.shot(f).name}"; cv.putText(im, L, (6, 20), 0, .6, (0, 0, 0), 4); cv.putText(im, L, (6, 20), 0, .6, (255, 255, 255), 1); ims.append(im)
    ims += [np.zeros_like(ims[0])] * (-len(ims) % (7 if VT else 4)); cv.imwrite(f"stories/{n}/out/rev.jpg", np.vstack([np.hstack(ims[i:i + (7 if VT else 4)]) for i in range(0, len(ims), 7 if VT else 4)]), [cv.IMWRITE_JPEG_QUALITY, 82]); print(n, len(s.shots), flush=True)
