"""226 Voto do Elo, especial Sombra: lobo escuro de pe sob velo de cordeiro que vira armadura: capuz de aba com losango, juba de flocos, couraca creme de faixa vermelha com o no de Eremor no peito, ombreiras em flocos, manoplas com losango, saiote, grevas em tres camadas, duas pipas nas costas e rabiola de losangos. A ficha mostra a boca aberta no ataque, por isso tem mandibula.
Medidas lidas na ficha com regua (perfil para a direita; frente com centro em X=776)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from canino_vivo import ReguaD, inteira, orelha, olho_solto, plano
from chas_vivo import tronco_
from corpos import *
from cerbero import pata3
from guerreiro_vivo import dedos
from general_vivo import grade
from lynx import saia_segue
from vivo import elip, suave
from voo import molde, poli
_PR, _CR, _VM, _OU, _TE = ('4b394a', '30242f'), ('fbe3bf', 'dcae82'), ('e23a33', 'a5241f'), ('f0bd3c', 'bd8022'), ('2ab4b4', '187c80')
preto, creme, verm, ouro, teal = (dupla(*c) for c in (_PR, _CR, _VM, _OU, _TE)); PR, PRE, CR, CRE, VM, VME, OU, OUE, TE, TEE, TINTA, BOCA, GOELA = map(c1, (*_PR, *_CR, *_VM, *_OU, *_TE, '140c14', 'a83040', '561420'))
R = ReguaD(.0050, 1082, 409); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Voto do Elo', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 1084, 232), p(0, 1084, 198), p(0, 1084, 108), p(46, 1078, 136), p(66, 1076, 188), p(90, 1086, 240), p(28, 1084, 250), p(42, 1081, 314), p(54, 1079, 386))
m.osso('orelha', 'cabeca', p(16, 1088, 58), True); m.osso('asa', 'tronco', p(40, 1046, 122), True); m.osso('saia', 'quadril', p(30, 1084, 208), True); m.osso('pano', 'quadril', p(0, 1112, 212)); m.osso('fita1', 'quadril', p(-28, 1050, 200)); m.osso('fita2', 'fita1', p(-92, 1002, 250))
def fila(m, o, c, eixo, r, n=3, passo=.8, par=True, cor=None):      # no de corda: gomos lado a lado no eixo da vareta
    c, e = V(*c), uni(V(*eixo)); f = V(0, 0, 1) if abs(e[2]) < .8 else V(0, 1, 0)
    for i in range(n): b = c + e * r * passo * (i - (n - 1) / 2); m.tubo(o, [(*(b + e * r * s), r * w, r * w) for s, w in ((-.46, .66), (-.2, 1), (.2, 1), (.46, .66))], cor or verm, 9, tuple(f), par, livre=not par, tang=[tuple(e)] * 4, dens=.8)
def laco_(o, c, r, par=True): no_bola(m, o, c, r, *_VM, (0, 0, 1), par)
# ---- corpo escuro e barriga
TR = [(268, 1084, 1084, 0), (258, 1062, 1104, 18), (240, 1054, 1114, 29), (218, 1056, 1112, 28), (198, 1060, 1110, 22), (180, 1056, 1114, 26), (160, 1048, 1119, 34), (140, 1046, 1116, 39), (126, 1052, 1106, 31), (116, 1062, 1102, 20), (106, 1068, 1104, 15.5), (92, 1070, 1106, 15)]
tronco_(m, R, TR, (228, 196), lambda t: (t.cor(PR), t.cor(PRE, (t.n[..., 1] < -.3) | (R.X(t.z) < 1068)), t.img)[-1], 1.5)
# ---- couraca creme de faixa vermelha, costas e no de Eremor
def cour(t): a, Y = abs(t.x) / K, R.Y(t.y); t.cor(CR); t.cor(CRE, (t.r > .80) | (t.c > .84) & (t.r > .3)); d = Y - (182 - .80 * a); t.cor(VM, (d > -7.5) & (d < 6)); t.cor(CRE, t.c > .995); return t.img
grade(m, p, K, 'tronco', ([(0, 1110, 127), (13, 1113, 119), (25, 1107, 116), (35, 1090, 118)], [(0, 1125, 146), (17, 1124, 142), (33, 1114, 138), (43, 1092, 136)], [(0, 1127, 172), (16, 1124, 164), (31, 1114, 156), (40, 1092, 152)], [(0, 1121, 203), (12, 1119, 187), (26, 1112, 176), (36, 1090, 166)]), cour, esp=4, dens=2.2)
grade(m, p, K, 'tronco', ([(0, 1052, 112), (18, 1054, 113), (36, 1066, 118)], [(0, 1037, 144), (20, 1040, 142), (43, 1066, 138)], [(0, 1039, 172), (18, 1042, 166), (38, 1066, 156)], [(0, 1050, 200), (12, 1050, 184), (32, 1066, 168)]), lambda t: (t.cor(CR), t.cor(CRE, (t.r > .72) | (t.c > .7) & (t.r > .4)), t.img)[-1], (0, 0, -1), 4)
co = lambda L, r, c, par=True, o='tronco', fe=False: friso(m, o, [p(*q) for q in L], r * K, c, par, 7, fe)
co([(33, 1108, 125), (27, 1118, 130), (20, 1125, 136), (13, 1129, 141)], 3.8, verm); co([(34, 1109, 128), (36, 1113, 146), (37, 1112, 164)], 1.7, ouro); fila(m, 'tronco', p(34, 1109, 125), (.6, -.2, .6), 6.4 * K, 3, .66); laco_('tronco', p(37, 1113, 165), 4.6 * K)
LC = lambda cx, cy, rx, ry, g0, dz: [(cx + rx * np.cos(g) * np.cos(g0) - ry * np.sin(g) * np.sin(g0), 1131 + dz * np.cos(2 * g), cy + rx * np.cos(g) * np.sin(g0) + ry * np.sin(g) * np.cos(g0)) for g in np.linspace(0, 2 * np.pi, 15)[:-1]]
co(LC(9, 145, 12, 7.4, -.35, 2.), 2.7, verm, fe=True); co(LC(0, 152, 8.4, 11, 0, 2.4), 2.7, verm, False, fe=True)
m.tubo('tronco', [(*p(a, X, Y), 3.2 * K, 1.2 * K) for a, X, Y in ((7, 1129, 135), (7, 1134.5, 139), (4.6, 1135.5, 149), (2, 1134.5, 160), (1.4, 1129, 165))], teal, 6, (0, 0, 1), livre=True)
# ---- ombreiras em duas camadas de flocos
def floc(v):
    def f(t): u = (t.c * 3) % 1; t.cor(CR); t.cor(CRE, (t.r > .80 - .22 * np.sin(np.pi * u)) & (t.r < .90 - .10 * np.sin(np.pi * u)) | (abs(u - .02) < .03) & (t.r > .45)); t.cor(VM, v & (t.c < .30) & (t.r < .72) & (t.r > .2)); t.cor(CRE, t.c > .995); return t.img
    return f
placa3(m, p, K, 'braco', [(34, 1112, 130), (48, 1112, 127), (62, 1100, 126), (68, 1080, 126), (62, 1058, 127), (44, 1044, 130)], [(38, 1120, 146), (56, 1117, 144), (76, 1103, 143), (83, 1080, 143), (75, 1056, 144), (49, 1040, 147)], [(42, 1118, 163), (59, 1115, 158), (85, 1105, 171), (90, 1080, 161), (83, 1053, 171), (52, 1040, 163)], 4, floc(True), (.7, .5, .3), 10, dens=1.7)
placa3(m, p, K, 'braco', [(29, 1108, 123), (38, 1110, 117), (50, 1100, 114), (56, 1080, 113), (50, 1058, 115), (34, 1048, 120)], [(35, 1121, 134), (52, 1119, 130), (71, 1104, 128), (77, 1080, 127), (70, 1056, 129), (46, 1040, 134)], [(40, 1122, 149), (58, 1119, 143), (83, 1107, 153), (89, 1080, 144), (81, 1052, 153), (51, 1038, 148)], 4, floc(False), (.7, .5, .3), 10, dens=1.7)
# ---- bracos, manoplas com losango e maos de garra
esc_ = lambda t: (t.cor(PR), t.cor(PRE, volta(t, 200) > .3), t.img)[-1]
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((44, 1078, 132, 13, 17), (54, 1077, 154, 14, 16), (62, 1076, 174, 12, 13), (66, 1076, 189, 12, 13), (78, 1081, 214, 12.5, 13.5), (88, 1085, 236, 10, 11), (91, 1087, 246, 9, 10))], (188, 238), esc_, 1.4, 10)
def manop(t):
    d = abs(t.c - .5) / .150 + abs(t.r - .47) / .33; t.cor(CR); t.cor(CRE, (t.r > .82) | (t.c > .72)); t.cor(VM, (d < 1) & (d > .52)); f = (t.c > .16) & (t.c < .30); t.cor(VM, f & (t.r > .10) & (t.r < .62)); t.cor(CRE, t.c > .995); return t.img
cano(m, p, K, 'antebraco', (66, 1076, 188), (90, 1086, 240), ((.02, 17, 15), (.22, 23, 9), (.58, 24, 0), (.86, 19, -6), (1.0, 14.5, -9)), (-82, 262), 4, manop, 15, 1.9)
ar = lambda s, g, r: tuple(np.array((66, 1076, 188), float) * (1 - s) + np.array((90, 1086, 240), float) * s + np.array((r * np.sin(np.radians(g)), r * np.cos(np.radians(g)), 0)))
co([ar(-.12, 40, 21), ar(.08, 22, 23), ar(.32, 4, 26)], 1.8, ouro, o='antebraco'); co([ar(.32, 4, 26), ar(.66, 4, 24.5), ar(.94, 4, 18)], 1.8, ouro, o='antebraco'); laco_('antebraco', p(*ar(.32, 4, 28)), 5.4 * K); laco_('antebraco', p(*ar(.95, 4, 19)), 4.6 * K)
dedos(m, p(92, 1088, 248), K, .66, 1, preto, preto, creme, True)
# ---- saiote de velo, paineis vermelhos com vareta e pano da frente
fc = folha_(*_CR)
for L, o, bo in (([(20, 1062, 204, 16), (38, 1050, 232, 21), (44, 1042, 272, 0)], (.4, .1, -1), 'saia'), ([(30, 1084, 208, 19), (54, 1084, 236, 23), (64, 1082, 272, 0)], (1, .2, 0), 'saia'), ([(28, 1080, 197, 18), (50, 1078, 214, 20), (61, 1076, 240, 0)], (1, .4, -.1), 'saia'), ([(27, 1102, 200, 14), (44, 1106, 222, 18), (54, 1102, 252, 0)], (.7, .2, .7), 'saia')): petala(m, p, K, bo, L, fc, o, True, 4, 7, 1.5)
petala(m, p, K, 'quadril', [(0, 1054, 202, 17), (0, 1040, 232, 22), (0, 1036, 272, 0)], fc, (0, .1, -1), False, 4, 7, 1.5)
def painel(t): t.cor(VM); t.cor(VME, t.r > .8); t.cor(CR, t.c > .70 + .2 * t.r); return t.img
grade(m, p, K, 'saia', ([(16, 1115, 204), (23, 1114, 202), (32, 1109, 204)], [(22, 1121, 226), (32, 1119, 230), (44, 1112, 232)], [(24, 1123, 246), (38, 1119, 254), (52, 1110, 264)]), painel, (.4, .1, 1), 3, 1.8)
co([(18, 1118, 205), (22, 1123, 224), (26, 1125, 243)], 1.9, ouro, o='saia'); laco_('saia', p(18, 1119, 204), 5.6 * K); laco_('saia', p(26, 1126, 244), 4.8 * K)
petala(m, p, K, 'pano', [(0, 1113, 208, 14), (0, 1121, 234, 15), (0, 1121, 266, 0)], fc, (0, .1, 1), False, 4, 6, 1.6)
# ---- pernas e grevas em tres camadas
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((25, 1084, 246, 17, 25), (32, 1084, 270, 18, 24), (38, 1082, 296, 14, 18), (42, 1081, 316, 12.5, 15.5), (47, 1077, 344, 12.5, 15), (52, 1078, 370, 10.5, 12.5), (55, 1080, 394, 12, 14))], (314, 385), esc_, 1.4, 11)
def grv(v):
    def f(t): a = t.c - .5; t.cor(CR); t.cor(CRE, (t.r > .80) | (t.c > .72)); t.cor(VM, v & (a > -.10) & (a < .14) & (t.r > .15 + 1.2 * abs(a)) & (t.r < .80)); t.cor(CRE, t.c > .995); return t.img
    return f
for L, v in (([(49, 1077, 346, 16, 0), (52, 1077, 360, 23, 2), (54, 1078, 377, 27, -8)], False), ([(45, 1079, 320, 17, 0), (48, 1077, 338, 25, 0), (50, 1076, 353, 27, -7)], True), ([(40, 1081, 299, 17, -7), (43, 1080, 309, 21, 0), (45, 1079, 325, 24, 5)], False)): meia(m, p, K, 'canela', L, (-180, 180), 3.6, grv(v), 13, 1.5)
co([(45, 1106, 324), (50, 1106, 340), (56, 1104, 356)], 1.8, ouro, o='canela'); laco_('canela', p(45, 1107, 323), 6 * K)
pata3(m, p, K, 'pe', 62, 1064, 1134, 385, 409, 23, preto, creme)
# ---- duas pipas nas costas
TQ, OQ, IQ, LQ = (np.array(q, float) for q in ((62, 1026, 62), (111, 1004, 97), (42, 1040, 118), (85, 1028, 158)))
def pq(c, r): q = (TQ * (1 - c) + OQ * c) * (1 - r) + (IQ * (1 - c) + LQ * c) * r; ce = np.array((75, 1024, 108.)); b = 1 - .22 * (np.sin(np.pi * c) * (abs(2 * r - 1)) ** 3 + np.sin(np.pi * r) * (abs(2 * c - 1)) ** 3); return p(*(ce + (q - ce) * b + np.array((0, 6 * np.sin(np.pi * c) * np.sin(np.pi * r), 0))))
def pano_(t): d = abs(t.c - .5) / .24 + abs(t.r - .46) / .28; t.cor(CR); t.cor(VM, (d < 1) & (d > .48)); t.cor(VM, (t.r > .74 + .5 * abs(t.c - .55)) | (t.c < .15 - .3 * abs(t.r - .5))); t.cor(CRE, (t.r < .10) | (t.c > .93)); return t.img
GP = chapa(m, 'asa', [[pq(c, r) for c in np.linspace(0, 1, 6)] for r in np.linspace(0, 1, 6)], 2.4 * K, pano_, (0, 0, 1), True, 2.)
for f in (lambda s: pq(s, 0), lambda s: pq(1, s), lambda s: pq(0, s), lambda s: pq(s, 1)): friso(m, 'asa', [f(s) for s in np.linspace(0, 1, 5)], 2.4 * K, ouro, True, 7)
for q, r in ((TQ, 6.6), (OQ, 6.6)): elip(m, 'asa', p(q[0], q[1], q[2] - 5), (r * K,) * 3, ouro, True, 10); fila(m, 'asa', p(q[0] - 1, q[1], q[2] + 3), (0, 1, 0), 6 * K, 2, .8)
fila(m, 'asa', p(*IQ), (.5, 1, 0), 6.4 * K, 3, .66); friso(m, 'asa', [p(*IQ), p(36, 1056, 122), p(32, 1076, 117)], 2.6 * K, ouro, True, 7)
# ---- rabiola de losangos
RB = [(-24, 1052, 198), (-56, 1032, 206), (-82, 1012, 224), (-93, 1002, 250), (-100, 998, 276), (-97, 1000, 300), (-92, 1000, 314)]
for o, a, b in (('fita1', 0, 4), ('fita2', 3, 7)): friso(m, o, [p(*q) for q in suave(np.array(RB[a:b], float), 2)], 2.4 * K, ouro, False, 7)
def kite(o, T, B, S1, S2, meio, c2):
    for q, c in ((S1, creme), (S2, c2)):
        for s in (1, -1): M_ = np.array(p(*meio)) + V(0, 0, 4 * K * s); m.placa(o, [p(*T), p(*q), p(*B), tuple(M_)], c, None, (.3 * np.sign(q[0] - T[0]), 0, s), False, 1.8, livre=True)
kite('fita1', (-93, 1002, 250), (-112, 990, 296), (-124, 990, 262), (-100, 998, 278), (-108, 994, 272), verm); kite('fita2', (-92, 1000, 314), (-92, 998, 377), (-113, 992, 342), (-71, 1006, 342), (-92, 999, 342), verm)
for o, q, r in (('fita1', RB[0], 5), ('fita1', RB[2], 4), ('fita2', RB[3], 5.4), ('fita2', RB[6], 5.4)): fila(m, o, p(*q), (.3, 1, 0), r * K, 2, .8, False, ouro)
# ---- cabeca de lobo com mandibula
LB = y_(96.5); Kr = rv.Cranio([rv.massa((0, y_(80), z_(1092)), (22.5 * K, 24 * K, 19 * K, 25 * K, 27 * K)), rv.massa((0, y_(91), z_(1108)), (12 * K, 9.5 * K, 11.5 * K, 30 * K, 28 * K), 2.3)], y_(91), LB, z_(1108), ceu=3 * K, solda=8); OV, KO = [], .225
RAIO = [(1076, 80), (1090, 77), (1104, 88), (1093, 88), (1099, 96), (1080, 96), (1088, 89)]
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(PR); t.cor(PRE, (t.n[..., 1] < -.45) | (X < 1078)); q = (Y > np.interp(X, [1100, 1108, 1116, 1128, 1138], [92, 86.5, 86, 90, 92])) & (X > 1101 + .6 * np.maximum(0, Y - 100)); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.6)); t.cor(VM, poli(X, Y, RAIO) & (a > 13))
    t.cor(CR, (X > 1104) & poli(a, Y, [(5, 77), (9, 72.5), (11.5, 72.5), (7.5, 78)])); olho_solto(t, OV, KO, 'f6bc24', '140c14', 'fff4e0'); t.cor(TINTA, (X > 1112) & (X < 1134) & (abs(Y - 96.5 + .12 * (1134 - X) * (X < 1120)) < .7)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X < 1114)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1067, 1071, 1077, 1085, 1094, 1103, 1109, 1115, 1121, 1127, 1132)], 4.4); m.pecas[-1]['P'][0] = p(0, 1065.5, 82); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 1106, 97))
def qx(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.5); d = (t.u < .297) & (t.z < Kr.zl - 1.5 * K); t.cor(BOCA, d); return t.img
Kr.mandibula(m, molde, qx, [z_(X) for X in (1109, 1114, 1120, 1126, 1131)], 2.4, fundo=4 * K)
elip(m, 'cabeca', p(0, 1137, 88.5), (4.6 * K, 3.6 * K, 3.4 * K), lambda t: (t.cor(PRE), t.cor(TINTA, t.n[..., 1] < -.2), t.img)[-1], False, 9)
for o, a, X, Y0, Y1, r in (('cabeca', 5.4, 1129, 95, 101, 1.5), ('queixo', 4.4, 1131, 98, 92.5, 1.4)): m.tubo(o, [(*p(a, X, Y0), r * K, r * K), (*p(a, X + .5, Y1), 0, 0)], creme, 6, (0, 0, 1), True, 1.4, tampa=False)
orelha(m, R, (15 * K, 1088, 60), (18 * K, 1086, 22), 11.5 * K, PR, PRE, VM, (.35, 0, 1))
def cap(t): a, Y = abs(t.x) / K, R.Y(t.y); t.cor(CR); t.cor(CRE, (t.beira < 1.6 * K) | (a > 21) & (Y > 66)); d = a / 5.6 + abs(Y - 60.5) / 9; f = R.X(t.z) > 1106; t.cor(VM, f & (d < 1)); t.cor(CR, f & (d < .45)); return t.img
chapa(m, 'cabeca', [inteira(R, [(a * K, X, Y) for a, X, Y in l]) for l in ([(0, 1125, 76), (9, 1123, 71), (19, 1114, 73), (30, 1094, 81)], [(0, 1120, 60), (10, 1117, 58), (20.5, 1107, 62), (29, 1088, 73)], [(0, 1104, 49), (10, 1102, 50), (20, 1094, 56), (27, 1080, 70)], [(0, 1080, 49), (10, 1080, 51), (20, 1076, 58), (27, 1068, 74)])], 3 * K, cap, (0, 1, .3), False, 2.4)
for L, o in (([(23, 1088, 74, 9), (31, 1074, 88, 12), (34, 1062, 104, 0)], (1, .2, .2)), ([(21, 1090, 90, 8), (29, 1082, 106, 12), (31, 1072, 122, 0)], (1, .1, .3)), ([(13, 1072, 56, 10), (19, 1056, 70, 13), (22, 1046, 90, 0)], (.6, .4, -.7)), ([(15, 1070, 78, 12), (22, 1054, 96, 15), (24, 1042, 116, 0)], (.7, .2, -.7)), ([(16, 1102, 104, 7), (21, 1108, 114, 8), (17, 1114, 130, 0)], (.6, .1, .8))): petala(m, p, K, 'cabeca' if L[0][1] < 1100 else 'tronco', L, fc, o, True, 4, 6, 1.5)
for L in ([(0, 1074, 50, 11), (0, 1054, 66, 16), (0, 1042, 88, 0)], [(0, 1068, 78, 15), (0, 1048, 98, 19), (0, 1036, 122, 0)]): petala(m, p, K, 'cabeca', L, fc, (0, .5, -1), False, 4, 7, 1.5)
# ---- movimento: guarda o brasao com os punhos, salta e rasga
cs, fs = repouso(m); FF = lambda b=0.: {**aponta(m, 'E', (.40, -.90, .02 + .03 * b), (.36, -.88, .30 + .03 * b)), **aponta(m, 'D', (.40, -.90, .02 + .03 * b), (.36, -.88, .30 + .03 * b))}
def bote(Z, pn):
    Z = {**Z, **FF()}
    arma = {**mira(m, mira(m, {**pes((.14, 0, .34, 0), (.14, 0, -.30, 6)), 'baixa': .30, 'leva': -.05, 'quadril': (4, -16, 0), 'tronco': (8, -14, 0), 'cabeca': (-10, 28, 0)}, 'E', (.55, -.55, .62), (-.62, .30, .72)), 'D', (.62, -.60, .30), (-.40, .30, .86)), 'fita1': (10, 0, 0)}
    bate = {**mira(m, mira(m, {**pes((.10, 0, -.62, 34), (.10, 0, .62, 0)), 'baixa': .40, 'leva': .16, 'quadril': (14, 16, 0), 'tronco': (30, 26, 0), 'cabeca': (-38, -40, 0)}, 'D', (.10, -.12, 1.), (-.20, -.30, .93)), 'E', (.70, -.10, -.70), (.75, .10, -.60)), 'fita1': (46, 0, 0), 'fita2': (20, 0, 0), **par('asa', 0, 12, 0)}
    return cena((0, Z), (.26, arma), (.38, {**arma, 'baixa': .37, 'leva': -.08}), (.47, bate, 'bate'), (.64, {**bate, 'leva': .19}), (.86, {**Z, 'baixa': .14}), (1, Z))
cai_ = lambda f: min(1, max(0, (f - .12) / .22))
anima_bipede(m, (cs, fs), 'garra', 'joelho', passo=22, pesado=.4, cenas=dict(ataque=bote), troca=dict(espera=lambda f: FF(S(f)), queda=lambda f: {**aponta(m, 'E', (.55, -.80, .30), (.40, -.70, .60)), **aponta(m, 'D', (.55, -.80, .30), (.40, -.70, .60)), 'fita1': (34 * cai_(f), 0, 0), 'fita2': (30 * cai_(f), 0, 0)}, vitoria=lambda f: {**FF(), **aponta(m, 'D', (.70, .30, .30), (.10, .95, .25))}), tempos=dict(ataque=1.35), mexe={'asa': (0, 4, 2), 'saia': (2, 0, 2), 'pano': (3, 0, 0), 'orelha': (3, 0, 3), 'fita1': (4, 0, 4), 'fita2': (5, 0, 6)})
saia_segue(m, ['pano'], ['saia'], teto=45)
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 11.4 * K, y_(80.5), .012); OV[1] = uni(OV[1] * V(1, .4, 1))
MED = rv.medidas('voto_do_elo', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(11 * K, 4), fim=round(z_(1109), 4), k=.10, teto=round(LB + 5 * K, 4), pintada=0), iris=[[255, 226, 110], [246, 188, 36], [190, 120, 16]], longe=4.4); MED['olho'] = plano(OV, 20)
S0 = dict(sorriso=0); CARAS = rv.caras(dict(abre=1.15, bravo=1.2, pupila=.6, sorriso=0, boca=0), assustado=S0, feliz=S0, animado=dict(sorriso=0, boca=.6), bravo=dict(sorriso=0, bravo=1.7, boca=.8), triste=S0, desconfiado=S0, piscadinha=S0, dormindo=dict(sorriso=0, arco=.2), ferido=S0)
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
