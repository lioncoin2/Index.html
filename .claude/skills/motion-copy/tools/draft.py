#!/usr/bin/env python3
"""draft.py make|pulse|strip|notes FILM ..     tools for the silent draft of a long film (tried on 68 scenes, 19.6 min)
  make  FILM                      builds and renders FILM/draft.mp4 in pieces of 60 s, 960 wide; stopped = start again, finished pieces stay (.work/pieces; delete one to draw it anew)
  pulse FILM [draft.mp4]          movement of every scene -> FILM/pulse.json: median change, longest still stretch, longest stretch WITHOUT ANYTHING NEW, seconds of jumps. film.py check reads it: a whole picture has its beats inside, the plan does not show them
  strip FILM OUT.jpg sNN [FROM TO [PER_SECOND [IN_A_ROW]]]   frames in a row; the whole scene at 4 a second when nothing is given
  notes FILM OUT.mp4 LINES.txt    small copy to send: number of the scene and one line per scene (any language, # = remark) under the picture"""
import sys,json,os,re,subprocess as sp
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); FPS=30
def plan(F):
    f=F+'/.work/src/film.json'
    if not os.path.exists(f): sys.exit('no built film: run  draft.py make FILM  first')
    return json.load(open(f))['scenes']
def make(F):
    src=F+'/.work/src/film.json'
    r=sp.run([sys.executable,S+'/tools/film.py','render',F,F+'/.work/first.mp4','0','1','--draft'],capture_output=True,text=True)   # builds the bundle; one second of film shows that it runs
    if r.returncode: sys.exit((r.stdout+r.stderr)[-1500:])
    P=F+'/.work/pieces'; os.makedirs(P,exist_ok=True); N=round(json.load(open(src))['length']*FPS); L=[]
    for i,a in enumerate(range(0,N,1800)):
        f=f'{P}/p{i:02d}.mp4'; L.append(f)
        if os.path.exists(f) and os.path.getsize(f)>9999: continue
        sp.run(['npx','remotion','render','bundle','film',P+'/tmp.mp4',f'--frames={a}-{min(N,a+1800)-1}','--concurrency=4','--crf=22','--muted','--log=error'],cwd=F+'/.work',check=True,stdout=sp.DEVNULL,stderr=sp.DEVNULL); os.replace(P+'/tmp.mp4',f); print(f,flush=True)
    open(P+'/l.txt','w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in L)); sp.run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i',P+'/l.txt','-map','0:v','-c','copy',F+'/draft.mp4'],check=True); print(F+'/draft.mp4',N/FPS,'s')
def one(q):
    import cv2,numpy as np
    cv2.setNumThreads(1); f,a,b=q; c=cv2.VideoCapture(f); c.set(1,a); p=None; o=[]; far=[]; near=[]
    for _ in range(b-a):
        ok,x=c.read()
        if not ok: break
        x=cv2.resize(x,(320,180),interpolation=cv2.INTER_AREA); s=cv2.resize(x,(40,23),interpolation=cv2.INTER_AREA).astype('int16'); x=x.astype('int16'); o.append(0. if p is None else float(np.abs(x-p).mean())); p=x; near.append(s)
    n=np.array(near); w=round(3.2*FPS); new=[float((np.abs(n[i+w]-n[i]).max(2)>28).mean()) for i in range(6,len(n)-w-3)]   # share of the picture that is another colour 3.2 s later (under .08 = nothing new; a travelling camera also changes it, so a pass still needs eyes)
    return o,new
def pulse(F,v=None):
    import numpy as np
    from concurrent.futures import ProcessPoolExecutor as X
    v=v or F+'/draft.mp4'; C=plan(F); J=[(v,round(s['from']*FPS),round(s['to']*FPS)) for s in C]
    with X(min(4,os.cpu_count() or 1)) as e: R=list(e.map(one,J))
    out={}
    for s,(o,new) in zip(C,R):
        a=np.array(o[2:-1]); best=cur=at=0
        for j,x in enumerate(a):
            cur=cur+1 if x<.12 else 0
            if cur>best: best,at=cur,j
        dead=cur=da=0
        for j,x in enumerate(new):
            cur=cur+1 if x<.08 else 0
            if cur>dead: dead,da=cur,j
        jump=[round((j+2)/FPS,1) for j in range(len(a)) if a[j]>7 and a[j]>4*np.median(a[max(0,j-8):j+9])]; busy=float(np.convolve(a,np.ones(60)/60,'valid').max()) if len(a)>60 else 0.
        out[s['id']]={'kind':s['layers'][0].get('kind'),'len':round(s['to']-s['from'],2),'median':round(float(np.median(a)),2),'still':round(best/FPS,1),'still_at':round((at-best+3)/FPS,1),'same':round(3.2+dead/FPS,1) if dead else 0,'same_at':round((da-dead+7)/FPS,1),'least_new':round(min(new),3) if new else 1,'busy':round(busy,1),'jumps':sorted(set(jump))}
        x=out[s['id']]; print(f"{s['id']} {s['layers'][0].get('kind',''):14} {x['len']:5} s  median {x['median']:5}  still {x['still']} s at {x['still_at']}  nothing new {x['same']} s at {x['same_at']} (least {x['least_new']:.0%})  busy {x['busy']}  jumps {x['jumps']}")
    json.dump(out,open(F+'/pulse.json','w'),indent=0)
def strip(F,out,sid,a=0,b=None,r=4,c=8):
    s=next((s for s in plan(F) if s['id']==sid),None) or sys.exit('no scene '+sid); a=float(a); b=float(b) if b else s['to']-s['from']; r=float(r); c=int(c); n=max(1,-(-int((b-a)*r+.999)//c))
    sp.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(s['from']+a+.02),'-t',str(b-a-.03),'-i',F+'/draft.mp4','-frames:v','1','-vf',f'fps={r},scale={1920//c}:-2,tile={c}x{n}:padding=3',out],check=True); print(f'{out}: first picture {a} s, step {1/r:.3f} s, {c} in a row')
def notes(F,out,txt):
    L=[x.strip() for x in open(txt) if x.strip() and x[0]!='#']; C=plan(F); assert len(L)==len(C),f'{len(L)} lines for {len(C)} scenes'
    t=lambda t:f'{int(t//3600)}:{int(t//60)%60:02d}:{t%60:05.2f}'; st=lambda n,z,c,b,al,m:f'Style: {n},DejaVu Sans,{z},{c},{c},&H0,&H0,{b},0,0,0,100,100,0,0,1,0,0,{al},{m},1'
    o=['[Script Info]','PlayResX: 960','PlayResY: 640','WrapStyle: 0','[V4+ Styles]','Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',st('A',21,'&H00FFFFFF',0,2,'90,20,14'),st('N',44,'&H004CD8FF',1,1,'16,10,20'),'[Events]','Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
    for i,(s,x) in enumerate(zip(C,L)):
        w=x.split(); n=max(1,-(-len(x)//120)); k=-(-len(w)//n); P=[' '.join(w[j:j+k]) for j in range(0,len(w),k)]; d=(s['to']-s['from'])/len(P); o.append(f"Dialogue: 0,{t(s['from'])},{t(s['to'])},N,,0,0,0,,{i+1}")
        o+=[f"Dialogue: 0,{t(s['from']+j*d)},{t(s['from']+(j+1)*d)},A,,0,0,0,,{p}" for j,p in enumerate(P)]
    W=os.path.abspath(F)+'/.work'; open(W+'/notes.ass','w').write('\n'.join(o)); sp.run(['ffmpeg','-nostdin','-v','error','-y','-i',os.path.abspath(F)+'/draft.mp4','-vf','scale=960:-2,pad=960:640:0:0:0x14102e,ass=notes.ass','-c:v','libx264','-preset','veryfast','-crf','29','-pix_fmt','yuv420p','-movflags','+faststart',os.path.abspath(out)],cwd=W,check=True); print(out,os.path.getsize(out)//1000000,'MB')
if __name__=='__main__':
    q=sys.argv[1:]
    if len(q)<2 or q[0] not in('make','pulse','strip','notes'): sys.exit(print(__doc__))
    globals()[q[0]](q[1].rstrip('/'),*q[2:])
