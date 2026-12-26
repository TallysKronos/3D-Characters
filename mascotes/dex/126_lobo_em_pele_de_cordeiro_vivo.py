"""126 Lobo em pele de cordeiro, refeito do zero pela ficha: lobinho escuro sob flocos de la facetada, capuz de aba em V, estandarte de varetas no lombo, fitas, guizo e cauda de la com pipas; boca so em traco.
Medidas lidas na ficha com regua (potro.py e canino_vivo.py). Do 126 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from feras import *
from corpos import *
from cenas import *
from vivo import *
from canino_vivo import *
PR, PRE, CR, CRE, VM, VME, OU, OUE, TAN, LIN, TINTA = map(c1, ('483a48', '33283a', 'fbe8cc', 'dcc2a4', 'e8282e', 'b01a26', 'f2ae2c', 'c47a18', 'f0c080', 'a4643c', '120a10')); preto, creme, verm, ouro = duas(PR, PRE), duas(CR, CRE), duas(VM, VME), duas(OU, OUE)
R = ReguaD(.00200, 895, 610); p = lambda x, X, Y: tuple(R.p(x, X, Y)); m = Mascote('Lobo em pele de cordeiro', (1024, 1024), 16000, min_tri=300)
quadrupede(m, (0, .520, -.230), (0, .530, .020), p(0, 1120, 300), p(.105, 1078, 390), p(.124, 1085, 470), p(.130, 1112, 562), p(.105, 775, 395), p(.128, 748, 485), p(.135, 745, 562)); m.osso('orelha', 'cabeca', p(.112, 1155, 200), True); m.osso('fita', 'tronco', p(.205, 870, 322), True); m.osso('guizo', 'cabeca', p(0, 1176, 352))
corpo(m, R, [(745, 330, 745, 330, 0), (760, 290, 760, 400, .085), (800, 268, 805, 430, .125), (860, 262, 865, 435, .130), (920, 270, 925, 430, .125), (980, 280, 990, 440, .130), (1040, 275, 1060, 455, .145), (1080, 255, 1120, 440, .145), (1095, 235, 1160, 400, .125), (1100, 220, 1185, 365, .105), (1110, 205, 1190, 340, .095), (1120, 200, 1195, 330, .090), (1130, 195, 1195, 325, .085)], (3, 5.2), (9.5, 11.5), creme)
# ---- cabeca
VERG = [(1150, 250), (1190, 262), (1222, 276), (1196, 282), (1150, 304), (1168, 284), (1140, 276)]
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / R.k; t.cor(PR); t.cor(VM, poli(X, Y, VERG) & (a > 30)); t.cor(CR, Y > np.interp(X, [1130, 1190, 1228, 1255, 1276], [312, 302, 290, 280, 288])); t.cor(CRE, (Y > 319) & (X < 1240))
    t.cor(TINTA, (abs(Y - np.interp(X, [1215, 1255, 1288], [295, 311, 311])) < 1.5) & (X > 1215)); return t.img
cabeca(m, R, [(1100, 250, 1100, 250, 0), (1115, 205, 1115, 300, .085), (1145, 180, 1148, 325, .125), (1180, 178, 1182, 330, .145), (1210, 190, 1210, 328, .140), (1232, 212, 1230, 326, .110), (1248, 240, 1246, 326, .078), (1262, 258, 1260, 325, .055), (1277, 270, 1272, 322, .039), (1287, 280, 1284, 312, .025), (1293, 294, 1293, 294, 0)], cara)
nariz(m, R, 1286, 288, (.028, .021, .022), TINTA, TINTA)
orelha(m, R, (.112, 1155, 208), (.134, 1168, 96), .062, PR, PRE, VM, (.35, 0, 1))
for q in ([(.120, 1200, 282, 13), (.150, 1185, 286, 16), (.176, 1170, 292, 9), (.200, 1155, 288, 0)], [(.105, 1205, 304, 11), (.130, 1190, 310, 14), (.150, 1178, 318, 8), (.166, 1166, 318, 0)]): mecha(m, 'cabeca', R, q, verm if q[0][2] < 300 else preto, .5)
def cap(t):
    X, Y = R.X(t.z), R.Y(t.y); t.cor(CR); t.cor(CRE, t.beira < .007); a = abs(t.x) / R.k; q = a / 29 + abs(Y - 200) / 34; f = (X > 1185) & (t.n[..., 2] > .1); t.cor(VM, (q < 1) & f); t.cor(CR, (q < .48) & f); remendo(t, X, Y, 1150, 226, 15, TAN, LIN); return t.img
chapa(m, 'cabeca', [inteira(R, l) for l in ([(0, 1268, 264), (.060, 1256, 240), (.132, 1228, 230), (.172, 1194, 264)], [(0, 1248, 208), (.068, 1240, 200), (.144, 1205, 204), (.184, 1168, 272)], [(0, 1195, 156), (.074, 1190, 164), (.150, 1165, 194), (.188, 1135, 272)], [(0, 1125, 160), (.074, 1122, 172), (.146, 1110, 208), (.180, 1092, 272)])], .018, cap, (0, 1, 0), False, 1.8)
# ---- flocos
for i, (o, x, X, Y, r) in enumerate((('cabeca', .100, 1075, 200, 42), ('cabeca', .165, 1085, 245, 42), ('cabeca', .195, 1105, 295, 42), ('cabeca', .170, 1125, 338, 38), ('cabeca', .090, 1045, 245, 42), ('cabeca', .150, 1055, 295, 42), ('cabeca', .215, 1140, 262, 36), ('tronco', .080, 1140, 385, 42), ('tronco', .165, 1060, 372, 44), ('tronco', .140, 1100, 408, 42), ('tronco', .145, 1015, 405, 42),
    ('tronco', .110, 965, 425, 40), ('tronco', .110, 885, 425, 40), ('quadril', .140, 825, 395, 44), ('quadril', .110, 770, 370, 46), ('quadril', .080, 765, 318, 44), ('quadril', .130, 790, 335, 42), ('braco', .160, 1072, 420, 38), ('coxa', .150, 765, 425, 42))): floco(m, o, R, x, X, Y, r, creme, True, i * 1.3)
for i, (o, X, Y, r) in enumerate((('cabeca', 1085, 180, 46), ('cabeca', 1045, 225, 44), ('tronco', 1160, 400, 40), ('tronco', 925, 440, 40), ('quadril', 755, 300, 46), ('quadril', 750, 360, 42))): floco(m, o, R, 0, X, Y, r, creme, False, i * .9)
# ---- pernas
def perna_(l, rx, ry):
    def f(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(CR); t.cor(CRE, t.n[..., 2] * l < -.70); t.cor(PR, Y < 452 + 14 * np.sin(X * .11)); s = t.n[..., 0] > .1; t.cor(VM, (losango(X, Y, rx[0], rx[1], 11, 24) < 1) & s); remendo(t, X, Y, *ry, 17, TAN, LIN, so=t.n[..., 0] > .35); return t.img
    return f
perna(m, R, ('braco', 'antebraco', 'mao'), [(.070, 1080, 360, .030, .040), (.110, 1078, 400, .072, .095), (.122, 1080, 445, .076, .090), (.126, 1090, 490, .070, .080), (.128, 1102, 530, .064, .070), (.130, 1113, 562, .062, .066), (.130, 1120, 588, .056, .062)], (470, 560), perna_(1, (1128, 505), (1078, 508)), 1.9, 10)
perna(m, R, ('coxa', 'canela', 'pe'), [(.070, 780, 370, .030, .050), (.108, 775, 405, .070, .100), (.122, 760, 450, .074, .098), (.130, 745, 490, .066, .078), (.133, 742, 530, .060, .066), (.135, 748, 562, .060, .064), (.135, 756, 588, .054, .060)], (485, 562), perna_(1, (775, 510), (726, 508)), 1.9, 10)
unha = lambda t: t.cor(CR).img
pata(m, R, 'mao', .131, 1085, 1212, 556, .088, preto, unha); pata(m, R, 'pe', .136, 712, 836, 558, .084, preto, unha)
# ---- estandarte de varetas, pano com losango e fitas
N = [R.p(*q) for q in ((.040, 868, 212), (.060, 1006, 258), (.205, 965, 356), (.200, 870, 322), (.178, 802, 292))]
g = lambda r, c: (N[0] * (1 - c) + N[1] * c) * (1 - r) + (N[3] * (1 - c) + N[2] * c) * r + V(.045, .030, 0) * np.sin(np.pi * r); g2 = lambda r, c: (N[0] * (1 - r) + (N[4] * (1 - c) + N[3] * c) * r) + V(.030, .022, 0) * np.sin(np.pi * r)
def est(t): t.cor(CR); d = np.maximum(abs(t.c - .5) / .26, abs(t.r - .5) / .30); t.cor(VM, (d < 1) & (d > .42)); t.cor(VM, (t.c > .90) | (t.c < .08)); return t.img
chapa(m, 'tronco', [[g(r, c) for c in (0, .25, .5, .75, 1)] for r in (0, .33, .67, 1)], .012, est, (1, .6, 0), True, 1.8); chapa(m, 'tronco', [[g2(r, c) + V(0, 0, -.001 * (1 - c)) for c in (0, .5, 1)] for r in (0, .5, 1)], .012, verm, (1, .6, 0), True)
s_ = V(.006, .006, 0)
for q in ([g(r, 0) + s_ for r in (0, .33, .67, 1)], [g(r, 1) + s_ for r in (0, .33, .67, 1)], [N[4], N[3], N[2]], [N[0], (N[0] + N[1]) / 2, N[1]], [g2(r, 0) for r in (0, .5, 1)]): friso(m, 'tronco', q, .0100, ouro, True, 7)
friso(m, 'tronco', [N[0] * V(-1, 1, 1), N[0] + V(0, .008, 0) - V(.040, 0, 0), N[0]], .0100, ouro, False, 7); friso(m, 'tronco', [N[1] * V(-1, 1, 1), N[1] * V(0, 1, 1) + V(0, .008, 0), N[1]], .0100, ouro, False, 7)
for q in N: no_flor(m, 'tronco', q + V(.006, 0, 0), .017, .015, ouro, (1, .4, 0), True)
for q, w, h, dz in ((N[4], .056, .165, -.055), (N[3], .058, .180, -.005), (N[2], .050, .170, .005)): leque(m, 'fita', q + V(.016, -.012, 0), w, h, VM, CR, dz)
# ---- coleira e guizo
c_ = R.p(0, 1152, 332); m.tubo('cabeca', [(*(c_ + uni(V(0, 1, .45)) * y), .150 * k, .100 * k) for y, k in ((-.016, .95), (-.009, 1), (.009, 1), (.016, .95))], verm, 16, (0, -.41, .91), livre=True, tang=[uni(V(0, 1, .45))] * 4)
G = R.p(0, 1186, 388)
def gui(t): t.cor(OU); t.cor(OUE, (abs(t.y - G[1] + .014) < .006) | (t.n[..., 2] < -.4)); return t.img
m.tubo('guizo', [(*(G + V(0, y, 0)), r, r) for y, r in ((.062, .012), (.052, .034), (.012, .052), (-.030, .062), (-.040, .050))], gui, 14, livre=True); bola(m, 'guizo', G - V(0, .052, 0), .020, ouro, n=8); bola(m, 'guizo', G + V(0, .070, -.006), .018, ouro, n=8)
# ---- cauda de la, nos e pipas
Q = [R.p(0, X, Y) for X, Y in ((800, 246), (752, 222), (706, 228), (640, 275), (595, 340), (580, 425))]
for n_, pai, i in (('cauda1', 'quadril', 0), ('cauda2', 'cauda1', 2), ('cauda3', 'cauda2', 4)): m.osso(n_, pai, Q[i]); friso(m, n_, suave(Q[i:i + 3], 2), .0110, ouro, False, 7)
for o, X, Y, r, s in (('cauda1', 768, 238, 36, 0), ('cauda1', 735, 226, 38, 2), ('cauda2', 640, 290, 40, 1), ('cauda2', 610, 312, 34, 3), ('cauda3', 592, 384, 38, 2)): floco(m, o, R, 0, X, Y, r, creme, False, s)
for o, i in (('cauda1', 0), ('cauda2', 2), ('cauda3', 4), ('cauda3', 5)): no_flor(m, o, Q[i], .018, .016, ouro, (1, 0, 0), k=5)
ban, ban2 = ([lambda t, c=c: t.cor(c).img for c in L] for L in ((VM, CR, CR, VM), (CR, CR, VM, VM)))
pipa(m, 'cauda2', R, (706, 228), (622, 236), (678, 340), (712, 270), ban2); pipa(m, 'cauda3', R, (590, 345), (560, 385), (598, 425), (642, 388), ban2); pipa(m, 'cauda3', R, (580, 425), (552, 492), (622, 552), (660, 466), ban)
src = open(AQUI + '/126_lobo_em_pele_de_cordeiro.py', encoding='utf8').read(); exec(compile(src[src.index('orel = lambda x, z=0'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 30, .038, .027; OC, NO = rv.pousa(m, cara, .080, R.p(0, 0, 262)[1], .014)
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'f4a42c', '483a48', '120a10', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('lobo_cordeiro', OC, NO, KO, iris=[[255, 206, 90], [242, 158, 40], [170, 84, 20]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 8)
CARAS = rv.caras(dict(abre=1.75, bravo=.75, pupila=.65, boca=0, sorriso=0), bravo=dict(bravo=1.2), assustado=dict(pupila=.45), dormindo=dict(arco=.3), desconfiado=dict(olharX=0))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
