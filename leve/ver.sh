# olhada rapida: frente, 45, lado e costas (rosto e corpo) de um .vrm leve. uso: bash leve/ver.sh kael_vermelho_capuz
. "$(dirname "$0")/../blender.sh"
T="$(cygpath -m "$(mktemp -d)" 2>/dev/null || mktemp -d)"; cp leve/$1.vrm "$T/l.glb"; mkdir -p leve/provas
ALTO="${ALTO:-.12}" "$B" -b --factory-startup --python-exit-code 1 --python leve/comparar.py -- "$T/l.glb" "$T" l 2>&1 | grep -E "Error|line "
python - "$T" "$1" <<'E'
import sys; from PIL import Image
T,Q=sys.argv[1:]; I=lambda n: Image.open(f'{T}/l{n}.png').convert('RGB'); im=Image.new('RGB',(2480,1720)); [im.paste(I(i),(i*620,0)) or im.paste(I(i+4),(i*620,620)) for i in range(4)]; im.save(f'leve/provas/{Q}_vistas.png')
E
