"""426 Vortentaculo, adulto Agua: polvo-capitao de cabeca em cunha que abre num chapeu de tres andares (aba em zigue-zague, faixa magenta e crista-vela anil de beira laranja em degraus), mascara creme de presas, olhos azuis estreitos, corneta de um lado so, medalha com rabicho e oito bracos grossos com aros de corda, punhos laranja e selos. A arte nao mostra boca.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=803)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni, vira
from cavaleiro_vivo import *
from feras import *
from cenas import *
from corpos import *
from anima import cena, S
from vivo import *
from maka import Molde, risco
from canino_vivo import corpo, perna, olho_solto, plano, mecha
from potro import casco
from voo import poli, molde, anima_voa
from preguica import Peles, SV
import rosto_vivo as rv
from tiras import *
from polvo import *
R = Regua(.0083, 1065, 437); K = R.k; I = np.interp; m = Mascote('Vortentaculo', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; TINTA, MG, MGE, LIL = map(c1, ('1c0c22', 'b444b0', '8a2c8c', '7a3aa6'))
m.osso('corpo', None, p(0, 1062, 330)); m.osso('cabeca', 'corpo', p(0, 1062, 312)); m.osso('cauda1', 'cabeca', p(66, 1099, 202)); m.osso('cauda2', 'cauda1', p(88, 1118, 192)); m.osso('cauda3', 'cauda2', p(114, 1144, 185))
B = Bola(P, [(262, 1012, 1096, 52), (272, 1006, 1092, 47), (284, 1002, 1088, 44), (296, 1000, 1086, 45), (306, 1001, 1084, 47), (316, 1006, 1082, 46), (326, 1016, 1078, 40), (336, 1030, 1070, 27), (343, 1048, 1054, 0)]); B.Q[0, 3:] = 52
N = 32; gs = np.linspace(-np.pi, np.pi, N + 1); OV, KO = [], 108 * K
def lente(g, wE, wD, Xf, Xb, Xp, yf, yb, e=1.4):
    """Anel em lente com bicos dos lados: Xf, Xb = frente e costas no meio; Xp = X dos bicos; yf, yb = alturas pela largura."""
    s = np.sin(g); a = s * (wE if s >= 0 else wD); f = np.cos(g) >= 0; k = 1 - abs(s) ** e; return a, Xp + ((Xf if f else Xb) - Xp) * k, float((yf if f else yb)(a))
ZIG = lambda a: I(a, [-58, -40, -20, 0, 20, 40, 66, 100], [243, 246, 257, 241, 257, 243, 239, 249]); ABA = lambda a: I(a, [-58, 0, 40, 100], [243, 234, 232, 249]); TOPO = lambda a: I(a, [-60, -32, 0, 30, 60, 84], [241, 231, 222, 217, 216, 222])
VELA = lambda a: I(a, [-82, -66, -49, -46, -34, -31, -20, -13, 10, 40, 66], [229, 217, 208, 200, 196, 188, 184, 174, 168, 165, 166])
aba = [lente(g, 100, 58, 1008, 1134, 1072, ZIG, ABA) for g in gs]; faixa = [lente(g, 84, 60, 1034, 1116, 1078, TOPO, TOPO) for g in gs]; base = np.array([B.pt(g, 262) for g in gs]); aba, faixa = np.array(aba), np.array(faixa)
fora = lambda A, k, dy: np.array([(a * k, 1072 + (X - 1072) * k, Y + dy) for a, X, Y in A])
# ---- cabeca: face e abertura ate a aba
def cara(t):
    X, Y, x = R.X(t.z), R.Y(t.y), t.x / K; a = abs(x); fr = X < 1060; an = np.degrees(np.arctan2(a, 304 - Y)); t.cor(RO); t.cor(ROE, (t.n[..., 1] < -.5) & (Y > 262) | ~fr & (abs((x / np.maximum(300 - Y, 8) * 2.2) % 1 - .5) < .04))
    q = fr & (Y < 286) & (an < 40); t.cor(IN, q); t.cor(LIL, q & ((an < 5) | (abs(an - 17) < 3.4) | (abs(an - 30) < 2.4)))
    c = Y > I(a, [0, 5, 12, 22, 30, 38, 50], [312, 306, 299, 303, 302, 297, 291]); c = np.where(fr, c, Y > 324); t.cor(CR, c); t.cor(CRE, c & (t.n[..., 1] < -.62)); t.cor(CR, fr & risco(a, Y, [(4, 301, .3), (10, 294, 1.6), (20, 286, 1.7), (30, 281, 1.4), (35, 271, .2)])); olho_solto(t, OV, KO, '2aa6d6', '1c0c22'); return t.img
lisa = np.c_[aba[:, :2], [ABA(a) + 7 for a in aba[:, 0]]]; meio_ = aba * .5 + lisa * .5; G = [fora(aba, .985, .5), meio_ * .74 + base * .26, lisa * .38 + base * .62, base] + [[B.pt(g, Y) for g in gs] for Y in B.Q[1:, 0]]; aneis(P, 'cabeca', G, cara, 2.8)
# ---- faixa magenta sobre a aba, de beira laranja e zigue-zague creme
def fx(t):
    X, Y, x = R.X(t.z), R.Y(t.y), t.x / K; fr = X < 1074; t.cor(MG); t.cor(MGE, t.n[..., 1] < -.3); t.cor(CR, (t.r < .46) & fr | fr & anzol(x, Y, 20, 235, 9)); t.cor(LA, (t.r < .27) | (t.r > .86)); t.cor(LAE, (t.r < .27) & (t.n[..., 1] < -.3)); return t.img
a0, a1 = fora(aba, 1.035, 1.5), fora(faixa, 1., 0); aneis(P, 'cabeca', [fora(aba, .93, -1.5), a0, a0 * .86 + a1 * .14, a0 * .55 + a1 * .45 + np.array((0, 0, 1.5)), a0 * .2 + a1 * .8, a1, a1 * .93 + np.array((0, 1074 * .07, 224 * .07 + 1.))], fx, 2.6)
# ---- crista-vela
def cv(t):
    Y, x = R.Y(t.y), t.x / K; fr = t.n[..., 2] > 0; t.cor(IN); t.cor(RO, (x < -30 + .2 * (Y - 200))); t.cor(CR, fr & (anzol(x, Y, -1, 213, 9.5) | anzol(x, Y, 27, 197, 14))); t.cor(LA, Y < VELA(x) + 7 - 5 * np.clip((x - 48) / 18, 0, 1)); return t.img
G = []
for r in (0, .3, .6, .82, 1):
    l = []
    for g in gs:
        s, c = np.sin(g), np.cos(g); a0_ = s * (50 if s >= 0 else 54); a1_ = -8 + s * 74; b = a0_ * (1 - r) + a1_ * r - 9 * np.sin(np.pi * r) * (s > 0) * s; y0, y1 = TOPO(a0_) + 6, VELA(a1_); Y = y0 * (1 - r) + y1 * r; l.append((b, 1062 + (232 - Y) * .55 + 14 * abs(s) - np.sign(c) * abs(c) ** .8 * (20 * (1 - r) ** .7 + 1.6), Y))
    G.append(l)
aneis(P, 'cabeca', G, cv, 2.6)
# ---- mascara de presas e bico
G = []
for r in (0, .5, 1): G.append([(lambda q: p(q[0] * (1 + .05 * r), q[1] - 2 * r, y * r + 308 * (1 - r)))(B.pt(B.ang(np.clip(a, -44, 44), 312), 312, -2.5 + 5 * r)) for a, y in ((-44, 316), (-37, 313), (-30, 311), (-23, 318), (-16, 325), (-9, 317), (0, 322), (9, 317), (16, 325), (23, 318), (30, 311), (37, 313), (44, 316))])
chapa(m, 'cabeca', G, 3 * K, lambda t: (t.cor(CR), t.cor(CRE, t.r > .88), t.img)[-1], (0, -.1, 1), False, 2.4)
chapa(m, 'cabeca', [[p(a * w, 1006 + 3 * abs(a) / 8 + (Y - 316) * .5, Y) for a in (-13, -7, 0, 7, 13)] for Y, w in ((314, 1.), (330, 1.), (340, .7), (347, .12))], 6 * K, lambda t: (t.cor(CRE), t.cor(CR, abs(t.c - .5) < .22), t.img)[-1], (0, 0, 1), False, 2.2)
selo(P, 'cabeca', V(*p(0, 1086.5, 303)), V(0, 0, -1), 12, False)
# ---- corneta do lado D
c = [V(*p(*q)) for q in ((-34, 1040, 287), (-50, 1038, 280), (-60, 1034, 273), (-66, 1031, 270))]; d = uni(V(-1, .18, .45)); e_ = c[-1]
def ct(t): t.cor(RO); t.cor(ROE, t.n[..., 1] < -.4); q = t.v > .50; t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.4)); t.cor(ROE, t.v > .80); t.cor(TINTA, t.v > .90); return t.img
L = [(c[0], 11), (c[1], 10), (c[2], 11), (e_, 13), (e_ + d * 10 * K, 20), (e_ + d * 13 * K, 19.4), (e_ + d * 11 * K, 14), (e_ + d * 1 * K, 8), (e_, 0)]; m.tubo('cabeca', [(*q, r * K, r * K) for q, r in L], ct, 5, (0, .3, 1), livre=True, tampa=False, tang=[tuple(d)] * 9, dens=2.2)
# ---- medalha com pingentes e rabicho
selo(P, 'cabeca', V(*p(64, 1086, 208)), V(.45, .25, .85), 10, False)
for L in ([(58, 1083, 214), (50, 1076, 220), (42, 1070, 226)], [(63, 1082, 217), (60, 1078, 226), (55, 1074, 234)]): P.fio('cabeca', L, 3., creme, False, 7, 2)
rabicho(P, ('cauda1', 'cauda2', 'cauda3'), [(66, 1094, 203), (76, 1106, 195), (90, 1120, 192), (104, 1134, 190), (114, 1144, 184)], 4.6, (48, 44), (17, 14))
# ---- oito bracos com aros de corda, punhos e selos
aro = lambda t: (t.cor(CR), t.cor(CRE, (t.n[..., 1] < -.35) | (t.v < .12)), t.img)[-1]; pun = lambda t: (t.cor(LA), t.cor(LAE, (t.n[..., 1] < -.35) | (t.v < .16)), t.img)[-1]
for i, L, o, g, selos, aros, punho in ((1, [(15, 1022, 314, 9, 9), (19, 1012, 334, 11, 11), (31, 1006, 352, 17, 16), (53, 1004, 367, 21, 19), (74, 1012, 386, 20, 17), (83, 1030, 405, 14, 12), (77, 1056, 422, 7, 6), (62, 1084, 437, 0, 0)], (.25, .35, 1), (.52, 78, 14), ((.50, 168, 9),), (.08,), .22),
    (2, [(38, 1046, 312, 9, 9), (60, 1052, 319, 12, 12), (84, 1060, 327, 18, 17), (112, 1070, 339, 21, 19), (136, 1080, 358, 19, 17), (147, 1090, 378, 13, 11), (140, 1100, 394, 7, 6), (118, 1110, 408, 0, 0)], (0, .8, .7), (.55, 78, 14), ((.56, 170, 9),), (.10,), .30),
    (3, [(42, 1078, 306, 8, 8), (76, 1092, 308, 10, 10), (104, 1106, 303, 12, 11), (126, 1118, 293, 12, 11), (146, 1130, 291, 9, 8), (158, 1140, 302, 5, 4), (160, 1146, 319, 0, 0)], (0, 1, .5), (.52, 78, 8), ((.60, 170, 7.4),), (.10, .36), None),
    (4, [(44, 1090, 300, 8, 8), (76, 1106, 288, 9.6, 9), (96, 1118, 264, 10, 10), (118, 1130, 244, 10, 10), (131, 1140, 222, 10, 9), (128, 1146, 203, 8.4, 8), (114, 1150, 193, 6, 5), (99, 1152, 193, 3.4, 3), (87, 1153, 204, 0, 0)], (0, .2, 1), (.50, 70, 8), ((.56, 160, 7),), (.10, .34, .74), None)):
    comp = sum(np.hypot(*(np.array(a[:3:2]) - np.array(b[:3:2]))) for a, b in zip(L, L[1:])); T = Tenta(P, i, L, onda(comp, gancho=g, meia=max(q[3] for q in L) * 2.4), o, dens=2., v=2 if i < 4 else 2)
    for q in selos: T.selo(*q)
    for q in aros: T.argola(q, 4.4, aro, 1.8, 3 if q == aros[0] else 2)
    if punho: T.argola(punho, 11, pun, 2.8, 1)
anima_polvo(m, 270 * K, g=.8, cab=.8, queda=20, mexe={'cauda1': (2, 3, 3), 'cauda2': (4, 6, 0), 'cauda3': (5, 9, 4)}, tempos=dict(espera=3., andar=1.2, ataque=1.4))
rv.separa_forro(m); rv.margem(m); OV[:] = B.plano(20, 294, 4); OV[0] = OV[0] + OV[1] * .4 * K; print('olho', OV)
MED = rv.medidas('vortentaculo', OV[0], OV[1], KO, iris=[[150, 226, 250], [60, 176, 222], [16, 96, 150]], longe=5.); MED['olho'] = plano(OV, 20)
CARAS = rv.caras(dict(abre=1.1, bravo=1., pupila=.6, boca=0, sorriso=0), bravo=dict(bravo=1.4), assustado=dict(abre=1.6, bravo=.1), triste=dict(bravo=.1), animado=dict(bravo=.4), dormindo=dict(arco=.2))
for c_ in CARAS.values(): c_['boca'] = 0      # a arte nao mostra boca
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2, tudo=True))
