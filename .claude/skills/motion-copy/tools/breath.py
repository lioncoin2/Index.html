"""Calmer voice and even music without a new recording.
breath.py voice IN OUT.wav [short long]        a breath more in every pause (.28 s in short ones, .45 s in pauses from .55 s), cut in the quietest middle, nothing is stretched
breath.py bars IN                              the strong first beats of a piece of music, exact to some ms: joins belong there
breath.py music IN OUT.wav FROM-TO ... [end=S] [last=S]   the parts in this order (seconds, first beats), joined in 30 ms, then evened out (at most +15 dB), so that it never falls silent; last = the closing hit, after it the ring may die"""
import sys,subprocess as sp,numpy as np,wave
R=48000
def load(p,c): a=np.frombuffer(sp.run(['ffmpeg','-nostdin','-v','error','-i',p,'-ac',str(c),'-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32); return a.reshape(-1,c)
def save(p,a):
    w=wave.open(p,'wb'); w.setnchannels(a.shape[1]); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(a,-1,1)*32000).astype(np.int16).tobytes()); w.close(); print(p,round(len(a)/R,2),'s')
def voice(i,o,short=.28,long=.45):
    a=load(i,1)[:,0]; h=480; e=np.sqrt((a[:len(a)//h*h].reshape(-1,h)**2).mean(1)); q=e<max(.003,np.percentile(e,95)*.05); out=[]; k=last=n=0
    while k<len(q):
        j=k
        while j<len(q) and q[j]: j+=1
        if (j-k)>=22 and k>5 and j<len(q)-5:
            m=(k+j)//2*h; A=a[last:m].copy(); A[-240:]*=np.linspace(1,0,240); out+=[A,np.zeros(int((float(long) if j-k>=55 else float(short))*R),np.float32)]; last=m; n+=1
        k=max(j,k+1)
    save(o,np.concatenate(out+[a[last:]])[:,None]); print(n,'pauses longer')
def bars(i):
    a=np.abs(load(i,1)[:,0]); h=480; e=np.array([a[k*h:(k+1)*h].mean() for k in range(len(a)//h)]); d=np.array([e[k:k+8].mean()-e[max(0,k-12):k].mean() for k in range(1,len(e)-8)]); t=np.percentile(d,99.2)
    print(' '.join(f'{(k+1)/100:.2f}' for k in range(len(d)) if d[k]>t and d[k]==d[max(0,k-60):k+61].max()))
def music(i,o,*w):
    a=load(i,2); S=[x for x in w if '=' not in x]; O=dict(x.split('=') for x in w if '=' in x); x=int(.03*R); out=None
    for s in S:
        b,e=map(float,s.split('-')); q=a[int(max(0,b-(.03 if out is not None else 0))*R):int(e*R)].copy()
        if out is None: out=q; continue
        k=np.linspace(0,1,x)[:,None]; out[-x:]=out[-x:]*(1-k)+q[:x]*k; out=np.concatenate([out,q[x:]])
    h=int(.05*R); e=(out[:len(out)//h*h].mean(1).reshape(-1,h)**2).mean(1); es=np.sqrt(np.convolve(np.pad(e,24,'edge'),np.ones(49)/49,'valid')); g=np.clip((10**(-19/20)/np.maximum(es,1e-5))**.72,.6,10**.75)
    t=np.arange(len(out))/R; G=np.interp(t,np.arange(len(g))*.05+.025,g); L=float(O.get('last',1e9)); G=np.where(t>L+.2,np.minimum(G,1.6),G); out=np.tanh(out*G[:,None]).astype(np.float32); save(o,out[:int(float(O.get('end',1e9))*R)] if 'end' in O else out)
F=dict(voice=voice,bars=bars,music=music)
if len(sys.argv)<3 or sys.argv[1] not in F: raise SystemExit(__doc__)
F[sys.argv[1]](*sys.argv[2:])
