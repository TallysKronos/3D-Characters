"""248 Cacau adulto: fera vinho de peito creme e presas longas, chifres de folha verde, casca laranja em duas metades nas costas com nervuras douradas, argolas e cordas, rabiola de duas folhas creme. A casca abre como asa no ataque e na vitoria, como na ficha. A arte mostra o rugido: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=838)."""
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
_VI, _CR, _VE, _LA, _OU, _NO = ('8e4044', '5f2632'), ('fde6c0', 'd9b48c'), ('a5ad30', '767c22'), ('ec7a2c', 'bd4f1c'), ('eeb036', 'b87a20'), ('9a4538', '6a2c28')
vinho, creme, verde, lar, ouro, corda = (dupla(*c) for c in (_VI, _CR, _VE, _LA, _OU, _NO)); VI, VIE, CR, CRE, VE, VEE, LA_, LAE, OU, OUE, TINTA, BOCA, GOELA, LING, FUN, DEN, NAR = map(c1, (*_VI, *_CR, *_VE, *_LA, *_OU, '1c0c0e', '8a2c34', '3a0c14', 'ee8c8c', '50541a', '7a2f18', 'b4585c'))
R = Regua(.0064, 1090, 380); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Cacau adulto', (1024, 1024), 15000, min_tri=300); SV = lambda L, n=2: suave(np.array(L, float), n)
quadrupede(m, p(0, 1172, 275), p(0, 1090, 260), p(0, 1012, 220), p(48, 1030, 250), p(52, 1024, 312), p(48, 1014, 360), p(42, 1174, 282), p(46, 1186, 328), p(46, 1180, 362)); m.osso('orelha', 'cabeca', p(34, 1012, 186), True); m.osso('asa', 'tronco', p(5, 1062, 204), True); m.osso('cauda1', 'quadril', p(0, 1206, 284)); m.osso('cauda2', 'cauda1', p(0, 1231, 316))
# ---- corpo
def pele(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VI); t.cor(VIE, t.n[..., 1] < -.5); q = (X > 1100) & (X < 1150) & (Y > 296 + .010 * (X - 1125) ** 2) & (a > 20); t.cor(CRE, q); return t.img
corpo(m, R, [(1213, 288, 1213, 288, 0), (1202, 268, 1203, 316, 30 * K), (1176, 243, 1178, 330, 43 * K), (1132, 217, 1135, 318, 50 * K), (1082, 206, 1085, 312, 53 * K), (1042, 203, 1040, 314, 55 * K), (1010, 208, 1006, 318, 50 * K), (988, 226, 984, 312, 37 * K), (974, 268, 974, 268, 0)], (2.4, 3.6), (90, 91), pele, 1.7)
def perna_(t): t.cor(VI); t.cor(VIE, t.n[..., 0] * np.sign(t.x) < -.5); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(38 * K, 1030, 218, 20 * K, 34 * K), (49 * K, 1031, 240, 31 * K, 44 * K), (54 * K, 1031, 268, 32 * K, 41 * K), (52 * K, 1026, 298, 27 * K, 32 * K), (50 * K, 1018, 328, 24.5 * K, 27.5 * K), (49 * K, 1015, 352, 25 * K, 27 * K), (48 * K, 1014, 368, 27 * K, 28 * K)], (312, 354), perna_, 1.7)
perna(m, R, ('coxa', 'canela', 'pe'), [(32 * K, 1172, 262, 16 * K, 26 * K), (43 * K, 1174, 280, 29 * K, 38 * K), (47 * K, 1177, 294, 31 * K, 38 * K), (47 * K, 1185, 320, 25 * K, 28 * K), (46 * K, 1186, 344, 22 * K, 24 * K), (46 * K, 1182, 366, 24 * K, 26 * K)], (328, 354), perna_, 1.7)
def patao(osso, a, X0, X1, topo, w):
    H = (0, 1, 0); L = X0 - X1; h = 380 - topo; q = lambda a, f, y: p(a, X0 - L * f, 380 - y); m.tubo(osso, [(*q(a, 0, h * .46), w * .68 * K, h * .44 * K), (*q(a, .26, h * .53), w * .95 * K, h * .53 * K), (*q(a, .54, h * .50), w * K, h * .50 * K), (*q(a, .76, h * .40), w * .9 * K, h * .38 * K)], creme, 14, H, True)
    for d in (-1.5, -.5, .5, 1.5): f = .80 - .045 * abs(d); elip(m, osso, q(a + d * w * .50, f, h * .42), (w * .285 * K, h * .42 * K, L * .20 * K), creme, True, 9)
patao('mao', 48, 1042, 969, 349, 33); patao('pe', 46, 1208, 1146, 354, 28)
# ---- pelo: peito creme em ponta e camadas vinho
mc = lambda o, q, f=vinho, h=.5: mecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, n=6, voltas=2)
def peito(t): a, Y = abs(t.x) / K, R.Y(t.y); t.cor(CR); t.cor(CRE, (Y > 262) & (a < 9 - .10 * abs(Y - 285)) | (a > 21 - .10 * (Y - 230)) & (Y > 236)); return t.img
m.tubo('tronco', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((996, 208, 28, 22), (986, 226, 37, 22), (981, 246, 37, 20), (979, 264, 29, 17), (979, 284, 18, 13), (980, 304, 9, 8), (983, 324, 0, 0))], peito, 16, livre=True, dens=1.8)
for q in ([(34, 992, 216, 18), (45, 978, 244, 15), (44, 976, 274, 0)], [(52, 1006, 220, 19), (62, 994, 246, 15), (64, 998, 280, 0)], [(30, 984, 256, 16), (39, 974, 282, 12), (36, 978, 314, 0)], [(58, 1028, 226, 18), (70, 1030, 250, 13), (74, 1040, 280, 0)]): mc('tronco', q)
for q in ([(56, 1000, 262, 17), (62, 988, 288, 12), (59, 990, 318, 0)], [(66, 1024, 266, 16), (74, 1030, 292, 11), (71, 1040, 320, 0)], [(56, 1048, 268, 18), (66, 1062, 296, 13), (64, 1064, 326, 0)]): mc('braco', q)
mc('antebraco', [(60, 1040, 312, 13), (66, 1050, 334, 9), (62, 1054, 354, 0)]); mc('coxa', [(64, 1192, 290, 15), (70, 1206, 314, 11), (66, 1210, 340, 0)]); mc('coxa', [(58, 1158, 296, 14), (64, 1152, 316, 9), (60, 1150, 336, 0)])
for q in ([(0, 1196, 276, 17), (0, 1214, 300, 13), (0, 1214, 334, 0)], [(18, 1192, 278, 15), (24, 1208, 304, 11), (24, 1208, 332, 0)]): mc('quadril', q, vinho, .7)
# ---- casca em duas metades (abre pela crista, que a nervura do meio esconde)
S_ = SV([(1048, 209), (1070, 185), (1104, 169), (1145, 170), (1186, 191), (1219, 228), (1240, 278)]); E_ = SV([(56, 1054, 222), (76, 1084, 240), (86, 1114, 254), (87, 1147, 264), (79, 1182, 271), (50, 1215, 276), (3, 1242, 284)]); TH = np.radians([0, 14, 28, 42, 55, 67, 79, 90])
def cas(i, g, f=0.): (X0, Y0), (a, X1, Y1) = S_[i], E_[i]; q = 1 - np.cos(g); s = np.sin(g) ** .95 if g else 0; return p((a + f * .5) * s, X0 * (1 - q) + X1 * q, Y0 * (1 - q) + Y1 * q - f * np.cos(g))
def pano(t): t.cor(LA_); c, r = t.c, t.r; t.cor(LAE, r > .70 + .16 * abs(((c * 2.5) % 1) * 2 - 1)); t.cor(LAE, (abs(r - .32 - .06 * np.sin(c * 7)) < .02) & (c > .15) & (c < .8)); return t.img
GC = chapa(m, 'asa', [[cas(i, g) for i in range(len(S_))] for g in TH], 4 * K, pano, (0, 1, 0), True, 1.6); forro(m, 'asa', GC, (0, 1, 0), 5.4 * K, lambda t: (t.cor(DEN), t.cor(LAE, t.r > .93), t.img)[-1], True)
def fio(o, L, r, cor, par=True, n=8):
    """Cordao sem torcao: a frente do anel e a normal do plano da curva (no friso, a curva que passa pela direcao de referencia da um no)."""
    P = np.array([tuple(q) for q in L], float); T = uni(np.gradient(P, axis=0)); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]; m.tubo(o, [(*q, r, r) for q in P], cor, n, tuple(f), par, .8, livre=not par, tang=T, corte=C)
fz = lambda o, L, r, par=True, cor=ouro, n=8: fio(o, L, r * K, cor, par, n)
fz('tronco', [cas(i, 0, 2.4) for i in range(len(S_))], 4.8, False); I_ = range(len(S_)); fz('asa', [cas(i, np.radians(24 + 10 * np.sin(np.pi * i / 12)), 1.5) for i in I_][:-1], 3.6); fz('asa', [cas(i, np.radians(52 + 8 * np.sin(np.pi * i / 12)), 1.5) for i in I_][:-1], 3.6); fz('asa', [p(*q) for q in E_], 4.2)
for a, X, Y, r in ((72, 1069, 230, 9.5), (83, 1184, 271, 8.5)): no_bola(m, 'asa', p(a, X, Y), r * K, *_OU, (1, .1, -.1), True, .8)
for s, w in ((0, 0), (8, 4), (-7, 8)): fz('asa', [p(*q) for q in SV([(74, 1069, 235), (84 + .4 * w, 1086, 266 + .6 * s), (88 + .4 * w, 1116, 288 + s), (88 + .4 * w, 1152, 291 + s), (84, 1184, 276)])], 1.7, True, ouro, 5)
for s in (-5, 3): fz('asa', [p(*q) for q in SV([(84, 1184, 276), (88 + s * .4, 1190 + s, 296), (87 + s, 1192 + s, 316), (84 + s * 1.2, 1189 + 1.6 * s, 298), (83, 1184, 277)])], 1.6, True, ouro, 5)
# ---- rabiola
fz('cauda1', [p(*q) for q in SV([(0, 1200, 278), (0, 1214, 292), (0, 1229, 312)])], 5.6, False)
for X, Y, r in ((1226, 309, 9.5), (1232, 316, 10), (1238, 322, 8.5)): elip(m, 'cauda2', p(0, X, Y), (r * K, r * K, 5.6 * K), corda, False, 11, 'z')
def folhao(o, L, lado, cor, esp=3., arco=4, par=False):
    Q = SV(L, 3); P = np.array([p(*q[:3]) for q in Q]); T = uni(np.gradient(P, axis=0)); E = uni(np.cross(T, V(*lado))); N = np.cross(E, T); return chapa(m, o, [[P[k] + E[k] * Q[k, 3] * K * h - N[k] * (1 - h * h) * arco * K * min(1, Q[k, 3] / 10) for h in (-1, -.5, 0, .5, 1)] for k in range(len(Q))], esp * K, cor, lado, par, 1.8)
def fcreme(t): t.cor(CR); t.cor(CRE, (t.c > .72) & (t.r < .8) | (abs(t.c - .5) < .03) & (t.r < .55)); return t.img
for e in (1, -1): folhao('cauda2', [(3 * e, 1240, 320, 4), (15 * e, 1252, 310 + 12 * (e < 0), 15), (27 * e, 1270, 298 + 22 * (e < 0), 18), (36 * e, 1285, 288 + 26 * (e < 0), 10), (42 * e, 1297, 278 + 30 * (e < 0), 1)], (.78 * e, .15, .62), fcreme)
# ---- cabeca
LB = y_(205.5); Kr = rv.Cranio([rv.massa((0, y_(190), z_(1000)), (39 * K, 34 * K, 30 * K, 32 * K, 28 * K)), rv.massa((0, y_(196), z_(974)), (19 * K, 13 * K, 17 * K, 22 * K, 28 * K), 2.4)], y_(196), LB, z_(968), ceu=4 * K, solda=6); OV, KO = [], 78 * K
MZ = [(-1, 199), (8, 199), (16, 205), (22, 197), (32, 196), (44, 192), (38, 203), (50, 206), (40, 214), (36, 240), (-1, 240)]
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1006; t.cor(VI); t.cor(VIE, X > 1014); q = f & poli(a, Y, MZ); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.5)); t.cor(CR, f & poli(a, Y, [(17, 186), (24, 178), (34, 172), (28, 182), (24, 188)])); t.cor(CR, (X < 970) & (Y > 192 + .30 * (X - 953)) & (a > 0)); t.cor(NAR, (X < 978) & (a < 7.5) & (Y > 172) & (Y < 191)); olho_solto(t, OV, KO, '8a4a34', '1c0c0e'); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 963)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1027, 1022, 1012, 1002, 992, 983, 976, 970, 965, 961, 958, 956)], 3.4); m.pecas[-1]['P'][0] = p(0, 1028, 190); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 986, 207))
def queixo(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.45); d = (t.u < .297) & (t.z < Kr.zl - 1.4 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 8 * K) & (R.X(t.z) < 968)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (971, 967, 963, 960, 957.5)], 2.3, fundo=5 * K)
elip(m, 'cabeca', p(0, 953, 190), (5.6 * K, 4 * K, 4 * K), lambda t: (t.cor(c1('6a2630')), t.cor(TINTA, t.n[..., 1] < -.35), t.img)[-1], False, 11)
m.tubo('cabeca', [(*p(17, 965, 203), 5 * K, 4.4 * K), (*p(18, 960.5, 211), 5 * K, 4.4 * K), (*p(18, 960, 222), 3.4 * K, 3 * K), (*p(17, 962, 233), 0, 0)], lambda t: (t.cor(c1('fff4dc')), t.cor(CRE, t.n[..., 0] * np.sign(t.x) < -.5), t.img)[-1], 9, par=True, tampa=False)
m.tubo('queixo', [(*p(7, 959, 207), 2 * K, 2 * K), (*p(7, 958.4, 200.5), 0, 0)], creme, 6, par=True, tampa=False)
for q in ([(0, 978, 170, 10), (0, 984, 154, 8), (0, 1002, 136, 0)], [(9, 982, 170, 9), (15, 990, 158, 7), (18, 1008, 146, 0)], [(0, 1000, 168, 13), (0, 1016, 158, 10), (0, 1040, 156, 0)], [(20, 988, 172, 8), (27, 996, 166, 6), (34, 1008, 160, 0)]): mc('cabeca', q)
tf = lambda o, q, f=vinho: m.tubo(o, [(*p(a, X, Y), r * K, r * .5 * K) for a, X, Y, r in SV(q)], f, 6, (0, 0, 1), True, 1.4, tampa=False)      # tufo para o lado
for q, f in (([(30, 990, 194, 13), (44, 993, 196, 9), (58, 1000, 190, 0)], creme), ([(28, 990, 206, 14), (44, 994, 210, 10), (60, 1003, 212, 0)], creme), ([(20, 986, 217, 13), (32, 990, 226, 9), (44, 1000, 236, 0)], creme), ([(34, 1006, 182, 13), (46, 1008, 182, 8), (56, 1014, 175, 0)], vinho), ([(32, 1006, 214, 18), (48, 1012, 226, 12), (62, 1022, 238, 0)], vinho)): tf('cabeca', q, f)
# ---- chifres de folha
def orelha_(o, I, F, dobra, dens=2.):
    I, F = SV(I), SV(F); G = [[a * (1 - s) + b * s + V(0, dobra * np.sin(np.pi * s) * np.sin(np.pi * min(1, .12 + i / (len(I) - 1))), 0) for s in (0, .2, .4, .6, .8, 1)] for i, (a, b) in enumerate(zip(I, F))]
    def f(t): c = t.c; t.cor(VE); t.cor(VEE, c > .90); q = (c > .42 + .22 * t.r) & (c < .90) & (t.r < .78); t.cor(FUN, q); return t.img
    H = chapa(m, o, [[p(*q) for q in l] for l in G], 4 * K, f, (.2, 0, 1), True, dens); forro(m, o, H, (.2, 0, 1), 5.4 * K, verde, True)
orelha_('orelha', [(17, 984, 173), (27, 998, 164), (37, 1016, 152), (41, 1034, 136), (32, 1040, 118)], [(40, 1018, 204), (64, 1040, 196), (77, 1054, 170), (64, 1056, 138), (35, 1042, 117)], 12)
# ---- movimento: abre a casca, ergue a frente e bate as patas
def tece(Z, pn, P):
    ab = lambda z, y=-14: par('asa', -6, y, z)
    arma = {**P((.05, 0, .08, 0), None, (.05, 0, .05, 0)), 'pos': (0, 0, -.12), 'baixa': .26, 'quadril': (6, 0, 0), 'tronco': (4, 0, 0), 'cabeca': (10, 0, 0), **ab(12)}; alto = {**P((.06, .40, .30, 14), None, (.06, 0, -.05, 0)), 'baixa': .03, 'leva': .05, 'quadril': (-22, 0, 0), 'tronco': (-9, 0, 0), 'cabeca': (8, 0, 0), **ab(74, -26)}
    bate = {**P((.10, 0, .34, 0), None, (.05, 0, -.08, 0)), 'leva': .12, 'baixa': .30, 'quadril': (10, 0, 0), 'tronco': (8, 0, 0), 'cabeca': (-14, 0, 0), **ab(52, -20)}
    return cena((0, Z), (.20, arma), (.36, alto, 'bate'), (.44, {**alto, 'quadril': (-24, 0, 0)}), (.52, bate, 'cai'), (.62, {**bate, 'baixa': .24, **ab(60, -22)}, 'bate'), (.74, bate), (1, Z))
anima_quadrupede(m, 18, nuca=.45, queda='barriga', marcha='passo', deitado={**par('braco', -44, 0, 14), **par('antebraco', -2), **par('mao', 42), **par('coxa', 54, 0, 22), **par('canela', 8), **par('pe', -46), 'cabeca': (6, 8, 4)}, mexe={'orelha': (1.5, 0, 2), 'cauda1': (4, 6, 0), 'cauda2': (5, 7, 0), 'asa': (0, 0, 1.5)}, extra=dict(vitoria=lambda f: par('asa', -4, -16, 40 + 16 * S(f, 2))), cenas=dict(ataque=tece), tempos=dict(espera=2.8, andar=1.1, ataque=1.6))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 18 * K, y_(187.5), 4 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .4, 1))
MED = rv.medidas('cacauAdulto', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(15 * K, 4), fim=round(z_(968), 4), k=.08, teto=round(LB + 4 * K, 4), pintada=0), iris=[[176, 104, 70], [128, 66, 44], [66, 28, 24]], longe=5.2); MED['olho'] = plano(OV, 20)
CARAS = rv.caras(dict(abre=1.15, bravo=1., pupila=.65, boca=0, sorriso=0), feliz=dict(boca=.35, sorriso=0), animado=dict(abre=1.4, boca=.8, sorriso=0, bravo=.4), bravo=dict(boca=1., sorriso=0, bravo=1.5), assustado=dict(abre=1.7, boca=.5), piscadinha=dict(sorriso=0, boca=0), triste=dict(boca=0), dormindo=dict(boca=0, arco=.3), desconfiado=dict(boca=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
