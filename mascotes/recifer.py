"""Pecas da linha Reciferreo (376, 377, 378): casco de guarda-chuva com beira em ziguezague, corda com amarras, no da sorte, cauda trancada, bandeira de raio, barbatana de vareta com onda, pata de gomo e garra em gancho. Medidas em pontos da ficha (a, X, Y)."""
import numpy as np
from lowpoly import V, uni
from cavaleiro_vivo import *
from feras import *
from vivo import *
from voo import molde, poli
SV = lambda L, n=2: suave(np.array(L, float), n)
CLARO, FUNDO, ESC, MEIO, OURO, CREME, CARV, MARR = ('82b59c', '4f8c7a'), ('2f6456', '1f473d'), '254c45', '39786c', ('fbb534', 'c8821a'), ('fef0cc', 'd9bb8e'), ('5a5052', '383033'), ('7c5648', '553930')
ouro, creme, carvao, marrom = (dupla(*c) for c in (OURO, CREME, CARV, MARR))

class Casco:
    """perfil = [(Y, raio de 0 a 1)]; h em graus: 0 frente, 90 lado, 180 costas. As, Af, Ab = meia largura, frente e tras."""
    def __init__(s, P, Xc, As, Af, Ab, perfil): s.P, s.K, s.X, s.As, s.Af, s.Ab = P, P.K, Xc, As, Af, Ab; q = SV(perfil, 3); s.y, s.r = q[:, 0], np.maximum(q[:, 1], 0)
    def ficha(s, h, Y, e=0.):
        r = np.interp(Y, s.y, s.r); dr = (np.interp(Y + 2, s.y, s.r) - np.interp(Y - 2, s.y, s.r)) * s.As; n = np.hypot(4, dr); q = np.radians(abs(h)); D = s.Af if abs(h) < 90 else s.Ab; f = e * 4 / n if r > .02 else 0
        return ((r * s.As + f) * np.sin(q) * (1 if h >= 0 else -1), s.X - (r * D + f) * np.cos(q), Y - e * dr / n)
    def pt(s, h, Y, e=0.): return s.P.p(*s.ficha(h, Y, e))
    def frente(s, a, Y, e=0.):
        H = np.linspace(0, 90, 91); return s.pt(float(np.interp(abs(a), [s.ficha(h, Y, e)[0] for h in H], H)) * (1 if a >= 0 else -1), Y, e)
    def volta(s, t): X, a = s.P.R.X(t.z), abs(t.x) / s.K; d = s.X - X; return np.degrees(np.arctan2(a / s.As, d / np.where(d > 0, s.Af, s.Ab)))
    def aba(s, o, B, topo, e=0., faixa=12., cor=CLARO, sombra=None, abre=0., mais=None, dens=2., passo=9, bico=0., riscos=True):
        """B = [(h, Y)] da beira; topo = Y onde a camada comeca; sombra = beira da camada de cima (a parte logo abaixo escurece)."""
        bh, by = np.array(B, float).T; hs = sorted(set(bh) | {h for h in np.arange(0, 181, passo) if min(abs(bh - h)) > 3}); b = lambda h: np.interp(h, bh, by); G = []
        for f in (0, .10, .22, .36, .52, .68, .82, .92, 1): G.append([s.pt(h, topo + (b(h) - topo) * f, e + abre * f ** 3 + bico * f ** 3 * max(0, 1 - abs(h - 90) / 24)) for h in hs])
        G += [[s.pt(h, b(h) + 1.5, e + abre - 4 + bico * max(0, 1 - abs(h - 90) / 24)) for h in hs], [s.pt(h, b(h) - 7, e + abre - 11) for h in hs], [s.pt(h, b(h) - 9, e - 24) for h in hs]]
        c, d, g, ge = map(c1, (*cor, *OURO))
        def pinta(t):
            Y, h = s.P.R.Y(t.y), s.volta(t); y = b(h); t.cor(c)
            if sombra is not None: t.cor(d, Y < np.interp(h, *np.array(sombra, float).T) + 9)
            if riscos: t.cor(d, (abs((h / 24) % 1 - .5) < .022) & (Y > topo + 8))
            if mais: mais(t, s.P.R.X(t.z), Y, h)
            t.cor(g, Y > y - faixa); t.cor(ge, (Y > y - 2) | (t.n[..., 1] < -.5)); return t.img
        G = np.array(G); G[:, 0, 0] = 0; G[:, -1, 0] = 0; molde(s.P.m, o, G, pinta, dens); s.P.m.pecas[-1].update(solido=True, espelho=True); return pinta

def amarra(P, o, c, d, r, par=False, voltas=2):
    """Amarra de corda: duas voltas em relevo em torno de c, no rumo d (em metros)."""
    d, c, K = uni(V(*d)), V(*c), P.K; f = uni(np.cross(d, V(.31, .2, .9))); P.m.tubo(o, [(*(c + d * h * r * K), r * q * K, r * q * K) for h, q in ((-.92, .74), (-.66, 1.), (-.22, 1.), (0, .84), (.22, 1.), (.66, 1.), (.92, .74))], ouro, 8, tuple(f), par, livre=not par)
def corda(P, o, L, r, cor=creme, par=False): P.fio(o, L, r, cor, par, 8, None)
def no_sorte(P, o, at, x, s):
    """No da sorte: at(a, Y, folga) da o ponto na casca; x = Y do meio; s = tamanho."""
    K, m = P.K, P.m
    def laco(c, a, b, g): friso(m, o, [tuple(at(s * (c[0] + a * np.cos(q) * np.cos(g) - b * np.sin(q) * np.sin(g)), x + s * (c[1] + a * np.cos(q) * np.sin(g) + b * np.sin(q) * np.cos(g)), 7 * s)) for q in np.linspace(0, 2 * np.pi, 13)[:-1]], 2.6 * s * K, ouro, False, 6, True)
    laco((-11.5, 0), 8, 6.5, 0); laco((11.5, 0), 8, 6.5, 0); laco((0, -10.5), 6.5, 5, np.pi / 2); laco((0, 19), 5.5, 4.4, np.pi / 2)
    for g in (1, -1): friso(m, o, [tuple(at(s * a * g, x + s * y, (9 + 2 * g) * s)) for a, y in ((-8, -7), (0, 1), (7, 7), (1, 14))], 2.6 * s * K, ouro, False, 6)
    elip(m, o, at(0, x, 8 * s), (4.6 * s * K,) * 3, ouro, False, 9)
def tranca(P, trechos, r):
    """Corda de dois cordoes, um creme e um verde. trechos = [(osso, [pontos em metros])]."""
    verde = dupla(*FUNDO); K = P.K; k = 0
    for o, L in trechos:
        L = [V(*q) for q in L]; D = np.r_[0, np.cumsum([np.linalg.norm(y - x) for x, y in zip(L, L[1:])])]; at = lambda s: V(*[np.interp(s, D, [q[i] for q in L]) for i in range(3)]); n = max(2, round(D[-1] / (1.35 * r * K)))
        for j in range(n): x, y = at(D[-1] * max(0, j - .28) / n), at(min(D[-1], D[-1] * (j + 1.2) / n)); d = uni(y - x); l = uni(np.cross(d, V(1, .1, .05) if abs(d[0]) < .7 else V(0, .3, 1))) * r * .74 * K; k += 1; P.m.tubo(o, [(*(x + (y - x) * q + l * (2 * q - 1)), r * w * K, r * w * K) for q, w in ((-.30, .36), (.10, .74), (.5, .88), (.90, .74), (1.30, .36))], [creme, verde][k % 2], 8, (1, .1, 0), tampa=False, livre=True)
def bandeira(P, o, U, L, esp=3.6, olha=(.7, 0, .7)):
    """Bandeira de raio: U e L = as duas beiras em degraus, ponto a ponto."""
    u, c, f = c1(OURO[0]), c1(CREME[0]), c1(MEIO)
    def pinta(t): t.cor(f); t.cor(c, t.c < .60); t.cor(u, t.c < .30); return t.img
    chapa(P.m, o, [[V(*P.p(*a)) * (1 - q) + V(*P.p(*b)) * q for q in (0, .3, .6, 1)] for a, b in zip(U, L)], esp * P.K, pinta, olha, False, 1.8)
def barbatana(P, o, vara, beira, r, olha, par=True, esp=3.2, funda=.16):
    """Pano preso a uma vareta curva; beira = bicos do rasgo, do pe ate a ponta. A vareta afina ate a ponta."""
    B = [V(*P.p(*q)) for q in beira]; Q = SV(vara, 3); S = np.linspace(0, 1, len(Q)); n = 4 * (len(B) - 1) + 1; T = np.linspace(0, 1, n); H = np.array([P.p(*[np.interp(t, S, Q[:, i]) for i in range(3)]) for t in T]); E = []
    for i, (a, b) in enumerate(zip(B, B[1:])):
        for q in (0, .25, .5, .75): E.append(a + (b - a) * q + (H[min(n - 1, 4 * i + 2)] - (a + b) / 2) * funda * 4 * q * (1 - q))
    E = np.array(E + [B[-1]]); d, me, l, c = map(c1, (ESC, MEIO, CLARO[0], CREME[0]))
    def pinta(t):
        t.cor(me); t.cor(d, (t.c < .34 + .22 * t.r) | (t.r < .10)); t.cor(l, poli(t.c, t.r, [(.22, .26), (.42, .44), (.62, .50), (.82, .44), (1.01, .40), (1.01, .24), (.60, .30)]) if False else (t.c > .2) & (t.r > .20) & (t.r < .30 + .24 * np.sin(np.pi * np.clip((t.c - .2) / 1.1, 0, 1))))
        t.cor(c, poli(t.c, t.r, [(.22, .42), (.34, .56), (.46, .66), (.60, .73), (.76, .77), (.90, .76), (1.01, .72), (1.01, .54), (.94, .50), (.85, .50), (.79, .54), (.79, .60), (.84, .62), (.80, .65), (.71, .65), (.60, .60), (.46, .52)])); return t.img
    chapa(P.m, o, [[a * (1 - q) + b * q for q in (0, .33, .66, 1)] for a, b in zip(H, E)], esp * P.K, pinta, olha, par, 3.)
    w = np.interp(T, (0, .55, 1), (1, .82, .12)) * r * P.K; P.m.tubo(o, [(*q, x, x) for q, x in zip(H, w)], creme, 8, (1, .1, .1), par, tampa=False, livre=not par); return H
def pata(P, os_, J, r, casco, alto, chao, nos=True, dens=1.6):
    """Pata de tres juntas J (ombro, joelho, tornozelo) com aneis de ouro e casco creme."""
    m, K = P.m, P.K; a, b, c = (V(*P.p(*q)) for q in J); m1 = (a + b) / 2 + V(0, .5 * r * K, 0); m2 = b * .5 + c * .5 + V((c[0] - b[0]) * .16, 0, (c[2] - b[2]) * .16)
    friso(m, os_[0], [a, m1, b], r * 1.08 * K, carvao, True, 8); friso(m, os_[1], [b, m2, c], r * K, carvao, True, 8); elip(m, os_[0], tuple(b), (r * 1.06 * K,) * 3, marrom if nos else carvao, True, 9)
    an = lambda o, q, d, k: m.tubo(o, [(*(V(*q) + uni(V(*d)) * h * r * K), r * w * k * K, r * w * k * K) for h, w in ((-.34, 1), (-.24, 1.2), (.24, 1.2), (.34, 1))], ouro, 8, (0, .1, 1), True)
    an(os_[0], a * .45 + m1 * .55, m1 - a, 1.08)
    if nos: an(os_[1], b * .72 + m2 * .28, m2 - b, 1.02)
    an(os_[2], c, c - m2 + V(0, -.05, 0), 1.05); cr, ce, ca = map(c1, (*CREME, CARV[0])); X, a0 = J[2][1], J[2][0]
    def cas(t): Y = P.R.Y(t.y); u = (abs(t.x) / K - a0) / casco; t.cor(ca); f = (t.n[..., 2] > -.2) & (Y > chao - alto * (.62 - .35 * u ** 2)); t.cor(cr, f); t.cor(ce, f & (Y > chao - 2.5)); return t.img
    m.tubo(os_[2], [(*P.p(a0, X - z, chao - y * alto), casco * w * K, casco * w * 1.06 * K) for y, w, z in ((1.05, .50, 0), (.86, .70, 1), (.55, .88, 2), (.12, 1, 3), (0, .97, 3))], cas, 14, (0, 0, 1), True, dens)
def garra(P, o, L, dentro=1., achata=.62, faixa=None, par=False, dens=2.):
    """Dedo de garra em gancho L = [(a, X, Y, raio)], escuro, com o lado de dentro creme (dentro = sinal do lado, visto de frente)."""
    Q = SV(L, 3); C = np.array([P.p(*q[:3]) for q in Q]); r = np.maximum(Q[:, 3], 0) * P.K; T = uni(np.gradient(C, axis=0)); ca, ce, cr, crr, g = map(c1, (*CARV, *CREME, OURO[0])); N = uni(np.cross(T, V(0, 0, 1))); f = V(0, 0, 1)
    def pinta(t):
        v = np.linalg.norm(np.stack([abs(t.x) if par else t.x, t.y, t.z], -1)[..., None, :] - C, axis=-1).argmin(-1) / (len(C) - 1); t.cor(ca); t.cor(ce, t.n[..., 1] < -.6)
        if faixa: t.cor(g, (abs(v - faixa - .05 * np.sign(np.sin(t.u * 4 * np.pi))) < .035) | (v < .06))
        return t.img
    P.m.tubo(o, [(*q, x, x * achata) for q, x in zip(C, r)], pinta, 12, (0, 0, 1), par, dens, tampa=False, livre=not par, tang=T)
    k = max(1, int(.30 * (len(C) - 1))); L = [(C[i], r[i], N[i], (i - k) / (len(C) - 1 - k)) for i in range(k, len(C))]      # lado de dentro: peca propria, porque a textura do tubo e espelhada
    P.m.tubo(o, [(*(c + n * dentro * w * .44 + V(0, 0, 1) * w * .10), w * .66 * min(1, 4 * q), w * achata * min(1, 4 * q)) for c, w, n, q in L], creme, 10, (0, 0, 1), par, dens, tampa=False, livre=not par, tang=[T[i] for i in range(k, len(C))])
def segura_rosto(m, k=.3):
    """O rosto fica preso sob a aba do casco: depois de animar, a cabeca gira so uma parte do que o clipe pede, para nao entrar no casco."""
    for _, _, poses in m.anims:
        for q in poses:
            if 'cabeca' in q: q['cabeca'] = tuple(k * float(v) for v in q['cabeca'])
def arria(abre=70, tras=48):
    """Queda de caranguejo: as seis patas escorregam para fora e a barriga encosta no chao."""
    return {'quadril': (2, 0, 3), 'tronco': (2, 0, 0), 'cabeca': (14, 10, 8), **par('braco', 0, 0, abre), **par('antebraco', 0, 0, 6), **par('mao', 0, 0, -abre), **par('meia', 0, 0, abre), **par('meia2', 0, 0, 6), **par('meia3', 0, 0, -abre), **par('coxa', 0, 0, tras), **par('canela', 0, 0, 6), **par('pe', 0, 0, -tras)}
