"""079 Cidraco: general dragao de marfim, vinho e ouro; ombreira direita colossal de cabeca de dragao, peitoral de ouro, capa de asa, sabre curvo e escudo de pipa."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from couraca import *
from etrusco import tranca
from cenas import *

OSSO, VINHO, OURO, GRAFITE = rampa('7c6a60', 'b8a498', 'dfcec2', 'f8eee2'), rampa('38101c', '64182a', '902434', 'bc4450'), rampa('8c4c0c', 'd08420', 'f8a824', 'ffd880'), rampa('16111a', '2a2028', '42343e', '64525e')
ACO, TINTA, VERDE = rampa('8c8c98', 'd0d0d8', 'ffffff'), rampa('120a0e'), rampa('30d870'); os_, vi, ou, gr = liso(OSSO, .10), liso(VINHO, .10), liso(OURO, .10), liso(GRAFITE, .10); mo, mv, md, dv, do = metal(OSSO, .75, .18, .010), metal(VINHO, .85, .10, .0), metal(OURO, .75, .18, .0), debrum(VINHO, OURO, .009), debrum(OSSO, OURO, .007)
m = Mascote('Cidraco', (1024, 1024), 10000); p = corpo(m, 2300, True)
m.osso('saia', 'quadril', (.080, .530, 0), True); m.osso('pano', 'quadril', (0, .520, .085)); m.osso('sabre', 'mao_D', (-.302, .425, .034)); m.osso('escudo', 'antebraco_E', (.330, .520, .050))
def couro(t):
    t.cor(GRAFITE, luz=t.luz + .04); c, b, a = t.eh('coxa'), t.eh('braco'), t.eh('antebraco'); f = lambda q, g, s0, l: g & (abs(t.s - s0 - .10 * t.n[..., 2]) < l); t.cor(OURO, f(0, c, .46, .15), luz=t.luz * .8 + .14); t.cor(VINHO, f(0, c, .46, .075), luz=t.luz + .06)
    t.cor(OURO, f(0, b, .62, .10), luz=t.luz * .8 + .14); t.cor(VINHO, a, luz=t.luz + .06); t.cor(OURO, a & (t.n[..., 2] > .1) & (t.n[..., 0] > -.2) & (abs(t.s - .5) < .32), luz=t.luz * .8 + .14); t.cor(VINHO, t.eh('canela') & (t.y < .17), luz=t.luz + .05); t.cor(OURO, t.eh('canela') & (t.n[..., 2] > .35) & (t.y > .15) & (t.y < .28), luz=t.luz * .8 + .14)
    t.cor(VINHO, t.eh('pe'), luz=t.luz + .06); t.cor(OSSO, t.eh('mao', 'dedo'), luz=t.luz * .75 + .20); t.cor(TINTA, t.eh('mao') & (t.oc > .55), luz=0.); return t.img
# ---- caveira de dragao, olho verde, chifres
def caveira(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(OSSO, luz=t.luz * .55 + .28); t.cor(GRAFITE, (z < -.012) & (y < .925), luz=t.luz * .5 + .3); t.cor(VINHO, (y > .945) & (a < .016), luz=.5)
    e = poli(a, y, [(.012, .902), (.022, .916), (.044, .932), (.047, .914), (.032, .900)]); t.cor(TINTA, (z > .02) & e, luz=0.); t.cor(VERDE, (z > .02) & poli(a, y, [(.020, .905), (.034, .917), (.041, .915), (.031, .905)]), luz=.5); t.cor(TINTA, (z > .098) & poli(a, y, [(.004, .903), (.013, .911), (.012, .899)]), luz=0.)
    s = abs(((z * 70) % 1) - .5) * .010; t.cor(TINTA, (z > .025) & (abs(y - .877 - .14 * (.11 - z) - s) < .0032), luz=0.); t.cor(TINTA, (z > .0) & (z < .035) & (abs(y - .880 - .5 * (z - .018)) < .0035), luz=0.); return t.img
molde(m, 'cabeca', [[(0, .915, -.062)] * 6, [(0, .960, -.032), (.034, .953, -.032), (.050, .922, -.032), (.044, .880, -.028), (.024, .858, -.022), (0, .854, -.022)], [(0, .966, .020), (.030, .958, .018), (.050, .925, .012), (.046, .880, .014), (.028, .850, .022), (0, .844, .024)], [(0, .945, .060), (.022, .940, .058), (.038, .916, .052), (.036, .882, .052), (.024, .848, .060), (0, .842, .062)], [(0, .920, .098), (.016, .918, .097), (.026, .900, .092), (.026, .878, .090), (.018, .850, .092), (0, .846, .094)], [(0, .906, .124), (.011, .904, .123), (.017, .892, .120), (.016, .876, .116), (.012, .852, .108), (0, .848, .108)], [(0, .884, .128)] * 6], caveira, 2.6)
def chi(t): t.cor(VINHO, luz=t.luz * .5 + .34); t.cor(OURO, (t.v > .55) | (t.u > .6), luz=t.luz * .4 + .42); return t.img
fita_pelo(m, 'cabeca', [(.030, .948, .000), (.068, .972, -.012), (.088, .994, -.040), (.080, 1.022, -.080), (.100, 1.060, -.105)], .024, chi, True, .8, (1, 0, 0)); mecha(m, 'cabeca', (.044, .930, .010), (.066, .940, -.022), (.084, .960, -.060), .012, os_); mecha(m, 'cabeca', (.044, .890, .018), (.066, .880, -.010), (.082, .872, -.044), .012, os_)
mecha(m, 'cabeca', (0, .945, .056), (0, .985, .026), (0, 1.012, -.020), .013, os_, False); mecha(m, 'cabeca', (.016, .925, .080), (.024, .950, .056), (.026, .968, .024), .010, os_); mecha(m, 'cabeca', (.040, .870, .040), (.052, .856, .010), (.066, .842, -.030), .011, os_); aumenta(m, 'cabeca', 1.26, (0, .848, .010), (0, .872, .058), True)
# ---- gola marfim, peitoral de ouro em quilha, cintas em V, costas
sino(m, 'tronco', [(0, .925, .012, .092, .086), (0, .884, .006, .108, .098), (0, .846, .000, .148, .112, .020)], .014, mo, (0, 180), 7, True, (0, .5, 1))
def pei(t): t.cor(OURO, luz=t.luz * .7 + .22 + .10 * (t.c < .4)); t.cor(OURO, (t.c < .02) | (abs(t.r - .52 - .25 * t.c) < .018), luz=.05); t.cor(OSSO, t.r > .90, luz=t.luz * .6 + .3); return t.img
P1 = [[(0, .845, .08), (.070, .852, .08), (.130, .846, .05), (.170, .818, .0)], [(0, .775, .12), (.076, .785, .13), (.142, .778, .08), (.182, .758, .0)], [(0, .705, .11), (.066, .718, .11), (.120, .724, .07), (.152, .724, .0)], [(0, .640, .09), (.046, .662, .09), (.090, .684, .06), (.122, .702, .0)]]
G = veste(m, p, 'tronco', P1, lambda r, c: .024 + .034 * np.sin(np.pi * min(1, r + .15)) * (1 - .6 * c), .016, pei)
for y, b, k in ((.672, .056, mo), (.626, .050, mv), (.596, .060, mo)): veste(m, p, 'tronco', [[(0, y - b, .09), (.056, y - b * .3, .08), (.110, y + .014, .03)], [(0, y - b - .040, .09), (.054, y - b * .3 - .036, .08), (.104, y - .024, .03)]], .020, .014, k)
veste(m, p, 'tronco', [[(0, .845, -.09), (.080, .842, -.08), (.150, .820, -.03)], [(0, .745, -.10), (.090, .745, -.10), (.170, .745, -.03)], [(0, .620, -.08), (.060, .625, -.08), (.108, .640, -.03)]], .020, .014, dv, (0, 0, -1))
no_laco(m, 'tronco', (-.152, .838, .120), .044, .0160, ou, (-.3, .2, 1), 4); [friso(m, 'tronco', p.pousa([(-.150, .826, .10), (-.176 - d, .760, .08), (-.170 - d, .700, .04), (-.150 - d, .660, -.02)], .020), .0125, ou, False, 6) for d in (0, .022)]; no_laco(m, 'tronco', (0, .800, -.142), .040, .0145, ou, (0, 0, -1), 4)
# ---- ombreiras: a direita colossal, casca vinho com cabeca de dragao inteira; a esquerda menor
def dra(t): x, y = t.z, t.y; t.cor(OSSO, luz=t.luz * .65 + .26); o = lambda k: ((x - .058) / (.019 * k)) ** 2 + ((y - .872 + .80 * (x - .058)) / (.0072 * k)) ** 2 < 1; t.cor(TINTA, o(1.5), luz=0.); t.cor(OURO, o(.9), luz=.95); t.cor(TINTA, (x > .03) & (abs(y - .836 - .005 * np.sin(x * 90)) < .003), luz=0.); t.cor(TINTA, (x > .118) & (abs(abs(abs(t.x) - .250) - .011) < .0045) & (abs(y - .852) < .005), luz=0.); return t.img
def ombro(s, K, C, r):
    b = 'braco_' + 'DE'[s > 0]; X = lambda q: (q[0] * s, *q[1:]); O = [[X(q) for q in l] for l in cupula(C, r, (-36, 92), (-84, 84), 6, 7, .16, .022)]; chapa(m, b, O, .018, mv, (.6 * s, 1, 0), False); friso(m, b, beira(O), .0155, ou, False, 5, True)
    O = [[X(q) for q in l] for l in cupula((C[0] + .004, C[1] - .040, C[2]), [v * .94 for v in r], (30, 108), (-78, 78), 3, 7, .16, .016)]; chapa(m, b, O, .014, dv, (.6 * s, .6, 0), False)
    m.tubo('_d', [X(q) for q in ((.222, .880, -.050, .034, .028), (.230, .886, -.012, .056, .044), (.236, .880, .030, .058, .042), (.242, .864, .066, .042, .034), (.248, .850, .102, .036, .027), (.250, .846, .132, .030, .021), (.250, .838, .150, .014, .010))], dra, 9, (0, 1, 0), dens=1.7, livre=True)
    for A, B, D, w in (((.206, .912, .022), (.216, .964, -.030), (.186, 1.010, -.110), .022), ((.252, .906, .018), (.292, .944, -.030), (.306, .984, -.120), .023), ((.276, .880, .012), (.330, .886, -.034), (.368, .880, -.110), .021), ((.270, .850, .024), (.316, .828, -.010), (.350, .796, -.066), .018), ((.238, .900, .056), (.244, .930, .034), (.246, .950, -.010), .014)): mecha(m, '_d', X(A), X(B), X(D), w, os_, False, .55, 5)
    for q in (-1, 1): lamina(m, '_d', [X((.246 + .012 * q, .876, .104, .010)), X((.240 + .034 * q, .902, .060, .016)), X((.232 + .052 * q, .930, .000, .002))], .010, os_, (.0, 1, .3), .008, False)
    aumenta(m, '_d', K, X((.235, .866, .020)), X((C[0] + r[0] * .42, C[1] + r[1] * .62, C[2] + .050)), True)
    for q in m.pecas: q['osso'] = b if q['osso'] == '_d' else q['osso']
ombro(-1, 1.90, (.204, .772, -.008), (.176, .176, .176)); ombro(1, 1.22, (.196, .764, -.008), (.138, .140, .146))
for s, h in ((-1, .10), (1, .06)): lamina(m, 'tronco', [(.100 * s, .850, -.050, .050), (.128 * s, .900 + h * .4, -.062, .052), (.150 * s, .930 + h, -.078, .002)], .014, dv, (-.2 * s, 0, 1), .016, False)
# ---- bracos: braceira marfim, cotovelo, manopla de dois punhos abertos
sino(m, 'braco', [(.236, .700, -.010, .088, .092), (.252, .664, -.010, .076, .080), (.263, .636, -.010, .076, .080, .014)], .013, dv, (-120, 140), 8)
sino(m, 'antebraco', [(.262, .664, -.012, .082, .086, -.044), (.273, .616, -.006, .088, .092), (.279, .592, -.003, .094, .098, .016)], .015, mo, (-160, 180), 9); sino(m, 'antebraco', [(.292, .534, .012, .074, .078, -.026), (.298, .504, .018, .080, .084), (.302, .482, .023, .092, .096)], .014, mo, (-175, 185), 9); dedos_punho(m, os_)
# ---- cinto de corda, saiote de placas vinho de debrum e losango de ouro
R_ = p.pousa([(0, .560, .1), (.066, .572, .09), (.115, .566, .02), (.115, .562, -.03), (.066, .566, -.08), (0, .568, -.09)], .026); friso(m, 'quadril', R_, .0185, ou, True, 6); friso(m, 'quadril', [q - V(0, .030, 0) for q in R_], .0130, ou, True, 5)
def sa(t): t.cor(OURO, luz=t.luz * .6 + .30); t.cor(VINHO, abs(t.c - .5) / .42 + abs(t.r - .42) / .62 < 1, luz=t.luz * .8 + .12); t.cor(OURO, abs(t.c - .5) / .16 + abs(t.r - .42) / .26 < 1, luz=.75 - .25 * (t.c < .5)); return t.img
for ang, w, L in ((36, .064, .215), (84, .072, .205), (134, .072, .210)):
    d = V(np.sin(np.radians(ang)), 0, np.cos(np.radians(ang))); l = V(d[2], 0, -d[0]); c0 = V(d[0] * .124, .560, d[2] * .100); q = lambda s, t, b=0.: c0 + d * (.020 + .115 * t ** .8) + l * s * w * (.80 + .52 * t) - V(0, L * t + b, 0) + d * .022 * (1 - abs(s)); chapa(m, 'saia', [[q(s, t, .070 * (1 - abs(s)) * (t > .9)) for s in (-1, 0, 1)] for t in (0, .35, .7, 1)], .015, sa, tuple(d), True, 1.3)
lamina(m, 'pano', [(0, .560, .118, .036), (0, .460, .162, .046), (0, .360, .170, .040), (0, .235, .160, .002)], .013, lambda t: (t.cor(VINHO, luz=.44 + .20 * (t.c < .5)), t.cor(OURO, abs(t.x) / .020 + abs(t.y - .455) / .080 < 1, luz=.7), t.cor(OURO, (t.beira < .009) & (t.u < .62), luz=.6), t.img)[-1], (0, 0, 1), .014, False)
lamina(m, 'pano', [(.050, .550, .108, .026), (.064, .450, .146, .032), (.074, .330, .150, .002)], .011, ou, (0, 0, 1), .010, True)
# ---- tranca de ouro grossa, de no em no, com pontas de pano
no_laco(m, 'quadril', (-.112, .560, .132), .054, .0185, ou, (-.3, 0, 1), 4); T = [V(-.140, .540, .130), V(-.235, .455, .120), V(-.300, .350, .075), V(-.325, .245, .040)]; m.osso('fita1', 'quadril', T[0]); m.osso('fita2', 'fita1', T[2]); tranca(m, 'fita1', T[:3], .034, ou, .050); tranca(m, 'fita2', T[2:], .032, ou, .050); no_laco(m, 'fita2', T[3] - V(0, .010, 0), .040, .0150, ou, (-.3, 0, 1), 4)
for d in (-.046, .000, .040): a = T[3] - V(0, .026, 0); lamina(m, 'fita2', [(*a, .012), (*(a + V(d * .7, -.060, .006)), .030), (*(a + V(d * 1.3, -.125, 0)), .034), (*(a + V(d * 1.7, -.165 + abs(d) * .4, 0)), .002)], .011, dv, (-.3, 0, 1), .008, False)
# ---- pernas: joelheira de cara de dragao, greva marfim aberta em V, bota de sino e garras
sino(m, 'canela', [(.140, .376, .010, .084, .104, -.050), (.141, .322, .016, .092, .112), (.143, .268, .010, .088, .106, .040)], .016, dv, (-95, 105), 7, True, (0, 0, 1)); cara(m, 'canela', (.141, .330, .140), (.08, .10, 1), .86, OSSO, OURO, TINTA, 'dragao', True)
for s in (-1, 1): mecha(m, 'canela', (.141 + .040 * s, .372, .124), (.141 + .066 * s, .404, .112), (.141 + .074 * s, .444, .080), .016, os_, True, .6, 5)
def gre(t): t.cor(OSSO, luz=t.luz * .7 + .22); t.cor(GRAFITE, abs(t.c - .5) < .17 * (1 - t.r) ** .6, luz=t.luz * .7 + .1); t.cor(OURO, abs(t.c - .5) < .10 * (1 - t.r) ** .6, luz=t.luz * .6 + .3); t.cor(OSSO, t.beira < .005, luz=.98); return t.img
sino(m, 'canela', [(.142, .292, .004, .098, .108, .046), (.148, .215, -.008, .100, .112), (.152, .145, -.016, .080, .088), (.153, .118, -.017, .086, .094)], .015, gre, (-150, 160), 9, True, (0, 0, 1)); sino(m, 'canela', [(.152, .154, -.016, .088, .096, -.050), (.154, .110, -.017, .112, .124), (.155, .072, -.016, .134, .150)], .016, mo, (-172, 188), 9, True, (0, 0, 1))
capa_longa(m, forro(VINHO, VINHO), ou, (.25, .19), (.24, .48), .40, rasgo=.12, pua=.17); [bola(m, o, q, .0200, ou, True, 6) for o, q in PUAS]
p.faz(couro, [((.17, .04, .11), .10, 1.5)])
# ---- escudo de pipa hexagonal preso ao antebraco esquerdo
E = V(.374, .500, .092); n = uni(V(.92, 0, .39)); u = uni(np.cross(V(0, 1, 0), n)); HX = [E + u * a + V(0, b, 0) for a, b in ((0, .176), (.122, .088), (.122, -.088), (0, -.176), (-.122, -.088), (-.122, .088))]; K = E + n * .046
for i in range(6): m.placa('escudo', [K, HX[i], HX[(i + 1) % 6]], liso([OURO, VINHO][i % 2], .10), vi, tuple(n), livre=True)
friso(m, 'escudo', HX, .0150, ou, False, 6, True); [bola(m, 'escudo', p, .0240, ou, n=7) for p in HX]; [friso(m, 'escudo', [K, p], .0075, ou, False, 4) for p in HX]; bola(m, 'escudo', K, .0210, ou, n=6)
# ---- sabre curvo de lamina larga (repouso para +z, fio para baixo)
H = V(-.302, .425, .034); P = lambda z, y=0.: tuple(H + V(0, y, z)); m.tubo('sabre', [(*P(-.100), .014, .015), (*P(.060), .015, .016)], lambda t: t.cor(VINHO, luz=.35 + .3 * (((t.v * 6) % 1) < .5)).img, 7, (0, 1, 0), livre=True); bola(m, 'sabre', P(-.110), .027, ou, n=7); no_laco(m, 'sabre', P(.074), .040, .0150, ou, (0, 0, 1), 4)
chapa(m, 'sabre', [[P(z, a), P(z, (a + b) / 2), P(z, b)] for z, a, b in ((.080, .022, -.020), (.180, .008, -.050), (.300, .006, -.060), (.420, .026, -.038), (.520, .066, .020), (.610, .122, .114))], .015, lambda t: (t.cor(ACO, luz=.86 - .36 * (t.c < .40)), t.cor(ACO, abs(t.c - .40) < .03, luz=.05), t.img)[-1], (-1, 0, 0), False)
proporcao(m, dict(cabeca=.90, tronco=(1.04, 1.02, 1.04), braco=(1.0, 1.06, 1.0), antebraco=1.0, mao=1.04, coxa=(1.0, 1.62, 1.0), canela=(1.0, 1.54, 1.0)), dict(canela=(.030, 0, 0), pe=(.022, 0, 0)))
FIO = (0, 0, 1)
def guarda(f=0): return empunha(m, {}, (.40, -.90, .05), (.18, -.88, .42), (-.25, -.12, .95), (.42, -.88, .10), (.10, -.55, .82), 'sabre', FIO)
ar = lambda corpo, cD, fD, r, cE, fE: empunha(m, corpo, cD, fD, r, cE, fE, 'sabre', FIO)
manto = lambda a: {'capa_E': (a, 0, 0), 'capa_D': (a, 0, 0), 'capa_b_E': (a * .6, 0, 0), 'capa_b_D': (a * .6, 0, 0), 'saia_E': (a * .4, 0, 0), 'saia_D': (a * .4, 0, 0), 'pano': (a * .3, 0, 0), 'fita1': (a * .5, 0, 0)}
def talho(Z, pn):                                                          # as seis poses de dex/pranchas/079_ataque.png
    Z = {**Z, **guarda()}
    arma = ar({**pes((.12, 0, .42, 0), (.16, 0, -.45, 10)), 'baixa': .36, 'leva': -.05, 'quadril': (0, -14, 0), 'tronco': (12, -30, 0), 'cabeca': (-10, 40, 0), **manto(6)}, (.70, .42, -.30), (.20, .85, -.40), (.30, .42, -.86), (.25, -.45, .85), (-.35, .25, .90))
    fundo = {**arma, 'baixa': .42, 'leva': -.07}
    passo = ar({**pes((.10, .34, .72, -16), (.14, 0, -.42, 24)), 'baixa': .04, 'leva': .04, 'quadril': (-3, -8, 0), 'tronco': (-8, -20, 0), 'cabeca': (2, 26, 0), **manto(18)}, (.55, .78, .10), (.15, .98, .05), (.02, .80, .55), (.35, -.55, .75), (-.25, .15, .95))
    corta = ar({**pes((.14, 0, .80, 0), (.18, 0, -.78, 32)), 'baixa': .46, 'leva': .15, 'quadril': (6, 16, 0), 'tronco': (28, 24, 0), 'cabeca': (-28, -34, 0), **manto(38)}, (.10, -.42, .90), (.0, -.50, .86), (0, -.30, .95), (.55, -.50, .25), (.10, -.35, .92))
    varre = ar({**pes((.14, 0, .78, 0), (.18, 0, -.70, 26)), 'baixa': .44, 'leva': .13, 'quadril': (6, -8, 0), 'tronco': (24, -24, 0), 'cabeca': (-24, 28, 0), **manto(26)}, (.70, -.55, -.30), (.62, -.42, -.62), (.55, -.02, -.85), (.30, -.50, .80), (-.30, .10, .95))
    return cena((0, Z), (.20, arma), (.31, fundo), (.40, passo, 'cai'), (.48, corta, 'bate'), (.57, {**corta, 'baixa': .48}), (.68, varre), (.76, {**varre, 'baixa': .42}), (.90, {**Z, **pes((.03, 0, .22, 0), (.04, .07, -.10, 8)), 'baixa': .13, 'leva': .04, 'tronco': (6, 0, 0)}), (1, Z))
susto = cena((0, guarda()), (.13, ar({}, (.8, -.4, .3), (.6, -.1, .7), (.5, .4, .7), (.4, -.4, .8), (-.4, .3, .8)), 'bate'), (.44, ar({}, (.5, -.8, .3), (.2, -.6, .75), (.1, -.1, 1), (.4, -.6, .7), (-.4, .1, .9))), (1, guarda()))
cede = cena((0, guarda()), (.09, ar({}, (.8, -.4, .3), (.6, -.1, .7), (.5, .4, .7), (.4, -.4, .8), (-.4, .3, .8)), 'bate'), (.42, ar({}, (.35, -.62, .70), (.05, -.62, .78), (.05, -.18, .98), (.40, -.90, .20), (.05, -.80, .60)), 'cai'), (1, ar({}, (.35, -.62, .70), (.05, -.62, .78), (.05, -.18, .98), (.40, -.90, .20), (.05, -.80, .60))))
vence = lambda f: ar({}, (.62, .68, .15), (.18, .98, .08), (.05, .95, .30), (.55, -.60, .50), (-.20, .55, .80))
patrulha = marcha(m, .86, .26, .62, 16, 28, 18, .05, (.09, .05), 6, (7, 13), (5, 5), -7, 1.5, lambda c: {'E': ((.46, -.84, .30 + .28 * c), (-.05, -.10, .98)), 'D': ((.46, -.88, .08 - .30 * c), (.24, -.86, .42 - .20 * c), 'sabre', FIO, (.16, -.08, .98))}, lambda c, s, t: manto(14 + 4 * np.cos(4 * np.pi * (t - .1))))      # dex/pranchas/079_andar.png
anima_bipede(m, ((.40, -.90, .05), (.18, -.88, .42)), 'garra', 'joelho', passo=22, pesado=.12, cenas=dict(ataque=talho, andar=patrulha), tempos=dict(ataque=1.8, andar=1.25), troca=dict(espera=guarda, dano=susto, queda=cede, vitoria=vence))
if __name__ == '__main__': salva(m, __file__)
