#!/usr/bin/env python3
"""Store of pieces: every drawn thing that stands beside its studied shot. New subjects are put together from it, never drawn from an empty page.
parts.py find WORD [WORD ..]   pieces and studied shots for a thing, a movement or a colour (each word alone counts; best first)
parts.py show NAME             file, properties, studied shots, mark, what is still wrong
parts.py add NAME FILM SHOT[,SHOT] "what it is" "words" MARK "what is still wrong"   MARK good | weak | no
parts.py gather                read the engine and library/copied.json again: new pieces and their shots come in by themselves
parts.py check FILM_FOLDER     THE GATE: every scene names its studied shot ("from") and is drawn from pieces; exit 1 if not
parts.py missing               which kinds of things have no good piece: the list of films to ask for
State: library/parts.json"""
import json,os,re,sys,glob
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F=H+'/library/parts.json'; T=H+'/engine/src/things/'
S=json.load(open(F)) if os.path.exists(F) else {'about':'name -> file, what, words, from (studied shots), mark (good weak no new), fault. Kinds of whole scenes are pieces too (kind: true).','parts':{}}
Q=S['parts']; _s={}
def shots(f):
    if f not in _s: _s[f]=json.load(open(f'{H}/library/shots/{f}.json'))['shots'] if os.path.exists(f'{H}/library/shots/{f}.json') else []
    return _s[f]
def objects(L):
    o=[]
    for q in L: o+=([q['kind']] if q.get('type')=='object' else [])+objects(q.get('layers',[]))
    return o
def bodies():
    """kind -> (file, text of its drawing), piece -> (file, text)"""
    K,N={},{}
    for p in sorted(glob.glob(T+'*.tsx')):
        s=open(p).read(); b=os.path.basename(p); m=list(re.finditer(r'^ (?:/\*\*.*?\*/\s*)?([a-z]\w*):\(',s,re.M|re.S))
        for x,y in zip(m,m[1:]+[None]): K[x[1]]=(b,s[x.start():y.start() if y else len(s)])
        c=list(re.finditer(r'^(?:/\*\*(.*?)\*/\n)?(?:export )?const ([A-Z]\w+)\s*(?::any)?=\s*\(([^\n]*)',s,re.M))
        for x,y in zip(c,c[1:]+[None]): N.setdefault(x[2],(b,s[x.start():y.start() if y else len(s)],(x[1] or '').strip(),(re.match(r'\{([^}]*)\}',x[3]) or [0,''])[1]))
    return K,N
def scenes(d):
    p=d+'/film.json'; return json.load(open(p))['scenes'] if os.path.exists(p) else []
def copied():
    C=json.load(open(H+'/library/copied.json'))['films']; o={}; c={}
    for f in C:
        for e in C[f]:
            d,i=e['scene'].split('/'); c.setdefault(d,{s['id']:s for s in scenes(H+'/example/'+d)})
            for k in objects(c[d][i]['layers']): o.setdefault(k,[]).append([f,e['shots'][0]])
    return o
def gather():
    K,N=bodies(); C=copied(); new=0
    for k,v in C.items():
        if k not in Q: new+=1; Q[k]=dict(file=K.get(k,('?',))[0],what='',words='',mark='new',fault='',kind=True)
        Q[k]['from']=v
    for n,(f,_,doc,prop) in N.items():
        src=[]
        for k,(g,t) in K.items():
            if g==f and re.search(rf'<{n}[ />]',t): src+=[x for x in C.get(k,[]) if x not in src]
        if not src and n not in Q: continue
        if n not in Q: new+=1; Q[n]=dict(file=f,what=doc[:200],words='',mark='new',fault='')
        Q[n]['props']=prop[:160]
        if src and Q[n]['file']==f: Q[n]['from']=src[:12]
    save(); print(len(Q),'pieces,',new,'new')
def save(): json.dump(S,open(F,'w'),ensure_ascii=False,indent=0)
def line(n,q): return f"{n:12} {q['mark']:5} {q['file']:14} {q['what'] or (shots(q['from'][0][0])[q['from'][0][1]].get('see','') if q.get('from') else '')}"[:230]
def find(W):
    W=[w.lower().rstrip('s') for w in W]; R=[]
    for n,q in Q.items():
        own=' '.join([n,q['what'],q['words']]).lower(); see=' '.join(str(shots(f)[i].get('see',''))+' '+str(shots(f)[i].get('move','')) for f,i in q.get('from',[])).lower()
        p=sum(3*(w in own)+(w in see) for w in W)*{'good':1.5,'weak':1,'new':1,'no':.3}[q['mark']]
        if p: R.append((p,line(n,q)))
    print('PIECES'); [print(' ',t) for _,t in sorted(R,key=lambda x:-x[0])[:12]]
    R=[]
    for p in sorted(glob.glob(H+'/library/shots/*.json')):
        f=os.path.basename(p)[:-5]
        for i,x in enumerate(shots(f)):
            t=(str(x.get('see',''))+' '+str(x.get('move',''))).lower(); n=sum(w in t for w in W)
            if n: R.append((n,f"{f} {i} at {x['t']} s ({x['d']} s): {x.get('see','')}"[:230]))
    print('STUDIED SHOTS (open the frames of the best three beside the drawing)'); [print(' ',t) for _,t in sorted(R,key=lambda x:-x[0])[:10]]
def gate(d):
    P=json.load(open(d+'/film.json')); K,N=bodies(); C=copied(); E=[]
    RC=set()
    for r in json.load(open(H+'/library/recipes.json'))['recipes']:
        if r.get('scene') and 'own idea' not in r.get('seen',''):
            a,b=(r['scene'].split('/')+[''])[:2]; RC|={k for s in scenes(f'{H}/example/{a}') if s['id']==b for k in objects(s['layers'])}
    for s in P['scenes']:
        n='scene '+s['id']; fr=s.get('from') or []; fr=[fr] if isinstance(fr,dict) else fr
        if not fr: E.append(f'{n}: no "from": name the studied shot it is drawn after, {{"film":"r7","shot":84}} (parts.py find WORD)')
        for x in fr:
            L=shots(x.get('film','')); i=x.get('shot',-1)
            if not (isinstance(i,int) and 0<=i<len(L)): E.append(f"{n}: there is no studied shot {x.get('film')} {i}")
        for k in dict.fromkeys(objects(s['layers'])):
            if k in C or k in RC: continue
            use=[p for p in N if p in Q and re.search(rf'<{p}[ />]',K.get(k,('',''))[1])]; good=[p for p in use if Q[p]['mark']!='no']
            if not good: E.append(f"{n}: {k} is drawn from nothing in the store ({'only from pieces marked no: '+', '.join(use) if use else 'no piece used'}); build it from pieces, or draw the missing piece beside its shot and put it in with parts.py add")
    return E
KIN=dict(rock='rock stone boulder cliff mountain',ground='ground hill meadow field desert sand',water='sea water river wave lake',cloud='cloud smoke steam mist',fire='fire flame lava explosion blast',light='glow beam sun lamp ray',sky='sky star space night',planet='planet moon globe earth',plant='tree bush leaf grass flower',building='house building tower city street',room='room wall hall corridor lab',screen='screen monitor phone laptop window',machine='machine robot engine rocket car ship boat train',cell='cell virus bacterium blood dna',organ='brain heart lung bone skin organ',person='man woman people person crowd',hand='hand arm fingers',animal='animal bird fish cat dog spider',small='coin box book paper pill bottle',weather='rain snow lightning storm wind',chart='chart bar line map timeline sign')
def missing():
    for k,w in KIN.items():
        W=w.split(); hit=[n for n,q in Q.items() if any(re.search(rf'\b{x}s?\b',(n+' '+q['what']+' '+q['words']).lower()) for x in W)]; g=[n for n in hit if Q[n]['mark']=='good']
        sh=sum(any(re.search(rf'\b{x}s?\b',str(x_.get('see','')).lower()) for x in W) for p in glob.glob(H+'/library/shots/*.json') for x_ in shots(os.path.basename(p)[:-5]))
        print(f"{k:9} {'MISSING' if not hit else 'WEAK' if not g else 'ok':8} good {len(g):2}  all {len(hit):2}  studied shots {sh:3}  {' '.join(g[:6])}")
if __name__=='__main__':
    a=sys.argv[1:] or ['help']
    if a[0]=='find': find(a[1:])
    elif a[0]=='gather': gather()
    elif a[0]=='missing': missing()
    elif a[0]=='show':
        q=Q[a[1]]; print(json.dumps({**q,'from':None},ensure_ascii=False,indent=1)); [print(f,i,shots(f)[i]['t'],'s',shots(f)[i].get('see','')) for f,i in q.get('from',[])]
    elif a[0]=='add':
        _,n,f,i,what,words,mark,*r=a; fr=[[f,int(j)] for j in i.split(',')]; K,N=bodies()
        if n not in N and n not in K: sys.exit('nothing in the engine is called '+n)
        if mark not in('good','weak','no'): sys.exit('mark: good, weak or no')
        two=[os.path.basename(p) for p in glob.glob(T+'*.tsx') if re.search(rf'^(?:export )?const {n}\s*(?::any)?=\s*\(',open(p).read(),re.M)]
        if len(two)>1: sys.exit(f"{n} stands in {' and '.join(two)}: give the new piece its own name")
        for f_,j in fr:
            if j>=len(shots(f_)): sys.exit(f'{f_} has no shot {j}')
        o=Q.get(n,{}); Q[n]=dict(file=(N.get(n) or K[n])[0],what=what,words=words,mark=mark,fault=r[0] if r else '',**({'kind':True} if n in K and n not in N else {'props':N[n][3][:160]})); Q[n]['from']=fr+[x for x in o.get('from',[]) if x not in fr]; save(); print('kept',line(n,Q[n]))
    elif a[0]=='check':
        E=gate(a[1]); print('\n'.join(E+['FAIL' if E else 'PASS'])); sys.exit(bool(E))
    else: print(__doc__)
