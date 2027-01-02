"""thumb2.py <part> <time> out.jpg "LINE1|LINE2" cx cy size [tailx taily]: thumbnail with one big comic speech bubble."""
import os, sys, runpy, cv2 as cv, numpy as np
R = os.path.dirname(os.path.abspath(__file__)); os.chdir(R); sys.path[:0] = [R, R + "/stories"]
from engine.renderer import Renderer
import overlay as O
n, t, out, words = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4].split("|"); cx, cy, size = map(int, sys.argv[5:8]); tail = tuple(map(int, sys.argv[8:10])); w1 = int(os.environ.get("W", 1080))
s = runpy.run_path(f"stories/{n}/scene.py")["scene"]; im = Renderer(s, 1080, []).draw(round(t * 30), still=True).copy()
h = cv.cvtColor(im, cv.COLOR_BGR2HSV).astype("f4"); h[..., 1] = np.clip(h[..., 1] * 1.12, 0, 255); h[..., 2] = np.clip(255 * (h[..., 2] / 255) ** .84 * 1.04, 0, 255); im = cv.cvtColor(h.astype("u1"), cv.COLOR_HSV2BGR)
L = [O.text(w, size, "#e0182d" if i == 0 else "#14101a", O.A, 0) for i, w in enumerate(words)]; W = max(x.width for x in L) + 90; H = int(size * .98 * len(L)) + 56; x0, y0, x1, y1 = cx - W // 2, cy - H // 2, cx + W // 2, cy + H // 2
def blob(g, col):
    r = 62; a = np.zeros(im.shape[:2], "u1"); cv.rectangle(a, (x0 + r, y0), (x1 - r, y1), 255, -1); cv.rectangle(a, (x0, y0 + r), (x1, y1 - r), 255, -1); [cv.circle(a, (x, y), r, 255, -1, cv.LINE_AA) for x in (x0 + r, x1 - r) for y in (y0 + r, y1 - r)]
    bx = int(np.clip(tail[0] - 60 if tail[0] > cx else tail[0] + 60, x0 + 90, x1 - 90)); cv.fillPoly(a, [np.array([(bx - 62, y1 - 8), (bx + 62, y1 - 8), tail])], 255, cv.LINE_AA)
    if g: a = cv.dilate(a, cv.getStructuringElement(cv.MORPH_ELLIPSE, (2 * g + 1,) * 2))
    k = a[..., None] / 255.; im[:] = (im * (1 - k) + np.array(col) * k).astype("u1")
blob(15, (26, 16, 20)); blob(0, (255, 255, 255))
for i, x in enumerate(L): O.put(im, x, cx, int(cy + (i - (len(L) - 1) / 2) * size * .98))
cv.imwrite(out, im, [cv.IMWRITE_JPEG_QUALITY, 92]); print(out, os.path.getsize(out))
