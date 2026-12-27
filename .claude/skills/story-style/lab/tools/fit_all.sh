#!/bin/bash
# fit_all.sh REF.mp4 ID CUTS WORK_DIR [ROUNDS] : lets align.py move the camera until the shape score stops rising. CUTS "2.7,16.6" or "".
H=$(dirname "$0"); O=$4/$2.mp4; F=$H/../src/fit/$2.json; $H/quick.sh $2 $O | grep -v "errors 0"; B=$(python3 $H/score.py $1 $O | head -1); echo "$2 start: $B"
for i in $(seq ${5:-2}); do [ -f $F ] && cp $F $4/$2.fit || rm -f $4/$2.fit; python3 $H/align.py $1 $O $F "$3" > /dev/null; $H/quick.sh $2 $O | grep -v "errors 0"; N=$(python3 $H/score.py $1 $O | head -1); echo "$2 round $i: $N"
  if python3 -c "import sys; f=lambda s: float(s.split('shape')[1].split()[0]); sys.exit(0 if f(sys.argv[2]) <= f(sys.argv[1]) else 1)" "$B" "$N"; then [ -f $4/$2.fit ] && cp $4/$2.fit $F; echo "$2: kept the round before"; break; fi; B=$N; done
