"""region.py PAIR.png name,x0,y0,x1,y1 ... : colour, fine contrast and spread of a box in our picture and in the reference.
PAIR.png comes from cmpt.sh with one single second (ours 720 wide left, reference right)."""
import sys
import numpy as np
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float)


def fine(a):
    g = a.mean(2); b = (np.roll(g, 3, 0) + np.roll(g, -3, 0) + np.roll(g, 3, 1) + np.roll(g, -3, 1)) / 4
    return (g - b)[3:-3, 3:-3].std()


for s in sys.argv[2:]:
    n, *q = s.split(','); x0, y0, x1, y1 = map(int, q)
    for who, dx in (('ours', 0), ('ref ', 720)):
        a = im[y0:y1, dx + x0:dx + x1]; print(n, who, 'colour', a.mean((0, 1)).round(), 'fine', round(fine(a), 1), 'spread', round(a.mean(2).std(), 1))
