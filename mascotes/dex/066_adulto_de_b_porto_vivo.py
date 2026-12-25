"""066 Porto vivo: capivara-barco de quatro patas, com casco de vela, borda de bambu e rabiola de losangos."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from cenas import *

MATO, MENTA, CREM, OURO = rampa('022c28', '054742', '0a6660', '1c847a'), rampa('238f74', '34b894', '4be4b2', '9cf4d4'), rampa('a8987c', 'd4c4a0', 'fcf3dd', 'fffcf4'), rampa('946020', 'd09030', 'f5be3f', 'fce08c')
CORAL, TINTA = rampa('a4342c', 'e45848', 'f88470'), rampa('041a18'); mt_, mn, cr, ou, co = liso(MATO, .10), liso(MENTA, .06), liso(CREM, .02), liso(OURO, .08), liso(CORAL, .12)
m = Mascote('Porto vivo', (1024, 512), 6000)
quadrupede(m, (0, .44, -.22), (0, .46, .02), (0, .62, .220), (.150, .420, .200), (.172, .235, .195), (.185, .075, .215), (.150, .400, -.270), (.180, .230, -.320), (.190, .075, -.310))
m.osso('vela', 'tronco', (.235, .520, .030), True); m.osso('velb', 'vela', (.340, .720, -.280), True); m.osso('proa', 'tronco', (0, .500, .240)); m.osso('cauda1', 'quadril', (0, .420, -.420)); m.osso('cauda2', 'cauda1', (0, .400, -.545)); m.osso('cauda3', 'cauda2', (0, .310, -.545))
# ---- corpo de barril
def corpo(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(MATO, luz=t.luz * .55 + .28); t.cor(CREM, y < .330 + .05 * np.sin(z * 9), luz=t.luz * .4 + .50); k = z * 6 + y * 5 ; t.cor(MENTA, (abs((k % 1.7) - .5) < .16 * np.clip((y - .30) * 7, 0, 1)) & (y < .50) & (z < .05), luz=t.luz * .4 + .40); t.cor(CREM, (abs((k % 1.7) - .74) < .06 * np.clip((y - .32) * 7, 0, 1)) & (y < .47) & (z < .0), luz=.75); return t.img
m.tubo('quadril', [(0, .400, -.430, .070, .080), (0, .400, -.390, .140, .130), (0, .400, -.290, .185, .165), (0, .390, -.140, .200, .180), (0, .390, -.060, .200, .185)], corpo, 13, (0, 1, 0), dens=1.3); m.tubo('tronco', [(0, .390, -.110, .200, .185), (0, .400, .040, .205, .195), (0, .420, .160, .185, .195), (0, .460, .250, .140, .170), (0, .500, .300, .085, .110)], corpo, 13, (0, 1, 0), dens=1.3)
# ---- pescoco com crina, peito creme
def pesc(t): a, y = abs(t.x), t.y; t.cor(MATO, luz=t.luz * .55 + .28); t.cor(CREM, t.u < .42 + .06 * np.sin(y * 40), luz=t.luz * .4 + .46); w = t.u - .55 - .8 * (.70 - y); t.cor(MENTA, abs(w) < .05, luz=.55); t.cor(CREM, abs(w - .12) < .022, luz=.8); return t.img
m.tubo('tronco', [(0, .700, .200, .085, .100), (0, .620, .190, .125, .140), (0, .530, .170, .165, .175), (0, .440, .150, .180, .190)], pesc, 12, dens=1.3); m.tubo('cabeca', [(0, .820, .230, .066, .080), (0, .740, .215, .092, .108), (0, .640, .200, .118, .136)], pesc, 12, dens=1.3)
def cara(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(MENTA, luz=t.luz * .45 + .42); t.cor(CREM, (z > .355 + .5 * np.clip(y - .835, 0, 1)) | (y < .805 - .10 * (z - .20)), luz=t.luz * .4 + .46); t.cor(MATO, (z > .18) & (z < .345) & (abs(y - .800 - .16 * (z - .25)) < .008), luz=.4)
    ex, ey = (z - .318) / .022, (y - .842 + .20 * (z - .318)) / .015; g = a > .035; t.cor(TINTA, g & (ex ** 2 + ey ** 2 < 1.7) & (ey < .9), luz=0.); o = g & (ex ** 2 + ey ** 2 < 1) & (ey < .45); t.cor(rampa('f4fff8'), o, luz=0.); t.cor(MATO, o & (abs(z - .322) < .010), luz=.75); t.cor(TINTA, o & (abs(z - .323) < .0045), luz=0.); t.cor(MATO, g & (abs(y - .866 + .30 * (z - .31)) < .0060) & (z > .28) & (z < .355), luz=.3)
    t.cor(TINTA, (z > .425) & (abs(a - .020) < .0050) & (y > .818) & (y < .842), luz=0.); t.cor(TINTA, (z > .315) & (abs(y - .768 - .010 * np.sin((z - .3) * 28)) < .0032), luz=0.); return t.img
molde(m, 'cabeca', [[(0, .840, .110)] * 6, [(0, .905, .160), (.050, .895, .160), (.088, .845, .160), (.082, .780, .165), (.045, .740, .170), (0, .735, .170)], [(0, .920, .235), (.052, .910, .233), (.086, .855, .228), (.082, .785, .230), (.045, .740, .235), (0, .735, .235)], [(0, .905, .310), (.046, .898, .308), (.070, .850, .300), (.070, .790, .300), (.042, .745, .308), (0, .740, .310)], [(0, .880, .375), (.044, .876, .374), (.060, .845, .368), (.060, .795, .366), (.040, .755, .370), (0, .750, .372)], [(0, .864, .425), (.043, .861, .424), (.055, .835, .420), (.054, .798, .416), (.036, .768, .418), (0, .763, .420)], [(0, .845, .446), (.034, .843, .445), (.043, .826, .442), (.042, .802, .438), (.028, .784, .438), (0, .780, .438)], [(0, .812, .450)] * 6], cara, 2.1)
m.tubo('cabeca', [(.013, .776, .424, .012, .008), (.013, .744, .430, .011, .006)], liso(CREM, .3), 4, par=True, giro=np.pi / 4)
m.tubo('cabeca', [(.060, .890, .205, .022, .013), (.070, .918, .202, .036, .019), (.075, .944, .197, .032, .016), (.077, .962, .192, .012, .008)], lambda t: (t.cor(MENTA, luz=t.luz * .4 + .42), t.cor(MATO, (t.u < .34) & (t.v > .08), luz=.5), t.cor(CORAL, (t.u < .27) & (t.v > .18) & (t.v < .86), luz=.55), t.img)[-1], 9, (.25, 0, 1), True, 1.4)
for a, b, c, r, p in (((.070, .800, .200), (.115, .755, .130), (.120, .720, .040), .034, mn), ((.085, .740, .200), (.140, .680, .120), (.150, .625, .040), .038, cr), ((.090, .690, .200), (.160, .610, .140), (.185, .545, .070), .040, mt_), ((.040, .860, .150), (.060, .845, .080), (.060, .800, .010), .032, mt_)): mecha(m, 'cabeca', a, b, c, r, p, True, .5, 5)
mecha(m, 'cabeca', (0, .890, .150), (0, .870, .070), (0, .815, .000), .036, mn, False, .5, 5)
# ---- casco e velas: borda de bambu nascendo do no de coral
K = (.235, .520, .030); som = lambda f, b=.0: (lambda t: (f(t), t.img)[-1])
R1 = [K, (.310, .610, -.130), (.372, .685, -.270), (.415, .770, -.370), (.400, .880, -.385), (.310, .965, -.290), (.150, 1.0, -.130)]; N1 = [K, (.245, .590, -.110), (.270, .660, -.200), (.290, .750, -.240), (.275, .840, -.230), (.225, .925, -.180), (.150, 1.0, -.130)]
def fora(t): t.cor(MENTA, luz=.60 + .14 * (t.z > -.25)); t.cor(CREM, t.c < .20, luz=.6); return t.img
den = lambda t: (t.cor(CREM, luz=.66 - .22 * (t.c > .55)), t.img)[-1]
G1 = [[a, tuple((V(*a) + V(*b)) / 2 + V(.020, 0, -.020) * (0 < i < 6)), b] for i, (a, b) in enumerate(zip(N1, R1))]
for o, s in (('vela', slice(0, 4)), ('velb', slice(2, 7))): chapa(m, o, G1[s], .008, lambda t: (t.cor(MENTA, luz=.58 + .18 * (t.y > .80) - .1 * (t.c > .6)), t.img)[-1], (.6, .2, -.8), dens=1.); chapa(m, o, [[tuple(V(*p) + V(-.010, .004, .012)) for p in l] for l in G1[s]], .004, den, (-.6, 0, .8), dens=.8)
cana(m, 'vela', R1[:4], .0125, ou, 1.4); cana(m, 'velb', R1[2:6], .0120, ou, 1.4); friso(m, 'velb', R1[4:], .0085, ou, True, 5, ponta=False)
def baixo(t): t.cor(MATO, luz=.50 + .2 * (t.c < .4)); t.cor(MENTA, t.r > .62 - .3 * t.c, luz=.55); return t.img
B0 = [K, R1[1], R1[2], R1[3]]; B1 = [(.232, .480, .000), (.272, .548, -.130), (.338, .610, -.262), (.405, .722, -.378)]; B2 = [(.225, .420, -.060), (.240, .455, -.120), (.305, .552, -.232), (.392, .668, -.374)]; chapa(m, 'vela', [B0, B1, B2], .007, baixo, (.8, 0, -.4), dens=1.)
for a, b in ((K, (.225, .415, -.080)), (K, (.215, .330, .040))): friso(m, 'vela', [a, tuple((V(*a) + V(*b)) / 2 + V(.012, 0, 0)), b], .0085, ou, True, 5)
bola(m, 'vela', (.226, .412, -.082), .014, co, True, 5)
friso(m, 'tronco', [(.286, .745, -.236), (.210, .752, -.120), (.120, .750, -.040), (0, .755, -.020)], .0105, ou, True, 5)
R2 = [K, (.290, .500, .160), (.292, .505, .290), (.225, .545, .420), (.110, .590, .500), (0, .610, .525)]; M2 = [(.232, .470, .040), (.285, .410, .160), (.280, .400, .290), (.215, .420, .410), (.105, .450, .480), (0, .460, .500)]; L2 = [(.215, .360, .050), (.225, .310, .150), (.210, .290, .270), (.155, .295, .360), (.075, .310, .410), (0, .315, .425)]
def casco(t): t.cor(MATO, luz=.40 + .30 * t.luz); k = np.sin(t.c * 7 + t.r * 3.2); t.cor(MENTA, (k > .55) & (t.r > .12), luz=.52); return t.img
chapa(m, 'proa', [R2, M2, L2], .010, casco, (.3, -.2, 1), dens=1.2); chapa(m, 'proa', [[tuple(V(*p) * V(.93, 1, .95)) for p in l] for l in (R2[1:], M2[1:], L2[1:])], .004, den, (-.3, .3, -1), dens=.7); cana(m, 'proa', R2, .0125, ou, 1.4); bola(m, 'proa', R2[-1], .0175, ou, n=5)
# proa em duas pontas curvas
P1 = [(.225, .545, .420), (.300, .640, .440), (.310, .730, .410), (.245, .810, .350)]; P0 = [(.110, .590, .500), (.225, .640, .470), (.262, .720, .425), (.245, .810, .350)]
for s, f, o in ((0., lambda t: (t.cor(MENTA, luz=.52 + .2 * (t.r < .4)), t.img)[-1], (.6, 0, .8)), (1., den, (-.6, 0, -.8))): chapa(m, 'proa', [[tuple(V(*a) + V(-.016, .012, -.016) * s), tuple((V(*a) + V(*b)) / 2 + V(.012, 0, .012) * (0 < i < 3) + V(-.016, .012, -.016) * s), tuple(V(*b) + V(-.016, .012, -.016) * s)] for i, (a, b) in enumerate(zip(P0, P1))], .006, f, o, dens=.9)
friso(m, 'proa', P1, .0095, ou, True, 5)
no_flor(m, 'vela', V(*K) + V(.022, 0, .004), .032, .0225, co, (1, 0, .1), True, 5)
# ---- patas grossas
def perna(t): t.cor(MATO, luz=t.luz * .55 + .28); w = t.y + .22 * t.z + .05 * np.sin(t.u * 6); t.cor(MENTA, (w > .125) & (w < .30 - .10 * t.u), luz=t.luz * .45 + .40); return t.img
m.tubo('braco', [(.130, .500, .180, .085, .115), (.160, .390, .190, .092, .110), (.174, .230, .196, .072, .084)], perna, 9, par=True, tampa=False, dens=1.1); m.tubo('antebraco', [(.172, .280, .196, .076, .088), (.180, .170, .202, .072, .080), (.186, .080, .212, .080, .088)], perna, 9, par=True, tampa=False, dens=1.1)
m.tubo('coxa', [(.125, .500, -.250, .085, .130), (.160, .380, -.265, .100, .135), (.178, .280, -.300, .080, .095), (.182, .220, -.322, .068, .076)], perna, 9, par=True, tampa=False, dens=1.1); m.tubo('canela', [(.180, .265, -.310, .072, .082), (.186, .160, -.325, .066, .074), (.190, .080, -.312, .078, .086)], perna, 9, par=True, tampa=False, dens=1.1)
for o, x, z in (('mao', .188, .215), ('pe', .192, -.300)):
    m.tubo(o, [(x, .050, z - .100, .070, .046), (x, .070, z - .020, .092, .070), (x, .054, z + .060, .098, .054)], mt_, 9, (0, 1, 0), True)
    for d in (-1.5, -.5, .5, 1.5): X, Z = x + d * .045, z + .078 - abs(d) * .012; m.tubo(o, [(X, .040, Z - .035, .024, .038), (X + d * .002, .044, Z + .010, .026, .042), (X + d * .003, .028, Z + .044, .020, .026)], liso(MATO, .20), 6, (0, 1, 0), True)
# ---- cauda de bambu com tres losangos
cana(m, 'cauda1', [(0, .420, -.400), (0, .455, -.450), (0, .465, -.500), (0, .445, -.538), (0, .405, -.548)], .0115, ou, 1.4, False); X, Z = 0, -.548
losango(m, 'cauda2', (X, .362, Z), .032, .040, MENTA, CREM, (1, 0, 0), borda=.010); bola(m, 'cauda2', (X, .318, Z), .012, co, n=5); losango(m, 'cauda3', (X, .268, Z), .038, .050, MENTA, CREM, (1, 0, 0), borda=.012); bola(m, 'cauda3', (X, .214, Z), .012, co, n=5); losango(m, 'cauda3', (X, .150, Z), .046, .062, MENTA, CREM, (1, 0, 0), borda=.014)
def abalroa(Z, pn, P):                                                     # as seis poses de dex/pranchas/066_ataque.png
    vel = lambda a, b=0, x=0, p=0: {**par('vela', x, 0, a), **par('velb', x * .6, 0, b), 'proa': (p, 0, 0)}; rabo = lambda a, b=0: {'cauda1': (a, 0, 0), 'cauda2': (b, 0, 0), 'cauda3': (b, 0, 0)}
    arma = {**P((.06, 0, .30, 0), (.06, 0, .42, 0), (.06, 0, .20, 0)), 'pos': (0, 0, -.24 * pn.L), 'baixa': .26, 'quadril': (12, 0, 0), 'tronco': (6, 0, 0), 'cabeca': (14, 0, 0), **vel(-6, -4, 6), **rabo(-8)}
    fundo = {**arma, 'pos': (0, 0, -.34 * pn.L), 'baixa': .36, 'quadril': (14, 0, 0), 'cabeca': (18, 0, 0)}
    voa = {'leva': .16, 'salto': .11 * pn.H, 'quadril': (-8, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (6, 0, 0), 'braco_D': (-52, 0, -4), 'braco_E': (-40, 0, 4), **par('antebraco', -8), **par('mao', -10), **par('coxa', 34), **par('canela', 4), **par('pe', 26), **vel(10, 8, 14), **rabo(18, 10)}
    freia = {**P((.08, 0, .55, 0), (.08, 0, .42, 0), (.06, 0, .10, 0)), 'baixa': .18, 'leva': .17, 'quadril': (-12, 0, 0), 'tronco': (-8, 0, 0), 'cabeca': (8, 0, 0), **vel(14, 10, -8, -6), **rabo(24, 12)}
    ergue = {**P((.08, 0, .46, 0), (.08, 0, .34, 0), (.05, 0, .06, 10)), 'baixa': .16, 'leva': .17, 'quadril': (15, 0, 0), 'tronco': (6, 0, 0), 'cabeca': (-12, 0, 0), **vel(-4, -6, 26, 4), **rabo(40, 20)}
    return cena((0, Z), (.19, arma), (.31, fundo), (.43, voa, 'cai'), (.52, freia, 'cai'), (.58, {**freia, 'baixa': .24}, 'bate'), (.70, ergue), (.88, {**P((0, 0, .08, 0), (0, .10, .2, 6)), 'baixa': .12, 'leva': .05}), (1, Z))
navega = marcha4(.78, (.22, .20), .68, 3, 24, 26, .02, baixa=(.10, .02), gira=(4, 5), rola=(4, 5), cab=(1, 3), mais=lambda u: {**par('vela', 2 * np.cos(2 * u(-.1)), 0, 4 * np.cos(2 * u(-.1))), **par('velb', 0, 0, 5 * np.cos(2 * u(-.2))), 'cauda1': (4, 8 * np.sin(u(-.1)), 0)})
anima_quadrupede(m, 20, nuca=.5, cenas=dict(ataque=abalroa, andar=navega), tempos=dict(ataque=1.7, andar=1.6), mexe={'vela': (2, 0, 2), 'velb': (3, 0, 3), 'proa': (1, 0, 0)})
if __name__ == '__main__': salva(m, __file__)
