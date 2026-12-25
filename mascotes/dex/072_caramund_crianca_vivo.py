"""072 Caramund crianca com rosto vivo: cabeca redonda de filhote, focinho curto, mandibula e 10 caras. Corpo e orelhas vem de 072_caramund_crianca.py com o acabamento de refina.py; o original nao muda."""
import os, sys, importlib
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina
refina.liga('072_caramund_crianca', sem=('olho',))
import rosto_vivo as rv
from lowpoly import V, rampa, uni
from voo import *
base = importlib.import_module('072_caramund_crianca'); m = base.m; c1 = lambda h: rampa(h); m.pecas.pop(rv.peca(m, base.cara))
LAR, LARE, LARC, CR, CRE, NARIZ, NARIZC = map(c1, ('f99d40', 'd87c28', 'ffb45c', 'fdeed4', 'e8cba4', '40386a', '6a6294')); BOCA, GOELA, LING, LING2 = map(c1, ('8a3038', '4a1420', 'f08890', 'c85a68'))
E, L = .692, .662; K = rv.Cranio([rv.massa((0, .765, .275), (.190, .137, .137, .195, .170)), rv.massa((.085, .692, .325), (.100, .076, .076, .125, .15)), rv.massa((0, E, .455), (.078, .052, .062, .112, .17), 2.2)], E, L, .462, ceu=.022)
def cabeca(t):
    a, y, z = abs(t.x), t.y, t.z; f = z > .30; t.cor(LAR); t.cor(LARE, (y < .690 - .25 * np.clip(z - .20, 0, .2))); t.cor(LARC, (y > .850) & (a < .06) & (z > .20) & (z < .40))
    t.cor(CR, f & poli(a, y, [(-.01, .752), (.024, .752), (.052, .722), (.095, .706), (.138, .690), (.150, .664), (.120, .62), (.09, .55), (-.01, .55)])); t.cor(CRE, f & (y < .634) & (z < .47))
    t.cor(CR, f & poli(a, y, [(.006, .745), (.026, .745), (.032, .790), (.052, .832), (.098, .864), (.086, .876), (.040, .856), (.013, .808)])); d = K.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (z < .49)); return t.img
K.molda(m, molde, cabeca, [.106, .150, .195, .240, .285, .330, .375, .415, .445, .464, .480, .498, .518], 2.2); m.pecas[-1]['P'][0] = (0, .765, .105)
m.osso('queixo', 'cabeca', (0, .660, .440))
def queixo(t): t.cor(CR); t.cor(CRE, (t.y < .640) & (t.z < .49)); d = (t.u < .297) & (t.z < K.zl - .020); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < .49)); return t.img
K.mandibula(m, molde, queixo, [.435, .464, .482, .502, .524], 1.5, fundo=.015)
m.tubo('queixo', [(0, .647, .462, .040, .007), (0, .650, .488, .044, .010), (0, .650, .515, .034, .009), (0, .648, .534, .016, .006), (0, .647, .541, 0, 0)], lambda t: (t.cor(LING), t.cor(LING2, (abs(t.x) < .003) & (t.n[..., 1] > .4)), t.img)[-1], 9, (0, 1, 0))
m.tubo('cabeca', [(0, .712, .545, .018, .010), (0, .719, .560, .030, .021), (0, .714, .573, .021, .015), (0, .708, .576, 0, 0)], lambda t: (t.cor(NARIZ), t.cor(NARIZC, (t.y > .725) & (t.x < .006) & (t.x > -.020)), t.img)[-1], 10, livre=True)
rv.separa_forro(m); OL, NO = rv.pousa(m, cabeca, .097, .760, .032)
MED = rv.medidas('caramund', OL, NO, .40, dict(y=L + .004, z=K.ponta(), l=.072, fim=.472, k=.30, teto=.70, pintada=0), iris=[[190, 116, 52], [134, 74, 30], [66, 32, 14]], longe=4.4)
CARAS = rv.caras(dict(bravo=0, sorriso=.6))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cabeca, MED, CARAS) else 1)
