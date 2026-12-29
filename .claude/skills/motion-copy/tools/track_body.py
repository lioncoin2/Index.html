"""Measures a whole body: every joint of a person, not only the head. Needs torch (setup.sh deep).
track_body.py FRAMES_DIR KEYS.json OUT.json [--library=library/bodies.json --name=r3.puppet] [--view=check.jpg] [--soft] (limbs drawn as one bending line)
KEYS.json = {"mask":{"min":[110,0,0],"max":[255,75,70]}  colour range R,G,B of the body on the frame,
                      or {"back":[r,g,b],"far":60}       everything unlike the plain background,
                      or {"parts":{"armL":[[r,g,b],tol],..,"skin":..},"of":{"armL":["elbowL","handL"],"torso":["hip"],"hair":["head"],..}}
                         a person in several flat colours: near and far limb usually have two tones. "of" says which bones a colour belongs to
                         (a bone is named by its far joint, the torso is "hip"); best of the three, limbs that cross are not mixed up,
  "poses":{"248.0":{"head":[x,y],"neck":..,"hip":..,"elbowL":..,"handL":..,"elbowR":..,"handR":..,"kneeL":..,"footL":..,"kneeR":..,"footR":..}, ...}}
Read the poses on enlarged frames with a grid, one about every 0.3-0.4 s and at each extreme (L and R stay the same limb all the time).
The tool then moves a jointed figure until it covers the body in every frame. It prints the overlap: under .80 is not a measurement.
Library row per frame: hip x, hip y (stage 1280x720), then degrees: torso head upL loL upR loR thL shL thR shR.
The 13th number is the size of the body in percent (nearer, further). 0 = hanging straight down (head: straight up on the torso, torso: upright); each angle counts from its parent; clockwise +."""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys,json,math,os,cv2,numpy as np,torch
torch.set_flush_denormal(True); torch.set_num_threads(2)     # far fields give numbers so small that they cost ten times the time
a=[x for x in sys.argv[1:] if x[:2]!='--']; o=dict((x[2:]+'=1').split('=')[:2] for x in sys.argv[1:] if x[:2]=='--')
D,J,OUT=a[:3]; J=json.load(open(J)); ts=sorted(J['poses'],key=float); KF=[round(float(t)*30) for t in ts]; F=np.arange(KF[0],KF[-1]+1)
JN='head neck hip elbowL handL elbowR handR kneeL footL kneeR footR'.split(); P=np.array([[J['poses'][t][n] for n in JN] for t in ts],float); I={n:i for i,n in enumerate(JN)}
pad=30; x0,y0=np.maximum(0,P.min((0,1))-pad).astype(int); x1,y1=(P.max((0,1))+pad).astype(int); first=cv2.imread(f'{D}/f_{F[0]+1:04d}.jpg'); W=first.shape[1]; x1=min(x1,W); y1=min(y1,first.shape[0]); st=max(1,round(max(x1-x0,y1-y0)/float(o.get('fine',60))))
m=J['mask']; M=[]; PM={k:[] for k in m.get('of',{})}
for f in F:
    g=cv2.imread(f'{D}/f_{f+1:04d}.jpg')[y0:y1,x0:x1,::-1].astype(int)
    if 'parts' in m:
        z={k:np.abs(g-np.array(c)).max(2)<=t for k,(c,t) in m['parts'].items()}; q=np.any(list(z.values()),0); q=cv2.morphologyEx(q.astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)))      # eyes, mouth and words over the body are body
        for k in PM: PM[k].append(cv2.GaussianBlur(cv2.morphologyEx(z[k].astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8)).astype(np.float32),(0,0),.8)[::st,::st])
    else: q=np.all((g>=m['min'])&(g<=m['max']),2) if 'min' in m else np.abs(g-np.array(m['back'])).sum(2)>m.get('far',60)
    q=cv2.morphologyEx(q.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); M.append(cv2.GaussianBlur(q.astype(np.float32),(0,0),.8)[::st,::st])
M=torch.tensor(np.array(M)); PM={k:torch.tensor(np.array(v)) for k,v in PM.items()}; BN=dict(head=0,hip=1,elbowL=2,handL=3,elbowR=4,handR=5,kneeL=6,footL=7,kneeR=8,footR=9); H_,W_=M.shape[1:]; gy,gx=torch.meshgrid(torch.arange(H_)*st+float(y0),torch.arange(W_)*st+float(x0),indexing='ij'); G=torch.stack([gx,gy],-1)[None]
ang=lambda p,q:np.arctan2(-(q[:,0]-p[:,0]),q[:,1]-p[:,1])              # 0 = down, clockwise +
g=lambda n:P[:,I[n]]
B=[('neck','head'),('hip','neck'),('neck','elbowL'),('elbowL','handL'),('neck','elbowR'),('elbowR','handR'),('hip','kneeL'),('kneeL','footL'),('hip','kneeR'),('kneeR','footR')]
A0=np.stack([np.interp(F,KF,np.unwrap(ang(g(p),g(q)))) for p,q in B],1); H0=np.stack([np.interp(F,KF,g('hip')[:,k]) for k in (0,1)],1); L0=np.array([np.median(np.linalg.norm(g(p)-g(q),axis=1)) for p,q in B])
T=lambda v:torch.tensor(np.array(v),dtype=torch.float32); size=L0[1]+L0[6]+L0[7]
A,H=T(A0).requires_grad_(),T(H0).requires_grad_(); lL=T(np.log(L0)).requires_grad_(); lR=T(np.log(size*np.array([.12,.12,.05,.045,.05,.045,.075,.05,.075,.05]))).requires_grad_(); SC=torch.zeros(len(F)).requires_grad_()   # nearer or further away: one size for each frame
def joints():
    L=lL.exp(); d=torch.stack([-torch.sin(A),torch.cos(A)],-1)*L[None,:,None]*SC.exp()[:,None,None]; hip=H; neck=hip+d[:,1]; s=neck-d[:,1]*.12; eL,eR=s+d[:,2],s+d[:,4]; kL,kR=hip+d[:,6],hip+d[:,8]
    return [(neck,neck+d[:,0]),(hip,neck),(s,eL),(eL,eL+d[:,3]),(s,eR),(eR,eR+d[:,5]),(hip,kL),(kL,kL+d[:,7]),(hip,kR),(kR,kR+d[:,9])]
def cover(parts=False):
    S=[]
    JT=joints()
    for k,(p,q) in enumerate(JT):
        if k==0: p=p+(q-p)*.75
        if o.get('soft') and k>1:                                              # a limb without a joint: one curve, the elbow only pulls it
            i=k-k%2; a0,e0=JT[i]; b0=JT[i+1][1]; z0=e0+.55*(e0-(a0+b0)/2); cv=lambda u:(1-u)**2*a0+2*u*(1-u)*z0+u*u*b0; us=[0,.17,.34,.5] if k%2==0 else [.5,.66,.83,1]
            dd=[]
            for u0,u1 in zip(us,us[1:]): c0,c1=cv(u0),cv(u1); v=(c1-c0)[:,None,None]; w=G-c0[:,None,None]; u=((w*v).sum(-1)/(v*v).sum(-1).clamp(min=1e-3)).clamp(0,1); dd.append((w-u[...,None]*v).norm(dim=-1))
            S.append(torch.stack(dd).min(0).values-lR.exp()[k]*SC.exp()[:,None,None]); continue
        v=(q-p)[:,None,None]; w=G-p[:,None,None]; u=((w*v).sum(-1)/(v*v).sum(-1).clamp(min=1e-3)).clamp(0,1); S.append((w-u[...,None]*v).norm(dim=-1)-lR.exp()[k]*SC.exp()[:,None,None])
    if parts: return torch.sigmoid(-torch.stack(S).min(0).values/(.7*st)),{k:torch.sigmoid(-torch.stack([S[BN[b]] for b in v]).min(0).values/(.7*st)) for k,v in m['of'].items()}
    return torch.sigmoid(-torch.stack(S).min(0).values/(.7*st))
def iou(C): c=(C>.5).float(); m_=(M>.5).float(); return ((c*m_).sum((1,2))/((c+m_)>0).float().sum((1,2))).numpy()
with torch.no_grad(): print('overlap of the poses read by eye: %.2f'%iou(cover()).mean())
op=torch.optim.Adam([{'params':[A],'lr':.03},{'params':[H],'lr':.35},{'params':[lL],'lr':.008},{'params':[lR],'lr':.02},{'params':[SC],'lr':.006}]); A1=T(A0); n=int(o.get('steps',160))
t_=__import__('time').time()
for i in range(n):
    if i==20: print('about %.0f s'%((__import__('time').time()-t_)/20*n),flush=True)
    if i==int(n*.7):
        for q in op.param_groups: q['lr']*=.3
    op.zero_grad(); C,Q=cover(True) if PM else (cover(),{}); inter=(C*M).sum((1,2)); un=(C+M-C*M).sum((1,2)); acc=((A[2:]-2*A[1:-1]+A[:-2])**2).mean(); acH=((H[2:]-2*H[1:-1]+H[:-2])**2).mean()
    loss=(1-inter/un).mean()+9*acc+.02*acH+.01*((A-A1)**2).mean()+.3*((lL-T(np.log(L0)))**2).mean(); loss=loss+20*((SC[2:]-2*SC[1:-1]+SC[:-2])**2).mean()+.05*(SC**2).mean()+sum(1-(Q[k]*PM[k]).sum((1,2)).mean()/PM[k].sum((1,2)).mean().clamp(min=1)+.5*(1-(Q[k]*PM[k]).sum()/Q[k].sum()) for k in Q)*(.3 if i<n*.6 else .03); loss.backward(); op.step()
with torch.no_grad(): C=cover(); U=iou(C); JT=[(p.numpy(),q.numpy()) for p,q in joints()]
print(f'{len(F)} frames, overlap mean {U.mean():.2f}, worst {U.min():.2f} at {F[U.argmin()]/30:.2f} s')
R=np.rad2deg(A.detach().numpy()); h=H.detach().numpy(); SC=SC.detach(); up=lambda v:(v+180)%360-180
torso=up(R[:,1]-180); rows=np.stack([torso,up(R[:,0]-R[:,1])]+[c for i in (2,4,6,8) for c in (up(R[:,i]-torso),up(R[:,i+1]-R[:,i]))],1)
rows=np.rad2deg(np.unwrap(np.deg2rad(rows),axis=0)); K=(720 if first.shape[0]>W else 1280)/W; res=[[round(float(v),1) for v in [h[i,0]*K,h[i,1]*K,*rows[i],100*math.exp(float(SC[i]))]] for i in range(len(F))]
json.dump(dict(t0=F[0]/30,bones={'%s-%s'%b:round(float(v)*K,1) for b,v in zip(B,lL.exp().detach())},widths=[round(float(v)*K,1) for v in lR.exp().detach()],overlap=round(float(U.mean()),3),rows=res),open(OUT,'w'))
if o.get('view'):
    T_=[]
    for i in np.linspace(0,len(F)-1,24).round().astype(int):
        im=cv2.resize(cv2.imread(f'{D}/f_{F[i]+1:04d}.jpg')[y0:y1,x0:x1],None,fx=2,fy=2)
        for k,(p,q) in enumerate(JT): c=[(255,255,255),(255,255,255),(0,255,0),(0,255,0),(255,255,0),(255,255,0),(0,255,255),(0,255,255),(255,0,255),(255,0,255)][k]; s=lambda v:tuple(int(round((v[i,j]-[x0,y0][j])*2)) for j in (0,1)); cv2.line(im,s(p),s(q),c,3); cv2.circle(im,s(q),5,c,-1)
        cv2.putText(im,f'{F[i]/30:.2f} {U[i]:.2f}',(4,20),0,.6,(0,255,255),2); T_.append(im)
    cv2.imwrite(o['view'],np.vstack([np.hstack(T_[r:r+8]) for r in (0,8,16)]))
if o.get('library'):
    if U.mean()<.8: sys.exit('overlap too low, not stored: add poses where it is worst')
    p=o['library']; j=json.load(open(p)) if os.path.exists(p) else dict(fps=30,columns='x y torso head upL loL upR loR thL shL thR shR',bodies={}); j['bodies'][o['name']]=res; json.dump(j,open(p,'w'),separators=(',',':')); print('stored',o['name'],len(res)/30,'s')
