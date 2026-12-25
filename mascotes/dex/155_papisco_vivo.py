"""155 Papisco com rosto vivo: cachorrinho de cranio em bola, focinho curto, raio branco na testa, mandibula e 10 caras. O corpo vem de 155_papisco.py sem a cabeca antiga; o original nao muda."""
import os, sys, types
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
from lowpoly import V, rampa, uni
from voo import *
from feras import *
# a cabeca sai antes de a pele do corpo ser costurada
FORA = ("p.gomo('cabeca'",); src = open(AQUI + '/155_papisco.py', encoding='utf8').read().split('\n'); assert sum(l.startswith(FORA) for l in src) == 1
base = types.ModuleType('papisco_corpo'); base.__file__ = AQUI + '/155_papisco.py'; exec(compile('\n'.join(l for l in src if not l.startswith(FORA)), base.__file__, 'exec'), base.__dict__); m = base.m; m.max_tri = 9000
c1 = lambda h: rampa(h); PR, PRE, PRC, BR, BRE, TEAL, TINTA, NARIZ, NARIZC, BOCA, GOELA, LING, LING2, DENTE = map(c1, ('34343a', '222228', '46464e', 'fbf7f1', 'ddd3ca', '0e7a7c', '0c0a0e', '16141a', '5c5a64', 'a03040', '54141e', 'f08478', 'c85a58', 'fffdf6'))
E, L = .612, .584; K = rv.Cranio([rv.massa((0, .695, -.020), (.178, .148, .136, .152, .152)), rv.massa((.080, .610, .040), (.088, .072, .064, .086, .10)), rv.massa((0, E, .100), (.068, .050, .056, .108, .16), 2.1)], E, L, .134, ceu=.022, solda=4)
RAIO = [(-.012, .640), (-.018, .700), (-.040, .744), (-.006, .740), (-.024, .800), (.008, .850), (.046, .846), (.022, .790), (.050, .792), (.012, .726), (.022, .728), (.012, .640)]
def cabeca(t):
    a, x, y, z = abs(t.x), t.x, t.y, t.z; f = z > -.03; t.cor(PR); t.cor(PRE, (y < .640) | (z < -.10)); t.cor(PRC, f & (y > .775) & (a > .070) & (a < .120) & (y < .80))
    t.cor(BR, f & poli(a, y, [(-.01, .660), (.030, .668), (.042, .640), (.062, .632), (.110, .655), (.146, .672), (.150, .640), (.172, .632), (.150, .602), (.158, .575), (.120, .50), (-.01, .50)]))
    t.cor(BRE, f & (z < .135) & (y < .575) & (a < .16)); t.cor(BR, f & poli(x, y, RAIO)); t.cor(BR, f & poli(a, y, [(.050, .722), (.074, .748), (.104, .738), (.076, .730)]))
    d = K.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (z < .140)); return t.img
K.molda(m, molde, cabeca, [-.168, -.150, -.120, -.080, -.040, .0, .030, .055, .078, .098, .112, .124, .136, .150, .166, .182], 2.4); m.pecas[-1]['P'][0] = (0, .690, -.170)
m.osso('queixo', 'cabeca', (0, .584, .100))
def queixo(t): t.cor(BR); t.cor(BRE, (t.y < .566) | (t.z < .125)); d = (t.u < .297) & (t.z < K.zl - .012); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < .135)); return t.img
K.mandibula(m, molde, queixo, [.100, .122, .138, .155, .172, .188], 1.6, fundo=.014)
m.tubo('queixo', [(0, .570, .124, .034, .005), (0, .573, .145, .038, .007), (0, .573, .168, .031, .007), (0, .571, .184, .015, .004), (0, .570, .190, 0, 0)], lambda t: (t.cor(LING), t.cor(LING2, (abs(t.x) < .003) & (t.n[..., 1] > .4)), t.img)[-1], 10, (0, 1, 0))
m.tubo('cabeca', [(0, .624, .196, .012, .010), (0, .629, .208, .021, .0145), (0, .629, .217, .017, .012), (0, .628, .222, 0, 0)], lambda t: (t.cor(NARIZ), t.cor(NARIZC, (t.y > .635) & (abs(t.x) < .009)), t.img)[-1], 10, (0, 1, 0), livre=True)
m.tubo('cabeca', [(.038, L + .006, .176, .0070, .0070), (.038, L - .015, .179, 0, 0)], lambda t: t.cor(DENTE).img, 6, par=True, tampa=False)
print('forros separados:', rv.separa_forro(m)); OL, NO = rv.pousa(m, cabeca, .078, .664, .026)
MED = rv.medidas('papisco', OL, NO, .36, dict(y=L + .003, z=K.ponta(), l=.062, fim=.146, k=.30, teto=.62, pintada=0), iris=[[255, 200, 72], [240, 156, 24], [150, 78, 8]], longe=4.4)
CARAS = rv.caras(dict(abre=1.75, bravo=.35, sorriso=.8, boca=.35))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cabeca, MED, CARAS) else 1)
