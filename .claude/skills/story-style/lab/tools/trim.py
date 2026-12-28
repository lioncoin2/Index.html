#!/usr/bin/env python3
"""trim.py REF NEW_sound.mp4 CUES.json : the opposite of holes.py. Finds half seconds and layers in which the new sound is much LOUDER than the reference (a hiss or a click that should not be there)
and writes cuts into "last" of the cues. Only levels are measured, no sound is taken. Run once, after holes.py; make the sound again and check with holes.py. The cuts it made before are replaced."""
import json, sys, numpy as np, holes
L = [(300, 1000, 10), (1000, 2400, 12), (2400, 6000, 20), (6000, 12000, 20)]  # layer, deepest cut in dB
if __name__ == '__main__':
    ref, new, cues = sys.argv[1:4]; holes.B = [(a, min(b, 10900)) for a, b, _ in L]; r, n = holes.lev(ref), holes.lev(new); c = json.load(open(cues)); out = []
    for j, (a, b, m) in enumerate(L):
        d = [min(m, n[j, k] - max(r[j, k], -62) - 3) if n[j, k] > -58 and n[j, k] - max(r[j, k], -62) > 7 else 0 for k in range(48)]; k = 0
        while k < 48:
            if d[k] > 0:
                e = k
                while e + 1 < 48 and d[e + 1] > 0 and abs(d[e + 1] - d[k]) < 4: e += 1
                out.append([k / 2, (e + 1) / 2, a, b, -round(float(np.mean(d[k:e + 1])), 1), 'trim']); k = e
            k += 1
    c['last'] = [q for q in c.get('last', []) if len(q) < 6] + out; json.dump(c, open(cues, 'w')); print(cues, len(out), 'cuts:', ' '.join(f'{q[0]:g}-{q[1]:g}s {q[2]}Hz {q[4]}' for q in out))
