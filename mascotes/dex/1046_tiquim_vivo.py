"""1046 Tiquim, bebe da linha do batuque: bolinha creme de tufos, oculos amarelos, faixa azul e uma concha vermelha que abraca e batuca. Numero provisorio.
O volume mora em tiquim_corpo.py; cores, olho e gestos da linha em batuque_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from batuque_vivo import *
import tiquim_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Tiquim', (1024, 1024), 16000, min_tri=300)
PT = {'f': ((38, 350, 84), (62, 398, 112)), 'm': ((82, 336, 34), (114, 390, 58)), 't': ((118, 322, -52), (162, 378, -72))}
for n_, pai, c, d in (('quadril', None, (0, 350, 0), 0), ('cabeca', 'quadril', (0, 290, 0), 0), ('queixo', 'cabeca', (0, 214, 70), 0), ('concha', 'quadril', (66, 350, 110), 0), ('braco', 'quadril', (120, 236, 60), 1), ('laco', 'quadril', (0, 246, -156), 0), ('fio', 'laco', (16, 262, -164), 1), *[q for k, (a, b) in PT.items() for q in (('coxa' + k, 'quadril', a, 1), ('pe' + k, 'coxa' + k, b, 1))]): m.osso(n_, pai, p(*c), *([True] if d else []))
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(CJ); t.cor(CJE, (Y > 356 + 8 * np.sin(a / 40.)) | (t.n[..., 1] < -.62)); g = np.degrees(np.arctan2(b, z)); f = I(g, [0, 40, 70, 110, 180], [153, 158, 178, 198, 216]); t.cor(MR_, abs(Y - f) < I(g, [0, 60, 180], [20, 21, 22])); t.cor(MRE_, (abs(Y - f - 16) < 5) & (g > 60))
    d = np.hypot((b - 84) / 46, (Y - 160) / 52); t.cor(MRE_, (z > 40) & (d < 1)); boca_p(t, b, Y, (z > 70) & (Y > 180), mc.BO, 7., z < 146, (3.4, .8)); return t.img
CR_ = lambda dx, dy, x, y: ((x * np.cos(np.radians(dx)) - y * np.sin(np.radians(dx))), (x * np.sin(np.radians(dx)) + y * np.cos(np.radians(dx))))
def concha_(t):
    x, y, f = no_plano(A, 'concha', t); fr = t.v > .42; t.cor(VM); t.cor(VME, ~fr | (t.v < .5)); t.cor(VMF, t.v < .36); g = np.radians(38); u, v = x * np.cos(g) - y * np.sin(g), x * np.sin(g) + y * np.cos(g); r = np.hypot(u / 158, v / 100)
    t.cor(VME, fr & (v > 74 - (u / 158) ** 2 * 60)); t.cor(VML, fr & (r > .80) & (r < .90) & (v < 0) & (u > 20) & (u < 116) ); caracol(t, x + 38, y - 22, 62, 212, 1.55, .21, 1, CJ, fr); t.cor(PT_, fr & (oval(x, y, (62, -28), 16, 22, 28) | oval(x, y, (32, 26), 16, 20, 40))); return t.img
def oculo_(t): t.cor(TINTAO); t.cor(MR_, t.n[..., 1] > .72); return t.img
FO = {'oculo': u1('cabeca', oculo_, .8), 'lingua': u1('queixo', liso(LNG, LNGE, -.35), 1.), 'mecha': u1('cabeca', mecha_, .9), 'topete': u1('cabeca', mecha_, .9), 'concha': u1('concha', concha_, 1.6), 'bracoD': u1('braco_D', creme_, .9), 'bracoE': u1('braco_E', creme_, .9), 'corda': u1('quadril', corda_(26), .8), 'laco': u1('laco', corda_(9), .9), 'miolo': u1('laco', liso(OR1, ORE, -.3, ORL_, .9), .8), 'rabicho': u1('fio', corda_(3), .7), 'borla': u1('fio', franja__, 1.)}
FO.update({'pata' + k: (('coxa' + k, 'pe' + k), (.5,), azul_, .9) for k in PT}); G0 = [x for x in A.F]
PL = A.monta(m, mc.TRI, lambda parte, nome, q: 'cabeca', dict(corpo=(corpo_, 1.9)), FO)
lab = labio(204, 240, 30, 104, 22); pesap(m, A, PL, 'corpo', ('cabeca', 'queixo', 'quadril'), lambda a, Y, z: (lambda q, l: [l * (1 - q), q])(suave_((Y - 250) / 90), lab(a, Y, z)))
def mexe(t, f): return {'concha': (1.5 * f * S(t, 1, -.15), 0, 1.4 * f * S(t, 1, .1)), **lados('braco', (0, 0, 1.5 * f * S(t, 1, -.1))), 'laco': (3 * f * S(t, 1, -.25), 0, 0), **lados('fio', (5 * f * S(t, 1, -.35), 0, 3 * f * S(t, 1, -.3)))}
M = Caranguejo(m, [k + s for k in PT for s in ('_E', '_D')], {'f_E': 0, 'm_D': .06, 't_E': .12, 'f_D': .5, 'm_E': .56, 't_D': .62}, .075, mexe)
C_ = lambda x=0, y=0, z=0, r=(0, 0, 0): {**D_('concha', x, y, z), **D_('braco_E', x, y, z), **D_('braco_D', x, y, z), 'concha': r}; CB = lambda x=0, y=0, z=0: {'cabeca': (x, y, z)}; Q = lambda x=0, y=0, z=0: {'quadril': (x, y, z)}
def golpe(Z):                                                              # abraca forte, pula e da uma conchada
    arma = {**M.no, 'pos': (0, -.018, -.05), **Q(-12), **CB(-5), **C_(0, .015, -.02, (-6, 0, 0))}; bate = {**M.no, 'pos': (0, .01, .11), **Q(15), **CB(6), **C_(0, .01, .075, (12, 0, 0))}
    return cena((0, Z), (.26, arma), (.38, {**arma, 'pos': (0, -.026, -.06), **Q(-15)}), (.52, {**bate, 'salto': .06}), (.62, {**bate, 'pos': (0, -.022, .11), **C_(0, 0, .06, (6, 0, 0)), **CB(12)}, 'bate'), (.80, {**M.no, 'pos': (0, .012, .02), **Q(-4), **CB(-4), **C_(0, .01, 0)}), (1, Z))
M.clipes(dict(espera=2.4, andar=.66, ataque=1.15, dano=.9, vitoria=1.2, queda=1.7), golpe, .5, vit=lambda t, h, g: {**C_(0, .06 * h, .01, (-14 * h, 0, 12 * S(t))), **CB(-8 * h, 0, 9 * S(t, 1, -.08))}, fim={**C_(.01, -.004, .03, (12, 0, -6)), **CB(10, 10, 9)}, dor={**C_(0, .02, .01, (-8, 0, 6)), **CB(-10, -8, 8)}); rv.fecha_boca(m)
# natural: encosta o ouvido na concha, da duas batidinhas curiosas e outra mais forte. reacao: esconde a cara atras dela e espia
ouve = {**Q(3, 0, -3), **CB(9, 16, -9)}; ergue = lambda k=1.: {'braco_D': (-26 * k, 0, 20 * k), **D_('braco_D', 0, .035 * k, .01 * k)}; toca = lambda k=1.: {'braco_D': (7 * k, 0, -5 * k), 'concha': (2.6 * k, 0, 2 * k)}
M.gesto('natural', 96, (10, ouve), (20, {**ouve, **ergue(.8)}), (24, {**ouve, **toca(.8)}, 'bate'), (31, {**ouve, **ergue(.8)}), (35, {**ouve, **toca(.8)}, 'bate'), (48, {**Q(0, 0, 2), **CB(-3, 10, 8)}), (58, {**Q(-3), **CB(-6, 6, 4), **ergue(1.05)}), (63, {**Q(4), **CB(6, 8, 0), **toca(1.5)}, 'bate'), (72, {'salto': .03, **Q(-4), **CB(-9, 0, -4), **C_(0, .02, 0, (-5, 0, 0))}), (82, {**CB(2), **C_(0, -.003, 0)}))
some = {'pos': (0, -.018, -.02), **Q(4), **C_(-.055, .150, .012, (-6, 0, 10)), **CB(6, 0, 0)}
M.gesto('reacao', 60, (5, {'salto': .025, **Q(-6), **CB(-8)}, 'bate'), (13, some), (24, some), (33, {**some, **C_(-.045, .070, .02, (-3, 0, 6)), **CB(-2, 8, 7)}), (43, {**some, **C_(-.045, .075, .02, (-3, 0, 6)), **CB(-3, 10, 9)}), (52, {**CB(-2, 4, 3), **C_(0, .01, 0)}))
rv.separa_forro(m); rv.margem(m); pinta, MED, OC, NO = olho_n(m, A, PL, 'tiquim', 'corpo', 84, 160, 47, 54, 0, foco=(-.16, .10), pup=(.52, .56), volta='ecd0a6', iris=((255, 214, 44), (250, 190, 20), (236, 150, 12)), sobe=.009, brilho=(-.10, .28, .20, .20))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_n(-.05, 2.3, .92, 1.5), folga=2))
