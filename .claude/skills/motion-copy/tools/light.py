#!/usr/bin/env python3
"""light.py  H14: is a film as deep as the studied films? Measured on finished pictures, before many scenes are drawn.
  learn NAME=GLOB ..           limits from frames of the studied films -> library/light.json (frames stay outside the skill)
  check PICTURE ..             light, dark and bright share, strength of colour beside the limits; the five lightest and darkest pictures
First five scenes of a film: preview them, check, and only then draw the rest. One film was drawn whole at light 66 (studied: 19-52) and all 68 scenes had to be recoloured."""
import sys,os,json,glob,random,numpy as np
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J=S+'/library/light.json'; K=['light','dark','deep','bright','chroma']
WORD=dict(light='middle light 0-100',dark='share under 30, %',deep='share under 45, %',bright='share over 75, %',chroma='strength of colour')
def m(f):
    import cv2
    I=cv2.imread(f)
    if I is None or I.std()<12: return None
    L=cv2.cvtColor(cv2.resize(I,(320,180),interpolation=cv2.INTER_AREA).astype('float32')/255,cv2.COLOR_BGR2LAB); l=L[...,0]
    return [float(x) for x in (l.mean(),(l<30).mean()*100,(l<45).mean()*100,(l>75).mean()*100,np.hypot(L[...,1],L[...,2]).mean())]
def measure(fs):
    from concurrent.futures import ProcessPoolExecutor as X
    with X(min(3,os.cpu_count() or 1)) as e: return [(f,x) for f,x in zip(fs,e.map(m,fs,chunksize=8)) if x]
def verdict(R):
    T=json.load(open(J)); v=dict(zip(K,np.mean([x for _,x in R],0))); return {k:(float(v[k]),*T['limits'][k],T['limits'][k][0]<=v[k]<=T['limits'][k][1]) for k in K}
def show(R):
    V=verdict(R); [print(f"H14 {WORD[k]:22}{v:6.0f}   studied {a:.0f} - {b:.0f}   {'kept' if ok else 'BROKEN'}") for k,(v,a,b,ok) in V.items()]
    n=lambda f:os.path.basename(f).rsplit('.',1)[0]; q=sorted(R,key=lambda x:x[1][0]); print('    darkest:',' '.join(f'{n(f)}={x[0]:.0f}' for f,x in q[:5]),'| lightest:',' '.join(f'{n(f)}={x[0]:.0f}' for f,x in q[-5:]))
    ok=all(x[3] for x in V.values()); print('    PASS' if ok else '    too light: "soft":{"at":..,"deep":{"at":[x,y],"r":560,"hue":H,"k":.95}} on the scenes, people and talking things marked with data-fg="1" (tools/mark.py): guide/ORIGINALS.md, "Deep light"'); return ok
if __name__=='__main__':
    a=sys.argv[1:]
    if len(a)<2 or a[0] not in('learn','check'): sys.exit(__doc__)
    if a[0]=='check': sys.exit(0 if show(measure(a[1:])) else 1)
    F={}
    for q in a[1:]: n,g=q.split('=',1); L=sorted(glob.glob(g)); random.seed(1); F[n]=[round(float(x),1) for x in np.mean([x for _,x in measure(random.sample(L,min(200,len(L))))],0)]; print(n,F[n])
    A=np.array(list(F.values())); json.dump(dict(names=K,films=F,limits={k:[float(np.floor(A[:,i].min())),float(np.ceil(A[:,i].max()))] for i,k in enumerate(K)}),open(J,'w'),indent=1); print(open(J).read())
