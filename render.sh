# uso: [PERSONAGEM=kael] bash render.sh cabelo rosto roupa ...      (no maximo 3 renders ao mesmo tempo: mais que isso esgota a memoria)
. "$(dirname "$0")/blender.sh"
O="$(cygpath -m "$PWD" 2>/dev/null || pwd)"; Q="${PERSONAGEM:-b}"; R=0; P=()
for m in "$@"; do
  "$B" -b --python-exit-code 1 --python cabeca_v6.py -- "$O" $m > ${Q}_$m.log 2>&1 & P+=($!)
  if [ ${#P[@]} -ge 3 ]; then for p in "${P[@]}"; do wait $p || R=1; done; P=(); fi
done
for p in "${P[@]}"; do wait $p || R=1; done
for m in "$@"; do echo "$m: $(grep -E 'Error|ERRO|FACES|PRESILHA|CABELO|ROUPA|line ' ${Q}_$m.log | tail -8)"; rm ${Q}_$m.log; done; [ $R = 0 ] || echo "RENDER FALHOU"; exit $R
