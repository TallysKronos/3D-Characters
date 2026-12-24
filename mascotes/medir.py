"""Regua sobre a prancha: python mascotes/medir.py nome ALTURA saida.png -> grava refs/nome.json (escala, chao, centros)."""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'refs'); nome, H, sai = sys.argv[1], float(sys.argv[2]), sys.argv[3]
im = Image.open(f'{R}/{nome}_volta.png').convert('RGB'); a = np.asarray(im).astype(int); bg = np.median(np.r_[a[:8].reshape(-1, 3), a[-8:].reshape(-1, 3)], 0); m = abs(a - bg).max(2) > 26
col = m.sum(0) > 2; b = []; i = 0
while i < len(col):
    if col[i]:
        j = i
        while j < len(col) and col[j:j + 10].any(): j += 1
        if j - i > 40: b.append((i, j))
        i = j
    i += 1
lin = [np.flatnonzero(m[:, x:y].any(1)) for x, y in b]; chao = int(np.median([l[-1] for l in lin])); topo = min(l[0] for l in lin[:1]); e = (chao - topo) / H
def centro(x, y):                                     # eixo do corpo: simetria na metade de cima da vista
    q = m[:, x:y].astype(float); best = None
    for c in range((x + y) // 2 - 40, (x + y) // 2 + 41):
        r = min(c - x, y - c); s = abs(m[:, c - r:c].astype(int) - m[:, c:c + r][:, ::-1]).sum() / r; best = min(best or (9e9, 0), (s, c))
    return best[1]
print(nome, 'tamanho', im.size, 'vistas', b, 'topos', [int(l[0]) for l in lin], 'chaos', [int(l[-1]) for l in lin], f'escala {e:.1f}')
if len(b) != 4: print('ATENCAO: esperava 4 vistas'); 
xs = [centro(*b[0]), sum(b[1]) // 2, sum(b[2]) // 2, centro(*b[-1])]; json.dump(dict(escala=round(e, 2), chao=chao, x=xs), open(f'{R}/{nome}.json', 'w'))
z = 1.9 if im.width < 1800 else 1.35; o = []
for k in (0, 2, 3):
    x0, x1 = max(0, b[k][0] - 14), min(im.width, b[k][1] + 14); y0, y1 = max(0, topo - 14), min(im.height, chao + 16); c = im.crop((x0, y0, x1, y1)).resize((int((x1 - x0) * z), int((y1 - y0) * z)), 3); d = ImageDraw.Draw(c)
    for i in range(-30, 31):
        g = i / 10; X = (xs[k] + (g if k != 2 else -g) * e - x0) * z; Y = (chao - g * e - y0) * z; cor = (230, 0, 160) if i % 5 == 0 else (120, 170, 190)
        if 0 <= X < c.width: d.line([(X, 0), (X, c.height)], cor); d.text((X + 1, 0), f'{g:.1f}', (0, 0, 0))
        if i >= 0 and 0 <= Y < c.height: d.line([(0, Y), (c.width, Y)], cor); d.text((1, Y), f'{g:.1f}', (0, 0, 0))
    o.append(c)
f = Image.new('RGB', (sum(c.width for c in o) + 20, max(c.height for c in o)), 'white'); x = 0
for c in o: f.paste(c, (x, 0)); x += c.width + 10
f.save(sai)
