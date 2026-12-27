"""tilt.py FILM.mp4 [FROM TO] : how far the red vessel falls from the left to the right edge (px), and the thickness left and right. Shows a camera that turns slowly round the section."""
import cv2, sys, numpy as np
c = cv2.VideoCapture(sys.argv[1]); a, b = (float(x) for x in (sys.argv[2:4] or (3, 16.5)))
for t in np.arange(a, b, 1.5):
    c.set(1, int(t * 30)); ok, f = c.read()
    if not ok: break
    out = []
    for y0 in (0, 643):
        p = f[y0 + 380:y0 + 637].astype(int); m = (p[..., 2] > 170) & (p[..., 1] < 75) & (p[..., 0] < 90); X, Y, W = [], [], []
        for x in range(0, 720, 6):
            ys = np.where(m[:, x])[0]
            if 5 < len(ys) < 45: X.append(x); Y.append(ys.mean() + 380); W.append(len(ys))
        X, Y, W = map(np.array, (X, Y, W))
        if len(X) < 40: out.append('   --   '); continue
        best = min((np.linalg.lstsq(np.c_[np.ones(len(X)), X, np.sin(X * 6.2832 / L), np.cos(X * 6.2832 / L)], Y, rcond=None) + (L,) for L in range(240, 400, 8)), key=lambda q: q[1][0] if len(q[1]) else 1e9); k = best[0]
        out.append('fall %4.0f mid %4.0f wave %3.0f long %3d thick %4.1f/%4.1f' % (k[1] * 720, k[0] + k[1] * 360, np.hypot(k[2], k[3]), best[4], W[X < 200].mean() if (X < 200).any() else 0, W[X > 520].mean() if (X > 520).any() else 0))
    print('%5.1f  %s  |  %s' % (t, *out))
