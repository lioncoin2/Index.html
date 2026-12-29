"""study.py VIDEO OUT_DIR [LANG]  first look at a reference film, one run (run setup.sh first):
frames/ (every frame, 854 wide, 30 fps), shots.json, sheet_*.jpg (one still every 1.5 s), words.json, script.txt, numbers.json (pace of words, shots, movement)"""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys,os,subprocess as sp,json,glob,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor as X
from PIL import Image,ImageDraw
V,O=sys.argv[1],sys.argv[2]; L=sys.argv[3] if len(sys.argv)>3 else None; os.makedirs(O+'/frames',exist_ok=True)
def frames(): os.path.exists(O+'/frames/f_0001.jpg') or sp.run(['ffmpeg','-v','error','-y','-i',V,'-vf','fps=30,scale=854:-2','-q:v','3',O+'/frames/f_%04d.jpg'],check=True)
def words():
    if os.path.exists(O+'/words.json'): return json.load(open(O+'/words.json')) # a second run only measures again
    from faster_whisper import WhisperModel
    sp.run(['ffmpeg','-v','error','-y','-i',V,'-ac','1','-ar','16000','-bitexact','-map_metadata','-1',O+'/a.wav'],check=True)
    seg,info=WhisperModel(os.environ.get('WHISPER','small'),device='cpu',compute_type='int8',cpu_threads=3).transcribe(np.frombuffer(open(O+'/a.wav','rb').read()[44:],np.int16).astype(np.float32)/32768,language=L,word_timestamps=True,vad_filter=True); return [dict(from_=round(s.start,2),to=round(s.end,2),text=s.text.strip(),words=[[w.word.strip(),round(w.start,2),round(w.end,2)] for w in s.words]) for s in seg]
with X(2) as e: a,b=e.submit(frames),e.submit(words); a.result(); S=b.result()
fs=sorted(glob.glob(O+'/frames/f_*.jpg'),key=lambda p:(len(p),p)); n=len(fs) # f_10000 comes after f_9999: films over 333 s
def small(p): return cv2.resize(cv2.imread(p,cv2.IMREAD_REDUCED_COLOR_4),(96,54)).astype(np.float32)
with X(4) as e: G=list(e.map(small,fs))
d=np.array([0]+[np.abs(G[i]-G[i-1]).mean() for i in range(1,n)]); far=np.array([np.abs(G[min(n-1,i+12)]-G[max(0,i-12)]).mean() for i in range(n)])
cuts=[0]
for i in np.argsort(-far):                       # a new shot: the picture 0.4 s later is a different one; whips and fades count
    if far[i]<max(26,np.median(far)*2.2): break
    if all(abs(i-c)>45 for c in cuts) and n-i>30: cuts.append(int(i))
cuts=sorted(cuts); shots=[dict(n=k+1,from_=round(c/30,2),to=round((cuts+[n])[k+1]/30,2),cut='hard' if k and d[max(0,c-6):c+7].max()>20 and d[max(0,c-6):c+7].max()>3*np.sort(d[max(0,c-6):c+7])[-2] else 'moved') for k,c in enumerate(cuts)]
json.dump(shots,open(O+'/shots.json','w'),indent=0); json.dump(S,open(O+'/words.json','w'),ensure_ascii=False)
open(O+'/script.txt','w').write('\n'.join(f"{s['from_']:7.2f}-{s['to']:6.2f}  {s['text']}" for s in S)); wn=sum(len(s['words']) for s in S); talk=sum(s['to']-s['from_'] for s in S); gaps=[round(S[i+1]['from_']-S[i]['to'],2) for i in range(len(S)-1)]; ln=[s['to']-s['from_'] for s in shots]
N=dict(seconds=round(n/30,1),words=wn,words_per_second_overall=round(wn/(n/30),2),words_per_second_talking=round(wn/max(talk,.1),2),words_per_sentence=round(wn/max(1,len(S)),1),pause_median=round(float(np.median(gaps)),2) if gaps else 0,shots=len(shots),shot_seconds_median=round(float(np.median(ln)),1),shot_seconds_longest=round(max(ln),1),still_share=round(float((d<.35).mean()),2)); json.dump(N,open(O+'/numbers.json','w'),indent=0); print(N)
ts=list(np.arange(0,n/30,1.5)); C=6
for p in range(0,len(ts),30):
    q=ts[p:p+30]; T=Image.new('RGB',(C*330,186*((len(q)+C-1)//C)))
    for k,t in enumerate(q): im=Image.open(fs[min(n-1,round(t*30))]).resize((330,186)); D=ImageDraw.Draw(im); D.text((4,2),f'{t:.1f}',fill='yellow',font_size=20); T.paste(im,((k%C)*330,(k//C)*186))
    T.save(f'{O}/sheet_{p//30}.jpg')
