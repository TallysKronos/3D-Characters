"""312 Hipolanterna, adulto: cavalo-marinho de abobora, corpo de lanterna de pano com janela amarela em losango, mao direita que puxa o pano por um cordao, laco de morcego no pescoco, asas de vareta roxas com beira creme, focinho em tubo, talo em dois caracois e cauda enrolada com duas folhas penduradas. Boca e so o furo do focinho.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=720). Talo e cauda vao na diagonal: a ficha os mostra de lado na frente e no perfil."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from feras import *
from cenas import *
from vivo import *
from canino_vivo import corpo, perna, olho_solto, plano, mecha
from voo import poli, molde
import rosto_vivo as rv
from voo import anima_voa, molde, poli, cobra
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
_LA, _RX, _CR, _OU, _OL, _AM = ('f8651a', 'b8400e'), ('5a2244', '3a142e'), ('fdeccb', 'd8b98c'), ('f6b860', 'bc7c34'), ('84662a', '564018'), ('ffc81e', 'd8960c')
lar, roxo, creme, cana_, oliva, ambar = (dupla(*c) for c in (_LA, _RX, _CR, _OU, _OL, _AM)); LA_, LAE, RX, RXE, CR, CRE, OU, OUE, OL, OLE, AM, AME, TINTA = map(c1, (*_LA, *_RX, *_CR, *_OU, *_OL, *_AM, '1c0a14'))
R = Regua(.0040, 1008, 552); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Hipolanterna', (1024, 1024), 15000, min_tri=300)
m.osso('corpo', None, p(0, 1008, 282)); m.osso('cabeca', 'corpo', p(0, 1012, 192)); m.osso('broto', 'cabeca', p(0, 1024, 48)); m.osso('asa', 'corpo', p(22, 1026, 200), True); m.osso('laco', 'corpo', p(6, 990, 198), True)
m.osso('bracoa', 'corpo', p(-40, 992, 222)); m.osso('maoa', 'bracoa', p(-98, 950, 262)); m.osso('bracob', 'corpo', p(40, 1014, 218)); m.osso('maob', 'bracob', p(92, 1046, 272))
# ---- lanterna de pano. Linhas: Y, meia largura, X da frente, X de tras
LT = SV([(203, 12, 984, 1022), (214, 30, 976, 1034), (232, 50, 966, 1048), (256, 64, 958, 1058), (284, 69, 956, 1061), (310, 62, 960, 1052), (332, 45, 967, 1034), (350, 29, 974, 1016), (362, 23, 978, 1010)], 2)
def S_(g, Y, h=0.): w, a, b = (np.interp(Y, LT[:, 0], LT[:, i]) for i in (1, 2, 3)); g = np.radians(g); return p((w + h) * np.sin(g), (a + b) / 2 - ((b - a) / 2 + h) * np.cos(g), Y)
def casca(t): Y = R.Y(t.y); a = abs(t.x) / K; w = np.interp(Y, LT[:, 0], LT[:, 1]); s = a / np.maximum(w, 1); f = t.n[..., 2] > 0; t.cor(LA_); g = np.arcsin(np.clip(s, 0, 1)); t.cor(LAE, (abs((g / (np.pi / 2) * 4 + .5) % 1 - .5) < .035 + .05 * (Y > 320)) & (g > .5)); t.cor(LAE, f & (a < 47 * np.clip(1 - abs(Y - 285) / 72, 0, 1) ** .7)); t.cor(LAE, ~f & (a < 1.2)); return t.img
molde(m, 'corpo', [[S_(g, Y) if 0 < g < 180 else (0, *S_(g, Y)[1:]) for g in np.linspace(0, 180, 19)] for Y in LT[:, 0]], casca, 2.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
JN = SV([(214, .5), (230, 13), (245, 24), (268, 33), (290, 35), (314, 28), (335, 15), (350, .5)], 1); lat = lambda Y, w: np.degrees(np.arcsin(min(.95, w / np.interp(Y, LT[:, 0], LT[:, 1]))))
def jan(t): Y = R.Y(t.y); h = t.x / K; t.cor(AM); t.cor(AME, abs((Y + .72 * h) % 24 - 12) < .8); t.cor(AME, t.beira < 3 * K); return t.img
chapa(m, 'corpo', [[S_(lat(Y, w * abs(s)) * np.sign(s), Y, 3) for s in (-1, -.6, -.2, .2, .6, 1)] for Y, w in JN], 3 * K, jan, (0, 0, 1), False, 2.4)
fio(m, 'corpo', [S_(lat(Y, w), Y, 4.4) for Y, w in JN], 2.7 * K, cana_, True, 6)
for Y, w, r in ((245, 24, 4.6), (290, 35, 4.6), (335, 15, 4.6)): elip(m, 'corpo', S_(lat(Y, w), Y, 4.6), (r * K,) * 3, cana_, True, 7)
fio(m, 'corpo', [S_(0, 350, 4), S_(0, 356, 4), S_(0, 362, 3)], 2.6 * K, cana_, False, 6); fio(m, 'corpo', [S_(0, 204, 4), S_(0, 210, 5), S_(0, 216, 5)], 3 * K, cana_, False, 6); elip(m, 'corpo', S_(0, 350, 4), (5 * K,) * 3, cana_, False, 7)
fio(m, 'corpo', [p(24.5 * np.sin(g), 994 - 17.5 * np.cos(g), 361) for g in np.linspace(0, 2 * np.pi, 21)], 3.6 * K, cana_, False, 7, True)
# ---- pescoco com aros e cabeca de abobora
PE = SV([(212, 996, 26, 24), (196, 1004, 29, 23), (180, 1012, 25, 20), (160, 1020, 19.5, 17), (138, 1028, 17.5, 16.5), (116, 1034, 18, 18), (98, 1036, 20, 20), (84, 1034, 20, 20)], 1)
def pes(t): Y = R.Y(t.y); a = abs(t.x) / K; t.cor(LA_); t.cor(LAE, (Y > 158) & (abs((a + 5) % 10 - 5) < .7) & (t.n[..., 2] > 0) | (Y < 104)); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in PE], pes, 14, livre=True, tampa=False, dens=1.4)
for Y, X, a, b, i in ((153, 1022, 20, 18.4, .10), (124, 1032, 19.4, 18.8, .22)): fio(m, 'cabeca', [p(a * np.sin(g), X - b * np.cos(g), Y + i * b * np.cos(g)) for g in np.linspace(0, 2 * np.pi, 19)], 2.6 * K, cana_, False, 6, True); elip(m, 'cabeca', p(16, X - 9, Y + 2), (3.6 * K,) * 3, cana_, True, 6)
CAB = lambda l, v, k=1.: p(33.5 * k * np.sin(l) * np.sin(v), 1018 - 38 * k * np.cos(l), 76 - 28 * k * np.sin(l) * np.cos(v))
MASC = [(0, 62), (7, 72), (12, 60), (18, 70), (26, 58), (27, 74), (34, 82), (27, 90), (18, 92), (10, 97), (0, 99)]
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; g = np.degrees(np.arctan2(a, 1018 - X)); t.cor(LA_); t.cor(LAE, abs((g + 22) % 44 - 22) < 1.2); t.cor(LAE, (t.n[..., 1] < -.5)); f = X < 1012; t.cor(RX, f & poli(a, Y, MASC)); t.cor(TINTA, f & risco(a, Y, [(4, 80, .6), (12, 74.5, 1.9), (23, 69, .5)])); t.cor(CR, (X > 1003) & poli(X, Y, [(1003, 84), (1012, 72), (1026, 66), (1022, 78), (1036, 78), (1026, 88), (1034, 96), (1012, 98), (1004, 94)])); return t.img
molde(m, 'cabeca', [[CAB(l, v) for v in np.radians(np.linspace(0, 180, 19))] for l in np.radians([179.9, 158, 138, 120, 104, 90, 76, 62, 48, 34, 20, 9, .1])], cara, 3.4); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
fio(m, 'cabeca', [CAB(np.radians(118 - 14 * np.cos(g)), g, 1.03) for g in np.linspace(0, np.pi * .82, 10)], 2.4 * K, cana_, True, 6)
lamina(m, 'cabeca', [(*p(*x[:3]), x[3] * K) for x in SV([(27, 1002, 88, 3), (33, 1012, 84, 8), (37, 1026, 74, 7), (42, 1044, 56, .3)], 1)], 4 * K, creme, (1, .1, .2), 2 * K, True, 1.8); lamina(m, 'cabeca', [(*p(*x[:3]), x[3] * K) for x in ((25, 1004, 92, 3), (32, 1016, 94, 6), (37, 1034, 98, .3))], 4 * K, creme, (1, -.1, .2), 1 * K, True, 1.8)
d_ = tuple(uni(V(*p(0, 952, 110)) - V(*p(0, 990, 90))))
def foc(t): t.cor(LA_); t.cor(LAE, t.n[..., 1] < -.45); t.cor(RX, (R.X(t.z) > 975) & (t.n[..., 1] > .25)); t.cor(TINTA, t.v > .86); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((994, 87, 17, 14), (984, 92.5, 11.5, 10), (972, 98.6, 7.6, 7.2), (962, 104, 6.6, 6.4), (955, 108, 7.6, 7.6), (951, 110, 8.4, 8.4), (950, 110.6, 7.6, 7.6), (951, 110, 4.4, 4.4), (957, 107, 3.6, 3.6), (957.4, 106.8, 0, 0))], foc, 12, (0, 1, 0), livre=True, tampa=False, tang=[d_] * 10, dens=2.)
# ---- talo em dois caracois
m.tubo('broto', [(*p(0, 1022, Y), r * K, r * K) for Y, r in ((36, 7), (44, 8), (50, 12), (55, 21), (58, 17))], oliva, 10, livre=True, tampa=False)
TL = SV([(0, 42, 7), (3, 33, 6.4), (10, 25, 5.4), (20, 18, 4.8), (32, 17, 4.3), (41, 25, 3.9), (39, 36, 3.5), (30, 38, 3), (26, 31, 2.4), (31, 28, 1)], 2)
for s in (1, -1): fio(m, 'broto', [p(s * h * .86, 1022 + s * h * .80, Y) for h, Y, _ in TL], TL[:, 2] * K, oliva, False, 7)
# ---- asas de vareta: quatro pontas, beira creme em lua
RA = np.array((20, 1024, 198.)); PT_ = np.array([(98, 1122, 78), (132, 1146, 142), (132, 1146, 214), (88, 1100, 284)], float); BO = []
for a, b in zip(PT_, PT_[1:]):
    c = (a + b) / 2; c = c + (RA - c) * .24
    for s in (0, .2, .4, .6, .8): BO.append(a * (1 - s) ** 2 + 2 * c * s * (1 - s) + b * s * s if s else a)
BO.append(PT_[-1])
def asa_(t): c = (t.c * 3) % 1; t.cor(RX); t.cor(RXE, abs(c - .5) < .012); q = t.r > 1.0 - .34 * np.sin(np.pi * np.clip(c, 0, 1)) ** .8; t.cor(CR, q); t.cor(CRE, q & (c > .72)); return t.img
G = [[p(*(RA * (1 - r) + b * r + np.array([6, 4, 0]) * np.sin(np.pi * r))) for b in BO] for r in (.04, .3, .55, .78, 1)]; chapa(m, 'asa', G, 2.4 * K, asa_, (.4, 0, 1), True, 1.6)
for q in PT_: fio(m, 'asa', [p(*(RA * (1 - r) + q * r + np.array([6, 4, 0]) * np.sin(np.pi * r))) for r in (0, .25, .5, .75, 1)], np.linspace(3.8, 2.4, 5) * K, cana_, True, 6); elip(m, 'asa', p(*q), (4.8 * K,) * 3, oliva, True, 7)
# ---- laco de morcego
RL = np.array((3, 980, 198.)); PL = np.array([(60, 1004, 170), (66, 1012, 199), (50, 996, 224)], float); BL = []
for a, b in zip(PL, PL[1:]):
    c = (a + b) / 2; c = c + (RL - c) * .22; BL += [a * (1 - s) ** 2 + 2 * c * s * (1 - s) + b * s * s for s in (0, .25, .5, .75)]
BL.append(PL[-1]); arq = lambda b, r: RL * (1 - r) + b * r + np.array([0, -9, -5 * (b[1] > 1000)]) * np.sin(np.pi * r)
def lac(t): c = (t.c * 2) % 1; t.cor(RX); q = t.r > 1. - .30 * np.sin(np.pi * c) ** .8; t.cor(CR, q); return t.img
G = [[p(*arq(b, r)) for b in BL] for r in (.05, .35, .7, 1)]; chapa(m, 'laco', G, 3 * K, lac, (0, 0, 1), True, 1.8)
for q in PL: fio(m, 'laco', [p(*(arq(q, r) + (0, -1.5, 0))) for r in (0, .33, .66, 1)], np.linspace(3.2, 2, 4) * K, cana_, True, 6)
no_bola(m, 'corpo', p(0, 972, 198), 8.4 * K, *_OL, (0, 0, 1), False, .9)
# ---- bracos: o direito segura o cordao do pano, o esquerdo pousa na barriga
def liso_(o, a, b, r0, r1, cor, n=8): a, b = V(*p(*a)), V(*p(*b)); e = tuple(uni(b - a)); m.tubo(o, [(*a, r0 * K, r0 * K), (*((a + b) / 2), (r0 + r1) / 2 * K, (r0 + r1) / 2 * K), (*b, r1 * K, r1 * K)], cor, n, (0, 0, 1) if abs(e[2]) < .8 else (0, 1, 0), livre=True, tang=[e] * 3)
def corda(t): t.cor(OL); t.cor(OLE, (t.v * 5 + t.u * 2) % 1 < .26); return t.img
def braco(o, h, A_, B_, C_, D_, dedos):
    M = (np.array(A_, float) + np.array(B_, float)) / 2; liso_(o, A_, M, 9.5, 7, lar); liso_(o, M, B_, 6.6, 6, lar); elip(m, o, p(*M), (7.6 * K,) * 3, cana_, False, 8); elip(m, h, p(*B_), (8.4 * K,) * 3, cana_, False, 8); liso_(h, B_, C_, 6, 4.6, corda); elip(m, h, p(*C_), (6 * K,) * 3, cana_, False, 8); e = (np.array(D_, float) - C_) / 2; liso_(h, C_, D_, 4.6, 7, creme); elip(m, h, p(*D_), (7.4 * K,) * 3, creme, False, 8)
    for q in dedos: fio(m, h, [p(*D_), p(*q[0]), p(*q[1]), p(*q[2])], np.array([4.2, 3.8, 3, .6]) * K, creme, False, 6)
braco('bracoa', 'maoa', (-34, 996, 218), (-98, 950, 264), (-126, 928, 218), (-116, 930, 188), [((-111, 924, 176), (-98, 930, 175), (-88, 940, 186)), ((-108, 930, 180), (-97, 938, 181), (-90, 947, 192)), ((-112, 938, 182), (-101, 948, 184), (-94, 955, 196)), ((-108, 936, 192), (-102, 942, 194), (-97, 946, 191))])
braco('bracob', 'maob', (34, 1012, 214), (93, 1046, 270), (88, 1006, 308), (72, 986, 316), [((62, 976, 317), (54, 966, 324), (48, 960, 337)), ((62, 974, 322), (56, 964, 331), (53, 960, 344)), ((66, 976, 327), (62, 966, 337), (61, 962, 349)), ((62, 978, 312), (52, 968, 314), (42, 958, 320))])
# ---- pano puxado: uma pele com peso na mao e no corpo
EO, EI = SV([(-98, 944, 187), (-88, 950, 222), (-80, 962, 258), (-74, 976, 292), (-58, 984, 322), (-34, 986, 346)], 1), SV([(-95, 946, 190), (-72, 948, 222), (-52, 952, 258), (-44, 956, 292), (-34, 964, 322), (-22, 974, 346)], 1); th = np.linspace(0, 2 * np.pi, 13); GP = []
for i, (a, b) in enumerate(zip(EO, EI)): c, h = (a + b) / 2, (b - a) / 2; g = min(1, i / 1.5) * 6 + .8; GP.append([p(*(c - h * np.cos(x) + np.array([-.35, -1, 0]) * g * np.sin(x))) for x in th])
wm = np.array([1, .55, .18, 0, 0, 0]); GP = np.array(GP); WP = np.zeros((*GP.shape[:2], 2)); WP[..., 0] = np.interp(np.linspace(0, 1, len(GP)), np.linspace(0, 1, 6), wm)[:, None]; WP[..., 1] = 1 - WP[..., 0]
def puxa(t): Y = R.Y(t.y); h = t.x / K; e = np.interp(Y, EI[:, 2], EI[:, 0]); t.cor(LA_); t.cor(LAE, (h > e - 7) | (abs(h - e + 16) < .9) & (Y > 215)); return t.img
couro(m, ['maoa', 'corpo'], GP, WP, puxa, 1.6, tuple(GP.mean((0, 1)))); m.pecas[-1].update(par=False, livre=True)
CO = np.array([p(*q) for q in SV([(-95, 943, 190), (-78, 944, 207), (-60, 948, 224), (-46, 953, 238)], 1)]); CO = [np.array([q + V(np.cos(x), .7 * np.sin(x), .7 * np.sin(x)) * 2.2 * K for x in np.linspace(0, 2 * np.pi, 7)]) for q in CO]; WC = np.zeros((4, 7, 2)); WC[..., 0] = np.array([1, .66, .33, 0])[:, None]; WC[..., 1] = 1 - WC[..., 0]; couro(m, ['maoa', 'corpo'], np.array(CO), WC, lambda t: t.cor(OL).img, 1.4, tuple(np.array(CO).mean((0, 1)))); m.pecas[-1].update(par=False, livre=True)
elip(m, 'corpo', p(-45, 953, 240), (5.6 * K, 6.6 * K, 5 * K), oliva, False, 7); fio(m, 'corpo', [p(48, 962, 340), p(40, 962, 345), p(30, 965, 348)], 2.4 * K, oliva, False, 6); elip(m, 'corpo', p(28, 965, 349), (4.6 * K,) * 3, cana_, False, 7)
# ---- cauda enrolada na diagonal, com aros, e duas folhas
dg = lambda h, Y: (-14 + .84 * h, 1026 + .84 * h, Y); th = np.radians(np.linspace(-62, 540, 25)); f_ = np.linspace(0, 1, 25); RR = 48 * (1 - f_) ** .9 + 4; EC = [(*p(*dg(RR[i] * np.cos(x), 431 + RR[i] * np.sin(x))), (17.5 * (1 - f_[i]) ** .8 + 1.6) * K) for i, x in enumerate(th)]
PC = np.array([(*p(0, 994, 358), 22 * K), (*p(0, 997, 370), 20.5 * K), (*p(2, 1012, 380), 19 * K), *EC]); NOR = V(.707, 0, .707); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(PC[:, :3], axis=0), axis=1))]; SS = s / s[-1]; NA = 15; nn = len(PC) - 1; j = 14
def cau(t):
    q = t.s; w = (q * NA) % 1; y, h = R.Y(t.y), 0; t.cor(OL); e = abs(t.n @ NOR) if t.n.ndim == 2 else abs(t.n[..., 0] * NOR[0] + t.n[..., 2] * NOR[2]); d = abs(w - .5) * 1.5 + (1 - e) * 2.2; t.cor(RX, (e > .62) | (np.floor(q * NA) % 3 == 1)); t.cor(LA_, (d < .56) & (q < .72)); t.cor(LA_, q < .045); return t.img
m.osso('cauda1', 'corpo', PC[1][:3]); m.osso('cauda2', 'cauda1', PC[j][:3]); cobra(m, [('cauda1', 0, j), ('cauda2', j, nn)], PC, [tuple(NOR)] * len(PC), cau, 11, 1.5)
for i in range(1, 14):
    v = i / NA; q = np.array([np.interp(v, SS, PC[:, l]) for l in range(4)]); d = uni(np.array([np.interp(v + .01, SS, PC[:, l]) - np.interp(v - .01, SS, PC[:, l]) for l in range(3)])); u = uni(NOR - d * (NOR @ d)); w = np.cross(d, u); fio(m, 'cauda1' if v < SS[j] else 'cauda2', [q[:3] + (u * np.cos(g) + w * np.sin(g)) * q[3] * 1.04 for g in np.linspace(0, 2 * np.pi, 13)], (1.4 + 1.8 * (1 - v)) * K, cana_, False, 5, True)
u0 = V(*p(*dg(2, 492))); m.osso('fita1', 'cauda1', u0); elip(m, 'fita1', u0, (5.4 * K,) * 3, oliva, False, 7)
def folhinha(b0, D_, k_):
    """Folha de tres pontas serrilhadas, pendurada no cordao."""
    fio(m, 'fita1', [u0, u0 * .5 + b0 * .5 + V(0, 3 * K, 0), b0], 2.4 * K, oliva, False, 6); d = uni(V(.707 * D_, -1, .707 * -D_)); la = uni(np.cross(d, NOR)); c, e = map(c1, k_)
    L = [(0, 2), (4, 11), (9, 17), (13, 13), (18, 18), (24, 13), (29, 13), (36, 6), (44, .4)]
    def f(t): t.cor(c); t.cor(e, (abs(t.c - .5) < .035) | (abs((t.r * 4 + abs(t.c - .5) * 1.8) % 1 - .5) < .05) & (t.r < .8)); return t.img
    G = [[b0 + d * y * K + la * s * w * K + NOR * (3 * (1 - s * s)) * K for s in (-1, -.5, 0, .5, 1)] for y, w in L]; chapa(m, 'fita1', G, 3 * K, f, tuple(NOR), False, 2.)
folhinha(V(*p(*dg(-20, 504))), -.32, _CR); folhinha(V(*p(*dg(8, 508))), .18, _LA)
# ---- movimento: flutua abrindo e fechando a lanterna; mergulha de focinho
puxao = lambda a: {'bracoa': (0, 0, -a), 'maoa': (-a * .6, 0, 0)}
anima_voa(m, .10, 13, 2, golpe='mergulho', queda='costas', mexe={'broto': (2, 0, 3), 'laco': (0, 4, 5), 'bracoa': (3, 0, 4), 'maoa': (0, 0, 4), 'bracob': (3, 0, 3), 'cauda1': (4, 4, 0), 'cauda2': (0, 7, 0), 'fita1': (5, 0, 7)}, tempos=dict(espera=2.8, ataque=1.25))
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 16, 9.6 * K, 6.2 * K; OC, NO = rv.pousa(m, cara, 14.5 * K, y_(81), 4 * K); print('olho', OC, NO); NO = uni(NO * V(1, .3, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'ffd23c', '5a2244', '1c0a14', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('hipolanterna', OC, NO, KO, iris=[[255, 236, 120], [255, 200, 40], [196, 116, 10]], longe=5.8); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 14, .004)
CARAS = rv.caras(dict(abre=1.2, bravo=1., pupila=.45, boca=0, sorriso=0), feliz=dict(bravo=.1, arco=.8), bravo=dict(bravo=1.6), animado=dict(abre=1.5, bravo=.4), assustado=dict(abre=1.8, bravo=0, pupila=.3), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # a boca e so o furo do focinho
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
