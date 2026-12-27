"""1029 Bufim, bebe: bolinha roxa que dorme em cima das duas patinhas creme e enche as bochechas sem acordar. Boca de linha, pintada. Numero provisorio.
O volume mora em bufim_corpo.py; cores, olho e movimento da familia em fole_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from fole_vivo import *
import bufim_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Bufim', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 437, 0), 0), ('cabeca', 'quadril', (0, 372, 0), 0), ('buf', 'cabeca', (196, 312, 150), 1), ('pata', 'quadril', (164, 396, 172), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(RX); t.cor(RXE, (Y > 364 - .0004 * b ** 2) | (t.n[..., 1] < -.30))
    t.cor(LIN, (z > 0) & (linha_(b, Y, [(0, 305), (19, 323)]) < 3.1)); return t.img
FO = {}
PL = A.monta(m, mc.TRI, lambda parte, nome, q: 'pata' if parte == 'pata' else 'cabeca', dict(corpo=(corpo_, 1.5), pata=(pata_t(CM, CME, CML, .55), 1.6)), FO)
pesap(m, A, PL, 'corpo', ('cabeca', 'quadril', 'buf'), lambda a, Y, z: (lambda b, q: [q * (1 - b), b])(np.minimum(1, 1.55 * mancha(a, Y, z, (225, 306, 110), (104, 84, 135))) * .95, suave_((Y - 330) / 96)))
M = Maquina(m, {}); no = M.no
CB = lambda y=0, x=0, g=0, z=0, dz=0.: {**D_('cabeca', 0, y, dz), 'cabeca': (x, g, z)}; BU = lambda e=0., d=None: (lambda d: {'@~buf_E': (.052 * e, .012 * e, .026 * e, 0, 1), '@~buf_D': (-.052 * d, .012 * d, .026 * d, 0, 1)})(e if d is None else d)
PA = lambda x=0, z=0., y=0., g=0: {**dpar('pata', 0, y, z), **par_('pata', x, 0, g)}
esp = lambda t: {**no, **CB(.004 + .012 * S(t, 1, -.2), 1.5 * S(t, 1, -.1), 0, 1.4 * S(t, 1, .1)), **BU(.16 + .28 * S(t, 1, -.25)), **PA(2 * S(t, 1, .1))}; Z = esp(0)
def andar(t): h, g = max(0., S(t)), max(0., -S(t)); return {'salto': .070 * h, 'quadril': (-8 * S(t, 1, .1), 0, 0), **CB(.040 * h - .046 * g, 5 * g), **BU(.7 * g - .2 * h), **PA(-26 * h + 4 * g, .035 * h, .012 * h)}      # pulinhos dormindo
sopro = {'quadril': (-12, 0, 0), **CB(.030, -7), **BU(1.35), **PA(6, -.01)}; solta = {'pos': (0, 0, .10), 'quadril': (13, 0, 0), **CB(-.045, 6, 0, 0, .035), **BU(-.55), **PA(-14, .045, .010)}      # enche as bochechas e sopra com o corpo todo
ataque = cena((0, Z), (.30, sopro), (.42, {**sopro, **CB(.038, -9), **BU(1.55)}), (.55, solta), (.68, {**solta, 'pos': (0, 0, .07), **CB(-.030, 4, 0, 0, .025), **BU(-.35)}), (.85, {**CB(.012, 0), **BU(.1), **PA(0)}), (1, Z))
susto = {'pos': (0, 0, -.05), 'quadril': (-15, 6, 7), **CB(-.050, -4), **BU(-.5), **PA(-30, .02, .02)}
dano = cena((0, Z), (.15, susto, 'bate'), (.40, {'pos': (0, 0, -.04), 'quadril': (5, -4, -6), **CB(.032), **BU(.6), **PA(4)}), (.66, {'pos': (0, 0, -.02), 'quadril': (-2, 0, 3), **CB(-.016), **BU(0), **PA(-3)}), (1, Z))
def vitoria(t): h, g = max(0., S(t, 2)), max(0., -S(t, 2)); return {'salto': .15 * h, 'quadril': (-7 * h, 0, 9 * S(t)), **CB(.050 * h - .055 * g, 0, 10 * S(t, 1, .1)), **BU(.9 * g + .3 * h, .9 * g + .3 * h), **PA(-40 * h + 4 * g, .03 * h, .03 * h, 10 * h)}
fim = {'quadril': (4, 0, 0), **CB(-.115, 8, 0, 9), **BU(.75, .35), **PA(4, .035, 0, 14)}
queda = cena((0, Z), (.12, susto, 'bate'), (.32, {'salto': .03, 'quadril': (-6, 0, -9), **CB(.042, -6), **BU(.4), **PA(-20, .02, .02)}), (.52, {**fim, **CB(-.135, 10, 0, 11), **BU(1.1, .7)}, 'cai'), (.64, {**fim, **CB(-.080, 6, 0, 6), **BU(.3, .1)}, 'bate'), (.76, fim), (1, fim))
M.faz(dict(espera=3., andar=.75, ataque=1.2, dano=.8, vitoria=1.2, queda=1.7), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda)
# natural: enche as bochechas dormindo, a cabeca despenca e ele retoma o apoio nas patas. reacao (estalo): ergue-se de lado num susto curto e volta a dormir
cheio = {**CB(.030, -5), **BU(1.25), **PA(3)}
M.gesto('natural', 72, (7, {**CB(-.012, 2), **BU(-.2)}), (14, {**CB(.018, -3), **BU(.9)}), (24, cheio), (33, {**cheio, **CB(.034, -4, 0, 2), **BU(1.38)}), (41, {'quadril': (9, 0, 2), **CB(-.062, 12, 0, 4), **BU(-.35), **PA(3, .020)}), (45, {'quadril': (9, 0, 2), **CB(-.055, 11, 0, 4), **BU(-.15), **PA(3, .020)}), (53, {'quadril': (-4, 0, -2), **CB(.014, -5, 0, -3), **BU(.35), **PA(-12, .012, .012)}), (61, {'quadril': (1, 0, 0), **CB(-.008, 2), **BU(.0), **PA(3)}))
espia = {'quadril': (-6, 5, 0), **CB(.034, -9, 8, -9), **BU(-.25), '@~pata_E': (0, .03, .02, 0, 1), 'pata_E': (-24, 0, 6)}
M.gesto('reacao', 36, (4, {'salto': .030, 'quadril': (-6, 0, 0), **CB(.042, -7), **BU(-.4), **PA(-18, 0, .010)}, 'bate'), (9, {'quadril': (-3, 3, 0), **CB(-.010, -2, 4, -3), **BU(.1)}), (16, espia), (20, {**espia, **CB(.030, -8, 6, -10)}), (28, {'quadril': (3, 0, 0), **CB(-.030, 7, 0, 3), **BU(.5)}))
brilho_p(m, A, PL, [((-99, 131), (38, 20), 28, 1), ((-27, 108), (19, 13), 14, 1), ((99, 131), (38, 20), -28, -1), ((27, 108), (19, 13), -14, -1)])
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_s(m, A, PL, 'bufim', 116, 250, 66, 27, 15, z1=320, grosso=.058, solta=(1.15, .5, 1.))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_s(1.), folga=2))
