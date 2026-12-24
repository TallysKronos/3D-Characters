B="${BLENDER:-/c/Program Files/Blender Foundation/Blender 5.1/blender.exe}"
for g in olhos boca; do "$B" -b cabeca_v6.blend --python-exit-code 1 --python critica/perto.py -- $g $1 2>&1 | grep -E "Error|line " & done; wait
python - $1 <<'P'
import sys; from PIL import Image
o=sys.argv[1]; P=Image.new('RGB',(2400,1200))
for j,(g,l) in enumerate((('olhos',('0','45','m45','90')),('boca','0123'))):
    for i,n in enumerate(l):
        a=Image.open(f'critica/_{o}_{g}_{n}.png').convert('RGBA'); b=Image.new('RGBA',a.size,(251,250,248,255)); b.alpha_composite(a); P.paste(b.convert('RGB'),(i*600,j*600))
P.save(f'critica/_{o}.png')
P
