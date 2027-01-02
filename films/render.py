"""Render one story at 1080x1920 in parallel pieces, one process per shot group. usage: render.py <story> [workers]"""
import json, os, runpy, subprocess, sys, time
from pathlib import Path
R = Path(__file__).parent; sys.path[:0] = [str(R), str(R / "stories")]
n = sys.argv[1]; D = R / "stories" / n; tmp = D / ".parts"; tmp.mkdir(exist_ok=True)
if len(sys.argv) > 3:
    a, b, i = map(int, sys.argv[2:5]); os.chdir(R)
    from engine.renderer import Renderer
    from engine.audio import ffmpeg
    s = runpy.run_path(f"stories/{n}/scene.py")["scene"]; r = Renderer(s, 1080, [])
    p = subprocess.Popen([ffmpeg(), "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-threads", "1", "-crf", "17", "-vf", "scale=out_color_matrix=bt709,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(tmp / f"{i}.mp4")], stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write(r.draw(f).tobytes())
    p.stdin.close(); sys.exit(p.wait())
os.chdir(R)
from engine.audio import ffmpeg, mix
s = runpy.run_path(f"stories/{n}/scene.py")["scene"]; N = len(s.frames()); W = int(sys.argv[2]) if len(sys.argv) > 2 else 2; t = time.time()
cut = [round(N * k / W) for k in range(W + 1)]; env = dict(os.environ, LP_NUM_THREADS="1" if W > 1 else "4", OMP_NUM_THREADS="1")
ps = [subprocess.Popen(["xvfb-run", "-a", "-s", "-screen 0 640x480x24", sys.executable, __file__, n, str(cut[k]), str(cut[k + 1]), str(k)], env=env) for k in range(W)]
if any(p.wait() for p in ps): sys.exit("render failed")
mix(s, D / "voice.mp3", s.frames(), tmp / "mix.wav"); (tmp / "l.txt").write_text("".join(f"file '{k}.mp4'\n" for k in range(W)))
subprocess.run([ffmpeg(), "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(tmp / "l.txt"), "-i", str(tmp / "mix.wav"), "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(D / "out" / "preview.mp4")], check=True)
print(f"stories/{n}/out/preview.mp4", N, "frames", round(time.time() - t), "s")
