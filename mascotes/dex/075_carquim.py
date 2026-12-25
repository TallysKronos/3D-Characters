"""075 Carquim: filhote redondo de topete ao vento, asas na cintura e duas fitas no no das costas."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from armadura import *

from cenas import *
LAR, MAR, CREM, OURO = rampa('a8420e', 'd85c18', 'fb7d2e', 'ffa050'), rampa('48201a', '6a3224', '80402e'), rampa('c89a68', 'ecc99c', 'fde9ca', 'fff6e6'), rampa('a86410', 'dc9420', 'f9c044', 'ffe08c')
TINTA = rampa('140c1c'); la, cr, ou, ma = liso(LAR, .10), liso(CREM, .08), liso(OURO, .10), liso(MAR, .12)
m = Mascote('Carquim', (512, 512), 2900)
bipede(m, (0, .24, 0), (0, .40, 0), (0, .47, 0), (.325, .545, .030), (.285, .470, .205), (.200, .410, .285), (.130, .150, .01), (.132, .105, .01), (.134, .058, .01))
m.osso('topete1', 'cabeca', (.045, .800, .130)); m.osso('topete2', 'topete1', (-.080, .905, -.060)); m.osso('fita', 'quadril', (.018, .225, -.285), True)
OV = [(.845, 0), (.828, .095), (.775, .195), (.690, .275), (.590, .328), (.480, .352), (.370, .345), (.270, .305), (.185, .235), (.120, .140), (.092, 0)]; raio = lambda y: np.interp(y, [a for a, _ in OV][::-1], [b for _, b in OV][::-1])
ovo = lambda ys, k=1.: [(0, y, 0, raio(y) * k, raio(y) * .90 * k) for y in ys]
def sup(g, y, e=0.): r = raio(y); return ((r + e) * np.sin(np.radians(g)), y, (r * .90 + e) * np.cos(np.radians(g)))
def pele(t):
    a = abs(t.x); t.cor(LAR, luz=np.where(t.y < .26, .45, .66)); lim = np.interp(t.y, [.10, .30, .50, .66, .80], [.02, -.02, .02, .04, .02]); c = t.z > lim; t.cor(CREM, c, luz=np.where(t.y < .20 + .5 * a, .60, .84))
    t.cor(MAR, (t.z > lim - .02) & (t.y > np.interp(a, [0, .03, .09, .16, .24, .3], [.655, .690, .738, .752, .735, .700])), luz=t.luz * .5 + .36)
    olhar(t, (.098, .625, .283), (.36, .12, .92), .056, .064, (rampa('8a3c08'), rampa('e08418')), bravo=.10, cilio=.30, tam=.78, pupila=.42, dx=-.16, fino=.004); t.cor(CREM, c & (a < .003) & (t.y < .42), luz=.30); t.cor(CREM, c & (a > .05) & (a < .20) & (abs(t.y - .425 + .28 * (a - .05)) < .003), luz=.30)
    x, y, f = t.plano((.300, .300, -.140), (.9, -.1, -.42)); f and None if False else remendo(t, np.where(f & (t.x > 0), x, 9), np.where(f & (t.x > 0), y, 9), .052, .5); return t.img
m.tubo('cabeca', ovo([.845, .828, .775, .690, .590, .500, .445]), pele, 16, dens=1.9); m.tubo('tronco', [(0, .545, 0, .300, .270)] + ovo([.475, .400, .320, .240, .185, .120], .994), pele, 16, dens=1.2); m.tubo('quadril', ovo([.250, .185, .120, .092], .985), pele, 14)
# bico, cinta dourada
m.tubo('cabeca', [(0, .572, .285, .052, .036), (0, .574, .330, .030, .026), (0, .566, .366, 0, 0)], lambda t: (t.cor(OURO, luz=t.luz * .5 + .40), t.cor(TINTA, (abs(t.v - .02) < 0), luz=0.), t.img)[-1], 6, (0, 1, 0), tampa=False); m.tubo('cabeca', [(0, .550, .285, .040, .020), (0, .546, .328, .020, .012), (0, .552, .345, 0, 0)], liso(OURO, -.20), 6, (0, 1, 0), tampa=False)
cinta_ = [sup(g, y, .008) for g, y in ((84, .552), (108, .540), (134, .524), (158, .512), (180, .506))]; friso(m, 'cabeca', cinta_, .0135, ou, True, 5); bola(m, 'cabeca', sup(84, .552, .010), .025, ou, True, 6)
# topete em chama
def top(t): t.cor(LAR, luz=t.luz * .55 + .30); t.cor(LAR, t.y < np.interp(-t.x, [-.09, 0, .1, .2, .3], [.80, .872, .868, .880, .955]), luz=.16); return t.img
F = (.66, .1, -.75); m.tubo('topete1', [(.095, .775, .165, .012, .010), (.075, .830, .140, .040, .028), (.030, .885, .070, .058, .036), (-.040, .905, -.010, .056, .034), (-.110, .903, -.090, .052, .030)], top, 8, F, livre=True, dens=1.2); m.tubo('topete2', [(-.080, .906, -.055, .050, .028), (-.150, .905, -.125, .052, .026), (-.220, .925, -.200, .042, .020), (-.285, .965, -.270, .022, .012), (-.330, 1.005, -.315, 0, 0)], top, 8, F, livre=True, dens=1.2)
# asas com cano dourado, coladas na barriga
ASA = [[sup(80, .540, .014), sup(62, .505, .020), sup(44, .462, .026), sup(24, .412, .036)], [sup(82, .455, .016), sup(66, .420, .026), sup(50, .390, .034), sup(30, .372, .040)], [sup(78, .365, .016), sup(66, .335, .026), sup(54, .315, .032), sup(42, .318, .034)], [sup(66, .285, .012), sup(60, .268, .018), sup(54, .264, .022), sup(48, .272, .024)]]
def asa(t): t.cor(CREM, luz=.70); t.cor(LAR, t.y > .500 - .35 * (.33 - abs(t.x)), luz=t.luz * .4 + .46); t.cor(MAR, (t.y < .385 - .5 * abs(abs(t.x) - .225)) & (t.y < .300 + .9 * abs(abs(t.x) - .285)), luz=t.luz * .4 + .42); t.cor(MAR, (t.beira < .0045) & (t.r > .9) | (t.y < .275), luz=.10); return t.img
chapa(m, 'braco', [l[:2] for l in ASA], .022, asa, (1, 0, .2)); chapa(m, 'antebraco', [l[1:3] for l in ASA], .024, asa, (.8, 0, .6)); chapa(m, 'mao', [l[2:] for l in ASA], .024, asa, (.5, 0, .8)); can = [V(*p) + V(.006, .010, .006) for p in ASA[0]]
for o, a, b in (('braco', 0, 1), ('antebraco', 1, 2), ('mao', 2, 3)): vareta(m, o, can[a], can[b], .0150, ou, True, 5); bola(m, o, can[b], .0175, ou, True, 5)
# no e fitas de ponta em piramide
no_flor(m, 'quadril', (0, .232, -.292), .026, .022, liso(LAR, .16), (0, 0, -1), k=4)
m.tubo('fita', [(.018, .222, -.300, .013, .013), (.048, .175, -.350, .014, .014), (.085, .150, -.420, .012, .012), (.105, .150, -.455, .011, .011)], la, 5, (1, 0, 0), True, tampa=False); m.tubo('fita', [(.100, .150, -.440, .014, .014), (.150, .125, -.570, .064, .044)], lambda t: (t.cor(LAR, luz=t.luz * .5 + .34), t.cor(MAR, t.v > .97, luz=.5), t.img)[-1], 4, (0, 1, 0), True)
# perninhas
m.tubo('coxa', [(.130, .175, .01, .040, .042), (.132, .095, .01, .030, .032)], ou, 7, par=True); m.tubo('canela', [(.132, .120, .01, .027, .029), (.134, .045, .01, .026, .030)], ou, 7, par=True, tampa=False)
m.tubo('pe', [(.134, .030, -.040, .024, .022), (.136, .038, .010, .040, .034), (.137, .028, .045, .042, .024)], ou, 7, (0, 1, 0), True)
for d in (-1, 0, 1): m.tubo('pe', [(.137 + d * .026, .028, .030, .020, .024), (.139 + d * .040, .026, .078 - abs(d) * .010, .021, .023), (.140 + d * .044, .020, .104 - abs(d) * .012, .010, .012)], ou, 6, (0, 1, 0), True)
QUIETA = ((-.040, -.075, .175), (-.085, -.060, .080))
topo = lambda a, b=None: {'topete1': (a, 0, 0), 'topete2': (a if b is None else b, 0, 0)}
def barrigada(Z, pn):                                                      # sem prancha: agacha, pula girando a barriga para a frente e quica no alvo
    b = lambda c, f: dois(m, c, f)
    arma = {**pes((.02, 0, .0, 0), (.02, 0, .0, 0)), 'baixa': .75, 'quadril': (10, 0, 0), **b((.75, -.35, -.55), (.4, -.5, -.4)), **topo(-14)}
    voa = {**par('coxa', -26), **par('canela', 34), **par('pe', 10), 'leva': .16, 'salto': .22, 'quadril': (-22, 0, 0), **b((.95, .25, -.10), (.85, .40, .1)), **topo(26), **par('fita', 24)}
    bate = {**par('coxa', -34), **par('canela', 10), **par('pe', -6), 'leva': .34, 'salto': .10, 'quadril': (-14, 0, 0), **b((.95, .30, -.20), (.85, .50, 0)), **topo(-24), **par('fita', -20)}
    quica = {**par('coxa', -20), **par('canela', 24), 'leva': .20, 'salto': .13, 'quadril': (6, 0, 0), **b((.9, .1, .1), (.6, .3, .5)), **topo(12)}
    cai = {**pes((.04, 0, .05, 0), (.04, 0, .05, 0)), 'baixa': .80, 'leva': .10, 'quadril': (8, 0, 0), **b((.8, -.4, .2), (.4, -.3, .7)), **topo(-16)}
    peito = {**pes(), 'baixa': .0, 'leva': .03, 'quadril': (-10, 0, 0), **b((.80, -.55, -.10), (-.55, -.45, .70)), **topo(6)}
    return cena((0, Z), (.16, arma), (.24, {**arma, 'baixa': .85}), (.35, voa, 'bate'), (.44, bate, 'cai'), (.51, {**bate, 'leva': .30}), (.60, quica), (.69, cai, 'cai'), (.82, peito), (.90, peito), (1, Z))
def ginga(Z, pn):                                                          # sem prancha: bamboleia de um pe para o outro, topete e pontas atrasam
    def f(t):
        s, c = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t); return {**dois(m, (.80, -.52, -.05), (.10, -.55, .75)), **pn.rola(pes(passada(t, 1.5, .85, .58, 14), passada(t + .5, 1.5, .85, .58, 14))), 'baixa': .12 + .12 * np.cos(4 * np.pi * t), 'pos': (.016 * s, 0, 0), 'quadril': (3, -9 * np.cos(2 * np.pi * t), 8 * s), **topo(6 * np.cos(4 * np.pi * (t - .15)), 9 * np.cos(4 * np.pi * (t - .25))), **par('fita', 7 * np.cos(4 * np.pi * (t - .2)))}
    return f
anima_bipede(m, QUIETA, 'chute', 'costas', passo=20, cenas=dict(ataque=barrigada, andar=ginga), tempos=dict(ataque=1.5, andar=.75), extra=dict(queda=lambda f: par('fita', 60 * min(1, f / .3))))
if __name__ == '__main__': salva(m, __file__)
