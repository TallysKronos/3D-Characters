"""229 Yaguim, bebe Sombra: cabeca de oncinha em pipa de losango, sem patas, de frente cheia e costas rasas; faixa de mumia na diagonal que da a volta, rosetas fora de simetria, orelhas redondas, varetas de bambu nas duas beiras de baixo, rabinho enrolado num canto com no vermelho e duas fitas. Boca so em traco, sem cavidade.
Medidas lidas na ficha com regua (perfil para a direita; frente com centro em X=793)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from canino_vivo import ReguaD
from corpos import *
from vivo import *
from voo import anima_voa, molde, poli
_LA, _MR, _CR, _OU, _VM, _VD = ('f5a327', 'c8751a'), ('5c3027', '3d1a14'), ('fbe1bd', 'dcb48c'), ('f3b04a', 'b8761c'), ('d6342c', '942214'), ('2c5038', '1b3424')
lar, mar, creme, ouro, verm, verd = (dupla(*c) for c in (_LA, _MR, _CR, _OU, _VM, _VD)); LA, LAE, MR, MRE, CR, CRE, OU, OUE, VM, VME, VD, VDE, TINTA, RS = map(c1, (*_LA, *_MR, *_CR, *_OU, *_VM, *_VD, '180c0a', 'f7b484'))
R = ReguaD(.0022, 1075, 431); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Yaguim', (1024, 1024), 15000, min_tri=300)
m.osso('cabeca', None, p(0, 1080, 330)); m.osso('orelha', 'cabeca', p(66, 1070, 252), True); m.osso('cauda1', 'cabeca', p(-122, 992, 326)); m.osso('fita1', 'cabeca', p(-126, 990, 332)); m.osso('fita2', 'cabeca', p(-126, 990, 332))
def fila(m, o, c, eixo, r, n=3, passo=.8, par=True, cor=None):      # no de corda: gomos lado a lado no eixo da vareta
    c, e = V(*c), uni(V(*eixo)); f = V(0, 0, 1) if abs(e[2]) < .8 else V(0, 1, 0)
    for i in range(n): b = c + e * r * passo * (i - (n - 1) / 2); m.tubo(o, [(*(b + e * r * s), r * w, r * w) for s, w in ((-.46, .66), (-.2, 1), (.2, 1), (.46, .66))], cor or verm, 9, tuple(f), par, livre=not par, tang=[tuple(e)] * 4, dens=.8)
# ---- pipa: frente cheia, canto para tras, costas rasas
YS = [203, 213, 235, 265, 295, 320, 372, 425]; LADO = [0, 34, 69, 95, 109, 117, 59, 0]; QUINA = [1085, 1072, 1050, 1022, 1006, 998, 1056, 1116]; COSTA = [1080, 1056, 1030, 1006, 992, 986, 1040, 1112]
FY, FX = [203, 213, 235, 260, 283, 330, 348, 372, 395, 412, 425], [1092, 1112, 1141, 1165, 1177, 1178, 1181, 1167, 1143, 1129, 1120]
def corte(Y):
    w, q, b = (float(np.interp(Y, YS, L)) for L in (LADO, QUINA, COSTA)); f = float(np.interp(Y, FY, FX)); u = np.linspace(0, 1, 11); a = u * np.pi / 2
    return [(w * (.55 * s + .45 * v), q + (f - q) * (.74 * c + .26 * (1 - v)), Y) for s, c, v in zip(np.sin(a), np.cos(a), u)] + [(w * (1 - v), q + (b - q) * np.sin(v * np.pi / 2), Y) for v in (.25, .5, .75, 1.)]
def pele(x, Y, tras=False, s=0.):      # ponto da pele: x com sinal, na frente ou nas costas
    C = np.array(corte(Y)); C = C[:11] if not tras else C[10:][::-1]; a = min(abs(x), C[:, 0].max()); X = float(np.interp(a, C[:, 0], C[:, 1])); return (a + (s * .7 if a > .8 * C[:, 0].max() else 0)) * np.sign(x), X + (-s if tras else s), Y
RO = [(0, 237, 29, 21, 1), (-62, 277, 24, 20, 1), (70, 286, 21, 20, 1), (-96, 300, 9, 13, 1)]; RC = [(0, 240, 25, 21), (-58, 285, 23, 22), (62, 300, 25, 23), (0, 352, 25, 22), (88, 262, 14, 18)]
def ros(t, u, v, on): d = np.maximum(np.maximum(abs(u), abs(v)), (abs(u) + abs(v)) / 1.30); t.cor(MR, on & (d < 1) & (d > .52))
def cara(t):
    X, Y, x = R.X(t.z), R.Y(t.y), t.x / K; a = abs(x); q = np.interp(Y, YS, QUINA); f = X > q + 1.5; t.cor(LA); t.cor(LAE, (~f & (Y > 330)) | (a > 104) & f)
    for cx, cy, rx, ry, _ in RO: ros(t, (x - cx) / rx, (Y - cy) / ry, f)
    for cx, cy, rx, ry in RC: ros(t, (x - cx) / rx, (Y - cy) / ry, ~f)
    c = f & (poli(a, Y, [(-1, 338), (15, 338), (26, 346), (52, 345), (84, 338), (72, 366), (60, 376), (-1, 430)]) | poli(a, Y, [(13, 336), (17, 318), (12, 299), (32, 291), (54, 294), (66, 304), (60, 330), (30, 345)])); t.cor(CR, c); t.cor(CRE, c & ((Y > 392 - .25 * a) | (t.n[..., 1] < -.72)))
    t.cor(MR, f & poli(a, Y, [(80, 326), (92, 304), (97, 312), (88, 334)])); t.cor(MR, f & poli(a, Y, [(66, 350), (86, 344), (78, 354), (72, 372), (66, 366)]))
    t.cor(TINTA, f & (a < 1.1) & (Y > 350) & (Y < 363)); t.cor(TINTA, f & (a < 28) & (abs(Y - (362 + 9.5 * np.sin(np.pi * np.clip(a / 28, 0, 1)) ** .8 + .6 * (a > 26))) < 1.25)); return t.img
molde(m, 'cabeca', [[p(*q) for q in corte(Y)] for Y in (203, 207, 213, 223, 235, 249, 265, 280, 295, 308, 320, 331, 342, 352, 362, 373, 385, 397, 408, 418, 425)], cara, 3.4); m.pecas[-1]['solido'] = True
m.tubo('cabeca', [(*p(0, 1180, 337), 12 * K, 2 * K), (*p(0, 1186, 340), 15 * K, 4 * K), (*p(0, 1188, 345), 9 * K, 4 * K), (*p(0, 1183, 353), 0, 0)], verm, 9, (0, 0, 1), livre=True, dens=2.)
# ---- faixa de mumia em relevo, na diagonal, frente e costas
def fx(t): t.cor(CR); t.cor(CRE, (t.r > .86) | (abs(t.r - .5 + .5 * (t.c - .5)) < .02)); t.cor(CRE, t.c > .995); return t.img
for tr, FXA in ((False, [(-113, 322, 9), (-96, 312, 13), (-72, 299, 15), (-46, 287, 16), (-20, 275, 17), (6, 265, 17), (32, 256, 17), (56, 251, 17), (74, 251, 17), (86, 258, 17), (92, 264, 17)]), (True, [(92, 264, 17), (80, 270, 16), (58, 279, 16), (30, 290, 16), (0, 301, 15), (-32, 311, 14), (-64, 319, 13), (-92, 325, 11), (-110, 327, 9)])):
    chapa(m, 'cabeca', [[p(*pele(x, Y + d * h, tr, 5.4)) for x, Y, h in FXA] for d in (-1, -.5, 0, .5, 1)], 3.4 * K, fx, (0, 0, -1) if tr else (0, 0, 1), False, 2.)
# ---- orelhas redondas
ow = uni(V(.93, 0, -.36)); oc = V(*p(68, 1068, 226))
def ore(t): d = np.hypot((t.c - .5) / .5, (t.r - .52) / .52); t.cor(MR); t.cor(MRE, (t.c < .2) & (t.r < .5)); g = (d < .68) | (t.r < .3) & (abs(t.c - .5) < .33); t.cor(RS, g); t.cor(CR, g & (abs(t.c - .5) < .16 * (1 - t.r)) & (t.r < .7)); t.cor(MRE, t.c > .995); return t.img
chapa(m, 'orelha', [[oc + (ow * w * s + V(-.10 * h, h, 0) + uni(V(.36, 0, .93)) * (9 * s * s * w / 34 - 7)) * K for s in (-1, -.66, -.33, 0, .33, .66, 1)] for h, w in ((-34, 27), (-18, 32), (0, 34), (16, 30), (29, 21.5), (37, 11), (40, 3.4))], 8 * K, ore, (.4, 0, 1), True, 2.)
# ---- varetas de bambu
VA = [(116, 999, 322), (88, 1029, 347), (59, 1059, 373), (30, 1089, 399), (3, 1119, 424)]; friso(m, 'cabeca', [p(*q) for q in VA], 6 * K, ouro, True, 8); ex = np.array(p(*VA[4])) - np.array(p(*VA[0]))
for f in (.27, .62): fila(m, 'cabeca', p(*(np.array(VA[0]) * (1 - f) + np.array(VA[4]) * f)), ex, 8.4 * K, 1, cor=ouro)
elip(m, 'cabeca', p(0, 1121, 424), (12 * K, 10 * K, 9.5 * K), ouro, False, 10)
# ---- rabinho, no e fitas
Q = suave(np.array([(*p(a, X, Y), r * K) for a, X, Y, r in ((-120, 996, 324, 11), (-136, 980, 322, 14), (-152, 963, 310, 17), (-161, 951, 290, 18.5), (-154, 948, 270, 18), (-139, 956, 262, 15.5), (-128, 964, 270, 12), (-131, 962, 281, 6), (-136, 958, 283, 0))]), 2); TQ = uni(np.gradient(Q[:, :3], axis=0))
def rab(t): k = (t.v * 3.4 + .35) % 1; t.cor(LA); t.cor(LAE, t.n[..., 1] < -.5); t.cor(CR, k < .30); s = abs(t.n[..., 2]); t.cor(MR, (k > .42) & (k < .92) & (s > .45) & ~((abs(k - .67) < .12) & (s > .80))); return t.img
m.tubo('cauda1', [(*q[:3], max(q[3], 0), max(q[3], 0)) for q in Q], rab, 10, (.6, 0, .8), livre=True, tampa=False, tang=list(TQ), dens=2.)
fila(m, 'cabeca', p(-124, 992, 326), (-1, -.2, -.6), 14.5 * K, 3, .66, False)
for o, L, c in (('fita1', [(-126, 990, 334, 5), (-142, 976, 348, 11), (-160, 958, 364, 13), (-178, 942, 386, 9)], verm), ('fita2', [(-124, 992, 336, 5), (-130, 988, 358, 11), (-134, 982, 382, 14), (-146, 970, 410, 9)], verd)): lamina(m, o, [(*p(a, X, Y), w * K) for a, X, Y, w in suave(np.array(L, float), 2)], 2.6 * K, c, (.35, 0, .94), 3 * K, False, 1.6)
# ---- movimento
anima_voa(m, .05, golpe='mergulho', mexe={'orelha': (3, 0, 4), 'cauda1': (3, 8, 4), 'fita1': (4, 0, 6), 'fita2': (4, 0, 7)})
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 8, 27 * K, 20 * K; OC, NO = rv.pousa(m, cara, 41 * K, R.p(0, 0, 323)[1], .022); print('olho', OC, NO); NO = uni(NO * V(.8, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'f8a41c', 'f1c48c', '180c0a', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('yaguim', OC, NO, KO, iris=[[255, 196, 70], [248, 164, 28], [170, 84, 20]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 6, .0045)
CARAS = rv.caras(dict(abre=2., bravo=.2, pupila=.85, boca=0, sorriso=0), bravo=dict(bravo=1.1), dormindo=dict(arco=.3))
for c_ in CARAS.values(): c_['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
