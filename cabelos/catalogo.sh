# monta e fotografa os cabelos nas tres personagens, em paralelo (3 Blenders). uso: bash cabelos/catalogo.sh [nome,nome]
cd "$(dirname "$0")/.."; . ./blender.sh; O="$(cygpath -m "$PWD" 2>/dev/null || pwd)"
for p in b kael bento; do ( PERSONAGEM=$p CABELOS="$1" "$B" -b --python-exit-code 1 --python cabeca_v6.py -- "$O" cabelos 2>&1 | grep -E "^CABELO|^FALHOU|^OK|Error|line [0-9]" | sed "s/^/$p /" | grep -vE " OK |faces para fora| mechas " ) & done; wait
