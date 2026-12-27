"""1005 Cisco, bebe: fiapo de fuligem que flutua, corpo e cauda numa pele so, franja creme, topete em gancho e orelhas de gato. Timido. Sem boca. Numero provisorio.
O volume mora em cisco_corpo.py; cores, olho e gestos da familia em fumaca_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from fumaca_vivo import *
import cisco_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Cisco', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 300, -6), 0), ('cabeca', 'quadril', (0, 290, -4), 0), ('cauda1', 'quadril', (24, 356, -22), 0), ('cauda2', 'cauda1', (16, 432, -6), 0), ('franja', 'cabeca', (0, 243, 0), 0), ('topete', 'franja', (0, 108, -4), 0), ('orelha', 'franja', (92, 150, -18), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def corpo_(t): a, Y, z = P_(A, t); t.cor(FU); t.cor(FUE, (t.n[..., 1] < -.45) | (t.n[..., 0] > .62) & (Y > 250)); t.cor(FUE, (Y < 296 - 40 * np.clip(-z / 160, 0, 1)) & (z < 20)); t.cor(FUF, (z > 0) & (((a / 150) ** 2 + ((Y - 228) / 88) ** 2) < 1)); return t.img
FO = dict(corpo=(('cabeca', 'cauda1', 'cauda2'), corte(A, 'corpo', (18, 342, -18), (8, 438, 0)), corpo_, 1.3), franja=u1('franja', franja_, .9), topete=u1('topete', creme_, .8), orelha=u1('orelha', orelha_, 1.))
A.monta(m, mc.TRI, None, {}, FO); M = Fiapo(m)
T_ = lambda a, b, ya=0, yb=0, za=0, zb=0: {'cauda1': (a, ya, za), 'cauda2': (b, yb, zb)}; O_ = lambda x, z=0: lados('orelha', (x, 0, z)); TO = lambda x, z=0: {'topete': (x, 0, z)}; som = lambda *D: M.soma(D[0], D[1]) if len(D) == 2 else som(M.soma(D[0], D[1]), *D[2:])
mexe = lambda t, f=1.: {**T_(3 * f * S(t, 1, -.12), 4 * f * S(t, 1, -.22), za=3 * f * S(t, 1, -.05), zb=5 * f * S(t, 1, -.18)), **O_(1.5 * f * S(t, 1, -.1)), **TO(3 * f * S(t, 1, -.2), 4 * f * S(t, 1, -.12))}
esp = lambda t: {'pos': (.006 * S(t, 1, .2), .020 + .012 * S(t), 0), 'quadril': (1.5 * S(t, 1, .1), 0, 1.5 * S(t, 1, .25)), 'cabeca': (-1.5 * S(t, 1, -.1), 4 * S(t, 1, .3), 0), **mexe(t)}; Z = esp(0)
andar = lambda t: {'pos': (.012 * S(t), .030 + .014 * S(t, 2), 0), 'quadril': (12, 5 * S(t, 1, .2), 5 * S(t)), 'cabeca': (-6, -4 * S(t, 1, .2), -2 * S(t)), **M.soma(T_(16, 12), mexe(t, 2.6))}
def golpe():                                                               # recolhe a cauda como mola e se atira de testa, com a ponta chicoteando atras
    mola = {'pos': (0, .010, -.10), 'quadril': (-14, 0, 0), 'cabeca': (6, 0, 0), **T_(-26, -30), **O_(-14, -6), **TO(16)}; vai = {'pos': (0, .050, .19), 'quadril': (24, 0, 0), 'cabeca': (8, 0, 0), **T_(38, 34), **O_(-18), **TO(-30)}
    return cena((0, Z), (.30, mola), (.42, {**mola, 'pos': (0, .004, -.12), **T_(-30, -36)}), (.58, vai), (.69, {**vai, 'pos': (0, .040, .15), 'quadril': (10, 0, 0), **T_(10, -16), **TO(14)}), (.84, {'pos': (0, .024, .04), 'quadril': (-4, 0, 0), **T_(-6, -12), **TO(-6)}), (1, Z))
susto = {'pos': (.01, .055, -.10), 'quadril': (-18, 12, 10), 'cabeca': (-8, -8, 4), **T_(-20, 22, zb=10), **O_(-20, -10), **TO(-24, 8)}
dano = cena((0, Z), (.15, susto, 'bate'), (.38, {'pos': (-.01, .012, -.08), 'quadril': (8, -8, -8), 'cabeca': (6, 6, -4), **T_(14, -18), **O_(8), **TO(16, -6)}), (.62, {'pos': (0, .024, -.03), 'quadril': (-2, 3, 4), **T_(-5, 8), **TO(-6)}), (1, Z))
def vitoria(t): h = max(0., S(t, 2)); return {'pos': (.03 * S(t), .030 + .075 * h, 0), 'quadril': (-5 * h, 16 * S(t, 1, .1), 12 * S(t)), 'cabeca': (-5 * h, 0, -5 * S(t, 1, -.1)), **T_(-10 * h, -14 * h, za=10 * S(t, 1, -.1), zb=16 * S(t, 1, -.2)), **O_(-6 * h, 6 * h), **TO(-14 * S(t, 2, -.1), 10 * S(t, 1, -.15))}
murcha = {'pos': (0, .004, .02), 'quadril': (14, 0, 16), 'cabeca': (10, 0, 8), **T_(4, 0, za=-34, zb=-20), **O_(22, 8), **TO(38, -10)}
queda = cena((0, Z), (.12, susto, 'bate'), (.34, {'pos': (0, .07, -.03), 'quadril': (4, 0, -8), **T_(8, 10), **TO(10)}), (.58, {**murcha, 'pos': (0, -.002, .02)}, 'cai'), (.68, {**murcha, 'pos': (0, .012, .02), 'quadril': (12, 0, 13)}, 'bate'), (.78, murcha), (1, murcha))
M.faz(dict(espera=2.4, andar=.9, ataque=1.0, dano=.8, vitoria=1.2, queda=1.7), espera=esp, andar=andar, ataque=golpe(), dano=dano, vitoria=vitoria, queda=queda)
# natural: baixa a franja sobre os olhos e enrola a base ate ficar quase redondo. reacao (sopro): estica a ponta para onde a corrente vai e volta
FR = lambda y, z=0., x=0.: {'@~franja': (0, y, z, 0, 1), 'franja': (x, 0, 0)}
bola = {'pos': (0, .008, 0), 'quadril': (3, 0, 0), 'cabeca': (21, 0, 0), **FR(0, .009, 12), **T_(-44, -52, 0, 20), **O_(20, -14), **TO(14)}
M.gesto('natural', 72, (7, {'pos': (0, .010, 0), 'cabeca': (-4, 0, 0), **T_(6, 8), **TO(-6)}), (14, {'cabeca': (4, 8, 0), **FR(0, 0, 4), **T_(-8, -10), **O_(6)}), (28, {**bola, 'cabeca': (12, 6, 0), **FR(0, .006, 8), **T_(-34, -36, 0, 10)}), (40, bola), (46, {**bola, 'cabeca': (21, -5, 0)}), (58, {'pos': (0, .004, 0), 'cabeca': (2, -8, 0), **FR(0, 0, 5), **T_(-12, -10), **O_(4), **TO(-8)}), (66, {**T_(4, 6), **TO(4)}))
sopro = {'pos': (.016, .012, -.02), 'quadril': (0, 0, -14), 'cabeca': (0, -14, 6), **T_(6, 4, 0, 0, 52, 62), **O_(0, -10), **TO(0, -26)}
M.gesto('reacao', 36, (4, {'cabeca': (-2, 16, 4), **TO(0, -8)}), (10, {**sopro, **T_(4, 2, 0, 0, 26, 24), **TO(0, -18)}), (16, sopro), (21, {**sopro, **T_(6, 4, 0, 0, 46, 54), **TO(0, -16)}), (29, {'cabeca': (0, -3, 0), **T_(0, 0, 0, 0, -6, -10), **TO(0, 8)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_l(m, A, 'corpo', 'cisco', 48, 250, 41, 19, 66, longe=4.6)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_f(.0, 1.7), folga=2))
