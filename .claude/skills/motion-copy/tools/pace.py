"""How much the picture changes from one fifth of a second to the next (0-255 grey levels, camera included).
pace.py VIDEO [SECONDS_PER_SCENE]    one row for each stretch: mean and peak
Studied large faces (ten shots, 2 s each): mean 1.8-10, most 4-7; peak 3-15 without a wipe. More = the whole face jumps in one block."""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys,subprocess as sp,numpy as np
f=sys.argv[1]; n=float(sys.argv[2]) if len(sys.argv)>2 else 3; W,H=480,270
raw=sp.run(['ffmpeg','-v','error','-i',f,'-vf',f'fps=5,scale={W}:{H}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
A=np.frombuffer(raw,np.uint8).reshape(-1,H,W).astype(float); k=round(n*5); M=[]
for i in range(0,len(A)-k+1,k):
    d=[np.abs(a-b).mean() for a,b in zip(A[i:i+k],A[i+1:i+k])]; M.append(np.mean(d)); print(f'{i/5:6.1f} s  mean {M[-1]:5.1f}  peak {max(d):5.1f}  '+('' if M[-1]<=10 and max(d)<=16 else 'JUMPS'))
print(f'all: mean {np.mean(M):.1f}')
