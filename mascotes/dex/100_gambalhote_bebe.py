"""100 Gambalhote bebe: pipa fofa em coracao, rosto branco, olhos dourados, orelhas de concha, nariz de fosforo e rabiola enrolada."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from cenas import *
from pele import Pele

GRAF, BR, TEAL, ROSA = rampa('1c181c', '2e282d', '443c42', '5e545a'), rampa('a8948c', 'd8ccc2', 'fbf2e4', 'fffaf2'), rampa('07525a', '0c7078', '14898e', '3ab0ae'), rampa('a83c40', 'd05c5c', 'f07c78', 'fca49c')
MAD, TINTA = rampa('985c18', 'cc8c2c', 'eeb040', 'fcd47c'), rampa('0e0a0c'); gr, br, te, rs, md = liso(GRAF, .10), liso(BR, .08), liso(TEAL, .10), liso(ROSA, .12), liso(MAD, .10)
m = Mascote('GambalhoteBebe', (512, 512), 3400)
m.osso('cabeca', None, (0, .56, 0)); m.osso('orelha', 'cabeca', (.190, .700, -.02), True); p = Pele(m, 1700, .0115, .03)
# almofada de pipa: quinas vivas na beirada, bochechas e testa cheias
p.gomo('cabeca', [(0, .905, 0, .012, .030), (0, .800, .0, .128, .110), (0, .680, .0, .270, .170), (0, .575, .0, .385, .190), (0, .470, .0, .262, .165), (0, .350, .0, .130, .100), (0, .240, .0, .026, .040)], 'cabeca', .03, quad=1.55, ponta=.4)
p.gomo('bochecha', [(.100, .490, .105, .060, .050), (.180, .540, .075, .050, .045)], 'cabeca', .05); p.gomo('cenho', [(.060, .665, .135, .020), (.125, .688, .115, .026), (.190, .670, .080, .018)], 'cabeca', .04); p.gomo('orbita', [(.075, .600, .176, .030, .016), (.175, .600, .130, .030, .016)], 'cabeca', .03, cava=True)
e = uni(V(.22, .10, 1)); p.disco('orelha', (.285, .795, -.035), e, .215, .064, 'orelha', une=.03); p.disco('miolo', V(.292, .770, -.035) + e * .052, e, .168, .050, 'orelha', une=.02, cava=True)
def cara(t):
    a, y, f = abs(t.x), t.y, t.n[..., 2] > .05; X, Z = a - .128, y - .590 - .10 * (a - .128); t.cor(GRAF, luz=t.luz); t.cor(TEAL, t.eh('orelha'), luz=t.luz); t.cor(GRAF, t.eh('orelha', 'miolo') & (np.hypot(a - .300, y - .772) < .172) & (t.n[..., 2] > -.3), luz=t.luz - .04); c = ~t.eh('orelha', 'miolo'); f = f & c; t.cor(BR, c & ~f, luz=t.luz * .6 + .30)
    t.cor(BR, f & poli(a, y, [(-.01, .94), (.0, .93), (.232, .715), (.262, .640), (.258, .555), (.215, .465), (.02, .225), (-.01, .225)]), luz=t.luz * .50 + .46); t.cor(TINTA, f & (abs(a - np.interp(y, [.25, .47, .56], [.030, .250, .292])) < .0045) & (y < .55), luz=0.)
    e = lambda k: f & (abs(X) < .072 * k) & (Z < .040 * k * (1 - (abs(X) / (.072 * k)) ** 1.6)) & (Z > -.038 * k * (1 - (abs(X) / (.072 * k)) ** 2.0)); t.cor(TINTA, e(1.18), luz=0.); t.cor(MAD, e(1), luz=.30 + 6 * np.clip(.02 - Z, 0, .08)); t.cor(TINTA, e(1) & ((X + .004) ** 2 / .013 ** 2 + Z ** 2 / .030 ** 2 < 1), luz=0.); t.cor(BR, e(1) & ((X - .020) ** 2 + (Z - .014) ** 2 < .0095 ** 2), luz=.95)
    t.cor(TINTA, f & (a > .070) & (a < .175) & (abs(y - (.678 + .024 * np.sin((a - .070) / .105 * np.pi))) < .0068 * np.sin(np.clip((a - .070) / .105, .15, 1) * np.pi)), luz=0.); t.cor(TINTA, f & (a < .060) & (abs(y - (.432 + .026 * (a / .060) ** 2)) < .0050), luz=0.); t.cor(ROSA, f & ((a - .205) ** 2 + (y - .505) ** 2 < .026 ** 2), luz=.90); return t.img
p.faz(cara, [((0, .58, .16), .22, 2.4)])
# nariz de fosforo
for q, c in ((((0, .520, .150, .030, .030), (0, .522, .255, .027, .027)), md), (((0, .522, .222, .038, .038), (0, .522, .246, .038, .038)), md), (((0, .522, .250, .023, .023), (0, .523, .310, .021, .021)), md), (((0, .523, .300, .030, .030), (0, .523, .328, .038, .038), (0, .523, .356, .029, .029), (0, .523, .368, 0, 0)), rs)): m.tubo('cabeca', q, c, 9, (0, 1, 0))
friso(m, 'cabeca', [(.398, .572, .0), (.290, .474, .004), (.186, .376, .006), (.030, .232, .004)], .0165, md, True, 6)
no_flor(m, 'cabeca', (0, .218, .012), .038, .031, rs, k=6)
u = rabiola(m, 'cauda', 'cabeca', [(0, .200, 0, .023), (-.022, .130, .0, .023), (-.004, .062, .004, .023), (.060, .026, .008, .023), (.126, .052, .012, .022), (.130, .114, .018, .022), (.080, .140, .024, .021), (.036, .098, .036, .020), (.066, .046, .044, .020), (.120, .028, .040, .020), (.170, .044, .030, .018)], rs, (0, 5), 7, 1.)
m.osso('fita1', u, (.170, .044, .030)); A = V(.160, .044, .030); chapa(m, 'fita1', [[A + V(0, .018, 0), A + V(0, 0, .006), A + V(0, -.018, 0)], [A + V(.075, .044, -.01), A + V(.075, .006, .010), A + V(.080, -.034, -.01)], [A + V(.165, .078, -.02), A + V(.112, .010, -.02), A + V(.170, -.054, -.02)]], .010, lambda t: t.cor(TEAL, luz=t.luz * .5 + .26 + .18 * (t.c < .5)).img, (0, 0, 1), False)
orel = lambda z, x=0: par('orelha', x, 0, z)
def cabecada(Z):                                                           # poses do concept: alegre, torce e estica o nariz de fosforo
    g = lambda x, y, r, z, s, o, f: {'cabeca': (x, y, r), 'pos': (0, 0, z), 'salto': s, **orel(o, -o * .6), 'cauda1': (f, 0, 0), 'cauda2': (f * .7, 0, 0), 'fita1': (f * .6, 0, 0)}
    return cena((0, Z), (.18, g(-18, -26, -12, -.14, .22, 12, -14)), (.30, g(-26, -36, -16, -.20, .26, 18, -22)), (.42, g(20, 12, 4, .30, .12, -16, 34), 'bate'), (.50, g(14, 8, 4, .34, .11, -12, 24)), (.60, g(4, -16, 8, .28, .16, 4, 4)), (.68, g(18, 14, -4, .34, .12, -12, 24), 'bate'), (.84, g(-8, 0, 0, .10, .22, 8, -8)), (1, Z))
def bambo(Z):
    def f(t): u = lambda d=0.: 2 * np.pi * (t + d); return {'cabeca': (12 + 4 * np.cos(2 * u()), 7 * np.sin(u()), 12 * np.sin(u())), 'pos': (.028 * np.sin(u(-.08)), 0, 0), 'salto': .15 + .030 * np.cos(2 * u()), **orel(5 * np.cos(2 * u(-.2)), -5), 'cauda1': (16, 0, 14 * np.sin(u(-.14))), 'cauda2': (8, 0, 16 * np.sin(u(-.26))), 'fita1': (6, 0, 18 * np.sin(u(-.36)))}
    return f
anima_voa(m, .14, 0, golpe='mergulho', queda='costas', cenas=dict(ataque=cabecada, andar=bambo), tempos=dict(ataque=1.4, andar=1.1), mexe={'orelha': (3, 0, 3)})
if __name__ == '__main__': salva(m, __file__)
