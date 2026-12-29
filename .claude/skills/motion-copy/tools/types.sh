#!/bin/bash
# types.sh [WORD]: checks the types of the whole engine; with WORD only the files named like it and all they import (much faster).
# Several calls at once wait for each other: one check needs about 1 GB. Ends with PASS or FAIL; no word at the end = it did not run.
S="$(cd "$(dirname "$0")/.." && pwd)"; C="$HOME/.cache/motion-copy"; T="$C/types"; mkdir -p "$T"
[ -x "$T/node_modules/.bin/tsc" ] || (cd "$T" && npm i --no-audit --no-fund --silent --prefix "$T" typescript@5 >/dev/null) || { echo "FAIL typescript could not be installed"; exit 2; }
exec 9>"$T/lock"; flock -w 560 9 || { echo "FAIL the machine is busy with other checks, call it again"; exit 2; }
W="$(mktemp -d "$T/run.XXXX")"; cp -r "$S/engine/src" "$W/src"; echo "{}" > "$W/src/film.json"; ln -s "$C/node_modules" "$W/node_modules"
I='"src/**/*"'; [ -n "$1" ] && [ -n "$(ls "$W"/src/*/"$1"*.tsx "$W"/src/"$1"*.tsx 2>/dev/null)" ] && I="\"src/$1*.tsx\",\"src/*/$1*.tsx\""
[ -n "$1" ] && [ -n "$(ls "$W"/src/*/"$1".tsx "$W"/src/"$1".tsx 2>/dev/null)" ] && I="\"src/$1.tsx\",\"src/*/$1.tsx\"" && set -- "/?$1[.]tsx"
echo '{"compilerOptions":{"jsx":"react-jsx","module":"esnext","moduleResolution":"bundler","target":"es2022","lib":["es2022","dom","dom.iterable"],"strict":true,"noImplicitAny":false,"skipLibCheck":true,"noEmit":true,"resolveJsonModule":true,"allowSyntheticDefaultImports":true,"preserveSymlinks":true,"types":["react"]},"include":['"$I"']}' > "$W/tsconfig.json"
O="$(cd "$W" && "$T/node_modules/.bin/tsc" -p "$W/tsconfig.json" 2>&1)"; R=$?; rm -r "$W"; flock -u 9
echo "$O" | grep -E "${1:-.}" | head -40; N=$(echo "$O" | grep -cE "error TS.*|error" ); M=$(echo "$O" | grep -E "${1:-.}" | grep -c "error TS")
G=$(python3 - "$S" <<'P'
import json,glob,re,sys
S=sys.argv[1];src=' '.join(open(f).read() for f in glob.glob(S+'/engine/src/**/*.tsx',recursive=True));m=set();have=set(re.findall(r"(?:^|(?<=[\s{,]))['\"]?([\w-]+)['\"]?\s*:",src,re.M))
def walk(L,f):
    for l in L or []:
        if isinstance(l,dict):
            k=l.get('kind')
            if l.get('type')=='object' and isinstance(k,str) and k not in have and not re.search(rf"(^|[\s{{,]){re.escape(k)}['\"]?\s*:",src,re.M): m.add(k+' in '+f.replace(S+'/',''))
            [walk(v,f) for v in l.values() if isinstance(v,list)]
for f in glob.glob(S+'/example/*/film.json')+glob.glob(S+'/example/*/*/film.json'):
    for s in json.load(open(f)).get('scenes',[]): walk(s.get('layers'),f)
print('; '.join(sorted(m)))
P
)
[ -n "$G" ] && { echo "FAIL a film uses things that are gone from the engine: $G"; exit 1; }
if [ $R -eq 0 ] || { [ -n "$1" ] && [ "$M" -eq 0 ] && echo "$O" | grep -q "src/"; }; then echo "PASS ${1:-all} ($N errors in the whole engine)"; else echo "FAIL $M shown, $N in the whole engine"; exit 1; fi
