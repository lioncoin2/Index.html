import numpy as np
from PIL import Image,ImageDraw,ImageFilter
g=Image.open('public/grip.png'); W,H=g.size; ox,oy=219,71   # crop offset in the raw picture
raw=[[(200,612),(258,606),(308,632),(330,692),(330,850),(200,850)],[(495,694),(545,690),(605,700),(645,745),(640,985),(495,985)],[(832,737),(850,695),(900,664),(968,652),(985,985),(832,985)],[(1108,738),(1118,694),(1160,676),(1226,700),(1240,905),(1090,905)]]
a=np.array(g); base=a.copy()
for i,p in enumerate(raw):
    q=[(x-ox,y-oy) for x,y in p]; m=Image.new('L',(W,H)); ImageDraw.Draw(m).polygon(q,fill=255)
    big=np.array(m.filter(ImageFilter.MaxFilter(29))); m=np.array(m)
    base[...,3]=np.where(m>0,0,base[...,3]); t=a.copy(); t[...,3]=np.where(big>0,t[...,3],0)
    Image.fromarray(t).save(f'public/tip{i}.png')
Image.fromarray(base).save('public/palm.png')
# head: jaw = red V + dark mouth below the upper lip; teeth stay with the head
ox,oy=395,19
for n in ('head','shut'):
    im=Image.open(f'public/{n}.png'); a=np.array(im).astype(int); W,H=im.size
    P=[(x-ox,y-oy) for x,y in [(706,506),(722,522),(760,565),(800,592),(835,604),(870,592),(910,565),(948,522),(964,506),(905,655),(835,792),(765,655)]]
    m=Image.new('L',(W,H)); ImageDraw.Draw(m).polygon(P,fill=255); m=np.array(m)>0
    teeth=(a[...,0]>170)&(a[...,1]>95)&(a[...,2]<110); teeth=np.array(Image.fromarray((teeth*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)))>0
    up=a.copy(); up[...,3]=np.where(m&~teeth,0,up[...,3]); Image.fromarray(up.astype('uint8')).save(f'public/{n}_up.png')
    if n=='head':
        j=a.copy(); j[...,3]=np.where(m,j[...,3],0); j[m&teeth,:3]=(26,5,18); Image.fromarray(j.astype('uint8')).save('public/jaw.png')
S=Image.new('RGB',(1500,450),(90,110,90))
for i,l in enumerate([['tip0','tip1','tip2','tip3'],['palm'],['jaw'],['head_up'],['shut_up']]):
    for n in l: t=Image.open(f'public/{n}.png'); t.thumbnail((300,300)); S.paste(t,(i*300,60),t)
S.save('parts.png')
