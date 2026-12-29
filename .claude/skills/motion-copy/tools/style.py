"""The style of the studied films as ranges, and a gate for our own films. No reference scene is needed.
style.py learn VIDEO=rN [VIDEO=rN ...]     measures every stretch named in library/worlds.json ("seen") -> library/style.json
style.py check FILM_FOLDER VIDEO           scenes against the ranges of their colour world (advice), then the whole film against the studied chapters (gate, exit 1)
Numbers are those of measure.py on pieces of 3 s; range = middle 80% of all pieces of that world (worlds with under 6 pieces borrow from the dark or light group).
Why the gate is the whole film: tested on a chapter it had not learned, the scene ranges called 7 of 50 real pieces "out" and let 14 of 14 pieces of our two first, too simple films pass.
The middle of a whole film separates them: both early weak films have two or more rows below every studied chapter, the rebuilt scenes none.
Passing means "as rich, as dark and as lively as the studied film", NOT "well drawn": that is for the eyes, see STYLE.md."""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys,os,json,re,numpy as np,cv2
from concurrent.futures import ProcessPoolExecutor as X
from measure import load,num
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); L=S+'/library/style.json'; WD=json.load(open(S+'/library/worlds.json')); KEYS=('detail','fine','tones','empty','light','sat','motion','moving')
lab=lambda F:cv2.cvtColor(F.astype(np.float32)/255,cv2.COLOR_BGR2LAB)
def colours(F,k=8):
    X_=np.concatenate([lab(cv2.resize(f,(80,45),interpolation=cv2.INTER_AREA)).reshape(-1,3) for f in F[::max(1,len(F)//4)]]).astype(np.float32); cv2.setRNGSeed(1); _,l,c=cv2.kmeans(X_,k,None,(3,20,.5),2,cv2.KMEANS_PP_CENTERS); n=np.bincount(l.ravel(),minlength=k)/len(X_); return [[round(float(v),1) for v in c[j]]+[round(float(n[j]),3)] for j in np.argsort(-n)]
def piece(a):
    w,v,t,n=a; F=load(v,t,t+3); cv2.setNumThreads(1); return w,n,t,{k:float(q) for k,q in num(F).items() if k in KEYS},colours(F)
def learn(A):
    V={n:v for v,n in (a.split('=') for a in A)}; J=[]
    for w,d in WD.items():
        n=None
        for x in d.get('seen','').replace(',',' ').split():
            if x in V or re.fullmatch(r'r\d+',x): n=x; continue
            a,b=map(float,x.split('-'))
            if n in V and b-a>=4: J+=[(w,V[n],t,n) for t in np.arange(a+.6,b-3.2,4)] or [(w,V[n],a+.5,n)]
    with X(4) as e: P=list(e.map(piece,J,chunksize=4))
    old=json.load(open(L))['pieces'] if os.path.exists(L) else []; P=[p for p in old if p[1] not in V]+[[w,n,round(float(t),1),{k:round(v,3) for k,v in m.items()},c] for w,n,t,m,c in P]
    g=lambda R:{k:[round(float(np.percentile([m[k] for m in R],q)),3) for q in(10,50,90)] for k in KEYS}; W={}
    for w in WD:
        R=[p[3] for p in P if p[0]==w]; C=[c for p in P if p[0]==w for c in p[4] if c[3]>.02]
        W[w]=dict(pieces=len(R),**({'range':g(R)} if len(R)>=6 else {}),palette=[c[:3] for c in sorted(C,key=lambda c:-c[3])[:60]])
    dark=[p[3] for p in P if p[3]['light']<45]; bright=[p[3] for p in P if p[3]['light']>=45]
    ch={n:{k:round(float(np.median([p[3][k] for p in P if p[1]==n])),3) for k in KEYS} for n in sorted({p[1] for p in P})}
    json.dump(dict(chapters=ch,about='measured by style.py; [low, middle, high] = 10, 50, 90 percent of pieces of 3 s; palette in Lab',films=sorted({p[1] for p in P}),dark=g(dark),light=g(bright),share_light=round(len(bright)/len(P),2),worlds=W,pieces=P),open(L,'w'),separators=(',',':'),ensure_ascii=False)
    for w,d in W.items(): print(f"{w:11} {d['pieces']:3} pieces",' '.join(f"{k} {d['range'][k][0]:.2g}-{d['range'][k][2]:.2g}" for k in KEYS) if 'range' in d else '(borrows)')
    print('dark',g(dark)); print('light',g(bright))
SAY=dict(detail=('too simple: add a far plane and things on the subject, or start from a richer recipe','crowded: take small parts out'),fine=('small shapes missing: windows, cracks, dots on the subject','too much small stuff'),tones=('too few tones: 3-5 tones for each thing, haze between planes','too many colours at once'),empty=('no place for the eye to rest: free a third of the picture','empty: planes missing, see LOOK.md'),light=('too dark for this world','too bright for this world'),sat=('pale: use the colours of the world','colours shout'),motion=('nearly still: late parts, drift, camera, pulses','restless'),moving=('only a small part moves: let the planes live','everything moves: hold the background'))
def times(D):
    import subprocess as sp
    out=sp.run([sys.executable,S+'/tools/film.py','times',D],capture_output=True,text=True); return json.loads(out.stdout) if out.returncode==0 else sys.exit(out.stdout+out.stderr)
def one(a): v,t,e,i=a; cv2.setNumThreads(1); F=load(v,t,e); return i,{k:float(q) for k,q in num(F).items() if k in KEYS},colours(F)
def check(D,V):
    P=json.load(open(L)); sc=times(D); J=[]
    for i,s in enumerate(sc):
        a,b=s['from']+s['lead']+.15,s['to']-.25; n=max(1,int((b-a)//3.4))
        if b-a>=1: J+=[(V,a+(b-a)*q/n,min(b,a+(b-a)*q/n+3),i) for q in range(n)]
    with X(4) as e: R=list(e.map(one,J))
    al=np.array([c for q in P['worlds'].values() for c in q['palette']]); near=lambda Q,C:float(sum(c[3] for c in C if np.sqrt((((Q-np.array(c[:3]))*[.6,1,1])**2).sum(1)).min()<16)); mid=lambda M,k:float(np.median([m[k] for m in M])); lights=[]
    for i,s in enumerate(sc):
        M=[m for q,m,_ in R if q==i]; C=[c for q,_,c in R if q==i]
        if not M: continue
        w=s.get('world'); d=P['worlds'].get(w,{}); l=mid(M,'light'); lights.append(l>=45); r=d.get('range') or P['light' if l>=45 else 'dark']; say=[]
        for k in KEYS:
            lo,_,hi=r[k]; v=mid(M,k); slack=.25*(hi-lo)+(6 if k=='light' else .06) if k in('light','empty','moving') else 0
            if v<(lo-slack if slack else lo*.8): say.append(f"{k} {v:.2g} (usual {lo:.2g}-{hi:.2g}): {SAY[k][0]}")
            elif v>(hi+slack if slack else hi*1.2): say.append(f"{k} {v:.2g} (usual {lo:.2g}-{hi:.2g}): {SAY[k][1]}")
        n1=float(np.mean([near(np.array(d['palette']) if d.get('palette') else al,c) for c in C]))
        if n1<.6: say.append(f"only {n1:.0%} of the picture has colours of {w or 'the studied film'}: take them from worlds.json")
        print(f"{s['id']:6} {w or 'NO WORLD':11} {'look' if say else 'ok  '} colours {n1:.0%}"); [print('         '+q) for q in say]
    bad=0; low=[]; M=[m for _,m,_ in R]; CH=P['chapters'].values(); print(f'whole film, middle of {len(M)} pieces    ours   studied chapters')
    for k in KEYS:
        v=mid(M,k); lo,hi=min(c[k] for c in CH),max(c[k] for c in CH); f='below' if v<lo*.93 else 'above' if v>hi*1.45 else 'ok'; print(f'  {k:8} {v:8.2f}   {lo:.2f} - {hi:.2f}   {f}')
        if f=='below' and k in('detail','fine','tones','motion'): low.append(k)
    if len(low)>1: print(f'ERROR   {", ".join(low)} below every studied chapter: this is the "too simple" look'); bad=1
    sh=np.mean(lights) if lights else 0
    if len(lights)>=8 and not .03<=sh<=.4: print(f'look at light scenes: {sh:.0%} of the film, studied film {P["share_light"]:.0%}: '+('one bright scene after three dark ones' if sh<.03 else 'the style is dark by default'))
    if len(M)<5: print('look: under 5 pieces, the middle says little; compare each scene with match.py')
    print('PASS (numbers only: now the eyes, STYLE.md)' if not bad else 'OUT OF STYLE'); sys.exit(bad)
if __name__=='__main__': learn(sys.argv[2:]) if sys.argv[1]=='learn' else check(sys.argv[2],sys.argv[3])
