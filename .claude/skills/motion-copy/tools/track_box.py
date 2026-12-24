"""track_box.py FRAMES_DIR T_REF X0 Y0 X1 Y1 T0 T1 OUT.json
Follows any object from a clear frame, forwards and backwards. Row: frame, x, y, scale, rotation, confidence.
Under 0.6 the light or shape has changed: take a second box there or read the keys from grid.py."""
import cv2,json,sys
D=sys.argv[1]; tr,x0,y0,x1,y1,t0,t1=map(float,sys.argv[2:9]); rd=lambda i:cv2.imread(f'{D}/f_{i+1:04d}.jpg')
R=round(tr*30); ref=rd(R); cx,cy=(x0+x1)/2,(y0+y1)/2; w,h=x1-x0,y1-y0
def look(i,x,y,s,r,m=20):
    im=rd(i); best=None
    for ds in (.965,.985,1,1.015,1.035):
        for dr in (-3,-1,0,1,3):
            q,a=s*ds,r+dr; W,H=int(w*q),int(h*q); M=cv2.getRotationMatrix2D((cx,cy),-a,q); M[0,2]+=W/2-cx; M[1,2]+=H/2-cy
            t=cv2.warpAffine(ref,M,(W,H)); X,Y=int(max(0,x-W/2-m)),int(max(0,y-H/2-m)); A=im[Y:Y+H+2*m,X:X+W+2*m]
            if A.shape[0]<H or A.shape[1]<W: continue
            _,v,_,l=cv2.minMaxLoc(cv2.matchTemplate(A,t,cv2.TM_CCOEFF_NORMED)); v-=.002*(abs(dr)+abs(ds-1)*20)
            if best is None or v>best[0]: best=(v,X+l[0]+W/2,Y+l[1]+H/2,q,a)
    return best
o={}
for rng in (range(R,round(t1*30)+1),range(R,round(t0*30)-1,-1)):
    x,y,s,r=cx,cy,1.,0.
    for i in rng:
        b=look(i,x,y,s,r)
        if b is None: print('left the frame at',i/30); break
        v,x,y,s,r=b; o[i]=[i,round(x,2),round(y,2),round(s,4),round(r,1),round(float(v),3)]
        if v<.35: print('lost at',i/30); break
json.dump([o[i] for i in sorted(o)],open(sys.argv[9],'w')); print(len(o),'frames, weakest',min(v[5] for v in o.values()))
