"""154 Ossito com rosto vivo: cranio em bola, focinho largo e boca grande ate embaixo do olho, mandibula e 10 caras. O corpo vem de 154_ossito.py sem a cabeca antiga; o original nao muda."""
import os, sys, types
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
from lowpoly import V, rampa, uni
from voo import *
# a cabeca sai antes de a pele do corpo ser costurada
FORA = ("p.gomo('cabeca'", "p.gomo('queixo'", "for x, y, z, g in ((.070"); src = open(AQUI + '/154_ossito.py', encoding='utf8').read().split('\n'); assert sum(l.startswith(FORA) for l in src) == 3
base = types.ModuleType('ossito_corpo'); base.__file__ = AQUI + '/154_ossito.py'; corpo = '\n'.join(l for l in src if not l.startswith(FORA)); P0 = '(0, .720, .010, .066, .064)'; assert P0 in corpo; corpo = corpo.replace(P0, '(0, .672, .010, .064, .062)')      # o pescoco para antes da boca
exec(compile(corpo, base.__file__, 'exec'), base.__dict__); m = base.m
c1 = lambda h: rampa(h); OSSO, OSSOE, RISCO, LARA, COST, AZ, AZE, TINTA, DENTE = map(c1, ('fcf1d8', 'e2c8a0', 'b8966c', 'fcb414', 'ec8a14', '5c74a0', '34466c', '1c1410', 'fffdf4')); BOCA, GOELA, LING, LING2 = map(c1, ('9a3440', '54141e', 'f08890', 'c85a68'))
E, L = .792, .754; K = rv.Cranio([rv.massa((0, .850, -.035), (.190, .152, .152, .170, .178)), rv.massa((.118, .788, -.095), (.078, .062, .062, .125, .118)), rv.massa((0, E, .140), (.136, .058, .102, .168, .26), 2.4), rv.massa((.046, .832, .215), (.046, .034, .034, .052, .08))], E, L, .030, ceu=.034)
def cabeca(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(OSSO); lado = a > .07; arco = lambda P, g: lado & (z > P[0][0]) & (z < P[-1][0]) & (abs(y - np.interp(z, [u[0] for u in P], [u[1] for u in P])) < g)
    t.cor(OSSOE, (y < .772 + .12 * np.clip(-z - .05, 0, .2)) & (z < .02)); w = .044 - .16 * np.clip(z - .02, 0, .14); t.cor(LARA, (a < w) & (z < .135) & (y > .80)); t.cor(COST, (t.x > w - .013) & (t.x < w) & (z < .135) & (y > .80))
    t.cor(RISCO, arco([(-.170, .885), (-.120, .926), (-.060, .950), (.0, .954), (.050, .938)], .0038) | arco([(-.205, .790), (-.150, .768), (-.085, .786), (-.020, .778), (.020, .764)], .0040))
    t.cor(TINTA, lado & poli(z, y, [(-.152, .812), (-.056, .896), (-.048, .812)])); t.cor(AZ, lado & poli(z, y, [(-.138, .818), (-.062, .884), (-.055, .818)])); t.cor(AZE, lado & poli(z, y, [(-.138, .818), (-.056, .834), (-.055, .818)]))
    t.cor(TINTA, (z > .20) & (((a - .044 - .3 * (y - .838)) / .0095) ** 2 + ((y - .838) / .016) ** 2 < 1)); d = K.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (z < .10)); return t.img
K.molda(m, molde, cabeca, [-.212, -.196, -.175, -.140, -.095, -.050, -.010, .018, .032, .060, .090, .120, .150, .180, .205, .230, .252], 2.4); m.pecas[-1]['P'][0] = (0, .840, -.214)
m.osso('queixo', 'cabeca', (0, .752, -.010))
def queixo(t): t.cor(OSSO); t.cor(OSSOE, (t.y < .722) | (t.z < .03)); d = (t.u < .297) & (t.z < K.zl - .022); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < .10)); return t.img
K.mandibula(m, molde, queixo, [-.030, .010, .040, .080, .120, .160, .200, .235, .260], 1.6, fundo=.026)
m.tubo('queixo', [(0, .730, .050, .062, .010), (0, .734, .110, .082, .015), (0, .735, .170, .076, .015), (0, .733, .220, .050, .012), (0, .731, .244, .024, .008), (0, .730, .252, 0, 0)], lambda t: (t.cor(LING), t.cor(LING2, (abs(t.x) < .005) & (t.n[..., 1] > .4)), t.img)[-1], 10, (0, 1, 0))
m.tubo('cabeca', [(0, .750, .028, .122, .050), (0, .750, .034, .122, .050), (0, .750, .036, 0, 0)], lambda t: t.cor(GOELA).img, 14, (0, 1, 0), tampa=False)      # fundo da boca
de = lambda t: t.cor(DENTE).img
for x, z, h, r in ((.062, .275, .040, .015), (.122, .165, .044, .017)): m.tubo('cabeca', [(x, L + .010, z, r, r), (x + .002, L - h * .5, z + .004, r * .7, r * .7), (x + .002, L - h, z + .004, 0, 0)], de, 7, par=True, tampa=False)
for x, z in ((.088, .225), (.118, .125)): m.tubo('queixo', [(x * .93, L - .014, z, .011, .011), (x * .93, L + .006, z, .007, .007), (x * .92, L + .022, z, 0, 0)], de, 6, par=True, tampa=False)
print('forros separados:', rv.separa_forro(m)); OL, NO = rv.pousa(m, cabeca, .118, .862, .036)
MED = rv.medidas('ossito', OL, NO, .46, dict(y=L + .004, z=K.ponta(), l=.200, fim=.042, k=.34, teto=.80, pintada=0), iris=[[70, 226, 200], [20, 184, 162], [8, 96, 88]], longe=4.4)
CARAS = rv.caras(dict(abre=2.1, bravo=.1, sorriso=.7))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cabeca, MED, CARAS) else 1)
