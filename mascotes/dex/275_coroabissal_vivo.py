"""275 Coroabissal, adulto: baleia de armadura azul-marinho e cobre, papo creme pregueado, concha em espiral de bambu e nos vermelhos nas costas, nadadeiras-escudo, colar de vara com no e franja, rabo com leque de concha na ponta da corda. Paira no ar. O papo abre como boca.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=840). O perfil da ficha esta um pouco virado: comprimento e altura vem dele, largura vem da frente."""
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
_AZ, _VM, _CR, _CB, _BA = ('2c3f86', '1a2656'), ('b81c40', '78102c'), ('fdeed4', 'd2b69c'), ('ee8c5a', 'b0562e'), ('f0d09a', 'b88c58')
azul, verm, creme, cobre, bambu = (dupla(*c) for c in (_AZ, _VM, _CR, _CB, _BA)); AZ, AZE, VM, VME, CR, CRE, CB, CBE, BA, BAE, TINTA, LIN, DEN = map(c1, (*_AZ, *_VM, *_CR, *_CB, *_BA, '10142c', '9c7c68', '5e1226'))
R = Regua(.0080, 1090, 440); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Coroabissal', (1024, 1024), 15000, min_tri=300); SV = lambda L, n=2: suave(np.array(L, float), n)
m.osso('cabeca', None, p(0, 1090, 310)); m.osso('queixo', 'cabeca', p(0, 1052, 318)); m.osso('asa', 'cabeca', p(70, 1086, 326), True); m.osso('cauda1', 'cabeca', p(0, 1234, 304)); m.osso('fita1', 'queixo', p(0, 990, 376)); m.osso('fita2', 'cabeca', p(0, 1200, 286)); m.osso('fita3', 'fita2', p(0, 1276, 203))
linha = lambda a, Y, a0, Y0, a1, Y1: abs((a - a0) * (Y1 - Y0) - (Y - Y0) * (a1 - a0)) / np.hypot(a1 - a0, Y1 - Y0)
def bola(o, c, r, cor, par=False, n=10):
    q = np.radians([-90, -60, -25, 25, 60, 90]); m.tubo(o, [(c[0], c[1] + r * np.sin(g), c[2], r * np.cos(g) * (abs(g) < 1.5), r * np.cos(g) * (abs(g) < 1.5)) for g in q], cor, n, (0, 0, 1), par, livre=not par, tampa=False, tang=[(0, 1, 0)] * 6)
def anel_(o, a, b, r, cor, n=10, w=2.2, par=True): a, b = V(*p(*a)), V(*p(*b)); e = uni(b - a); m.tubo(o, [(*(a + e * h * K), q * K, q * K) for h, q in ((-w, r - 1.4), (-w * .5, r), (w * .5, r), (w, r - 1.4))], cor, n, (1, 0, 0) if abs(e[0]) < .7 else (0, 1, 0), par, tang=[tuple(e)] * 4, livre=not par)
def traco(u, v, pts, n=4):
    Q = suave(np.array(pts, float), n); d = np.zeros(np.shape(u), bool)
    for a, b in zip(Q, Q[1:]): e = b[:2] - a[:2]; k = np.clip(((u - a[0]) * e[0] + (v - a[1]) * e[1]) / (e @ e + 1e-9), 0, 1); d |= np.hypot(u - a[0] - k * e[0], v - a[1] - k * e[1]) < a[2] + k * (b[2] - a[2])
    return d
onda_ = lambda X, Y, s=1.: [(X - 22 * s, Y + 16 * s, .5), (X - 17 * s, Y + 1 * s, 4 * s), (X - 4 * s, Y - 9 * s, 5 * s), (X + 9 * s, Y - 5 * s, 4 * s), (X + 11 * s, Y + 5 * s, 3 * s), (X + 3 * s, Y + 7 * s, 2.4 * s), (X + 1 * s, Y + 2 * s, 1.4 * s)]
# ---- corpo: fatias da testa ao rabo; a boca corta as da frente em Y=309
BX = (955, 958, 966, 980, 1000, 1025, 1055, 1090, 1125, 1160, 1195, 1220, 1238, 1243); BT = (288, 262, 248, 238, 232, 229, 230, 238, 258, 277, 287, 293, 299, 305); BB = (288.5, 318, 334, 350, 366, 379, 388, 389, 380, 366, 345, 325, 311, 305.5); BW = (0, 30, 48, 62, 73, 79, 80, 75, 62, 47, 31, 18, 9, 0); bi = lambda T, X: np.interp(X, BX, T); BOCA = 309
def sb(X, g, h=0.): T, B, w = bi(BT, X), bi(BB, X), bi(BW, X); g = np.radians(g); return p((w + h) * np.sin(g), X, (T + B) / 2 - ((B - T) / 2 + h) * np.cos(g))      # pele: X e angulo a partir do topo
def lado(X, Y, h=0.): T, B, w = bi(BT, X), bi(BB, X), bi(BW, X); return p((w + h) * np.sqrt(max(0, 1 - ((2 * Y - T - B) / (B - T)) ** 2)), X, Y)
def frente(a, Y, h=0.):
    for X in np.arange(955.2, 1090, .4):
        T, B, w = bi(BT, X) - h * .8, bi(BB, X) + h * .8, bi(BW, X) + h * .8
        if (a / max(w, .1)) ** 2 + ((2 * Y - T - B) / (B - T)) ** 2 <= 1: break
    return p(a, X - h * .7, Y)
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; T, B = bi(BT, X), bi(BB, X); f = (Y - T) / np.maximum(B - T, 1); t.cor(AZ); r = X > 1057; t.cor(VM, r & (f > np.interp(X, (1066, 1110, 1160, 1240), (.55, .22, .22, .30)))); t.cor(VME, r & (f > .66)); t.cor(CR, r & (f > np.interp(X, (1066, 1120, 1200, 1240), (.72, .86, .90, 1.1)))); t.cor(AZE, ~r & (Y > 296)); t.cor(DEN, (X < 1058) & (Y > 306.5) & (t.n[..., 1] < -.7)); return t.img
ANG = np.radians(np.linspace(0, 180, 21))
def anel_b(X, corta):
    T, B, w = bi(BT, X), bi(BB, X), bi(BW, X); C, H = (T + B) / 2, (B - T) / 2; L = []; ae = w * np.sqrt(max(0, 1 - ((BOCA - C) / max(H, .1)) ** 2)); qe = np.arccos(np.clip((C - BOCA) / max(H, .1), -1, 1))
    for q in ANG:
        Y, a = C - H * np.cos(q), w * abs(np.sin(q))
        if corta == 1 and Y > BOCA: Y, a = BOCA, ae * (np.pi - q) / max(np.pi - qe, .01)
        if corta == 2 and Y < BOCA + 1: Y, a = BOCA + 1, ae * q / max(qe, .01)
        L.append(p(a, X, Y))
    return L
FX = [955, 958, 966, 980, 1000, 1022, 1042, 1056]
molde(m, 'cabeca', [anel_b(X, 1) for X in FX] + [anel_b(X, 0) for X in (1060, 1076, 1094, 1112, 1130, 1150, 1172, 1195, 1220, 1238, 1243)], pele, 1.5); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
def papo(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; g = np.arctan2(a, np.maximum(Y - 296, .1)); t.cor(CR); t.cor(CRE, Y > 352 + .10 * (X - 960)); t.cor(LIN, (Y > 324) & (abs((np.degrees(g) / 13 + .5) % 1 - .5) < .045)); t.cor(LIN, abs(Y - 323) < .8); t.cor(DEN, t.n[..., 1] > .75); return t.img
molde(m, 'queixo', [anel_b(X, 2) for X in FX] + [[p(0, 1058, 345)] * len(ANG)], papo, 1.6); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
for X, h in ((1012, 12), (1024, 14)): q = V(*lado(X, 313, 1.)); m.tubo('queixo', [(q[0] + dx * K, q[1] + y * K, q[2], r * K, r * K) for y, r, dx in ((-3, 5.6, 0), (2, 5.2, .6), (h, 0, 0))], creme, 7, par=True, tampa=False)
# ---- armadura: placas que abracam a cabeca, com barra de cobre em bicos
def placa_(X0, X1, ge, h, bic, n=9, nc=25, ond=None, testa=False):
    def f(t):
        t.cor(AZ); t.cor(AZE, t.n[..., 1] < .05); t.cor(CB, (t.beira < .034)); t.cor(CBE, (t.beira < .034) & (t.n[..., 1] < .15))
        if ond: X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR, traco(X, Y, ond) & (a > 14))
        return t.img
    def pt(i, c):
        if testa and i == 0: return frente(c * 44, 272 - 6 * abs(np.sin(c * np.pi * 2.5)), h)
        X = X0 + (X1 - X0) * i / (n - 1); G = ge(X); k = abs(c); return sb(min(X + (bic * abs(np.sin(k * np.pi * 2.5)) * (i == n - 1)), 1140), np.sign(c) * k * (G + 5 * abs(np.sin((X - X0) / (X1 - X0) * np.pi * 3)) * (k > .9)), h)
    chapa(m, 'cabeca', [[pt(i, c) for i in range(n)] for c in np.linspace(-1, 1, nc)], 4 * K, f, (0, 1, 0), False, 1.5)
def ang_y(Y0): return lambda X: float(np.degrees(np.arccos(np.clip(((bi(BT, X) + bi(BB, X)) / 2 - Y0(X)) / ((bi(BB, X) - bi(BT, X)) / 2), -1, 1))))
placa_(1062, 1116, ang_y(lambda X: np.interp(X, (1062, 1116), (292, 300))), 3, 9, 6); placa_(1034, 1088, ang_y(lambda X: np.interp(X, (1034, 1088), (272, 288))), 6, 9, 6); placa_(958, 1046, ang_y(lambda X: np.interp(X, (958, 1000, 1046), (272, 273, 262))), 8, 7, 12, 31, onda_(1000, 252, .95), True)
def sobr(t): t.cor(CR); t.cor(CRE, t.r > .8); return t.img
LS = [((966, 292), (970, 286)), ((979, 291.5), (981, 281)), ((996, 290), (998, 278)), ((1013, 285), (1017, 275)), ((1044, 265), (1045, 264))]
chapa(m, 'cabeca', [[V(*lado(*u, h)) * (1 - r) + V(*lado(*v, h + 1)) * r for (u, v), h in zip(LS, (4, 7, 7, 8, 13))] for r in (1, .5, 0)], 4 * K, sobr, (1, 0, .5), True, 2.)
# ---- colar de vara, nos e franja
CO = SV([(0, 362), (22, 359), (44, 347), (62, 328)], 2); fio(m, 'queixo', [frente(a, Y, 4) for a, Y in CO], 3.6 * K, bambu, True, 7); q48 = frente(50, 342, 5); no_bola(m, 'queixo', q48, 7 * K, *_VM, (.6, 0, .8), True, .8); no_bola(m, 'queixo', frente(65, 324, 4), 6 * K, *_VM, (.9, 0, .4), True, .8)
c0 = V(*frente(0, 364, 7)); no_bola(m, 'queixo', c0, 12 * K, *_VM, (0, -.2, 1), False, .6)
def cordao(t): t.cor(AZ); t.cor(VM, (t.s * 9 % 1) > .5) if hasattr(t, 's') else None; return t.img
for sx, sy in ((11, 4), (0, 13), (8, -10)): fio(m, 'queixo', [c0 + V((sx + 7 * np.cos(g)) * K, (sy + 5.5 * np.sin(g)) * K, 2 * K) for g in np.linspace(0, 2 * np.pi, 11)], 2.2 * K, azul, sx > 0, 6, True)
def franja(t): g = (t.c * 5).astype(int); t.cor(VM); t.cor(CR, g % 2 == 1); t.cor(VME, (g % 2 == 0) & (t.r > .8)); return t.img
G = chapa(m, 'fita1', [[tuple(c0 + V(u * (5 + 15 * r) * K, (-9 - 30 * r - (7 * (1 - abs(u)) * r)) * K, (2 - 3 * r) * K)) for u in np.linspace(-1, 1, 7)] for r in (0, .5, 1)], 3 * K, franja, (0, 0, 1), False, 2.); forro(m, 'fita1', G, (0, 0, 1), 4.6 * K, lambda t: t.cor(VME).img, False)
# ---- nadadeiras-escudo
elip(m, 'asa', p(72, 1086, 326), (17 * K, 24 * K, 27 * K), azul, True, 11)
for Y, r in ((318, 26), (334, 27)): fio(m, 'asa', [p(72 + 17.5 * np.cos(np.radians(g)) * (1 if Y < 330 else .98), 1086 + r * np.sin(np.radians(g)), Y + 6 * abs(np.sin(np.radians(g)))) for g in np.linspace(-85, 85, 9)], 2.8 * K, cobre, True, 6)
FA = SV([(64, 1062, 338), (72, 1062, 368), (84, 1080, 400), (95, 1108, 424), (105, 1150, 439)]); FB = SV([(82, 1112, 330), (96, 1126, 352), (106, 1138, 382), (110, 1147, 412), (105.5, 1151, 438)]); NF = (.86, .25, .45)
def nad(t):
    c, r = t.r, t.c; t.cor(AZ); t.cor(CR, c < .42 - .10 * r); t.cor(LIN, (c < .42 - .10 * r) & (abs((r * 7 + c * 1.4) % 1 - .5) < .05)); t.cor(CB, abs(c - .47 + .10 * r) < .055); t.cor(CB, (r < .07) | (c > .95)); t.cor(CR, traco(r * 100, c * 60, [(20, 50, .5), (24, 41, 2.6), (34, 37, 3.4), (43, 40, 2.8), (43, 46, 2), (37, 46.5, 1.4)])); t.cor(CR, traco(r * 100, c * 60, [(40, 36.5, .5), (56, 38, 1.6), (78, 40, .4)])); return t.img
G = chapa(m, 'asa', [[V(*p(*(a * (1 - r) + b * r))) + uni(V(*NF)) * 10 * K * np.sin(np.pi * r) * (1 - (i / 8) ** 2) for i, (a, b) in enumerate(zip(FA, FB))] for r in (0, .25, .5, .75, 1)], 5 * K, nad, NF, True, 1.8); forro(m, 'asa', G, NF, 7 * K, lambda t: (t.cor(CR), t.cor(CRE, (abs((t.c * 7) % 1 - .5) < .06) | (t.r > .8)), t.img)[-1])
fio(m, 'cabeca', [sb(1059, g, 2) for g in np.linspace(92, 176, 9)], 3 * K, bambu, True, 6)
# ---- concha em espiral
SX = (1038, 1043, 1060, 1085, 1115, 1145, 1168, 1181, 1187); ST_ = (200, 180, 172, 166, 164, 171, 190, 214, 242); SB = (200.5, 244, 268, 280, 284, 282, 276, 262, 242.5); SW = (0, 38, 56, 65, 68, 63, 50, 32, 0); si = lambda T, X: np.interp(X, SX, T); CX, CY = 1131, 236
def sc(X, Y, h=0.): X = np.clip(X, 1040, 1185); T, B, w = si(ST_, X), si(SB, X), si(SW, X); Y = np.clip(Y, T + 1, B - 1); return p((w + h) * abs(1 - abs((2 * Y - T - B) / (B - T)) ** 2.4) ** (1 / 2.4), X, Y)
raio = lambda t: 62 * 2.13 ** (-t); esp_ = lambda t: (CX + raio(t) * np.sin(np.radians(360 * t - 42)) * .92, CY - raio(t) * np.cos(np.radians(360 * t - 42)))
def conc(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; u, v = (X - CX) / .92, CY - Y; r = np.hypot(u, v); an = (np.degrees(np.arctan2(u, v)) + 42) % 360 / 360; volta = np.log(62 / np.maximum(r, .5)) / np.log(2.13); k = np.floor(volta - an + 1); s = a > 10; t.cor(AZ); t.cor(AZE, (t.n[..., 1] < -.2) | (abs(X - 1115) < 1) & (a < 40))
    t.cor(CR, (a > 40) & (k <= 1) & (X < 1112) & (Y < 226) & (X > 1052) & (np.hypot(X - 1106, Y - 238) < 42)); t.cor(VM, (X < 1112) & (Y >= 222 - .2 * (X - 1080)) & (r > 20)); d = s & (r < 29); t.cor(VM, d); t.cor(CR, d & (((an * 9 + volta * .9) % 1) < .5)); return t.img
molde(m, 'cabeca', [[p(w * abs(np.sin(q)) ** .8, X, (T + B) / 2 - (B - T) / 2 * np.cos(q)) for q in np.radians(np.linspace(0, 180, 17))] for X, T, B, w in zip(SX, ST_, SB, SW)], conc, 1.7); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
fio(m, 'cabeca', [sc(*esp_(t), 1.5) for t in np.linspace(0, 2.0, 33)], np.interp(np.linspace(0, 2, 33), (0, 1, 2), (3.4, 2.8, 1.6)) * K, bambu, True, 6); no_bola(m, 'cabeca', sc(CX, CY, 3), 5.4 * K, *_VM, (1, 0, 0), True, .7)
topo_ = lambda X, h=2.: p(0, X, si(ST_, X) - h); fio(m, 'cabeca', [topo_(X) for X in (1046, 1062, 1085, 1115, 1145, 1166, 1180)], 3.2 * K, bambu, False, 6)
for t0 in (.02, .15, .28, .41):
    X, Y = esp_(t0); no_bola(m, 'cabeca', sc(X, Y, 3), 6.6 * K, *_VM, uni(V(*sc(X, Y)) - V(*p(0, 1115, 235))), True, .8); i_ = esp_(t0 + .93); fio(m, 'cabeca', [sc(X * (1 - s) + i_[0] * s, Y * (1 - s) + i_[1] * s, 1.4) for s in (0, .33, .67, 1)], 2.4 * K, bambu, True, 6)
    Xt = np.clip(X, 1050, 1178); fio(m, 'cabeca', [V(*sc(X, Y, 1.5)) * V((1 - s), 1, 1) * 1. if False else p(si(SW, Xt) * np.sin(g) ** .8 * 1.02 + .3, Xt, (si(ST_, Xt) + si(SB, Xt)) / 2 - ((si(SB, Xt) - si(ST_, Xt)) / 2 + 1.5) * np.cos(g)) for g in np.linspace(.02, np.arccos(np.clip(((si(ST_, Xt) + si(SB, Xt)) / 2 - Y) / ((si(SB, Xt) - si(ST_, Xt)) / 2), -1, 1)), 5)], 2.4 * K, bambu, True, 6)
    no_bola(m, 'cabeca', topo_(Xt, 3), 5.4 * K, *_VM, (0, 1, -.1), False, .8)
# ---- varas do rabo
fio(m, 'cabeca', [sb(X, g, 1.5) for X, g in ((1112, 66), (1130, 72), (1155, 78), (1180, 74), (1202, 62), (1236, 60))], 3 * K, bambu, True, 6)
for X in (1155, 1201): fio(m, 'cabeca', [sb(X + 8 * np.sin(np.radians(g)), g, 1.6) for g in np.linspace(12, 168, 9)], 3 * K, bambu, True, 6); no_bola(m, 'cabeca', sb(X + 8, 78 if X < 1180 else 66, 3), 6 * K, *_VM, (1, 0, 0), True, .8); no_bola(m, 'cabeca', sb(X, 180, 3), 5.4 * K, *_VM, (0, -1, 0), False, .8)
no_bola(m, 'cauda1', p(0, 1236, 303), 8.4 * K, *_VM, (0, .7, .4), False, .9)
def leme(t): c, r = t.r, t.c; t.cor(AZ); t.cor(VM, c > .70 - .12 * r); t.cor(CB, (c < .10) & (r > .05)); t.cor(CR, traco(r * 100, c * 60, [(24, 38, .5), (34, 36, 2), (46, 30, 3), (54, 23, 2.6), (62, 24, 2), (61, 30, 1.4)])); t.cor(CR, traco(r * 100, c * 60, [(48, 37, .5), (66, 36, 2), (90, 30, .4)])); return t.img
NL = (.28, .62, -.70); QL = SV([(3, 1238, 303, 5), (18, 1256, 288, 17), (42, 1276, 276, 23), (66, 1296, 268, 17), (90, 1318, 252, .4)], 2); PL = np.array([p(*q[:3]) for q in QL]); TL = uni(np.gradient(PL, axis=0)); EL = uni(np.cross(TL, uni(V(*NL)))); EL = EL * np.sign(EL[4] @ V(0, 1, 0)); G = chapa(m, 'cauda1', [[c + e * w * K * u + uni(V(*NL)) * 5 * K * (1 - u * u) * min(1, w / 14) for c, e, w in zip(PL, EL, QL[:, 3])] for u in (1, .5, 0, -.5, -1)], 4 * K, leme, NL, True, 1.8); forro(m, 'cauda1', G, NL, 6 * K, lambda t: (t.cor(VM), t.cor(VME, t.r > .70), t.img)[-1])
# ---- corda e leque de concha
CD = SV([(0, 1200, 285), (0, 1204, 262), (0, 1214, 238), (0, 1234, 218), (0, 1258, 208), (0, 1278, 202)], 3); torc = lambda t: (t.cor(AZ), t.cor(VM, ((R.X(t.z) * .9 - R.Y(t.y) * .9 + abs(t.x) / K * 2) % 11) > 5.5), t.img)[-1]; fio(m, 'fita2', [p(*q) for q in CD], 3.6 * K, torc, False, 7); no_bola(m, 'cabeca', p(0, 1200, 285), 8 * K, *_VM, (0, 1, .1), False, .8); bola('fita3', p(0, 1280, 201), 5 * K, cobre)
def leq(t): t.cor(CR); t.cor(CRE, abs((t.c * 6) % 1 - .5) > .43); t.cor(VM, (t.c < .06) | (t.c > .94)); return t.img
NQ = (.75, 0, -.66); G = chapa(m, 'fita3', [[p(26 * np.sin(g) * r * .66, 1281 + (17 * np.sin(g) * .74 + 16 * np.cos(g) * .4) * r, 200 - r * (30 * np.cos(g) + 4) * (1 - .10 * (i % 2) * (r > .9))) for i, g in enumerate(np.radians(np.linspace(-80, 80, 13)))] for r in (.12, .55, 1)], 3 * K, leq, NQ, False, 2.); forro(m, 'fita3', G, NQ, 4.4 * K, leq, False)
def olho_claro(m, osso, OC, NO, A, B, giro, reto, pele_, iris, nome, longe):
    """Olho com branco nos cantos: folha da cor da pele, maior que o olho, e a abertura inteira do desenho (2A por 2B) dentro dela."""
    from vivo import eixos
    LA, AL = eixos(NO, giro); k = B / .084; s = .135 * k / A; f = lambda v: [round(float(x), 5) for x in v]
    def pinta(t):
        d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ LA / A, d @ AL / B; l = np.clip(1 - abs(u) ** 1.75, 0, 1); t.cor(c1(pele_))
        if not rv.LIMPA: w = (abs(v) < .84 * l) & (abs(u) < .92); t.cor(TINTA, abs(v) < l); t.cor(c1('fffaf2'), w); r = np.hypot((u + .15) / .5, v); t.cor(c1('%02x%02x%02x' % tuple(iris[1])), w & (r < 1)); t.cor(TINTA, w & (r < .5))
        return t.img
    amendoa(m, osso, OC + NO * .001, NO, A * 1.32, B * 1.34, giro, pele_, pele_, '1a1420', (-.022, .0015, .0028, .0042, .0050), oval=True); m.pecas[-1]['pinta'] = pinta; rente(m, OC, NO, A * 1.32, B * 1.34, giro, k, reto, .0040, oval=True); LA, AL = eixos(NO, reto)
    MED = rv.medidas(nome, OC, NO, k, iris=iris, longe=longe); MED['olho'] = [f(OC - LA * .005 * k / s + AL * .006 * k), f(NO), f(LA * s), f(AL)]; return pinta, MED
# ---- movimento: paira, e bate as nadadeiras devagar
anima_voa(m, .22, 10, 1, queda='frente', deita={'cabeca': (4, 14, 12), **par('asa', 0, 0, 34), 'cauda1': (14, 0, 0)}, mexe={'cauda1': (7, 0, 0), 'fita2': (3, 5, 0), 'fita3': (0, 7, 0)}, tempos=dict(espera=3.6, andar=1.9, ataque=1.7, dano=1.1, vitoria=2.2, queda=2.4))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m)
OC = V(*lado(988, 297)); NO = uni(np.cross(V(*lado(982, 297)) - V(*lado(994, 297)), V(*lado(988, 291)) - V(*lado(988, 303)))); NO = NO if NO[0] > 0 else -NO; NO = uni(NO * V(1, .6, 1.5))
pinta, MED = olho_claro(m, 'cabeca', OC, NO, 14 * K, 6.8 * K, 8, 5, _AZ[1], [[170, 240, 208], [84, 190, 158], [36, 128, 112]], 'coroabissal', 8.)
CARAS = rv.caras(dict(abre=.85, bravo=.6, pupila=.6, boca=0, sorriso=0), animado=dict(abre=1.1, bravo=.2, boca=.5), bravo=dict(abre=.9, bravo=1., boca=1.), assustado=dict(abre=1.4, bravo=0, pupila=.45, boca=.5), feliz=dict(boca=0), piscadinha=dict(boca=0), triste=dict(boca=0), desconfiado=dict(abre=.5, boca=0), dormindo=dict(arco=.3, boca=0), ferido=dict(boca=.4))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
