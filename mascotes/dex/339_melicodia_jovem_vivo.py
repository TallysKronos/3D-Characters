"""339 Melicodia, jovem: abelha-boneco de juntas, mascara creme de pontas sobre crista escura, olhos em folha verdes, pincas escuras no lugar da boca, antenas com espelho de favo, tres favos no peito, dois bracos de garra, seis pernas de casco, barril de favos em quatro aros sobre o abdome de mel, quatro asas de vareta e cauda comprida com pipa.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=777)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from anima import cena, S
from vivo import *
from maka import Molde, risco
import rosto_vivo as rv
from potro import mecha as pmecha
SV = lambda L, n=2: suave(np.array(L, float), n)
_CR, _ES, _AM, _LU, _AS = ('fdf0d4', 'dcbd94'), ('4c424c', '2e2430'), ('faa81c', 'c8740c'), ('fdd07c', 'e0a040'), ('fceac7', 'ecd3a4')
creme, escuro, ambar, luz_, panoa = (dupla(*c) for c in (_CR, _ES, _AM, _LU, _AS)); CR, CRE, ES, ESE, AM, AME, LU, LUE, AS, ASE, FIO, TINTA, FUNDO, BOCA = map(c1, (*_CR, *_ES, *_AM, *_LU, *_AS, '9a6420', '17121a', '9a5608', '7a2430'))
garra = dupla('3e343e', '1e1a20')
R = Regua(.0060, 1050, 405); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Melicodia jovem', (1024, 1024), 15000, min_tri=300); M = Molde(m, R)
m.osso('corpo', None, p(0, 1010, 310)); m.osso('cabeca', 'corpo', p(0, 984, 262)); m.osso('orelha', 'cabeca', p(13, 966, 210), True); m.osso('presa', 'cabeca', p(13, 948, 254), True)
m.osso('garra', 'corpo', p(37, 1002, 290), True); m.osso('mao', 'garra', p(52, 986, 322), True); m.osso('asa', 'corpo', p(16, 1010, 264), True); m.osso('asab', 'corpo', p(16, 1014, 269), True)
LEG = dict(pa=((17, 1002, 326), (28, 975, 347), (42, 951, 404)), pb=((30, 1022, 322), (60, 1030, 346), (87, 1033, 404)), pc=((26, 1064, 334), (46, 1086, 348), (66, 1114, 404)))
for o, L in LEG.items(): m.osso(o, 'corpo', p(*L[0]), True)
m.osso('cauda1', 'corpo', p(0, 1120, 329)); m.osso('cauda2', 'cauda1', p(0, 1175, 262)); m.osso('cauda3', 'cauda2', p(0, 1220, 304))
def mj(o, L, pinta, ach=.8, par=True, n=7, dens=1.3, v=2): pmecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in L], pinta, ach, par, n, dens, v)
def bola(o, c, r, cor, par=True, n=9): r = (r,) * 3 if np.isscalar(r) else r; elip(m, o, p(*c), tuple(q * K for q in r), cor, par, n)
def hexa(u, v, r): return (abs(u) < r * .88) & (abs(v) < r - .5 * abs(u))
def hexb(u, v, r): return hexa(v, u, r)
def esfera(o, c, r, pinta, n=17, k=12, dens=2., forma=lambda a, X, Y: (a, X, Y)):
    G = [[p(*forma(c[0] + r[0] * np.sin(l) * np.sin(v) if 0 < v < 3.14 and 0 < l < 3.14 else 0, c[1] - r[2] * np.sin(l) * np.cos(v), c[2] - r[1] * np.cos(l))) for v in np.linspace(0, np.pi, k)] for l in np.linspace(0, np.pi, n)]; couro(m, (o,), G, np.ones((n, k, 1)), pinta, dens, p(*c)); return G
# ---- cabeca: queixo estreito, mascara creme de pontas, crista escura para tras
def fino(a, X, Y): f = float(np.interp(Y, [205, 240, 252, 262, 272], [1, 1, .84, .62, .46])); return a * f, X - (float(np.interp(Y, [236, 256, 266, 272], [0, 5, 4, 0])) if X < 966 else 0), Y
def casco(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(ES); t.cor(ESE, (t.n[..., 1] < -.5) & (X > 950)); top = np.interp(a, [0, 13, 25, 40], [239, 224, 215, 212]); q = (Y > top) & (Y < 263 - .1 * a) & (X < 984 - .9 * abs(Y - 236)); t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.6))
    t.cor(BOCA, (X < 950) & (Y > 261) & (Y < 268) & (a < 9)); return t.img
GC = esfera('cabeca', (0, 970, 238), (36, 34, 33), casco, 17, 13, 2.8, fino)
mj('cabeca', [(0, 944, 246, 8), (0, 936, 254, 7), (0, 931, 264, 0)], creme, .8, False, 8)
mj('cabeca', [(27, 958, 230, 9), (34, 965, 222, 7), (41, 976, 212, 0)], creme, .5); mj('cabeca', [(29, 966, 244, 9), (33, 980, 242, 7), (37, 999, 246, 0)], creme, .45)
for q in ([(0, 966, 208, 13), (0, 984, 203, 11), (0, 1010, 208, 0)], [(0, 985, 222, 14), (0, 1002, 222, 11), (0, 1020, 230, 0)]): mj('cabeca', q, escuro, .7, False, 8)
for q in ([(15, 968, 212, 12), (20, 986, 208, 10), (25, 1009, 214, 0)], [(24, 982, 228, 12), (28, 998, 229, 9), (31, 1016, 236, 0)], [(20, 986, 246, 11), (24, 998, 249, 8), (27, 1010, 256, 0)]): mj('cabeca', q, escuro, .7)
mj('presa', [(13, 951, 255, 6.6), (17, 945, 263, 6.4), (15, 941, 272, 4.6), (9, 939, 280, 0)], garra, 1., True, 7)
# antenas de espelho
mj('orelha', [(14, 962, 206, 5), (13, 958, 211, 4), (12, 954, 217, 0)], creme, 1.); M.fio('orelha', [(13.5, 962, 208), (19.5, 978, 189), (26, 992, 176)], 3.6, creme, True, 7); bola('orelha', (19.5, 979, 189), 6, creme); bola('orelha', (26, 992, 175), 6, creme)
def espelho(t):
    u, v = (t.c - .5) * 48, (t.r - .5) * 40; b = np.maximum(abs(v) / 17.5, (abs(u) + .58 * abs(v)) / 22.5); t.cor(CR); t.cor(CRE, t.c > .995); f = b < .80; t.cor(AM, f)
    for a, c in ((-8.4, -5), (8.4, -5), (0, 9)): t.cor(FIO, f & (abs(np.maximum(abs(u - a), abs(v - c) * .87 + abs(u - a) * .5) - 8) < .8))
    t.cor(LU, f & hexa(u, v - 9, 7.4)); return t.img
CP, U_, W_ = np.array((39, 1009, 157.)), np.array((1., -.25, 0)), np.array((0, 9, -17.5)) / 17.5
chapa(m, 'orelha', [[p(*(CP - U_ * 0 + U_ * u * w + W_ * v)) for u in (-1, -.5, 0, .5, 1)] for v, w in ((17.5, 12.5), (8.7, 18), (0, 23.5), (-8.7, 18), (-17.5, 12.5))], 4 * K, espelho, (0, -.3, 1), True, 3.)
# ---- gola, peito de tres favos e ombros
def peito(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(ES); t.cor(ESE, t.n[..., 1] < -.5); f = X < 992
    for r, c in ((10, TINTA), (8.4, AM)):
        for u, v in ((8.6, 295), (0, 310)): t.cor(c, f & hexa(a - u, Y - v, r))
    return t.img
esfera('corpo', (0, 1000, 299), (29, 37, 26), peito, 13, 11, 2.4); bola('corpo', (0, 984, 266), (13, 10, 12), escuro, False)
for q in ([(6, 976, 268, 6), (17, 978, 273, 8), (26, 986, 286, 0)], [(10, 984, 264, 7), (24, 992, 268, 8), (34, 1004, 280, 0)]): mj('corpo', q, creme, .5)
bola('garra', (36, 1003, 288), (12, 14, 13), escuro, True, 10)
M.fio('garra', [(39, 1001, 294), (45, 994, 308), (51, 987, 320)], [6.6, 6.2, 6.4], escuro, True, 8); bola('mao', (52, 986, 322), 8.6, creme)
M.fio('mao', [(53, 982, 323), (57, 968, 324), (61, 956, 325)], [6.4, 6.4, 6.8], escuro, True, 8); m.tubo('mao', [(*p(61 + d * .1, 960 - d, 325 + d * .06), r * K, r * K) for d, r in ((0, 7.6), (2, 9), (8, 9), (10, 7.6))], creme, 9, (0, 1, 0), True, tang=[tuple(uni(V(.1, -.06, 1)))] * 4)
mj('mao', [(61, 952, 324, 9.4), (60, 942, 330, 8.6), (58, 935, 342, 6), (55, 941, 358, 0)], garra, 1., True, 8); mj('mao', [(56, 948, 330, 5), (53, 944, 338, 4), (52, 949, 346, 0)], garra, 1., True, 6)
# ---- abdome de mel facetado e barril de favos por cima
def mel(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(AM); t.cor(AME, (Y > 335) | (t.n[..., 1] < -.8)); s = X + .15 * (Y - 315); t.cor(LU, (a > 20) & hexa(s - 1052, Y - 317, 9.4)); q = a > 18
    for cx, cy in ((1052, 317), (1074, 326), (1096, 317), (1074, 304)): t.cor(FIO, q & hexa(s - cx, Y - cy, 13) & ~hexa(s - cx, Y - cy, 11.8))
    return t.img
m.tubo('corpo', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((1018, 306, 20, 18), (1032, 312, 34, 27), (1052, 316, 42, 29), (1078, 320, 42, 27), (1100, 324, 30, 20), (1114, 328, 16, 12), (1120, 329, 9, 8))], mel, 14, (0, 1, 0), livre=True, dens=1.7)
AX = np.array((0, 75., 19.)); B0 = np.array((0, 1034., 281.)); TG = -uni(V(*p(*(B0 + AX))) - V(*p(*B0)))
def hexan(f0, f1, r0, r1, cor, dens=1.2):
    c0, c1_ = p(*(B0 + AX * f0)), p(*(B0 + AX * f1)); m.tubo('corpo', [(*(np.array(c0) * (1 - h) + np.array(c1_) * h), r * 1.12 * K, r * .92 * K) for h, r in ((0, r0), (.10, r1), (.90, r1), (1, r0))], cor, 6, (0, 1, 0), livre=True, dens=dens, tang=[tuple(TG)] * 4)
def aro_(t): t.cor(CR); t.cor(CRE, (t.v < .14) | (t.v > .86) | (t.n[..., 1] < -.3)); return t.img
hexan(-.02, .99, 12, 16.5, ambar)
for f in (0., .27, .54): hexan(f, f + .17, 17, 21, aro_)
def boca_(t): t.cor(CR); t.cor(CRE, t.v > .52); t.cor(FUNDO, t.v > .72); t.cor(AM, t.v > .90); return t.img
e = lambda f, r: (*p(*(B0 + AX * f)), r * 1.12 * K, r * .92 * K); m.tubo('corpo', [e(.81, 16), e(.83, 21), e(1., 21), e(1.02, 19), e(1.02, 16), e(.94, 14), e(.93, .5)], boca_, 6, (0, 1, 0), livre=True, dens=1.6, tampa=False, tang=[tuple(-TG)] * 7)
M.fio('corpo', SV([(0, 1104, 299), (0, 1118, 303), (0, 1128, 299), (0, 1134, 295)], 2), 2.4, ambar, False, 6)
Q = V(*p(0, 1139, 292)); m.tubo('corpo', [(*(Q + V(0, y * K, 0)), r * K, r * K) for y, r in ((-7.6, 9.6), (7.6, 9.6))], lambda t: (t.cor(AM), t.cor(LU, t.n[..., 1] > .6), t.cor(AME, t.n[..., 2] < -.3), t.img)[-1], 4, (.4, 0, 1), livre=True, tang=[(0, 1, 0)] * 2)
# ---- asas de vareta e favos
def asa(o, T, B, HX, r):
    T, B = (np.array([[np.interp(c, np.linspace(0, 1, len(L)), L[:, i]) for i in range(3)] for c in np.linspace(0, 1, 13)]) for L in (SV(T, 1), SV(B, 1)))
    def tela(t):
        a, Y = abs(t.x) / K, R.Y(t.y); t.cor(AS); t.cor(ASE, risco(a, Y, [(20, 262, .4), (HX[-1][0], HX[-1][1], .7)]))
        for w, h, s in HX: q = lambda k: hexb((a - w) * .95 + (Y - h) * .26, (Y - h) * .95 - (a - w) * .26, s * k); t.cor(FIO, q(1.)); t.cor(LU, q(.90))
        return t.img
    chapa(m, o, [[p(*(np.array(a) * (1 - r_) + np.array(b) * r_ + np.array((0, -4, 0)) * np.sin(np.pi * r_))) for a, b in zip(T, B)] for r_ in np.linspace(0, 1, 6)], 2.4 * K, tela, (-.4, .2, 1), True, 2.4)
    M.fio(o, T, np.linspace(r, r * .55, 13), creme, True, 7)
    for i in (3, 6): M.no(o, T[i], np.array(p(*T[i + 1])) - np.array(p(*T[i - 1])), r * 1.75, creme, True, 1)
asa('asa', [(16, 1008, 263), (40, 1038, 226), (80, 1086, 193), (118, 1134, 178), (153, 1178, 174)], [(18, 1016, 266), (45, 1055, 249), (78, 1092, 242), (122, 1142, 231), (153, 1178, 175)], ((116, 198, 18), (89, 219, 17.4)), 4.2)
asa('asab', [(16, 1012, 268), (42, 1042, 259), (66, 1080, 252), (92, 1112, 250), (119, 1141, 257)], [(18, 1018, 271), (46, 1050, 274), (66, 1080, 282), (88, 1108, 281), (119, 1141, 258)], ((80, 266, 13.4),), 3.6)
# ---- seis pernas de junta e casco
def unha(t): t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.2) | (abs(t.x - t.x.mean()) < .7 * K) & (t.n[..., 2] > .3)); return t.img
for o, (h, k, f) in LEG.items():
    h, k, f = map(np.array, (h, k, f)); M.fio(o, [tuple(h), tuple((h + k) / 2), tuple(k)], 7.4, escuro, True, 8); bola(o, k, 10.4, creme, True, 9); t_ = f - (0, 0, 14); M.fio(o, [tuple(k + (t_ - k) * q) for q in (.1, .5, 1.)], [7.6, 7.8, 8], escuro, True, 8)
    d = uni(V(*p(*t_)) - V(*p(*k))); b = V(*p(*(k + (t_ - k) * .80))); m.tubo(o, [(*(b + d * h_ * K), r * K, r * K) for h_, r in ((-4, 9), (-3, 11), (4, 11.6), (5, 10))], creme, 9, (0, 0, 1), True, tang=[tuple(d)] * 4)
    c = V(*p(f[0], f[1], 404)); m.tubo(o, [(*(c + V(0, y * K, 0)), w * K, w * 1.05 * K) for y, w in ((0, 16), (3, 16.6), (9, 14.4), (15, 10), (19, 5), (20, .5))], unha, 11, (0, 0, 1), True, 1.1, tampa=True, tang=[(0, 1, 0)] * 6)
# ---- cauda comprida e pipa
CD = SV([(0, 1116, 329), (0, 1134, 326), (0, 1149, 314), (0, 1158, 296), (0, 1163, 279), (0, 1175, 262), (0, 1192, 253), (0, 1212, 253), (0, 1227, 263), (0, 1233, 280), (0, 1229, 294), (0, 1220, 306)], 2); M.fio('cauda1', CD[:12], np.linspace(6.6, 5.4, 12), escuro, False, 8); M.fio('cauda2', CD[10:], 5.4, escuro, False, 8)
for o, i, r in (('cauda1', 1, 10), ('cauda1', 8, 8.6), ('cauda2', 12, 8.2), ('cauda2', 18, 8.2)): M.no(o, CD[i], np.array(p(*CD[i + 1])) - np.array(p(*CD[i - 1])), r, creme, False, 1)
U = np.array((-.72, .70, 0)); C = np.array((0, 1218, 343.))
def pano(t): t.cor(AM); t.cor(AME, (t.c > .5) & (t.h < .5)); return t.img
M.losango('cauda3', (0, 1218, 381), tuple(U), (0, 0, -1), 33, 76, .5, pano, 3.)
for e_, L in ((np.array((0, 0, 1.)), 38), (U, 32)):
    M.fio('cauda3', [tuple(C + e_ * L * s) for s in (-1, 0, 1)], 3.6, creme, False, 7)
    for s in (1, -1): bola('cauda3', C + e_ * s * L, 6.4, creme, False, 8)
bola('cauda3', C, 5.8, creme, False, 8); mj('cauda3', [(0, 1218, 384, 6), (0, 1218, 392, 4.4), (0, 1218, 404, 0)], garra, 1., False, 6)
# ---- movimento: zumbe e anda em ondas; no ataque estica as garras e fecha as pincas
w_ = lambda f, k: np.sin(2 * np.pi * (f * k))
def c_(x=0, y=0, z=0, h=0, a=0, g=0, l=0, n=0, d=0, **k): return {'corpo': (x, y, z), 'cabeca': (h, 0, 0), **par('asa', 0, 0, a), **par('asab', 0, 0, -a * .7), **par('garra', g, 0, 0), **par('mao', n, 0, 0), **par('presa', 0, 0, d), **{q + s: (-x + l * i, 0, -z) for q, i in (('pa', -1), ('pb', .1), ('pc', 1)) for s in ('_E', '_D')}, **k}
esp = lambda f: c_(1.2 * S(f), 0, 0, -2.6 * S(f, 1, -.1), 8 * w_(f, 6), 6 * S(f, 1, .2), 0, 6 * S(f, 1, .1), 4 + 4 * S(f, 2))
def anda(f): s, u = S(f), S(f, 1, .25); P = {}; [P.update({q + '_E': (16 * s * d, 0, 0), q + '_D': (-16 * s * d, 0, 0)}) for q, d in (('pa', 1), ('pb', -1), ('pc', 1))]; return {**c_(1.5, 0, 1.6 * u, 2 * S(f, 2), 12 * w_(f, 4), 8 * S(f, 2), 0, 6 * S(f, 2, .2), 4), **P}
def vit(f): h, g = pula(f); return c_(-9 * h + 4 * g, 0, 4 * S(f), -8 * h, 26 * w_(f, 8), -40 * h, 10 * h, -30 * h, 14 * h, salto=.16 * h)
Z = esp(0); arma = c_(-14, 0, 0, 8, 26, -48, 8, -46, 20, pos=(0, 0, -.10)); bate = c_(11, 0, 0, -8, -12, 22, -10, 26, -6, pos=(0, 0, .26))
at = cena((0, Z), (.26, arma), (.36, c_(-17, 0, 0, 10, 32, -56, 9, -52, 24, pos=(0, 0, -.13))), (.46, bate, 'bate'), (.54, c_(9, 0, 0, -5, 6, 16, -8, 18, 0, pos=(0, 0, .25))), (.62, c_(-6, 0, 0, 4, 22, -38, 2, -36, 20, pos=(0, 0, .20))), (.70, bate, 'bate'), (.86, c_(2, 0, 0, 0, 0, 6, 0, 0, 6, pos=(0, 0, .06))), (1, Z))
leva = c_(-9, 8, 5, -14, 24, -20, 6, -20, 16, pos=(0, 0, -.13)); da = cena((0, Z), (.14, leva, 'bate'), (.30, {**leva, 'cabeca': (-9, 6, 5)}), (.56, c_(5, -3, -2, 8, -8, 8, 0, 8, 2, pos=(0, 0, -.06))), (1, Z))
fim = {'corpo': (3, 4, 4), 'cabeca': (22, 0, 12), **par('asa', 14, 0, -40), **par('asab', 10, 0, -18), **par('garra', -34, 0, 10), **par('mao', -20, 0, 0), 'pa_E': (-46, 0, 44), 'pa_D': (-46, 0, -44), 'pb_E': (0, 0, 52), 'pb_D': (0, 0, -52), 'pc_E': (50, 0, 34), 'pc_D': (50, 0, -34), 'cauda1': (16, 0, 0), 'cauda3': (50, 0, 0), 'pos': (0, -.33, 0)}
qu = cena((0, Z), (.10, leva, 'bate'), (.26, c_(4, 0, -4, 6, -12, 8)), (.38, c_(-3, 0, 4, -4, 0, 0)), (.60, fim, 'cai'), (.68, {**fim, 'cabeca': (14, 0, 8)}, 'bate'), (.78, fim, 'cai'), (1, fim))
fecha(m, dict(espera=esp, andar=anda, ataque=at, dano=da, vitoria=vit, queda=qu), {'orelha': (4, 0, 3), 'cauda1': (3, 4, 0), 'cauda2': (3, 5, 0), 'cauda3': (5, 5, 0)}, {}, dict(espera=2.6, andar=1.0, ataque=1.4, dano=.9, vitoria=1.6, queda=2.0), {})
def pousa_couro(G, pinta, *a):      # o pousa le a grade da pele, que o couro nao guarda
    q = m.pecas[rv.peca(m, pinta)]; q['P'] = np.array(G, float); s = rv.pousa(m, pinta, *a); del q['P']; return s
rv.separa_forro(m); rv.margem(m); GIRO, RET, A, B = 42, 24, 13.4 * K, 6.8 * K; OC, NO = pousa_couro(GC, casco, 17 * K, float(R.p(0, 0, 243)[1]), 5 * K); print('olho', OC, NO); NO = uni(NO * V(.9, .5, 1.05)); OC = OC + NO * 1. * K
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '14b4a4', 'fdf0d4', '17121a', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('melicodiaJovem', OC, NO, KO, iris=[[64, 224, 200], [20, 182, 164], [10, 120, 116]], longe=5.); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, RET, .004)
CARAS = rv.caras(dict(abre=1.75, bravo=.6, pupila=.02, boca=0, sorriso=0), feliz=dict(arco=.8, bravo=0), animado=dict(abre=1.95, bravo=.2), bravo=dict(bravo=1.3), assustado=dict(abre=2., bravo=-.2), dormindo=dict(arco=.3))
for q in CARAS.values(): q['boca'] = 0; q['pupila'] = .02; q['sorriso'] = 0      # a arte nao tem pupila; no lugar da boca, as pincas mexem
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
