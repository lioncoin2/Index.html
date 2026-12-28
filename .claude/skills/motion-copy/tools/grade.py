"""THE STUDIED COLOUR LADDER ON A NEW SCENE. Every studied shot has one ruling hue in 4-6 steps from dark to light and one small clashing colour on the subject; a new scene drawn in natural colours (blue sky, green grass) looks like a post card.
grade.py ladders [HUE]                  studied shots whose colours form a clean ladder (from library/cards), HUE = 0-360
grade.py fit FILM_DIR sID rN I [--keep=#d8323c] [--k=.8]   put the ladder of studied shot rN I on scene sID; --keep = colour of the subject that stays (else found by itself, none = nothing)
grade.py auto FILM_DIR [sID ..]         picks ladder and subject colour, never the same ladder twice in a row; leaves scenes alone that have a ruling hue or no clashing subject
grade.py off FILM_DIR [sID ..]          takes it away
Writes scene.grade into film.json; the engine applies it as one filter. LOOK at stills afterwards: film.py still."""
import sys,json,os,subprocess as sp,tempfile,colorsys,numpy as np,cv2
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W=np.array([.299,.587,.114]); XS=np.linspace(0,1,17)
a=[x for x in sys.argv[1:] if x[:2]!='--']; o=dict((x[2:].split('=',1)+['1'])[:2] for x in sys.argv[1:] if x[:2]=='--')
rgb=lambda h:np.array([int(h[k:k+2],16) for k in(1,3,5)])/255
hue=lambda c:colorsys.rgb_to_hsv(*c)[0]*360
far=lambda x,y:abs((x-y+180)%360-180)
def mean_hue(P,w):
    H=np.array([colorsys.rgb_to_hsv(*p) for p in P]); z=(w*H[:,1]*H[:,2]*np.exp(2j*np.pi*H[:,0])).sum(); return float(np.degrees(np.angle(z))%360),float(abs(z)/max(1e-6,(w*H[:,1]*H[:,2]).sum()))
def ladders():
    out=[]
    for f in sorted(x for x in os.listdir(S+'/library/cards') if x[0]=='r'):
        r=f[:-5]
        for i,cs in json.load(open(S+'/library/cards/'+f))['shots'].items():
            c=cs[0]; p=[(rgb(h),s) for h,s in c['palette']]; m=sorted([x for x in p if x[1]>=.05],key=lambda x:x[0]@W)
            if len(m)<4: continue
            C=np.array([x[0] for x in m]); w=np.array([x[1] for x in m]); h,co=mean_hue(C,w); L=C@W
            if co<.88 or L[-1]-L[0]<.16 or c['sat']<45: continue
            acc=[x[0] for x in p if x[1]<.12 and far(hue(x[0]),h)>60 and max(x[0])-min(x[0])>.25]
            out.append(dict(film=r,shot=int(i),h=round(h),pure=round(co,2),L=[round(float(L[0]),2),round(float((L*w).sum()/w.sum()),2),round(float(L[-1]),2)],C=C,w=w,acc=len(acc)))
    return out
def fit(I,C,w,keep,k):
    """I = picture rgb 0-1; returns tables and matrices for the engine"""
    Y=I@W; cs=np.cumsum(w)/w.sum(); mid=np.r_[0,cs[:-1]]+np.diff(np.r_[0,cs])/2; u=np.array([(Y<=x).mean() for x in XS]); lo,hi=np.percentile(Y,2),np.percentile(Y,99); lin=np.clip((XS-lo)/max(.05,hi-lo),0,1); u=.55*u+.45*lin
    T=np.stack([np.interp(u,np.r_[0,mid,1],np.r_[C[0,j]*.5,C[:,j],C[-1,j]+(1-C[-1,j])*.6]) for j in range(3)],1)
    sl=float(np.clip((np.stack([np.interp(Y,XS,T[:,j]) for j in range(3)],-1)@W).mean()/max(.02,Y.mean()),.55,1.25)); g=dict(T=[[round(float(v),3) for v in T[:,j]] for j in range(3)],k=k,s=round(sl,2))
    if keep is not None:
        n=keep-keep@W; q=float(n@n)**.5; n=n/q; v=n-W*n.sum(); lo,hi=.42*q,.72*q; g['m']=[round(float(x/(hi-lo)),3) for x in v]+[round(float(-lo/(hi-lo)),3)]
    return g
def apply(I,g):
    Y=I@W; G=np.stack([np.interp(Y,XS,g['T'][j]) for j in range(3)],-1); R=np.clip(g['k']*G+(1-g['k'])*np.clip(I*g['s'],0,1),0,1)
    if 'm' in g: M=np.clip(I@np.array(g['m'][:3])+g['m'][3],0,1)[...,None]; R=R*(1-M)+I*M
    return R
def mask(I,keep):
    n=keep-keep@W; q=float(n@n)**.5
    if q<.12: return None
    return np.clip(((I-(I@W)[...,None])@(n/q)-.42*q)/(.3*q),0,1)
def subject(I,h):
    """strongest colour in the middle that is far from the ruling hue, not the sky or the ground: it may cover a quarter of the picture and hardly touch the edges"""
    J=cv2.resize(I.astype(np.float32),(160,84),interpolation=cv2.INTER_AREA); hs=cv2.cvtColor(J,cv2.COLOR_RGB2HSV); ok=(hs[...,1]>.4)&(hs[...,2]>.3); best=None; rim=np.ones(J.shape[:2],bool); rim[8:-8,8:-8]=False; inn=np.zeros_like(rim); inn[10:-8,22:-22]=True
    for b in range(0,360,12):
        m=ok&(np.abs((hs[...,0]-b+180)%360-180)<16); s=(m&inn).sum()/inn.sum()
        if s<.01 or far(b,h)<65: continue
        c=np.median(J[m&inn],0).astype(float); M=mask(J,c)
        if M is None or M.mean()>.26 or M[rim].mean()>.2: continue
        v=s**.5*hs[m&inn,1].mean()*(1+far(b,h)/180)
        if best is None or v>best[0]: best=(v,c)
    return None if best is None else best[1]
def stills(D,F,ids):
    t=0; at={}
    for s in F['scenes']:
        at[s['id']]=t+s['sec']*.55; t+=s['sec']+s.get('after',0)
    out={}; ids=list(ids)
    for k in range(0,len(ids),9):
        q=ids[k:k+9]; f=tempfile.mktemp('.jpg'); sp.run([sys.executable,S+'/tools/film.py','still',D,f]+[f'{at[i]:.2f}' for i in q],check=True,capture_output=True); J=cv2.imread(f)[...,::-1]/255.; c=J.shape[1]//640
        for n,i in enumerate(q): y,x=n//c*360,n%c*640; out[i]=J[y+26:y+360,x:x+640]
        os.remove(f)
    return out
if __name__=='__main__':
    if not a: sys.exit(__doc__)
    if a[0]=='ladders':
        for l in ladders():
            if len(a)<2 or far(l['h'],float(a[1]))<25: print(l['film'],l['shot'],'hue',l['h'],'pure',l['pure'],'light',l['L'],'clashing',l['acc'])
        sys.exit()
    D=a[1]; p=D+'/film.json'; F=json.load(open(p)); by={s['id']:s for s in F['scenes']}
    if a[0]=='off': [by[i].pop('grade',None) for i in (a[2:] or by)]
    else:
        ids=a[2:3] if a[0]=='fit' else (a[2:] or list(by)); [by[i].pop('grade',None) for i in ids]; json.dump(F,open(p,'w'),ensure_ascii=False,indent=1); P=stills(D,F,ids); LL=ladders(); used=[]
        for n,i in enumerate(ids):
            I=P[i]; k=float(o.get('k',.8))
            if a[0]=='fit':
                l=[x for x in LL if x['film']==a[3] and x['shot']==int(a[4])]
                if not l: sys.exit('this shot has no clean ladder: grade.py ladders')
                l=l[0]; sub=subject(I,l['h'])
            else:
                h0,co=mean_hue(cv2.resize(I.astype(np.float32),(48,27),interpolation=cv2.INTER_AREA).reshape(-1,3),np.ones(48*27)); dk=float((I@W).mean()); best=None
                if co>.8 and not 75<h0<235: print(i,'has a ruling hue already, left alone'); continue
                for x in LL:
                    su=subject(I,x['h'])
                    if su is None: continue
                    v=.9*abs(x['L'][1]-dk)+1.2*sum(far(x['h'],u['h'])<30 for u in used[-2:])+.5*sum(x is u for u in used)+.12*sum(far(x['h'],u['h'])<30 for u in used)-(.45 if su is not None else 0)-.15*min(1,x['acc'])-.5*(x['L'][2]-x['L'][0])+(.25 if far(x['h'],h0)<20 and 80<h0<235 else 0)
                    if best is None or v<best[0]: best=(v,x,su)
                if best is None: print(i,'no subject colour that could clash, left alone: give one with fit --keep='); continue
                l,sub=best[1:]; used.append(l)
            if 'keep' in o: sub=None if o['keep']=='none' else rgb(o['keep'])
            by[i]['grade']=dict(fit(I,l['C'],l['w'],sub,k),**{'from':[l['film'],l['shot']]}); print(i,'ladder',l['film'],l['shot'],'hue',l['h'],'keeps','#%02x%02x%02x'%tuple(int(v*255) for v in sub) if sub is not None else '-')
            if 'preview' in o: cv2.imwrite(f"{o['preview']}_{i}.jpg",(np.hstack([I,apply(I,by[i]['grade'])])[...,::-1]*255).astype(np.uint8))
    json.dump(F,open(p,'w'),ensure_ascii=False,indent=1)
