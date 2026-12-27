"""305 Gravurso, crianca: ursinho creme de focinho e peito escuros, gola de dobradura, faixa vinho atravessada no corpo, bracelete dourado so na pata direita da frente e rabo de corda com argola e pingente em losango.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=812). A arte mostra a boca aberta: tem mandibula."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from feras import *
from cenas import *
from vivo import *
from canino_vivo import corpo, perna, olho_solto, plano, mecha
from voo import poli, molde
import rosto_vivo as rv
def fio(m, o, L, r, cor, par=True, n=8, fecha_=False):
    """Cordao sem torcao: a frente do anel e a normal do plano da curva."""
    P = np.array([tuple(q) for q in L], float); T = np.gradient(P, axis=0)
    if fecha_: T[0] = T[-1] = P[1] - P[-2]
    T = uni(T); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]; r = np.broadcast_to(r, len(P)); m.tubo(o, [(*q, w, w) for q, w in zip(P, r)], cor, n, tuple(f), par, .8, livre=not par, tang=T, corte=C, tampa=not fecha_)
def anel_(o, a, b, r, cor, n=10, w=2.2, par=True): a, b = V(*p(*a)), V(*p(*b)); e = uni(b - a); m.tubo(o, [(*(a + e * h * K), q * K, q * K) for h, q in ((-w, r - 1.4), (-w * .5, r), (w * .5, r), (w, r - 1.4))], cor, n, (1, 0, 0) if abs(e[0]) < .7 else (0, 1, 0), par, tang=[tuple(e)] * 4, livre=not par)
def risco(u, v, L):
    """Traco de largura variavel: L = (u, v, meia largura)."""
    q = np.zeros(u.shape, bool)
    for (a, b, w), (c, d, z) in zip(L, L[1:]): s = np.clip(((u - a) * (c - a) + (v - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2 + 1e-9), 0, 1); q |= np.hypot(u - a - s * (c - a), v - b - s * (d - b)) < w + s * (z - w)
    return q
def tranca(o, Q, r, cores, n):
    """Rabo de corda: um fio por dentro e gomos inclinados que alternam de lado."""
    P = np.array([p(*q) for q in Q]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; Tg = uni(np.gradient(P, axis=0)); h_ = s[-1] / n / K * .95; fio(m, o, [tuple(q) for q in P[::2]], r * .7 * K, cores[0], False, 6)
    for i in range(n):
        f = s[-1] * (i + .5) / n; c = np.array([np.interp(f, s, P[:, k]) for k in range(3)]); tg = uni(np.array([np.interp(f, s, Tg[:, k]) for k in range(3)])); e = 1 if i % 2 else -1; up = uni(np.cross(tg, V(1, 0, 0))); d = uni(tg + V(e * .55, 0, 0) + up * .25 * e); m.tubo(o, [(*(c + V(e * r * .33 * K, 0, 0) + d * h * h_ * K), q * r * K, q * r * K) for h, q in ((-1, 0), (-.55, .78), (0, 1), (.55, .78), (1, 0))], cores[i % 2], 7, (0, 1, 0), livre=True, tampa=False, tang=[tuple(d)] * 5)
def patao(osso, a, X0, X1, topo, w, cor, dedo, D=(-1, 0, 1)):
    """Pata grossa: calcanhar em X0, ponta em X1, dedos redondos de outra cor."""
    H = (0, 1, 0); L = X0 - X1; h = R.Y0 - topo; q = lambda a, f, y: p(a, X0 - L * f, R.Y0 - y); m.tubo(osso, [(*q(a, 0, h * .46), w * .68 * K, h * .44 * K), (*q(a, .24, h * .53), w * .93 * K, h * .53 * K), (*q(a, .54, h * .50), w * .96 * K, h * .50 * K), (*q(a, .76, h * .40), w * .85 * K, h * .38 * K)], cor, 12, H, True)
    for d in D: elip(m, osso, q(a + d * w * 1.28 / len(D) * 1.5, .74 - .04 * abs(d), h * .45), (w * 1.13 / len(D) * K, h * .45 * K, L * .27 * K), dedo, True, 10)
SV = lambda L, n=2: suave(np.array(L, float), n)
def lado(X, Y, f=0.):      # meia largura do corpo nesse ponto do perfil
    C = np.array(CP[::-1]); yt, yb, w = (np.interp(X, C[:, 0], C[:, i]) for i in (1, 3, 4)); v = np.clip((Y - (yt + yb) / 2) / ((yb - yt) / 2), -1, 1); return w * (1 - v * v) ** .45 + f
def pano_(o, T_, M_, B_, ol, pinta, verso, par=True, esp=4, dens=1.6):
    """Pano em tres curvas: beira de cima, barriga e beira de baixo."""
    T_, M_, B_ = (np.array(q, float) for q in (T_, M_, B_)); G = [[p(*(a * (1 - r) ** 2 + (2 * c - (a + b) / 2) * 2 * r * (1 - r) + b * r * r)) for a, c, b in zip(T_, M_, B_)] for r in (0, .3, .55, .8, 1)]; chapa(m, o, G, esp * K, pinta, ol, par, dens); forro(m, o, np.array(G), ol, (esp + 1) * K, verso, par)
def membro(os_, L, J, pinta, d=1.5): perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, pinta, d)
def garras(o, a, X, w, Y, r, cor, D=(-1, 0, 1)):
    for d in D: b, x = a + d * w, X + 2.4 * abs(d); m.tubo(o, [(*p(b, x + 1.7 * r, Y - 3.2 * r), r * K, r * K), (*p(b, x, Y - 2.9 * r), 1.1 * r * K, 1.15 * r * K), (*p(b, x - 1.2 * r, Y - 1.8 * r), .8 * r * K, .9 * r * K), (*p(b, x - 1.6 * r, Y), 0, 0)], cor, 7, (0, 1, 0), True, 1.2, tampa=False)
def orelhao(c, r, d, ol, esp):
    """Orelha redonda de urso: disco grosso com o miolo escuro na frente."""
    c, d = np.array(c, float), np.array(d, float); L = [(*(c + d * r * np.sin(g)), r * max(np.cos(g), .28)) for g in np.radians((-78, -45, -15, 15, 42, 66, 84))]
    def f(t): t.cor(CR); t.cor(CRE, t.r < .10); t.cor(PT, ((t.c - .5) / .33) ** 2 + ((t.r - .44) / .34) ** 2 < 1); return t.img
    G = lamina(m, 'cabeca', [(*p(*q[:3]), q[3] * K) for q in L], esp * K, f, ol, -3 * K, True, 1.8); forro(m, 'cabeca', np.array(G), ol, (esp + 1) * K, creme)
def aro_(o, c, e, r, h, cor, n=12): c, e = V(*c), uni(V(*e)); m.tubo(o, [(*(c + e * d * h * K), r * k * K, r * k * K) for d, k in ((-1.2, .8), (-.8, 1), (.8, 1), (1.2, .8))], cor, n, (1, 0, 0) if abs(e[0]) < .7 else (0, 1, 0), livre=True, tang=[tuple(e)] * 4)
def losango(o, c, lx, lz, h, cor): m.tubo(o, [(*p(c[0], c[1], c[2] - h), .5 * K, .5 * K), (*p(*c), lx * K, lz * K), (*p(c[0], c[1], c[2] + h), .5 * K, .5 * K)], cor, 4, (0, 0, 1), livre=True, dens=1.4, tampa=False)
def elo(o, c, r, g, cor, n=9): fio(m, o, [p(c[0] + r * .7 * np.sin(x), c[1] + r * .7 * np.sin(x), c[2] + r * np.cos(x)) for x in np.linspace(0, 2 * np.pi, n)], g * K, cor, False, 5, True)
_CR, _PT, _VI, _OU = ('f6dcbf', 'cba98b'), ('4c4058', '342b3e'), ('80363c', '58232a'), ('dc9a4c', '9e642c')
creme, preto, vinho, ouro = (dupla(*c) for c in (_CR, _PT, _VI, _OU)); CR, CRE, PT, PTE, VI, VIE, OU, OUE, TINTA, BOCA, GOELA, LING = map(c1, (*_CR, *_PT, *_VI, *_OU, '1a1220', '8c2c3a', '3c0e1a', 'e07c74'))
R = Regua(.0043, 1110, 461); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Gravurso crianca', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1185, 325), p(0, 1085, 325), p(0, 1040, 282), p(48, 1048, 330), p(57, 1046, 384), p(57, 1034, 430), p(42, 1192, 330), p(54, 1202, 390), p(55, 1204, 430))
m.osso('cauda1', 'quadril', p(6, 1190, 278)); m.osso('cauda2', 'cauda1', p(66, 1250, 202)); m.osso('fita1', 'cauda2', p(98, 1284, 262))
CP = [(1224, 326, 1224, 326, 0), (1216, 300, 1218, 360, 36), (1196, 284, 1198, 384, 54), (1160, 275, 1156, 392, 58), (1120, 274, 1112, 394, 58), (1080, 278, 1070, 392, 57), (1045, 284, 1036, 384, 52), (1015, 292, 1010, 366, 42), (998, 316, 998, 316, 0)]
def pele(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, t.n[..., 1] < -.4); t.cor(PT, (X < 1034) & (a < 46 - .5 * (Y - 290)) | (Y > 380) & (a < 34)); return t.img
corpo(m, R, [(*q[:4], q[4] * K) for q in CP], (2.2, 3.8), (90, 91), pele, 1.4)
# ---- pernas, patas e bracelete
def per(t): t.cor(CR); t.cor(CRE, t.n[..., 0] * np.sign(t.x) < -.5); return t.img
membro(('braco', 'antebraco', 'mao'), [(44, 1050, 308, 20, 32), (54, 1050, 340, 28, 33), (57, 1047, 372, 28.5, 30), (57, 1041, 398, 28, 29), (57, 1035, 424, 29, 29), (57, 1032, 444, 29, 30)], (384, 428), per)
membro(('coxa', 'canela', 'pe'), [(34, 1190, 306, 20, 34), (48, 1192, 338, 29, 41), (53, 1197, 370, 29, 36), (55, 1204, 400, 26, 30), (55, 1206, 426, 26, 28), (55, 1204, 444, 27, 29)], (388, 428), per)
patao('mao', 57, 1062, 988, 428, 32, creme, creme); patao('pe', 55, 1236, 1164, 430, 30, creme, creme); garras('mao', 57, 990, 20, 460, 4.6, preto); garras('pe', 55, 1166, 19, 460, 4.4, preto)
def bra(t): t.cor(OU); t.cor(OUE, (t.v < .24) | (t.v > .80)); return t.img
m.tubo('antebraco_D', [(*p(-57, X, Y), r * K, (r + 1) * K) for X, Y, r in ((1045, 392, 28), (1045, 392.5, 34.5), (1036, 417, 35.5), (1036, 417.5, 28))], bra, 14, (0, 0, 1), livre=True, dens=1.6, tampa=False)
# ---- gola de dobradura, com o peito escuro em V
def gol(t): t.cor(CR); t.cor(CRE, (t.r > .55) & (t.c > .62) | (t.r > .93)); return t.img
pano_('tronco', [(8, 1096, 270), (40, 1074, 274), (50, 1036, 280), (38, 1000, 302), (2, 987, 344)], [(20, 1106, 284), (68, 1082, 300), (76, 1036, 304), (52, 992, 322), (2, 988, 366)], [(24, 1112, 296), (74, 1092, 322), (86, 1046, 326), (54, 1004, 354), (2, 994, 389)], (.7, .3, .7), gol, lambda t: t.cor(PT).img, esp=5)
# ---- faixa vinho: atravessa as costas e desce pelo flanco esquerdo ate a barriga
FA = [(-54, 1112, 328), (-46, 1122, 282), (0, 1132, 262), (46, 1120, 282), (65, 1098, 322), (64, 1076, 358), (40, 1066, 390), (6, 1066, 400)]; FB = [(-57, 1170, 340), (-47, 1178, 286), (0, 1186, 266), (48, 1172, 286), (68, 1142, 330), (66, 1114, 374), (42, 1102, 398), (6, 1100, 406)]
def fai(t): t.cor(VI); t.cor(VIE, (t.c > .84) | (t.r > .82)); return t.img
FA, FB = SV(FA), SV(FB); G = [[p(*(a * (1 - r) + b * r + np.array([0, 0, -3 * np.sin(np.pi * r) * (abs(a[0]) < 30)]))) for a, b in zip(FA, FB)] for r in (0, .5, 1)]; chapa(m, 'tronco', G, 5 * K, fai, (.6, .8, 0), False, 1.6)
# ---- rabo de corda, argola e pingente: pende para o lado esquerdo, como na frente da ficha
Q = SV([(4, 1188, 286), (12, 1194, 254), (28, 1210, 222), (54, 1238, 202), (80, 1266, 206), (94, 1281, 226), (98, 1284, 248)], 2); k = len(Q) // 2; tranca('cauda1', Q[:k + 1], 14, (vinho, dupla('6c2c34', '4a1c24')), 6); tranca('cauda2', Q[k:], 13, (vinho, dupla('6c2c34', '4a1c24')), 6)
aro_('cauda2', p(98, 1284, 254), (0, 1, 0), 15, 8, ouro); elo('fita1', (98, 1284, 272), 11, 3.4, ouro)
def pin(t): t.cor(CR); t.cor(CRE, abs(t.n[..., 2]) < .5); t.cor(OUE, t.n[..., 1] < -.2); t.cor(OU, (t.n[..., 1] < -.2) & (abs(t.n[..., 2]) > .5)); return t.img
losango('fita1', (98, 1284, 314), 32, 36, 38, pin)
# ---- cabeca com mandibula
LB = y_(260); Kr = rv.Cranio([rv.massa((0, y_(232), z_(1045)), (60 * K, 47 * K, 48 * K, 57 * K, 46 * K), 2.2), rv.massa((0, y_(250), z_(988)), (24 * K, 18 * K, 32 * K, 33 * K, 40 * K), 2.1)], y_(250), LB, z_(990), ceu=7 * K, solda=7); OV, KO = [], 98 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.55)); q = (X < 1012) & ((a / 33) ** 2 + ((Y - 260) / 31) ** 2 < 1); t.cor(PT, q); t.cor(PTE, q & (t.n[..., 1] < -.4)); olho_solto(t, OV, KO, '2f8edc', '1a1220'); t.cor(TINTA, risco(a, Y, [(16, 216, .6), (24, 211, 2.6), (36, 214, .6)]) & (X < 1030)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 974)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1089, 1082, 1070, 1056, 1042, 1028, 1014, 1002, 992, 984, 976, 969, 962, 956)], 2.8); m.pecas[-1]['P'][0] = p(0, 1091, 232); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 998, 260))
def queixo(t): t.cor(PT); t.cor(PTE, t.n[..., 1] < -.35); d = (t.u < .297) & (t.z < Kr.zl - 2 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 14 * K) & (R.X(t.z) < 978)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (986, 980, 973, 966, 960, 955)], 2.2, fundo=7 * K)
elip(m, 'cabeca', p(0, 957, 245.5), (9 * K, 8 * K, 6.4 * K), lambda t: (t.cor(PTE), t.cor(c1('6c5e7c'), t.n[..., 1] > .6), t.img)[-1], False, 10)
orelhao((58, 1066, 196), 30, (.34, .10, -.93), (.35, .1, 1), 8)
mc = lambda q, f=creme, h=.5, v=1: mecha(m, 'cabeca', R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, None, 6, 1.3, v)
for q in ([(48, 1030, 234, 18), (66, 1042, 240, 15), (90, 1056, 247, 0)], [(46, 1030, 252, 18), (62, 1040, 264, 15), (80, 1048, 283, 0)], [(38, 1022, 266, 16), (50, 1028, 280, 13), (62, 1034, 302, 0)], [(46, 1068, 228, 18), (54, 1092, 230, 14), (54, 1122, 229, 0)], [(42, 1070, 248, 18), (50, 1092, 256, 14), (50, 1118, 266, 0)], [(0, 1078, 226, 20), (0, 1100, 236, 16), (0, 1126, 250, 0)], [(0, 1074, 250, 20), (0, 1092, 266, 15), (0, 1110, 284, 0)], [(0, 1010, 200, 15), (0, 1022, 184, 14), (0, 1044, 165, 0)]): mc(q)
# ---- movimento: brinca de dar patada; o bote e desajeitado
anima_quadrupede(m, 20, nuca=.7, bote='garra', queda='barriga', deitado={**par('braco', -62, 0, 16), **par('antebraco', -4), **par('mao', 60), **par('coxa', 56, 0, 18), **par('canela', 6), **par('pe', -56), 'cabeca': (4, 10, 5)}, marcha='trote', mexe={'cauda1': (3, 5, 0), 'cauda2': (4, 7, 0), 'fita1': (6, 0, 6)}, tempos=dict(espera=2.4, andar=.8, ataque=1.2))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 28 * K, y_(230), 7 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .5, 1))
MED = rv.medidas('gravursoCrianca', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(20 * K, 4), fim=round(z_(972), 4), k=.15, teto=round(LB + 7 * K, 4), pintada=0), iris=[[140, 214, 255], [48, 144, 226], [20, 74, 150]], longe=4.4); MED['olho'] = plano(OV, 10)
CARAS = rv.caras(dict(abre=1.8, bravo=.25, pupila=.75, boca=1., sorriso=0), feliz=dict(boca=1., sorriso=0), animado=dict(boca=1., sorriso=0), bravo=dict(boca=.5, bravo=1.3, sorriso=0), assustado=dict(boca=.7, pupila=.4), piscadinha=dict(boca=.8, sorriso=0), triste=dict(boca=0), dormindo=dict(boca=0, arco=.4), desconfiado=dict(boca=0), ferido=dict(boca=.3))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
