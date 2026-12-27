"""227 Yaguarda, jovem: onca-pintada de rosetas em faixas de mumia, de olhar bravo, ombreiras de placa, armacao de pipa em varetas douradas no lombo com panos vermelho, verde e creme, contas vermelhas nos nos, garras de enfeite nos punhos e cauda enrolada com duas fitas. Boca so em traco, sem cavidade.
Medidas lidas na ficha com regua (perfil para a direita; frente com centro em X=780)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from feras import *
from corpos import *
from cenas import *
from vivo import *
from canino_vivo import *
from general_vivo import grade
from alado_vivo import folha_, petala
from voo import poli
_LA, _MR, _CR, _OU, _VM, _VD = ('f59126', 'c4691a'), ('5e2f1a', '3d1c0e'), ('fbdfbc', 'd6ae88'), ('f0a02c', 'b46c18'), ('d8302a', '9c1f1c'), ('2c4a30', '1c3220')
lar, mar, creme, ouro, verm, verd = (duas(*map(c1, c)) for c in (_LA, _MR, _CR, _OU, _VM, _VD)); LA, LAE, MR, MRE, CR, CRE, OU, OUE, VM, VME, VD, VDE, RS, TINTA = map(c1, (*_LA, *_MR, *_CR, *_OU, *_VM, *_VD, 'f2a070', '1c0e08'))
R = ReguaD(.0045, 1085, 352); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Yaguarda', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 1015, 205), p(0, 1090, 205), p(0, 1205, 200), p(42, 1138, 206), p(55, 1122, 262), p(54, 1136, 306), p(42, 1018, 214), p(51, 996, 258), p(53, 962, 304))
m.osso('orelha', 'cabeca', p(34, 1222, 176), True); m.osso('cauda1', 'quadril', p(0, 985, 180)); m.osso('cauda2', 'cauda1', p(0, 912, 158)); m.osso('cauda3', 'cauda2', p(0, 932, 78)); m.osso('fita1', 'cauda1', p(0, 928, 182), True)
def ros(t, X, Y, cx, cy, rx, ry, on, g=0., oco=True):      # roseta de cantos retos
    u, v = X - cx, Y - cy; u, v = u + g * v, v - g * u; d = np.maximum(np.maximum(abs(u) / rx, abs(v) / ry), (abs(u) / rx + abs(v) / ry) / 1.42); t.cor(MR, on & (d < 1) & ((d > .52) | (not oco)))
# ---- corpo
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; s = a > 8; t.cor(LA); t.cor(LAE, t.n[..., 1] < -.35)
    for q in ((1000, 190, 13, 10), (1034, 178, 13, 9), (1032, 212, 12, 11), (1108, 186, 13, 11), (1112, 222, 13, 10), (1206, 184, 8, 10)): ros(t, X, Y, *q, s)
    b = (X + .35 * (Y - 200) > 1046) & (X + .35 * (Y - 200) < 1092) & (Y > 172); t.cor(CR, b); t.cor(CRE, b & ((abs(((X + .35 * Y) % 16) - 8) < .9) | (t.n[..., 1] < -.4)))
    n = (X - .45 * (Y - 200) > 1164) & (X - .45 * (Y - 200) < 1196); t.cor(CR, n); t.cor(CRE, n & ((abs(((X - .45 * Y) % 16) - 8) < .9) | (t.n[..., 1] < -.5))); t.cor(MR, (X > 1130) & (Y > 236) & ~n & (t.n[..., 1] < -.2)); return t.img
corpo(m, R, [(966, 206, 966, 206, 0), (975, 180, 975, 232, 28 * K), (992, 166, 994, 247, 38 * K), (1020, 159, 1022, 247, 42 * K), (1055, 158, 1060, 243, 42 * K), (1095, 159, 1098, 250, 45 * K), (1130, 157, 1135, 262, 47 * K), (1160, 160, 1166, 264, 45 * K), (1185, 163, 1192, 254, 39 * K), (1204, 166, 1212, 242, 34 * K), (1222, 172, 1230, 232, 31 * K)], (3, 5), (8.2, 9.6), corpo_)
# ---- pernas enfaixadas
def pf(t):
    X, Y = R.X(t.z), R.Y(t.y); f = t.n[..., 0] > .1; t.cor(LA); t.cor(LAE, t.n[..., 2] < -.6); ros(t, X, Y, 1142, 226, 12, 10, f); ros(t, X, Y, 1112, 238, 8, 9, f, oco=False); t.cor(MR, Y > 274); t.cor(MRE, (Y > 274) & (t.n[..., 2] < -.4)); b = (Y + .25 * (X - 1120) > 250) & (Y + .25 * (X - 1120) < 274); t.cor(CR, b | (Y > 304)); t.cor(CRE, b & (t.n[..., 2] < -.5)); return t.img
def pt(t):
    X, Y = R.X(t.z), R.Y(t.y); f = t.n[..., 0] > .1; t.cor(LA); t.cor(LAE, t.n[..., 2] < -.6); ros(t, X, Y, 1026, 212, 17, 13, f, .25); ros(t, X, Y, 996, 236, 12, 10, f, .25); ros(t, X, Y, 1024, 242, 8, 7, f, oco=False); h = Y - .45 * (X - 985); b = (h > 252) & (h < 270) | (h > 280) & (h < 298); t.cor(CR, b | (Y > 312)); t.cor(CRE, b & (t.n[..., 2] < -.5)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((28, 1138, 186, 20, 32), (44, 1138, 210, 27, 35), (53, 1128, 240, 26, 29), (55, 1122, 264, 24, 25), (54, 1128, 286, 21, 22), (54, 1136, 306, 21, 21), (53, 1142, 326, 23, 22))], (260, 304), pf, 1.9, 11)
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((26, 1016, 190, 20, 36), (42, 1018, 216, 27, 41), (49, 1008, 242, 25, 33), (52, 992, 264, 20, 23), (53, 972, 286, 18, 19), (53, 962, 304, 19, 19), (53, 958, 326, 21, 21))], (258, 302), pt, 1.9, 11)
def pat(corte): return lambda t: (t.cor(CR), t.cor(CRE, t.n[..., 1] < -.35), t.cor(MR, R.X(t.z) > corte + .55 * (R.Y(t.y) - 334) * -1), t.cor(MRE, (R.X(t.z) > corte + 6) & (t.n[..., 1] < -.2)), t.img)[-1]      # dedos marrons, sem unha
pata(m, R, 'mao', 53 * K, 1116, 1188, 312, 34 * K, pat(1171)); pata(m, R, 'pe', 53 * K, 926, 996, 314, 32 * K, pat(979))
def contas(o, c, r, olha=(0, .6, 1), par=True, n=5):
    c, w = V(*c), uni(V(*olha)); u = uni(np.cross(V(.1, 1, 0), w)); v = np.cross(w, u); bol = lambda q, s: m.tubo(o, [(*(q + V(0, h * s, 0)), s * k, s * k) for h, k in ((-1, 0), (-.48, .9), (.48, .9), (1, 0))], verm, 6, (0, 0, 1), par, livre=not par, tampa=False, dens=.8)
    for i in range(n): g = i * 2 * np.pi / n; bol(c + (u * np.cos(g) + v * np.sin(g)) * r * .72, r * .56)
    bol(c + w * r * .4, r * .54)
def plc(t): d = np.maximum(abs(t.c - .5), abs(t.r - .5)) * 2; t.cor(OU); t.cor(VD, d < .62); t.cor(VDE, (d < .62) & (t.r > .55)); return t.img
grade(m, p, K, 'antebraco', ([(44, 1148, 276), (54, 1152, 270), (64, 1148, 276)], [(40, 1152, 286), (54, 1158, 285), (68, 1152, 286)], [(46, 1156, 298), (54, 1160, 298), (62, 1156, 298)]), plc, esp=3, dens=1.8)
for a in (-16, -8, 0, 8, 16): elip(m, 'mao', p(54 + a, 1159 - abs(a) * .35, 304 + (a % 16) * .3), (5.4 * K,) * 3, verm, True, 7)
for a in (-15, 0, 15): m.tubo('mao', [(*p(54 + a, 1158, 306), 5 * K, 4 * K), (*p(54 + a, 1168, 311), 6.4 * K, 4.6 * K), (*p(54 + a, 1179, 322), 0, 0)], creme, 7, (0, 1, .4), True, 1.4, tampa=False)
# ---- ombreiras de placa com roseta
def omb(t): d = np.maximum(np.maximum(abs(t.c - .5) / .27, abs(t.r - .50) / .27), (abs(t.c - .5) / .27 + abs(t.r - .50) / .27) / 1.42); t.cor(LA); t.cor(LAE, t.r > .72); t.cor(MR, (d < 1) & (d > .55)); t.cor(MR, (t.c < .13) & (abs(t.r - .5) < .16)); t.cor(CR, (t.r > .88) | (t.c > .93)); t.cor(LAE, t.c > .995); return t.img
grade(m, p, K, 'braco', ([(30, 1104, 162), (34, 1122, 155), (36, 1140, 153), (34, 1156, 156), (30, 1172, 164)], [(58, 1099, 180), (64, 1120, 176), (66, 1140, 175), (64, 1160, 177), (56, 1177, 183)], [(68, 1096, 200), (74, 1118, 200), (76, 1140, 198), (73, 1162, 200), (63, 1181, 202)], [(70, 1095, 217), (77, 1117, 226), (78, 1140, 219), (75, 1163, 228), (64, 1183, 214)]), omb, (1, .4, .1), 4, 2.)
# ---- armacao de pipa no lombo
C_, A_, M_, F_, Z_, S_ = (0, 1062, 130), (35, 1002, 158), (63, 1076, 180), (37, 1122, 146), (0, 1168, 138), (76, 988, 232)
mi = lambda a, b, f=.5: tuple(np.array(a, float) * (1 - f) + np.array(b, float) * f)
def tri(a, b, c, cor, olha=(.6, 1, 0)): m.placa('tronco', [p(*a), p(*b), p(*c)], cor, cor, olha, True, 1.4)
P1, P2 = mi(A_, M_, .33), mi(A_, M_, .67); tri(C_, A_, P1, verm); tri(C_, P1, P2, creme); tri(C_, P2, M_, verd); tri(C_, M_, mi(M_, F_), verm); tri(C_, mi(M_, F_), F_, creme); tri(C_, F_, mi(C_, Z_), verd); tri(F_, mi(C_, Z_, .75), mi(C_, Z_), creme); tri(F_, Z_, mi(C_, Z_, .75), verm)
tri(A_, S_, mi(S_, M_), verm, (1, .5, 0)); tri(A_, mi(S_, M_), M_, verd, (1, .5, 0)); tri(C_, A_, (0, 1000, 156), verd, (0, 1, -.5))
for a, b in ((A_, C_), (C_, F_), (C_, M_), (A_, M_), (M_, F_), (F_, Z_), (A_, S_), (S_, M_)): friso(m, 'tronco', [p(*a), p(*mi(a, b)), p(*b)], 3. * K, ouro, True, 6)
friso(m, 'tronco', [p(-35, 1002, 158), p(0, 1000, 156), p(35, 1002, 158)], 3. * K, ouro, False, 6)
for q, pr in ((C_, False), (Z_, False), (A_, True), (M_, True), (F_, True)): contas('tronco', p(*q), 8.6 * K, (.5 * pr, 1, 0), pr, 4)
# ---- cauda enrolada e fitas
Q = suave(np.array([(*p(0, X, Y), r * K) for X, Y, r in ((996, 178, 14), (968, 183, 15), (938, 180, 16), (912, 160, 17.5), (900, 128, 18), (908, 96, 17.5), (934, 76, 16.5), (962, 74, 15), (980, 90, 13), (980, 108, 10.5), (966, 114, 7), (956, 108, 0))]), 2); TQ = uni(np.gradient(Q[:, :3], axis=0))
def rabo(o, a, b):
    def f(t): v = (a + t.v * (b - a)) / (len(Q) - 1) * 9.; k = v % 1; t.cor(LA); t.cor(LAE, t.n[..., 1] < -.5); t.cor(CR, k < .30); s = abs(t.n[..., 0]); t.cor(MR, (k > .42) & (k < .88) & (s > .55) & ~((abs(k - .65) < .10) & (s > .82))); return t.img
    m.tubo(o, [(*q[:3], max(q[3], 0), max(q[3], 0)) for q in Q[a:b + 1]], f, 10, (1, 0, 0), livre=True, tampa=False, tang=list(TQ[a:b + 1]), dens=1.8)
rabo('cauda1', 0, 6); rabo('cauda2', 6, 12); rabo('cauda3', 12, 22); contas('cauda1', p(0, 922, 182), 12 * K, (0, -.4, -1), False, 5); contas('cauda1', p(0, 930, 196), 8 * K, (0, -1, .2), False, 4)
for s, L, c in ((1, [(3, 928, 192, 5), (12, 934, 222, 12), (14, 922, 258, 14), (20, 902, 292, 13), (18, 900, 326, 0)], verm), (-1, [(3, 924, 192, 5), (13, 912, 218, 12), (18, 900, 246, 12), (22, 886, 276, 0)], verd)): lamina(m, 'fita1_E' if s > 0 else 'fita1_D', [(*p(a * s, X, Y), w * K) for a, X, Y, w in suave(np.array(L, float), 2)], 2 * K, c, (.35, 0, -1), 2.4 * K, False, 1.4)
# ---- cabeca
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(LA); t.cor(LAE, (t.n[..., 1] < -.5) | (X < 1216) & (Y > 206)); f = X > 1236
    for q in ((1226, 190, 8, 6), (1240, 214, 7, 7), (1222, 212, 6, 6), (1246, 176, 9, 4.5)): ros(t, X, Y, *q, a > 24, .2, False)
    t.cor(MR, f & poli(a, Y, [(-1, 164), (7, 171), (-1, 180)])); t.cor(MR, f & poli(a, Y, [(16, 186), (24, 178), (28, 181), (20, 189)])); t.cor(MR, f & poli(a, Y, [(6, 192), (9, 189), (10, 199), (7, 202)]))
    t.cor(CR, f & poli(a, Y, [(-1, 197), (-1, 185), (14, 174), (27, 161), (23, 174), (11, 185)])); t.cor(CR, f & poli(a, Y, [(8, 206), (16, 196), (30, 187), (44, 181), (41, 192), (28, 197), (15, 205)]))
    t.cor(TINTA, f & poli(a, Y, [(8, 213), (13, 206), (26, 199), (38, 195), (36, 203), (31, 211), (22, 215.5), (13, 213)])); t.cor(CR, f & poli(a, Y, [(40, 204), (40, 214), (26, 224), (14, 222), (24, 219), (34, 212)]))
    q = (X > 1272) & (Y > 214 + .10 * a); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.55)); t.cor(CR, (X > 1262) & (Y > 236)); b = X > 1280; ln = np.interp(a, [0, 5, 12, 19], [229, 232, 233.5, 230]); t.cor(TINTA, b & (abs(Y - ln) < .8) & (a < 19)); t.cor(TINTA, b & (a < .8) & (Y > 219) & (Y < 229)); return t.img
cabeca(m, R, [(1202, 196, 1202, 196, 0), (1207, 176, 1207, 214, 30 * K), (1220, 162, 1221, 231, 43 * K), (1238, 157, 1240, 239, 47.5 * K), (1255, 163, 1257, 243, 45 * K), (1269, 174, 1270, 244, 38.5 * K), (1281, 188, 1281, 244, 31 * K), (1291, 201, 1289, 243, 25 * K), (1298, 209, 1295, 240, 20 * K), (1303, 214, 1300, 234, 13 * K), (1305, 223, 1305, 223, 0)], cara)
m.tubo('cabeca', [(*p(0, 1300, 208.5), 5 * K, 2 * K), (*p(0, 1304.5, 212), 9 * K, 3.6 * K), (*p(0, 1306.5, 216), 6 * K, 3 * K), (*p(0, 1305, 221.5), 0, 0)], lambda t: (t.cor(VM), t.cor(VME, t.n[..., 1] < -.2), t.img)[-1], 9, (0, 0, 1), livre=True, dens=2.)
petala(m, p, K, 'cabeca', [(42, 1258, 207, 7), (45, 1262, 224, 9.5), (38, 1268, 252, 0)], folha_(*_CR), (.9, 0, .45), True, 4, 4, 2.)
ow = uni(V(.88, 0, -.48)); oc = V(*p(35, 1222, 160))
def ore(t): d = np.hypot((t.c - .5) / .5, (t.r - .52) / .52); t.cor(MR); t.cor(RS, (d < .66) | (t.r < .3) & (abs(t.c - .5) < .3)); t.cor(LA, (d < .66) & (t.c < .32)); t.cor(MRE, t.c > .995); return t.img
chapa(m, 'orelha', [[oc + (ow * w * s + V(0, h, 0) + uni(V(.48, 0, .88)) * (3.4 * s * s - 3)) * K for s in (-1, -.55, 0, .55, 1)] for h, w in ((-18, 12), (-9, 16), (2, 17.5), (11, 14), (16.5, 8), (18.5, 2.5))], 4.4 * K, ore, (.5, 0, 1), True, 2.2)
# ---- movimento
anima_quadrupede(m, 23, bote='garra', nuca=.6, rabo=8, mexe={'orelha': (3, 0, 4), 'fita1': (5, 0, 5)}, extra=dict(queda=lambda f: {'cauda1': (-10 * min(1, f / .6), 0, 0)}))
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 20, 10.6 * K, 5.8 * K; OC, NO = rv.pousa(m, cara, 23.5 * K, R.p(0, 0, 206)[1], .014); NO = uni(NO * V(1, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'f8b424', '1c0e08', '1c0e08', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('yaguarda', OC, NO, KO, iris=[[255, 218, 96], [248, 180, 36], [196, 112, 14]], longe=5.); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 14, .0060)
CARAS = rv.caras(dict(abre=1.5, bravo=.85, pupila=.5, boca=0, sorriso=0), bravo=dict(bravo=1.4), assustado=dict(pupila=.35), dormindo=dict(arco=.3))
for c_ in CARAS.values(): c_['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
