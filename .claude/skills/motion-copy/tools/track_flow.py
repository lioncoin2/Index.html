"""Fast tracker for any part of a flat/vector animation. OpenCV only (Apache 2.0, commercial use allowed), about real time on a CPU.
track_flow.py FRAMES_DIR T0 T1 OUT.json  name=X0,Y0,X1,Y1@T [name=...]
Box = the part on a clear frame T (seconds), frame pixels. Several boxes may share one name (part hidden, turned,
changed shape): each frame takes the most certain one. For a bending hand give palm and fingers their own names.
Each frame: predict from the frame before (optical flow), then match again with the ORIGINAL box, so it does not drift.
Output {name: [[frame, x, y, scale, rotation, sure 0..1], ...]}; x,y = where the box centre is. Under .5 = check by eye."""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys,os,json,math,cv2,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from chain import join
D,t0,t1,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; F0,F1=round(t0*30),round(t1*30)
G={i:cv2.imread(f'{D}/f_{i+1:04d}.jpg') for i in range(F0,F1+1)}; H,W=G[F0].shape[:2]
gray={i:cv2.cvtColor(g,cv2.COLOR_BGR2GRAY) for i,g in G.items()}
LK=dict(winSize=(21,21),maxLevel=3,criteria=(3,30,.01))
def mat(cx,cy,x,y,s,r):
    a=math.radians(r); c,n=s*math.cos(a),s*math.sin(a); return np.array([[c,-n,x-c*cx+n*cy],[n,c,y-n*cx-c*cy]])
def pose(M,cx,cy): p=M@[cx,cy,1]; return p[0],p[1],math.hypot(M[0,0],M[1,0]),math.degrees(math.atan2(M[1,0],M[0,0]))
def flow(a,b,p,q=None):
    q0=None if q is None else q.astype(np.float32).reshape(-1,1,2).copy(); fl=4 if q is not None else 0
    n,s,_=cv2.calcOpticalFlowPyrLK(a,b,p.astype(np.float32).reshape(-1,1,2),q0,flags=fl,**LK); r,s2,_=cv2.calcOpticalFlowPyrLK(b,a,n,None,**LK)
    ok=(s.ravel()==1)&(s2.ravel()==1)&(np.linalg.norm(r.reshape(-1,2)-p,axis=1)<1.5); return n.reshape(-1,2),ok
def fit(a,b):
    if len(a)<4: return None,0
    M,i=cv2.estimateAffinePartial2D(a.astype(np.float32),b.astype(np.float32),ransacReprojThreshold=2.,maxIters=3000,confidence=.995); return M,0 if i is None else int(i.sum())
def run(box,R):
    x0,y0,x1,y1=box; cx,cy=(x0+x1)/2,(y0+y1)/2; m=np.zeros((H,W),np.uint8); m[int(max(0,y0)):int(y1),int(max(0,x0)):int(x1)]=255
    P=cv2.goodFeaturesToTrack(gray[R],220,.006,4,mask=m)
    if P is None or len(P)<6: return {}
    P=P.reshape(-1,2); res={R:[cx,cy,1.,0.,1.]}
    for order in (range(R+1,F1+1),range(R-1,F0-1,-1)):
        M=mat(cx,cy,cx,cy,1,0); V=np.zeros(2); lost=0; prev=R
        for i in order:
            A=P@M[:,:2].T+M[:,2]; ins=(A[:,0]>3)&(A[:,0]<W-3)&(A[:,1]>3)&(A[:,1]<H-3); best=(0,None)
            for g in (V,np.zeros(2)):                                   # moving on, or stopped
                n,ok=flow(gray[prev],gray[i],A,A+g); k=ok&ins; N,_=fit(P[k],n[k])
                if N is None: N=M.copy(); N[:,2]+=g
                for _ in range(2):                                     # match again with the original picture
                    w=cv2.warpAffine(gray[R],N,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); Q=P@N[:,:2].T+N[:,2]
                    z=(Q[:,0]>3)&(Q[:,0]<W-3)&(Q[:,1]>3)&(Q[:,1]<H-3)
                    if z.sum()<6: break
                    q,o=flow(w,gray[i],Q,Q); e=o&z; N2,c=fit(P[e],q[e])
                    if N2 is None: break
                    sc=pose(N2,cx,cy)[2]
                    if not .2<sc<5: break
                    N=N2
                    if c>best[0]: best=(c,N)
            sure=best[0]/len(P); 
            if best[1] is not None and sure>.1:
                old=np.array(pose(M,cx,cy)[:2]); M=best[1]; new=np.array(pose(M,cx,cy)[:2]); V=np.clip(new-old,-60,60); lost=0; x,y,s,r=pose(M,cx,cy); res[i]=[x,y,s,r,sure]; prev=i
            else:
                lost+=1; prev=i; M=M.copy(); M[:,2]+=V*.8
                if lost>8: break
    return res
al={}
for a in sys.argv[5:]:
    n,b=a.split('='); b,t=b.split('@'); b=tuple(map(float,b.split(','))); al.setdefault(n,[]).append(((b[0]+b[2])/2,(b[1]+b[3])/2,run(b,round(float(t)*30))))
al={n:join(n,v) for n,v in al.items()}
json.dump({n:[[f,*[round(float(z),3) for z in d[f]]] for f in sorted(d)] for n,d in al.items()},open(out,'w'))
for n,d in al.items(): u=[v[4] for v in d.values()]; print(f'{n}: {len(d)} of {F1-F0+1} frames, unsure (<.5) {sum(x<.5 for x in u)}, median sure {np.median(u):.2f}')
