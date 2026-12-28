"""1041 Migalho, bebe: paozinho de ponta mordida, com flor de miolo dos lados e patinhas redondas. Curioso, sempre de boca aberta. Numero provisorio.
O volume mora em migalho_corpo.py; cores, olho e gestos da familia em pao_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from pao_vivo import *
import migalho_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Migalho', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 446, -4), 0), ('cabeca', 'quadril', (0, 400, -4), 0), ('crosta', 'cabeca', (0, 190, -4), 0), ('queixo', 'cabeca', (0, 322, 100), 0), ('coxaf', 'quadril', (120, 380, 70), 1), ('pef', 'coxaf', (136, 410, 128), 1), ('pet', 'quadril', (180, 430, -140), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
CARA = [(-1, 10), (6, 30), (30, 90), (56, 150), (94, 170), (128, 232), (140, 262), (160, 285), (164, 318), (146, 350), (98, 386), (44, 402), (-1, 404)]
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); mio = t.n[..., 1] > .12; t.cor(CR); t.cor(c1('a86132'), Y > 372 + 8 * np.sin(a / 46. + z / 60.) - .05 * z)
    t.cor(CML, (a < 0) & (Y < np.interp(b, [0, 45, 70, 180, 230], [16, 56, 112, 154, 166])) & (z < 150)); L = np.interp(b, [45, 180], [60, 154]); t.cor(FLO, (a < -40) & (abs(Y - np.interp(b, [0, 45, 70, 180, 230], [16, 56, 112, 154, 166])) < 2.) & (z < 140))
    t.cor(CM, (z > 30) & poli(b, Y, CARA)); B = np.where(z > 0, np.interp(a, [0, 12, 50, 150, 210], [20, 95, 134, 153, 160]), np.interp(a, [-46, -34, 20, 70, 165], [70, 116, 142, 160, 162])); mi = (a > np.where(z > 0, 0, -45)) & (Y < 175); t.cor(FLO, mi & (abs(Y - B) < 2.4) & ~t.eh('morde')); t.cor(CML, mi & (Y < B - 1) | t.eh('morde')); t.cor(BL, (z > 60) & (np.hypot((b - 131) / 19, (Y - 303) / 12.5) < 1))
    flor_(t, z + 45, Y - 254, 84, onde=(b > 90)); boca_p(t, b, Y, z > 160, mc.BO, 9, z < 200, (5., 1.5)); return t.img
FO = dict(lingua=u1('queixo', liso(LG, LGE, -.35), 1.1), pata=u1('pef', pe_(A, (136, 140), 13, 408), 1.2), coxinha=u1('coxaf', liso(CM, CME, -.3), .2), patat=u1('pet', pe_(A, (186, -130), 13, 432), .8))
PL = A.monta(m, mc.TRI, lambda parte, nome, q: 'cabeca', dict(corpo=(corpo_, 1.9)), FO); mc.meio_campo(A, PL, 'corpo')
lab = labio(284, 366, 38, 150, 36)
pesap(m, A, PL, 'corpo', ('cabeca', 'queixo', 'crosta', 'quadril'), lambda a, Y, z: (lambda c, q, l: [l * (1 - q), c, q])(suave_((210 - Y) / 130), suave_((Y - 372) / 76), lab(a, Y, z)))
M = Maquina(m, {'f_E': ('coxaf_E', [], 'pef_E', []), 'f_D': ('coxaf_D', [], 'pef_D', [])}); no = M.no
KA = lambda y=0., x=0, z=0, k=0.: {'@~cabeca': (0, y * .55, k, 0, 1), '@~crosta': (0, y * .75, k * .8, 0, 1), 'crosta': (x, 0, z)}; PE = lambda x=0, y=0, z=0, g=0, w=1: {'@f_E': (x, y, z, g, w), '@f_D': (-x, y, z, g, w)}; CB = lambda x=0, y=0, z=0: {'cabeca': (x, y, z)}; Q = lambda x=0, y=0, z=0: {'quadril': (x, y, z)}
esp = lambda t: {**no, **CB(1.2 * S(t, 1, -.1), 2. * S(t, 1, .3), 1.2 * S(t, 1, .1)), **KA(.010 * S(t), 2 * S(t, 1, -.15), 2 * S(t, 1, .05))}; Z = esp(0)
def andar(t): h, g = max(0., S(t)), max(0., -S(t)); return {**PE(0, .06 * h, .05 * S(t, 1, .1), 14 * h), 'salto': .075 * h, **Q(-7 * S(t, 1, .1), 0, 5 * S(t, 1, .25)), **CB(4 * h - 3 * g), **KA(.034 * h - .044 * g, -6 * S(t, 1, -.12))}
enche = {**no, 'pos': (0, 0, -.05), **Q(-8), **CB(-5), **KA(.040, -7)}; morde_ = {**PE(.01, .02, .10), 'pos': (0, .02, .16), **Q(13), **CB(9), **KA(-.036, 14, 0, .02)}      # mordidinha: incha, pula para a frente e fecha a boca no alvo
ataque = cena((0, Z), (.26, enche), (.36, {**enche, **KA(.050, -9)}), (.55, {**morde_, 'salto': .05}), (.66, {**morde_, **KA(-.060, 16), **Q(9)}, 'bate'), (.82, {**no, 'pos': (0, 0, .03), **Q(-4), **KA(.022, -7)}), (1, Z))
susto = {**PE(0, .04, -.04), 'pos': (0, .02, -.09), **Q(-13, 9, 7), **CB(-5, -5), **KA(.030, -12, 7)}
dano = cena((0, Z), (.15, susto, 'bate'), (.40, {**no, 'pos': (0, 0, -.06), **Q(6, -5, -5), **KA(-.050, 9, -5)}), (.65, {**no, 'pos': (0, 0, -.02), **Q(-2, 0, 2), **KA(.014, -4)}), (1, Z))
def vitoria(t): h, g = max(0., S(t, 2)), max(0., -S(t, 2)); return {**PE(.02 * h, .10 * h, 0, 20 * h), 'salto': .13 * h, **Q(-5 * h, 0, 10 * S(t)), **CB(0, 9 * S(t, 1, .1)), **KA(.046 * h - .052 * g, -5 * h, 8 * S(t, 1, -.1))}
fim = {**PE(.05, 0, .05), 'pos': (0, .0, 0), **Q(3, 0, 5), **CB(6, 4, 5), **KA(-.085, 10, 6, .01)}
queda = cena((0, Z), (.12, susto, 'bate'), (.32, {**no, **Q(-3, 0, -10), **KA(.030, 0, -9)}), (.54, {**fim, **Q(5, 0, 9), **KA(-.108, 13, 9, .01)}, 'cai'), (.64, {**fim, **Q(2, 0, 2), **KA(-.066, 6, 4, .01)}, 'bate'), (.75, fim), (1, fim))
M.faz(dict(espera=2.2, andar=.62, ataque=1.2, dano=.9, vitoria=1.1, queda=1.7), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: percebe a mordida, tenta ve-la dando uma volta inteira em pulinhos, e sacode a cabeca. reacao (migalha no chao): abaixa o nariz e a empurra sem querer
gira = lambda g, h=0., k=0.: {**PE(0, 0, 0, 0, 0.), **Q(0, g, 4 if h else 0), 'salto': h, **CB(-4, 13, 5), **KA(k, -6, 8)}
M.gesto('natural', 72, (6, {**CB(-5, 15, 7), **KA(.012, -5, 9)}), (14, {**CB(-7, 24, 9), **KA(.022, -10, 12)}), (18, {**gira(6, 0, -.040)}), (22, gira(62, .055, .030)), (26, gira(118, 0, -.040), 'cai'), (30, gira(176, .055, .030)), (34, gira(232, 0, -.040), 'cai'), (38, gira(290, .055, .030)), (42, gira(352, 0, -.044), 'cai'), (46, {**Q(0, 360), **CB(3, 0, 0), **KA(.010)}), (50, {**Q(0, 360), **CB(2, -13, -4), **KA(.006, 0, 9)}), (54, {**Q(0, 360), **CB(2, 13, 4), **KA(.006, 0, -9)}), (58, {**Q(0, 360), **CB(1, -9, -3), **KA(.004, 0, 6)}), (62, {**Q(0, 360), **CB(1, 6, 2), **KA(.004, 0, -4)}), (67, {**Q(0, 360), **CB(0, -2), **KA(.012)}))
cheira = {**PE(.02, 0, .02), 'pos': (0, 0, .06), **Q(9), **CB(12), **KA(-.030, 9, 0, .02)}
M.gesto('reacao', 36, (4, {**CB(-6), **KA(.020, -5)}, 'bate'), (11, {**cheira, 'pos': (0, 0, .03), **Q(7)}), (16, cheira), (20, {**cheira, 'pos': (0, 0, .13), **Q(11), **CB(14)}), (25, {**no, 'pos': (0, .0, -.04), **Q(-6), **CB(-8, 0, 7), **KA(.026, -7)}), (31, {**CB(-2, 0, 3), **KA(-.008, 2)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_v(m, A, PL, 'migalho', 88, 233, 47, 49, 0, volta='fedea6', parte='corpo', solta=(1.1, .5, 1.), dx=-.004)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_p4(-.05, 1.55, f=1.4), folga=2))
