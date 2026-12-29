"""General motion tracker: follows ANY part (head, hand, prop, background) with BootsTAPIR, on the CPU.
track_points.py FRAMES_DIR T0 T1 OUT.json  name=X0,Y0,X1,Y1@T [name=...]  [--step=1] [--grid=5] [--width=256] [--threads=3]
Each box marks the part on a clear frame T (seconds) in frame pixels; several boxes may share one name when
the part is hidden or turns: each frame takes the most certain one, brought to the pose of the first box.
Output {name: [[frame, x, y, scale, rotation, sure 0..1, fit error px], ...]}; x,y = where the box centre went.
Needs setup.sh once. Keep T1-T0 under about 6 s per call (memory and time); join parts later in motion.json.
Code and weights: Google DeepMind, Apache 2.0 (commercial use allowed). A fit error above ~4 px means the part bends:
split it into smaller boxes (palm, each finger)."""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys,os,json,math,time,cv2,numpy as np,torch
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from chain import join
a=[x for x in sys.argv[1:] if '--' not in x[:2]]; opt=dict(x[2:].split('=') for x in sys.argv[1:] if x.startswith('--'))
home=os.environ.get('COTRACKER',os.path.expanduser('~/.cache/motion-copy')); sys.path.insert(0,home+'/tapnet')
from tapnet.torch import tapir_model
D,t0,t1,out=a[0],float(a[1]),float(a[2]),a[3]; step=int(opt.get('step',1)); G=int(opt.get('grid',5))
fr=list(range(round(t0*30),round(t1*30)+1,step)); ims=[cv2.imread(f'{D}/f_{i+1:04d}.jpg') for i in fr]; H,W=ims[0].shape[:2]
vid=torch.from_numpy(np.stack([im[...,::-1] for im in ims]).copy()).permute(0,3,1,2)[None].float()
q=[];own=[];boxes=[]
for k,s in enumerate(a[4:]):
    n,b=s.split('='); b,t=b.split('@'); x0,y0,x1,y1=map(float,b.split(',')); f=min(range(len(fr)),key=lambda j:abs(fr[j]-float(t)*30)); boxes.append((n,(x0+x1)/2,(y0+y1)/2,f))
    for gx in np.linspace(.08,.92,G):
        for gy in np.linspace(.08,.92,G): q.append([f,x0+gx*(x1-x0),y0+gy*(y1-y0)]); own.append(k)
own=np.array(own); s=time.time()
torch.set_num_threads(int(opt.get('threads',max(1,(os.cpu_count() or 2)-1))))
RH,RW=256,int(opt.get('width',256)); v2=torch.nn.functional.interpolate(vid[0],size=(RH,RW),mode='area').permute(0,2,3,1)[None]/127.5-1
m=tapir_model.TAPIR(pyramid_level=1); m.load_state_dict(torch.load(home+'/bootstapir_checkpoint_v2.pt',map_location='cpu',weights_only=True)); m.eval()
qp=torch.tensor([[f,y*RH/H,x*RW/W] for f,x,y in q],dtype=torch.float32)[None]
with torch.no_grad(): o=m(v2,qp,query_chunk_size=64)
tr=(o['tracks'][0].numpy()*[W/RW,H/RH]).transpose(1,0,2); vi=(((1-torch.sigmoid(o['occlusion']))*(1-torch.sigmoid(o['expected_dist'])))[0].numpy().T)>.5
def fit(A,B):
    """similarity A->B, trimmed twice against strays"""
    k=np.ones(len(A),bool)
    for _ in range(3):
        a,b=A[k],B[k]; ma,mb=a.mean(0),b.mean(0); u,v=a-ma,b-mb; d=(u**2).sum()+1e-9
        c=(u*v).sum()/d; e=(u[:,0]*v[:,1]-u[:,1]*v[:,0]).sum()/d; R=np.array([[c,-e],[e,c]]); r=np.linalg.norm((A-ma)@R.T+mb-B,axis=1)
        n=r<=max(1.,np.median(r[k])*2.5)
        if n.sum()<4: break
        k=n
    return R,ma,mb,math.hypot(c,e),math.degrees(math.atan2(e,c)),float(np.median(r[k]))
per=[{} for _ in boxes]
for j,f in enumerate(fr):
    for k,(n,cx,cy,f0) in enumerate(boxes):
        g=own==k; ok=g&vi[j]; sh=ok.sum()/g.sum()
        if ok.sum()<4: continue
        R,ma,mb,sc,ro,er=fit(tr[f0][ok],tr[j][ok]); x,y=(np.array([cx,cy])-ma)@R.T+mb
        per[k][f]=[float(x),float(y),sc,ro,float(sh)/(1+max(0,er-1)),er]        # sure = visible share, lowered where the points do not move as one piece
res={}
for n in dict.fromkeys(b[0] for b in boxes): d=join(n,[(b[1],b[2],per[k]) for k,b in enumerate(boxes) if b[0]==n]); res[n]=[[f,*[round(v,3) for v in d[f]]] for f in sorted(d)]
json.dump(res,open(out,'w')); print(f'{len(fr)} frames, {len(q)} points, {time.time()-s:.0f} s')
for n,v in res.items(): print(n,'seen in',len(v),'frames; unsure (<.5) in',sum(r[5]<.5 for r in v),'; median fit error',np.median([r[6] for r in v]))
