"""Measured sound balance: tone.py REF OURS -> level per octave (dB, relative to the whole), stereo width, the hush, loudness range. Measures only; nothing is copied."""
import subprocess, sys, numpy as np
SR = 44100
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 's16le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, '<i2').reshape(-1, 2) / 32768.
def measure(p):
    x = load(p); m = x.mean(1); s = (x[:, 0] - x[:, 1]) / 2; X = np.abs(np.fft.rfft(m)) ** 2; f = np.fft.rfftfreq(len(m), 1 / SR); tot = X.sum(); db = lambda v: 10 * np.log10(v + 1e-12)
    o = {f'{c}': db(X[(f >= c / 2 ** .5) & (f < c * 2 ** .5)].sum() / tot) for c in (45, 90, 180, 355, 710, 1400, 2800, 5600, 11200)}
    o['side'] = db((s ** 2).mean() / (m ** 2).mean()); o['hush 21-22'] = db((m[21 * SR:22 * SR] ** 2).mean() / (m ** 2).mean()); return o
if __name__ == '__main__':
    a, b = measure(sys.argv[1]), measure(sys.argv[2])
    for k in a: print(f'{k:>11}  ref {a[k]:6.1f}  ours {b[k]:6.1f}  change by {a[k] - b[k]:+.1f}')
