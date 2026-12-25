"""096 Folhante: louva-deus de folhas e varetas, quatro asas de pipa, bracos de folha e cauda em broto."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from armadura import *

from cenas import *
MATO, LIMA, CREM, BAMBU = rampa('0c3a10', '0c5c1c', '1c8420', '48a82c'), rampa('5c9414', '84c414', 'aadc1c', 'd8f04c'), rampa('b8b078', 'e0d8a4', 'faf4c8', 'fffce4'), rampa('9c7014', 'd49c24', 'f4c84c', 'ffe48c')
VERM, TINTA = rampa('8c1c14', 'cc3c2c', 'ec6c50'), rampa('061408'); mt, lm, cr, bb = liso(MATO, .14), liso(LIMA, .10), liso(CREM, .08), liso(BAMBU, .10)
m = Mascote('Folhante', (1024, 512), 4200)
m.osso('tronco', None, (0, .56, .0)); m.osso('cabeca', 'tronco', (0, .660, .045)); m.osso('broto', 'cabeca', (0, .830, .03)); m.osso('antena', 'cabeca', (.045, .815, .06), True); m.osso('asa', 'tronco', (.035, .630, -.030), True); m.osso('ponta', 'asa', (.160, .735, -.110), True); m.osso('asb', 'tronco', (.050, .595, -.030), True)
m.osso('braco', 'tronco', (.070, .595, .030), True); m.osso('folha', 'braco', (.150, .480, .110), True); m.osso('perna', 'tronco', (.050, .455, -.010), True); m.osso('cauda1', 'tronco', (0, .500, -.085)); m.osso('cauda2', 'cauda1', (0, .360, -.130)); m.osso('cauda3', 'cauda2', (0, .195, -.030))
# ---- cabeca triangular de inseto
def cara(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(MATO, luz=t.luz * .5 + .30); t.cor(LIMA, (y > .800) & (z < .06), luz=.5); t.cor(CREM, (z > .015) & poli(a, y, [(-.01, .755), (.012, .752), (.060, .800), (.128, .822), (.112, .760), (.060, .690), (-.01, .650)]), luz=t.luz * .35 + .52)
    x, w, f = t.plano((.066, .752, .088), (.55, .05, .83)); k = f & poli(x, w, [(-.032, -.022), (-.010, -.040), (.014, -.022), (.030, .020), (.036, .046), (.008, .034), (-.020, .010)]); t.cor(TINTA, k, luz=0.); t.cor(MATO, k & poli(x, w, [(-.024, -.020), (-.008, -.031), (.008, -.018), (.020, .012), (-.010, .004)]), luz=.55); t.cor(rampa('ffffff'), f & (((x - .004) / .006) ** 2 + ((w - .018) / .010) ** 2 < 1), luz=0.); return t.img
molde(m, 'cabeca', [[(0, .755, -.075)] * 6, [(0, .790, -.060), (.050, .790, -.055), (.085, .775, -.045), (.060, .735, -.045), (.030, .710, -.045), (0, .705, -.045)], [(0, .862, .000), (.070, .845, .000), (.140, .828, .000), (.100, .730, .000), (.045, .672, .010), (0, .660, .015)], [(0, .850, .060), (.062, .835, .055), (.118, .805, .040), (.092, .725, .045), (.040, .665, .055), (0, .654, .06)], [(0, .790, .102), (.040, .785, .098), (.076, .765, .082), (.064, .715, .080), (.030, .668, .082), (0, .658, .085)], [(0, .735, .118)] * 6], cara, 2.2)
for a, b, c in (((.016, .672, .085), (.034, .650, .112), (.012, .632, .122)),): m.tubo('cabeca', [(*a, .010, .010), (*b, .012, .012), (*c, .005, .005)], cr, 5, par=True)
def folha_(osso, eixo, c1, c2, olha, par=False, dobra=.014, esp=.012): lamina(m, osso, eixo, esp, lambda t: (t.cor(c1, luz=t.luz * .4 + .40), t.cor(c2, t.c > .52, luz=t.luz * .4 + .36), t.cor(TINTA, abs(t.c - .5) < .012, luz=0.), t.img)[-1], olha, dobra, par)
folha_('broto', [(0, .775, .085, .008), (-.004, .845, .070, .040), (0, .915, .040, .050), (.018, .975, .0, .030), (.040, 1.020, -.030, .002)], LIMA, LIMA, (0, .3, 1), False, .020, .020); folha_('broto', [(0, .850, .010, .02), (.008, .930, -.010, .035), (.036, 1.010, -.034, .003)], MATO, MATO, (0, .2, -1))
vareta(m, 'antena', (.040, .815, .060), (.066, .880, .066), .0065, bb, True); folha_('antena', [(.064, .876, .066, .006), (.090, .905, .074, .024), (.122, .912, .078, .022), (.160, .905, .080, .002)], LIMA, MATO, (-.1, .8, .6), True, .006, .008)
# ---- torax com peito creme e pedra
def torax(t): a = abs(t.x); t.cor(LIMA, luz=t.luz * .5 + .34); t.cor(MATO, (t.u > .28) & (t.u < .45), luz=.45); t.cor(CREM, (t.z > 0) & (a < np.interp(t.y, [.43, .50, .60, .64], [.0, .040, .062, .03])), luz=t.luz * .4 + .48); t.cor(BAMBU, (t.z > 0) & (a < .010 * (t.y - .43) / .1) & (t.y < .54), luz=.6); return t.img
m.tubo('tronco', [(0, .665, .030, .024, .026), (0, .630, .025, .052, .046), (0, .590, .020, .078, .060), (0, .530, .010, .066, .058), (0, .470, .005, .040, .044), (0, .428, .015, 0, 0)], torax, 10, dens=1.4)
for q in ([(.0, .592, .088), (.050, .636, .066), (.085, .605, .030)],): friso(m, 'tronco', q, .0085, bb, True, 5)
bola(m, 'tronco', (.050, .636, .068), .0165, lm, True, 6); bola(m, 'tronco', (.085, .602, .030), .0175, lm, True, 6); losango(m, 'tronco', (0, .590, .094), .024, .024, VERM, None); m.tubo('tronco', [(0, .614, .086, 0, 0), (0, .590, .094, .022, .012), (0, .566, .086, 0, 0)], liso(VERM, .15), 4)
m.tubo('tronco', [(.060, .560, .050, .012, .012), (.074, .525, .078, .010, .010), (.070, .505, .092, .008, .008)], bb, 5, par=True); [m.tubo('tronco', [(.070, .512, .090, .012, .012), (x, .478, .108, .010, .010), (x - .010, .460, .118, 0, 0)], cr, 5, par=True, tampa=False) for x in (.060, .084)]
# ---- asas de pipa
def mem(c, rem=None):
    def f(t):
        t.cor(c, luz=.46 + .22 * (t.r < .42 + .3 * t.c)); t.cor(c, t.beira < .004, luz=.08)
        if rem: remendo(t, t.x - rem[0], t.y - rem[1], .026, .1)
        return t.img
    return f
A0, A1, A2 = V(.035, .630, -.030), V(.160, .738, -.110), V(.305, .815, -.210); B0, B1, B2 = V(.055, .598, -.035), V(.190, .618, -.120), V(.345, .622, -.215); w = V(0, .004, .004)
chapa(m, 'asa', [[A0, (A0 + A1) / 2, A1], [A0 + V(.03, .010, -.02), V(.115, .655, -.085), V(.190, .665, -.130)]], .007, mem(LIMA), (0, 0, 1), True, .9); chapa(m, 'ponta', [[A1, (A1 + A2) / 2, A2], [V(.185, .668, -.128), V(.235, .670, -.160), V(.272, .680, -.192)]], .007, mem(LIMA), (0, 0, 1), True, .9)
friso(m, 'asa', [A0, A1], .0095, bb, True, 5); friso(m, 'ponta', [A1, A2], .0085, bb, True, 5); bola(m, 'asa', A1, .0165, lm, True, 6); bola(m, 'ponta', A2, .0165, lm, True, 6)
chapa(m, 'asb', [[B0, B1, B2], [V(.090, .575, -.060), V(.200, .550, -.130), V(.310, .555, -.195)], [V(.150, .550, -.100), V(.215, .515, -.135), V(.262, .498, -.165)]], .007, mem(MATO, (.268, .588)), (0, 0, 1), True, 1.4); friso(m, 'asb', [B0, B1, B2], .0085, bb, True, 5); [bola(m, 'asb', p, .0155, lm, True, 6) for p in (B1, B2)]
# ---- bracos de vareta com folha dupla
E0, E1 = V(.085, .600, .030), V(.155, .480, .115); friso(m, 'braco', [E0, V(.140, .545, .060), E1], .0085, bb, True, 5); bola(m, 'braco', V(.140, .545, .060), .0135, lm, True, 6); bola(m, 'folha', E1, .0180, lm, True, 6)
folha_('folha', [(.155, .478, .115, .010), (.190, .430, .160, .042), (.225, .370, .205, .044), (.250, .310, .240, .003)], LIMA, MATO, (.55, .15, .8), True, .016, .014); folha_('folha', [(.150, .474, .120, .008), (.150, .420, .165, .030), (.165, .365, .205, .028), (.190, .315, .235, .002)], MATO, MATO, (-.3, .2, .9), True, .010, .010)
# ---- pernas dobradas em gancho
def perna(t): t.cor(CREM, luz=t.luz * .45 + .44); t.cor(MATO, (t.u > .62) & (t.v < .8), luz=.4); return t.img
m.tubo('perna', [(.050, .470, -.030, .028, .040), (.062, .478, .035, .046, .052), (.066, .435, .100, .042, .044), (.062, .360, .140, .028, .030), (.052, .290, .135, .022, .024), (.046, .248, .118, 0, 0)], perna, 8, (0, 1, .4), True, 1.1, tampa=False)
# ---- abdomen em gomos e cauda em folha
def gom(t): t.cor(LIMA, luz=t.luz * .5 + .32); t.cor(MATO, ((t.v * 4) % 1) < .10, luz=.5); return t.img
m.tubo('cauda1', [(0, .560, -.040, .046, .040), (0, .530, -.085, .074, .062), (0, .470, -.120, .080, .068), (0, .410, -.130, .062, .054), (0, .355, -.130, .036, .034)], gom, 9, (0, .3, 1), dens=1.1); bola(m, 'cauda2', (0, .355, -.130), .030, liso(LIMA, .16), n=7)
m.tubo('cauda2', [(0, .360, -.130, .020, .020), (0, .300, -.125, .018, .018), (0, .245, -.092, .016, .016), (0, .200, -.035, .014, .014)], lm, 6, tampa=False); bola(m, 'cauda3', (0, .195, -.028), .022, liso(BAMBU, .1), n=7)
folha_('cauda3', [(0, .190, -.020, .010), (.004, .130, .012, .056), (.004, .070, .030, .054), (0, .0, .055, .002)], LIMA, MATO, (.35, .3, 1), False, .018, .016)
def tesoura(Z):                                                            # sem prancha: arma os bracos como louva-deus e corta em X
    g = lambda x, z, s, br, bz, fo, asa, ab, c, y=0: {'tronco': (x, y, 0), 'cabeca': (-x * .7, -y * .6, 0), 'pos': (0, 0, z), 'salto': s, **par('braco', br, 0, bz), **par('folha', fo), **par('asa', 0, 0, asa), **par('ponta', 0, 0, asa * .4), **par('asb', 0, 0, ab), 'cauda1': (c, 0, 0), 'cauda2': (c * .8, 0, 0), 'cauda3': (c * .6, 0, 0), **par('perna', -c * .8), 'broto': (-c * .5, 0, 0)}
    return cena((0, Z), (.20, g(-16, -.10, .18, -110, 30, -40, 26, 16, -12)), (.32, g(-22, -.16, .22, -128, 38, -56, 34, 22, -18)), (.42, g(26, .28, .12, -58, -26, 26, -26, -20, 28), 'bate'), (.50, g(30, .32, .10, -20, -34, 34, -32, -26, 34)), (.60, g(6, .26, .16, -92, 34, -20, 24, 16, 10)), (.68, g(24, .36, .11, -30, -30, 30, -24, -18, 26), 'bate'), (.85, g(-6, .10, .15, -16, 6, -6, 10, 6, -6)), (1, Z))
def paira(Z):                                                              # sem prancha: quatro asas alternadas, cauda atrasada
    def f(t): u = lambda d=0., k=1: 2 * np.pi * (k * t + d); return {'tronco': (22 + 3 * np.cos(u(0, 2)), 0, 4 * np.sin(u())), 'cabeca': (-18 + 3 * np.cos(u(-.1, 2)), 0, -3 * np.sin(u())), 'salto': .15 + .018 * np.cos(u(.1, 2)), **par('asa', 0, 0, 30 * np.sin(u(0, 4))), **par('ponta', 0, 0, 14 * np.sin(u(-.16, 4))), **par('asb', 0, 0, -26 * np.sin(u(0, 4))), **par('perna', 16 + 5 * np.cos(u(-.2, 2))), **par('braco', 10 + 4 * np.cos(u(-.1, 2)), 0, 4), **par('folha', 10 + 5 * np.cos(u(-.2, 2))), 'cauda1': (14 + 4 * np.cos(u(-.1, 2)), 0, 6 * np.sin(u(-.1))), 'cauda2': (12, 0, 10 * np.sin(u(-.2))), 'cauda3': (12, 0, 12 * np.sin(u(-.3))), 'broto': (-10 + 4 * np.cos(u(-.2, 2)), 0, 0)}
    return f
anima_voa(m, .14, 26, ritmo=5, golpe='mergulho', queda='frente', cenas=dict(ataque=tesoura, andar=paira), tempos=dict(ataque=1.4, andar=1.0), mexe={'asb': (0, 4, 14), 'broto': (4, 0, 3), 'antena': (5, 0, 4), 'perna': (4, 0, 0), 'braco': (3, 0, 4), 'folha': (4, 0, 3)})
if __name__ == '__main__': salva(m, __file__)
