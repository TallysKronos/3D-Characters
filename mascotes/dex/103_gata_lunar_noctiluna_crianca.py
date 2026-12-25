"""103 Noctiluna crianca: gata sentada de cabeca grande em losango, capinha magenta, peito de pipa e cauda de lua."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from noctiluna import *
from cenas import *
from pele import Pele

m = Mascote('NoctilunaCrianca', (1024, 1024), 5200)
quadrupede(m, (0, .285, -.120), (0, .290, .060), (0, .430, .150), (.062, .265, .125), (.070, .150, .118), (.072, .040, .135), (.066, .260, -.150), (.086, .140, -.180), (.088, .036, -.190)); m.osso('orelha', 'cabeca', (.150, .735, .160), True); m.osso('capa', 'tronco', (.060, .400, .110), True)
p = Pele(m, 2500, .0105, .035); H = (0, 1, 0)
# corpo: anca redonda, barriga macia, pescoco fino
p.gomo('corpo', [(0, .285, -.235, .058, .062), (0, .290, -.150, .112, .116), (0, .290, -.050, .092, .096), (0, .295, .040, .092, .100), (0, .315, .110, .080, .092), (0, .380, .142, .058, .060), (0, .440, .152, .044, .046)], [('quadril', 0), ('tronco', 2), ('cabeca', 5)], frente=H)
face, L = pipa_gata(m, p, 1., (0, .405, 0), (0, .430, .165))
p.gomo('ombro', [(.046, .325, .116, .044, .060), (.062, .240, .124, .040, .046), (.070, .150, .118, .031, .034)], 'braco', .035); p.gomo('punho', [(.070, .150, .118, .031, .034), (.071, .095, .126, .030, .032), (.072, .045, .134, .036, .036)], 'antebraco', .015); patinhas(m, p, 'mao', .073, .140, 1.05)
p.gomo('coxa', [(.056, .310, -.150, .056, .086), (.082, .235, -.146, .062, .100), (.088, .160, -.168, .046, .066), (.088, .120, -.184, .034, .040)], 'coxa', .035); p.gomo('canela', [(.087, .135, -.181, .034, .040), (.088, .085, -.190, .031, .034), (.088, .045, -.190, .036, .036)], 'canela', .015); patinhas(m, p, 'pe', .089, -.182, 1.10)
def couro(t):
    t.cor(NEGRO, luz=t.luz + .02); d = np.hypot(t.z + .140, t.y - .200); t.cor(BR, t.eh('coxa', 'corpo') & (abs(t.n[..., 0]) > .3) & (d < .104) & (d > .078 + .022 * abs(t.z + .16) / .1) & (t.y > .205) & (t.z < -.120), luz=t.luz * .4 + .56); t.cor(BR, t.eh('dedo'), luz=t.luz * .5 + .46); face(t); return t.img
F = lambda P, f=.004: p.pousa(P, f)
K = F([(0, .392, .210), (.030, .345, .215), (.058, .300, .200), (.034, .235, .190), (0, .178, .160)], .010); molde(m, 'tronco', [[K[0]] * 4, [V(0, .345, 0) + V(0, 0, F([(0, .345, .21)], .024)[0][2]), K[1] + V(0, 0, .004), K[1] - V(-.004, 0, .03), V(0, .345, .150)], [V(0, .300, F([(0, .300, .21)], .028)[0][2]), K[2] * V(.55, 1, 1) + V(0, 0, .014), K[2], V(0, .300, .140)], [V(0, .235, F([(0, .235, .2)], .022)[0][2]), K[3] + V(0, 0, .002), K[3] - V(0, 0, .03), V(0, .235, .12)], [K[4]] * 4], lambda t: t.cor(BR, luz=t.luz * .4 + .52 - .10 * (abs(t.x) > .03)).img); friso(m, 'tronco', [q + V(0, 0, .004) for q in K], .0115, ou, True, 5); [nozinho(m, 'tronco', q, .027, (0, -.1, 1)) for q in (K[0] + V(0, .004, .006), K[4])]
p.faz(couro, [(L((0, .62, .14))[0][:3], .19, 2.6), ((.073, .03, .19), .05, 1.6), ((.089, .03, -.13), .05, 1.5)])
# capinha aberta em sino, com lua de prata no ombro
chapa(m, 'capa', [[(.018, .425, .206), (.062, .440, .160), (.056, .440, .090), (.016, .432, .066)], [(.060, .350, .232), (.128, .355, .170), (.116, .356, .052), (.030, .356, .002)], [(.092, .270, .245), (.178, .290, .160), (.158, .270, .020), (.040, .286, -.045)], [(.112, .205, .242), (.214, .242, .150), (.186, .200, .0), (.046, .235, -.075)]], .011, pano, (.8, .2, .3), True, 1.3)
crescente(m, 'capa', (.082, .462, .140), .060, .020, pt, (.25, 0, 1), (.55, -.8, 0), 190, True)
C = [(0, .290, -.225, .036), (.040, .262, -.325, .034), (.118, .315, -.395, .033), (.168, .425, -.395, .032), (.180, .530, -.370, .034), (.152, .628, -.355, .044), (.084, .695, -.350, .042), (-.002, .702, -.350, .027), (-.064, .660, -.350, .0)]; rabo_lua(m, C, ((0, 2), (2, 4), (4, 8)))
m.osso('fita1', 'cauda3', (.180, .515, -.372)); [bola(m, 'fita1', (.180, .535 - .030 * i, -.371), .043 - .003 * i, mg, n=8) for i in range(2)]; pingente(m, 'fita1', (.156, .490, -.352), .175, .044, BR, BR, -.034); pingente(m, 'fita1', (.204, .490, -.376), .190, .044, NEGRO, NEGRO, .034)
rabo = lambda a, b=None, y=0: {'cauda1': (a, y, 0), 'cauda2': (a if b is None else b, y, 0), 'cauda3': (a if b is None else b, y, 0)}; orel = lambda z, x=0: par('orelha', x, 0, z)
def senta(Z, pn, P):                                                       # a pose da arte: sentada, patinha direita erguida, uma orelha que escuta
    def f(t):
        s = onda(t); k = max(0., np.sin(2 * np.pi * (t - .55))) ** 3; return {**P((0, 0, -.26, 0), (.02, .95 + .05 * onda(t, 1, .1), .30, 40), (.10, 0, .34, 0)), 'baixa': .36 - .012 * s, 'quadril': (-46, 0, 0), 'tronco': (12 - s, 0, 0), 'cabeca': (32 + 1.5 * onda(t, 1, -.1), 6 * onda(t, 1, .2), 4 + 2 * onda(t, 1, .1)), 'orelha_E': (0, 0, -24 * k), **rabo(52, 6 + 2 * s, 7 * onda(t, 1, -.1))}
    return f
def patada(Z, pn, P):                                                      # rebola a anca, salta de patas abertas e da dois tapas
    arma = {**P((.05, 0, .28, 0), (.05, 0, .36, 0), (.06, 0, .06, 0)), 'pos': (0, 0, -.14 * pn.L), 'baixa': .34, 'quadril': (14, 5, 0), 'tronco': (4, 0, 0), 'cabeca': (-14, 0, 0), **rabo(16, 6), **orel(-16)}; mexe_ = {**arma, 'quadril': (15, -6, 0)}
    voa = {'leva': .16, 'salto': .24 * pn.H, 'quadril': (-16, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (14, 0, 0), 'braco_D': (-84, 0, -10), 'braco_E': (-74, 0, 10), **par('antebraco', -6), **par('mao', -24), **par('coxa', 46), **par('canela', 6), **par('pe', 26), **rabo(24, 14), **orel(-22), **par('capa', -26)}
    tapa = {**P((.05, 0, .30, 0), (-.06, .30, .90, 30), (.05, 0, -.10, 0), (.05, 0, -.22, 10)), 'baixa': .20, 'leva': .14, 'quadril': (4, 0, 0), 'tronco': (8, 16, 0), 'cabeca': (4, -14, -8), **rabo(8, 2, 10), **orel(-10)}
    outro = {**P((-.06, .34, .92, 30), (.05, 0, .30, 0), (.05, 0, -.10, 0), (.05, 0, -.22, 10)), 'baixa': .20, 'leva': .15, 'quadril': (4, 0, 0), 'tronco': (8, -16, 0), 'cabeca': (4, 14, 8), **rabo(8, 2, -10), **orel(-10)}
    return cena((0, Z), (.13, arma), (.20, mexe_), (.27, {**arma, 'baixa': .40}), (.40, voa, 'bate'), (.50, tapa, 'cai'), (.63, outro, 'bate'), (.72, {**outro, 'baixa': .24}), (.88, {**P((0, 0, .06, 0), (0, .10, .1, 6)), 'baixa': .10, 'leva': .04}), (1, Z))
passeio = marcha4(.90, (.40, .30), .60, 2, 24, 44, 0, (0, .5, .5, 0), (.08, .03), (-1, 0), (4, 6), (4, 4), (0, 3), lambda u: {'cauda1': (4, 9 * np.sin(u()), 0), 'cauda2': (0, 10 * np.sin(u(-.12)), 0), 'cauda3': (0, 11 * np.sin(u(-.24)), 0), **orel(-3 + 4 * np.cos(2 * u(-.2))), **par('capa', 5 + 5 * np.cos(2 * u(-.15)))})
anima_quadrupede(m, 24, nuca=.5, cenas=dict(espera=senta, ataque=patada, andar=passeio), tempos=dict(espera=2.8, ataque=1.5, andar=.85), mexe={'capa': (3, 0, 0), 'fita1': (5, 0, 4)})
if __name__ == '__main__': salva(m, __file__)
