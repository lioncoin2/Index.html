"""Richness, light and movement of a stretch of film in nine numbers (see match.py). Used by match.py and style.py."""
import subprocess as sp,numpy as np,cv2
W,H=640,360
def upright(f):
    global W,H
    w,h=map(int,sp.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',f],stdout=sp.PIPE,text=True).stdout.strip().strip(',').split(',')[:2]); W,H=(360,640) if h>w else (640,360)
def load(f,a,b):
    upright(f); a,b=float(a),float(b); q=sp.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f,'-vf',f'fps=10,scale={W}:{H}:flags=area,gblur=.6','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=sp.PIPE,check=True).stdout; return np.frombuffer(q,np.uint8).reshape(-1,H,W,3)
def blk(m): return m[:, :H//40*40].reshape(len(m),H//40,40,W//40,40).mean((2,4))
def num(F):
    I=np.linspace(0,len(F)-1,min(20,len(F))).round().astype(int); d=[];f=[];t=[];e=[];L=[];S=[];B=[]
    yy,xx=np.mgrid[0:H,0:W]; b=(xx<W*.08)|(xx>W*.92)|(yy<H*.1)|(yy>H*.9); m=(abs(xx/W-.5)<.2)&(abs(yy/H-.5)<.25)
    for i in I:
        lab=cv2.cvtColor(F[i].astype(np.float32)/255,cv2.COLOR_BGR2LAB); g=sum(np.hypot(cv2.Sobel(lab[...,c],5,1,0)/8,cv2.Sobel(lab[...,c],5,0,1)/8) for c in range(3)); ed=(g>4).astype(np.float32); d.append(ed.mean()); e.append((blk(ed[None])<.004).mean())
        f.append(np.abs(cv2.GaussianBlur(lab,(0,0),1)-cv2.GaussianBlur(lab,(0,0),3)).mean()); q=(lab/[6,9,9]).round().astype(int); _,n=np.unique(q.reshape(-1,3),axis=0,return_counts=True); t.append((n>W*H*.0003).sum()); L.append(lab[...,0].mean()); S.append(np.hypot(lab[...,1],lab[...,2]).mean()); B.append(lab[...,0][b].mean()/max(1,lab[...,0][m].mean()))
    D=np.abs(F[1:].astype(np.int16)-F[:-1]).mean(3).astype(np.float32); return dict(detail=np.mean(d),fine=np.mean(f),tones=np.mean(t),empty=np.mean(e),light=np.mean(L),sat=np.mean(S),edge=np.mean(B),motion=D.mean(),moving=(blk(D)>1.2).mean())
