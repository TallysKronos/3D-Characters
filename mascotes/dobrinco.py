"""Dobrinco: bebe que e so uma cabeca de papel, e flutua."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lowpoly import Mascote, rampa, uni
from dobra import *

m = Mascote('Dobrinco', (256, 512), min_tri=200)   # so a cabeca: abaixo do minimo dos corpos inteiros
m.osso('cabeca', None, (0, .34, 0)); m.osso('orelha', 'cabeca', (.18, .60, -.03), True)
for i, p in enumerate(((0, .30, -.40), (0, .22, -.58))): m.osso(f'cauda{i + 1}', 'cabeca' if i == 0 else 'cauda1', p)
def cranio(t):
    a = abs(t.x); t.cor(NEGRO); t.cor(PAPEL, (t.z > .03) & (a < .19) & (t.y < .375 - .62 * a), luz=t.luz * .5 + .40)
    x, y, f = t.plano((.112, .560, .20), (.3, .2, .93)); t.cor(LARANJA, f & (abs(x) < .058) & (abs(y - .022 + 7 * (x - .01) ** 2) < .013), luz=.66)
    x, y, f = t.plano((.115, .425, .235), (.12, .10, .98)); t.cor(NEGRO, f & (x > .058) & (x < .104) & (abs(y - .022 - .25 * (x - .06)) < .30 * (.104 - x)), luz=0.); e = lambda a, b, p, q: f & (((x - a) / p) ** 2 + ((y - b) / q) ** 2 < 1)
    t.cor(NEGRO, e(0, .003, .072, .087), luz=0.); t.cor(BRANCO, e(.004, -.004, .058, .070)); t.cor(AMBAR[0], e(-.014, -.004, .040, .062)); t.cor(AMBAR[1], e(-.014, -.020, .034, .044), luz=.6); t.cor(NEGRO, e(-.014, -.002, .018, .034), luz=0.); t.cor(BRANCO, e(-.002, .026, .013, .017), luz=1.);   # olho de bebe: redondo, sem palpebra
    return t.img
m.tubo('cabeca', [(0, .695, -.02, 0, 0), (0, .610, -.02, .185, .185), (0, .480, -.045, .300, .275), (0, .330, -.065, .365, .335), (0, .195, -.030, .215, .200), (0, .050, .035, 0, 0)], cranio, 8, dens=1.3)
def focinho(t): papel(t); t.cor(PRATA, (t.y < .205) & (abs(t.x) < .5 * (t.y - .08)), luz=.75); return t.img
m.tubo('cabeca', [(0, .325, .392, .044, .034), (0, .290, .335, .112, .076), (0, .252, .225, .165, .112), (0, .225, .110, .190, .125)], focinho, 8, (0, 1, 0))
m.tubo('cabeca', [(0, .338, .368, .044, .018), (0, .322, .402, .046, .030), (0, .308, .418, .018, .014)], liso(NEGRO, -.15), 6, (0, 1, 0))
m.placa('cabeca', [(.250, .385, .185), (.405, .335, -.045), (.268, .205, .150)], papel, papel, olha=(.7, 0, .7), par=True)
def debrum(pts, par=False): m.tubo('cabeca', [(*p, .017, .017) for p in pts], liso(LARANJA, .1), 4, (1, .01, .02), par, livre=not par)
debrum([(0, .290, -.400), (0, .190, -.232), (0, .048, .030)]); debrum([(0, .048, .035), (0, .108, .150)]); debrum([(.345, .268, -.050), (.222, .185, -.020), (.004, .046, .034)], True)
orelha(m, 'orelha_D', [(-.285, .480, .05), (-.365, .630, .02), (-.210, 1.0, -.03), (-.120, .670, .07)], (-.010, .680, .03), (-.215, .650, -.15), ((-.265, .52, .05), (-.210, 1.0, -.03)), .020, quais=())
orelha(m, 'orelha_E', [(.170, .560, .06), (.255, .500, .02), (.305, .700, -.04), (.195, .865, -.08), (.075, .675, .05)], (.010, .680, .03), (.180, .660, -.20), ((.205, .53, .05), (.195, .865, -.08)), .020, [(.195, .865, -.08), (.305, .700, -.035), (.398, .640, -.09), (.365, .790, -.13)], ())
flor(m, 'cabeca', (0, .305, -.405), .072, (0, .1, -1), petalas=5)
for s in (1, -1): tira(m, 'cauda1', 'cauda2', (0, .290, -.41), (.085 * s, .240 - .03 * s, -.58), (.175 * s, .150 - .04 * s, -.76), .050, (.45 * s, .9, 0))
def flutua(f, k=1, h=.05): return .24 + h * S(f, k)
Z = {'salto': .24}
def curva(t, pts): x = [p[0] for p in pts]; return float(np.interp(t, x, [p[1] for p in pts]))
gira = lambda *ks: cena(*[(t, {'cabeca': r, 'pos': p, **o}, *q) for t, r, p, o, *q in ks]); O = lambda a: par('orelha', a)
_at = gira((0, (0, 0, 0), (0, 0, 0), {}), (.32, (-26, 0, 0), (0, 0, -.20), O(24)), (.40, (-32, 0, 0), (0, 0, -.24), O(30)), (.48, (24, 0, 0), (0, 0, .34), O(-34), 'bate'), (.62, (18, 0, 0), (0, 0, .30), O(-26)), (1, (0, 0, 0), (0, 0, 0), {}))
_da = gira((0, (0, 0, 0), (0, 0, 0), {}), (.13, (-24, 14, 16), (0, 0, -.18), O(-30), 'bate'), (.5, (10, -8, -8), (0, 0, -.10), O(-14)), (1, (0, 0, 0), (0, 0, 0), {}))
def _qu(f):                                         # murcha e desce planando em zigue-zague, como folha de papel
    k = np.clip((f - .14) / .56, 0, 1); b = np.sin(3 * np.pi * k) * (1 - k * .7); fim = np.clip((f - .60) / .12, 0, 1); fim = fim * fim * (3 - 2 * fim); susto = float(np.sin(np.pi * np.clip(f / .16, 0, 1)))
    return {'cabeca': (-22 * susto + 6 * fim, 24 * fim, 34 * b * (1 - fim) + 74 * fim), 'pos': (-.17 * b * (1 - fim) + .04 * fim, 0, -.05 * susto), **O(-10 * susto - 38 * fim + 16 * abs(b) * (1 - fim))}
A = dict(espera=lambda f: {'cabeca': (3 * S(f, 1, .2), 5 * S(f, 1, .3), 0), 'salto': flutua(f), **O(5 * S(f, 1, -.1))},
    andar=lambda f: {'cabeca': (10 + 4 * S(f, 2), 0, 7 * S(f)), 'salto': flutua(f, 2, .06), **O(-12 + 8 * S(f, 2, -.15))},
    ataque=lambda f: {**_at(f), 'salto': curva(f, [(0, .24), (.32, .36), (.40, .38), (.48, .14), (.62, .16), (1, .24)])}, dano=lambda f: {**_da(f), 'salto': curva(f, [(0, .24), (.13, .32), (.45, .16), (1, .24)])},
    vitoria=lambda f: {'cabeca': (-10, 0, 12 * S(f)), 'salto': .24 + .16 * max(0, S(f, 2)), **O(12 * S(f, 2, -.1))}, queda=lambda f: {**_qu(f), 'salto': curva(f, [(0, .24), (.08, .33), (.16, .30), (.27, .20), (.33, .21), (.46, .10), (.52, .11), (.66, 0), (1, 0)])})
fecha(m, A, {}, {}, dict(espera=2.4, andar=1., ataque=1.1, dano=.9, vitoria=1.4, queda=2.2), {})

if __name__ == '__main__': sys.exit(0 if m.salva(os.path.splitext(os.path.abspath(__file__))[0] + '.glb') else 1)
