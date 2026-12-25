# VRM pronto de cada cabelo comum: exporta, aplica a forma dos sliders e valida. Sai em cabelos/prontos/<personagem>_<cabelo>.vrm; os originais nao mudam.
# uso: bash cabelos/gerar.sh "b kael bento" nome,nome     (sem os nomes: todos). Uma personagem por vez em cada Blender, no maximo 3 ao mesmo tempo.
cd "$(dirname "$0")/.."; . ./blender.sh; O="$(cygpath -m "$PWD" 2>/dev/null || pwd)"; mkdir -p cabelos/prontos
um() {
  p=$1; T="$(cygpath -m "$(mktemp -d)" 2>/dev/null || mktemp -d)"; if [ $p = b ]; then D=vtuber; N="Personagem B"; else D=$p; N="${p^}"; fi
  PERSONAGEM=$p CABELOS="$2" "$B" -b --python-exit-code 1 --python cabeca_v6.py -- "$O" cabelos_vrm "$T" 2>&1 | grep -E "Error|line [0-9]"
  for f in "$T"/*.blend; do q="$(basename "$f" .blend)"
    "$B" -b "$f" --python-exit-code 1 --python vtuber/exportar_vrm.py -- "$T/base.vrm" "$N" 2>&1 | grep -E "Error|line "
    python vtuber/forma.py "$T/base.vrm" $D/forma.json "cabelos/prontos/$q.vrm" > /dev/null && echo "$q: $(python vtuber/validar_vrm.py "cabelos/prontos/$q.vrm" | grep -vE '^ok' | tr '\n' ' ')" || echo "$q: FALHOU"; rm -f "$f" "$T/base.vrm"
  done; rm -rf "$T"
}
for p in ${1:-b kael bento}; do um $p "$2" & done; wait
