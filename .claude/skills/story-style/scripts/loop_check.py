"""Does the video loop without a visible jump?

Usage: python3 -I loop_check.py VIDEO
Compares the last frame with the first (mean grey difference on small frames). It loops when that is close to the
normal difference between two neighbouring frames. The references measured 0.5 to 1.6 times that.
A film that loops in the middle of a movement differs more there than on average: it also loops when the step over the
end is no bigger than 1.3 times the steps just before and after it.
"""
import subprocess, sys
import numpy as np
W, H = 180, 320
if len(sys.argv) != 2:
    sys.exit(__doc__)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'],
                     capture_output=True).stdout
a = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.int16)
step = np.abs(np.diff(a, axis=0)).mean()
end = np.abs(a[-1] - a[0]).mean()
d = np.abs(np.diff(a, axis=0)).mean((1, 2)); near = float(np.median(np.r_[d[-5:], d[:5]]))
print(f'frames {len(a)}  last-vs-first {end:.2f}  neighbouring frames {step:.2f}  ratio {end / max(step, .01):.1f}  near the loop {near:.2f}  ratio {end / max(near, .01):.2f}')
print('loops' if end <= 2 * max(step, .5) or end <= 1.3 * near else 'JUMP at the loop point')
