"""monta tira: python tira.py pasta saida.jpg colunas prefixo_clipe_giro ... (cada um vira uma linha)"""
import sys, glob
from PIL import Image
S, sai, c = sys.argv[1], sys.argv[2], int(sys.argv[3]); L = []
for p in sys.argv[4:]:
    f = sorted(glob.glob(f'{S}/{p}_[0-9][0-9][0-9].png')); f = f if len(f) <= c else [f[round(i*(len(f)-1)/(c-1))] for i in range(c)]; L.append([Image.open(x).convert('RGB') for x in f])
w = L[0][0].width; o = Image.new('RGB', (w*max(map(len, L)), w*len(L)))
for j, l in enumerate(L):
    for i, x in enumerate(l): o.paste(x, (i*w, j*w))
o.save(sai, quality=90); print(sai, o.size)
