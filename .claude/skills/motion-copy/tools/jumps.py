#!/usr/bin/env python3
"""jumps.py FILM_FOLDER RENDER.mp4   biggest change between two frames inside every scene, and the share of dead frames.
A high ratio is a jump: look at those two frames. A light, a cut or a blow is a cause; anything else is a fault.
It finds jumps and dead scenes only. Sliding feet, wrong joints and late effects are found by looking at frames in a row."""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import cv2,sys,json,numpy as np
d=json.load(open(sys.argv[1]+'/film.json')); c=cv2.VideoCapture(sys.argv[2]); fps=c.get(5); D=[]; p=None
while True:
    ok,x=c.read()
    if not ok: break
    x=cv2.resize(x,(320,180),interpolation=cv2.INTER_AREA).astype('int16'); D.append(0 if p is None else float(np.abs(x-p).mean())); p=x
D=np.array(D); i=0; R=[]
for s in d['scenes']:
    if not s.get('sec'): sys.exit(f"scene {s['id']} has no fixed length (sec): not measured")
    n=round(s['sec']*fps); a=D[i+6:i+n-4]; i+=n
    if len(a)<3: continue
    m=float(np.median(a)); j=int(a.argmax()); R.append((a.max()/(m+.3),s['id'],s['layers'][0].get('kind',s['layers'][0].get('type','')),(j+6)/fps,float((a<.25).mean())))
for r,s,k,t,z in sorted(R,reverse=True): print(f"{s:8} {k:14} ratio {r:5.1f} at {t:.2f} s{'   LOOK' if r>4 else ''}{f'   DEAD {z:.0%} of its frames' if z>.3 else ''}")
