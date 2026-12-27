"""989 Tampim, bebe: sininho carmim que flutua, um olho amarelo enorme e uma haste listrada com tampa. Sem boca. Numero provisorio.
O volume mora em tampim_corpo.py; cores, olho e movimento da familia em campanula_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from campanula_vivo import *
import tampim_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Tampim', (1024, 1024), 15000, min_tri=300)
for n_, pai, c in (('quadril', None, (0, 310, 0)), ('cabeca', 'quadril', (0, 310, 0)), ('argola', 'cabeca', (0, 162, 0)), ('haste1', 'cabeca', (66, 214, -34)), ('haste2', 'haste1', (150, 148, -98)), ('tampa', 'haste2', (112, 62, -124))): m.osso(n_, pai, p(*c))
ouro = ouro_a(A, 'aro')
def aro(t):                                                                # as frestas do aro
    ouro(t); a, Y = t.x / K, A.chao - t.y / K
    for x in (-90, 86): d = np.maximum(abs(a - x) - 13, 0); d = np.hypot(d, Y - 366 + (a - x) * .06 * np.sign(x)); t.cor(PRE, d < 6.5); t.cor(ORE, d < 4)
    return t.img
FO = dict(cupula=u1('cabeca', lata_(VC, VCE, VCL), 1.2), aro=u1('cabeca', aro), forro=u1('cabeca', escuro_i, .5), orla=u1('cabeca', duo(PRE, PRE), .4), gola=u1('cabeca', ouro_a(A, 'gola')), argola=u1('argola', ouro_a(A, 'argola')), haste=(('haste1', 'haste2'), (.52,), listras_(4.5), 1.), chapeu=u1('tampa', ouro_a(A, 'chapeu')), presilha=u1('cabeca', duo(OR, ORE), .5))
A.monta(m, mc.TRI, None, {}, FO); M = Maquina(m); T0 = -9
def H(x=0, z=0, b=None, t=0, r=0., g=0.):                                  # haste: giro da raiz, do meio e da tampa; r = quanto ela se recolhe, 0..1
    b = b or (x * 1.3, 0, z * 1.3); return {'haste1': (x, 0, z), 'haste2': b, 'tampa': (t, 0, 0), 'argola': (g, 0, 0), '@~haste1': desliza(-.090 * r, -.075 * r, .058 * r), '@~haste2': desliza(-.055 * r, -.070 * r, .040 * r)}
espera = lambda t: {'quadril': (T0 + 3 * S(t, 1, .2), 5 * S(t, 1, .3), 3 * S(t)), 'salto': .10 + .030 * S(t), **H(5 * S(t, 1, -.1), 4 * S(t, 1, -.2), t=-6 * S(t, 1, -.3), g=8 * S(t, 1, -.15))}; Z = espera(0)
andar = lambda t: {'quadril': (T0 + 8 + 15 * S(t), 0, 5 * S(t, 1, .25)), 'salto': .08 + .07 * abs(S(t, 1, .25)), **H(-14 * S(t, 1, -.12), 5 * S(t, 1, .1), t=10 * S(t, 1, -.2), g=-26 * S(t, 1, -.1))}      # badala para a frente e para tras
arma = {'quadril': (-42, 0, 0), 'pos': (0, 0, -.12), 'salto': .30, **H(26, 0, t=14, g=34)}; bate_ = {'quadril': (24, 0, 0), 'pos': (0, 0, .24), 'salto': 0., **H(-34, 0, t=-20, g=-44)}
ataque = cena((0, Z), (.26, arma), (.36, {**arma, 'quadril': (-47, 0, 0), 'salto': .33}), (.45, bate_, 'cai'), (.52, {**bate_, 'quadril': (13, 0, 8), 'salto': .05, **H(18, 0, t=10, g=30)}, 'bate'), (.60, {**bate_, 'quadril': (19, 0, -6), **H(-14, 0, g=-24)}), (.80, {'quadril': (-14, 0, 0), 'pos': (0, 0, .08), 'salto': .13, **H(6, 0, g=10)}), (1, Z))
dano = cena((0, Z), (.13, {'quadril': (-32, 16, 18), 'pos': (0, 0, -.16), 'salto': .16, **H(-20, -18, r=.3, g=30)}, 'bate'), (.30, {'quadril': (-6, 8, -20), 'pos': (0, 0, -.16), 'salto': .06, **H(20, 16, r=.8, g=-26)}), (.50, {'quadril': (6, -6, 14), 'pos': (0, 0, -.10), 'salto': .05, **H(-8, -8, r=.7, g=18)}), (.68, {'quadril': (-4, 0, -8), 'pos': (0, 0, -.05), 'salto': .08, **H(4, 4, r=.3)}), (1, Z))
def vitoria(t): w = t * t * (3 - 2 * t); k = np.sin(np.pi * t); return {'quadril': (T0 - 6 * k + 3 * S(0, 1, .2), 360 * w + 5 * S(0, 1, .3), 12 * S(t, 2) * k), 'salto': .10 + .24 * k, **H(-14 * k, 16 * S(t, 3) * k, t=20 * k * S(t, 3), g=30 * S(t, 4) * k)}
fim = {'quadril': (-6, 14, 66), 'pos': (.05, 0, 0), 'salto': 0, **H(6, 34, b=(0, 0, 40), t=20, r=.2, g=20)}
queda = cena((0, Z), (.10, {'quadril': (-26, 8, -14), 'salto': .20, **H(-16, -10)}, 'bate'), (.26, {'quadril': (8, -8, 16), 'salto': .08, **H(12, 10)}), (.44, {**fim, 'quadril': (-4, 8, 50), 'salto': .06}, 'cai'), (.55, {**fim, 'quadril': (-6, 14, 72)}, 'cai'), (.63, {**fim, 'quadril': (-6, 14, 60), 'salto': .02, **H(-8, 20, b=(0, 0, 20), t=-10, r=.2, g=-20)}, 'bate'), (.74, fim), (1, fim))
M.faz(dict(espera=2.6, andar=.9, ataque=1.1, dano=.9, vitoria=1.5, queda=1.9), espera=espera, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda)
# natural: espia por baixo do proprio aro, gira o olho para tras e sobe um palmo. reacao (som metalico): recolhe a haste em dois segmentos e fica imovel
espia = {'quadril': (40, 0, 0), 'salto': .02, 'pos': (0, 0, -.06), **H(-26, 0, t=-16, g=-30)}
M.gesto('natural', 72, (6, {'quadril': (-8, 0, 0), 'salto': .03, **H(6, 0)}), (14, espia), (20, {**espia, 'quadril': (43, 10, 5)}), (31, {'quadril': (-2, -92, 0), 'salto': .02, **H(8, 14, g=16)}), (40, {'quadril': (-10, -26, 6), 'salto': .20, **H(-12, 10, t=-8, g=-12)}, 'bate'), (46, {'quadril': (-10, -22, 7), 'salto': .21, **H(-10, 8, t=-8, g=-8)}), (60, {'quadril': (4, 6, -2), 'salto': .05, **H(6, -4)}))
quieto = {'quadril': (T0 * -.6, 14, 0), 'salto': -.075, **H(0, 0, b=(0, 0, 0), t=0, r=1.)}
M.gesto('reacao', 36, (4, {'quadril': (-3, 12, 3), 'salto': .03, **H(-4, 3, g=8)}), (10, {**quieto, 'salto': -.03, **H(2, 3, r=.5)}, 'reto'), (16, quieto, 'bate'), (25, quieto), (31, {'quadril': (0, 6, 0), 'salto': -.02, **H(-6, 0, r=.25)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = globo(m, A, 'tampim', 0, 279, 64, 54, mc.ZO, volta='b8284a')
if __name__ == '__main__': sys.exit(grava_c(m, __file__, pinta, MED, caras_s(0.), folga=2))
