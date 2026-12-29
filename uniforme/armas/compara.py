"""Desenho e 3D lado a lado, na mesma inclinacao: python compara.py modulo saida.jpg"""
import sys, importlib; from oficina import *; from PIL import Image; from concurrent.futures import ProcessPoolExecutor
REF = dict(colinas='01-Colinas', mata='02-Mata-e-Veu', brasas='03-Brasas'); CX = dict(espada=(270, 690), arco=(680, 1055), escudo=(1070, 1536))
def cena(a):
    mod, nome, i = a; s = getattr(importlib.import_module(mod), nome)(); m = s.monta(); V = m['V']; c = (V.min(0)+V.max(0))/2; L = 1000; e = L*.94/np.hypot(np.ptp(V[:, 0]), np.ptp(V[:, 2])); f = Image.fromarray(raster.render(dict(m, V=V-c), [m['tex']]*3, 0, 0, 0, e, L, L, contorno=1.8))
    an = np.degrees(np.arctan2(-s.R[1, 0], -s.R[1, 1])); f = f.rotate(an, Image.BICUBIC, fillcolor=(255, 255, 255)); f = f.crop((3, 3, L-3, L-3)); d = np.nonzero((np.asarray(f) < 250).any(2)); q = f.crop((max(d[1].min()-6, 0), max(d[0].min()-6, 0), d[1].max()+7, d[0].max()+7)); return i, s.tipo, q
if __name__ == '__main__':
    mod, sai = sys.argv[1:3]; S = importlib.import_module(mod); P = Image.open(f'{AQ}/refs/{REF[mod]}.png').convert('RGB'); H = 500; W = 560; B = Image.new('RGB', (W*6, H*3), 'white')
    with ProcessPoolExecutor(5) as ex:
        for i, tp, q in ex.map(cena, [(mod, f.__name__, i) for i, f in enumerate(S.ARMAS)]):
            r = i//3; x0, x1 = CX[tp]; y0 = (0, 328, 640)[r]; y1 = (345, 670, 1024)[r]; d = P.crop((x0, y0, x1, y1)); k = min((W-16)/d.width, (H-16)/d.height); d = d.resize((int(d.width*k), int(d.height*k)), Image.LANCZOS); x = (i % 3)*W*2; B.paste(d, (x+(W-d.width)//2, r*H+(H-d.height)//2)); k = min((W-30)/q.width, (H-30)/q.height); q = q.resize((int(q.width*k), int(q.height*k)), Image.LANCZOS); B.paste(q, (x+W+(W-q.width)//2, r*H+(H-q.height)//2))
    from PIL import ImageDraw; D = ImageDraw.Draw(B); [D.line((W*2*i, 0, W*2*i, H*3), fill=(200, 200, 205), width=2) for i in (1, 2)]; [D.line((0, H*i, W*6, H*i), fill=(200, 200, 205), width=2) for i in (1, 2)]; B.resize((W*3, H*3//2), Image.LANCZOS).save(sai, quality=92)
