"""bands.py A.mp4 B.mp4 : share of sound energy per frequency band (percent), and level per 2 s, side by side"""
import subprocess, sys, numpy as np
B = (20, 60, 120, 250, 500, 1000, 2000, 4000, 11000); print('bands', B)
for p in sys.argv[1:]:
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '22050', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32); S = np.abs(np.fft.rfft(x)) ** 2; f = np.fft.rfftfreq(len(x), 1 / 22050)
    print(p.split('/')[-1], [round(100 * S[(f >= a) & (f < b)].sum() / S.sum()) for a, b in zip(B, B[1:])], [round(10 * np.log10((x[k:k + 44100] ** 2).mean() + 1e-9)) for k in range(0, len(x) - 22050, 44100)])
