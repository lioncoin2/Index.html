"""When does something new happen inside a drawn whole picture? Measured on its practice film, so that nobody writes the times by hand.
beats.py FILM_DIR VIDEO     every scene with one whole-picture kind -> library/kind_events.json (seconds from the start of the scene);
                            film.py check uses them for a kind that is used without own cues
A moment counts when the picture begins to change clearly more than it did just before; steady drifting does not count until a third of the picture is another one."""
import json,os,sys
if __name__=='__main__' and len(sys.argv)<3: raise SystemExit(print(__doc__))
import subprocess as sp,numpy as np
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D,V=sys.argv[1:3]; F=S+'/library/kind_events.json'; R=10
film=json.load(open(D+'/film.json')); tall=film.get('h',9)>film.get('w',16); w,h=(90,160) if tall else (160,90)
B=np.frombuffer(sp.run(['ffmpeg','-nostdin','-v','error','-i',V,'-vf',f'fps={R},scale={w}:{h}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE,check=True).stdout,np.uint8).reshape(-1,h,w,3).astype(np.int16)
out=json.load(open(F)) if os.path.exists(F) else {'about':'seconds at which something new happens in a drawn whole picture, measured by tools/beats.py','kinds':{}}
t=film.get('start',0)
for s in film['scenes']:
    a,b=int(round(t*R)),int(round((t+s['sec'])*R)); t+=s['sec']+s.get('after',0)+s.get('before',0); X=B[a:b]
    K=[l['kind'] for l in s['layers'] if l.get('type')=='object']
    if len(K)!=1 or len(X)<8: continue
    d=np.array([0]+[(np.abs(X[i]-X[i-1]).max(2)>14).mean() for i in range(1,len(X))]); d[:2]=0
    E=[.1]; low=np.median(d)
    for i in range(3,len(d)-1):
        past=d[max(1,i-5):i].mean()
        far=(np.abs(X[i]-X[int(E[-1]*R)]).max(2)>30).mean()  # a third of the picture is another one now: travel, growth, running rows
        if (d[i]>max(.004,past*1.5,low*1.15) and i/R-E[-1]>=.5) or (far>.3 and i/R-E[-1]>=1): E.append(round(i/R,1))
    out['kinds'][K[0]]=E; print(f"{K[0]:14} {s['sec']:5} s  {len(E):2} moments, longest wait {max(np.diff(E+[s['sec']])):.1f} s")
json.dump(out,open(F,'w'),ensure_ascii=False)
