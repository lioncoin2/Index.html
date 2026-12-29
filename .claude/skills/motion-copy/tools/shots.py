"""Every shot of a studied film: measured on every frame, then named by eye.
shots.py measure VIDEO rN OUT_DIR [--range=0-291,371-755] [--at=12.4,30.1] [--not=88.2] [--frames=study/frames: stills from there, much faster] [--nosheet=1]   frames at 30 fps -> OUT_DIR/rN.json + sheets OUT_DIR/rN_k.jpg (one row half per shot, 6 stills)
   --at: cuts the measure missed (seconds), --not: cuts that are none
shots.py save OUT_DIR/rN.json NOTES.txt        notes, one line per shot: "12.40 | what is seen | how it moves | tags"  -> library/shots/rN.json. Refused while a shot has no note.
shots.py find WORD [WORD..]                    shots of all films whose note has every word
shots.py numbers [TAG..]                       camera, length and joins over all films, or of the shots with these tags
Per shot: t, d (seconds), join (how it begins: hard, fast, slow), cam {zoom: size at the end / start, x y: px on the 1280 stage, turn: degrees, sure: share of the frame pairs where a camera could be read,
path: [t zoom x y turn] each .5 s}, beat: movement each .1 s as a digit (0 nothing, 1 .3, 2 .7, 3 1.4, 4 2.6, 5 4.5, 6 7, 7 11, 8 18, 9 30 mean change of a pixel a frame), hits: seconds of sudden peaks, light [start end], colors."""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys,os,json,glob,math,re,subprocess as sp
L=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'library')
a=[x for x in sys.argv[1:] if x[:2]!='--']; o=dict(x[2:].split('=',1) for x in sys.argv[1:] if x[:2]=='--')
STEP=(.15,.5,1,2,3.5,5.7,9,14.5,24)
TALL=False
def upright(V):
    """a film in 9:16: stage 720x1280"""
    global TALL
    w,h=map(int,sp.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',V],stdout=sp.PIPE,text=True).stdout.strip().strip(',').split(',')[:2]); TALL=h>w
def stream(V,t0,t1):
    import numpy as np; W,H=(360,640) if TALL else (640,360)
    p=sp.Popen(['ffmpeg','-v','error','-ss',str(t0),'-t',str(t1-t0),'-i',V,'-vf',f'fps=30,scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=sp.PIPE,bufsize=W*H*3*8)
    while True:
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        yield np.frombuffer(b,np.uint8).reshape(H,W,3)
def part(j):
    """rows for one piece of the film: t, change, share of moving pixels, light, sat, dx dy scale turn sure"""
    import cv2,numpy as np; cv2.setNumThreads(1); V,t0,t1=j; R=[]; T=[]; g0=s0=None; CE=np.array([180,320] if TALL else [320,180])
    for i,f in enumerate(stream(V,t0,t1)):
        g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY); s=cv2.resize(f,(90,160) if TALL else (160,90),interpolation=cv2.INTER_AREA).astype(np.float32); hsv=s.max(2); row=[t0+i/30,0,0,float(s.mean()),float((s.max(2)-s.min(2)).mean()),0,0,1,0,0]
        if g0 is not None:
            d=np.abs(s-s0).mean(2); row[1]=float(d.mean()); row[2]=float((d>5).mean())
            P=cv2.goodFeaturesToTrack(g0,260,.004,9)
            if P is not None and len(P)>=12:
                q,ok,_=cv2.calcOpticalFlowPyrLK(g0,g,P,None,winSize=(19,19),maxLevel=3); r,k2,_=cv2.calcOpticalFlowPyrLK(g,g0,q,None,winSize=(19,19),maxLevel=3)
                k=(ok.ravel()==1)&(k2.ravel()==1)&(np.linalg.norm((r-P).reshape(-1,2),axis=1)<.8)
                if k.sum()>=10:
                    A,B=P.reshape(-1,2)[k]-CE,q.reshape(-1,2)[k]-CE; M,inl=cv2.estimateAffinePartial2D(A,B,ransacReprojThreshold=.7,maxIters=800)
                    if M is not None: row[5:]=[float(M[0,2])*2,float(M[1,2])*2,math.hypot(M[0,0],M[1,0]),math.degrees(math.atan2(M[1,0],M[0,0])),float(inl.sum()/len(P))]
        R.append(row); T.append(cv2.resize(s,(27,48) if TALL else (48,27),interpolation=cv2.INTER_AREA).astype(np.uint8)); g0,s0=g,s
    return R,T
def measure(V,name,O):
    upright(V)
    import cv2,numpy as np; from multiprocessing import Pool; os.makedirs(O,exist_ok=True)
    dur=float(sp.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',V],stdout=sp.PIPE,text=True).stdout)
    RG=[tuple(map(float,x.split('-'))) for x in o['range'].split(',')] if o.get('range') else [(0,dur)]; raw=f'{O}/{name}.npz'
    if not os.path.exists(raw):
        J=[]
        for x,y in RG:
            n=max(1,round((y-x)/40)); e=[round((x+(y-x)*k/n)*30)/30 for k in range(n+1)]; J+=[(V,e[k],e[k+1]+(.034 if k<n-1 else 0)) for k in range(n)]
        with Pool(4) as p: Q=p.map(part,J,chunksize=1)
        R,T=[],[]
        for k,(r,t) in enumerate(Q):
            if R and r and abs(r[0][0]-R[-1][0])<.02: r,t=r[1:],t[1:]            # the shared frame carries the first difference
            R+=r; T+=t
        np.savez_compressed(raw,R=np.array(R,np.float32),T=np.array(T))
    if not os.path.exists(raw+'.key'): json.dump([float(x.strip(',')) for x in sp.run(['ffprobe','-v','error','-select_streams','v','-skip_frame','nokey','-show_entries','frame=pts_time','-of','csv=p=0',V],stdout=sp.PIPE,text=True).stdout.split() if x.strip(',')],open(raw+'.key','w'))
    z=np.load(raw); R,T=z['R'].astype(float),z['T'].astype(np.float32); n=len(R); t=R[:,0]; d=R[:,1]
    for x in json.load(open(raw+'.key')):                                                                                            # the picture is refreshed by the video file here: a jump that nobody drew
        for i in range(max(3,int(np.searchsorted(t,x))-1),min(n-3,int(np.searchsorted(t,x))+2)):
            m=np.median(d[[i-3,i-2,i+2,i+3]])
            if m*1.25<d[i]<12: d[i]=m
    br=[i for i in range(1,n) if t[i]-t[i-1]>.1]
    lo=lambda i,w:T[max(0,i-w)]; hi=lambda i,w:T[min(n-1,i+w)]; far=np.array([np.abs(hi(i,8)-lo(i,8)).mean() for i in range(n)]); med=np.median(far); K=set([0]+br)
    pk=lambda i:d[i]>14 and d[i]>2.6*np.median(d[max(0,i-9):i+10]) and np.abs(T[min(n-1,i+2)]-T[max(0,i-3)]).mean()>13            # hard cut: one frame, and the picture stays another one
    H={i for i in range(3,n-6) if pk(i) and d[i]==d[max(0,i-6):i+7].max()}; K|=H
    for i in np.argsort(-far):                                                                                                       # whips, zooms, fades: a peak with calmer pictures on both sides; a camera that goes on moving is no new shot
        if far[i]<max(26,med*2.2): break
        if all(abs(i-c)>24 for c in K) and n-i>20 and far[max(0,i-45):i].min()<.55*far[i] and far[i+1:i+46].min()<.55*far[i]: K.add(int(i))
    for x in filter(None,o.get('not','').split(',')): K={c for c in K if c==0 or c in br or abs(t[c]-float(x))>.25}
    for x in filter(None,o.get('at','').split(',')): K.add(int(np.argmin(abs(t-float(x)))))
    K=sorted(K); S=[]
    for k,c in enumerate(K):
        e=(K+[n])[k+1]; r=R[c+1:e]
        if len(r)<4: continue
        j='start' if c==0 or c in br else 'hard' if c in H else 'fast' if (d[max(0,c-9):c+10]>.35*d[max(0,c-9):c+10].max()).sum()<=14 else 'slow'
        z=1.;x=y=w=0.;P=[[0,1,0,0,0]]; good=r[:,9]>.35
        skip=4 if j!='start' else 0
        for i,q in enumerate(r):
            if good[i] and i>=skip and i<len(r)-4 and .9<q[7]<1.1 and abs(q[5])+abs(q[6])<90: z*=q[7]; x=x*q[7]+q[5]; y=y*q[7]+q[6]; w+=q[8]
            if (i+1)%15==0: P.append([round((i+1)/30,1),round(z,3),round(x),round(y),round(w,1)])
        m=r[:,1]; sm=np.convolve(m,np.ones(3)/3,'same'); hits=[]
        for i in range(2,len(m)-2):
            b=np.median(m[max(0,i-15):i+16])
            if m[i]==m[max(0,i-5):i+6].max() and m[i]>max(1.2,2.3*b) and (not hits or i/30-hits[-1]>.25): hits.append(round((i+1)/30,2))
        beat=''.join(str(sum(v>s for s in STEP)) for v in [m[i:i+3].mean() for i in range(0,len(m)-1,3)])
        px=T[c+2:e:max(1,(e-c)//6)].reshape(-1,3); cv2.setRNGSeed(1); _,lb,ce=cv2.kmeans(px,4,None,(3,20,.5),2,cv2.KMEANS_PP_CENTERS); cn=np.bincount(lb.ravel(),minlength=4)
        S.append(dict(t=round(float(t[c]),2),d=round((e-c)/30,2),join=j,change=round(float(m.mean()),2),moving=round(float(r[:,2].mean()),2),still=round(float((m<.35).mean()),2),cam=dict(zoom=round(z,3),x=round(x),y=round(y),turn=round(w,1),sure=round(float(good.mean()),2),path=P),beat=beat,hits=hits,light=[round(float(r[:8,3].mean()/2.55),1),round(float(r[-8:,3].mean()/2.55),1)],colors=['#%02x%02x%02x'%tuple(int(v) for v in ce[i][::-1]) for i in np.argsort(-cn)]))
    json.dump(dict(film=name,range=RG,shots=S),open(f'{O}/{name}.json','w'),separators=(',',':'))
    None if "nosheet" in " ".join(sys.argv) else sheets(V,name,O,S); print(name,len(S),'shots',{j:sum(s['join']==j for s in S) for j in('hard','fast','slow')})
def grab(j):
    import cv2,numpy as np; V,t=j
    if o.get('frames'): return cv2.resize(cv2.imread(f"{o['frames']}/f_{round(t*30)+1:04d}.jpg"),(150,267) if TALL else (232,131),interpolation=cv2.INTER_AREA)
    b=sp.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',V,'-frames:v','1','-vf','scale=150:267' if TALL else 'scale=232:131','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=sp.PIPE).stdout
    w,h=(150,267) if TALL else (232,131); return np.frombuffer(b,np.uint8).reshape(h,w,3) if len(b)==w*h*3 else np.zeros((h,w,3),np.uint8)
def sheets(V,name,O,S,rows=11):
    import cv2,numpy as np; w0,h0=(150,267) if TALL else (232,131); rows=5 if TALL else rows; from multiprocessing import Pool; [os.remove(f) for f in glob.glob(f'{O}/{name}_[0-9]*.jpg')]
    Q=[(s,m,max(1,math.ceil(s['d']/7.5))) for s in S for m in range(max(1,math.ceil(s['d']/7.5)))]                                  # a long shot gets more rows
    J=[(V,s['t']+.1+(s['d']-.2)*(m*5+k)/(w*5-1)) for s,m,w in Q for k in range(5)]
    with Pool(4) as p: G=p.map(grab,J,chunksize=8)
    n=2*rows; C=w0*5+8
    for p in range(0,len(Q),n):
        q=Q[p:p+n]; T=np.zeros((min(rows,len(q))*(h0+16),C*2,3),np.uint8)
        for k,(s,m,w) in enumerate(q):
            y,x=(k%rows)*(h0+16),(k//rows)*C
            for i in range(5): T[y+16:y+16+h0,x+i*w0:x+i*w0+w0-1]=G[(p+k)*5+i][:,:w0-1]
            c=s['cam']; cv2.putText(T,f"{s['t']:.2f}  {s['d']:.1f}s {s['join']} z{c['zoom']:.2f} x{c['x']} y{c['y']} r{c['turn']:.0f} ({c['sure']:.1f}) ch{s['change']} hits {' '.join(map(str,s['hits'][:7]))}" if m==0 else f"... {s['t']:.2f} goes on",(x+3,y+12),0,.42,(0,255,255) if m==0 else (150,150,150),1,cv2.LINE_AA)
        cv2.imwrite(f'{O}/{name}_{p//n:02d}.jpg',T,[1,86])
def save(J,N):
    d=json.load(open(J)); A=[[x.strip() for x in l.split('|')] for l in open(N) if l.strip() and l[0]!='#']; S=d['shots']; miss=[]
    for s in S: s['see']=s['move']=''; s['tags']=[]
    for x in A:                                                                                                                      # a note inside a shot is a later part of it
        t=float(x[0]); s=max((s for s in S if s['t']<=t+.3),key=lambda s:s['t'],default=S[0]); at='' if t-s['t']<=.3 else f"at {t-s['t']:.1f}: "; same=x[1].strip() in('same','')
        if not same: s['see']+=('; ' if s['see'] else '')+at+x[1]
        if len(x)>2 and not x[2].strip() in('same',''): s['move']+=('; ' if s['move'] else '')+at+x[2]
        for g in (x[3].split() if len(x)>3 else []):
            if g not in s['tags'] and not(g=='same' and at): s['tags'].append(g)
    miss=[s['t'] for s in S if not s['see'] and not s['move'] and 'same' not in s['tags']]
    if miss: sys.exit(f'{len(miss)} shots without a note: '+' '.join(map(str,miss[:40])))
    os.makedirs(L+'/shots',exist_ok=True); open(f"{L}/shots/{d['film']}.json",'w').write('{"film":"%s","range":%s,"shots":[\n'%(d['film'],json.dumps(d['range']))+',\n'.join(json.dumps(s,ensure_ascii=False,separators=(',',':')) for s in d['shots'])+'\n]}\n'); print(d['film'],len(d['shots']),'shots saved')
def allshots(): return [(f[-7:-5],s) for f in sorted(glob.glob(L+'/shots/r*.json')) for s in json.load(open(f))['shots']]
def find(W):
    R=[(f,s) for f,s in allshots() if all(w.lower() in (s['see']+' '+s['move']+' '+' '.join(s['tags'])).lower() for w in W)]
    for f,s in R: c=s['cam']; print(f"{f} {s['t']:7.2f} {s['d']:4.1f}s {s['join']:5} zoom {c['zoom']:.2f} x {c['x']} y {c['y']} | {s['see']} | {s['move']} | {' '.join(s['tags'])}")
    print(len(R),'shots')
def numbers(tags=()):
    import numpy as np
    A=[(f,s) for f,s in allshots() if set(tags)<=set(s['tags'])]
    if not A: sys.exit('no shot with '+' '.join(tags))
    for f in sorted({f for f,_ in A})+['all']:
        S=[s for g,s in A if f in(g,'all')]; D=np.array([s['d'] for s in S]); G=[s for s in S if s['cam']['sure']>=.6 and s['d']>=1]
        v=[abs(math.log(s['cam']['zoom']))/s['d']*100 for s in G]; p=[math.hypot(s['cam']['x'],s['cam']['y'])/s['d'] for s in G]; st=[a<.6 and b<8 for a,b in zip(v,p)]; z=[x for x,s in zip(v,G) if x>=.6]
        print(f"{f}: {len(S)} shots, seconds 25% {np.percentile(D,25):.1f} middle {np.median(D):.1f} 75% {np.percentile(D,75):.1f} | begins hard {np.mean([s['join']=='hard' for s in S]):.0%} fast {np.mean([s['join']=='fast' for s in S]):.0%} slow {np.mean([s['join']=='slow' for s in S]):.0%} | camera read in {len(G)}: stands {np.mean(st):.0%}, in {np.mean([x>=.6 and s['cam']['zoom']>1 for x,s in zip(v,G)]):.0%}, back {np.mean([x>=.6 and s['cam']['zoom']<1 for x,s in zip(v,G)]):.0%}, slides {np.mean([b>=8 for b in p]):.0%}; zoom middle {np.median(z) if z else 0:.1f}% a second | sudden events every {D.sum()/max(1,sum(len(s['hits']) for s in S)):.1f} s | change middle {np.median([s['change'] for s in S]):.1f}")
if __name__=='__main__':
    c=a[0]
    if c=='measure': measure(a[1],a[2],a[3])
    elif c=='save': save(a[1],a[2])
    elif c=='find': find(a[1:])
    else: numbers(a[1:])
