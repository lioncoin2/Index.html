"""Measures the sound under a studied film: music level, ducking under the voice, hits, and how they sit on the cuts.
sound.py STUDY_DIR OUT.json     (STUDY_DIR from study.py: a.wav, words.json, shots.json)
hit = sudden rise of loudness below 200 Hz or above 4 kHz, where a voice has little. "on cuts" is compared with chance: what random moments would give."""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys,json,wave,numpy as np
D,OUT=sys.argv[1:3]; w=wave.open(D+'/a.wav'); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).mean(1)/32768; H=sr//50; N=2048; n=(len(x)-N)//H
win=np.hanning(N); f=np.fft.rfftfreq(N,1/sr); lo=(f>30)&(f<200); hi=(f>4000)&(f<min(sr/2,10000)); E=np.zeros((n,3))
for a in range(0,n,2000):
    i=np.arange(a,min(n,a+2000)); q=np.abs(np.fft.rfft(x[i[:,None]*H+np.arange(N)]*win))**2; E[i]=np.stack([q.sum(1),q[:,lo].sum(1),q[:,hi].sum(1)],1)
dB=10*np.log10(E+1e-7); T=np.arange(n)/50+N/2/sr; W=json.load(open(D+'/words.json')); W=W.get('words',W) if isinstance(W,dict) else W
def ab(q): v=list(q.values()) if isinstance(q,dict) else q; z=[float(v_) for v_ in v if isinstance(v_,(int,float))]; return z[0],z[1]
W=[y[1:3] for q in W for y in q['words']] if W and isinstance(W[0],dict) and 'words' in W[0] else W; talk=np.zeros(n,bool)
for q in W: a,b=ab(q); talk[(T>a-.05)&(T<b+.1)]=True
C=[s['from_'] for s in json.load(open(D+'/shots.json'))][1:]
def rise(v): k=8; d=np.zeros(n); d[k:]=v[k:]-np.array([np.median(v[max(0,i-25):i-2]) if i>3 else v[0] for i in range(k,n)]); return d
R=np.maximum(rise(dB[:,1]),rise(dB[:,2])*(~talk)); hits=[]
for i in np.argsort(-R):
    if R[i]<12: break
    if all(abs(i-j)>25 for j in hits): hits.append(int(i))
ht=np.sort(T[hits]); near=lambda P:float(np.mean([np.min(abs(ht-p))<.25 for p in P])) if len(ht) and len(P) else 0
rnd=np.random.default_rng(1).uniform(1,T[-1]-1,4000); med=lambda m,c=0:round(float(np.median(dB[m,c])),1) if m.any() else None
quiet=dB[:,0]<np.percentile(dB[:,0],95)-38; runs=[]
for i in np.flatnonzero(quiet):
    if runs and i-runs[-1][1]<=3: runs[-1][1]=i
    else: runs.append([i,i])
sec=[round(float(np.median(dB[(T>=s)&(T<s+5),0])),1) for s in range(0,int(T[-1]),5)]
r=dict(seconds=round(float(T[-1]),1),voice_minus_music=round(med(talk)-med(~talk),1),hits_per_minute=round(len(ht)/T[-1]*60,1),hits_on_cuts=round(near(C),2),hits_at_random=round(near(rnd),2),cuts=len(C),strongest=[round(float(T[i]),1) for i in hits[:12]],silences=[[round(float(T[a]),1),round((b-a)/50,2)] for a,b in runs if b-a>=15],level_each_5s=sec)
json.dump(r,open(OUT,'w'),separators=(',',':')); print(json.dumps(r))
