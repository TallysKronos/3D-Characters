"""347 Nimbim, bebe (linha Nimbalio): pipa viva em losango estufado, vareta de bambu na beira com pontas dobradas creme, cabeca em cuia com elmo de meia-lua de dois chifres, olho ciano, boquinha aberta e cordao trancado com lamina de pipa.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=785)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from vivo import *
from voo import anima_voa, molde, poli
from maka import Molde, risco
import rosto_vivo as rv
SV = lambda L, n=2: suave(np.array(L, float), n)
_CR, _VM, _AZ, _BB, _VD = ('fde2c6', 'd4ac88'), ('dc2733', '9c1628'), ('1b315f', '12203d'), ('f8b95e', 'b16841'), ('5fdc9c', '2f8f68')
creme, verm, azul, bambu, verde = (dupla(*c) for c in (_CR, _VM, _AZ, _BB, _VD)); CR, CRE, VM, VME, AZ, AZE, TINTA, GOELA, LING = map(c1, (*_CR, *_VM, *_AZ, '14142c', '5c1420', 'f0706c'))
R = Regua(.0031, 1062, 500); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); I = np.interp; m = Mascote('Nimbim', (1024, 1024), 15000, min_tri=300); M = Molde(m, R)
m.osso('corpo', None, p(0, 1055, 370)); m.osso('cabeca', 'corpo', p(0, 1066, 292)); m.osso('queixo', 'cabeca', p(0, 1020, 304)); m.osso('asa', 'corpo', p(36, 1066, 345), True); m.osso('cauda1', 'cabeca', p(84, 1083, 262)); m.osso('cauda2', 'cauda1', p(150, 1124, 203))
peso = lambda a: degrau(a, 24, 120)
# ---- pano estufado: meia volta da frente ate o meio das costas, com a beira nas varetas
BE = np.array([(262, 24, 1083), (270, 76, 1084), (290, 111, 1088), (312, 146, 1095), (328, 168, 1097), (337, 174, 1097), (347, 166, 1093), (370, 137, 1080), (400, 101, 1065), (440, 50, 1054), (480, 9, 1048), (492, 1, 1047)], float)
YP = [262, 270, 281, 293, 306, 319, 330, 337, 347, 360, 376, 394, 414, 436, 458, 478, 492]
beira = lambda Y: (float(I(Y, BE[:, 0], BE[:, 1])), float(I(Y, BE[:, 0], BE[:, 2])))
xf = lambda Y: float(I(Y, [262, 280, 300, 330, 360, 400, 440, 480, 492], [1072, 1050, 1032, 1014, 1016, 1025, 1033, 1041, 1045])); xb = lambda Y: float(I(Y, [262, 300, 337, 400, 440, 492], [1084, 1080, 1076, 1057, 1051, 1048]))
def pano(a, Y, f=0.): w, xr = beira(Y); return xf(Y) + (xr - xf(Y)) * min(1, abs(a) / w) ** 1.7 - f
F1 = lambda a: I(a, [0, 6, 14, 26, 51, 86, 131, 175], [437, 415, 391, 365, 331, 316, 321, 334]); F2 = lambda a: I(a, [0, 4, 11, 26, 51, 86, 121, 175], [484, 474, 430, 390, 356, 343, 344, 352])
def vela(t):
    Y, a = R.Y(t.y), abs(t.x) / K; f1, f2 = F1(a), F2(a); t.cor(VM); d = Y - f2; t.cor(VME, (d < 5 + 11 * np.sin(np.pi * np.clip((a - 8) / 150, 0, 1))) | (d > I(a, [0, 20, 50, 90, 130, 175], [90, 44, 40, 40, 14, 6]))); t.cor(CR, Y < f2); t.cor(AZ, Y < f1); t.cor(CR, (a < 1.6) & (t.n[..., 2] < 0)); return t.img
G = [[p(w * u, xf(Y) + (xr - xf(Y)) * u ** 1.7, Y) for u in np.linspace(0, 1, 11)] + [p(w * u, xb(Y) + (xr - xb(Y)) * u ** 1.7, Y) for u in (.8, .6, .4, .2, 0)] for Y in YP for w, xr in [beira(Y)]]; Ga = abs(np.array(G)[..., 0]) / K; Wa = np.stack([1 - peso(Ga), peso(Ga)], -1); couro(m, ('corpo', 'asa_E'), G, Wa, vela, 1.9, p(0, 1050, 350))
def cano(L, r, pinta, n=8):
    """Cano (par) que dobra junto com o pano: L = (a, X, Y); r em pontos, um por ponto."""
    P = np.array([p(*q) for q in L]); T = uni(np.gradient(P, axis=0)); A = uni(np.cross(T, V(0, 0, 1))); B = np.cross(T, A); r = np.broadcast_to(np.array(r, float), len(P)) * K; g = np.linspace(0, 2 * np.pi, n + 1); D = A[:, None] * np.cos(g)[None, :, None] + B[:, None] * np.sin(g)[None, :, None]; H = P[:, None] + D * r[:, None, None]; w = peso(np.array(L)[:, 0]); couro(m, ('corpo', 'asa_E'), H, np.repeat(np.stack([1 - w, w], -1)[:, None], n + 1, 1), pinta, 1., tuple(P.mean(0)))
def noz(c, d, r, pinta=bambu): c, d = np.array(c, float), np.array(d, float); d = d / np.linalg.norm(d); cano([c + d * r * h for h in (-1.02, -1, -.62, 0, .62, 1, 1.02)], [0, r * .84, r * 1.06, r * 1.12, r * 1.06, r * .84, 0], pinta)
S = SV([(0, 1086, 262), (40, 1086, 263), (76, 1086, 270), (111, 1090, 290), (146, 1096, 313), (168, 1099, 328)], 2); D = SV([(173, 1099, 340), (137, 1082, 371), (101, 1067, 401), (50, 1056, 441), (9, 1049, 481)], 3); C = np.vstack([S, [(175, 1100, 334)], D]); cano(C, 5.8, bambu)
for q, d in (((101, 1067, 401), (-36, -15, 30)), ((50, 1056, 441), (-42, -9, 37)), ((78, 1086, 271), (35, 4, 18))): noz(q, d, 8.)
elip(m, 'corpo', p(0, 1086, 262), (9 * K, 8.2 * K, 8 * K), bambu, False, 10); m.tubo('corpo', [(*p(0, 1048, 473), 6 * K, 6 * K), (*p(0, 1047, 479), 14 * K, 9 * K), (*p(0, 1047, 483), 12.6 * K, 8.4 * K), (*p(0, 1047, 499), 0, 0)], bambu, 10, livre=True, tampa=False)
# ---- pontas do pano dobradas por cima da vareta
def dobra_(t): t.cor(CR); t.cor(CRE, t.c > .995); return t.img
E = []
for r in (0, .3, .65, 1): E.append([(a, min(pano(min(a, beira(Y)[0]), Y) - 5 - 7 * np.sin(np.pi * c), 1091), Y) for c, a, Y in ((c, *(np.array(A) * (1 - c) + np.array(B) * c)) for c in (0, .33, .67, 1) for A, B in [(np.array((131, 299.)) * (1 - r) + np.array((174, 326)) * r, np.array((135, 347.)) * (1 - r) + np.array((177, 339)) * r)])])
Q = np.array([[p(*q) for q in l] for l in E]); al = almofada(Q, 2.6 * K, (0, 0, 1)); w = peso(abs(al[..., 0]) / K); couro(m, ('corpo', 'asa_E'), al, np.stack([1 - w, w], -1), lambda t: t.cor(CR).img, 1.6, tuple(Q.mean((0, 1))))
VT = np.array([[p(*q) for q in l] for l in ([(172, 1090, 322), (174, 1089, 331), (175, 1090, 341)], [(180, 1099, 323), (181.5, 1099, 332), (179, 1099, 342)], [(170, 1108, 322), (172, 1109, 331), (170, 1107, 341)])]); al = almofada(VT, 2.4 * K, (1, 0, 0)); couro(m, ('corpo', 'asa_E'), al, np.broadcast_to(V(0, 1, 0)[:2], (*al.shape[:2], 2)), creme, 1.4, tuple(VT.mean((0, 1))))
# ---- cabeca em cuia
PF = np.array([(250, 74, 1003, 1080), (257, 79, 998, 1081), (270, 79, 995, 1079), (284, 73, 995, 1064), (298, 58, 993, 1047), (310, 41, 996, 1032), (320, 24, 1001, 1021), (327, 9, 1005, 1014), (331, .6, 1009, 1011)], float); YS = [250, 254, 260, 267, 274, 281, 288, 294, 300, 306, 312, 318, 323, 327, 331]
def forma(Y): return [float(I(Y, PF[:, 0], PF[:, i])) for i in (1, 2, 3)]
nar = lambda a, Y: 4.5 * np.exp(-(a / 7) ** 2 - ((Y - 299) / 5) ** 2)
def frente(a, Y, f=0.): w, fr, bk = forma(Y); q = fr + .72 * (bk - fr); return p(a, q - (q - fr) * max(0, 1 - (abs(a) / w) ** 2) ** .5 - f - nar(a, Y), Y)
def meio(Y):
    w, fr, bk = forma(Y); q = fr + .72 * (bk - fr); o = []
    for g in np.linspace(0, np.pi, 19): a = w * np.sin(g) if 0 < g < 3.14 else 0; o.append(p(a, q - ((q - fr) if np.cos(g) > 0 else (bk - q)) * np.cos(g) - nar(a, Y) * (np.cos(g) > 0), Y))
    return o
azulV = lambda a, Y: a < I(Y, [197, 204, 214, 226, 243, 262, 282, 283], [34, 45, 50, 51, 42, 18, .5, -1])
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1052; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.62) | ~f & (Y > 262)); t.cor(AZ, f & azulV(a, Y)); t.cor(AZ, risco(a, Y, [(52, 262, .5), (62, 262, 2.4), (78, 260, 3.4)])); t.cor(VM, f & risco(a, Y, [(43, 301.5, .4), (48.5, 298.8, 2.3), (54.5, 295.4, .4)]))
    u = f & (Y > 304.5) & (Y < 319) & (a < 13.4 * np.clip(1 - ((Y - 304.5) / 14.2) ** 1.5, 0, 1)); t.cor(GOELA, u); t.cor(LING, u & (np.hypot(a / 8.4, (Y - 318) / 7) < 1)); t.cor(TINTA, f & (Y < 306.5) & risco(a, Y, [(0, 303.6, .5), (5, 304.6, .8), (14.6, 302.6, .4)])); return t.img
couro(m, ('cabeca',), [meio(Y) for Y in YS], np.ones((len(YS), 19, 1)), pele, 2.6, p(0, 1040, 280))
chapa(m, 'queixo', [[frente(s * 14.4 * np.sqrt(1 - (r * .96) ** 2.2), 304 + 16.6 * r, -1.6 if abs(s) == 1 or r in (0, 1) else .8) for s in (-1, -.8, -.5, -.25, 0, .25, .5, .8, 1)] for r in (0, .09, .25, .45, .65, .82, .92, 1)], 1. * K, lambda t: t.cor(CR).img, (0, 0, 1), False, 1.6)
# ---- elmo de meia-lua: frente estufada, chao do vao e costas
RI = SV([(0, 993, 270), (24, 995, 264), (47, 1002, 259), (72, 1024, 256), (92, 1052, 255), (107, 1082, 258)], 3)[[0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 15]]; UP = np.array([(0, 1020, 236), (10, 1021, 235.5), (21, 1026, 231.5), (30, 1036, 224), (34, 1046, 215), (31, 1059, 206), (17, 1080, 196.5), (34, 1082, 199), (52, 1083, 207), (68, 1083, 217), (82, 1083, 229), (95, 1083, 243), (107, 1083, 258)], float); 
def cap(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(AZ, azulV(a, Y)); t.cor(CR, (a < 8.5 - .45 * (Y - 232)) & (Y < 250)); return t.img
FR = [[p(*(np.array(a) * (1 - r) + np.array(b) * r + np.array((3 * min(1, a[0] / 40), -10, -9)) * np.sin(np.pi * r) * min(1, np.linalg.norm(np.array(b) - a) / 40))) for a, b in zip(RI, UP)] for r in (0, .12, .3, .5, .7, .88, 1)]
MEIO = {3: (30, 240), 4: (38, 233), 5: (43, 226), 6: (43, 214), 7: (54, 224)}      # nas costas, cada coluna contorna o chifre por fora: o vao fica redondo dos dois lados
def desce(i, b, r):
    c = np.array((104 * i / 12, 1087, 258.)); a0 = np.array((b[0], max(b[1], 1083), b[2])); q = MEIO.get(i); d = np.array((q[0], 1088, q[1])) if q else (a0 + c) / 2 + (0, 3, 0); return a0 * (1 - r) * (1 - 2 * r) + d * 4 * r * (1 - r) + c * r * (2 * r - 1)
TR = [[p(*desce(i, b, r)) for i, b in enumerate(UP)] for r in (0, .25, .5, .75, 1)]
def cap2(t): t.cor(CR); Y, a = R.Y(t.y), abs(t.x) / K; t.cor(CRE, t.n[..., 1] < -.4); t.cor(AZ, (R.X(t.z) > 1062) & (a < I(Y, [197, 215, 240, 259], [22, 34, 16, 4]))) if t is None else None; t.cor(AZ, azulV(a, Y) & (Y < 243)); return t.img
couro(m, ('cabeca',), FR, np.ones((7, 13, 1)), cap, 2.4, p(0, 1062, 246)); couro(m, ('cabeca',), [FR[-1]] + TR, np.ones((6, 13, 1)), cap2, 1.6, p(0, 1040, 262))
# ---- cordao e lamina de pipa
CD = SV([(84, 1083, 258), (86, 1085, 240), (97, 1093, 223), (119, 1107, 210), (146, 1122, 203), (174, 1138, 197)], 3); M.no('cauda1', (84, 1083, 262), (.1, 1, -.1), 8.4, verde, False, 3); n = len(CD); M.tranca('cauda1', CD[:10], 6.4, (azul, creme), 6); M.tranca('cauda2', CD[9:], 6.4, (azul, creme), 4); M.no('cauda2', (178, 1141, 195), (.82, .3, -.5), 7.6, verde, False, 3)
B0, L1, TP, R1 = (np.array(q, float) for q in ((182, 1144, 194), (178, 1146, 162), (233, 1200, 127), (217, 1181, 181)))
def lam_(t): t.cor(VM); t.cor(CR, (t.beira > 4.6 * K) & (t.c > .16)); t.cor(VME, t.c > .998); return t.img
chapa(m, 'cauda2', [[p(*(a * (1 - c) + b * c)) for c in (0, .25, .5, .75, 1)] for a, b in [(B0 + (L1 - B0) * .06, B0 + (R1 - B0) * .06), (B0 + (L1 - B0) * .5, B0 + (R1 - B0) * .5), (L1, R1), (L1 + (TP - L1) * .5, R1 + (TP - R1) * .5), (L1 + (TP - L1) * .97, R1 + (TP - R1) * .97)]], 4.4 * K, lam_, (.3, .3, 1), False, 2.4)
# ---- movimento: paira, ondula o pano e mergulha
anima_voa(m, .10, bate=11., ritmo=2, golpe='mergulho', queda='costas', mexe={'cauda1': (1, 0, 4), 'cauda2': (2, 0, 5)}, extra=dict(espera={'cauda1': (6, 0, 0)}))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); EA, EY = 34, 281; f = frente; NO = uni(np.cross(V(*f(EA + 6, EY)) - V(*f(EA - 6, EY)), V(*f(EA, EY - 6)) - V(*f(EA, EY + 6)))); NO = uni(NO * V(.9, .4, 1.1)); OC = V(*f(EA, EY)) + NO * 1.8 * K; print('olho', OC, NO)
def olho_claro(m, osso, OC, NO, A, B, giro, reto, pele_, iris, nome, longe):
    """Olho com branco nos cantos: folha da cor da pele, maior que o olho, e a abertura inteira do desenho (2A por 2B) dentro dela."""
    from vivo import eixos
    LA, AL = eixos(NO, giro); k = B / .084; s = .092 * k / A; f = lambda v: [round(float(x), 5) for x in v]
    def pinta(t):
        d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ LA / A, d @ AL / B; l = np.sqrt(np.clip(1 - u * u, 0, 1)); t.cor(c1(pele_))
        if not rv.LIMPA: w = (abs(v) < .84 * l) & (abs(u) < .94); t.cor(TINTA, abs(v) < l); t.cor(c1('fffaf2'), w); r = np.hypot((u + .1) / .62, v); t.cor(c1('%02x%02x%02x' % tuple(iris[1])), w & (r < 1)); t.cor(TINTA, w & (r < .5))
        return t.img
    amendoa(m, osso, OC + NO * .001, NO, A * 1.32, B * 1.34, giro, pele_, pele_, '14142c', (-.022, .0015, .0028, .0042, .0050), oval=True); m.pecas[-1]['pinta'] = pinta; rente(m, OC, NO, A * 1.32, B * 1.34, giro, k, reto, .0040, oval=True); LA, AL = eixos(NO, reto)
    MED = rv.medidas(nome, OC, NO, k, iris=iris, longe=longe); MED['olho'] = [f(OC - LA * .005 * k / s + AL * .006 * k), f(NO), f(LA * s), f(AL)]; return pinta, MED
pinta, MED = olho_claro(m, 'cabeca', OC, NO, 17 * K, 12 * K, 24, 15, _CR[0], [[96, 236, 240], [24, 186, 204], [10, 92, 124]], 'nimbim', 4.6)
yb = float(R.p(0, 0, 304.5)[1]); MED['boca'] = dict(y=round(yb, 4), z=round(float(frente(0, 304.5)[2]), 4), l=round(13 * K, 4), fim=round(float(frente(0, 304.5, -9)[2]), 4), k=.05, teto=round(yb, 4), pintada=0)
CARAS = rv.caras(dict(abre=1.15, bravo=.35, pupila=.9, boca=.8, sorriso=0), feliz=dict(boca=.95, arco=.9, bravo=0, sorriso=0), animado=dict(abre=1.3, boca=1., sorriso=0), bravo=dict(abre=1.05, bravo=1., boca=.6, sorriso=0), assustado=dict(abre=1.35, bravo=0, pupila=.6, boca=.6), piscadinha=dict(abre=1.15, boca=.8, sorriso=0), triste=dict(abre=1., boca=0), dormindo=dict(boca=0, arco=.6, bravo=-.3), desconfiado=dict(abre=.6, boca=0), ferido=dict(boca=.5))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
