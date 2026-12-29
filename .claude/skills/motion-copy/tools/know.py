#!/usr/bin/env python3
"""The one door to everything the skill knows, so that nobody reads whole files.
know.py pack ROLE              the brief of an agent + exactly the pages it needs (ROLE = a file of agents/, or director)
know.py pages ROLE             the pages alone (an agent started by its own type already has its brief)
know.py find WORD .. [in moves|things|lessons|look|hand|laws|script|exams]   single rows and lines, best first, at most 14; without `in` also scenes to copy and pieces to draw with
know.py names things|moves     only the names, to see what there is
know.py size                   what every pack costs in tokens
know.py note lesson FILM "..." | note exam "| row |"   put something learned in its place
know.py check                  THE GATE of order: every page in its folder, no dead link, every pack under the budget, every drawn kind registered, and links(): recipe, scene, world, drawing, copied shot and piece all have their other end"""
import glob,os,re,sys,json,subprocess
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BUDGET=11000; TOK=3.8
C=dict(moves=['lookup/MOVES.md'],things=['lookup/OBJECTS.md'],lessons=['lookup/LESSONS.md'],look=['lookup/LOOK.md','guide/ORIGINALS.md'],hand=['guide/HAND.md'],laws=['RULES.md'],script=['guide/SCRIPT.md'],exams=['history/EXAMS.md'])
rd=lambda p:open(S+'/'+p).read()
def part(ref):
    """FILE or FILE#Heading,Heading (beginning of the heading); keeps the first lines of the file"""
    f,_,h=ref.partition('#'); s=rd(f)
    if not h: return s
    P=re.split(r'(?m)^(?=## )',s); o=[P[0]]
    for k in h.split(','):
        q=[x for x in P[1:] if x[3:].startswith(k)]
        if not q: raise SystemExit(f'pack: no heading "{k}" in {f}')
        o+=q
    return ''.join(o)
packs=lambda:json.loads(rd('agents/packs.json'))
def pack(r,brief=True):
    K=packs()
    if r not in K: raise SystemExit(f'no pack "{r}"; there are: '+' '.join(k for k in K if k!='_'))
    o=[] if r=='director' or not brief else [f'<!-- agents/{r}.md -->\n'+rd(f'agents/{r}.md').split('---',2)[-1].strip()]
    o+=[f'<!-- {x} -->\n'+(names(x[6:]) if x.startswith('names:') else part(x).strip()) for x in K[r]]
    if r in ('hand-judge','stranger'): return '\n\n'.join(o)+'\n'   # blind: nothing else
    return '\n\n'.join(o)+'\n\nThis is all you need to read. More: tools/know.py find WORD .. [in moves|things|lessons|look|hand|laws|script].\n'
def units(p):
    h=''
    for q in rd(p).split('\n'):
        if q.startswith('#'): h=q.strip('# ')[:40]
        elif len(q)>900 and q.count(' · ')>4:   # a long list of drawings: every one is a row of its own
            for x in q.split(' · '): yield h,x.split(' stage 720x1280): ')[-1].split('`): ')[-1].strip()
        elif len(q)>25 and not re.match(r'\|[-| ]+$',q): yield h,q.strip()
def names(w):
    if w=='things': return 'Things the engine draws (row: know.py find NAME in things): '+' '.join(dict.fromkeys(k for m in re.findall(r'(?m)^\| (\*\*[^|]*)',rd('lookup/OBJECTS.md')) for k in re.findall(r'\*\*([^*]+)\*\*',m)))
    return 'Movements known (row: know.py find WORD in moves): '+' · '.join(dict.fromkeys(re.sub(r'\s*\([MG][^)]*\)','',m).strip()[:45] for m in re.findall(r'(?m)^\| ([^|]{4,})\|',rd('lookup/MOVES.md'))))
def find(a):
    F=[p for k,v in C.items() if k!='exams' for p in v]
    if 'in' in a and a.index('in')==len(a)-2 and a[-1] in C: F=C[a[-1]]; a=a[:-2]
    W=[w.lower() for w in a]; R=[]
    for p in F:
        for h,q in units(p):
            l=q.lower(); n=sum(w in l for w in W)
            if n: R.append((-n,-sum(bool(re.search(r'\b'+re.escape(w)+r'\b',l[:60])) for w in W),len(q),p,h,q))
    for n,_,_,p,h,q in sorted(R)[:14]: print(f'{os.path.basename(p)[:-3]} / {h}: {q[:420]}'+(' ...' if len(q)>420 else ''))
    T=[]
    if F==[p for k,v in C.items() if k!='exams' for p in v]:   # everything asked: scenes and pieces too
        run=lambda t:subprocess.run([sys.executable,f'{S}/tools/{t}.py','find',*a],stdout=subprocess.PIPE,text=True).stdout.split('\n')
        x=[l[:190] for l in run('recipe') if l.strip() and not l.startswith(('nothing','...'))][:7]; b=run('parts'); y=[l[:170] for l in b[1:b.index(next(l for l in b if l.startswith('STUDIED')))]][:7]
        if x: print('SCENES to copy (recipe.py show|take ID)'); [print('  '+l) for l in x]
        if y: print('PIECES to draw with (parts.py show NAME)'); [print(l) for l in y]
        T=x+y
    print(f'({len(R)} rows'+(f', {len(T)} scenes and pieces' if T else '')+')'+('' if R or T else ' other words? also tools/shots.py find'))
def kinds():
    K={}
    for f in glob.glob(S+'/engine/src/things/*.tsx')+[S+'/engine/src/objects.tsx']:
        for m in re.finditer(r'(?m)^ {0,2}([a-zA-Z_]\w*):\s*\(\{[^)]*\)\s*=>',open(f).read()): K[m[1]]=os.path.basename(f)
        for m in re.finditer(r'(?m)^export const \w+Colors:any=\{([^}]*)\}',open(f).read()): K.update({x:os.path.basename(f) for x in re.findall(r'(\w+):',m[1])})
    return K
def links():
    """recipe -> scene, world; scene -> drawing; copied shot -> scene; piece -> file: every end must be there"""
    J=lambda p:json.load(open(S+'/'+p)); E=[]; W=J('library/worlds.json'); W=set(W.get('worlds',W))|{'any'}; R=J('library/recipes.json')['recipes']; ids=[r['id'] for r in R]
    E+=[f'recipe {i} stands twice, one hides the other: rename' for i in sorted({i for i in ids if ids.count(i)>1})]
    O=open(S+'/engine/src/objects.tsx').read(); src=O+''.join(open(p).read() for p in glob.glob(S+'/engine/src/things/*.tsx')); have=set(re.findall(r'(\w+)["\']?\s*[:=]',src))
    X={}
    for p in glob.glob(S+'/example/*/film.json'):
        f=p.split('/')[-2]; d=json.load(open(p)); X[f]={s['id'] for s in d['scenes']}
        def walk(o):
            if isinstance(o,dict):
                if o.get('type')=='object' and isinstance(o.get('kind'),str) and o['kind'] not in have: E.append(f'{f}: no drawing {o["kind"]}')
                for v in o.values(): walk(v)
            elif isinstance(o,list): [walk(v) for v in o]
        walk(d['scenes'])
        E.extend(f'{f}/{s["id"]}: no recipe {s["recipe"]}' for s in d['scenes'] if s.get('recipe') and s['recipe'] not in ids); E.extend(f'{f}/{s["id"]}: no world {s["world"]}' for s in d['scenes'] if s.get('world') and s['world'] not in W)
    there=lambda q:q.split('/')[0] in X and q.split('/')[1] in X[q.split('/')[0]]
    for r in R:
        E+=[f'recipe {r["id"]}: no world {w}' for w in r['world'] if w not in W]
        if 'scene' in r and not there(r['scene']): E.append(f'recipe {r["id"]}: no scene {r["scene"]}')
    for f,L in J('library/copied.json')['films'].items(): E+=[f'copied {f} {e["shots"]}: no scene {e["scene"]}' for e in L if e.get('scene') and '/' in e['scene'] and not there(e['scene'])]
    E+=[f'piece {k}: no file {v["file"]}' for k,v in J('library/parts.json')['parts'].items() if not glob.glob(S+'/engine/src/**/'+v['file'],recursive=True)]
    return E
def check():
    E=[]; md=[os.path.relpath(p,S) for d in ('','agents/','guide/','lookup/','history/') for p in glob.glob(S+'/'+d+'*.md') if not os.path.islink(p)]
    E+=[f'{p} lies loose: guide/ (read), lookup/ (asked) or history/' for p in md if '/' not in p and p not in ('SKILL.md','RULES.md')]
    B={os.path.basename(p) for p in md}|{'NOTES.md','RESEARCH.md','SCRIPT.md','ORDER.md','SOURCES.md','CLAUDE.md','rN.md','ROLE.md'}
    for p in md:
        for m in set(re.findall(r'`([\w/.-]*?([\w-]+\.md))\b',rd(p))):
            if m[1] not in B and not glob.glob(S+'/'+m[0]) : E.append(f'{p}: dead link {m[0]}')
        for m in set(re.findall(r'tools/(\w+\.(?:py|sh))',rd(p))):
            if not os.path.exists(S+'/tools/'+m): E.append(f'{p}: no tool {m}')
    K=packs(); A={os.path.basename(p)[:-3] for p in glob.glob(S+'/agents/*.md')}-{'README'}
    E+=[f'agents/{a}.md has no pack in agents/packs.json' for a in A if a not in K]+[f'pack {k} has no brief' for k in K if k not in A|{'director','_'}]
    for k in K:
        if k!='_' and len(pack(k))/TOK>BUDGET: E.append(f'pack {k}: {len(pack(k))/TOK:.0f} tokens, more than {BUDGET}: shorten a page or give a heading')
    O=rd('lookup/OBJECTS.md'); lost=[f'{k} ({f})' for k,f in kinds().items() if not re.search(r'\b'+k+r'\b',O)]
    if lost: E.append(f'{len(lost)} drawn kinds stand in no list (row in lookup/OBJECTS.md): '+', '.join(sorted(lost)[:40]))
    T={}   # the same kind name in two files: the later one hides the other without a word
    for p in glob.glob(S+'/engine/src/things/*.tsx'):
        for k in set(re.findall(r"(\w+):'#",' '.join(re.findall(r'(?m)^export const \w+Colors:any=\{([^}]*)\}',open(p).read())))): 
            if len(re.findall(rf'\b{k}\b\s*[:=]',open(p).read()))>1: T.setdefault(k,[]).append(os.path.basename(p))
    E+=[f'kind {k} is drawn in two files: {", ".join(v)}; rename one' for k,v in T.items() if len(v)>1]
    E+=links()
    if subprocess.run([sys.executable,S+'/tools/lessons.py','check'],capture_output=True).returncode: E.append('lookup/LESSONS.md is old: tools/lessons.py write')
    print('\n'.join(E) or 'PASS: every page in its place, no dead link, every pack under the budget, every kind registered, every recipe, scene, world and drawing linked'); return bool(E)
if __name__=='__main__':
    a=sys.argv[1:]; c=a[0] if a else ''
    if c in('pack','pages') and len(a)==2: print(pack(a[1],c=='pack'))
    elif c=='find' and a[1:]: find(a[1:])
    elif c=='names' and a[1:]: print(names(a[1]))
    elif c=='size':
        for k in packs():
            if k!='_': print(f'{k:18s} {len(pack(k))/TOK:7.0f} tokens')
    elif c=='note' and a[1]=='exam': open(S+'/history/EXAMS.md','a').write(a[2].rstrip()+'\n'); print('kept in history/EXAMS.md')
    elif c=='note' and a[1]=='lesson':
        p=f'{S}/example/{a[2]}/NOTES.md'; s=open(p).read(); H='## What the comparison taught'
        s=s.replace(H,H+'\n- '+a[3],1) if H in s else s.rstrip()+f'\n\n{H}\n- {a[3]}\n'
        open(p,'w').write(s); subprocess.run([sys.executable,S+'/tools/lessons.py','write'])
    elif c=='check': sys.exit(check())
    else: print(__doc__)
