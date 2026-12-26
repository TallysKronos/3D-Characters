"""024 Araruna, refeita do zero pela ficha: arara-pipa de crista vermelha em laminas, cara azul e creme de sobrancelha grossa, bico curvo fechado, asas de vareta com lua creme, garras pretas e cinco rabiolas listradas; sem cavidade no bico.
Medidas lidas na ficha com regua (potro.py e canino_vivo.py). Do 024 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from voo import *
from vivo import *
from canino_vivo import *
from voo import poli, rabiola
AZ, AZE, RU, RUE, LJ, LJE, CR, CRE, OU, OUE, BI, BIE, GA, GAE, TINTA = map(c1, ('174a92', '0f3268', 'ee2c1c', 'b01c14', 'fba21e', 'd07c10', 'fff0d6', 'e6ceac', 'fbb42c', 'cc7f10', 'f6cf94', 'd8a25c', '3a3a46', '22222c', '17111a')); azul, rubro, laranja, creme, ouro, garra = duas(AZ, AZE), duas(RU, RUE), duas(LJ, LJE), duas(CR, CRE), duas(OU, OUE), duas(GA, GAE)
R = ReguaD(.0012, 835, 1010); K_ = R.k; p = lambda x, X, Y: tuple(R.p(x, X, Y)); F = lambda a, Y, z: V(a * K_, (1010 - Y) * K_, z); m = Mascote('Araruna', (1024, 1024), 15000, min_tri=300)
m.osso('tronco', None, p(0, 868, 480)); m.osso('cabeca', 'tronco', p(0, 860, 395)); m.osso('crista', 'cabeca', p(0, 855, 270)); m.osso('asa', 'tronco', tuple(F(80, 357, -.105)), True); m.osso('perna', 'tronco', p(.026, 838, 585), True)
def meia(q, n=17, e=.95):
    """Meia volta deitada: q = (Y, X de tras, X da frente, meia largura)."""
    Y, b, f, w = q; c, d = (b + f) / 2, (f - b) / 2; return [R.p(max(0., w) * np.sin(g) ** e if 0 < g < 3.14 else 0, c + d * np.cos(g), Y) for g in np.linspace(0, np.pi, n)]
macio = lambda L: [(q[0], q[1], q[2], max(0, q[3])) for q in suave(np.array(L, float), 2)]
# ---- corpo de retalhos: peito creme, lados em bicos coloridos
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K_; g = np.degrees(np.arctan2(a, X - 868)); tri = lambda u: abs((u % 1) * 2 - 1); s_ = np.floor((g + 8) / 30).astype(int); i = (np.floor((Y - 380 + 34 * tri((g + 8) / 30) + 17 * (s_ % 2)) / 46).astype(int) + 3 * s_) % 5
    for k, c in enumerate((AZ, RU, AZ, CR, LJ)): t.cor(c, i == k)
    b = 40 + 26 * tri(Y / 40) - .30 * np.clip(Y - 500, 0, 99); t.cor(CR, (g < b) & (Y < 572)); t.cor(CRE, (g < b) & (Y < 572) & (t.n[..., 1] < -.45)); t.cor(RU, (g < b) & (abs(Y - 412 - .10 * g) < 9 * np.clip(g / 60, 0, 1))); t.cor(AZ, (Y > 566 - 12 * tri(g / 30)) & (g < 110)); return t.img
Q = macio([(602, 850, 862, 0), (588, 824, 888, .046), (562, 806, 916, .080), (520, 796, 934, .098), (480, 795, 938, .104), (440, 800, 926, .096), (410, 806, 910, .086), (380, 810, 900, .080), (350, 815, 890, .072)]); h = np.array([q[0] for q in Q]); w = degrau(-h, -425., -385.); couro(m, ['tronco', 'cabeca'], np.array([meia(q) for q in Q]), np.repeat(np.stack([1 - w, w], -1)[:, None], 17, 1), pele, 2.2, p(0, 868, 480))
# ---- cabeca
OV, KO = [], .34
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K_; t.cor(CR); t.cor(CRE, t.n[..., 1] < -.55); tri = abs((Y / 26 % 1) * 2 - 1)
    t.cor(AZ, (X > 856 + 9 * tri) & (Y > 268) & (Y < 392 - .5 * np.clip(900 - X, 0, 99))); t.cor(CR, poli(a, Y, [(-1, 262), (22, 270), (30, 292), (10, 300), (-1, 296)]) & (X > 850)); t.cor(RU, poli(X, Y, [(842, 344), (880, 358), (872, 366), (878, 374), (846, 368)])); t.cor(RU, (X < 828 + 8 * tri) | (Y < 250)); olho_solto(t, OV, KO, '8a3a1c', '17111a')
    t.cor(TINTA, (X > 860) & poli(a, Y, [(20, 322), (32, 304), (72, 278), (78, 290), (72, 300), (44, 316), (26, 334)])); return t.img
molde(m, 'cabeca', [meia(q) for q in macio([(228, 866, 866, 0), (238, 848, 886, .046), (258, 828, 906, .078), (285, 812, 916, .098), (315, 803, 919, .108), (345, 802, 916, .108), (375, 808, 910, .096), (398, 822, 896, .074), (410, 852, 868, 0)])], cara, 4.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# ---- bico
def bico(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(BI); t.cor(BIE, Y > np.interp(X, [900, 950, 975], [348, 352, 372])); t.cor(TINTA, np.hypot(X - 936, Y - 314) < 4.5); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K_, b * K_) for X, Y, a, b in ((892, 338, 32, 34), (915, 334, 36, 37), (938, 334, 35, 35), (957, 344, 30, 29), (970, 362, 23, 21), (976, 384, 13, 12), (976, 408, 0, 0))], bico, 12, (1, 0, 0), livre=True, dens=2.4)
m.tubo('cabeca', [(*p(0, X, Y), a * K_, b * K_) for X, Y, a, b in ((900, 368, 16, 25), (924, 372, 13, 21), (944, 376, 8, 12), (954, 374, 0, 0))], lambda t: (t.cor(BIE), t.cor(TINTA, t.n[..., 1] > .55), t.img)[-1], 10, (1, 0, 0), livre=True)
# ---- crista em laminas
def lam(t): t.cor(RU); t.cor(RUE, (t.n[..., 1] < -.12) | (t.v < .12)); return t.img
for i, q in enumerate(([(0, 906, 272, 18), (0, 908, 232, 20), (0, 886, 186, 0)], [(0, 878, 258, 26), (0, 858, 212, 26), (0, 812, 160, 0)], [(0, 842, 262, 32), (0, 794, 222, 29), (0, 726, 188, 0)], [(0, 822, 296, 34), (0, 756, 262, 30), (0, 676, 252, 0)], [(0, 816, 334, 32), (0, 758, 318, 28), (0, 688, 328, 0)],
    [(.034, 880, 262, 22), (.060, 852, 218, 24), (.070, 812, 178, 0)], [(.064, 856, 274, 26), (.104, 816, 236, 26), (.130, 758, 208, 0)], [(.086, 842, 304, 28), (.130, 792, 280, 26), (.156, 722, 274, 0)], [(.090, 836, 336, 27), (.126, 786, 328, 25), (.142, 722, 338, 0)], [(.076, 826, 366, 25), (.098, 780, 374, 22), (.098, 730, 402, 0)], [(.088, 852, 352, 20), (.110, 818, 374, 18), (.106, 786, 412, 0)])): mecha(m, 'crista', R, q, laranja if i == 9 else creme if i == 10 else lam, .42, q[-1][0] > 0, 6)
# ---- pernas e garras
perna_ = lambda t: (t.cor(OU), t.cor(OUE, (abs((R.Y(t.y) / 13) % 1 - .5) < .10) | (t.n[..., 1] < -.4)), t.img)[-1]
mecha(m, 'perna', R, [(.034, 846, 555, 26), (.032, 846, 582, 22), (.030, 848, 612, 0)], creme, .9); m.tubo('perna', [(*p(x, X, Y), r, r) for x, X, Y, r in ((.030, 840, 582, .018), (.029, 844, 612, .015), (.029, 850, 642, .018), (.029, 854, 655, .014))], perna_, 8, (0, 0, 1), True)
for dx, X1, Y1 in ((-.017, 888, 650), (.006, 902, 652), (.030, 886, 648)):
    x = .029 + dx; m.tubo('perna', [(*p(.029 + dx * .3, 852, 646), .011, .012), (*p(.029 + dx * .8, 872, 640), .0135, .014), (*p(x, X1, Y1), .012, .013)], ouro, 7, (0, 1, 0), True); m.tubo('perna', [(*p(x, X1 - 4, Y1), .0125, .0135), (*p(x + dx * .1, X1 + 16, Y1 + 8), .0105, .011), (*p(x + dx * .1, X1 + 20, Y1 + 36), 0, 0)], garra, 7, (1, 0, 0), True, tampa=False)
m.tubo('perna', [(*p(.029, 850, 648), .011, .011), (*p(.030, 832, 656), .012, .012)], ouro, 7, (0, 1, 0), True); m.tubo('perna', [(*p(.030, 834, 655), .011, .011), (*p(.030, 822, 668), .009, .009), (*p(.030, 830, 690), 0, 0)], garra, 7, (1, 0, 0), True, tampa=False)
# ---- asas de vareta: lua creme, bicos laranja e vermelhos, penas em leque junto do corpo
Z = lambda a: -.105 - .10 * np.clip((a - 80) / 180, 0, 1) if a >= 80 else -.105 + .055 * (80 - a) / 80
f = lambda a, Y: F(a, Y, Z(a)); S1, A, B, C, RZ = f(80, 357), f(232, 266), f(262, 402), f(193, 498), f(0, 446)
def tela(t):
    a, Y = abs(t.x) / K_, R.Y(t.y); g = np.degrees(np.arctan2(Y - 357, a - 80)); d = np.hypot(a - 80, Y - 357); t.cor(AZ); t.cor(LJ, a > 206 - .16 * abs(Y - 380) + 6 * (Y / 30 % 1)); t.cor(RU, (a > 226 - .5 * np.clip(Y - 420, 0, 99)) & (Y > 398)); t.cor(CR, (np.hypot(a - 192, Y - 372) < 56) & (np.hypot(a - 210, Y - 368) > 55) & (g < 50))
    for k, c in zip((50, 66, 78, 92, 107, 122), (LJ, RU, LJ, CR, RU, AZ)): t.cor(c, g > k + 3 * ((d / 40) % 1))
    t.cor(AZ, (g > 78) & (d > 150)); t.cor(RU, (g > 122) & (d < 90)); return t.img
for P in ([S1, A, f(238, 318), f(243, 366), B], [S1, B, f(256, 446), f(238, 432), f(230, 470), f(213, 462), C], [S1, C, f(172, 504), f(152, 540), f(140, 508), f(120, 560), f(103, 514), f(82, 566), f(62, 520), f(42, 566), f(24, 512), f(0, 548), RZ]): pano(m, 'asa' if P[1] is not C else 'tronco', P, tela, tela, dens=1.6)
bambu = lambda t: (t.cor(OU), t.cor(OUE, (t.n[..., 1] < -.35) | (abs((t.v * 5) % 1 - .5) < .06)), t.img)[-1]
for q in (A, B, C): friso(m, 'asa', [S1, (S1 + q) / 2, q], .0095, bambu, True, 7)
friso(m, 'tronco', [S1, RZ], .0105, bambu, True, 7)
def no_(o, q, r, par=True): bola(m, o, tuple(q), r, ouro, par, 9); no_flor(m, o, V(*q) + V(0, 0, r * .5), r * .56, r * .46, ouro, (0, 0, 1), par, 5)
no_('asa', A, .027); no_('asa', S1, .023); no_('tronco', RZ, .020, False); [bola(m, 'asa', tuple(q), .015, ouro, True, 8) for q in (B, C)]
for q, u, L in ((A, V(.45, -1, 0), .085), (A, V(.05, -1, 0), .080), (B, V(1, -.1, 0), .036), (B, V(.55, -1, 0), .085), (C, V(.5, -1, 0), .040)):
    u = uni(u); l = V(-u[1], u[0], 0); q = q + V(0, 0, .004); w_ = L * .30 if L > .05 else .018; m.placa('asa', [q, q + u * L * .8 - l * w_, q + u * L * (.88 if L > .05 else .7), q + u * L + l * w_], rubro, lambda t: t.cor(RUE).img, (0, 0, 1), True, 1.4)
# ---- cinco rabiolas
def fitao(cs, fim):
    def g(t):
        for i, c in enumerate(cs): t.cor(c, (R.Y(t.y) + 22 * np.sin(t.u * 6.28) - 585) / fim > i / len(cs))
        return t.img
    return g
def fita_(nm, P, pinta):
    """Rabiola de dois ossos sem linha na emenda: os dois pedacos acabam no mesmo anel."""
    T = uni(np.gradient(P[:, :3], axis=0)); C = [uni(np.cross(x, V(0, 0, 1) - x * x[2])) for x in T]; k = len(P) // 2
    for i, (a, b) in enumerate(((0, k), (k, len(P) - 1))): m.osso(f'{nm}{i + 1}', f'{nm}1' if i else 'tronco', tuple(P[a, :3])); m.tubo(f'{nm}{i + 1}', [(*v[:3], v[3], v[3] * .34) for v in P[a:b + 1]], pinta, 8, tampa=i == 0, livre=True, tang=list(T[a:b + 1]), corte=C[a:b + 1])
for nome, q, cs in (('fitaA', [(0, 815, 585, 11), (0, 814, 690, 15), (0, 803, 810, 28), (0, 787, 925, 30), (0, 764, 998, 0)], (LJ, CR, AZ, RU)), ('fitaB', [(6, 812, 588, 10), (22, 806, 695, 15), (52, 782, 800, 26), (82, 742, 900, 25), (95, 692, 966, 0)], (RU, CR, LJ, AZ)), ('fitaD', [(12, 808, 590, 10), (46, 792, 680, 16), (90, 752, 765, 25), (119, 706, 828, 19), (126, 678, 866, 0)], (LJ, RU, AZ, CR, AZ))):
    for s, nm in (((1, nome),) if nome == 'fitaA' else ((1, nome), (-1, 'fita' + chr(ord(nome[-1]) + 1)))):
        P = suave(np.array([(*R.p(a * s * K_, X, Y), r * K_) for a, X, Y, r in q]), 2); P[:, 3] = np.maximum(P[:, 3], 0); fita_(nm, P, fitao(cs, q[-1][2] - 585))
src = open(AQUI + '/024_araruna.py', encoding='utf8').read(); exec(compile(src[src.index('anima_voa(m, .06'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, .056, R.p(0, 0, 326)[1], .012); OV[1] = uni(OV[1] * V(.8, .3, 1))
MED = rv.medidas('araruna', OV[0], OV[1], KO, iris=[[186, 96, 50], [128, 56, 28], [70, 26, 14]], longe=4.4); MED['olho'] = plano(OV, 6)
CARAS = rv.caras(dict(abre=1.25, bravo=.55, pupila=.8, boca=0, sorriso=0), animado=dict(abre=1.5, bravo=.2), bravo=dict(abre=1.05, bravo=1.), assustado=dict(abre=1.6, pupila=.5), piscadinha=dict(abre=1.25), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # bico fechado, como na ficha
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
