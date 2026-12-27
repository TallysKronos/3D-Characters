"""293 Etruslanca, adulto: homem-lobo de pelo creme e verde, armadura roxa de friso cobre (gola alta, ombreiras de ponta, peitoral em V, cinto, manoplas e grevas), saiote verde em pontas, tranca roxa com duas folhas e lanca de lamina em lua com uma vela triangular.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=769). A arte mostra o rugido: tem mandibula."""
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
def tranca(o, Q, r, cores, n):
    """Rabo de corda: um fio por dentro e gomos inclinados que alternam de lado."""
    P = np.array([p(*q) for q in Q]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; Tg = uni(np.gradient(P, axis=0)); h_ = s[-1] / n / K * .95; fio(m, o, [tuple(q) for q in P[::2]], r * .7 * K, cores[0], False, 6)
    for i in range(n):
        f = s[-1] * (i + .5) / n; c = np.array([np.interp(f, s, P[:, k]) for k in range(3)]); tg = uni(np.array([np.interp(f, s, Tg[:, k]) for k in range(3)])); e = 1 if i % 2 else -1; up = uni(np.cross(tg, V(1, 0, 0))); d = uni(tg + V(e * .55, 0, 0) + up * .25 * e); m.tubo(o, [(*(c + V(e * r * .33 * K, 0, 0) + d * h * h_ * K), q * r * K, q * r * K) for h, q in ((-1, 0), (-.55, .78), (0, 1), (.55, .78), (1, 0))], cores[i % 2], 7, (0, 1, 0), livre=True, tampa=False, tang=[tuple(d)] * 5)
def patao(osso, a, X0, X1, topo, w, cor, dedo, D=(-1, 0, 1)):
    """Pata grossa: calcanhar em X0, ponta em X1, dedos redondos de outra cor."""
    H = (0, 1, 0); L = X0 - X1; h = R.Y0 - topo; q = lambda a, f, y: p(a, X0 - L * f, R.Y0 - y); m.tubo(osso, [(*q(a, 0, h * .46), w * .68 * K, h * .44 * K), (*q(a, .24, h * .53), w * .93 * K, h * .53 * K), (*q(a, .54, h * .50), w * .96 * K, h * .50 * K), (*q(a, .76, h * .40), w * .85 * K, h * .38 * K)], cor, 12, H, True)
    for d in D: elip(m, osso, q(a + d * w * 1.28 / len(D) * 1.5, .74 - .04 * abs(d), h * .45), (w * 1.13 / len(D) * K, h * .45 * K, L * .27 * K), dedo, True, 10)
SV = lambda L, n=2: suave(np.array(L, float), n)
_RX, _OU, _VD, _CR = ('6e2c6c', '471b4c'), ('eaa766', 'b9743c'), ('2f9c58', '1d6c3e'), ('fdeacf', 'd9b796')
roxo, ouro, verd, creme = (dupla(*c) for c in (_RX, _OU, _VD, _CR)); RX, RXE, OU, OUE, VD, VDE, CR, CRE, TINTA, BOCA, GOELA, LING = map(c1, (*_RX, *_OU, *_VD, *_CR, '1c0f1c', '8c2c3a', '3c0e1a', 'e88490'))
R = Regua(.0054, 1040, 467); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Etruslanca', (1024, 1024), 15000, min_tri=300)
MD = (88, 1034, 288)
bipede(m, p(0, 1040, 268), p(0, 1040, 238), p(0, 1046, 146), p(54, 1044, 180), p(76, 1046, 231), p(88, 1036, 284), p(24, 1040, 280), p(47, 1042, 370), p(51, 1055, 432))
m.osso('ombro', 'tronco', p(40, 1046, 156), True); m.osso('saia', 'quadril', p(28, 1036, 262), True); m.osso('pano', 'quadril', p(0, 1010, 262)); m.osso('pano2', 'quadril', p(0, 1066, 262)); m.osso('cauda1', 'quadril', p(22, 1068, 248)); m.osso('cauda2', 'cauda1', p(100, 1130, 344)); m.osso('lanca', 'mao_E', p(*MD))
# ---- corpo
TR = [(318, 1042, 1038, 0), (304, 1060, 1020, 16), (284, 1066, 1014, 27), (262, 1066, 1010, 30), (242, 1062, 1010, 26), (224, 1064, 1006, 28), (204, 1074, 1000, 35), (184, 1080, 998, 43), (168, 1080, 1004, 42), (154, 1074, 1014, 30), (142, 1068, 1020, 21), (130, 1064, 1022, 16)]; fr, tr = rente_(TR, -1), rente_([(q[0], q[2], q[1], q[3]) for q in TR], 1)
def corpo_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1040; t.cor(VD); t.cor(VDE, (t.n[..., 1] < -.4) | (X > 1060) & (a < 14)); q = f & (a < np.interp(Y, (150, 180, 225, 262), (30, 30, 16, 12))) | (Y < 160); t.cor(CR, q); t.cor(CRE, q & f & ((a < .9) & (Y > 224) | (abs(Y - 242 + .5 * a) < 1) & (a < 12))); return t.img
tronco_(m, R, TR, (268, 240), corpo_, 1.5)
sk = lambda a, Y, h=2.: p(a, fr(a, Y, h), Y); st = lambda a, Y, h=2.: p(a, tr(a, Y, h), Y)
def friso_(t): t.cor(RX); t.cor(RXE, t.r > .58); q = (t.r > .74) | (t.r < .16) | (t.c < .05) | (t.c > .95); t.cor(OU, q); t.cor(OUE, q & (t.r > .92)); return t.img
def faixa(o, topo, base, larg, h, k=sk, n=15, z=1): A_ = np.linspace(-larg, larg, n); chapa(m, o, [[k(a, np.interp(abs(a), *topo) * (1 - r) + np.interp(abs(a), *base) * r, h + 1.6 * np.sin(np.pi * r)) for a in A_] for r in (0, .3, .65, 1)], 4 * K, friso_, (0, 0, z), False, 1.6)
for k, z in ((sk, 1), (st, -1)):
    faixa('tronco', ((0, 20, 34), (196, 186, 190)), ((0, 20, 34), (226, 208, 206)), 27, 3, k, z=z); faixa('tronco', ((0, 40), (184, 168)), ((0, 40), (206, 184)), 39, 5.4, k, z=z)
    faixa('quadril', ((0, 20, 40), (254, 246, 244)), ((0, 14, 22, 40), (294, 272, 264, 260)), 29, 5, k, z=z)
petala(m, p, K, 'quadril', [(27, 1036, 244, 15), (42, 1034, 258, 14), (57, 1036, 280, 0)], folha_(*_RX, *_OU, .20), (.8, .5, .1), True, 5, 4, 1.4)
# ---- saiote verde de barra cobre
def pano_(streak):
    def f(t):
        c, r = t.c, t.r; t.cor(VD); t.cor(VDE, c > .5); t.cor(CR, streak(c, r)); q = (c < .12) | (c > .88) | (r > .95); t.cor(OU, q); t.cor(OUE, q & (c > .5)); return t.img
    return f
estrela = pano_(lambda c, r: (abs(c - .5) < .025 + .16 * np.clip(1 - abs(r - .56) / .10, 0, 1) ** 2) & (r > .38) & (r < .86)); raio = pano_(lambda c, r: (c > .16 + .5 * r) & (c < .34 + .60 * r) & (r > .10) & (r < .86))
petala(m, p, K, 'pano', [(0, 1006, 270, 14), (0, 1000, 310, 20), (0, 996, 346, 23), (0, 996, 398, 0)], estrela, (0, 0, 1), False, 5, 6, 2.); petala(m, p, K, 'pano2', [(0, 1068, 264, 15), (0, 1082, 312, 21), (0, 1092, 342, 20), (0, 1098, 392, 0)], estrela, (0, 0, -1), False, 5, 6, 1.6)
for L, o in (([(25, 1012, 264, 15), (46, 1002, 306, 24), (68, 994, 346, 19), (87, 992, 388, 0)], (.5, .3, 1)), ([(33, 1034, 258, 14), (54, 1034, 294, 19), (72, 1034, 340, 0)], (1, .3, 0)), ([(28, 1060, 262, 16), (48, 1078, 306, 25), (66, 1096, 346, 19), (80, 1110, 389, 0)], (.6, .3, -1))): petala(m, p, K, 'saia', L, raio, o, True, 5, 7, 1.7)
# ---- pernas, joelheiras, grevas e patas
def per(t): Y = R.Y(t.y); v = volta(t, 40); t.cor(VD); t.cor(CR, (v > .35 + .02 * (Y - 330)) & (Y < 372) | (Y > 424)); t.cor(VDE, (volta(t, 230) > .4) & (Y < 424)); t.cor(CRE, (volta(t, 230) > .4) & (Y > 424)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((20, 1040, 268, 18, 26), (33, 1038, 296, 25, 30), (41, 1036, 326, 24, 28), (45, 1038, 350, 18, 21), (47, 1042, 372, 15, 17), (48, 1050, 398, 13, 15), (50, 1055, 420, 12, 14), (52, 1053, 440, 13, 16), (53, 1050, 450, 14, 17))], (370, 430), per, 1.5, 12)
def gre(t): r = t.r; t.cor(RX); t.cor(RXE, t.c > .62); q = (r < .10) | ((r > .26) & (r < .36)) | ((r > .60) & (r < .70)) | (r > .92); t.cor(OU, q); t.cor(OUE, q & (t.c > .62)); return t.img
cano(m, p, K, 'canela', (46, 1040, 362), (51, 1055, 430), ((-.04, 24, 16), (.16, 23, 8), (.24, 17, 0), (.52, 16, 0), (.60, 21, 12), (.74, 18, 4), (.80, 14.6, 0), (1., 14.6, 0)), (-150, 150), 4, gre, 15, 1.7)
patao('pe', 58, 1070, 996, 434, 27, creme, creme, (-1.5, -.5, .5, 1.5))
for d in (-1.5, -.5, .5, 1.5): a, X = 58 + d * 27 * .48, 999 + 2.4 * abs(d); m.tubo('pe', [(*p(a, X + 6, 450), 4.6 * K, 4.6 * K), (*p(a, X - 3, 451), 4.4 * K, 4.6 * K), (*p(a, X - 9, 456), 3 * K, 3.4 * K), (*p(a, X - 12, 466), 0, 0)], roxo, 7, (0, 1, 0), True, 1.2, tampa=False)
# ---- bracos, manoplas e maos
def bra(t): Y = R.Y(t.y); t.cor(VD); t.cor(CR, (Y > 208) | (Y > 196) & (volta(t, 60) > .2)); t.cor(CRE, (Y > 208) & (volta(t, 235) > .35)); t.cor(VDE, (Y < 208) & (volta(t, 235) > .35)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in ((48, 1044, 170, 14, 18), (60, 1044, 192, 16, 18), (69, 1044, 212, 14, 15), (76, 1046, 231, 12, 13), (82, 1042, 252, 13, 14), (86, 1038, 270, 10, 11), (88, 1036, 284, 9, 10), (88, 1035, 290, 9, 10))], (231, 280), bra, 1.5, 11)
def man(t): r = t.r; t.cor(RX); t.cor(RXE, t.c > .62); q = (r < .20) | (r > .80) | (abs(t.c - .5) < .025); t.cor(OU, q); t.cor(OUE, q & (t.c > .62)); return t.img
cano(m, p, K, 'antebraco', (75, 1046, 224), (88, 1036, 282), ((-.04, 18, 16), (.18, 18, 8), (.28, 15.4, 0), (.70, 13, 0), (.80, 14.6, 0), (1.0, 15, 0)), (-175, 175), 4, man, 15, 1.7)
punho_v(m, p(*MD), K, .86, 1, creme, creme); c = V(*p(-89, 1034, 296)); elip(m, 'mao_D', c, (13.6 * K, 15 * K, 13 * K), creme, False, 10)
for i in range(4): x = (i - 1.5) * 6.8; m.tubo('mao_D', [(*(c + V(x, 9 - abs(x) * .2, 6) * K), 4.2 * K, 4.2 * K), (*(c + V(x, 6, 14) * K), 4.6 * K, 4.6 * K), (*(c + V(x, -5, 16) * K), 4.6 * K, 4.6 * K), (*(c + V(x, -11, 9) * K), 4 * K, 4 * K)], creme, 7, (1, 0, 0), livre=True)
fio(m, 'mao_D', [c + V(*q) * K for q in ((13, 4, 4), (12, -4, 13), (3, -7, 18))], 4 * K, creme, False, 7)
# ---- gola alta e ombreiras de ponta
GG = np.linspace(0, 180, 17); Yt = lambda g: np.interp(g, (0, 24, 62, 90, 180), (170, 152, 126, 136, 138)); Yb = lambda g: np.interp(g, (0, 30, 90, 180), (186, 170, 160, 162))
def gol(t): t.cor(RX); t.cor(RXE, t.r > .72); q = (t.r < .22) | (t.r > .90); t.cor(OU, q); return t.img
G = [[p((38 * (1 - r) + 44 * r) * np.sin(np.radians(g)), 1046 - (40 * (1 - r) + 42 * r) * np.cos(np.radians(g)), Yt(g) * r + Yb(g) * (1 - r)) for g in GG] for r in (1, .66, .33, 0)]; chapa(m, 'tronco', G, 4 * K, gol, (.6, .2, .6), True, 1.7); forro(m, 'tronco', np.array(G), (.6, .2, .6), 5 * K, lambda t: t.cor(RXE).img)
def omb(t): r = t.r; t.cor(RX); t.cor(RXE, (r > .5) & (t.c > .5)); q = (t.beira < 6.4 * K) | (abs(r - .52 - .10 * abs(2 * t.c - 1)) < .035); t.cor(OU, q); t.cor(OUE, q & (r > .9)); return t.img
QO = [[(34, 1020, 158), (36, 1034, 146), (36, 1050, 143), (36, 1066, 146), (34, 1082, 158)], [(58, 1010, 158), (64, 1030, 143), (66, 1050, 139), (64, 1070, 143), (58, 1092, 158)], [(74, 1006, 178), (84, 1028, 163), (89, 1050, 158), (84, 1072, 163), (74, 1096, 178)], [(70, 1010, 197), (87, 1028, 188), (105, 1050, 218), (87, 1072, 188), (70, 1094, 197)]]
G = [[p(*q) for q in L] for L in QO]; chapa(m, 'ombro', G, 5 * K, omb, (.7, .7, .1), True, 2.2); forro(m, 'ombro', np.array(G), (.7, .7, .1), 6 * K, lambda t: t.cor(OUE).img)
for L, o in (([(42, 1010, 176, 13), (46, 1002, 192, 11), (43, 998, 212, 0)], (.2, 0, 1)), ([(50, 1082, 172, 13), (58, 1092, 192, 11), (60, 1094, 214, 0)], (.4, 0, -1))): petala(m, p, K, 'ombro', L, folha_(*_RX, *_OU, .20), o, True, 4, 3, 1.4)
# ---- tranca com folhas
tranca('cauda1', SV([(22, 1066, 246), (42, 1086, 244), (60, 1100, 262), (72, 1108, 294), (86, 1118, 326), (99, 1129, 342)], 3), 8, (roxo, roxo), 12); no_bola(m, 'cauda2', p(105, 1133, 345), 10 * K, *_OU, (0, 0, 1), False, .95)
for L in ([(109, 1136, 342, 3), (128, 1150, 330, 9), (152, 1168, 328, 9), (180, 1190, 348, .4)], [(109, 1136, 350, 3), (126, 1150, 358, 9), (146, 1166, 374, 10), (166, 1182, 400, .4)]): lamina(m, 'cauda2', [(*p(*q[:3]), q[3] * K) for q in SV(L)], 3 * K, lambda t: (t.cor(VD), t.cor(VDE, t.c > .5), t.cor(OU, (t.c < .12) | (t.c > .88)), t.img)[-1], (.2, .5, 1), 2 * K, False, 1.6)
# ---- lanca: o plano da lamina abre para a frente e um pouco para tras (aparece de frente, de lado e na 3/4 da arte)
CF, SF = np.cos(np.radians(35)), np.sin(np.radians(35)); q_ = lambda h, r=0.: (*p(MD[0], MD[1], MD[2] - h), r * K, r * K); l_ = lambda X, Y, w=0.: p(MD[0] + (X - 1131) * CF + w * SF, MD[1] + (X - 1131) * SF - w * CF, MD[2] - (237 - Y)); FN = (SF, 0, CF)
m.tubo('lanca', [q_(-206, 5), q_(96, 5)], ouro, 9, (0, 0, 1), livre=True, dens=.8)
for h in (-191, -166, -72 + 40, 38): m.tubo('lanca', [q_(h - 5, 5.6), q_(h - 4, 8), q_(h + 4, 8), q_(h + 5, 5.6)], ouro, 10, (0, 0, 1), livre=True)
m.tubo('lanca', [q_(-200, 6), q_(-203, 8.4), q_(-210, 8.4), q_(-216, 0)], ouro, 9, (0, 0, 1), livre=True, tampa=False)
for h, r in ((78, 10), (98, 12)): m.tubo('lanca', [q_(h - 7, r * .7), q_(h - 6, r), q_(h + 6, r), q_(h + 7, r * .7)], ouro, 10, (0, 0, 1), livre=True)
m.tubo('lanca', [q_(84, 7), q_(93, 7)], roxo, 9, (0, 0, 1), livre=True)
def pesc(t): t.cor(RX); t.cor(RXE, t.c > .5); t.cor(OU, (t.c < .16) | (t.c > .84)); return t.img
chapa(m, 'lanca', [[l_(x0 * (1 - c) + x1 * c, y0 * (1 - c) + y1 * c, 3.4 * np.sin(np.pi * c)) for c in (0, .25, .5, .75, 1)] for (x0, y0), (x1, y1) in (((1121, 136), (1141, 136)), ((1120, 122), (1139, 122)), ((1125, 110), (1146, 115)), ((1132, 97), (1159, 97)))], 6 * K, pesc, FN, False, 2.)
chapa(m, 'lanca', [[l_(x0 * (1 - c) + x1 * c, y0 * (1 - c) + y1 * c) for c in (0, .5, 1)] for (x0, y0), (x1, y1) in (((1121, 128), (1129, 106)), ((1114, 115), (1119, 107)), ((1106, 118), (1112, 104)))], 6 * K, ouro, FN, False, 1.6)
LA = (((1132, 98), (1159, 98)), ((1136, 86), (1155, 80)), ((1132, 73), (1156, 60)), ((1118, 66), (1160, 46)), ((1100, 77), (1166, 33)), ((1112, 57), (1170, 26)), ((1134, 35), (1174, 20)), ((1178, 14), (1178.6, 14)))
def lua(t): t.cor(CR); t.cor(CRE, t.c > .56); t.cor(RX, (t.c < .24) & (t.r < .44)); t.cor(OU, (t.c > .20) & (t.c < .27) & (t.r < .44)); return t.img
chapa(m, 'lanca', [[l_(x0 * (1 - c) + x1 * c, y0 * (1 - c) + y1 * c, 2.6 * np.sin(np.pi * c)) for c in (0, .25, .5, .75, 1)] for (x0, y0), (x1, y1) in LA], 6 * K, lua, FN, False, 2.)
def vel(t): t.cor(VD); t.cor(CR, abs(t.c - .30 - .25 * t.r) < .09); t.cor(VDE, t.c > .74); return t.img
chapa(m, 'lanca', [[l_(x0 * (1 - c) + x1 * c, y0 * (1 - c) + y1 * c, 5 * np.sin(np.pi * c) * r) for c in (0, .25, .5, .75, 1)] for r, ((x0, y0), (x1, y1)) in zip((0, .5, 1), (((1141, 146), (1141, 151)), ((1158, 120), (1161, 153)), ((1175, 95), (1182, 156))))], 2.4 * K, vel, FN, False, 1.8)
for L in ([(1138, 150), (1175, 90)], [(1138, 152), (1160, 151), (1183, 157)]): fio(m, 'lanca', [l_(*q) for q in SV([(*q, 0) for q in L])[:, :2]], 3 * K, ouro, False, 7)
fio(m, 'lanca', [l_(1175, 95), l_(1179, 126), l_(1182, 156)], 1.6 * K, ouro, False, 5); elip(m, 'lanca', l_(1176, 87), (4.6 * K, 6.6 * K, 4.6 * K), ouro, False, 8); m.tubo('lanca', [(*l_(1183, 152), 4 * K, 4 * K), (*l_(1184, 158), 4.4 * K, 4.4 * K), (*l_(1185, 170), 0, 0)], ouro, 7, (0, 0, 1), livre=True, tampa=False)
# ---- cabeca de lobo com mandibula
LB = y_(126.5); Kr = rv.Cranio([rv.massa((0, y_(114), z_(1046)), (22 * K, 22 * K, 23 * K, 26 * K, 29 * K)), rv.massa((0, y_(120), z_(1016)), (9.6 * K, 8 * K, 13.4 * K, 20 * K, 27 * K), 2.4)], y_(120), LB, z_(1018), ceu=3.4 * K, solda=6); OV, KO = [], 62 * K
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.55)); f = t.n[..., 1] > -.2; t.cor(VD, f & (X > 1012) & (X < 1052) & (a < 4.6 - .06 * (X - 1012)) & (Y < 112)); t.cor(VD, f & risco(X, Y, [(1016, 107, .5), (1026, 101, 3), (1038, 98, 3), (1052, 95, .5)]) & (a > 6)); t.cor(TINTA, f & (a > 5) & risco(X, Y, [(1019, 110, .5), (1026, 105.4, 1.5), (1034, 102, 1.5), (1042, 100.6, .4)])); olho_solto(t, OV, KO, 'c8204c', '1c0f1c')
    d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 1012)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1073, 1068, 1058, 1046, 1036, 1028, 1022, 1017, 1011, 1005, 1000, 997)], 3.6); m.pecas[-1]['P'][0] = p(0, 1075, 114); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 1026, 126))
def queixo(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.35); d = (t.u < .297) & (t.z < Kr.zl - 1.2 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 5 * K) & (R.X(t.z) < 1016)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (1019, 1015, 1010, 1005, 1000, 998)], 2.4, fundo=3 * K)
for o, a, X, Y0, Y1 in (('cabeca', 4.6, 1002, 124, 129.4), ('cabeca', 6.2, 1009, 124, 128), ('queixo', 4.4, 1002, 128.6, 123), ('queixo', 6, 1008, 128.6, 124.4)): m.tubo(o, [(*p(a, X, Y0), 1.4 * K, 1.4 * K), (*p(a, X - .4, Y1), 0, 0)], dupla('fff6ec', 'd8c4b4'), 6, par=True, tampa=False)
elip(m, 'cabeca', p(0, 997, 117), (4.6 * K, 3.4 * K, 3.6 * K), lambda t: t.cor(TINTA).img, False, 10)
mc = lambda q, f=creme, h=.5, o='cabeca': mecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in q], f, h, None, 6, 1.4, 1)
for q in ([(17, 1034, 116, 8), (30, 1040, 119, 7), (45, 1050, 122, 0)], [(17, 1032, 124, 8), (28, 1036, 131, 7), (39, 1044, 141, 0)], [(18, 1044, 106, 8), (26, 1052, 106, 6), (36, 1062, 106, 0)], [(11, 1026, 130, 8), (15, 1022, 142, 7), (15, 1020, 156, 0)], [(0, 1024, 130, 9), (0, 1016, 146, 8), (0, 1012, 168, 0)], [(16, 1052, 120, 11), (22, 1064, 130, 9), (26, 1074, 144, 0)], [(0, 1050, 95, 8), (0, 1064, 94, 7), (0, 1078, 97, 0)], [(8, 1056, 100, 9), (11, 1070, 104, 8), (12, 1086, 111, 0)], [(0, 1060, 108, 11), (0, 1078, 114, 9), (0, 1096, 128, 0)], [(12, 1060, 116, 11), (15, 1074, 128, 9), (15, 1086, 146, 0)], [(0, 1060, 126, 12), (0, 1074, 140, 9), (0, 1082, 158, 0)], [(6, 1038, 95, 5), (7, 1042, 86, 4), (3, 1048, 78, 0)]): mc(q)
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((1048, 122, 15, 16), (1046, 140, 18, 18), (1044, 158, 20, 20), (1044, 172, 16, 16))], creme, 10, livre=True, tampa=False)
def ore(t): t.cor(CR); t.cor(VD, (abs(t.c - .5) < .34 * (1.05 - t.r)) & (t.r > .08) | (t.r > .74)); return t.img
G = lamina(m, 'cabeca', [(*p(*q[:3]), q[3] * K) for q in SV([(12, 1038, 101, 7), (15, 1042, 88, 8.4), (14, 1047, 76, 5), (10, 1052, 60, .1)])], 1.8 * K, ore, (.4, 0, 1), -2 * K, True, 2.2); G2 = np.array(G, float); G2[1:-1, :, 2] -= 4 * K; chapa(m, 'cabeca', G2[:, ::-1], 2 * K, creme, (.2, 0, -1), True, 1.)
# ---- movimento: lanca em pe ao lado; o golpe varre em arco, da esquerda para a direita
cs, fs = repouso(m); LE = lambda b=0.: aponta(m, 'E', (.36, -.93, .02 + .02 * b), (.50, -.08 + .03 * b, .84)); firme = lambda b=0.: {**aponta(m, 'D', cs, (fs[0], fs[1], fs[2] + .04 * b)), **LE(b)}
def golpe_(Z, pn):
    Z = {**Z, **firme()}
    def pose(q, t, g, bx, lv, cE, fE, cD, fD): c = {**pes((.08, 0, .34 * q, 0), (.12, 0, -.36 * q, 14 * q)), 'baixa': bx, 'leva': lv, 'quadril': (0, t * .4, 0), 'tronco': (10 * q, t, 0), 'cabeca': (-8 * q, -t * 1.2, 0)}; return {**mira(m, mira(m, c, 'E', cE, fE), 'D', cD, fD), 'lanca': g}
    arma = pose(.7, 28, (84, 84, 0), .20, -.03, (.55, -.35, .60), (.25, .10, .95), (.35, -.50, .75), (-.55, -.05, .80)); meio = pose(1., 0, (86, 20, 0), .28, .05, (.30, -.30, .85), (-.05, .05, 1.), (.55, -.50, .55), (-.35, .05, .90)); bate = pose(1., -30, (86, -48, 0), .30, .08, (.10, -.30, .90), (-.35, .05, .92), (.80, -.45, .20), (.10, -.05, .95))
    return cena((0, Z), (.26, arma), (.36, {**arma, 'lanca': (84, 92, 0)}), (.44, meio), (.52, bate, 'bate'), (.68, {**bate, 'lanca': (86, -58, 0)}), (.84, {**Z, 'baixa': .10, 'lanca': (24, -10, 0)}), (1, Z))
ra = lambda f, a, b: float(np.clip((f - a) / b, 0, 1)); on = lambda f: np.sin(np.pi * f) ** .6 if 0 < f < 1 else 0.
anima_bipede(m, (cs, fs), 'pesado', 'joelho', passo=20, pesado=.3, cenas=dict(ataque=golpe_), troca=dict(espera=lambda f: firme(S(f)), andar=lambda f: {**LE(S(f, 2)), 'lanca': (10, 0, 0)}, dano=lambda f: {**LE(), 'lanca': (22 * on(f), 0, 0)}, vitoria=lambda f: {**aponta(m, 'E', (.75, .30, .20), (.45, .88, .10)), 'lanca': (0, 0, 8 * S(f))}, queda=lambda f: {**LE(), 'lanca': (74 * ra(f, .12, .22), 0, 0), 'cauda1': (30 * ra(f, .12, .25), 0, 0), 'pano2': (36 * ra(f, .12, .25), 0, 0)}), tempos=dict(ataque=1.5, espera=2.4), mexe={'saia': (2, 0, 2), 'pano': (3, 0, 0), 'pano2': (3, 0, 0), 'cauda1': (4, 0, 4), 'cauda2': (6, 0, 6)})
nivela(m, 'lanca'); saia_segue(m, ['pano'], ['saia'], ['pano2'], teto=45)
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 13.4 * K, y_(109), 4 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .3, 1))
MED = rv.medidas('etruslanca', OV[0], OV[1], KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(9 * K, 4), fim=round(z_(1016), 4), k=.08, teto=round(LB + 3.4 * K, 4), pintada=0), iris=[[246, 110, 150], [206, 34, 82], [122, 12, 46]], longe=5.); MED['olho'] = plano(OV, 20)
CARAS = rv.caras(dict(abre=.95, bravo=1.35, pupila=.55, boca=0, sorriso=0), feliz=dict(boca=.3, bravo=.2), animado=dict(abre=1.3, boca=.6, bravo=.4), bravo=dict(boca=1., bravo=1.7), assustado=dict(abre=1.6, bravo=0, boca=.4), dormindo=dict(boca=0, arco=.3))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2))
