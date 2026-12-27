"""244 Brotim, bebe (linha Cervo e Cervarco): bolinha de folha com capuz verde-limao, carinha creme de olho de botao dentro dele, varetas ambar com nos, tres folhas no topo, remendo costurado, no coral, rabinho com botao de folha e oito perninhas em gancho. A boca da arte e so um tracinho: nao abre.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=718). O botao do rabo, que na ficha desce abaixo do chao, foi erguido ate caber."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from anima import cena, S
from vivo import *
from canino_vivo import remendo
from voo import molde, poli
import rosto_vivo as rv
_LI, _LC, _ES, _CR, _AM, _CO = ('a4d32b', '74a81e'), ('cbf03c', 'a4d32b'), ('0a854b', '02603a'), ('fdf0d3', 'e6cda0'), ('fbc655', 'd6943a'), ('fb7656', 'c94a3a')
limao, claro, escuro, creme, ambar, coral = (dupla(*c) for c in (_LI, _LC, _ES, _CR, _AM, _CO)); LI, LIE, LC, LCE, ES, ESE, CR, CRE, TINTA = map(c1, (*_LI, *_LC, *_ES, *_CR, '100c14'))
R = Regua(.0027, 1030, 452); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Brotim', (1024, 1024), 15000, min_tri=300)
m.osso('cabeca', None, p(0, 1030, 380)); m.osso('folha', 'cabeca', p(0, 1003, 226)); m.osso('cauda1', 'cabeca', p(0, 1148, 366)); m.osso('cauda2', 'cauda1', p(0, 1209, 386)); PT = [(27, 957), (62, 978), (74, 1027), (54, 1082)]
for i, (a, X) in enumerate(PT): m.osso(f'pata{i + 1}', 'cabeca', p(a, X, 424), True)
RX, RY, RZ, XC, YC = 108, 101, 109, 1031, 336; C0 = V(*p(0, XC, YC))
def fora(q, f): d = V(*q) - C0; e = np.sqrt((d[0] / (RX * K)) ** 2 + (d[1] / (RY * K)) ** 2 + (d[2] / (RZ * K)) ** 2); return tuple(C0 + d / e * f)
# ---- corpo
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(LI); t.cor(CR, (Y > 398 + .0045 * np.maximum(0, X - 960) ** 1.5) & (X < 1066 + .9 * (Y - 420))); q = poli(X, Y, [(1064, 445), (1040, 425), (1062, 398), (1092, 380), (1124, 376), (1150, 372), (1150, 445)]); t.cor(ES, q); t.cor(ESE, q & (Y > 414)); t.cor(CRE, (Y > 428) & (X < 1052))
    v = poli(X, Y, [(1000, 290), (1030, 286), (1070, 281), (1112, 285), (1124, 302), (1108, 322), (1084, 341), (1050, 358), (1000, 372)]) & (a > 26); t.cor(ES, v); t.cor(ESE, v & (Y < 292 + .12 * (X - 1000)) & (X > 1020)); remendo(t, X, Y, 1105, 348, 15.5, CR, TINTA, .28, a > 30); return t.img
molde(m, 'cabeca', [[p(RX * np.sin(l) * np.sin(v), XC - RZ * np.cos(l), YC - RY * np.sin(l) * np.cos(v)) for v in np.radians(np.linspace(0, 180, 15))] for l in np.radians([179.9, 166, 150, 133, 116, 99, 82, 65, 48, 32, 16, .1])], pele, 2.4); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# ---- carinha creme
FX, FY, FZ, FC, FH = 66, 41, 58, 961, 353
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 950; t.cor(CR); t.cor(CRE, Y < 327 + .006 * a * a); t.cor(TINTA, f & (a < 8.5) & (abs(Y - (374 - 4 * (a / 8.5) ** 2)) < 1.05)); t.cor(TINTA, f & poli(a, Y, [(33, 351), (37.5, 341.5), (37.5, 349), (39.5, 353)])); return t.img
molde(m, 'cabeca', [[p(FX * np.sin(l) * np.sin(v), FC - FZ * np.cos(l), FH - FY * np.sin(l) * np.cos(v)) for v in np.radians(np.linspace(0, 180, 15))] for l in np.radians([150, 120, 95, 74, 56, 40, 26, 13, .1])], cara, 3.4); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# ---- capuz
AT = np.array([0, 28, 52, 76, 100, 124, 148]); RB = np.array([(0, 1003, 232), (36, 1006, 243), (66, 1011, 263), (91, 1015, 294), (101, 1008, 325), (99, 997, 352), (84, 986, 378)], float); OB = np.array([(0, 892, 303), (30, 900, 308), (52, 919, 322), (65, 942, 342), (68, 960, 362), (58, 966, 382), (36, 957, 398)], float)
par_ = lambda L: [tuple(V(*p(*q)) * V(-1, 1, 1)) for q in L[:0:-1]] + [p(*q) for q in L]
RB2, OB2 = suave(RB, 2), suave(OB, 2); N_ = len(RB2); HD = []
for r, h in ((0, 1.5), (.14, 6), (.34, 11), (.56, 13), (.78, 10), (.93, 5), (1, 0)):
    L = RB2 * (1 - r) + OB2 * r; o = []
    for i, q in enumerate(L): d = V(*p(*q)) - V(*p(0, 985, 350)); o.append(V(*p(*q)) + uni(d) * h * K)
    HD.append([w * V(-1, 1, 1) for w in o[:0:-1]] + o)
def capuz(t):
    a, Y = abs(t.x) / K, R.Y(t.y); t.cor(LC); t.cor(LCE, (t.r < .58 - .35 * abs(t.c - .5)) & (abs(t.c - .5) < .46) | (Y > 374)); return t.img
GH = chapa(m, 'cabeca', HD, 5 * K, capuz, (0, 1, 1), False, 2.); forro(m, 'cabeca', GH, (0, 1, 1), 6.6 * K, escuro, False)
# ---- varetas e nos
def vara(L, par=True, f=1.058): Q = suave(np.array(L, float), 2); friso(m, 'cabeca', [p(*q) for q in Q] if f is None else [fora(p(*q), f) for q in Q], 6 * K, ambar, par, 9)
vara([(0, 1003, 230), (36, 1007, 241), (67, 1012, 261), (93, 1017, 294)], f=None); vara([(93, 1017, 294), (104, 1010, 325), (102, 999, 352), (88, 989, 378)], f=None); vara([(92, 1017, 293), (94, 1040, 284), (80, 1080, 280), (52, 1108, 288), (25, 1125, 302), (0, 1134, 316)]); vara([(0, 1006, 236), (0, 1040, 234), (0, 1080, 248), (0, 1112, 278), (0, 1134, 316)], False)
def no(o, c, r, cor=claro, par=False, h=.9): elip(m, o, c, (r * K, r * h * K, r * K), cor, par, 11)
no('cabeca', p(0, 1003, 228), 14.5); no('cabeca', p(96, 1017, 294), 14, par=True); no('cabeca', fora(p(0, 1134, 316), 1.05), 13)
# ---- folhas
def folha(o, L, lado, cor, esp=3.4, arco=5):
    Q = suave(np.array(L, float), 3); P = np.array([p(*q[:3]) for q in Q]); T = uni(np.gradient(P, axis=0)); E = uni(np.cross(T, V(*lado))); N = np.cross(E, T); chapa(m, o, [[P[k] + E[k] * Q[k, 3] * K * h - N[k] * (1 - h * h) * arco * K * min(1, Q[k, 3] / 15) for h in (-1, -.5, 0, .5, 1)] for k in range(len(Q))], esp * K, cor, lado, False, 1.8)
def duo(s, d=.0):
    def f(t): c = t.c if s > 0 else 1 - t.c; t.cor(LI); t.cor(ES, c > .56 + d + .22 * np.sin(t.r * 5) * (1 - t.r)); t.cor(ESE, c > .97); return t.img
    return f
def meio(t): c = t.c; t.cor(LC); t.cor(ES, (t.r < .56 - .25 * (1 - c)) & (c > .30 + .35 * t.r)); return t.img
folha('folha', [(0, 1003, 226, 7), (3, 1006, 205, 19), (7, 1017, 180, 29), (6, 1030, 156, 27), (-3, 1032, 133, 15), (-10, 1025, 112, 1)], (.35, 0, 1), meio)
folha('folha', [(-5, 1000, 224, 5), (-26, 988, 208, 13), (-48, 974, 194, 20), (-72, 961, 184, 17), (-92, 950, 180, 8), (-106, 943, 182, 1)], (.0, .75, 1), duo(1))
folha('folha', [(5, 1006, 224, 5), (28, 1022, 208, 13), (52, 1045, 197, 20), (78, 1070, 188, 17), (99, 1092, 184, 8), (116, 1109, 186, 1)], (.0, .75, 1), duo(-1))
# ---- rabo: no coral, talo, no claro e botao de folha
for a, X, Y, r in ((8, 1146, 361, 10), (-8, 1146, 361, 10), (0, 1150, 372, 11), (0, 1143, 352, 9)): no('cabeca', p(a, X, Y), r, coral)
friso(m, 'cauda1', [p(*q) for q in suave(np.array([(0, 1150, 364), (0, 1172, 356), (0, 1194, 347), (0, 1215, 347), (0, 1227, 358), (0, 1225, 373), (0, 1212, 386)], float), 2)], 6.6 * K, limao, False, 9); no('cauda2', p(0, 1209, 390), 12)
def botao(t): t.cor(LI); t.cor(ES, abs(t.x) > 11 * K * (1 - t.v)); return t.img
BQ = [(1205, 394, 6), (1200, 406, 16), (1194, 419, 18), (1187, 431, 13), (1181, 441, 6), (1177, 449, 0)]; BP = np.array([p(0, X, Y) for X, Y, _ in BQ]); m.tubo('cauda2', [(*q, r * .92 * K, r * K) for q, (_, _, r) in zip(BP, BQ)], botao, 10, (0, 0, 1), livre=True, tampa=False, dens=1.8, tang=list(uni(np.gradient(BP, axis=0))))
# ---- perninhas em gancho
for i, (a, X) in enumerate(PT):
    c, s = (a / 78, (XC - X) / 78); n = np.hypot(c, s); c, s = c / n, s / n; g = lambda d, Y, r: (*p(a + c * d, X - s * d, Y), r * K, r * K); Q = suave(np.array([g(-5, 424, 11), g(4, 427, 14), g(8, 434, 13.5), g(7, 441, 11), g(-1, 445, 7), g(-9, 443, 5), g(-12, 438, 0)]), 2); Q[:, 3:] = np.maximum(Q[:, 3:], 0); T = uni(np.gradient(Q[:, :3], axis=0)); w = uni(V(-s, 0, c))
    m.tubo(f'pata{i + 1}', [tuple(q) for q in Q], lambda t: t.cor(CR).img, 9, tuple(w), True, tampa=False, tang=list(T), corte=[uni(np.cross(x, w)) for x in T], livre=True)
# ---- movimento: anda miudinho nos ganchos, abraca o fio e enrola a folha
def pt(f, k, h, y=0.): return {n: v for i in range(4) for d, l in ((0, 'E'), (.5, 'D')) for n, v in ((f'pata{i + 1}_{l}', (h * S(f, k, d + .5 * (i % 2)), 0, y * (1 if l == 'E' else -1))),)}
c_ = lambda x=0, y=0, z=0, fo=(0, 0, 0), **k: {'cabeca': (x, y, z), 'folha': fo, **k}
esp = lambda f: {**c_(1.6 * S(f), 0, 1.8 * S(f, 1, .2), (4 * S(f, 1, -.1), 6 * S(f), 3 * S(f, 1, .1))), **pt(f, 1, 3)}
def anda(f): return {**c_(3 + 2 * S(f, 4), 3 * S(f, 1), 4 * S(f, 2), (-6 + 5 * S(f, 4, -.1), 0, 5 * S(f, 2, -.1)), salto=.012 * abs(S(f, 2))), **pt(f, 2, 26)}
def vit(f): h, g = pula(f); w = f * f * (3 - 2 * f); return {**c_(-10 * h + 7 * g, 360 * w, 0, (-14 * h + 10 * g, 0, 0), salto=.18 * h), **pt(0, 1, 0, 26 * h)}
Z = esp(0); ab = pt(0, 1, 0, -14); at = cena((0, Z), (.22, {**c_(-14, 0, 0, (-20, -50, 0), pos=(0, 0, -.07)), **ab}), (.34, {**c_(-18, 0, 0, (-24, -80, 0), pos=(0, 0, -.09), salto=.02), **ab}), (.45, {**c_(20, 0, 0, (30, 120, 0), pos=(0, 0, .22), salto=.10), **ab}, 'cai'), (.53, {**c_(12, 0, 0, (20, 240, 0), pos=(0, 0, .25)), **ab}, 'bate'), (.66, c_(4, 0, 5, (-8, 330, 0), pos=(0, 0, .16))), (1, {**Z, 'folha': (Z['folha'][0], 360 + Z['folha'][1], Z['folha'][2])}))
leva = {**c_(-18, 10, 12, (24, 0, 10), pos=(0, 0, -.08)), **pt(0, 1, 0, 20)}; da = cena((0, Z), (.13, leva, 'bate'), (.24, {**leva, 'cabeca': (-14, 8, 14)}), (.46, c_(9, -4, -6, (-12, 0, -6), pos=(0, 0, -.06))), (.62, c_(5, 0, 4, pos=(0, 0, -.03))), (1, Z))
fim = {**c_(4, 14, 74, (6, 0, 16), cauda1=(0, 0, 0)), **pt(0, 1, 0, -20)}; qu = cena((0, Z), (.08, leva, 'bate'), (.22, c_(9, 0, -14)), (.36, c_(0, 6, 20)), (.54, fim, 'cai'), (.62, {**fim, 'cabeca': (4, 14, 65)}, 'bate'), (.72, fim, 'cai'), (1, fim))
fecha(m, dict(espera=esp, andar=anda, ataque=at, dano=da, vitoria=vit, queda=qu), {'cauda1': (3, 6, 0), 'cauda2': (6, 6, 0)}, {}, dict(espera=2.4, andar=.9, ataque=1.4, dano=.9, vitoria=1.6, queda=2.0), {})
rv.separa_forro(m); rv.margem(m)
# olho de botao: folha oval sem espessura, toda preta; o arquinho do olho fechado ja vem pintado nela
yo = float(R.p(0, 0, 356)[1]); OL, NO = rv.pousa(m, cara, 31 * K, yo, 8 * K); print('olho', OL, NO); KO = .52; MED = rv.medidas('brotim_cervo', OL, NO, KO, iris=[[44, 34, 48], [22, 16, 26], [12, 8, 16]], longe=4.2); _, _, LA, AL = map(np.array, MED['olho']); CE = V(*OL) + V(*NO) * .0022; MED['olho'][0] = [round(float(x), 5) for x in CE - KO * AL * .010]
def olho(t): d = t.p - CE; x, y = d @ LA, d @ AL; t.cor(c1('fffff0')); t.cor(TINTA, (abs(x) < 6.8 * K) & (abs(y - 1.6 * K + x * x / (22 * K)) < 1.15 * K)); return t.img
m.placa('cabeca', [CE + LA * 7.4 * K * np.cos(g) + AL * 13 * K * np.sin(g) for g in np.linspace(0, 2 * np.pi, 25)[:-1]], olho, olha=tuple(NO), par=True, dens=4.)
CARAS = rv.caras(dict(abre=2.0, bravo=0, boca=0, sorriso=0), feliz=dict(arco=0), triste=dict(bravo=-.5), desconfiado=dict(abre=.8, olharX=0, baixo=0), dormindo=dict(arco=0), piscadinha=dict(arco=0), ferido=dict(abre=.8, baixo=0))
for q in CARAS.values(): q['boca'] = 0
if __name__ == '__main__': sys.exit(grava(m, __file__, olho, MED, CARAS))
