# silhueta do render contra o desenho (v6_cabelo.png: desenho em cima, render embaixo)
import numpy as np; from PIL import Image
from collections import deque
a = np.array(Image.open('v6_cabelo.png').convert('RGB')).astype(int)
def sil(b):
    f = np.abs(b-b[790, 5]).max(2) < 14; v = np.zeros_like(f); q = deque([(y, x) for y in range(800) for x in (0, 799) if f[y, x]]+[(799, x) for x in range(800) if f[799, x]])
    while q:
        y, x = q.popleft()
        if v[y, x] or not f[y, x]: continue
        v[y, x] = 1; q.extend((y+i, x+j) for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= y+i < 800 and 0 <= x+j < 800)
    return ~v
for k, n in enumerate(('frente', '45', 'perfil', 'costas')):
    A, B = (sil(a[l*800:(l+1)*800, k*800:(k+1)*800])[:650] for l in (0, 1)); print(n, 'sobreposicao da silhueta %.1f%%' % (100*(A & B).sum()/(A | B).sum()))
