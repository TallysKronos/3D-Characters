"""005 Flautrevo com rosto vivo: cabeca de morcego em gota, orelhas grossas com forro, mandibula pequena e 10 caras. O corpo vem de 005_flautrevo.py com o acabamento de refina.py; o original nao muda."""
import os, sys, importlib
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina
refina.liga('005_flautrevo', sem=('olho',))
import rosto_vivo as rv
from lowpoly import V, rampa, uni
from voo import *
base = importlib.import_module('005_flautrevo'); m = base.m; c1 = lambda h: rampa(h)
m.pecas = [q for q in m.pecas if q['osso'] not in ('cabeca', 'orelha_E', 'orelha_D')]
UVA, UVAE, UVAC, ROSA, CR, CRE, TINTA = map(c1, ('8c2460', '64163f', 'a83878', 'e484c0', 'fce4c8', 'ecc8a4', '240c1a')); BOCA, GOELA, LING = map(c1, ('8a2444', '4a1028', 'f08898'))
E, L = .664, .646; K = rv.Cranio([rv.massa((0, .708, .036), (.103, .094, .094, .108, .092)), rv.massa((0, .762, .028), (.050, .062, .062, .060, .055)), rv.massa((.046, .678, .072), (.044, .040, .040, .058, .07)), rv.massa((0, E, .095), (.050, .036, .046, .072, .10))], E, L, .119, ceu=.012, solda=8)
def cabeca(t):
    a, y, z = abs(t.x), t.y, t.z; fr = z > .040; t.cor(UVA); t.cor(UVAE, (z < .0) & (y < .72)); t.cor(UVAC, fr & (y > .745) & (a < .5 * (.815 - y)))
    t.cor(ROSA, fr & poli(a, y, [(-.01, .706), (.040, .768), (.110, .776), (.120, .640), (.040, .57), (-.01, .57)])); t.cor(CR, fr & poli(a, y, [(-.01, .692), (.022, .722), (.048, .752), (.074, .742), (.090, .700), (.084, .655), (.050, .600), (.040, .55), (-.01, .55)])); t.cor(CRE, fr & (y < .632) & (z < .13))
    t.cor(UVA, (z > .12) & poli(a, y, [(-.01, .659), (.0015, .659), (.0095, .671), (-.01, .672)])); d = K.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (z < .128)); return t.img
K.molda(m, molde, cabeca, [-.052, -.040, -.018, .010, .036, .058, .074, .092, .106, .118, .130, .144, .152], 2.2, nariz=.661); m.pecas[-1]['P'][0] = (0, .708, -.056)                    # nuca fechada
m.osso('queixo', 'cabeca', (0, .640, .100))
def queixo(t): t.cor(CR); t.cor(CRE, t.y < .630); d = (t.u < .297) & (t.z < K.zl - .007); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < .128)); return t.img
K.mandibula(m, molde, queixo, [.102, .119, .130, .142, .152], 1.4, fundo=.010)
m.tubo('queixo', [(0, .637, .117, .024, .005), (0, .639, .132, .025, .006), (0, .639, .148, .014, .004), (0, .638, .154, 0, 0)], lambda t: t.cor(LING).img, 8, (0, 1, 0))
# orelhas: contorno da arte, com espessura; a da direita dele e rasgada, a da esquerda e enrolada
def orelha(o, F, dentro, claro):
    z = lambda x, y: .040 - .10 * (y - .70) - .08 * max(0, abs(x) - .10); P = [V(x, y, z(x, y)) for x, y in F]; C = np.mean(P, 0); T = V(0, 0, -.030)
    def frente(t): t.cor(UVA); t.cor(ROSA, poli(t.x, t.y, dentro)); t.cor(CR, poli(t.x, t.y, claro)); return t.img
    m.placa(o, P, frente, None, (0, 0, 1), dens=1.8, livre=True); m.placa(o, [C + (p - C) * .86 + T for p in P], lambda t: t.cor(UVAE).img, None, (0, 0, -1), livre=True)
    for p, q in zip(P, P[1:] + P[:1]):
        n = (q - p)[[1, 0, 2]] * V(1, -1, 0); n = n if area(F) > 0 else -n; m.placa(o, [p, q, C + (q - C) * .86 + T, C + (p - C) * .86 + T], lambda t: t.cor(UVA).img, None, tuple(uni(n)), livre=True)
area = lambda F: sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(F, F[1:] + F[:1]))
orelha('orelha_D', [(-.030, .775), (-.092, .690), (-.150, .752), (-.186, .840), (-.150, .858), (-.182, .908), (-.138, 1.0), (-.050, .905), (-.030, .840)], [(-.088, .705), (-.150, .752), (-.186, .840), (-.150, .858), (-.182, .908), (-.138, 1.0), (-.120, .930), (-.100, .800)], [(-.092, .705), (-.140, .752), (-.160, .835), (-.126, .905), (-.086, .872), (-.092, .790)])
orelha('orelha_E', [(.040, .770), (.092, .690), (.140, .722), (.180, .770), (.176, .812), (.200, .824), (.214, .806), (.200, .784), (.222, .776), (.240, .812), (.220, .862), (.180, .884), (.110, .876), (.055, .815)], [(.180, .768), (.150, .845), (.180, .868), (.250, .870), (.250, .770)], [(.092, .702), (.140, .722), (.180, .770), (.170, .812), (.150, .845), (.122, .825), (.105, .775)])
print('forros separados:', rv.separa_forro(m))
OL, NO = rv.pousa(m, cabeca, .052, .706, .018)
MED = rv.medidas('flautrevo', OL, NO, .25, dict(y=L + .002, z=K.ponta(), l=.034, fim=.140, k=.18, teto=.657, pintada=0), iris=[[255, 208, 60], [240, 164, 24], [128, 66, 10]], longe=4.4)
CARAS = rv.caras(dict(bravo=.45, sorriso=.3), animado=dict(boca=.8), assustado=dict(boca=.55))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cabeca, MED, CARAS) else 1)
