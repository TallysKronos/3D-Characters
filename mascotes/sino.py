"""Linha Plim (962 a 965): tubarao-martelo dos sinos. Sino de volta inteira com escama de onda, corda trancada, borla, perola, cabeca em martelo com olho na ponta."""
import numpy as np
from lowpoly import V, uni
from cavaleiro_vivo import *
from feras import *
from corpos import *
from vivo import *
from corpos import dois
from maka import risco, Molde
from tiras import Riso, ang, esfera, vela
SV = lambda L, n=2: suave(np.array(L, float), n)
AN_, TQ_, CR_, VM_, OU_, ME_ = ('272a72', '171a4c'), ('14b2bc', '0c7f90'), ('fdf0c8', 'd9c08e'), ('ec2a3a', 'a8162e'), ('f6b62e', 'b87a1c'), ('44ecd2', '18b4b2')
anil, turq, creme, verm, ouro, menta = (dupla(*c) for c in (AN_, TQ_, CR_, VM_, OU_, ME_))
AN, ANE, TQ, TQE, CR, CRE, VM, VME, OU, OUE, ME, MEE = map(c1, (*AN_, *TQ_, *CR_, *VM_, *OU_, *ME_)); TQL, OUL, OUM, VMF, BRANCO, TINTA, BOCA, LING, AMA = map(c1, ('4ce4e0', 'ffe992', '8a5414', '6e1030', 'fffdf4', '12122c', '7c1430', 'f4686c', 'ffd21a'))
def tubo_(P, ossos, L, f, n=12, olha=(0, 0, 1), cortes=(), par=False, v=2, dens=1.8, macio=.10, fim=True, ini=False, t0=None, onda=None):
    """Pele em tubo por L = [(a, X, Y, meia largura, meia grossura[, graus])]; a grossura segue `olha` (graus baixa a frente). t.s = 0 a 1; t.w = 0 na beira de cima ou de fora, 90 na face, 180 na outra beira. Fecha reto no fim."""
    m, K = P.m, P.K; Q = SV(L, v); C = np.array([P.p(*q[:3]) for q in Q]); T = np.gradient(C, axis=0)
    if t0 is not None: T[0] = V(*t0) * np.linalg.norm(T[0])
    T = uni(T); b = np.tile(V(*olha), (len(C), 1)); w, h = (np.maximum(Q[:, k], .12) * K for k in (3, 4))
    if Q.shape[1] > 5: g = np.radians(Q[:, 5]); b = np.stack([0 * g, -np.sin(g), np.cos(g)], 1)
    b = uni(b - T * (T * b).sum(1)[:, None]); l = np.cross(T, b); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; s /= s[-1]
    for sim, i, e in ((ini, 0, -1), (fim, -1, 1)):
        if sim:
            j = 0 if i == 0 else len(C); c = C[i] + T[i] * e * .2 * K; C = np.insert(C, j, c, 0); b, l = np.insert(b, j, b[i], 0), np.insert(l, j, l[i], 0); w, h = np.insert(w, j, .1 * K), np.insert(h, j, .1 * K); s = np.insert(s, j, s[i]); T = np.insert(T, j, T[i], 0)
    th = np.linspace(-np.pi, np.pi, n + 1); G = np.array([[c + li * np.cos(q) * wi + bi * np.sin(q) * hi for q in th] for c, li, bi, wi, hi in zip(C, l, b, w, h)])
    if onda: r_ = 1 + onda[1] * abs(np.sin(np.pi * onda[0] * s[:, None] + th[None] + .6)); G = C[:, None] + (G - C[:, None]) * r_[..., None]
    W = np.stack([np.ones(len(s))] + [degrau(s, c - macio, c + macio) for c in cortes] + [np.zeros(len(s))], 1); W = W[:, :-1] - W[:, 1:]; nm = [q[0] for q in m.ossos]; os_ = [o if o in nm else o + '_E' for o in ossos]
    y = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=2).max(1))]; y /= y[-1]
    def f_(t): t.w = (180 - ang(t)) % 360; t.s = np.interp(t.v, y, s); t.fim = t.v > np.interp(.9999, s[:-1] if fim else s, y[:-1] if fim else y) + 1e-3 if fim else np.zeros(t.v.shape, bool); return f(t)
    couro(m, os_, G, np.repeat(W[:, None], n + 1, 1), f_, dens, tuple(C.mean(0)))
    if not par: m.pecas[-1].update(par=False, livre=True)
    return G
def trama(k):
    """Corda vermelha torcida: k voltas."""
    def f(t): q = (t.v * k + t.u) % 1; t.cor(VM); t.cor(VME, (q < .13) | (t.n[..., 1] < -.55)); return t.img
    return f
def pano(t): t.cor(VM); q = (t.w / 360 * 8 + .2) % 1; t.cor(VME, (q < .17) & (t.s > .18) | (t.n[..., 1] < -.6)); t.cor(VMF, t.fim); return t.img
def borla(P, ossos, L, par=False, olha=(0, 0, 1), cortes=(), n=11): tubo_(P, ossos, L, pano, n, olha, cortes, par, 2, 1.7)
def aro(P, o, L, r, par=False, k=9, n=8, v=3):
    """Corda fechada em volta de alguma coisa: L = pontos (a, X, Y)."""
    Q = SV(L + L[:1], v); Molde(P.m, P.R).fio(o, [tuple(q) for q in Q], r, trama(k), par, n, True, 1.4)
def elipse_(c, u, v, n=10): c, u, v = (np.array(q, float) for q in (c, u, v)); return [tuple(c + u * np.cos(g) + v * np.sin(g)) for g in np.linspace(0, 2 * np.pi, n + 1)[:-1]]
def bolota(P, o, c, r, cor=None, par=False, n=9, k=6): esfera(P, o, c, r, cor or trama(1.6), par, n, k)
def perola(P, o, c, r, par=False):
    q = V(*P.p(*c)); r_ = r * P.K
    def f(t): d = (np.stack([abs(t.x) if par else t.x, t.y, t.z], -1) - q) / r_; t.cor(ME); t.cor(MEE, d @ uni(V(0, -.92, .1)) > .42); t.cor(BRANCO, np.linalg.norm(d - uni(V(0, .50, .86)), axis=-1) < .30); return t.img
    esfera(P, o, c, r, f, par, *((16, 10) if r > 16 else (11, 7)))
FORMA = [(0, .20), (.03, .33), (.10, .46), (.24, .58), (.42, .665), (.60, .735), (.78, .80), (.90, .865), (.955, .93), (.97, .99), (1., 1.01), (1.03, .985)]
class Sino:
    """Sino com a coroa em c (a, X, Y) e a boca na direcao d (metros). R = raio da beira, alto = altura do corpo, em pontos; f = frente (faixa clara). badalo = (fim da haste, raio da perola) em fracao da altura e em pontos."""
    def __init__(s, P, o, c, d, R, alto, par=False, f=(0, 0, 1), ck=.30, badalo=None, n=26, gomos=9, dens=2.2):
        K = P.K; s.c, s.d, s.H, s.R, s.P, s.K = V(*P.p(*c)), uni(V(*d)), alto, R, P, K; f = uni(V(*f) - s.d * (s.d @ V(*f))); e = np.cross(s.d, f); PF = np.array(FORMA); I = np.interp; ab = lambda t: np.stack([abs(t.x) if par else t.x, t.y, t.z], -1) - s.c
        L = [(y, r) for y, r in SV(PF, 1)] + [(1.0, .90), (.86, .80), (.60, .67), (.32, .52), (.14, .34), (.10, 0)]
        def g_(t):
            q = ab(t); y = q @ s.d / (alto * K); g = np.degrees(np.arctan2(q @ e, q @ f)); r = np.hypot(q @ e, q @ f) / (R * K); t.cor(OU)
            t.cor(OUL, (abs(g + 9) < 11) | (abs(g - 72) < 6) | (abs(g + 100) < 7) | (abs(abs(g) - 172) < 9)); t.cor(OUE, (abs(g - 47) < 11) | (abs(g + 62) < 10) | (abs(g - 118) < 14) | (abs(g + 138) < 9)); t.cor(OUM, (abs(y - .40) < .011) | (abs(y - .475) < .011))
            fx = (y > .56) & (y < .925); t.cor(OU, fx); t.cor(OUL, fx & (abs(g + 9) < 9))
            w = 2 * np.pi * .82 * R / gomos; u = g / 360 * gomos
            for fase, yb, k in ((.5, .80, 1.), (0., .925, 1.)):
                x = ((u + fase + .5) % 1 - .5) * w; D = np.hypot(x, (yb - y) * alto) / (w * .52 * k); q_ = fx & (D < 1.1) & (y < yb); t.cor(OUL if fase == 0 else OU, q_); t.cor(AN, q_ & (D < 1)); t.cor(OU, q_ & (D < .62)); t.cor(AN, q_ & (D < .50)); t.cor(OU, q_ & (D < .22))
            b = y > .925; t.cor(OU, b); t.cor(OUL, b & (abs(g + 9) < 26)); t.cor(OUM, abs(y - .93) < .012); t.cor(OUE, y > 1.005); de = r < I(y, PF[:, 0], PF[:, 1]) - .055; de = de & (y > .05); t.cor(ANE, de); t.cor(OUE, de & (y > .93)); return t.img
        P.m.tubo(o, [(*(s.c + s.d * y * alto * K), r * R * K, r * R * K) for y, r in L], g_, n, tuple(f), par, dens, livre=not par, tampa=False, tang=[tuple(s.d)] * len(L))
        def cor(t): g = np.degrees(np.arctan2(ab(t) @ e, ab(t) @ f)); t.cor(OU); t.cor(OUL, abs(g + 9) < 16); t.cor(OUE, (t.n @ s.d > .3) | (abs(g - 60) < 22)); return t.img
        P.m.tubo(o, [(*(s.c - s.d * y * R * K), r * R * K, r * R * K) for y, r in ((-.06, ck * .9), (-.02, ck * 1.06), (.05, ck * 1.04), (.09, ck * .80), (.12, ck * .74), (.16, ck * .66), (.19, ck * .34), (.20, 0))], cor, max(9, n // 2), tuple(f), par, 1.6, livre=not par, tampa=False, tang=[tuple(s.d)] * 8)
        if badalo:
            y1, r = badalo; pt = lambda y: s.em(y); a, b = pt(.35), pt(y1); P.m.tubo(o, [(*(a + (b - a) * q), z * r * K, z * r * K) for q, z in ((0, .22), (.52, .22), (.56, .44), (.66, .50), (.74, .24), (.78, .38), (.88, .38), (1, .2))], ouro, 8, tuple(f), par, livre=not par); perola(P, o, s.ficha(y1 + r * .8 / alto), r, par)
    def em(s, y): return s.c + s.d * y * s.H * s.K
    def ficha(s, y): q = s.em(y); return q[0] / s.K, s.P.R.X(q[2]), s.P.R.Y(q[1])
def pousa_em(G, c, n, r):
    """Ponto da pele G mais avancado na direcao n, perto da reta que passa por c."""
    c, n = V(*c), uni(V(*n)); A = np.concatenate([G[:-1] * (1 - q) + G[1:] * q for q in (0, .25, .5, .75)]).reshape(-1, 3) - c; h = A @ n; d = np.linalg.norm(A - h[:, None] * n, axis=1); return c + n * h[d < r].max()
def assenta(P, G, n, sobe=1.):
    """Encosta na pele G o ultimo olho feito por `amendoa`: vira uma casca rente a curva da cabeca, sem borda solta."""
    q = P.m.pecas[-1]; n = uni(V(*n)); A = q['P']; c = A[-1, 0]; D = np.concatenate([(G[:-1, :-1] * (1 - i) + G[1:, :-1] * i) * (1 - j) + (G[:-1, 1:] * (1 - i) + G[1:, 1:] * i) * j for i in np.arange(6) / 6 for j in np.arange(6) / 6]).reshape(-1, 3) - c
    h = D @ n; L = D - h[:, None] * n; r = np.linalg.norm(A[1, 0] - c); k = (np.linalg.norm(L, axis=1) < 1.6 * r) & (h > h[np.linalg.norm(L, axis=1) < .5 * r].max() - 1.7 * r); L, h = L[k], h[k]; F = A[1] - c; F = F - (F @ n)[:, None] * n; P_ = []
    for z, e in ((1, -.1), (.86, .7), (.66, .9), (.44, 1), (.22, 1), (0, 1)):
        for f in F * z: d = np.linalg.norm(L - f, axis=1); i = np.argsort(d)[:7]; w = 1 / (d[i] + .05 * r) ** 2; P_.append(c + f + n * ((h[i] * w).sum() / w.sum() + e * sobe * P.K))
    q['P'] = np.array(P_).reshape(6, len(F), 3)
def olhao(P, G, c, n, A, B, giro, volta, k=1.):
    """Olho em bola na ponta do martelo: todo amarelo, com pupila de fenda. Devolve (pintura, k, ponto, normal, reposicao)."""
    n = uni(V(*n)); OC = pousa_em(G, P.p(*c), n, .45 * A * P.K) + n * .5 * P.K; x = [q / .055 for q in (-.004, .003, .009, .014, .016)]
    pinta, KO, olho = amendoa(P.m, 'cabeca', OC, n, A * P.K, B * P.K, giro, 'ffd21a', volta, '12122c', [q * .055 for q in x], oval=True); assenta(P, G, n); return pinta, KO, OC, n, olho
def dentada(C, t, X, Y, a, frente, cima, baixo=()):
    """Presas pintadas dentro da boca de um Riso: (distancia do meio, meia largura, altura) em pontos."""
    f = X < frente; y = Y - C.bt(a); fundo = C.h * np.sqrt(np.clip(1 - (a / C.w) ** 2, 0, 1)); u = f & (y > 0) & (y < fundo) & (a < C.w)
    for c, l, h in cima: t.cor(BRANCO, u & (y < h * (1 - abs(a - c) / l)))
    for c, l, h in baixo: t.cor(BRANCO, u & (y > fundo - h * (1 - abs(a - c) / l)))
def martelo(P, MA, lim, olho, ondeolho, chifre=.60, fio=2., v_=(8, 26), dens=2.6):
    """Cabeca em martelo: MA = meia barra do meio ate a ponta do chifre (a, X, Y, meia altura, meia fundura, graus); lim = beira de baixo da mascara turquesa vista de frente, [(a, Y)]; olho = meia medida do olho; v_ = recorte anil no meio (meia largura, altura)."""
    A = np.array(MA, float); k = int(A[:, 0].argmax()) + 1; L = np.array(lim, float); I = np.interp; topo = A[0, 2] - A[0, 3]
    def f(t):
        X, Y, a, w = P.R.X(t.z), P.R.Y(t.y), abs(t.x) / P.K, t.w; Xc, Yc = I(a, A[:k, 0], A[:k, 1]), I(a, A[:k, 0], A[:k, 2]); fr = X < Xc + 3; b = I(a, L[:, 0], L[:, 1]); t.cor(AN); t.cor(ANE, (t.n[..., 1] < -.8) & ~fr)
        tras = Yc - 2 + .6 * A[k - 1, 3] * np.clip((a / A[k - 1, 0] - .70) / .24, 0, 1) + 1.6 * v_[1] * np.clip(1 - a / (2 * v_[0]), 0, 1); g = np.clip((X - Xc + .25 * A[k - 1, 4]) / (.9 * A[k - 1, 4]), 0, 1); bb = b + (tras - b) * g; q = Y < bb; t.cor(TQ, q); t.cor(TQL, q & (g < .4) & (Y > bb - fio * 1.6)); h = t.s > chifre; dn = (w < 58) | (w > 302); t.cor(AN, h & dn); t.cor(TQL, h & ((abs(w - 64) < 5) | (abs(w - 296) < 5)))
        t.cor(AN, fr & (a < v_[0] * np.clip(1 - (Y - topo + 2) / v_[1], 0, 1)))
        if ondeolho: d = np.stack([abs(t.x), t.y, t.z], -1) - ondeolho[0]; t.cor(AN, np.linalg.norm(d, axis=-1) < olho * 1.32 * P.K)
        return t.img
    return tubo_(P, ['cabeca'], MA, f, 16, par=True, t0=(1, 0, 0), dens=dens, fim=False)
def boca_(P, C, x=6): y, z = lambda Y: float(P.p(0, 0, Y)[1]), lambda X: float(P.p(0, X, 0)[2]); X = P.R.X(C.sup(0, C.Y)[2]); return dict(y=round(y(C.Y), 4), z=round(z(X + x), 4), l=round(C.w * P.K, 4), fim=round(z(X - x), 4), k=.10, teto=round(y(C.Y - 4), 4), pintada=0)
IRIS = [[255, 226, 60], [255, 210, 26], [236, 160, 10]]
def cede(m, cs, fs, cima, frente, cabeca=-14):
    """Queda de joelho com os sinos abertos para os lados e o rosto a vista: troca so bracos e cabeca, sem salto no comeco."""
    a, b = dois(m, cs, fs), dois(m, cima, frente)
    def f(t):
        w = np.clip((t - .06) / .34, 0, 1); w = w * w * (3 - 2 * w); R = {}
        for o in a: p, q = np.array(a[o], float), np.array(b[o], float); q = q if p @ q > 0 else -q; r = p * (1 - w) + q * w; R[o] = tuple(r / np.linalg.norm(r))
        return {**R, 'cabeca': (cabeca * w, 0, 0)}
    return f
