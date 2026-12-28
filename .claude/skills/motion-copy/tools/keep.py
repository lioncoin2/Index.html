#!/usr/bin/env python3
"""keep.py: a repair must not change the look the user approved.
 keep.py lock NAME PICTURE            store the colours of a scene the user has seen (numbers only)
 keep.py check NAME PICTURE           compare a new still with it; exit 1 = the look has drifted
 keep.py all FOLDER                   check every FOLDER/NAME.jpg|png that is locked
 keep.py allow NAME "why"             the user asked for another colour here
Three numbers: kept = share of the coloured surface that still has its old hue; strong = colour strength new/old; light = brightness new-old (0-100)."""
import sys,json,glob,os,cv2,numpy as np
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','library','look_lock.json')
KEPT,LOW,HIGH,LIGHT=.80,.92,1.12,8
def look(p):
    a=cv2.imread(p) if isinstance(p,str) else p
    if a is None: sys.exit(f'no picture {p}')
    a=cv2.resize(a,(320,180),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    l=cv2.cvtColor(a,cv2.COLOR_BGR2LAB); c=np.hypot(l[...,1],l[...,2]); h=np.degrees(np.arctan2(l[...,2],l[...,1]))%360
    H=np.histogram(h,bins=24,range=(0,360),weights=c)[0]; return dict(h=[round(float(x),4) for x in H/max(H.sum(),1e-6)],c=round(float(c.mean()),1),l=round(float(l[...,0].mean()),1))
def soft(h): h=np.array(h); return .5*h+.25*np.roll(h,1)+.25*np.roll(h,-1)
def comp(o,n): return float(np.minimum(soft(o['h']),soft(n['h'])).sum()),n['c']/max(o['c'],1e-6),n['l']-o['l']
def load(): return json.load(open(F)) if os.path.exists(F) else {}
def save(d): open(F,'w').write('{\n'+',\n'.join(f'{json.dumps(k)}:{json.dumps(v,ensure_ascii=False,separators=(",",":"))}' for k,v in sorted(d.items()))+'\n}\n')
def check(k,p,d):
    if k not in d: print(f'{k:14s} not locked'); return True
    a,s,l=comp(d[k],look(p)); e=[w for w,b in ((f'other hues',a<KEPT),('paler',s<LOW),('louder',s>HIGH),('darker' if l<0 else 'brighter',abs(l)>LIGHT)) if b]; y=d[k].get('allow')
    print(f'{k:14s} kept {a:.2f}  strong {s:.2f}  light {l:+5.1f}  '+('ok' if not e else ('allowed: '+y if y else 'DRIFT: '+', '.join(e)))); return not e or bool(y)
if __name__=='__main__':
    a=sys.argv[1:]; d=load()
    if a[:1]==['lock'] and len(a)==3: d[a[1]]=look(a[2]); save(d); print('locked',a[1])
    elif a[:1]==['check'] and len(a)==3: sys.exit(0 if check(a[1],a[2],d) else 1)
    elif a[:1]==['all'] and len(a)==2: sys.exit(0 if all([check(os.path.splitext(os.path.basename(f))[0],f,d) for f in sorted(glob.glob(a[1]+'/*.[jp][pn]g'))]) else 1)
    elif a[:1]==['allow'] and len(a)==3: d[a[1]]['allow']=a[2]; save(d); print('allowed',a[1])
    else: print(__doc__)
