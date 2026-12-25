"""Tira de quadros sem Blender, para julgar o movimento: python mascotes/tira.py saida.png rai [queda,andar] [quadros=8] [giro=90] [lado=190]"""
import importlib, os, sys
import numpy as np
from PIL import Image, ImageDraw
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQUI, AQUI + '/dex']

def tira(nome, quais=None, n=8, giro=90., L=190):
    m = importlib.import_module(nome).m; T, P, U, J, F = m.prepara(); H = float(P[:, 1].max()); a = np.radians(giro)
    uv = (U[F].mean(1) * m.atlas).astype(int); cor = T[uv[:, 1].clip(0, T.shape[0] - 1), uv[:, 0].clip(0, T.shape[1] - 1)]
    an = [x for x in m.anims if not quais or x[0] in quais]; f = Image.new('RGB', (n * L, len(an) * L), (128, 131, 140)); d = ImageDraw.Draw(f); k = L * .60 / max(H, float(np.ptp(P[:, 2])) * .8)
    for r, (_, _, ps) in enumerate(an):
        ch = (r + 1) * L - L * .13
        for c in range(n):
            X = m.pose_pontos(ps[round(c * (len(ps) - 1) / (n - 1))]); x = X[:, 0] * np.cos(a) - X[:, 2] * np.sin(a); z = X[:, 0] * np.sin(a) + X[:, 2] * np.cos(a); y = X[:, 1] * .985 - z * .17
            S = np.c_[(c + .5) * L + x * k, ch - y * k]; t = S[F]; area = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]) if False else (t[:, 1, 0] - t[:, 0, 0]) * (t[:, 2, 1] - t[:, 0, 1]) - (t[:, 1, 1] - t[:, 0, 1]) * (t[:, 2, 0] - t[:, 0, 0])
            d.line([(c * L, ch), ((c + 1) * L, ch)], fill=(108, 110, 120))
            for i in np.argsort((z + X[:, 1] * .17)[F].mean(1)):
                if area[i] < 0: d.polygon([tuple(p) for p in t[i]], fill=tuple(int(v) for v in cor[i]))
    return f

if __name__ == '__main__':
    s, nomes, *o = sys.argv[1:]; op = dict(x.split('=') for x in o if '=' in x); q = [x for x in o if '=' not in x]
    fs = [tira(x, q[0].split(',') if q else None, int(op.get('quadros', 8)), float(op.get('giro', 90)), int(op.get('lado', 190))) for x in nomes.split(',')]
    f = Image.new('RGB', (max(x.width for x in fs), sum(x.height for x in fs))); y = 0
    for x in fs: f.paste(x, (0, y)); y += x.height
    f.save(s)
