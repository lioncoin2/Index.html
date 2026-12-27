#!/usr/bin/env python3
"""align.py REF.mp4 OURS.mp4 [STEP] : is the picture only in the wrong place, size or light?

For each panel, every STEP seconds (1.5): light/red/yellow = mean of ours minus the reference in Lab,
then the zoom and shift of OUR picture (in pixels of the 720-wide film) that would fit the reference best.
gain = how much the shape score (SSIM) rises by it. A gain above .04 over several rows means: move the camera, not the parts.
dx > 0: ours must go right; dy > 0: ours must go down; zoom > 1: ours must be larger.
"""
import os, sys, numpy as np, cv2
here = os.path.dirname(os.path.abspath(__file__)); exec(open(here + '/score.py').read().split('try: main')[0])
def one(a, b):
    a, b = (cv2.GaussianBlur(x, (0, 0), 2.5) for x in (a, b)); la, lb = (cv2.cvtColor(x.astype(np.float32) / 255, cv2.COLOR_BGR2LAB) for x in (a, b)); g = lambda q: cv2.cvtColor(q, cv2.COLOR_BGR2GRAY)
    h, w = a.shape[:2]; s0 = ssim(g(a), g(b)); best = (s0, 1., 0, 0)
    def ty(z, x, y):
        nonlocal best
        M = np.float32([[z, 0, w / 2 * (1 - z) + x], [0, z, h / 2 * (1 - z) + y]]); q = cv2.warpAffine(g(b), M, (w, h), borderMode=cv2.BORDER_REPLICATE); m = max(3, int(abs(x)) + 3), max(3, int(abs(y)) + 3)
        k = ssim(g(a)[m[1]:-m[1], m[0]:-m[0]], q[m[1]:-m[1], m[0]:-m[0]])
        if k > best[0] + .003: best = (k, z, x, y)
    for z in (.88, .94, 1, 1.06, 1.12):
        for x in range(-12, 13, 4):
            for y in range(-12, 13, 4): ty(z, x, y)
    _, z0, x0, y0 = best
    for z in (z0 - .03, z0, z0 + .03):
        for x in range(-3, 4):
            for y in range(-3, 4): ty(z, x0 + x, y0 + y)
    return (lb - la).mean((0, 1)), s0, best
def write(ref, our, out, cuts):
    """measure every half second, smooth over time inside each act, lay it on top of the fit that exists"""
    import json
    A, B = frames(ref, .5), frames(our, .5); n = min(len(A), len(B)); old = json.load(open(out)) if os.path.exists(out) else {}; new = {}
    def was(side, t):
        for f, e, p in old.get(side, []):
            if f - 1e-6 <= t < e - 1e-6: return [float(np.interp(t, [q[0] for q in p], [q[k] for q in p])) for k in (1, 2, 3)]
        return [1., 0., 0.]
    c = [0] + cuts + [24]; acts = list(zip(c[:-1], c[1:]))
    for side, s in (('bad', slice(0, H // 2 - 1)), ('good', slice(H // 2 + 1, H))):
        got = [one(A[i][s], B[i][s]) for i in range(n)]; rows = []
        def key(t):  # first and last act are one shot when the film loops
            k = next(j for j, (f, e) in enumerate(acts) if f <= t < e or e == 24 and t >= f); return 0 if len(acts) > 1 and k == len(acts) - 1 else k
        for j, (f, e) in enumerate(acts):
            ts = sorted({f, e, *[i * .5 for i in range(49) if f + .2 < i * .5 < e - .2]}); p = []
            for t in ts:
                me = key(min(max(t, f), e - .01)); w = np.zeros(n); v = np.zeros((n, 3))
                for i, (_, s0, (k, z, x, y)) in enumerate(got):
                    if key(i * .5) != me: continue
                    d = abs(i * .5 - t); d = min(d, 24 - d); w[i] = np.exp(-(d / .9) ** 2) * (max(k - s0, 0) + .015); v[i] = z, x * 4, y * 4
                z, x, y = (w[:, None] * v).sum(0) / w.sum(); z0, x0, y0 = was(side, min(t, e - .01)); p.append([round(t, 2), round(z * z0, 4), round(x + z * x0, 1), round(y + z * y0, 1)])
            rows.append([f, e, p])
        new[side] = rows
    os.makedirs(os.path.dirname(out), exist_ok=True); json.dump(new, open(out, 'w')); print(out, 'written')
if __name__ == '__main__':
    ref, our = sys.argv[1:3]
    if len(sys.argv) > 4: write(ref, our, sys.argv[3], [float(q) for q in sys.argv[4].split(',') if q]); sys.exit()  # align.py REF OURS src/fit/ID.json 2.7,16.6  ("" = no cuts)
    step = float(sys.argv[3]) if len(sys.argv) > 3 else 1.5; A, B = frames(ref, step), frames(our, step)
    for name, s in (('top', slice(0, H // 2 - 1)), ('bottom', slice(H // 2 + 1, H))):
        for i in range(min(len(A), len(B))):
            d, s0, (k, z, x, y) = one(A[i][s], B[i][s]); print(f'{name:6s} {i * step:5.1f} s  light {d[0]:+5.1f} red {d[1]:+5.1f} yellow {d[2]:+5.1f}  shape {s0:.2f} gain {k - s0:.2f}  zoom {z:.2f} dx {x * 4:+4.0f} dy {y * 4:+4.0f}')
