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
    K,N,later={},{},{}
    for p in sorted(glob.glob(T+'*.tsx')):
        s=open(p).read(); b=os.path.basename(p); m=list(re.finditer(r'^ (?:/\*\*.*?\*/\s*)?([a-z]\w*):\(',s,re.M|re.S))
        for x,y in zip(m,m[1:]+[None]): K[x[1]]=(b,s[x.start():y.start() if y else len(s)])
        for x in m:   # a kind may only call its drawing: rust({l,t,id}) -> read that function too
            g=re.match(r'[^\n]*?=>\s*([a-z]\w*)\(\{',s[x.start():]); h=g and re.search(rf'^const {g[1]}\s*=.*?(?=^(?:export )?const |^export default|\Z)',s,re.M|re.S)
            if h: K[x[1]]=(b,K[x[1]][1]+h[0])
        for x in re.finditer(r'^(?:export )?const [a-z]\w*:any=\{(.*)\};?$',s,re.M):   # all kinds in one line: {h_crib:crib, h_turn:({l,t,id}:any)=>turn({l,t,id})}
            for k,a in re.findall(r'(\w+):(?:\([^)]*\)=>)?([a-z]\w*)(?=[(,}]|$)',x[1]):   # const all:any={..}; counts the same
                h=re.search(rf'^const {a}\s*(?::any)?=.*?(?=^(?:export )?const |^export default|\Z)',s,re.M|re.S)
                if h and k not in K: K[k]=(b,h[0])
        for k,a in re.findall(r"(\w+):W\((.*?\]\])\)(?=[,}])",s):   # a kind that plays another one and cuts into near shots: n7_town:W(three1,'n5_town',(l,D,c)=>[[from,to,boy]])
            h=[re.search(rf'^const {n}\s*(?::any)?=.*?(?=^(?:export )?const |\Z)',s,re.M|re.S) for n in dict.fromkeys(re.findall(r',([a-z]\w+)(?=[\],])',a))]
            K[k]=(b,''.join(x[0] for x in h if x))
        for x in re.finditer(r"^ .*\bbridge\(.*$|^ n\d+_\w+:W\(.*$",s,re.M):   # a scene that changes into the next one: n8_kings:bridge(W(three1,'n5_kings',..),in,out), n8_table:bridge(Pt.n7_table,..): read the played scene and the near shots
            for q in re.finditer(r"(\w+):(?=(?:bridge|W)\()(.*?)(?=,? \w+:(?:bridge|W)\(|$)",x[0]):
                h=[re.search(rf'^const {n}\s*(?::any)?=.*?(?=^(?:export )?const |\Z)',s,re.M|re.S) for n in dict.fromkeys(re.findall(r'(?:,|\bbridge\()([a-z]\w+)(?=[\],])',q[2]))]
                later[q[1]]=(b,''.join(z[0] for z in h if z),re.findall(r"\b(n\d+_\w+)",q[2]))
        m=list(re.finditer(r'^(?:K\.|const )?([a-z]\w*)(?::any)?\s*[:=]\s*\(\{l[,}]',s,re.M))   # K.name=({l,t,id})=>  const name=({l,..})=>  name:({l,..})=>
        for x in m:
            if re.search(rf'\b(?!{x[1]}\b)\w+:(?:\([^)]*\)=>)?{x[1]}\b',s) or re.search(rf'=><?{x[1]}\b',s): continue   # only the inside of a kind with another name
            h=re.compile(r'^(?:K\.|/\*|(?:export )?const |[a-z]\w*:\(\{)',re.M).search(s,x.end()); K.setdefault(x[1],(b,s[x.start():h.start() if h else len(s)]))
        c=list(re.finditer(r'^(?:/\*\*(.*?)\*/\n)?(?:export )?const ([A-Z]\w+)\s*(?::any)?=\s*\(([^\n]*)',s,re.M))
        for x,y in zip(c,c[1:]+[None]):
            v=(b,s[x.start():y.start() if y else len(s)],(x[1] or '').strip(),(re.match(r'\{([^}]*)\}',x[3]) or [0,''])[1])
            n=x[2] if x[2] not in N else f'{x[2]}@{b[:-4]}'   # the same name in a second file: Plate@learn9, imported from that file
            if n==x[2] or re.match(r'(?:/\*\*.*?\*/\n)?export ',x[0],re.S): N.setdefault(n,v)
        for x in re.finditer(r'^export const \w+:any=\{.*?\};?$',s,re.M|re.S):   # any other spelling in the list of kinds: an_hens:(p)=><Hens {...p}/>, an_wash:WASH, an_square:(q)=>square(q)
            for k,a in re.findall(r'(?:^|[{,\n])\s*([a-z]+_\w+):((?:\([^)]*\)=>)?(?:<Full>\{)?<?\w+)',x[0]):
                a=re.search(r'\w+$',a)[0]
                if '<' in K.get(k,('',''))[1]: continue
                h=re.search(rf'^(?:export )?const {a}\s*(?::any)?=.*?(?=^(?:export )?const |^export default|\Z)',s,re.M|re.S)
                if h: K[k]=(b,h[0])
    for k,(b,x,v) in later.items(): K[k]=(b,x+''.join(K[z][1] for z in v if z in K))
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
def named():
    """kind -> studied shots its scene names in "from", over all example films"""
    o={}
    for p in glob.glob(H+'/example/*/film.json'):
        for c in scenes(os.path.dirname(p)):
            fr=c.get('from') or []; fr=[fr] if isinstance(fr,dict) else fr
            for k in objects(c.get('layers',[])): o.setdefault(k,[]).extend([x['film'],x['shot']] for x in fr if 'shot' in x and [x['film'],x['shot']] not in o.get(k,[]))
    return o
def gather():
    """copied shots first; else the shots the scene names; exported pieces come in even without a shot, so that find shows them"""
    K,N=bodies(); C=copied(); M=named(); new=0; REG=open(T+'../objects.tsx').read()
    out={x[1] for p in glob.glob(T+'*.tsx') for x in re.finditer(r'^export const ([A-Z]\w+)',open(p).read(),re.M)}
    for k in dict.fromkeys(list(C)+list(M)+list(K)):
        if k not in C and k not in M and os.path.splitext(K[k][0])[0] not in REG: continue   # not registered yet
        if k not in Q: new+=1; Q[k]=dict(file=K.get(k,('?',))[0],what='',words='',mark='new',fault='',kind=True)
        if Q[k]['file']=='?' and k in K: Q[k]['file']=K[k][0]
        v=C.get(k) or M.get(k)
        if v: Q[k]['from']=v
    for n,(f,_,doc,prop) in N.items():
        src=[]
        if os.path.splitext(f)[0] not in REG and n not in Q: continue
        for k,(g,t) in K.items():
            if re.search(rf'<{n.split("@")[0]}[ />]',t) and (g==f or not src and '@' not in n): src+=[x for x in (C.get(k) or M.get(k) or []) if x not in src]
        if not src and n not in Q and n.split('@')[0] not in out: continue
        if n not in Q: new+=1; Q[n]=dict(file=f,what=doc[:200],words='',mark='new',fault='')
        if doc and not Q[n]['what']: Q[n]['what']=doc[:200]
        Q[n]['props']=prop[:160]
        if src and Q[n]['file']==f: Q[n]['from']=src[:12]
    for k,(g,t) in K.items():   # which pieces stand in a whole picture: so that `find octopus` also brings the scenes with one
        if k in Q and Q[k].get('kind'):
            u=[f'{n}@{g[:-4]}' if f'{n}@{g[:-4]}' in Q else n for n in dict.fromkeys(re.findall(r'<([A-Z]\w+)[ />]',t))]
            Q[k]['uses']=[n for n in u if n in Q][:14]
    say={}   # words for pieces that have none: their row in the catalogue, else what their scene tells
    for p in glob.glob(H+'/example/*/film.json'):
        for c in scenes(os.path.dirname(p)):
            for k in objects(c.get('layers',[])): say.setdefault(k,str(c.get('tells') or c.get('why') or ''))
    for x in re.finditer(r'^\| (.+?) \| (.+?) \|',open(H+'/lookup/OBJECTS.md').read(),re.M):
        for k in re.findall(r'\w+',x[1]): say[k]=x[2]
    for n,q in Q.items():
        if not q['what'] and say.get(n): q['what']=say[n].strip()[:160]
    save(); print(len(Q),'pieces,',new,'new,',sum(not(q['what'] or q['words']) for q in Q.values()),'without a word on them')
def save(): json.dump(S,open(F,'w'),ensure_ascii=False,indent=0)
def line(n,q): return f"{n:12} {q['mark']:5} {q['file']:14} {q['what'] or q['words'] or (shots(q['from'][0][0])[q['from'][0][1]].get('see','') if q.get('from') else '')}"[:230]
def find(W):
    W=[w.lower().rstrip('s') for w in W]; R=[]
    for n,q in Q.items():
        own=' '.join([n,q['what'],q['words']]).lower(); see=' '.join(str(shots(f)[i].get('see',''))+' '+str(shots(f)[i].get('move','')) for f,i in q.get('from',[])).lower()
        p=sum(3*bool(re.search(r'\b'+re.escape(w),own))+(w in own)+(w in see) for w in W)*{'good':1.5,'weak':1,'new':1,'no':.3}[q['mark']]
        if p: R.append((p,line(n,q)))
    print('PIECES'); [print(' ',t) for _,t in sorted(R,key=lambda x:-x[0])[:18]]
    R=[]
    for p in sorted(glob.glob(H+'/library/shots/*.json')):
        f=os.path.basename(p)[:-5]
        for i,x in enumerate(shots(f)):
            t=(str(x.get('see',''))+' '+str(x.get('move',''))).lower(); n=sum(w in t for w in W)
            if n: R.append((n,f"{f} {i} at {x['t']} s ({x['d']} s): {x.get('see','')}"[:230]))
    print('STUDIED SHOTS (open the frames of the best three beside the drawing)'); [print(' ',t) for _,t in sorted(R,key=lambda x:-x[0])[:10]]
def inner(b):
    """a kind that keeps each shot in a function of its own, t<c?mirror(t):doors(t): the text of those functions of the same file"""
    if not b: return ''
    s=open(T+b[0]).read(); o=''
    for a in dict.fromkeys(re.findall(r'\b([a-z]\w*)\(t,',b[1])):
        h=re.search(rf'^const {a}\s*(?::any)?=.*?(?=^(?:export )?const |^export default|\Z)',s,re.M|re.S); o+=h[0] if h else ''
    return o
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
            use=[p for p in N if p in Q and re.search(rf'<{p}[ />]',K.get(k,('',''))[1]+inner(K.get(k)))]; good=[p for p in use if Q[p]['mark']!='no']
            if not good: E.append(f"{n}: {k} is drawn from nothing in the store ({'only from pieces marked no: '+', '.join(use) if use else 'no piece used'}); build it from pieces, or draw the missing piece beside its shot and put it in with parts.py add")
    return E
def missing():
    """library/needs.json: named by hand, never guessed from a word"""
    K,_=bodies(); D=json.load(open(H+'/library/needs.json'))['groups']; ok=weak=none=own=0; bad=[]
    for g,G in D.items():
        W=[];M=[];O=[]
        for k,v in G.items():
            for n in v:
                if n!='~' and n.strip('!') not in Q and n.strip('!') not in K: bad.append(f'{k}: {n}')
            if not v: none+=1; M.append(k)
            elif v==['~']: own+=1; O.append(k)
            elif all(n.endswith('!') or Q.get(n,{}).get('mark')=='weak' for n in v): weak+=1; W.append(k)
            else: ok+=1
        print(f"{g}: {len(G)-len(M)-len(W)-len(O)} of {len(G)} covered\n   ASK FOR A VIDEO {', '.join(M) or '-'}\n   DRAW OURSELVES {', '.join(O) or '-'}\n   WEAK {', '.join(W) or '-'}")
    print(f'all: {ok} covered, {weak} weak, {own} to draw ourselves, {none} to ask for'); 
    if bad: sys.exit('unknown pieces: '+' | '.join(bad))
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
