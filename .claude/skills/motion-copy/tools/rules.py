"""THE LAWS OF THE STYLE, checked by machine. The words stand in RULES.md, the limits in library/rules.json; no limit is a guess, all come from the measured cards of the studied films.
rules.py learn                 limits from library/cards (after every new film), and the proof: how many stretches of the studied films keep them
rules.py learned [rN ..]       L-laws: is everything stored of every studied film?
rules.py check FILM_DIR        P-laws from film.json, C-laws and H-laws (tools/hues.py) from one still of every scene; writes FILM_DIR/laws.json; ends with an error when a law is broken
rules.py picture PIC.jpg ..     C6, C7, C8, H5 of single 1280 x 720 pictures without writing (MUTE=1 tools/preview.sh), beside the limits; seconds, for drawers
rules.py look FILM_DIR         puts one picture of every scene, named by the scene, in FILM_DIR/eyes for the eye-keeper (after check)
rules.py eyes FILM_DIR ANSWERS.txt   E-laws: stores the lines of the eye-keeper; a scene falls with a no in E1 or two other no
rules.py strips FILM_DIR DRAFT.mp4 [scene ..]   twelve frames of every scene (six .12 s apart, six over the rest) in FILM_DIR/bodies for the body-keeper
rules.py bodies FILM_DIR ANSWERS.txt  B-laws: stores the lines of the body-keeper; one no refuses the scene
rules.py seen FILM_DIR DRAFT.mp4 [scene ..]     six frames of every scene without captions, numbered, in FILM_DIR/told for the stranger; the spoken lines lie in FILM_DIR/told_lines.txt and are given only after part 1
rules.py told FILM_DIR ANSWERS.txt    U-laws: stores part 2 of the stranger; a scene is refused by a no in U4 or by two other no
rules.py measure_eyes KEY.json ANSWERS.txt   how well the keeper tells studied pictures from ours (test of the agent)
rules.py judge FILM_DIR LIKENESS "main fault"   writes down what the blind judge gave (J-law)
rules.py user FILM_DIR "words of the user"      the user wants the film although a J-law is not met; only after they said so
An exception for one scene: "law":{"C2":"reason"} in the scene. film.py render (not --draft) refuses a film whose laws are not kept."""
import sys,json,os,glob,hashlib,subprocess as sp,colorsys,numpy as np
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,S+'/tools'); G=S+'/library/rules.json'; W=np.array([.299,.587,.114]); GOAL=65
LAW=dict(pure=('C1','one ruling hue','mean','take a ladder: grade.py fit FILM SCENE rN I'),clash=('C2','share of the clashing colour','mean','one small spot on the subject, no more; or none at all: grade.py --keep='),
 col=('C3','strength of colour 0-100','med','colours are washed out: no grey, no white haze, no cream over everything; choose a pure ladder'),grey=('C4','share of grey','mean','tint greys and whites with the ruling hue'),
 light=('C5','lightness 0-100','med','too light: dark field, light only from the source; too dark: let the source reach the subject'),mid=('C6','middle forms','med','too many things of equal weight: join them, let some sink into the ruling hue'),small=('C7','small forms','med','too much small stuff: cluster it in one place, leave the rest calm'),
 rims=('C8','light rims','med','a rim only on the subject and only on the side of the light'))
rgb=lambda h:np.array([int(h[k:k+2],16) for k in(1,3,5)])/255
far=lambda x,y:abs((x-y+180)%360-180)
def feat(c):
    p=[(rgb(h),s) for h,s in c['palette']]; H=[(colorsys.rgb_to_hsv(*x),x,s) for x,s in p]; z=sum(s*h[1]*h[2]*np.exp(2j*np.pi*h[0]) for h,x,s in H); n=sum(s*h[1]*h[2] for h,x,s in H); hue=float(np.degrees(np.angle(z))%360)
    return dict(hue=hue,pure=float(abs(z)/max(1e-6,n)),clash=sum(s for h,x,s in H if max(x)-min(x)>.25 and far(h[0]*360,hue)>60),col=100*n/max(.01,sum(s*h[2] for h,x,s in H)),grey=sum(s for h,x,s in H if h[1]<.25 and h[2]>.25),light=c['light'],mid=c['forms'][1],small=c['forms'][2],rims=c['rims'])
val=lambda L,k:float((np.mean if LAW[k][2]=='mean' else np.median)([x[k] for x in L]))
def studied():
    R={}
    for f in sorted(glob.glob(S+'/library/cards/r*.json')): R[os.path.basename(f)[:-5]]=[feat(cs[0]) for i,cs in sorted(json.load(open(f))['shots'].items(),key=lambda x:int(x[0]))]
    return R
def change(L): return float(np.mean([far(a['hue'],b['hue'])>25 or abs(a['light']-b['light'])>10 for a,b in zip(L,L[1:])])) if len(L)>1 else 1.
def broken(L,T): return [k for k in LAW if not T[k][0]<=val(L,k)<=T[k][1]]+(['change'] if change(L)<T['change'][0] else [])
def learn():
    R=studied(); win=[L[i:i+9] for L in R.values() for i in range(0,max(1,len(L)-8),3)]; T={}
    for k in LAW: v=[val(w,k) for w in win]; T[k]=[round(float(np.percentile(v,10)),2) if k in('pure','col','light') else 0,round(float(np.percentile(v,90)),2) if k not in('pure','col') else 1 if k=='pure' else 100]
    T['change']=[round(float(np.percentile([change(w) for w in win],10)),2),1]; b=[len(broken(w,T)) for w in win]
    T['whole_films']={r:broken(L,T) for r,L in R.items()}; T['allowed']=max(len(x) for x in T['whole_films'].values()); T['windows']=len(win); T['kept']=round(float(np.mean([x<=T['allowed'] for x in b])),2); json.dump(T,open(G,'w'),indent=1); print(json.dumps(T,indent=1))
def learned(q):
    bad=0
    for r in q or [f'r{i}' for i in range(1,len(glob.glob(S+'/library/shots/r*.json'))+1)]:
        E=[]; L=json.load(open(f'{S}/library/shots/{r}.json')); L=L if isinstance(L,list) else L['shots']
        for d,x in (('motion','json'),('cards','json'),('look','json'),('sound','json'),('scripts','md')):
            if not os.path.exists(f'{S}/library/{d}/{r}.{x}'): E.append('L1 nothing stored in library/'+d)
        n=[i for i,s in enumerate(L) if not str(s.get('see','')).strip()]; 
        if n: E.append(f'L2 shots without a note: {n}')
        if os.path.exists(f'{S}/library/cards/{r}.json'):
            c=json.load(open(f'{S}/library/cards/{r}.json'))['shots']; n=[i for i,s in enumerate(L) if str(i) not in c and not {'ad','advert','sponsor','shop'}&set(s.get('tags') or [])]
            if n: E.append(f'L3 shots without a card: {n}')
        C=json.load(open(S+'/library/copied.json'))['films'].get(r,[]); m=len({i for e in C for i in range(e['shots'][0],e['shots'][1]+1)}); bad+=len(E); print(f'{r}: {len(L)} shots, {m} rebuilt beside the original','' if E else '| everything measured is stored'); [print('  ',e) for e in E]
    return bad
HID=__import__('re').compile(r"\b(cells?|virus(?:es)?|proteins?|molecules?|receptors?|bowels?|guts?|intestines?|colon|growths?|polyps?|tumou?rs?|vessels?|nerves?|neurons?|dna|genes?|genomes?|bacteri\w*|hormones?|enzymes?|antibod\w+|atoms?|electrons?|photons?|quantum|neural|algorithms?|marrow|embryos?|magnetic|radiation|خلي[ةه]|خلايا|فيروس\w*|بروتين\w*|جزيئ\w*|أمعاء|عصب\w*|جين\w*|بكتيريا|هرمون\w*|ذر[ةه]|إلكترون\w*)\b",2)
def plan(F,d):
    E=[]; sc=F['scenes']; low=lambda s,k:k in (s.get('law') or {})
    if '/motion-copy/example/' not in os.path.abspath(d)+'/' and not F.get('before_parts'):
        import parts; E+=['P1 '+e for e in parts.gate(d)]
    for s in sc:
        if not s.get('why') and not low(s,'P2'): E.append(f"P2 scene {s['id']}: no why")
        for k,v in (s.get('law') or {}).items():
            if len(str(v))<12: E.append(f"scene {s['id']}: exception {k} without a real reason")
    if '/motion-copy/example/' not in os.path.abspath(d)+'/' and not F.get('before_parts'):
        T={l['id']:l.get('text','') for l in F.get('lines',[])}
        for s in sc:
            if low(s,'U'): continue
            if len(str(s.get('tells','')).split())<4: E.append(f"U5 scene {s['id']}: no `tells`: the one sentence a viewer without sound should be able to say")
            w=HID.findall(' '.join(T.get(i,'') for i in s.get('lines',[]))); h=s.get('hidden') or {}; m=[k for k in('known','way','name') if not str(h.get(k,'')).strip()]
            if w and m: E.append(f"U1 scene {s['id']} speaks of something no eye sees ({w[0]}): `hidden` lacks {', '.join(m)} (known thing first, way into it, everyday name written on it)")
    fw=json.load(open(S+'/library/face_worlds.json')); E+=[f"H7 scene {s['id']}: face \"{s['face']}\" is none of "+' '.join(k for k in fw if k!='_') for s in sc if s.get('face') and s['face'] not in fw]
    t=[s['id'] for s in sc if any(abs(k.get('r',0))>2 for k in s.get('camera') or [])]
    if len(t)>max(2,len(sc)/3): E.append(f'P3 {len(t)} of {len(sc)} scenes are tilted, one in three at most: '+' '.join(t))
    big=lambda s:next((l.get('kind') for l in s['layers'] if l.get('type')=='object'),None)
    E+=[f"P4 scenes {a['id']} and {b['id']}: same main thing twice running" for a,b in zip(sc,sc[1:]) if big(a) and big(a)==big(b) and not low(b,'P4')]
    return E
def job(f):
    import cv2,cards,hues; cv2.setNumThreads(1); I=cv2.imread(f); return f,hues.feat(I)|feat(cards.card(cv2.resize(I,(1280,720) if I.shape[1]>=I.shape[0] else (720,1280),interpolation=cv2.INTER_AREA)))
def answers(f,k='E',n=6):
    import re
    A={}
    for z in open(f):
        m=re.match(r'\W*([\w-]+)\W*\|',z); q=dict(re.findall(rf'({k}[1-{n}])\s*=\s*(yes|no|na)\b',z,re.I))
        if m and len(q)==n: A[m.group(1)]=(q:={k:v.lower() for k,v in q.items()},z.split('|')[-1].strip())
    return A
puzzled=lambda q:q['U4']=='no' or sum(v=='no' for v in q.values())>1
falls=lambda q:q['E1']=='no' or sum(q[k]=='no' for k in('E2','E3','E4','E5','E6'))>1
def times(d): return json.loads(sp.run([sys.executable,S+'/tools/film.py','times',d],capture_output=True,text=True,check=True).stdout.strip().splitlines()[-1])
def strip(video,a,b,out):
    """six frames .12 s apart, six over the rest"""
    import cv2
    c=cv2.VideoCapture(video); fps=c.get(5) or 30; b=min(b,c.get(7)/fps)-.05; n=min(.12,(b-a)/12); ts=[a+.05+i*n for i in range(6)]; ts+=[ts[-1]+(b-ts[-1])*(i+1)/6 for i in range(6)]; P=[]
    for i,t in enumerate(ts):
        c.set(1,round(t*fps)); ok,I=c.read()
        if not ok: sys.exit(f'{video}: no frame at {t:.2f} s')
        h,w=I.shape[:2]; k=640/max(h,w); I=cv2.resize(I,(round(w*k),round(h*k)),interpolation=cv2.INTER_AREA); cv2.putText(I,str(i+1),(8,24),0,.7,(255,255,255),4,16); cv2.putText(I,str(i+1),(8,24),0,.7,(0,0,0),1,16); P.append(I)
    m=6 if P[0].shape[0]>P[0].shape[1] else 4; cv2.imwrite(out,np.vstack([np.hstack(P[i:i+m]) for i in range(0,12,m)]))
def strips(d,v,only):
    import shutil,cv2
    D=d+'/bodies'; shutil.rmtree(D,ignore_errors=True); os.makedirs(D); tm=[s for s in times(d) if not only or s['id'] in only]; n=cv2.VideoCapture(v); T=n.get(7)/(n.get(5) or 30); end=max(s['to'] for s in times(d))
    if abs(T-end)>1: sys.exit(f'{v} has {T:.1f} s, the film {end:.1f} s: render the whole film as a draft first')
    [strip(v,s['from'],s['to'],f"{D}/{s['id']}.jpg") for s in tm]; print(len(tm),'strips in',D)
def seen(d,v,only):
    """for the stranger: numbered, shuffled, captions (lowest sixth) cut off"""
    import shutil,cv2,random
    D=d+'/told'; shutil.rmtree(D,ignore_errors=True); os.makedirs(D); F=json.load(open(d+'/film.json')); T={l['id']:l.get('text','') for l in F.get('lines',[])}; tm=[s for s in times(d) if not only or s['id'] in only]; random.Random(7).shuffle(tm); c=cv2.VideoCapture(v); fps=c.get(5) or 30; O=[]; ln={s['id']:' '.join(T.get(i,'') for i in s.get('lines',[])) for s in F['scenes']}
    if abs(c.get(7)/fps-max(s['to'] for s in times(d)))>1: sys.exit(f'{v} is not as long as the film: render the whole film as a draft first')
    for n,s in enumerate(tm,1):
        R=[]; a,b=s['from'],s['to']
        for i in range(6):
            c.set(1,round((a+.25+(b-a-.5)*i/5)*fps)); ok,I=c.read()
            if not ok: sys.exit(f"no frame in {s['id']}")
            h,w=I.shape[:2]; I=I[:int(h*.83)]; k=(720 if w>h else 420)/w; R.append(cv2.resize(I,None,fx=k,fy=k,interpolation=cv2.INTER_AREA))
        m=3 if w>h else 6; cv2.imwrite(f'{D}/{n:02}.jpg',np.vstack([np.hstack(R[i:i+m]) for i in range(0,6,m)]),[1,88]); O.append((f'{n:02}',s['id'],ln[s['id']]))
    json.dump({n:i for n,i,_ in O},open(d+'/told_key.json','w')); open(d+'/told_lines.txt','w').write('in the order of the film\n'+'\n'.join(f'{n} | {t}' for n,i,t in sorted(O,key=lambda o:list(ln).index(o[1])))+'\n'); print(len(O),'sheets in',D)
def told(d,f):
    F=json.load(open(d+'/film.json')); K=json.load(open(d+'/told_key.json')); A={K.get(k,k):x for k,x in answers(f,'U',4).items()}; L=d+'/laws.json'; J=json.load(open(L)) if os.path.exists(L) else {}; ids=[s['id'] for s in F['scenes']]; miss=[i for i in ids if i not in A]
    if miss: sys.exit(f'no answer for {miss}')
    ex={s['id']:s.get('law') or {} for s in F['scenes']}; bad=[i for i in ids if 'U' not in ex[i] and puzzled(A[i][0])]; [print('NOT UNDERSTOOD',i,' '.join(k for k,v in A[i][0].items() if v=='no'),'|',A[i][1]) for i in bad]
    J['told']=dict(film=stamp(d),fall=bad); json.dump(J,open(L,'w'),ensure_ascii=False,indent=1); print(f'{len(bad)} of {len(ids)} scenes not understood:','PASS' if not bad else 'FAIL'); return not bad
def bodies(d,f):
    F=json.load(open(d+'/film.json')); A=answers(f,'B',7); ids=[s['id'] for s in F['scenes']]; miss=[i for i in ids if i not in A]
    if miss: sys.exit(f'no answer for {miss}')
    ex={s['id']:s.get('law') or {} for s in F['scenes']}; bad=[i for i in ids if any(v=='no' and k not in ex[i] for k,v in A[i][0].items())]; [print('REFUSED',i,' '.join(k for k,v in A[i][0].items() if v=='no'),'|',A[i][1]) for i in bad]
    L=d+'/laws.json'; J=json.load(open(L)) if os.path.exists(L) else {}; J['bodies']=dict(film=stamp(d),fall=bad); json.dump(J,open(L,'w'),ensure_ascii=False,indent=1); print(f'{len(bad)} of {len(ids)} scenes refused:','PASS' if not bad else 'FAIL'); return not bad
def eyes(d,f):
    F=json.load(open(d+'/film.json')); A=answers(f); ids=[s['id'] for s in F['scenes']]; miss=[i for i in ids if i not in A]
    if miss: sys.exit(f'no answer for {miss}')
    ex={s['id']:s.get('law') or {} for s in F['scenes']}; bad=[]
    for i in ids:
        q={k:('na' if k in ex[i] else v) for k,v in A[i][0].items()}
        if falls(q): bad.append(i); print('FALLS',i,' '.join(k for k in q if q[k]=='no'),'|',A[i][1])
    L=d+'/laws.json'; J=json.load(open(L)) if os.path.exists(L) else {}; J['eyes']=dict(film=stamp(d),fall=bad); json.dump(J,open(L,'w'),ensure_ascii=False,indent=1); print(f'{len(bad)} of {len(ids)} scenes fall:','PASS' if not bad else 'FAIL'); return not bad
def measure_eyes(k,f):
    K=json.load(open(k)); K=K.get('key',K); A=answers(f); G={'studied':[A[n][0] for n in K if n in A and K[n][0]!='ours'],'ours':[A[n][0] for n in K if n in A and K[n][0]=='ours']}; print(f"{len(A)} answers for {len(K)} pictures"); print(f"{'':14}{'studied':>9}{'ours':>9}   share of no, na left out")
    for e in('E1','E2','E3','E4','E5','E6'): print(f'{e:14}'+''.join(f"{np.mean([q[e]=='no' for q in L if q[e]!='na'] or [np.nan]):9.2f}" for L in G.values()),'  of',[sum(q[e]!='na' for q in L) for L in G.values()])
    print(f"{'falls':14}"+''.join(f'{np.mean([falls(q) for q in L]):9.2f}' for L in G.values()))
stamp=lambda d:hashlib.sha1(open(d+'/film.json','rb').read()).hexdigest()[:12]
def check(d):
    from multiprocessing import Pool
    F=json.load(open(d+'/film.json')); E=plan(F,d); T=json.load(open(G)); py=sys.executable; tm=json.loads(sp.run([py,S+'/tools/film.py','times',d],capture_output=True,text=True,check=True).stdout.strip().splitlines()[-1])
    [os.remove(f) for f in glob.glob(d+'/.work/s*.jpg')]
    if len(tm)>24: tm=[tm[round(i*(len(tm)-1)/23)] for i in range(24)]
    ts=[round(s['from']+(s['to']-s['from'])*.6,2) for s in tm]; r=sp.run([py,S+'/tools/film.py','still',d,d+'/.laws.jpg']+[str(t) for t in ts],env=dict(os.environ,SHARP='1',MUTE='1'),capture_output=True,text=True)
    if r.returncode: sys.exit('no stills: '+(r.stdout+r.stderr)[-600:])
    os.remove(d+'/.laws.jpg'); fs=[f'{d}/.work/s{t}.jpg' for t in ts]
    with Pool(3) as p: C=dict(p.map(job,fs))
    A=[C[f] for f in fs]; ex={s['id']:s.get('law') or {} for s in F['scenes']}; n=0; out={}; print(f"{'law':5}{'':32}{'ours':>7}  studied")
    for k,(c,name,_,how) in LAW.items():
        L=[x for x,s in zip(A,tm) if c not in ex[s['id']]] or A; v=val(L,k); lo,hi=T[k]; bad=not lo<=v<=hi; n+=bad; out[c]=round(v,2); print(f"{c:5}{name:32}{v:7.2f}  {lo} - {hi}  {'BROKEN' if bad else 'kept'}")
        if bad: w=sorted(zip(A,tm),key=lambda x:x[0][k],reverse=v>hi)[:6]; print('       worst:',' '.join(f"{s['id']}={x[k]:.2f}" for x,s in w),'->',how); 
    v=change(A); bad=v<T['change'][0]; n+=bad; out['C9']=round(v,2); print(f"{'C9':5}{'neighbours differ in hue or light':32}{v:6.2f}  {T['change'][0]} - 1  {'BROKEN' if bad else 'kept'}")
    import hues; m,o=hues.check(A,[s['id'] for s in tm],{s['id']:(s.get('law') or {})|({'H2':'approved face','H4':'approved face'} if s.get('face') else {}) for s in F['scenes']}); out|=o
    import light; print(); lit=F.get('look') in('bright','night') or '/motion-copy/example/' in os.path.abspath(d)+'/'; deep=light.show([(f'/{s["id"]}.jpg',light.m(f)) for f,s in zip(fs,tm)]) or lit; deep=(light.variety(fs) or lit) and deep
    if not deep: E.append('H14 not as deep as the studied films (above)')
    [print('BROKEN',e) for e in E]; ok=not E and n<=T['allowed'] and m<=1; J={}
    if os.path.exists(d+'/laws.json'): J={k:v for k,v in json.load(open(d+'/laws.json')).items() if k in('judge','user','eyes','bodies','told')}
    json.dump(dict(film=stamp(d),numbers=out,broken=n+m,plan=E,ok=ok,**J),open(d+'/laws.json','w'),ensure_ascii=False,indent=1); print(f"{n} colour and form laws broken ({T['allowed']} allowed: no studied film breaks more), {m} H-laws broken (1 allowed), {len(E)} plan laws broken:",'PASS' if ok else 'FAIL'); return ok
def gate(d):
    """called by film.py before the last render: list of what is missing"""
    F=json.load(open(d+'/film.json'))
    if '/motion-copy/example/' in os.path.abspath(d)+'/' or F.get('before_parts'): return []
    f=d+'/laws.json'
    if not os.path.exists(f): return ['the laws were never checked: rules.py check FILM']
    J=json.load(open(f)); E=[]
    if J.get('film')!=stamp(d): E.append('film.json was changed after the laws were checked: rules.py check FILM')
    elif not J['ok']: E.append(f"{J['broken']} colour and form laws and {len(J['plan'])} plan laws are broken: rules.py check FILM")
    e=J.get('eyes')
    if not e or e['film']!=stamp(d): E.append('E the eye-keeper has not seen this state of the film: rules.py look, eye-keeper, rules.py eyes')
    elif e['fall']: E.append('E scenes the eye-keeper refused: '+' '.join(e['fall']))
    e=J.get('bodies')
    if not e or e['film']!=stamp(d): E.append('B the body-keeper has not seen this state of the film: rules.py strips, body-keeper, rules.py bodies')
    elif e['fall']: E.append('B scenes the body-keeper refused: '+' '.join(e['fall']))
    e=J.get('told')
    if not e or e['film']!=stamp(d): E.append('U no stranger has seen this state of the film: rules.py seen, stranger, rules.py told')
    elif e['fall']: E.append('U scenes the stranger did not understand: '+' '.join(e['fall']))
    j=J.get('judge')
    if not j: E.append('J1 no blind judge has seen it: exam.py mix, hand-judge, then rules.py judge')
    elif j['likeness']<GOAL and not J.get('user'): E.append(f"J2 the blind judge gave {j['likeness']}, {GOAL} is the goal ({j['fault']}): repair, or show the user the number and write down their yes with rules.py user")
    return E
if __name__=='__main__':
    a=sys.argv[1:]
    if not a: sys.exit(__doc__)
    if a[0]=='learn': learn()
    elif a[0]=='learned': sys.exit(1 if learned(a[1:]) else 0)
    elif a[0]=='picture':
        from multiprocessing import Pool; T=json.load(open(G)); h=json.load(open(S+'/library/hues.json'))
        with Pool(min(3,len(a)-1)) as p: R=p.map(job,a[1:])
        print(f"{'picture':34} middle forms (<{T['mid'][1]})  small forms (<{T['small'][1]})  rims (<{T['rims'][1]})  hard edges (<.143)  nearly black % (25-60, H12)  middle light % (<30)")
        def dark(f): import cv2; L=cv2.cvtColor(cv2.resize(cv2.imread(f)[20:580,20:1260],(640,289),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2LAB)[...,0]/2.55; return (L<15).mean()*100,((L>=30)&(L<65)).mean()*100
        for f,x in R: b,m=dark(f); print(f"{os.path.basename(f)[:34]:34} {x['mid']:10.0f} {x['small']:20.0f} {x['rims']:16.0f} {x['edge']:16.3f} {b:22.0f} {m:26.0f}")
    elif a[0]=='check': sys.exit(0 if check(a[1].rstrip('/')) else 1)
    elif a[0]=='eyes': sys.exit(0 if eyes(a[1].rstrip('/'),a[2]) else 1)
    elif a[0]=='strips': strips(a[1].rstrip('/'),a[2],a[3:])
    elif a[0]=='seen': seen(a[1].rstrip('/'),a[2],a[3:])
    elif a[0]=='told': sys.exit(0 if told(a[1].rstrip('/'),a[2]) else 1)
    elif a[0]=='bodies': sys.exit(0 if bodies(a[1].rstrip('/'),a[2]) else 1)
    elif a[0]=='measure_eyes': measure_eyes(a[1],a[2])
    elif a[0]=='look':
        import shutil; d=a[1].rstrip('/'); L=d+'/laws.json'
        if not os.path.exists(L) or json.load(open(L)).get('film')!=stamp(d): sys.exit('the film was changed: rules.py check FILM first')
        shutil.rmtree(d+'/eyes',ignore_errors=True); os.makedirs(d+'/eyes'); tm=json.loads(sp.run([sys.executable,S+'/tools/film.py','times',d],capture_output=True,text=True,check=True).stdout.strip().splitlines()[-1]); ts={s['id']:round(s['from']+(s['to']-s['from'])*.6,2) for s in tm}; need=[t for t in ts.values() if not os.path.exists(f'{d}/.work/s{t}.jpg')]
        if need: sp.run([sys.executable,S+'/tools/film.py','still',d,d+'/.e.jpg']+[str(t) for t in need],env=dict(os.environ,SHARP='1',MUTE='1'),check=True,capture_output=True); os.remove(d+'/.e.jpg')
        [shutil.copy(f'{d}/.work/s{t}.jpg',f'{d}/eyes/{i}.jpg') for i,t in ts.items()]; print(len(ts),'pictures in',d+'/eyes')
    elif a[0] in('judge','user'):
        f=a[1].rstrip('/')+'/laws.json'; J=json.load(open(f)) if os.path.exists(f) else {}; J[a[0]]=dict(likeness=float(a[2]),fault=a[3]) if a[0]=='judge' else a[2]; J.pop('user',None) if a[0]=='judge' else None; json.dump(J,open(f,'w'),ensure_ascii=False,indent=1); print('written')
