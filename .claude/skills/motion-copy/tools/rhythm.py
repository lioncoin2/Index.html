"""Does a finished film breathe, and does it fill the screen? One row for a video; run it on ours and on studied films of the same form.
rhythm.py VIDEO [FROM SECONDS]     cuts a minute | burst over middle movement | still = share of time in which nearly nothing changes | on how few of 84 fields half of the movement lies | rival points at a squint | light range | rows with drawing
Studied tall films: still 16-34 %. The numbers are for comparing, no law alone: guide/CRAFT.md says what they mean."""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys,subprocess as sp,numpy as np,cv2
cv2.setNumThreads(1)
f=sys.argv[1]; a,n=[float(x) for x in sys.argv[2:4]] if len(sys.argv)>3 else (0,1e4)
w,h=map(int,sp.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2])
W,H=(320,int(round(320*h/w/2)*2)) if w>h else (int(round(320*w/h/2)*2),320)
R=np.frombuffer(sp.run(['ffmpeg','-v','error','-threads','1','-ss',str(a),'-i',f,'-t',str(n),'-vf',f'fps=15,scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout,np.uint8).reshape(-1,H,W,3)
G=np.stack([cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in R]).astype(np.float32)
D=np.abs(np.diff(G,axis=0)); m=D.mean((1,2)); cut=[i for i in range(1,len(m)-1) if m[i]>14 and m[i]>2.5*np.median(m[max(0,i-6):i+7])]
seg=np.split(np.arange(len(m)),cut); lay=[];held=[];cv=[]
for s in seg:
    s=s[2:-1]
    if len(s)<20: continue
    x=np.convolve(m[s],np.ones(2)/2,'valid'); cv.append(np.percentile(x,95)/max(np.median(x),.15)); held+=list(x<.5)
# movement: how few of 12x7 cells carry half of it
c=[]
for i in range(0,len(D),3):
    if i in cut or m[i]<.3: continue
    q=np.sort(cv2.resize(D[i],(12,7) if W>H else (7,12),interpolation=cv2.INTER_AREA).ravel())[::-1]; c.append((np.cumsum(q)<q.sum()/2).sum()+1)
# squint: blurred Lab contrast to surroundings; rival points
riv=[];rng=[];sh=[]
for i in range(0,len(R),8):
    L=cv2.cvtColor(R[i],cv2.COLOR_BGR2LAB).astype(np.float32); s=max(W,H)/320*7
    b=cv2.GaussianBlur(L,(0,0),s)-cv2.GaussianBlur(L,(0,0),s*4); S=np.sqrt((b**2).sum(2)); k=cv2.dilate(S,np.ones((31,31)))
    p=np.argwhere((S==k)&(S>.75*S.max())); riv.append(len(p)); g=cv2.GaussianBlur(G[i],(0,0),3); rng.append(np.percentile(g,95)-np.percentile(g,5))
    e=np.abs(cv2.Laplacian(G[i],cv2.CV_32F)); sh.append((cv2.resize(e,(1,32 if H>W else 18),interpolation=cv2.INTER_AREA)>1.2).mean())
print(f"{f.split('/')[-1][:34]:35} {len(cut)/ (len(G)/15)*60:5.1f} cuts/min  burst/median {np.median(cv):4.1f}  still {100*np.mean(held):3.0f}%  half of movement in {np.median(c):4.0f} of 84 cells  rivals {np.mean(riv):.1f}  range {np.mean(rng):4.0f}  rows with drawing {100*np.mean(sh):3.0f}%")
