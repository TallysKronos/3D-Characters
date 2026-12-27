"""363 Pivico, bebe Fogo (linha Galo de combate, com o Galofuso): pintinho-pipa em gota, creme, de crista vermelha dobrada em papel, olho ambar, biquinho em losango que abre, asinha em ponta, avesso roxo a vista na frente, aro de bambu na beira e pingente com gota turquesa, no vermelho e duas penas.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=700)."""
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
_CR, _RX, _VM, _AG, _BB, _OU = ('fff1d6', 'd9c4a0'), ('6e1f52', '4d193c'), ('dd282c', '9a1a1e'), ('20b2b1', '147a7c'), ('f4c56e', 'd99e48'), ('f6c22e', 'c8861c')
creme, roxo, verm, agua, bambu, ouro = (dupla(*c) for c in (_CR, _RX, _VM, _AG, _BB, _OU)); CR, CRE, RX, RXE, VM, VME, AG, AGE, OU, OUE, TINTA, GOELA, FIO = map(c1, (*_CR, *_RX, *_VM, *_AG, *_OU, '1a0e14', '7a1c2c', 'b49c74'))
R = Regua(.0021, 1038, 494); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Pivico', (1024, 1024), 15000, min_tri=300); M = Molde(m, R)
m.osso('cabeca', None, p(0, 1036, 240)); m.osso('queixo', 'cabeca', p(0, 950, 184)); m.osso('topete', 'cabeca', p(0, 1014, 98)); m.osso('asa', 'cabeca', p(108, 1040, 218), True); m.osso('cauda1', 'cabeca', p(0, 1026, 336)); m.osso('cauda2', 'cauda1', p(0, 1026, 412))
# ---- corpo em gota
YW, W_ = [82, 84, 89, 97, 110, 125, 160, 193, 220, 240, 262, 276, 288], [0, 9, 15, 22, 34, 48, 77, 102, 119, 130, 140, 144, 143]
def ponto(g, r):
    s, c = np.sin(g), np.cos(g); hy = (249 + 39 * abs(s) ** 1.1) if c > 0 else 276 + 12 * abs(s) ** 1.5; Y = 82 + (hy - 82) * r; w = I(Y, YW, W_); fr = I(Y, [82, 84, 97, 115, 150, 200, 240, 262, 288], [1022, 1015, 1003, 990, 966, 945, 936, 933, 936]); bk = I(Y, [82, 84, 97, 150, 200, 250, 276, 288], [1022, 1030, 1041, 1074, 1105, 1132, 1142, 1142]); cx = I(Y, [82, 150, 288], [1022, 1024, 1044]); return (w * abs(s) ** .94, cx + ((fr - cx) if c > 0 else (cx - bk)) * c * 1., Y)
GR = np.r_[np.linspace(0, np.pi / 2, 12), np.linspace(np.pi / 2, np.pi, 10)[1:]]; RS = [0, .012, .04, .09, .16, .25, .34, .43, .52, .61, .70, .79, .88, .95, 1]
dn = np.array([ponto(g, r) for g in np.linspace(0, np.pi / 2, 120) for r in np.linspace(0, 1, 200)])
def frente(a, Y, f=0.): d = np.hypot(dn[:, 0] - abs(a), dn[:, 2] - Y); i = np.argsort(d)[:4]; w = 1 / (d[i] + .05); return p(a, (dn[i, 1] * w).sum() / w.sum() - f, Y)
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1040; t.cor(CR); t.cor(CRE, ~f & (t.n[..., 1] < .12) & (Y > 246 + .05 * a)); k = I(Y, [90, 130, 193, 250, 290], [6, 38, 82, 106, 118]); t.cor(FIO, abs(a - k) < .9); return t.img
molde(m, 'cabeca', [[p(*ponto(g, r)) for g in GR] for r in RS], pele, 2.8); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# avesso: roxo na frente, creme atras, descendo ate a ponta
FD = np.array((0, 1024, 337.))
def avs(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1044 - (Y - 290) * .42; t.cor(CRE); t.cor(RX, f); t.cor(RXE, f & (a < .9)); return t.img
molde(m, 'cabeca', [[p(*(np.array(ponto(g, 1)) * (1 - r) + FD * r + np.array((0, 0, 5)) * np.sin(np.pi * r) * (g < 1.4))) for g in GR] for r in (0, .3, .65, .97)], avs, 1.8)
# aro de bambu com nos
C0 = ponto(np.pi / 2, 1); A1 = SV([(C0[0], C0[1] - 2, 290), (112, 1032, 307.5), (56, 1022, 327.5), (0, 1012, 344)], 2); A2 = [tuple(np.array(ponto(g, 1)) * (1.01, 1, 1) + (0, 0, 1.5)) for g in np.linspace(np.pi / 2, np.pi, 9)]
M.fio('cabeca', A1, 5.6, bambu, True, 7); M.fio('cabeca', A2, 4.4, bambu, True, 7); elip(m, 'cabeca', p(C0[0], C0[1], 289), (6.4 * K,) * 3, bambu, True, 7)
def anel(q0, q1, r): M.fio('cabeca', [tuple(np.array(q0) * (1 - f) + np.array(q1) * f) for f in (0, .5, 1)], r, bambu, True, 7)
anel(A1[2] * .62 + A1[1] * .38, A1[2], 7.6); anel(A1[-2] * .8 + A1[-3] * .2, A1[-2] * .5 + A1[-1] * .5, 7.6); anel(A2[3], np.array(A2[3]) * .6 + np.array(A2[4]) * .4, 6.2)
# ---- crista de papel dobrado, na diagonal
def dob(e):
    def f(t): t.cor(VM); t.cor(VME, (t.c > .5) if e else (t.c < .06)); return t.img
    return f
def folha(o, q, f, esp=5., n=5, barriga=5., par=False, olha=(.7, .1, .7)):
    """Folha dobrada no meio: q = quatro cantos (alto, lado A, bico, lado B); a dobra vai do alto ao bico."""
    T, A, B_, D = (np.array(x, float) for x in q); G = []
    for r in np.linspace(0, 1, n): c = T + (B_ - T) * r + np.array(olha) * (1, -1, -1) * barriga * np.sin(np.pi * r); a = I(r, [0, .5, 1], [0, 1, 0]); l1 = (T + (A - T) * r * 2) if r <= .5 else (A + (B_ - A) * (r * 2 - 1)); l2 = (T + (D - T) * r * 2) if r <= .5 else (D + (B_ - D) * (r * 2 - 1)); G.append([p(*x) for x in (l1, (l1 + c) / 2, c, (l2 + c) / 2, l2)])
    chapa(m, o, G, esp * K, f, olha, par, 2.)
folha('topete', ((9, 1024, 26), (-38, 996, 62), (-6, 988, 120), (12, 1030, 74)), dob(True), 6, 7, 9)
folha('topete', ((8, 1026, 50), (-3, 996, 98), (14, 1030, 98), (40, 1064, 62)), dob(False), 6, 7, 7)
folha('topete', ((30, 1052, 66), (14, 1024, 88), (12, 1036, 100), (28, 1046, 90)), dupla(*reversed(_VM)) if False else dupla('9a1a1e', '74121a'), 5, 5, 4)
# ---- asinhas em ponta
WA = np.array([(112, 1034, 190), (138, 1064, 201), (166, 1094, 212)], float); WB = np.array([(134, 1038, 248), (150, 1066, 231), (166, 1094, 214)], float)
def asa_(t): t.cor(CR); t.cor(CRE, t.r > .74); return t.img
chapa(m, 'asa', [[p(*(a * (1 - r) + b * r + np.array((6, -5, 0)) * np.sin(np.pi * r) * (1 - i / 4))) for i, (a, b) in enumerate(zip(SV(WA, 2), SV(WB, 2)))] for r in (0, .25, .5, .75, 1)], 8 * K, asa_, (.7, 0, .7), True, 1.8)
# ---- pingente: gota turquesa, no e duas penas
m.tubo('cauda1', [(*p(0, 1026, 331), 27 * K, 14 * K), (*p(0, 1026, 352), 14.6 * K, 8 * K), (*p(0, 1026, 376), 1.6 * K, 1.6 * K)], agua, 4, (0, 0, 1), livre=True, dens=1.6)
M.fio('cauda1', [(0, 1026, 370), (0, 1026, 388), (0, 1026, 412)], 4.2, verm, False, 7)
c = (0, 1026, 398); elip(m, 'cauda1', p(*c), (12 * K, 12.6 * K, 12 * K), verm, False, 9)
for e in ((.6, .8, 0), (-.6, .8, 0), (0, .35, 1), (0, 1, .3)):
    w = uni(V(*e)); u = uni(np.cross(w, V(.3, .2, 1))); v = np.cross(w, u); P = np.array([V(*p(*c)) + (u * np.cos(q) + v * np.sin(q)) * 12 * K for q in np.linspace(0, 2 * np.pi, 15)]); T = np.gradient(P, axis=0); T[0] = T[-1] = P[1] - P[-2]; T = uni(T); m.tubo('cauda1', [(*q, 3.5 * K, 3.5 * K) for q in P], verm, 5, tuple(w), False, .8, livre=True, tang=T, corte=[uni(np.cross(t, w)) for t in T], tampa=False)
M.fio('cauda2', [(0, 1026, 408), (0, 1026, 416), (0, 1026, 426)], 4.2, verm, False, 7)
def pen(t): t.cor(CR); t.cor(VM, t.c < .5); t.cor(VME, abs(t.c - .5) < .03); return t.img
chapa(m, 'cauda2', [[p(s * w * 1., 1026 + s * w * .3 - 3 * (1 - abs(s)), Y0 + (Y1 - Y0) * abs(s)) for s in (-1, -.5, 0, .5, 1)] for w, Y0, Y1 in ((3, 419, 421), (21, 424, 441), (24, 440, 456), (28, 454, 476), (30, 465, 490))], 5 * K, pen, (-.4, 0, 1), False, 2.)
# ---- bico em losango que abre
def bic(t): t.cor(OU); t.cor(OUE, t.n[..., 1] < -.2); return t.img
def den(t): t.cor(OUE); t.cor(GOELA, t.n[..., 1] > .55); return t.img
XB = 956; molde(m, 'cabeca', [[p(*q) for q in ((0, XB, 165), (9, XB, 174), (18.4, XB, 183.4), (9, XB, 184), (0, XB, 184))], [p(*q) for q in ((0, 939, 176), (4.4, 939, 179.6), (9, 939, 184), (4, 939, 185), (0, 939, 185))], [p(0, 928, 186)] * 5], bic, 2.2); m.pecas[-1]['espelho'] = True
molde(m, 'queixo', [[p(*q) for q in ((0, XB, 184), (9, XB, 184), (17, XB, 184.2), (8.6, XB, 191), (0, XB, 198))], [p(*q) for q in ((0, 941, 185.4), (4, 941, 185.4), (8, 941, 185.6), (4, 941, 189), (0, 941, 192))], [p(0, 931, 186.8)] * 5], den, 1.8); m.pecas[-1]['espelho'] = True
# ---- movimento: paira batendo as asinhas e desce de bico no chao; no susto a crista tomba
susto = lambda f: {'topete': (-62 * float(I(f, [0, .1, .5, .8, 1], [0, 1, .8, .1, 0])), 0, 0)}
anima_voa(m, .10, bate=20., ritmo=3, golpe='mergulho', queda='costas', mexe={'topete': (3, 0, 2), 'cauda1': (5, 0, 4), 'cauda2': (7, 0, 6)}, extra=dict(dano=susto))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); EA, EY = 43, 163; f = frente; NO = uni(np.cross(V(*f(EA + 6, EY)) - V(*f(EA - 6, EY)), V(*f(EA, EY - 6)) - V(*f(EA, EY + 6)))); NO = uni(NO * V(.8, .6, 1.1)); OC = V(*f(EA, EY)) + NO * 1.6 * K; print('olho', OC, NO); A, B, GIRO = 13 * K, 18.6 * K, 4
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'b8701c', _CR[0], '1a0e14', (-.018, .0012, .0024, .0034, .0040), oval=True)
MED = rv.medidas('pivico', OC, NO, KO, dict(y=round(y_(184.4), 4), z=round(z_(928), 4), l=round(10 * K, 4), fim=round(z_(946), 4), k=.05, teto=round(y_(183), 4), pintada=0), iris=[[240, 170, 60], [196, 118, 30], [112, 56, 14]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 4, .0036, oval=True)
CARAS = rv.caras(dict(abre=2., bravo=0, pupila=1.1, boca=0, sorriso=0), feliz=dict(boca=.5, arco=.9), animado=dict(boca=.8), bravo=dict(bravo=1.1, boca=.4), assustado=dict(pupila=.4, boca=.9), piscadinha=dict(boca=.4), triste=dict(boca=0), dormindo=dict(boca=0, arco=.3), ferido=dict(boca=.4))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
