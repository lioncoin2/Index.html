"""fine.py OURS CUES.json REF.mp4 : loudness of four layers (bass, low middle, high middle, treble) in every fifth of a second, compared with the reference.
Writes the difference as "fine" (dB) into the cues; sound.py applies it last. Only levels are measured, no sound is taken. Run after balance.sh has settled: sound, fine, sound, fine, sound."""
import json, sys, numpy as np
from tone import load, SR
from sound import split
def grid(p, dur=24):
    x = load(p).mean(1)[:dur * SR]; x = np.pad(x, (0, dur * SR - len(x))); x = x / (np.sqrt((x ** 2).mean()) + 1e-9); h = SR // 5
    return np.stack([10 * np.log10((q.reshape(-1, h) ** 2).mean(1) + 1e-7) for q in split(x)], 1)
if __name__ == '__main__':
    ours, cues, ref = sys.argv[1:4]; c = json.load(open(cues)); A, B = grid(ref), grid(ours); old = np.array(c.get('fine', np.zeros(A.shape)))
    loud = np.maximum(A, B) > A.max(0) - 34; D = np.where(loud, A - B, 0)
    print('mean difference per layer', *('%.1f' % np.abs(D[:, j])[loud[:, j]].mean() for j in range(4)), 'dB'); c['fine'] = np.clip(old + .85 * D, -55, 20).round(1).tolist(); json.dump(c, open(cues, 'w'))
