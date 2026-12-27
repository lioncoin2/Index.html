"""fit.py REF.mp4 FILM.mp4 CUES.json : finds the "eq" that gives our mix the octave balance of the reference (three mixes) and writes it into the cues.
Order for a rebuild: fit, level.py on that mix, fit again, then strikes.py."""
import json, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import tone
if __name__ == '__main__':
    ref, film, cues = sys.argv[1:4]; c = json.load(open(cues)); eq = dict(c.get('eq', {})); a = tone.measure(ref); d = tempfile.mkdtemp()
    for it in range(3):
        c['eq'] = eq; json.dump(c, open(d + '/c.json', 'w')); subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sound.py'), film, d + '/c.json', d + '/m.mp4'], check=True); b = tone.measure(d + '/m.mp4')
        if it < 2: eq = {k: round(max(-24, min(9, eq.get(k, 0) + .75 * (a[k] - b[k]))), 1) for k in ('45', '90', '180', '355', '710', '1400', '2800', '5600')}
    json.dump(c, open(cues, 'w')); print(' '.join(f'{k}: {a[k]:.1f}/{b[k]:.1f}' for k in a))
