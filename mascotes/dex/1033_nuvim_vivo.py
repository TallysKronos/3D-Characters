"""1033 Nuvim, bebe: nuvenzinha de petalas que flutua numa bolha de nectar e se esconde atras dos proprios bracos. Timido. Nome e numero provisorios.
O volume mora em nuvim_corpo.py; cores, olho e movimento da familia em nectar_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from nectar_vivo import *
import nuvim_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Nuvim', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 345, 0), 0), ('cabeca', 'quadril', (0, 288, 0), 0), ('b1', 'cabeca', (160, 262, -40), 1), ('b2', 'b1', (138, 312, 64), 1), ('mao', 'b2', (92, 298, 98), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
VISOR = [(81 * np.cos(x), 218 - 69 * np.sin(x)) for x in np.linspace(0, np.pi / 2, 12)] + [(-1, 149), (-1, 239), (4, 236), (14, 230), (27, 223), (42, 218), (58, 216), (72, 217)]
def la_(t):
    a, Y, z = P_(A, t); a = abs(a); n = t.n; t.cor(CR); t.cor(CRE, (n[..., 1] < -.34) | (n[..., 1] < -.05) & (z < -20) & (Y > 236)); vinco(t, ('topo', 'rosto', 'miolo', 'bochecha', 'queixo', 'ladob', 'trasl', 'fundol', 'tras', 'fundo'), w=2); t.cor(CRC, (np.hypot((a - 84) / 24, (Y - 116) / 13) < 1) | (np.hypot((a - 20) / 30, (Y - 104) / 9) < 1) & (z > 0) | (np.hypot((a - 140) / 15, (Y - 190) / 15) < 1) | (np.hypot(a / 40, (Y - 204) / 17) < 1) & (z < -60))
    f = z > 30; v = poli(a, Y, VISOR) & f; t.cor(PRE, v)
    for i in range(3): x, y = 97 + 13 * i, 219; d = (a - x) + (Y - y) * .30; t.cor(c1('ff5f98'), f & (abs(d) < 3.6) & (abs(Y - y) < 11.5))
    return t.img
FO = dict(botao=u1('cabeca', liso(c1('ff85b6'), RSE, -.2, BCO, .955), 1.), braco=(('b1', 'b2'), (.45,), liso(RX, RXE, -.30, RXC, .95), 1.), punho=u1('mao', liso(RX, RXE, -.30, RXC, .93), 1.1), vidro=u1('quadril', vidro_(A, mc.VID, lambda g: 318 + 7 * np.cos(np.radians(g * 6)), [(-36, 352, 9, 15, -24), (-20, 377, 7, 5, 30)], [(34, 352, 12), (214, 350, 12)]), 1.6))
PL = A.monta(m, mc.TRI, lambda *q: 'cabeca', dict(la=(la_, 1.5)), FO)
M = Flor(m, .055, {}); BR = lambda x=0, y=0, z=0, u=0, v=0, w=0: {**lados('b1', (x, y, z)), **lados('b2', (u, v, w))}; fofo = lambda y, x=0, z=0: {**D_('cabeca', 0, y, 0), 'cabeca': (x, 0, z)}
def golpe(Z):                                                              # encolhe a nuvem, junta os punhos e se atira de cabeca
    arma = {**M.no, 'salto': .035, 'pos': (0, 0, -.07), 'quadril': (-15, 0, 0), **fofo(-.045, -6), **BR(-8, -14, 0, 0, -10)}; vai = {**M.no, 'salto': .075, 'pos': (0, 0, .16), 'quadril': (24, 0, 0), **fofo(.030, 10), **BR(10, 26, 10, 6, 22)}
    return cena((0, Z), (.28, arma), (.40, {**arma, **fofo(-.052, -8), 'pos': (0, 0, -.082)}), (.58, vai), (.69, {**vai, 'pos': (0, 0, .13), 'quadril': (12, 0, 0), **fofo(-.020, 2)}), (.84, {**M.no, 'salto': .05, 'pos': (0, 0, .03), 'quadril': (-4, 0, 0), **fofo(.010)}), (1, Z))
Z = M.clipes(dict(espera=2.4, andar=1.0, ataque=1.1, dano=.8, vitoria=1.3, queda=1.6), golpe, lambda t, f: {**D_('cabeca', 0, .005 * S(t, 1, -.1), 0), **BR(2 * f * S(t, 1, -.1), 2.5 * f * S(t, 1, 0), 2 * f * S(t, 1, -.05), 0, 3 * f * S(t, 1, -.18), 0)}, dor={**BR(-10, 24, 16, 0, 20, 10)}, festa=lambda t, h: {**D_('cabeca', 0, .020 * S(t, 2) * h, 0), **BR(-6 * h, 22 * h, 26 * h, 0, 26 * h, 10 * h)}, murcha={**D_('cabeca', 0, -.045, .010), 'cabeca': (9, 0, 9), 'quadril': (4, 0, 8), **BR(4, 8, -8, 6, -6, 0)})
# natural: tapa a viseira com os dois punhos, espia por cima e solta. reacao (pingo da folha): ergue os bracos para aparar a gota
TAPA = {**BR(-38.7, -1.8, -27.5, 47.2, 23.7, 1), **dpar('b1', -.032, -.003, .055), **dpar('mao', -.001, -.031, .032)}; PEGA = {**BR(-76, 8, -27.6, 32.9, 30.4, 71.6), **dpar('b1', -.028, -.007, .050), **dpar('mao', -.001, -.016, .038)}      # medidas por busca: punho por fora da nuvem
tapa = {**fofo(-.022, 9), 'quadril': (3, 0, 0), 'salto': -.012, **TAPA}
M.gesto('natural', 72, (8, {**fofo(.010, -3), **BR(-4, 4)}), (20, {**tapa, 'cabeca': (6, 0, 0)}), (32, tapa), (38, {**tapa, 'cabeca': (9, -7, 0)}), (45, {**tapa, **fofo(-.002, -4, 3), **vezes(TAPA, .55)}), (53, {**tapa, **fofo(-.026, 11), **vezes(TAPA, 1.03)}), (64, {**fofo(.012, -2), **BR(4, 4)}))
pega = {**fofo(.018, -13), 'salto': .020, **PEGA}
M.gesto('reacao', 36, (4, {**fofo(-.018, 4), **BR(6, 0)}, 'bate'), (13, pega), (18, {**pega, **fofo(.010, -11)}, 'bate'), (23, {**pega, **fofo(.020, -14)}), (30, {**fofo(-.006, 2), **BR(-6, 0)}))
OC, NO = plano_o(A, PL['la'], 33.5, 195, 12, 18); rv.separa_forro(m); rv.margem(m); pinta, MED = olho_p(m, 'nuvim', 'cabeca', OC, uni(NO * [.9, .6, 1]), 11.8 * K, 17.5 * K)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_p(0.), folga=2))
