"""104 Noctiluna jovem: gata esguia de peito fundo e pernas longas, luas de prata, membrana de varetas no flanco e cauda em gancho."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from noctiluna import *
from cenas import *
from pele import Pele, regua

m = Mascote('NoctilunaJovem', (1024, 1024), 6000)
quadrupede(m, (0, .520, -.170), (0, .525, .040), (0, .640, .245), (.052, .490, .185), (.062, .290, .165), (.066, .062, .205), (.054, .490, -.215), (.074, .275, -.290), (.080, .058, -.320)); m.osso('orelha', 'cabeca', (.050, .790, .245), True); m.osso('asa', 'tronco', (.070, .580, .120), True)
p = Pele(m, 2700, .0105, .035); H = (0, 1, 0)
# dorso em onda: anca alta, cintura de galgo, peito fundo, pescoco longo
p.gomo('corpo', [(0, .550, -.305, .036, .042), (0, .555, -.235, .072, .082), (0, .560, -.140, .060, .066), (0, .555, -.040, .050, .052), (0, .535, .060, .062, .076), (0, .515, .150, .074, .108), (0, .560, .205, .052, .070), (0, .630, .235, .036, .040), (0, .690, .250, .034, .036)], [('quadril', 0), ('tronco', 3), ('cabeca', 7)], frente=H)
Lc, volta = regua(1.12, (0, .700, .250), (0, .712, .258))
p.gomo('cabeca', Lc((0, .735, .200, .054, .054), (0, .742, .252, .076, .072), (0, .722, .300, .064, .058), (0, .692, .340, .034, .034), (0, .682, .362, .020, .021)), 'cabeca', .02, frente=H, quad=2.3); p.gomo('bochecha', Lc((.040, .690, .285, .030), (.070, .700, .240, .018)), 'cabeca', .025); p.gomo('cenho', Lc((.014, .744, .326, .010), (.040, .758, .306, .013), (.070, .772, .270, .010)), 'cabeca', .015); p.gomo('orbita', Lc((.028, .712, .344, .012), (.066, .728, .310, .013)), 'cabeca', .012, cava=True); p.gomo('queixo', Lc((0, .664, .300, .024, .016), (0, .660, .335, .014, .012)), 'cabeca', .015, frente=H)
p.gomo('orelha', Lc((.046, .775, .236, .036, .022), (.060, .850, .228, .040, .022), (.078, .925, .216, .024, .016), (.094, .990, .205, .009, .009)), 'orelha', .016, frente=(.35, 0, 1), quad=1.9); p.gomo('miolo', Lc((.056, .800, .256, .020, .015), (.068, .855, .248, .025, .015), (.082, .920, .230, .011, .011)), 'orelha', .006, frente=(.35, 0, 1), cava=True)
p.gomo('ombro', [(.040, .570, .165, .040, .070), (.056, .480, .182, .038, .060), (.061, .370, .172, .027, .034), (.062, .290, .165, .025, .029)], 'braco', .035); p.gomo('punho', [(.062, .290, .165, .025, .029), (.065, .190, .184, .021, .024), (.066, .095, .200, .020, .022), (.066, .062, .204, .026, .028)], 'antebraco', .012); patinhas(m, p, 'mao', .068, .216, .92)
p.gomo('coxa', [(.040, .575, -.215, .044, .078), (.064, .480, -.215, .048, .086), (.074, .370, -.244, .033, .050), (.074, .285, -.288, .024, .029)], 'coxa', .035); p.gomo('canela', [(.074, .285, -.288, .024, .030), (.078, .190, -.322, .021, .026), (.080, .100, -.328, .020, .023), (.080, .062, -.322, .026, .028)], 'canela', .012); patinhas(m, p, 'pe', .082, -.306, .92)
def couro(t):
    a, y, z = volta(t); cab = t.eh('cabeca', 'bochecha', 'cenho', 'orbita', 'queixo'); t.cor(NEGRO, luz=t.luz + .02); t.cor(BR, t.eh('dedo'), luz=t.luz * .5 + .46); k = .55; rosto(t, a / k, (y - .712) / k + .632, cab & (z > .275) & (t.n[..., 2] > .0), 0., (.088, .064, .044), bravo=.30)
    o = t.eh('orelha', 'miolo'); t.cor(PRATA, o, luz=t.luz * .6 + .36); t.cor(NEGRO, o & (t.n[..., 2] > -.1) & poli(a, y, [(.020, .775), (.046, .862), (.086, .962), (.100, .850), (.076, .770)]), luz=t.luz); return t.img
F = lambda P, f=.004: p.pousa(P, f)
K = F([(0, .560, .285), (.036, .515, .275), (.058, .475, .250), (.034, .425, .230), (0, .385, .200)], .010); molde(m, 'tronco', [[K[0]] * 4, [V(0, .515, F([(0, .515, .28)], .022)[0][2]), K[1] + V(0, 0, .003), K[1] - V(0, 0, .03), V(0, .515, .19)], [V(0, .475, F([(0, .475, .26)], .026)[0][2]), K[2] * V(.55, 1, 1) + V(0, 0, .014), K[2], V(0, .475, .17)], [V(0, .425, F([(0, .425, .24)], .020)[0][2]), K[3] + V(0, 0, .002), K[3] - V(0, 0, .02), V(0, .425, .16)], [K[4]] * 4], lambda t: t.cor(BR, luz=t.luz * .4 + .50 - .10 * (abs(t.x) > .026)).img); friso(m, 'tronco', [q + V(0, 0, .003) for q in K], .0105, ou, True, 5); [nozinho(m, 'tronco', q, .024, (0, -.1, 1)) for q in (K[0] + V(0, .004, .006), K[4])]
p.faz(couro, [(Lc((0, .705, .320))[0][:3], .11, 3.2), ((.068, .03, .26), .05, 1.6), ((.082, .03, -.26), .05, 1.5)])
# luas de prata: colar grande em pe, ombreiras
crescente(m, 'tronco', (0, .640, .225), .092, .030, pt, (1, 0, 0), (0, -.55, .83), 262, n=13, achata=.7); crescente(m, 'tronco', (.092, .622, .150), .064, .021, pt, (0, .25, 1), (.75, -.65, 0), 200, True, achata=.7)
# membrana do flanco: vareta do ombro a anca, pano aberto para fora em gomos
A, B, C, D, E = V(.080, .600, .125), V(.112, .572, -.040), V(.092, .610, -.235), V(.215, .300, -.330), V(.176, .462, .070); G_ = V(.186, .462, -.120)
chapa(m, 'asa', [[A, (A + B) / 2, B, (B + C) / 2, C], [V(.128, .545, .100), V(.142, .545, .020), V(.150, .530, -.085), V(.154, .495, -.190), V(.146, .480, -.285)], [E, V(.170, .500, -.030), G_, V(.190, .440, -.225), D]], .010, pano, (1, .2, 0), True, 1.3)
for P in ([A, B, C], [C, V(.158, .470, -.290), D], [A, V(.136, .540, .100), E], [B, V(.157, .528, -.088), G_]): friso(m, 'asa', P, .0105, ou, True, 6)
[bola(m, 'asa', q, .0175, ou, True, 7) for q in (B, D, E, G_)]; aro(m, 'asa', C, .022, .022, .008, ou, 8, (1, .2, 0), True); nozinho(m, 'asa', A, .028, (1, .2, .3), True)
chapa(m, 'braco', [[(.050, .540, .262), (.092, .545, .200)], [(.092, .450, .300), (.136, .462, .205)], [(.122, .372, .300), (.150, .392, .190)]], .010, pano, (.8, 0, .6), True, 1.2); friso(m, 'braco', [(.048, .545, .264), (.094, .450, .304), (.126, .366, .302)], .0095, ou, True, 5); bola(m, 'braco', (.126, .364, .302), .0165, ou, True, 7)
crescente(m, 'antebraco', (.064, .312, .168), .038, .019, pt, (1, 0, 0), (0, -.35, .94), 270, True); braceleta(m, 'antebraco', (.066, .128, .196), (.066, .088, .202), .033, .037, .011, pt, True, 9); braceleta(m, 'canela', (.079, .128, -.327), (.080, .088, -.327), .033, .037, .011, pt, True, 9)
# cauda grossa em gancho de lua
C_ = [(0, .565, -.285, .032), (.028, .505, -.400, .030), (.082, .525, -.500, .029), (.124, .625, -.540, .028), (.130, .735, -.525, .029), (.112, .835, -.490, .036), (.074, .930, -.445, .047), (.015, 1.000, -.410, .046), (-.065, 1.025, -.390, .032), (-.140, .990, -.385, 0)]; rabo_lua(m, C_, ((0, 2), (2, 5), (5, 9)))
m.osso('fita1', 'cauda3', (.112, .835, -.490)); [bola(m, 'fita1', (.112, .852 - .028 * i, -.486 - .004 * i), .041 - .003 * i, mg, n=8) for i in range(3)]; pingente(m, 'fita1', (.090, .792, -.470), .155, .040, PRATA, PRATA, -.034); pingente(m, 'fita1', (.134, .792, -.492), .172, .040, NEGRO, NEGRO, .034)
rabo = lambda a, b=None, y=0: {'cauda1': (a, y, 0), 'cauda2': (a if b is None else b, y, 0), 'cauda3': (a if b is None else b, y, 0)}; orel = lambda x, z=0: par('orelha', x, 0, z)
def lua_cheia(Z, pn, P):                                                   # recua baixa, salta em arco com as membranas abertas, corta com as duas patas e desliza virando
    arma = {**P((.05, 0, .40, 0), (.05, 0, .52, 0), (.05, 0, .10, 0)), 'pos': (0, 0, -.16 * pn.L), 'baixa': .30, 'quadril': (12, 0, 0), 'tronco': (5, 0, 0), 'cabeca': (-14, 0, 0), **rabo(12, 6), **orel(-24)}; fundo = {**arma, 'pos': (0, 0, -.24 * pn.L), 'baixa': .38, 'cabeca': (-18, 0, 0)}
    sobe = {'leva': .06, 'salto': .30 * pn.H, 'quadril': (-30, 0, 0), 'tronco': (-8, 0, 0), 'cabeca': (22, 0, 0), 'braco_D': (-70, 0, -4), 'braco_E': (-60, 0, 4), **par('antebraco', 40), **par('mao', 10), **par('coxa', 54), **par('canela', 4), **par('pe', 28), **rabo(-14, -10), **orel(-30), **par('asa', 0, 0, 34)}
    desce = {'leva': .24, 'salto': .24 * pn.H, 'quadril': (16, 0, 0), 'tronco': (8, 0, 0), 'cabeca': (-10, 0, 0), 'braco_D': (-96, 0, -4), 'braco_E': (-84, 0, 4), **par('antebraco', -4), **par('mao', -26), **par('coxa', 24), **par('canela', 26), **par('pe', 16), **rabo(26, 12), **orel(-30), **par('asa', 0, 0, 46)}
    corta = {**P((.06, 0, .60, 0), (.05, 0, .44, 0), (.06, 0, .04, 0), (.06, 0, -.16, 10)), 'baixa': .40, 'leva': .20, 'quadril': (8, -10, 0), 'tronco': (8, -12, 0), 'cabeca': (-8, 18, 0), **rabo(10, 4, -18), **orel(-14)}
    return cena((0, Z), (.17, arma), (.28, fundo), (.38, sobe, 'bate'), (.47, desce, 'cai'), (.55, corta, 'cai'), (.64, {**corta, 'baixa': .34, 'tronco': (6, 6, 0), 'cabeca': (-6, -8, 0)}), (.85, {**P((0, 0, .06, 0), (0, .10, .1, 6)), 'baixa': .10, 'leva': .04}), (1, Z))
desfile = marcha4(1.0, (.36, .24), .64, 2, 30, 46, -.02, (.25, .75, .5, 0), (.05, .02), (0, 0), (5, 7), (5, 5), (1, 2), lambda u: {'cauda1': (2, 8 * np.sin(u()), 0), 'cauda2': (0, 9 * np.sin(u(-.12)), 0), 'cauda3': (0, 10 * np.sin(u(-.24)), 0), **orel(-2 + 2 * np.cos(2 * u(-.2))), **par('asa', 0, 0, 5 + 4 * np.cos(2 * u(-.12)))})
anima_quadrupede(m, 26, nuca=.7, cenas=dict(ataque=lua_cheia, andar=desfile), tempos=dict(ataque=1.5, andar=1.05), mexe={'asa': (0, 0, 3), 'fita1': (5, 0, 4)})
if __name__ == '__main__': salva(m, __file__)
