"""Layer one: recorded human movement for our drawn people (`things/bodymove.tsx` puts the drawing on it).
 find WORD..                      takes whose description has all the words (index of 2,500 CMU takes)
 raw TAKE [FROM TO] [-n 32] [--hz=60]     sheet of stick poses of a take, to choose the seconds
 add NAME TAKE [FROM TO] [--loop[=SECONDS]] [--hands] [--steps] [--face=travel|DEG] [--sit] [--note=TEXT]
        --loop    the best seam (about SECONDS long), blended          --hands  hands that rest stay where they are (rungs, bar, wall)
        --steps   feet may stand at any height (stairs, ladder)        --face   what counts as forward: way of travel, or the start turned by DEG
        --sit     hips that rest stay still, feet may leave the floor     --drop=30 the body hangs lower under the hands
        --cut     FROM TO is one round of an endless climb: it goes on higher
 show NAME                        recorded sticks above, the same poses in the measures of `Figure` below
 pack                             library/bodymoves/*.json -> engine/src/things/bodymoves.json (add does it)
Source: CMU motion capture, BVH by B. Hahne; free for research and commercial use. Run with python -I."""
import sys,os,json,math,re,glob,subprocess as sp
import numpy as np
from PIL import Image,ImageDraw
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); L=S+'/library/bodymoves'; C=os.path.expanduser('~/.cache/motion-copy/mocap'); URL='https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/'
U=118.; ARM=60.; LEG=61.; D=math.pi/180; os.makedirs(C,exist_ok=True); os.makedirs(L,exist_ok=True)
def get(path,to):
    if not os.path.exists(to):
        sp.run(['curl','-sSf','-m','50','-o',to+'.part',URL+path],check=True); os.replace(to+'.part',to)
    return to
def index():
    r={}
    for l in open(get('cmu-mocap-index-text.txt',C+'/index.txt'),errors='replace'):
        m=re.match(r'(\d+_\d+)\s+(.*)',l)
        if m: r[m[1]]=m[2].strip()
    return r
def take(name):
    if not re.fullmatch(r'\d{2,3}_\d{2}',name): raise SystemExit('TAKE looks like 143_32')
    return get(f"data/{int(name.split('_')[0]):03d}/{name}.bvh",f'{C}/{name}.bvh')
def smooth(a,s):
    if s<=0: return a
    r=int(3*s+1); k=np.exp(-.5*(np.arange(-r,r+1)/s)**2); k/=k.sum(); b=np.concatenate([np.repeat(a[:1],r,0),a,np.repeat(a[-1:],r,0)]); return np.apply_along_axis(lambda v:np.convolve(v,k,'valid'),0,b)
def bvh(path):
    """only numbers and names are read; positions of all joints per frame (120 fps), first frame = T-pose"""
    tx=open(path,errors='replace').read(); head,mot=tx.split('MOTION',1); J=[];st=[];last=None
    for w in head.splitlines():
        w=w.split()
        if not w: continue
        if w[0] in('ROOT','JOINT'): last=len(J); J.append([w[1],st[-1] if st else -1,None,[]])
        elif w[0]=='End': last=len(J); J.append([J[st[-1]][0]+'End',st[-1],None,[]])
        elif w[0]=='{': st.append(last)
        elif w[0]=='}': st.pop()
        elif w[0]=='OFFSET': J[last][2]=[float(x) for x in w[1:4]]
        elif w[0]=='CHANNELS': J[last][3]=w[2:]
    ls=mot.strip().splitlines(); M=np.array([[float(x) for x in l.split()] for l in ls[2:] if l.strip()]); T=len(M); P={};G={};c=0
    def rot(ax,a):
        a=a*D; c_,s_=np.cos(a),np.sin(a); R=np.zeros((T,3,3)); i={'X':0,'Y':1,'Z':2}[ax]; j,k=(i+1)%3,(i+2)%3; R[:,i,i]=1;R[:,j,j]=c_;R[:,k,k]=c_;R[:,j,k]=-s_;R[:,k,j]=s_; return R
    for n,p,o,ch in J:
        o=np.array(o); pos=np.tile(o,(T,1)); R=np.tile(np.eye(3),(T,1,1))
        for q in ch:
            v=M[:,c]; c+=1
            if q.endswith('position'): pos=pos.copy(); pos[:,'XYZ'.index(q[0])]=v if p<0 else pos[:,'XYZ'.index(q[0])]+v
            else: R=R@rot(q[0],v)
        if p>=0: pn=J[p][0]; pos=P[pn]+np.einsum('tij,tj->ti',G[pn],pos); R=G[pn]@R
        P[n]=pos; G[n]=R
    return P,G
KEEP=['LeftUpLeg','LeftLeg','LeftFoot','LeftToeBase','RightUpLeg','RightLeg','RightFoot','RightToeBase','LeftArm','LeftForeArm','LeftHand','RightArm','RightForeArm','RightHand','Neck1','Head','HeadF','HeadU','LThumbV','RThumbV']; I={k:i for i,k in enumerate(KEEP)}
HZ={143:60,141:60,79:60}      # recorded slower than the 120 frames a second which every BVH claims; seen from walks (1.2 m/s) and jumps
def load(name,hz=0):
    """30 fps, leg = 1, floor = 0: array [t, joint, xyz], x = the person's left, y up, z forward in the T-pose"""
    P,G=bvh(take(name)); n=lambda a,b:np.linalg.norm(P[a][0]-P[b][0]); leg=(n('LeftUpLeg','LeftLeg')+n('LeftLeg','LeftFoot')+n('RightUpLeg','RightLeg')+n('RightLeg','RightFoot'))/2
    P['HeadF']=P['Head']+leg*.2*np.einsum('tij,j->ti',G['Head']@G['Head'][0].T,[0,0,1.]); P['HeadU']=P['Head']+leg*.2*np.einsum('tij,j->ti',G['Head']@G['Head'][0].T,[0,1.,0])
    for s,k in(('Left','LThumb'),('Right','RThumb')):
        v=P[k+'End']-P[s+'Hand']; a=P[s+'Hand']-P[s+'ForeArm']; a=a/np.linalg.norm(a,axis=1)[:,None]; v=v-a*(v*a).sum(1)[:,None]; P[k+'V']=P[s+'Hand']+leg*.2*v/(np.linalg.norm(v,axis=1)[:,None]+1e-9)
    A=np.stack([P[k] for k in KEEP],1)/leg; tp=A[0]; A=A[1:]; Q=A.copy(); hz=int(hz or HZ.get(int(name.split('_')[0]),120))
    for k in KEEP: Q[:,I[k]]=smooth(A[:,I[k]],{'LThumbV':14,'RThumbV':14,'LeftToeBase':6,'RightToeBase':6}.get(k,4.5)*hz/120)
    A=Q[::hz//30]; toe=np.concatenate([A[:,I['LeftToeBase'],1],A[:,I['RightToeBase'],1]]); A[...,1]-=np.percentile(toe,4)-.055
    arm=(np.linalg.norm(tp[I['LeftArm']]-tp[I['LeftForeArm']])+np.linalg.norm(tp[I['LeftForeArm']]-tp[I['LeftHand']])+np.linalg.norm(tp[I['RightArm']]-tp[I['RightForeArm']])+np.linalg.norm(tp[I['RightForeArm']]-tp[I['RightHand']]))/2
    v=tp[I['LeftToeBase']]-tp[I['LeftFoot']]; b=(tp[I['LeftArm']]+tp[I['RightArm']]-tp[I['LeftUpLeg']]-tp[I['RightUpLeg']]); return A,arm,(math.atan2(v[1],math.hypot(v[0],v[2])),math.atan2(b[2],b[1]))
def turn(A,a):
    """turn about the vertical; yaw a = facing (sin a, cos a) in x,z"""
    c,s=math.cos(a),math.sin(a); B=A.copy(); B[...,0]=A[...,0]*c+A[...,2]*s; B[...,2]=-A[...,0]*s+A[...,2]*c; return B
def yawof(A,a,b): v=A[:,I[a]]-A[:,I[b]]; return np.unwrap(np.arctan2(-v[:,2],v[:,0]))      # left minus right: facing z = 0
# ---- the bones of Figure, copied from rig0: x right (= the person's left), y DOWN, z forward
uni=lambda v:v/(np.linalg.norm(v)+1e-9)
def bone(A,T,a,ax,g,out,o,dn=None):
    d=T-A; m=np.linalg.norm(d); Q=min(m,2*a*.997); n=uni(d); h0=np.cross(ax,n)*g; h=h0+out*min(1.6,max(0,o))*(.35+.65*min(1,np.linalg.norm(h0)))
    if dn is not None: h=h+dn*.3
    h=h-n*(h@n)
    if h@h0<0: h=h-h0*((h@h0)/((h0@h0) or 1))
    h=uni(h) if np.linalg.norm(h)>=.02 else np.array([0,1.,0]) if dn is not None else np.array([0,0,1.])
    return A+n*Q/2+h*math.sqrt(max(0,a*a-Q*Q/4)),A+n*Q,h
DN=np.array([0,1.,0])
def frame(le,si,tw):
    up=uni(np.array([math.sin(si),-math.cos(le)*math.cos(si),math.sin(le)])); return up,uni(np.array([math.cos(tw),math.sin(si),-math.sin(tw)])),uni(np.array([math.cos(tw*.4),0,-math.sin(tw*.4)]))
def shoulder(le,si,tw,g,ha):
    up,ax,hx=frame(le,si,tw); li=min(1,max(0,-ha[1]*120/90)); return up*104+ax*g*(34-li*5)+up*(-15+li*19),ax
RY=lambda v,a:np.array([v[0]*math.cos(a)+v[2]*math.sin(a),v[1],-v[0]*math.sin(a)+v[2]*math.cos(a)])
def runs(m,least):
    r=[];i=0
    while i<len(m):
        if m[i]:
            j=i
            while j<len(m) and m[j]: j+=1
            if j-i>=least: r.append((i,j))
            i=j
        else: i+=1
    return r
def fill(d,known):
    """corrections known at rest go smoothly over into each other between"""
    n=len(d); k=np.where(known)[0]
    if not len(k): return d*0
    r=np.zeros_like(d); r[:k[0]]=d[k[0]]; r[k[-1]:]=d[k[-1]]
    for a,b in zip(k[:-1],k[1:]):
        for i in range(a,b): u=(i-a)/(b-a); u=u*u*(3-2*u); r[i]=d[a]*(1-u)+d[b]*u
    return r
def retarget(A,arm,tpose,o):
    """recorded joints -> what Figure wants, feet nailed down while they stand. Returns columns, contacts"""
    flat0,lean0=tpose; T=len(A); g=lambda k:A[:,I[k]]; sp3=lambda v:np.linalg.norm(np.gradient(v,axis=0),axis=1)*30
    Py=yawof(A,'LeftUpLeg','RightUpLeg'); Qy=yawof(A,'LeftArm','RightArm'); Qy+=2*math.pi*np.round((np.median(Py-Qy))/(2*math.pi))
    tw=np.clip(smooth(((Qy-Py)/.6)[:,None],1)[:,0],-1.2,1.2); Y=Qy-tw
    hipc=(g('LeftUpLeg')+g('RightUpLeg'))/2; shc=(g('LeftArm')+g('RightArm'))/2; hip=hipc*U; ank0=[]
    F={}
    for s in('Left','Right'):
        a,t=g(s+'Foot'),g(s+'ToeBase'); v=t-a; F[s]=[a,t,np.arctan2(v[:,1],np.hypot(v[:,0],v[:,2])),sp3(t),sp3(a)]
        m=(F[s][3]<.35)&(F[s][4]<.35); m=m if o['steps'] or m.sum()<4 else m&(t[:,1]<.1); 
        if m.sum()>=4: q=np.percentile(F[s][2][m],25) if not o['sit'] else np.median(F[s][2][m]); F[s].append(q if abs(q-flat0)<.45 else flat0)
        else: F[s].append(flat0)
        ank0+=list(a[m,1]-t[m,1]) if m.sum() else []
    a0=.055+(min(.16,max(.03,float(np.percentile(ank0,25)))) if ank0 else .09)
    hip[:,1]=(hipc[:,1]-a0)*U+13
    if o['sit']:
        m=sp3(hipc)<.12
        for i,j in runs(m,12): w=np.minimum(1,np.minimum(np.arange(j-i),np.arange(j-i)[::-1])/6.)[:,None]; hip[i:j]=hip[i:j]*(1-w)+hip[i:j].mean(0)*w
    col={}; con=[]; feet={}
    col['tw']=tw/D; le=np.zeros(T); si=np.zeros(T)
    for i in range(T): v=RY(shc[i]-hipc[i],-Y[i]); v=uni(v); si[i]=math.asin(np.clip(v[0],-.95,.95)); le[i]=math.atan2(v[2]*math.cos(si[i]),v[1])-lean0
    le=np.unwrap(le); col['le']=le/D; col['si']=si/D
    for s,side in(('Left',1),('Right',-1)):
        a,t,el,vt,va,ref=F[s]; pp=-(el-ref)/D; pp=np.clip(smooth(pp[:,None],1)[:,0],-55,80); pp=np.sign(pp)*np.maximum(0,np.abs(pp)-5)
        fy=np.unwrap(np.arctan2((t-a)[:,0],(t-a)[:,2])); ko=np.zeros(T); kn=g(s+'Leg'); hj=g(s+'UpLeg')
        for i in range(T):
            ax=frame(le[i],si[i],tw[i])[2]; f=lambda v:RY(v,-Y[i])*[1,-1,1]; A0,B0,K0=f(hj[i]),f(a[i]),f(kn[i]); n=uni(B0-A0); kd=(K0-A0); kd=kd-n*(kd@n); str_=np.linalg.norm(kd)
            wo=((((fy[i]-Y[i])*side)/D+180)%360-180-14)/16; best=min(np.linspace(0,1.5,16),key=lambda q:-(bone(A0,B0,.5,ax,1,ax*side,q)[2]@uni(kd))*min(1,str_*6)*2+.12*(q-min(1.5,max(0,wo)))**2+.05*q); ko[i]=best
        ko=smooth(ko[:,None],3)[:,0]; an=a*U; an[:,1]=(a[:,1]-a0)*U+13; out=np.stack([np.cos(Y),0*Y,-np.sin(Y)],1)*side*5; an=an+smooth(out,6)
        ph=Y+side*(14+16*ko)*D; dirv=np.stack([np.sin(ph),0*ph,np.cos(ph)],1); c,q=np.cos(pp*D),np.sin(pp*D)
        off=lambda y,z:dirv*(z*c-y*q)[:,None]+np.stack([0*c,-(y*c+z*q),0*c],1); ball,heel=off(6,20),off(4,-7)
        slow=(np.minimum(vt,va)<.42)
        if not o['steps']: slow&=(np.minimum(t[:,1]-.055,a[:,1]-a0)<(.09 if not o['sit'] else .05))
        else: slow&=(vt<.42)
        R=runs(slow,3); d=np.zeros((T,3)); known=np.zeros(T,bool)
        for i,j in R:
            hl=(pp[i:j]<-4)&(va[i:j]<.6); pt=an+ball; gr=0. if not o['steps'] else float(np.median((pt[i:j,1]-7)));
            if o['steps'] and abs(gr)<8: gr=0.
            m=~hl if (~hl).sum()>=2 else np.ones(j-i,bool); w=np.exp(-(vt[i:j][m]/.25)**2)+1e-3; anc=(pt[i:j][m]*w[:,None]).sum(0)/w.sum(); anc[1]=gr+7
            k=np.where(m)[0]; h1=None
            for x in range(j-i):
                q_=i+x
                if m[x] : d[q_]=anc-pt[q_]
            f0=k[0]; ha=(an+heel+d)[i+f0]; ha[1]=gr+9                               # heel strike before the ball: the heel keeps its place
            for x in range(f0): d[i+x]=ha-(an+heel)[i+x]
            for x in range(j-i):
                if x>f0 and not m[x]: d[i+x]=anc-pt[i+x]
            known[i:j]=True; con.append([side,i,j,*anc[[2,1,0]]-[0,7,0]])
        an=an+fill(d,known)
        if not o['steps'] and not o['sit']:                                        # nothing under the floor
            low=np.minimum((an+ball)[:,1]-7,(an+heel)[:,1]-9); an[:,1]+=np.maximum(0,-low)
        feet[side]=[an,pp,ko]
    # hips come down until both legs reach
    need=np.zeros(T)
    for side in(1,-1):
        for i in range(T):
            hx=frame(le[i],si[i],tw[i])[2]; h=hip[i]+RY(hx*[1,-1,1],Y[i])*side*16.8; v=feet[side][0][i]-h; hz=math.hypot(v[0],v[2]); mx=120.6; dv=-v[1]
            if math.hypot(hz,dv)>mx: need[i]=max(need[i],dv-math.sqrt(max(0,mx*mx-hz*hz)))
    if o.get('cyc'): need=np.maximum.reduce([np.roll(need,k) for k in(-1,0,1)])
    else: need=np.maximum.reduce([np.concatenate([need[:1]]*max(0,-k)+[need[max(0,k):len(need)+min(0,k)]]+[need[-1:]]*max(0,k)) for k in(-1,0,1)])
    hip[:,1]-=smooth(need[:,None],1.2)[:,0]
    for side,n in((1,'r'),(-1,'l')):
        an,pp,ko=feet[side]; col['f'+n+'x'],col['f'+n+'y'],col['f'+n+'z'],col['f'+n+'p'],col['k'+n]=an[:,0],an[:,1],an[:,2],pp,ko
    hcon=[]
    for s,side,n in(('Left',1,'r'),('Right',-1,'l')):
        v=(g(s+'Hand')-g(s+'Arm'))/arm; H=np.array([RY(v[i],-Y[i]-tw[i])*[1,-1,1] for i in range(T)]); ln=np.linalg.norm(H,axis=1); H*=np.minimum(1,.985/np.maximum(ln,1e-6))[:,None]; e=np.zeros(T)
        def sjw(i,h): x,_=shoulder(le[i],si[i],tw[i],side,h); return hip[i]+RY(x*[1,-1,1],Y[i])
        W=np.array([sjw(i,H[i])+RY(H[i]*120*[1,-1,1],Y[i]+tw[i]) for i in range(T)])
        def to(i,w,h):
            for _ in range(4): q=RY(w-sjw(i,h),-Y[i]-tw[i])*[1,-1,1]/120; h=q/max(1,np.linalg.norm(q)/.995)
            return h
        if not o['steps']:                                                         # our arms are longer than real ones: no hand goes through the floor
            fa=g(s+'Hand')-g(s+'ForeArm'); low=8+34*np.clip(-fa[:,1]/(np.linalg.norm(fa,axis=1)+1e-6),0,1)-W[:,1]; low=np.maximum(low,0)
            for i in np.where(low>0)[0]: W[i,1]+=low[i]; H[i]=to(i,W[i],H[i])
        if o['hands']:
            v3=sp3(g(s+'Hand'))
            d=np.zeros((T,3)); known=np.zeros(T,bool)
            for i,j in runs(v3<o['hands'],6):
                anc=np.median(W[i:j],0)+[0,float(o['drop']),0]; d[i:j]=anc-W[i:j]; known[i:j]=True; hcon.append([side,i,j,*anc[[2,1,0]]])
            W2=W+fill(d,known)
            for i in range(T): H[i]=to(i,W2[i],H[i])
        el=g(s+'ForeArm')
        for i in range(T):
            sj,ax=shoulder(le[i],si[i],tw[i],side,H[i]); tgt=RY(H[i]*[1,1,1],tw[i])*120; k=RY(el[i]-g(s+'Arm')[i],-Y[i])*[1,-1,1]; nn=uni(tgt); k=k-nn*(k@nn); st=np.linalg.norm(k)
            e[i]=min(np.linspace(0,1.5,16),key=lambda q:-(bone(0*tgt,tgt,60,ax,-1,ax*side,q,DN)[2]@uni(k))*min(1,st*5)+.03*q)
        e=smooth(e[:,None],3)[:,0]; col['a'+n+'x'],col['a'+n+'y'],col['a'+n+'z'],col['e'+n]=*H.T,e
        th=(g(('L' if side>0 else 'R')+'ThumbV')-g(s+'Hand'))/.2
        for q,x in zip('xyz',range(3)): col['t'+n+q]=th[:,x]
    f=g('HeadF')-g('Head'); u=g('HeadU')-g('Head')
    for q,x in zip('xyz',range(3)): col['hf'+q]=f[:,x]*5; col['hu'+q]=u[:,x]*5
    col['x'],col['y'],col['z'],col['Y']=hip[:,0],hip[:,1],hip[:,2],Y/D
    return col,con,hcon
UNIT={'len':1000/U,'deg':10,'one':1000,'dir':100}
KIND=lambda k:'len' if k in('x','y','z') or k[0]=='f' and k[-1] in 'xyz' else 'one' if k[0]=='a' else 'dir' if k[0] in 'tekh' and k!='tw' else 'deg'
ORDER=['x','y','z','Y','tw','le','si']+[a+b+c for a in('a','f') for b in 'lr' for c in 'xyz']+['flp','frp','kl','kr','el','er']+['t'+b+c for b in 'lr' for c in 'xyz']+['h'+b+c for b in 'fu' for c in 'xyz']
def add(a):
    o={'steps':0,'hands':0,'sit':0,'cut':0,'drop':0,'loop':None,'face':None,'note':'','hz':0}; q=[]
    for x in a:
        m=re.match(r'--(\w+)(?:=(.*))?$',x)
        if m: o[m[1]]=m[2] if m[2] is not None else 1
        else: q.append(x)
    name,tk=q[:2]; A,arm,fl=load(tk,o['hz']); f,t=(int(float(q[2])*30),int(float(q[3])*30)) if len(q)>3 else (0,len(A)); t=min(t,len(A)); o['hands']=.22 if o['hands']==1 else float(o['hands']); seam=''
    if o['cut']: o['loop']=1
    if o['loop']:
        want=float(o['loop'])*30 if o['loop']!=1 else 0; m=5 if not o['cut'] else min(9,f,(t-f)//4); B=A-((A[:,[0]]+A[:,[4]])/2)*[1,0,1]; V=np.gradient(A,axis=0); best=(9,0,0); W=np.ones(len(KEEP)); W[-4:]=.2
        if o['cut']: best=(0,f,t)
        else:
         for i in range(max(f,m),t-15):
            for j in range(i+15,t):
                if want and abs(j-i-want)>max(4,want*.22): continue
                c=((B[i]-B[j])**2*W[:,None]).sum()+((V[i]-V[j])**2*W[:,None]).sum()*20
                if c<best[0]: best=(c,i,j)
        c,i,j=best; n=j-i; X=A[i-m:j].copy(); dv=((A[j]-A[i])[[0,4]].mean(0))*[1,1 if o['cut'] else 0,1]
        if np.hypot(dv[0],dv[2])<.2 and not o['cut']: tl=np.arange(-m,n)[:,None,None]/n; X=X-dv*tl; dv=dv*0
        for k in range(m): w=(k+1)/(m+1); w=w*w*(3-2*w); X[n+k]=X[n+k]*(1-w)+(X[k]+dv)*w
        X=X[m:]; A=np.concatenate([X+dv*(k-1) for k in range(3)]); T0,T1=n,2*n; seam=f' seam {math.sqrt(c):.2f}'; f,t=i,j; o['cyc']=1
        if o['face'] is None and np.hypot(dv[0],dv[2])>.3: o['face']='travel'
    else: p0=max(0,f-8); A=A[p0:t+8]; T0,T1=f-p0,t-p0; dv=np.zeros(3)
    if o['face']=='travel': v=((A[T1-1]-A[T0])[[0,4]].mean(0)); y=math.atan2(v[0],v[2])
    else: y=float(np.median(yawof(A,'LeftUpLeg','RightUpLeg')[T0:T0+6]))+float(o['face'] or 0)*D
    A=turn(A,-y); A=A-((A[T0,0]+A[T0,4])/2)*[1,0,1]; dv=turn(dv[None],-y)[0]
    col,con,hcon=retarget(A,arm,fl,o); n=T1-T0
    if o['loop']: col['Y']=col['Y']-np.round(np.mean(col['Y'][T0:T1])/360)*360
    x0,z0=col['x'][T0],col['z'][T0]; y0=min([c[4] for c in con if c[2]>T0 and c[1]<T1] or [0]) if o['cut'] else 0
    for k in('y','fly','fry'): col[k]=col[k]-y0
    for k in('x','flx','frx'): col[k]=col[k]-x0
    for k in('z','flz','frz'): col[k]=col[k]-z0
    d=[]
    for k in ORDER: v=np.round(col[k][T0:T1]*UNIT[KIND(k)]).astype(int); d.append([int(v[0])]+[int(x) for x in np.diff(v)])
    cc=lambda L:[['r' if s>0 else 'l',round((i-T0)/30,2),round((j-T0)/30,2),round((fw-z0)/U,3),round((up-y0)/U,3),round((sd-x0)/U,3)] for s,i,j,fw,up,sd in L if j>T0 and i<T1]
    J={'name':name,'source':f'CMU {tk}, {f/30:.2f}-{t/30:.2f} s','text':index().get(tk,''),'note':o['note'],'fps':30,'n':n,'loop':bool(o['loop']),'cycle':[round(dv[2],4),round(dv[0],4),round(dv[1],4)],'feet':cc(con),'hands':cc(hcon),'cols':ORDER,'d':d}
    s=json.dumps(J,separators=(',',':')); open(f'{L}/{name}.json','w').write(s); print(name,tk,f'{n/30:.1f} s',f'{len(s)/1000:.0f} KB',f"travel {(col['z'][T1-1]-col['z'][T0])/U:.2f}",f'{len(con)} foot, {len(hcon)} hand contacts',seam); show(name,A[T0:T1]); pack()
def read(name):
    J=json.load(open(f'{L}/{name}.json')); return J,{k:np.cumsum(v)/UNIT[KIND(k)] for k,v in zip(J['cols'],J['d'])}
def pose(c,i):
    """joints of Figure in the world, y up"""
    le,si,tw,Y=c['le'][i]*D,c['si'][i]*D,c['tw'][i]*D,c['Y'][i]*D; hip=np.array([c['x'][i],c['y'][i],c['z'][i]]); up,ax,hx=frame(le,si,tw); W=lambda v:hip+RY(v*[1,-1,1],Y); r={'hip':hip,'neck':W(up*104),'head':W(up*104+uni(up+[0,-.6,0])*69)}
    for n,s in(('l',-1),('r',1)):
        h=np.array([c['a'+n+q][i] for q in 'xyz']); sj,_=shoulder(le,si,tw,s,h); m,e,_=bone(sj,sj+RY(h,tw)*120,60,ax,-1,ax*s,c['e'+n][i],DN); r['s'+n],r['e'+n],r['w'+n]=W(sj),W(m),W(e)
        an=np.array([c['f'+n+q][i] for q in 'xyz']); ha=hx*s*16.8; m,e,_=bone(ha,RY(an-hip,-Y)*[1,-1,1],61,hx,1,hx*s,c['k'+n][i]); r['h'+n],r['k'+n],r['a'+n]=W(ha),W(m),W(e)
        ph=Y+s*(14+16*c['k'+n][i])*D; p=c['f'+n+'p'][i]*D; r['t'+n]=r['a'+n]+np.array([math.sin(ph)*(27*math.cos(p)-7*math.sin(p)),-(7*math.cos(p)+27*math.sin(p)),math.cos(ph)*(27*math.cos(p)-7*math.sin(p))])
        r['l'+n]=r['a'+n]+np.array([math.sin(ph)*(-7*math.cos(p)-4*math.sin(p)),-(4*math.cos(p)-7*math.sin(p)),math.cos(ph)*(-7*math.cos(p)-4*math.sin(p))])
    return r
RAWB=[('RightUpLeg','RightLeg',1),('RightLeg','RightFoot',1),('RightFoot','RightToeBase',1),('RightArm','RightForeArm',1),('RightForeArm','RightHand',1),('LeftUpLeg','LeftLeg',0),('LeftLeg','LeftFoot',0),('LeftFoot','LeftToeBase',0),('LeftArm','LeftForeArm',0),('LeftForeArm','LeftHand',0),('LeftUpLeg','RightUpLeg',2),('LeftArm','RightArm',2),('Neck1','Head',2),('Head','HeadF',2),('MidS','MidH',2)]
FIGB=[('hl','kl',1),('kl','al',1),('al','tl',1),('al','ll',1),('sl','el',1),('el','wl',1),('hr','kr',0),('kr','ar',0),('ar','tr',0),('ar','lr',0),('sr','er',0),('er','wr',0),('hl','hr',2),('sl','sr',2),('hip','neck',2),('neck','head',2)]
COL=['#e8543c','#2c6ce0','#333333']
def cell(dr,ox,oy,k,pts,bones,ya):
    c,s=math.cos(ya*D),math.sin(ya*D); pj=lambda v:(ox+(v[0]*c+v[2]*s)*k,oy-v[1]*k)
    for a,b,q in bones: dr.line([pj(pts[a]),pj(pts[b])],fill=COL[q],width=3)
def rawpts(f): r={k:f[i]*U for k,i in I.items()}; r['MidS']=(r['LeftArm']+r['RightArm'])/2; r['MidH']=(r['LeftUpLeg']+r['RightUpLeg'])/2; return r
def sheet(rows,path,cw=150,ch=190,k=.55,per=16):
    """rows: list of (label, [ (caption, pts, bones, yaw, floor x z) ])"""
    R=[(l,r[i:i+per]) for l,r in rows for i in range(0,len(r),per)]; im=Image.new('RGB',(cw*per,ch*len(R)),'#f4f0e8'); dr=ImageDraw.Draw(im)
    for y,(l,r) in enumerate(R):
        dr.line([(0,ch*(y+1)-22),(cw*per,ch*(y+1)-22)],fill='#c0b8a8'); dr.text((4,ch*y+2),l,fill='#000')
        for x,(cp,p,b,ya,h) in enumerate(r): q={n:v-np.array([h[0],h[1],h[2]]) for n,v in p.items()}; cell(dr,cw*(x+.5),ch*(y+1)-22,k,q,b,ya); dr.text((cw*x+4,ch*(y+1)-14),cp,fill='#666')
    im.save(path); print(path)
def show(name,A=None):
    J,c=read(name); n=J['n']; ix=[int(v) for v in np.linspace(0,n-1,16)]; k=.42; fl=max(0,c['y'].min()-128) if c['y'].max()>220 else 0; hc=[(c['x'][i],max(0,c['y'][i]-200)+0*fl,c['z'][i]) for i in ix]; rows=[]
    if A is not None: rows+=[(f'{name}: recorded, {ya}',[(f'{i/30:.1f}',rawpts(A[i]),RAWB,ya,h) for i,h in zip(ix,hc)]) for ya in(80,)]
    rows+=[(f'{name}: figure, {ya}',[(f'{i/30:.1f}',pose(c,i),FIGB,ya,h) for i,h in zip(ix,hc)]) for ya in(80,38,0)]; sheet(rows,f'{C}/{name}.png',k=k)
def raw(a):
    hz=([x[5:] for x in a if x.startswith('--hz=')]+[0])[0]; a=[x for x in a if not x.startswith('--')]
    n=int(a[a.index('-n')+1]) if '-n' in a else 32; q=[x for i,x in enumerate(a) if x!='-n' and (i==0 or a[i-1]!='-n')]; A,arm,_=load(*q[:1],hz); f,t=(int(float(q[1])*30),int(float(q[2])*30)) if len(q)>2 else (0,len(A)); t=min(t,len(A)); ix=[int(v) for v in np.linspace(f,t-1,n)]; y=yawof(A,'LeftUpLeg','RightUpLeg')[f]; A=turn(A,-y)
    r=[]
    for i in ix: p=rawpts(A[i]); h=p['MidH']; r.append((f'{i/30:.1f}  {(A[i,0,2]-A[ix[0],0,2]):.1f},{(A[i,0,0]-A[ix[0],0,0]):.1f}',p,RAWB,60,(h[0],max(0,h[1]-200),h[2])))
    sheet([(f'{q[0]} {len(A)/30:.1f} s: '+index().get(q[0],''),r)],f'{C}/raw_{q[0]}.png',k=.55)
def pack():
    M={}
    for f in sorted(glob.glob(L+'/*.json')): J=json.load(open(f)); M[J['name']]={k:J[k] for k in('n','loop','cycle','feet','hands','d')}
    s=json.dumps({'cols':ORDER,'moves':M},separators=(',',':')); open(S+'/engine/src/things/bodymoves.json','w').write(s); print(len(M),'moves,',len(s)//1000,'KB')
if __name__=='__main__':
    a=sys.argv[1:]
    if not a: print(__doc__); sys.exit()
    if a[0]=='find': [print(k,v) for k,v in index().items() if all(re.search(w,v,re.I) for w in a[1:])]
    elif a[0]=='raw': raw(a[1:])
    elif a[0]=='add': add(a[1:])
    elif a[0]=='show': show(a[1])
    elif a[0]=='pack': pack()
    else: print(__doc__)
