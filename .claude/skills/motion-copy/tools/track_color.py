"""Parts that change their shape (brow, eye white, mouth, bolt, flame): found by colour in every frame, no tracking.
track_color.py FRAMES T0 T1 X0,Y0,X1,Y1 name=R,G,B[,TOL][@x0,y0,x1,y1] ... [--every=1] [--min=20] [--out=F.json]
Box and numbers in px of the frame. Read the colours first with --pick=T:x,y;x,y (prints R G B there).
Prints per part: middle x,y / lean in degrees / area / height; @box keeps left and right brow apart.
Good for flat drawings, where one part has one colour. Look at one frame per second with grid.py beside it: another thing of the same colour in the box spoils it."""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys,json,glob,os,re
import cv2,numpy as np
a=[x for x in sys.argv[1:] if x[:2]!='--']; o=dict((x[2:]+'=1').split('=')[:2] for x in sys.argv[1:] if x[:2]=='--')
def frame(t):
    i=round(t*30)+1
    for n in(4,5,6):
        m=cv2.imread(os.path.join(a[0],f'f_{i:0{n}d}.jpg'))
        if m is not None: return m
    sys.exit(f'no frame for {t}')
if 'pick' in o:
    t,p=o['pick'].split(':'); m=frame(float(t))
    for q in p.split(';'):
        x,y=map(int,q.split(',')); print(q,*np.median(m[y-2:y+3,x-2:x+3].reshape(-1,3),0)[::-1].astype(int))
    sys.exit()
t0,t1=float(a[1]),float(a[2]); X=list(map(int,a[3].split(','))); parts={}
for s in a[4:]:
    n,c=s.split('=',1); c,_,b=c.partition('@'); c=list(map(int,c.split(','))); parts[n]=(c[:3],c[3] if len(c)>3 else 28,list(map(int,b.split(','))) if b else X)
R={n:[] for n in parts}
for i in range(round(t0*30),round(t1*30)+1):
    m=frame(i/30)
    for n,(c,tol,b) in parts.items():
        z=np.abs(m[b[1]:b[3],b[0]:b[2],::-1].astype(int)-c).max(2)<=tol; k,l,s,g=cv2.connectedComponentsWithStats(z.astype(np.uint8))
        j=1+int(np.argmax(s[1:,4])) if k>1 else 0
        if not j or s[j,4]<int(o.get('min',20)): R[n].append([round(i/30,3)]); continue
        ys,xs=np.where(l==j); w,v=np.linalg.eigh(np.cov(np.stack([xs,ys]))); d=v[:,1]*(np.sign(v[0,1]) or 1)
        R[n].append([round(i/30,3),round(float(g[j][0]+b[0]),1),round(float(g[j][1]+b[1]),1),round(float(np.degrees(np.arctan2(d[1],d[0]))),1),int(s[j,4]),int(s[j,3])])
for k in range(0,len(next(iter(R.values()))),int(o.get('every',1))):
    print(f'{R[next(iter(R))][k][0]:.2f}',' '.join(n+' '+('gone' if len(r[k])<2 else f'{r[k][1]:.0f},{r[k][2]:.0f}/{r[k][3]:.0f}d/a{r[k][4]}/h{r[k][5]}') for n,r in R.items()))
if 'out' in o: json.dump(R,open(o['out'],'w'))
