# Fotografa GLBs no Blender, com o contorno do jogo, 3 de cada vez: bash filma.sh pasta arquivo.glb [arquivo.glb ...]
# G = giros (0 = frente)   L = lado da imagem   C = clipes e segundos, como em filme.py ("arma:0" para as provas de armas)   P = passo de quadros
D="$1"; shift; mkdir -p "$D"; Q="$(cd "$(dirname "$0")" && pwd)"; . "$Q/../blender.sh"; A="$(cd "$Q" && { pwd -W 2>/dev/null || pwd; })"
for f in "$@"; do n=$(basename "$f" .glb); (timeout 170 "$B" -b --factory-startup --python "$A/filme.py" -- "$f" "$D" "$n" ${L:-560} ${P:-1} ${G:-0,40,180} ${C:-espera:0} </dev/null 2>&1 | grep -E "Error|line " && echo "FALHOU $n") & [ "$(jobs -r | wc -l)" -ge 3 ] && wait -n; done; wait
for f in "$@"; do n=$(basename "$f" .glb); echo "$n: $(ls "$D" | grep -c "^${n}_") imagens"; done
