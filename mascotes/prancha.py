"""Mede a prancha tecnica do Codex e compara com o 3D.

    python prancha.py regua 165            # regua em fracoes da altura sobre frente, perfil e costas (cor, relevo e profundidade)
    python prancha.py regua 165 .7 1 -.2 .2  # so uma faixa: y0 y1 x0 x1
    python prancha.py contra 165           # 3D em repouso ao lado da prancha, com as silhuetas sobrepostas
Prancha: dex/pranchas/NNN_volta.png, tres linhas (cor, normal, profundidade) por tres colunas (frente, perfil olhando para a esquerda, costas).
"""
import glob, os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path[:0] = ['.', 'dex']

def le(n):
    """[(linha, coluna)] -> recorte, mais caixa da figura em cada coluna. O chao e a altura saem da frente."""
    I = np.array(Image.open(f'dex/pranchas/{n}_volta.png').convert('RGB')).astype(int); H, W = I.shape[:2]; h = H // 3; cor = I[:h]; fundo = np.median(cor[:4].reshape(-1, 3), 0); f2 = np.median(I[h + h // 2 - 2:h + h // 2 + 2, :W // 20].reshape(-1, 3), 0); M = (abs(cor - fundo).sum(2) > 46) & (abs(cor - f2).sum(2) > 60); M[:, :2] = M[:, -2:] = False; M[-3:] = False
    c = M.sum(0); vao = []; i = 0                                              # os dois maiores vaos entre figuras
    while i < W:
        j = i
        while j < W and c[j] <= 3: j += 1
        if j > i: vao.append((j - i, i, j))
        i = j + 1
    v = sorted(sorted((x for x in vao if x[1] > W * .12 and x[2] < W * .88), reverse=True)[:2], key=lambda x: x[1]); co = [0] + [(x[1] + x[2]) // 2 for x in v] + [W]; F = []
    for a, b in zip(co, co[1:]): ys, xs = np.nonzero(M[:, a:b]); F.append((a + xs.min(), a + xs.max(), ys.min(), ys.max()))
    return I, M, h, co, F

def eixo(n, M, F):
    """Frente e costas: o eixo em que a figura mais se parece com o proprio espelho. Perfil: o meio do pe (sem os dedos e a cauda)."""
    r = []
    for c, (x0, x1, y0, y1) in enumerate(F):
        A = M[y0:y1 + 1, x0:x1 + 1]; w = A.shape[1]
        if c == 1: k = np.nonzero(A[-max(3, len(A) // 26):])[1]; r.append(x0 + (k.min() + k.max()) / 2); continue
        nota = []
        for d in range(int(w * .6), int(w * 1.4)): i = np.arange(w); j = d - i; k = (j >= 0) & (j < w); nota.append(((A[:, i[k]] & A[:, j[k]]).sum(), d))      # d = duas vezes o eixo
        r.append(x0 + max(nota)[1] / 2)
    return r

def regua(n, faixa=None):
    I, M, h, co, F = le(n); E = eixo(n, M, F); alto = F[0][3] - F[0][2]; chao = F[0][3]; y0, y1, x0, x1 = faixa or (-.02, 1.02, -max(.3, max(max(c - a, b - c) for (a, b, _, _), c in zip(F, E)) / alto + .02), 0); x1 = x1 if faixa else -x0
    Z = 620 / (y1 - y0) if not faixa else 1100 / max(y1 - y0, x1 - x0); w, hh = int((x1 - x0) * Z), int((y1 - y0) * Z); L = []
    for l in (range(3) if faixa is None else (0, 1)):
        R = []
        for c in range(3):
            cx = (E[c] + x0 * alto, l * h + chao - y1 * alto, E[c] + x1 * alto, l * h + chao - y0 * alto); a = Image.fromarray(I.astype(np.uint8)).crop(tuple(int(round(v)) for v in cx)).resize((w, hh), 3); d = ImageDraw.Draw(a); p = .1 if (y1 - y0) > .5 else .02
            for k in range(-60, 61):
                v = k * p; X, Y = (v - x0) * Z, (y1 - v) * Z; cor = (255, 0, 0) if k % 5 == 0 else (255, 150, 150)
                if 0 < X < w: d.line((X, 0, X, hh), fill=cor); d.text((X + 2, 1), f'{v:.2g}', fill=(255, 0, 0))
                if 0 < Y < hh: d.line((0, Y, w, Y), fill=cor); d.text((1, Y - 10), f'{v:.2g}', fill=(255, 0, 0))
            R.append(np.array(a))
        L.append(np.hstack(R))
    Image.fromarray(np.vstack(L)).save(f"{os.environ.get('S', '.')}/f/r{n}.png"); print(n, 'altura', alto, 'px; larguras', [round((b - a) / alto, 2) for a, b, _, _ in F])
    if not faixa:
        for c, nome in enumerate(('frente', 'perfil', 'costas')):
            print(nome, *(f'{v:.2f}:{(k.min() + F[c][0] - E[c]) / alto:+.2f}{(k.max() + F[c][0] - E[c]) / alto:+.2f}' for v in np.arange(.05, 1, .1) if len(k := np.nonzero(M[int(chao - v * alto), F[c][0]:F[c][1] + 1])[0])))

def contra(n, T=520, topo=0.):
    import importlib, foto
    I, M, h, co, F = le(n); E = eixo(n, M, F); alto = F[0][3] - F[0][2]; chao = F[0][3]; m = importlib.import_module(os.path.basename(glob.glob(f'dex/{n}_*.py')[0])[:-3]).m; e = next(a for a in m.anims if a[0] == 'espera'); m.anims = [(e[0], e[1][:3], e[2][:3])]; m.molas = None; m.prepara(); X = m.pose_pontos({}); X[:, 1] -= X[:, 1].min(); H = topo or X[:, 1].max(); r = max(1.04, 2 * max(max(c - a, b - c) for (a, b, _, _), c in zip(F, E)) / alto + .04); A, B, C = [], [], []
    for c, g in enumerate((0, 90, 180)):
        q = alto * r; cx = (E[c] - q / 2, chao - alto * .5 - q / 2, E[c] + q / 2, chao - alto * .5 + q / 2); cx = tuple(int(round(v)) for v in cx); a = Image.new('RGB', (cx[2] - cx[0], cx[3] - cx[1]), 'white'); z = np.where(M[..., None], I[:h], 255).astype(np.uint8); z[:, :co[c]] = 255; z[:, co[c + 1]:] = 255; a.paste(Image.fromarray(z), (-cx[0], -cx[1])); a = np.array(a.resize((T, T), 3))
        if c == 1: k = X[X[:, 1] < H * .07, 2]; X2 = X - [0, 0, (k.min() + k.max()) / 2]
        else: X2 = X
        b = foto.desenha(m, X2, g, T, T / (r * H), H * .5, 0.); b = np.array(b); s1 = abs(a.astype(int) - 255).sum(2) > 40; s2 = (abs(b.astype(int) - (92, 98, 112)).sum(2) > 6); d = max(range(-60, 61), key=lambda d: (s1 & np.roll(s2, d, 1)).sum()); s2 = np.roll(s2, d, 1); b = np.roll(b, d, 1); o = np.full((T, T, 3), 255, np.uint8); o[s1 & s2] = (190, 190, 190); o[s1 & ~s2] = (230, 60, 60); o[~s1 & s2] = (60, 90, 230); A.append(a); B.append(b); C.append(o); print(('frente', 'perfil', 'costas')[c], f'{(s1 & s2).sum() / (s1 | s2).sum():.0%}', end='  ')
    print(n, len(m.dados['F']), 'triangulos'); Image.fromarray(np.vstack([np.hstack(A), np.hstack(B), np.hstack(C)])).save(f"{os.environ.get('S', '.')}/f/v{n}.png")

if __name__ == '__main__':
    q, n, *r = sys.argv[1:]; regua(n, [float(x) for x in r] or None) if q == 'regua' else contra(n, topo=float(r[0]) if r else 0.)
