#!/usr/bin/env python3
"""A new narrator on a finished film: the picture stays, every phrase of the new take is laid on the second where the old one began.
revoice.py OLD_WORDS.json NEW.mp3 NEW_WORDS.json OUT.wav SECONDS [--max=1.1]      words = [[word,from,to],..], OLD on film time
Says which phrases had to be spoken faster, which start late, and which words the two takes do not share (look at those: misread or misheard)."""
import json,sys,re,subprocess as sp,numpy as np,wave
from difflib import SequenceMatcher as SM
a=[x for x in sys.argv[1:] if not x.startswith('--')]; mx=float(next((x[6:] for x in sys.argv if x.startswith('--max=')),1.1)); R=48000
O=json.load(open(a[0])); N=json.load(open(a[2])); D=float(a[4])
rd=lambda p,f='anull':np.frombuffer(sp.run(['ffmpeg','-nostdin','-v','error','-i',p,'-af',f,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
x=rd(a[1]); nz=lambda w:re.sub(r'\W','',w.lower()); M={}; miss=[]
for t,i,j,k,l in SM(None,[nz(w[0]) for w in O],[nz(w[0]) for w in N],autojunk=False).get_opcodes():
    if t=='equal' or j-i==l-k: M.update({i+q:k+q for q in range(j-i)})
    if t!='equal': miss.append((' '.join(w[0] for w in O[i:j]),' '.join(w[0] for w in N[k:l]),O[min(i,len(O)-1)][1]))
g=R//100; e=np.sqrt((x[:len(x)//g*g].reshape(-1,g)**2).mean(1))
def quiet(p,q):
    """quietest hundredth between two words"""
    i,j=int(max(0,p-.12)*100),int(min(len(e)/100,q+.06)*100); return (i+int(np.argmin(np.convolve(e[i:j],np.ones(4)/4,'same'))) if j>i+4 else int((p+q)*50))/100
P=[[0]]                                   # phrases: new one where both takes breathe
for i in range(1,len(O)):
    if i in M and i-1 in M and O[i][1]-O[i-1][2]>.16 and (N[M[i]][1]-N[M[i-1]][2]>.1 or O[i-1][0][-1] in '.,?!:;' or N[M[i-1]][0][-1] in '.,?!:;'): P.append([i])
    else: P[-1].append(i)
C=[0]+[quiet(N[M[p[0]-1]][2],N[M[p[0]]][1]) for p in P[1:]]+[min(len(x)/R,N[-1][2]+.5)]
y=np.zeros(int(D*R)); free=0; fast=[]; late=[]
for k,p in enumerate(P):
    s=x[int(C[k]*R):int(C[k+1]*R)]; on=np.where(abs(s)>.012)[0]; s=s[max(0,on[0]-int(.03*R)):on[-1]+int(.12*R)]; want=O[p[0]][1]-.03; at=max(want,free); end=(O[P[k+1][0]][1]-.03 if k+1<len(P) else D); L=len(s)/R; room=end+.12-at
    if L>room:
        v=min(mx,L/room); 
        if v>1.01:
            w=wave.open('/tmp/_rv.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((s*32000).astype(np.int16).tobytes()); w.close(); s=rd('/tmp/_rv.wav',f'atempo={v:.4f}'); fast.append((round(want,1),round(v,2)))
    if at-want>.12: late.append((round(want,1),round(at-want,2),O[p[0]][0]))
    f=int(.012*R); s=s.copy(); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f); i=int(at*R); m=min(len(s),len(y)-i); y[i:i+m]+=s[:m]; free=at+len(s)/R-.06
w=wave.open(a[3],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(y,-1,1)*32000).astype(np.int16).tobytes()); w.close()
print(len(P),'phrases | faster:',fast,'| late:',late,'| words that differ:',miss)
