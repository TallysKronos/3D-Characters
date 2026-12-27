import sys, numpy as np
from PIL import Image
import medidas, montagem, raster
def prancha(D, b, esc): im = Image.open(f"refs/{dict(masculino='01', feminino='02', robusto='03')[D['nome']]}-{D['nome']}.jpg").convert('RGB').crop(b); return im.resize((int((b[2]-b[0])*esc), int((b[3]-b[1])*esc)), 3)
def tres(m, D, tex, esc=1., so=False, sobre=False, y0=50, y1=1000, W=430, **k):
    """prancha em cima da previa ou lado a lado, nas tres vistas"""
    H = y1-y0; I = []
    for ang, c in ((0, D['cx']), (90, D['sy']), (180, D['bx'])):
        w = W if ang != 90 else 280; a = prancha(D, (c-w//2, y0, c+w//2, y1), esc); r = raster.render(m, tex, ang, 0, D['sola']-(y0+y1)/2, esc, a.width, a.height, so_malha=so, **k); r = Image.fromarray(r)
        I += [Image.blend(a, r, .5)] if sobre else [a, r]
    O = Image.new('RGB', (sum(i.width for i in I), I[0].height), 'white'); x = 0
    for i in I: O.paste(i, (x, 0)); x += i.width
    return O
