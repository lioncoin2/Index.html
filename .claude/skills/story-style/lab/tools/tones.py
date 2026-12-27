"""tones.py REF.mp4 OURS(.mp4 or frames dir) t x0,y0,x1,y1 [...] : mean colour of the same box in both (pixels of 720x1280)"""
import subprocess, sys, numpy as np, os
def fr(p, t):
    n = int(round(float(t) * 30)); a = ['-i', f'{p}/{n:04d}.jpg'] if os.path.isdir(p) else ['-i', p, '-vf', f"select=eq(n\\,{n})"]
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', *a, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout, np.uint8).reshape(1280, 720, 3)
r, o = fr(sys.argv[1], sys.argv[3]), fr(sys.argv[2], sys.argv[3])
for b in sys.argv[4:]:
    x0, y0, x1, y1 = map(int, b.split(',')); f = lambda i: i[y0:y1, x0:x1].reshape(-1, 3); print(b, 'ref', f(r).mean(0).round().astype(int), 'sd', f(r).std(0).round(1), '| ours', f(o).mean(0).round().astype(int), 'sd', f(o).std(0).round(1))
