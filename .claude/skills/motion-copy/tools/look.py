"""Measures how a film looks: colours, light, darkness of the edges, and its colour worlds over time.
look.py VIDEO OUT.json [--worlds=8] [--sheet=OUT.jpg]
Per second: 5 colours with share (k-means in Lab), light L 0-100, saturation 0-100, edge = light of the border / light of the middle.
Worlds: seconds that share colours. For each: share of the film, stretches in seconds, 6 colours, light, edge."""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys,json,subprocess as sp,numpy as np,cv2
a=[x for x in sys.argv[1:] if x[:2]!='--']; o=dict(x[2:].split('=',1) for x in sys.argv[1:] if x[:2]=='--')
W,H=128,72
w_,h_=map(int,sp.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',a[0]],stdout=sp.PIPE,text=True).stdout.strip().strip(',').split(',')[:2])
if h_>w_: W,H=72,128      # a film in 9:16
raw=sp.run(['ffmpeg','-v','error','-i',a[0],'-vf',f'fps=1,scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=sp.PIPE,check=True).stdout
F=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3); cv2.setRNGSeed(1); CR=(3,30,.5)
lab=np.array([cv2.cvtColor(f.astype(np.float32)/255,cv2.COLOR_BGR2LAB) for f in F])
hx=lambda c:'#%02x%02x%02x'%tuple(int(round(min(1,max(0,v))*255)) for v in cv2.cvtColor(np.float32([[c]]),cv2.COLOR_LAB2BGR)[0,0][::-1])
def km(X,k):
    _,l,c=cv2.kmeans(X.astype(np.float32),k,None,CR,3,cv2.KMEANS_PP_CENTERS); n=np.bincount(l.ravel(),minlength=k); i=np.argsort(-n); return [(hx(c[j]),round(float(n[j]/n.sum()),2)) for j in i]
yy,xx=np.mgrid[0:H,0:W]; b=(xx<W*.08)|(xx>W*.92)|(yy<H*.1)|(yy>H*.9); m=(abs(xx/W-.5)<.2)&(abs(yy/H-.5)<.25)
def light(L): return dict(light=round(float(L[...,0].mean()),1),sat=round(float(np.hypot(L[...,1],L[...,2]).mean()),1),edge=round(float(L[...,0][...,b].mean()/max(1,L[...,0][...,m].mean())),2))
sec=[dict(t=i,colors=km(l.reshape(-1,3),5),**light(l)) for i,l in enumerate(lab)]
# worlds: colour histogram (lightness 4 x a 8 x b 8), softened
def hist(l):
    q=l.reshape(-1,3); h,_=np.histogramdd(q,bins=[np.linspace(0,100,5),np.linspace(-90,90,10),np.linspace(-90,90,10)]); h=cv2.GaussianBlur(h.reshape(4,-1).astype(np.float32).reshape(4,9,9).transpose(1,2,0),(3,3),.8); return np.sqrt(h/h.sum()).ravel()
X=np.array([hist(l) for l in lab],np.float32); k=min(int(o.get('worlds',8)),len(X)); _,lb,_=cv2.kmeans(X,k,None,(3,60,1e-4),8,cv2.KMEANS_PP_CENTERS); lb=lb.ravel(); WD=[]
for w in np.argsort(-np.bincount(lb,minlength=k)):
    i=np.flatnonzero(lb==w); runs=[]
    for t in i.tolist():
        if runs and t-runs[-1][1]<=2: runs[-1][1]=t
        else: runs.append([t,t])
    WD.append(dict(share=round(len(i)/len(X),2),stretches=[[x,y+1] for x,y in runs if y>x],colors=km(lab[i][:, ::2, ::2].reshape(-1,3),6),**light(lab[i]),near=int(i[np.argmin(((X[i]-X[i].mean(0))**2).sum(1))])))
json.dump(dict(seconds=len(F),whole=dict(colors=km(lab[:, ::4, ::4].reshape(-1,3),10),**light(lab)),worlds=WD,each=sec),open(a[1],'w'),separators=(',',':'))
for w in WD: print(f"{w['share']:.2f} light {w['light']} sat {w['sat']} edge {w['edge']} | "+' '.join(f'{c} {s}' for c,s in w['colors'])+' | '+' '.join(f'{x}-{y}' for x,y in w['stretches']))
if o.get('sheet'):
    S=np.zeros((k*150,960,3),np.uint8)
    for r,w in enumerate(WD):
        t=w['near']; f=sp.run(['ffmpeg','-v','error','-ss',str(t),'-i',a[0],'-frames:v','1','-vf','scale=256:144','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=sp.PIPE).stdout; S[r*150:r*150+144,:256]=np.frombuffer(f,np.uint8).reshape(144,256,3); x=270
        for c,s in w['colors']: d=max(12,int(680*s)); S[r*150:r*150+110,x:min(958,x+d)]=[int(c[i:i+2],16) for i in (5,3,1)]; cv2.putText(S,c,(min(x,890),r*150+128),0,.36,(255,255,255),1); x+=d
        cv2.putText(S,f"{w['share']:.0%} e.g. {t}s",(4,r*150+16),0,.5,(0,255,255),1)
    cv2.imwrite(o['sheet'],S)
