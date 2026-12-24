import numpy as np, sys
from PIL import Image, ImageFilter
U=sys.argv[1]
def key(src,out,mag=False,crop=True):
    a=np.array(Image.open(f'{U}/{src}-image.png').convert('RGB')).astype(np.float32)
    r,g,b=a[...,0],a[...,1],a[...,2]
    d=(np.minimum(r,b)-g) if mag else (g-np.maximum(r,b))
    al=np.clip((200-d)/80,0,1)
    edge=np.array(Image.fromarray(((al<0.5)*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7)))>0
    s=edge&(d>0)
    if mag: a[...,0]=np.where(s,np.minimum(r,g+np.maximum(r-b,0)),r); a[...,2]=np.where(s,np.minimum(b,g+np.maximum(b-r,0)),b)
    else: a[...,1]=np.where(s,np.maximum(r,b),g)
    im=Image.fromarray(np.dstack([a,al*255]).astype(np.uint8),'RGBA')
    if crop: im=im.crop(im.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox())
    im.save(f'public/{out}.png'); print(out,im.size)
# head open/closed share one crop box so they stay aligned
key('6f6bc9f0','head',crop=False); key('02a91ce5','shut',crop=False)
bb=Image.open('public/head.png').getchannel('A').point(lambda v:255 if v>20 else 0).getbbox()
for n in ('head','shut'): Image.open(f'public/{n}.png').crop(bb).save(f'public/{n}.png')
print('headbox',bb)
key('8156ff85','grip'); key('bfbef7ab','reach'); key('f2ca264c','smoke'); key('735f17c6','grave')
key('3ea374e7','city',True); key('12c8c6cc','planet',crop=False)
for s,o in (('2805a79e','yard'),('4a00db31','space')): Image.open(f'{U}/{s}-image.png').convert('RGB').save(f'public/{o}.jpg',quality=93)
