"""track the villain's eye in OUR render and compare with the reference track (854x480 px)"""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import cv2,json,sys,numpy as np
M=json.load(open(sys.argv[2])); raw={int(e[0]):e for e in json.load(open(sys.argv[3]))}
v=cv2.VideoCapture(sys.argv[1]); d=[];i=0;miss=0
while True:
    ok,im=v.read()
    if not ok: break
    if i>75 and not 280<i<303 and not any(a-1<=i<=b+1 for a,b in M['blink']):
        x,y,D,_=M['head'][i]; k=1280/854; b,g,r=[im[...,c].astype(int) for c in range(3)]
        m=((r>225)&(g>190)&(b<110)); X0,Y0=int(max(0,(x-60)*k)),int(max(0,(y-60)*k)); q=m[Y0:int((y+60)*k),X0:int((x+60)*k)]
        n,_,st,ce=cv2.connectedComponentsWithStats(cv2.morphologyEx(q.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15))))
        if n<2: miss+=1
        else:
            j=1+np.argmax(st[1:,4]); X=(X0+st[j,0]+st[j,2]/2)/k; Y=(Y0+st[j,1]+st[j,3]/2)/k
            if i in raw and st[j,4]>500: d.append((i,X-raw[i][1],Y-raw[i][2]))
    i+=1
d=np.array(d); e=np.hypot(d[:,1],d[:,2]); print('frames',i,'compared',len(d),'miss',miss,'median px',e.mean().round(2),np.median(e).round(2),'p95',np.percentile(e,95).round(2)); print('worst',[(int(d[j,0]),round(e[j],1)) for j in np.argsort(-e)[:8]])
