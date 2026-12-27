"""Break a video into things Claude can look at and measure.

Usage: python3 -I analyze.py VIDEO OUT_DIR [--fps 1]
Writes to OUT_DIR:
  meta.txt        duration, size, fps, audio present
  sheet_N.png     contact sheets (frames at --fps, 7 columns x 3 rows, ~21s each)
  scenes.txt      hard-cut times from ffmpeg scene detection
  silences.txt    pauses in the audio (where one spoken line ends and the next begins)
  audio.f32       16 kHz mono float32 audio, input for transcribe.py
Run it from outside OUT_DIR; it only reads VIDEO.
"""
import json, os, subprocess, sys

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    video, out = sys.argv[1], sys.argv[2]
    fps = float(sys.argv[sys.argv.index('--fps') + 1]) if '--fps' in sys.argv else 1.0
    os.makedirs(out, exist_ok=True)

    p = run(['ffprobe', '-v', 'error', '-show_entries',
             'format=duration,size:stream=codec_type,width,height,r_frame_rate',
             '-of', 'json', video])
    info = json.loads(p.stdout or '{}')
    dur = float(info.get('format', {}).get('duration', 0))
    with open(f'{out}/meta.txt', 'w') as f:
        f.write(json.dumps(info, indent=1))

    per_sheet = 21  # 7x3 tiles
    sheets = max(1, int((dur * fps + per_sheet - 1) // per_sheet))
    run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-vf',
         f'fps={fps},scale=240:-1,tile=7x3', '-frames:v', str(sheets), f'{out}/sheet_%d.png'])

    p = run(['ffmpeg', '-i', video, '-vf', "select='gt(scene,0.3)',showinfo", '-f', 'null', '-'])
    cuts = [l.split('pts_time:')[1].split()[0] for l in p.stderr.splitlines() if 'pts_time:' in l]
    with open(f'{out}/scenes.txt', 'w') as f:
        f.write('\n'.join(cuts) + '\n')

    has_audio = any(s.get('codec_type') == 'audio' for s in info.get('streams', []))
    if has_audio:
        p = run(['ffmpeg', '-i', video, '-af', 'silencedetect=noise=-35dB:d=0.18', '-f', 'null', '-'])
        lines = [l.split('] ', 1)[-1] for l in p.stderr.splitlines() if 'silence_' in l]
        with open(f'{out}/silences.txt', 'w') as f:
            f.write('\n'.join(lines) + '\n')
        run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-ac', '1', '-ar', '16000', '-f', 'f32le', f'{out}/audio.f32'])

    print(f'duration={dur:.2f}s sheets={sheets} cuts={len(cuts)} audio={has_audio} -> {out}')

if __name__ == '__main__':
    main()
