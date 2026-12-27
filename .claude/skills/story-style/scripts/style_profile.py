"""Measure the style of a video (any aspect ratio, up to 180 s per pass): everything that CAN be measured by code.

Usage: python3 -I style_profile.py VIDEO OUT_DIR [--transcribe] [--crop x0,y0,x1,y1]
--crop (fractions 0-1) measures only that region. USE IT when the video sits inside a fixed template/frame
(e.g. a studio's branded border): without it, palette, cuts and motion mostly measure the frame, not the content.
Run it from outside OUT_DIR; it only reads VIDEO. Needs ffmpeg, numpy, opencv, pillow
(and faster-whisper for --transcribe).

Writes to OUT_DIR:
  profile.txt     human-readable report (read this first)
  profile.json    same numbers, machine-readable
  sheet_hook.png  first 3 s, a frame every 0.2 s (labelled)
  sheet_full_N.png whole video, a frame every 0.5 s (labelled)
  sheet_trans.png the biggest transitions, dense frames around each (labelled)
  words.txt       (--transcribe) word timestamps

What is MEASURED here: size/fps/codec, hard cuts, soft transitions (motion peaks), motion per second,
brightness per second, palettes (dominant / accent / light-text), background gradient corners,
loudness (EBU R128), silences, spectrum bands, speech rate. What is NOT measured (Claude must read
the sheets): motion TYPES, easing curves, fonts, 3D vs flat, what is real/generated, music tempo.
Every number here is a heuristic on small frames (long side 240 px) resampled to 30 fps; label them "measured".
"""
import json, os, subprocess, sys, re
import numpy as np, cv2
from PIL import Image, ImageDraw

W, H = 135, 240  # replaced in main() by the video's own aspect ratio
MAX_S = 180


def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def hexc(bgr):
    return '#%02X%02X%02X' % (int(bgr[2]), int(bgr[1]), int(bgr[0]))


def kmeans(px, k):
    if len(px) > 300000:  # a sample is enough and keeps RAM low
        px = px[np.random.default_rng(0).choice(len(px), 300000, replace=False)]
    px = px.astype(np.float32)
    if len(px) < k * 5:
        return []
    crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 25, 1.0)
    _, lab, c = cv2.kmeans(px, k, None, crit, 3, cv2.KMEANS_PP_CENTERS)
    cnt = np.bincount(lab.flatten(), minlength=k) / len(lab)
    o = np.argsort(-cnt)
    return [(hexc(c[j]), round(float(cnt[j]) * 100, 1)) for j in o]


def main():
    global W, H
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    video, out = sys.argv[1], sys.argv[2]
    do_tr = '--transcribe' in sys.argv
    crop = None
    if '--crop' in sys.argv:
        crop = [float(v) for v in sys.argv[sys.argv.index('--crop') + 1].split(',')]
    os.makedirs(out, exist_ok=True)
    R = {}

    # ---- meta
    p = sh(['ffprobe', '-v', 'error', '-show_entries',
            'format=duration,size,bit_rate:stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels',
            '-of', 'json', video])
    info = json.loads(p.stdout)
    dur = float(info['format']['duration'])
    vs = [s for s in info['streams'] if s['codec_type'] == 'video'][0]
    au = [s for s in info['streams'] if s['codec_type'] == 'audio']
    if dur > MAX_S:
        sys.exit(f'{dur:.0f}s is too long for one pass (limit {MAX_S}s, RAM). Cut parts first, e.g. opening, middle, reveal:\n'
                 f'  ffmpeg -ss START -t {MAX_S - 5} -i VIDEO -c:v libx264 -c:a aac part.mp4')
    # keep the real aspect ratio (wide, square or tall); long side 240, or 480 with --crop
    k = (480 if crop else 240) / max(vs['width'], vs['height'])
    W, H = max(2, round(vs['width'] * k / 2) * 2), max(2, round(vs['height'] * k / 2) * 2)
    R['meta'] = {'duration_s': round(dur, 2), 'size': f"{vs['width']}x{vs['height']}", 'fps': vs['r_frame_rate'],
                 'vcodec': vs['codec_name'], 'bitrate_kbps': round(int(info['format'].get('bit_rate', 0)) / 1000),
                 'audio': (au[0]['codec_name'] + f" {au[0].get('channels')}ch {au[0].get('sample_rate')}Hz") if au else 'none'}

    # ---- frames (30 fps, downscaled) into memory
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', video, '-vf', f'fps=30,scale={W}:{H}', '-f', 'rawvideo',
                          '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
    fs = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    if crop:
        fs = np.ascontiguousarray(fs[:, int(crop[1] * H):int(crop[3] * H), int(crop[0] * W):int(crop[2] * W)])
        H, W = fs.shape[1], fs.shape[2]
        R['crop_fractions'] = crop
    n = len(fs)
    g = fs.mean(axis=3, dtype=np.float32)
    diff = np.zeros(n, np.float32)
    diff[1:] = np.abs(g[1:] - g[:-1]).mean(axis=(1, 2))
    hist = []
    for f in fs:
        h = cv2.calcHist([cv2.cvtColor(f, cv2.COLOR_BGR2HSV)], [0, 1, 2], None, [8, 4, 4], [0, 180, 0, 256, 0, 256])
        hist.append(cv2.normalize(h, h).flatten())
    hd = np.zeros(n, np.float32)
    for i in range(1, n):
        hd[i] = cv2.compareHist(hist[i - 1], hist[i], cv2.HISTCMP_BHATTACHARYYA)
    thr = float(np.median(diff) + 6 * max(1.0, diff.std()))
    hard = [i for i in range(1, n) if diff[i] > thr and hd[i] > 0.25]
    # soft transitions: runs of frames with diff > mean+3.5 std, merged if <0.3 s apart
    sthr = float(diff.mean() + 3.5 * diff.std())
    ev, cur = [], None
    for i in range(1, n):
        if diff[i] > sthr:
            if cur and i - cur[1] <= 9:
                cur[1] = i
                cur[2] = max(cur[2], float(diff[i]))
            else:
                if cur:
                    ev.append(cur)
                cur = [i, i, float(diff[i])]
    if cur:
        ev.append(cur)
    R['motion'] = {
        'frames': n, 'mean_diff': round(float(diff.mean()), 2), 'median_diff': round(float(np.median(diff)), 2),
        'hard_cuts_s': [round(i / 30, 2) for i in hard], 'hard_cut_count': len(hard),
        'transition_events': [{'start_s': round(a / 30, 2), 'end_s': round(b / 30, 2), 'peak_diff': round(m, 1)} for a, b, m in ev],
        'transitions_per_10s': round(len(ev) / max(dur, 1) * 10, 1),
        'motion_per_second': [round(float(diff[s * 30:(s + 1) * 30].mean()), 1) for s in range((n + 29) // 30)],
        'brightness_per_second': [int(g[s * 30:(s + 1) * 30].mean()) for s in range((n + 29) // 30)],
        'first_frame_mean_brightness': int(g[0].mean()),
        'first_frame_detail_std': round(float(g[0].std()), 1),
        'first_frame_vs_frame_9_diff': round(float(np.abs(g[0] - g[min(9, n - 1)]).mean()), 1),
    }

    # ---- palettes
    samp = fs[::3]
    allpx = samp.reshape(-1, 3)
    R['palette_dominant'] = kmeans(allpx, 8)
    hsv = np.concatenate([cv2.cvtColor(f, cv2.COLOR_BGR2HSV).reshape(-1, 3) for f in samp])
    acc = allpx[(hsv[:, 1] > 130) & (hsv[:, 2] > 100)]
    R['palette_accent_saturated'] = kmeans(acc, 4) if len(acc) > 200 else []
    R['accent_pixel_share_pct'] = round(len(acc) / len(allpx) * 100, 2)
    lt = allpx[(hsv[:, 2] > 200) & (hsv[:, 1] < 70)]
    R['palette_light_text'] = kmeans(lt, 3) if len(lt) > 200 else []
    seg = []
    step = 150  # 5 s
    for a in range(0, n, step):
        px = fs[a:a + step:3].reshape(-1, 3)
        seg.append({'from_s': round(a / 30, 1), 'colors': kmeans(px, 4)})
    R['palette_per_5s'] = seg
    corners = {}
    for name, (ys, xs) in {'TL': (slice(0, 8), slice(0, 8)), 'TR': (slice(0, 8), slice(W - 8, W)),
                           'BL': (slice(H - 8, H), slice(0, 8)), 'BR': (slice(H - 8, H), slice(W - 8, W)),
                           'C': (slice(H // 2 - 4, H // 2 + 4), slice(W // 2 - 4, W // 2 + 4))}.items():
        corners[name] = hexc(np.median(fs[:, ys, xs].reshape(n, -1, 3).reshape(-1, 3), axis=0))
    R['background_corners_median'] = corners

    # ---- audio
    if au:
        e = sh(['ffmpeg', '-hide_banner', '-i', video, '-af', 'ebur128=peak=true', '-f', 'null', '-']).stderr
        def grab(pat):
            m = re.search(pat, e.split('Summary:')[-1])
            return float(m.group(1)) if m else None
        R['audio'] = {'lufs_integrated': grab(r'I:\s+(-?[\d.]+) LUFS'), 'lra_lu': grab(r'LRA:\s+([\d.]+) LU'),
                      'true_peak_dbfs': grab(r'Peak:\s+(-?[\d.]+) dBFS')}
        s = sh(['ffmpeg', '-hide_banner', '-i', video, '-af', 'silencedetect=n=-40dB:d=0.3', '-f', 'null', '-']).stderr
        R['audio']['silences'] = re.findall(r'silence_(start|end): ([\d.]+)', s)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-vn', '-ac', '1', '-ar', '16000', f'{out}/a16.wav'])
        import wave
        wv = wave.open(f'{out}/a16.wav')
        x = np.frombuffer(wv.readframes(wv.getnframes()), dtype=np.int16).astype(np.float32) / 32768
        sr = 16000
        spec = np.abs(np.fft.rfft(x)) ** 2
        fr = np.fft.rfftfreq(len(x), 1 / sr)
        tot = spec.sum() or 1
        R['audio']['spectrum_pct'] = {f'{a}-{b}Hz': round(float(spec[(fr >= a) & (fr < b)].sum() / tot * 100), 1)
                                     for a, b in [(0, 200), (200, 1000), (1000, 4000), (4000, 8000)]}
        hop = sr // 20
        rms = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x) - hop, hop)])
        R['audio']['loud_seconds_share_pct'] = round(float((rms > 0.02).mean() * 100), 1)
        if do_tr:
            try:
                from faster_whisper import WhisperModel
                m = WhisperModel('small', device='cpu', compute_type='int8')
                segs, _ = m.transcribe(x, word_timestamps=True)  # array input: path input breaks on some av versions
                words = []
                lines = []
                for sg in segs:
                    lines.append(f'{sg.start:.2f}-{sg.end:.2f} {sg.text}')
                    for w in sg.words:
                        words.append((round(float(w.start), 2), w.word.strip()))
                open(f'{out}/words.txt', 'w').write('\n'.join(lines) + '\n\n' + '\n'.join(f'{a} {b}' for a, b in words))
                R['speech'] = {'words': len(words), 'words_per_s': round(len(words) / max(words[-1][0] - words[0][0], 1), 2) if words else 0,
                               'first_word_s': words[0][0] if words else None,
                               'note': 'Whisper is approximate on dialects; confirm against on-screen text'}
            except Exception as ex:
                R['speech'] = {'error': str(ex)[:200]}

    # ---- sheets
    def tile(idx, name, cols, vid=None):
        rows = (len(idx) + cols - 1) // cols
        im = Image.new('RGB', (W * 2 * cols, H * 2 * rows))
        for k, i in enumerate(idx):
            t = Image.fromarray(cv2.cvtColor(cv2.resize(fs[i], (W * 2, H * 2)), cv2.COLOR_BGR2RGB))
            d = ImageDraw.Draw(t)
            d.rectangle([0, 0, 50, 12], fill=(0, 0, 0))
            d.text((2, 1), f'{i / 30:.2f}s', fill=(255, 255, 0))
            im.paste(t, ((k % cols) * W * 2, (k // cols) * H * 2))
        im.save(f'{out}/{name}')
    tile(list(range(0, min(n, 90), 6)), 'sheet_hook.png', 8)
    full = list(range(0, n, 15))
    for c, a in enumerate(range(0, len(full), 40)):
        tile(full[a:a + 40], f'sheet_full_{c + 1}.png', 8)
    top = sorted(ev, key=lambda e: -e[2])[:5]
    tr_idx = []
    for a, b, m in sorted(top):
        s0 = max(0, a - 3)
        tr_idx += [min(n - 1, s0 + 2 * k) for k in range(8)]
    if tr_idx:
        tile(tr_idx, 'sheet_trans.png', 8)

    json.dump(R, open(f'{out}/profile.json', 'w'), indent=1)
    L = [f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in R.items()]
    open(f'{out}/profile.txt', 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
