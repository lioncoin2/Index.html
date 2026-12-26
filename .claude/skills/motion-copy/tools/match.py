"""How far is our scene from the studied one? Same seconds side by side, and richness in numbers.
match.py REF.mp4 R0 R1 OURS.mp4 O0 O1 OUT.jpg [N=6]
detail   share of pixels on an edge            tones   number of different colours that cover at least .03% of the picture
fine     energy of small shapes (2-6 px)       empty   share of 40x40 fields with nothing in them
light sat edge as in look.py                   motion  mean change between frames .1 s apart     moving  share of fields that change
Goal for a rebuilt scene: every row between .8 and 1.25 of the reference; empty and light within .1 / 8 points."""
import sys,subprocess as sp,numpy as np,cv2
R,r0,r1,O,o0,o1,OUT=sys.argv[1:8]; N=int(sys.argv[8]) if len(sys.argv)>8 else 6; W,H=640,360
def load(f,a,b):
    a,b=float(a),float(b); q=sp.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f,'-vf',f'fps=10,scale={W}:{H}:flags=area,gblur=.6','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=sp.PIPE,check=True).stdout; return np.frombuffer(q,np.uint8).reshape(-1,H,W,3)
def blk(m): return m[:, :H//40*40].reshape(len(m),H//40,40,W//40,40).mean((2,4))
def num(F):
    I=np.linspace(0,len(F)-1,min(20,len(F))).round().astype(int); d=[];f=[];t=[];e=[];L=[];S=[];B=[]
    yy,xx=np.mgrid[0:H,0:W]; b=(xx<W*.08)|(xx>W*.92)|(yy<H*.1)|(yy>H*.9); m=(abs(xx/W-.5)<.2)&(abs(yy/H-.5)<.25)
    for i in I:
        lab=cv2.cvtColor(F[i].astype(np.float32)/255,cv2.COLOR_BGR2LAB); g=sum(np.hypot(cv2.Sobel(lab[...,c],5,1,0)/8,cv2.Sobel(lab[...,c],5,0,1)/8) for c in range(3)); ed=(g>4).astype(np.float32); d.append(ed.mean()); e.append((blk(ed[None])<.004).mean())
        f.append(np.abs(cv2.GaussianBlur(lab,(0,0),1)-cv2.GaussianBlur(lab,(0,0),3)).mean()); q=(lab/[6,9,9]).round().astype(int); _,n=np.unique(q.reshape(-1,3),axis=0,return_counts=True); t.append((n>W*H*.0003).sum()); L.append(lab[...,0].mean()); S.append(np.hypot(lab[...,1],lab[...,2]).mean()); B.append(lab[...,0][b].mean()/max(1,lab[...,0][m].mean()))
    D=np.abs(F[1:].astype(np.int16)-F[:-1]).mean(3).astype(np.float32); return dict(detail=np.mean(d),fine=np.mean(f),tones=np.mean(t),empty=np.mean(e),light=np.mean(L),sat=np.mean(S),edge=np.mean(B),motion=D.mean(),moving=(blk(D)>1.2).mean())
A,B=load(R,r0,r1),load(O,o0,o1); a,b=num(A),num(B); print('           ref    ours   ours/ref')
for k in a:
    diff=abs(a[k]-b[k]); ok=diff<.1 if k=='empty' else diff<8 if k=='light' else .8<=b[k]/max(1e-6,a[k])<=1.25; print(f'{k:8} {a[k]:7.3f} {b[k]:7.3f}   {b[k]/max(1e-6,a[k]):5.2f} {"ok" if ok else "FAR"}')
rows=[]
for u in np.linspace(.03,.97,N): rows.append(np.hstack([A[int(u*(len(A)-1))],B[int(u*(len(B)-1))]]))
half=(N+1)//2; rows+=[np.zeros_like(rows[0])]*(2*half-N); cv2.imwrite(OUT,np.hstack([np.vstack(rows[:half]),np.vstack(rows[half:])])); print(OUT,'(left = reference, right = ours, twice)')
