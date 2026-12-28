"""All lessons learned by copying, in one place, so that no agent has to know which example holds them.
lessons.py write        gathers them from example/*/NOTES.md into LESSONS.md
lessons.py check        PASS if LESSONS.md holds every lesson
lessons.py find WORD..  lessons with one of the words"""
import glob,os,re,sys
TOPIC=dict(story=r'sentence|story|joke|hook|definition|proof|question|script|voice|spoken|said|tell|ending|scene (must|has)|silence',words=r'caption|label|title|letter|text|written|sign\b|number|plate|word on',light=r'light|colour|shade|glow|dark|hue|rim|red|grey|tone|bright|shadow',people=r'face|eye|head|person|people|hand|arm|leg|body|brow|mouth|knee|walk',camera=r'camera|zoom|frame|pull|crop|whip|cut\b|cuts',movement=r'\bs\b|seconds|move|turn|fall|rise|spin|late|fast|slow|jump|grow|swing')
def topic(q):
    r={k:len(re.findall(v,q.lower())) for k,v in TOPIC.items()}; r['movement']*=.6; b=max(r,key=r.get); return b if r[b] else 'things'
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def gather():
    out=[]
    for f in sorted(glob.glob(S+'/example/*/NOTES.md')):
        on=False; n=os.path.basename(os.path.dirname(f)); L=[]
        for q in open(f):
            if q.startswith('#'): on=False
            if re.search(r'comparison taught|Staging lessons|Learned while',q): on=True; continue
            m=re.match(r'(\d+\.|-) (.+)',q)
            if on and m and 'numbers still say' not in q: L.append(m.group(2).strip())
        if L: out.append((n,L))
    return out
def text():
    G=gather(); D={k:[] for k in ['scenes',*TOPIC,'things']}
    for n,L in G:
        for i,q in enumerate(L): D['scenes' if n=='scenes' else topic(q)].append(f'- {q} `{n} {i+1}`\n')
    s='# Lessons: what copying studied films taught us\nMade by `tools/lessons.py write` from `example/*/NOTES.md` and sorted by subject (by the words in it, so look in two); change them there. Not to be read whole: `know.py find WORD in lessons`. `scenes` = staging lessons, a gate for every scene. A lesson seen in one film is a habit of that film, not a law.\n'
    for k,L in D.items(): s+=f'\n## {k}\n'+''.join(L)
    return s,sum(len(L) for _,L in G)
if __name__=='__main__':
    c=sys.argv[1] if len(sys.argv)>1 else ''; s,k=text(); F=S+'/lookup/LESSONS.md'
    if c=='write': open(F,'w').write(s); print(k,'lessons')
    elif c=='check':
        ok=os.path.exists(F) and open(F).read()==s; print('PASS' if ok else 'FAIL: run lessons.py write',k,'lessons'); sys.exit(0 if ok else 1)
    elif c=='find':
        for n,L in gather():
            for i,q in enumerate(L):
                if any(w.lower() in q.lower() for w in sys.argv[2:]): print(f'{n} {i+1}: {q}')
    else: print(__doc__)
