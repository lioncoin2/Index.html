"""THE PAINT BOX OF THE STUDIED FILMS: which colours stand side by side, what the shade is made of, how hard the edges are. H-laws of RULES.md, called by rules.py check.
hues.py learn VIDEO[:from-to,from-to] ...   limits into library/hues.json (from-to = seconds to leave out: adverts, start marks). Wide films only
hues.py show PICTURE ...                    the numbers of single pictures, to be used while drawing"""
import sys,os,json,numpy as np
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); G=S+'/library/hues.json'
NAME=['red','orange','yellow','lime','green','mint','cyan','blue','indigo','violet','magenta','pink']
LAW=dict(families=('H1','colour families over 1.5 %','med','set four or five strong colours side by side: one rules, the others are the clothes, the thing, the light, the plants'),
 wine=('H2','wine and brown shade','mean','shade shifts to violet, indigo or deep teal, not to brown or wine red'),
 fresh=('H3','scenes with green, mint or cyan','share','give a coat, a plant, a screen, a liquid, a light one of the cold fresh colours'),
 cream=('H4','cream','mean','highlights take the colour of the light (yellow, mint, pink), no cream over everything'),
 edge=('H5','hard edges','med','fewer cut facets: a form is one closed shape with a soft run of colour and one shade; small stuff in near tones of the ground'),
 fresh4=('H6','fourth strongest colour, share of all strong','mean','the fourth colour is only a speck: give it a thing of its own'))
def feat(I):
    import cv2
    h0,w0=I.shape[:2]; I=cv2.resize(I,(640,360) if w0>=h0 else (360,640),interpolation=cv2.INTER_AREA); I=I[:int(I.shape[0]*.83)]
    h=cv2.cvtColor(I,cv2.COLOR_BGR2HSV).astype(float); H,Z,V=h[...,0]*2,h[...,1]/255,h[...,2]/255; st=(Z>.5)&(V>.45); b=np.floor(((H+15)%360)/30).astype(int)%12; a=np.array([(st&(b==k)).mean() for k in range(12)])
    L=cv2.cvtColor(I,cv2.COLOR_BGR2LAB).astype(np.float32); g=np.sqrt(sum(cv2.Sobel(L[...,c],cv2.CV_32F,1,0)**2+cv2.Sobel(L[...,c],cv2.CV_32F,0,1)**2 for c in range(3))); s=np.sort(a)[::-1]
    return dict(families=int((a>.015).sum()),wine=float(((Z>.4)&(V<.5)&(V>.12)&((H>300)|(H<30))).mean()),fresh=float(a[3:7].sum()>.01),cream=float(((Z>.08)&(Z<=.5)&(V>.75)&(H>15)&(H<65)).mean()),edge=float((g>60).mean()),fresh4=float(s[3]/max(.01,a.sum())),a=[round(float(x),4) for x in a])
val=lambda L,k:float(np.median([x[k] for x in L]) if LAW[k][2]=='med' else np.mean([x[k] for x in L]))
def grab(q):
    import cv2; cv2.setNumThreads(1); f,ts=q; c=cv2.VideoCapture(f); o=[]
    for t in ts:
        c.set(0,t*1000); k,I=c.read(); o.append(feat(I) if k and I.std()>12 else None)
    return o
def learn(a):
    import cv2; from multiprocessing import Pool
    J=[]
    for q in a:
        f,_,sk=q.partition(':'); sk=[tuple(map(float,x.split('-'))) for x in sk.split(',') if x]; c=cv2.VideoCapture(f); D=c.get(7)/c.get(5)
        if c.get(3)<c.get(4): sys.exit(f+' is a tall film')
        T=[t for t in np.arange(8,D*.96,5) if not any(u<=t<=v for u,v in sk)]; J+=[(f,T[i:i+25]) for i in range(0,len(T),25)]
    with Pool(4) as p: R=p.map(grab,J)
    F={}; [F.setdefault(f,[]).extend(x for x in r if x) for (f,_),r in zip(J,R)]
    W=[L[i:i+16] for L in F.values() for i in range(0,max(1,len(L)-15),4)]; O={k:[round(float(np.percentile([val(w,k) for w in W],p)),3) for p in(10,50,90)] for k in LAW}; O['films']=len(F); O['pictures']=sum(map(len,F.values())); O['stretches']=len(W); O['each']=[{k:round(val(L,k),3) for k in LAW} for L in F.values()]
    json.dump(O,open(G,'w'),indent=1); print(json.dumps(O,indent=1))
LOW=('families','fresh','fresh4')
def check(A,names,ex):
    """A = feat of one still of every scene; -> number of broken laws and their numbers"""
    T=json.load(open(G)); n=0; out={}
    for k,(c,name,how,fix) in LAW.items():
        L=[x for x,s in zip(A,names) if c not in ex.get(s,{})] or A; v=val(L,k); lim=T[k][0] if k in LOW else T[k][2]
        if k=='families': lim=max(lim,4)         # the user: "use four or five together"
        bad=v<lim if k in LOW else v>lim; n+=bad; out[c]=round(v,3); print(f"{c:5}{name:42}{v:7.3f}  {'at least' if k in LOW else 'at most'} {lim}  (studied middle {T[k][1]})  {'BROKEN' if bad else 'kept'}")
        if bad: print('       worst:',' '.join(f"{s}={x[k]:.3g}" for x,s in sorted(zip(A,names),key=lambda q:q[0][k],reverse=k not in LOW)[:6]),'->',fix)
    return n,out
if __name__=='__main__':
    a=sys.argv[1:]
    if not a: sys.exit(__doc__)
    if a[0]=='learn': learn(a[1:])
    elif a[0]=='show':
        import cv2
        for f in a[1:]: q=feat(cv2.imread(f)); print(os.path.basename(f),{k:round(q[k],3) for k in LAW},' '.join(f'{n}={100*x:.0f}' for n,x in zip(NAME,q['a']) if x>.005))
