"""101 Gambalhote jovem: gamba de quatro, comprida e seca, vela de pipa nas costas e cordas da cruzeta nas quatro patas."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from gamba import *
from cenas import *
from pele import Pele

m = Mascote('GambalhoteJovem', (1024, 1024), 7000)
quadrupede(m, (0, .430, -.200), (0, .440, .040), (0, .545, .200), (.105, .455, .120), (.170, .260, .110), (.185, .055, .240), (.095, .400, -.230), (.170, .240, -.200), (.190, .055, -.330))
m.osso('orelha', 'cabeca', (.080, .640, .235), True); m.osso('vela', 'tronco', (.030, .600, .020), True); p = Pele(m, 2300, .0105, .035)
# lombo arqueado e seco: peito fundo, cintura fina, anca de osso
p.gomo('corpo', [(0, .420, -.310, .046, .048), (0, .440, -.250, .080, .086), (0, .465, -.160, .062, .066), (0, .490, -.050, .056, .060), (0, .475, .060, .082, .104), (0, .455, .150, .092, .122), (0, .510, .220, .060, .078), (0, .555, .262, .048, .052)], [('quadril', 0), ('tronco', 3), ('cabeca', 6)], frente=(0, 1, 0))
rosto, L = cabeca_gamba(m, p, .86, (0, .640, -.050), (0, .565, .230), TEAL)
p.gomo('ombro', [(.070, .520, .115, .052, .066), (.112, .440, .124, .044, .056), (.146, .340, .114, .027, .031), (.170, .262, .110, .024, .026)], 'braco', .04); p.gomo('punho', [(.170, .262, .110, .024, .026), (.178, .185, .160, .031, .034), (.184, .085, .222, .019, .020), (.186, .055, .240, .024, .024)], 'antebraco', .015); p.gomo('mao', [(.187, .044, .246, .026, .024), (.190, .030, .296, .044, .024)], 'mao', .015, frente=(0, 1, 0))
p.gomo('coxa', [(.062, .465, -.240, .052, .080), (.108, .390, -.225, .056, .098), (.146, .300, -.200, .038, .056), (.170, .240, -.196, .026, .029)], 'coxa', .04); p.gomo('canela', [(.170, .240, -.196, .026, .030), (.180, .160, -.262, .026, .030), (.189, .070, -.326, .021, .023)], 'canela', .015); p.gomo('pe', [(.190, .030, -.385, .026, .024), (.191, .046, -.335, .036, .038), (.194, .028, -.285, .046, .024)], 'pe', .015, frente=(0, 1, 0))
for d in (-1, 0, 1): p.gomo('dedo', [(.194 + d * .030, .024, -.288, .017, .019), (.197 + d * .038, .022, -.244 - abs(d) * .010, .018, .020)], 'pe', .006)
def couro(t):
    t.cor(GRAF, luz=t.luz); t.cor(CINZA, t.eh('punho', 'canela') | (t.eh('coxa') & (t.s > .28) & (t.n[..., 0] > .1)) | (t.eh('ombro') & (t.s < .55) & (t.s > .3)), luz=t.luz); t.cor(CINZA, t.eh('corpo') & (abs(t.y - .440 - .02 * np.sin(t.z * 30)) < .022), luz=t.luz); t.cor(BR, t.eh('corpo') & (t.n[..., 1] < -.35) & (abs(t.x) < .05), luz=t.luz * .6 + .30); rosto(t); return t.img
p.faz(couro, [(L((0, .690, .090))[0][:3], .11, 3.), ((.19, .03, .29), .06, 1.6)])
# peito de pipa creme com boca vermelha, pendurado no peito
def pt_(t): a, y = abs(t.x), t.y; t.cor(BR, luz=t.luz * .4 + .52 - .12 * (a > .035)); t.cor(TINTA, (t.z > .19) & poli(a, y, [(-.01, .334), (.0, .334), (.038, .288), (-.01, .286)]), luz=.2); t.cor(ROSA, (t.z > .19) & poli(a, y, [(-.01, .322), (.0, .322), (.028, .292), (-.01, .290)]), luz=.40); return t.img
molde(m, 'tronco', [[(0, .505, .270)] * 5, [(0, .425, .312), (.052, .425, .285), (.098, .425, .225), (.060, .425, .150), (0, .425, .14)], [(0, .320, .300), (.036, .320, .276), (.066, .320, .232), (.040, .320, .165), (0, .320, .15)], [(0, .180, .245)] * 5], pt_, 1.6)
friso(m, 'tronco', [(0, .508, .276), (.102, .425, .230), (.070, .320, .238), (0, .174, .248)], .0110, md, True, 5); friso(m, 'tronco', [(0, .508, .276), (0, .425, .318), (0, .336, .305)], .0085, md, False, 4); no_flor(m, 'tronco', (0, .428, .320), .022, .018, rs, k=5); no_flor(m, 'tronco', (.108, .440, .222), .021, .0175, rs, (1, 0, .6), True, 5)
# vela de pipa armada nas costas e penas teal por cima do ombro
T, A, B, C = V(0, .850, -.010), V(.200, .670, -.175), V(.080, .500, -.200), V(.135, .600, .130)
def ve(t): t.cor(BR, luz=t.luz * .4 + .46 - .10 * (t.c > .5) + .08 * (t.r < .3)); return t.img
chapa(m, 'vela', [[T, V(.100, .765, -.095), A], [V(.006, .730, -.045), V(.078, .660, -.125), V(.152, .600, -.185)], [V(.010, .580, -.085), V(.052, .560, -.140), B]], .009, ve, (.4, .3, -.8), True, 1.1); chapa(m, 'vela', [[T, V(.056, .745, .055)], [V(.050, .680, -.020), V(.095, .650, .085)], [V(.064, .560, .0), C]], .009, ve, (.8, .3, .4), True)
for P, r in (([T, A], .0125), ([A, B], .0105), ([T, C], .0115), ([A, C], .0105)): friso(m, 'vela', P, r, md, True, 6)
no_flor(m, 'tronco', T, .027, .022, rs, (0, 0, 1), k=5); no_flor(m, 'vela', A, .024, .020, rs, (1, 0, 0), True, 5); no_flor(m, 'vela', B, .018, .015, rs, (1, 0, 0), True, 5)
def pena(c):
    def f(t): t.cor(c, luz=t.luz * .7 + .16 - .12 * t.r + .10 * (t.c < .5)); return t.img
    return f
for a, b, c, w, cor in (((.030, .600, .190), (.150, .600, .110), (.285, .470, .050), .072, TEAL), ((.035, .600, .080), (.165, .590, -.010), (.300, .455, -.110), .080, TEAL), ((.030, .585, -.030), (.140, .555, -.140), (.240, .400, -.275), .078, TEAL), ((.030, .520, -.140), (.100, .480, -.250), (.150, .340, -.385), .060, GRAF)): lamina(m, 'vela' if cor is TEAL else 'tronco', [(*a, w * .6), (*b, w), (*((V(*b) + V(*c)) / 2 + V(.012, .022, 0)), w * .70), (*c, .002)], .013, pena(cor), (.6, 1, -.1), .024, True)
# varetas e nos nas juntas, pulseiras, dedos compridos e garras
no_flor(m, 'antebraco', (.182, .262, .130), .022, .0185, rs, (.7, 0, .7), True, 5); friso(m, 'braco', [(.128, .430, .165), (.182, .275, .138)], .0120, md, True, 5); no_flor(m, 'canela', (.188, .240, -.178), .023, .0195, rs, (.8, 0, .5), True, 5); friso(m, 'canela', [(.196, .226, -.184), (.208, .095, -.296)], .0130, md, True, 5)
[braceleta(m, o, a, b, .0290, .0290, .009, md, True, 8) for o, a, b in (('antebraco', (.184, .108, .208), (.1848, .094, .217)), ('antebraco', (.185, .086, .222), (.1856, .072, .230)), ('canela', (.186, .106, -.302), (.187, .092, -.310)), ('canela', (.188, .084, -.314), (.189, .070, -.322)))]
for a, Lg in ((-.60, .088), (-.20, .112), (.20, .110), (.62, .084)): x, s_, c_ = .190 + .042 * a, np.sin(a * .8), np.cos(a * .8); m.tubo('mao', [(x, .028, .290, .0125, .013), (x + s_ * Lg * .45, .046, .290 + c_ * Lg * .45, .0120, .0125), (x + s_ * Lg * .72, .036, .290 + c_ * Lg * .72, .0135, .0135), (x + s_ * Lg, .004, .290 + c_ * Lg, .005, .006)], rs, 6, (0, 1, 0), True, tampa=False)
garras(m, 'pe', [((.197 + d * .038, .025, -.240 - abs(d) * .010), (.200 + d * .044, .003, -.192 - abs(d) * .014)) for d in (-1, 0, 1)], .0140, br)
# cauda em arco ate a cruzeta, acima das costas
rabiola(m, 'cauda', 'quadril', [(0, .430, -.260, .052), (-.012, .430, -.375, .048), (-.024, .540, -.460, .043), (-.028, .695, -.470, .039), (-.022, .840, -.410, .036), (-.012, .945, -.300, .033), (-.004, .990, -.170, .031), (0, .990, -.050, .028), (0, .970, .000, .026)], aneis(5), (0, 2, 5), 9, 1.)
m.osso('cruz', 'cauda3', (0, .955, .010)); cruzeta(m, 'cruz', (0, .955, .010), .125); bandeirolas(m, 'fita1', 'cauda2', (-.028, .780, -.445), 1.3); fios(m, [('fio', 'cruz', (.060, .955, .030), 'antebraco', (.186, .085, .235)), ('gio', 'cruz', (.050, .955, -.020), 'canela', (.190, .085, -.318))])
orel = lambda x, z=0: par('orelha', x, 0, z); rab = lambda a, c=0, y=0: {'cauda1': (a, y, 0), 'cauda2': (a * .5, y, 0), 'cruz': (c, 0, 0)}; vel = lambda z, x=0: par('vela', x, 0, z)
def isca(Z, pn, P):                                                        # concept: aproxima em silencio, balanca um braco de isca e ataca com o outro
    ronda = {**P((.06, 0, .30, 0), (.06, 0, .10, 0), (.06, 0, .10, 0), (.06, 0, -.10, 0)), 'pos': (0, 0, -.08 * pn.L), 'baixa': .26, 'quadril': (3, 0, 0), 'tronco': (4, 0, 0), 'cabeca': (0, 0, 0), **rab(6), **orel(-14), **vel(-6)}
    pende = lambda k: {**P((.02, .48, .62 + .10 * k, 60), (.10, 0, .30, 0), (.08, 0, .06, 0), (.08, 0, -.14, 0)), 'pos': (0, 0, -.12 * pn.L), 'baixa': .24, 'quadril': (-3, 6, 0), 'tronco': (-4, 8, 0), 'cabeca': (2, -10, 10 * k), **rab(4, 0, 6 * k), **orel(6, 6 * k), **vel(4)}
    fundo = {**P((.06, 0, .52, 0), (.12, .20, -.10, 20), (.08, 0, .10, 0), (.08, 0, -.10, 0)), 'pos': (0, 0, -.18 * pn.L), 'baixa': .34, 'quadril': (3, -10, 0), 'tronco': (4, -16, 0), 'cabeca': (-8, 24, 0), **rab(12), **orel(-22), **vel(-10)}
    ceifa = {**P((.10, 0, .50, 0), (-.10, .36, 1.40, 24), (.10, 0, -.34, 24), (.10, 0, -.52, 28)), 'baixa': .28, 'leva': .26, 'quadril': (4, 12, 0), 'tronco': (6, 20, 0), 'cabeca': (-6, -22, -8), **rab(-14, 12), **orel(-24), **vel(26)}
    return cena((0, Z), (.12, ronda), (.22, pende(1)), (.30, pende(-1)), (.38, pende(.6)), (.47, fundo), (.55, ceifa, 'bate'), (.64, {**ceifa, 'baixa': .32}), (.86, {**P((0, .10, .14, 6), (0, 0, .04, 0)), 'baixa': .12, 'leva': .05}), (1, Z))
rasteja_ = marcha4(.96, (.44, .30), .64, 0, 26, 40, .04, (.25, .75, .5, 0), (.14, .03), (1, 2), (5, 8), (4, 5), (0, 3), lambda u: {'cauda1': (3 * np.cos(2 * u(-.1)), 5 * np.sin(u()), 0), 'cruz': (0, 0, 8 * np.sin(u(-.1))), **orel(-4 + 3 * np.cos(2 * u(-.2))), **vel(4 * np.cos(2 * u(-.12)))})
anima_quadrupede(m, 26, nuca=.6, cenas=dict(ataque=isca, andar=rasteja_), tempos=dict(ataque=1.9, andar=1.15), mexe={'vela': (0, 0, 3), 'fita1': (4, 0, 4)})
if __name__ == '__main__': salva(m, __file__)
