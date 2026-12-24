import numpy as np, wave
exec(open('mkbed.py').read().split('# heartbeat')[0].replace('23.5','30.0'))
def tt(d): return np.arange(int(d*r))/r
def whoosh(t,v=.3,d=.7):
    x=tt(d); w=np.convolve(g.standard_normal(len(x)),np.ones(14)/14,'same'); add(t-d*.6,v*w*np.exp(-((x-d*.6)/(d*.2))**2))
def boom(t,v=.45): x=tt(1.1); add(t,v*np.sin(2*np.pi*(68*x-22*x**2))*np.exp(-x*4.5))
def tick(t,f0=900,v=.05): x=tt(.09); add(t,v*np.sin(2*np.pi*f0*x)*np.exp(-x*55))
def growl(t,v=.12,d=1.3): x=tt(d); add(t,v*np.sign(np.sin(2*np.pi*(46+6*np.sin(11*x))*x))*np.sin(np.pi*x/d)**2*.5)
for b in np.arange(.5,29.5,1.1):
    for q,v in ((0,.16),(.2,.09)): x=tt(.18); add(b+q,v*np.sin(2*np.pi*52*x)*np.exp(-x*22))
whoosh(.4,.15); [boom(t,.25) for t in (1.1,1.55)]; growl(2.0,.16); boom(2.9); whoosh(5.0); whoosh(7.6,.35,1.1); whoosh(9.65,.6,.8); boom(9.95)
for t0 in (10,13):
    for i in range(28): tick(t0+(i//7)*.36+(i%7)*.055,700+(i//7)*120)
for t in (10.45,12.1,13.6,14.6,17.35,18.2,20.3,25.5): boom(t,.22)
for t in (10.65,12.95,17.4,24.65): whoosh(t+.2,.12,.5)
for t in (16.7,18.4,25.4,26.6,28.4): whoosh(t,.18,.9)
growl(15,.1); growl(25.9,.12); boom(28.9,.5); whoosh(29.2,.3,1.2)
a*=np.minimum(1,(30.0-t)/.6)
a=(a/np.abs(a).max()*.85*32767).astype(np.int16)
w=wave.open('public/bed3.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(r); w.writeframes(a.tobytes())
