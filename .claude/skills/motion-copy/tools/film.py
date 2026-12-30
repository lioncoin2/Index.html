"""One film = one folder: film.json (the plan), pictures/, voice/, sfx/, music/.   film.py COMMAND FOLDER [...]
 check   rules a plan must pass (exit 1 on errors)      assets  ORDER.md: every picture prompt + the voice text the user must make
 voice   read voice/*, find every line in it, cut and place it      build   plan -> engine data + sound
 still   FOLDER OUT.jpg T T ...   stills beside each other          render  FOLDER OUT.mp4 [FROM TO] [--draft]
 sound   FOLDER [VIDEO OUT.mp4]   the sound alone in seconds: .work/sound/ mix.wav, fx.wav (effects only), cues.json; with a video: the same picture with the new sound
 status  what is done and what is missing
 motion  FOLDER [VIDEO]   cause before effect, time to read, and with a video: still stretches and jumps
 cast    FOLDER [CHAPTER2 ...] [--write]   does every character, thing and name look the same everywhere? keeps cast.json
Pictures that do not exist yet appear as labelled boxes, so the whole film can be watched before any picture is made."""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys,os,json,re,glob,math,subprocess as sp,shutil,wave,difflib,copy
from concurrent.futures import ThreadPoolExecutor as X
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); C=os.path.expanduser('~/.cache/motion-copy'); cmd,D=sys.argv[1],os.path.abspath(sys.argv[2]); R=sys.argv[3:]
P=json.load(open(D+'/film.json')); FPS=30; LINES={l['id']:l for l in P['lines']}; ORDER=[l['id'] for l in P['lines']]
MF=D+'/voice/lines.json'; MEAS=json.load(open(MF)) if os.path.exists(MF) else {}
nw=lambda t:len(re.findall(r'\w+',re.sub('[\u064b-\u0652]','',t)))
RATE=P.get('wordsPerSecond',2.2)
TALL=P.get('h',1080)>P.get('w',1920); SW,SH=(720,1280) if TALL else (1280,720); CX,CY=SW//2,SH//2      # stage: 9:16 when h > w
sys.path.insert(0,S+'/tools'); import sfx
SFX=json.load(open(S+'/library/sfx/sfx.json')) if os.path.exists(S+'/library/sfx/sfx.json') else {}
if os.path.exists(D+'/sfx/sfx.json'): SFX.update({k:[{**q,'f':D+'/sfx/'+q['f']} for q in v] for k,v in json.load(open(D+'/sfx/sfx.json')).items()})   # sounds of this film alone
def dur(l): return MEAS[l['id']]['len'] if l['id'] in MEAS else l.get('sec') or max(1.0,nw(l['text'])/RATE)
def timeline():
    t=P.get('start',.8); T={}
    for sc in P['scenes']:
        sc['_from']=0 if sc is P['scenes'][0] else t; t=sc['_from']+(P.get('start',.8) if sc is P['scenes'][0] else sc.get('before',.35))
        for i in sc['lines']: l=LINES[i]; T[i]=(t,t+dur(l)); t=T[i][1]+l.get('gap',.35)
        t+=sc.get('after',0); sc['_to']=t
        if sc.get('sec') and t-sc['_from']<sc['sec']: t=sc['_to']=sc['_from']+sc['sec']
    return T,t
INSIDE=set()
def moment(v,sc,T,where):
    if not isinstance(v,str): return v
    m=re.fullmatch(r'([\w-]+?)(\.end)?(?::([^+]+?))?\s*([+-]\s*[\d.]+)?',v.strip())
    if not m or m[1] not in T: raise SystemExit(f'{where}: time "{v}" is not understood. Use 1.5, "l3", "l3+0.4", "l3.end-0.2" or "l3:word"')
    a,b=T[m[1]]; t=b if m[2] else a
    if m[3]:
        w=MEAS.get(m[1],{}).get('words'); tx=LINES[m[1]]['text']; q=tx.find(m[3])
        if q<0: raise SystemExit(f'{where}: "{m[3]}" is not in line {m[1]}')
        if (q and tx[q-1].isalnum()) or (tx[q+len(m[3]):][:1].isalnum() and re.search(r'(?<!\w)'+re.escape(m[3])+r'(?!\w)',tx)): INSIDE.add(f'{where}: cue "{m[3]}" of {m[1]} is found inside another word ("{tx[max(0,q-6):q+len(m[3])+6]}"), so it comes too early; write a longer phrase')
        k=len((tx[:q]+'x').split())-1; t=a+(w[k] if w and k<len(w) else (b-a)*q/len(tx))
    return round(t+float((m[4] or '0').replace(' ',''))-sc['_from'],3)
TK={'t','sickAt','sharpAt','labelAt','at','from','to','partAt','hotAt','lossAt','raysAt','safeAt','healAt','netAt','lightAt','jamAt','openAt','capAt','endAt','goldAt','litAt','headsOut','hereAt','signAt','hotEnd','badAt','goodAt','flagAt','holeAt','beamsAt','wakeAt','dryAt','swipeAt','paperOut','drawAt','slideAt','cleanAt','dotAt','popAt','mummyAt'}
def walk(o,sc,T,w):
    if isinstance(o,dict): return {k:(moment(v,sc,T,w) if k in TK or (isinstance(v,str) and k.endswith('At')) else [moment(q,sc,T,w) for q in v] if k=='cues' else walk(v,sc,T,w)) for k,v in o.items()}
    return [walk(x,sc,T,w) for x in o] if isinstance(o,list) else o
def tracks():
    r={}
    for f in glob.glob(S+'/library/tracks/*.json')+glob.glob(D+'/tracks/*.json'): r.update(json.load(open(f))['tracks'])
    return r
def bodies(): return json.load(open(S+'/library/bodies.json'))['bodies'] if os.path.exists(S+'/library/bodies.json') else {}
def pics():
    from PIL import Image
    r={}
    for n,p in P['pictures'].items():
        f=p.get('file',n+'.png'); q=f'{D}/pictures/{f}'; e=os.path.exists(q); r[n]=dict(file='film/'+f,label=p.get('label',n),ratio=p.get('ratio',1),ready=e)
        if e: r[n]['w'],r[n]['h']=Image.open(q).size
    return r
def kind_events(M={}):
    if not M: p=S+'/library/kind_events.json'; M.update(json.load(open(p))['kinds'] if os.path.exists(p) else {'':[]})
    return M
def worlds(): return json.load(open(S+'/library/worlds.json'))
THINGS={k for f in glob.glob(S+'/engine/src/things/*.tsx') for z in [open(f).read()] for k in re.findall(r'^ (\w+):\(\{',z,re.M)+[x for c in re.findall(r'^export const \w+Colors:any=\{([^}]*)\}',z,re.M) for x in re.findall(r'(\w+):',c)]}
def used(o,k):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k: yield from (b if isinstance(b,list) else [b])
            elif a==k+'s' and k=='img': yield from b
            else: yield from used(b,k)
    elif isinstance(o,list):
        for a in o: yield from used(a,k)
def events(sc):
    """moments in a resolved scene when the viewer sees something new"""
    E=[0]
    L=list(sc['layers'])
    for l in L:
        L+=l.get('layers',[])
        for k in ('in','out'):
            if isinstance(l.get(k),dict): E.append(l[k].get('at',0) or 0)
        E+=[h['at'] for h in l.get('hits',[])]+[d['from'] for d in l.get('do',[])]+[h['at'] for h in l.get('waves',[])]
        if l.get('body'): E+=list(range(int(sc['to']-sc['from'])+1))
        E+=[k['t'] for k in l.get('open',[])[1:]]+([l['sharpAt']] if 'sharpAt' in l else [])
        for q in l.get('series',[]): E+=[k['t'] for k in q['go']]
        if l.get('sweep'): E+=[l['sweep']['at']+x for x in range(int(l['sweep'].get('d',3))+1)]
        if isinstance(l.get('fill'),dict): E+=[(l['fill'].get('at') or 0)+x for x in range(int(l['fill'].get('d',3))+1)]
        if l.get('kind')=='braid': g=l.get('go',[[0,0],[5,1]]); E+=[g[0][0]+x for x in range(int(g[-1][0]-g[0][0])+1)]+[g[-1][0]] # its lines grow without a stop
        if isinstance(l.get('lean'),list): E+=[l['lean'][0]+x for x in range(int(l['lean'][1])+1)] # tilts further and further
        if l.get('kind') in('storm','islands'): E+=[k[0 if l['kind']=='storm' else 2] for k in l.get('strikes',[])+l.get('hitList',[])]
        if l.get('kind') in('strata','board'): E+=[k[3] for k in l.get('names',[])]+[k[6] for k in l.get('cards',[]) if len(k)>6]+[x for w in [l.get('way')] if w for x in range(max(0,int(w[3])),int(w[4])+1)]
        if l.get('kind')=='flow': E+=[k[0] for k in l.get('edgeKeys',[])]
        # whole pictures that carry their own story: the times are those at which they are drawn to change
        E+={'cellwall':[.93,3.08,3.78,5.23,6.28,7.23,8.23],'colossus':[.35,1.43,3,4.3,6.3,8.3,9.4,11.4,14,17,19.6]}.get(l.get('kind'),[])
        Q=l.get('cues') or []; Q=Q.values() if isinstance(Q,dict) else Q; E+=[c+x for c in Q if isinstance(c,(int,float)) for x in (0,1.2,2.4)]
        if not Q: E+=kind_events().get(l.get('kind'),[]) # measured on its practice film (tools/beats.py)
        k=l.get('kind'); n=int(sc['to']-sc['from'])+1
        E+={'flagjump':[.3,1.1,2,2.8],'yearroad':[.1,1.5,3,4.2],'windowtown':[.1,.7,1.4,2.2,3.6],'hundred':[.1,1.0,2.4,3.4],'laundry':[.1,.9],'duo':[.1]}.get(k,[])
        if k=='doubling': E+=[l.get('fromAt',5)+x for x in range(n) if x<8]
        if k=='doubling' and 'watchAt' in l: E+=[l['watchAt']+2.6]
        if k=='askdesk': E+=[l.get('typeAt',.1)+x for x in range(int(len(l.get('text',''))/l.get('cps',15))+1)]
        if k=='typepage': E+=[l.get('typeAt',0)+x*1.5 for x in range(6)]
        if k=='askline': E+=[l.get('textAt',0)+x for x in(-.2,.6,1.5)]+[l[q] for q in('pulseAt',) if q in l]
        E+=[l[q] for q in('nameAt','plateAt','watchAt','ballAt','redAt','swapAt','numAt','whoAt','whyAt','barAt','x2At','monthsAt','pressAt','zoomAt','noticeAt','doseAt','dummyAt','countAt','goodAt') if isinstance(l.get(q),(int,float))]
        E+={'flashwall':[.72,1.62,2.05,2.6,3.1,3.7,4.5,5.6,7.05,8.2],'flaghill':[.1,1.4,2.6,3.5,4.0,4.4,5.1,6.0],'bodyball':[.1,.6,1.6,2.5,3.0,3.6,4.4,5.1,5.8,6.5,7.4,8.8,9.7,10.6,11.1,12.1,12.8,14.2,15.3,16.4,17.4],'redtree':[0.2, 1.2, 2.3, 3.1, 4.1, 5.5, 6.9, 7.3, 8.5, 9.4],'crowdpillar':[0.1, 1.5, 2.95, 4.95, 6.1, 7.2, 8, 9, 9.6, 10.8, 12.1, 12.6, 13.0, 13.8, 14.4],'threestage':[0.1, 1.2, 2.3, 3.4, 4.6, 5.55, 6.1, 7.5, 8.7],'knotnet':[0.1, 1.2, 2.1, 2.9, 3.7, 4.6],'twocut':[0.1, 0.9, 1.35, 1.95, 2.3, 4.05, 4.35, 4.88, 5.3, 6.5, 7.55, 8.05, 9.3, 9.6, 10.6, 11.2, 11.8, 12.3],'callers':[0.1, 0.5, 1.28, 1.66, 3, 3.98, 4.8, 5.3, 5.6, 5.98, 6.45, 7.2],'skullgate':[0.1, 1.4, 2.6, 3.7, 4.6, 5.2, 6.6, 7.2, 8.4, 9.2],'xraycables':[0.25,0.5,1.2,1.5,1.9,2.05,2.2,2.34,2.5],'brainnight':[0.4,0.75,1.2,1.85,2.6,3.65,4.0,4.4,5.2,5.8],'netflood':[0.9,2.12,2.5,2.9,3.3],'halfturns':[0.5,0.8,1.5,2.5,2.95,3.2,4,4.9,5.1],'globetap':[0.0,0.6,1.2],'lakerain':[0.4,1.2,2.8,2.95,4.1,4.55,5.2,5.3,5.95,6.8],'pipestank':[0.05,0.17,1.4,2.3,3.3,4.3,5.12,5.6,6.07,6.45,6.8],'aquifersink':[0.1,0.5,1.6,2.6,3.6],'meterday':[0.22,0.5,1,2.2,3.2,4.4],'ringplaces':[0.05,0.42,0.9,1.75,2.15,2.45,3.4],'globefill':[0.7,1.6,2.6,3.4,4.4],'blastsky':[0.07,0.4,0.8,1.4,2.1,2.8],'glowhook':[0.4,1.2,2.1,2.56,3.0,3.6],'organdive':[0.17,2.02,2.4,2.77,3.57,4.62,4.99,5.22,6.22,6.57,6.97,8.12,8.67,9.22,9.97,10.23,10.77,11.29,12.17,12.77,13.22,13.49,14.82,15.37,15.92,16.19,16.97],'eggchoice':[0.4,0.9,1.6,2.25,2.8,3.3,3.55,4.22,4.8,5.5],'wallgrow':[1.2,1.55,3.25,3.9,4.8],'emptybars':[0.42,0.82,2.02,2.92,4.07,5.47,5.97,6.22,6.77,7.07,7.77],'patternsit':[1.0,2.5,3.5,4.4,4.8,5.2,6.35,8.0],'bulbhits':[0.73,1.83,2.73,3.03,3.55,4.43,5.13],'cloudrise':[0.98,2.33,2.88,3.31,3.71,4.01,4.63,5.13,6.13],'medfall':[0.3,0.6,0.95,1.73,2.15],'crowdlens':[1.33,2.83,4.73,4.98,5.58,6.33],'tablehook':[.15,.5,.95,1.75,2.35],'starnet':[.42,.86,1.2,1.62,1.9],'driftoff':[.5,.8,1.6,2.6,3.6,4.6,5.6],'dropwhirl':[.05,.35,1.25,2.5,3.67],'tripdive':[.5,1.17,1.5,2.3,3.4,4.0,4.5,5.35,6.5,7.5],'ballmix':[.75,1.05,1.3,2.6,3.05],'isomaze':[.3,.85,3.0,5.4,5.75,8.1],'threeplot':[1.1,1.9,2.6,3.7,5.0,5.35,7.6,8.33,8.9,9.4,9.8,10.55,11.4],'hushcrowd':[1.8,3.75,5.0,5.95,7.3],'foldercard':[.22,1.2,3.1,3.95,4.3],'gatenight':[1.05,2.0],'twinname':[1,2,3,4.0,4.75,5.9,6.7,7.35,8.45,9.9,10.7,11.85,12.7,13.95,15.0],'flagrow':[1.5,3.55,4.9,6.5,8.0,10.1,11.95,14.6],'peekback':[.4,2.2],'bookhall':[1],'lampword':[.72,1.2,2,3.95,4.75,5.95],'typemask':[2,4.1,6.5],'decode':[1.5,2.7,5.2,6.4,7.2,9.6],'towerjudge':[2.2,3.1,5.0],'framerow':[1.25,2.9,4.4],'grower':[.3,1.3,2,5.5,6.3,7.1,8,9.5,11.5,13,16],'beast':[1,2],'hollow':[1.4,3.4],'coder':[1,1.7],'quest':[.6,2.4,5.9,7.6,12.4,13.4,19.7,22.5],'dollroom':[.45,8.2],'kneel':[.75,2.8,3.85],'goldfruit':[.45,.72],'goldhug':[.5],'seatrip':[.1,2.6,3.8,4.8,6.2,7.6,8.3,9.6,11],'race':[.3,.8,1.1],'cupfinish':[.06,.7],'podium':[.13,.35,1,2.6,3.9],'harbor':[1.3,2.9,4.8,7,8.4,9.8,11],'knot':[.3,.55,1.1,2.6,5.9,8.9,9.5],'classroom':[.6,1.6,2.75,5.1,5.6,6.2],'rowswarm':[.2,.5,2,2.95,3.6,4.3,5.47,6.77],'judge':[1.3,2.6,4.3,6.7,8.5],'joyrays':[.4,1.6,2.8,4],'belly':[.9,2.4,3.7,6],'alarmwin':[.12,.45,.95,2.9,3.5],'nighthacks':[.6,.9,3.0],'cubetricks':[.3,1.35,1.9,2.1,8.6,12.65],'slyeye':[.3,1.1,2.3],'mazequad':[.45,.95,2.4,4.1,5.3,6.6,7.65,10.2,12.4,14,16.2,18.3,19.2],'mazequadcheat':[.3,1.0,1.65,1.9,2.9,3.4,4.05,4.6,5.3,6.1],'judgeburn':[.1,.2,.5],'lightpillar':[.3,.8,1.7,3,5.1,6.6,7.9,8.7,10.4],'bigmind':[.1,.7,1.3,2.4,3.6,4.0,5.2],'mirrorweb':[.45,1.3,2.5,4,5,6,7.8,9.2,10.5,12.5,14],'gamecard':[.9,2.0,2.9,4.6,5.45,6.0],'redeye':[.9,1.5,2.4,3.4,4.4,5.3],'splitnet':[.5,1.95,2.5,3.1,3.6,5.5,7.6,9.4],'hideaway':[.1,.36,.76,2.2,2.45,4.0,4.3],'sixpick':[1.35,4.3,4.5,4.8,5.2],'hexgate':[.6,1.4,2.7,4.0,5.2,6.5,8],'rulebox':[.8,2.8,4.2,5.6],'goldrain':[1.3,2.0],'mazewatch':[.9,1.55,2.2,2.85,3.6,4.6,6.6,7.4,8.2],'tether':[1.2,2.4,3.5,4.3,5.2,5.8,6.4,7.3,10,11,12,13,14,15],'overheard':[.1,.5,1.0,2.0,3.2],'roster':[],'folderpath':[.05,1.2,2.0,2.5,3.3,4.5,5.6],'heartnote':[.9,1.1,2.2],'postbox':[.4,.9,1.05,1.2,1.5,2.6,3.7,4.4,4.7,6.75,7.4,8.0,9.6,11.0],'checklist':[.9,2.0],'nameplate':[.4,2.6,5.0,7.5,9,10.5,12,13.4,14.6,16,17.2],'serverhall':[.6,1.4,2.8,3.5,4.4,5.4,6.4,7.4],'serverzoom':[.6,1.4,2.8,3.5,4.4,5.4,6.4,7.4],'crowdgrow':[.7,1.25,1.7,2.6,4.2,7.6,8.6,9.6,10.4],'threescreens':[.6,1.5,2.4,6.4,8.4],'eyewall':[.5,1.1,1.7,2.4,4.2]}.get(l.get('kind'),[])
        if l.get('kind')=='overheard' and l.get('ltr'): E+=[.36+sum(map(len,l.get('say',[])[:j]))/l.get('cps',22) for j in range(len(l.get('say',[]))+1)]
        if l.get('kind')=='cardlesson': E+=[c[0]+d for c in l.get('cardsAt',[[.5],[2.3],[6.0]]) for d in(0,.45,1.05)]+[l.get('rush',[3.9,5.9])[0]+x*.5 for x in range(5)]
        if l.get('kind')=='firsttalk': p=l.get('stepsAt',2.7); E+=[max(0,q[2]) for q in l.get('chat',[])]+[p,p+.75,p+1.07,p+1.39,p+1.75]
        # forces of nature: their own measured moments (things/nature.tsx, library/nature.json)
        if k=='blast': p=l.get('pace',2.4); E+=[l.get('at',.6)+x/p for x in(0,1.1,3.4,6,8.5)]
        if k=='lavafount': E+=[l.get('at',0),l.get('at',0)+.7,l.get('at',0)+1.4,l.get('at',0)+2.9]
        if k=='geyser': p=l.get('pace',4); E+=[l.get('at',.5),l.get('at',.5)+4.4/p,l.get('at',.5)+11/p,l.get('waterAt',l.get('at',.5)+17/p)]
        if k=='flier': E+=[l.get('flyAt',1)-.5]+[l.get('flyAt',1)+l.get('beat',.7)*i for i in range(12)]
        if k=='liftoff': p=l.get('pace',3.4); E+=[l.get('at',1)+x/p for x in(2,8,14,20,27)]
        if k=='sunstorm': E+=[l.get('at',1.8)+x+l.get('again',4.2)*i for i in range(9) for x in(0,1.3)]
        if k=='cupflame' and 'outAt' in l: E+=[l['outAt']+l.get('outD',6)*x for x in(0,.26,.55,.85)]
        if k=='twinholes' and 'closer' in l: E+=[q[0] for q in l['closer']]
        if l.get('kind')=='kidney': E+=[v for v in(l.get('cutAt'),l.get('sickAt')) if v is not None]
        if l.get('kind')=='jetengine': E+=[max(0,l.get('fireAt',0))]+([l['boostAt']] if 'boostAt' in l else [])
        if l.get('kind')=='octopus': E+=[v for v in(l.get('changeAt'),) if v is not None]
        if l.get('kind')=='priceweight': E+=[q[0]+d for q in l.get('rounds',[[.5,1],[1.7,6],[3.2,20],[5.0,48]]) for d in(0,.45)]+[l.get('emptyAt',7)]
        if l.get('kind')=='fearshadow': E+=[l.get('growAt',.7)+d for d in(0,1.7,3.2)]+[v for v in(l.get('seeAt'),) if v is not None]
        if l.get('kind')=='moviemonster': E+=[.8,l.get('shrinkAt',1),l.get('offAt',1.95),l.get('offAt',1.95)+.25,l.get('dropAt',3.95)]
        if l.get('kind')=='sametask': E+=[.45,l.get('splitAt',2.2)]+[l.get('doAt',2.8)+x*.5 for x in range(3)]+[l.get('manAt',4.7)+x*.5 for x in range(3)]+[l.get('stampAt',6.3),l.get('stampAt',6.3)+.55]
        if l.get('kind')=='typepage': E+=[.12,l.get('typeAt',.8),l.get('typeAt',.8)+1,l.get('pushAt',3.3)]
        if l.get('kind')=='digitwall': c=l.get('countAt',4.3); E+=[.35,1.2,l.get('numAt',2.1),c-.1,c+.7,c+1.25,c+1.75,c+3]
        if l.get('kind')=='twomonths': E+=[l.get('titleAt',.5),l.get('titleAt',.5)+1,l.get('monthsAt',3.1)]+[l.get('runAt',3.9)+x*.5 for x in range(int(2*l.get('runD',1.7))+2)]
        if l.get('kind')=='trainer': E+=[l.get(k,d) for k,d in(('zoomAt',1.5),('inAt',2.7),('wrongAt',4.4),('fixAt',5.8),('againAt',11.9),('knowAt',13.4))]+[l.get('inAt',2.7)+.7]+[l.get('rushAt',7.8)+x*.5 for x in range(int(2*(l.get('rushEnd',11.5)-l.get('rushAt',7.8)))+1)]
        if l.get('kind')=='nextword': E+=[q['t']+d for q in l.get('steps',[]) for d in(0,q['d'])]
        if l.get('kind')=='feeders': E+=[q+d for q in l.get('gifts',[1.3,2.7,4.1]) for d in(0,1.05)]
        if l.get('kind')=='mirroreye': E+=[.35,1.0,2.0,l.get('askAt',3.4),l.get('askAt',3.4)+.6,l.get('askAt',3.4)+2.1]
        E+=[x[a] for q in('flags','marks') if isinstance(l.get(q),list) for x in l[q] if isinstance(x,dict) for a in('t','yearAt','tagAt','burst') if a in x]+([x[0] for x in l.get('slide',[])] if l.get('kind')=='fakescale' else [])
        if l.get('kind') in('askdesk','eyeend','duo','clearroom','askline','guessers','cointoss','flagjump','yearroad','windowtown','hundred','lungsearch','trial','doubling','laundry','flashwall','flaghill','bodyball','redtree','crowdpillar','threestage','knotnet','twocut','callers','skullgate','xraycables','brainnight','netflood','halfturns','globetap','lakerain','pipestank','aquifersink','meterday','ringplaces','globefill','blastsky','glowhook','organdive','eggchoice','wallgrow','emptybars','patternsit','bulbhits','cloudrise','medfall','crowdlens','tablehook','starnet','driftoff','dropwhirl','tripdive','ballmix','isomaze','threeplot','hushcrowd','foldercard','gatenight','twinname','flagrow','peekback','bookhall','lampword','typemask','decode','towerjudge','framerow','niche','council','shaft','laptop','nerves','askbar','chatty','grower','hollow','beast','fakescale','flagline','mirrorweb','coder','quest','pixelcard','dollroom','kneel','goldfruit','goldhug','seatrip','race','cupfinish','podium','harbor','knot','classroom','rowswarm','judge','joyrays','belly','alarmwin','nighthacks','cubetricks','slyeye','mazequad','judgeburn','lightpillar','bigmind','gamecard','redeye','splitnet','hideaway','serverhall','serverzoom','crowdgrow','threescreens','eyewall','sixpick','hexgate','rulebox','goldrain','mazewatch','tether','nameplate','overheard','roster','folderpath','heartnote','postbox','checklist'):
            E+=[l[a] for a in('lightAt','burstAt','climbAt','sayAt','whiteAt','nameAt','nameOut','typeAt','pressAt','breakAt','lidAt','windAt','darkAt','lineAt','eyeAt','tagAt','mazeAt','flagAt','goAt','foundAt','toolAt','armsAt','foldAt','badAt','askAt','askOut','replyAt','replyOut','sweepAt','doneAt','handAt','touchAt','goldAt','titleAt','cupAt','hitAt','yearAt','foldAt','closeAt','writeAt','manyAt','guestAt','solveAt','payAt','turnAt','openAt','sumAt','buttonAt','shrugAt','flatAt','rubAt','l1At','l2At','l3At','backAt','boomAt','redAt','splitAt','illAt','allAt','bodyAt','boxAt','moreAt','airAt','nearAt','rayAt','textAt','textOut','thirdAt','break1','break2','break3','ringAt','wipeAt','folderAt','rulesAt','rosterAt','letterAt','pathAt','noteAt','fillAt','rowAt','gridAt') if isinstance(l.get(a),(int,float))]+l.get('strikes',[])+l.get('winAt',[])+[q[1] for q in l.get('ticks',[])]+([l['rosterAt']+i for i in(1.4,1.9,2.4,3.4)] if 'rosterAt' in l else [])+[x['at']+i for x in l.get('says',[]) for i in(0,x.get('d',1.4))]
            if l['kind']=='council' and 'burstAt' in l: E+=[l['burstAt']+.7,l['burstAt']+2.6] # floods with light, the last lumps grow
            if l['kind']=='shaft' and 'climbAt' in l: E+=[l['climbAt']+x for x in(1.1,1.7,3.5)]
            if l['kind']=='chatty': E+=[6.35]+[x['at']-.3 for x in l.get('says',[])[1:]] # happy eyes; the old answer is pushed up
            if l['kind']=='askbar': E+=[l.get('typeAt',.5)+x for x in range(int(len(l.get('text',''))/l.get('cps',8))+1)] # letter by letter
        if l.get('kind')=='maze' and l.get('go'): E+=[l['go'][0]+x for x in range(int(l['go'][1]-l['go'][0])+1)]
        for a,d in(('drawAt',l.get('drawD',2.6)),('cleanAt',l.get('cleanD',3.6))): # grows step by step
            if isinstance(l.get(a),(int,float)): E+=[l[a]+x for x in range(int(d)+2)]
        for a in('tube','slide','pull','bob','a','p'): # own ways inside a whole picture
            if isinstance(l.get(a),list): E+=[k[0] for k in l[a] if isinstance(k,list)]
        if l.get('kind')=='visor': E+=[m[2] for m in l.get('marks',[])]
        if l.get('kind')=='crystals' and isinstance(l.get('crackAt'),(int,float)): E.append(l['crackAt'])
        if l.get('kind')=='horde' and isinstance(l.get('badAt'),(int,float)): E+=[l['badAt']+j*.5 for j in range(int(2*(l.get('badStep') or .1)*max(l.get('cols') or 9,l.get('rows') or 5))+1)]
        if l.get('kind') in('net','horde','store','bitcloud') and (l.get('d') or l.get('step')): E+=[(l.get('at') or 0)+x for x in range(int(l.get('d') or 1)+1)]
        if l.get('kind')=='store' and isinstance(l.get('badAt'),(int,float)): E+=[l['badAt']+x for x in range(int(l.get('badD',3))+1)]
        if l.get('kind')=='thought': E+=[(l.get('at') or 0)+.9+x*2 for x in range(int(len(l.get('text',''))/l.get('cps',20)/2)+1)] # words appear letter by letter
        if isinstance(l.get('sickAt'),(int,float)): E+=[l['sickAt']+x for x in range(int(l.get('sickD',1.2))+1)] # spreads: new spots all the time
        E+=[p[-1] for p in l.get('spots',[])+l.get('patches',[]) if len(p)>3]+[p[3] for p in l.get('items',[]) if len(p)>3]
        if l.get('type')=='ribbon': E+=[(l.get('at') or 0)+x for x in range(int(l.get('d',2))+1)]
        E+=[l[k] for k in ('at','partAt','hotAt','lossAt','sickAt','raysAt','safeAt','healAt','lightAt','jamAt','openAt','capAt','goldAt','litAt','hereAt','signAt','hotEnd','badAt','goodAt','flagAt','holeAt','beamsAt','wakeAt','dryAt','swipeAt','paperOut','slideAt','dotAt','popAt','mummyAt') if isinstance(l.get(k),(int,float))]
        for K in [l.get('keys',[])]+list((l.get('pose') or {}).values()): E+=[k['t'] for k,j in zip(K,K[1:]) if any(k.get(p)!=j.get(p) for p in 'xysro' if p in j)]
        if l.get('track'): E+=[x*1.5 for x in range(int((sc['to']-sc['from'])/1.5)+1)]
    c=sc.get('camera',[]); E+=[k['t'] for k,j in zip(c,c[1:]) if any(abs((k.get(p) or 0)-(j.get(p) or 0))>(.04 if p=='s' else 25) for p in 'xys' if p in j)]
    return sorted(e for e in E if 0<=e<=sc['to']-sc['from'])
def resolve():
    T,end=timeline(); out=[]
    for sc in P['scenes']:
        q=walk({k:v for k,v in sc.items() if not k.startswith('_') and k not in('lines','why','before','after','sec')},sc,T,'scene '+sc['id']); q['from'],q['to']=round(sc['_from'],3),round(sc['_to'],3)
        j=q.get('join'); q['lead']=(j.setdefault('d',.6)/2 if j and j['type']!='cut' and out else 0); q.setdefault('layers',[]); out.append(q)
        if q.get('world') in worlds(): q.setdefault('bg',worlds()[q['world']]['bg'])
    out[-1]['to']=round(end+P.get('tail',.6),2); return T,out,out[-1]['to']
KINDS={'image','rig','label','text','count','icons','bar','chart','line','ring','glow','shade','specks','clouds','row','lens','svg','window','crowd','ribbon','lines','tentacles','rays','object','speech'}
MOVES={'fade','pop','rise','drop','up','left','right','swing','zoom','grow','wide','cut'}; JOINS={'cut','fade','whip-down','whip-up','whip-left','whip-right','through','iris','slant','wipe','portal','bolt'}
def check(quiet=False):
    E,W=[],[]; T,sc,end=resolve(); K=tracks(); seen=[i for s in P['scenes'] for i in s['lines']]
    W+=sorted(INSIDE)
    if seen!=ORDER: E.append('scenes must use every line once, in order; differs near '+str(next((a,b) for a,b in zip(seen+[None],ORDER+[None]) if a!=b)))
    for l in P['lines']:
        r=nw(l['text'])/dur(l); 
        ar=P.get('lang','ar')=='ar'               # English words are shorter than Arabic ones; three short words say nothing about pace
        if r>(3.0 if ar else 4.5) and (ar or nw(l['text'])>6): E.append(f"{l['id']}: {r:.1f} words a second cannot be spoken clearly (aim {'1.8-2.6' if ar else '2.3-3.4'})")
        if nw(l['text'])>18: W.append(f"{l['id']}: {nw(l['text'])} words; one breath is about 14")
        if (re.search(r'[0-9٠-٩]|بالمية|بالمئة|مليون|مليار|ألف|نص |ثلث|ربع',l['text']) or l.get('fact')) and not (l.get('fact') or {}).get('source'): E.append(f"{l['id']}: has a number or fact without fact.source")
        if (l.get('fact') or {}).get('source') and not l['fact']['source'].startswith('http'): E.append(f"{l['id']}: fact.source must be the address of the page that was read")
    if '/motion-copy/example/' not in os.path.abspath(D)+'/' and not P.get('before_parts'):   # no scene from an empty page: STYLE.md
        import parts; E+=parts.gate(D)
    last=[]; PULSE=json.load(open(D+'/pulse.json')) if os.path.exists(D+'/pulse.json') else {}
    for s,src in zip(sc,P['scenes']):
        n='scene '+s['id']; L=s['to']-s['from']
        for q in src.get('sound',[]):
            if q.get('kind') not in SFX and q.get('kind') not in sfx.DES and q.get('kind') not in ('whoosh','boom','pop','tick','riser') and not glob.glob(f"{D}/sfx/{q.get('kind')}.*"): E.append(f"{n}: no sound called {q.get('kind')}, there are: {' '.join(sorted(SFX))}")
        if not src.get('why'): E.append(n+': no "why" (what the viewer must understand or feel here)')
        if s.get('world') and s['world'] not in worlds(): E.append(f"{n}: no colour world {s['world']}, there are: {' '.join(worlds())}")
        if (s.get('join') or {}).get('type','cut') not in JOINS: E.append(f"{n}: unknown join {s['join']['type']}")
        flat=[]
        def open_up(L):
            for q in L: flat.append(q); open_up(q.get('layers',[]))
        open_up(s['layers'])
        for i,l in enumerate(flat):
            w=f"{n} layer {i} ({l.get('id') or l.get('type')})"
            if l.get('type') not in KINDS: E.append(w+': unknown type'); continue
            for k in('in','out'):
                if isinstance(l.get(k),dict) and l[k].get('type') not in MOVES: E.append(f"{w}: unknown move {l[k].get('type')}")
            if l['type']=='object' and l.get('kind') not in THINGS: E.append(f"{w}: no such object {l.get('kind')}, there are: {' '.join(sorted(THINGS))}")
            if l.get('track') and l['track']['id'] not in K: E.append(f"{w}: no measured track {l['track']['id']}")
            if l.get('body') and l['body']['id'] not in bodies(): E.append(f"{w}: no measured body {l['body']['id']}")
            if l['type']=='rig' and l.get('rig') not in P.get('rigs',{}): E.append(f"{w}: no rig {l.get('rig')}")
            if l['type'] in('label','text','speech'):
                if nw(l['text'])>7: W.append(f'{w}: {nw(l["text"])} words on screen, keep to 6')
                x,y=l.get('x',CX),l.get('y',CY); half=len(l['text'])*l.get('size',32)*.27
                if l.get('depth',1)==0 and not(half+20<x<SW-20-half and 35<y<SH-30): W.append(w+': text may leave the picture')
        def cam(t,p,d):
            k=[q for q in s.get('camera',[]) if p in q]
            if not k: return d
            for a,b in zip(k,k[1:]):
                if a['t']<=t<b['t']: return a[p]+(b[p]-a[p])*(t-a['t'])/(b['t']-a['t'])
            return k[0][p] if t<k[0]['t'] else k[-1][p]
        for l in s['layers']:
            ok=[k['o'] for k in l.get('keys',[]) if 'o' in k]
            if ok and not any(ok): E.append(f"{s['id']}: {l.get('id',l['type'])} is never visible: every key with o is 0; give the first key o 1")
            if l['type'] not in('label','text','count','bar','icons','chart') or l.get('track') or l.get('keys') or l.get('leaves'): continue
            d=l.get('depth',1); hw=(l.get('w',300)*l.get('s',1)/2 if l['type'] in('bar','chart') else l.get('cols',7)*l.get('gap',40)/2 if l['type']=='icons' else len(str(l.get('text',l.get('to'))))*l.get('size',32 if l['type']=='label' else 44)*.26*l.get('s',1)); t0=max(0,(l.get('in') or {}).get('at',l.get('at',0)) or 0)+.4; t1=min(L,(l.get('out') or {}).get('at',L)); t=t0
            while t<=t1:
                z=1+(cam(t,'s',1)-1)*d; x=CX+(l.get('x',CX)-CX-(cam(t,'x',CX)-CX)*d)*z; y=CY+(l.get('y',CY)-CY-(cam(t,'y',CY)-CY)*d)*z; h=l.get('h',340 if l['type']=='chart' else 28)/2*z
                if x-hw*z<8 or x+hw*z>SW-8 or y-h<8 or y+h>SH-8: E.append(f"{n}: {l['type']} \"{l.get('text',l.get('id',''))}\" is cut off by the camera from {t:.1f} s (at {x:.0f},{y:.0f}); move it, move the camera, or take it out before"); break
                t+=.2
        ev=events(s)+[L]; g=max((b-a,a) for a,b in zip(ev,ev[1:])) if len(ev)>1 else (L,0)
        z=PULSE.get(s['id'])   # measured on the draft by draft.py pulse: a whole picture has its beats inside
        if z and abs(z['len']-L)<.12*L and z.get('kind')==s['layers'][0].get('kind'): g=(z['same'],z['same_at'])
        if z and z.get('median',0)>3.3 and abs(z['len']-L)<.12*L: W.append(f"{n}: the camera never rests (change {z['median']}, limit 3.3, studied 1.3): let it arrive and stay, law H17")
        if g[0]>3.2 and not P.get('exam'): E.append(f'{n}: nothing new happens for {g[0]:.1f} s from {g[1]:.1f} s (limit 3.2)')
        if L>14: W.append(f'{n}: {L:.0f} s long (reference film: about 8 s)')
        sig=(s.get('camera') and 'cam',(s.get('join') or {}).get('type'),tuple(sorted({l['type'] for l in s['layers'] if l['type'] not in('shade','specks','glow','clouds')})));
        if last[-2:]==[sig,sig]: W.append(n+': third scene in a row built the same way')
        last.append(sig)
    U=set(used(P['scenes'],'img'))|set(used(P.get('rigs',{}),'img'))
    for i in U-set(P['pictures']): E.append(f'picture "{i}" is used but not listed in pictures')
    for i in set(P['pictures'])-U-{p.get('from') for p in P['pictures'].values()}: W.append(f'picture "{i}" is listed but never used')
    for n,p in P['pictures'].items():
        if not p.get('prompt') and not p.get('from') and not os.path.exists(f"{D}/pictures/{p.get('file',n+'.png')}"): E.append(f'picture "{n}": no prompt')
    if not quiet:
        ev=sum(len(set(round(e,1) for e in events(s))) for s in sc); print(f"{len(sc)} scenes, {len(P['lines'])} lines, {len(P['pictures'])} pictures, {end:.1f} s, {sum(nw(l['text']) for l in P['lines'])/end:.2f} words/s, something new every {end/max(1,ev):.1f} s")
        for e in E: print('ERROR  ',e)
        for w in W: print('look at',w)
        print('PASS' if not E else f'{len(E)} errors')
    return E
def assets():
    q=pics(); sheet={}; o=[f"# المطلوب منك: {P['title']}\n","## 1. الصور\nكلها بنفس محادثة ChatGPT وبهذا الترتيب. سمّي كل صورة بالاسم المكتوب.\n"]; k=0
    for n,p in P['pictures'].items():
        if q[n]['ready'] or p.get('from') and p['from']!=n or not p.get('prompt'): continue
        k+=1; o.append(f"{k}. **{n}** ({p.get('label',n)})\n```\n{p['prompt']}\n```")
    if not k: o.append('كل الصور وصلت.')
    o.append(f"\n## 2. الصوت (ElevenLabs)\nملف واحد، أو ملف لكل جزء. لا تغيّر الكلام. {P.get('voiceNote','')}\n```\n"+'\n\n'.join('\n'.join(LINES[i]['text'] for i in s['lines']) for s in P['scenes'])+'\n```' if not MEAS else '\n## 2. الصوت\nوصل.')
    open(D+'/ORDER.md','w').write('\n'.join(o)); print(f'ORDER.md: {k} pictures, voice '+('done' if MEAS else 'needed'))
def spell(n):                                    # 1700 -> seventeen hundred, 2047 -> twenty forty seven: a recording is written with digits, a script with words
    O='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); Z='- - twenty thirty forty fifty sixty seventy eighty ninety'.split()
    if n<20: return O[n]
    if n<100: return Z[n//10]+(O[n%10] if n%10 else '')
    if n<1000: return O[n//100]+'hundred'+('and'+spell(n%100) if n%100 else '')
    if 1000<n<10000 and n%1000>9: return spell(n//100)+('hundred' if n%100==0 else ('oh' if n%100<10 else '')+spell(n%100))
    return spell(n//1000)+'thousand'+(spell(n%1000) if n%1000 else '') if n<10**6 else str(n)
def norm(t):
    if re.search('[A-Za-z0-9]',t) and P.get('lang','ar')!='ar': t=re.sub(r'\d+',lambda m:spell(int(m[0])),re.sub(r'(?<=\d),(?=\d)','',t)).lower().replace('%','percent')
    return re.sub('[^\\w]','',re.sub('[\u064b-\u0652\u0640]','',t).replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ى','ي').replace('ة','ه').replace('گ','ك').replace('چ','ج').replace('ؤ','و').replace('ئ','ي'))
def voice():
    import numpy as np; from faster_whisper import WhisperModel
    fs=sorted(f for f in glob.glob(D+'/voice/*') if f.lower().endswith(('.mp3','.wav','.m4a'))and not f.endswith('/all.wav'))
    if not fs: raise SystemExit('put the recordings in voice/ first')
    sp.run(['ffmpeg','-v','error','-y',*sum([['-i',f] for f in fs],[]),'-filter_complex',''.join(f'[{i}:a]aresample=48000,aformat=channel_layouts=mono[a{i}];' for i in range(len(fs)))+''.join(f'[a{i}]' for i in range(len(fs)))+f'concat=n={len(fs)}:v=0:a=1','-bitexact','-map_metadata','-1',D+'/voice/all.wav'],check=True)
    a=np.frombuffer(open(D+'/voice/all.wav','rb').read()[44:],np.int16).astype(np.float32)/32768; lo=a[:len(a)//3*3].reshape(-1,3).mean(1)
    ws=[w for s in WhisperModel(os.environ.get('WHISPER','small'),device='cpu',compute_type='int8',cpu_threads=4).transcribe(lo,language=P.get('lang','ar'),word_timestamps=True,initial_prompt=' '.join(l['text'] for l in P['lines'])[:400] if P.get('lang','ar')=='ar' else None)[0] for w in s.words]
    A,ai='',[]                                    # heard letters -> time; script letters -> line and word
    for w in ws:
        z=norm(w.word)
        for j in range(len(z)): ai.append(w.start+(w.end-w.start)*j/len(z))
        A+=z
    B,bi='',[]
    for l in P['lines']:
        for j,w in enumerate(re.findall(r'\S+',l['text'])):
            z=norm(w); bi+=[(l['id'],j)]*len(z); B+=z
    M={}
    for m in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks():
        for k in range(m.size): M[m.b+k]=ai[m.a+k]
    print(f'{len(M)/max(1,len(B)):.0%} of the script was heard'); 
    e=np.sqrt(np.convolve(a**2,np.ones(960)/960,'same'))[::480]; th=max(.004,np.percentile(e,95)*.06); quiet=e<th; out={}; pos=0
    ends=[]; N=len(P['lines'])
    st=[]
    for l in P['lines']: v=[(k,M[k]) for k,x in enumerate(bi) if x[0]==l['id'] and k in M]; st.append((v[0][1] if v else None,v[-1][1] if v else None))
    bad=[P['lines'][i]['id'] for i,x in enumerate(st) if x[0] is None]
    if bad: raise SystemExit('not heard in the recording: '+', '.join(bad))
    cut=[0]
    for i in range(1,N):                         # the longest quiet place between two lines
        x,y=int(max(cut[-1]+.2,st[i-1][1]-.1)*100),int((st[i][0]+.35)*100); best=(0,(x+y)//2); k=x
        while k<y:
            if quiet[k]:
                j=k
                while j<len(quiet) and quiet[j]: j+=1
                if j-k>best[0]: best=(j-k,(j+k)//2)
                k=j
            k+=1
        cut.append(best[1]/100)
        if best[0]<8: print(f"{P['lines'][i-1]['id']} -> {P['lines'][i]['id']}: no pause between them, cut at {best[1]/100:.2f} s; listen to it")
    cut.append(len(a)/48000)
    for i,l in enumerate(P['lines']):
        x,y=int(cut[i]*100),int(cut[i+1]*100); v=np.where(~quiet[x:y])[0]; s0=(x+v[0])/100-.04 if len(v) else cut[i]; s1=(x+v[-1])/100+.1 if len(v) else cut[i+1]; W=re.findall(r'\S+',l['text']); wt=[]
        for j in range(len(W)): q=[M[k] for k,z in enumerate(bi) if z==(l['id'],j) and k in M]; wt.append(round(max(0,min(q)-s0),2) if q else (wt[-1]+.2 if wt else 0))
        out[l['id']]=dict(start=round(s0,3),len=round(s1-s0,3),words=wt)
    json.dump(out,open(MF,'w'),ensure_ascii=False,indent=0); print('voice placed:',', '.join(f"{k} {v['len']:.1f}s" for k,v in out.items()))
def sound(T,sc,end,out):
    import numpy as np
    r=48000; CUES=[]; n=int(end*r); g=np.random.default_rng(5); fx=np.zeros(n); vo=np.zeros(n); mu=np.zeros(n); tt=lambda d:np.arange(int(d*r))/r
    def add(b,t,x):
        i=int(t*r)
        if i<0: x=x[-i:]; i=0
        if i<n: b[i:i+len(x)]+=x[:n-i]
    def load(p):
        if p not in had: had[p]=read(p)
        return had[p]
    def read(p): q=sp.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(r),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(q,np.float32).astype(float)
    own={os.path.splitext(os.path.basename(f))[0]:f for f in glob.glob(D+'/sfx/*')}; old=dict(whoosh=.45,riser=1.6)
    turn={}; had={}; LOG=[]
    with X(3) as e: list(e.map(lambda q:sfx.earshot(*q),{(q['kind'],q.get('n') or j) for s in sc for q in [*s.get('sound',[]),{'kind':s.get('joinSound')}] for j in (1,2,3)[:min(3,[y['kind'] for z in sc for y in z.get('sound',[])].count(q['kind'])) or 1] if q['kind'] in sfx.DES}))      # new Earshot sounds: three at a time
    def make(k,v=None):                               # -> sound, seconds before its hit. The film's own sfx/ first, then library/sfx (its variants in turn), then a made-up one
        if k in own: return load(own[k]),old.get(k,0)
        if k in SFX: j=(v-1 if v else turn.get(k,-1)+1)%len(SFX[k]); turn[k]=j; q=SFX[k][j]; LOG.append(q['f']); return load(os.path.join(S+'/library/sfx',q['f'])),q['lead']
        if k in sfx.DES: j=(v or turn.get(k,0)%3+1); turn[k]=j; f,l,_=sfx.earshot(k,j); LOG.append(f'{k}#{j}'); return load(f),l       # an Earshot sound by its name, three takes in turn
        return synth(k),old.get(k,0)
    def synth(k):
        if k=='whoosh': x=tt(.8); return .30*np.convolve(g.standard_normal(len(x)),np.ones(14)/14,'same')*np.exp(-((x-.45)/.15)**2)*2
        if k=='boom': x=tt(1.1); return .5*np.sin(2*np.pi*(68*x-22*x**2))*np.exp(-x*4.5)
        if k=='pop': x=tt(.14); return .16*np.sin(2*np.pi*(420*x+1500*x**2))*np.exp(-x*32)
        if k=='tick': x=tt(.08); return .05*np.sin(2*np.pi*1100*x)*np.exp(-x*60)
        if k=='riser': x=tt(1.6); return .16*np.convolve(g.standard_normal(len(x)),np.ones(8)/8,'same')*(x/1.6)**3
        return np.zeros(1)
    for s in sc:
        f=s['from']
        def hit(k,t,v=None,o=1,d=None):
            LOG.clear(); x,b=make(k,v); m=x*o; CUES.append(dict(t=round(f+t,3),kind=k,scene=s['id'],file=LOG[0] if LOG else (own.get(k) or 'made up'),lead=b,sec=round(d or len(x)/r,2),o=o,peak=round(20*math.log10(max(1e-5,float(np.abs(m).max()) if len(m) else 0)),1)))
            if d and b>.15 and k in sfx.DES: x=x[int((b-.08)*r):]; b=.08           # cut to d seconds: begin just before the hit, or the hit itself is cut away
            if d: x=np.resize(x,int(d*r)); z=min(2400,len(x)//2); x[-z:]*=np.linspace(1,0,z)
            if k in sfx.DES and sfx.DES[k][1]: x=x.copy(); z=min(int(.5*r),len(x)//2); x[:z]*=np.linspace(0,1,z); x[-z:]*=np.linspace(1,0,z)      # a bed (rain, crowd, workshop) comes and goes softly
            add(fx,f+t-b,x*o)
        if s['lead'] and s.get('joinSound')!='': hit(s.get('joinSound') or 'whoosh',0)      # "joinSound":"" = this join is silent
        for q in s.get('sound',[]): hit(q['kind'],q['at'],q.get('n'),q.get('o',1),q.get('d'))
        for h in s.get('shakes',[]): hit('boom',h['at'])
        for l in s['layers']:
            i=l.get('in') or {}; 
            if l.get('quiet') or not isinstance(i,dict): continue
            if l['type'] in('label','count','text') or i.get('type')=='pop': hit('pop',i.get('at',0))
            elif i.get('type') in('drop','left','right','up','zoom'): hit('whoosh',i.get('at',0)+.2)
            if l['type'] in('icons','row'):
                b=l.get('at',i.get('at',0)) or 0
                for j in range(min(28,l.get('n',8))): hit('tick',b+(j//l.get('cols',7))*.36+(j%l.get('cols',7))*.055)
            for h in l.get('hits',[])+l.get('waves',[])[:1]: hit('boom',h['at'])
    env=[0]*int(end*FPS+2)
    if MEAS:
        a=np.frombuffer(open(D+'/voice/all.wav','rb').read()[44:],np.int16)/32768; a=a*(.11/max(1e-4,np.sqrt(np.mean(a[np.abs(a)>.01]**2))))
        for i,(b,_) in T.items(): m=MEAS[i]; x=a[int(m['start']*r):int((m['start']+m['len'])*r)].copy(); k=min(480,len(x)//2); x[:k]*=np.linspace(0,1,k); x[-k:]*=np.linspace(1,0,k); add(vo,b,x)
        q=np.array([np.sqrt(np.mean(vo[int(f*r/FPS):int((f+1)*r/FPS)]**2)) if int(f*r/FPS)<n else 0 for f in range(len(env))]); env=[round(float(v),2) for v in np.clip(np.nan_to_num(q)/.2,0,1)]
    else:
        for i,(b,e) in T.items():
            for f in range(int(b*FPS),min(len(env),int(e*FPS))): env[f]=round(.35+.45*abs(math.sin(f*.9)*math.sin(f*.37)),2)
    M=sorted(glob.glob(D+'/music/*'))
    if M: x=load(M[0]); mu=np.resize(x,n)*.35*(.12/max(1e-4,np.sqrt(np.mean(x**2))))
    else:
        t=np.arange(n)/r
        for h,v in ((55,.03),(82.4,.018),(110,.014),(164.8,.007)): mu+=v*np.sin(2*np.pi*h*t)*(1+.35*np.sin(2*np.pi*t/7+h))
    k=int(.12*r); v=np.sqrt(np.convolve(np.pad(vo**2,(k,k)),np.ones(k)/k,'same')[k:-k])[:n] if MEAS else np.zeros(n); u=v
    if P.get('duck'):                                 # {"hold":1.4 seconds the music stays down after and before a word,"low":what is left of it}: short pauses stay quiet (guide/CRAFT.md)
        g=r//50; e=v[:n//g*g].reshape(-1,g).max(1); h=int(P['duck'].get('hold',.9)*50); u=np.repeat(np.array([e[max(0,i-h):i+h//3+1].max() for i in range(len(e))]),g); u=np.pad(u,(0,n-len(u)),'edge'); q=int(.3*r); c=np.cumsum(np.concatenate([[0.],np.pad(u,(q//2,q-q//2-1),'edge')])); u=(c[q:]-c[:-q])/q
    duck=1-(1-P['duck'].get('low',.4) if P.get('duck') else .6)*np.clip(u/.05,0,1); fxd=fx*.8*(1-.35*np.clip(v/.05,0,1)); mix=vo+mu*duck+fxd; fd=int(.6*r); mix[-fd:]*=np.linspace(1,0,fd); mix=np.tanh(mix*1.05)
    w=wave.open(out,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(r); w.writeframes((mix*32000).astype(np.int16).tobytes()); w.close(); b=os.path.dirname(out)
    if os.path.basename(b)=='sound':                  # for sfx.py check: the parts of the mix
        for nm,x in (('fx',fxd),('voice',vo),('music',mu*duck)): w=wave.open(f'{b}/{nm}.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(r); w.writeframes((np.clip(x,-1,1)*32000).astype(np.int16).tobytes()); w.close()
        json.dump(dict(end=end,scenes=[[s['id'],s['from'],s['to']] for s in sc],cues=sorted(CUES,key=lambda q:q['t'])),open(b+'/cues.json','w'))
    return env
BIG=int(os.environ.get('SIZE') or 0)                 # SIZE=2560 render FILM OUT.mp4 --draft: the wide picture that tools/short.py cuts a tall film from; a tall film: SIZE=1920
if BIG:
    for q in P['scenes']:
        if q['id'] in P.get('short',{}).get('bare',[]): q['layers'][0]['bare']=True
LOCK=[]
def alone(W):
    """one still or render of a film folder at a time, until this program ends: rules.py check builds without writing, and once took the writing out of a render that was running"""
    import fcntl; f=open(W+'/.lock','w'); LOCK.append(f)
    try: fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
    except BlockingIOError: print('another still or render of this film is running, waiting for it',file=sys.stderr,flush=True); fcntl.flock(f,fcntl.LOCK_EX)
def build(draft=False):
    E=check(quiet=True)
    if E: print('\n'.join('ERROR   '+e for e in E)); raise SystemExit('fix the plan first')
    T,sc,end=resolve(); W=D+'/.work'; os.makedirs(W+'/src',exist_ok=True); alone(W); shutil.rmtree(W+'/public',ignore_errors=True); os.makedirs(W+'/public/film'); shutil.rmtree(W+'/src/things',ignore_errors=True); shutil.copytree(S+'/engine/src',W+'/src',dirs_exist_ok=True); shutil.copy(S+'/engine/package.json',W)
    if not os.path.lexists(W+'/node_modules'): os.symlink(C+'/node_modules',W+'/node_modules')
    shutil.copytree(D+'/pictures',W+'/public/film',dirs_exist_ok=True) if os.path.isdir(D+'/pictures') else None
    env=sound(T,sc,end,W+'/public/mix.wav'); K=tracks(); use={t['id'] for t in used(sc,'track')}; z=((540,960) if TALL else (960,540)) if draft and not BIG else ((BIG*9//16,BIG) if TALL else (BIG,BIG*9//16)) if BIG else (P.get('w',1920),P.get('h',1080))
    json.dump(dict(mute=bool(os.environ.get('MUTE')),soft=json.loads(os.environ['SOFT']) if os.environ.get('SOFT') else P.get('soft',False),title=P['title'],w=z[0],h=z[1],fps=FPS,length=end,digits=P.get('digits','ar'),bossface=P.get('bossface'),mix=None,scenes=sc,pictures=pics(),rigs=P.get('rigs',{}),tracks={k:K[k] for k in use},bodies={k:v for k,v in bodies().items() if k in {b['id'] for b in used(sc,'body')}},voiceEnv=env),open(W+'/src/film.json','w'),ensure_ascii=False)
    sp.run(['npx','remotion','bundle','src/index.tsx','--out-dir',W+'/bundle','--log=error',*(['--bundle-cache=false'] if os.environ.get('NOCACHE') else [])],cwd=W,check=True); return W,end
def still():
    from PIL import Image,ImageDraw
    if len(R)<2 or R[0][-4:] not in ('.jpg','.png'): raise SystemExit('still FILM OUT.jpg SECOND [SECOND ...]')
    W,end=build(not os.environ.get('SHARP')); ts=[float(x) for x in R[1:]]
    def one(t): f=f'{W}/s{t}.jpg'; sp.run(['npx','remotion','still',W+'/bundle','film',f,f'--frame={min(int(end*FPS)-1,round(t*FPS))}','--image-format=jpeg','--log=error'],cwd=W,check=True); return f
    with X(3) as e: fs=list(e.map(one,ts))
    tw,th=(360,640) if TALL else (640,360); c=(5 if TALL else 3) if len(ts)>4 else (4 if TALL else 2); A=Image.new('RGB',(tw*c,th*((len(ts)+c-1)//c)))
    for k,(t,f) in enumerate(zip(ts,fs)): im=Image.open(f).resize((tw,th)); ImageDraw.Draw(im).text((6,4),f'{t:.1f}',fill='yellow',font_size=22); A.paste(im,((k%c)*tw,(k//c)*th))
    A.save(R[0]); print(R[0])
def render():
    d='--draft' in R
    if not d:
        import rules; q=rules.gate(D); k=sp.run([sys.executable,S+'/tools/know.py','check'],capture_output=True,text=True); q=list(q or [])+(['L5 '+x for x in k.stdout.strip().split('\n')] if k.returncode else [])
        k=sp.run([sys.executable,S+'/tools/sfx.py','check',D],capture_output=True,text=True); q+=[x.replace('ERROR   ','T2 ') for x in k.stdout.split('\n') if x.startswith('ERROR')]+([k.stderr.strip()[-200:]] if k.returncode and 'ERROR' not in k.stdout else [])
        if q: raise SystemExit('no last render, RULES.md is not kept:\n  '+'\n  '.join(q)+'\nwatch it meanwhile with --draft')
    q=[x for x in R if x!='--draft'] or [D+('/draft.mp4' if '--draft' in R else '/film.mp4')]; W,end=build(d); a,b=(round(float(q[1])*FPS),round(float(q[2])*FPS)) if len(q)>2 else (0,round(end*FPS)); b=min(b,round(end*FPS)); n=max(1,min(4,os.cpu_count() or 2,(b-a)//40)); k=n if (b-a)<1500 else max(n,min(16,(b-a)//300)); cu=[a+(b-a)*i//k for i in range(k+1)] # long films in many short pieces: one heavy scene must not keep three workers waiting
    def one(i): f=f'{W}/part{i}.mp4'; sp.run(['npx','remotion','render',W+'/bundle','film',f,f'--frames={cu[i]}-{cu[i+1]-1}','--concurrency=1','--crf='+('24' if d and not BIG else '17'),'--muted','--log=error'],cwd=W,check=True); return f
    with X(n) as e: fs=list(e.map(one,range(k)))
    open(W+'/l.txt','w').write(''.join(f"file '{f}'\n" for f in fs)); sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',W+'/l.txt','-ss',str(a/FPS),'-i',W+'/public/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af',master(W+'/public/mix.wav'),'-ar','48000','-c:a','aac','-b:a','192k','-t',str((b-a)/FPS),q[0]],check=True); print(q[0],f'{(b-a)/FPS:.1f} s')
def master(f):
    """-15 LUFS, true peak under -1: measured, one steady gain, then a limiter that only touches the hits (loudnorm in one pass pumped and let aac peaks over 0)"""
    m=re.findall(r'I:\s+(-?[\d.]+) LUFS',sp.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr); return f'volume={-13.6-float(m[-1]):.2f}dB,alimiter=limit=0.64:level=0:attack=3:release=80'
def just_sound():
    E=check(quiet=True)
    if E: raise SystemExit('fix the plan first:\n'+'\n'.join(E))
    T,sc,end=resolve(); b=D+'/.work/sound'; os.makedirs(b,exist_ok=True); sound(T,sc,end,b+'/mix.wav'); print(b+'/mix.wav')
    if len(R)>1: sp.run(['ffmpeg','-v','error','-y','-i',R[0],'-i',b+'/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af',master(b+'/mix.wav'),'-ar','48000','-c:a','aac','-b:a','192k',R[1]],check=True); print(R[1])
def status():
    q=pics(); m=[n for n,p in q.items() if not p['ready']]; print('plan:','passes' if not check(True) else 'has errors'); print(f'pictures: {len(q)-len(m)} of {len(q)}'+(' | missing: '+', '.join(m) if m else '')); print('voice:','placed' if MEAS else 'missing (planned timing)'); print('music:','own file' if glob.glob(D+'/music/*') else 'temporary drone'); 
    if os.path.exists(D+'/NOTES.md'): print(open(D+'/NOTES.md').read())
def times():
    _,sc,_=resolve(); print(json.dumps([{k:s.get(k) for k in('id','from','to','lead','world')} for s in sc]))
def cues():
    """kind -> seconds of its spoken words in the scene, length of the scene: for preview.sh"""
    T,_=timeline(); print(json.dumps({l['kind']:dict(cues=[moment(q,s,T,s['id']) for q in l['cues']],dur=round(s['_to']-s['_from'],2)) for s in P['scenes'] for l in s['layers'] if l.get('cues') and l.get('kind')}))
def at(l,t):
    """where a layer is at second t of its scene: x, y, half width, opacity; None when a measured track moves it"""
    if l.get('track'): return None
    def v(p,d):
        k=[q for q in l.get('keys',[]) if p in q]
        if not k: return l.get(p,d)
        for a,b in zip(k,k[1:]):
            if a['t']<=t<b['t']: return a[p]+(b[p]-a[p])*(t-a['t'])/(b['t']-a['t'])
        return k[0][p] if t<k[0]['t'] else k[-1][p]
    i,o=l.get('in'),l.get('out'); on=(not isinstance(i,dict) or (i.get('at') or 0)<=t) and (not isinstance(o,dict) or t<=o.get('at',99)+o.get('d',.4))
    return v('x',CX),v('y',CY),l.get('w',200)*v('s',1)/2,v('o',1)*on
def motion():
    T,sc,end=resolve(); E,W=[],[]
    for s in sc:
        L=s['to']-s['from']; n=s['id']; ids={l['id']:l for l in s['layers'] if l.get('id')}; sick=sorted((l for l in s['layers'] if isinstance(l.get('sickAt'),(int,float))),key=lambda l:l['sickAt'])
        for l in sick:
            c=l.get('cause'); me=f"{l.get('id',l.get('kind'))} changes at {s['from']+l['sickAt']:.1f} s"
            if not c:
                if l is sick[0]: E.append(f'{n}: {me} and no cause is named. Give the layer "cause":"id of what touches it", or "cause":"inside: reason"')
                continue
            if c.startswith('inside:'): continue
            if c not in ids: E.append(f'{n}: {me}, its cause "{c}" is not in the scene'); continue
            a,b=at(l,l['sickAt']),at(ids[c],l['sickAt'])
            if not a or not b: W.append(f'{n}: {me}, moved by a measured track: look whether {c} touches it'); continue
            d=math.hypot(a[0]-b[0],a[1]-b[1])
            if b[3]<.3: E.append(f'{n}: {me}, but its cause {c} cannot be seen then')
            elif d>(a[2]+b[2])*1.15: E.append(f'{n}: {me}, but its cause {c} is still {d-a[2]-b[2]:.0f} px away')
            if l.get('sickD',1.2)<.5: W.append(f'{n}: {me} within {l["sickD"]} s: a change needs .8-1.2 s to be read')
        for l in s['layers']:
            if l['type'] not in('label','text','count','speech'): continue
            i=l.get('in') if isinstance(l.get('in'),dict) else {}; o=l.get('out') if isinstance(l.get('out'),dict) else {}; a=(i.get('at') or 0)+i.get('d',0)+(l.get('d',0) if l['type']=='count' else 0); q=min(o.get('at',L),L)-a; k=nw(str(l.get('text','1'))); need=.7+.3*k
            if q<need and len(str(l.get('text','000')))>1: (E if q<need*.8 else W).append(f'{n}: "{l.get("text",l.get("to"))}" can be read for {q:.1f} s, {k} words need {need:.1f}')
    if R:
        import numpy as np
        w,h=(180,320) if TALL else (320,180); F=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',R[0],'-vf',f'fps=30,scale={w}:{h}:flags=area','-f','rawvideo','-pix_fmt','gray','-'],stdout=sp.PIPE,check=True).stdout,np.uint8).reshape(-1,h,w).astype(np.int16); D1=np.array([np.abs(b-a).mean() for a,b in zip(F,F[1:])]); print(f'{len(F)/30:.1f} s of video. Change per frame, mean (reference chapters: see agents/motion-director.md)')
        for s in sc:
            a,b=int((s['from']+s['lead'])*30),min(len(D1),int(s['to']*30)); d=D1[a:b]
            if len(d)<20: continue
            m=np.convolve(d,np.ones(24)/24,'valid'); low=m<STILL; k=0; runs=[]
            for i,z in enumerate(list(low)+[False]):
                if z: k+=1
                elif k: runs.append((i-k,i+23)); k=0
            print(f"  {s['id']:6} {s['from']:6.1f}-{s['to']:5.1f}  mean {d.mean():.2f}  quietest .8 s {m.min():.2f} at {(a+int(m.argmin()))/30:.1f}")
            for q0,q1 in runs:
                if q1-q0>=36: (E if q1-q0>75 else W).append(f"{s['id']}: almost still from {(a+q0)/30:.1f} to {(a+q1)/30:.1f} s")
            for i in range(2,len(d)-2):
                if d[i]>JUMP and d[i]>5*max(d[i-2],d[i-1],.1) and d[i]>5*max(d[i+1],d[i+2],.1): W.append(f"{s['id']}: jump in one frame at {(a+i+1)/30:.2f} s ({d[i]:.1f})")
    for e in E: print('ERROR  ',e)
    for w in W: print('look at',w)
    print('PASS' if not E else f'{len(E)} errors'); sys.exit(1 if E else 0)
STILL,JUMP=.10,2.5
LOOKS=('color','color2','core','arms','inner','img')
def cast():
    films=[(D,P)]+[(os.path.abspath(f),json.load(open(f+'/film.json'))) for f in R if f!='--write']; f=next((q for q in(D+'/cast.json',os.path.dirname(D)+'/cast.json') if os.path.exists(q)),None); C0=json.load(open(f)) if f else {}; seen={}; names={}; E,W=[],[]
    def go(L,w):
        for l in L:
            go(l.get('layers',[]),w); k=l.get('role') or (l.get('rig') if l['type']=='rig' else l.get('kind','')+(':'+l['of'] if l.get('of') else '') if l['type']=='object' else None)
            if k: look={a:l[a] for a in LOOKS if a in l}; seen.setdefault(k,[]).append((w,look,l.get('w',0)*(l.get('s',1) or 1),l.get('change')))
            if l['type']=='label': names.setdefault(l['text'].strip(),[]).append((w,l.get('color')))
    for d,q in films:
        for s in q['scenes']: go(s['layers'],(os.path.basename(d)+'/' if len(films)>1 else '')+s['id'])
    most=lambda q:max(q,key=q.count); base={k:C0.get('things',{}).get(k) or most([q[1] for q in v]) for k,v in seen.items()}
    for k,v in sorted(seen.items(),key=lambda q:-len(q[1])):
        z=[q[2] for q in v if q[2]]; print(f"{k:12} {len(v):3}x in {' '.join(dict.fromkeys(q[0] for q in v))} | {base[k] or 'default look'}"+(f' | w {min(z):.0f}-{max(z):.0f}' if z else ''))
        for w,look,_,ch in v:
            for a in sorted(set(base[k])|set(look)):
                if base[k].get(a)!=look.get(a) and not ch: E.append(f"{w}: {k} has {a} {look.get(a,'default')}, elsewhere {base[k].get(a,'default')}. Same thing: same look. Another thing: give it its own \"role\". Meant so: \"change\":\"why\"")
    lab=C0.get('names',{})
    for n,v in names.items():
        c=lab.get(n) or most([q[1] for q in v])
        for w,q in v:
            if q!=c: E.append(f'{w}: the name box "{n}" is {q}, elsewhere {c}')
    N=list(dict.fromkeys(list(lab)+list(names)))
    for i,a in enumerate(N):
        for b in N[i+1:]:
            if not re.search(r'\d|[٠-٩]',a+b) and difflib.SequenceMatcher(None,a,b).ratio()>.8: W.append(f'"{a}" and "{b}": one thing with two names?')
    if '--write' in R:
        q=f or D+'/cast.json'; json.dump(dict(note='one look for every thing in the whole film; change it here first',style=C0.get('style',''),voice=C0.get('voice',''),things={**C0.get('things',{}),**base},names={**{n:most([q[1] for q in v]) for n,v in names.items()},**lab}),open(q,'w'),ensure_ascii=False,indent=1); print('written',q)
    for e in E: print('ERROR  ',e)
    for w in W: print('look at',w)
    print('PASS' if not E else f'{len(E)} errors'); sys.exit(1 if E else 0)
if __name__=='__main__':
  if cmd=='check': sys.exit(1 if check() else 0)
  dict(assets=assets,voice=voice,build=build,still=still,render=render,status=status,motion=motion,cast=cast,times=times,cues=cues,sound=just_sound)[cmd]()
