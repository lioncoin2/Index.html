#!/usr/bin/env python3
"""score.py REF.mp4 OURS.mp4 [STEP] : how near is a rebuild, and where is it worst?

Every STEP seconds (0.5) both frames are cut into their two panels, made small and blurred
(position of small things does not matter, shape and colour of the picture do), then:
  colour = mean distance in Lab, 0 is the same, below 8 is near, above 15 is a visible difference
  shape  = SSIM on grey, 1 is the same
It finds the worst moments. It does not judge beauty: the eye and the judge do that.
"""
import subprocess, sys, numpy as np, cv2
W, H = 180, 320
def frames(p, step):
    vf = f"scale=in_color_matrix=bt709:out_color_matrix=bt709,fps=30,select='not(mod(n\\,{max(1, round(step * 30))}))',scale={W}:{H}:flags=area"
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', vf, '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.uint8).reshape(-1, H, W, 3)
def ssim(a, b):
    a, b = a.astype(np.float32), b.astype(np.float32); g = lambda x: cv2.GaussianBlur(x, (0, 0), 3); ma, mb = g(a), g(b)
    va, vb, c = g(a * a) - ma * ma, g(b * b) - mb * mb, g(a * b) - ma * mb
    return float(np.mean((2 * ma * mb + 6.5) * (2 * c + 58.5) / ((ma * ma + mb * mb + 6.5) * (va + vb + 58.5))))
def main():
    ref, our = sys.argv[1:3]; step = float(sys.argv[3]) if len(sys.argv) > 3 else .5; A, B = frames(ref, step), frames(our, step); rows = []
    for i in range(min(len(A), len(B))):
        for name, s in (('bad', slice(0, H // 2 - 1)), ('good', slice(H // 2 + 1, H))):
            a, b = (cv2.GaussianBlur(x[i][s], (0, 0), 2.5) for x in (A, B)); la, lb = (cv2.cvtColor(x.astype(np.float32) / 255, cv2.COLOR_BGR2LAB) for x in (a, b))
            rows.append((i * step, name, float(np.mean(np.linalg.norm(la - lb, axis=2))), ssim(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.cvtColor(b, cv2.COLOR_BGR2GRAY))))
    c, q = np.array([r[2] for r in rows]), np.array([r[3] for r in rows]); print(f'mean colour {c.mean():.1f}  mean shape {q.mean():.2f}  ({len(rows)} panels)')
    for t, n, x, y in sorted(rows, key=lambda r: r[2] / 10 - r[3] * 2, reverse=True)[:8]: print(f'  {t:5.1f} s {n:4s} colour {x:5.1f}  shape {y:.2f}')
try: main()
except BrokenPipeError: sys.stderr.close()  # output cut by head
