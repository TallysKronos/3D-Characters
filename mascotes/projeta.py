"""Pinta o 3D com as cores do proprio desenho: cada ponto da pele procura a cor na frente, no perfil ou nas costas da prancha.
As cores sao trocadas pela tinta mais proxima da lista, para continuar chapado; o contorno preto de fora sai, e o traco de dentro fica."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
class Prancha:
    def __init__(s, arq, tintas, U, chao, frente, lado, costas=None, risco='1a1420'):
        """tintas: [(cor no desenho, rampa)]; frente e costas: (x do eixo, sentido da metade limpa); lado: (x onde z = 0, sentido da frente)."""
        im = Image.open(arq).convert('RGB'); s.U, s.chao, s.f, s.l, s.c = U, chao, frente, lado, costas or frente
        fl = im.copy(); [ImageDraw.floodfill(fl, (x, y), (255, 0, 255), thresh=40) for x in range(2, im.width, 24) for y in (2, im.height - 3)]; fundo = (np.asarray(fl) == (255, 0, 255)).all(-1)
        A = np.asarray(im).astype(float); hx = lambda h: [int(h[i:i + 2], 16) for i in (0, 2, 4)]; C = np.array([hx(h) for h, _ in tintas] + [[12, 14, 18]], float); s.r = [r for _, r in tintas]; n = len(s.r); s.n = n
        K = np.stack([((A - c) ** 2 * (.9, 1.3, .8)).sum(-1) for c in C], -1).argmin(-1); K = np.asarray(Image.fromarray(K.astype(np.uint8)).filter(ImageFilter.ModeFilter(5))).astype(int)
        perto = np.asarray(Image.fromarray((fundo * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(13))) > 0; K[(K == n) & perto] = -1; K[fundo] = -1
        for _ in range(40):                                                 # a cor da beirada escorre para fora, para o 3D que passa um pouco do desenho
            v = K < 0
            for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)): q = np.roll(K, (dy, dx), (0, 1)); g = v & (q >= 0) & (q < n); K[g] = q[g]; v = K < 0
        K[K < 0] = 0; s.K = K
        s.S = K.copy(); v = s.S == n                                         # versao sem traco
        for _ in range(12):
            for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)): q = np.roll(s.S, (dy, dx), (0, 1)); g = v & (q < n); s.S[g] = q[g]; v = s.S == n
    def indice(s, x, y, traco=True):
        M = s.K if traco else s.S; return M[np.clip(np.round(y).astype(int), 0, M.shape[0] - 1), np.clip(np.round(x).astype(int), 0, M.shape[1] - 1)]
    def pinta(s, t, onde=None, vista=None, traco=True, risco=None, so=None, lateral=1.15, move=(0, 0), real=False):
        """vista: 'f', 'l', 'c' ou None (pela direcao da face); so: indices de tinta aceitos (os outros nao pintam); real: peca de um lado so, com o x verdadeiro."""
        a, y = abs(t.x) / s.U, s.chao - t.y / s.U + move[1]; F = (s.f[0] + t.x / s.U if real else s.f[0] + s.f[1] * a) + move[0]; L = s.l[0] + s.l[1] * t.z / s.U; B = s.c[0] + s.c[1] * a; nz, nx = t.n[..., 2], abs(t.n[..., 0])
        k = np.where(nx > lateral * abs(nz), 1, np.where(nz >= 0, 0, 2)) if vista is None else np.full(t.u.shape, 'flc'.index(vista)); I = np.where(k == 0, s.indice(F, y, traco), np.where(k == 1, s.indice(L, y, traco), s.indice(B, y, traco)))
        o = np.ones(t.u.shape, bool) if onde is None else onde
        for i, r in enumerate(s.r):
            if so is None or i in so: t.cor(r, o & (I == i))
        if traco and risco is not None: t.cor(risco, o & (I == s.n))
        return t
