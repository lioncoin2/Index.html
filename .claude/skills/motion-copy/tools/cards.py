"""MEASURE CARDS: what the eye read while copying, kept as numbers for every studied shot: colours of each form, size, place, bend, light.
cards.py measure VIDEO rN [--skip=291-390,..] [--jobs=3]   one card per shot, a second one every 3 s of a long shot -> library/cards/rN.json
cards.py show rN I             the card of shot I (index in library/shots/rN.json) in words
cards.py find WORD [WORD..]    cards of the shots whose note has these words, and the middle of their numbers: the goal for a new picture
cards.py compare rN I PICTURE  a picture of ours beside the card, row by row (PICTURE = one still of its own, 1280 wide or more, no letters; a card of a split picture holds both halves)
cards.py goal rN I PICTURE     same, but ends with an error when more than 3 rows are off
Units: places and sizes on the 1280 x 720 stage (upright films 720 x 1280, see stage). Letters on the picture count as small forms. A form = a field with a hard edge round it. c = [light end, middle, dark end]. No outline and no frame is stored, only numbers."""
import sys,json,os,subprocess as sp,numpy as np,cv2
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); C=S+'/library/cards/'
a=[x for x in sys.argv[1:] if x[:2]!='--']; o=dict((x[2:].split('=',1)+['1'])[:2] for x in sys.argv[1:] if x[:2]=='--')
SZ=None
hexa=lambda c:'#%02x%02x%02x'%tuple(int(round(v)) for v in c[::-1])
def frame(v,t):
    global SZ
    if SZ is None:
        w,h=map(int,sp.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',v],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2]); SZ=(1280,720) if w>=h else (720,1280)
    W,H=SZ
    r=sp.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',v,'-frames:v','1','-vf','scale='+f'{W}:{H}'+'','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(H,W,3) if len(r)==W*H*3 else None
def card(I):
    W=cv2.medianBlur(I,3); L=cv2.cvtColor(W.astype(np.float32)/255,cv2.COLOR_BGR2LAB); H=cv2.cvtColor(W,cv2.COLOR_BGR2HSV)
    g=np.zeros(L.shape[:2],np.float32)
    for d in ((0,2),(2,0)):
        s=np.roll(L,d,(0,1))-L; g=np.maximum(g,np.sqrt((s**2).sum(2)))
    n,lab,st,ce=cv2.connectedComponentsWithStats((g<4.5).astype(np.uint8),connectivity=4)
    F=[];light=np.zeros(2);T=I.shape[0]*I.shape[1]
    for k in sorted(range(1,n),key=lambda k:-st[k,4])[:160]:
        A=int(st[k,4])
        if A<120: break
        x,y,w,h=[int(v) for v in st[k,:4]]; m=(lab[y:y+h,x:x+w]==k); px=W[y:y+h,x:x+w][m]; l=L[y:y+h,x:x+w][m]; q=np.argsort(l[:,0]); z=max(1,len(q)//10)
        c=[hexa(px[q[-z:]].mean(0)),hexa(np.median(px,0)),hexa(px[q[:z]].mean(0))]; rise=float(l[q[-z:],0].mean()-l[q[:z],0].mean())
        cn,_=cv2.findContours(cv2.copyMakeBorder(m.astype(np.uint8),2,2,2,2,cv2.BORDER_CONSTANT),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); q2=max(cn,key=cv2.contourArea); AA=max(1.,cv2.contourArea(q2)); per=max(1.,cv2.arcLength(q2,True)); hull=max(1.,cv2.contourArea(cv2.convexHull(q2)))
        p=q2[:,0].astype(float); N=len(p); s=max(3,N//40); u=(np.roll(p,-s,0)-p); v=(p-np.roll(p,s,0)); tn=np.degrees(np.arctan2(u[:,0]*v[:,1]-u[:,1]*v[:,0],(u*v).sum(1)))
        sg=np.sign(np.where(abs(tn)<6,0,tn)); sg=sg[sg!=0]; wav=int((sg!=np.roll(sg,1)).sum()) if len(sg) else 0
        d=None
        if rise>3 and A>500:
            yy,xx=np.nonzero(m); B=np.c_[xx-xx.mean(),yy-yy.mean()]; k2=np.linalg.lstsq(B,l[:,0]-l[:,0].mean(),rcond=None)[0]; nn=np.hypot(*k2)
            if nn>1e-6: d=int(round(np.degrees(np.arctan2(-k2[1],k2[0])))); light+=k2/nn*min(A,T*.06)*(A<T*.35)
        rec=dict(at=[x+w//2,y+h//2],size=[w,h],area=round(100*A/T,2),c=c,rise=round(rise,1),lit=d,round=round(min(1,4*np.pi*AA/per**2),2),fill=round(AA/hull,2),straight=round(float((abs(tn)<4).mean()),2),corner=round(float((abs(tn)>55).mean()),2),waves=wav,thick=round(2*AA/per,1))
        F.append(rec)
    pal=cv2.resize(W,(160,90) if I.shape[1]>=I.shape[0] else (90,160),interpolation=cv2.INTER_AREA).reshape(-1,3).astype(np.float32); _,b,ctr=cv2.kmeans(pal,8,None,(3,20,1.),2,cv2.KMEANS_PP_CENTERS); sh=np.bincount(b.ravel(),minlength=8)/len(b)
    V=L[...,0]; small=[f for f in F if .013<f['area']<.3]; mid=[f for f in F if .3<=f['area']<4]; big=[f for f in F if f['area']>=4]
    rims=[f for f in F if f['thick']<14 and max(f['size'])>5*f['thick'] and cv2.cvtColor(np.uint8([[[int(f['c'][1][i:i+2],16) for i in (5,3,1)]]]),cv2.COLOR_BGR2GRAY)[0,0]>V.mean()*2.55]
    hot=(V*(1+H[...,1]/255.)); yy,xx=np.unravel_index(np.argsort(cv2.GaussianBlur(hot,(0,0),30).ravel())[-1],V.shape)
    use=[f for f in F if .05<f['area']<30]; md=lambda k:round(float(np.median([f[k] for f in use])),2) if use else 0
    return dict(palette=[[hexa(ctr[i]),round(float(sh[i]),2)] for i in np.argsort(-sh)],light=round(float(V.mean()),1),dark=round(float((V<25).mean()),2),bright=round(float((V>75).mean()),2),sat=round(float(H[...,1].mean()/2.55),1),stage=[I.shape[1],I.shape[0]],focus=[int(xx),int(yy)],lit=int(round(np.degrees(np.arctan2(-light[1],light[0])))) if np.hypot(*light)>200 else None,forms=[len(big),len(mid),len(small)],rise=md('rise'),round=md('round'),straight=md('straight'),corner=md('corner'),waves=md('waves'),rims=len(rims),rim=round(float(np.median([f['thick'] for f in rims])),1) if rims else 0,form=F[:20])
ROW=[('light',8),('dark',.15),('bright',.12),('sat',12),('rise',5),('round',.15),('straight',.12),('corner',.05),('rims',None),('rim',3)]
NAME=dict(light='light of the picture 0-100',dark='share of dark',bright='share of very bright',sat='strength of colour',rise='light to shade inside a form',round='roundness of forms',straight='straight part of the edges',corner='sharp corners',rims='number of light rims',rim='width of a rim')
def compare(r,i,pic):
    R=json.load(open(C+r+'.json'))['shots'][str(i)][0]; I=cv2.imread(pic); O=card(cv2.resize(I,(1280,720),interpolation=cv2.INTER_AREA)); off=0
    print(f"{'':34}studied   ours")
    for k,t in ROW:
        x,y=R[k],O[k]; bad=(abs(x-y)>t) if t else not .5<=(y+3)/(x+3)<=2; off+=bad; print(f"{NAME[k]:34}{x:<10}{y:<10}{'OFF' if bad else ''}")
    for k,n in enumerate(('big forms','middle forms','small forms')):
        x,y=R['forms'][k],O['forms'][k]; bad=not .5<=(y+3)/(x+3)<=2; off+=bad; print(f"{n:34}{x:<10}{y:<10}{'OFF' if bad else ''}")
    lab=lambda h:cv2.cvtColor(np.float32([[[int(h[j:j+2],16)/255 for j in (5,3,1)]]]),cv2.COLOR_BGR2LAB)[0,0]
    e=sum(s*min(float(np.linalg.norm(lab(c)-lab(d))) for d,_ in O['palette']) for c,s in R['palette']); off+=e>14; print(f"{'colour distance (0 same, goal 14)':34}{'':10}{e:<10.1f}{'OFF' if e>14 else ''}")
    print('studied',' '.join(c for c,_ in R['palette'])); print('ours   ',' '.join(c for c,_ in O['palette'])); print('light from',R['lit'],'| ours',O['lit'],'(0 = right, 90 = top)'); print(f'{off} rows off'); return off
def shots(r):
    d=json.load(open(f'{S}/library/shots/{r}.json')); return d if isinstance(d,list) else d['shots']
def job(z):
    cv2.setNumThreads(1); v,i,t=z; I=frame(v,t); return i,t,(card(I) if I is not None else None)
def words(c):
    print(f"light {c['light']} dark {c['dark']} bright {c['bright']} colour {c['sat']} | light from {c['lit']} | brightest at {c['focus']} | forms big/middle/small {c['forms']} | shade in a form {c['rise']} | round {c['round']} straight {c['straight']} corners {c['corner']} | rims {c['rims']} of {c['rim']} px"); print('palette',' '.join(f'{h}:{s}' for h,s in c['palette']))
if __name__=='__main__':
    if not a: sys.exit(__doc__)
    if a[0]=='measure':
        from multiprocessing import Pool
        v,r=a[1:3]; sk=[tuple(map(float,x.split('-'))) for x in o.get('skip','').split(',') if x]; Z=[]
        for i,s in enumerate(shots(r)):
            n=max(1,round(s['d']/3)); 
            for k in range(n):
                t=s['t']+s['d']*(k+.6)/n
                if not any(x<=t<=y for x,y in sk): Z.append((v,i,t))
        D={}
        with Pool(int(o.get('jobs',3))) as p:
            for i,t,c in p.imap(job,Z,4):
                if c: D.setdefault(str(i),[]).append({'t':round(t,2),**c})
        os.makedirs(C,exist_ok=True); json.dump(dict(film=r,shots=D),open(C+r+'.json','w'),separators=(',',':')); print(r,len(D),'shots',sum(map(len,D.values())),'cards of',len(Z))
    elif a[0]=='show':
        for c in json.load(open(C+a[1]+'.json'))['shots'][a[2]]:
            print('--',c['t'],'s',shots(a[1])[int(a[2])].get('see','')); words(c)
            for f in c['form'][:16]: print('  at',f['at'],'size',f['size'],f"{f['area']}%",' '.join(f['c']),'light from',f['lit'],'round',f['round'],'straight',f['straight'],'waves',f['waves'],'thick',f['thick'])
    elif a[0]=='find':
        G=[]
        for f in sorted(x for x in os.listdir(C) if x[0]=='r'):
            r=f[:-5]; D=json.load(open(C+f))['shots']
            for i,s in enumerate(shots(r)):
                if str(i) in D and all(w.lower() in json.dumps(s,ensure_ascii=False).lower() for w in a[1:]): G+=D[str(i)]; print(r,i,s.get('see','')[:90]); words(D[str(i)][0])
        if G: print(f'\nGOAL, middle of {len(G)} cards (lower - upper quarter):'); [print(f'  {NAME[k]:34}{np.median(q):.2f}  ({np.percentile(q,25):.2f} - {np.percentile(q,75):.2f})') for k,_ in ROW for q in [[g[k] for g in G]]]
    elif a[0] in('compare','goal'):
        n=compare(a[1],a[2],a[3]); sys.exit(a[0]=='goal' and n>3)
