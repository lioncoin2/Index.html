"""Local speech-to-text with a time for every word (no audio leaves the machine).

Setup once:  python3 -m venv VENV && VENV/bin/pip install faster-whisper
Usage:       VENV/bin/python -I transcribe.py AUDIO.f32 [model] [lang] [--json captions.json]
  AUDIO.f32  16 kHz mono float32 (analyze.py writes it). Raw floats are used on
             purpose: some faster-whisper/PyAV version pairs fail to open mp3/mp4.
  model      default large-v3-turbo (good on Arabic dialects; ~1.6 GB download once)
  lang       default ar
Output lines:  [start-end] text   then   word@start ...
--json       also write the words as Remotion Caption objects
             ({text,startMs,endMs,timestampMs,confidence}), the format
             @remotion/captions and the template's Captions.tsx read.
Word starts at a segment boundary are often early; for scene cuts trust the
silence ends from analyze.py, and use word times for moments inside a line.
"""
import json, sys
import numpy as np
from faster_whisper import WhisperModel

args = sys.argv[1:]
json_out = None
if '--json' in args:
    i = args.index('--json'); json_out = args[i + 1]; del args[i:i + 2]
audio = np.fromfile(args[0], dtype=np.float32)
model = args[1] if len(args) > 1 else 'large-v3-turbo'
lang = args[2] if len(args) > 2 else 'ar'
m = WhisperModel(model, device='cpu', compute_type='int8')
segs, _ = m.transcribe(audio, language=lang, word_timestamps=True, beam_size=5)
caps = []
for s in segs:
    print(f'[{s.start:5.2f}-{s.end:5.2f}] {s.text.strip()}')
    print('   ' + ' '.join(f'{w.word.strip()}@{w.start:.2f}' for w in s.words))
    for w in s.words:
        caps.append({'text': ' ' + w.word.strip(), 'startMs': round(w.start * 1000),
                     'endMs': round(w.end * 1000), 'timestampMs': round((w.start + w.end) * 500),
                     'confidence': round(float(w.probability), 3)})
if json_out:
    with open(json_out, 'w', encoding='utf-8') as f:
        json.dump(caps, f, ensure_ascii=False, indent=1)
    print(f'wrote {len(caps)} words -> {json_out}')
