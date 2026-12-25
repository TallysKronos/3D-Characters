"""149 Nebripasso: cabritinho de nevoa, mascara e chifres creme, cupula vazada nas costas e rabiola dupla azul."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from feras import *
from cenas import *

GRAF, CREM, AZUL, TINTA = rampa('1e2028', '2e3038', '444650', '666874'), rampa('a4958c', 'd2c6bc', 'f7ede2', 'fffaf4'), rampa('34466c', '5870a4', '8ca4d0', 'c4d2ea'), rampa('0c0c14'); IRIS = (rampa('18407c'), rampa('4c94e0')); gf, cr, az = liso(GRAF, .10), liso(CREM, .10), liso(AZUL, .10)
m = Mascote('Nebripasso', (1024, 1024), 6000)
quadrupede(m, (0, .455, -.150), (0, .465, .010), (0, .690, .165), (.056, .440, .130), (.076, .245, .150), (.078, .085, .158), (.056, .430, -.165), (.082, .255, -.225), (.084, .085, -.215)); m.osso('orelha', 'cabeca', (.052, .812, .150), True); m.osso('crina', 'cabeca', (.040, .840, .120), True)
p = Pele(m, 3400, .0088, .028); H = (0, 1, 0)
p.gomo('corpo', [(0, .455, -.235, .050, .060), (0, .465, -.175, .080, .090), (0, .455, -.080, .074, .080), (0, .450, .020, .078, .084), (0, .455, .110, .084, .096), (0, .470, .170, .066, .078)], [('quadril', 0), ('tronco', 2)], frente=H)
p.gomo('pescoco', [(0, .480, .145, .062, .078), (0, .560, .160, .046, .062), (0, .640, .165, .038, .052), (0, .730, .170, .040, .050)], [('tronco', 0), ('cabeca', 2)], .03)
p.gomo('cabeca', [(0, .800, .150, .056, .056), (0, .778, .212, .066, .064), (0, .738, .278, .048, .048), (0, .706, .332, .031, .033), (0, .694, .358, .024, .024)], 'cabeca', .022, frente=H, quad=2.3); p.gomo('maca', [(.030, .738, .222, .038), (.042, .756, .190, .030)], 'cabeca', .02); p.gomo('orbita', [(.064, .768, .262, .013)], 'cabeca', .016, cava=True)
p.gomo('ombro', [(.040, .470, .125, .046, .070), (.066, .380, .140, .042, .052), (.074, .295, .148, .030, .035), (.076, .245, .150, .031, .034)], 'braco', .03); p.gomo('punho', [(.076, .245, .150, .031, .034), (.077, .170, .150, .023, .026), (.078, .105, .156, .027, .030)], 'antebraco', .01)
p.gomo('coxa', [(.040, .460, -.160, .048, .080), (.068, .375, -.160, .044, .070), (.080, .300, -.200, .031, .040), (.082, .255, -.226, .029, .034)], 'coxa', .032); p.gomo('canela', [(.082, .255, -.226, .029, .034), (.083, .175, -.238, .023, .026), (.084, .105, -.222, .027, .030)], 'canela', .01)
for o, x, z in (('mao', .079, .172), ('pe', .085, -.200)):
    for d in (-1, 1): p.gomo('casco', [(x + d * .012, .086, z - .016, .022, .026), (x + d * .017, .050, z + .004, .025, .036), (x + d * .020, .016, z + .018, .026, .044)], o, .004, quad=2.6)
# cupula vazada: espinha grossa e costelas que descem ate o dorso, com janelas entre elas
p.gomo('arco', [(0, .560, .100, .050, .040), (0, .660, .050, .044, .030), (0, .722, -.020, .048, .024), (0, .728, -.100, .048, .024), (0, .670, -.180, .042, .026), (0, .575, -.215, .036, .030), (0, .500, -.225, .036, .036)], 'tronco', .02, frente=(0, .6, 1))
for a, b, c, r in (((.030, .640, .062), (.074, .590, .076), (.072, .500, .090), .024), ((.036, .718, -.062), (.096, .630, -.056), (.076, .505, -.050), .019), ((.030, .640, -.195), (.066, .575, -.200), (.066, .505, -.195), .021)): p.gomo('costela', [(*a, r * 1.2), (*b, r), (*c, r * 1.4)], 'tronco', .018)
def couro(t):
    a, y, z = abs(t.x), t.y, t.z; lz = t.luz; t.cor(GRAF, luz=lz + .02); c = t.eh('corpo'); k = t.eh('cabeca', 'maca', 'orbita')
    t.cor(CREM, t.eh('arco', 'costela'), luz=lz * .6 + .34); t.cor(CREM, c & (y > .505 - .16 * np.exp(-((z - .055) / .030) ** 2) + .02 * np.sin(z * 30)), luz=lz * .6 + .34); t.cor(CREM, t.eh('corpo', 'pescoco', 'ombro') & (z > .10) & (a > .030 * (y - .43) / .1) & (y > .400 + 1.05 * a) & (y < .60), luz=lz * .6 + .34); t.cor(CREM, t.eh('pescoco') & (z < .165) & (y < .74), luz=lz * .6 + .30)
    t.cor(CREM, t.eh('punho') & (z > .13) & (y > .105) & (y < .215 - 2.6 * abs(a - .077)), luz=lz * .5 + .42); t.cor(CREM, t.eh('canela') & (y > .105) & (y < .200 - 2.6 * abs(a - .083)), luz=lz * .5 + .42); t.cor(CREM, t.eh('punho', 'canela') & (y < .118) & (y > .095), luz=lz * .5 + .40); t.cor(GRAF, t.eh('casco'), luz=lz * .8 - .02)
    t.cor(CREM, k & (t.n[..., 1] + t.n[..., 2] > .55) & (a < np.interp(y, [.68, .72, .77, .82, .87], [.012, .018, .030, .046, .056])), luz=lz * .55 + .40); olho_pele(t, a, y, z, (.0610, .768, .254), (.84, .10, .54), .0300, .0310, IRIS, k, bravo=.20, palpebra=.88, cilio=.8, tam=.80, pupila=.36, alta=1.5, fino=.0032)
    t.cor(TINTA, k & (((a - .012) / .005) ** 2 + ((y - .703) / .005) ** 2 < 1) & (z > .350), luz=0.); t.cor(TINTA, k & (z > .300) & (abs(y - .684 - .10 * (.36 - z)) < .0028) & (a > .006), luz=0.); return t.img
p.faz(couro, [((0, .75, .26), .12, 3.0)])
def chifre(pts, r, o='cabeca', cor=CREM): n = len(pts); m.tubo(o, [(*q, r * w, r * w * .8) for q, w in zip(pts, np.interp(np.linspace(0, 1, n), [0, .4, 1], [1, .85, 0]))], lambda t: (t.cor(cor, luz=t.luz * .55 + .36), t.cor(AZUL, (t.n[..., 1] < -.35), luz=t.luz * .5 + .25), t.img)[-1], 7, (1, 0, .2), True, tampa=False)
chifre([(.030, .825, .215), (.082, .872, .205), (.126, .935, .150), (.128, .985, .060), (.092, 1.010, -.030)], .046); chifre([(.022, .815, .262), (.036, .856, .292), (.030, .905, .292)], .021); chifre([(.046, .838, .170), (.112, .876, .140), (.166, .900, .075), (.180, .935, .020)], .031)
for a, b, c, w, cor in (((.044, .850, .110), (.095, .925, -.010), (.120, .925, -.130), .034, CREM), ((.046, .820, .100), (.120, .870, .010), (.150, .850, -.110), .032, AZUL), ((.040, .790, .100), (.095, .800, .030), (.090, .735, -.050), .032, AZUL)): lamina(m, 'crina', [(*a, w * .7), (*b, w), (*c, .002)], .014, liso(cor, .10), (.8, .5, .2), .012, True)
lamina(m, 'orelha', [(.048, .806, .165, .016), (.108, .836, .150, .032), (.172, .838, .118, .002)], .014, gf, (.1, .3, 1), -.010, True)
fx = lambda t: (t.cor(AZUL, luz=t.luz * .5 + .40), t.cor(AZUL, t.n[..., 1] < -.1, luz=.34), t.img)[-1]
rabiola(m, 'cauda', 'quadril', [(.012, .500, -.225, .022), (.034, .540, -.325, .032), (.064, .520, -.430, .040), (.092, .450, -.515, .038), (.120, .440, -.610, .028), (.140, .425, -.700, .004)], fx, (0, 2), 6, .30, (1, 0, 0)); rabiola(m, 'fita', 'quadril', [(-.012, .490, -.225, .022), (-.040, .500, -.320, .032), (-.080, .415, -.410, .040), (-.112, .345, -.500, .038), (-.146, .340, -.590, .028), (-.176, .300, -.670, .004)], fx, (0, 2), 6, .30, (1, 0, 0))
proporcao(m, dict(cabeca=1.10, braco=(1.12, 1, 1.12), coxa=(1.10, 1, 1.10), antebraco=(1.16, 1, 1.12), canela=(1.16, 1, 1.12)))
rab = lambda a, y=0: {o + str(i): (a, y * s, 0) for o, s in (('cauda', 1), ('fita', -1)) for i in (1, 2)}; orel = lambda x, z=0: {**par('orelha', x, 0, z), **par('crina', x * .5)}
def marrada(Z, pn, P):                                                     # passos curtos para tras, raspa o casco, investe de cabeca baixa e ergue os chifres
    recua = {**P((0, .16, -.10, 10), (0, 0, .10, 0), (0, 0, .06, 0)), 'pos': (0, 0, -.06), 'baixa': .12, 'tronco': (4, 0, 0), 'cabeca': (18, 0, 0), **orel(-10), **rab(8)}; raspa = {**P((0, .04, .34, 14), (0, 0, .16, 0), (0, 0, .14, 0)), 'pos': (0, 0, -.10), 'baixa': .20, 'quadril': (3, 0, 0), 'tronco': (8, 0, 0), 'cabeca': (34, 0, 0), **orel(-22), **rab(14)}
    fundo = {**P((0, 0, .14, 0), (0, 0, .20, 0), (0, 0, .20, 0)), 'pos': (0, 0, -.13), 'baixa': .32, 'quadril': (4, 0, 0), 'tronco': (8, 0, 0), 'cabeca': (40, 0, 0), **orel(-28), **rab(20)}
    corre = {**P((0, .30, .56, 10), (0, .20, .40, 10), (0, 0, -.52, 36)), 'baixa': .10, 'leva': .18, 'quadril': (4, 0, 0), 'tronco': (8, 0, 0), 'cabeca': (44, 0, 0), **orel(-34), **rab(-20)}; bate = {**P((.02, 0, .48, 0), (.02, 0, .30, 0), (0, 0, -.44, 28)), 'baixa': .24, 'leva': .28, 'quadril': (4, 0, 0), 'tronco': (10, 0, 0), 'cabeca': (30, 0, 0), **orel(-20), **rab(-26)}
    ergue = {**P((.02, 0, .40, 0), (.02, 0, .26, 0), (0, 0, -.30, 14)), 'baixa': .14, 'leva': .28, 'quadril': (-8, 0, 0), 'tronco': (-8, 0, 0), 'cabeca': (-26, 0, 8), **orel(12), **rab(4)}
    return cena((0, Z), (.12, recua), (.22, raspa), (.32, fundo), (.44, corre, 'cai'), (.50, bate, 'bate'), (.60, ergue, 'bate'), (.68, ergue), (.86, {**P((0, .10, .14, 8), (0, 0, .04, 0)), 'baixa': .10, 'leva': .08}), (1, Z))
passinho = marcha4(.72, (.34, .28), .60, 0, 30, 44, -.01, (.25, .75, .5, 0), (.05, .025), (0, 1), (4, 6), (3, 4), (0, 4), lambda u: {**orel(-4 + 4 * np.cos(2 * u(-.2))), 'cauda1': (4 * np.cos(2 * u(-.1)), 8 * np.sin(u()), 0), 'cauda2': (6 * np.cos(2 * u(-.2)), 11 * np.sin(u(-.12)), 0), 'fita1': (4 * np.cos(2 * u(-.15)), 8 * np.sin(u(-.05)), 0), 'fita2': (6 * np.cos(2 * u(-.25)), 11 * np.sin(u(-.17)), 0)})
anima_quadrupede(m, 24, nuca=.9, cenas=dict(ataque=marrada, andar=passinho), tempos=dict(ataque=1.6, andar=.85), mexe={'crina': (3, 0, 2), 'fita1': (3, 5, 0), 'fita2': (4, 8, 0)})
if __name__ == '__main__': salva(m, __file__)
