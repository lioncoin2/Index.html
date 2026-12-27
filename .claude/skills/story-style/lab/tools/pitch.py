"""pitch.py OURS.mp4 REF.mp4 : the strongest tone (60-1200 Hz) in every fifth of a second, ours against the reference.
Prints the stretches where the two are more than three semitones apart while the reference is loud: there a glide or a held note is missing ("hold" in the cues, [from, to, Hz, loudness, end Hz])."""
import sys, numpy as np
from tone import load, SR
def path(p, dur=24):
    x = load(p).mean(1); out = []
    for i in range(int(dur * 5)):
        s = x[int(max(i * .2 - .05, 0) * SR):int((i * .2 + .25) * SR)]
        if len(s) < 99: break
        F = np.abs(np.fft.rfft(s * np.hanning(len(s)), SR)) ** 2; k = int(np.argmax(F[60:1200])) + 60; out.append((k, 10 * np.log10((s ** 2).mean() + 1e-9), F[int(k * .94):int(k * 1.06) + 1].sum() / (F[60:6000].sum() + 1e-9)))
    return out
if __name__ == '__main__':
    A, B = path(sys.argv[1]), path(sys.argv[2]); top = np.percentile([b[1] for b in B], 90); run = []
    def show():
        if len(run) > 1: print('%.1f-%.1f s  ref %s  ours %s' % (run[0][0], run[-1][0] + .2, ' '.join(str(r[1]) for r in run), ' '.join(str(r[2]) for r in run)))
    for i, (a, b) in enumerate(zip(A, B)):
        if b[1] > top - 9 and b[2] > .45 and abs(12 * np.log2(a[0] / b[0])) > 3: run.append((i * .2, b[0], a[0]))
        else: show(); run = []
    show()
