#!/usr/bin/env python3
"""Cut a real body part out of the MakeHuman base body (CC0 1.0) and write it as a JS mesh for the lab.
  pip download anny==0.6.2 --no-deps -d DIR            # only the file is needed, nothing is installed
  python3 -I tools/bodypart.py DIR/anny-0.6.2-*.whl --info                      # size of the body and where to cut
  python3 -I tools/bodypart.py WHL src/footmesh.js --box 0,-99,-99,99,2.6,99 --origin tipz --scale 4
box: x0,y0,z0,x1,y1,z1; x > 0 is one side of the body, y counts up from the sole, z from back to front, all in body units (the body is about 17 high).
origin: tipz = the point furthest to the front (toe tip, nose tip), top, centre. Write the axes of the new part into its header line, then draw it from four sides before you use it."""
import argparse, glob, zipfile, sys
import numpy as np
a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument('whl'); a.add_argument('out', nargs='?'); a.add_argument('--info', action='store_true')
a.add_argument('--box', default='-99,-99,-99,99,99,99'); a.add_argument('--origin', default='centre', choices=['tipz', 'top', 'centre']); a.add_argument('--scale', type=float, default=4)
A = a.parse_args(); V, B, g = [], [], ''
for l in zipfile.ZipFile(glob.glob(A.whl)[0]).read('anny/data/mpfb2/3dobjs/base.obj').decode().splitlines():
    p = l.split()
    if not p: continue
    if p[0] == 'v': V.append([float(x) for x in p[1:4]])
    elif p[0] == 'g': g = p[1]
    elif p[0] == 'f' and g == 'body': B.append([int(x.split('/')[0]) - 1 for x in p[1:]])
V, B = np.array(V), np.array(B); u = np.unique(B); V[:, 1] -= V[u][:, 1].min()
if A.info or not A.out:
    print('body', V[u].min(0).round(2), V[u].max(0).round(2), len(u), 'points', len(B), 'quads')
    for y in np.arange(0, V[u][:, 1].max(), 1.): s = V[u][(V[u][:, 1] >= y) & (V[u][:, 1] < y + 1)]; print(f'y {y:4.0f}: x {s[:,0].min():6.2f} {s[:,0].max():6.2f}  z {s[:,2].min():6.2f} {s[:,2].max():6.2f}  {len(s)}')
    sys.exit()
b = np.array([float(x) for x in A.box.split(',')]); C = V[B]; F = B[((C >= b[:3]) & (C <= b[3:])).all(2).all(1)]
if not len(F): sys.exit('nothing inside the box')
u = np.unique(F); P = V[u]; o = {'tipz': [P[P[:, 2].argmax()][0], 0 if P[:, 1].min() < .01 else P[P[:, 2].argmax()][1], P[:, 2].max()], 'top': P[P[:, 1].argmax()], 'centre': (P.min(0) + P.max(0)) / 2}[A.origin]
P = (P - np.array(o)) * A.scale; m = {int(k): i for i, k in enumerate(u)}
open(A.out, 'w').write('// Cut out of the MakeHuman base body (CC0 1.0, https://static.makehumancommunity.org/about/license.html), package anny 0.6.2 (anny/data/mpfb2/3dobjs/base.obj). Box %s, origin %s, scale %g. TODO: name the part and its axes here.\nexport const P = [%s];\nexport const Q = [%s];\n' % (A.box, A.origin, A.scale, ','.join('%g' % round(x, 3) for x in P.ravel()), ','.join(str(m[int(k)]) for f in F for k in f)))
print(A.out, len(P), 'points', len(F), 'quads', P.min(0).round(2), P.max(0).round(2))
