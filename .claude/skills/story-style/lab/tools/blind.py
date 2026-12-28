#!/usr/bin/env python3
"""blind.py mix OUT SEED REF_DIR NEW_DIR ID... [--n=4]    pictures of the originals and of our rebuilds, mixed, for somebody who does not know which is which
blind.py score OUT 'F01=o,F02=c,...'                   how many were sorted right (o original, c copy): 50 % = nobody can tell, 100 % = seen at once
Of each film n random seconds, one per equal piece, half of them from the original and half from ours, never the same second twice. The key lies beside OUT (OUT_key.json): never show it to the judge.
The judge gets only the folder and one sentence: some pictures come from an original studio, some from a copy; say for each which, how sure (0-100), and the one thing that gave it away."""
import sys, os, json, random, cv2
a = sys.argv; o = a[2]
if a[1] == 'mix':
    n = next((int(x[4:]) for x in a if x.startswith('--n=')), 4); ids = [x for x in a[6:] if x[0] != '-']; r = random.Random(int(a[3])); L = []; os.makedirs(o, exist_ok=True); [os.remove(f'{o}/{f}') for f in os.listdir(o) if f.endswith('.jpg')]
    for v in ids:
        who = ['o', 'c'] * (n // 2) + ['o', 'c'][:n % 2]; r.shuffle(who); L += [(v, w, round(24 / n * (i + r.random()) * 30) % 720) for i, w in enumerate(who)]
    r.shuffle(L); key = {}
    for i, (v, w, f) in enumerate(L):
        p = f'{a[4]}/{v}.mp4' if w == 'o' else f'{a[5]}/{v}.mp4'; c = cv2.VideoCapture(p); c.set(1, f); g = c.read()[1]; k = f'F{i + 1:02}'; key[k] = (w, v, round(f / 30, 2)); cv2.imwrite(f'{o}/{k}.jpg', cv2.resize(g, (720, 1280)), [1, 88])
    json.dump(key, open(o + '_key.json', 'w')); print(len(key), 'pictures in', o)
else:
    K = json.load(open(o + '_key.json')); G = dict(x.strip().split('=') for x in a[3].split(',')); ok = {k: G[k][0] == K[k][0] for k in G}; print(f'{sum(ok.values())} of {len(ok)} sorted right = {100 * sum(ok.values()) / len(ok):.0f} % (50 = cannot tell)')
    for v in sorted({q[1] for q in K.values()}): q = [k for k in ok if K[k][1] == v]; print(v, f'{sum(ok[k] for k in q)} of {len(q)}', ' '.join(f'{k}:{K[k][0]}{"" if ok[k] else "!"}@{K[k][2]}' for k in sorted(q)))
