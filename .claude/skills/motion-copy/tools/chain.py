"""Several boxes for one part: bring them all to the pose of the first box, through a frame both can see. No jump when one takes over."""
import math,numpy as np
def M(cx,cy,v): a=math.radians(v[3]); c,n=v[2]*math.cos(a),v[2]*math.sin(a); return np.array([[c,-n,v[0]-c*cx+n*cy],[n,c,v[1]-n*cx-c*cy],[0,0,1]])
def join(name,boxes,least=.35):
    """boxes: [(cx,cy,{frame:[x,y,scale,rot,sure,...]})] -> {frame: row}"""
    cx,cy,A=boxes[0]; A=dict(A); rest=list(boxes[1:])
    while rest:
        best=None
        for k,(x,y,B) in enumerate(rest):
            for f in A.keys()&B.keys():
                q=min(A[f][4],B[f][4])
                if best is None or q>best[0]: best=(q,k,f)
        if best is None or best[0]<least: print(f'{name}: {len(rest)} box(es) share no clear frame with the others and were left out; add a box in between'); break
        q,k,f=best; x,y,B=rest.pop(k); C=np.linalg.inv(M(x,y,B[f]))@M(cx,cy,A[f])
        for g,v in B.items():
            if g in A and A[g][4]>=v[4]: continue
            N=M(x,y,v)@C; p=N@[cx,cy,1]; A[g]=[p[0],p[1],math.hypot(N[0,0],N[1,0]),math.degrees(math.atan2(N[1,0],N[0,0])),*v[4:]]
    return A
