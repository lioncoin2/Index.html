"""ab.py REF.mp4 ID frame OUT.png [x0,y0,x1,y1] : reference left, ours right, full size, same frame; prints mean colours on a 6x4 grid per panel."""
import subprocess, sys, tempfile, os, glob
import numpy as np
from PIL import Image
ref, vid, n, out = sys.argv[1], sys.argv[2], int(float(sys.argv[3]) * 30), sys.argv[4]
crop = [int(v) for v in sys.argv[5].split(',')] if len(sys.argv) > 5 else [0, 0, 720, 1280]
d = tempfile.mkdtemp(); here = os.path.dirname(os.path.abspath(__file__))
subprocess.run(['node', here + '/render.js', vid, d, str(n)], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', ref, '-vf', f"select='eq(n,{n})'", '-frames:v', '1', d + '/r.png'], check=True)
a, b = Image.open(d + '/r.png').convert('RGB'), Image.open(glob.glob(d + '/*.jpg')[0]).convert('RGB')
A, B = np.asarray(a).astype(float), np.asarray(b).astype(float)
print('mean abs diff', round(np.abs(A - B).mean(), 1))
for y in range(0, 1280, 160):
    print(y, ' '.join('%4d,%4d,%4d' % tuple((B[y:y + 160, x:x + 180] - A[y:y + 160, x:x + 180]).mean((0, 1))) for x in range(0, 720, 180)))
w, h = crop[2] - crop[0], crop[3] - crop[1]; im = Image.new('RGB', (w * 2 + 8, h)); im.paste(a.crop(crop), (0, 0)); im.paste(b.crop(crop), (w + 8, 0)); im.save(out)
