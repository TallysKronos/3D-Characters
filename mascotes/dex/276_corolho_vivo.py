"""276 Corolho, crianca (linha Coroabissal): baleinha azul-marinho, creme e carmim, barra laranja em bicos, vela em meia-lua nas costas com vara de bambu, no vermelho, nadadeiras gordinhas, laco de franja na barriga e rabo de onda com corda e leque de concha. Paira no ar. A arte mostra a boca aberta: o queixo e uma tampa creme que escorrega para dentro da barriga.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=751)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from anima import cena, S
from vivo import *
from canino_vivo import corpo, perna
from voo import poli, molde, anima_voa
import rosto_vivo as rv
def fio(m, o, L, r, cor, par=True, n=8, fecha_=False):
    """Cordao sem torcao: a frente do anel e a normal do plano da curva."""
    P = np.array([tuple(q) for q in L], float); T = np.gradient(P, axis=0)
    if fecha_: T[0] = T[-1] = P[1] - P[-2]
    T = uni(T); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]; r = np.broadcast_to(r, len(P)); m.tubo(o, [(*q, w, w) for q, w in zip(P, r)], cor, n, tuple(f), par, .8, livre=not par, tang=T, corte=C, tampa=not fecha_)
_AZ, _VM, _CR, _LJ = ('2c3f86', '1e2c62'), ('a81e42', '6e1230'), ('fff0da', 'd6bba4'), ('ffa662', 'cc7440')
azul, verm, creme, lar = (dupla(*c) for c in (_AZ, _VM, _CR, _LJ)); AZ, AZE, VM, VME, CR, CRE, LJ, LJE, TINTA, LIN, GOELA, LING = map(c1, (*_AZ, *_VM, *_CR, *_LJ, '10142c', 'b89a86', '6a1428', 'ee7a78'))
R = Regua(.0036, 1000, 482); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Corolho', (1024, 1024), 15000, min_tri=300); SV = lambda L, n=2: suave(np.array(L, float), n)
m.osso('cabeca', None, p(0, 1005, 372)); m.osso('queixo', 'cabeca', p(0, 962, 332)); m.osso('asa', 'cabeca', p(66, 988, 400), True); m.osso('cauda1', 'cabeca', p(0, 1132, 368)); m.osso('fita1', 'cabeca', p(0, 940, 434)); m.osso('fita2', 'cauda1', p(0, 1141, 354)); m.osso('fita3', 'fita2', p(0, 1200, 224)); m.osso('vela', 'cabeca', p(0, 1008, 302))
def bola(o, c, r, cor, par=False, n=10):
    q = np.radians([-90, -60, -25, 25, 60, 90]); m.tubo(o, [(c[0], c[1] + r * np.sin(g), c[2], r * np.cos(g) * (abs(g) < 1.5), r * np.cos(g) * (abs(g) < 1.5)) for g in q], cor, n, (0, 0, 1), par, livre=not par, tampa=False, tang=[(0, 1, 0)] * 6)
def anel_(o, a, b, r, cor, n=10, w=2.2, par=True): a, b = V(*p(*a)), V(*p(*b)); e = uni(b - a); m.tubo(o, [(*(a + e * h * K), q * K, q * K) for h, q in ((-w, r - 1.4), (-w * .5, r), (w * .5, r), (w, r - 1.4))], cor, n, (1, 0, 0) if abs(e[0]) < .7 else (0, 1, 0), par, tang=[tuple(e)] * 4, livre=not par)
def traco(u, v, pts, n=4):
    Q = suave(np.array(pts, float), n); d = np.zeros(np.shape(u), bool)
    for a, b in zip(Q, Q[1:]): e = b[:2] - a[:2]; k = np.clip(((u - a[0]) * e[0] + (v - a[1]) * e[1]) / (e @ e + 1e-9), 0, 1); d |= np.hypot(u - a[0] - k * e[0], v - a[1] - k * e[1]) < a[2] + k * (b[2] - a[2])
    return d
# ---- corpo: fatias da testa ao rabo
BX = (897, 899, 905, 915, 928, 943, 965, 990, 1012, 1035, 1060, 1085, 1110, 1130, 1141, 1144); BT = (355, 343, 329, 314, 303, 296, 291, 294, 304, 319, 338, 353, 361, 362, 364, 367); BB = (355.5, 368, 383, 399, 413, 426, 440, 449, 452, 451, 444, 431, 408, 386, 374, 367.5); BW = (0, 17, 36, 54, 67, 76, 83, 84, 80, 71, 58, 43, 26, 14, 8, 0); bi = lambda T, X: np.interp(X, BX, T)
def sb(X, g, h=0.): T, B, w = bi(BT, X), bi(BB, X), bi(BW, X); g = np.radians(g); return p((w + h) * np.sin(g), X, (T + B) / 2 - ((B - T) / 2 + h) * np.cos(g))
def lado(X, Y, h=0.): T, B, w = bi(BT, X), bi(BB, X), bi(BW, X); return p((w + h) * np.sqrt(max(0, 1 - ((2 * Y - T - B) / (B - T)) ** 2)), X, Y)
def frente(a, Y, h=0.):
    for X in np.arange(897.2, 1040, .4):
        T, B, w = bi(BT, X) - h * .8, bi(BB, X) + h * .8, bi(BW, X) + h * .8
        if (a / max(w, .1)) ** 2 + ((2 * Y - T - B) / (B - T)) ** 2 <= 1: break
    return p(a, X - h * .7, Y)
barr = lambda X: np.interp(X, (897, 920, 950, 985, 1005, 1030, 1050, 1080, 1110, 1141), (361, 364, 377, 397, 414, 429, 431, 420, 401, 372)); by = lambda X: np.interp(X, (915, 935, 955, 975, 990, 998, 1008, 1024, 1045, 1070, 1095, 1141), (326, 322, 323, 331, 344, 354, 347, 346, 354, 365, 371, 368)); bf = lambda a: np.interp(a, (0, 5, 14, 24, 40), (347, 341, 331, 327, 326))
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; Yb = np.where((X < 930) & (a < 38), bf(a), by(X)); t.cor(AZ); cima = Y < Yb; b = (Y > barr(X)); f = X < 990 - .010 * (Y - 372) ** 2
    t.cor(VM, ~cima & ~f); t.cor(VME, ~cima & ~f & (Y > barr(X) - 9)); t.cor(VME, ~cima & ~f & (Y < Yb + 9) & (X < 1060)); t.cor(AZE, ~cima & f & (Y < Yb + 9))
    t.cor(CR, ~cima & traco(X, Y, [(1031, 391, .5), (1036, 380, 4), (1050, 373, 6), (1064, 378, 7), (1067, 391, 6.5), (1055, 401, 5), (1036, 405, 3), (1018, 404, .8)])); t.cor(CR, ~cima & (X > 1070) & (Y < Yb + 8)); t.cor(CR, b); t.cor(CRE, b & (Y > 438 - .55 * np.maximum(0, X - 1040)))
    for c in (17, 38, 59): t.cor(LIN, b & (Y > 398 - .25 * c) & (Y < 436) & (X < 990) & (abs(a - c + .012 * (Y - 398) ** 2 * c / 60) < .7))
    t.cor(CR, cima & (X < 960) & traco(a, Y, [(-3, 340, 2.5), (9, 329, 6), (21, 318, 6.5), (27, 308, 5.4), (23, 300, 3.6), (15, 299, 2.4), (10, 305, .6)]))
    u = (X < 940) & (Y > 361) & ((a / (21.5 - .12 * (Y - 361))) ** 2.6 + (np.maximum(0, Y - 366) / 24) ** 2.2 < 1); t.cor(GOELA, u); t.cor(LING, u & ((a / 15) ** 2 + ((Y - 384) / 12) ** 2 < 1)); return t.img
ANG = np.radians(np.linspace(0, 180, 25)); molde(m, 'cabeca', [[p(w * abs(np.sin(q)), X, (T + B) / 2 - (B - T) / 2 * np.cos(q)) for q in ANG] for X in (897, 899, 902, 906, 912, 920, 930, 942, 956, 972, 990, 1010, 1030, 1052, 1075, 1098, 1118, 1132, 1141, 1144) for T, B, w in [(bi(BT, X), bi(BB, X), bi(BW, X))]], pele, 2.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# ---- queixo: tampa da boca, gira para baixo e some dentro da barriga
chapa(m, 'queixo', [[frente(s * 25 * np.sqrt(1 - (r * .95) ** 2.6), 357 + 36 * r, -2.6 if abs(s) == 1 or r in (0, 1) else 1.) for s in np.linspace(-1, 1, 13)] for r in (0, .08, .25, .42, .6, .76, .89, 1)], 1.5 * K, lambda t: (t.cor(CR), t.cor(AZ, R.Y(t.y) < 361.4), t.img)[-1], (0, 0, 1), False, 1.8)
# ---- barra laranja em bicos, em relevo
bar = lambda t: (t.cor(LJ), t.cor(LJE, t.r > .76), t.img)[-1]; PB = [(0, frente, a, bf(a)) for a in (0, 5, 12, 20, 30, 40)] + [(1, lado, X, by(X)) for X in (928, 940, 955, 968, 980, 990, 998, 1006, 1018, 1034, 1054, 1076, 1100, 1122, 1138)]
chapa(m, 'cabeca', [[f(u, Y + d * (1 if i < 18 else .7), h) for i, (_, f, u, Y) in enumerate(PB)] for d, h in ((-6.4, -1), (-4, 2), (2, 2), (4.6, -1))], 2.4 * K, bar, (.8, .3, .5), True, 1.8)
# ---- vela em meia-lua: vara no meio, bico para tras dos dois lados
VO = SV([(0, 1002, 300), (0, 1009, 250), (0, 1045, 214), (32, 1080, 215), (60, 1112, 240), (79, 1134, 286)]); VI = SV([(13, 1018, 308), (20, 1030, 303), (32, 1052, 293), (47, 1080, 283), (62, 1108, 281), (79.5, 1134, 287.5)]); VMm = SV([(13, 988, 294), (30, 981, 262), (44, 1003, 236), (54, 1042, 231), (67, 1086, 246), (79.3, 1134, 286.5)])
def vela(t):
    c, r = t.c, t.r; t.cor(AZ); q = r > .60 - .16 * c; t.cor(CR, q); t.cor(CRE, q & (r < .78 - .34 * c)); t.cor(AZE, ~q & (r > .50 - .16 * c)); t.cor(LIN, q & (abs((c * 5 + r * .8) % 1 - .5) < .035)); t.cor(CR, traco(c * 100, r * 60, [(4, 27, .6), (14, 25, 4), (24, 20, 5), (32, 13, 4), (30, 7, 2.8), (24, 7, 1.8), (21, 11, .6)])); return t.img
chapa(m, 'vela', [[p(*tres(a, b, c, r)) for a, b, c in zip(VO, VMm, VI)] for r in (0, .14, .32, .5, .68, .86, 1)], 3 * K, vela, (.6, .5, .3), True, 1.8)
fio(m, 'vela', [p(*q) for q in SV([(0, 1002, 302), (0, 1003, 275), (0, 1009, 249), (0, 1023, 227), (0, 1045, 212)])], 5.6 * K, lar, False, 8); fio(m, 'vela', [p(*q) for q in SV([(0, 1045, 212), (16, 1064, 211), (32, 1080, 214), (47, 1097, 224), (60, 1112, 239), (71, 1125, 260), (79, 1134, 287)], 2)], np.linspace(4.4, 1.4, 13) * K, lar, True, 7)
anel_('vela', (0, 1009, 249), (0, 1012, 242), 8.2, lar, par=False, w=3); anel_('vela', (0, 1045, 212), (0, 1052, 210), 8.4, lar, par=False, w=5); anel_('vela', (47, 1097, 224), (52, 1102, 229), 5.8, lar, w=2.4)
def laco_(o, c, olha, k, par=False):
    c, w = V(*c), uni(V(*olha)); u = uni(np.cross(V(0, 1, 0), w)); v = np.cross(w, u); no_bola(m, o, c, 9 * k * K, *_VM, olha, par, .7)
    for sx, sy, rx, ry in ((12, 1, 8.5, 6.5), (-12, 1, 8.5, 6.5), (0, 8, 7, 5.5), (0, -7, 7, 5)): fio(m, o, [c + (u * (sx + rx * np.cos(g)) + v * (sy + ry * np.sin(g)) + w * 2.5) * k * K for g in np.linspace(0, 2 * np.pi, 11)], 2.7 * k * K, verm, par, 6, True)
laco_('vela', p(0, 1000, 297), (0, .75, .65), .82)
# ---- laco da barriga com duas fitas de franja
c0 = V(*frente(0, 433, 6)); laco_('fita1', c0, (0, -.25, 1), 1.0)
def franja(t): t.cor(VM); t.cor(CR, abs(t.c - .5) < .19); t.cor(VME, t.r > .86); return t.img
for s in (1, -1): G = chapa(m, 'fita1', [[tuple(c0 + V((s * (1 + 12 * r) + u * (4 + 9 * r)) * K, (-9 - 34 * r + (3 * s * u - 3) * r) * K, (1 - 2 * r - .5 * s) * K)) for u in (-1, -.5, 0, .5, 1)] for r in (0, .5, 1)], 2.6 * K, franja, (0, 0, 1), False, 2.)
# ---- nadadeiras gordinhas
FA = SV([(56, 978, 404), (58, 972, 434), (74, 984, 461), (100, 1010, 478), (125, 1036, 481)]); FB = SV([(70, 992, 390), (92, 1008, 402), (111, 1027, 424), (123, 1038, 450), (126, 1038, 480)]); NF = uni(np.cross(V(*p(*FB[4])) - V(*p(*FA[4])), V(*p(*FA[8])) - V(*p(*FA[0])))); NF = NF if NF[0] > 0 else -NF
def nad(t):
    c, r = t.r, t.c; q = c < .40 - .16 * r; t.cor(AZ); t.cor(CR, q); t.cor(CRE, q & (c < .13)); t.cor(LIN, q & (abs((r * 4 + c * 1.2) % 1 - .5) < .03)); t.cor(LJ, abs(c - .46 + .16 * r) < .062); t.cor(LJ, ~q & ((c > .90) | (r < .10) | (r > .93))); t.cor(CR, traco(r * 100, c * 60, [(76, 37, .6), (66, 38, 3.5), (54, 40, 5), (45, 45, 4), (47, 50, 2.6), (53, 49, .8)])); return t.img
G = chapa(m, 'asa', [[V(*p(*(a * (1 - r) + b * r))) + NF * 11 * K * np.sin(np.pi * r) * (1 - (i / 8) ** 3) for i, (a, b) in enumerate(zip(FA, FB))] for r in (0, .2, .4, .6, .8, 1)], 5 * K, nad, NF, True, 1.8); forro(m, 'asa', G, NF, 7 * K, lambda t: (t.cor(CR), t.cor(CRE, t.r > .5), t.img)[-1])
elip(m, 'asa', p(66, 990, 404), (12 * K, 13 * K, 15 * K), azul, True, 9)
# ---- rabo de onda
def leme(t): c, r = t.r, t.c; t.cor(AZ); w = .44 + .10 * np.sin(r * 5.4 + .4); t.cor(CR, c > w - .10); t.cor(VM, c > w + .13); t.cor(VME, c > .92); t.cor(CR, traco(r * 100, c * 60, [(28, 24, 3.6), (40, 17, 4.4), (50, 11, 3.6), (56, 13, 2.2), (54, 18, .7)])); return t.img
NL = (.20, .62, -.74); QL = SV([(3, 1140, 362, 6), (20, 1152, 352, 17), (46, 1166, 350, 22), (74, 1178, 348, 17), (94, 1185, 340, 8), (105, 1189, 328, .4)], 2); PL = np.array([p(*q[:3]) for q in QL]); TL = uni(np.gradient(PL, axis=0)); EL = uni(np.cross(TL, uni(V(*NL)))); EL = EL * np.sign(EL[4] @ V(0, 1, 0)); G = chapa(m, 'cauda1', [[c + e * w * K * u + uni(V(*NL)) * 5 * K * (1 - u * u) * min(1, w / 14) for c, e, w in zip(PL, EL, QL[:, 3])] for u in (1, .5, 0, -.5, -1)], 4 * K, leme, NL, True, 1.8); forro(m, 'cauda1', G, NL, 6 * K, leme)
no_bola(m, 'cauda1', p(0, 1140, 365), 10 * K, *_VM, (0, .7, -.5), False, .9); no_bola(m, 'fita2', p(0, 1142, 351), 7 * K, *_VM, (0, .5, -.8), False, .9)
# ---- corda e leque de concha
CD = SV([(0, 1141, 354), (0, 1147, 318), (0, 1159, 282), (0, 1178, 250), (0, 1198, 228)], 3); torc = lambda t: (t.cor(AZ), t.cor(VM, ((R.X(t.z) * .9 - R.Y(t.y) * .9 + abs(t.x) / K * 2) % 10) > 5), t.img)[-1]; fio(m, 'fita2', [p(*q) for q in CD], 3.6 * K, torc, False, 7); bola('fita3', p(0, 1200, 225), 6 * K, lar)
def leq(t): t.cor(CR); t.cor(CRE, abs((t.c * 6) % 1 - .5) > .43); t.cor(VM, (t.c < .09) | (t.c > .91)); return t.img
NQ = (.70, 0, -.70); G = chapa(m, 'fita3', [[p(34 * np.sin(g) * r * .70, 1202 + (34 * np.sin(g) * .70 + 5 * np.cos(g)) * r, 222 - r * (37 * np.cos(g) + 2) * (1 - .10 * (i % 2) * (r > .9))) for i, g in enumerate(np.radians(np.linspace(-84, 84, 13)))] for r in (.12, .55, 1)], 3 * K, leq, NQ, False, 2.); forro(m, 'fita3', G, NQ, 4.4 * K, leq, False)
def olho_claro(m, osso, OC, NO, A, B, giro, reto, pele_, iris, nome, longe):
    """Olho com branco nos cantos: folha da cor da pele, maior que o olho, e a abertura inteira do desenho (2A por 2B) dentro dela."""
    from vivo import eixos
    LA, AL = eixos(NO, giro); k = B / .084; s = .092 * k / A; f = lambda v: [round(float(x), 5) for x in v]
    def pinta(t):
        d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ LA / A, d @ AL / B; l = np.sqrt(np.clip(1 - u * u, 0, 1)); t.cor(c1(pele_))
        if not rv.LIMPA: w = (abs(v) < .84 * l) & (abs(u) < .94); t.cor(TINTA, abs(v) < l); t.cor(c1('fffaf2'), w); r = np.hypot((u + .15) / .5, v); t.cor(c1('%02x%02x%02x' % tuple(iris[1])), w & (r < 1)); t.cor(TINTA, w & (r < .5))
        return t.img
    amendoa(m, osso, OC + NO * .001, NO, A * 1.32, B * 1.34, giro, pele_, pele_, '1a1420', (-.022, .0015, .0028, .0042, .0050), oval=True); m.pecas[-1]['pinta'] = pinta; rente(m, OC, NO, A * 1.32, B * 1.34, giro, k, reto, .0040, oval=True); LA, AL = eixos(NO, reto)
    MED = rv.medidas(nome, OC, NO, k, iris=iris, longe=longe); MED['olho'] = [f(OC - LA * .005 * k / s + AL * .006 * k), f(NO), f(LA * s), f(AL)]; return pinta, MED
# ---- movimento: paira e bate as nadadeirinhas
anima_voa(m, .16, 15, 2, queda='frente', deita={'cabeca': (4, 14, 14), **par('asa', 0, 0, 30), 'cauda1': (12, 0, 0)}, mexe={'cauda1': (8, 0, 0), 'fita1': (5, 0, 5), 'fita2': (4, 6, 0), 'fita3': (0, 8, 0), 'vela': (2, 0, 2)}, tempos=dict(espera=2.6, andar=1.3, ataque=1.4, dano=1., vitoria=1.7, queda=2.1))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m)
OC = V(*frente(39, 347)); NO = uni(np.cross(V(*frente(46, 347)) - V(*frente(32, 347)), V(*frente(39, 340)) - V(*frente(39, 354)))); NO = uni(NO * V(1, .5, 1.1)); print('olho', OC, NO)
pinta, MED = olho_claro(m, 'cabeca', OC, NO, 12.5 * K, 15.5 * K, 0, 0, _AZ[0], [[140, 236, 196], [58, 190, 122], [30, 128, 92]], 'corolho', 5.)
yb = float(R.p(0, 0, 361)[1]); MED['boca'] = dict(y=round(yb, 4), z=round(float(p(0, 896, 361)[2]), 4), l=round(18 * K, 4), fim=round(float(p(0, 906, 361)[2]), 4), k=.08, teto=round(yb, 4), pintada=0)
CARAS = rv.caras(dict(abre=1.15, bravo=0, pupila=1., boca=.8, sorriso=0), feliz=dict(boca=.9, arco=.9, sorriso=0), animado=dict(abre=1.25, boca=1., sorriso=0), bravo=dict(abre=1., bravo=.9, boca=.7, sorriso=0), assustado=dict(abre=1.35, bravo=0, pupila=.6, boca=.8), piscadinha=dict(abre=1.1, boca=.8, sorriso=0), triste=dict(abre=1., boca=0), dormindo=dict(boca=0, arco=.3), desconfiado=dict(abre=.6, boca=0), ferido=dict(boca=.5))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
