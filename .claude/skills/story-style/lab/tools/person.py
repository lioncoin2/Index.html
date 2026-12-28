#!/usr/bin/env python3
"""A whole person that can be posed: skin, bones, weights and a few faces, cut from the CC0 MakeHuman body.
  python3 -I tools/person.py WHL src/body/person.js [--low 7.2] [--sex male]
WHL = anny-0.6.2 wheel (pip download anny==0.6.2 --no-deps); only data under anny/data/mpfb2 and anny/data/faceunits01 is read, both CC0 1.0.
Written: rest places (y up, z to the front, x to the body's own left, body about 17 high), quads, four bones per point, the bones, and the faces as small lists of shifts. src/person.js plays it."""
import argparse, base64, gzip, json, zipfile
import numpy as np
a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument('whl'); a.add_argument('out'); a.add_argument('--low', type=float, default=7.2); a.add_argument('--sex', default='male')
A = a.parse_args(); z = zipfile.ZipFile(A.whl); D = 'anny/data/mpfb2/'
V, G, g = [], {}, ''
for l in z.read(D + '3dobjs/base.obj').decode().splitlines():
    p = l.split()
    if not p: continue
    if p[0] == 'v': V.append([float(x) for x in p[1:4]])
    elif p[0] == 'g': g = p[1]
    elif p[0] == 'f': G.setdefault(g, []).append([int(x.split('/')[0]) - 1 for x in p[1:]])
V = np.array(V); B = np.array(G['body'])
def target(name):
    d = np.zeros_like(V); raw = z.read(name); raw = gzip.decompress(raw) if name.endswith('.gz') else raw
    for l in raw.decode().splitlines():
        p = l.split()
        if len(p) == 4 and p[0][0] != '#': d[int(p[0])] = [float(x) for x in p[1:]]
    return d
M = D + 'targets/macrodetails/'
V = V + target(f'{M}caucasian-{A.sex}-young.target.gz') + target(f'{M}universal-{A.sex}-young-averagemuscle-averageweight.target.gz')
u = np.unique(B); floor = V[u][:, 1].min(); V[:, 1] -= floor
rig = json.loads(z.read(D + 'rigs/standard/rig.game_engine.json')); rig = rig.get('bones', rig)
W = json.loads(z.read(D + 'rigs/standard/weights.game_engine.json'))['weights']
def joint(q):
    if q.get('vertex_indices'): return V[q['vertex_indices']].mean(0)
    if q.get('cube_name'): return V[np.unique(G[q['cube_name']])].mean(0)
    if 'vertex_index' in q: return V[q['vertex_index']]
    raise SystemExit(q)
names = list(rig); order = []
def put(n):
    if n in order: return
    p = rig[n].get('parent')
    if p: put(p)
    order.append(n)
for n in names: put(n)
bones = [[n, order.index(rig[n]['parent']) if rig[n].get('parent') else -1, *joint(rig[n]['head']).round(4).tolist(), *joint(rig[n]['tail']).round(4).tolist()] for n in order]
F = B[(V[B][:, :, 1] > A.low).all(1)]; u = np.unique(F); ix = np.full(len(V), -1); ix[u] = np.arange(len(u))
w = np.zeros((len(V), len(order)))
for n, L in W.items():
    if n in order and L: L = np.array(L); w[L[:, 0].astype(int), order.index(n)] = L[:, 1]
w = w[u]; top = np.argsort(-w, 1)[:, :4]; tw = np.take_along_axis(w, top, 1); tw /= tw.sum(1, keepdims=True)
b64 = lambda x, t: base64.b64encode(np.asarray(x, t).tobytes()).decode()
faces = {}
for f in ['eyeBlinkLeft', 'eyeBlinkRight', 'eyeSquintLeft', 'eyeSquintRight', 'browDownLeft', 'browDownRight', 'browInnerUp', 'mouthFrownLeft', 'mouthFrownRight', 'mouthStretchLeft', 'mouthStretchRight', 'mouthSmileLeft', 'mouthSmileRight', 'jawOpen', 'noseSneerLeft', 'noseSneerRight', 'mouthUpperUpLeft', 'mouthUpperUpRight', 'mouthLowerDownLeft', 'mouthLowerDownRight', 'cheekSquintLeft', 'cheekSquintRight', 'cheekPuff']:
    d = target(f'anny/data/faceunits01/targets/faceunits/{f}.target')[u]; k = np.where(np.abs(d).max(1) > 1e-4)[0]; faces[f] = [b64(k, '<u2'), b64((d[k] * 8000).round(), '<i2')]
eyes = [joint({'vertex_indices': np.unique(G[f'helper-{s}-eye']).tolist()}).round(4).tolist() + [round(float(np.ptp(V[np.unique(G[f'helper-{s}-eye'])][:, 0]) / 2), 4)] for s in 'lr']
open(A.out, 'w').write('// A person that can be posed. Cut by tools/person.py from the MakeHuman base body and the Face Units pack (both CC0 1.0), taken from package anny 0.6.2. Axes: y up, z to the front, x to the body\'s own left.\n'
  f'export const bones = {json.dumps(bones, separators=(",", ":"))};\nexport const eyes = {json.dumps(eyes)};\nexport const P = "{b64((V[u] * 1500).round(), "<i2")}";\nexport const Q = "{b64(ix[F], "<u2")}";\nexport const J = "{b64(top, "u1")}";\nexport const K = "{b64((tw * 255).round(), "u1")}";\nexport const faces = {json.dumps(faces, separators=(",", ":"))};\n')
print(len(u), 'points', len(F), 'quads', len(order), 'bones', V[u].min(0).round(2), V[u].max(0).round(2)); print([b[0] for b in bones]); print(eyes, [g for g in G if 'eye' in g or 'lash' in g])
for b in bones[:24]: print(b)
