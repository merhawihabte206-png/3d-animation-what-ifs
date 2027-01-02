"""rend.py <workers> <part> [part...]: 1080p picture with captions for each part -> stories/<part>/out/pic.mp4 (30 fps, no sound). rend.py --piece part a b i is used inside."""
import os, runpy, subprocess, sys, time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
R = Path(__file__).parent; os.chdir(R); sys.path[:0] = [str(R), str(R / "stories")]
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-threads", "1", "-crf", "16", "-vf", "scale=out_color_matrix=bt709,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-g", "60"]
if sys.argv[1] == "--piece":
    if sys.argv[2].startswith("V"): os.environ["VERT"] = "1"
    from engine.renderer import Renderer
    from overlay import Overlay
    n, a, b, i = sys.argv[2], *map(int, sys.argv[3:6]); s = runpy.run_path(f"stories/{n}/scene.py")["scene"]; r = Renderer(s, 1080, []); ov = Overlay(s, 1080)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920" if n.startswith("V") else "1920x1080", "-r", "30", "-i", "-", *ENC, f"stories/{n}/.parts/{i}.tmp.mp4"], stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write(ov.draw(r.draw(f).copy(), f / 30).tobytes())
    p.stdin.close(); rc = p.wait(); rc or os.replace(f"stories/{n}/.parts/{i}.tmp.mp4", f"stories/{n}/.parts/{i}.mp4"); sys.exit(rc)
W = int(sys.argv[1]); t0 = time.time(); jobs = []; env = dict(os.environ, LP_NUM_THREADS="1", OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
for n in sys.argv[2:]:
    s = runpy.run_path(f"stories/{n}/scene.py")["scene"]; N = len(s.frames()); d = R / f"stories/{n}/.parts"; d.mkdir(exist_ok=True); (R / f"stories/{n}/out").mkdir(exist_ok=True); k = max(1, round(N / 170)); c = [round(N * j / k) for j in range(k + 1)]; jobs += [(n, c[j], c[j + 1], j, k) for j in range(k)]
left = {n: [k for m, *_, k in jobs if m == n][0] for n in sys.argv[2:]}
def good(n, a, b, i):   # a finished piece from an earlier run, newer than the scene
    f = R / f"stories/{n}/.parts/{i}.mp4"
    if not f.exists() or f.stat().st_mtime < (R / f"stories/{n}/scene.py").stat().st_mtime: return False
    return subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=nb_frames", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout.strip() == str(b - a)
class OK: returncode = 0
def run(j):
    n, a, b, i, k = j; p = OK if good(n, a, b, i) else subprocess.run(["xvfb-run", "-a", "-s", "-screen 0 640x480x24", sys.executable, __file__, "--piece", n, str(a), str(b), str(i)], env=env, capture_output=True, text=True)
    if p.returncode: return print("FAILED", n, a, b, p.stderr[-600:], flush=True)
    left[n] -= 1
    if not left[n]:
        (R / f"stories/{n}/.parts/l.txt").write_text("".join(f"file '{x}.mp4'\n" for x in range(k))); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"stories/{n}/.parts/l.txt", "-c", "copy", f"stories/{n}/out/pic.mp4"], check=True); print("done", n, round(time.time() - t0), "s", flush=True)
with ThreadPoolExecutor(W) as ex: list(ex.map(run, jobs))
