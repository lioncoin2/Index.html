"""Everything that moves, in every second of a film, found and measured without boxes drawn by hand.
movers.py measure VIDEO rN OUT.json [--only=12.4,30.1: shots that begin there] [--jobs=3]    needs library/shots/rN.json; about .4 s for 1 s of film
movers.py show VIDEO OUT.json T [T..] OUT.jpg         each part with its number and its way, drawn on the frame: LOOK at it
movers.py list rN T                                   what was measured in the shot at T, in words and numbers (library/motion/rN.json)
movers.py track rN T PART NAME                        part number PART of that shot -> library/tracks/rN.json as rN.NAME, camera taken out when the shot has a part "back"
movers.py again VIDEO OUT.json [--jobs=3]             shots where much moves and few parts were found, once more with finer windows (fast shaking)
movers.py cover                                       how many seconds of each film have measured parts, only a field, or stand still
Per shot: parts [{t0 d n box k: [[t,x,y,s,r]..] err}] = pieces that move as one (px of the 1280x720 stage, t from the start of the shot, s and r from 1 and 0; k = straight between the rows, off by 1.2 px at most),
  the part marked back:1 carries most of the picture (camera and ground);
field [[t, speed, share, spread, turn, order, fresh]..] each .2 s = what bends, flows, swarms or shimmers and is no part: px a second, share of the picture 0-1, growing(+)/shrinking(-) a second, turning a second, order 1 = all one way 0 = all ways, fresh = change that no movement explains (light, colour, something new) in grey steps;
events [[t,d,x,y,w,h,light,grow]..] = something pops up, vanishes, lights up or changes colour: begin, seconds, box, lighter(+)/darker(-), grow 1 = spreads while it lasts."""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys,os,json,subprocess as sp
import cv2,numpy as np
L=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'library'); W,H,K,SW,SH,GW,GH=854,480,1280/854,320,180,32,18
def upright(V):
    """a film in 9:16: everything turned, stage 720x1280"""
    global W,H,SW,SH,GW,GH
    w,h=map(int,sp.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',V],stdout=sp.PIPE,text=True).stdout.strip().strip(',').split(',')[:2])
    if h>w: W,H,SW,SH,GW,GH=480,854,180,320,18,32
def stream(V,t0,n):
    q=sp.Popen(['ffmpeg','-v','error','-ss',f'{t0:.3f}','-i',V,'-frames:v',str(n),'-vf',f'fps=30,scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=sp.PIPE,bufsize=W*H*24)
    for _ in range(n):
        b=q.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        yield np.frombuffer(b,np.uint8).reshape(H,W,3)
    q.stdout.close(); q.wait()
def sim(a,b):
    """least squares z -> m z + c for complex points"""
    A,B=a.mean(),b.mean(); d=a-A; q=(np.abs(d)**2).sum(); m=(np.conj(d)*(b-B)).sum()/q if q>1e-6 else 1+0j; return m,B-m*A
def fit(a,b):
    m,c=sim(a,b)
    for _ in range(2):
        e=np.abs(m*a+c-b); k=e<=max(.35,1.8*np.median(e))
        if k.sum()<3: break
        m,c=sim(a[k],b[k])
    return m,c,float(np.median(np.abs(m*a+c-b)))
def groups(Z,rng,lim=1.1):
    """Z: points x 4 moments. Pieces that move as one: list of index arrays, largest first"""
    left=np.arange(len(Z)); out=[]
    while len(left)>=6 and len(out)<16:
        z=Z[left]; n=len(left); T=min(260,60+n); i=rng.integers(0,n,T); D=np.abs(z[i,0][:,None]-z[:,0][None]); D[D<12]=1e9; o=np.argsort(D+rng.random(D.shape)*70,1); j=o[np.arange(T),rng.integers(0,min(12,n),T)]
        ok=np.ones((T,n)); ok=ok>0
        for a in range(3):
            p,q,u,v=z[i,a],z[j,a],z[i,a+1],z[j,a+1]; d=q-p; d=np.where(np.abs(d)<1,1,d); m=(v-u)/d; ok&=np.abs(m[:,None]*(z[None,:,a]-p[:,None])+u[:,None]-z[None,:,a+1])<lim
        s=ok.sum(1); b=ok[int(np.argmax(s))]
        if b.sum()<6: break
        for _ in range(2):
            g=np.ones(n,bool)
            for a in range(3): m,c=sim(z[b,a],z[b,a+1]); g&=np.abs(m*z[:,a]+c-z[:,a+1])<lim
            if g.sum()<6: break
            b=g
        x=z[b,0]; ix=left[b]; wide=np.ptp(x.real)*np.ptp(x.imag)>.4*W*H and len(ix)>.25*len(Z)
        if wide: out.append(ix)
        else:
            near=np.abs(x[:,None]-x[None])<60; lab=-np.ones(len(x),int); c=0
            for k in range(len(x)):
                if lab[k]>=0: continue
                st=[k]; lab[k]=c
                while st:
                    for r in np.where(near[st.pop()]&(lab<0))[0]: lab[r]=c; st.append(r)
                c+=1
            out+=[ix[lab==k] for k in range(c) if (lab==k).sum()>=6]
        left=left[~b]
    return out
def thin(T,tol=(1.2,1.2,.006,.7)):
    """rows t x y s r -> only those that are needed"""
    keep=[0,len(T)-1]; st=[(0,len(T)-1)]
    while st:
        a,b=st.pop()
        if b-a<2: continue
        u=((T[a+1:b,0]-T[a,0])/(T[b,0]-T[a,0]))[:,None]; e=(np.abs(T[a+1:b,1:]-(T[a,1:]+(T[b,1:]-T[a,1:])*u))/tol).max(1); k=int(e.argmax())
        if e[k]>1: keep.append(a+1+k); st+=[(a,a+1+k),(a+1+k,b)]
    return T[sorted(keep)]
def shot(V,t0,d,hard=0,seed=1):
    rng=np.random.default_rng(seed); cv2.setNumThreads(1); n=max(2,round(d*30)); G=[]; S=[]; C=[]
    for f in stream(V,t0,n): g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY); G.append(g); S.append(cv2.resize(g,(SW,SH),interpolation=cv2.INTER_AREA)); C.append(cv2.resize(f,(SW,SH),interpolation=cv2.INTER_AREA))
    n=len(G)
    if n<3: return dict(parts=[],field=[],events=[])
    P=[]; alive=np.zeros(0,int); lk=dict(winSize=(27,27) if hard else (17,17),maxLevel=4,criteria=(3,20,.03))
    for f in range(n-1):
        if f%(2 if hard else 5)==0 and len(alive)<(1100 if hard else 850):
            m=np.full((H,W),255,np.uint8)
            for i in alive: cv2.circle(m,(int(P[i][f].real),int(P[i][f].imag)),9,0,-1)
            q=cv2.goodFeaturesToTrack(G[f],(1200 if hard else 900)-len(alive),.0025,9,mask=m,blockSize=5)
            if q is not None:
                b=len(P)
                for x,y in q[:,0]: r=np.full(n,np.nan+0j); r[f]=x+1j*y; P.append(r)
                alive=np.concatenate([alive,np.arange(b,len(P))])
        if not len(alive): continue
        z=np.array([P[i][f] for i in alive]); A=np.stack([z.real,z.imag],1).astype(np.float32)[:,None]
        B,o1,_=cv2.calcOpticalFlowPyrLK(G[f],G[f+1],A,None,**lk); R,o2,_=cv2.calcOpticalFlowPyrLK(G[f+1],G[f],B,None,**lk); b=B[:,0]
        k=(o1.ravel()==1)&(o2.ravel()==1)&(np.linalg.norm(R[:,0]-A[:,0],axis=1)<(1.6 if hard else .7))&(b[:,0]>2)&(b[:,1]>2)&(b[:,0]<W-3)&(b[:,1]<H-3); alive=alive[k]
        for i,q in zip(alive,b[k]): P[i][f+1]=q[0]+1j*q[1]
    P=np.array(P) if P else np.zeros((0,n),complex)
    # pieces in windows of .4 s, half overlapping, joined by the points they share
    chains=[]; prev=[]; w=min(6 if hard else 12,n-1); w-=w%3; hop=max(1,w//2)
    if w>=3 and len(P):
        for a in range(0,n-w,hop):
            m=[a,a+w//3,a+2*w//3,a+w]; ix=np.where(~np.isnan(P[:,m]).any(1))[0]; cur=[]
            for g in groups(P[np.ix_(ix,m)],rng,1.7 if hard else 1.1) if len(ix)>=6 else []: cur.append(set(ix[g].tolist()))
            pairs=sorted(((len(c&p[0]),i,j) for i,c in enumerate(cur) for j,p in enumerate(prev)),reverse=True); ui=set(); uj=set(); now=[]
            for s,i,j in pairs:
                if i in ui or j in uj or s<3 or s<.3*min(len(cur[i]),len(prev[j][0])): continue
                ui.add(i); uj.add(j); c=prev[j][1]; c.append((a,cur[i])); now.append((cur[i],c))
            for i,c in enumerate(cur):
                if i not in ui: q=[(a,c)]; chains.append(q); now.append((c,q))
            prev=now
    parts=[]; cover=[[] for _ in range(n)]; back=None
    def way(c):
        f0,f1=c[0][0],c[-1][0]+w; M=[(1+0j,0j)]; E=[]
        for f in range(f0,f1):
            s=set().union(*(q for a,q in c if a<=f<a+w)); ix=np.array(sorted(s),int); ix=ix[~np.isnan(P[ix,f])&~np.isnan(P[ix,f+1])]
            if len(ix)<3: m,b=1+0j,0j; E.append(9)
            else: m,b,e=fit(P[ix,f],P[ix,f+1]); E.append(e)
            M.append((m*M[-1][0],m*M[-1][1]+b))
        return f0,f1,M,E
    todo=sorted(chains,key=lambda c:-sum(len(s) for _,s in c)); done=[]
    # two things that move alike for .4 s but not for longer are two things
    while todo:
        c=todo.pop(0)
        if c[-1][0]+w-c[0][0]<9: continue
        f0,f1,M,E=way(c); m=np.array(M); al=sorted(set().union(*(q for _,q in c))); Q=P[al][:,f0:f1+1]; rel=(Q-m[None,:,1])/m[None,:,0]; ref=np.nanmedian(rel.real,1)+1j*np.nanmedian(rel.imag,1); off=np.nan_to_num(np.abs(rel-ref[:,None])*np.abs(m[None,:,0])).max(1)
        bad={i for i,e in zip(al,off) if e>2.6}
        if 6<=len(bad)<len(al) and sum(len(q&bad)>=6 for _,q in c)>=1:
            for keep in (lambda q:q-bad,lambda q:q&bad):
                run=[]
                for a,q in c+[(1e9,set())]:
                    r=keep(q)
                    if len(r)>=6 and (not run or a-run[-1][0]==hop): run.append((a,r))
                    else:
                        if run: (todo if keep(bad) else done).append(run)
                        run=[(a,r)] if len(r)>=6 else []
        else: done.append(c)
    for c in sorted(done,key=lambda c:-sum(len(s) for _,s in c)):
        f0,f1,M,E=way(c)
        if f1-f0<9: continue
        a,s=max(c,key=lambda q:len(q[1])); ix=np.array(sorted(s)); p=P[ix,a]; mm,bb=M[a-f0]; x0,x1,y0,y1=np.percentile(p.real,3),np.percentile(p.real,97),np.percentile(p.imag,3),np.percentile(p.imag,97)
        cen=((x0+x1)/2+1j*(y0+y1)/2-bb)/mm; size=[(x1-x0)/abs(mm),(y1-y0)/abs(mm)]
        z=np.array([m*cen+b for m,b in M]); sc=np.array([abs(m) for m,_ in M]); ro=np.degrees(np.unwrap([np.angle(m) for m,_ in M])); T=np.stack([np.arange(f0,f1+1)/30,z.real*K,z.imag*K,sc,ro],1)
        k=thin(T); big=np.mean([len(q) for _,q in c]); area=size[0]*size[1]/(W*H)
        r=dict(t0=round(f0/30,2),d=round((f1-f0)/30,2),n=int(big),box=[round(cen.real*K),round(cen.imag*K),round(size[0]*K),round(size[1]*K)],err=round(float(np.median(E)),2),k=[[round(q[0]-f0/30,2),round(q[1]),round(q[2]),round(q[3],3),round(q[4],1)] for q in k]); r['_M']=(f0,M); r['_a']=area; parts.append(r)
        for f in range(f0,f1+1):
            q=z[f-f0]; h=sc[f-f0]; cover[f].append((q.real-size[0]*h/2-10,q.imag-size[1]*h/2-10,q.real+size[0]*h/2+10,q.imag+size[1]*h/2+10,area))
    wide=[r for r in parts if r['_a']>.3]
    if wide: back=max(wide,key=lambda r:r['d']*r['n']*min(1,r['_a']*1.5)); back['back']=1
    # what is no part: dense flow at 320 px
    dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST if hasattr(cv2,"DISOPTICAL_FLOW_PRESET_FAST") else 1); gx,gy=np.meshgrid(np.arange(SW),np.arange(SH)); F=[]; FR=np.zeros((n-1,GH,GW),np.float32); LI=np.zeros((n-1,GH,GW),np.float32); st=SW/W
    for f in range(n-1):
        u=dis.calc(S[f],S[f+1],None); wp=cv2.remap(C[f+1],(gx+u[...,0]).astype(np.float32),(gy+u[...,1]).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.int16)-C[f]
        FR[f]=cv2.resize(np.abs(wp).mean(2).astype(np.float32),(GW,GH),interpolation=cv2.INTER_AREA); LI[f]=cv2.resize(wp.mean(2).astype(np.float32),(GW,GH),interpolation=cv2.INTER_AREA)
        if back and back['_M'][0]<=f<back['_M'][0]+len(back['_M'][1])-1:
            a,b=back['_M'][1][f-back['_M'][0]],back['_M'][1][f-back['_M'][0]+1]; m=b[0]/a[0]; c=b[1]-m*a[1]; z=(gx/st+1j*gy/st); v=(m*z+c-z)*st; u=u-np.stack([v.real,v.imag],-1).astype(np.float32)
        free=np.ones((SH,SW),bool)
        for x0,y0,x1,y1,ar in cover[f]:
            if ar<.3: free[max(0,int(y0*st)):max(0,int(y1*st)),max(0,int(x0*st)):max(0,int(x1*st))]=0
        sp_=np.hypot(u[...,0],u[...,1]); mv=free&(sp_>.12)
        if mv.sum()>120:
            dv=np.gradient(u[...,0],axis=1)+np.gradient(u[...,1],axis=0); cu=np.gradient(u[...,1],axis=1)-np.gradient(u[...,0],axis=0); q=u[mv]; F.append((sp_[mv].mean()/st*K*30,mv.mean(),np.median(dv[mv])/2*30,np.median(cu[mv])/2*30,np.hypot(*q.mean(0))/sp_[mv].mean(),FR[f].mean()))
        else: F.append((0,0,0,0,0,FR[f].mean()))
    F=np.array(F); field=[[round(i/30,1)]+[round(float(v),q) for v,q in zip(F[i:i+6].mean(0),(0,2,2,2,2,1))] for i in range(0,len(F),6)]
    # events: change that no movement explains, joined in time and place
    base=np.median(FR,0); hot=(FR>np.maximum(7,base*2.5+3)).astype(np.uint8); lab=np.zeros(hot.shape,int); c=0; ev=[]
    for f,y,x in zip(*np.where(hot)):
        if lab[f,y,x]: continue
        c+=1; st_=[(f,y,x)]; lab[f,y,x]=c; cells=[]
        while st_:
            q=st_.pop(); cells.append(q)
            for df in(-2,-1,0,1,2):
                for dy in(-1,0,1):
                    for dx in(-1,0,1):
                        r=(q[0]+df,q[1]+dy,q[2]+dx)
                        if 0<=r[0]<n-1 and 0<=r[1]<GH and 0<=r[2]<GW and hot[r] and not lab[r]: lab[r]=c; st_.append(r)
        q=np.array(cells)
        if len(q)<6: continue
        a,b=q[:,0].min(),q[:,0].max(); y0,y1,x0,x1=q[:,1].min(),q[:,1].max()+1,q[:,2].min(),q[:,2].max()+1; li=float(np.sum([LI[tuple(r)] for r in cells])/max(1,len({(r[1],r[2]) for r in cells}))); first=len({(r[1],r[2]) for r in cells if r[0]<=a+(b-a)//3}); tot=len({(r[1],r[2]) for r in cells})
        ev.append([round(a/30,2),round((b-a+1)/30,2),int((x0+x1)*20),int((y0+y1)*20),int((x1-x0)*40),int((y1-y0)*40),round(li),int(first<.55*tot and b-a>=3)])
    parts=[p for p in parts if p.get('back') or p['n']>=5 and p['err']<1]; parts=sorted(parts,key=lambda p:(-p.get('back',0),-min(p['n'],60)*p['d']))[:max(24,int(d*6))]
    for r in parts: r.pop('_M'); r.pop('_a')
    return dict(parts=parts,field=field,events=sorted(ev))
def job(a):
    V,s,h=a; r=shot(V,s['t'],s['d'],h); return dict(t=s['t'],d=s['d'],**r)
def measure(V,N,O,o):
    upright(V)
    from multiprocessing import Pool
    J=json.load(open(f'{L}/shots/{N}.json'))['shots']
    if 'only' in o: q=[float(x) for x in o['only'].split(',')]; J=[s for s in J if any(abs(s['t']-x)<.06 for x in q)]
    R=[]
    with Pool(int(o.get('jobs',3))) as p:
        for i,r in enumerate(p.imap_unordered(job,[(V,s,'hard' in o) for s in sorted(J,key=lambda s:-s['d'])])):
            R.append(r)
            if i%20==0: print(i,'of',len(J),flush=True)
    R.sort(key=lambda r:r['t']); json.dump(dict(film=N,shots=R),open(O,'w'),separators=(',',':'))
    print(N,len(R),'shots',sum(len(r['parts']) for r in R),'parts',sum(len(r['events']) for r in R),'events',round(sum(r['d'] for r in R)),'s',os.path.getsize(O)//1024,'KB')
def at(k,t):
    k=np.array(k); return [float(np.interp(t,k[:,0],k[:,i])) for i in(1,2,3,4)]
def show(V,I,ts,O):
    upright(V)
    J=json.load(open(I))['shots']; col=[(80,255,80),(80,200,255),(255,120,255),(255,255,80),(120,140,255),(255,170,90)]; out=[]
    for t in ts:
        s=next(s for s in J if s['t']-.02<=t<s['t']+s['d']); f=next(iter(stream(V,t,1))).copy(); f=cv2.resize(f,(1280,720) if W>H else (720,1280))
        for i,p in enumerate(s['parts']):
            u=t-s['t']-p['t0']
            if not 0<=u<=p['d']: continue
            c=col[i%6]; x,y,q,r=at(p['k'],u); w,h=p['box'][2]*q,p['box'][3]*q; b=cv2.boxPoints(((x,y),(w,h),r)).astype(int); cv2.polylines(f,[b],True,c,1 if p.get('back') else 2); cv2.polylines(f,[np.array([[int(a) for a in at(p['k'],v)[:2]] for v in np.linspace(max(0,u-.5),min(p['d'],u+.5),20)])],False,(255,255,255),2); cv2.putText(f,('B' if p.get('back') else '')+str(i),(int(x)-8,int(y)+6),0,.7,(0,0,0),4); cv2.putText(f,('B' if p.get('back') else '')+str(i),(int(x)-8,int(y)+6),0,.7,c,2)
        cv2.putText(f,f'{t:.2f}',(10,30),0,1,(0,255,255),2); out.append(cv2.resize(f,(640,360) if W>H else (450,800)))
    while len(out)%4: out.append(np.zeros_like(out[0]))
    cv2.imwrite(O,np.vstack([np.hstack(out[i:i+4]) for i in range(0,len(out),4)]))
def lib(n): return json.load(open(f'{L}/motion/{n}.json'))['shots']
def rows(p,b=None):
    """30 rows a second: x y s r, seen from the camera part b when it covers the part"""
    t=np.arange(0,p['d']+1e-6,1/30); X=np.array([at(p['k'],u) for u in t])
    if b is None or b is p: return X
    u=t+p['t0']-b['t0']
    if ((u>=-.05)&(u<=b['d']+.05)).mean()<.9: return X
    Y=np.array([at(b['k'],v) for v in u]); m=Y[:,2]*np.exp(1j*np.radians(Y[:,3])); z=(X[:,0]+1j*X[:,1]-Y[:,0]-1j*Y[:,1])/m*m[0]+Y[0,0]+1j*Y[0,1]
    return np.stack([z.real,z.imag,X[:,2]/Y[:,2]*Y[0,2],X[:,3]-Y[:,3]+Y[0,3]],1)
def pick(n,t): return next(s for s in lib(n) if s['t']-.02<=t<s['t']+s['d'])
def lst(n,t):
    s=pick(n,t); N=next(x for x in json.load(open(f'{L}/shots/{n}.json'))['shots'] if x['t']==s['t']); b=next((p for p in s['parts'] if p.get('back')),None); print(n,s['t'],s['d'],'s |',N.get('see',''),'|',N.get('move',''))
    for i,p in enumerate(s['parts']):
        X=rows(p,b); v=np.hypot(*np.gradient(X[:,:2],axis=0).T)*30; print(f"{i:3d}{' camera+ground' if p.get('back') else ''} {p['t0']:.2f}-{p['t0']+p['d']:.2f} at {p['box'][0]},{p['box'][1]} size {p['box'][2]}x{p['box'][3]} | goes {X[-1,0]-X[0,0]:+.0f},{X[-1,1]-X[0,1]:+.0f} span {np.ptp(X[:,0]):.0f}x{np.ptp(X[:,1]):.0f} fastest {v.max():.0f} px/s | grows x{X[-1,2]/X[0,2]:.2f} | turns {X[-1,3]-X[0,3]:+.0f} (span {np.ptp(X[:,3]):.0f})")
    print('field t speed share spread turn order fresh'); [print('  ',*f) for f in s['field']]; print('events t d x y w h light grow'); [print('  ',*e) for e in s['events'] if e[4]*e[5]>=3000]
def track(n,t,i,name):
    s=pick(n,t); b=next((p for p in s['parts'] if p.get('back')),None); X=rows(s['parts'][i],b); X[:,2]/=X[len(X)//2,2]; F=f'{L}/tracks/{n}.json'; J=json.load(open(F)); J['tracks'][f'{n}.{name}']=[[round(a,1),round(b_,1),round(c,3),round(d,1)] for a,b_,c,d in X.tolist()]; json.dump(J,open(F,'w'),separators=(',',':')); print(f'{n}.{name}',round(len(X)/30,1),'s')
def half(s):
    """each half second of a shot: 0 a part goes its own way (over 6 px a second against the ground), 1 parts, but all go with the camera, 2 only a field or events, 3 nothing"""
    b=next((p for p in s['parts'] if p.get('back')),None); W=[]; R=[]
    for p in s['parts']:
        if p is not b: X=rows(p,b); v=np.hypot(*np.gradient(X[:,:2],axis=0).T)*30+np.abs(np.gradient(X[:,3]))*30*np.hypot(*p['box'][2:])/115+np.abs(np.gradient(X[:,2]))*30*np.hypot(*p['box'][2:])/2; W.append((p['t0'],np.convolve(np.pad(v,3,'edge'),np.ones(7)/7,'valid')))
    for t in np.arange(.25,s['d'],.5):
        i=[(int((t-a)*30),v) for a,v in W]; own=[v[k] for k,v in i if 0<=k<len(v)]; bk=b and b['t0']<=t<=b['t0']+b['d']; q=next((x for x in reversed(s['field']) if x[0]<=t),[0]*7); e=any(x[0]-.25<=t<=x[0]+x[1]+.25 for x in s['events'])
        R.append((0 if own and max(own)>6 else 1 if own or bk else 2 if q[2]>.02 or e else 3,q[1]*q[2]))
    return R
def cover():
    T=np.zeros(4)
    for f in sorted(os.listdir(L+'/motion')):
        c=np.zeros(4)
        for s in lib(f[:-5]):
            for k,_ in half(s): c[k]+=.5
        T+=c; print(f[:-5],'own way',c[0],'| with the camera',c[1],'| field or events',c[2],'| nothing',c[3],'|',f'{c[0]/c.sum():.0%}')
    print('all',*T,'=',T.sum(),'s')
def again(V,I,o):
    """second look with finer windows at the shots where much moves and few parts were found; the better of the two is kept"""
    upright(V)
    from multiprocessing import Pool
    J=json.load(open(I)); own=lambda s:np.mean([k==0 for k,_ in half(s)] or [1]); W=[s for s in J['shots'] if s['d']>.5 and own(s)<.75 and np.mean([m for _,m in half(s)])>4]; n=0
    with Pool(int(o.get('jobs',3))) as p:
        for r in p.imap_unordered(job,[(V,s,1) for s in sorted(W,key=lambda s:-s['d'])]):
            i=next(i for i,s in enumerate(J['shots']) if s['t']==r['t']); a,b=own(J['shots'][i]),own(r); print(r['t'],round(a,2),'->',round(b,2),flush=True)
            if b>a+.05: J['shots'][i]=dict(r,hard=1); n+=1
    json.dump(J,open(I,'w'),separators=(',',':')); print(len(W),'looked at again,',n,'better')
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x[:2]!='--']; o=dict((x[2:]+'=1').split('=')[:2] for x in sys.argv[1:] if x[:2]=='--')
    if a[0]=='measure': measure(a[1],a[2],a[3],o)
    elif a[0]=='show': show(a[1],a[2],[float(x) for x in a[3:-1]],a[-1])
    elif a[0]=='list': lst(a[1],float(a[2]))
    elif a[0]=='track': track(a[1],float(a[2]),int(a[3]),a[4])
    elif a[0]=='cover': cover()
    elif a[0]=='again': again(a[1],a[2],o)
