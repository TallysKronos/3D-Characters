"""Recorta de cada prancha (refs/) frente, perfil e costas e poe as tres na mesma folha e na mesma altura, na escala das medidas (K metros por pixel): refs/<nome>_3v.png.
python prancha.py nome mede y0 y1 passo vista  -> faixas de cor de cada linha, em pixels da folha (frente e costas: relativo ao eixo)."""
import os, sys, numpy as np
from PIL import Image
AQ = os.path.dirname(os.path.abspath(__file__)); CX, SY, BX, SOLA = 241, 612, 990, 985
# escala, e para cada vista: (eixo x, linha do chao) na prancha original
VISTA = dict(
 iara=dict(e=1.78, frente=(181, 611), perfil=(774, 611), costas=(180, 1190), meio=(438, 611), tras=(1089, 611), v45=(1100, 1190)),
 sargento_bento=dict(e=1.80, frente=(180, 637), perfil=(767, 637), costas=(182, 1223), meio=(445, 637), tras=(1086, 637), v45=(1106, 1223)),
 dario=dict(e=1.84, frente=(187, 626), perfil=(778, 626), costas=(187, 1207), meio=(474, 626), tras=(1078, 626), v45=(1098, 1207)))
def recorte(n, vista, meia, y0, y1, esc=1.):
    """pedaco da prancha em volta do eixo da vista: meia largura e linhas em pixels da folha"""
    v = VISTA[n]; x, c = v[vista]; e = v['e']; im = Image.open(f'{AQ}/refs/{n}.png').convert('RGB'); b = (x-meia/e, c+(y0-SOLA)/e, x+meia/e, c+(y1-SOLA)/e); return im.transform((int(2*meia*esc), int((y1-y0)*esc)), Image.EXTENT, b, Image.BICUBIC)
def folha(n):
    O = Image.new('RGB', (1250, 1040), 'white')
    for v, x, m in (('frente', CX, 235), ('perfil', SY, 134), ('costas', BX, 240)): O.paste(recorte(n, v, m, 0, 1010), (x-m, 0))
    O.save(f'{AQ}/refs/{n}_3v.png'); return O
COR = {'.': (252, 253, 253), '-': (175, 215, 240), 'V': (88, 130, 76), 'v': (62, 96, 60), 'c': (42, 72, 50), 'A': (57, 64, 104), 'a': (42, 48, 82), 'O': (246, 196, 58), 'P': (52, 52, 58), 'C': (252, 240, 215), 'c2': (222, 205, 170), 'S': (208, 150, 100), 's': (170, 110, 70), 'T': (70, 210, 215), 'G': (150, 145, 148), 'H': (212, 206, 214), 'h': (180, 174, 188), 'k': (18, 18, 24)}
def linhas(n, vista, y0, y1, passo, meia=235):
    im = np.asarray(recorte(n, vista, meia, y0, y1, 1.)).astype(float); ks = list(COR); P = np.array([COR[k] for k in ks], float); ax = 0 if vista != 'perfil' else SY
    for y in range(0, y1-y0, passo):
        d = ((im[y][:, None]-P[None])**2).sum(2).argmin(1); s = [ks[i][0] for i in d]; o = []; i = 0
        while i < len(s):
            j = i
            while j < len(s) and s[j] == s[i]: j += 1
            if j-i >= 3 and s[i] not in '.-': o.append(f'{s[i]}{i-meia+ax}:{j-meia+ax}')
            i = j
        print(y0+y, ' '.join(o))
if __name__ == '__main__':
    n = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == 'mede': linhas(n, sys.argv[6], *map(int, sys.argv[3:6]))
    else: folha(n)
