"""1047 Casquim, crianca da linha do batuque: caranguejo de juba em pontas, mascara azul, uma pinca vermelha maior que ele e um gancho claro. Atrevido. Numero provisorio.
O volume mora em casquim_corpo.py; cores, olho e gestos da linha em batuque_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from batuque_vivo import *
import casquim_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Casquim', (1024, 1024), 16000, min_tri=300)
PC, EX, EY, PN = A.PN['pinca']; DB = PC + EX * 96 + EY * 6
PT = {'f': ((92, 324, 62), (130, 384, 84)), 'l': ((116, 322, -24), (184, 368, -58)), 't': ((84, 326, -88), (120, 376, -150))}
for n_, pai, c, d in (('quadril', None, (0, 336, -8), 0), ('cabeca', 'quadril', (0, 306, 6), 0), ('queixo', 'cabeca', (0, 286, 70), 0), ('garra', 'quadril', (84, 286, -10), 0), ('pinca', 'garra', (150, 252, -70), 0), ('dedo', 'pinca', tuple(DB), 0), ('bracog', 'quadril', (-86, 288, 20), 0), ('gancho', 'bracog', (-178, 250, 32), 0), ('no', 'quadril', (0, 330, 100), 0), ('fio', 'no', (10, 350, 108), 1), *[q for k, (a, b) in PT.items() for q in (('coxa' + k, 'quadril', a, 1), ('pe' + k, 'coxa' + k, b, 1))]): m.osso(n_, pai, p(*c), *([True] if d else []))
MASC = [(-1, 243), (24, 224), (58, 200), (94, 182), (124, 168), (120, 206), (104, 240), (76, 258), (44, 266), (20, 262), (8, 252), (-1, 256)]
def cabeca_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(CJ); t.cor(CJE, (t.n[..., 1] < -.50) | (Y > 300)); fr = z > -10; t.cor(MR_, fr & poli(b, Y, MASC)); t.cor(CJE, fr & (b < 9) & (abs(Y - 214 + b * .9) < 1.4) if 0 else np.zeros_like(fr)); boca_p(t, b, Y, (z > 40) & (Y > 262), mc.BO, 6., z < 116, (3., .8)); y0 = 274; t.cor(CJ, (z > 100) & (Y > y0) & (Y < y0 + 9 - abs(b - 25) * 1.6)); return t.img
def pinca_(t):
    x, y, f = no_plano(A, 'pinca', t); r = np.hypot(x, y); c = (t.u > .455) & (t.u < .545); t.cor(VM); t.cor(VME, (y > 66 + 10 * np.cos(x / 70)) & (r > 112)); t.cor(VME, t.n[..., 1] < -.75); t.cor(VMF, c)
    t.cor(VML, ~c & (r > 120) & (r < 129) & (y < -40) & (x > -92) & (x < 60)); d = np.hypot(x - 66, y + 46); t.cor(CJ, ~c & (d < 46)); caracol(t, x - 66, y + 46, 47, 250, 1.35, .13, -1, VM, ~c); g = np.arctan2(y, x); t.cor(CJ, ~c & (g > -.42) & (g < .34) & (abs(r - 124 + (g + .42) * 5) < 7.5 * np.clip((.34 - g) / .76, 0, 1)))
    for q in ((16, 84), (54, 66), (90, 46)): t.cor(PT_, ~c & oval(x, y, q, 13.5, 20, 0))
    return t.img
def gancho_(t): t.cor(CJ); t.cor(CJE, (t.n[..., 1] < -.15) | (t.v < .10)); return t.img
def corpoz_(t): t.cor(AZ); t.cor(AZE, t.n[..., 1] < .05); return t.img
FO = {'lingua': u1('queixo', liso(LNG, LNGE, -.35), 1.), 'cenho': u1('cabeca', liso(MR_, MRE_, -.2), .9), **{k: u1('cabeca', mecha_, .9) for k in ('mecha', 'topete', 'nuca', 'nucam')}, 'corpo': u1('quadril', corpoz_, .8), 'corda': u1('quadril', corda_(30), .9), 'no': u1('no', corda_(5), .9), 'borla': u1('fio', franja__, 1.), 'bracog': u1('bracog', azul_, .8), 'gancho': u1('gancho', gancho_, .9), 'bracop': u1('garra', azul_, .8), 'pinca': (('dedo', 'pinca'), (.46,), pinca_, 1.5)}
FO.update({'pata' + k: (('coxa' + k, 'pe' + k), (.5,), azul_, .9) for k in PT}); FO.update({'ombro' + k: u1('quadril', azul_, .6) for k in PT})
PL = A.monta(m, mc.TRI, lambda parte, nome, q: 'cabeca', dict(cabeca=(cabeca_, 1.9)), FO)
lab = labio(276, 302, 32, 92, 14); pesap(m, A, PL, 'cabeca', ('cabeca', 'queixo'), lambda a, Y, z: [lab(a, Y, z)])
DE = lambda g: {'dedo': gira_n(PN, g)}; GA = lambda x=0, y=0, z=0: {'garra': (x, y, z)}; PI = lambda x=0, y=0, z=0: {'pinca': (x, y, z)}; GN = lambda x=0, y=0, z=0, u=0: {'bracog': (x, y, z), 'gancho': (0, u, u * .5)}; CB = lambda x=0, y=0, z=0: {'cabeca': (x, y, z)}; Q = lambda x=0, y=0, z=0: {'quadril': (x, y, z)}
def mexe(t, f): return {**GA(0, 0, 1.6 * f * S(t, 1, -.1)), **PI(0, 0, 1.6 * f * S(t, 1, -.22)), **DE(2.5 * f * max(0, S(t, 1, .2))), **GN(0, 0, -2.4 * f * S(t, 1, -.15), 2 * f * S(t, 1, -.3)), 'no': (2 * f * S(t, 1, -.2), 0, 0), **lados('fio', (5 * f * S(t, 1, -.32), 0, 2 * f * S(t, 1, -.3)))}
M = Caranguejo(m, [k + s for k in PT for s in ('_E', '_D')], {'f_E': 0, 'l_D': .06, 't_E': .12, 'f_D': .5, 'l_E': .56, 't_D': .62}, .15, mexe)
def golpe(Z):                                                              # recua, abre a pinca, avanca de lado e estala
    arma = {**M.no, 'pos': (0, -.03, -.12), **Q(-7, -16), **CB(4, 14), **GA(0, 14, 10), **PI(-6, 8, 8), **DE(-20), **GN(0, 0, 14, -10)}; bate = {**M.no, 'pos': (0, -.02, .26), **Q(10, 24, -3), **CB(-6, -22), **GA(12, -58, -18), **PI(14, -34, -14), **DE(-24), **GN(0, 20, -10, 12)}
    return cena((0, Z), (.26, arma), (.40, {**arma, 'pos': (0, -.045, -.14), **DE(-26)}), (.55, bate, 'cai'), (.61, {**bate, **DE(24), **PI(18, -36, -16)}, 'bate'), (.72, {**bate, 'pos': (0, -.03, .22), **DE(16)}), (.86, {**M.no, 'pos': (0, .02, .06), **Q(-3, 5), **DE(-6)}), (1, Z))
M.clipes(dict(espera=2.6, andar=.78, ataque=1.25, dano=.95, vitoria=1.3, queda=1.9), golpe, .5, vit=lambda t, h, g: {**GA(0, 0, 16 * h), **PI(0, 0, 8 * h), **DE(22 * h - 14 * g), **GN(0, 0, -34 * h, -12 * h), **CB(-9 * h, 0, 6 * S(t))}, fim={**GA(12, -6, -30), **PI(8, 0, -16), **DE(-10), **GN(0, 0, 22, 12), **CB(10, 8, 8)}, dor={**GA(-8, 0, 16), **PI(0, 0, 10), **DE(-18), **GN(0, 0, -20, -10), **CB(-10, -8, 7)}); rv.fecha_boca(m)
# natural: estala a pinca no ritmo, tres vezes, balancando a cabeca. reacao: aponta o gancho em desafio e estala uma vez
bat = lambda g, s=1: {**GA(-4, -8, 10), **PI(0, -6, 6), **DE(g), **CB(4 if g > 0 else -4, 9, 7 * s), **Q(0, 0, 3 * s)}
M.gesto('natural', 96, (10, bat(-18)), (15, bat(24), 'bate'), (24, bat(-18, -1)), (29, bat(24, -1), 'bate'), (40, bat(-20)), (44, bat(24), 'bate'), (48, bat(-10)), (52, bat(24), 'bate'), (64, {**CB(-6, -14, -6), **GN(0, 0, -24, -10), **DE(-6)}), (78, {**CB(-3, -8, -3), **GN(0, 0, -12, -4)}))
aponta = {'pos': (0, .01, .05), **Q(-4, 10), **CB(2, -8, 4), **GN(0, 44, -14, -16)}
M.gesto('reacao', 60, (6, {'pos': (0, -.03, -.03), **Q(-4), **CB(-7)}), (15, aponta), (24, {**aponta, **GN(0, 50, -20, -10), **DE(-20), **GA(0, 0, 12)}), (30, {**aponta, **DE(24), **GA(0, 0, 10)}, 'bate'), (40, {**aponta, **DE(4), **CB(-5, -6, -5)}), (50, {**CB(0, -3, 0), **DE(-3)}))
rv.separa_forro(m); rv.margem(m); pinta, MED, OC, NO = olho_n(m, A, PL, 'casquim', 'cabeca', 56, 232, 35, 27, 24, foco=(-.22, -.05), pup=(.26, .66), volta='1c2f5a', brilho=(.12, .34, .12, .22), solta=(.95, .5, 1), iris=((255, 220, 50), (252, 200, 24), (240, 160, 14)))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_n(.85, 2.2, .62, 1.5, -.3), folga=2))
