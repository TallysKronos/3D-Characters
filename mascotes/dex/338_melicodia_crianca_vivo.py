"""338 Melicodia, crianca: abelha-boneco de juntas, mascara creme sobre capacete escuro, olhos em folha verdes, antenas de tres gomos, flor de favos no peito, ombreiras creme, dois bracos de garra, oito pernas de casco redondo, pote de mel ambar no lugar do abdome com gota em pe, duas asas de favo e pipa ambar na ponta da cauda. Sem boca que abre: a arte so tem o V do bico.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=735)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from anima import cena, S
from vivo import *
from lobo_vivo import volta
from maka import Molde, risco
import rosto_vivo as rv
from potro import mecha as pmecha
SV = lambda L, n=2: suave(np.array(L, float), n)
_CR, _ES, _AM, _LU, _AS = ('fdf2db', 'dcc09a'), ('4e4a52', '302b30'), ('faa81c', 'c8740c'), ('fdd477', 'e0a63c'), ('fdf6e4', 'eadbbd')
creme, escuro, ambar, luz_, panoa = (dupla(*c) for c in (_CR, _ES, _AM, _LU, _AS)); CR, CRE, ES, ESE, AM, AME, LU, LUE, AS, ASE, FIO, TINTA, FUNDO = map(c1, (*_CR, *_ES, *_AM, *_LU, *_AS, '8b5a18', '17121a', '9a5608'))
garra = dupla('3a343c', '1e1a20')
R = Regua(.0043, 1035, 478); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Melicodia crianca', (1024, 1024), 15000, min_tri=300); M = Molde(m, R)
m.osso('corpo', None, p(0, 1000, 385)); m.osso('cabeca', 'corpo', p(0, 966, 330)); m.osso('orelha', 'cabeca', p(16, 928, 280), True); m.osso('garra', 'corpo', p(27, 952, 384), True); m.osso('asa', 'corpo', p(23, 1008, 306), True)
LEG = dict(pa=((42, 972, 366), (47, 963, 404), (49, 948, 477)), pb=((44, 1000, 392), (72, 1012, 412), (84, 1013, 477)), pc=((40, 1050, 404), (60, 1060, 420), (74, 1070, 476)), pd=((34, 1080, 402), (46, 1092, 418), (56, 1114, 475)))
for o, L in LEG.items(): m.osso(o, 'corpo', p(*L[0]), True)
m.osso('cauda1', 'corpo', p(0, 1126, 364)); m.osso('cauda2', 'cauda1', p(0, 1180, 374))
def mj(o, L, pinta, ach=.8, par=True, n=7, dens=1.3, v=2): pmecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in L], pinta, ach, par, n, dens, v)
def bola(o, c, r, cor, par=True, n=9): r = (r,) * 3 if np.isscalar(r) else r; elip(m, o, p(*c), tuple(q * K for q in r), cor, par, n)
# ---- cabeca: capacete escuro com mascara creme pintada, e pontas em relevo
HC, HR = np.array((0, 942, 309)), np.array((44, 41, 46))
def casco(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(ES); t.cor(ESE, (t.n[..., 1] < -.4) & (X > 940)); top = np.where(a < 29, 320 - .88 * a, 294.5 - .22 * (a - 29)); f = X < 974 - .7 * abs(Y - 303); q = (Y > top) & f & (Y < 343); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.62)); return t.img
def esfera(o, c, r, pinta, n=17, k=12, par=True, dens=2.):
    G = [[p(c[0] + r[0] * np.sin(l) * np.sin(v) if 0 < v < 3.14 and 0 < l < 3.14 else 0, c[1] - r[2] * np.sin(l) * np.cos(v), c[2] - r[1] * np.cos(l)) for v in np.linspace(0, np.pi, k)] for l in np.linspace(0, np.pi, n)]; couro(m, (o,), G, np.ones((n, k, 1)), pinta, dens, p(*c)); return G
GC = esfera('cabeca', HC, HR, casco, 17, 13, dens=2.6)
bola('cabeca', (0, 912, 334), (17, 12, 18), creme, False, 11)
mj('cabeca', [(37, 950, 300, 9), (43, 962, 300, 8), (49, 978, 303, 0)], creme, .45); mj('cabeca', [(36, 946, 324, 8), (42, 956, 326, 6), (45, 968, 324, 0)], creme, .45)
M.fio('cabeca', [(0, 893, 345), (6, 895, 341), (13, 901, 334)], [2.6, 3, 2.6], creme, True, 6); mj('cabeca', [(0, 905, 344, 9), (0, 902, 351, 5), (0, 899, 357, 0)], escuro, 1.2, False)
# antenas
mj('orelha', [(16.5, 916, 272, 7.6), (15.6, 910, 281, 6), (15, 904.5, 291, 0)], luz_, 1., True, 7)
M.fio('orelha', [(16.5, 917, 274), (18, 933, 262), (19, 949, 251)], 5.2, creme, True, 8); bola('orelha', (19, 949, 251), 7.6, luz_); M.fio('orelha', [(19, 951, 249), (20, 967, 239), (21, 982, 231)], 5.2, creme, True, 8); bola('orelha', (21, 984, 230), 9.4, luz_)
# ---- peito com flor de favos, pescoco e ombreiras
def hexa(u, v, r): return (abs(u) < r * .88) & (abs(v) < r - .5 * abs(u))
def peito(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(ES); t.cor(ESE, t.n[..., 1] < -.5); f = X < 966
    for r, c in ((8.8, TINTA), (7.2, AM)):
        for u, v in ((0, 372), (0, 400), (13, 386)): t.cor(c, f & hexa(a - u, Y - v, r))
    t.cor(LU, f & (np.hypot(a, Y - 386) < 4)); return t.img
esfera('corpo', (0, 968, 383), (36, 46, 33), peito, 13, 11, dens=2.2); bola('corpo', (0, 962, 345), (20, 14, 18), escuro, False)
bola('corpo', (0, 1003, 385), (32, 28, 26), escuro, False)
def omb(t): t.cor(CR); t.cor(CRE, (t.r > .80) | (t.c > .86)); return t.img
A_, B_ = SV([(14, 956, 340), (21, 970, 326), (24, 986, 321), (22, 1002, 328), (16, 1012, 340)], 2), np.array([(38, 954, 364), (46, 957, 366), (52, 964, 358), (57, 972, 354), (61, 982, 353), (63, 992, 353), (62, 1000, 354), (58, 1008, 358), (52, 1014, 354)], float)
chapa(m, 'corpo', [[p(*(A_[j] * (1 - r) + B_[j] * r + np.array((6, -1, -8)) * np.sin(np.pi * r))) for j in range(9)] for r in np.linspace(0, 1, 5)], 4 * K, omb, (.7, .7, .3), True, 1.8)
# ---- pote de mel: bola ambar com gargalo sextavado
PT = [(322, 44), (328, 60), (337, 70), (348, 77), (360, 80), (374, 77), (388, 68), (400, 54), (410, 37), (417, 18), (419, .5)]
def pote(t):
    X, Y = R.X(t.z), R.Y(t.y); t.cor(AM); t.cor(AME, Y > 396); t.cor(LU, (X < 1066) & (np.hypot((X - 1044 + .5 * (Y - 356)) / 13, (Y - 356) / 11) < 1)); return t.img
m.tubo('corpo', [(*p(0, 1066, Y), r * K, r * .78 * K) for Y, r in PT], pote, 18, (0, 0, 1), livre=True, dens=1.6, tang=[(0, -1, 0)] * len(PT))
def gola(t): t.cor(CR); t.cor(CRE, (t.v < .10) | (t.v > .66)); t.cor(FUNDO, t.v > .74); return t.img
GA = [(343, 63), (338, 66), (318, 64), (296, 52), (293, 46), (296, 41), (314, 38), (314, .5)]; ih = lambda Y, r: (*p(0, 1062 + (340 - Y) * .02, Y), r * K, r * .82 * K)
m.tubo('corpo', [ih(*q) for q in GA], gola, 6, (0, 0, 1), livre=True, dens=1.6, tampa=False, giro=0., tang=[(0, 1, 0)] * len(GA))
def mel(t): r = np.hypot(t.x, t.z - p(0, 1062, 0)[2]) / K; t.cor(AM); t.cor(LU, abs(r - 16) < 2); return t.img
m.tubo('corpo', [(*p(0, 1062, Y), r * K, r * .82 * K) for Y, r in ((311, 38), (302, 41), (301.9, .5))], mel, 6, (0, 0, 1), livre=True, dens=1.6, tampa=False, tang=[(0, 1, 0)] * 3); mj('corpo', [(0, 1062, 304, 7), (0, 1062, 297, 9), (0, 1062, 289, 6), (0, 1062, 275, 0)], luz_, 1., False, 9)
# ---- asas de favo
bola('corpo', (21, 1005, 309), (11, 13, 11), creme); bola('asa', (24, 1009, 300), 8, luz_)
TA, BA = SV([(20, 1006, 297), (40, 1036, 250), (62, 1072, 208), (100, 1130, 191), (139, 1186, 185)], 1), SV([(24, 1012, 303), (42, 1046, 297), (58, 1068, 292), (112, 1137, 268), (139, 1186, 187)], 1); TA, BA = (np.array([[np.interp(c, np.linspace(0, 1, len(L)), L[:, i]) for i in range(3)] for c in np.linspace(0, 1, 13)]) for L in (TA, BA))
def tela(t):
    a, Y = abs(t.x) / K, R.Y(t.y); t.cor(AS); HX = [(80, 211), (107, 224), (100, 254), (81, 271), (52, 256), (62, 225)]; HX = [(91, 212), (110, 233), (99, 261), (72, 271), (53, 255), (63, 225)]
    def dentro(s):
        c = np.mean(HX, 0); q = np.ones(np.shape(a), bool)
        for (x0, y0), (x1, y1) in zip(HX, HX[1:] + HX[:1]): x0, y0, x1, y1 = (c[0] + (x0 - c[0]) * s, c[1] + (y0 - c[1]) * s, c[0] + (x1 - c[0]) * s, c[1] + (y1 - c[1]) * s); q &= (x1 - x0) * (Y - y0) - (y1 - y0) * (a - x0) > 0
        return q
    t.cor(FIO, risco(a, Y, [(24, 298, .5), (40, 272, .8), (54, 256, .6)])); t.cor(FIO, dentro(1.)); t.cor(LU, dentro(.93)); return t.img
chapa(m, 'asa', [[p(*(np.array(a) * (1 - r) + np.array(b) * r + np.array((0, -5, 0)) * np.sin(np.pi * r))) for a, b in zip(TA, BA)] for r in np.linspace(0, 1, 6)], 2.6 * K, tela, (-.4, .2, 1), True, 2.4)
# ---- oito pernas de junta e casco, e bracos de garra
def unha(t): t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.2) | (abs(t.x - t.x.mean()) < .8 * K) & (t.n[..., 2] > .3)); return t.img
for o, (h, k, f) in LEG.items():
    e = .86 if o in ('pc', 'pd') else 1.; h, k, f = map(np.array, (h, k, f)); M.fio(o, [tuple(h), tuple((h + k) / 2), tuple(k)], 9.4 * e, escuro, True, 8); bola(o, k, 12.4 * e, creme, True, 9); t_ = f - (0, 0, 14); M.fio(o, [tuple(k + (t_ - k) * q) for q in (.1, .5, 1.)], [10 * e, 10.6 * e, 11 * e], escuro, True, 8)
    c = V(*p(f[0], f[1], 477)); m.tubo(o, [(*(c + V(0, y * K * e, 0)), w * K * e, w * 1.05 * K * e) for y, w in ((0, 20), (3, 21), (10, 19), (17, 14), (22, 8), (23, .5))], unha, 11, (0, 0, 1), True, 1.1, tampa=True, tang=[(0, 1, 0)] * 6)
M.fio('garra', SV([(26, 956, 384), (30, 940, 396), (33, 922, 407)], 1), [9, 9.6, 10], escuro, True, 8)
m.tubo('garra', [(*p(a, X, Y), r * K, r * K) for a, X, Y, r in ((32, 926, 404, 11), (33, 919, 409, 15), (35, 908, 420, 17), (36, 901, 431, 13))], creme, 7, (0, 1, 0), True, 1.2)
for a, X, l, r in ((30, 897, 34, 7.6), (42, 902, 27, 6.8)): mj('garra', [(a, X + 5, 428, r), (a, X - 4, 428 + l * .45, r * .9), (a, X - 4, 428 + l, 0)], garra, .9, True, 6)
# ---- cauda e pipa
bola('corpo', (0, 1127, 364), (12, 13, 9), creme, False); M.fio('cauda1', SV([(0, 1130, 364), (0, 1144, 356), (0, 1160, 353), (0, 1173, 360), (0, 1180, 374)], 2), 6.4, escuro, False, 8)
U = np.array((-.72, .70, 0)); C = np.array((0, 1181, 413.))
def pano(t): t.cor(AM); t.cor(AME, (t.c > .5) & (t.h < .5)); return t.img
M.losango('cauda2', (0, 1181, 451), tuple(U), (0, 0, -1), 36, 76, .5, pano, 3.)
for e, L in ((np.array((0, 0, 1.)), 38), (U, 35)):
    M.fio('cauda2', [tuple(C + e * L * s) for s in (-1, 0, 1)], 4., creme, False, 7)
    for s in (1, -1): bola('cauda2', C + e * s * L, 7.4, luz_, False, 8)
bola('cauda2', C, 6.4, creme, False, 8); mj('cauda2', [(0, 1181, 455, 6), (0, 1181, 463, 4.4), (0, 1181, 476, 0)], garra, 1., False, 6)
# ---- movimento: anda em ondas de pernas, zumbe com as asas; no ataque recua e crava as garras
w_ = lambda f, k: np.sin(2 * np.pi * (f * k))
def c_(x=0, y=0, z=0, h=0, a=0, g=0, l=0, **k): return {'corpo': (x, y, z), 'cabeca': (h, 0, 0), **par('asa', 0, 0, a), **par('garra', g, 0, 0), **{q + s: (-x + l * i, 0, -z) for q, i in (('pa', -1), ('pb', -.4), ('pc', .5), ('pd', 1)) for s in ('_E', '_D')}, **k}
esp = lambda f: c_(1.2 * S(f), 0, 0, -2.6 * S(f, 1, -.1), 7 * w_(f, 6), 7 * S(f, 1, .2))
def anda(f): s, u = S(f), S(f, 1, .25); P = {}; [P.update({q + '_E': (15 * s * d, 0, 0), q + '_D': (-15 * s * d, 0, 0)}) for q, d in (('pa', 1), ('pb', -1), ('pc', 1), ('pd', -1))]; return {**c_(1.5, 0, 1.6 * u, 2 * S(f, 2), 10 * w_(f, 4), 9 * S(f, 2)), **P}
def vit(f): h, g = pula(f); return c_(-9 * h + 4 * g, 0, 4 * S(f), -8 * h, 26 * w_(f, 8), -46 * h, 10 * h, salto=.16 * h)
Z = esp(0); arma = c_(-14, 0, 0, 10, 24, -58, 8, pos=(0, 0, -.08)); bate = c_(10, 0, 0, -6, -10, 34, -10, pos=(0, 0, .20))
at = cena((0, Z), (.26, arma), (.36, c_(-17, 0, 0, 12, 30, -66, 9, pos=(0, 0, -.10))), (.46, bate, 'bate'), (.54, c_(8, 0, 0, -4, 6, 26, -8, pos=(0, 0, .19))), (.62, c_(-6, 0, 0, 4, 20, -44, 2, pos=(0, 0, .16))), (.70, bate, 'bate'), (.86, c_(2, 0, 0, 0, 0, 8, 0, pos=(0, 0, .05))), (1, Z))
leva = c_(-9, 8, 5, -14, 22, -24, 6, pos=(0, 0, -.10)); da = cena((0, Z), (.14, leva, 'bate'), (.30, {**leva, 'cabeca': (-9, 6, 5)}), (.56, c_(5, -3, -2, 8, -8, 10, pos=(0, 0, -.05))), (1, Z))
fim = {'corpo': (2, 4, 4), 'cabeca': (30, 0, 12), **par('asa', 12, 0, -46), **par('garra', -62, 0, 0), 'pa_E': (-52, 0, 34), 'pa_D': (-52, 0, -34), 'pb_E': (-14, 0, 58), 'pb_D': (-14, 0, -58), 'pc_E': (20, 0, 56), 'pc_D': (20, 0, -56), 'pd_E': (56, 0, 34), 'pd_D': (56, 0, -34), 'cauda1': (34, 0, 0), 'cauda2': (48, 0, 0), 'pos': (0, -.26, 0)}
qu = cena((0, Z), (.10, leva, 'bate'), (.26, c_(4, 0, -4, 6, -12, 8)), (.38, c_(-3, 0, 4, -4, 0, 0)), (.60, fim, 'cai'), (.68, {**fim, 'cabeca': (12, 0, 6)}, 'bate'), (.78, fim, 'cai'), (1, fim))
fecha(m, dict(espera=esp, andar=anda, ataque=at, dano=da, vitoria=vit, queda=qu), {'orelha': (4, 0, 3), 'cauda1': (4, 5, 0), 'cauda2': (6, 6, 0)}, {}, dict(espera=2.6, andar=1.1, ataque=1.4, dano=.9, vitoria=1.6, queda=2.0), {})
def pousa_couro(G, pinta, *a):      # o pousa le a grade da pele, que o couro nao guarda
    q = m.pecas[rv.peca(m, pinta)]; q['P'] = np.array(G, float); s = rv.pousa(m, pinta, *a); del q['P']; return s
rv.separa_forro(m); rv.margem(m); GIRO, RET, A, B = 40, 22, 16.5 * K, 8.4 * K; OC, NO = pousa_couro(GC, casco, 23 * K, float(R.p(0, 0, 323)[1]), 6 * K); print('olho', OC, NO); NO = uni(NO * V(.9, .5, 1.05)); OC = OC + NO * 1.2 * K
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '11af9e', 'fdf2db', '17121a', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('melicodiaCrianca', OC, NO, KO, iris=[[64, 214, 190], [17, 175, 158], [10, 120, 116]], longe=5.); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, RET, .004)
CARAS = rv.caras(dict(abre=1.75, bravo=.5, pupila=.02, boca=0, sorriso=0), feliz=dict(arco=.8, bravo=0), animado=dict(abre=1.95, bravo=.1), bravo=dict(bravo=1.3), assustado=dict(abre=2., bravo=-.2), dormindo=dict(arco=.3))
for q in CARAS.values(): q['boca'] = 0; q['pupila'] = .02; q['sorriso'] = 0      # a arte nao tem pupila nem boca que abre
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
