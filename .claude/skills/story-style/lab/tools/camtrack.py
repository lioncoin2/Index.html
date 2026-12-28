#!/usr/bin/env python3
"""camtrack.py VIDEO FROM TO [good|bad] [ZOOM_AT_FROM]: the camera of a film, measured from the picture: zoom and way of the picture centre every 0.2 s.
Prints keys for glide(): zoom, look x, look y (units of the lab, 100 px = 1 at zoom 1). Compare a reference and its rebuild with the same call; speeds must rise and fall once per move, never stop in between."""
import cv2, numpy as np, sys
def track(p, a, b, side='good', z0=1., st=3):
    c = cv2.VideoCapture(p); H = int(c.get(4)); s = slice(H // 2 + 6, H) if side == 'good' else slice(0, H // 2 - 6); c.set(1, round(a * 30)); prev = None; out = [(a, z0, 0., 0., 0.)]; z = z0; X = Y = 0.; W = c.get(3)
    for i in range(round(a * 30), round(b * 30) + 1):
        ok, f = c.read()
        if not ok: break
        if (i - round(a * 30)) % st: continue
        g = cv2.cvtColor(f, 6)[s]
        if prev is not None:
            q = cv2.goodFeaturesToTrack(prev, 700, .005, 6); r, k, _ = cv2.calcOpticalFlowPyrLK(prev, g, q, None, winSize=(31, 31)); k = k[:, 0] == 1; M, _ = cv2.estimateAffinePartial2D(q[k], r[k], ransacReprojThreshold=1.5); v = np.hypot(M[0, 0], M[1, 0]); e = M @ np.array([W / 2, g.shape[0] / 2, 1]); u = 100 * W / 720
            X -= (e[0] - W / 2) / u / z; Y += (e[1] - g.shape[0] / 2) / u / z; z *= v; out.append((i / 30, z, X, Y, (v - 1) * 100))
        prev = g
    return np.array(out)
if __name__ == '__main__':
    a = sys.argv; o = track(a[1], float(a[2]), float(a[3]), a[4] if len(a) > 4 else 'good', float(a[5]) if len(a) > 5 else 1.)
    print('speed, % per 0.1 s:', ' '.join(f'{v:.1f}' for v in o[1:, 4]))
    for n, k in (('zoom', 1), ('look x', 2), ('look y', 3)): print(n, ', '.join(f'{q[0]:.1f}, {q[k]:.3f}' for q in o[::2]))
