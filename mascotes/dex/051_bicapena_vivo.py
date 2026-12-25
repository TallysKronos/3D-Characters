"""051 Bicapena com rosto vivo: olho redondo do jogo, bico que fecha (em repouso) e 10 caras. O corpo vem de 051_bicapena.py com o acabamento de refina.py; o original nao muda."""
import os, sys, importlib
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina
refina.liga('051_bicapena', sem=('olho',))
import rosto_vivo as rv
from lowpoly import Mascote
_fino = Mascote.tubo                                                     # os 24 tufos ficam simples; o acabamento redondo vai so para bico, corpo e chifre
def _tubo(s, osso, aneis, pinta, n=8, *a, **k): return (_fino if n > 7 else refina.tubo0)(s, osso, aneis, pinta, n if n > 6 else 7, *a, **k)
Mascote.tubo = _tubo
from lowpoly import V, rampa, uni
base = importlib.import_module('051_bicapena'); m = base.m; TINTA = rampa('120e12')
PRETO, ESC, CLARO = rv.tons(refina, '051_bicapena', base.PRETO_, luz=(14, 14, 16)); VIN, VINE, VINC = rampa('8c5660'), rampa('6c4048'), rampa('a87078')
C, N = V(.100, .728, .150), uni(V(.60, .06, .80))
def cara(t):
    t.cor(PRETO); t.cor(ESC, (t.y < .63) & (t.z > 0)); x, y, f = t.plano(C, N); r = np.hypot(x / 1.02, y); a = abs(t.x)
    ponte = (a < .10) & (t.y > .60) & (t.y < .772) & (t.z > .10); t.cor(VIN, (t.z > .03) & ((f & (r < .088)) | ponte)); t.cor(VINE, f & (r < .088) & (y < -.030 - .35 * x) & (r > .058)); t.cor(VINC, f & (r < .080) & (r > .066) & (y > .030)); return t.img
i = rv.peca(m, base.cara); m.pecas[i]['pinta'] = cara
# o bico de baixo sobe ate encostar no de cima: aberto, volta a posicao da arte
P0, g = V(0, .640, .120), np.radians(-27); R = np.array([[1, 0, 0], [0, np.cos(g), -np.sin(g)], [0, np.sin(g), np.cos(g)]])
for q in m.pecas:
    if q['osso'] == 'bico': q['P'] = (q['P'] - P0) @ R.T + P0
rv.fecha_boca(m, 'bico')
MED = rv.medidas('bicapena', C + N * .004, N, .40, iris=[[34, 28, 36]] * 3, longe=4.4)
CARAS = rv.caras(dict(abre=2.0, bravo=.0, boca=.45, sorriso=.4), feliz=dict(boca=.7), triste=dict(boca=.12), desconfiado=dict(boca=.08), dormindo=dict(boca=.06), bravo=dict(boca=.6))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cara, MED, CARAS) else 1)
