"""tiles.py OURS CUES.json REF.mp4 [REF2 ...] : loudness of nine octaves in every second, compared with the reference (or the mean of several, for a film without one).
Writes the difference as "tiles" (dB) into the cues, on top of those already there; sound.py applies them. Only levels are measured, no sound is taken. Run it two or three times: render, tiles, render."""
import json, sys, numpy as np
from tone import load, SR
BANDS = (45, 90, 180, 355, 710, 1400, 2800, 5600, 11200)
def grid(p, dur=24):
    x = load(p).mean(1)[:dur * SR]; x = x / (np.sqrt((x ** 2).mean()) + 1e-9); G = np.zeros((dur, 9)); w = np.hanning(2 * SR)
    X = np.concatenate([x[-SR // 2:], x, np.zeros(2 * SR)]); f = np.fft.rfftfreq(2 * SR, 1 / SR)
    for i in range(dur):
        P = np.abs(np.fft.rfft(np.pad(X[i * SR:(i + 2) * SR], (0, max(0, (i + 2) * SR - len(X)))) * w)) ** 2
        for j, c in enumerate(BANDS): G[i, j] = 10 * np.log10(P[(f >= c / 2 ** .5) & (f < c * 2 ** .5)].sum() / 1e6 + 1e-9)
    return G
if __name__ == '__main__':
    ours, cues, refs = sys.argv[1], sys.argv[2], sys.argv[3:]; c = json.load(open(cues)); A = np.mean([grid(r) for r in refs], 0); B = grid(ours); old = np.array(c.get('tiles', np.zeros((24, 9))))
    loud = np.maximum(A, B) > max(A.max(), B.max()) - 62; D = np.where(loud, A - B, 0)  # what nobody hears is left alone
    print('mean difference %.1f dB' % np.abs(A - B)[loud].mean()); c['tiles'] = np.clip(old + .8 * D, -60, 24).round(1).tolist(); 
    lv = lambda p: (lambda x: 10 * np.log10((x[:24 * SR].reshape(24, SR, -1) ** 2).mean((1, 2)) + 1e-7))(np.pad(load(p), ((0, 24 * SR), (0, 0))))
    a, b = np.mean([lv(r) for r in refs], 0), lv(ours); d = (a - a.mean()) - (b - b.mean()); c['ride'] = np.clip(np.array(c.get('ride', np.zeros(24))) + .9 * d, -7, 7).round(1).tolist(); print('level per second off by %.1f dB' % np.abs(d).mean()); json.dump(c, open(cues, 'w'))
