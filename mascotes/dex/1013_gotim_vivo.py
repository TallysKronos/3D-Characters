"""1013 Gotim, bebe: gota de gelatina gulosa com um linguao que vive encostado no chao. A boca ja nasce aberta: quem se mexe e a lingua. Numero provisorio.
O volume mora em gotim_corpo.py; cores, olho e pesos da familia em goma_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from goma_vivo import *
import gotim_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Gotim', (1024, 1024), 15000, min_tri=300)
for n_, pai, c in (('quadril', None, (0, 448, 0)), ('cabeca', 'quadril', (0, 390, 0)), ('li1', 'cabeca', (0, 338, 170)), ('li2', 'li1', (0, 388, 264)), ('li3', 'li2', (0, 414, 330))): m.osso(n_, pai, p(*c))
def corpo_(t):
    a, Y, z = P_(A, t); a = abs(a); t.cor(VL); t.cor(VLE, t.n[..., 1] < -.20 - .10 * abs(t.n[..., 2])); brilho(t, (0, .84), (.34, .085), 1); brilho(t, (.20, .86), (.11, .06), -1); t.cor(AMR, np.hypot((a - 176) / 27, (Y - 300) / 19) < 1) if 0 else None; t.cor(AMR, (z > 0) & (np.hypot((a - 172) / 26, (Y - 306) / 18) < 1)); t.cor(BC, t.eh('boca')); t.cor(BCE, t.eh('boca') & (z < 178)); return t.img
def lin_(t): lingua_(t); q = abs((t.u + .5) % 1 - .5); t.cor(LRE, (q < .012) & (t.v > .10) & (t.v < .42)); t.cor(LRC, ((((t.u + .14) % 1 - .02) / .07) ** 2 + ((t.v - .80) / .045) ** 2) < 1); return t.img
PL = A.monta(m, mc.TRI, lambda *q: 'cabeca', dict(corpo=(corpo_, 1.3)), dict(lingua=(('li1', 'li2', 'li3'), (.42, .70), lin_, 1.2)))
pesa(m, A, 'quadril', ('cabeca', 'quadril'), lambda a, Y, z: [suave_((Y - 345) / 100)], True); M = Maquina(m, {}); no = M.no
CB = lambda y=0, x=0, g=0, z=0, dz=0.: {**D_('cabeca', 0, y, dz), 'cabeca': (x, g, z)}; L = lambda a=0, b=0, c=0, s=0., y=0: {'li1': (a, y, 0), 'li2': (b, y, 0), 'li3': (c, y, 0), **D_('li2', 0, -.25 * s, s), **D_('li3', 0, 0, s)}
esp = lambda t: {**no, **CB(-.004 + .010 * S(t), 1.2 * S(t, 1, .1), 2 * S(t, 1, .3), 1.5 * S(t, 1, .15)), 'li1': (-1 - 1.5 * S(t, 1, -.1), 3 * S(t, 1, .2), 0), 'li2': (0, 4 * S(t, 1, .1), 0), 'li3': (-3 - 3 * S(t, 1, -.2), 5 * S(t, 1, 0), 0)}; Z = esp(0)
def andar(t): h, g = max(0., S(t)), max(0., -S(t)); return {'salto': .085 * h, 'quadril': (-7 * S(t, 1, .1), 0, 0), **CB(.040 * h - .045 * g, 4 * g), **L(-14 * h - 19 * g, -18 * h + 8 * g, -14 * h + 8 * g, .02 * h)}      # pula arrastando a lingua
arma = {'quadril': (-13, 0, 0), **CB(-.05, -6, dz=-.03), **L(-10, 20, 26, -.055)}; chico = {'pos': (0, 0, .07), 'quadril': (15, 0, 0), **CB(.035, 4, dz=.03), **L(-46, -6, 4, .150)}      # recolhe e estala a lingua para a frente
ataque = cena((0, Z), (.28, arma), (.38, {**arma, **CB(-.058, -8, dz=-.035)}), (.57, chico), (.66, {**chico, **L(-34, 14, 12, .13)}), (.83, {**CB(-.02, 0), **L(-4, -6, -8, .02)}), (1, Z))
susto = {'pos': (0, 0, -.06), 'quadril': (-16, 6, 7), **CB(-.055, -4), **L(-34, -20, -24, -.02)}
dano = cena((0, Z), (.15, susto, 'bate'), (.40, {'pos': (0, 0, -.05), 'quadril': (6, -4, -6), **CB(.035), **L(-2, 4, 0)}), (.66, {'pos': (0, 0, -.02), 'quadril': (-2, 0, 3), **CB(-.018), **L(-4, -4, -4)}), (1, Z))
def vitoria(t): h, g = max(0., S(t, 2)), max(0., -S(t, 2)); return {'salto': .17 * h, 'quadril': (-6 * h, 0, 9 * S(t)), **CB(.055 * h - .055 * g, 0, 12 * S(t, 1, .1)), **L(-16 * h - 22 * g, -8 * h + 8 * g, -10 * h + 8 * g, .02 * h, 9 * S(t, 2, .2))}
fim = {'quadril': (6, 0, 0), **CB(-.105, 8, 0, 10), **L(-40, 18, 14, .045, 9)}
queda = cena((0, Z), (.12, susto, 'bate'), (.32, {'salto': .03, 'quadril': (-6, 0, -9), **CB(.045, -6), **L(-26, -10, -10)}), (.52, {**fim, **CB(-.125, 10, 0, 12)}, 'cai'), (.64, {**fim, **CB(-.075, 6, 0, 7)}, 'bate'), (.76, fim), (1, fim))
M.faz(dict(espera=2.4, andar=.7, ataque=1.1, dano=.8, vitoria=1.2, queda=1.7), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda)
# natural: apalpa o chao com a lingua, estica ate perder o equilibrio e recolhe de uma vez. reacao (cheiro doce): ergue a frente e ondula a lingua atras do cheiro
estica = {'quadril': (13, 0, 0), 'pos': (0, 0, .015), **CB(.020, 5, dz=.03), **L(-31, 8, 10, .100)}
M.gesto('natural', 72, (6, {**L(-9, -8, -18, .01, 10)}), (10, L(-2, 0, 2, .015, 14)), (14, {**L(-9, -8, -18, .02, -8)}), (19, L(-2, 0, 2, .025, -14)), (30, {'quadril': (6, 0, 0), **CB(.008, 3, dz=.015), **L(-18, 4, 5, .06)}), (40, estica), (43, {**estica, 'quadril': (15, 0, 3)}), (46, {**estica, 'quadril': (16, 0, -3), **L(-34, 8, 12, .108)}), (52, {'quadril': (-12, 0, 0), **CB(-.045, -6), **L(-4, 14, 20, -.050)}), (60, {'quadril': (4, 0, 0), **CB(.022, 2), **L(-18, 4, 4, .010)}), (66, {**CB(-.010), **L(-8, 3, 3)}))
fareja = lambda a, b, c, y: {'quadril': (-15, 0, 0), **CB(.030, -5, y), **L(-34 + a, b, c, .035, y * .8)}
M.gesto('reacao', 36, (4, {**CB(-.020, -3, 12), **L(-10, -6, -6)}, 'bate'), (9, fareja(4, -18, 10, 6)), (13, fareja(0, 14, -22, -4)), (16, fareja(-4, -20, 16, 3)), (20, fareja(0, 14, -22, 9)), (25, fareja(6, -14, 12, 5)), (31, {'quadril': (-4, 0, 0), **CB(-.008), **L(-8, -4, -4)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_b(m, A, PL, 'gotim', 113, 208, 62, 58, 0, parte='corpo', z1=300, dx=.018)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_g(-.05, 1., 1.35), folga=2))
