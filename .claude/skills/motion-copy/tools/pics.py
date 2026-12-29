"""Turns the user's pictures into film parts.
pics.py key   IN.png OUT.png            cut out a flat green or magenta background (colour found by itself), trim
pics.py pair  A.png B.png OUTA OUTB     same, one shared crop: eyes open/shut, mouth open/closed
pics.py split SHEET.png OUT_DIR [N | name,name,...]   a parts sheet (head, body, arms... with gaps between) -> one file per part + sheet jpg with numbers.
              N = expected count; names (reading order, row by row) are used as file names. ALWAYS look at the jpg: the order may differ
pics.py joint PART.png OUT_DIR name=x,y;x,y;... [name=...]   cut joints: each polygon becomes a moving piece, the rest is saved as rest.png (hidden overlap kept)
pics.py info  FILE...                   size, coverage, leftover background colour"""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys,os,numpy as np
from PIL import Image,ImageFilter,ImageDraw
from scipy import ndimage as nd
def key(path):
    im=Image.open(path)
    if im.mode=='RGBA' and np.asarray(im)[...,3].min()<30: return np.asarray(im).copy()
    a=np.asarray(im.convert('RGB')).astype(np.float32).copy(); h,w=a.shape[:2]; e=max(4,w//100)
    c=np.median(np.concatenate([a[:e].reshape(-1,3),a[-e:].reshape(-1,3),a[:,:e].reshape(-1,3),a[:,-e:].reshape(-1,3)]),0)
    mag=min(c[0],c[2])-c[1]; grn=c[1]-max(c[0],c[2])
    if max(mag,grn)<90: sys.exit(f'{path}: the edge colour is {c.astype(int).tolist()}, not flat green or magenta. Ask for the picture again with the prompt in PROMPTS.md.')
    r,g,b=a[...,0],a[...,1],a[...,2]; M=mag>grn; d=(np.minimum(r,b)-g) if M else (g-np.maximum(r,b)); top=max(mag,grn)
    al=np.clip((top*.78-d)/(top*.32),0,1); s=nd.minimum_filter(al,7)<.5; s&=d>0
    if M: a[...,0]=np.where(s,np.minimum(r,g+np.maximum(r-b,0)),r); a[...,2]=np.where(s,np.minimum(b,g+np.maximum(b-r,0)),b)
    else: a[...,1]=np.where(s,np.maximum(r,b),g)
    return np.dstack([a,al*255]).astype(np.uint8)
def box(*A):
    m=np.max([x[...,3] for x in A],0)>20; y,x=np.where(m)
    if not len(y): sys.exit('nothing left after removing the background')
    return slice(y.min(),y.max()+1),slice(x.min(),x.max()+1)
def save(a,p): os.makedirs(os.path.dirname(p) or '.',exist_ok=True); Image.fromarray(a,'RGBA').save(p); print(p,a.shape[1],'x',a.shape[0])
c,v=sys.argv[1],sys.argv[2:]
if c=='key': a=key(v[0]); save(a[box(a)],v[1])
elif c=='pair':
    a,b=key(v[0]),key(v[1])
    if a.shape!=b.shape: sys.exit('the two pictures have different sizes; they cannot be swapped')
    q=box(a,b); save(a[q],v[2]); save(b[q],v[3]); d=np.abs(a[q].astype(int)-b[q])[...,:3].max(2); print(f'changed area {100*(d>40).mean():.0f}% (above ~25% the head moved between the pictures: ask again)')
elif c=='split':
    ask=v[2].split(',') if len(v)>2 and not v[2].isdigit() else None; want=len(ask) if ask else int(v[2]) if len(v)>2 else None; base=os.path.splitext(os.path.basename(v[0]))[0]
    a=key(v[0]); m=a[...,3]>40; k=max(2,a.shape[1]//400); lab,n=nd.label(nd.binary_dilation(m,iterations=k)); S=nd.find_objects(lab); ar=nd.sum(m,lab,range(1,n+1))
    keep=[i for i in range(n) if ar[i]>m.size*.0006]; keep.sort(key=lambda i:(round(S[i][0].start/(a.shape[0]/4)),S[i][1].start)); sh=Image.fromarray(a,'RGBA'); bg=Image.new('RGB',sh.size,(70,70,90)); bg.paste(sh,(0,0),sh); d=ImageDraw.Draw(bg)
    for j,i in enumerate(keep):
        q=S[i]; p=a[q].copy(); p[...,3][lab[q]!=i+1]=0; p=p[box(p)]; save(p,f"{v[1]}/{ask[j] if ask and len(keep)==want else base+'_part'+str(j)}.png"); d.rectangle([q[1].start,q[0].start,q[1].stop,q[0].stop],outline='yellow',width=3); d.text((q[1].start+6,q[0].start+4),str(j),fill='yellow',font_size=max(24,a.shape[1]//40))
    bg.save(f'{v[1]}/{base}_numbers.jpg'); print(len(keep),'parts'); 
    if want and len(keep)!=want: print(f'EXPECTED {want}: parts touch, a crumb was counted, or one is missing. Look at {base}_numbers.jpg')
elif c=='joint':
    a=np.asarray(Image.open(v[0]).convert('RGBA')).copy(); H,W=a.shape[:2]; rest=a.copy(); o=max(6,W//70)
    for s in v[2:]:
        n,q=s.split('='); P=[tuple(map(float,z.split(','))) for z in q.split(';')]; m=Image.new('L',(W,H)); ImageDraw.Draw(m).polygon(P,fill=255); m=np.asarray(m)>0
        p=a.copy(); p[...,3]=np.where(nd.binary_dilation(m,iterations=o),p[...,3],0); save(p,f'{v[1]}/{n}.png'); rest[...,3]=np.where(m,0,rest[...,3])
    save(rest,f'{v[1]}/rest.png'); print('all pieces keep the size of the source: place them at the same spot; pieces go UNDER rest.png')
else:
    for p in v:
        a=np.asarray(Image.open(p).convert('RGBA')).astype(int); m=a[...,3]>128; g=(a[...,1]-np.maximum(a[...,0],a[...,2])>70)&m; k=(np.minimum(a[...,0],a[...,2])-a[...,1]>120)&m; print(p,a.shape[1],a.shape[0],f'filled {m.mean():.0%} green {g.sum()/max(1,m.sum()):.1%} magenta {k.sum()/max(1,m.sum()):.1%}')
