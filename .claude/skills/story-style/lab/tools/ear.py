"""ear.py : listens for Claude (Earshot's models: CLAP and an AudioSet tagger). First time: tools/get_ear.sh

  ear.py pick "a man coughing" FILE...            candidates sorted by how well they fit the words (z; over 3 = strong)
  ear.py shelf                                    every filed sound against its own description ("says" in sounds/CREDITS.json); not strong = look for a better take
  ear.py film FILM.mp4 cues/ID.json [OTHER.mp4]   listens at every cue: is the cough heard as a cough inside the mix? With OTHER both are compared
  ear.py hear FILE [from to]                      what it hears, in words

It judges what a sound IS, not whether it is beautiful. Music under a sound lowers z; compare two mixes, do not read one number alone."""
import json, os, subprocess, sys, tempfile
H = os.environ.get('EAR_HOME', os.path.expanduser('~/.cache/story-style-ear')); PY = os.path.join(H, 'env/bin/python'); HERE = os.path.dirname(os.path.abspath(__file__)); LIB = os.path.join(HERE, '..', 'sounds')
SAYS = {'cough': 'a man coughing', 'gasp': 'a person gasping, sharp inhale', 'breath': 'a person breathing', 'squish': 'a wet squishy squelch', 'slosh': 'liquid sloshing', 'water': 'water flowing', 'drip': 'a water drop', 'pop': 'a bubble popping', 'plop': 'swallowing, gulp',
        'sizzle': 'something sizzling', 'whoosh': 'a whoosh', 'thud': 'a dull thud', 'snip': 'scissors cutting', 'scrape': 'scratching', 'heart': 'a heartbeat', 'crackle': 'crackling', 'buzz': 'a mosquito buzzing', 'chime': 'a chime'}


def main(a):
    from earshot import api
    m = lambda p, q, **k: api.match(p, q, **k)
    if a[0] == 'pick':
        r = [(m(p, a[1]), p) for p in a[2:]]
        for x, p in sorted(r, key=lambda x: -x[0]['z']): print(f"{x['z']:5.1f} {x['verdict']:9} {p}")
    elif a[0] == 'shelf':
        C = json.load(open(f'{LIB}/CREDITS.json')); weak = 0
        for n, c in C.items():
            if not c.get('says'): print('  ?   no "says"  ', n); weak += 1; continue
            x = m(f'{LIB}/{n}.ogg', c['says']); weak += x['verdict'] != 'strong'; print(f"{x['z']:5.1f} {x['verdict']:9} {n:14} {c['says']}")
        print(len(C), 'sounds,', weak, 'not strong')
    elif a[0] == 'hear':
        d = api.describe(a[1], **(dict(start=float(a[2]), end=float(a[3])) if len(a) > 3 else {})); print(json.dumps(d, indent=1, default=str)[:3000])
    elif a[0] == 'film':
        cues = [c for c in json.load(open(a[2]))['cues'] if c[0] in SAYS or c[0].startswith('real:')]; T = tempfile.mkdtemp(); W = []
        for k, f in enumerate([a[1]] + a[3:4]): w = f'{T}/{k}.wav'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-ac', '1', '-ar', '48000', w], check=True); W.append(w)
        C = json.load(open(f'{LIB}/CREDITS.json')); by = {}
        for c in cues:
            o = c[3] if len(c) > 3 else {}; s = max(0, c[1] - .05); e = min(24, c[1] + max(.8, min(2.5, o.get('d', .8))))
            q = SAYS.get(c[0]) or C[c[0][5:]].get('says') or c[0][5:]; by.setdefault(c[0], []).append([m(w, q, start=s, end=e)['z'] for w in W])
        for n, z in sorted(by.items()): print(f'{n:10} {len(z):3} x  ' + '   '.join(f'mean {sum(v[k] for v in z) / len(z):5.1f}  best {max(v[k] for v in z):5.1f}' for k in range(len(W))))
    else: print(__doc__)


if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'): print(__doc__); sys.exit()
    if not os.path.exists(PY): sys.exit('no ear yet: run tools/get_ear.sh')
    if os.path.realpath(sys.prefix) != os.path.realpath(os.path.join(H, 'env')): os.execv(PY, [PY, '-W', 'ignore', os.path.abspath(__file__), *sys.argv[1:]])
    main(sys.argv[1:])
