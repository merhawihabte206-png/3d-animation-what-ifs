"""Re-render parts of a finished story and put them into its preview. usage: splice.py <story> <from> <to> [<from> <to> ...] (frames)"""
import subprocess, sys, os
from pathlib import Path
R = Path(__file__).parent; n = sys.argv[1]; v = list(map(int, sys.argv[2:])); rs = list(zip(v[::2], v[1::2])); D = R / "stories" / n; old = D / "out/preview.mp4"; new = D / "out/new.mp4"
ps = [subprocess.Popen(["xvfb-run", "-a", "-s", "-screen 0 640x480x24", sys.executable, str(R / "render.py"), n, str(a), str(b), str(10 + i)], env=dict(os.environ, LP_NUM_THREADS="1")) for i, (a, b) in enumerate(rs)]
if any(p.wait() for p in ps): sys.exit("render failed")
f, lab, at = "", "", 0
for i, (a, b) in enumerate(rs):
    f += f"[0:v]trim=start_frame={at}:end_frame={a},setpts=PTS-STARTPTS[o{i}];[{i + 1}:v]setpts=PTS-STARTPTS[n{i}];"; lab += f"[o{i}][n{i}]"; at = b
f += f"[0:v]trim=start_frame={at},setpts=PTS-STARTPTS[z];{lab}[z]concat=n={2 * len(rs) + 1}:v=1:a=0[v]"
ins = sum((["-i", str(D / f".parts/{10 + i}.mp4")] for i in range(len(rs))), [])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(old), *ins, "-filter_complex", f, "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-preset", "fast", "-crf", "15", "-pix_fmt", "yuv420p", "-r", "30", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "copy", "-movflags", "+faststart", str(new)], check=True)
c = lambda p: subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout.strip()
assert c(old) == c(new), (c(old), c(new)); new.replace(old); print("spliced", n, rs, c(old), "frames")
