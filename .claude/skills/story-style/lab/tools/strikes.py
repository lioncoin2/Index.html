"""strikes.py REF.mp4 OURS.mp4 : sudden hits per film with their seconds, loudness range, loudest and middle level (dB)."""
import subprocess,sys,numpy as np
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','22050','-f','f32le','-'],capture_output=True).stdout,'<f4')
def m(p):
    x=load(p); n=220; e=np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1))+1e-5; d=20*np.log10(e)
    j=d[3:]-np.array([d[max(0,i-5):i+1].mean() for i in range(len(d)-3)]); c=0;last=-99;T=[]
    for i,v in enumerate(j):
        if v>9 and d[i+3]>-26 and i-last>12: c+=1; last=i; T.append(round((i+3)*n/22050,2))
    return c, round(float(np.percentile(d,95)-np.percentile(d,20)),1), round(float(d.max()),1), round(float(np.median(d)),1), T
for p in sys.argv[1:]: print(p, 'hits %d  range %.1f  loudest %.1f  middle %.1f  at %s' % m(p))
