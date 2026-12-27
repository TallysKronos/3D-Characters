"""295 Festarrio, adulto (linha Botolume): boto-cor-de-rosa de bico comprido saltando, papo creme e barriga verde-agua, coroa de galhos e duas grandes velas de circo, listradas de coral e creme, com gota em cada ponta; cauda de duas folhas. A ficha mostra a boca aberta: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=766). As velas seguem a vista de frente (abertas)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from vivo import *
from voo import anima_voa, molde, poli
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
SV = lambda L, n=2: suave(np.array(L, float), n)
_RS, _CR, _VD, _GA, _CO = ('ff759c', 'b85476'), ('fff1e0', 'd8c0ae'), ('4a918e', '316766'), ('8a7c38', '564c20'), ('f95f72', 'bb4056')
rosa, creme, verd, galho, coral = (dupla(*c) for c in (_RS, _CR, _VD, _GA, _CO)); RS, RSE, CR, CRE, VD, VDE, GA, GAE, CO_, COE, TINTA, BOCA, GOELA, LING = map(c1, (*_RS, *_CR, *_VD, *_GA, *_CO, '24101c', 'b04058', '5c1630', 'f490a0'))
R = Regua(.0043, 1050, 540); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Festarrio', (1024, 1024), 15000, min_tri=300)
m.osso('corpo', None, p(0, 1076, 260)); m.osso('cabeca', 'corpo', p(0, 1022, 212)); m.osso('nada', 'corpo', p(24, 1050, 230), True); m.osso('cauda1', 'corpo', p(0, 1095, 318)); m.osso('cauda2', 'cauda1', p(0, 1098, 396)); m.osso('vela', 'cabeca', p(0, 1008, 176)); m.osso('asa', 'vela', p(16, 1022, 180), True)
# ---- corpo: uma pele so, do pescoco a cauda; a pintura segue a altura em cada fatia
CB = [(1000, 183, 985, 224, 21), (1022, 181, 1004, 231, 24), (1050, 186, 1020, 243, 26), (1078, 200, 1038, 264, 28), (1100, 222, 1054, 288, 29.5), (1114, 250, 1066, 312, 29), (1119, 283, 1071, 332, 26), (1115, 318, 1075, 352, 21), (1107, 350, 1079, 374, 15), (1102, 378, 1084, 394, 10), (1106, 402, 1094, 411, 6), (1114, 420, 1110, 424, 1)]
CO = SV(CB)
CP = SV(CB, 14); TT, BB = CP[:, :2], CP[:, 2:4]; QQ = np.linspace(0, 1, len(CP))      # fatias finas: com poucas, a divisa das cores sai em degraus
def tinge(t):
    X, Y = R.X(t.z), R.Y(t.y); P = np.stack([X, Y], -1)[..., None, :]; D = BB - TT; f = ((P - TT) * D).sum(-1) / (D * D).sum(-1); d = np.linalg.norm(P - TT - np.clip(f, 0, 1)[..., None] * D, axis=-1); i = d.argmin(-1); f = np.take_along_axis(f, i[..., None], -1)[..., 0]; q = QQ[i]
    c = f > np.interp(q, (0, .15, .35, .5, .62, .75), (.66, .60, .56, .66, .86, 1.1)); v = f > np.interp(q, (.36, .46, .6, .8, .92, 1), (1.1, .60, .50, .42, .2, -1)); h = X < 1000; c = np.where(h, Y > np.interp(X, (928, 960, 985, 1000), (214.5, 216, 215, 211)), c)
    t.cor(RS); t.cor(RSE, ~h & (f < .16) & (q > .1) & (q < .8)); t.cor(VD, v & ~h); t.cor(VDE, v & ~h & (f > .93)); t.cor(CR, c); t.cor(CRE, c & h & (t.n[..., 1] < -.72)); return X, Y
def anel(q, n=17): return [p(q[4] * np.sin(g) ** .94 if 0 < g < 3.14 else 0, (q[0] + q[2]) / 2 + (q[0] - q[2]) / 2 * np.cos(g), (q[1] + q[3]) / 2 + (q[1] - q[3]) / 2 * np.cos(g)) for g in np.linspace(0, np.pi, n)]
s = np.r_[0, np.cumsum(np.hypot(*np.diff((CO[:, :2] + CO[:, 2:4]) / 2, axis=0).T))]; a_, b_ = 1 - degrau(s, 16, 56), degrau(s, 112, 160); W = np.stack([a_, 1 - a_ - b_, b_], -1)
def pele(t): tinge(t); return t.img
couro(m, ('cabeca', 'corpo', 'cauda1'), [anel(q) for q in CO], np.repeat(W[:, None], 17, 1), pele, 1.7, p(0, 1080, 260))
# ---- cabeca com bico e mandibula
LB = y_(216); Kr = rv.Cranio([rv.massa((0, y_(204), z_(1008)), (21.5 * K, 21 * K, 22 * K, 38 * K, 30 * K)), rv.massa((0, y_(213), z_(968)), (6.8 * K, 5.4 * K, 6 * K, 40 * K, 38 * K), 2.6)], y_(213), LB, z_(984), ceu=1.6 * K, solda=5)
def cara(t):
    X, Y = tinge(t); a = abs(t.x) / K; t.cor(TINTA, (X > 978) & (X < 994) & (abs(Y - 215.6 + .22 * (X - 978)) < .6) & (a > 5)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 974)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1034, 1028, 1018, 1008, 1000, 993, 988, 983, 977, 970, 962, 952, 942, 934, 929)], 2.8); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 986, 215))
def queixo(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.6); d = (t.u < .297) & (t.z < Kr.zl - .8 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 3.4 * K) & (R.X(t.z) < 976) & (R.X(t.z) > 936)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (983, 978, 971, 962, 952, 942, 934, 930)], 2.2, fundo=1.8 * K)
# ---- nadadeiras, barbatana e cauda de duas folhas
fol = lambda A_, B_, inc, fs_: [[p(*(np.array(a, float) * (1 - f) + np.array(b, float) * f + V(*inc) * np.sin(np.pi * f))) for f in fs_] for a, b in zip(A_, B_)]
NL, NT = [(24, 1040, 226), (36, 1036, 240), (52, 1042, 262), (62, 1054, 286), (64, 1066, 302), (58, 1074, 313)], [(24, 1062, 224), (28, 1076, 246), (31, 1081, 270), (38, 1080, 290), (48, 1078, 304), (57, 1075, 313)]
chapa(m, 'nada', fol(NL, NT, (4, -3, -1), (0, .25, .5, .75, 1)), 5 * K, lambda t: (t.cor(RS), t.cor(RSE, t.c > .72), t.img)[-1], (1, .3, .4), True, 1.8)
D0, D1 = [(1088, 212), (1104, 230), (1114, 250), (1117, 264)], [(1092, 208), (1117, 223), (1129, 242), (1134, 264)]
for s_ in (1, -1): chapa(m, 'corpo', [[p(s_ * w * (1 - f) + s_ * .4, X0 * (1 - f) + X1 * f, Y0 * (1 - f) + Y1 * f) for (X0, Y0), (X1, Y1) in zip(D0, D1)] for f, w in ((0, 5), (.5, 4), (1, 0))], 2 * K, lambda t: t.cor(RSE).img, (s_, .2, 0), False, 1.2)
LL, LT = [(3, 1098, 390), (16, 1086, 418), (36, 1088, 440), (47, 1103, 466), (50, 1132, 486), (47, 1162, 506), (33, 1187, 537)], [(0, 1108, 420), (1, 1116, 434), (8, 1134, 452), (20, 1152, 470), (27, 1166, 490), (30, 1178, 512), (33, 1187, 538)]
chapa(m, 'cauda2', fol(LL, LT, (0, 2, -3), (0, .33, .66, 1)), 2.6 * K, lambda t: (t.cor(VDE), t.cor(VD, t.c < .24), t.img)[-1], (0, .6, .8), True, 1.8)
# ---- velas de circo: listras que nascem na coroa e abrem ate a beira
P0, P1, P2, P3, P4 = (0, 1092, 76), (64, 1052, 115), (149, 1140, 246), (110, 1150, 310), (50, 1100, 246)
def pano(o, B, T0, T1, listra, bojo, par=True):
    B = SV(B, 2); n = len(B); T = [np.array(T0, float) * (1 - i / (n - 1)) + np.array(T1, float) * i / (n - 1) for i in range(n)]; bj = np.array(bojo, float)
    G = [[p(*(t_ * (1 - r) + b * r + bj * np.sin(np.pi * r) * (.3 + .7 * np.sin(np.pi * i / (n - 1))))) for i, (t_, b) in enumerate(zip(T, B))] for r in (0, .2, .4, .6, .8, 1)]
    def f(t): q = listra(t); t.cor(CR); t.cor(CRE, abs(t.c - .72) < .03); t.cor(CO_, q); t.cor(COE, q & (t.r < .30)); return t.img
    G = chapa(m, o, G, 2.4 * K, f, (.3, .6, .7), par, 2.); return np.array(G)
divisa = lambda c, L: np.sum([c > x for x in L], 0) % 2 == 1
pano('vela', [P0, (24, 1078, 92), (46, 1064, 106), P1, (70, 1066, 134)], (0, 1010, 174), (15, 1016, 177), lambda t: divisa(t.c, (.16, .40, .60)), (0, 12, -4))
pano('asa', [P1, (70, 1062, 134), (90, 1082, 162), (126, 1108, 192), (145, 1128, 222), P2, (137, 1142, 246), (124, 1146, 270), P3, (102, 1142, 280), (86, 1130, 254), (66, 1112, 243), P4], (13, 1012, 177), (25, 1066, 196), lambda t: divisa(t.c, (0, .15, .30, .50, .64, .80, .90)), (10, 10, -14))
def gota(o, c, d, par=True, f=coral): c, d = V(*p(*c)), uni(V(*d)); m.tubo(o, [(*(c + d * h * K), r * K, r * K) for h, r in ((-5, 1.6), (0, 2.4), (6, 5), (10, 4.4), (13, 0))], f, 8, (.2, .3, 1), par, tampa=False, livre=not par, tang=[tuple(d)] * 5)
gota('vela', P0, (0, 1, 0), False); gota('vela', P1, (.9, -.1, 0)); gota('asa', P2, (.1, -1, 0)); gota('asa', P3, (0, -1, 0)); gota('asa', P4, (0, -1, -.1), True, creme)
# ---- coroa de galhos
gal = lambda L, r, par=True: fio(m, 'vela', [p(*q) for q in SV(L)], np.linspace(*r, len(SV(L))) * K, galho, par, 7)
gal([(0, 984, 190), (9, 992, 180), (15, 1004, 172), (19, 1014, 166)], (2.6, 2.6)); gal([(18, 1012, 166), (30, 1022, 148), (46, 1036, 128), (63, 1051, 115)], (2.6, 1.4)); gal([(15, 1003, 172), (18, 998, 160), (22, 999, 150), (22, 1004, 142)], (2.2, 1.6)); gal([(30, 1022, 148), (36, 1032, 146), (39, 1040, 140)], (2.2, 1.2)); gal([(0, 986, 188), (0, 988, 174), (0, 993, 162), (0, 1000, 154)], (2.4, 1.6), False); gal([(0, 1010, 172), (0, 1036, 140), (0, 1066, 104), (0, 1091, 77)], (2.8, 1.6), False)
for q, pr in (((22, 1005, 140), True), ((0, 1001, 152), False), ((40, 1042, 138), True)): elip(m, 'vela', p(*q), (3 * K,) * 3, galho, pr, 7)
# ---- movimento: nada no ar de velas abertas; no mergulho elas fecham
anima_voa(m, .22, bate=7., golpe='mergulho', queda='costas', deita={'corpo': (40, -14, 10), 'cabeca': (-16, 10, 6), 'cauda1': (-8, 0, 0), 'cauda2': (-12, 0, 0), **par('asa', 0, 0, 10)}, mexe={'vela': (3, 0, 2), 'nada': (6, 0, 8)}, tempos=dict(espera=2.8))
for _, _, poses in m.anims:                                                 # vela grande: bate menos que uma asa e nao se solta do topo
    for q in poses:
        for l in ('_E', '_D'):
            v = q.get('asa' + l)
            if v is not None and len(v) == 3: q['asa' + l] = (v[0] * .4, v[1] * .5, v[2] * .34)
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = 6, 9 * K, 7.2 * K; OC, NO = rv.pousa(m, cara, 17.4 * K, y_(199), 3.4 * K); print('olho', OC, NO); NO = uni(NO * V(1, .4, 1.05))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'a03cc8', 'f98fae', '24101c', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('festarrio', OC, NO, KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(7 * K, 4), fim=round(z_(982), 4), k=.08, teto=round(LB + 1.6 * K, 4), pintada=0), iris=[[214, 130, 240], [150, 60, 196], [80, 24, 120]], longe=5.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 4, .004)
CARAS = rv.caras(dict(abre=1.7, bravo=.15, pupila=.9, boca=0, sorriso=0), feliz=dict(boca=.8, arco=.8, sorriso=0), animado=dict(boca=1., sorriso=0), bravo=dict(boca=.5, sorriso=0), piscadinha=dict(boca=.3, sorriso=0), dormindo=dict(boca=0, arco=.3))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
