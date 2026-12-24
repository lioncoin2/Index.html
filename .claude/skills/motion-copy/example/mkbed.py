import numpy as np, wave
r=44100; n=int(23.5*r); t=np.arange(n)/r; g=np.random.default_rng(1)
a=np.zeros(n)
for f,v in ((55,.10),(82.4,.06),(110.3,.035),(164.8,.015)): a+=v*np.sin(2*np.pi*f*t+2*np.sin(2*np.pi*.07*t))
a*=.75+.25*np.sin(2*np.pi*.11*t)
def add(at,x):
    i=max(0,int(at*r));
    if i>=n: return
    x=x[:n-i]; a[i:i+len(x)]+=x
# heartbeat
for b in np.arange(1,22.5,1.15):
    for d,v in ((0,.22),(.22,.13)):
        tt=np.arange(int(.18*r))/r; add(b+d,v*np.sin(2*np.pi*52*tt)*np.exp(-tt*22))
for s in [0.4,1.4,3.2,6.15,7.85,9.4,11.05,11.9,14.9,16.3,18.1,19.9]:
    tt=np.arange(int(.7*r))/r
    w=np.convolve(g.standard_normal(len(tt)),np.ones(12)/12,'same'); add(s-.45,.35*w*np.exp(-((tt-.45)/.14)**2))
    add(s,.45*np.sin(2*np.pi*(70*tt-30*tt**2))*np.exp(-tt*5))
# sparse melody, warmer after science appears
for i,b in enumerate(np.arange(1,128,2.4)):
    sc=[220,261.6,329.6,311.1] if b<103 else [261.6,329.6,392,523.3]
    tt=np.arange(int(2*r))/r; add(b,.05*np.sin(2*np.pi*sc[i%4]*tt)*np.exp(-tt*2.2)*np.minimum(1,tt*40))
a*=np.minimum(1,(23.5-t)/2)
a=(a/np.abs(a).max()*.8*32767).astype(np.int16)
w=wave.open('public/bed.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(r); w.writeframes(a.tobytes())
