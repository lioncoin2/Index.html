#!/usr/bin/env python3
"""mark.py FILE Name [Name ...]    marks drawn people, animals, talking things and what must stay lit with data-fg="1" on their first <g>, so that the deep light (things/deep.ts) keeps their own colours.
FILE = name in engine/src/things without .tsx. Says which names it could not mark (no <g> before the next definition): put data-fg on their group by hand."""
import sys,os,re
if len(sys.argv)<3: sys.exit(print(__doc__))
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); p=f'{S}/engine/src/things/{sys.argv[1]}.tsx'; t=open(p).read(); done=[]; bad=[]
for k in sys.argv[2:]:
    m=re.search(rf'^(?:export )?const {k}\b[^=]*=',t,re.M)
    if not m: bad.append(k); continue
    e=re.search(r'^(?:export )?const \w+[^=]*=',t[m.end():],re.M); end=m.end()+e.start() if e else len(t); body=t[m.end():end]
    if 'data-fg' in body[:9000] : done.append(k); continue
    g=re.search(r'return (?:[^<;]*?)<g\b',body) or re.search(r'=>(?:[^<;{]*?)<g\b',body) or re.search(r'<g(?= transform)',body)
    if not g: bad.append(k); continue
    j=m.end()+g.end(); t=t[:j]+' data-fg="1"'+t[j:]; done.append(k)
open(p,'w').write(t); print('marked:',*done); print('NOT marked:',*bad) if bad else None
