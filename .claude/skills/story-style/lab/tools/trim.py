#!/usr/bin/env python3
"""trim.py REF NEW_sound.mp4 CUES.json : the opposite of holes.py. Finds half seconds and layers in which the new sound is much LOUDER than the reference (a hiss or a click that should not be there)
and writes cuts into "last" of the cues. Only levels are measured, no sound is taken. Run once, after holes.py; make the sound again and check with holes.py. The cuts it made before are replaced.
trim.py REF NEW_sound.mp4 CUES.json --low : the same for the rumble below 76 Hz, second by second (pads and booms leave a floor there that good loudspeakers play and the reference does not have)."""
import json, sys, numpy as np, holes
L = [(300, 1000, 10), (1000, 2400, 12), (2400, 6000, 20), (6000, 12000, 20)]  # layer, deepest cut in dB
def low(ref, new, cues):
    import subprocess
    f = lambda p: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '8000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32); r, n = f(ref), f(new); c = json.load(open(cues)); out = []
    for a, b in [(20, 45), (45, 76)]:
        for t in range(24):
            v = []
            for x in (r, n): y = x[t * 8000:(t + 1) * 8000]; s = np.abs(np.fft.rfft(y * np.hanning(len(y)))) ** 2; h = np.fft.rfftfreq(len(y), 1 / 8000); v.append(10 * np.log10([s[(h >= a) & (h < b)].sum() + 1e-9, s.sum() + 1e-9]))
            d = v[1][0] - v[0][0]
            if d > 6 and v[1][0] > v[1][1] - 50: out.append([t, t + 1, a, b, -round(float(min(d, 30)), 1), 'low'])
    c['last'] = [q for q in c.get('last', []) if q[-1] != 'low'] + out; json.dump(c, open(cues, 'w')); print(cues, len(out), 'cuts below 76 Hz')
if __name__ == '__main__':
    if '--low' in sys.argv: low(*sys.argv[1:4]); sys.exit()
    ref, new, cues = sys.argv[1:4]; holes.B = [(a, min(b, 10900)) for a, b, _ in L]; r, n = holes.lev(ref), holes.lev(new); c = json.load(open(cues)); out = []
    for j, (a, b, m) in enumerate(L):
        d = [min(m, n[j, k] - max(r[j, k], -62) - 3) if n[j, k] > -58 and n[j, k] - max(r[j, k], -62) > 7 else 0 for k in range(48)]; k = 0
        while k < 48:
            if d[k] > 0:
                e = k
                while e + 1 < 48 and d[e + 1] > 0 and abs(d[e + 1] - d[k]) < 4: e += 1
                out.append([k / 2, (e + 1) / 2, a, b, -round(float(np.mean(d[k:e + 1])), 1), 'trim']); k = e
            k += 1
    c['last'] = [q for q in c.get('last', []) if q[-1] != 'trim'] + out; json.dump(c, open(cues, 'w')); print(cues, len(out), 'cuts:', ' '.join(f'{q[0]:g}-{q[1]:g}s {q[2]}Hz {q[4]}' for q in out))
