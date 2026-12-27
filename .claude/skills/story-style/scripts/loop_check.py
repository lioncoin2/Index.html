"""Does the video loop without a visible jump?

Usage: python3 -I loop_check.py VIDEO
Compares the last frame with the first (mean grey difference on small frames). It loops when that is close to the
normal difference between two neighbouring frames. The references measured 0.5 to 1.6 times that.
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
print(f'frames {len(a)}  last-vs-first {end:.2f}  neighbouring frames {step:.2f}  ratio {end / max(step, .01):.1f}')
print('loops' if end <= 2 * max(step, .5) else 'JUMP at the loop point')
