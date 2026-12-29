"""How far is our scene from the studied one? Same seconds side by side, and richness in numbers.
match.py REF.mp4 R0 R1 OURS.mp4 O0 O1 OUT.jpg [N=6]
detail   share of pixels on an edge            tones   number of different colours that cover at least .03% of the picture
fine     energy of small shapes (2-6 px)       empty   share of 40x40 fields with nothing in them
light sat edge as in look.py                   motion  mean change between frames .1 s apart     moving  share of fields that change
Goal for a rebuilt scene: every row between .8 and 1.25 of the reference; empty and light within .1 / 8 points."""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys,numpy as np,cv2
from measure import load,num
R,r0,r1,O,o0,o1,OUT=sys.argv[1:8]; N=int(sys.argv[8]) if len(sys.argv)>8 else 6
A,B=load(R,r0,r1),load(O,o0,o1); a,b=num(A),num(B); print('           ref    ours   ours/ref')
for k in a:
    diff=abs(a[k]-b[k]); ok=diff<.1 if k=='empty' else diff<8 if k=='light' else .8<=b[k]/max(1e-6,a[k])<=1.25; print(f'{k:8} {a[k]:7.3f} {b[k]:7.3f}   {b[k]/max(1e-6,a[k]):5.2f} {"ok" if ok else "FAR"}')
rows=[]
for u in np.linspace(.03,.97,N): rows.append(np.hstack([A[int(u*(len(A)-1))],B[int(u*(len(B)-1))]]))
half=(N+1)//2; rows+=[np.zeros_like(rows[0])]*(2*half-N); cv2.imwrite(OUT,np.hstack([np.vstack(rows[:half]),np.vstack(rows[half:])])); print(OUT,'(left = reference, right = ours, twice)')
