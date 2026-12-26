"""102 Gata lunar bebe refeita do zero pela ficha: cabeca-pipa de quinas para tras e costas em piramide, olho verde de folha, lua na testa, uma orelha em pe e outra caida, no de corda e rabo de lua com pingente; boca so em traco.
Medidas lidas na ficha com regua (1 ponto = .00246). Do 102_gata_lunar_noctiluna_bebe.py so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from voo import *
from cenas import *
from medidas import *
from vivo import *
NG, NGE, BR, BRE, MG, MGE, OU, OUE, TINTA = map(c1, ('3d2f44', '271d30', 'fdeedd', 'dcc4b4', 'c03664', '862046', 'fcc65e', 'd0923a', '120a16'))
duas = lambda c, s, n=-.35: (lambda t: (t.cor(c), t.cor(s, t.n[..., 1] < n), t.img)[-1]); ouro = duas(OU, OUE)
m = Mascote('NoctilunaBebe', (1024, 1024), 7000, min_tri=300); m.osso('cabeca', None, (0, .62, 0)); m.osso('orelha', 'cabeca', (.150, .745, 0), True)
# ---- pipa de quinas para tras
LADO, FRENTE, QUINA, COSTA = ([.841, .80, .642, .384], [0, .078, .315, 0]), ([.841, .80, .745, .69, .64, .59, .545, .48, .43, .384], [.018, .066, .110, .136, .150, .156, .132, .078, .042, .014]), ([.841, .642, .384], [0, -.085, 0]), ([.841, .675, .640, .384], [-.016, -.205, -.205, -.014])
def corte(y):
    w, f, q, b = (float(np.interp(-y, [-v for v in q[0]], q[1])) for q in (LADO, FRENTE, QUINA, COSTA)); u = np.linspace(0, 1, 10); a = u * np.pi / 2; k = min(1, w / .05); q = q * k + f * (1 - k)
    return [(w * (.55 * s + .45 * v), y, q + (f - q) * (.70 * c + .30 * (1 - v))) for s, c, v in zip(np.sin(a), np.cos(a), u)] + [(w * (1 - v), y, q + (b - q) * v) for v in (.34, .67, 1.)]
def cara(t):
    a, y = abs(t.x), t.y; f = t.n[..., 2] > .02; t.cor(NG); t.cor(NGE, ~f & (y < .655)); t.cor(NGE, f & poli(a, y, [(.33, .650), (.215, .640), (.060, .400), (0, .37), (.3, .37)])); t.cor(TINTA, (a < .0020) & ((y > .60) | (y < .555) | ~f))
    d = lambda cy, r: a ** 2 + (y - cy) ** 2 < r * r; t.cor(BR, f & d(.782, .0750) & ~d(.8265, .0925) & (y < .775)); t.cor(TINTA, f & (a < .0014) & (y > .705) & (y < .737))
    k = np.clip(a / .050, 0, 1); t.cor(BR, f & (a < .050) & (abs(y - (.578 - .021 * np.sin(k * np.pi) ** .8 + .004 * k)) < .0040 - .0018 * k)); t.cor(BR, f & (a < .0030) & (y > .574) & (y < .592))
    for x0, y0, x1, y1 in ((.138, .612, .206, .620), (.138, .586, .196, .574)): k = np.clip((a - x0) / (x1 - x0), 0, 1); t.cor(BR, f & (a > x0) & (a < x1) & (abs(y - (y0 + (y1 - y0) * k + .005 * np.sin(k * np.pi))) < .0058 * np.sin(np.clip(k, .06, .94) * np.pi)))
    return t.img
molde(m, 'cabeca', [corte(y) for y in (.841, .826, .80, .77, .74, .71, .68, .642, .615, .59, .565, .535, .50, .465, .43, .405, .384)], cara, 3.2); m.pecas[-1]['solido'] = True; m.pecas[-1]['espelho'] = True
m.tubo('cabeca', [(0, .609, .152, .0185, .004), (0, .604, .160, .0165, .009), (0, .593, .164, .008, .008), (0, .583, .158, 0, 0)], duas(BR, BRE), 8, livre=True, dens=2.)
friso(m, 'cabeca', [(.316, .640, -.082), (.158, .512, -.040), (.012, .392, .002)], .0115, ouro, True, 5)
# ---- orelhas de vela, uma em pe e outra caida
def orelha(osso, E1, E2, s, DZ):
    A, B = suave(E1, 2), suave(E2, 2); C, H = (A + B) / 2, np.linalg.norm(A - B, axis=1) / 2; la = uni(B - A) * V(s, s, s); la[-1] = la[-2]; T = uni(np.gradient(C, axis=0)); n = len(C); z = np.linspace(0, 1, n)
    def f(t):
        c = abs(t.c - .5) * 2 if False else None; x, y = t.x, t.y; t.cor(BR); t.cor(BRE, t.n[..., 2] < -.75); fr = t.n[..., 2] > .05; k = np.linspace(0, 1, 9); m1 = A + (C - A) * .30; m2 = B + (C - B) * .13; t.cor(NGE, fr & poli(x, y, [tuple(p[:2]) for p in m1[:-1]] + [tuple((C[-1] * .8 + C[-2] * .2)[:2])] + [tuple(p[:2]) for p in m2[:-1][::-1]])); return t.img
    m.tubo(osso, [(*(c + V(0, 0, DZ * q)), h, .042 * (1 - q) ** .6) for c, h, q in zip(C, H, z)], f, 8, (0, 0, 1), livre=True, tampa=False, dens=2., tang=T, corte=la)
Z = -.052
orelha('orelha_D', [(-.248, .655, Z), (-.262, .790, Z), (-.228, .905, Z), (-.178, .999, Z)], [(-.024, .796, Z), (-.082, .888, Z), (-.134, .950, Z), (-.177, .998, Z)], 1, .02)
orelha('orelha_E', [(.250, .660, Z), (.276, .752, Z), (.282, .822, Z), (.286, .890, Z)], [(.040, .784, Z), (.120, .864, Z), (.206, .882, Z), (.285, .891, Z)], -1, .02)
# ---- no de corda
def corda(t): d = t.p - V(0, .384, .006); an = np.arctan2(d[..., 1], d[..., 0]) / (2 * np.pi); r = np.hypot(d[..., 0], d[..., 1]) / .043; t.cor(MG); t.cor(MGE, (t.n[..., 1] < -.5)); t.cor(TINTA, (abs((an * 6 + r * 1.1) % 1 - .5) < .07) & (r > .28)); t.cor(TINTA, abs(r - .28) < .05); return t.img
m.tubo('cabeca', [(0, .384, z, r, r) for z, r in ((-.034, 0), (-.030, .020), (-.008, .040), (.014, .041), (.034, .026), (.041, 0))], corda, 12, (0, 1, 0), livre=True, dens=3.)
# ---- rabo de lua, amarra e pingente
P = [(-.012, .356, 0, .024), (-.022, .312, 0, .028), (-.002, .264, 0, .033), (.042, .234, 0, .037), (.096, .232, 0, .037), (.142, .262, 0, .032), (.158, .306, 0, .023), (.142, .344, 0, .012), (.112, .362, 0, 0)]; Q = suave(P, 2); Q[:, 3] = np.maximum(Q[:, 3], 0); T = uni(np.gradient(Q[:, :3], axis=0))
m.osso('cauda1', 'cabeca', (0, .360, 0)); m.tubo('cauda1', [(*q[:3], q[3], q[3] * .8) for q in Q], duas(NG, NGE), 9, livre=True, tampa=False, tang=T, corte=[np.cross(t, V(0, 0, 1)) for t in T])
m.osso('cauda2', 'cauda1', (.066, .240, 0))
for i in range(4): c = V(.068 - .002 * i, .262 - .022 * i, 0); w = (.047, .049, .036, .028)[i]; m.tubo('cauda2', [(*(c + V(0, .013 * k, 0)), w * r, w * r) for k, r in ((-1, .0), (-.9, .80), (0, 1), (.9, .80), (1, 0))], duas(MG, MGE, -.2), 9, livre=True)
m.tubo('cauda2', [(.062, .186, 0, .006, .006), (.062, .122, 0, .028, .049), (.062, .0, 0, 0, 0)], lambda t: (t.cor(NG), t.cor(BR, t.x < .062), t.img)[-1], 4, (1, 0, 0), livre=True, tampa=False, dens=1.6)
src = open(AQUI + '/102_gata_lunar_noctiluna_bebe.py', encoding='utf8').read(); exec(compile(src[src.index('orel = lambda z'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO = 20; OC, NO = rv.pousa(m, cara, .108, .653, .030); NO = uni(NO * V(1, .4, 1)); pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, .064, .030, GIRO, '5cbc6c', '5a4862', '120a16', (-.030, .0015, .0028, .0042, .0050))
MED = rv.medidas('noctilunaBebe', OC, NO, KO, iris=[[140, 226, 136], [84, 182, 100], [32, 110, 62]], longe=4.4); MED['olho'] = OLHO
CARAS = rv.caras(dict(abre=1.7, bravo=.35, pupila=.3, boca=0), animado=dict(abre=2.3, pupila=.5), bravo=dict(abre=1.35, bravo=1., pupila=.25), assustado=dict(abre=2.7, pupila=.22), triste=dict(pupila=.6), piscadinha=dict(pupila=.4), dormindo=dict(arco=.35), desconfiado=dict(olharX=0))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
