"""Find frames where part of the picture vanishes for one frame (render glitches).

Usage: python3 -I blink_check.py VIDEO.mp4
Prints `blink N` for each broken frame and `jump N` for hard cuts (cuts are expected).
A finished render must print zero `blink` lines.
"""
import subprocess,numpy as np,sys
W,H=135,240
p=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
a=np.frombuffer(p,np.uint8).reshape(-1,H,W).astype(np.int16)
n=len(a);print('frames',n)
d=lambda i,j: np.abs(a[i]-a[j]).mean()
for i in range(1,n-1):
  x,y,z=d(i-1,i),d(i,i+1),d(i-1,i+1)
  if x>0.8 and y>0.8 and z<0.5*min(x,y): print('blink',i,round(x,1),round(y,1),round(z,1))
# also big jumps
for i in range(1,n):
  x=d(i-1,i)
  if x>25: print('jump',i,round(x,1))
