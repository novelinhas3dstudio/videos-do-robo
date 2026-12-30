#!/bin/bash
# (Bipo: BASE=estudio/bipo/base.html bash ...) bash estudio/capi/ver.sh PASTA "0.8,2.2,..." SAIDA PYTHON : junta base+cena e faz folhas de quadros SAIDA0.jpg, SAIDA1.jpg
D="$1"; T="$2"; O="$3"; PY="${4:-python3}"; E="$(dirname "$0")"
python3 -c "
import sys;s=open('${BASE:-$E/base.html}').read();open('$D/cena.html','w').write(s.replace('CENA',open('$D/cena.js').read()))"
IFS=, read -ra A <<< "$T"; n=$(( (${#A[@]}+2)/3 )); j(){ local IFS=,; echo "$*"; }
for k in 0 1 2; do p=("${A[@]:k*n:n}"); [ ${#p[@]} -gt 0 ] && node "$E/../render.js" "$D" ver "$(j "${p[@]}")" & done; wait
"$PY" - "$D" "$T" "$O" <<'P'
import sys
from PIL import Image
D,T,O=sys.argv[1:];T=T.split(',')
for p in range(0,len(T),14):
    o=Image.new('RGB',(7*280,2*498))
    for i,t in enumerate(T[p:p+14]):o.paste(Image.open(f'{D}/s_{t}.jpg').resize((276,491)),(i%7*280,i//7*498))
    o.save(f'{O}{p//14}.jpg')
P
rm -f "$D"/s_*.jpg
