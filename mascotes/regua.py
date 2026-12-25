"""Regua sobre a prancha do acervo: python mascotes/regua.py saida.png 001:.47,.08,1,.46 [002:...]
Cada item: numero da forma e a caixa (x0,y0,x1,y1, em fracao) que contem as tres vistas. A vista de frente mede 1 de altura; x = 0 no meio, y = 0 embaixo."""
import glob, os, sys
import numpy as np
from PIL import Image, ImageDraw
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'refs', 'soulmons-501', 'Formas'); L = 560
def vistas(num, cx):
    im = Image.open(glob.glob(f'{glob.escape(R)}/{num} -*/Concept*')[0]).convert('RGB'); W, H = im.size; im = im.crop([int(a * b) for a, b in zip(cx, (W, H, W, H))]); m = np.asarray(im.convert('L')).astype(int) < 120
    col = m.sum(0) > 0; b = []; i = 0
    while i < len(col):
        if col[i]:
            j = i
            while j < len(col) and col[j:j + 2].any(): j += 1
            if j - i > 45: b.append((i, j))
            i = j
        i += 1
    r = []
    for x, y in b:
        l = np.flatnonzero(m[:, x:y].any(1)); r.append((x, l[0], y, l[-1] + 1))
    return im, r
if __name__ == '__main__':
    linhas = []
    for a in sys.argv[2:]:
        num, cx = a.split(':'); im, b = vistas(num, [float(v) for v in cx.split(',')]); e = b[0][3] - b[0][1]; z = L / e; print(num, 'vistas', b); f = Image.new('RGB', (1900, L + 24), 'white'); X = 0
        for k, (x0, y0, x1, y1) in enumerate(b[:3]):
            ch = b[0][3]; c = im.crop((x0 - 8, ch - e - 8, x1 + 8, ch + 6)).resize((int((x1 - x0 + 16) * z), int((e + 14) * z)), 3); d = ImageDraw.Draw(c); xm = c.width / 2
            for i in range(-12, 13):
                g = i / 10; cor = (230, 0, 160) if i % 5 == 0 else (150, 195, 215); d.line([(xm + g * L, 0), (xm + g * L, c.height)], cor); y = (8 + e) * z - g * L; d.line([(0, y), (c.width, y)], cor)
                if abs(g * L) < xm: d.text((xm + g * L + 1, 0), f'{g:.1f}'.replace('0.', '.'), (200, 0, 0))
                if i >= 0: d.text((1, y), f'{g:.1f}', (200, 0, 0))
            f.paste(c, (X, 0)); X += c.width + 12
        ImageDraw.Draw(f).text((X, 10), num, (0, 0, 0)); linhas.append(f)
    o = Image.new('RGB', (1900, len(linhas) * (L + 24)), 'white'); [o.paste(f, (0, i * (L + 24))) for i, f in enumerate(linhas)]; o.save(sys.argv[1])
