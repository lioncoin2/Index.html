#!/bin/bash
# preview.sh OUT.jpg COLS FILE kind@second [kind@second ...]     FILM=folder in front gives the moments of the spoken words
# Pictures of whole-picture kinds straight from engine/src/things/FILE.tsx in seconds, without building a film. For drawers: look at 8 moments, large.
# SOFT='{"at":[x,y]}' in front: with the soft finish, light at x,y (SOFT=1 = light from above)
# TALL=1 in front: tall pictures (720x1280, wrapped in <Tall>), for phone films
# MUTE=1 in front: without writing, one file per moment (OUT_1.jpg ..), for rules.py picture
# CALM=1 in front: the layer switch "calm":true (things/calm.tsx); BOSS=lit: the film switch "bossface"
# MARKUP=file.json in front: also keeps the drawn svg text, for experiments
# preview.sh ba OUT.jpg OLD.jpg NEW.jpg [OLD NEW ...]            before / after, side by side, for the user
S="$(cd "$(dirname "$0")/.." && pwd)"; C="$HOME/.cache/motion-copy"; PY="$C/venv/bin/python"
if [ "$1" = ba ]; then shift; exec "$PY" - "$@" <<'P'
import sys; from PIL import Image,ImageDraw
o,*L=sys.argv[1:]; n=len(L)//2; O=Image.new('RGB',(1940,560*n),'#111')
for i,f in enumerate(L):
    im=Image.open(f).convert('RGB').resize((960,540)); d=ImageDraw.Draw(im); d.rectangle((0,490,190,540),fill='#000'); d.text((12,494),'AFTER' if i%2 else 'BEFORE',fill='#fff',font_size=38); O.paste(im,(i%2*980,i//2*560))
O.save(o,quality=90)
P
fi
[ $# -ge 4 ] || { sed -n 2,8p "$0"; exit 2; }
O="$(realpath -m "$1")"; N=$2; F=$3; shift 3; W="$(mktemp -d "$C/pv.XXXX")" || exit 1; ln -s "$S/engine/src" "$W/src"; ln -s "$C/node_modules" "$W/node_modules"
[ -n "$FILM" ] && "$PY" "$S/tools/film.py" cues "$FILM" > "$W/cues.json" || echo '{}' > "$W/cues.json"
cat > "$W/a.tsx" <<'T'
import React from 'react';import {renderToStaticMarkup as R} from 'react-dom/server';import {writeFileSync,readFileSync} from 'fs';import {Calm} from './src/things/calm';if(process.env.BOSS)(globalThis as any).__bossface=process.env.BOSS;
const C=JSON.parse(readFileSync('cues.json','utf8')),[file,...a]=process.argv.slice(2),M:any=await import('./src/things/'+file),G=M[file]||M.default;(globalThis as any).__mute=!!process.env.MUTE;const TL=!!process.env.TALL,TW=TL?720:1280,TH=TL?1280:720,TV=TL?'-100 -177.7778 200 355.5556':'-100 -56.25 200 112.5';
const O=JSON.stringify(a.map((q,i)=>{const [k,t]=q.split('@');if(!G[k])throw 'no kind '+k+' in '+file;const CA=!!process.env.CALM,K=()=>G[k]({t:+t,id:'z'+i,l:{...(C[k]||{}),kind:k,calm:CA}});return R(<svg xmlns="http://www.w3.org/2000/svg" width={TW} height={TH} viewBox={TV}>{CA?<Calm.Provider value={true}><K/></Calm.Provider>:G[k]({t:+t,id:'z'+i,l:{...(C[k]||{}),kind:k}})}</svg>)}));writeFileSync('o.json',O);if(process.env.MARKUP)writeFileSync(process.env.MARKUP,O);
T
cat > "$W/b.js" <<'T'
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const [out,cols]=process.argv.slice(2),L=JSON.parse(fs.readFileSync('o.json')),n=+cols||2,W=process.env.TALL?720:1280,H=process.env.TALL?1280:720,D='node_modules/@fontsource/ibm-plex-sans-arabic/files/';
const face=['latin','arabic'].map(s=>'@font-face{font-family:"IBM Plex Sans Arabic";font-weight:700;src:url(data:font/woff2;base64,'+fs.readFileSync(D+'ibm-plex-sans-arabic-'+s+'-700-normal.woff2').toString('base64')+');unicode-range:'+(s=='latin'?'U+0000-05FF,U+2000-22FF':'U+0600-06FF,U+FB50-FEFF')+'}').join('');
const b=await chromium.launch(),p=await b.newPage({viewport:{width:W*n,height:H*Math.ceil(L.length/n)}});await p.setContent('<style>'+face+'body{margin:0;display:grid;grid-template-columns:repeat('+n+','+W+'px)}</style>'+L.map(s=>'<div style="height:'+H+'px;overflow:hidden">'+s+'</div>').join(''));await p.evaluate(()=>document.fonts.ready);if(process.env.SOFT){let q=JSON.parse(process.env.SOFT);q=typeof q==='object'?{...q,W}:{W};await p.addScriptTag({content:fs.readFileSync('soft.js','utf8')});await p.evaluate(q=>{[...document.body.children].forEach((d,i)=>{const h=document.createElementNS('http://www.w3.org/2000/svg','svg');h.setAttribute('width','0');h.setAttribute('height','0');h.style.position='absolute';h.innerHTML='<defs></defs><g>'+__bloom('gl'+i,q.glow??1)+'</g>';d.prepend(h);d.style.position='relative';d.style.width=q.W+'px';__soften(d,h.firstChild,'so'+i,q);d.style.filter='url(#gl'+i+')'})},q)}if(process.env.MUTE)for(let i=0;i<L.length;i++)await p.screenshot({path:out.replace(/(\.\w+)$/,'_'+(i+1)+'$1'),type:'jpeg',quality:95,clip:{x:i%n*W,y:Math.floor(i/n)*H,width:W,height:H}});else await p.screenshot({path:out,type:'jpeg',quality:92});await b.close()})()
T
export PATH="$HOME/.bun/bin:$PATH"; (cd "$W" && bun run --preserve-symlinks a.tsx "$F" "$@" && { [ -z "$SOFT" ] || bun build src/things/softdom.ts --format=iife --outfile=soft.js >/dev/null; } && node b.js "$O" "$N" && echo "$O"); R=$?; rm -r "$W"; exit $R
