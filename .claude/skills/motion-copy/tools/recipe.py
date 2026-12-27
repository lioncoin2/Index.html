"""Scene recipes: from what a sentence must do to a scene that can be copied. Data: library/recipes.json.
recipe.py find WORD [WORD ...]       jobs (hook number cause ...), worlds or words; finished scenes first
recipe.py show ID                    everything about one
recipe.py take ID FILM_FOLDER NEW_ID copies the finished scene with its rigs and picture entries to the end of film.json (then change subject, colours, names, words, times)
recipe.py plan FILM_FOLDER           which recipes the film uses ("recipe":"id" on a scene) and what is one-sided"""
import sys,os,json,re
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D=json.load(open(S+'/library/recipes.json')); R={r['id']:r for r in D['recipes']}; A=sys.argv[1:]
def short(r): return f"{r['id']:22} {'COPY ' if 'scene' in r else 'build'} {'/'.join(r['job']):34} {'/'.join(r['world']):18} {r['sec'][0]}-{r['sec'][1]} s  {r['shows']}"
def src(r):
    f,i=r['scene'].split('/'); P=json.load(open(f'{S}/example/{f}/film.json')); return P,next(s for s in P['scenes'] if s['id']==i)
def pick(o,k):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k: yield from b if isinstance(b,list) else [b]
            else: yield from pick(b,k)
    elif isinstance(o,list):
        for a in o: yield from pick(a,k)
def find(q):
    score=lambda r:sum((3*(w in r['job'])+2*(w in r['world'])+(w in json.dumps(r,ensure_ascii=False))) for w in q); L=[r for r in R.values() if score(r)]
    for r in sorted(L,key=lambda r:(-score(r),'scene' not in r)): print(short(r))
    if not L: print('nothing; jobs are: '+', '.join(f'{k} ({v})' for k,v in D['jobs'].items()))
def take(i,F,new):
    r=R[i]
    if 'scene' not in r: sys.exit(f"{i} is not built yet: {r['build']}")
    P,s=src(r); f=F+'/film.json'; T=json.load(open(f)) if os.path.exists(f) else dict(title=os.path.basename(F),lines=[],pictures={},rigs={},scenes=[])
    if any(x['id']==new for x in T['scenes']): sys.exit(new+' is already there')
    s=json.loads(json.dumps(s)); s.update(id=new,recipe=i,world=s.get('world') or r['world'][0]); T['scenes'].append(s); rigs=set(pick(s,'rig')); T.setdefault('rigs',{}); T.setdefault('pictures',{})
    for g in rigs: T['rigs'].setdefault(g,P['rigs'][g])
    for n in set(pick([s]+[P['rigs'][g] for g in rigs],'img')): T['pictures'].setdefault(n,P['pictures'][n])
    os.makedirs(F,exist_ok=True); json.dump(T,open(f,'w'),ensure_ascii=False,indent=1); print(f"{new} added to {f}. Beats: {r['beats']}\nChange: {r['swap']}. Then the words, the names, the lines ('lines' instead of 'sec').")
def plan(F):
    P=json.load(open(F+'/film.json')); u=[(s['id'],s.get('recipe'),s.get('world')) for s in P['scenes']]; bad=0
    for a,b,c in u: print(f"{a:6} {b or 'NO RECIPE':22} {c or 'NO WORLD':12} {'/'.join(R[b]['job']) if b in R else ''}"); bad+=(b not in R)+(c is None)
    for x,y in zip(u,u[1:]):
        if x[1] and x[1]==y[1] and x[1]!='three-equal-scenes': print(f'look at {x[0]}, {y[0]}: same recipe twice in a row')
        if x[2] and x[2]==y[2]: print(f'look at {x[0]}, {y[0]}: same colour world; fine if the place is the same')
    print('PASS' if not bad else f'{bad} missing: every scene names its recipe and its world'); sys.exit(1 if bad else 0)
if not A: print(__doc__)
elif A[0]=='find': find(A[1:])
elif A[0]=='show': print(json.dumps(R[A[1]],ensure_ascii=False,indent=1))
elif A[0]=='take': take(*A[1:4])
elif A[0]=='plan': plan(A[1])
