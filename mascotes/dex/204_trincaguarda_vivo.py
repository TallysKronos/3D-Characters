"""204 Trincaguarda, jovem: cerbero de quatro patas, ameixa de listras laranja, focinho creme e chama de ouro na testa; peitoral em coracao com turquesa, manto vinho, braceletes, tres chaves e rabiola trancada com tres losangos. A cabeca do meio mostra os dentes na arte, por isso tem mandibula e rosto vivo; as dos lados sao serias, de olho pintado.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=792)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cerbero import *
from cerbero import _LA, _VI, _OU, _AM, _CR
from corpos import *
from cenas import *
from etrusco import tranca
from potro import mecha, corpo
R = Regua(.0036, 1085, 402); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Trincaguarda', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1140, 272), p(0, 1075, 272), p(0, 1022, 218), p(54, 1040, 262), p(58, 1048, 312), p(57, 1030, 372), p(38, 1150, 280), p(47, 1156, 325), p(54, 1182, 376))
O0, O2, k0, k2 = p(0, 990, 175), p(70, 1004, 207), .58 * K, .53 * K; M0, M2 = base_((0, -.06, 1)), base_((.86, -.05, .51))
m.osso('queixo', 'cabeca', tuple(V(*O0) + M0 @ V(0, -40, -14) * k0)); m.osso('cabeca2', 'tronco', p(48, 1030, 236), True); m.osso('orelha', 'cabeca', p(17, 1008, 158), True); m.osso('lenco', 'tronco', p(0, 1000, 316)); m.osso('cauda1', 'quadril', p(0, 1172, 266)); m.osso('cauda2', 'cauda1', p(0, 1214, 214))
# ---- corpo de listras
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(AM); t.cor(AME, t.n[..., 1] < -.35)
    for x0, w in ((1066, 6), (1088, 7), (1110, 6)): f = np.clip((292 - Y) / 46, 0, 1); q = abs(X - (x0 - .50 * (Y - 246))) < w * f; t.cor(LA, q); t.cor(LAE, q & (t.n[..., 1] < .2))
    t.cor(LA, (Y > 294 + .06 * (X - 1060)) & (X > 1050) & (X < 1130) & (t.n[..., 1] > -.80)); return t.img
corpo(m, R, [(1186, 284, 1186, 284, 0), (1178, 262, 1177, 304, 21 * K), (1150, 250, 1148, 318, 34 * K), (1112, 247, 1112, 312, 34 * K), (1078, 246, 1078, 308, 37 * K), (1044, 236, 1044, 316, 45 * K), (1012, 228, 1010, 314, 43 * K), (994, 236, 991, 300, 30 * K), (988, 268, 988, 268, 0)], (2, 3.6), (90, 91), pele, 1.7)
# ---- pescocos com divisa laranja
def pesc(t):
    Y = R.Y(t.y); a = np.arccos(np.clip(t.n[..., 2], -1, 1)); t.cor(AM); t.cor(AME, a > 1.9)
    for y in (219, 243): t.cor(LA, abs(Y - y + 16 * a) < 6.5)
    return t.img
m.tubo('tronco', [(*p(0, 1040, 262), 34 * K, 36 * K), (*p(0, 1028, 236), 27 * K, 30 * K), (*p(0, 1017, 212), 22 * K, 24 * K), (*p(0, 1010, 186), 19 * K, 21 * K)], pesc, 12, (0, 0, 1), livre=True, dens=1.5, tampa=False)
def pes2(t): s = t.v; t.cor(AM); t.cor(AME, t.n[..., 1] < -.4); t.cor(LA, abs(s - .50 + .18 * np.cos(t.u * np.pi)) < .13); return t.img
m.tubo('cabeca2', [(*p(36, 1044, 260), 26 * K, 28 * K), (*p(50, 1030, 240), 21 * K, 24 * K), (*p(60, 1018, 224), 17 * K, 20 * K), (*p(65, 1010, 210), 15 * K, 17 * K)], pes2, 10, (.6, 0, .8), True, 1.5, tampa=False)
# ---- as tres cabecas
MASC = [(42, 2), (28, 19), (8, 28), (-16, 24), (-40, 15), (-70, 16), (-44, -4), (-66, -20), (-24, -46), (2, -60), (24, -38), (34, -4)]; CREM = [(72, -4), (40, 4), (13, -3), (10, -20), (4, -50), (-2, -72), (72, -84)]
CHAMA = [(40, -1), (40, 4.2), (27, 3.4), (18, 5.5), (15, 13), (2, 18), (9, 9), (4, 6.5), (-12, 11), (0, 3.6), (-20, 1), (-20, -1)]
CREM0 = [(72, -3), (42, 3), (27, -7), (21, -24), (13, -48), (8, -72), (72, -84)]
def cara2(t, crem=CREM):
    a, h, s = abs(t.x), t.y, t.z; t.cor(AM); t.cor(AME, h < -50); q = poli(s, h, MASC); t.cor(LA, q); t.cor(LAE, q & (h < -16)); c = poli(s, h, crem); t.cor(CR, c); t.cor(CRE, c & (t.n[..., 1] < -.55)); t.cor(OU, (h > 0) & poli(s, a, CHAMA)); return t.img
def lado_(t):
    cara2(t); a, h, s = abs(t.x), t.y, t.z; f = a > 9; t.cor(TINTA, f & poli(s, h, [(28, -9), (20, 7), (4, 14), (-20, 23), (-10, 9), (-6, -4), (6, -10), (22, -11)])); w = f & poli(s, h, [(24, -8), (17, 3), (4, 8), (-7, 10), (-3, -1), (7, -7.5)]); t.cor(BRANCO, w); r = np.hypot(s - 12, h + .5); t.cor(OUE, w & (r < 7.4)); t.cor(c1('ffb224'), w & (r < 6)); t.cor(TINTA, w & (r < 3))
    t.cor(TINTA, (s > 26) & (s < 63) & (abs(h - np.interp(s, [26, 34, 46, 60], [-45, -41, -44, -39])) < 1.3)); return t.img
TF = [(laranja, [(40, 2, -34, 13), (54, 8, -58, 12), (60, 16, -86, 0)]), (laranja, [(38, -20, -28, 14), (52, -26, -50, 12), (58, -28, -78, 0)])]
coloca(m, cao(m, 'cabeca2', lado_, tufos=TF, alto=84), O2, M2, k2, True)
OV, KO, LB = [], .235, lambda s: -40. + 0 * s
def meio(t): cara2(t, CREM0); d = (t.u > .76) & (t.z > -13) & (t.z < 56); t.cor(GOELA, d); return t.img
def jaw(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.55); d = (t.u < .235) & (t.z < 54); t.cor(GOELA, d); return t.img
i0 = len(m.pecas); cao(m, 'cabeca', cara2, tufos=[(laranja, [(38, 4, -14, 14), (62, 12, -34, 12), (86, 24, -52, 0)]), (laranja, [(37, -18, -10, 15), (58, -21, -30, 12), (80, -16, -48, 0)]), (ameixa, [(26, 22, -46, 16), (36, 30, -76, 13), (40, 44, -108, 0)]), (laranja, [(30, 0, -50, 15), (38, 0, -84, 13), (38, 6, -116, 0)]), (ameixa, [(26, -24, -46, 17), (34, -32, -84, 14), (32, -36, -120, 0)])], alto=88); m.pecas.pop(i0); novo = len(m.pecas); cao_boca(m, meio, jaw, LB); m.pecas[i0:] = m.pecas[novo:] + m.pecas[i0:novo]
for q in m.pecas[i0:]:      # orelhas nos ossos proprios, para as caras
    if q['osso'] == 'cabeca' and q['n'] == 8 and len(q['P']) == 8: q['osso'] = 'orelha_E' if q['P'][..., 0].mean() > 0 else 'orelha_D'
m.tubo('cabeca', [(0, 34, -10, 13, 11), (0, 48, -22, 10, 8), (0, 70, -36, 0, 0)], ameixa, 6, (0, 0, 1), livre=True, tampa=False)
br = lambda t: t.cor(BRANCO).img
for x in (1, -1):
    for a, s, h, r in ((9, 49, 9, 4.2), (15.5, 38, 12, 4.6), (19, 27, 7, 4.2), (22.5, 15, 7, 4.2)): m.tubo('cabeca', [(a * x, LB(s) + 5, s, r, r), (a * x, LB(s) - h, s, 0, 0)], br, 5, (0, 0, 1), livre=True, tampa=False)
    for a, s, h, r in ((12, 44, 9, 4), (17, 32, 6, 4), (20.5, 20, 6, 4)): m.tubo('queixo', [(a * x, LB(s) - 6, s, r, r), (a * x, LB(s) + h - 3, s, 0, 0)], br, 5, (0, 0, 1), livre=True, tampa=False)
m.tubo('queixo', [(0, -47, -8, 11, 3), (0, -46, 16, 12, 3.5), (0, -47, 36, 9, 3), (0, -48, 44, 0, 0)], lambda t: t.cor(LING).img, 7, (0, 1, 0), livre=True, tampa=False)
def mundo(t):      # o olho do meio e pintado em metros, na propria pele
    meio(t); g = t.x, t.y, t.z; q = (t.p * k0) @ M0.T + V(*O0); t.x, t.y, t.z = q[..., 0], q[..., 1], q[..., 2]; olho_solto(t, OV, KO, 'ffb224', '160c14', 'fff6e6'); t.x, t.y, t.z = g; return t.img
m.pecas[i0]['pinta'] = mundo; coloca(m, i0, O0, M0, k0); cara = m.pecas[i0]['pinta']; m.pecas[i0].update(livre=False, espelho=True)
# ---- peitoral em coracao, manto e chaves
XF = lambda x, Y, f=0: np.interp(Y, [228, 246, 272, 312], [996, 984, 979, 1000]) + 25 * (abs(x) / 52) ** 2.2 - f
def peito(t, x, y):
    a = abs(x); b = y < np.interp(a, [0, .25, .5, .75, 1], [.40, .60, .70, .68, .60]); t.cor(LA); t.cor(LAE, (y > .5) & (a > .84)); t.cor(VI, b); t.cor(VIE, b & (y < .56 * a + .06)); return t.img
friso(m, 'tronco', coracao(m, 'tronco', lambda x, y: p(x, XF(x, 313 - y, 3), 313 - y), 51, 81, 5 * K, peito, n=7, nr=6, dens=1.3), 3.4 * K, ouro, False, 6, True); joia(m, 'tronco', lambda x, y: p(x, XF(x, 268 - y, 8), 268 - y), 12, 24, 5 * K, 2 * K); no_(m, 'tronco', p(50, 1000, 262), 8 * K, (.7, 0, .8), True)
fio(m, 'tronco', [p(*q) for q in ((0, 994, 318), (12, 997, 316), (22, 1003, 310), (30, 1014, 302))], 3 * K, ouro); no_(m, 'tronco', p(0, 991, 318), 7 * K); no_(m, 'tronco', p(17, 996, 315), 7 * K, (.3, 0, 1), True); chave(m, 'lenco', p(0, 991, 322), 31 * K)
for s in (1, -1): chave(m, 'lenco', p(17 * s, 996, 319), 28 * K, (.25 * s, 0, 1))
def mant(t): t.cor(VI); t.cor(VIE, (t.c * 2.5 + .2) % 1 > .55); q = (t.r > .68) | (t.c < .07); t.cor(OU, q); t.cor(OUE, q & (t.c > .62)); t.cor(LA, t.r < .10); t.cor(VIE, t.c > .995); return t.img
TM, BM = [(34, 1000, 238), (46, 1010, 232), (54, 1026, 226), (50, 1046, 226), (38, 1066, 230), (22, 1080, 236)], [(53, 996, 258), (76, 1002, 262), (98, 1022, 272), (84, 1048, 262), (62, 1070, 270), (46, 1104, 240)]
ME = [tuple((np.array(a) + np.array(b)) / 2 + (6, 0, -7)) for a, b in zip(TM, BM)]; chapa(m, 'tronco', [[p(*q) for q in l] for l in (TM, ME, BM)], 5 * K, mant, (.6, 1, .1), True, 1.5)
petala(m, p, K, 'tronco', [(0, 1062, 236, 16), (0, 1082, 240, 13), (0, 1106, 243, 0)], folha_(*_LA, *_AM, .12), (0, 1, 0), False, 4, 4, 1.3)
# ---- pernas, braceletes e patas
def fren(t): Y = R.Y(t.y); t.cor(AM); t.cor(AME, volta(t, 230) > .5); g = volta(t, 60 + .9 * (Y - 280)); t.cor(LA, (Y < 302) & (Y > 256) & (g > 1 - .10 * np.clip((302 - Y) / 26, 0, 1))); return t.img
def tras(t):
    X, Y = R.X(t.z), R.Y(t.y); t.cor(AM); t.cor(AME, volta(t, 200) > .75); o = volta(t, 80) > -.35
    t.cor(LA, o & poli(X, Y, [(1186, 262), (1150, 264), (1122, 284), (1136, 288), (1122, 312), (1150, 330), (1146, 300), (1160, 296), (1146, 284)])); t.cor(LA, (Y > 338) & (Y < 372 + 7 * np.sin(X / 3.2)) & (volta(t, 20) > -.2 + .5 * np.sin(Y / 5.5))); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((52, 1040, 244, 20, 30), (57, 1040, 272, 21, 28), (59, 1046, 300, 17, 21), (58, 1042, 330, 15, 17), (57, 1033, 358, 13, 15), (57, 1030, 382, 16, 18))], (312, 372), fren, 1.6, 12)
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((34, 1152, 262, 20, 33), (42, 1149, 290, 23, 34), (46, 1153, 316, 19, 27), (50, 1168, 334, 16, 21), (53, 1180, 350, 13, 15), (54, 1183, 368, 12.5, 13), (55, 1182, 385, 16, 17))], (325, 376), tras, 1.6, 12)
def bracel(t): c = abs(((t.c * 360 + 5) % 360) - 180) / 180; t.cor(VI); t.cor(VIE, t.c > .6); t.cor(LA, t.r < .34 + .16 * np.cos(t.c * 2 * np.pi * 3)); f = np.minimum(abs(t.c - .5), 1) < .022; t.cor(OU, (t.r < .13) | (t.r > .90) | f); t.cor(LAE, t.c > .995); return t.img
cano(m, p, K, 'antebraco', (58, 1046, 304), (57, 1031, 372), ((.02, 25, 9), (.30, 23, 0), (.62, 19, 0), (.86, 17.5, 0)), (-175, 175), 5, bracel, 13, 1.5); friso(m, 'antebraco', [V(*p(57, 1033, 363)) + V(np.sin(g) * 18.5, 0, np.cos(g) * 20) * K for g in np.arange(10) * np.pi / 5], 3 * K, ouro, True, 5, True); no_(m, 'antebraco', p(57, 1012, 362), 8.5 * K, (.05, 0, 1), True)
pata3(m, p, K, 'mao', 58, 1050, 984, 374, 402, 27, ameixa, creme); pata3(m, p, K, 'pe', 56, 1200, 1142, 378, 402, 25, ameixa, creme)
# ---- rabiola
C = [(0, 1170, 268), (0, 1196, 254), (0, 1212, 226), (0, 1213, 198), (0, 1203, 174), (0, 1190, 160)]; tranca(m, 'cauda1', [p(*q) for q in C[:3]], 9.5 * K, ameixa, 17 * K); tranca(m, 'cauda2', [p(*q) for q in C[2:]], 8.5 * K, ameixa, 15 * K); no_(m, 'cauda1', p(0, 1178, 262), 11 * K, (0, .5, -1), eixo=(0, .5, -.8)); no_(m, 'cauda2', p(0, 1204, 172), 10 * K, (.8, .4, -.6))
for a, b, o in (((0, 1188, 156), (0, 1122, 106), (1, .3, -.4)), ((-7, 1186, 162), (-44, 1120, 142), (-1, .75, -.45)), ((7, 1186, 166), (44, 1112, 186), (1, .75, -.45))): v = V(*b) - V(*a); c = V(*a) + v * .16; m.tubo('cauda2', [(*p(0, 1194, 164), 4 * K, 4 * K), (*p(*c), 4 * K, 4 * K)], ameixa, 6, livre=True); no_(m, 'cauda2', p(*c), 7.5 * K, o); losango_(m, 'cauda2', p(*c), p(*b), 17 * K, 5 * K, o)
# ---- movimento
vig = lambda f: {'cabeca2_E': (3 * S(f, 1, .2), 9 * S(f, 1, .15), 0), 'cabeca2_D': (3 * S(f, 1, .55), 9 * S(f, 1, .45), 0)}
anima_quadrupede(m, 20, bote='mordida', nuca=.7, rabo=8, mexe={'cabeca2': (2, 0, 2), 'orelha': (3, 0, 4), 'lenco': (6, 0, 4)}, extra=dict(espera=vig, ataque=lambda f: par('cabeca2', -14 * np.sin(np.pi * f), -30 * np.sin(np.pi * f), 0), vitoria=lambda f: par('cabeca2', -8 * abs(S(f)), 0, 0)))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); W0 = lambda a, h, s: V(*O0) + M0 @ V(a, h, s) * k0
e = W0(23.5, 4, 26); OV[:] = rv.pousa(m, cara, e[0], e[1], .014); OV[1] = uni(OV[1] * V(.72, .5, 1)); lb, pt_, fd = W0(0, -40, 30), W0(0, -40, 59), W0(0, -40, -12)
MED = rv.medidas('trincaguarda', OV[0], OV[1], KO, dict(y=round(float(lb[1]) - .005, 4), z=round(float(pt_[2]), 4), l=round(float(19 * k0), 4), fim=round(float(fd[2]), 4), k=.16, teto=round(float(lb[1] + 10 * k0), 4), pintada=0), iris=[[255, 214, 96], [250, 166, 30], [170, 84, 12]], longe=4.4); MED['olho'] = plano(OV, 27)
CARAS = rv.caras(dict(abre=1.25, bravo=1.2, pupila=.7, sorriso=0, boca=.30), feliz=dict(boca=.5, sorriso=0), bravo=dict(abre=1.45, bravo=1.9, boca=.55), animado=dict(boca=.9, sorriso=0), triste=dict(boca=0), dormindo=dict(boca=0), desconfiado=dict(boca=.15))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
