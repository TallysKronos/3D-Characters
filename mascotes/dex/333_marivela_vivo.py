"""333 Marivela, crianca (linha Alvorraia): arraia-pipa creme em forma de pera, orelhas redondas de ponta coral, faixa verde na testa, redemoinhos coral e verde na barriga, asas de pano com vareta de bambu e beira em degraus, nos verdes, tranca de tres cabos e leque. A arte mostra a boquinha aberta com lingua: o queixo e uma tampa creme que escorrega para dentro do peito.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=867)."""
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
_CR, _CO, _VD, _RX, _BB = ('fdeddb', 'd9b8a4'), ('fb6a68', 'b8434a'), ('22c4b4', '1d7d74'), ('4c2c82', '2e1953'), ('f3cb98', 'b0804e')
creme, coral, verde, roxo, bambu = (dupla(*c) for c in (_CR, _CO, _VD, _RX, _BB)); CR, CRE, CO, COE, VD, VDE, RX, RXE, BB, BBE, TINTA, GOELA, LING = map(c1, (*_CR, *_CO, *_VD, *_RX, *_BB, '1c1024', '8c2430', 'f5686a'))
R = Regua(.0046, 1118, 402); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Marivela', (1024, 1024), 15000, min_tri=300); M = Molde(m, R)
m.osso('corpo', None, p(0, 1112, 230)); m.osso('cabeca', 'corpo', p(0, 1112, 226)); m.osso('queixo', 'cabeca', p(0, 1112, 180)); m.osso('orelha', 'cabeca', p(20, 1101, 178), True); m.osso('asa', 'cabeca', p(47, 1126, 202), True); m.osso('cauda1', 'cabeca', p(0, 1120, 280)); m.osso('cauda2', 'cauda1', p(0, 1121, 334))
def curva(L): return lambda u, v: risco(u, v, SV(L, 3))
# ---- corpo em pera, inteiro (os redemoinhos sao um de cada lado)
PF = np.array([(170, 3, 1106, 1120), (171.5, 12, 1097, 1127), (175, 21, 1088, 1133), (181, 29, 1080, 1139), (189, 36, 1073, 1144), (197, 41, 1067, 1148), (204, 44.5, 1064, 1150), (211, 44.5, 1067, 1151), (219, 42.5, 1074, 1152), (229, 41, 1081, 1152), (240, 39, 1083, 1150), (251, 34, 1087, 1146), (261, 26, 1094, 1140), (270, 17, 1103, 1133), (277, 9, 1111, 1128), (281, 3, 1116, 1124)], float); YS = [170, 172, 176, 182, 190, 198, 204, 210, 217, 226, 236, 247, 258, 268, 276, 281]
def forma(Y): return [float(np.interp(Y, PF[:, 0], PF[:, i])) for i in (1, 2, 3)]
def frente(a, Y, f=0.): w, fr, bk = forma(Y); q = fr + .55 * (bk - fr); return p(a, q - (q - fr) * max(0, 1 - (abs(a) / w) ** 2.2) ** .5 - f, Y)
def anel(Y):
    w, fr, bk = forma(Y); q = fr + .55 * (bk - fr); L = []
    for g in np.linspace(-np.pi, np.pi, 29): s, c = np.sin(g), np.cos(g); L.append(p(w * np.sign(s) * abs(s) ** .92, q - ((q - fr) if c > 0 else (bk - q)) * np.sign(c) * abs(c) ** .92, Y))
    return L
FT = [curva(L) for L in ([(-8, 273, 1), (-17, 260, 3.6), (-21, 249, 4.4), (-15, 241, 3.8), (-7, 243, 3), (-5, 249, .8)], [(1, 273, 1.4), (6, 262, 3.2), (15, 255, 4.4), (23, 247, 4.2), (23, 240, 3), (16, 239, 2), (13, 243, .6)])]
def pele(t):
    X, Y, x = R.X(t.z), R.Y(t.y), t.x / K; a = abs(x); f = X < 1108; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.5) & (Y > 243 + .010 * x * x) | (X > 1140) & (Y > 214))
    b = np.interp(a, [0, 5, 10, 15, 20, 34], [188, 187.5, 184, 179, 177.5, 174]); q = (Y < b) & (X < 1120); t.cor(VD, q); t.cor(CR, q & f & (np.hypot(a / 7.5, (Y - 176) / 4.2) < 1)); t.cor(VD, q & f & (np.hypot(a / 3.4, (Y - 174) / 4) < 1))
    for Y0, a0, a1 in ((207.5, 30, 42), (214, 30, 40)): t.cor(CO, f & risco(a, Y, [(a0, Y0 + 1.4, .5), ((a0 + a1) / 2, Y0 - .4, 1.8), (a1, Y0 + .8, .5)]))
    t.cor(CO, f & FT[0](x, Y)); t.cor(VD, f & FT[1](x, Y))
    u = f & (Y > 206.5) & (Y < 219.4) & (a < 8.6 * np.sqrt(np.clip(1 - ((Y - 206.5) / 12.8) ** 2, 0, 1)) + 0); t.cor(GOELA, u); t.cor(LING, u & (np.hypot(a / 6.4, (Y - 218) / 6) < 1)); t.cor(TINTA, f & (Y < 206.6) & risco(a, Y, [(0, 204.2, .5), (4, 206, .7), (9.4, 204.6, .4)])); return t.img
couro(m, ('cabeca',), [anel(Y) for Y in YS], np.ones((len(YS), 29, 1)), pele, 1.7, p(0, 1108, 225)); m.pecas[-1]['par'] = False
chapa(m, 'queixo', [[frente(s * 11.4 * np.sqrt(1 - (r * .96) ** 2.4), 205.4 + 17 * r, -1.4 if abs(s) == 1 or r in (0, 1) else .7) for s in (-1, -.8, -.5, -.25, 0, .25, .5, .8, 1)] for r in (0, .09, .25, .45, .65, .82, .92, 1)], 1. * K, lambda t: t.cor(CR).img, (0, 0, 1), False, 1.6)
# ---- orelhas em pazinha
def orel(t): t.cor(CR); t.cor(CO, t.v > .56 + .07 * np.sin(t.u * 4 * np.pi)); t.cor(CRE, t.v < .10); return t.img
OR = SV([(19, 1100, 181), (24, 1103, 171), (30, 1107, 161), (35, 1111, 153), (38, 1114, 148)], 2); P_ = np.array([p(*q) for q in OR]); rr = np.interp(np.linspace(0, 1, len(OR)), [0, .3, .62, .85, .95, 1], [4.6, 7.4, 9.6, 8, 5, 0]) * K; m.tubo('orelha', [(*q, r, r * .62) for q, r in zip(P_, rr)], orel, 12, (0, .2, 1), True, 2., tang=uni(np.gradient(P_, axis=0)), tampa=False)
# ---- asas de pano
TP = SV([(40, 1127, 206), (52, 1127, 198), (74, 1128, 186), (98, 1130, 182), (122, 1134, 186), (143, 1139, 197), (160, 1145, 212), (174, 1150, 227)], 3); sT = np.r_[0, np.cumsum(np.linalg.norm(np.diff(TP, axis=0), axis=1))]; sT /= sT[-1]; topo = lambda c: np.array([np.interp(c, sT, TP[:, i]) for i in range(3)])
BX = [(0, 14, 1119, 262), (.07, 25, 1126, 266), (.15, 38, 1130, 262), (.25, 56, 1132, 258), (.36, 76, 1134, 259), (.47, 96, 1137, 263), (.57, 112, 1139, 263), (.63, 121, 1140, 259), (.67, 125, 1141, 249), (.73, 135, 1142, 248), (.77, 139, 1144, 238), (.83, 149, 1145, 237), (.87, 153, 1147, 229), (.94, 163, 1148, 228), (1, 173.5, 1150, 228)]
TL = curva([(.02, .44, .012), (.20, .43, .05), (.38, .44, .09), (.51, .33, .10), (.48, .19, .07), (.38, .17, .035), (.35, .24, .01)])
def asa(t):
    c, r = t.cc, t.r; t.cor(CR); cb = r > .50 + .20 * c + .06 * np.sin(c * 7); t.cor(CO, (c > .10) & cb & (r < 1.2)); t.cor(CO, (c > .74 - .16 * r) & (r > .16)); t.cor(CR, (c > .56) & (c < .93) & (abs(r - .60 - .9 * (c - .74)) < .05)); t.cor(RX, r > .62 + .52 * c); t.cor(RXE, (r > .80 + .42 * c) | (t.c > .995)); t.cor(RX, (r < .11 * (1 - c)) & (c < .8)); t.cor(VD, TL(c, r)); return t.img
CS = [q[0] for q in BX]
def asa_(t): t.cc = np.interp(t.c * (len(CS) - 1), range(len(CS)), CS); return asa(t)
G = [[p(*(topo(c) * (1 - r) + np.array(b) * r + np.array((0, 11 * np.sin(np.pi * r) * np.sin(np.pi * min(1, c * 1.15 + .05)), 0)))) for c, *b in BX] for r in (0, .2, .4, .6, .8, 1)]; chapa(m, 'asa', G, 2.6 * K, asa_, (-.1, .1, 1), True, 2.2)
VR = [topo(c) + (0, -1.4, 0) for c in np.linspace(.03, 1, 13)]; M.fio('asa', VR, np.linspace(4.4, 3, 13), bambu, True, 8)
for c in (.40, .72): e = topo(c + .02) - topo(c - .02); M.no('asa', topo(c) + (0, -1.4, 0), M.p(*e) - np.array(M.p(0, 0, 0)), 5.2, bambu, True, 1)
M.no('asa', (52, 1125.5, 199), (1, .35, 0), 9.4, verde, True, 3, .62); M.fio('cabeca', [(36, 1124, 208), (44, 1125, 204), (51, 1126, 200)], 4, bambu, True, 7)
# ---- no, tranca de tres cabos e leque
for g, cor, on in ((.72, coral, 1), (-.72, verde, -1)): M.fio('cabeca', [(13 * np.cos(q) * np.cos(g) - 7.4 * np.sin(q) * np.sin(g), 1117 + on * 2.4 * np.sin(2 * q), 283 + 13 * np.cos(q) * np.sin(g) + 7.4 * np.sin(q) * np.cos(g)) for q in np.linspace(0, 2 * np.pi, 17)], 3.2, cor, False, 6, True)
elip(m, 'cabeca', p(0, 1120, 284), (10 * K, 8 * K, 9 * K), roxo, False, 9)
EX = SV([(0, 1120, 286), (0, 1120, 302), (0, 1121, 318), (0, 1121, 334)], 2); NE = len(EX) - 1
for j, cor in enumerate((coral, creme, verde)): M.fio('cauda1', [(4.8 * np.cos(g), X + 4.4 * np.sin(g), Y) for i, (_, X, Y) in enumerate(EX) for g in [2 * np.pi * (j / 3 + 1.25 * i / NE)]], 4.6, cor, False, 7)
M.no('cauda2', (0, 1121, 334), (0, 1, 0), 8.6, bambu, False, 1)
BL = [(-1, -31, 371), (-.8, -25, 376), (-.68, -21, 384), (-.5, -14, 384.5), (-.34, -10, 385), (0, 0, 393), (.34, 10, 385), (.5, 14, 384.5), (.68, 21, 384), (.8, 25, 376), (1, 31, 371)]
def leque_(t): g = abs(np.interp(t.c * (len(BL) - 1), range(len(BL)), [q[0] for q in BL])); t.cor(CR); t.cor(CO, g > .70); t.cor(VD, g < .30); t.cor(CRE, (t.r < .10)); return t.img
chapa(m, 'cauda2', [[p(a * (r ** .8 * .86 + .14), 1121 - 12 * r ** .6 * (1 - g * g) + 4 * r * g * g, 337 + (Y - 337) * r) for g, a, Y in BL] for r in (0, .25, .55, .82, 1)], 3 * K, leque_, (0, 0, 1), False, 2.2)
# ---- movimento: plana e bate as velas; no ataque gira
anima_voa(m, .10, bate=24., ritmo=2, golpe='giro', queda='costas', mexe={'orelha': (4, 0, 5), 'cauda1': (4, 0, 6), 'cauda2': (5, 0, 7)})
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); EA, EY = 23, 196; f = frente; NO = uni(np.cross(V(*f(EA + 7, EY)) - V(*f(EA - 7, EY)), V(*f(EA, EY - 6)) - V(*f(EA, EY + 6)))); NO = uni(NO * V(.9, .5, 1.1)); OC = V(*f(EA, EY)) + NO * 1.6 * K; print('olho', OC, NO)
def olho_claro(m, osso, OC, NO, A, B, giro, reto, pele_, iris, nome, longe):
    """Olho com branco nos cantos: folha da cor da pele, maior que o olho, e a abertura inteira do desenho (2A por 2B) dentro dela."""
    from vivo import eixos
    LA, AL = eixos(NO, giro); k = B / .084; s = .092 * k / A; f = lambda v: [round(float(x), 5) for x in v]
    def pinta(t):
        d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ LA / A, d @ AL / B; l = np.sqrt(np.clip(1 - u * u, 0, 1)); t.cor(c1(pele_))
        if not rv.LIMPA: w = (abs(v) < .84 * l) & (abs(u) < .94); t.cor(TINTA, abs(v) < l); t.cor(c1('fffaf2'), w); r = np.hypot((u + .1) / .62, v); t.cor(c1('%02x%02x%02x' % tuple(iris[1])), w & (r < 1)); t.cor(TINTA, w & (r < .5))
        return t.img
    amendoa(m, osso, OC + NO * .001, NO, A * 1.32, B * 1.34, giro, pele_, pele_, '1c1024', (-.022, .0015, .0028, .0042, .0050), oval=True); m.pecas[-1]['pinta'] = pinta; rente(m, OC, NO, A * 1.32, B * 1.34, giro, k, reto, .0040, oval=True); LA, AL = eixos(NO, reto)
    MED = rv.medidas(nome, OC, NO, k, iris=iris, longe=longe); MED['olho'] = [f(OC - LA * .005 * k / s + AL * .006 * k), f(NO), f(LA * s), f(AL)]; return pinta, MED
pinta, MED = olho_claro(m, 'cabeca', OC, NO, 11.4 * K, 10.6 * K, 6, 2, _CR[0], [[206, 156, 246], [138, 84, 206], [74, 36, 130]], 'marivela', 4.6)
yb = float(R.p(0, 0, 206.5)[1]); MED['boca'] = dict(y=round(yb, 4), z=round(float(frente(0, 206.5)[2]), 4), l=round(9 * K, 4), fim=round(float(frente(0, 206.5, -9)[2]), 4), k=.06, teto=round(yb, 4), pintada=0)
CARAS = rv.caras(dict(abre=1.2, bravo=0, pupila=1., boca=.8, sorriso=0), feliz=dict(boca=.95, arco=.9, sorriso=0), animado=dict(abre=1.3, boca=1., sorriso=0), bravo=dict(abre=1.05, bravo=.9, boca=.6, sorriso=0), assustado=dict(abre=1.35, bravo=0, pupila=.6, boca=.6), piscadinha=dict(abre=1.15, boca=.8, sorriso=0), triste=dict(abre=1., boca=0), dormindo=dict(boca=0, arco=.6, bravo=-.5), desconfiado=dict(abre=.6, boca=0), ferido=dict(boca=.5))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
