"""058 Brasim com rosto vivo: espirito de brasa que ri de olho fechado (meia-lua cor de agua) e boca aberta, e 10 caras. O corpo vem de 058_brasim.py sem o rosto antigo; o original nao muda."""
import os, sys, types
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
refina.liga('058_brasim', sem=('olho', 'cor'))
from lowpoly import Mascote, V, rampa, uni
rv.avesso(Mascote); Mascote.tubo = lambda s, osso, *a, **k: (refina.tubo0 if osso == 'crista' else refina.tubo)(s, osso, *a, **k)      # a crista continua pontuda
from voo import *
from feras import *
c1 = lambda h: rampa(h); ESC, ESCE, AGUA, TINTA, BOCA, GOELA, LING = map(c1, ('46342f', '32241f', '50d0c0', '140a0a', '98222e', '5a0e18', 'f0707c'))
src = open(AQUI + '/058_brasim.py', encoding='utf8').read().split('\n'); FORA = ("m.tubo('cabeca', [(0, .765, .060",); assert sum(l.startswith(FORA) for l in src) == 1
base = types.ModuleType('brasim_corpo'); base.__file__ = AQUI + '/058_brasim.py'; exec(compile('\n'.join(l for l in src if not l.startswith(FORA)), base.__file__, 'exec'), base.__dict__); m = base.m; m.max_tri = 7000; m.atlas = (1024, 1024)
GIRO, KO, ALTO, OV = np.radians(-13), .37, 1.55, []      # ALTO estica o olho para a palpebra fechada virar arco, como na ficha
labio = lambda a: .598 - .010 * np.cos(np.clip(a / .080, 0, 1) * 2 * np.pi)      # labio de cima em onda, como na ficha
boca = lambda a, y, g=0.: (y < labio(a) + g) & (a < g + .080 * np.sqrt(np.clip(1 - (np.clip(.590 - y, 0, 1) / (.076 + g)) ** 2, 0, 1)))
def meia_lua(t):
    """A mesma curva da palpebra fechada do jogo: a tinta do jogo passa por cima e vira o contorno."""
    d = (np.stack([abs(t.x), t.y, t.z], -1) - OV[0]) / KO; u, v = d @ OV[1], d @ OV[2]; s = np.clip((u + .130) / .270, 0, 1); k = np.maximum(4 * s * (1 - s), 0) ** 1.02 * 1.04; c = -.056 + .066 * s; f = c - .066 * k + .82 * .162 * k
    return u, v, (v < f + .004) & (v > f - .052 * k ** .45) & (u > -.120) & (u < .128)
def cara(t):
    a, y, f = abs(t.x), t.y, t.z > .08; t.cor(ESC); t.cor(ESCE, t.z < .06); t.cor(TINTA, f & boca(a, y, .0065)); M = f & boca(a, y); t.cor(BOCA, M); t.cor(GOELA, M & (y > .572)); t.cor(LING, M & ((a / .056) ** 2 + ((y - .518) / .034) ** 2 < 1))
    t.cor(TINTA, f & (abs(y - .592 - .55 * (a - .078)) < .0042) & (a > .072) & (a < .097))
    if OV: u, v, L = meia_lua(t); t.cor(AGUA, f & L)
    return t.img
ANEIS = [(0, .765, .060, .060, .060), (0, .735, .070, .130, .120), (0, .670, .080, .188, .158), (0, .600, .082, .200, .172), (0, .535, .080, .168, .152), (0, .480, .075, .095, .100), (0, .455, .070, .030, .040)]
m.tubo('cabeca', ANEIS, cara, 20, dens=2.2); OL, NO = rv.pousa(m, cara, .102, .650, .035); MED = rv.medidas('brasim', OL, NO, KO, iris=[[170, 244, 232], [80, 208, 192], [24, 104, 100]], longe=4.4); _, _, LA, AL = map(np.array, MED['olho']); LA, AL = LA * np.cos(GIRO) + AL * np.sin(GIRO), (AL * np.cos(GIRO) - LA * np.sin(GIRO)) / ALTO; MED['olho'][2:] = [[round(float(x), 5) for x in v] for v in (LA, AL)]; OV += [V(*x) for x in (MED['olho'][0], *MED['olho'][2:])]
# mandibula: casca rente ao rosto que tapa a boca e escorrega para baixo quando abre
AN = np.array(ANEIS)[::-1]; anel = lambda y: [float(refina.pchip(AN[:, 1], AN[:, i:i + 1], np.array([y]))[0, 0]) for i in (2, 3, 4)]
def pele(x, y): c, rx, rz = anel(y); return c + rz * np.sqrt(max(1 - (x / rx) ** 2, .02))
rv.margem(m); m.osso('queixo', 'cabeca', (0, .600, .075)); W = .092; H = np.linspace(0, 1, 7); LIN = []      # gira no centro do rosto, para escorregar rente a ele
for s in np.linspace(0, 1, 8):
    w = W * (1 if s < .35 else np.sqrt(1 - ((s - .35) / .68) ** 2)); r = []
    for x in w * H: a = float(labio(x)) + .001 + .45 * max(x - .078, 0); y = a + (.484 - a) * s; r.append((x, y, pele(x, y) + .0035 + .009 * s))
    LIN.append(r)
def queixo(t): t.cor(ESC); return t.img
rv.casca(m, 'queixo', LIN, queixo)
CARAS = rv.caras(dict(abre=1.15, bravo=0, boca=.3), feliz=dict(boca=1), triste=dict(abre=1.3, bravo=-.3, boca=0), desconfiado=dict(abre=.8, arco=1, boca=0), dormindo=dict(arco=1, boca=0), piscadinha=dict(boca=.7), ferido=dict(abre=.6, arco=1)); CARAS['neutro'] |= dict(abre=0, arco=1, boca=1)
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cara, MED, CARAS, tudo=True) else 1)
