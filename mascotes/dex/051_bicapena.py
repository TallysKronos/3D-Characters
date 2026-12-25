"""051 Bicapena: filhote de urubu, gordinho, de gola de penas e chifre curvo."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from cenas import *

PRETO_, CREM, VINHO, VERDE = rampa('1c1a1e', '2e2b30', '3e3b40', '56525a'), rampa('a08c82', 'd0bdb5', 'eaddd0', 'f8ecde'), rampa('4a2c32', '6e4648', '925e61', 'ac787a'), rampa('263634', '3a4e4c', '4e6463', '688280')
ROSA, TINTA = rampa('b85460', 'e88088', 'fca8a8'), rampa('120e12'); pr, cr, vi, vd = liso(PRETO_, .06), liso(CREM, .10), liso(VINHO, .08), liso(VERDE, .06)
m = Mascote('Bicapena', (512, 512), 3300)
bipede(m, (0, .30, -.01), (0, .34, 0), (0, .565, .02), (.190, .475, .02), (.280, .36, -.05), (.282, .34, -.14), (.110, .17, .01), (.115, .125, .01), (.120, .065, .01))
m.osso('bico', 'cabeca', (0, .640, .120)); m.osso('rabo', 'quadril', (0, .400, -.240)); m.osso('chifre', 'cabeca', (0, .835, .03))
# ---- cabeca: penugem em gomos, mascara vinho e olho grande
def cara(t):
    t.cor(PRETO_, luz=t.luz * .55 + .22); C = (.098, .722, .150); x, y, f = t.plano(C, (.62, .06, .78)) ; r = np.hypot(x / 1.02, y); a = abs(t.x)
    t.cor(VINHO, (t.z > .03) & ((f & (r < .083)) | ((a < .10) & (t.y > .60) & (t.y < .765) & (t.z > .10))), luz=t.luz * .4 + .42); t.cor(PRETO_, f & (abs(r - .083) < .0035), luz=.02)
    q = f & (np.hypot((x - .004) / .050, (y - .002) / .052) < 1); t.cor(TINTA, f & (np.hypot((x - .004) / .055, (y - .002) / .057) < 1), luz=0.); t.cor(CREM, q, luz=.78); t.cor(CREM, q & (y < -.026 - .2 * x), luz=.45)
    t.cor(TINTA, f & (np.hypot((x + .012) / .027, (y - .012) / .032) < 1), luz=0.); t.cor(rampa('ffffff'), f & (np.hypot(x + .020, y - .024) < .0085), luz=0.); return t.img
m.tubo('cabeca', [(0, .850, .005, .060, .060), (0, .815, .008, .135, .125), (0, .745, .012, .180, .160), (0, .670, .012, .188, .165), (0, .600, .010, .160, .145), (0, .545, .010, .110, .110)], cara, 14, dens=1.7)
def gomo(o, p, r, c=pr, par=True):                                      # tufo redondo virado para fora
    p = V(*p); d = uni(p - V(0, .70, .03)); f = lambda k: tuple(p + d * r * k); m.tubo(o, [(*f(-.7), r * .9, r * .9), (*f(.15), r * 1.12, r * 1.05), (*f(.62), r * .72, r * .68), (*f(.92), 0, 0)], c, 6, tuple(np.cross(d, V(.2, .3, -.9))), par, tampa=False, livre=not par)
for p, r in (((.105, .825, .010), .052), ((.165, .775, -.015), .054), ((.180, .700, -.020), .058), ((.165, .625, -.010), .054), ((.125, .570, .045), .046), ((.055, .545, .085), .044), ((.055, .835, -.075), .058), ((.125, .765, -.095), .062), ((.140, .680, -.105), .062), ((.115, .605, -.100), .056)): gomo('cabeca', p, r)
for p, r in (((0, .770, -.130), .062), ((0, .690, -.145), .062), ((0, .610, -.120), .058), ((0, .535, .105), .044)): gomo('cabeca', p, r, par=False)
m.tubo('cabeca', [(0, .800, .125, .030, .022), (0, .770, .158, .044, .020), (0, .735, .160, .030, .016)], pr, 6)
# bico de cima, mandibula, lingua
def bic(t): t.cor(VINHO, luz=t.luz * .4 + .40); t.cor(CREM, t.v > .30 + .10 * t.u, luz=t.luz * .5 + .40); t.cor(CREM, (t.v > .34) & (t.u > .66), luz=.30); t.cor(TINTA, (abs(t.v - .22) < .030) & (abs(t.u - .24) < .045), luz=0.); return t.img
m.tubo('cabeca', [(0, .700, .110, .080, .066), (0, .718, .180, .070, .062), (0, .722, .250, .056, .056), (0, .708, .312, .040, .042), (0, .676, .352, .024, .027), (0, .626, .364, 0, 0)], bic, 10, (0, 1, 0), dens=1.5, tampa=False)
def man(t): t.cor(VINHO, luz=t.luz * .4 + .38); t.cor(rampa('5a2430'), (t.u < .34), luz=0.); return t.img
m.tubo('bico', [(0, .638, .110, .070, .034), (0, .588, .165, .060, .030), (0, .548, .215, .044, .022), (0, .546, .256, .024, .014), (0, .574, .278, 0, 0)], man, 8, (0, 1, 0), dens=1.2, tampa=False)
m.tubo('bico', [(0, .640, .130, .040, .012), (0, .612, .175, .042, .016), (0, .578, .222, .026, .012), (0, .576, .244, 0, 0)], liso(ROSA, .15), 6, (0, 1, 0), tampa=False)
m.tubo('chifre', [(0, .800, .035, .072, .066), (0, .850, .040, .070, .064), (.002, .905, .032, .054, .052), (.018, .955, .010, .034, .034), (.050, 1.0, -.028, 0, 0)], lambda t: (t.cor(CREM, luz=t.luz * .5 + .38), t.cor(CREM, (t.u > .55) & (t.v < .7), luz=.35), t.img)[-1], 8, livre=True)
# ---- corpo redondo e gola de penas em duas camadas
def corpo(t): t.cor(PRETO_, luz=t.luz * .55 + .20); t.cor(PRETO_, (t.y < .20), luz=t.luz * .3 + .12); return t.img
m.tubo('quadril', [(0, .400, 0, .255, .265), (0, .310, .0, .280, .290), (0, .215, .0, .255, .270), (0, .140, .0, .175, .195), (0, .105, .0, .075, .090)], corpo, 14); m.tubo('tronco', [(0, .580, .010, .110, .110), (0, .530, .010, .175, .170), (0, .460, .005, .228, .232), (0, .375, .0, .266, .276)], corpo, 14, tampa=False)
def pl(g, y0, r0, y1, r1, w, luz, o='tronco', par=True):
    s, c = np.sin(np.radians(g)), np.cos(np.radians(g)); P = lambda k, e=0: (s * (r0 + (r1 - r0) * k + e), y0 + (y1 - y0) * k, .005 + c * (r0 + (r1 - r0) * k + e)); q = lambda t: (t.cor(CREM, luz=np.clip(luz + .30 * t.luz - .25 * (t.r < .22), 0, .98)), t.img)[-1]
    lamina(m, o, [(*P(0), w * .55), (*P(.35, .016), w), (*P(.72, .018), w * .82), (*P(1), .010)], .014, q, (s, .35, c), .012, par)
for g in (32, 78, 124): pl(g, .530, .170, .375, .272, .078, .56)
pl(0, .530, .172, .325, .292, .080, .60, par=False); pl(168, .530, .170, .385, .262, .070, .50)
for g in (16, 52, 90, 130, 166): pl(g, .572, .120, .470, .232, .062, .66)
# ---- asa, cauda em leque, pes
m.tubo('braco', [(.200, .500, .075, .020, .030), (.246, .455, .030, .036, .092), (.280, .385, -.055, .038, .122), (.288, .320, -.135, .030, .100), (.276, .280, -.190, 0, 0)], liso(VERDE, .06), 9, (0, 1, .5), par=True, dens=1.2, tampa=False)
def pn_(o, a, b, r, k): a, b = V(*a), V(*b); m.tubo(o, [(*a, .020, r * .7), (*(a + (b - a) * .45), .026, r), (*(a + (b - a) * .82), .020, r * .78), (*b, 0, 0)], lambda t: (t.cor(VERDE, luz=t.luz * .5 + .30), t.cor(TINTA, t.v > k - .03, luz=0.), t.cor(CREM, t.v > k, luz=t.luz * .4 + .46), t.img)[-1], 7, (0, 1, .4), True, 1.3, tampa=False)
pn_('antebraco', (.276, .360, -.020), (.288, .165, -.130), .062, .52); pn_('antebraco', (.284, .350, -.090), (.288, .180, -.225), .064, .52); pn_('mao', (.280, .350, -.150), (.268, .235, -.310), .066, .50)
def lob(a, b, w, k, par=True): a, b = V(*a), V(*b); p = lambda f: tuple(a + (b - a) * f); m.tubo('rabo', [(*p(0), w * .30, .020), (*p(.40), w * .80, .034), (*p(.74), w, .034), (*p(.94), w * .60, .024), (*p(1.03), 0, 0)], lambda t: (t.cor(VERDE, luz=t.luz * .4 + k), t.img)[-1], 8, (0, .45, -1), par, tampa=False, livre=not par)
lob((0, .410, -.225), (0, .650, -.340), .082, .44, False); lob((.030, .400, -.230), (.170, .560, -.380), .080, .34); lob((.030, .380, -.230), (.165, .400, -.400), .062, .28); lob((0, .390, -.235), (0, .500, -.450), .076, .34, False); lob((.02, .350, -.230), (.075, .320, -.350), .046, .22)
m.tubo('coxa', [(.105, .180, .010, .062, .066), (.112, .115, .010, .040, .042)], pr, 7, par=True); m.tubo('canela', [(.113, .130, .010, .030, .032), (.120, .050, .010, .032, .036)], vi, 7, par=True, tampa=False)
pe(m, .120, -.045, .080, .052, .064, vi, garra=.026, comp=.062, cor=CREM, abre=.008, n=7); m.cone('pe', (.120, .030, -.030), (.122, .006, -.090), .022, cr, 5, True)
def bicada(Z, pn):                                                         # as seis poses de dex/pranchas/051_ataque.png
    asa = lambda c, f: dois(m, c, f); fora = {'coxa_E': (24, 0, 0), 'coxa_D': (10, 0, 0), 'canela_E': (20, 0, 0), 'canela_D': (30, 0, 0), 'pe_E': (24, 0, 0), 'pe_D': (24, 0, 0)}
    arma = {**pes((.1, 0, .2, 0), (.1, 0, 0, 0)), **asa((.75, -.35, -.55), (.6, -.5, -.6)), 'baixa': .45, 'leva': -.03, 'quadril': (-10, 0, 0), 'tronco': (-8, 0, 0), 'cabeca': (-20, 0, 0), 'bico': (16, 0, 0), 'rabo': (14, 0, 0)}
    pula_ = {**fora, **asa((.95, .30, -.20), (.85, .45, -.30)), 'salto': .17 * pn.H, 'leva': .06, 'quadril': (-8, 0, 0), 'tronco': (-4, 0, 0), 'cabeca': (-10, 0, 0), 'bico': (18, 0, 0), 'rabo': (-6, 0, 0)}
    bica = {**pes((.2, 0, .9, 0), (.2, 0, .3, 0)), **asa((.62, .75, -.30), (.50, .85, -.20)), 'baixa': .30, 'leva': .13, 'quadril': (34, 0, 0), 'tronco': (24, 0, 0), 'cabeca': (12, 0, 0), 'bico': (0, 0, 0), 'rabo': (-18, 0, 0)}
    crava = {**bica, **asa((.75, .25, -.60), (.65, .10, -.75)), 'baixa': .50, 'quadril': (42, 0, 0), 'tronco': (28, 0, 0), 'cabeca': (16, 0, 0), 'rabo': (-34, 0, 0)}
    return cena((0, Z), (.18, arma), (.29, {**arma, 'baixa': .60, 'cabeca': (-26, 0, 0)}), (.42, pula_, 'bate'), (.52, bica, 'cai'), (.58, crava, 'bate'), (.68, {**crava, 'quadril': (39, 0, 0)}), (.86, {**pes((.05, 0, .5, 0), (.05, .3, .1, 10)), **asa((.6, -.4, -.6), (.45, -.55, -.7)), 'baixa': .10, 'leva': .05, 'quadril': (-6, 0, 0), 'cabeca': (-8, 0, 0)}), (1, Z))
ginga = marcha(m, 1.7, .75, .56, 4, 24, 34, .08, (.12, .16), 3, (10, 10), (8, 3), -3, 0, lambda c: {l: ((.66, -.50, -.55), (.45, -.55, -.70)) for l in 'ED'}, lambda c, s, t: {'cabeca': (-4 + 7 * np.cos(4 * np.pi * (t - .05)), 0, 5 * s), 'bico': (6 + 6 * np.cos(4 * np.pi * t), 0, 0), 'rabo': (4 * np.cos(4 * np.pi * (t - .15)), 9 * s, 0)})
anima_bipede(m, ((.55, -.55, -.60), (.4, -.6, -.7)), 'chute', 'costas', passo=20, cenas=dict(ataque=bicada, andar=ginga), tempos=dict(ataque=1.4, andar=.8), extra=dict(queda=lambda f: {'rabo': (64 * min(1, f / .5), 0, 0)}))
if __name__ == '__main__': salva(m, __file__)
