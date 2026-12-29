#!/bin/bash
# make.sh OUTDIR "FIRST LINE" "SECOND LINE" "small line": picture.png and banner.png of a channel (art.tsx)
[ $# -eq 4 ] || { sed -n 2p "$0"; exit 2; }
H="$(cd "$(dirname "$0")" && pwd)"; O="$(realpath -m "$1")"; C="$HOME/.cache/motion-copy"; mkdir -p "$O"; T="$(mktemp -d "$C/ch.XXXX")" || exit 1; mkdir -p "$T/example/channel"
ln -s "$H/../../engine" "$T/engine"; ln -s "$C/node_modules" "$T/node_modules"; cp "$H/art.tsx" "$T/example/channel/"; cd "$T/example/channel"
cat > b.js <<'J'
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const L=JSON.parse(fs.readFileSync('o.json')),D='../../node_modules/@fontsource/ibm-plex-sans-arabic/files/';
const face='@font-face{font-family:"IBM Plex Sans Arabic";font-weight:700;src:url(data:font/woff2;base64,'+fs.readFileSync(D+'ibm-plex-sans-arabic-latin-700-normal.woff2').toString('base64')+')}';
const b=await chromium.launch();for(const k in L){const [w,h,s]=L[k],p=await b.newPage({viewport:{width:w,height:h}});await p.setContent('<style>'+face+'body{margin:0}svg{display:block}</style>'+s);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:process.argv[2]+'/'+k+'.png'});await p.close()}await b.close()})()
J
export PATH="$HOME/.bun/bin:$PATH"; bun run --preserve-symlinks art.tsx "$2" "$3" "$4" && node b.js "$O"; R=$?; cd /; rm -r "$T"; exit $R
