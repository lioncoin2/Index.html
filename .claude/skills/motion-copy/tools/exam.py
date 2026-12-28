"""Does our film look drawn by the studied hand? Pictures at random seconds of the studied films and of ours, mixed, given to somebody who does not know (agents/hand-judge.md).
exam.py mix OUT_DIR SEED --ref A.mp4 B.mp4 .. --ours FILM_FOLDER [FILM_FOLDER ..] [--n=12]   OUT_DIR/F01.jpg.. , the key goes to OUT_DIR_key.json (never show it to the judge)
exam.py plan FILM_FOLDER   every scene names its light, its view and who acts (HAND.md); exit 1 if not
exam.py score OUT_DIR 'F01=1,F02=2,...'   how many the judge put on the right side; 50 % = cannot tell, 100 % = sees it at once
Our pictures are made without captions and writing (MUTE=1), the lowest 140 of 720 lines are cut on both sides. Seconds are random, one per equal piece of the film: never choose them. Another seed for every exam. A nearly empty picture (a black gap, writing taken away) is drawn again in the same piece, on both sides. Shop and sponsor parts: --skip=r5hd:300-372,r7:0-9"""
import sys,os,json,random,subprocess as sp
from concurrent.futures import ThreadPoolExecutor as X
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); a=sys.argv
def dur(f): return float(sp.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
SKIP={}
for x in a:
    if x.startswith('--skip='):
        for q in x[7:].split(','): n,r=q.split(':'); SKIP.setdefault(n,[]).append(tuple(map(float,r.split('-'))))
def empty(f):
    import cv2,numpy as np; g=cv2.imread(f,0); return (cv2.Canny(cv2.resize(g,(640,289)),40,110)>0).mean()<.022
def mix():
    out,seed=a[2],int(a[3]); r=a.index('--ref'); o=a.index('--ours'); n=next((int(x[4:]) for x in a if x.startswith('--n=')),12); random.seed(seed)
    refs=[x for x in a[r+1:o] if not x.startswith('--')]; ours=[x for x in a[o+1:] if not x.startswith('--')]; os.makedirs(out,exist_ok=True); [os.remove(out+'/'+f) for f in os.listdir(out) if f.endswith('.jpg')]
    L=[]; D={f:dur(f) for f in refs}
    for f in refs:   # a tall film pressed into a wide picture gives itself away (it did once: two exams were worthless)
        w,h=map(int,sp.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2])
        if h>w: sys.exit(f'{os.path.basename(f)} is a tall film with captions: take only wide ones')
    def grab(f,t,g,ref): sp.run(['ffmpeg','-v','error','-y',*(['-ss',str(t)] if ref else []),'-i',f,'-frames:v','1','-vf','scale=1280:720,crop=1240:560:20:20,scale=960:-2',g],check=True); return g
    def pick(q):
        f,lo,hi,j=q; nm=os.path.basename(f)[:-4]; rr=random.Random(f'{seed}{nm}{j}')
        for _ in range(14):
            t=round(rr.uniform(lo,hi),1)
            if any(u<=t<=v for u,v in SKIP.get(nm,[])): continue
            if not empty(grab(f,t,f'{out}/_{nm}{j}.jpg',True)): return ('ref',f,t)
    J=[]
    for i,f in enumerate(refs): m=n//len(refs)+(i<n%len(refs)); w=(D[f]*.93-15)/m; J+=[(f,15+w*j,15+w*(j+1),j) for j in range(m)]
    with X(3) as e: L+=[x for x in e.map(pick,J) if x]
    def long(p):   # scenes that take their length from the voice have no sec: then the clock of film.py counts
        q=json.load(open(p+'/film.json'))['scenes']
        if all('sec' in s for s in q): return sum(s['sec'] for s in q)
        import re; return max(float(x) for x in re.findall(r'\d+\.\d+',sp.run([sys.executable,S+'/tools/film.py','times',p],capture_output=True,text=True,check=True).stdout))
    T={p:long(p) for p in ours}; tot=sum(T.values()); k={p:max(1,round(n*T[p]/tot)) for p in ours}
    for p in ours:
        w=T[p]/k[p]; todo={j:0 for j in range(k[p])}
        for _ in range(3):
            ts={j:round(random.uniform(w*j,w*(j+1)-.1),1) for j in todo}; sp.run([sys.executable,S+'/tools/film.py','still',p,out+'_sheet.jpg',*map(str,ts.values())],check=True,env={**os.environ,'MUTE':'1','SHARP':'1'},stdout=sp.DEVNULL)
            for j,t in ts.items():
                if not empty(grab(p+f'/.work/s{t}.jpg',t,f'{out}/_o{j}.jpg',False)): L.append(('ours',p+f'/.work/s{t}.jpg',t)); todo.pop(j)
            if not todo: break
    [os.remove(out+'/'+f) for f in os.listdir(out) if f[0]=='_']
    random.shuffle(L); key={}
    def one(q): i,(w,f,t)=q; grab(f,t,f'{out}/F{i+1:02}.jpg',w=='ref'); return f'F{i+1:02}',(w,os.path.basename(f if w=='ref' else f.split('/.work')[0]),t)
    with X(3) as e: key=dict(e.map(one,enumerate(L)))
    json.dump(key,open(out+'_key.json','w'),indent=0); print(len(key),'pictures in',out)
def score():
    K=json.load(open(a[2]+'_key.json')); G=dict(x.strip().split('=') for x in a[3].split(',')); g=sorted(set(G.values())); best=0
    for m in g: best=max(best,sum((G[k]==m)==(K[k][0]=='ref') for k in G))
    print(f'{best} of {len(G)} on the right side = {best/len(G)*100:.0f} % (50 = cannot tell)'); [print(k,G[k],*K[k]) for k in sorted(G)]
def plan():
    P=json.load(open(a[2]+'/film.json')); E=[]; F=0; V={}; ST=[]
    for s in P['scenes']:
        h=s.get('hand') or {}; miss=[k for k in('light','view','acting','stage') if not h.get(k)]
        if miss: E.append(f"{s['id']}: no {', '.join(miss)}")
        if h.get('view')=='front': F+=1
        ST.append((s['id'],str(h.get('stage','')).lower().strip()))
        x=h.get('acting','').lower(); V.setdefault(x,[]).append(s['id'])
    n=len(P['scenes']); alone=sum((s.get('hand') or {}).get('acting','').startswith('nobody') for s in P['scenes'])
    if F>max(1,n/4): E.append(f'{F} of {n} scenes from the front (limit one in four)')
    D=[i for i,x in ST if x=='disc']
    if len(D)>max(1,n/4): E.append(f'{len(D)} of {n} scenes have the pale disc behind the hero (limit one in four)')
    [E.append(f'{i}, {j}: the same stage twice running') for (i,x),(j,y) in zip(ST,ST[1:]) if x and x==y]
    if alone>n/2: E.append(f'nobody acts in {alone} of {n} scenes')
    [E.append(f"{', '.join(v)}: the same acting") for x,v in V.items() if len(v)>1 and x and not x.startswith('nobody')]
    print('\n'.join(E+['FAIL' if E else 'PASS'])); raise SystemExit(bool(E))
{'mix':mix,'score':score,'plan':plan}[a[1]]()
