"""040 Avelince bebe com rosto vivo: pipa com cara de gatinha, olho violeta amendoado de pupila fina, boquinha que abre e 10 caras. O corpo vem de 040_avelince_bebe.py com cores chapadas; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
refina.liga('040_avelince_bebe', sem=('olho', 'cor'))
from lowpoly import Mascote, V, rampa, uni
rv.avesso(Mascote)
from voo import *
from vivo import *
PL, PLE, AM, AME, TINTA, BOCA, LING = map(c1, ('f4ebe5', 'd3c0b9', '7c3260', '572442', '1c1018', '962c48', 'ee8494'))
SOMBRA = [(.125, .562), (.30, .590), (.30, .50), (.085, .50)]
riso = lambda a: .5445 - .0085 * np.sin(np.pi * np.clip(a / .026, 0, 1.25))
def cara(t):
    a, y, z = abs(t.x), t.y, t.z; fr = t.n[..., 2] > .02; t.cor(PL); t.cor(PLE, fr & poli(a, y, SOMBRA)); t.cor(PLE, fr & (t.x > 0) & poli(a, y, [(-.01, .84), (.010, .81), (.022, .72), (.004, .66), (-.01, .66)])); t.cor(AM, ~fr); t.cor(AME, ~fr & (y > .60))
    M = fr & (a < .020) & (y < riso(a)) & (y > .5445 - .034 * np.sqrt(np.clip(1 - (a / .020) ** 2, 0, 1))); t.cor(BOCA, M); t.cor(LING, M & (y < .526)); t.cor(AM, fr & (z > .08) & poli(a, y, [(-.01, .556), (.003, .556), (.014, .573), (-.01, .575)])); t.cor(TINTA, fr & (z > .05) & (a < .031) & (abs(y - riso(a)) < .0026)); return t.img
src = open(DEX + '/040_avelince_bebe.py', encoding='utf8').read(); i, j = src.index('def cara(t):'), src.index("molde(m, 'cabeca'")
base, m = corpo('040_avelince_bebe', [(src[i:j], ''), ('(t.img * .78).astype(np.uint8) // 8 * 8', 'AVESSO(t.img)'), ("'a4948c', 'cfbfba', 'f2eae4', 'fffaf6'", "'d3c0b9', 'd3c0b9', 'f4ebe5', 'f4ebe5'"), ("'46203a', '6a2e50', '8a4068', 'a45884'", "'572442', '572442', '7c3260', '7c3260'"), ("'c0a080', 'e4ccac', 'fbecdd', 'fff8ec'", "'e2c8a8', 'e2c8a8', 'fcecda', 'fcecda'"), ('(y < .735 - .22 * (x - .14)), luz=.45)', '(y < .735 - .22 * (x - .14)), luz=.6)'), ('cara, 1.6)', 'cara, 3.)')], tri=6000, cara=cara, AVESSO=avesso(('f4ebe5', 'd3c0b9'), ('7c3260', '572442'))); rv.margem(m)
P = m.pecas[rv.peca(m, cara)]['P']; T = np.array([t for i in range(len(P) - 1) for k in range(P.shape[1] - 1) for t in ((P[i, k], P[i, k + 1], P[i + 1, k + 1]), (P[i, k], P[i + 1, k + 1], P[i + 1, k]))])
def toca(x, y, d=.003):
    a, b, c = T[:, 0], T[:, 1], T[:, 2]; D = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0]); D = np.where(abs(D) > 1e-9, D, np.inf); u = ((x - a[:, 0]) * (c[:, 1] - a[:, 1]) - (y - a[:, 1]) * (c[:, 0] - a[:, 0])) / D; v = ((b[:, 0] - a[:, 0]) * (y - a[:, 1]) - (b[:, 1] - a[:, 1]) * (x - a[:, 0])) / D
    k = np.isfinite(D) & (u > -1e-6) & (v > -1e-6) & (u + v < 1 + 1e-6); return (x, y, float((a[:, 2] + u * (b[:, 2] - a[:, 2]) + v * (c[:, 2] - a[:, 2]))[k].max()) + d)
m.osso('queixo', 'cabeca', (0, .550, .020)); X = np.linspace(0, .024, 5)
def queixo(t): t.cor(PL); t.cor(PLE, poli(abs(t.x), t.y, SOMBRA)); t.cor(TINTA, t.y > riso(abs(t.x)) - .0028); return t.img
rv.casca(m, 'queixo', [[toca(x * (1 - .25 * k * k), float(riso(x)) * (1 - k) + .500 * k) for x in X] for k in (0, .2, .5, .8, 1)], queixo, 3.)
OL, NO = rv.pousa(m, cara, .074, .622, .022); NO = uni(NO * V(.8, .3, 1)); KO = .36; LA, AL = eixos(NO, 9, 1.05); MED = olho(rv.medidas('avelinceBebe', OL, NO, KO, iris=[[214, 146, 246], [160, 76, 212], [88, 30, 128]], longe=4.4), LA, AL)
CARAS = rv.caras(dict(abre=1.25, bravo=.12, pupila=.62, boca=0), feliz=dict(boca=.5), animado=dict(boca=.9, pupila=.9), bravo=dict(boca=.5, pupila=.5), assustado=dict(boca=.8, pupila=.45), triste=dict(boca=.1), ferido=dict(boca=.5))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, tudo=True))
