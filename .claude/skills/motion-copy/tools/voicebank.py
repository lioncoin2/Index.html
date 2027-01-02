"""Recordings that are used again instead of being paid for again.  One index of every recorded sentence: library/voice_bank.json (words, take, second, length; NO sound: the sound stays with its owner, the repository is public).
voicebank.py add FILM TAKE [FILE.wav]      after `film.py voice FILM`: every line of the film, cut into its sentences; TAKE = a name for the recording, e.g. borrowed-name-1
voicebank.py find WORD ...                 sentences that hold all the words: look here BEFORE writing and before recording
voicebank.py match FILM                    which lines of a new script are already recorded word for word, and what is close (80 %)
voicebank.py cut FILE.wav OUT.wav S LEN [S LEN ...]    takes sentences out of a recording, with soft ends and .5 s between them
A sentence is used again in the same voice and in the same story, or when it is general ("But there's a problem."); never where the melody ends differently (a question for a statement)."""
import sys,os,json,re,difflib,subprocess as sp
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F=S+'/library/voice_bank.json'; B=json.load(open(F)) if os.path.exists(F) else {'note':'sentences already spoken by the channel voice; sound not stored here','takes':{}}
n=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower()).split()
def add(film,take,wav='n1.wav'):
    P=json.load(open(film+'/film.json')); M=json.load(open(film+'/voice/lines.json')); o=[]
    for l in P['lines']:
        if l['id'] not in M or l.get('take'): continue
        m=M[l['id']]; W=re.findall(r'\S+',l['text']); i=0
        while i<len(W):
            j=i
            while j<len(W)-1 and not re.search(r'[.?!:]["”]?$',W[j]): j+=1
            a=m['words'][i] if i else 0; b=m['words'][j+1]-.12 if j+1<len(W) else m['len']; o.append(dict(t=' '.join(W[i:j+1]),s=round(m['start']+a,2),d=round(b-a,2))); i=j+1
    have={' '.join(n(q['t'])) for k,v in B['takes'].items() if k!=take for q in v['sentences']}; o=[q for q in o if ' '.join(n(q['t'])) not in have]   # a sentence used again stays with its first take
    B['takes'][take]={'film':P['title'],'voice':VOICE,'sentences':o}; json.dump(B,open(F,'w'),ensure_ascii=False,indent=0); print(take,len(o),'sentences')
VOICE='Channel Narrator US'   # only sentences of the voice in use: two narrators never stand in one film
ALL=[(k,q) for k,v in B['takes'].items() if v.get('voice')==VOICE for q in v['sentences']]; show=lambda k,q:print(f"{k}  {q['s']:7.2f} s  {q['d']:5.2f} s  {q['t']}")
def find(*w): [show(k,q) for k,q in ALL if all(x.lower() in q['t'].lower() for x in w)]
def match(film):
    for l in json.load(open(film+'/film.json'))['lines']:
        for s in re.split(r'(?<=[.?!])\s+',l['text']):
            for k,q in ALL:
                r=difflib.SequenceMatcher(None,n(s),n(q['t'])).ratio()
                if r>=.8: print(l['id'],'SAME ' if r==1 else f'{r:.0%}  ',end=''); show(k,q)
def cut(i,o,*w):
    f=[f"[0]atrim={float(a)}:{float(a)+float(b)},asetpts=PTS-STARTPTS,afade=t=in:d=.02,afade=t=out:st={float(b)-.05:.3f}:d=.05,apad=pad_dur=.5[c{k}];" for k,(a,b) in enumerate(zip(w[::2],w[1::2]))]
    sp.run(['ffmpeg','-nostdin','-v','error','-y','-i',i,'-filter_complex',''.join(f)+''.join(f'[c{k}]' for k in range(len(f)))+f'concat=n={len(f)}:v=0:a=1',o],check=True); print(o)
if len(sys.argv)<3 or sys.argv[1] not in('add','find','match','cut'): raise SystemExit(__doc__)
dict(add=add,find=find,match=match,cut=cut)[sys.argv[1]](*sys.argv[2:])
