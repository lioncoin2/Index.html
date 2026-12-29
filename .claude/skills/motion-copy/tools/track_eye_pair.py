"""track_eye_pair.py FRAMES_DIR OUT.json : position, size and tilt of a face from its two bright pupils in dark sockets"""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys,cv2,numpy as np,json,glob,math
fs=sorted(glob.glob(sys.argv[1]+'/f_*.jpg'),key=lambda p:(len(p),p)); prev=None; out=[]
for i,p in enumerate(fs):
    im=cv2.imread(p).astype(int); b,g,r=im[...,0],im[...,1],im[...,2]
    m=((r>195)&(g>135)&(b>135)&(r-g<95)).astype(np.uint8)
    n,_,st,ce=cv2.connectedComponentsWithStats(m)
    c=[]
    for k in range(1,n):
        x,y,w,h,a=st[k]
        if not(18<a<480 and .55<w/h<1.8 and a/(w*h)>.6): continue
        cx,cy=ce[k]; R=max(w,h)
        # ring round the pupil must be dark
        ys,xs=np.ogrid[:480,:854]; d=np.hypot(xs-cx,ys-cy); ring=(d>R*.95)&(d<R*1.35)
        if ring.sum()<10: continue
        rg=im[ring].mean(0)
        if rg[1]<95 and rg[0]<150 and rg[1]<rg[2]: c.append((cx,cy,a))
    best=None
    for A in range(len(c)):
        for B in range(len(c)):
            if A==B: continue
            dx,dy=c[B][0]-c[A][0],c[B][1]-c[A][1]; D=math.hypot(dx,dy)
            if not 40<D<150: continue
            if min(c[A][2],c[B][2])/max(c[A][2],c[B][2])<.45: continue
            mx,my=(c[A][0]+c[B][0])/2,(c[A][1]+c[B][1])/2; rot=math.degrees(math.atan2(dy,dx))
            rot0=0 if prev is None else prev[3]
            if abs(rot-rot0)>(25 if prev is None else min(80,14+3*(i-prev[4]))): continue
            if prev is not None and abs(D-prev[2])>6+.5*(i-prev[4]) and i>95: continue
            cost=0 if prev is None else math.hypot(mx-prev[0],my-prev[1])+abs(D-prev[2])*2+abs(rot-prev[3])
            if best is None or cost<best[0]: best=(cost,mx,my,D,rot)
    if best and (prev is None or best[0]<60+4*(i-prev[4])):
        prev=(best[1],best[2],best[3],best[4],i); out.append([i,*[round(v,2) for v in best[1:]]])
json.dump(out,open(sys.argv[2],'w'))
have={o[0] for o in out}; print(len(out),'of',len(fs)); 
gap=[];s=None
for i in range(len(fs)):
    if i not in have and s is None: s=i
    if i in have and s is not None: gap.append((s,i-1)); s=None
print('gaps',gap)
for o in out[::15]: print(o)
