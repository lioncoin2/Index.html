"""Sounds: find the right one, get it, place it by the event, check it. Three outside tools stand behind this one file (tools/setup.sh sound):
 Earshot  922 sounds of real things, rendered on this machine, free for any use: write its name as the kind, {"kind":"bicycle/freewheel","at":2}
 Openverse  recordings of the web with their licence (only free ones pass; 10 searches a day without a key, answers are kept)
 Real SFX  measures a finished film: moments without a sound, sounds off their moment, sounds nobody can hear
sfx.py find WORDS [--web]                     store, Earshot and with --web also Openverse
sfx.py add KIND openverse:ID | ui:CUE[/PACK] | FILE --source=".." [--from=S --to=S] [--film=FOLDER] [--credit]     cut, level, keep with its source
sfx.py build KIND "words" ["part" "part" ..] [--film=FOLDER]     a sound nobody has, put together from recorded parts and heard by a model
sfx.py hear FILE_OR_NAME "words"              does it sound like these words? (a model listens; people should listen too)
sfx.py fit FILM                               louder where voice and music cover a sound: writes "o" into film.json
sfx.py check FILM [VIDEO] [--ear]             the sound of a film against its picture and the measured rules"""
import sys,os,json,re,glob,subprocess as sp,hashlib,urllib.request,urllib.parse,urllib.error,wave,math
import numpy as np
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); LIB=S+'/library/sfx'; C=os.path.expanduser('~/.cache/motion-copy/sound'); EAR=C+'/venv/bin/python'; REAL=C+'/real-sfx/scripts'; SR=48000
DES=json.load(open(LIB+'/earshot.json')) if os.path.exists(LIB+'/earshot.json') else {}      # name -> [seconds, loop, what it is, what for]
LOUD=-25.0; BED=-36.0        # loudest tenth of a second (rms, dB): single sounds as the middle of the store, beds far under the music
def read(p,a=None,b=None):
    q=sp.run(['ffmpeg','-v','error',*(['-ss',str(a)] if a else []),*(['-to',str(b)] if b else []),'-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True); 
    if not len(q.stdout): raise SystemExit(f'cannot read {p}: {q.stderr.decode()[-200:]}')
    return np.frombuffer(q.stdout,np.float32).astype(float)
def rms(x,w): w=max(1,min(int(w*SR),len(x))); c=np.cumsum(np.r_[0,x**2]); return np.sqrt(np.maximum(0,c[w:]-c[:-w])/w)
def level(x,bed=False):
    """-> sound at the level of the store without silence before and after, second of its hit (first 20 ms within 6 dB of the loudest)"""
    e=rms(x,.02); on=np.flatnonzero(e>e.max()*10**(-46/20)); x=x[max(0,on[0]-int(.004*SR)):on[-1]+int(.03*SR)].copy(); k=min(int(.003*SR),len(x)//4); x[:k]*=np.linspace(0,1,k); k=min(int(.02*SR),len(x)//4); x[-k:]*=np.linspace(1,0,k)
    x*=10**((BED if bed else LOUD)/20)/rms(x,.1).max(); m=np.abs(x).max(); x*=min(1,.8/m); e=rms(x,.02)
    return x,0 if bed else round(float(np.flatnonzero(e>=e.max()*.5)[0]/SR+.01),2)
def save(p,x):
    os.makedirs(os.path.dirname(p),exist_ok=True); sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','96k',p],input=x.astype(np.float32).tobytes(),check=True)
def earshot(name,n=1):
    """-> file, second of the hit, seconds. Rendered once per machine and kept; take n differs a little, as a person never knocks twice the same"""
    if name not in DES: raise SystemExit(f'Earshot has no {name}: tools/sfx.py find WORDS')
    d=C+'/made'; p=f"{d}/{name.replace('/','.')}-{n}"
    if not os.path.exists(p+'.json'):
        if not os.path.exists(EAR): raise SystemExit('Earshot is not installed: tools/setup.sh sound')
        os.makedirs(d,exist_ok=True); q=sp.run([EAR,'-m','earshot','make','--sound',name,'--seed',str(n-1),'-o',p+'.raw.wav'],capture_output=True,text=True)
        if q.returncode: raise SystemExit(q.stderr[-400:])
        x,l=level(read(p+'.raw.wav'),DES[name][1]); save(p+'.wav',x); os.remove(p+'.raw.wav'); json.dump([l,round(len(x)/SR,2)],open(p+'.json','w'))
    return (p+'.wav',*json.load(open(p+'.json')))
def words(t): return [re.sub(r'(ing|es|s|e)$','',w) for w in re.findall(r'[a-z0-9]+',t.lower()) if w not in('a','an','the','of','on','in','and','to','with','for')]
def own(): return json.load(open(LIB+'/sfx.json'))
def ask(url):
    os.makedirs(C+'/web',exist_ok=True); f=C+'/web/'+hashlib.md5(url.encode()).hexdigest()+'.json'
    if os.path.exists(f): return json.load(open(f))
    try: r=json.load(urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'motion-copy-sfx/1.0'}),timeout=30))
    except urllib.error.HTTPError as e:
        if e.code in(401,429): raise SystemExit('Openverse: the free searches of today are used up on this network address (10 a day). Take an Earshot sound or `sfx.py build` now, or search tomorrow.')
        raise SystemExit(f'Openverse answered {e.code}')
    json.dump(r,open(f,'w')); return r
def find(a):
    web='--web' in a; q=' '.join(x for x in a if not x.startswith('--')); W=words(q); t=open(S+'/guide/SOUND.md').read()
    for k,v in own().items():
        row=next((l for l in t.split('\n') if l.startswith('|') and f'`{k}`' in l),''); 
        if set(W)&set(words(k+' '+row)): print(f'store     {k:24} {len(v)} files  {row.split("|")[1].strip() if row else ""}')
    R=[]
    for n,(s,loop,says,uses) in DES.items():
        A,B,D=set(words(n.replace('/',' '))),set(words(says)),set(words(uses)); R.append((sum(3*(w in A)+2*(w in B)+(w in D) for w in W),n,s,loop,says))
    for p,n,s,loop,says in sorted(R,key=lambda r:(-r[0],r[1]))[:12]:
        if p: print(f"earshot   {n:24} {s:5.2f} s {'bed ' if loop else '    '}{says[:110]}")
    if web:
        r=ask('https://api.openverse.org/v1/audio/?'+urllib.parse.urlencode(dict(q=q,license='cc0,pdm,by',page_size=20)))
        for x in r.get('results',[]):
            if x.get('category') not in('music','podcast','audiobook','news','pronunciation'): print(f"openverse {x['id']}  {(x.get('duration') or 0)/1000:6.1f} s  {x['license']:4} {x['title'][:60]} | {x.get('creator') or '?'}")
def opt(a,n,d=None): return next((x.split('=',1)[1] for x in a if x.startswith(f'--{n}=')),d)
def keep(kind,x,row,a):
    """into the store (public, so only what is free) or into the film's own sfx/"""
    film=opt(a,'film'); d=os.path.abspath(film)+'/sfx' if film else LIB; os.makedirs(d,exist_ok=True); J=json.load(open(d+'/sfx.json')) if os.path.exists(d+'/sfx.json') else {}
    x,l=level(x); i=1+max([int(re.search(r'-(\d+)\.',q['f']).group(1)) for q in J.get(kind,[])] or [0]); f=f'{kind}-{i}.mp3'; save(f'{d}/{f}',x); J.setdefault(kind,[]).append(dict(f=f,lead=l,sec=round(len(x)/SR,2)))
    open(d+'/sfx.json','w').write(json.dumps(J,indent=0 if film else None)); s=d+'/SOURCES.md'
    if not os.path.exists(s): open(s,'w').write('| title | maker | page |\n|---|---|---|\n')
    open(s,'a').write(f"| {row[0]} (`{f}`) | {row[1]} | {row[2]} |\n"); print(f'{d}/{f}  {len(x)/SR:.2f} s, hit at {l} s; use {{"kind":"{kind}","at":..}}'); return f'{d}/{f}'
def add(a):
    q=[x for x in a if not x.startswith('--')]; kind,src=q[:2]; fr,to=(float(v) if v else None for v in (opt(a,'from'),opt(a,'to')))
    if not re.fullmatch('[a-z][a-z-]*',kind): raise SystemExit('kind: small letters and - only')
    if src.startswith('openverse:'):
        r=ask(f'https://api.openverse.org/v1/audio/{urllib.parse.quote(src[10:])}/'); lic=r['license']
        if lic not in('cc0','pdm') and not (lic=='by' and '--credit' in a and opt(a,'film')): raise SystemExit(f'licence {lic}: the store takes only cc0 and pdm; "by" goes into one film with --film=.. --credit and its maker must be named with the film')
        os.makedirs(C+'/web',exist_ok=True); f=f"{C}/web/{r['id']}.{r.get('filetype') or 'mp3'}"
        if not os.path.exists(f): open(f,'wb').write(urllib.request.urlopen(urllib.request.Request(r['url'],headers={'User-Agent':'motion-copy-sfx/1.0'}),timeout=60).read())
        row=(r['title'],f"{r.get('creator') or '?'} ({lic} {r.get('license_version') or ''}, read from Openverse)",r['foreign_landing_url'])
    elif src.startswith('ui:'):
        cue,_,pack=src[3:].partition('/'); b=C+'/real-sfx/vendor/node_modules/uisfx/sounds/'+(pack or 'organic'); f=next(iter(sorted(glob.glob(f'{b}/**/{cue}.mp3',recursive=True)+glob.glob(f'{b}/**/{cue}.*',recursive=True))),None)
        if not f: raise SystemExit('no such cue: '+' '.join(sorted({os.path.basename(x)[:-4] for x in glob.glob(b+'/**/*.mp3',recursive=True)})))
        row=(f'{cue}, pack {pack or "organic"}','uisfx, comes with Real SFX (cc0)','https://www.npmjs.com/package/uisfx')
    else:
        f=src; o=opt(a,'source'); 
        if not o: raise SystemExit('say where the file comes from and its licence: --source="maker, licence, page"')
        row=(os.path.basename(f),o,'given by the user')
    keep(kind,read(f,fr,to),row,a)
def build(a):
    q=[x for x in a if not x.startswith('--')]; kind,want,parts=q[0],q[1],q[2:]; f=f'{C}/made/{kind}.build.wav'; os.makedirs(C+'/made',exist_ok=True)
    r=sp.run([EAR,'-m','earshot','build',want,'-o',f,*sum((['--part',p] for p in parts),[])],capture_output=True,text=True); print(r.stdout[-1800:],r.stderr[-300:] if r.returncode else '')
    if r.returncode: sys.exit(1)
    if 'a sketch' in r.stdout and '--force' not in a: raise SystemExit('the listening model does not take it for that thing: name other parts, or keep it anyway with --force')
    keep(kind,read(f),(want,'built with Earshot from recorded parts (free)','https://github.com/Leonxlnx/earshot'),a)
def hear(a):
    f=earshot(a[0])[0] if a[0] in DES else (LIB+'/'+a[0] if os.path.exists(LIB+'/'+a[0]) else a[0]); print(sp.run([EAR,'-m','earshot','match',f,a[1]],capture_output=True,text=True).stdout[:900])
ROLE=dict(whoosh='whoosh',slide='whoosh',swish='whoosh',swipe='whoosh',riser='riser',swell='riser',boom='hit',crash='hit',impact='hit',thump='hit',sub='sub_drop',metal='hit',pop='pop',burst='pop',tick='click',click='click',right='chime',bell='chime',sparkle='chime',shimmer='chime',notify='chime',scan='scifi',glitch='glitch',typing='typing',shutter='camera',crumple='paper',flip='paper',rip='paper',flutter='paper',paper='paper',coin='coin',glass='glass',water='water',rain='ambience',wind='ambience')
def role(k): b=re.split('[/-]',k)[0]; return 'ambience' if k in DES and DES[k][1] else ROLE.get(k,ROLE.get(b,'foley'))
def heard(D):
    """film.py sound -> cues, each with `over`: dB of the effect over voice and music in its best octave during its first .2 s"""
    b=D+'/.work/sound'; sp.run([sys.executable,S+'/tools/film.py','sound',D],check=True,stdout=sp.DEVNULL); J=json.load(open(b+'/cues.json')); fx=read(b+'/fx.wav'); rest=read(b+'/voice.wav')+read(b+'/music.wav')
    def spec(x): X=np.abs(np.fft.rfft(x*np.hanning(len(x))))**2; f=np.fft.rfftfreq(len(x),1/SR); return np.array([X[(f>=l)&(f<2*l)].sum() for l in (60,120,240,480,960,1920,3840,7680)])
    for c in J['cues']:
        g=role(c['kind'])=='ambience'; w=int((.8 if g else .2)*SR); O=[]          # a bed is measured five times along its way and its loudest place counts
        for a in ([.5+k*max(0,c['sec']-1.8)/4 for k in range(5)] if g else [-.03]):
            i=max(0,int((c['t']+a)*SR))
            if i+w<len(fx): O.append(float((10*np.log10((spec(fx[i:i+w])+1e-9)/(spec(rest[i:i+w])+50))).max()))      # 50 = an octave at -55 dB: below that a phone gives nothing
        if O: c['over']=round(max(O),1)
    return J
def fit(a):
    D=os.path.abspath(a[0]); F=json.load(open(D+'/film.json')); T=open(D+'/film.json').read(); ind=re.match(r'\{\n( *)',T); done={}
    for turn in range(3):
        J=heard(D); n=0
        for s in F['scenes']:
            cs=[c for c in J['cues'] if c['scene']==s['id']]
            for q in s.get('sound',[]):
                c=[c for c in cs if c['kind']==q['kind'] and not c.get('used') and abs(c['o']-q.get('o',1))<1e-6]
                if not c: continue
                c=c[0]; c['used']=1
                low,to,top=(-4,-2,3) if role(q['kind'])=='ambience' else (3,3.5,2.5)          # a bed is felt under the music, a hit stands over it
                if c.get('over',9)<low and q.get('o',1)<top: o=min(top,round(q.get('o',1)*10**(min(20,to-c['over'])/20),2)); done[(s['id'],q['kind'],str(q['at']))]=o; q['o']=o; n+=1
        if not n: break
        json.dump(F,open(D+'/film.json','w'),ensure_ascii=False,indent=len(ind.group(1)) if ind else None)
    for k,o in done.items(): print(*k,'o',o)
    print(len(done),'sounds louder')
def check(a):
    q=[x for x in a if not x.startswith('--')]; D=os.path.abspath(q[0]); V=os.path.abspath(q[1]) if len(q)>1 else None; b=D+'/.work/sound'; bad=[]; look=[]
    J=heard(D); Q=[c for c in J['cues'] if role(c['kind'])!='ambience']; end=J['end']; at=lambda t:next((s for s,f,e in J['scenes'] if f<=t<e),'?')
    ev=[]
    for c in Q:
        if not ev or c['t']-ev[-1]>.18: ev.append(c['t'])
    # hits as tools/sound.py counted them in the studied films: sudden rise by 12 dB below 200 Hz or (voice silent) above 4 kHz in the whole mix
    x=read(b+'/mix.wav')[::3]; v=read(b+'/voice.wav')[::3]; sr=SR//3; H=sr//50; N=1024; m=(len(x)-N)//H; g=np.arange(m)[:,None]*H+np.arange(N); W=np.abs(np.fft.rfft(x[g]*np.hanning(N)))**2; fq=np.fft.rfftfreq(N,1/sr); talk=np.sqrt((v[g]**2).mean(1))>.01; R=[]
    for lo,hi in ((30,200),(4000,8000)):
        e=10*np.log10(W[:,(fq>lo)&(fq<hi)].sum(1)+1e-7); d=np.zeros(m)
        for i in range(8,m): d[i]=e[i]-np.median(e[max(0,i-25):i-2])
        R.append(d*(~talk) if lo>999 else d)
    R=np.maximum(*R); H2=[]
    for i in np.argsort(-R):
        if R[i]<12: break
        if all(abs(i-j)>25 for j in H2): H2.append(int(i))
    pm=len(H2)/end*60; print(f'{len(Q)} sounds placed on {len(ev)} moments; measured in the mix {pm:.0f} strong hits a minute (studied: 12-38, explanation 16-25)')
    if not 12<=pm<=38: look.append(f'T {pm:.0f} strong hits a minute')
    for c in J['cues']:
        if role(c['kind'])=='ambience' and c.get('over',9)<-10: bad.append(f"{c['scene']} bed {c['kind']}: nobody hears it ({c['over']:.0f} dB), sfx.py fit")
    K={}; [K.setdefault(c['kind'],[]).append(c) for c in Q]; most=sorted(K.items(),key=lambda k:-len(k[1])); print('kinds:',', '.join(f'{k} {len(v)}' for k,v in most))
    for k,v in most:
        if len(v)>max(4,.15*len(Q)) and k not in('tick','click','typing'): bad.append(f'{k} is used {len(v)} times: it becomes wallpaper; give things their own sound (sfx.py find)')
        if v[0]['file']=='made up': bad.append(f'{k}: no recording, a made-up tone')
    for c in Q:
        if c.get('over',9)<0: bad.append(f"{c['scene']} {c['t']:.1f} s {c['kind']}: nobody hears it, {-c['over']:.0f} dB under voice and music in its best octave (sfx.py fit, or away)")
    if V:
        m=f'{C}/moments/'+hashlib.md5(f'{V}{os.path.getmtime(V)}'.encode()).hexdigest()
        if not os.path.exists(m+'/moments.json'): r=sp.run([sys.executable,REAL+'/find_moments.py',V,'--out',m,'--fine'],capture_output=True,text=True); 
        M=json.load(open(m+'/moments.json'))['moments']; strong=[x for x in M if x['kind']!='settle' and (x['kind']=='cut' or x.get('pct',0)>=.7)]; T=np.array([c['t'] for c in Q] or [-9]); none=[x for x in strong if np.abs(T-x['t']).min()>.2]
        print(f"strong moments of the picture with a sound: {len(strong)-len(none)} of {len(strong)}")
        for x in none: look.append(f"{at(x['t'])} {x['t']:.1f} s: the picture jumps ({x['kind']}, strength {x['strength']}) and nothing sounds; look at {m}/{x['frame']}")
        Tm=np.array([x['t'] for x in M]); lone=[c for c in Q if np.abs(Tm-c['t']).min()>.35]
        for c in lone: look.append(f"{c['scene']} {c['t']:.1f} s {c['kind']}: no strong movement within .35 s; what is seen there?")
        sheet=dict(video=V,duration=end,cues=[dict(t=c['t'],role=role(c['kind']),label=c['kind'],file=c['file'],start=max(0,c['t']-c['lead']),seg=c['sec'],peak_after_db=c['peak']-2,gain_applied_db=0,level_adj_db=0,anchor='arrive') for c in Q]); f=b+'/real.json'; json.dump(sheet,open(f,'w'))
        r=sp.run([sys.executable,REAL+'/critique.py',f,b+'/fx.wav','--moments',m+'/moments.json'],capture_output=True,text=True); open(b+'/real.md','w').write(r.stdout+r.stderr); print('Real SFX:'); print('\n'.join('  '+l[:200] for l in (r.stdout or r.stderr).strip().split('\n')[:24]))
    if '--ear' in a and V: r=sp.run([EAR,'-m','earshot','timeline',b+'/mix.wav'],capture_output=True,text=True); open(b+'/ear.txt','w').write(r.stdout); print('Earshot listened:',b+'/ear.txt')
    for x in look: print('look at',x)
    for x in bad: print('ERROR  ',x)
    print('PASS' if not bad else f'{len(bad)} errors'); sys.exit(bool(bad))
if __name__=='__main__':
    import signal; signal.signal(signal.SIGPIPE,signal.SIG_DFL)
    if len(sys.argv)<3: raise SystemExit(__doc__)
    dict(find=find,add=add,build=build,hear=hear,check=check,fit=fit)[sys.argv[1]](sys.argv[2:])
