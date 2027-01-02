"""look.py <story> [step] [from] [to]: contact sheets of the scene (540 stills) in stories/<story>/out/look-N.jpg"""
import os, sys, runpy, numpy as np, cv2 as cv
R = os.path.dirname(os.path.abspath(__file__)); os.chdir(R); sys.path[:0] = [R, R + "/stories"]
from engine.renderer import Renderer
n = sys.argv[1]; st = float(sys.argv[2]) if len(sys.argv) > 2 else .5; s = runpy.run_path(f"stories/{n}/scene.py")["scene"]
a = float(sys.argv[3]) if len(sys.argv) > 3 else 0; b = float(sys.argv[4]) if len(sys.argv) > 4 else s.length
r = Renderer(s, 540, []); T = np.arange(a + .02, b, st); ims = []
for t in T:
    im = cv.resize(r.draw(min(round(t * 30), len(s.frames()) - 1), still=True), (270, 480), interpolation=cv.INTER_AREA)
    cv.line(im, (0, 307), (6, 307), (0, 0, 255), 2); cv.putText(im, f"{t:.1f} {s.shot(round(t*30)).name}", (6, 18), 0, .5, (0, 0, 0), 3); cv.putText(im, f"{t:.1f} {s.shot(round(t*30)).name}", (6, 18), 0, .5, (255, 255, 255), 1); ims.append(im)
for k in range(0, len(ims), 21):
    g = ims[k:k + 21]; g += [np.zeros_like(ims[0])] * (-len(g) % 7); cv.imwrite(f"stories/{n}/out/look-{k // 21}.jpg", np.vstack([np.hstack(g[i:i + 7]) for i in range(0, len(g), 7)]), [cv.IMWRITE_JPEG_QUALITY, 88])
print(len(ims), "frames,", (len(ims) + 20) // 21, "sheets")
