"""095 Fiafalso, refeito do zero pela ficha: raposa esguia de orelhas enormes sob pele de ovelha falsa, com caracois, panos enrolados na barra, pipa armada no lombo e cauda de bandeirolas; boca so em traco.
Medidas lidas na ficha com regua (potro.py e canino_vivo.py). Do 095 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from feras import *
from cenas import *
from vivo import *
from canino_vivo import *
PR, PRE, CR, CRE, VM, VME, OU, OUE, TAN, LIN, TINTA = map(c1, ('483a48', '33283a', 'fbe8cc', 'd8bfa2', 'e8282e', 'b01a26', 'f2ae2c', 'c47a18', 'f0c080', 'a4643c', '120a10')); preto, creme, verm, ouro = duas(PR, PRE), duas(CR, CRE), duas(VM, VME), duas(OU, OUE)
R = ReguaD(.00182, 937, 634); p = lambda x, X, Y: tuple(R.p(x, X, Y)); m = Mascote('Fiafalso', (1024, 1024), 15000, min_tri=300)
quadrupede(m, (0, .520, -.200), (0, .530, .060), p(0, 1170, 300), p(.074, 1092, 405), p(.095, 1098, 488), p(.112, 1128, 586), p(.078, 838, 380), p(.104, 790, 492), p(.114, 747, 590)); m.osso('orelha', 'cabeca', p(.092, 1172, 215), True)
corpo(m, R, [(728, 340, 728, 340, 0), (742, 310, 742, 385, .045), (775, 295, 780, 415, .078), (830, 290, 840, 430, .088), (900, 300, 905, 415, .078), (980, 310, 985, 415, .078), (1050, 305, 1060, 435, .086), (1100, 290, 1130, 445, .090), (1125, 275, 1185, 430, .082), (1140, 255, 1212, 390, .066), (1150, 240, 1218, 355, .052), (1160, 225, 1222, 335, .048), (1175, 215, 1225, 320, .045)], (3, 5.2), (9.5, 11.5), lambda t: (t.cor(PR), t.cor(PRE, R.Y(t.y) > np.interp(R.X(t.z), [740, 840, 985, 1130, 1185], [360, 405, 392, 420, 405])), t.img)[-1])
# ---- cabeca
VERG = [(1190, 258), (1238, 268), (1266, 280), (1244, 285), (1200, 306), (1216, 286), (1188, 280)]
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / R.k; t.cor(PR); t.cor(VM, poli(X, Y, VERG) & (a > 22)); t.cor(CR, Y > np.interp(X, [1180, 1235, 1270, 1300, 1326], [306, 298, 288, 284, 290])); t.cor(CRE, (Y > 312) & (X < 1290)); t.cor(CR, poli(X, Y, [(1258, 236), (1274, 246), (1270, 252), (1254, 245)]) & (a > 10) & (a < 34))
    t.cor(TINTA, (abs(Y - np.interp(X, [1275, 1310, 1336], [299, 307, 304])) < 1.3) & (X > 1275)); return t.img
cabeca(m, R, [(1150, 262, 1150, 262, 0), (1165, 225, 1165, 300, .062), (1190, 205, 1192, 318, .092), (1220, 203, 1222, 321, .104), (1248, 212, 1248, 319, .096), (1268, 230, 1266, 317, .074), (1285, 250, 1284, 318, .051), (1303, 264, 1302, 318, .035), (1320, 274, 1318, 316, .025), (1333, 281, 1331, 310, .016), (1339, 293, 1339, 293, 0)], cara)
nariz(m, R, 1332, 290, (.019, .016, .018), TINTA, TINTA)
orelha(m, R, (.092, 1172, 232), (.138, 1158, 84), .066, PR, PRE, VM, (.38, 0, 1))
for c, q in ((preto, [(.084, 1218, 282, 12), (.118, 1200, 284, 15), (.146, 1184, 286, 8), (.164, 1168, 280, 0)]), (creme, [(.074, 1222, 304, 10), (.100, 1206, 306, 13), (.124, 1192, 310, 7), (.140, 1178, 308, 0)])): mecha(m, 'cabeca', R, q, c, .5)
# ---- capuz com dois caracois
def cap(t): t.cor(CR); t.cor(CRE, t.beira < .006); return t.img
chapa(m, 'cabeca', [inteira(R, l) for l in ([(0, 1266, 228), (.045, 1256, 222), (.092, 1236, 245), (.110, 1206, 286)], [(0, 1235, 194), (.056, 1230, 198), (.114, 1210, 240), (.122, 1178, 300)], [(0, 1195, 190), (.062, 1192, 198), (.114, 1176, 245), (.120, 1150, 306)], [(0, 1150, 218), (.058, 1148, 232), (.098, 1135, 275), (.104, 1118, 312)])], .012, cap, (0, 1, 0), False, 1.8)
N = uni(V(.55, .05, .83)); u_ = uni(np.cross(V(0, 1, 0), N)); v_ = np.cross(N, u_); K = R.p(.080, 1250, 216)
def esp(t): d = np.stack([abs(t.x), t.y, t.z], -1) - K; x, y = d @ u_, d @ v_; r, g = np.hypot(x, y) / .050, np.arctan2(y, x) / (2 * np.pi); t.cor(CR); t.cor(CRE, d @ N < -.004); t.cor(LIN, (d @ N > 0) & (r < .80) & (r > .10) & (abs((r * 1.9 - g) % 1 - .5) < .10)); return t.img
elip(m, 'cabeca', tuple(K), (.050, .050, .044), creme, n=14); m.placa('cabeca', [K + N * .050 + (u_ * np.cos(g) + v_ * np.sin(g)) * .044 for g in np.arange(16) * np.pi / 8], esp, None, tuple(N), True, 3.5)
# ---- peitilho
chapa(m, 'tronco', [inteira(R, l) for l in ([(0, 1238, 345), (.042, 1220, 335), (.066, 1180, 325)], [(0, 1246, 385), (.056, 1226, 368), (.084, 1182, 352)], [(0, 1236, 428), (.034, 1228, 398), (.088, 1186, 366)])], .012, cap, (0, 0, 1), False, 1.6); mecha(m, 'tronco', R, [(0, 1205, 400, 22), (0, 1216, 436, 22), (0, 1200, 475, 12), (0, 1186, 508, 0)], creme, .8, False)
# ---- panos com losango, rolo na barra e remendo
def pano(cx, cy, rem=None):
    def f(t):
        X, Y = R.X(t.z), R.Y(t.y); t.cor(CR); t.cor(CRE, t.beira < .006); q = losango(X, Y, cx, cy, 34, 36, .55); a = abs(t.x) > .05; t.cor(VM, (q < 1) & a); t.cor(CR, (q < .50) & a)
        if rem: remendo(t, X, Y, *rem, 21, TAN, LIN)
        return t.img
    return f
chapa(m, 'tronco', [inteira(R, l) for l in ([(0, 1085, 282), (.080, 1062, 302), (.150, 1020, 348), (.186, 998, 392), (.200, 992, 412)], [(0, 1120, 258), (.082, 1115, 284), (.154, 1078, 342), (.206, 1050, 398), (.226, 1044, 434)], [(0, 1165, 236), (.080, 1180, 268), (.128, 1155, 322), (.182, 1115, 392), (.208, 1092, 456)])], .012, pano(1100, 318, (1068, 396)), (0, 1, 0), False, 1.8)
chapa(m, 'quadril', [inteira(R, l) for l in ([(0, 728, 318), (.070, 728, 330), (.120, 730, 358), (.146, 736, 392)], [(0, 790, 272), (.094, 788, 292), (.160, 786, 345), (.196, 795, 398)], [(0, 880, 264), (.092, 884, 282), (.142, 890, 322), (.156, 882, 356)], [(0, 990, 296), (.082, 992, 308), (.100, 994, 324), (.108, 998, 338)])], .012, pano(805, 312), (0, 1, 0), False, 1.8)
rolo(m, 'tronco', p(.190, 996, 408), p(.226, 1052, 432), .045, CR, CRE, LIN); rolo(m, 'quadril', p(.146, 738, 392), p(.202, 796, 402), .050, CR, CRE, LIN)
# ---- pipa no lombo
T, F, Q_, L = (R.p(*q) for q in ((0, 1012, 218), (0, 1124, 248), (0, 878, 254), (.140, 1008, 326)))
def pi_(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(VM); q = losango(X, Y, 1010, 272, 36, 44) < 1; t.cor(CR, q); t.cor(CRE, q & (X < 1010)); return t.img
for a, b in ((F, 0), (Q_, 1)): m.placa('tronco', [T, a, L], pi_, verm, (1, .8, .3 - .6 * b), True, 2.)
for a, b in ((T, F), (T, Q_), (F, L), (Q_, L)): friso(m, 'tronco', [a, (a + b) / 2, b], .0110, ouro, bool(b[0]), 7)
for q in (T, F, Q_): no_flor(m, 'tronco', q, .017, .014, ouro, (0, 1, 0), k=5)
no_flor(m, 'tronco', L, .017, .014, ouro, (1, .3, 0), True)
# ---- pernas
def braco_(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(PR); t.cor(PRE, t.n[..., 2] < -.62); t.cor(CR, Y > 552 - 60 * t.n[..., 2]); t.cor(VM, poli(X, Y, [(1088, 438), (1112, 478), (1134, 540), (1102, 505), (1080, 470)]) & (t.n[..., 0] > 0)); return t.img
def coxa_(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(PR); t.cor(PRE, t.n[..., 2] > .72); t.cor(CR, Y > 520 + 40 * t.n[..., 2]); t.cor(CR, poli(X, Y, [(872, 400), (880, 440), (800, 482), (850, 440)])); t.cor(VM, poli(X, Y, [(855, 350), (882, 430), (862, 438), (848, 400)]) & (t.n[..., 0] > 0)); t.cor(VM, poli(X, Y, [(766, 478), (786, 490), (762, 560)]) & (t.n[..., 0] > 0)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(.050, 1095, 370, .018, .028), (.074, 1092, 405, .046, .066), (.086, 1092, 445, .046, .062), (.094, 1096, 480, .040, .048), (.100, 1108, 515, .034, .036), (.106, 1118, 550, .031, .032), (.112, 1127, 582, .033, .034), (.116, 1138, 608, .038, .040)], (485, 585), braco_)
perna(m, R, ('coxa', 'canela', 'pe'), [(.050, 835, 330, .018, .040), (.076, 838, 370, .048, .085), (.090, 842, 415, .050, .082), (.098, 825, 455, .042, .056), (.104, 795, 490, .034, .036), (.108, 768, 525, .030, .030), (.111, 754, 560, .030, .030), (.114, 746, 588, .033, .034), (.116, 752, 610, .038, .040)], (482, 588), coxa_)
pata(m, R, 'mao', .118, 1122, 1218, 592, .060, preto); pata(m, R, 'pe', .117, 722, 808, 593, .058, preto)
# ---- cauda de bandeirolas
Q = [R.p(0, X, Y) for X, Y in ((742, 330), (708, 343), (632, 395), (587, 480))]
ban = [lambda t, c=c: t.cor(c).img for c in (CRE, CR, VM, VM)]
for i, b in enumerate((((708, 343), (668, 398), (712, 450), (722, 370)), ((632, 395), (614, 465), (668, 518), (668, 445)), ((587, 480), (569, 568), (620, 633), (638, 540)))):
    o = f'cauda{i + 1}'; m.osso(o, 'quadril' if i == 0 else f'cauda{i}', Q[i]); friso(m, o, [Q[i], (Q[i] + Q[i + 1]) / 2 + V(0, .015, -.008), Q[i + 1]], .0105, ouro, False, 7); no_flor(m, o, Q[i + 1], .017, .015, ouro, (1, 0, 0), k=5); pipa(m, o, R, *b, ban)
src = open(AQUI + '/095_fiafalso.py', encoding='utf8').read(); exec(compile(src[src.index('def bote_('):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 30, .031, .021; OC, NO = rv.pousa(m, cara, .056, R.p(0, 0, 264)[1], .012)
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'f4bc2c', '483a48', '120a10', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('fiafalso', OC, NO, KO, iris=[[255, 222, 96], [244, 180, 40], [176, 104, 20]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 8)
CARAS = rv.caras(dict(abre=1.75, bravo=.7, pupila=.6, boca=0, sorriso=0), bravo=dict(bravo=1.2), assustado=dict(pupila=.45), dormindo=dict(arco=.3), desconfiado=dict(olharX=0))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
