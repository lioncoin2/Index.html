"""Things that grow, burst, pulse or beat (blast, geyser, flame, jellyfish, wing, flare): their outline in every frame, and the beat in it.
track_shape.py VIDEO T0 T1 MODE [--box=x0,y0,x1,y1] [--min=40] [--one=1] [--slow=1] [--out=F.json] [--look=F.jpg]
MODE  bright:N  lighter than N (0-255) | dark:N  darker than N | diff:N  differs by N from the first .2 s (camera must stand still) | left:N  the same from the last .2 s (for what leaves the picture) | color:R,G,B,TOL
Everything in shares of the picture height, so any size of video gives the same numbers. --one=1 keeps the largest piece only. --slow=K the film was slowed K times.
Per frame: t, area, w, h, x, y (middle), top, far (right edge), lean (degrees), round (4 pi area / edge^2, 1 = disc). Printed every .1 of the way, then: rise to 50/90 %, peak, fall, and the beat
(period, how sure 0-1) of area, w, h, lean and y. --look draws the outline on six frames: LOOK at it, a wrong threshold gives clean but false numbers."""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys,json,subprocess as sp
import cv2,numpy as np
def read(v,t0,t1,H=360):
    w,h=map(int,sp.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',v],stdout=sp.PIPE,text=True).stdout.split()[0].strip(',').split(',')[:2]); W=round(w*H/h/2)*2
    b=sp.run(['ffmpeg','-v','error','-ss',str(t0),'-t',str(t1-t0),'-i',v,'-vf',f'fps=30,scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=sp.PIPE).stdout
    return np.frombuffer(b,np.uint8)[:len(b)//(W*H*3)*(W*H*3)].reshape(-1,H,W,3)
def beat(v,fps=30.):
    """period by autocorrelation of what is left after the slow trend is taken out"""
    v=np.asarray(v,float); n=len(v)
    if n<24: return None
    k=min(n//2*2-1,45); p=np.pad(v,k//2,'edge'); d=v-np.convolve(p,np.ones(k)/k,'valid')[:n]; amp=float(np.std(d)*1.414)
    if amp<1e-4: return None
    a=np.correlate(d,d,'full')[n-1:]; a=a/a[0]; i=np.where(a<0)[0]
    if not len(i): return None
    j=int(i[0]); m=j+int(np.argmax(a[j:max(j+2,n*2//3)])); return dict(period=round(m/fps,2),sure=round(float(a[m]),2),swing=round(amp,4))
def main():
    a=[x for x in sys.argv[1:] if x[:2]!='--']; o=dict((x[2:]+'=1').split('=')[:2] for x in sys.argv[1:] if x[:2]=='--')
    v,t0,t1=a[0],float(a[1]),float(a[2]); m,_,q=a[3].partition(':'); F=read(v,t0,t1); H,W=F.shape[1:3]; K=float(o.get('slow',1))
    ref=np.median(F[:6] if m=='diff' else F[-6:],0).astype(np.int16) if m in('diff','left') else None; B=[float(x) for x in o['box'].split(',')] if 'box' in o else [0,0,W/H,1]; x0,y0,x1,y1=[int(b*H) for b in B]
    R=[];C=[]
    for f in F:
        if m in('diff','left'): k=np.abs(f.astype(np.int16)-ref).max(2)>float(q)
        elif m=='color': c=[float(x) for x in q.split(',')]; k=np.abs(f.astype(float)-np.array(c[2::-1])).max(2)<c[3]
        else: g=f.max(2); k=g>float(q) if m=='bright' else g<float(q)
        k=k.astype(np.uint8); z=np.zeros_like(k); z[y0:y1,x0:x1]=k[y0:y1,x0:x1]; z=cv2.morphologyEx(cv2.medianBlur(z,5),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
        n,l,s,_=cv2.connectedComponentsWithStats(z); ok=[i for i in range(1,n) if s[i,4]>=float(o.get('min',40))]
        if 'one' in o and ok: ok=[max(ok,key=lambda i:s[i,4])]
        z=np.isin(l,ok).astype(np.uint8) if ok else z*0; C.append(z); ys,xs=np.nonzero(z)
        if len(xs)<20: R.append([0]*9); continue
        lo,hi=np.percentile(xs,[1,99]); tp,bt=np.percentile(ys,[1,99]); mu=cv2.moments(z,True); lean=.5*np.degrees(np.arctan2(2*mu['mu11'],mu['mu20']-mu['mu02'])); e=sum(cv2.arcLength(c,True) for c in cv2.findContours(z,0,2)[0])
        R.append([len(xs)/H/H,(hi-lo)/H,(bt-tp)/H,xs.mean()/H,ys.mean()/H,tp/H,hi/H,lean,12.566*len(xs)/max(e*e,1)])
    R=np.array(R); n=len(R); N=['area','w','h','x','y','top','far','lean','round']; T=np.arange(n)/30/K
    print('t     '+'  '.join(f'{x:>6}' for x in N))
    for i in np.linspace(0,n-1,min(n,int(o.get('rows',14)))).astype(int): print(f'{T[i]:5.2f} '+'  '.join(f'{x:6.3f}' if j!=7 else f'{x:6.1f}' for j,x in enumerate(R[i])))
    for j in(0,1,2):
        s=np.convolve(np.pad(R[:,j],2,'edge'),np.ones(5)/5,'valid'); p=int(np.argmax(s)); lo=s[:p+1].min(); g=lambda r:next((T[i] for i in range(p+1) if s[i]>=lo+r*(s[p]-lo)),None); print(N[j],f'min {lo:.3f} 10% {g(.1):.2f} 50% {g(.5):.2f} 90% {g(.9):.2f} peak {s[p]:.3f} at {T[p]:.2f} end {s[-1]:.3f}')
    for j in(0,1,2,3,4,7): b=beat(R[:,j],30*K); print('beat',N[j],b)
    if 'out' in o: json.dump(dict(fps=30*K,cols=N,rows=[[round(float(x),4) for x in r] for r in R]),open(o['out'],'w'))
    if 'look' in o:
        P=[]
        for i in np.linspace(0,n-1,6).astype(int): f=F[i].copy(); cv2.drawContours(f,cv2.findContours(C[i],0,2)[0],-1,(80,255,0),2); P.append(f)
        cv2.imwrite(o['look'],np.vstack([np.hstack(P[:3]),np.hstack(P[3:])]))
if __name__=='__main__': main()
