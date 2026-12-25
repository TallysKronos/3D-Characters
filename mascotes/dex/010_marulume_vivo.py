"""010 Marulume com rosto vivo: cabeca de golfinho em bola com bico curto, barbatana inclinada para tras, mandibula e 10 caras. O corpo vem de 010_marulume.py com o acabamento de refina.py; o original nao muda."""
import os, sys, importlib
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina
refina.liga('010_marulume', sem=('olho',))
import rosto_vivo as rv
from lowpoly import V, rampa, uni
from voo import *
base = importlib.import_module('010_marulume'); m = base.m; c1 = lambda h: rampa(h)
m.pecas = [q for q in m.pecas if q['osso'] not in ('cabeca', 'crista')]
AZ, AZE, AZC, CEU, CEUC, CR, CRE, OURO, OUROE, TINTA = map(c1, ('1262e4', '0c44b4', '2a80f8', '34b0f4', '8adcfc', 'fff2d8', 'ecd4b0', 'fcc030', 'c88414', '101430')); BOCA, GOELA, LING, LING2 = map(c1, ('8a2c44', '4a1228', 'f08890', 'c85a68'))
E, L = .722, .707; CS, RS = V(0, .772, .015), V(.140, .118, .138); K = rv.Cranio([rv.massa(tuple(CS), (RS[0], RS[1], RS[1], RS[2], .122)), rv.massa((.060, .728, .070), (.066, .056, .056, .075, .09)), rv.massa((0, E, .135), (.054, .042, .032, .098, .13))], E, L, .142, ceu=.014)
def cabeca(t):
    a, y, z, fr = abs(t.x), t.y, t.z, t.z > .0; t.cor(AZ); t.cor(AZE, (z < -.02) & (y < .80 + .6 * z)); t.cor(AZC, fr & (y > .800) & (a < .040) & (y < .845))
    t.cor(CEU, fr & poli(a, y, [(.030, .735), (.040, .800), (.066, .836), (.112, .830), (.150, .775), (.150, .73), (.100, .770)]))
    t.cor(CR, fr & poli(a, y, [(-.01, .716), (.026, .718), (.044, .738), (.052, .790), (.084, .812), (.116, .786), (.135, .748), (.160, .720), (.150, .60), (-.01, .60)])); t.cor(CRE, fr & (y < .690) & (z < .125))
    t.cor(CEU, (z > .140) & (y > .722) & (a < .06)); t.cor(CEUC, (z > .150) & (y > .738) & (a < .016))
    t.cor(TINTA, fr & (y > .82) & (((a - .054) / .015) ** 2 + ((y - .834 - .35 * (a - .054)) / .0042) ** 2 < 1)); t.cor(TINTA, (z > .208) & (np.hypot(a - .012, y - .730) < .0048)); d = K.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (z < .152)); return t.img
K.molda(m, molde, cabeca, [-.104, -.085, -.055, -.020, .015, .050, .080, .105, .126, .140, .150, .162, .178, .200], 2.2); m.pecas[-1]['P'][0] = (0, .772, -.107)                    # nuca fechada
m.osso('queixo', 'cabeca', (0, .700, .124))
def queixo(t): t.cor(CR); t.cor(CRE, (t.y < .688) & (t.z < .15)); d = (t.u < .297) & (t.z < K.zl - .008); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < .152)); return t.img
K.mandibula(m, molde, queixo, [.126, .142, .154, .168, .184, .202], 1.4, fundo=.010)
m.tubo('queixo', [(0, .698, .142, .030, .005), (0, .700, .160, .030, .006), (0, .700, .178, .022, .005), (0, .699, .198, 0, 0)], lambda t: (t.cor(LING), t.cor(LING2, (abs(t.x) < .002) & (t.n[..., 1] > .4)), t.img)[-1], 8, (0, 1, 0))
# barbatana: nasce na tiara, sobe e cai para tras e para o lado
def crista(t): t.cor(AZ); t.cor(CEU, (t.n[..., 2] > .15) & (t.x < .035 - .2 * (t.y - .85))); t.cor(CEUC, (t.n[..., 2] > .35) & (t.x < -.020) & (t.y < .955)); t.cor(AZE, t.n[..., 2] < -.35); return t.img
refina.tubo0(m, 'crista', [(0, .846, .012, .112, .108), (-.004, .892, .004, .100, .098), (-.012, .938, -.022, .080, .080), (-.030, .972, -.062, .058, .060), (-.058, .985, -.108, .038, .040), (-.092, .976, -.156, .020, .021), (-.125, .952, -.198, 0, 0)], crista, 12, (0, 0, 1), livre=True, tampa=False)
th = np.linspace(0, 2 * np.pi, 17); ouro = lambda t: (t.cor(OURO), t.cor(OUROE, t.n[..., 1] < -.35), t.img)[-1]
def beira(a): y = .846 + .020 * np.cos(a); r = np.sqrt(max(0, 1 - ((y - CS[1]) / RS[1]) ** 2)); return V((RS[0] * r + .006) * np.sin(a), y, CS[2] + (RS[2] * r + .006) * np.cos(a))
refina.tubo0(m, 'cabeca', [(*beira(a), .013, .013) for a in th], ouro, 6, (0, 1, 0), tampa=False, livre=True)
G = beira(0) + V(0, .002, .014); N = uni(V(0, .45, 1)); U = uni(V(0, 1, -.45))
def gema(t): b = np.minimum.reduce(t.borda); t.cor(OURO); t.cor(OUROE, b < .0035); t.cor(CEU, b > .011); t.cor(CEUC, (b > .011) & (t.x < 0) & (t.y > G[1])); t.cor(AZE, (b > .011) & (t.x > 0) & (t.y < G[1])); return t.img
g4 = [G + U * .042, G + V(.034, 0, 0), G - U * .042, G - V(.034, 0, 0)]; m.placa('cabeca', [tuple(q) for q in g4], gema, None, tuple(N), livre=True, dens=2.)
for p, q in zip(g4, g4[1:] + g4[:1]): m.placa('cabeca', [tuple(p), tuple(q), tuple(q - N * .014), tuple(p - N * .014)], lambda t: t.cor(OUROE).img, None, tuple((p + q) / 2 - G), livre=True)
for s in (1, -1):                                                         # no em flor que prende o laco
    c = beira(s * 1.75)
    for dx, dy in ((0, .013), (0, -.013), (-.013, 0), (.013, 0)): bola(m, 'cabeca', tuple(c + V(.006 * s, dy, dx)), .013, ouro, n=6)
print('forros separados:', rv.separa_forro(m))
OL, NO = rv.pousa(m, cabeca, .070, .770, .024)
MED = rv.medidas('marulume', OL, NO, .315, dict(y=L + .003, z=K.ponta(), l=.080, fim=.140, k=.24, teto=.735, pintada=0), iris=[[64, 170, 196], [18, 104, 136], [8, 48, 70]], longe=4.4)
CARAS = rv.caras(dict(bravo=.45, sorriso=.6), bravo=dict(abre=1.6))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cabeca, MED, CARAS) else 1)
