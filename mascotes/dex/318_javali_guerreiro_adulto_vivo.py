"""318 Javali guerreiro, adulto: homem-javali enorme de pele terracota, crina listrada para tras, mascara petroleo, presas viradas para cima, ombreiras, bracadeiras com esporao, varetas creme em X presas por um no de corda amarela, cinto de corda com dois losangos, saiote em placas, caneleiras e cascos fendidos. A ficha mostra o rugido: a boca abre.
Medidas lidas na ficha com regua (frente com centro em X=779). O perfil da ficha olha para a direita: aqui o X dele foi espelhado (2130 - X)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from chas_vivo import tronco_, cranio
from dragao_pipa import rente_
from corpos import *
from anima import cena, S
from vivo import *
from voo import molde, poli
from lynx import saia_segue
from potro import mecha, perna
from general_vivo import borda, gola, grade
from guerreiro_vivo import cano
from lobo_vivo import folha_, petala, volta, meia
from alado_vivo import punho_v
import rosto_vivo as rv
from canino_vivo import olho_solto, plano
from corpos import dois      # o vivo tem outra funcao com este nome
def fio(m, o, L, r, cor, par=True, n=8, fecha_=False):
    """Cordao sem torcao: a frente do anel e a normal do plano da curva."""
    P = np.array([tuple(q) for q in L], float); T = np.gradient(P, axis=0)
    if fecha_: T[0] = T[-1] = P[1] - P[-2]
    T = uni(T); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]; r = np.broadcast_to(r, len(P)); m.tubo(o, [(*q, w, w) for q, w in zip(P, r)], cor, n, tuple(f), par, .8, livre=not par, tang=T, corte=C, tampa=not fecha_)
def anel_(o, a, b, r, cor, n=10, w=2.2, par=True): a, b = V(*p(*a)), V(*p(*b)); e = uni(b - a); m.tubo(o, [(*(a + e * h * K), q * K, q * K) for h, q in ((-w, r - 1.4), (-w * .5, r), (w * .5, r), (w, r - 1.4))], cor, n, (1, 0, 0) if abs(e[0]) < .7 else (0, 1, 0), par, tang=[tuple(e)] * 4, livre=not par)
def risco(u, v, L):
    """Traco de largura variavel: L = (u, v, meia largura)."""
    q = np.zeros(u.shape, bool)
    for (a, b, w), (c, d, z) in zip(L, L[1:]): s = np.clip(((u - a) * (c - a) + (v - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2 + 1e-9), 0, 1); q |= np.hypot(u - a - s * (c - a), v - b - s * (d - b)) < w + s * (z - w)
    return q
SV = lambda L, n=2: suave(np.array(L, float), n)
_PE, _VM, _TE, _CR, _AM, _FO = ('b04a34', '7e2e22'), ('e64a32', 'b23222'), ('14586e', '0c3c4e'), ('fde8c6', 'd6b48c'), ('f8c020', 'bc860e'), ('74342c', '4e201c')
pele_, verm, teal, creme, amar, foc = (dupla(*c) for c in (_PE, _VM, _TE, _CR, _AM, _FO)); PE, PEE, VM, VME, TE, TEE, CR, CRE, AM, AME, FO, FOE, TINTA, BOCA, GOELA, LING, TEL = map(c1, (*_PE, *_VM, *_TE, *_CR, *_AM, *_FO, '200c10', '8c2430', '3c0e1a', 'e88080', '4f93a8'))
def no_amarelo(o, c, olha, k, par=False):
    """No de corda: botao e cinco alcas."""
    c, w = V(*c), uni(V(*olha)); u = uni(np.cross(V(0, 1, 0), w)); v = np.cross(w, u); elip(m, o, tuple(c), (8 * k * K, 8 * k * K, 5 * k * K), dupla('d89c10', '94680c'), par, 8)
    for g0 in range(5): e = np.radians(72 * g0 + 18); fio(m, o, [c + (u * (8 * np.cos(e) + 5.6 * np.cos(g)) + v * (8 * np.sin(e) + 5.6 * np.sin(g)) + w * 3.4) * k * K for g in np.linspace(0, 2 * np.pi, 10)], 3.1 * k * K, amar, par, 5, True)
def casco_(o, a, Xt, Xf, Y0_, Y1, w):
    """Casco fendido: dois dedos creme de sola reta, estreitos em cima e abertos no chao."""
    L, H = Xt - Xf, Y1 - Y0_
    for d in (-1, 1): m.tubo(o, [(*p(a + d * w * (.40 + .10 * f), Xt - L * (.42 + .08 * f), Y0_ + H * f), w * .50 * s * K, L * .5 * s * K) for f, s in ((.02, .45), (.10, .66), (.34, .84), (.70, .96), (.97, 1), (1, .97))], creme, 12, (0, 0, 1), True, 1.6)
def losango_(o, c, w, h, par, olha=(0, 0, 1), e=5):
    """Losango pendurado: miolo vermelho com beira petroleo."""
    def f(t): g = np.interp(t.r, (0, .25, .46, .72, 1), (0, .56, 1, .54, 0)); q = (1 - 2 * abs(t.c - .5)) * g < .30; t.cor(VM); t.cor(VME, t.c > .5); t.cor(TE, q); t.cor(TEE, q & (t.c > .5)); return t.img
    lamina(m, o, [(*p(c[0], c[1], c[2] + h * f), max(.4, w * g) * K) for f, g in ((0, 0), (.25, .56), (.46, 1), (.72, .54), (1, 0))], e * K, f, olha, 0, par, 1.8)
def crina(q, par=None, ach=.62, n=8, corte=.40): mecha(m, 'crina', R, [(a * K, X, Y, r) for a, X, Y, r in q], lambda t: (t.cor(CR), t.cor(PE, .8 * t.n[..., 1] + .6 * t.n[..., 2] < corte), t.cor(PEE, .8 * t.n[..., 1] + .6 * t.n[..., 2] < -.45), t.img)[-1], ach, par, n, 1.5, 2)
R = Regua(.0054, 1066, 493); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Javali guerreiro', (1024, 1024), 15000, min_tri=300)
bipede(m, p(0, 1056, 292), p(0, 1054, 258), p(0, 1048, 156), p(82, 1070, 182), p(112, 1072, 240), p(122, 1050, 297), p(34, 1058, 306), p(66, 1062, 384), p(77, 1078, 456))
m.osso('crina', 'cabeca', p(0, 1050, 116)); m.osso('ombro', 'tronco', p(60, 1070, 160), True); m.osso('saia', 'quadril', p(34, 1050, 288), True); m.osso('pano', 'quadril', p(0, 1006, 288)); m.osso('pano2', 'quadril', p(0, 1100, 288)); m.osso('cauda1', 'quadril', p(42, 1000, 278)); m.osso('cauda2', 'cauda1', p(100, 988, 344))
# ---- corpo: peito vermelho e abdome petroleo, separados pelas varetas
TR = [(332, 1066, 1044, 0), (318, 1090, 1022, 32), (298, 1099, 1010, 52), (274, 1098, 1008, 55), (252, 1099, 1003, 57), (228, 1107, 994, 68), (204, 1113, 990, 76), (184, 1115, 997, 76), (168, 1113, 1008, 62), (154, 1108, 1018, 43), (140, 1098, 1022, 33), (128, 1090, 1026, 28)]; fr, tr = rente_(TR, -1), rente_([(q[0], q[2], q[1], q[3]) for q in TR], 1)
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1052; t.cor(PE); t.cor(PEE, (t.n[..., 1] < -.4) | ~f & (a < 1.3) & (Y > 170)); ab = (Y > 206 + .84 * a) | (Y > 240); t.cor(TE, ab); t.cor(TEE, ab & f & ((a < 1.) | (abs(Y - 238) < 1.1) & (a < 26) | (abs(Y - 254) < 1.1) & (a < 26) | (abs(a - 27) < 1.)))
    q = f & ~ab & (Y > 206 - .72 * a) & (a < 66); t.cor(VM, q); t.cor(VME, q & (Y > 214 + .16 * a) & (a > 10)); t.cor(PEE, f & (Y < 172) & (abs(a - .55 * (Y - 140)) < 1.2)); return t.img
tronco_(m, R, TR, (292, 262), corpo_, 1.5)
sk, st = (lambda a, Y, h=3.: p(a, fr(a, Y, h), Y)), (lambda a, Y, h=3.: p(a, tr(a, Y, h), Y))
for f in (sk, st):
    for L in ([(5, 203), (22, 190), (40, 177), (54, 167)], [(5, 209), (20, 222), (36, 235), (50, 247)]): fio(m, 'tronco', [f(*q) for q in SV(L)], 4.4 * K, creme, True, 7)
    for q in ((53, 168), (49, 246)): elip(m, 'tronco', f(*q), (7 * K,) * 3, creme, True, 8)
no_amarelo('tronco', sk(0, 206, 5), (0, 0, 1), 1.15); no_bola(m, 'tronco', V(*st(0, 206, 5)), 9 * K, *_CR, (0, 0, -1), False, .7)
# ---- cinto de corda, no e os dois losangos
for Y in (270, 282): fio(m, 'quadril', [p(58.5 * np.sin(g), 1053 - 50 * np.cos(g), Y + 2 * np.cos(g)) for g in np.linspace(0, 2 * np.pi, 25)], 5.6 * K, amar, False, 7, True)
no_amarelo('quadril', p(42, 1012, 277), (.55, 0, .85), 1.05)
for L, b in (([(44, 1008, 284), (62, 996, 302), (82, 988, 324), (98, 986, 348), (106, 988, 368)], 106), ([(48, 1010, 280), (72, 996, 296), (98, 986, 318), (118, 982, 344), (128, 984, 366)], 128)):
    Q = SV(L); k = 6; fio(m, 'cauda1', [p(*q) for q in Q[:k + 1]], 3.4 * K, amar, False, 6); fio(m, 'cauda2', [p(*q) for q in Q[k:]], 3.4 * K, amar, False, 6); c = Q[-1]; elip(m, 'cauda2', p(c[0], c[1], c[2] + 4), (6.4 * K,) * 3, amar, False, 8); losango_('cauda2', (c[0] + 1, c[1], c[2] + 8), 13, 66, False, (0, 0, 1), 6)
# ---- saiote em placas
fT, fV = folha_(*_TE, *_CR, .13), folha_(*_VM, *_CR, .15)
petala(m, p, K, 'pano', [(0, 1002, 286, 21), (0, 997, 320, 24), (0, 996, 356, 27), (0, 1000, 382, 27), (0, 1003, 409, 0)], fV, (0, 0, 1), False, 5, 5, 1.5); petala(m, p, K, 'pano2', [(0, 1101, 286, 21), (0, 1107, 320, 24), (0, 1110, 356, 27), (0, 1110, 382, 27), (0, 1108, 407, 0)], fV, (0, 0, -1), False, 5, 5, 1.5)
def pla(t): t.cor(TE); t.cor(TEE, t.c > .62); q = t.beira < 5 * K; t.cor(CR, q); t.cor(CRE, q & (t.c > .7)); return t.img
SA = [[(24, 1003, 288), (44, 1014, 287), (58, 1038, 287)], [(34, 994, 312), (60, 1006, 312), (76, 1034, 312)], [(44, 990, 336), (72, 1002, 336), (92, 1032, 334)], [(48, 991, 338), (82, 1004, 350), (99, 1030, 358)]]; SB = [[(58, 1044, 287), (50, 1080, 287), (24, 1102, 288)], [(74, 1046, 312), (66, 1090, 312), (32, 1112, 312)], [(84, 1050, 334), (78, 1102, 336), (40, 1120, 336)], [(80, 1056, 337), (82, 1120, 356), (44, 1124, 342)]]
for G, o in ((SA, (.6, .1, .8)), (SB, (.7, .1, -.7))): chapa(m, 'saia', [[p(*q) for q in SV(l, 2)] for l in G], 5 * K, pla, o, True, 1.6)
# ---- pernas musculosas, caneleiras e cascos
def per(t): Y = R.Y(t.y); t.cor(PE); t.cor(PEE, (volta(t, 225) > .45) | (abs(Y - 372 - 10 * volta(t, 30)) < 1.) & (volta(t, 0) > .3)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((30, 1058, 296, 26, 38), (48, 1057, 320, 33, 43), (60, 1056, 344, 35, 42), (66, 1058, 366, 31, 37), (67, 1063, 386, 25, 31), (69, 1072, 406, 24, 28), (73, 1078, 430, 21, 24), (76, 1080, 450, 18, 20), (79, 1078, 464, 20, 24), (81, 1074, 474, 21, 26))], (386, 454), per, 1.4, 14)
def can(t): c = abs(t.c - .5); t.cor(TE); t.cor(TEE, t.c > .74); t.cor(VM, c < .20); t.cor(VME, (c < .20) & (t.c > .56)); q = (t.r < .15) | (abs(c - .21) < .012); t.cor(CR, q); t.cor(TE, t.r > .88); return t.img
cano(m, p, K, 'canela', (68, 1068, 398), (77, 1080, 458), ((-.02, 31, 14), (.14, 31, 8), (.45, 27.5, 0), (.80, 22.5, 0), (.92, 24.5, 0), (1.03, 24.5, 0)), (-165, 165), 4, can, 17, 1.6)
elip(m, 'pe', p(82, 1078, 474), (24 * K, 17 * K, 28 * K), pele_, True, 10); casco_('pe', 84, 1078, 1018, 458, 493, 29)
# ---- bracos, bracadeiras com esporao e punhos
def bra(t): t.cor(PE); t.cor(PEE, (volta(t, 235) > .4) | (abs(R.Y(t.y) - 226 - 9 * volta(t, 60)) < 1.1) & (volta(t, 40) > .2)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((72, 1070, 168, 20, 26), (90, 1072, 188, 26, 31), (103, 1074, 210, 28, 32), (109, 1074, 230, 25, 28), (114, 1070, 250, 24, 26), (119, 1060, 272, 20, 21), (122, 1051, 292, 15.5, 16), (123, 1047, 302, 15, 16))], (238, 295), bra, 1.4, 13)
def bcd(t): c = abs(t.c - .56); t.cor(TE); t.cor(TEE, t.c > .80); t.cor(VM, c < .15); t.cor(VME, (c < .15) & (t.r > .55)); q = (t.r < .13) | (t.r > .88) | (abs(c - .16) < .012); t.cor(CR, q); return t.img
cano(m, p, K, 'antebraco', (111, 1072, 238), (122, 1050, 297), ((-.10, 34, 15), (.10, 34.5, 8), (.45, 31, 0), (.80, 24.5, 0), (.98, 22.5, 0)), (-170, 170), 4, bcd, 17, 1.6)
mecha(m, 'antebraco', R, [(144 * K, 1066, 274, 13), (152 * K, 1064, 266, 11), (161 * K, 1064, 256, 6), (166 * K, 1066, 244, 0)], creme, .8, True, 8, 1.4, 2)
c = V(*p(123, 1043, 315)); elip(m, 'mao', c, (18.5 * K, 18 * K, 17 * K), pele_, True, 11)
for i in range(4): x = (i - 1.5) * 9; m.tubo('mao', [(*(c + V(x, 11 - abs(x) * .2, 6) * K), 5.4 * K, 5.4 * K), (*(c + V(x, 8, 18) * K), 6 * K, 6 * K), (*(c + V(x, -6, 20) * K), 6 * K, 6 * K), (*(c + V(x, -15, 10) * K), 5 * K, 5 * K)], pele_, 7, (1, 0, 0), True)
fio(m, 'mao', [c + V(*q) * K for q in ((-17, 5, 4), (-15, -4, 17), (-3, -8, 25))], 5.4 * K, pele_, True, 7)
# ---- ombreiras: petroleo na direita, vermelha na esquerda, como na arte colorida
QO = [[(54, 1026, 160), (57, 1048, 145), (57, 1072, 139), (57, 1096, 145), (54, 1118, 160)], [(76, 1018, 174), (87, 1044, 154), (91, 1072, 147), (87, 1100, 154), (76, 1126, 174)], [(84, 1016, 190), (108, 1040, 172), (118, 1072, 166), (108, 1104, 172), (84, 1130, 190)], [(82, 1018, 201), (116, 1042, 194), (144, 1072, 206), (116, 1102, 194), (82, 1128, 201)]]
for s, o, c_, e_ in ((1, 'ombro_E', VM, VME), (-1, 'ombro_D', TE, TEE)):
    def omb(t, c_=c_, e_=e_, s=s): t.cor(c_); t.cor(e_, t.r > .62); q = (t.beira < 6 * K); t.cor(CR, q); t.cor(CRE, q & (t.r > .94)); s > 0 and (t.cor(CR, abs(t.r - .55) < .045), t.cor(CR, abs(t.r - .30) < .035)); return t.img
    G = [[p(s * q[0], q[1], q[2]) for q in SV(l, 2)] for l in QO]; chapa(m, o, G, 5 * K, omb, (.7 * s, .7, 0), False, 1.6); forro(m, o, np.array(G), (.7 * s, .7, 0), 6 * K, lambda t: t.cor(PEE).img, False)
# ---- cabeca com mandibula
LB = y_(162.5); Kr = rv.Cranio([rv.massa((0, y_(137), z_(1032)), (34 * K, 30 * K, 34 * K, 29 * K, 34 * K), 2.2), rv.massa((0, y_(151), z_(1002)), (18 * K, 12 * K, 20 * K, 23 * K, 30 * K), 2.4)], y_(151), LB, z_(1010), ceu=3.4 * K, solda=6)
MASC = [(0, 131), (6, 127), (18, 121), (36, 112), (44, 124), (40, 146), (30, 150), (26, 142), (10, 142), (3, 137)]
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(PE); t.cor(PEE, t.n[..., 1] < -.5); f = X < 1040; t.cor(TE, f & poli(a, Y, MASC)); t.cor(TEL, f & risco(a, Y, [(2, 129.5, .8), (14, 125.5, 2.2), (32, 116, .8)])); t.cor(TINTA, f & risco(a, Y, [(4, 134.5, .7), (13, 130.5, 1.7), (24, 126.5, .5)])); t.cor(CR, (X < 1018) & (Y > 157)); t.cor(FO, (X < 987) & (Y < 158)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 1000)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1064, 1059, 1050, 1040, 1030, 1020, 1012, 1005, 998, 991, 985, 981)], 3.4); m.pecas[-1]['P'][0] = p(0, 1066, 138); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 1014, 162))
def queixo(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.35); d = (t.u < .297) & (t.z < Kr.zl - 1.4 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 8 * K) & (R.X(t.z) < 1002)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (1010, 1005, 999, 993, 987, 982)], 2.2, fundo=3.6 * K)
def foci(t): t.cor(FO); t.cor(FOE, t.n[..., 1] < -.35); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((988, 149, 13.6, 9.6), (983, 149, 15, 11), (978, 149.6, 14.4, 10.4), (976, 150, 12, 8.4))], foci, 14, (0, 1, 0), livre=True, dens=2.4); elip(m, 'cabeca', p(5.6, 976, 149.6), (3 * K, 4 * K, 2 * K), lambda t: t.cor(TINTA).img, True, 8)
mc = lambda q, f, h=.6, o='cabeca': mecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, True, 8, 1.6, 2)
mecha(m, 'cabeca', R, [(a * K, X, Y, r) for a, X, Y, r in ((12, 1002, 164, 4.4), (22, 994, 167, 6.4), (30, 988, 161, 6), (32, 985, 150, 4.2), (27, 984, 139, 0))], creme, .95, True, 9, 1.6, 3)
for q, f in (([(28, 1024, 132, 9), (38, 1034, 130, 7), (50, 1046, 127, 0)], teal), ([(29, 1022, 144, 9), (38, 1032, 145, 7), (47, 1042, 148, 0)], teal), ([(26, 1022, 154, 8), (33, 1030, 158, 6), (38, 1036, 168, 0)], teal), ([(22, 1040, 156, 9), (28, 1050, 162, 7), (32, 1056, 174, 0)], pele_)): mc(q, f, .5)
lamina(m, 'cabeca', [(*p(a, X, Y), w * K) for a, X, Y, w in ((24, 1032, 120, 7), (32, 1036, 112, 9), (40, 1040, 105, 6), (47, 1044, 96, .4))], 4 * K, lambda t: (t.cor(PE), t.cor(PEE, abs(t.c - .5) < .24), t.img)[-1], (.35, 0, 1), -3 * K, True, 1.8)
for q in ([(0, 1016, 114, 9), (0, 1026, 92, 14), (0, 1046, 72, 12), (0, 1082, 60, 0)], [(0, 1032, 108, 11), (0, 1054, 88, 15), (0, 1080, 77, 11), (0, 1114, 76, 0)], [(0, 1044, 118, 12), (0, 1072, 102, 15), (0, 1100, 96, 11), (0, 1134, 101, 0)], [(0, 1052, 132, 13), (0, 1084, 122, 15), (0, 1112, 120, 11), (0, 1142, 130, 0)], [(0, 1056, 148, 13), (0, 1092, 142, 15), (0, 1118, 150, 11), (0, 1144, 172, 0)]): crina(q, False)
for q in ([(12, 1026, 112, 9), (20, 1040, 94, 12), (30, 1066, 80, 0)], [(16, 1040, 120, 10), (28, 1062, 106, 12), (42, 1096, 100, 0)], [(17, 1050, 136, 10), (32, 1078, 128, 12), (46, 1112, 132, 0)]): crina(q, True)
# ---- movimento: apara com a guarda alta e devolve o peso num soco
cs, fs = repouso(m); abre = lambda f=0: dois(m, (cs[0] + .06, cs[1], cs[2]), (fs[0] + .04, fs[1], fs[2] + .10 + .05 * f))
anima_bipede(m, (cs, fs), 'pesado', 'joelho', passo=20, pesado=.6, troca=dict(queda=lambda f: {'cauda1': (48 * float(np.clip((f - .15) / .3, 0, 1)), 0, 0)}), tempos=dict(espera=2.8, ataque=1.35), mexe={'saia': (2, 0, 2), 'pano': (3, 0, 0), 'pano2': (3, 0, 0), 'crina': (1.5, 0, 1), 'cauda1': (4, 0, 4), 'cauda2': (6, 0, 6), 'ombro': (1, 0, 2)})
saia_segue(m, ['pano'], ['saia'], ['pano2'], teto=60)
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 18, 9.8 * K, 6.2 * K; OC, NO = rv.pousa(m, cara, 14 * K, y_(136), 4 * K); print('olho', OC, NO); NO = uni(NO * V(.62, .3, 1)); OC = OC + NO * 1.6 * K
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, 'ffc020', '14586e', '200c10', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('javaliGuerreiro', OC, NO, KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(13 * K, 4), fim=round(z_(1004), 4), k=.10, teto=round(LB + 3.4 * K, 4), pintada=0), iris=[[255, 226, 100], [255, 188, 24], [190, 104, 10]], longe=5.4); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 16, .004)
CARAS = rv.caras(dict(abre=1.5, bravo=.7, pupila=.5, boca=0, sorriso=0), feliz=dict(boca=.3, bravo=.2, arco=.8), animado=dict(abre=1.4, boca=.7, bravo=.5), bravo=dict(boca=1., bravo=1.7), assustado=dict(abre=1.8, bravo=0, boca=.5, pupila=.3), dormindo=dict(boca=0, arco=.3))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
