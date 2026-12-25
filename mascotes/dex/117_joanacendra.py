"""117 Joanacendra: comandante de armadura prata e carmim, cintura fina e pernas de coluna, elmo de grade, caras de ave em relevo e o estandarte vivo de bambu."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from couraca import *
from etrusco import tranca
from cenas import *

PRATA, NEGRO, MAG, OURO, CREM = rampa('6c6470', 'b0a8b0', 'dcd4d2', 'fcf8f4'), rampa('120e16', '282030', '3e3444', '645868'), rampa('5c0a2e', 'a01048', 'cc1c60', 'f0608e'), rampa('84500c', 'c48a28', 'e8b04c', 'ffe49c'), rampa('c4b8a4', 'e8dcc8', 'fbf4e4', 'fffcf4'); TINTA = rampa('100a10')
pr, ne, mg, ou, cr = liso(PRATA, .10), liso(NEGRO, .08), liso(MAG, .10), liso(OURO, .10), liso(CREM, .08); mp, mn, dn, dp = metal(PRATA, .75, .20, .010), metal(NEGRO, .85, .08, .0), debrum(NEGRO, OURO, .011), debrum(PRATA, OURO, .008)
m = Mascote('Joanacendra', (1024, 1024), 10000); p = corpo(m, 1900)
m.osso('saia', 'quadril', (.080, .530, 0), True); m.osso('pano', 'quadril', (0, .520, .085)); m.osso('estandarte', 'mao_D', (-.308, .430, .034)); m.osso('vela1', 'estandarte', (-.318, .400, .560)); m.osso('vela2', 'vela1', (-.450, .400, .480))
def couro(t):
    t.cor(NEGRO, luz=t.luz + .04); t.cor(MAG, t.eh('braco') & (t.y > .655), luz=t.luz + .02); t.cor(MAG, t.eh('canela') & (t.y < .235) & (t.n[..., 2] < .3), luz=t.luz + .02); t.cor(PRATA, t.eh('mao', 'pe'), luz=t.luz * .7 + .26); t.cor(TINTA, t.eh('mao') & (t.oc > .50), luz=0.); return t.img
# ---- elmo: viseira de bico, grade no queixo, olhos acesos, penacho carmim
def ca(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(PRATA, luz=t.luz * .5 + .36); g = (z > .012) & (y < .894) & (a < .040); t.cor(PRATA, g, luz=t.luz * .4 + .30); t.cor(TINTA, g & (y > .856) & (y < .888) & (((a * 105) % 1) > .52), luz=0.); t.cor(TINTA, (z > .010) & poli(a, y, [(-.01, .893), (.0, .893), (.050, .902), (.050, .917), (.0, .908), (-.01, .908)]), luz=0.); t.cor(rampa('1cc8b0', '60f0d8'), (z > .012) & poli(a, y, [(.012, .897), (.040, .904), (.038, .911), (.016, .905)]), luz=.7); t.cor(PRATA, (abs(a - .020) < .0022) & (y > .92), luz=.05); t.cor(NEGRO, (z < -.01) & (y < .885), luz=t.luz * .4 + .3); return t.img
molde(m, 'cabeca', [[(0, .918, -.064)] * 6, [(0, .966, -.036), (.034, .958, -.036), (.051, .922, -.036), (.045, .880, -.030), (.026, .852, -.022), (0, .848, -.022)], [(0, .976, .010), (.031, .966, .008), (.053, .924, .008), (.047, .880, .012), (.030, .846, .018), (0, .840, .020)], [(0, .958, .054), (.024, .950, .050), (.043, .916, .044), (.039, .882, .044), (.026, .846, .050), (0, .840, .056)], [(0, .934, .090), (.014, .930, .086), (.028, .912, .070), (.026, .882, .066), (.018, .848, .068), (0, .843, .076)], [(0, .906, .080)] * 6], ca, 2.8)
relevo(m, 'cabeca', (0, .930, .070), (0, .35, 1), [[(-.052, .022, -.052), (-.026, .030, -.018), (0, .030, .000), (.026, .030, -.018), (.052, .022, -.052)], [(-.050, -.002, -.040), (-.024, -.006, .004), (0, -.012, .040), (.024, -.006, .004), (.050, -.002, -.040)]], .008, mp)
for a, b, c, r, k in (((.044, .935, .000), (.082, .950, -.030), (.120, .985, -.085), .034, pr), ((.044, .915, -.004), (.080, .915, -.036), (.106, .925, -.096), .034, mg), ((.022, .960, .030), (.028, .992, .016), (.024, 1.022, -.014), .012, ou), ((.034, .950, -.010), (.046, .985, -.050), (.044, 1.010, -.110), .028, pr), ((.044, .880, .010), (.062, .868, -.020), (.070, .858, -.050), .014, ou)): mecha(m, 'cabeca', a, b, c, r, k, True, .5, 5)
mecha(m, 'cabeca', (0, .965, .040), (0, 1.010, .020), (0, 1.050, -.030), .020, ou, False, .6, 6); mecha(m, 'cabeca', (0, .965, -.010), (0, 1.020, -.070), (0, 1.010, -.180), .036, mg, False, .5, 6, (1, 0, 0)); aumenta(m, 'cabeca', 1.22, (0, .848, .010), (0, .866, .050), True)
# ---- gola, peitoral de quilha com a grande cara de ave, ventre em V
sino(m, 'tronco', [(0, .922, .010, .090, .084), (0, .880, .004, .110, .098), (0, .842, .000, .148, .110, .020)], .014, debrum(MAG, OURO, .008), (0, 180), 7, True, (0, .5, 1))
P1 = [[(0, .842, .08), (.070, .850, .08), (.130, .842, .05), (.168, .815, .0)], [(0, .775, .12), (.076, .785, .13), (.140, .775, .08), (.180, .755, .0)], [(0, .705, .11), (.066, .715, .11), (.118, .720, .07), (.150, .722, .0)], [(0, .615, .09), (.046, .650, .09), (.088, .680, .06), (.120, .700, .0)]]
def pt(t): t.cor(NEGRO, luz=t.luz * .85 + .08); t.cor(PRATA, (t.r > .86) | (t.r < .10) | (abs(t.c - .72 + .3 * t.r) < .05), luz=t.luz * .7 + .22); t.cor(PRATA, t.beira < .004, luz=.98); return t.img
G = veste(m, p, 'tronco', P1, lambda r, c: .026 + .036 * np.sin(np.pi * min(1, r + .15)) * (1 - c) ** .7, .016, pt); friso(m, 'tronco', [*G[3], G[2][3], G[1][3]], .0120, ou, True, 5); cara(m, 'tronco', (0, .800, .198), (0, .10, 1), 1.42, PRATA, PRATA, TINTA, 'ave')
for y, b, k in ((.662, .050, mp), (.616, .046, mn)): veste(m, p, 'tronco', [[(0, y - b, .09), (.056, y - b * .3, .08), (.108, y + .014, .03)], [(0, y - b - .044, .09), (.054, y - b * .3 - .040, .08), (.102, y - .026, .03)]], .016, .013, k)
veste(m, p, 'tronco', [[(0, .845, -.09), (.080, .842, -.08), (.150, .820, -.03)], [(0, .745, -.10), (.090, .745, -.10), (.170, .745, -.03)], [(0, .620, -.08), (.060, .625, -.08), (.108, .640, -.03)]], .020, .014, mn, (0, 0, -1))
# ---- ombreiras: duas cascas redondas em camada, prata sobre negro, com cabeca de ave
O2 = cupula((.200, .742, -.008), (.142, .140, .146), (10, 98), (-78, 78), 4, 7, .16, .016); chapa(m, 'braco', O2, .016, dn, (.6, 1, 0)); OM = cupula((.192, .772, -.008), (.142, .146, .152), (-34, 72), (-82, 82), 5, 7, .16, .022); chapa(m, 'braco', OM, .018, mp, (.6, 1, 0)); friso(m, 'braco', beira(OM), .0145, ou, True, 5, True); cara(m, 'braco', (.262, .858, .104), (.58, .50, .64), .92, PRATA, PRATA, TINTA, 'ave', True)
lamina(m, 'braco', [(.240, .900, -.040, .030), (.330, .960, -.070, .040), (.440, .985, -.130, .002)], .016, pr, (-.3, 1, 0), .022, True); lamina(m, 'braco', [(.260, .860, -.090, .026), (.350, .890, -.140, .034), (.440, .880, -.210, .002)], .014, mg, (-.3, 1, 0), .018, True)
sino(m, 'braco', [(.236, .700, -.010, .092, .096), (.252, .664, -.010, .078, .082), (.263, .636, -.010, .076, .080, .014)], .013, mp, (-120, 140), 8)
sino(m, 'antebraco', [(.262, .660, -.012, .080, .084, -.040), (.274, .612, -.006, .094, .098), (.282, .578, -.002, .086, .090)], .014, dp, (-165, 185), 9); sino(m, 'antebraco', [(.283, .582, .000, .084, .088), (.292, .530, .012, .070, .074)], .012, mn, (-175, 185), 9); sino(m, 'antebraco', [(.290, .548, .008, .078, .082), (.297, .505, .018, .084, .088), (.300, .490, .022, .086, .090)], .014, mp, (-175, 185), 9); dedos_punho(m, pr)
# ---- cinto prata com no de ouro; saia de petalas carmim e negras, larga
veste(m, p, 'quadril', [[(0, .588, .1), (.066, .594, .09), (.115, .594, .02), (.115, .594, -.03), (.066, .594, -.08), (0, .594, -.09)], [(0, .532, .1), (.072, .548, .09), (.120, .552, .02), (.120, .552, -.03), (.070, .552, -.08), (0, .552, -.09)]], .022, .016, mp, (.5, 0, .5)); friso(m, 'quadril', p.pousa([(0, .562, .1), (.060, .570, .09), (.112, .572, .02)], .044), .0170, ou, True, 6); no_laco(m, 'quadril', (0, .560, .148), .056, .0185, ou, (0, 0, 1), 4)
def petala(k):
    def f(t): t.cor(k, luz=t.luz * .8 + .10 - .10 * t.r); t.cor(OURO, (t.beira < .009) & (t.u < .62), luz=t.luz * .5 + .38) if k is NEGRO else None; return t.img
    return f
for ang, w, L, k, o, s0 in ((0, .046, .300, MAG, 'pano', 0), (24, .050, .270, MAG, 'pano', 1), (58, .054, .235, NEGRO, 'saia', 1), (92, .054, .230, MAG, 'saia', 1), (124, .054, .230, NEGRO, 'saia', 1), (158, .058, .240, MAG, 'saia', 1)):
    d = V(np.sin(np.radians(ang)), 0, np.cos(np.radians(ang))); c0 = V(d[0] * .124, .560, d[2] * .100); lamina(m, o, [(*(c0 + d * (.014 + .125 * t ** .75) - V(0, L * t, 0)), w * h) for t, h in ((0, .75), (.34, 1.05), (.68, .90), (1, .03))], .012, petala(k), tuple(d), .016, bool(s0))
# ---- pernas: coxote negro, joelheira de ave com moldura de ouro, greva prata em S e escarpim
veste(m, p, 'coxa', [arco((.104, .008), .110, .118, .450, -75, 130, 7), arco((.114, .010), .106, .114, .395, -75, 130, 7), arco((.126, .012), .088, .096, .335, -75, 130, 7, .020)], .014, .013, dn, (.6, 0, .6))
sino(m, 'canela', [(.140, .378, .010, .092, .108, -.060), (.141, .320, .016, .098, .118), (.143, .262, .010, .092, .108, .044)], .017, ou, (-100, 110), 8, True, (0, 0, 1)); cara(m, 'canela', (.141, .340, .138), (.08, .10, 1), .80, PRATA, PRATA, TINTA, 'ave', True)
def grv(t): t.cor(NEGRO, luz=t.luz * .85 + .08); t.cor(PRATA, abs(t.c - .5 + .17 * np.sin(t.r * 5)) > .20, luz=t.luz * .75 + .20); t.cor(PRATA, t.beira < .004, luz=.98); return t.img
sino(m, 'canela', [(.143, .285, .004, .086, .098, .020), (.148, .215, -.008, .102, .114), (.152, .145, -.016, .078, .086), (.153, .118, -.017, .084, .092)], .014, grv, (-140, 150), 10, True, (0, 0, 1)); sino(m, 'canela', [(.152, .150, -.016, .086, .094, -.036), (.154, .105, -.017, .108, .120), (.155, .066, -.016, .128, .146)], .016, dp, (-160, 170), 9, True, (0, 0, 1)); braceleta(m, 'canela', (.152, .150, -.016), (.153, .128, -.017), .092, .094, .012, ou, True, 11, 1.09)
chapa(m, 'pe', [[(.074, .034, .010), (.160, .140, .016), (.248, .034, .010)], [(.080, .030, .075), (.163, .108, .080), (.248, .030, .075)], [(.110, .022, .150), (.165, .060, .165), (.222, .022, .150)], [(.155, .014, .212), (.166, .022, .220), (.178, .014, .212)]], .014, mp, (0, 1, .3)); chapa(m, 'pe', [[(.070, .040, -.004), (.160, .152, .002), (.252, .040, -.004)], [(.070, .036, .034), (.161, .140, .040), (.254, .036, .034)]], .012, ou, (0, 1, .3))
capa_longa(m, forro(NEGRO, MAG), ou, (.27, .14), (.22, .52), .42, rasgo=.11)
# tranca carmim com borla clara, atras da perna direita
T = [V(-.120, .550, -.120), V(-.225, .470, -.150), V(-.290, .370, -.140), V(-.325, .275, -.110)]; m.osso('fita1', 'quadril', T[0]); m.osso('fita2', 'fita1', T[2]); tranca(m, 'fita1', T[:3], .030, mg, .046); tranca(m, 'fita2', T[2:], .028, mg, .046); braceleta(m, 'fita2', T[3] + V(.004, .018, 0), T[3] - V(.004, .018, 0), .032, .032, .011, ou, False, 8)
for dx, dz in ((-.050, .0), (.0, .030), (.040, .0), (-.010, -.030)): a = T[3] - V(0, .012, 0); m.tubo('fita2', [(*a, .015, .015), (*(a + V(dx * .9, -.050, dz * .9)), .029, .024), (*(a + V(dx * 1.3, -.125, dz)), 0, 0)], cr, 6, tampa=False, livre=True)
p.faz(couro)
# ---- estandarte (deitado para a frente em repouso; nas poses o giro vale no mundo): w(x, y, z) = lugar em volta da mao com o mastro em pe
Hh = V(-.308, .430, .034); w = lambda x, y, z=0.: Hh + V(x, -z, y); BX, TP = -.685, .560
cana(m, 'estandarte', [w(0, y) for y in np.linspace(BX, TP, 9)], .0150, ou, 1.45, False); bola(m, 'estandarte', w(0, BX), .017, ou, n=6); no_laco(m, 'estandarte', w(0, TP + .010), .040, .0135, ou, (0, -1, 0), 4); mecha(m, 'estandarte', w(0, TP + .045), w(.010, TP + .085), w(-.012, TP + .135), .020, ou, False, .7, 6)
VG = [(-.004, .555), (-.120, .572), (-.250, .515), (-.350, .395), (-.385, .300)]; cana(m, 'estandarte', [w(x, y, .012 if 0 < i < 4 else 0) for i, (x, y) in enumerate(VG)], .0125, ou, 1.6, False)
def ba(t):
    q = t.p - Hh; x, y = q[..., 0], q[..., 2]; t.cor(MAG, luz=t.luz * .35 + .40 + .10 * (t.c > .5)); t.cor(CREM, poli(x, y, [(-.028, .530), (-.120, .552), (-.225, .505), (-.262, .400), (-.285, .250), (-.170, .270), (-.060, .235), (-.036, .380)]), luz=t.luz * .3 + .58)
    for P in ([(-.150, .285), (-.175, .335), (-.150, .385), (-.130, .425), (-.140, .470), (-.122, .505), (-.112, .455), (-.100, .420), (-.118, .375), (-.146, .335)], [(-.140, .290), (-.215, .335), (-.222, .385), (-.198, .425), (-.198, .390), (-.180, .350), (-.140, .312)], [(-.150, .290), (-.085, .335), (-.075, .390), (-.095, .435), (-.094, .390), (-.108, .350), (-.150, .312)], [(-.170, .270), (-.130, .270), (-.150, .300)]): t.cor(MAG, poli(x, y, P), luz=.50)
    return t.img
CO = lambda x, a, b, z: [w(x, a, z * .4), w(x - .006, a + (b - a) * .5, z), w(x - .010, b, z * .3)]
chapa(m, 'vela1', [CO(-.012, .545, .215, 0), CO(-.075, .556, .262, .018), CO(-.142, .552, .235, .0)], .007, ba, (0, -1, 0), False, 1.6); chapa(m, 'vela2', [CO(-.138, .552, .236, .0), CO(-.250, .505, .185, -.020), CO(-.345, .390, .060, -.006), CO(-.380, .300, -.120, .010)], .007, ba, (0, -1, 0), False, 1.6)
[aro(m, 'estandarte', w(0, y), .021, .021, .0075, ou, 7, (0, 0, 1)) for y in (.500, .235, .250)]
proporcao(m, dict(cabeca=.88, tronco=(1.02, 1.02, 1.02), braco=(1, 1.06, 1), antebraco=1.0, mao=1.04, coxa=(1.02, 1.42, 1.02), canela=(1.02, 1.36, 1.02)), dict(canela=(.030, 0, 0), pe=(.022, 0, 0))); pau = lambda x=0, y=0, z=0: qmul(quat((x, y, z)), quat((-90, 0, 0))); nivela(m, 'estandarte', pau())
def ar(corpo_, cD, fD, e, cE, fE): return {**mira(m, mira(m, corpo_, 'E', cE, fE), 'D', cD, fD), 'estandarte': e}
SEG, PEI = ((.62, -.62, .48), (.30, .28, .91)), ((.62, -.78, .10), (-.80, .42, .43))
def guarda(f=0): return ar({}, *SEG, pau(0, 0, 2), *PEI)
manto = lambda a: {**par('capa', a), **par('capa_b', a * .6), **par('saia', a * .4), 'pano': (a * .3, 0, 0), 'fita1': (a * .5, 0, 0)}
def reune(Z, pn):                                                          # concept: abaixa com o mastro, ergue o estandarte chamando os parceiros e desce a bandeira a frente
    Z = {**Z, **guarda()}
    abaixa = ar({**pes((.12, 0, .42, 0), (.16, 0, -.42, 10)), 'baixa': .30, 'leva': -.04, 'quadril': (0, -14, 0), 'tronco': (12, -20, 0), 'cabeca': (-10, 32, 0), **manto(4)}, (.55, -.20, .80), (.10, .75, .65), pau(-12, 0, 6), (.40, -.35, .85), (-.70, .35, .62))
    ergue = ar({**pes((.10, 0, .34, 0), (.12, 0, -.30, 6)), 'baixa': .04, 'leva': .02, 'quadril': (-4, -6, 0), 'tronco': (-8, -10, 0), 'cabeca': (-2, 14, 0), **manto(16)}, (.50, .80, .30), (.12, .98, .15), pau(-10, 0, 8), (.60, .72, .30), (.35, .92, .20))
    alto = {**ergue, 'tronco': (-10, -14, 0), 'estandarte': pau(-22, 0, 10)}
    desce = ar({**pes((.14, 0, .88, 0), (.18, 0, -.84, 34)), 'baixa': .46, 'leva': .16, 'quadril': (6, 14, 0), 'tronco': (22, 20, 0), 'cabeca': (-24, -30, 0), **manto(36)}, (.22, .02, .97), (.05, .02, 1), pau(74, 0, 0), (.70, -.40, -.55), (.40, -.10, -.88))
    varre = ar({**pes((.14, 0, .86, 0), (.18, 0, -.76, 28)), 'baixa': .42, 'leva': .13, 'quadril': (6, -10, 0), 'tronco': (16, -22, 0), 'cabeca': (-16, 28, 0), **manto(24)}, (.85, -.05, .50), (.60, .10, .78), pau(66, -50, 0), (.60, -.60, .40), (-.20, .20, .95))
    return cena((0, Z), (.15, abaixa), (.24, abaixa), (.36, ergue, 'cai'), (.45, alto), (.54, desce, 'bate'), (.62, {**desce, 'baixa': .48}), (.73, varre, 'bate'), (.80, varre), (.92, {**Z, **pes((.03, 0, .22, 0), (.04, .07, -.10, 8)), 'baixa': .08, 'leva': .04, 'tronco': (4, 0, 0), 'estandarte': pau(20, -10, 4)}), (1, Z))
susto = cena((0, guarda()), (.13, ar({}, (.80, -.10, .50), (.40, .60, .70), pau(-16, 0, 10), (.85, -.2, .3), (.5, .4, .7)), 'bate'), (.44, ar({}, (.62, -.50, .55), (.30, .40, .85), pau(10, 0, 2), (.6, -.7, .4), (-.5, .2, .8))), (1, guarda()))
fim = ar({}, (.60, -.45, .65), (.15, .20, .97), pau(58, -8, 0), (.50, -.75, .45), (-.30, -.10, .95)); cede = cena((0, guarda()), (.09, ar({}, (.80, -.10, .50), (.40, .60, .70), pau(-16, 0, 10), (.85, -.2, .3), (.5, .4, .7)), 'bate'), (.42, fim, 'cai'), (1, fim))
vence = lambda f: ar({}, (.55, .74, .28), (.12, .98, .12), pau(-4 + 3 * onda(f), 0, 6 + 5 * onda(f, 1, .2)), *PEI)
desfila = marcha(m, .84, .26, .64, 14, 28, 18, .04, (.05, .04), 3, (6, 11), (4, 4), -3, 1.2, lambda c: {'E': ((.46, -.86, .30 * c), (.10, -.55, .82)), 'D': ((.60, -.40, .60), (.25, .62, .74))}, lambda c, s, t: {**manto(12 + 4 * np.cos(4 * np.pi * (t - .1))), 'estandarte': pau(4 + 2 * np.cos(4 * np.pi * (t - .1)), 0, 3 + 2 * s)})
anima_bipede(m, SEG, 'garra', 'joelho', passo=22, pesado=.15, cenas=dict(ataque=reune, andar=desfila), tempos=dict(ataque=2.1, andar=1.2), troca=dict(espera=guarda, dano=susto, queda=cede, vitoria=vence), mexe={'vela1': (0, 0, 3), 'vela2': (0, 0, 5)})
if __name__ == '__main__': salva(m, __file__)
