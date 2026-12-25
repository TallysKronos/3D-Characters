"""098 Gambalhote: gamba crianca corcunda e barriguda, gola de penas, barriga de pipa, joelhos de no e cruzeta na ponta da cauda."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from gamba import *
from cenas import *
from pele import Pele

m = Mascote('Gambalhote', (1024, 1024), 6000)
bipede(m, (0, .260, -.020), (0, .330, -.020), (0, .560, .020), (.095, .490, .0), (.205, .425, .010), (.310, .455, .035), (.085, .245, .0), (.180, .150, .035), (.200, .050, .005))
m.osso('orelha', 'cabeca', (.095, .720, -.01), True); m.osso('gola', 'tronco', (.045, .555, -.02), True); p = Pele(m, 2300, .0105, .035)
# corpo de pera, corcunda, com a barriga na frente
p.gomo('corpo', [(0, .185, .0, .092, .080), (0, .240, -.018, .154, .136), (0, .305, -.030, .150, .138), (0, .395, -.050, .118, .118), (0, .475, -.050, .092, .096), (0, .540, -.015, .066, .068), (0, .600, .025, .056, .056)], [('quadril', 0), ('tronco', 2), ('cabeca', 5)])
rosto, L = cabeca_gamba(m, p, 1.02, (0, .590, 0), (0, .560, .050))
p.gomo('braco', [(.070, .505, -.020, .046, .050), (.135, .465, .0, .034, .036), (.205, .425, .010, .023, .024)], 'braco'); p.gomo('punho', [(.205, .425, .010, .023, .024), (.258, .441, .023, .032, .030), (.308, .455, .034, .020, .019)], 'antebraco', .015); p.gomo('mao', [(.318, .457, .036, .024, .022), (.352, .467, .045, .036, .021)], 'mao', .015, frente=(0, 1, 0))
p.gomo('coxa', [(.070, .285, -.012, .090, .112), (.130, .225, .012, .080, .094), (.178, .155, .034, .044, .048)], 'coxa', .04); p.gomo('canela', [(.180, .155, .035, .036, .038), (.190, .100, .018, .024, .026), (.200, .050, .0, .030, .034)], 'canela', .015); p.gomo('pe', [(.200, .032, -.045, .028, .026), (.206, .042, .010, .042, .038), (.212, .030, .056, .052, .026)], 'pe', .015, frente=(0, 1, 0))
for d in (-1, 0, 1): p.gomo('dedo', [(.212 + d * .034, .026, .056, .018, .020), (.216 + d * .044, .023, .104 - abs(d) * .012, .019, .021)], 'pe', .006)
def couro(t):
    a, y = abs(t.x), t.y; t.cor(GRAF, luz=t.luz); t.cor(CINZA, t.eh('coxa', 'braco', 'punho') | (t.eh('corpo') & (a > .085) & (y < .37)), luz=t.luz); f = t.eh('corpo', 'coxa') & (t.n[..., 2] > .12) & (t.z > 0)
    t.cor(BR, f & (y > .165) & (a < np.interp(y, [.15, .27, .42, .55], [.01, .112, .072, .044])), luz=t.luz * .55 + .40); t.cor(GRAF, f & (a < .10) & (abs(a - .34 * (y - .10)) < .0022) & (y > .33), luz=.45)
    t.cor(TINTA, f & poli(a, y, [(-.01, .330), (.0, .330), (.104, .262), (.096, .254), (-.01, .256)]), luz=.2); t.cor(ROSA, f & poli(a, y, [(-.01, .312), (.0, .312), (.066, .268), (-.01, .266)]), luz=.12); t.cor(ROSA, f & poli(a, y, [(-.01, .290), (.0, .290), (.036, .268), (-.01, .268)]), luz=.45); t.cor(BR, f & poli(a, y, [(-.01, .262), (.112, .258), (.004, .150), (-.01, .150)]), luz=t.luz * .4 + .52 - .14 * (a > .045)); rosto(t); return t.img
F = lambda P, f=.004: p.pousa(P, f)
for P in ([(.066, .535, .080), (.030, .480, .080), (0, .432, .090)], [(0, .432, .090), (.040, .385, .100), (.082, .330, .110), (.114, .264, .120), (.060, .200, .130), (0, .160, .10)]): friso(m, 'tronco' if P[0][0] else 'quadril', F(P), .0125, md, True, 5)
no_flor(m, 'tronco', F([(0, .432, .09)], .010)[0], .025, .021, rs, k=5); q = F([(.114, .264, .12)], .008)[0]; bola(m, 'quadril', q, .018, md, True, 6)
p.faz(couro, [(L((0, .690, .090))[0][:3], .13, 3.), ((.21, .03, .07), .07, 1.8)])
# gola de penas: teal por cima e atras, coral a frente
def pena(c):
    def f(t): t.cor(c, luz=t.luz * .7 + .16 - .12 * t.r + .10 * (t.c < .5)); return t.img
    return f
for c, a, b, e, w in ((ROSA, (.020, .590, .070), (.095, .555, .110), (.200, .430, .125), .062), (ROSA, (.040, .600, .030), (.150, .550, .050), (.262, .420, .045), .066), (TEAL, (.040, .610, .0), (.160, .585, -.040), (.300, .470, -.060), .070), (TEAL, (.030, .605, -.040), (.120, .570, -.125), (.215, .420, -.185), .070), (GRAF, (.010, .600, -.050), (.050, .520, -.165), (.085, .360, -.230), .066)): lamina(m, 'gola', [(*a, w * .7), (*b, w), (*((V(*b) + V(*e)) / 2 + V(.012, .02, 0)), w * .72), (*e, .002)], .014, pena(c), (.4, .6, .4 if c is ROSA else -.7), .022, True)
# nos nas juntas, vareta na canela, aneis de ouro e dedos
no_flor(m, 'antebraco', (.206, .424, .028), .021, .0175, rs, (0, 0, 1), True, 5); [braceleta(m, 'antebraco', (.286 + d, .449 + d * .27, .029), (.297 + d, .452 + d * .27, .032), .0275, .0275, .009, md, True, 8) for d in (0, .016)]; mao_aberta(m, (.346, .465, .043), (.90, .25, .22), (.25, -.90, 0), 1.22)
no_flor(m, 'canela', (.182, .152, .072), .023, .0195, rs, (.3, 0, 1), True, 5); friso(m, 'canela', [(.184, .142, .066), (.203, .062, .040)], .0165, md, True, 6)
garras(m, 'pe', [((.216 + d * .044, .026, .108 - abs(d) * .012), (.219 + d * .050, .003, .158 - abs(d) * .016)) for d in (-1, 0, 1)], .0150, br)
# cauda que sobe por tras e segura a cruzeta
rabiola(m, 'cauda', 'quadril', [(0, .235, -.110, .056), (-.090, .200, -.215, .052), (-.215, .265, -.250, .046), (-.285, .420, -.240, .041), (-.295, .600, -.215, .038), (-.262, .765, -.175, .036), (-.175, .895, -.125, .033), (-.070, .950, -.060, .031), (.0, .935, -.010, .028)], aneis(5), (0, 2, 5), 9, 1.)
m.osso('cruz', 'cauda3', (0, .905, 0)); cruzeta(m, 'cruz', (0, .905, 0), .130); bandeirolas(m, 'fita1', 'cauda2', (-.280, .690, -.190), 1.45); fios(m, [('fio', 'cruz', (.060, .905, .0), 'antebraco', (.300, .462, .032))])
SOLTA = ((.86, -.48, .10), (.90, .30, .28)); b = lambda c, f: dois(m, c, f); gol = lambda a: par('gola', a, 0, 0); orel = lambda x, z=0: par('orelha', x, 0, z); rab = lambda a, c=0: {'cauda1': (a, 0, 0), 'cauda2': (a * .5, 0, 0), 'cruz': (c, 0, 0)}
def blefe(Z, pn):                                                          # concept: abre os bracos para parecer maior e estoca com o focinho de fosforo
    ameaca = {**pes((.06, 0, .10, 0), (.06, 0, -.10, 0)), 'baixa': .0, 'quadril': (-8, 0, 0), 'tronco': (-14, 0, 0), 'cabeca': (-14, 0, 0), **b((.78, .50, .0), (.60, .80, .20)), **gol(-26), **orel(8, 8), **rab(-6)}
    fundo = {**pes((.08, 0, .30, 0), (.10, 0, -.34, 14)), 'baixa': .42, 'leva': -.06, 'quadril': (2, -14, 0), 'tronco': (2, -16, 0), 'cabeca': (-2, 26, 0), **b((.72, -.30, -.60), (.60, .20, -.70)), **gol(12), **orel(-10), **rab(10)}
    crava = {**pes((.08, 0, .90, 0), (.12, 0, -.86, 38)), 'baixa': .52, 'leva': .20, 'quadril': (20, 6, 0), 'tronco': (26, 8, 0), 'cabeca': (-40, -12, 0), **b((.75, .10, -.66), (.55, .20, -.80)), **gol(-34), **orel(-24), **rab(-18, 14)}
    cutuca = {**crava, 'leva': .13, 'cabeca': (-28, -10, 0), 'baixa': .48}
    return cena((0, Z), (.14, ameaca), (.24, ameaca), (.36, fundo), (.45, crava, 'bate'), (.53, cutuca), (.60, crava, 'bate'), (.68, {**crava, 'baixa': .50}), (.88, {**Z, **pes((.02, 0, .16, 0), (.02, .06, -.05, 6)), 'baixa': .16, 'leva': .03}), (1, Z))
marioneta = marcha(m, .84, .46, .58, 12, 34, 40, .05, (.10, .06), 4, (8, 12), (7, 7), -4, 3, lambda c: {'E': ((.84, -.46 + .22 * c, .25 * c), (.62, .62 + .30 * c, .40)), 'D': ((.84, -.46 - .22 * c, -.25 * c), (.62, .62 - .30 * c, .40))}, lambda c, s, t: {**gol(6 + 6 * np.cos(4 * np.pi * (t - .1))), **orel(4 * np.cos(4 * np.pi * (t - .2))), 'cauda1': (4 * np.cos(4 * np.pi * (t - .1)), 6 * s, 0), 'cruz': (0, 0, 9 * s)})
anima_bipede(m, SOLTA, 'garra', 'costas', passo=24, cenas=dict(ataque=blefe, andar=marioneta), tempos=dict(ataque=1.7, andar=.9), mexe={'gola': (3, 0, 3), 'fita1': (4, 0, 4)})
if __name__ == '__main__': salva(m, __file__)
