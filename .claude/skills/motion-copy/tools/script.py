#!/usr/bin/env python3
"""Is a script built like the studied films? Numbers only: a judge still has to read it (agents/script-critic.md).
script.py learn rN WORDS.json [FROM TO]   numbers of a studied film -> library/script.json (no sentence is stored)
script.py check FILE [--form=F]           FILE = film.json, words.json, or text: one sentence a line, "FROM TO | words"
script.py test                            can it tell? every studied film against the others, and nine broken versions of each
script.py show                            the table"""
import json,os,re,sys,random
from statistics import median as med
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F=H+'/library/script.json'
FORM={'r1':'explaining','r2':'explaining','r3':'explaining','r4':'explaining','r5':'essay','r6':'report','r7':'journey','r8':'short','r9':'short','r10':'short','r11':'short'}
TURN=r"\b(but|however|yet|until|unless|except|instead|although|though|still|unfortunately|sadly|luckily|actually|so|then why|لكن|بس|الا|إلا|مع ذلك|فجأة)\b"; YOU=r"\b(you|your|you're|you've|yourself|we|our|us|we're|انت|إنت|انته|احنا|إحنا)\b"
ROWS={'pace':('words a second with pauses',.12),'speak':('words a second while speaking',.12),'len':('words a sentence, middle',.15),'long':('words in the longest tenth',.2),'short':('share of sentences up to 6 words',.0),'pause':('pause between sentences, middle s',.2),'rest':('longest silence s',.25),'turn':('turning words a minute',.2),'you':('you/we a minute',.25),'ask':('questions a minute',.2),'first':('seconds until the first full sentence is said',.25),'vary':('length changes from sentence to sentence, words',.2)}
def sents(P,film=None):
    """[(from,to,text)] a sentence each"""
    if P.endswith('.json'):
        j=json.load(open(P))
        if isinstance(j,dict):
            import subprocess
            t=0;o=[]
            for l in j.get('lines',[]):
                w=l['text'].split();d=l.get('sec') or len(w)/j.get('wordsPerSecond',2.6);t=l.get('at',t+l.get('gap',.35));o+=split([[x,t+d*i/len(w),t+d*(i+1)/len(w)] for i,x in enumerate(w)]);t+=d
            return o
        W=[w for q in j for w in q['words']]
        return split(W)
    o=[]
    for r in open(P):
        m=re.match(r'\s*([\d.]+)[\s-]+([\d.]+)\s*\|\s*(.+)',r)
        if m: a,b,x=float(m[1]),float(m[2]),m[3].split();o+=split([[w,a+(b-a)*i/len(x),a+(b-a)*(i+1)/len(x)] for i,w in enumerate(x)])
    return o
def split(W):
    o=[];c=[]
    for w,a,b in W:
        c.append((w,a,b))
        if re.search(r'[.!?؟…]["”’)]*$',w) and not re.fullmatch(r'\d+\.',w): o.append((c[0][1],c[-1][2],' '.join(x[0] for x in c)));c=[]
    if c:o.append((c[0][1],c[-1][2],' '.join(x[0] for x in c)))
    return o
def cut(S,a,b): return [(x-a,y-a,z) for x,y,z in S if x>=a and y<=b+.5]
def num(S):
    n=[len(z.split()) for _,_,z in S];T=S[-1][1]-S[0][0];g=[max(0,S[i+1][0]-S[i][1]) for i in range(len(S)-1)];sp=sum(b-a for a,b,_ in S);tx=' '.join(z for *_,z in S).lower();c=lambda r:len(re.findall(r,tx))*60/T
    return dict(pace=sum(n)/T,speak=sum(n)/max(sp,.1),len=med(n),long=sorted(n)[int(len(n)*.9)] if len(n)>1 else n[0],short=sum(k<7 for k in n)/len(n),pause=med(g or [0]),rest=max(g or [0]),turn=c(TURN),you=c(YOU),ask=tx.count('?')*60/T+tx.count('؟')*60/T,first=S[0][1],vary=med([abs(n[i+1]-n[i]) for i in range(len(n)-1)] or [0]))
SPEED=('pace','speak','pause','rest')
SPEED=('pace','speak','pause','rest')
LIM=1.6 # set after the test: the strangest real film stands at 1.57
HI=r"\b(welcome|hello|hi (everyone|guys)|today we|in this video|we (will|are going to) (talk|look|learn)|subscribe|مرحبا|اهلا|أهلا|السلام عليكم|اليوم راح|بهذا الفيديو|بهالفيديو|راح نحچي|راح نحكي)\b"
def greet(S): return [z for x,y,z in S if x<12 and re.search(HI,z.lower())]
def rng(D,form,skip=None):
    """speed from films of the same form, building of sentences from all films"""
    o={};al=[v['n'] for k,v in D.items() if k!=skip];same=[v['n'] for k,v in D.items() if k!=skip and v['form']==form] or al
    for r in ROWS:
        x=sorted(u[r] for u in (same if r in SPEED else al));w=max(x[-1]-x[0],abs(med(x))*(.2 if r!='rest' else .8));m=w*.1;o[r]=(max(0,x[0]-m),x[-1]+m,w)
    return o,len(same)
def far(S,G):
    """numbers, rows outside, and how far outside altogether (1 = one whole width of the range)"""
    v=num(S);b={r:min(1.5,max(G[r][0]-v[r],v[r]-G[r][1])/G[r][2]) for r in ROWS};b={r:x for r,x in b.items() if x>0};return v,b,sum(b.values())
def dull(S,lim=25):
    """stretches without question, turning word, very short sentence or number: a listener has nothing new to hold"""
    o=[];a=S[0][0]
    for x,y,z in S:
        if re.search(TURN,z.lower()) or re.search(r'[?؟!]|\d',z) or len(z.split())<6:
            if x-a>lim:o.append((a,x))
            a=y
    if S[-1][1]-a>lim:o.append((a,S[-1][1]))
    return o
def main():
    a=[x for x in sys.argv[1:] if not x.startswith('--')] or ['show'];D=json.load(open(F)) if os.path.exists(F) else {}
    fm=next((x[7:] for x in sys.argv if x.startswith('--form=')),None)
    if a[0]=='learn':
        S=sents(a[2]); 
        if len(a)>4:S=cut(S,float(a[3]),float(a[4]))
        D[a[1]]={'form':FORM.get(a[1],fm or 'explaining'),'sec':round(S[-1][1],1),'sentences':len(S),'n':{k:round(v,2) for k,v in num(S).items()},'dull':[[round(p,1),round(q,1)] for p,q in dull(S)]};json.dump(D,open(F,'w'),indent=1);print(a[1],D[a[1]])
    elif a[0]=='check':
        S=sents(a[1])
        if len(S)<4:sys.exit('fewer than 4 sentences: nothing to measure')
        T=S[-1][1];fm=fm or ('short' if T<=100 else 'explaining');G,k=rng(D,fm);v,bad,far_=far(S,G)
        print(f'{fm}, {T:.0f} s, {len(S)} sentences, compared with {k} films')
        for r,(nm,_) in ROWS.items():print(f"{'OUT ' if r in bad else '    '}{nm}: {v[r]:.2f} (films {G[r][0]:.2f}-{G[r][1]:.2f})")
        for p,q in dull(S):print(f'LOOK {p:.0f}-{q:.0f} s: no question, no turn, no number, no short sentence')
        for x,y,z in S:
            if len(z.split())>G['long'][1]:print(f'LONG {x:.1f} s: {len(z.split())} words: {z[:60]}...')
        for z in greet(S):print('GREETING in the first 12 s, no studied film has one:',z[:70]);far_+=LIM+1
        print('FIX' if far_>LIM else 'PASS',f'{len(bad)} of {len(ROWS)} rows outside, distance {far_:.2f} (limit {LIM})');sys.exit(far_>LIM)
    elif a[0]=='test':
        src={x.split('=')[0]:x.split('=')[1] for x in a[1:]};R0=random.Random(7);ok=0;hit={};tot=0
        def retime(S,f):
            o=[];t=0
            for i,(x,y,z) in enumerate(S):
                g=(S[i+1][0]-y if i+1<len(S) else 0);d,h,w=f(y-x,g,z,i);o.append((t,t+d,w));t+=d+h
            return o
        B={'all slower by a half':lambda S:retime(S,lambda d,g,z,i:(d*1.5,g*1.5,z)),'read without breath':lambda S:retime(S,lambda d,g,z,i:(d*.75,g*.15,z)),'long pauses':lambda S:retime(S,lambda d,g,z,i:(d,g+1.6,z)),
           'three sentences glued':lambda S:[(S[i][0],S[min(i+2,len(S)-1)][1],' '.join(re.sub(r'[.!?]$',',',s[2]) for s in S[i:i+3])) for i in range(0,len(S),3)],
           'chopped to 4 words':lambda S:[(x+(y-x)*j/n,x+(y-x)*min(1,(j+4)/n),' '.join(z.split()[j:j+4])) for x,y,z in S for n in [len(z.split())] for j in range(0,n,4)],
           'no turn, no question':lambda S:[(x,y,re.sub(r'[?!]','.',re.sub(TURN,'and',z,flags=re.I))) for x,y,z in S],'nobody spoken to':lambda S:[(x,y,re.sub(YOU,'people',z,flags=re.I)) for x,y,z in S],
           'slow greeting first':lambda S:[(0,14,'Hello and welcome back to another video in which today we are going to talk about something that is really very interesting for everybody who likes things')]+[(x+14.5,y+14.5,z) for x,y,z in S],
           'lecture':lambda S:retime([(S[i][0],S[min(i+1,len(S)-1)][1],' '.join(re.sub(YOU,'people',re.sub(TURN,'and',re.sub(r'[.!?]$',',',s[2]),flags=re.I),flags=re.I) for s in S[i:i+2])) for i in range(0,len(S),2)],lambda d,g,z,i:(d*1.3,g,z))}
        for r,p in src.items():
            S=sents(p.split('@')[0])
            if '@' in p:S=cut(S,*map(float,p.split('@')[1].split('-')))
            G,_=rng(D,D[r]['form'],r);v,bad,q=far(S,G);q+=(LIM+1)*bool(greet(S));ok+=q<=LIM;tot+=1;print(r,'PASS' if q<=LIM else 'FIX',f'{q:.2f}',{k:round(x,2) for k,x in bad.items()})
            for n,f in B.items():hit.setdefault(n,[]).append(far(f(S),G)[2]+(LIM+1 if greet(f(S)) else 0))
        print(f'real films passed: {ok} of {tot}')
        for n,k in hit.items():print(f'broken "{n}": caught {sum(x>LIM for x in k)} of {tot}  middle distance {med(k):.2f}')
    else:
        print('film form sec '+' '.join(ROWS))
        for k,v in D.items():print(k,v['form'],v['sec'],' '.join(f"{v['n'][r]:.2f}" for r in ROWS),'dull',v['dull'])
main()
