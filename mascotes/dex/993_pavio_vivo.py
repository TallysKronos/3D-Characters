"""993 Pavio, bebe: coelhinho de cera medroso que derrete numa poca, orelhas caidas ate o chao, maos juntas no peito e um pavio aceso na cabeca. Sem boca aberta. Numero provisorio.
O volume mora em pavio_corpo.py; cores, olho e gestos da familia em cera_vivo.py. Os tracos de tremor do desenho sao efeito e nao estao na malha."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from cera_vivo import *
import pavio_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Pavio', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 484, -10), 0), ('tronco', 'quadril', (0, 440, 0), 0), ('cabeca', 'tronco', (0, 372, 6), 0), ('orelha', 'cabeca', (44, 244, -6), 1), ('orelhap', 'orelha', (112, 350, -20), 1), ('braco', 'tronco', (84, 436, 56), 1), ('mao', 'braco', (56, 396, 104), 1), ('pavio', 'cabeca', (0, 200, 6), 0), ('chama', 'pavio', (13, 142, 2), 0), ('chamap', 'chama', (12, 84, 2), 0)): m.osso(n_, pai, p(*c), *([True] if d else []))
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'braco': return 'braco' if Y > 420 else 'mao'
    if nome == 'orelha': return 'orelha' if Y < 350 else 'orelhap'
    if nome == 'cranio': return 'cabeca'
    return 'cabeca' if nome == 'manto' and Y < 330 else 'quadril' if Y > 425 else 'tronco'
def pele(t):
    a, Y, z = t.x / K, A.chao - t.y / K, t.z / K; f = t.eh('cranio') & (z > 40); t.cor(CE); t.cor(CEE, (t.n[..., 1] < -.38) | (t.oc > .60)); t.cor(CEE, t.eh('peito') & (z > 0)); t.cor(SO, t.eh('peito') & (Y < 404) & (a > 34)); t.cor(CE, t.eh('peito') & (np.hypot(a / 62, (Y - 470) / 52) < 1))
    t.cor(RO, f & (abs(((a - Y * .3) % 9) - 4.5) < 3.2) & (np.hypot((a - 70) / 15, (Y - 340) / 6.5) < 1)); arco_(t, a, Y, 357, 11, 1.7, f, .62)
    t.cor(CEE, (a > 97 - .20 * (Y - 262)) & (Y > 262) & (z > -20)); w = (a - 24) / 56; t.cor(TR, f & (abs(Y - 248 - 40 * np.clip(w, 0, 1) ** 1.5) < 3.4 - 1.6 * abs(2 * w - 1)) & (w > 0) & (w < 1)); return t.img
def orelha(t): Y, z = A.chao - t.y / K, t.z / K; t.cor(CE); t.cor(CEE, (t.n[..., 1] < -.42) | ((t.n[..., 0] < .12) & (z > -60) & (Y > 268))); return t.img
FO = dict(poca=u1('quadril', cera_(-.30), .9), pavio=(('cabeca', 'pavio'), (.25,), lambda t: (t.cor(CE), t.cor(CEE, t.n[..., 0] > .6), t.cor(PV, t.v > .50 + .06 * abs((t.u * 5) % 1 - .5)), t.cor(PVE, (t.v > .56) & (t.n[..., 0] > .45)), t.img)[-1], 1.2), chama=(('chama', 'chamap'), (.45,), chama_, 1.4))
PL = A.monta(m, mc.TRI, osso, dict(corpo=(pele, 1.6), orelha=(orelha, 1.), braco=(cera_(-.35), 1.1)), FO); M = Maquina(m)
F_ = lambda x, z=0, k=1.4: {'chama': (x, 0, z), 'chamap': (x * k, 0, z * k)}; O_ = lambda x, z, x2=0, z2=0: {**lados('orelha', (x, 0, z)), **lados('orelhap', (x2, 0, z2))}; B_ = lambda x, y=0, z=0, m_=(0, 0, 0): {**lados('braco', (x, y, z)), **lados('mao', m_)}
AF = lambda y, z=0: {'@~cabeca': desliza(0, y, z), '@~orelhap_E': desliza(0, -y * .95, 0), '@~orelhap_D': desliza(0, -y * .95, 0)}      # a cabeca afunda ou sobe e a ponta da orelha fica no chao
treme = lambda t, k=9: 1.1 * S(t, k)
espera = lambda t: {'tronco': (1.5 * S(t), 0, 0), 'cabeca': (2 * S(t, 1, -.12), 0, 2 * S(t, 1, .2) + treme(t)), **AF(-.006 - .006 * S(t), 0), **O_(0, 1.5 + 1.5 * S(t, 1, -.2), 0, 1.5 * S(t, 1, -.3)), **B_(-2 * S(t, 1, -.1), 0, treme(t, 9)), **F_(4 * S(t, 2, .1), 7 * S(t, 3))}; Z = espera(0)
def andar(t): k = .5 - .5 * np.cos(2 * np.pi * t); return {'pos': (0, 0, .05 * S(t, 1, .1)), 'tronco': (10 * k - 2, 0, 3 * S(t)), 'cabeca': (4 - 8 * k, 0, -3 * S(t)), **AF(-.018 + .030 * k, .02 * k), **O_(6 - 16 * k, 3 + 5 * k, -6 * k, 3), **B_(-8 * k), **F_(-16 - 6 * S(t, 2), 5 * S(t, 2, .2))}      # escorrega: encolhe, estica e puxa a poca
arma = {'pos': (0, 0, -.05), 'tronco': (-14, 0, 0), 'cabeca': (-16, 0, 0), **AF(-.030, -.02), **O_(10, 10, 6, 6), **B_(-14), **F_(14)}; sopra = {'pos': (0, 0, .09), 'tronco': (11, 0, 0), 'cabeca': (19, 0, 0), **AF(.020, .03), **O_(-12, 18, -8, 10), **B_(4), **F_(46)}
ataque = cena((0, Z), (.28, arma), (.38, {**arma, 'cabeca': (-20, 0, 0)}), (.49, sopra), (.59, {**sopra, 'cabeca': (16, 0, 0), **F_(10)}), (.76, {'tronco': (-5, 0, 0), 'cabeca': (6, 0, 0), **AF(-.030, 0), **O_(8, -2), **B_(-8), **F_(-12)}), (1, Z))
dano = cena((0, Z), (.13, {'pos': (0, 0, -.08), 'tronco': (-16, 10, 5), 'cabeca': (-14, 12, 9), **O_(-14, 22, -10, 14), **B_(-22), **F_(30, 12)}, 'bate'), (.36, {'pos': (0, 0, -.06), 'tronco': (8, 0, -3), 'cabeca': (20, 0, -6), **AF(-.045, 0), **O_(6, -3), **B_(-16), **F_(-24, -8)}), (.60, {'pos': (0, 0, -.03), 'tronco': (4, 0, 3), 'cabeca': (10, 0, 5), **AF(-.030, 0), **B_(-10), **F_(10, 6)}), (1, Z))
def vitoria(t): h = abs(S(t, 1)); g = 1 - h; return {**Z, 'tronco': (-4 * h, 0, 7 * S(t)), 'cabeca': (-8 * h, 0, 7 * S(t, 1, -.06)), **AF(.022 * h - .020 * g, 0), **O_(0, 6 + 15 * h, 0, 8 * h), **B_(-26 * h, 0, 0, (-16 * h, 0, 0)), **F_(-6 * h, 12 * S(t, 2))}
fim = {'tronco': (9, 0, 2), 'cabeca': (15, 6, 4), **AF(-.070, .02), **O_(-10, 10, -4, 8), **B_(10), **F_(38, 26, 1.8)}
queda = cena((0, Z), (.10, {'tronco': (-12, 0, 4), 'cabeca': (-12, 0, 6), **O_(-10, 16), **B_(-18), **F_(24)}, 'bate'), (.30, {'tronco': (2, 0, -5), 'cabeca': (4, 0, -9), **AF(-.02, 0), **O_(0, 4), **F_(-10, -10)}), (.52, {**fim, 'cabeca': (20, 6, 5)}, 'cai'), (.60, {**fim, 'cabeca': (12, 6, 3), **AF(-.062, .02)}, 'bate'), (.72, fim), (1, fim))
M.faz(dict(espera=2.6, andar=1.1, ataque=1.2, dano=1., vitoria=1.3, queda=2.1), espera=espera, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda)
# natural: leva as maos para perto da chama e as orelhas derretem um pouco. reacao (vento frio): cobre o pavio com as orelhas e espreita pela fresta
maos = {**B_(-44, 52, 0, (-12, 10, 0)), **{f'@~braco_{e}': desliza((.034 if e == 'E' else -.034), .022, .040) for e in 'ED'}}; aquece = {'tronco': (4, 0, 0), 'cabeca': (15, 0, 0), **AF(-.022, 0), **maos}; mole = {**O_(0, 5, 0, 7), **{f'@~orelhap_{e}': desliza((.010 if e == 'E' else -.010), -.026, 0) for e in 'ED'}}
M.gesto('natural', 72, (6, {'cabeca': (-6, 0, 0), **B_(4)}), (14, {'cabeca': (8, 0, 0), **B_(-18, 0, 5, (-10, 0, 0))}), (28, {**aquece, **O_(0, 2)}), (40, {**aquece, **mole, 'cabeca': (17, 0, 4), **F_(-6, 4)}), (46, {**aquece, **mole, 'cabeca': (17, 0, -3), **F_(-6, -4)}), (60, {'cabeca': (4, 0, 0), **B_(-10), **O_(0, 3, 0, 4)}))
cobre = {'tronco': (5, 0, 0), 'cabeca': (9, 0, 0), **AF(-.030, 0), **{f'orelha_{e}': (0, 0, 122 if e == 'E' else -122) for e in 'ED'}, **lados('orelhap', (0, 0, 84)), **B_(-14, 0, 0, (-8, 0, 0)), **F_(0, -8, 1.8)}
M.gesto('reacao', 36, (4, {'cabeca': (-3, 14, 0), **O_(0, 16, 0, 4), **F_(0, 26)}), (9, {'cabeca': (2, 8, 0), **O_(0, 62, 0, 34), **F_(0, 18)}), (16, cobre), (24, {**cobre, 'cabeca': (9, 8, 3)}), (31, {'cabeca': (3, 0, 0), **O_(0, 34, 0, 8)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_c(m, A, PL, 'corpo', 'pavio', 47, 303, 22, 31, oval=True, solta=(.7, .5, 1.3), longe=4.6)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_c(-.62, 1.75, -.7, .62), folga=2))
