"""502 Leaflynx: filhote de lince brigao. Mascara escura nos olhos, bochecha em tufos, manto de pelo, patas grandes e cachecol gigante de duas pontas ao vento. Rosto vivo com 10 caras.
Medidas em pontos de dex/pranchas/502_leaflynx_volta.png: P(x, y, z) com x a partir do meio, y como no desenho (960 = chao) e z para a frente (perfil: z = x - 480)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, uni
from voo import molde, poli, rabiola
from cenas import *
from pele import Pele
from projeta import Prancha
from lynx import *
from gamba_vivo import orelha
U = .00118; P = lambda x, y, z, *r: (x * U, (960 - y) * U, z * U, *[q * U for q in r]); H = (0, 1, 0)
# cor chapada: um tom e uma sombra por material; os brilhos repetem a cor de base de proposito
VD, VDE, VDC, ES, ESE, ESC, RS, RSE, RSS, MA, OR, FO, FOE, OS, OSE = map(c1, ('8fd0a8', '5c9c82', '8fd0a8', '24524f', '183a3a', '24524f', 'ec6a9c', 'b8467c', 'b8467c', '5a2a50', 'f4a8bf', '7cc25e', '4a8a44', 'fcefd8', 'e0c49e'))
A_ = Prancha(os.path.join(AQUI, 'pranchas', '502_leaflynx_volta.png'), [('87d7a7', VD), ('2d6e58', VDE), ('164543', ES), ('0f3533', ESE), ('fc4a98', OR), ('ffffff', VD)], U, 960, (182, -1), (480, 1), (776, 1))
m = Mascote('Leaflynx', (1024, 1024), 9000)
bipede(m, P(0, 790, 0), P(0, 740, 0), P(0, 600, 0), P(54, 652, -2), P(84, 676, 4), P(108, 706, 14), P(50, 800, 0), P(56, 846, -6), P(66, 908, -16))
m.osso('orelha', 'cabeca', P(62, 480, 0), True); m.osso('queixo', 'cabeca', P(0, 562, 60)); m.osso('rabo', 'quadril', P(0, 752, -50))
# ---- corpo: peito estreito, coxa cheia, pata grande
p = Pele(m, 1700, .0060, .016); pb = Pele(m, 800, .0060, .012)                 # braco em pele separada: a mao encosta na coxa e puxaria o quadril
p.gomo('tronco', [P(0, 600, 2, 38, 34), P(0, 640, 4, 48, 42), P(0, 690, 6, 48, 44), P(0, 735, 2, 60, 48), P(0, 780, -4, 66, 50), P(0, 798, -4, 50, 42)], [('tronco', 0), ('quadril', 3)])
pb.gomo('braco', [P(40, 640, 0, 19, 22), P(52, 651, 0, 23, 24), P(82, 674, 4, 22, 23), P(108, 704, 12, 20, 21)], [('braco', 0), ('antebraco', 1)], .012)
pb.gomo('mao', [P(108, 704, 14, 30, 32), P(122, 734, 22, 45, 46), P(124, 754, 22, 40, 41)], 'mao', .008)
p.gomo('coxa', [P(44, 770, -2, 44, 46), P(52, 806, -4, 42, 48), P(57, 838, -8, 32, 40), P(56, 856, -14, 25, 30)], 'coxa', .014)
p.gomo('canela', [P(56, 852, -16, 26, 28), P(62, 880, -22, 25, 27), P(70, 916, -16, 26, 30)], 'canela', .006)
p.gomo('pe', [P(76, 930, -20, 27, 25), P(90, 934, 16, 42, 26)], 'pe', .010, frente=H)
for d in (-1.5, -.5, .5, 1.5): p.gomo('dedo', [P(90 + d * 20, 938, 18, 14, 21), P(92 + d * 23, 940, 48 - abs(d) * 9, 14, 19)], 'pe', .003, frente=H)
def couro(t):
    a, y, z = abs(t.x) / U, 960 - t.y / U, t.z / U; t.cor(VD); tr = t.eh('tronco'); so = (0, 1, 2, 3)
    t.cor(VDE, t.eh('coxa') & (t.n[..., 0] < -.45)); t.cor(ES, tr & (z < -4) & (y < 744 + 10 * np.sin(a * .3))); t.cor(VDE, t.eh('braco') & ((t.n[..., 1] < -.35) | (y < 655)))
    b = t.eh('canela') | t.eh('coxa') & (y > 846 + 16 * np.sin(np.arctan2(a - 56, z + 14) * 4)); t.cor(ES, b); t.cor(ESE, b & (t.n[..., 0] < -.40)); pe = t.eh('pe', 'dedo'); t.cor(ES, pe); t.cor(ESC, pe & (t.n[..., 1] > .55) & (z > 26)); t.cor(ESE, pe & ((y > 951) | (t.n[..., 0] < -.60)))
    q = t.eh('mao'); t.cor(ES, q); t.cor(ESE, q & ((t.n[..., 1] < -.25) | (t.n[..., 0] < -.45))); t.cor(ESC, q & (t.n[..., 1] > .62)); e = np.hypot((a - 106) / 15, (y - 754) / 17); t.cor(TINTA, q & (z > 25) & (e < 1.14)); t.cor(RS, q & (z > 25) & (e < 1)); t.cor(OR, q & (z > 25) & (np.hypot((a - 109) / 7, (y - 747) / 6) < 1)); return t.img
p.faz(couro, [(P(90, 938, 40), .05, 1.4)]); pb.faz(couro)
unha = lambda t: (t.cor(OS), t.cor(OSE, (t.u > .52) | (t.v < .16)), t.img)[-1]
for x, y, z, k in ((152, 716, 46, 1.), (132, 722, 62, 1.1), (110, 716, 60, .9)): m.tubo('mao', [P(x, y - 10 * k, z - 12, 5, 5), P(x + 1, y, z, 10 * k, 9 * k), P(x + 2, y + 18 * k, z + 9, 8.5 * k, 8 * k), P(x + 1, y + 34 * k, z + 8, 4.6 * k, 4.6 * k), P(x - 2, y + 45 * k, z + 1, 0, 0)], unha, 8, (0, .3, 1), True, tampa=False, dens=1.2)
# ---- manto de pelo escuro em pontas, e o peito claro por cima
def anel(y, rx, rz, z, n=22, dy=None): return [P(rx[i] * np.sin(g) if hasattr(rx, '__len__') else rx * np.sin(g), y if dy is None else dy[i], z + (rz[i] if hasattr(rz, '__len__') else rz) * np.cos(g)) for i, g in enumerate(np.linspace(-np.pi, np.pi, n + 1))]
D = [736, 668, 744, 672, 732, 664, 726, 662, 736, 660, 722, 655]; dy = np.array([D[abs(i - 11)] if 0 else D[11 - abs(i - 11)] for i in range(23)], float); par_ = np.arange(23) % 2 == 1; k_ = np.where(par_, .86, 1.22)
m.pecas.append(dict(osso='tronco', P=np.array([anel(598, 44, 40, 0), anel(616, 66, 54, -2), anel(640, 80 * np.where(par_, .98, 1.02), 62 * np.where(par_, .98, 1.02), -4), anel(0, 88 * k_, 66 * k_, -7, dy=dy)]), n=22, pinta=lambda t: (t.cor(ES), t.cor(ESE, (np.sin(t.u * 25) > .70) & (t.v > .25)), t.img)[-1], par=False, dens=1., tampa=False, livre=False, solido=True))
XS = np.array([-1, -.75, -.5, -.25, 0, .25, .5, .75, 1.]); bi = lambda y, w, z, yy=None: [P(x * w, y if yy is None else yy[i], z - 16 * x * x) for i, x in enumerate(XS)]
chapa(m, 'tronco', [bi(622, 50, 60), bi(650, 58, 64), bi(674, 54, 64), bi(0, 50, 62, [712, 684, 726, 696, 742, 696, 726, 684, 712])], 5 * U, lambda t: (t.cor(VD), t.cor(VDE, t.r < .22), t.img)[-1], (0, 0, 1), False)
mecha_ = lambda o, a, b, c, r, f, par=True, ach=.5, fr=(0, 0, 1): mecha(m, o, P(*a), P(*b), P(*c), r * U, f, par, ach, 6, fr)
claro = lambda t: (t.cor(VD), t.cor(VDE, (t.u > .50) | (t.v < .12)), t.img)[-1]
for b, c, r in (((0, 748, -84), (4, 768, -116), 17), ((12, 736, -74), (16, 716, -108), 13), ((-10, 772, -72), (-12, 806, -88), 13)): mecha_('rabo', (0, 754, -40), b, c, r, claro, False, .8)
# ---- cabeca: cranio largo do Leaflynx, na medida nova
X_, Y_, Z_ = .00136, .00120, .00114; q = lambda x, y, z: (x * X_, (960 - 424) * U - (y - 152) * Y_, .0453 + z * Z_); M = lambda c, r, e=2.: rv.massa(q(*c), (r[0] * X_, r[1] * Y_, r[2] * Y_, r[3] * Z_, r[4] * Z_), e); E, L = q(0, 282, 0)[1], q(0, 297.5, 0)[1]
K = rv.Cranio([M((0, 238, -.6), (75.4, 86, 77, 68.2, 92), 2.65), M((33, 269, .5), (36.7, 35.7, 46.9, 49.2, 60)), M((0, 282, 36.8), (35.2, 48.5, 30.8, 49.2, 36.4), 1.75), M((0, 276, 30), (44, 70, 32, 46, 40))], E, L, q(0, 0, 58)[2], ceu=.012, solda=3.2, n=14)
MASC = [(78, 482), (56, 494), (13, 530), (22, 541), (28, 553), (46, 556), (63, 547), (75, 524)]
def cabeca(t):
    a, y, z = abs(t.x) / U, 960 - t.y / U, t.z / U; f = z > 10; t.cor(VD); t.cor(VDE, (y > 586 - .22 * np.clip(z, -70, 90)) | ((z < -34) & (y > 520 + .5 * (z + 34)))); t.cor(VDC, (z > -10) & (t.n[..., 1] > .80) & (a > 16) & (a < 40) & (z < 40))
    t.cor(ES, f & poli(a, y, MASC)); dx, dy = a - 29, y - 502; u, v = dx * .86 - dy * -.5, dy * .86 - dx * .5; r = np.hypot(u / 6.4, v / 12.5); t.cor(TINTA, f & (r < 1.2)); t.cor(RS, f & (r < 1)); t.cor(OR, f & (np.hypot((u + 1) / 3, (v + 4) / 5) < 1))
    t.cor(TINTA, (z > 100) & (a < 1.) & (y > 558) & (y < 567)); d = K.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < q(0, 0, 64)[2])); return t.img
zs = [q(0, 0, z)[2] for z in (-90, -84, -72, -54, -32, -10, 10, 26, 40, 50, 57, 59.1, 61, 67.9, 69.9, 73)]
K.molda(m, molde, cabeca, zs, 2.4); w = m.pecas[-1]; k = w['P'][0].mean(0) - V(0, 0, 3 * U); w['P'] = np.concatenate([np.broadcast_to(k, (1, *w['P'].shape[1:])), w['P']])
def queixo(t): t.cor(VDE); d = (t.u < .30) & (t.z < K.zl - .004); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < q(0, 0, 64)[2])); return t.img
K.mandibula(m, molde, queixo, [q(0, 0, z)[2] for z in (20, 36, 48, 57, 60, 64, 69, 74, 79)], 1.5, fundo=.007)
Q = lambda x, y, z, a, b: (*q(x, y, z), a * X_, b * Y_)
m.tubo('queixo', [Q(0, 303, 40, 9, 1.4), Q(0, 302, 48, 9, 1.6), Q(0, 302, 55, 7, 1.4), Q(0, 302.5, 60, 0, 0)], cor(LING), 8, H)
m.tubo('cabeca', [Q(0, 289, 84, 2.5, 2), Q(0, 285, 87, 7, 4.5), Q(0, 280, 87, 11.5, 6.4), Q(0, 276, 84.5, 10, 5), Q(0, 274, 81, 0, 0)], lambda t: (t.cor(TINTA), t.cor(NARIZC, (t.y > q(0, 279, 0)[1]) & (t.u < .25)), t.img)[-1], 10, livre=True)
d0 = na_pele(K, 13 * X_, q(0, 296, 0)[1]); m.tubo('cabeca', [(*(d0 + V(0, 1.5, 0) * U), 5 * U, 3 * U), (*(d0 + V(0, -4, 1) * U), 4.2 * U, 3 * U), (*(d0 + V(1, -14, 0) * U), 0, 0)], cor(BR), 6, livre=True, tampa=False)
folha_ = lambda t: (t.cor(FO), t.cor(FOE, t.c > .52), t.img)[-1]
for A, B, l_ in (((-2, 486), (-17, 446), 11.), ((1, 486), (17, 453), 10.)):
    A, B = V(*A), V(*B); n_ = V(-(B - A)[1], (B - A)[0]) / np.linalg.norm(B - A) * l_
    chapa(m, 'cabeca', [[na_pele(K, *(lambda g_: (g_[0] * U, P(0, g_[1], 0)[1]))(A + (B - A) * k + n_ * s * g), .003 + .0012 * (s == 0)) for s in (-1, -.5, 0, .5, 1)] for k, g in ((0, .06), (.2, .6), (.45, 1.), (.72, .86), (1, .05))], .004, folha_, (0, 0, 1), False, 2.4)
for a, b, c, r in (((66, 520, 8), (98, 532, 0), (132, 544, -22), 17), ((66, 506, 6), (94, 510, -8), (120, 508, -34), 15), ((58, 550, 14), (90, 562, 2), (116, 577, -20), 16), ((62, 530, -24), (80, 548, -44), (96, 560, -74), 14)): mecha_('cabeca', a, b, c, r, claro, True, .55)
orelha(m, P(80, 438, -8), (.46, .05, 1), 60 * U, VD, OR, c1('f089b2'), 20, .26)
for b, c, r in (((108, 392, -12), (120, 364, -16), 12), ((122, 402, -14), (140, 390, -20), 11)): mecha_('orelha', (96, 412, -12), b, c, r, claro, True, .5)
lamina(m, 'orelha_E', [(*P(66, 490, 20), .5 * U), (*P(74, 474, 24), 14 * U), (*P(86, 456, 26), 16 * U), (*P(100, 440, 24), 8 * U), (*P(104, 434, 22), .3 * U)], 3 * U, folha_, (.2, 0, 1), 3 * U, False, 1.6)
# ---- cachecol: gola grossa em V e duas pontas gigantes ao vento
def pano(L, W, Hh, som=.74):
    def f(t): t.cor(RS); t.cor(RSE, (t.v > som) | (t.v < .08)); return manchas(t, L, W, Hh, .0016, MA).img
    return f
W = np.pi * 74 * U; tg = [uni(V(0, 1, .24))] * 6
m.tubo('tronco', [P(0, 580, 4, 56, 48), P(0, 586, 5, 77, 62), P(0, 599, 7, 87, 70), P(0, 615, 10, 86, 71), P(0, 628, 12, 74, 64), P(0, 634, 12, 58, 50)], pano([(.05, .66, .022, .017), (.28, .36, .021, .016), (.50, .64, .020, .016), (.74, .40, .021, .016), (.95, .62, .020, .015)], W, 66 * U), 18, livre=True, tampa=False, tang=tg)
m.tubo('tronco', [P(0, 600, -56, 22, 14), P(0, 604, -72, 20, 17), P(0, 606, -86, 12, 10), P(0, 606, -90, 0, 0)], cor(RSE), 9, H, livre=True)
def ponta(nome, F, cortes, D, faixa, dir_, bicos, larg):
    C = np.array(curva([P(*f) for f in F], 2))
    def f(t):
        t.cor(RS); t.cor(RSE, t.u > .5); i = np.linalg.norm(t.p[..., None, :] - C[:, :3], axis=-1).argmin(-1) / (len(C) - 1); lado = (t.p - C[np.clip((i * (len(C) - 1)).astype(int), 0, len(C) - 1), :3])[..., 0]
        for j, (k, s, r) in enumerate(D): o = C[int(k * (len(C) - 1)), :3] + V(s * U, 0, 0); d = np.linalg.norm((t.p - o) * V(1.2, .85, .5), axis=-1) / U; t.cor(MA, d < r)
        return t.img
    u = rabiola(m, nome, 'tronco', [tuple(c) for c in C], f, cortes, 10, .16, (.70, .2, .70)); a, b = C[-2][:3], C[-1][:3]; rasgo(m, u, b - uni(b - a) * .006, V(*dir_) * U, larg * U, (.70, .2, .70), lambda t: (t.cor(RS), t.cor(RSE, t.c > .55), t.img)[-1], bicos, .004)
ponta('ponta', [(-10, 604, -82, 17), (-30, 548, -122, 26), (-46, 460, -128, 29), (-66, 372, -112, 34), (-74, 318, -122, 35), (-56, 250, -162, 38), (-20, 195, -214, 41), (36, 152, -264, 42), (84, 122, -300, 36)], (0, 4, 8, 12), [(.28, 0, 15), (.45, 0, 19), (.74, 8, 21), (.92, -4, 22)], .60, (92, 44, -50), ((-.75, .80), (0, .34), (.75, 1.05)), 32)
ponta('faixa', [(10, 604, -82, 15), (16, 520, -104, 23), (2, 430, -98, 27), (0, 372, -108, 30), (22, 316, -142, 32), (58, 268, -186, 33), (100, 238, -222, 32)], (0, 4, 8), [(.35, 0, 15), (.52, 0, 17), (.80, 4, 17), (.97, -2, 17)], .66, (96, 24, -44), ((-.75, 1.1), (0, .40), (.75, .85)), 25)
# ---- movimento
def bote(Z, pn):
    arma = {**dois(m, (.70, -.40, -.45), (.55, .10, -.60)), **pes((.02, 0, .04, 0), (.02, 0, -.06, 10)), 'baixa': .40, 'leva': -.05, 'tronco': (18, 0, 0), 'cabeca': (-12, 0, 0)}; fundo = {**arma, 'baixa': .50, 'tronco': (24, 0, 0), 'cabeca': (-16, 0, 0)}
    ar = {**dois(m, (.62, .70, .45), (.40, .72, .60)), 'salto': .20, 'pos': (0, 0, .10), 'quadril': (6, 0, 0), 'tronco': (-16, 0, 0), 'cabeca': (4, 0, 0), **par('coxa', -46, 0, 14), **par('canela', 60), **par('pe', 10)}
    crava = {**dois(m, (.30, -.55, .80), (.05, -.62, .80)), **pes((.05, 0, .30, 0), (.05, 0, .06, 12)), 'baixa': .44, 'leva': .08, 'tronco': (28, 0, 0), 'cabeca': (-22, 0, 0)}
    return cena((0, Z), (.20, arma), (.32, fundo), (.42, ar, 'bate'), (.49, {**ar, 'salto': .16, 'pos': (0, 0, .20), 'tronco': (0, 0, 0)}), (.57, crava, 'cai'), (.70, {**crava, 'baixa': .38}), (.86, {**Z, 'baixa': .14}), (1, Z))
anima_bipede(m, ((.72, -.68, .12), (.50, -.80, .34)), 'garra', 'frente', passo=28, cenas=dict(ataque=bote), tempos=dict(andar=.72, ataque=1.15), mexe={'orelha': (4, 0, 3), 'rabo': (5, 8, 0), **{f'{n}{i}': (1.5, 0, 2) for n, k in (('ponta', 4), ('faixa', 3)) for i in range(1, k + 1)}})
rv.margem(m); OL, NO = rv.pousa(m, cabeca, 38 * U, P(0, 524, 0)[1], .020)
MED = rv.medidas('leaflynx', OL, NO, .205, dict(y=L - .001, z=float(na_pele(K, 0, L + .001)[2]), l=.010, fim=float(na_pele(K, 15 * X_, L + .001)[2]), k=.10, teto=q(0, 290, 0)[1], pintada=0), iris=[[250, 206, 84], [226, 158, 34], [142, 84, 14]], longe=4.4)
olho_livre(MED, 8, 1.02, 1.22)
CARAS = rv.caras(dict(abre=1.45, bravo=1.1, sorriso=.5, boca=0, pupila=.8), feliz=dict(boca=.7), animado=dict(boca=.95, abre=1.6), bravo=dict(boca=.7), assustado=dict(boca=.8, abre=1.7), desconfiado=dict(abre=.8))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cabeca, MED, CARAS, tudo=True) else 1)
