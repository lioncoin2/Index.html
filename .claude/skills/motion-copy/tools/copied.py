#!/usr/bin/env python3
"""Which studied shots are copied into the engine, and which are next. Nothing may get lost.
copied.py status | next FILM [N] | add FILM FIRST LAST SCENE "what is still weaker" | check
SCENE = folder/scene in example/, e.g. agents/s09. State: library/copied.json"""
import json,os,sys
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F=H+'/library/copied.json'
C=json.load(open(F)) if os.path.exists(F) else {'about':'Studied shot (index in library/shots/FILM.json) -> scene that copies its movement, layout, light and rhythm with our own things and words. weak = where the copy still falls short.','films':{}}
shots=lambda f:json.load(open(f'{H}/library/shots/{f}.json'))['shots']
def done(f): return {i for e in C['films'].get(f,[]) for i in range(e['shots'][0],e['shots'][1]+1)}
def scenes():
    o={}
    for d in sorted(os.listdir(H+'/example')):
        p=f'{H}/example/{d}/film.json'
        if os.path.exists(p): o.update({f"{d}/{s['id']}":s for s in json.load(open(p))['scenes']})
    return o
a=sys.argv[1:] or ['status']
if a[0]=='add':
    f,i,j,s=a[1],int(a[2]),int(a[3]),a[4]; n=len(shots(f))
    if not 0<=i<=j<n: sys.exit(f'{f} has shots 0-{n-1}')
    if s not in scenes(): sys.exit('no scene '+s)
    L=[e for e in C['films'].get(f,[]) if e['shots']!=[i,j]]+[dict(shots=[i,j],scene=s,weak=a[5] if len(a)>5 else '')]
    C['films'][f]=sorted(L,key=lambda e:e['shots']); json.dump(C,open(F,'w'),ensure_ascii=False,indent=1); print('kept',f,i,j,s)
elif a[0]=='next':
    S=shots(a[1]); D=done(a[1])
    for i in [i for i in range(len(S)) if i not in D][:int(a[2]) if len(a)>2 else 12]:
        x=S[i]; print(i,x['t'],x['d'],'|',x.get('see') or 'NOT DESCRIBED: look at its frames','|',x.get('move') or '')
elif a[0]=='check':
    sc=scenes(); bad=[f"{f} {e['shots']} -> {e['scene']}" for f in C['films'] for e in C['films'][f] if e['scene'] not in sc]
    print('\n'.join(bad) or 'every copied shot has its scene'); sys.exit(bool(bad))
else:
    T=N=0
    for f in sorted({p[:-5] for p in os.listdir(H+'/library/shots')}):
        S=shots(f); D=done(f); T+=len(S); N+=len(D); sec=sum(S[i]['d'] for i in D)
        print(f"{f}: {len(D)} of {len(S)} shots copied ({sec:.0f} of {sum(x['d'] for x in S):.0f} s), {sum(not x.get('see') for x in S)} not described")
    print(f'all: {N} of {T}')
