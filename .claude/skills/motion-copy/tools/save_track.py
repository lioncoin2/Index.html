"""save_track.py LIBRARY.json NAME IN.json[:part] T0 T1 [--unit=106] [--sure=.5] [--width=854] [--tilt=0]
Puts one tracker result in the library: 1280x720 stage, unsure frames bridged (gap up to 0.4 s, else refused), light smoothing.
--tilt = degrees the part leans (clockwise +) inside the FIRST box given to the tracker; 0 only if it stands upright there.
IN = output of track_flow / track_points (with :part) or track_eye_pair (scale = pupil distance / --unit)."""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys,json,os,numpy as np
from scipy.signal import savgol_filter
a=[x for x in sys.argv[1:] if x[:2]!='--']; o=dict(x[2:].split('=') for x in sys.argv[1:] if x[:2]=='--'); L,N,I,t0,t1=a[0],a[1],a[2],float(a[3]),float(a[4]); f,_,p=I.partition(':'); K=1280/float(o.get('width',854)); u=float(o.get('unit',106)); need=float(o.get('sure',.5)); tilt=float(o.get('tilt',0))
d=json.load(open(f)); R=[r[:5] for r in d[p] if r[5]>=need] if p else [[r[0],r[1],r[2],r[3]/u,r[4]] for r in d]
A,B=round(t0*30),round(t1*30); R=np.array([r for r in R if A<=r[0]<=B],float)
if len(R)<9: sys.exit('too few sure frames')
g=np.diff(np.concatenate([[A],R[:,0],[B]])).max()
if g>12: sys.exit(f'a gap of {g/30:.1f} s has no sure frame; add a box there or read it from grid.py')
F=np.arange(A,B+1); V=[np.interp(F,R[:,0],R[:,k]) for k in (1,2,3)]+[np.rad2deg(np.interp(F,R[:,0],np.unwrap(np.deg2rad(R[:,4]))))]; V=[savgol_filter(v,7,2) for v in V]
j=json.load(open(L)) if os.path.exists(L) else dict(fps=30,about='x,y on a 1280x720 stage, scale, rotation in degrees; one row per frame',tracks={})
j['tracks'][N]=[[round(float(V[0][i]*K),1),round(float(V[1][i]*K),1),round(float(V[2][i]),3),round(float(V[3][i])+tilt,1)] for i in range(len(F))]; json.dump(j,open(L,'w'),separators=(',',':')); s=np.hypot(np.diff(V[0]),np.diff(V[1]))*K
print(f'{N}: {len(F)/30:.1f} s, {len(R)/len(F):.0%} measured, fastest {s.max()*30:.0f} px/s, x {V[0].min()*K:.0f}-{V[0].max()*K:.0f}, tilt {V[3].min()+tilt:.0f}..{V[3].max()+tilt:.0f}')
