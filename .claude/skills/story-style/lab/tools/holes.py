#!/usr/bin/env python3
"""holes.py REF NEW: seconds and layers in which the new sound is much weaker than the reference (a layer that drops out is heard as a hole). Half-second steps, dB against full scale.
  holes.py REF NEW CUES.json : also writes "fill" into the cues: how loud four layers have to be at least; sound.py then fills holes with its own held chords (its own notes, never those of the reference)."""
import json, subprocess, sys, numpy as np
B = [(30, 100), (100, 300), (300, 1000), (1000, 2400), (2400, 6000)]
def lev(p):
    y = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '22050', '-f', 'f32le', '-'], capture_output=True).stdout, 'f4'); y = np.pad(y, (0, max(0, 24 * 22050 - len(y))))[:24 * 22050]; X = np.fft.rfft(y); f = np.fft.rfftfreq(len(y), 1 / 22050)
    return np.array([20 * np.log10(np.sqrt((np.fft.irfft(X * ((f >= a) & (f < b)), len(y)).reshape(48, -1) ** 2).mean(1)) + 1e-5) for a, b in B])
if __name__ == '__main__':
    r, n = lev(sys.argv[1]), lev(sys.argv[2]); tot = 0
    for j, (a, b) in enumerate(B):
        h = [(k / 2, r[j, k], n[j, k]) for k in range(48) if r[j, k] > -48 and n[j, k] < r[j, k] - 8]; tot += len(h); print(f'{a}-{b} Hz: ' + (' '.join(f'{t:g}s {x:.0f}/{y:.0f}' for t, x, y in h) or 'no holes'))
    if len(sys.argv) > 3:
        c = json.load(open(sys.argv[3])); e = lambda q: 10 * np.log10((10 ** (q / 10)).sum(0).mean()); c['fill'] = [[round(float(x - e(r)), 1) if x > -48 else -80 for x in r[j]] for j in (0, 2, 3, 4)]; json.dump(c, open(sys.argv[3], 'w'))
    print('holes', tot, ' mean distance', np.abs(np.clip(r, -55, 0) - np.clip(n, -55, 0)).mean().round(1), 'dB')
