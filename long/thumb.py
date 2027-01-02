"""thumb.py <part> <time> out.jpg "WORDS" "YELLOW": a 1920x1080 thumbnail from one moment, big Anton words at the bottom."""
import os, sys, runpy, cv2 as cv, numpy as np
R = os.path.dirname(os.path.abspath(__file__)); os.chdir(R); sys.path[:0] = [R, R + "/stories"]
from engine.renderer import Renderer
import overlay as O
n, t, out, a, b = sys.argv[1], float(sys.argv[2]), *sys.argv[3:6]; s = runpy.run_path(f"stories/{n}/scene.py")["scene"]; im = Renderer(s, 1080, []).draw(round(t * 30), still=True).copy()
h = cv.cvtColor(im, cv.COLOR_BGR2HSV).astype("f4"); h[..., 1] = np.clip(h[..., 1] * 1.12, 0, 255); h[..., 2] = np.clip(255 * (h[..., 2] / 255) ** .84 * 1.04, 0, 255); im = cv.cvtColor(h.astype("u1"), cv.COLOR_HSV2BGR)
size = int(sys.argv[6]) if len(sys.argv) > 6 else 300; x = O.text(a, size, "#ffffff", O.A, 24); y = O.text(b, size, "#ffe01f", O.A, 24); W = x.width + y.width + size // 8; g = np.linspace(0, 1, 420)[:, None, None]; im[-420:] = (im[-420:] * (1 - .55 * g)).astype("u1")
X = (1920 - W) / 2; Y = 1080 - x.height / 2 - 26; O.put(im, x, X + x.width / 2, Y); O.put(im, y, X + W - y.width / 2, Y); cv.imwrite(out, im, [cv.IMWRITE_JPEG_QUALITY, 92]); print(out, os.path.getsize(out))
