# onset.py FILE... : how strongly the 200-1500 Hz band pulses on the .4 s grid (0 none .. 1), swings in dB, and 20-80 Hz share
import subprocess,sys,numpy as np
SR=22050
for f in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,'<i2')/32768.
    x=x[:24*SR]; X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); out=[]
    for lo,hi in((120,350),(200,600),(600,1500)):
        b=np.fft.irfft(X*((q>lo)&(q<hi)),len(x)); h=441; e=np.sqrt((b[:len(b)//h*h].reshape(-1,h)**2).mean(1))+1e-5; L=20*np.log10(e); d=np.clip(np.diff(np.convolve(L,np.ones(3)/3,'same')),0,None); s=[]
        for a in range(0,len(d)-200,50):
            w=d[a:a+200]-d[a:a+200].mean(); s.append((w[20:]*w[:-20]).mean()/((w*w).mean()+1e-9))
        out.append(f'{np.median(s):.2f}/{np.percentile(L,85)-np.percentile(L,15):.1f}dB/on{d.mean()*50:.0f}')
    P=abs(X)**2; print(f.split('/')[-1],*out,'low',round(10*np.log10(P[(q>20)&(q<80)].sum()/P.sum()),1),'hi',round(10*np.log10(P[(q>5000)].sum()/P.sum()),1))
