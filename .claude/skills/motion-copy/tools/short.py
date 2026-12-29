"""Tall film (1080x1920) out of a wide one: a camera walks through the wide picture, what it cannot hold sinks into a blurred
copy of the picture above and below, big writing stands on top, the spoken words run below.
 short.py FILM WIDE.mp4 OUT.mp4 [FROM TO]      short.py still FILM WIDE.mp4 OUT.jpg T T ..
WIDE = SIZE=2560 film.py render FILM WIDE.mp4 --draft, which leaves out the writing of the scenes named in "bare" (their kinds must know l.bare): it goes to the top.
WIDE may also be a film that was DRAWN tall (w 1080, h 1920): then nothing is cut, only head and words are laid on it; no cam, no split.
The plan is "short" in film.json, times are seconds of the film or "l6:drugs-0.2":
 cam   {scene: [[time, middle x, width], ..]}  stage units (1280 wide); the first is there at once, to the others it moves in .6 s; 405 = the whole tall picture
 split [[from, to, [x,y,w], [x,y,w]], ..]      two places of the wide picture above each other
 head  [[from, to, [[text, px, plate or null, colour], ..]], ..]      say {"spoken words": "how they are written"}      bare [scenes]      quiet [lines whose words already stand on top]"""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys,os,json,re,glob,subprocess as sp
from multiprocessing import Pool
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
A=sys.argv[1:]; ST=A[0]=='still'; A=A[1:] if ST else A; D,V,O=A[:3]
sys.argv=['film.py','times',D]; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import film
T,SC,END=film.resolve(); Q=film.P['short']; W,H,FPS=1080,1920,30; CAPY=1450
at=lambda v:film.moment(v,{'_from':0},T,'short')
CAM={s:[[at(k[0]) if i else 0,*k[1:]] for i,k in enumerate(v)] for s,v in Q.get('cam',{}).items()}; SPLIT=[[at(q[0]),at(q[1]),*q[2:]] for q in Q.get('split',[])]; HEAD=[[at(q[0]),at(q[1]),q[2]] for q in Q.get('head',[])]
FF=glob.glob(film.C+'/node_modules/@fontsource/ibm-plex-sans-arabic/files/*latin-700-normal.woff')[0]
ez=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
def cuts(c,n):
    if n<=1: return [[c]]
    return [[c[:i]]+r for i in range(1,len(c)-n+2) for r in cuts(c[i:],n-1)]
def words():
    """[text, from, to] per line of at most 22 letters, and in it every word with its start"""
    L=[]
    for l in film.P['lines']:
        a,b=T[l['id']]; w=l['text'].split(); m=film.MEAS.get(l['id'],{}).get('words') or [(b-a)*i/len(w) for i in range(len(w))]; X=[[x,a+m[i]] for i,x in enumerate(w)]
        for k,v in Q.get('say',{}).items():
            n=len(k.split())
            for i in range(len(X)-n+1):
                if ' '.join(x[0] for x in X[i:i+n])==k: X[i:i+n]=[[v,X[i][1]]]; break
        if l['id'] in Q.get('quiet',[]): L.append([[['',a]],b]); continue
        C=[[]]                                                             # pieces of the sentence, then lines of nearly the same length: no word stands alone
        for i,x in enumerate(X):
            C[-1].append(x); n=len(' '.join(q[0] for q in C[-1]))
            if i+1<len(X) and (x[0][-1] in '.:?!;' or x[0][-1]==',' and n>7): C.append([])
        R=[]
        for c in C:
            z=lambda p:len(' '.join(q[0] for q in p)); n=-(-z(c)//22); best=None
            while not best or best[0]>22 and n<len(c):
                best=min((max(z(p) for p in ps),ps) for ps in cuts(c,n)); n+=1
            R+=best[1]
        for c in R[:-1]: L.append([c,None])
        c=R[-1]
        L.append([c,b+.25])
    for i,q in enumerate(L):
        n=L[i+1][0][0][1] if i+1<len(L) else END
        q[1]=min(q[1],n) if q[1] else n
    return L
CAP=words(); F_={}
def font(z):
    if z not in F_: F_[z]=ImageFont.truetype(FF,z)
    return F_[z]
def pic(f,x,y,w,h):
    """x,y = middle, w wide in stage units -> 1080 x h px"""
    s=W/w/(f.shape[1]/1280); q=f.shape[1]/1280
    if s<.8: f=cv2.GaussianBlur(f,(0,0),.42/s)
    M=np.float32([[s,0,W/2-x*q*s],[0,s,h/2-y*q*s]]); return cv2.warpAffine(f,M,(W,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def tall(f,cx,w):
    cx=min(1280-w/2,max(w/2,cx)); h=720*W/w; my=835+181*ez((h-1150)/600)+65*(1-ez((h-650)/300)); top=my-h/2; G=np.arange(H)
    sm=cv2.resize(f,(160,90),interpolation=cv2.INTER_AREA); x0=int((cx-w/2)/8); x1=max(x0+20,int((cx+w/2)/8)); sm=sm[:,x0:x1]
    y=np.clip((G-top)/h,-.9,1.9); y=np.where(y<0,-y*.5,np.where(y>1,1-(y-1)*.5,y)).clip(0,1)      # what is above the picture mirrors its upper edge
    b=cv2.resize(sm,(27,48),interpolation=cv2.INTER_AREA).astype(np.float32); b=b*.45+b.mean(1,keepdims=True)*.55; b=cv2.GaussianBlur(b,(0,0),2.2); b=b[(y*47).astype(int)[::20]]; b=cv2.GaussianBlur(b,(0,0),2.5); b=cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    far=np.maximum(np.maximum(top-G,G-top-h),0); b*=(.88-.64*np.clip(far/420,0,1))[:,None,None]
    g=b.mean(2,keepdims=True); b=np.clip(g+(b-g)*1.45,0,255); hh=int(np.ceil(h))+2; p=pic(f,cx,360,w,H if hh>H else hh); Y=np.zeros((H,W,3),np.float32); k=np.zeros(H,np.float32)
    t0=int(round(top)) if hh<=H else int(round(my-H/2)); a,bb=max(0,t0),min(H,t0+p.shape[0]); Y[a:bb]=p[a-t0:bb-t0]
    e=70.; k=np.clip(np.minimum(G-top-2,top+h-G-2)/e,0,1); k=(k*k*(3-2*k))[:,None,None].astype(np.float32); return Y*k+b*(1-k)
def two(f,a,b):
    h1,h2=int(830),int(880); g=cv2.resize(cv2.GaussianBlur(cv2.resize(f,(64,36),interpolation=cv2.INTER_AREA),(0,0),5),(W,H)).astype(np.float32)*.35
    for (x,y,w),h,t in ((a,h1,120),(b,h2,120+h1+14)): g[t:t+h]=pic(f,x+w/2,y+w*h/W/2,w,h)
    return g
def frame(f,t):
    q=next((q for q in SPLIT if q[0]<=t<q[1]),None); i=next((i for i,s in enumerate(SC) if t<s['to']),len(SC)-1); s=SC[i]; cy=CAPY
    def look(s):
        K=CAM[s['id']]; x,w=K[0][1:3]
        for k in K[1:]: u=ez((t-k[0])/.6); x+=(k[1]-x)*u; w+=(k[2]-w)*u
        return x,w
    if f.shape[0]>f.shape[1]: g=f if f.shape[1]==W else cv2.resize(f,(W,H),interpolation=cv2.INTER_AREA)
    elif q: g=two(f,q[2],q[3]); cy=962
    else:
        x,w=look(s)                                                        # while two scenes melt the window glides from one place to the other: two windows laid over each other showed everything twice
        for a,b in ((SC[i-1] if i else None,s),(s,SC[i+1] if i+1<len(SC) else None)):
            d=(b or {}).get('lead',0)
            if a and b and d and abs(t-b['from'])<d: u=ez((t-b['from']+d)/2/d); (x0,w0),(x1,w1)=look(a),look(b); x=x0+(x1-x0)*u; w=w0+(w1-w0)*u
        g=tall(f,x,w)
    im=Image.fromarray(cv2.cvtColor(np.clip(g,0,255).astype(np.uint8),cv2.COLOR_BGR2RGB)); d=ImageDraw.Draw(im)
    for a,b,R in HEAD:
        if not a<=t<b: continue
        y=140
        for j,(tx,z,pl,co) in enumerate(R):
            u=t-a-.12*j
            if u<=0: y+=z*1.32+14; continue
            k=1-np.exp(-9*u)*np.cos(13*u)*.45; k*=min(1,(b-t)/.12+.2); F=font(max(8,int(z*k))); w=F.getlength(tx); hh=z*1.3*k; m=y+z*.66
            if pl: d.rounded_rectangle([W/2-w/2-z*.42*k,m-hh/2,W/2+w/2+z*.42*k,m+hh/2],z*.3,fill=pl)
            d.text((W/2,m-z*.02),tx,font=F,fill=co,anchor='mm',**({} if pl else dict(stroke_width=int(z*.09),stroke_fill='#140a30'))); y+=z*1.32+14
    c=next((c for c in CAP if c[0][0][1]<=t<c[1]),None)
    if c and c[0][0][0]:
        z=88; F=font(z); full=' '.join(x[0] for x in c[0]); w=F.getlength(full)
        if w>880: z=int(z*880/w); F=font(z); w=F.getlength(full)
        x=W/2-w/2; now=max(i for i,q in enumerate(c[0]) if q[1]<=t+.02)
        for i,q in enumerate(c[0]): d.text((x+4,cy+6),q[0],font=F,fill='#0c0620',anchor='lm',stroke_width=12,stroke_fill='#0c0620'); x+=F.getlength(q[0]+' ')
        x=W/2-w/2
        for i,q in enumerate(c[0]): d.text((x,cy),q[0],font=F,fill='#ffd84c' if i==now else '#ffffff',anchor='lm'); x+=F.getlength(q[0]+' ')
    return im
def size(): return list(map(int,sp.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',V],stdout=sp.PIPE,text=True).stdout.strip().split(',')[:2]))
def read(a,n):
    w,h=size(); p=sp.Popen(['ffmpeg','-v','error','-ss',f'{max(0,a/FPS-.001):.4f}','-i',V,'-frames:v',str(n),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=sp.PIPE)
    while (b:=p.stdout.read(w*h*3)) and len(b)==w*h*3: yield np.frombuffer(b,np.uint8).reshape(h,w,3)
def part(j):
    a,b,o=j; cv2.setNumThreads(1); e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-threads','1',o],stdin=sp.PIPE); n=0
    for i,f in enumerate(read(a,b-a)): e.stdin.write(frame(f,(a+i)/FPS).tobytes()); n+=1
    e.stdin.close(); e.wait(); return n
def one(t): cv2.setNumThreads(1); return frame(next(read(round(t*FPS),1)),t).resize((360,640),Image.LANCZOS)
if __name__=='__main__':
    m=[s['id'] for s in SC if s['id'] not in CAM]
    if m and size()[0]>size()[1]: raise SystemExit('no camera for '+' '.join(m))
    with Pool(4) as P:
        if ST:
            t=[float(x) for x in A[3:]]; I=P.map(one,t); c=min(8,len(I)); S=Image.new('RGB',(360*c,640*((len(I)+c-1)//c)))
            for i,(x,q) in enumerate(zip(I,t)): ImageDraw.Draw(x).text((6,4),f'{q:.1f}',fill='yellow',font_size=24,stroke_width=2,stroke_fill='black'); S.paste(x,(i%c*360,i//c*640))
            S.save(O,quality=88); raise SystemExit(O)
        a,b=(round(float(A[3])*FPS),round(float(A[4])*FPS)) if len(A)>4 else (0,round(END*FPS)); n=12 if b-a>600 else 4; cu=[a+(b-a)*i//n for i in range(n+1)]; w=O+'.parts'; os.makedirs(w,exist_ok=True); J=[(cu[i],cu[i+1],f'{w}/{i}.mp4') for i in range(n)]; k=P.map(part,J,1)
    if sum(k)!=b-a: raise SystemExit(f'{sum(k)} frames instead of {b-a}: is WIDE the whole film?')
    open(w+'/l','w').write(''.join(f"file '{os.path.abspath(j[2])}'\n" for j in J)); sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',w+'/l','-ss',str(a/FPS),'-i',V,'-map','0:v','-map','1:a?','-c','copy','-t',str((b-a)/FPS),'-movflags','+faststart',O],check=True)
    [os.remove(j[2]) for j in J]; os.remove(w+'/l'); os.rmdir(w); print(O,f'{(b-a)/FPS:.1f} s')
