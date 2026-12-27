"""level.py REF.mp4 OURS.mp4 CUES.json : writes "level" ([[second, dB], ...]) into the cues, so our loudness rises and falls where the reference does.
Ours must have been mixed without a "level" line. Differences are smoothed over three seconds and kept within 6 dB."""
import json, re, subprocess, sys
import numpy as np
def seconds(p):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 's16le', '-ac', '1', '-ar', '8000', '-'], capture_output=True, check=True).stdout, '<i2') / 32768.; n = len(x) // 8000
    return np.array([10 * np.log10((x[i * 8000:(i + 1) * 8000] ** 2).mean() + 1e-9) for i in range(n)])
if __name__ == '__main__':
    ref, ours, cues = sys.argv[1:4]; a, b = seconds(ref), seconds(ours); n = min(len(a), len(b)); d = a[:n] - b[:n]
    d = np.clip(.25 * np.roll(d, 1) + .5 * d + .25 * np.roll(d, -1), -6, 6); raw = open(cues).read(); raw = re.sub(r'"level": ?\[\[.*?\]\], ?', '', raw)
    lv = [[0, round(float(d[0] + d[-1]) / 2, 1)]] + [[i + .5, round(float(v), 1)] for i, v in enumerate(d)] + [[n, round(float(d[0] + d[-1]) / 2, 1)]]
    open(cues, 'w').write(raw.replace('{', '{"level": ' + json.dumps(lv) + ', ', 1)); print(cues, 'level written')
