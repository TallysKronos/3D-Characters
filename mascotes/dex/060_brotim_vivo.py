"""060 Brotim com rosto vivo: casulo de folha com olho de botao preto e oval, sem branco, boquinha que abre e 10 caras. O corpo vem de 060_brotim.py sem o rosto antigo; o original nao muda."""
import os, sys, types, io, contextlib
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
refina.liga('060_brotim', sem=('olho', 'cor'))
from lowpoly import Mascote, V, rampa, uni
rv.avesso(Mascote)
from voo import *
from feras import *
c1 = lambda h: rampa(h); CR, CRE, TINTA, BOCA, LING = map(c1, ('fdf1d5', 'e5cfa8', '100c14', 'a83440', 'f08c90'))
src = open(AQUI + '/060_brotim.py', encoding='utf8').read().split('\n'); FORA = ("m.tubo('corpo', [(0, .425, .195",); assert sum(l.startswith(FORA) for l in src) == 1
base = types.ModuleType('brotim_corpo'); base.__file__ = AQUI + '/060_brotim.py'; exec(compile('\n'.join(l for l in src if not l.startswith(FORA)), base.__file__, 'exec'), base.__dict__); m = base.m; m.max_tri = 7500; m.atlas = (1024, 1024)
riso = lambda a: .247 - .011 * np.cos(np.pi * np.clip(a / .026, 0, 1) / 2)      # sorriso em u
def cara(t):
    a, y = abs(t.x), t.y; f = t.z > .2; t.cor(CR); t.cor(CRE, y > .372 - .6 * a * a); M = f & (a < .021) & (y < riso(a)) & ((a / .021) ** 2 + ((y - .240) / .021) ** 2 < 1); t.cor(BOCA, M); t.cor(LING, M & (y < .228)); t.cor(TINTA, f & (a < .026) & (abs(y - riso(a)) < .0030)); t.cor(TINTA, f & poli(a, y, [(.099, .310), (.110, .300), (.1215, .3275), (.112, .318)])); return t.img      # o ultimo e o cilio
m.tubo('corpo', [(0, .425, .195, .070, .060), (0, .395, .195, .130, .110), (0, .335, .190, .185, .150), (0, .270, .190, .196, .160), (0, .215, .190, .165, .140), (0, .180, .190, .090, .080)], cara, 18, dens=2.4)
def toca(x, y, d):
    with contextlib.redirect_stdout(io.StringIO()): p, n = rv.pousa(m, cara, abs(x), y, .010)
    q = V(*p) + V(*n) * d; return (q[0] if x >= 0 else -q[0], q[1], q[2])
rv.margem(m)
# olho de botao: uma folha oval rente a pele, sem espessura (nao ganha contorno). O jogo desenha o olho so dentro dela; a iris e maior que a folha e a enche de preto, sem branco nem palpebra.
# o arquinho do olho fechado ja vem pintado na folha: some embaixo do preto e aparece quando o olho fecha (arco=0 joga a linha do jogo para fora da folha)
OL, NO = rv.pousa(m, cara, .092, .284, .028); KO = .60; MED = rv.medidas('brotim', OL, NO, KO, iris=[[44, 34, 48], [22, 16, 26], [12, 8, 16]], longe=4.4); _, _, LA, AL = map(np.array, MED['olho']); CE = V(*OL) + V(*NO) * .0022; MED['olho'][0] = [round(float(x), 5) for x in CE - KO * AL * .010]
def olho(t): d = t.p - CE; x, y = d @ LA, d @ AL; t.cor(rampa('fffff0')); t.cor(TINTA, (abs(x) < .0185) & (abs(y - .006 + 24 * x * x) < .0036)); return t.img
m.placa('corpo', [CE + LA * .0225 * np.cos(g) + AL * .037 * np.sin(g) for g in np.linspace(0, 2 * np.pi, 25)[:-1]], olho, olha=tuple(NO), par=True, dens=4.)
# boquinha: outra folha, no osso do queixo, que tapa a boca pintada e desce
ZB = toca(0, .236, 0)[2]; m.osso('queixo', 'corpo', (0, .245, ZB - .085)); X = np.linspace(0, .026, 6)
def queixo(t): t.cor(CR); t.cor(TINTA, (t.y > riso(abs(t.x)) - .0034)); return t.img
rv.casca(m, 'queixo', [[toca(x * (1 - .25 * k * k), float(riso(x)) * (1 - k) + .206 * k, .0024) for x in X] for k in (0, .12, .35, .65, 1)], queixo, 4.)
CARAS = rv.caras(dict(abre=2.0, bravo=0), feliz=dict(boca=.6, arco=0), animado=dict(boca=.9), triste=dict(bravo=-.5), desconfiado=dict(abre=.8, olharX=0, baixo=0), dormindo=dict(arco=0), piscadinha=dict(boca=.4, arco=0), ferido=dict(abre=.8, baixo=0))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', olho, MED, CARAS) else 1)
