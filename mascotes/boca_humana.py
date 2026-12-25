"""Rosto humano de baixo do elmo: pele unica com um corte na linha da boca. No canto o corte fica preso; no meio, o labio de baixo desce com o queixo.
Regua: y = -138 na borda do elmo, -202 na boca, -252 no queixo; meia largura 63; frente em z 144. S (escala x, y, z) e O levam a regua ao modelo. Mesmo metodo do Caramund adulto."""
import numpy as np
import lowpoly, pele as pele_
from lowpoly import V
from armadura import chapa
CANTO = 25.; sua = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1)); GR = np.radians([0, 6, 12, 18, 24.5, 33, 45, 58, 72, 88, 108]); labio = lambda x: -201.5 - 1.2 * np.minimum(abs(x) / CANTO, 1.3) ** 2
fio = lambda a, k: k * np.sqrt(np.clip(1 - (a / (CANTO + 2)) ** 2, 0, 1)); tc0 = pele_.tinta_carta
pele_.tinta_carta = lambda m, q, w, h: q['tinta'](w, h) if 'tinta' in q else tc0(m, q, w, h)
def ponto(y, g):
    zf = np.interp(y, [-252, -250, -246, -238, -228, -214, -207, -202, -196, -188, -170, -138], [70, 108, 121, 128.5, 129.5, 130, 135, 136, 138, 138, 142, 144]); w = np.interp(y, [-252, -250, -246, -238, -228, -214, -202, -180, -138], [16, 36, 43, 49, 53, 57, 59, 62, 63])
    s, c = np.sin(g), np.cos(g); r = (abs(s) ** 2.35 + abs(c) ** 2.35) ** (-1 / 2.35); x, z = w * r * s, 45 + (zf - 45) * r * c; return x, y + (max(-202 - y, 0)) * .38 * sua((g - .55) / 1.0), z
lado = lambda y: sua((-192 - y) / 50)
def _malha(m, S, O, linhas, baixo, pinta, dens):
    G = np.zeros((len(linhas), len(GR), 3)); W = np.zeros(G.shape[:2])
    for i, y in enumerate(linhas):
        for j, g in enumerate(GR):
            x = ponto(-202, g)[0]; k = np.clip(1 - abs(y + 202) / 26, 0, 1); G[i, j] = ponto(y + (labio(x) + 202) * k, g); m_ = np.clip(1 - (x / CANTO) ** 2, 0, 1)
            W[i, j] = max(lado(y), .11 * (y <= -202)) if x >= CANTO - 1 else (lado(y) + (1 - lado(y)) * m_ if baixo else lado(y) * (x / CANTO) ** 2)
    M = G * S + O; U = np.r_[0, np.cumsum(np.linalg.norm(np.diff(M, axis=1), axis=2).max(0))]; Q = np.r_[0, np.cumsum(np.linalg.norm(np.diff(M, axis=0), axis=2).max(1))]; nomes = [o[0] for o in m.ossos]; ic, iq = nomes.index('cabeca'), nomes.index('queixo')
    T = np.array([t for i in range(len(linhas) - 1) for j in range(len(GR) - 1) for t in (((i, j), (i + 1, j), (i + 1, j + 1)), ((i, j), (i + 1, j + 1), (i, j + 1)))]); pega = lambda A: A[T[..., 0], T[..., 1]]; C = pega(M); vira = (np.cross(C[:, 1] - C[:, 0], C[:, 2] - C[:, 0]) * (C.mean(1) - (V(0, -200, 45) * S + O))).sum(1) < 0; T[vira] = T[vira][:, ::-1]
    uv = np.stack(np.meshgrid(U, -Q), -1); w = pega(W); w3 = np.stack([1 - w, w, 0 * w], -1)
    def tinta(w_, h_):
        a = np.interp(np.linspace(0, U[-1], w_), U, np.arange(len(GR))); b = np.interp(np.linspace(0, Q[-1], h_), Q, np.arange(len(linhas))); j = np.clip(a.astype(int), 0, len(GR) - 2); i = np.clip(b.astype(int), 0, len(linhas) - 2); fa, fb = (a - j)[None, :, None], (b - i)[:, None, None]
        P = (M[i][:, j] * (1 - fa) + M[i][:, j + 1] * fa) * (1 - fb) + (M[i + 1][:, j] * (1 - fa) + M[i + 1][:, j + 1] * fa) * fb; return lowpoly.Tinta(P, np.broadcast_to(V(0, .3, .95), P.shape).copy(), *np.meshgrid(np.linspace(0, 1, w_), np.linspace(0, 1, h_)))
    m.pecas.append(dict(osso='cabeca', carta=pega(M), q=pega(uv), J=np.broadcast_to(np.array([ic, iq, 0]), w3.shape).copy(), W=w3, pinta=pinta, tinta=tinta, par=True, dens=dens, livre=False))
def rosto(m, S, O, PELE, PELEE, TINTA, BOCA, LING, DENTE, dens=5., sombra=-183):
    """Cria o osso queixo, a pele do rosto, a garganta com a lingua e os dentes de cima."""
    S, O = V(*S), V(*O); r = lambda t: (abs(t.x - O[0]) / S[0], (t.y - O[1]) / S[1], (t.z - O[2]) / S[2]); p = lambda x, y, z: tuple(V(x, y, z) * S + O); m.osso('queixo', 'cabeca', p(0, -165, -5))
    def cima(t): a, y, z = r(t); t.cor(PELE); t.cor(PELEE, (y > sombra - .05 * a) | (z < 66)); t.cor(TINTA, (y < labio(a) + fio(a, 1.1)) & (a < CANTO + 1)); return t.img
    def baixo(t): a, y, z = r(t); t.cor(PELE); t.cor(PELEE, (z < 66) | (y < -245) | ((abs(y + 215) < fio(a * 2.7, 1.9)) & (z > 60))); t.cor(TINTA, (y > labio(a) - fio(a, 2.6)) & (a < CANTO + 2)); return t.img
    _malha(m, S, O, [-138, -160, -176, -188, -196, -202], False, cima, dens); _malha(m, S, O, [-202, -207, -214, -221, -228, -238, -246, -250, -252], True, baixo, dens)
    def garganta(t): a, y, z = r(t); t.cor(BOCA); t.cor(LING, (a / 15) ** 2 + ((y + 205) / 12) ** 2 < 1); return t.img
    arco = lambda y, k, g: [p(k * 58 * np.sin(q), y, 45 + k * 90 * np.cos(q)) for q in np.radians(g)]
    chapa(m, 'queixo', [arco(y, k, np.linspace(-36, 36, 9)) for y, k in ((-165, .92), (-202, .92), (-222, .84))], .002, garganta, (0, 0, 1), False, 4.)
    chapa(m, 'cabeca', [arco(-188, .95, np.linspace(-24, 24, 7)), [p(56 * np.sin(q), -208.5 + 7 * (q / .42) ** 2, 45 + 85.5 * np.cos(q)) for q in np.radians(np.linspace(-24, 24, 7))]], .002, lambda t: t.cor(DENTE).img, (0, 0, 1), False)
