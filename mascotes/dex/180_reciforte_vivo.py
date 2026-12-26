"""180 Reciforte, refeito do zero pela ficha: caranguejo-fortaleza de casco em duas camadas com barra de ouro em degraus, rosto na aba da frente, no da sorte, corda com amarras, quatro folhas-pipa, seis patas de gomo, foice e cauda trancada com bandeira de raio; boca pintada, sem cavidade.
Medidas lidas na ficha com regua (potro.py). Do 180 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from medidas import *
from vivo import *
from canino_vivo import *
from voo import poli, molde
MA, MAE, CL, OU, OUE, CR, CRE, CA, CAE, RS, BO, TINTA = map(c1, ('2f7d6c', '1b544a', '56a18a', 'fcc02c', 'cc8a10', 'fbeed2', 'd8bf96', '57495c', '392e3e', 'ec7eb4', '7c1c3c', '100c12')); mar, ouro, creme, carvao = duas(MA, MAE), duas(OU, OUE), duas(CR, CRE), duas(CA, CAE)
R = Regua(.00176, 870, 690); K_ = R.k; p = lambda a, X, Y: tuple(R.p(a * K_, X, Y)); m = Mascote('Reciforte', (1024, 1024), 15000, min_tri=300)
P1, P2, P3 = [(92, 800, 482), (152, 752, 500), (196, 704, 652)], [(112, 872, 474), (206, 868, 490), (276, 862, 652)], [(92, 950, 480), (158, 1012, 500), (206, 1080, 652)]
quadrupede(m, p(0, 920, 450), p(0, 840, 450), p(0, 745, 455), *[p(*q) for q in P1], *[p(*q) for q in P3])
for o, pai, q, l in (('meia', 'quadril', p(*P2[0]), True), ('meia2', 'meia', p(*P2[1]), True), ('meia3', 'meia2', p(*P2[2]), True), ('folha', 'tronco', p(38, 880, 306), True), ('folhab', 'tronco', p(78, 905, 318), True), ('foice1', 'tronco', p(-112, 775, 492), False), ('foice2', 'foice1', p(-200, 735, 492), False)): m.osso(o, pai, q, l)
# ---- casco: h = volta (0 frente, 90 lado, 180 costas); a beirada de baixo tem altura propria em cada lado
TOPO = 300.
def beira(h): h = abs(np.degrees(h)); return np.interp(h, [0, 6, 14, 15, 27, 28, 44, 45, 62, 63, 90, 112, 113, 150, 151, 180], [499, 482, 476, 482, 470, 477, 460, 466, 446, 452, 431, 436, 426, 424, 416, 412])
def raio(h): return (206 * abs(np.sin(h)) ** 1.0 * (1 + .0 * h), np.where(np.cos(h) > 0, 192, 188) * np.cos(h))
def Ps(h, Y, e=0.):
    b = beira(h); s = np.clip((b - Y) / (b - TOPO), 0, 1); c = np.sqrt(1 - s ** 2) ** 1.05; x, z = raio(h); return V((x + e * abs(np.sin(h))) * c * (1 if h >= 0 else -1), 690 - Y + e * s, z * c + e * np.cos(h) * c) * K_
OV, KO = [], .30
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K_; b = np.interp(np.arctan2(a, 870 - X), *(lambda H: (H, beira(H)))(np.linspace(0, np.pi, 721))); t.cor(MA); t.cor(MAE, (Y < 432) & (X < 800)); t.cor(OU, Y > b - 13); t.cor(OUE, Y > b - 2.5); olho_solto(t, OV, KO, 'd9569c', '100c12'); return t.img
hs = np.radians(np.r_[0, 3, 6, 10, 14, 15, 21, 27, 28, 36, 44, 45, 54, 62, 63, 76, 90, 101, 112, 113, 132, 150, 151, 166, 180]); G = np.array([[Ps(h, beira(h) + (TOPO - beira(h)) * f) for h in hs] for f in (0, .06, .14, .25, .38, .52, .68, .83, .94, 1.)]); G[:, 0, 0] = G[:, -1, 0] = 0
molde(m, 'cabeca', G, cara, 1.); OV[:] = rv.pousa(m, cara, 56 * K_, R.p(0, 0, 449)[1], .012); OV[1] = uni(OV[1] * V(.8, .3, 1)); m.pecas.pop()
peso = lambda G: degrau(G[..., 2], .06, .20) * degrau(-G[..., 1], -(690 - 330) * K_, -(690 - 420) * K_); w = peso(G); couro(m, ['tronco', 'cabeca'], G, np.stack([1 - w, w], -1), cara, 2.6, p(0, 870, 440))
# segunda camada: capa da frente, com pontas dos lados, que sobe ate a corda
def borda(h): h = abs(np.degrees(h)); return np.interp(h, [0, 30, 31, 34, 62, 63, 90, 100, 118], [411, 404, 384, 380, 410, 402, 432, 380, 338])
hc = np.radians(np.r_[-118, -108, -100, -90, -78, -63, -62, -50, -42, -34, -31, -30, -20, -10, 0, 10, 20, 30, 31, 34, 42, 50, 62, 63, 78, 90, 100, 108, 118])
def capa_(t): r = t.v if False else 0; X, Y = R.X(t.z), R.Y(t.y); h = np.arctan2(abs(t.x), t.z + 1e-6); H = np.linspace(0, np.radians(118), 721); b = np.interp(h, H, borda(H)); t.cor(CL); t.cor(MA, (abs((np.degrees(h) / 26) % 1 - .5) < .05) & (Y < 372)); t.cor(OU, Y > b - 14); t.cor(OUE, Y > b - 2.5); return t.img
Gc = np.array([[Ps(h, borda(h) + 1, -4) for h in hc]] + [[Ps(h, borda(h) + (TOPO - borda(h)) * f, 13) for h in hc] for f in (0, .07, .15, .27, .42, .58, .75, .90, 1.)]); w = peso(Gc); couro(m, ['tronco', 'cabeca'], Gc, np.stack([1 - w, w], -1), capa_, 2., p(0, 870, 440)); m.pecas[-1].update(par=False)
# ---- barriga creme com a boca pintada, presas e sobrancelhas
def bar(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K_; t.cor(CR); t.cor(CRE, t.n[..., 1] < -.35); f = X < 735; b = f & poli(a, Y, [(-1, 490), (24, 490), (19, 508), (9, 518), (-1, 520)]); t.cor(BO, b); t.cor(RS, b & (Y > 508)); t.cor(CRE, (abs(Y - 512 + .12 * (X - 800)) < 1.3) & (a > 60)); return t.img
m.tubo('tronco', [(*p(0, X, Y), a * K_, b * K_) for X, Y, a, b in ((694, 496, 26, 14), (704, 500, 54, 30), (730, 500, 84, 42), (780, 492, 112, 50), (850, 484, 126, 54), (920, 474, 118, 50), (975, 462, 84, 38), (1005, 452, 30, 18))], bar, 18, (0, 1, 0), dens=2., livre=True)
mecha(m, 'cabeca', R, [(28 * K_, 694, 476, 11), (30 * K_, 684, 496, 10.5), (26 * K_, 686, 522, 0)], creme, .9); mecha(m, 'cabeca', R, [(50 * K_, 708, 472, 7), (52 * K_, 700, 486, 6.5), (50 * K_, 702, 502, 0)], creme, .9)
def frente(a, Y, e=0.):
    """Ponto do casco visto de frente."""
    H = np.linspace(0, np.pi / 2, 181); q = np.array([Ps(x, Y, e) for x in H]); i = np.interp(abs(a) * K_, q[:, 0], H); r = Ps(i, Y, e); return V(r[0] * (1 if a >= 0 else -1), r[1], r[2])
so = [frente(a, Y, e) for a, Y, e in ((28, 459, 6), (44, 446, 8), (64, 433, 8), (88, 424, 4))]; m.tubo('cabeca', [(*q, r * K_, r * K_) for q, r in zip(so, (3.5, 5.2, 5.2, 0))], creme, 8, (0, 0, 1), True, tampa=False); bola(m, 'cabeca', tuple(frente(27, 461, 6)), 8.5 * K_, ouro, True, 9)
# ---- placa em leque atras
def leque_(t): Y, a = R.Y(t.y), abs(t.x) / K_; t.cor(MA); z = abs((a / 26 % 1) - .5) * 14; t.cor(CR, (Y > 506 + z) & (Y < 540 + z)); t.cor(MAE, abs((np.arctan2(a, Y - 395) / .28) % 1 - .5) < .05); t.cor(OU, (t.c < .10) | (t.c > .90) | (t.r > .90)); return t.img
chapa(m, 'quadril', [[p(a, X + .0006 * (3600 - a * a), Y + d) for a, d in zip(l, (0, 0, 0, 0, 0))] for l, X, Y in (((-58, -29, 0, 29, 58), 1016, 428), ((-108, -54, 0, 54, 108), 1020, 486), ((-76, -38, 0, 38, 76), 1008, 530), ((-62, -31, 0, 31, 62), 1004, 534), ((-3, -1, 0, 1, 3), 965, 590))], .014, leque_, (0, 0, -1), False, 1.6)
# ---- corda, amarras e no da sorte
def amarra(o, c, d, r, par=False): d = uni(V(*d)); c = V(*c); m.tubo(o, [(*(c + d * h * K_), r * q * K_, r * q * K_) for h, q in ((-10, .82), (-7, 1.), (-2, 1.), (0, .86), (2, 1.), (7, 1.), (10, .82))], ouro, 10, tuple(uni(np.cross(d, V(.31, .2, .9)))), par, livre=not par)
Rz = V(0, 0, -.045); arco_ = [Ps(np.radians(100), Y, 19) for Y in (372, 352, 334, 318, 306)] + [V(0, (690 - 286) * K_, -.030)]; lado = [q * V(-1, 1, 1) for q in arco_[:-1]]; friso(m, 'tronco', lado + arco_[::-1], 6.5 * K_, creme, False, 8)
for i in (1, 3): amarra('tronco', arco_[i], arco_[i + 1] - arco_[i - 1], 10.5, True)
amarra('tronco', arco_[-1], (1, 0, 0), 11.5)
tras = [arco_[-1]] + [V(0, (690 - Y) * K_, (870 - X) * K_) for X, Y in ((910, 306), (955, 330), (1000, 370), (1018, 388))]; friso(m, 'tronco', tras, 6.5 * K_, creme, False, 8); amarra('tronco', tras[2], tras[3] - tras[1], 10.5)
friso(m, 'tronco', [frente(0, 336, 20), frente(0, 316, 20), V(0, (690 - 296) * K_, .05), arco_[-1]], 5.5 * K_, creme, False, 8)
def laco_(c, a, b, g, n=12): friso(m, 'tronco', [tuple(frente(c[0] + a * np.cos(q) * np.cos(g) - b * np.sin(q) * np.sin(g), c[1] + a * np.cos(q) * np.sin(g) + b * np.sin(q) * np.cos(g), 19)) for q in np.linspace(0, 2 * np.pi, n + 1)[:-1]], 4.6 * K_, ouro, False, 7, True)
laco_((-31, 364), 22, 11, 0); laco_((31, 364), 22, 11, 0); laco_((0, 342), 14, 10, np.pi / 2); laco_((0, 412), 17, 11, np.pi / 2); friso(m, 'tronco', [tuple(frente(a, Y, 21)) for a, Y in ((-10, 372), (6, 384), (4, 397))], 4.6 * K_, ouro, False, 7); friso(m, 'tronco', [tuple(frente(a, Y, 24)) for a, Y in ((10, 372), (-6, 384), (-4, 397))], 4.6 * K_, ouro, False, 7); bola(m, 'tronco', tuple(frente(0, 364, 24)), 9.5 * K_, ouro, n=10)
# ---- quatro folhas-pipa
def fol(t): c, r = t.c - .5, t.r; t.cor(MA); t.cor(OU, (abs(c) > .37) | (r > .90) | (r < .06)); d = np.hypot(c * 1.0, (r - .60) * 1.2); t.cor(CR, (abs(d - .17) < .055) & ((c > -.08) | (r > .62)) | ((abs(c - .13 + .55 * (.55 - r)) < .05) & (r > .22) & (r < .60))); return t.img
for o, L in (('folha', [(36, 878, 312, 9), (42, 888, 282, 17), (52, 910, 238, 25), (68, 940, 200, 21), (90, 980, 163, 0)]), ('folhab', [(76, 904, 322, 9), (92, 920, 300, 17), (120, 950, 276, 24), (146, 985, 256, 19), (174, 1024, 238, 0)])):
    lamina(m, o, [(*p(a, X, Y), w * K_) for a, X, Y, w in L], .013, fol, (.45, .35, .82), .010, dens=1.8); a_, b_ = V(*p(*L[0][:3])), V(*p(*L[1][:3])); amarra(o, a_, b_ - a_, 13, True)
# ---- patas de gomo com aneis de ouro e casco
def casc(t): Y = R.Y(t.y); t.cor(CA); t.cor(CR, (Y > 662) & (t.n[..., 2] > -.35) & (abs(((t.u * 2 + .25) % 1) - .5) > .03)); t.cor(CRE, (Y > 684) & (t.n[..., 2] > -.35)); return t.img
for os_, P in ((('braco', 'antebraco', 'mao'), P1), (('meia', 'meia2', 'meia3'), P2), (('coxa', 'canela', 'pe'), P3)):
    a, b, c = (V(*p(*q)) for q in P); m1 = (a + b) / 2 + V(0, .020, 0); m2 = b * .55 + c * .45 + V((c[0] - b[0]) * .16, .012, (c[2] - b[2]) * .16); friso(m, os_[0], [a, m1, b], 13.5 * K_, carvao, True, 9); friso(m, os_[1], [b, m2, c], 13 * K_, carvao, True, 9); elip(m, os_[0], tuple(a * .92 + m1 * .08), (24 * K_,) * 3, creme, True, 10)
    amarra(os_[0], a * .45 + m1 * .55, m1 - a, 18, True); amarra(os_[1], b, uni(b - m1) + uni(m2 - b), 19, True); amarra(os_[1], m2, c - b, 17.5, True); amarra(os_[2], c + V(0, .010, 0), c - m2 + V(0, -.12, 0), 17, True)
    c0 = c * V(1, 0, 1); m.tubo(os_[2], [(*(c0 + V(0, y * K_, z)), r * K_, r * K_ * 1.12) for y, r, z in ((36, 13, 0), (30, 19, .002), (18, 27, .006), (4, 34, .010), (0, 33, .010))], casc, 12, (0, 0, 1), True, 1.8)
# ---- foice
a = [V(*p(*q)) for q in ((-100, 785, 490), (-150, 755, 478), (-205, 732, 492))]; friso(m, 'foice1', a, 14.5 * K_, carvao, False, 9); elip(m, 'foice1', tuple(a[0]), (25 * K_,) * 3, creme, False, 10); amarra('foice1', a[0] * .45 + a[1] * .55, a[1] - a[0], 19); amarra('foice1', a[1] * .4 + a[2] * .6, a[2] - a[1], 19)
F = suave(np.array([(-186, 738, 508, 16), (-212, 728, 500, 27), (-246, 716, 516, 37), (-264, 708, 552, 38), (-262, 704, 590, 29), (-244, 702, 622, 15), (-218, 700, 642, 0)], float), 3); Pf = np.array([R.p(q[0] * K_, q[1], q[2]) for q in F]); Tf = uni(np.gradient(Pf, axis=0)); rf = np.maximum(F[:, 3], 0) * K_
def foi(t): t.cor(CA); d = np.stack([abs(t.x) * -1 if False else t.x, t.y, t.z], -1); i = np.linalg.norm(d[..., None, :] - Pf, axis=-1).argmin(-1); l = np.cross(Tf, V(0, 0, 1)); s = np.einsum('...i,...i', d - Pf[i], l[i]) / np.maximum(rf[i], .004); v = i / (len(Pf) - 1); t.cor(CAE, s > .7); t.cor(CR, (s < -.12) & (v > .22)); t.cor(CRE, (s < -.75) & (v > .22)); t.cor(OU, (abs(s + .08) < .16) & (v > .20) & (v < .93) | (abs(v - .20) < .035)); return t.img
th = np.linspace(0, 2 * np.pi, 13); Gf = np.array([[q + uni(np.cross(x, V(0, 0, 1))) * r * np.sin(g) + V(0, 0, 1) * r * .42 * np.cos(g) for g in th] for q, x, r in zip(Pf, Tf, rf)]); w = np.zeros((*Gf.shape[:2], 2)); w[..., 0] = 1; couro(m, ['foice2', 'foice1'], Gf, w, foi, 2.2, p(-250, 712, 540)); m.pecas[-1].update(par=False, livre=True); bola(m, 'foice2', p(-194, 728, 514), 13 * K_, ouro, n=10)
# ---- cauda trancada e bandeira de raio
C = [V(*p(*q)) for q in ((0, 1016, 388), (-4, 1052, 384), (-9, 1086, 352), (-13, 1104, 312), (-17, 1106, 268), (-20, 1104, 232))]; m.osso('cauda1', 'quadril', C[0]); m.osso('cauda2', 'cauda1', C[2]); m.osso('cauda3', 'cauda2', C[5])
for o, i, j in (('cauda1', 0, 2), ('cauda2', 2, 5)):
    P = C[i:j + 1]; D = np.r_[0, np.cumsum([np.linalg.norm(y - x) for x, y in zip(P, P[1:])])]; at = lambda s: V(*[np.interp(s, D, [q[k] for q in P]) for k in range(3)]); n = max(3, round(D[-1] / .036))
    for k in range(n): x, y = at(D[-1] * max(0, k - .25) / n), at(D[-1] * (k + 1.15) / n); d = uni(y - x); l = uni(np.cross(d, V(.3, .2, 1))) * .010 * (1 if k % 2 else -1); m.tubo(o, [(*(x - l), .015, .015), (*((x + y) / 2 + l), .027, .027), (*(y - l), .015, .015)], [creme, mar][k % 2], 8, (1, .1, 0), tampa=False, livre=True)
amarra('cauda1', C[0], (0, .3, -1), 17); amarra('cauda3', C[5], (0, 1, 0), 15)
d_, l_ = uni(V(-.42, 1, -.34)), uni(V(-.80, -.62, -.40)); l_ = uni(l_ - d_ * (l_ @ d_))
def ra(t): t.cor(MA); t.cor(CR, (t.c > .30) & (t.c < .70)); t.cor(OU, t.c <= .30); return t.img
chapa(m, 'cauda3', [[C[5] + d_ * (6 + s * 142) * K_ + l_ * (sh * 24 + c * w) * K_ for c in (-1, -.4, .4, 1)] for s, sh, w in ((0, 0, 12), (.26, 0, 22), (.27, .55, 23), (.52, .55, 25), (.53, 1.1, 25), (.78, 1.1, 27), (.79, 1.6, 27), (1., 1.7, 30))], .013, ra, (.6, 0, .8), False, 1.6)
src = open(AQUI + '/180_reciforte.py', encoding='utf8').read(); exec(compile(src[src.index('fo = lambda y'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m)
MED = rv.medidas('reciforte', OV[0], OV[1], KO, iris=[[250, 160, 206], [217, 86, 156], [128, 36, 92]], longe=4.4); MED['olho'] = plano(OV, 24)
CARAS = rv.caras(dict(abre=1.0, bravo=.9, pupila=.55, boca=0, sorriso=0), animado=dict(abre=1.25, bravo=.4), bravo=dict(abre=.9, bravo=1.3), assustado=dict(abre=1.4, pupila=.4), piscadinha=dict(abre=1.05), dormindo=dict(arco=.2))
for c in CARAS.values(): c['boca'] = 0      # boca pintada, sem mandibula
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
