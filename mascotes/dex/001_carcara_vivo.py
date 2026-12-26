"""001 Carcara refeito do zero pela ficha: filhote de gaviao-pipa, frente cheia e costas de cruz de varetas, olho grande castanho, bico curto fechado (sem boca), asas em tres camadas de penas e duas rabiolas de borla.
Medidas lidas na ficha com regua (1 ponto = .0027). Do 001_carcara.py so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from voo import *
from medidas import *
from vivo import *
LA, LAE, VI, VIE, CR, CRE, OU, OUE, PA, TINTA = map(c1, ('f6802e', 'd45c18', '8e3a3c', '66262c', 'fde2b2', 'ecc084', 'fcb82a', 'd8860e', 'b0561c', '2a100c'))
duas = lambda c, s, n=-.35: (lambda t: (t.cor(c), t.cor(s, t.n[..., 1] < n), t.img)[-1]); lar = duas(LA, LAE); pau = lambda t: t.cor(PA).img
m = Mascote('Carcará', (1024, 1024), 7000, min_tri=300); m.osso('cabeca', None, (0, .640, 0)); m.osso('asa', 'cabeca', (.195, .690, -.010), True)
def esfera(o, c, r, pinta=lar, par=False, n=10, ky=1.): c = V(*c); a = np.radians([-90, -58, -20, 20, 58, 90]); m.tubo(o, [(*(c + V(0, r * ky * np.sin(q), 0)), r * np.cos(q) * (abs(q) < 1.5), r * np.cos(q) * (abs(q) < 1.5)) for q in a], pinta, n, (0, 0, 1), par, livre=not par)
# ---- pipa: losango de frente cheia e costas quase retas
LADO, FRENTE, COSTA = ([.925, .705, .395], [0, .222, 0]), ([.925, .86, .78, .71, .65, .58, .50, .44, .395], [.012, .046, .092, .122, .130, .114, .076, .040, .012]), ([.925, .705, .395], [-.012, -.034, -.012])
def corte(y):
    w, f, b = (float(np.interp(-y, [-v for v in q[0]], q[1])) for q in (LADO, FRENTE, COSTA)); k = min(1, w / .06); q = f * (1 - k); u = np.linspace(0, 1, 9); a = u * np.pi / 2
    return [(w * (.5 * s + .5 * v), y, q + (f - q) * (.66 * c + .34 * (1 - v))) for s, c, v in zip(np.sin(a), np.cos(a), u)] + [(w * (1 - v), y, q + (b - q) * v ** .6) for v in (.34, .67, 1.)]
def cara(t):
    a, y = abs(t.x), t.y; f = t.n[..., 2] > .02; t.cor(LA); t.cor(LAE, ~f & (y < .705)); t.cor(LAE, f & poli(a, y, [(.050, .795), (.128, .800), (.128, .790), (.222, .705), (.120, .770)]))
    t.cor(CR, f & poli(a, y, [(-.01, .915), (0, .915), (.013, .835), (.030, .760), (.020, .720), (.022, .660), (.046, .628), (.078, .594), (.094, .560), (.030, .425), (0, .400), (-.01, .400)]))
    t.cor(LA, f & poli(a, y, [(-.01, .806), (.0, .806), (.010, .776), (0, .748), (-.01, .748)]) & False); t.cor(CRE, f & (a < .0018) & (y < .585)); t.cor(CRE, f & (abs(y - .520 - .42 * a) < .0018) & (a < .072))
    t.cor(VI, f & poli(a, y, [(.052, .758), (.100, .778), (.150, .778), (.240, .706), (.120, .720), (.092, .738)])); t.cor(VI, f & poli(a, y, [(.250, .700), (.160, .660), (.108, .570), (.034, .418), (0, .395), (.02, .36), (.25, .60)])); return t.img
molde(m, 'cabeca', [corte(y) for y in (.925, .90, .87, .835, .80, .765, .735, .705, .675, .645, .61, .57, .53, .49, .455, .42, .395)], cara, 3.4); m.pecas[-1]['solido'] = True; m.pecas[-1]['espelho'] = True
m.tubo('cabeca', [(0, .676, .118, .006, .005), (0, .662, .136, .025, .022), (0, .642, .152, .031, .028), (0, .622, .162, .022, .020), (0, .592, .162, 0, 0)], lambda t: (t.cor(OU), t.cor(OUE, t.y < .634 - .25 * abs(t.x)), t.cor(TINTA, (abs(t.y - .636 + .25 * abs(t.x)) < .0016) & (abs(t.x) > .006)), t.img)[-1], 10, tampa=False, dens=2.4)
# ---- varetas, amarras e nos de corda
L, T, B = V(.226, .705, 0), V(0, .930, .004), V(0, .392, .004)
for a, b in ((T, L), (L, B)): friso(m, 'cabeca', [a, (a + b) / 2, b], .0095, pau, True, 5)
friso(m, 'cabeca', [(0, .925, -.020), (0, .705, -.042), (0, .395, -.020)], .010, pau, False, 5); friso(m, 'cabeca', [(0, .705, -.042), (.11, .705, -.030), (.215, .705, -.012)], .010, pau, True, 5); esfera('cabeca', (0, .705, -.044), .021); esfera('cabeca', tuple(L), .026, lar, True, ky=1.15)
corda = lambda t: (t.cor(LA), t.cor(LAE, (t.n[..., 1] < -.35) | (abs((t.x + t.y) * 60 % 1 - .5) < .10)), t.img)[-1]
for c, r in (((0, .934, .004), .026), ((0, .990, 0), .023), ((0, .962, .020), .022)): esfera('cabeca', c, r, corda)
esfera('cabeca', (.031, .962, 0), .024, corda, True); esfera('cabeca', (0, .364, .004), .042, corda, ky=.86); esfera('cabeca', (.012, .398, .010), .025, corda, True)
chapa(m, 'cabeca', [[(.030, .470, -.010), (.092, .492, -.012)], [(.034, .425, -.012), (.082, .425, -.014)], [(.020, .385, -.010), (.050, .392, -.012)]], .008, duas(LA, LAE), (0, 0, 1), True, 1.)
# ---- asas: laranja por cima, creme na frente, vinho por tras
def pena_(a, b, w, c, s, sobe=.0, e=.20):
    a, b = V(*a), V(*b); d = b - a; l = uni(np.cross(V(0, 0, 1), d)); l = l if l[1] > 0 else -l; P = [(a + d * u + l * sobe * 4 * u * (1 - u), w * r) for u, r in ((0, .46), (.22, .80), (.50, 1.), (.72, .88), (.90, .46), (1, 0))]
    m.tubo('asa', [(*p, r, max(r * e, .003 * (r > 0))) for p, r in P], lambda t: (t.cor(c), t.cor(s, t.v < .30), t.img)[-1], 8, (0, 0, 1), True, tampa=False, dens=1.2)
R = V(.208, .690, -.010); q = lambda x, y, z=0: (x, y, -.012 - (x - .2) * .42 + z)
for x, y, w in ((.440, .668, .050), (.424, .596, .050), (.376, .532, .048), (.312, .486, .044)): pena_(R + V(0, 0, -.012), q(x, y, -.014), w, VI, VIE, .010)
for x, y, w in ((.262, .506, .034), (.314, .536, .038), (.362, .586, .040), (.392, .650, .042)): pena_(R + V(0, 0, .002), q(x, y, .002), w, CR, CRE, .008)
pena_(R + V(-.004, .004, .012), q(.446, .778, .016), .054, LA, LAE, .022); pena_(R + V(-.004, -.012, .014), q(.316, .634, .022), .056, LA, LAE, .006)
# ---- rabiolas de borla
for nome, pts, e in (('fitaA', [(-.010, .350, 0, .017), (-.030, .312, .004, .019), (-.095, .272, .024, .020), (-.140, .225, .040, .019), (-.152, .175, .048, .016)], V(-.196, .008, .060)), ('fitaB', [(.010, .350, 0, .017), (.012, .300, .004, .019), (-.004, .255, .022, .020), (-.034, .212, .040, .019), (-.050, .172, .048, .016)], V(-.066, .003, .060))):
    u = rabiola(m, nome, 'cabeca', pts, lar, (0, 2)); a = V(*pts[-1][:3]) + V(0, -.022, .002); esfera(u, tuple(a), .029); g = lambda k: a + (e - a) * k
    m.tubo(u, [(*g(.12), .020, .017), (*g(.55), .038, .030), (*g(.96), .055, .044), (*g(1.), .050, .040), (*g(.97), .001, .001)], lambda t: (t.cor(LA), t.cor(LAE, (t.x < e[0] - .012) | (t.v > .80)), t.img)[-1], 9, livre=True, tampa=False)
anima_voa(m, .10, 24)
rv.separa_forro(m); rv.margem(m); KO, LAR, GIRO = .400, 1.06, 4; OC, NO = rv.pousa(m, cara, .076, .688, .030); NO = uni(NO * V(.8, .5, 1))
MED = olho(rv.medidas('carcara', OC, NO, KO, iris=[[240, 124, 44], [180, 66, 18], [92, 28, 12]], longe=4.4), *(lambda e: (e[0] / LAR, e[1]))(eixos(NO, GIRO)))
CARAS = rv.caras(dict(abre=1.45, bravo=.42, pupila=1.05, boca=0, sorriso=0), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # bico fechado, como na ficha
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, tudo=True))
