"""218 Veskoro, especial Agua: crocodilo largo e pesado, casco roxo de placas sobrepostas, vela de pipa em tres varas de bambu presa por arreio laranja, tres fluxos roxos no dorso e laco na ponta da cauda. Boca de sorriso cheia de presas, entreaberta em repouso como na ficha.
Medidas lidas na ficha com regua (perfil para a direita; frente com centro em X=798)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from cenas import *
from vivo import elip, suave, eixos
from voo import molde, poli
from potro import corpo, fatia
_VE, _AM, _RX, _LJ, _MF, _FL, _BB = ('778562', '57654a'), ('ecdb92', 'c4ae66'), ('7e3664', '562446'), ('f8ae2c', 'c47818'), ('fcf6e6', 'd8c8a4'), ('a24ccc', '7a30a4'), ('c8883c', '94602a')
verde, amar, roxo, laranj, marfim, fluxo, bambu = (dupla(*c) for c in (_VE, _AM, _RX, _LJ, _MF, _FL, _BB)); VE, VEE, AM, AME, RX, RXE, LJ, LJE, MF, MFE, BB, BBE, TINTA, BOCA, GOELA, LING = map(c1, (*_VE, *_AM, *_RX, *_LJ, *_MF, *_BB, '1c1a18', '94425a', '561e34', 'e27c8c'))
R = ReguaD(.0046, 1120, 407); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Veskoro', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1075, 330), p(0, 1130, 322), p(0, 1198, 276), p(62, 1160, 318), p(66, 1166, 362), p(61, 1172, 391), p(78, 1072, 325), p(92, 1056, 364), p(100, 1044, 390))
m.osso('queixo', 'cabeca', p(0, 1208, 270)); m.osso('vela', 'tronco', p(0, 1172, 228)); m.osso('cauda1', 'quadril', p(0, 1036, 335)); m.osso('cauda2', 'cauda1', p(0, 992, 312)); m.osso('fita4', 'cauda2', p(0, 954, 262))
for i, (X, Y) in enumerate(((1132, 246), (1100, 254), (1064, 272))): m.osso(f'fita{i + 1}', 'tronco', p(0, X, Y))
# ---- corpo largo numa pele so
C_ = [(1016, 336, 1016, 336, 0), (1026, 306, 1026, 372, 42), (1048, 288, 1048, 386, 66), (1084, 270, 1084, 391, 79), (1120, 254, 1120, 392, 80), (1155, 241, 1155, 386, 76), (1184, 234, 1182, 366, 67), (1204, 236, 1200, 338, 56), (1216, 244, 1212, 316, 46)]
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VE); t.cor(VEE, t.n[..., 1] < -.35); fr = X > 1168; b = np.where(fr, (a < 47) & (Y > 262), Y > 345 - .10 * (X - 1040)); t.cor(AM, b); t.cor(AME, b & (t.n[..., 1] < -.45))
    l = np.where(fr & (Y < 372), abs((Y - 316) % 20 - 10), abs((X - 1030) % 24 - 12)); t.cor(AME, b & (l < 1.2)); return t.img
corpo(m, R, [(*q[:4], q[4] * K) for q in C_], (2.6, 4.4), (6.6, 8), pele, 1.5)
def fat(X, k=1., ang=(0, 1), n=9):      # fatia do corpo em X, engordada k, entre dois angulos (0 = alto, 1 = lado)
    i = np.interp(X, [q[0] for q in C_], range(9)); a, b = C_[int(i)], C_[min(int(i) + 1, 8)]; f = i - int(i); q = [(1 - f) * u + f * v for u, v in zip(a, b)]; c, h = (q[1] + q[3]) / 2, (q[3] - q[1]) / 2; return [p(q[4] * k * np.sin(g) ** .9 if g > 0 else 0, X, c - h * k * np.cos(g)) for g in np.linspace(*[x * np.pi / 2 for x in ang], n)]
# ---- casco: placas sobrepostas, a da frente por cima
def casca(t): t.cor(RX); t.cor(RXE, (t.r > .84) | (t.c > .93)); return t.img
for X0, X1, k0, k1, g in ((1062, 1018, 1.03, 1.16, .74), (1104, 1050, 1.035, 1.13, .80), (1146, 1092, 1.04, 1.13, .80), (1192, 1130, 1.03, 1.14, .74)):
    G = []
    for u in (0, .22, .45, .68, .87, 1):
        X = X0 + (X1 - X0) * u; e = g * (.55 + .45 * np.sin(np.pi * min(1, .18 + u * .72)) ** .8) * (1 if u < .9 else .90); G.append(fat(max(X, 1022), k0 + (k1 - k0) * u ** 1.3, (0, e), 9))
    for j, q in enumerate(G[-1]): G[-1][j] = tuple(V(*q) - V(0, 0, 5 * K * abs(np.sin(j * np.pi / 4))))
    chapa(m, 'tronco' if X1 > 1080 else 'quadril', G, 5 * K, casca, (0, 1, 0), True, 1.3)
# ---- cabeca com mandibula de presas
LB = y_(270); Kr = rv.Cranio([rv.massa((0, y_(262), z_(1212)), (57 * K, 27 * K, 39 * K, 70 * K, 34 * K), 2.2), rv.massa((0, y_(262), z_(1258)), (45 * K, 19 * K, 14 * K, 44 * K, 60 * K), 2.4), rv.massa((32 * K, y_(243), z_(1210)), (22 * K, 21 * K, 20 * K, 25 * K, 24 * K))], y_(262), LB, z_(1212), ceu=8 * K, solda=8)
OV = []; LID = c1('8c9c74')
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(VE); t.cor(VEE, t.n[..., 1] < -.6)
    f = poli(X, Y, [(1219, 254), (1213, 242), (1215, 230), (1226, 225), (1242, 238), (1276, 248), (1252, 258), (1236, 265), (1226, 262)]) & (a > 9 + .20 * np.maximum(0, 1240 - X)); t.cor(RX, f)
    if len(OV): d = np.stack([abs(t.x), t.y, t.z], -1) - OV[0]; u, v = d @ OV[1] / (26 * K), (d @ OV[2] - 3 * K) / (18 * K); t.cor(LID, u * u + v * v < 1)
    bo = (X < 1213) & (Y > 270 - .55 * (1213 - X)) & (Y > 258) | (Y > 271); t.cor(AM, bo); t.cor(AME, bo & (t.n[..., 1] < -.7)); t.cor(TINTA, (X < 1213) & (X > 1192) & (abs(Y - 270 + .55 * (1213 - X)) < 1.2) & (Y > 257.5))
    t.cor(TINTA, (((X - 1289) / 4) ** 2 + ((a - 15) / 4.5) ** 2 < 1) & (Y < 254)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X < 1232)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1181, 1184, 1190, 1198, 1206, 1212, 1218, 1226, 1234, 1244, 1256, 1268)], 2.8); m.pecas[-1]['P'][0] = p(0, 1180, 256); m.pecas[-1]['espelho'] = True
def queixo(t): t.cor(AM); t.cor(AME, t.n[..., 1] < -.6); d = (t.u < .297) & (t.z < Kr.zl - 3 * K); t.cor(BOCA, d); t.cor(GOELA, d & (R.X(t.z) < 1230)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (1208, 1218, 1230, 1242, 1254, 1266, 1274)], 1.7, fundo=9 * K)
m.tubo('queixo', [(*p(0, 1220, 277), 26 * K, 3 * K), (*p(0, 1242, 275), 29 * K, 4 * K), (*p(0, 1260, 275), 22 * K, 3.6 * K), (*p(0, 1270, 276), 0, 0)], lambda t: t.cor(LING).img, 9, (0, 1, 0), livre=True, tampa=False)
def presa(o, X, r, h, s, dentro=1.5):     # presa na beira do labio
    F = Kr.fatia(z_(X)); w = F[(F[:, 1] <= LB + .002) & (np.arange(400) > 100)][0, 0] / K - dentro; m.tubo(o, [(*p(w, X, 270 - s * 3), r * K, r * K), (*p(w + .5, X, 270 + s * h * .45), r * .78 * K, r * .78 * K), (*p(w - .6, X + 1, 270 + s * h), 0, 0)], marfim, 7, (0, 0, 1), True, 1.3, tampa=False)
for X, r, h in ((1232, 5, 13), (1262, 5.6, 16), (1284, 4.6, 13)): presa('cabeca', X, r, h, 1)
for X, r, h in ((1247, 4.4, 10), (1271, 4.8, 12)): presa('queixo', X, r, h, -1, 5)
# ---- pernas curtas e garras
def per(t): t.cor(VE); t.cor(VEE, (volta(t, 190) > .55) | (t.n[..., 1] < -.6)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((52, 1158, 286, 18, 22), (62, 1160, 312, 29, 33), (67, 1163, 340, 29, 33), (65, 1166, 364, 23, 25), (62, 1171, 384, 24, 27), (62, 1174, 397, 26, 31), (62, 1174, 406, 25, 30), (62, 1174, 407, 0, 0))], (362, 391), per, 1.4, 13)
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((60, 1074, 296, 20, 24), (76, 1072, 322, 34, 38), (86, 1066, 348, 33, 36), (95, 1051, 372, 24, 26), (100, 1044, 389, 24, 27), (101, 1043, 399, 26, 30), (101, 1043, 406, 25, 29), (101, 1043, 407, 0, 0))], (364, 391), per, 1.4, 13)
for o, a, X in (('mao', 62, 1174), ('pe', 101, 1043)):
    for g, r in ((-46, 9), (-2, 10), (42, 9)):
        s, c = np.sin(np.radians(g + 5)), np.cos(np.radians(g + 5)); q = lambda d, Y: p(a + d * s, X + d * 1.12 * c, Y); elip(m, o, q(21, 397), (r * K, 9.6 * K, r * 1.1 * K), verde, True, 9); m.tubo(o, [(*q(24, 395), 6.6 * K, 6.6 * K), (*q(31, 397), 6 * K, 6 * K), (*q(40, 406), 0, 0)], marfim, 7, (0, 1, 0), True, tampa=False)
# ---- cauda erguida e laco
Q = suave(np.array([(0, 1050, 336, 50), (0, 1026, 336, 38), (0, 1002, 320, 27), (0, 982, 298, 18), (0, 966, 276, 10.5), (0, 955, 262, 6.5)], float), 2)
def cau(t): b = np.cos(t.u * 2 * np.pi); X, Y = R.X(t.z), R.Y(t.y); t.cor(VE); d = Y - np.interp(X, [955, 966, 982, 1002, 1026, 1050], [262, 276, 298, 320, 336, 336]); w = np.interp(X, [955, 966, 982, 1002, 1026, 1050], [6.5, 10.5, 18, 27, 38, 50]); q = d > .22 * w; t.cor(AM, q); t.cor(AME, q & ((abs((X + Y * -.6) % 15 - 7.5) < .9) | (d > .75 * w))); t.cor(RX, (d < -.45 * w - 1.5 * np.sin(X / 4.)) & (X > 975)); return t.img
for o, a, b in (('cauda1', 0, 5), ('cauda2', 5, 10)): m.tubo(o, [(*p(*q[:3]), q[3] * K, q[3] * K) for q in Q[a:b + 1]], cau, 12, (0, 1, .4), livre=True, dens=1.5, tampa=False)
elip(m, 'cauda2', p(0, 954, 260), (9.5 * K, 9 * K, 9 * K), laranj, False, 9); [elip(m, 'cauda2', p(6, X, Y), (5.4 * K,) * 3, laranj, True, 8) for X, Y in ((949, 254), (958, 266))]
def pf(t): r = t.r + .10 * np.sin(t.c * 7); t.cor(MF); t.cor(MFE, t.c > .72); q = (r < .30) | (r > .74); t.cor(RX, q); t.cor(RXE, q & (t.c > .72)); return t.img
for s, D, L in ((1, (-46, 14), (10, 17)), (-1, (-24, 58), (17, -8))):
    n_ = np.hypot(*D); G = []
    for f, w in ((.04, 3), (.3, 9), (.6, 14), (.85, 17), (1, 18)): G.append([p(s * (5 + 9 * f) + 3 * np.sin(f * 6) , 952 + D[0] * f * (1 - .16 * (abs(e) < .5) * (f == 1)) + e * w * -D[1] / n_, 262 + D[1] * f * (1 - .16 * (abs(e) < .5) * (f == 1)) - 7 * np.sin(np.pi * f) + e * w * D[0] / n_) for e in (-1, -.5, 0, .5, 1)])
    chapa(m, 'fita4', G, 2 * K, pf, (s, 0, 0), False, 1.6)
# ---- vela de pipa em tres varas
SV = lambda L, n=3: suave(np.array(L, float), n)
VC, VL = SV([(0, 1179, 226), (0, 1173, 196), (0, 1156, 167), (0, 1124, 139), (0, 1080, 118)]), SV([(38, 1161, 246), (41, 1151, 214), (47, 1131, 185), (54, 1105, 163), (61, 1070, 147)])
def vara(t): t.cor(BB); t.cor(BBE, volta(t, 180) > .4); return t.img
for P, r, par_ in ((VC, 4.6, False), (VL, 4.4, True)):
    friso(m, 'vela', [p(*q) for q in P], r * K, dupla(*_BB), par_, 7); T = lambda i: tuple(uni(V(*p(*P[min(i + 1, 12)])) - V(*p(*P[max(i - 1, 0)]))))
    for h in (.35, 1., 1.65): c = P[int(h)] * (1 - h % 1) + P[int(h) + 1] * (h % 1); no(m, 'vela', p(*c), 6.4 * K, marfim, T(1), par_, 9, .55)
    for h in (11.0, 11.5): c = P[int(h)] * (1 - h % 1) + P[min(12, int(h) + 1)] * (h % 1); no(m, 'vela', p(*c), 6.2 * K, laranj, T(11), par_, 9, .5)
    e = P[-1] + (P[-1] - P[-2]) * .35; elip(m, 'vela', p(*e), (8.4 * K,) * 3, laranj, par_, 10)
def pano(t): u = t.c + .16 * np.sin(np.pi * t.r); t.cor(MF); t.cor(MFE, t.r > .80); q = (u > .70) & (t.r < .72) | (t.c < .20 - .5 * abs(t.r - .5)) & (t.r > .2); t.cor(RX, q); t.cor(RXE, q & (t.r > .5)); return t.img
G = []
for r in np.linspace(0, 1, 7):
    l = []
    for s in np.linspace(.02, .98, 7): i = 11 - r * (8.4 - 1.6 * s + 4.0 * s * (1 - s) * -1 * 1.); i = i - 3.2 * s * (1 - s) * (1 - r); A, B = (np.array([np.interp(i, range(13), P[:, k]) for k in range(3)]) for P in (VC, VL)); q = A * (1 - s) + B * s; q[1] -= 7 * np.sin(np.pi * s) * np.sin(np.pi * (.15 + .7 * r)); l.append(p(*q))
    G.append(l)
chapa(m, 'vela', G, 1.6 * K, pano, (0, 0, 1), True, 1.8)
# ---- tres fluxos roxos
FX = ([(1137, 249, 5), (1120, 224, 6.4), (1094, 210, 6.4), (1078, 198, 6), (1066, 185, 6.4), (1034, 183, 7), (1008, 178, 6.4), (1004, 165, 4.6), (1030, 158, 0)], [(1106, 258, 5), (1086, 238, 6.4), (1060, 230, 6.2), (1048, 218, 6), (1024, 219, 6.8), (996, 222, 6.4), (986, 212, 5), (1010, 201, 0)], [(1070, 276, 5), (1050, 256, 6.4), (1030, 250, 6.2), (1006, 255, 6.4), (984, 252, 5.6), (979, 243, 4.4), (998, 236, 0)])
for i, L in enumerate(FX):
    P = SV([(4 * np.sin(j * 1.3 + i), *q) for j, q in enumerate(L)], 3); P[:, 3] = np.maximum(P[:, 3], 0); P[-1, 3] = 0; m.tubo(f'fita{i + 1}', [(*p(*q[:3]), q[3] * 1.05 * K, q[3] * .5 * K) for q in P], fluxo, 7, (1, 0, 0), livre=True, dens=1., tampa=False)
# ---- arreio laranja
def tira(o, P, r, fecha=False): friso(m, o, [p(*q) for q in P], r * K, laranj, True, 7, fecha)
tira('tronco', SV([(0, 1170, 229), (26, 1166, 233), (50, 1162, 247), (69, 1160, 270), (82, 1159, 296)], 2), 5.4); elip(m, 'tronco', p(38, 1161, 242), (9 * K, 6 * K, 9 * K), laranj, True, 9)
tira('tronco', SV([(88, 1159, 303), (87, 1183, 312), (77, 1199, 334), (54, 1196, 360), (36, 1176, 386), (34, 1150, 392), (62, 1130, 382), (83, 1124, 354), (87, 1130, 326)], 2)[:-1], 5, True)
cx = V(*p(88, 1159, 300)); w_ = uni(V(1, .35, 0)); up_ = uni(V(-.35, 1, 0))
def fiv(t): u, v = (np.stack([abs(t.x), t.y, t.z], -1) - cx) @ up_ / K, (t.z - cx[2]) / K; t.cor(LJ); t.cor(LJE, u < -7); t.cor(c1('6a3c10'), (abs(abs(u) - abs(v)) < 1.1) & (abs(u) < 4.6)); return t.img
m.tubo('tronco', [(*(cx + w_ * h * K), 11 * K * f, 10 * K * f) for h, f in ((-4, .9), (-3, 1), (3.5, 1), (5, .84))], fiv, 4, tuple(uni(up_ + V(0, 0, 1))), True, 2.6)
# ---- movimento: baixa o corpo, a vela arma, e investe de boca aberta soltando os fluxos
def descarga(Z, pn, P):
    arma = {**P((.10, 0, .10, 0), None, (.08, 0, .06, 0)), 'pos': (0, 0, -.14 * pn.L), 'baixa': .40, 'quadril': (6, 0, 0), 'tronco': (4, 0, 0), 'cabeca': (8, 0, 0), 'vela': (-16, 0, 0), 'cauda1': (-14, 0, 0), **{f'fita{i}': (14, 0, 0) for i in (1, 2, 3)}}
    bate = {**P((.08, 0, .42, 0), (.08, 0, .30, 0), (0, 0, -.30, 22)), 'pos': (0, 0, .16 * pn.L), 'baixa': .16, 'leva': .12, 'quadril': (-6, 0, 0), 'tronco': (-4, 0, 0), 'cabeca': (-14, 0, 0), 'vela': (26, 0, 0), 'cauda1': (12, 0, 0), **{f'fita{i}': (-30 + 6 * i, 0, 0) for i in (1, 2, 3)}}
    sac = lambda s: {**bate, 'baixa': .22, 'cabeca': (2, 13 * s, 8 * s), 'vela': (12, 0, 0)}
    return cena((0, Z), (.24, arma), (.36, {**arma, 'baixa': .46, 'vela': (-20, 0, 0)}), (.47, bate, 'bate'), (.56, sac(1)), (.66, sac(-1)), (.84, {**Z, 'baixa': .12}), (1, Z))
anima_quadrupede(m, 15, nuca=.4, rabo=8, queda='barriga', marcha='passo', mexe={'vela': (3, 0, 2), 'cauda1': (2, 8, 0), 'cauda2': (3, 10, 0), 'fita1': (5, 4, 0), 'fita2': (6, 5, 0), 'fita3': (6, 5, 0), 'fita4': (6, 8, 0)}, cenas=dict(ataque=descarga), tempos=dict(ataque=1.5, andar=1.05))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = 15, 21 * K, 15 * K; OC, NO = rv.pousa(m, cara, 33 * K, y_(244), 9 * K); print('olho', OC, NO); NO = uni(NO * V(1, .35, 1)); LA, AL = eixos(NO, GIRO); OV[:] = [OC, LA, AL]
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .002, NO, A, B, GIRO, 'fcc83c', '8c9c74', '1c1a18', (-.026, .002, .004, .006, .007))
MED = rv.medidas('veskoro', OC, NO, KO, dict(y=round(LB - .004, 4), z=round(float(Kr.ponta()), 4), l=round(44 * K, 4), fim=round(z_(1212), 4), k=.16, teto=round(LB + 12 * K, 4), pintada=0), iris=[[255, 222, 96], [250, 196, 52], [206, 140, 24]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 8, .008)
S0 = dict(sorriso=0); CARAS = rv.caras(dict(abre=1.35, bravo=.75, pupila=.62, sorriso=0, boca=.38), assustado=S0, feliz=dict(sorriso=0, boca=.6), animado=S0, bravo=dict(sorriso=0, bravo=1.3, boca=.75), triste=dict(sorriso=0, boca=.1), desconfiado=dict(sorriso=0, boca=.15), piscadinha=S0, dormindo=dict(sorriso=0, boca=.08), ferido=S0)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
