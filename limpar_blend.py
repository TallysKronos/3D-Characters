"""Tira caminhos pessoais de dentro dos .blend antes de publicar. Requer Python 3.14 (compression.zstd).
uso: python limpar_blend.py            so confere
     python limpar_blend.py --gravar   troca as pastas por 'x', com o mesmo tamanho, e mantem o nome do arquivo"""
import re, glob, os, sys
from compression import zstd
# aceita acentos no caminho (ex.: nome de usuario com acento), senao parte dele sobra
CAM = re.compile(rb'(?i)(?:[a-z]:|/[a-z])[\\/]+users[\\/][^\x00-\x1f]*|/home/[^\x00-\x1f]*|[ -~]*(?:claude-data|scratch-|appdata)[ -~]*')
def troca(m): s = m.group(); i = max(s.rfind(b'\\'), s.rfind(b'/'))+1; return re.sub(rb'[^\\/:.]', b'x', s[:i])+s[i:]
achou = 0
for p in sorted(glob.glob('*.blend')+glob.glob('kael/*.blend')+glob.glob('bento/*.blend')+glob.glob('uniforme/saida/*/*.blend')+glob.glob('guardas/saida/*/*.blend')):
    d = open(p, 'rb').read(); r = zstd.decompress(d) if d[:4] == b'\x28\xb5\x2f\xfd' else d; n = CAM.sub(troca, r); assert len(n) == len(r)
    k = len(CAM.findall(r)); print(p, k, 'caminhos'); achou += k
    if k and '--gravar' in sys.argv:      # grava ao lado e troca no fim: se for interrompido, o original fica inteiro
        z = zstd.compress(n, level=12); open(p + '.novo', 'wb').write(z); os.replace(p + '.novo', p)
sys.exit(1 if achou and '--gravar' not in sys.argv else 0)
