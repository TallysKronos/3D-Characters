"""008 Chaspiral, refeito do zero pela ficha: boneca-pipa de cachos em espiral, rosto em ponta de losango, cartola de xicara com folhas, capa de borboleta meio verde meio rosa, laco com losango de ouro, pirulito e rabiola de guizo e pingentes; boca pequena pintada, sem cavidade.
Medidas lidas na ficha com regua (potro.py). Do 008 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from voo import *
from armadura import *
from vivo import *
from canino_vivo import *
from voo import poli, rabiola
PE, PEE, RO, ROE, VD, VDE, AG, OU, OUE, CF, BO, LG, TINTA = map(c1, ('ffe8cc', 'f0bf98', 'f4627a', 'c8364f', '1fa39f', '0f6f74', '9fe0cf', 'fbb22c', 'c97c10', 'b8691c', '8e2740', 'f58a94', '2a0f16')); creme, rosa, verde, ouro = duas(PE, PEE), duas(RO, ROE), duas(VD, VDE), duas(OU, OUE)
R = Regua(.00133, 870, 775); K_ = R.k; p = lambda a, X, Y: tuple(R.p(a * K_, X, Y)); m = Mascote('Chaspiral', (1024, 1024), 15000, min_tri=300)
m.osso('tronco', None, p(0, 868, 430)); m.osso('cabeca', 'tronco', p(0, 850, 345)); m.osso('broto', 'cabeca', p(15, 860, 122)); m.osso('capa', 'tronco', p(22, 900, 358), True); m.osso('asa', 'tronco', p(52, 862, 388), True); m.osso('cacho', 'cabeca', p(82, 880, 262), True)
def meia(q, n=17, e=.92):
    """Meia volta deitada: q = (Y, X de tras, X da frente, meia largura)."""
    Y, b, f, w = q; c, d = (b + f) / 2, (f - b) / 2; return [R.p(max(0., w) * np.sin(g) ** e if 0 < g < 3.14 else 0, c + d * np.cos(g), Y) for g in np.linspace(0, np.pi, n)]
macio = lambda L: [(q[0], q[1], q[2], max(0, q[3])) for q in suave(np.array(L, float), 2)]
# ---- cabeca: rosto creme recortado em W no cabelo
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K_; t.cor(RO); t.cor(ROE, (t.n[..., 1] < -.35) | (X > 905)); f = (X < 858) & poli(a, Y, [(-1, 249), (0, 249), (32, 209), (90, 272), (72, 318), (78, 330), (34, 352), (-1, 362)]); t.cor(PE, f); t.cor(PEE, f & (t.n[..., 1] < -.72))
    b = (X < 800) & poli(a, Y, [(-1, 316), (3, 315), (11, 312), (8, 323), (3, 330), (-1, 331)]); t.cor(BO, b); t.cor(LG, b & (Y > 324)); return t.img
molde(m, 'cabeca', [meia(q) for q in macio([(196, 858, 858, 0), (202, 905, 822, .056), (222, 930, 794, .096), (250, 940, 776, .122), (276, 940, 767, .132), (300, 930, 766, .125), (320, 910, 772, .102), (337, 882, 786, .068), (349, 850, 806, .034), (355, 828, 828, 0)])], cara, 4.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# ---- cachos: a mecha sai da raiz, faz a volta e enrola ate o miolo
def cacho(o, raiz, c, X, fora, sent, ini, cor, par=False, voltas=1.35, Xr=None):
    n = 24; r0 = fora * .40; pts = []; s = -1 if c[0] < 0 else 1; ini = ini if c[0] >= 0 else 180 - ini; sent = sent if c[0] >= 0 else -sent
    for i in range(n): k = i / (n - 1); g = np.radians(ini) + sent * 2 * np.pi * voltas * k; q = (fora - r0) * (1 - .80 * k ** 1.1); pts.append((*R.p((c[0] + np.cos(g) * q) * K_, X, c[1] - np.sin(g) * q), r0 * (1.04 - .60 * k) * K_))
    P = np.array([(*R.p(raiz[0] * K_, Xr or X, raiz[1]), r0 * .9 * K_)] + pts); T = uni(np.gradient(P[:, :3], axis=0)); T[:, 2] = 0; T = uni(T)
    def pinta(t):
        d = np.hypot((abs(t.x) if par else t.x * s) / K_ - abs(c[0]), R.Y(t.y) - c[1]); a_, b_ = cor(t); t.cor(a_, t.v >= 0); t.cor(b_, (d < fora * .24) | (t.n[..., 1] < -.55)); return t.img
    m.tubo(o, [(*q[:3], q[3], q[3] * .95) for q in P], pinta, 8, (0, 0, 1), par, 1.2, tampa=False, livre=not par, tang=list(T), corte=[np.cross(t, V(0, 0, 1)) for t in T])
ros = lambda t: (RO, ROE)
cacho('cacho', (56, 226), (126, 220), 900, 64, -1, 165, ros, True, Xr=880); cacho('cacho', (62, 306), (146, 318), 905, 59, -1, 165, ros, True, Xr=885); cacho('cacho', (48, 270), (92, 286), 968, 50, -1, 140, ros, True, Xr=915); cacho('cacho', (30, 318), (66, 366), 958, 40, -1, 110, ros, True, Xr=915)
# ---- cartola de xicara, um pouco torta
E0 = uni(V(.11, 1, 0)); L0 = uni(V(1, -.11, 0)); base = V(*p(3, 862, 196))
def anel_(L, pinta, o='cabeca', n=16, dens=1.3): m.tubo(o, [(*(base + E0 * h * K_), r * K_, r * K_) for h, r in L], pinta, n, (0, 0, 1), livre=True, tampa=False, dens=dens, tang=[E0] * len(L), corte=[L0] * len(L))
def xic(t): d = t.p - base; u, h = d @ L0 / K_, d @ E0 / K_; t.cor(PE); t.cor(PEE, (h < 20) | (t.n[..., 0] > .8)); t.cor(OU, (t.n[..., 2] > .2) & (abs(h - 47) < 17) & (abs(u) < 3 + .75 * abs(h - 47))); return t.img
anel_([(0, 0), (0, 58), (5, 68), (11, 68), (14, 50)], creme); anel_([(10, 48), (22, 52), (50, 62), (78, 71), (82, 70), (80, 64), (72, 60)], xic, dens=2.); anel_([(74, 63), (74, 0)], lambda t: (t.cor(OU), t.cor(CF, np.hypot(*(np.stack([(t.p - base) @ L0, t.p[..., 2] - base[2]]) / K_)) < 48), t.img)[-1])
aro(m, 'cabeca', tuple(base + L0 * -72 * K_ + E0 * 48 * K_), 21 * K_, 21 * K_, 7.5 * K_, creme, 12, (0, 0, 1))
folha_ = lambda t: (t.cor(VD), t.cor(VDE, t.c > .5), t.img)[-1]
for L in ([(15, 862, 135, 5), (0, 862, 100, 24), (-22, 864, 62, 38), (-32, 868, 30, 24), (-33, 869, 24, 20)], [(22, 872, 135, 5), (38, 885, 105, 17), (66, 905, 74, 27), (88, 922, 54, 21), (91, 925, 50, 18)]): armadura_ = [(*R.p(a * K_, X, Y), w * K_) for a, X, Y, w in L]; lamina(m, 'broto', armadura_, .012, folha_, (0, 0, 1), .012, False, 1.3)
# ---- tronco em losango: verde de um lado, rosa do outro
def corpo_(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K_; e = t.x < 0; b = Y > 432 - .45 * a; t.cor(VD); t.cor(VDE, (Y > 462) | (X > 890)); t.cor(RO, b & ~e); t.cor(ROE, b & ~e & (Y > 464)); t.cor(PE, (X < 870) & b & (abs(Y - 452 - .25 * a) < 7 - .12 * a) & (a > 8)); t.cor(OU, (X < 860) & (abs(Y - 418) < 24) & (a < 6.5 * (1 - abs(Y - 418) / 24))); return t.img
sem_espelho(m, 'tronco', 'cabeca', [(0, (775 - Y) * K_, (870 - (b + f) / 2) * K_, w * K_, (b - f) / 2 * K_) for Y, b, f, w in ((345, 872, 850, 16), (362, 892, 828, 40), (398, 904, 816, 50), (436, 922, 814, 64), (466, 930, 816, 74), (498, 900, 826, 44), (533, 852, 848, 2))], corpo_, 2.)
for s in (-1, 1):                                                          # gola e laco
    c_ = verde; chapa(m, 'tronco', [[R.p(s * a * K_, X, Y) for a, X, Y in l] for l in ([(0, 806, 372), (30, 806, 352), (58, 822, 348)], [(6, 800, 392), (40, 804, 384), (72, 832, 372)], [(12, 802, 402), (44, 808, 412), (66, 836, 404)])], .010, c_, (0, 0, 1), False, 1.2)
    chapa(m, 'tronco', [[R.p(s * a * K_, X, Y) for a, X, Y in l] for l in ([(4, 796, 362), (34, 790, 346), (62, 806, 336)], [(4, 792, 370), (36, 784, 364), (68, 804, 362)], [(4, 796, 378), (34, 790, 384), (60, 806, 388)])], .014, lambda t: (t.cor(RO), t.cor(ROE, (t.c < .28) | (t.r > .72)), t.img)[-1], (0, 0, 1), False, 1.2)
m.tubo('tronco', [(*p(0, 786, Y), r * K_, r * .6 * K_) for Y, r in ((350, 0), (371, 19), (394, 0))], lambda t: (t.cor(OU), t.cor(OUE, t.x > 0), t.img)[-1], 4, (1, 0, 0), livre=True, tampa=False)
# ---- capa de borboleta
for s, o in ((-1, 'capa_D'), (1, 'capa_E')):
    A_, B_ = (VD, VDE) if s < 0 else (RO, ROE); G = lambda L: [[R.p(s * a * K_, X, Y) for a, X, Y in l] for l in L]
    def cima(t, A_=A_, B_=B_, s_=s): a, Y = abs(t.x) / K_, R.Y(t.y); t.cor(A_); t.cor(B_, Y > 262 + .42 * a); t.cor(OU if s_ < 0 else PE, (np.hypot(a - 160, Y - 322) < 34) & (np.hypot(a - 171, Y - 312) > 33)); return t.img
    def baixo(t, A_=A_, B_=B_): a, Y = abs(t.x) / K_, R.Y(t.y); t.cor(A_); t.cor(B_, Y < 388 + .22 * a); t.cor(PE, abs(Y - 512 + .0045 * (a - 95) ** 2) < 7); return t.img
    chapa(m, o, G([[(4, 896, 332), (4, 896, 346), (4, 896, 358)], [(105, 935, 262), (102, 935, 312), (82, 930, 362)], [(168, 965, 234), (165, 968, 306), (128, 955, 374)], [(214, 992, 214), (212, 996, 285), (190, 985, 352)]]), .011, cima, (0, 0, -1), False, 1.3)
    chapa(m, o, G([[(4, 900, 350), (6, 900, 360), (10, 900, 370)], [(110, 925, 378), (92, 925, 420), (62, 920, 440)], [(205, 950, 425), (190, 950, 480), (120, 942, 518)]]), .011, baixo, (0, 0, -1), False, 1.3)
    cacho(o, (s * 196, 232), (s * 262, 228), 1000, 54, -1, 145, (lambda t: (VD, ROE)) if s < 0 else ros, voltas=1.35, Xr=988); bola(m, o, p(s * 210, 984, 216), 13 * K_, ouro, n=9)
cacho('capa_E', (178, 392), (214, 468), 950, 50, -1, 75, ros, Xr=945); cacho('tronco', (2, 500), (20, 545), 900, 37, -1, 150, ros, Xr=890)
friso(m, 'capa_D', [p(-28, 905, 372), p(-95, 940, 330)], 5 * K_, ouro, False, 6); bola(m, 'tronco', p(0, 902, 350), 17 * K_, creme, n=9)
# ---- bracos
def tubo_(o, L, pinta, n=10, dens=1.2): m.tubo(o, [(*R.p(a * K_, X, Y), r * K_, r * K_ * .92) for a, X, Y, r in L], pinta, n, (0, 0, 1), livre=True, dens=dens)
manga = lambda A_, B_: (lambda t: (t.cor(A_), t.cor(B_, (t.n[..., 1] < -.15)), t.img)[-1])
tubo_('asa_D', [(-44, 862, 380, 15), (-86, 856, 398, 27), (-140, 850, 422, 35), (-184, 846, 432, 33), (-190, 846, 432, 20)], manga(VD, VDE)); tubo_('asa_D', [(-182, 846, 432, 28), (-190, 845, 433, 31), (-206, 845, 435, 30), (-212, 845, 435, 22)], ouro)
elip(m, 'asa_D', p(-234, 844, 439), (24 * K_, 21 * K_, 13 * K_), creme, False, 10)
for (a, Y), r in (((-256, 398), 8.5), ((-288, 424), 8.5), ((-284, 460), 8.5), ((-250, 484), 8.5)): c = V(-236 , 440, 0); tubo_('asa_D', [(-236, 844, 440, r), ((-236 + a) / 2, 843, (440 + Y) / 2, r * 1.05), (a * .97 - 7, 842, 440 + (Y - 440) * .93, r * 1.08), (a, 842, Y, r * .5)], creme, 7)
tubo_('asa_E', [(44, 860, 380, 15), (78, 846, 398, 26), (118, 822, 424, 33), (148, 806, 436, 30), (154, 802, 437, 18)], manga(RO, ROE)); tubo_('asa_E', [(146, 806, 436, 26), (153, 802, 437, 29), (165, 795, 438, 28), (170, 792, 438, 20)], ouro)
elip(m, 'asa_E', p(183, 786, 436), (20 * K_, 24 * K_, 18 * K_), creme, False, 10)
a0, a1 = V(*p(122, 792, 526)), V(*p(214, 772, 382)); friso(m, 'asa_E', [a0, (a0 + a1) / 2, a1], 6.5 * K_, creme, False, 8); [bola(m, 'asa_E', tuple(a0 + (a1 - a0) * f), r * K_, ouro, n=9) for f, r in ((.0, 9), (.30, 11), (1., 12))]
for i in range(4): f = .52 + .085 * i; c = a0 + (a1 - a0) * f + V(.004, 0, .017); elip(m, 'asa_E', tuple(c), (13 * K_, 7.5 * K_, 9 * K_), creme, False, 7)
C = V(*p(232, 768, 360)); rg = 40 * K_
def pir(t): x, y = t.x - C[0], t.y - C[1]; d, g = np.hypot(x, y) / rg, np.arctan2(y, x) / (2 * np.pi); t.cor(AG); t.cor(OU, (d > .76) | ((d < .62) & ((d / .30 - g) % 1 < .42))); t.cor(OUE, d > .97); return t.img
sem_espelho(m, 'asa_E', 'tronco', [(C[0], C[1], C[2] + z, r * rg, r * rg) for z, r in ((-.013, 0), (-.013, .90), (-.007, 1.), (.007, 1.), (.013, .90), (.013, 0))], pir, 2.6, (1, 0, 0), (0, 1, 0), 8)
# ---- rabiola, guizo e pingentes
u = rabiola(m, 'cauda', 'tronco', [(*p(a, X, Y), r * K_) for a, X, Y, r in ((0, 905, 462, 13), (-18, 942, 486, 14), (-52, 938, 516, 14), (-70, 885, 548, 14), (-64, 856, 580, 13.5), (-28, 872, 612, 13), (18, 912, 630, 12.5), (58, 935, 638, 12))], verde, (0, 3, 5), 8, 1.)
bola(m, u, p(70, 936, 642), 17 * K_, verde, n=9); bola(m, u, p(86, 932, 664), 10 * K_, ouro, n=8); g0 = p(104, 925, 700)
def guizo(t): x, y = t.x - g0[0], t.y - g0[1]; t.cor(OU); t.cor(OUE, y < -.022); f = abs(t.z - g0[2]) > .01; t.cor(TINTA, f & ((np.hypot(x - .006, y - .004) < .009) | ((abs(x - .006 + 3.2 * (y + .02) ** 2 * 10) < .003) & (y < 0) & (y > -.034)))); return t.img
sem_espelho(m, u, 'cauda2', [(g0[0], g0[1] + .051 * np.sin(q), g0[2], .051 * max(0, np.cos(q)), .051 * max(0, np.cos(q))) for q in np.radians([-90, -65, -38, -12, 12, 38, 65, 90])], guizo, 2.2)
aro(m, 'cauda2', p(-28, 868, 650), 12 * K_, 12 * K_, 4 * K_, creme, 10, (0, 0, 1)); friso(m, 'cauda2', [p(-22, 872, 612), p(-28, 868, 640)], 5 * K_, ouro, False, 6)
for (a, Y, w, h, X), A_, B_ in (((-74, 686, 26, 24, 878), RO, ROE), ((-56, 722, 27, 38, 858), PE, PEE), ((16, 722, 31, 40, 862), AG, VD), ((-8, 688, 13, 17, 850), PE, PEE), ((52, 748, 20, 24, 872), OU, OUE)):
    c = V(*p(a, X, Y)); w, h = w * K_, h * K_; q = V(*p(-28, 868, 662)); friso(m, 'cauda2', [q, c + V(0, h * .8, 0)], 3 * K_, ouro, False, 5)
    def pin(t, c=c, w=w, h=h, A_=A_, B_=B_): x, y = abs(t.x - c[0]) / w, abs(t.y - c[1]) / h; t.cor(A_); t.cor(B_, x * .9 + y > .98); t.cor(OU, (x * 1.0 + y * .9 < .40) & (h > .045)); return t.img
    m.tubo('cauda2', [(c[0], c[1] + h * y, c[2], w * r, w * r * .36) for y, r in ((1, .20), (.42, 1), (-.35, .92), (-1, .10))], pin, 8, (0, 0, 1), livre=True, dens=1.8)
src = open(AQUI + '/008_chaspiral.py', encoding='utf8').read(); exec(compile(src[src.index('anima_voa(m, .08'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 0, .0215, .0300; OC, NO = rv.pousa(m, cara, 43 * K_, R.p(0, 0, 283)[1], .014); NO = uni(NO * V(1, .7, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '1b8f92', 'ffe8cc', '2a0f16', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('chaspiral', OC, NO, KO, iris=[[92, 214, 204], [28, 150, 152], [10, 84, 96]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 10, sobe=.0045)
CARAS = rv.caras(dict(abre=1.75, bravo=0, pupila=.75, boca=0, sorriso=0), animado=dict(abre=1.95, pupila=.9), bravo=dict(abre=1.4, bravo=.9), assustado=dict(abre=2.1, pupila=.5), triste=dict(bravo=-.4), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # boca pintada, sem mandibula
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
