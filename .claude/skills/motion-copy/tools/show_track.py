"""show_track.py FRAMES_DIR IN.json PART OUT.jpg : the tracked cross drawn on 12 frames. It must sit on the same spot of the part, with the same tilt, everywhere."""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys,json,math
from PIL import Image,ImageDraw
D,I,N,O=sys.argv[1:5]; R=json.load(open(I))[N]; A=None
for k in range(12):
    r=R[round(k*(len(R)-1)/11)]; im=Image.open(f'{D}/f_{r[0]+1:04d}.jpg'); d=ImageDraw.Draw(im); a=math.radians(r[4]); L=60*r[3]; x,y=r[1],r[2]
    d.line([x-L*math.cos(a),y-L*math.sin(a),x+L*math.cos(a),y+L*math.sin(a)],fill='yellow',width=6); d.line([x,y,x+L*math.sin(a),y-L*math.cos(a)],fill='lime',width=6); d.text((8,8),f'{r[0]/30:.1f}s sure {r[5]:.2f}',fill='white',stroke_width=3,stroke_fill='black',font_size=34)
    im=im.resize((480,round(480*im.height/im.width))); A=A or Image.new('RGB',(480*4,im.height*3)); A.paste(im,((k%4)*480,(k//4)*im.height))
A.save(O)
