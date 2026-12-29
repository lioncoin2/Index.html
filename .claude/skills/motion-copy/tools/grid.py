"""grid.py FRAMES_DIR T0 T1 STEP_FRAMES OUT.jpg : labelled frames with a 100 px grid, to read positions and directions by eye"""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys
from PIL import Image,ImageDraw
D,a,b,s,out=sys.argv[1],round(float(sys.argv[2])*30),round(float(sys.argv[3])*30),int(sys.argv[4]),sys.argv[5]
ids=list(range(a,b+1,s)); C=3; W,H=Image.open(f'{D}/f_{a+1:04d}.jpg').size; h=round(600*H/W)
S=Image.new('RGB',(600*C,h*((len(ids)+C-1)//C)))
for k,i in enumerate(ids):
    im=Image.open(f'{D}/f_{i+1:04d}.jpg'); d=ImageDraw.Draw(im)
    for x in range(0,W,100): d.line([(x,0),(x,H)],fill='white' if x%200==0 else (150,)*3); d.text((x+2,H-14),str(x),fill='white')
    for y in range(0,H,100): d.line([(0,y),(W,y)],fill=(170,)*3); d.text((2,y+2),str(y),fill='white')
    d.text((W*.44,4),f'{i/30:.2f}s',fill='yellow',font_size=26); S.paste(im.resize((600,h)),((k%C)*600,(k//C)*h))
S.save(out)
