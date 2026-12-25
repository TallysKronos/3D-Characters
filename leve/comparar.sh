# em cima a atual, embaixo a leve: leve/provas/<nome>_comparacao_{rosto,corpo}.png. uso: bash leve/comparar.sh [kaela|kael|bento]
. "$(dirname "$0")/../blender.sh"
Q="${1:-kaela}"; V=$Q/$Q.vrm; [ "$Q" = kaela ] && V=vtuber/personagem_b.vrm; mkdir -p leve/provas
T="$(cygpath -m "$(mktemp -d)" 2>/dev/null || mktemp -d)"; cp $V "$T/a.glb"; cp leve/${Q}_leve.vrm "$T/l.glb"
"$B" -b --factory-startup --python-exit-code 1 --python leve/comparar.py -- "$T/a.glb" "$T" a 2>&1 | grep -E "Error|line " &
"$B" -b --factory-startup --python-exit-code 1 --python leve/comparar.py -- "$T/l.glb" "$T" l 2>&1 | grep -E "Error|line " & wait
python - "$T" "$Q" <<'P'
import sys; from PIL import Image
T,Q=sys.argv[1:]; I=lambda n: Image.open(f'{T}/{n}.png').convert('RGB')
for f,a,b,h in (('rosto',0,4,620),('corpo',4,8,1100)):
    im=Image.new('RGB',(2480,2*h))
    for r,q in enumerate('al'): [im.paste(I(f'{q}{i}'),((i-a)*620,r*h)) for i in range(a,b)]
    im.save(f'leve/provas/{Q}_comparacao_{f}.png')
P
