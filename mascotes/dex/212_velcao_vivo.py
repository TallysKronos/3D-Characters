"""212 Velcao, jovem: cao de neve (husky com border collie), pelo preto de peito, focinho e patas brancas, raio branco na testa, pontas petroleo, duas velas de pipa em varas presas nos ombros por nos vermelhos e cauda-pluma com fio vermelho e duas folhas. A arte tem a boca fechada: so traco.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=773)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cerbero import *
from corpos import *
from cenas import *
from potro import mecha, corpo
from canino_vivo import pata, orelha
_PR, _BR, _PE, _MD = ('3c3c42', '28282e'), ('f8f3ee', 'c6bcba'), ('12707c', '0c4e58'), ('f0ce9a', 'c49a62')
preto, branco, petro, vara = (dupla(*c) for c in (_PR, _BR, _PE, _MD)); PR, PRE, BR, BRE, PE, PEE, MD, MDE, NZ = map(c1, (*_PR, *_BR, *_PE, *_MD, '17171b'))
R = Regua(.0034, 1085, 397); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Velcao', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1125, 256), p(0, 1050, 256), p(0, 990, 215), p(34, 1010, 262), p(38, 1010, 318), p(38, 998, 370), p(28, 1134, 268), p(34, 1163, 326), p(35, 1178, 372))
O0, k0 = p(0, 955, 199), .70 * K; M0 = base_((0, -.07, 1)); W0 = lambda a, h, s: V(*O0) + M0 @ V(a, h, s) * k0
m.osso('orelha', 'cabeca', p(20, 978, 176), True); m.osso('asa', 'tronco', p(43, 997, 259), True); m.osso('cauda1', 'quadril', p(0, 1142, 224)); m.osso('cauda2', 'cauda1', p(0, 1136, 160)); m.osso('fita1', 'cauda2', p(0, 1239, 134))
# ---- corpo
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; z = 5 * abs((X / 13) % 2 - 1); t.cor(PR); t.cor(PRE, t.n[..., 1] < -.4)
    b = (Y > np.interp(X, [940, 985, 1020, 1060, 1090, 1112, 1135, 1142], [150, 205, 284, 288, 272, 252, 236, 400]) + z); t.cor(BR, b); t.cor(BRE, b & (t.n[..., 1] < -.45)); return t.img
corpo(m, R, [(1172, 254, 1172, 254, 0), (1163, 232, 1162, 280, 20 * K), (1138, 222, 1134, 290, 33 * K), (1095, 221, 1092, 292, 31 * K), (1055, 214, 1055, 302, 35 * K), (1018, 194, 1020, 310, 40 * K), (990, 176, 988, 302, 39 * K), (974, 176, 966, 272, 31 * K), (962, 190, 956, 238, 20 * K), (956, 212, 956, 212, 0)], (2, 3.6), (6.6, 8.2), pele, 1.7)
# ---- cabeca de cao, com mascara preta e traco da boca
CL = [(72, 12), (42, 12), (34, 2), (31, -14), (20, -19), (6, -13), (-12, -6), (-30, -20), (-18, -30), (-34, -46), (-14, -60), (-10, -84), (72, -84)]
OV, KO = [], .255
def rosto(t):
    a, h, s = abs(t.x), t.y, t.z; t.cor(PR); t.cor(PRE, h < -52); c = poli(s, h, CL) | ((a < .5 * np.clip(s - 17, 0, 40)) & (s > 17)); t.cor(BR, c); t.cor(BRE, c & ((t.n[..., 1] < -.55) | (h < -50)))
    t.cor(BR, (a > 8) & poli(s, h, [(26, 11), (16, 18), (2, 32), (3, 23), (-14, 27), (-2, 17), (10, 13)]))
    t.cor(c1('74747f'), (a > 9) & (np.hypot((s - 33) / 6.5, (h - 1) / 7.5) < 1))      # palpebra: fechado, o traco do olho sumia no pelo preto
    t.cor(NZ, (s > 20) & (s < 62) & (abs(h - np.interp(s, [20, 27, 36, 48, 60], [-49, -41, -39, -43, -38])) < 1.5)); return t.img
i0 = len(m.pecas); cao(m, 'cabeca', rosto, tufos=[(preto, [(34, 14, -20, 15), (48, 14, -36, 13), (64, 20, -58, 0)]), (preto, [(35, 2, -16, 16), (52, -2, -34, 13), (72, -4, -52, 0)]), (petro, [(36, -8, -4, 17), (55, -18, -14, 15), (74, -36, -26, 0)]), (petro, [(34, -2, -22, 16), (56, -8, -34, 14), (78, -20, -50, 0)])])
P_ = m.pecas[i0]['P']; f_ = np.clip((P_[..., 2] - 8) / 55, 0, 1); P_[..., 0] *= 1 - .20 * f_; P_[..., 1] += np.clip(-44 - P_[..., 1], 0, 99) * .45 * np.minimum(1, f_ * 2); P_[..., 2] += 5 * f_; m.pecas[i0 + 1]['P'][..., 2] += 5      # focinho de lobo, mais fino
m.pecas[i0 + 1]['pinta'] = lambda t: (t.cor(NZ), t.cor(c1('5a5a64'), t.n[..., 1] > .6), t.img)[-1]
m.pecas[i0:] = [q for q in m.pecas[i0:] if not (q['n'] == 8 and len(q['P']) == 8)]
for q in ([(0, 26, 4, 13), (0, 46, -2, 11), (0, 68, -16, 0)], [(0, 42, -14, 15), (0, 62, -26, 12), (0, 78, -48, 0)]): m.tubo('cabeca', [(*v[:3], v[3], v[3] * .6) for v in q], preto, 6, (0, 0, 1), livre=True, tampa=False)
def mundo(t):
    rosto(t); g = t.x, t.y, t.z; q = (t.p * k0) @ M0.T + V(*O0); t.x, t.y, t.z = q[..., 0], q[..., 1], q[..., 2]; olho_solto(t, OV, KO, 'f0a428', '17171b'); t.x, t.y, t.z = g; return t.img
m.pecas[i0]['pinta'] = mundo; coloca(m, i0, O0, M0, k0); cara = m.pecas[i0]['pinta']; m.pecas[i0].update(livre=False, espelho=True)
orelha(m, R, (21 * K, 980, 182), (24 * K, 979, 133), 15 * K, PR, PE, BR, (.34, .05, 1), .008, .56)
# raio da testa: folha rente a pele, porque a pele e pintada em espelho
FR = {}
def testa(x, Y):
    if (x, Y) not in FR: q, n = rv.pousa(m, cara, x * K, R.p(0, 0, Y)[1], .010); FR[x, Y] = q + n * .0035
    return FR[x, Y]
for q in ([(3, 172), (-11, 190), (-1, 190), (3, 183)], [(3, 183), (-1, 190), (-4, 207), (11, 183)]): m.placa('cabeca', [testa(*v) for v in q], lambda t: t.cor(BR).img, None, (0, .6, 1), False, 1.6, livre=True)
# ---- juba preta e peito branco em mechas
for q in ([(0, 984, 186, 24), (0, 1002, 168, 18), (0, 1022, 154, 0)], [(0, 998, 194, 25), (0, 1022, 176, 18), (0, 1044, 171, 0)], [(0, 1014, 206, 25), (0, 1038, 192, 17), (0, 1060, 189, 0)], [(20, 988, 188, 20), (40, 1000, 182, 15), (62, 1016, 178, 0)], [(26, 994, 204, 21), (44, 1006, 202, 15), (60, 1024, 200, 0)], [(24, 1006, 212, 22), (36, 1026, 208, 15), (42, 1050, 208, 0)]): mecha(m, 'tronco', R, [(a * K, X, Y, r) for a, X, Y, r in q], preto, .7, None, 7, 1.1, 2)
for q in ([(0, 962, 236, 25), (0, 951, 276, 19), (0, 960, 318, 0)], [(17, 962, 238, 21), (25, 956, 272, 15), (22, 966, 306, 0)], [(29, 970, 234, 21), (39, 970, 262, 15), (35, 978, 298, 0)], [(33, 982, 232, 17), (46, 984, 246, 13), (50, 990, 268, 0)]): mecha(m, 'tronco', R, [(a * K, X, Y, r) for a, X, Y, r in q], branco, .75, None, 8, 1.2, 2)
# ---- pernas
def fren(t): Y = R.Y(t.y); t.cor(PR); t.cor(PRE, volta(t, 210) > .55); b = Y > 356 - 9 * abs(((t.u * 6) % 2) - 1); t.cor(BR, b); t.cor(BRE, b & (volta(t, 200) > .6)); return t.img
def tras(t):
    X, Y = R.X(t.z), R.Y(t.y); o = volta(t, 90) > -.1; t.cor(PR); t.cor(PRE, volta(t, 210) > .6); t.cor(BR, o & poli(X, Y, [(1112, 246), (1126, 240), (1136, 300), (1118, 300), (1104, 280)])); t.cor(PE, o & poli(X, Y, [(1128, 252), (1166, 286), (1150, 316)]))
    b = Y > 340 - 10 * abs(((t.u * 6) % 2) - 1); t.cor(BR, b); t.cor(BRE, b & (volta(t, 200) > .6)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((26, 1012, 238, 18, 28), (36, 1012, 268, 21, 28), (40, 1010, 298, 20, 24), (39, 1008, 326, 15, 18), (37, 1006, 350, 11, 13), (37, 1001, 372, 10.5, 12.5), (38, 998, 388, 12, 14))], (316, 368), fren, 1.7, 12)
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((20, 1130, 242, 18, 34), (29, 1136, 270, 23, 36), (34, 1146, 300, 20, 27), (35, 1164, 326, 14, 17), (35, 1178, 344, 10.5, 12.5), (35, 1180, 366, 10, 12), (36, 1176, 388, 12, 13))], (326, 370), tras, 1.7, 12)
pata(m, R, 'mao', 40 * K, 1008, 960, 372, 19 * K, branco); pata(m, R, 'pe', 38 * K, 1186, 1140, 373, 18 * K, branco)
for o, c, q in (('braco', preto, [(40, 988, 290, 13), (43, 980, 312, 10), (39, 978, 336, 0)]), ('braco', branco, [(48, 992, 294, 13), (54, 986, 318, 10), (52, 984, 344, 0)]), ('braco', petro, [(52, 1004, 286, 14), (63, 1002, 308, 11), (66, 1002, 336, 0)]), ('braco', branco, [(52, 1016, 296, 13), (58, 1022, 318, 10), (56, 1026, 342, 0)]), ('braco', petro, [(44, 1026, 288, 14), (49, 1036, 312, 11), (46, 1044, 334, 0)]), ('braco', preto, [(28, 1000, 298, 13), (23, 998, 322, 10), (21, 1000, 346, 0)]),
    ('coxa', preto, [(36, 1160, 256, 15), (40, 1176, 264, 11), (37, 1190, 274, 0)]), ('coxa', preto, [(38, 1164, 274, 15), (41, 1178, 288, 11), (37, 1186, 306, 0)]), ('coxa', branco, [(40, 1130, 292, 12), (44, 1132, 308, 9), (43, 1138, 326, 0)])): mecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in q], c, .45, True, 6, 1.1, 2)
# ---- velas de pipa nos ombros
A, B, C, D, E, M = (V(*p(*q)) for q in ((46, 995, 260), (54, 1020, 214), (97, 1090, 183), (118, 1098, 236), (82, 1047, 294), (74, 1043, 262)))
vela = lambda c, s, *P: m.placa('asa', P, lambda t: t.cor(c).img, lambda t: t.cor(s).img, (.7, 0, .7), True, 1.1)
vela(BR, BRE, A, B, M); vela(BR, BRE, B, C, M); vela(PE, PEE, C, D, M); vela(BR, BRE, M, D, E); vela(BRE, BRE, A, M, E)
for a, b in ((A, B), (B, B + (C - B) * 1.03)): m.tubo('asa', [(*a, 3.6 * K, 3.6 * K), (*b, 3.6 * K, 3.6 * K)], vara, 7, (.13, .31, .94), True)
for q in ((A, M), (M, D)): friso(m, 'asa', q, .9 * K, preto, True, 3)
no_(m, 'asa', tuple(B), 6.5 * K, (.8, .3, .5), True, tuple(C - B)); no_bola(m, 'tronco', tuple(A + V(1, 0, 1) * 3 * K), 10 * K, 'e02c1c', '8c1410', (.75, 0, .66), True)
m.tubo('tronco', [(*p(49, 996, 268), 3 * K, 1.6 * K), (*p(52, 1001, 281), 4.4 * K, 1.8 * K)], verm, 5, (.7, 0, .7), True)
# ---- cauda-pluma
def pluma(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(BR); t.cor(BRE, t.n[..., 1] < -.35); return t.img
ch = lambda o, c, ac, *q: mecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in q], c, ac, None, 9, 1.2, 3)
ch('cauda1', pluma, 1.1, (0, 1140, 228, 9), (0, 1143, 206, 16), (0, 1136, 178, 23), (0, 1136, 148, 24), (0, 1150, 118, 0)); ch('cauda2', pluma, 1.15, (0, 1134, 170, 19), (0, 1142, 138, 25), (0, 1168, 113, 20), (0, 1200, 108, 14), (0, 1226, 118, 8), (0, 1240, 135, 0))
ch('cauda2', pluma, 1., (0, 1126, 160, 16), (0, 1126, 130, 15), (0, 1152, 97, 0)); ch('cauda2', pluma, 1., (0, 1150, 126, 16), (0, 1174, 102, 14), (0, 1214, 95, 0)); ch('cauda2', petro, 1.5, (0, 1148, 176, 12), (0, 1156, 144, 13), (0, 1184, 126, 11), (0, 1212, 124, 8), (0, 1238, 134, 0))
ch('cauda1', pluma, .9, (0, 1142, 226, 9), (0, 1166, 214, 15), (0, 1190, 206, 13), (0, 1202, 189, 0)); ch('cauda1', pluma, .8, (0, 1146, 210, 12), (0, 1164, 186, 15), (0, 1180, 172, 12), (0, 1199, 156, 0)); ch('cauda2', pluma, .8, (20, 1136, 156, 14), (31, 1146, 134, 13), (38, 1172, 122, 0))
fio(m, 'fita1', [p(0, 1239, 134), p(0, 1245, 148), p(0, 1246, 164)], 2.4 * K, verm, False); no_(m, 'fita1', p(0, 1239, 134), 8 * K, (.9, 0, .4)); no_(m, 'fita1', p(0, 1246, 164), 8 * K, (.9, 0, .4))
def folha(t): t.cor(BR); t.cor(BRE, t.c > .97); t.cor(PE, t.r < .42 - .22 * t.c); return t.img
for s, q in ((1, [(0, 1242, 168, 1.5), (2, 1234, 190, 10), (2, 1231, 208, 10), (2, 1223, 230, .6)]), (-1, [(0, 1249, 168, 1.5), (-2, 1257, 190, 9), (-2, 1258, 206, 9), (-2, 1262, 228, .6)])): lamina(m, 'fita1', [(*p(a, X, Y), w * K) for a, X, Y, w in q], 2.4 * K, folha, (1, 0, .45), 2 * K, False, 1.6)
# ---- movimento: intercepta, um bote rasteiro com as velas abertas
def intercepta(Z, pn, P):
    arma = {**P((.10, 0, .10, 0), None, (.10, 0, .06, 0)), 'pos': (0, 0, -.24 * pn.L), 'baixa': .34, 'quadril': (8, 0, 0), 'tronco': (6, 0, 0), 'cabeca': (-14, 0, 0), **par('asa', 0, 26, 0), 'cauda1': (12, 0, 0)}
    voa = {**P((0, .30, .75, 12), (0, .24, .60, 12), (0, .06, -.55, 34)), 'salto': .10 * pn.H, 'pos': (0, 0, .10 * pn.L), 'leva': .10, 'quadril': (-6, 0, 0), 'tronco': (-4, 0, 0), 'cabeca': (4, 0, 0), **par('asa', 0, -30, 14), 'cauda1': (-14, 0, 0)}
    trava = {**P((.10, 0, .55, 0), (.06, 0, .25, 0), (.04, 0, -.25, 16)), 'pos': (0, 0, .20 * pn.L), 'baixa': .30, 'leva': .10, 'quadril': (4, 10, 0), 'tronco': (5, 16, 0), 'cabeca': (4, 14, 0), **par('asa', 0, -36, 18), 'cauda1': (10, -10, 0)}
    return cena((0, Z), (.24, arma), (.33, {**arma, 'baixa': .38}), (.45, voa, 'bate'), (.54, trava, 'cai'), (.68, {**trava, 'baixa': .24}), (.86, {**P((0, .10, .15, 6), None, (0, 0, -.05, 0)), 'baixa': .12, 'leva': .05}), (1, Z))
anima_quadrupede(m, 24, nuca=.7, rabo=8, deitado={'asa_E': (0, 40, 0), 'asa_D': (0, -64, 0)}, mexe={'asa': (0, 5, 3), 'orelha': (3, 0, 4), 'fita1': (8, 0, 5)}, cenas=dict(ataque=intercepta), extra=dict(vitoria=lambda f: par('asa', 0, -18 * abs(S(f)), 8 * abs(S(f)))))
rv.separa_forro(m); rv.margem(m); e = W0(20.5, 2, 24); OV[:] = rv.pousa(m, cara, e[0], e[1], .016); OV[1] = uni(OV[1] * V(.72, .5, 1))
MED = rv.medidas('velcao', OV[0], OV[1], KO, iris=[[255, 206, 92], [238, 158, 36], [160, 90, 18]], longe=4.4); MED['olho'] = plano(OV, 24)
CARAS = rv.caras(dict(abre=1.25, bravo=1.6, pupila=.75, boca=0, sorriso=0), bravo=dict(abre=1.3, bravo=2.1))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
