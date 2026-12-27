"""All lessons learned by copying, in one place, so that no agent has to know which example holds them.
lessons.py write        gathers them from example/*/NOTES.md into LESSONS.md
lessons.py check        PASS if LESSONS.md holds every lesson
lessons.py find WORD..  lessons with one of the words"""
import glob,os,re,sys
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
    G=gather(); s='# Lessons: what copying studied films taught us\nMade by `tools/lessons.py write` from `example/*/NOTES.md`; change them there. Read all of it before a storyboard, a new thing, or a judgement. Staging lessons (`scenes`) are a gate, the others say how the studied films do it. Lessons seen in one film are habits of that film, not laws.\n'
    for n,L in G: s+=f'\n## {n}\n'+''.join(f'{i+1}. {q}\n' for i,q in enumerate(L))
    return s,sum(len(L) for _,L in G)
if __name__=='__main__':
    c=sys.argv[1] if len(sys.argv)>1 else ''; s,k=text(); F=S+'/LESSONS.md'
    if c=='write': open(F,'w').write(s); print(k,'lessons')
    elif c=='check':
        ok=os.path.exists(F) and open(F).read()==s; print('PASS' if ok else 'FAIL: run lessons.py write',k,'lessons'); sys.exit(0 if ok else 1)
    elif c=='find':
        for n,L in gather():
            for i,q in enumerate(L):
                if any(w.lower() in q.lower() for w in sys.argv[2:]): print(f'{n} {i+1}: {q}')
    else: print(__doc__)
