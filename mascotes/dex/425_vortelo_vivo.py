"""425 Vortelo, crianca Agua (linha Vortentaculo): polvo roxo de testa redonda com duas ondas creme em "2", mascara creme de barra em pontas, aro de palha com duas cristas dobradas, corneta de um lado so, medalha com rabicho e oito bracos de onda creme, avesso laranja e selos de corda. A arte mostra a boca aberta.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=829)."""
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
R = Regua(.0040, 1080, 491); K = R.k; m = Mascote('Vortelo', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; TINTA, BOCA, LING, ROSA = map(c1, ('1c0c22', '3a1020', 'f0827c', 'd873b4'))
m.osso('corpo', None, p(0, 1075, 400)); m.osso('cabeca', 'corpo', p(0, 1075, 388)); m.osso('queixo', 'cabeca', p(0, 1064, 370)); m.osso('cauda1', 'cabeca', p(50, 1099, 268)); m.osso('cauda2', 'cauda1', p(57, 1118, 238)); m.osso('cauda3', 'cauda2', p(79, 1157, 217))
B = Bola(P, [(277, 1080, 1084, 0), (280, 1064, 1100, 21), (288, 1046, 1116, 39), (301, 1030, 1133, 54), (318, 1018, 1146, 67), (335, 1012, 1152, 73), (352, 1010, 1153, 75), (368, 1010, 1149, 73), (382, 1010, 1140, 68), (393, 1014, 1124, 56), (400, 1030, 1104, 36), (404, 1060, 1080, 0)])
C = Face(P, B, (376, 12, 15), 3.); OV, KO = [], 188 * K
MA = ([0, 8, 17, 27, 40, 52, 60, 68, 78], [366, 368, 378, 385, 387, 382, 379, 383, 380])
def cara(t):
    X, Y, x = R.X(t.z), R.Y(t.y), t.x / K; a = abs(x); fr = X < 1076; t.cor(RO); t.cor(ROE, (t.n[..., 1] < -.55) | ~fr & (abs((np.degrees(np.arctan2(x, X - 1080)) / 26) % 1 - .5) < .035)); t.cor(ROSA, fr & (np.hypot((a - 54) / 9, (Y - 378) / 8) < 1)); t.cor(CR, fr & (anzol(x, Y, -33, 322, 17) | anzol(x, Y, 33, 322, 17)))
    t.cor(CR, fr & risco(a, Y, [(11, 366, .4), (17, 352, 2.4), (30, 343, 3.6), (46, 346, 4.6), (58, 358, 4), (68, 374, 1.6), (72, 382, .2)])); t.cor(CR, fr & ((Y > np.interp(a, *MA)) | (Y > 388))); C.boca(t, X, Y, a, 1050, TINTA, BOCA, LING); t.cor(CR, (X < 1050) & (np.hypot((x + 7) / 1.8, 1) < 1.2) & (Y > C.bt(a)) & (Y < C.bt(a) + 4.2 - 2 * abs(x + 7))); olho_solto(t, OV, KO, '2aa6e6', '1c0c22'); return t.img
B.pele('cabeca', cara, 32, 2.8); C.tampa(lambda t: t.cor(CR).img)
# ---- barra da mascara em pontas
ZA = SV([(-88, 374), (-78, 384), (-68, 390), (-56, 386), (-46, 400), (-34, 390), (-20, 392), (0, 407), (20, 392), (34, 390), (46, 400), (56, 386), (68, 390), (78, 384), (88, 374)], 1); G = []
for r in (0, .5, 1):
    l = []
    for a, Y in ZA: y0 = 374 if abs(a) > 60 else 388 if abs(a) > 30 else 393; y = y0 * (1 - r) + Y * r; b = a * (1 - r) * .84 + a * r if abs(a) > 60 else a; g = B.ang(np.clip(b, -.97 * B.v(min(y, 391), 3), .97 * B.v(min(y, 391), 3)), min(y, 391)); q = np.array(B.pt(g, min(y, 391), -2.5 + 4.5 * r)); q[2] = y; q[0] = q[0] if abs(a) < 60 else q[0] + np.sign(a) * 9 * r; l.append(p(*q))
    G.append(l)
chapa(m, 'cabeca', G, 2.6 * K, lambda t: (t.cor(CR), t.cor(CRE, t.r > .9), t.img)[-1], (0, -.2, 1), False, 2.4)
# ---- aro, cristas dobradas e corneta
AR = SV([(-79, 1120, 352), (-77, 1106, 332), (-67, 1086, 309), (-44, 1066, 287), (0, 1056, 274), (44, 1066, 287), (67, 1086, 309), (77, 1106, 332), (79, 1120, 352)], 3); P.fio('cabeca', [tuple(q) for q in AR], 5, lambda t: (t.cor(BA), t.cor(BAE, (t.n[..., 1] < -.3) | (abs((t.v * 9) % 1 - .5) < .025)), t.img)[-1], False, 9, False)
def cri(t): t.cor(RO); t.cor(LA, t.r > .60 + .10 * t.c); return t.img
def dob(t): t.cor(ROE); t.cor(LAE, t.r > .93); return t.img
def crista(A, D): gr = lambda L: [[p(*(np.array(a) * (1 - r) + np.array(b) * r + np.array((0, -5 * np.sin(np.pi * r), 0)))) for a, b in L] for r in (0, .3, .6, .85, 1)]; chapa(m, 'cabeca', gr(A), 3 * K, cri, (0, .1, 1), False, 2.2); chapa(m, 'cabeca', gr(D), 3 * K, dob, (1, 0, .3), False, 1.8)
crista([((-50, 1072, 292), (-64, 1080, 259)), ((-40, 1066, 286), (-46, 1074, 249)), ((-28, 1066, 281), (-27, 1076, 242)), ((-18, 1070, 278), (-8, 1086, 237))], [((-18, 1070, 278), (-8, 1086, 237)), ((-10, 1086, 279), (-3, 1098, 252)), ((-8, 1098, 281), (0, 1104, 270))])
crista([((2, 1068, 278), (12, 1078, 260)), ((12, 1066, 279), (24, 1078, 250)), ((22, 1068, 282), (38, 1082, 245)), ((30, 1072, 285), (56, 1092, 248))], [((30, 1072, 285), (56, 1092, 248)), ((34, 1086, 286), (47, 1098, 262)), ((36, 1098, 287), (42, 1104, 274))])
c = V(*p(66, 1096, 352)); d = uni(V(1, -.06, .80)); elip(m, 'cabeca', p(68, 1098, 352), (20 * K, 21 * K, 22 * K), roxo, False, 12)
def cor_(t): t.cor(RO); q = t.v > .34; t.cor(CR, q); t.cor(CRE, q & (t.n[..., 1] < -.4)); t.cor(ROE, t.v > .72); t.cor(TINTA, t.v > .86); return t.img
m.tubo('cabeca', [(*(c + d * h * K), r * K, r * K) for h, r in ((6, 15), (20, 23), (30, 30), (33, 29), (32, 22), (18, 11), (16, 0))], cor_, 4, (0, .25, 1), livre=True, tampa=False, tang=[tuple(d)] * 7, dens=2.4)
# ---- medalha com pingente e rabicho
c = V(*p(50, 1094, 278)); n = uni(V(.55, .35, .75)); selo(P, 'cabeca', c, n, 10.5, False); P.fio('cabeca', [(50, 1090, 286), (48, 1082, 295), (47, 1078, 304)], 3.8, creme, False, 7, 2)
rabicho(P, ('cauda1', 'cauda2', 'cauda3'), [(50, 1099, 269), (52, 1105, 252), (57, 1117, 239), (68, 1137, 231), (79, 1157, 217)], 4.4, (52, 60), (33, 9))
# ---- oito bracos
for i, L, o, g, selos in ((1, [(12, 1034, 392, 12, 11), (24, 1026, 412, 21, 16), (36, 1024, 438, 29, 18), (45, 1028, 460, 23, 14), (46, 1034, 477, 12, 8), (44, 1040, 491, 0, 0)], (0, .2, 1), (.46, 76, 16), ()),
    (2, [(30, 1056, 390, 13, 12), (60, 1068, 402, 20, 18), (90, 1084, 411, 22, 19), (114, 1100, 425, 18, 15), (125, 1112, 443, 10, 8), (119, 1118, 460, 0, 0)], (0, .8, .7), (.42, 78, 13), ((.62, 170, 10.5),)),
    (3, [(46, 1082, 388, 12, 11), (78, 1100, 380, 15, 14), (103, 1118, 363, 16, 14), (125, 1136, 352, 15, 13), (142, 1150, 360, 9, 7), (148, 1158, 379, 0, 0)], (0, 1, .4), (.52, 78, 10), ((.72, 172, 8.5),)),
    (4, [(48, 1114, 376, 11, 10), (66, 1130, 346, 14, 13), (80, 1144, 319, 13, 12), (95, 1156, 303, 9, 8), (108, 1164, 300, 5, 5), (118, 1170, 309, 0, 0)], (0, .25, 1), (.55, 78, 9), ())):
    comp = sum(np.hypot(*(np.array(a[:3:2]) - np.array(b[:3:2]))) for a, b in zip(L, L[1:])); T = Tenta(P, i, L, onda(comp, gancho=g, meia=max(q[3] for q in L) * 2.4), o, dens=2.2)
    for q in selos: T.selo(*q)
anima_polvo(m, 250 * K, mexe={'cauda1': (2, 3, 3), 'cauda2': (4, 6, 0), 'cauda3': (5, 9, 4)})
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = B.plano(37, 366); OV[0] = OV[0] + OV[1] * .6 * K; print('olho', OV)
MED = rv.medidas('vortelo', OV[0], OV[1], KO, C.medida(), iris=[[140, 220, 255], [54, 170, 236], [16, 92, 170]], longe=4.6); MED['olho'] = plano(OV, 3)
CARAS = rv.caras(dict(abre=2.15, bravo=0, pupila=.8, boca=1., sorriso=.3), feliz=dict(boca=1.), animado=dict(boca=1.), bravo=dict(bravo=1.3, boca=.8), assustado=dict(boca=.6, bravo=0, pupila=.6), triste=dict(bravo=0), dormindo=dict(arco=.4), ferido=dict(boca=.5))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2, tudo=True))
