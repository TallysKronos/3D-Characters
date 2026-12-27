"""1037 Tinim, bebe: pedrinha torta de dois olhos arregalados que escuta o chao com o diapasao da testa. Assustadico. Nome e numero provisorios.
O volume mora em tinim_corpo.py; cores, olho e movimento da familia em rocha_vivo.py. O corpo nasce endireitado e todo clipe devolve os 22 graus de inclinacao da ficha."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from rocha_vivo import *
import tinim_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Tinim', (1024, 1024), 15000, min_tri=300)
m.osso('quadril', None, p(0, 412, 0)); m.osso('cabeca', 'quadril', p(*mc.C0)); m.osso('fork', 'cabeca', p(*mc.deita((45, 134, -15)))); m.osso('pe', 'quadril', p(62, 412, 18), True)
FJ = [(x - 416, y) for x, y in mc.FEIJAO]; cc, ss = mc._c, mc._s
def cara_(t):
    x, y = t.x / K, A.chao - t.y / K - 268; a, Y = x * cc + y * ss, -x * ss + y * cc + 268; d = poli(a, Y, FJ); g = np.degrees(np.arctan2(a + 4, 270 - Y))      # de volta ao desenho
    for i, c in ((-180, 4), (-112, 3), (-72, 1), (-28, 0), (18, 1), (62, 2), (100, 3), (140, 4)): t.cor(PEDRA[c], g >= i)
    t.cor(NOITE[2], d); t.cor(NOITE[4], d & ~poli(a - 1.5, Y - 7, FJ)); return t.img
FO = dict(cara=u1('cabeca', cara_, 1.4), fork=u1('fork', ouro_f, 1.3), forkc=u1('fork', ouro_c, 1.), pe=u1('pe', esfera_, 1.1))
A.monta(m, mc.TRI, None, {}, FO); pedras(m, A, dict(ovo='cabeca')); M = Maquina(m, {}); T0 = mc.T0
B = lambda x=0, y=0, z=0, h=0., dz=0.: {'cabeca': (x, y, z), **D_('cabeca', 0, h, dz)}
PE = lambda e=(0, 0), d=(0, 0): {'@~pe_E': (0, e[0], e[1], 0, 1), '@~pe_D': (0, d[0], d[1], 0, 1)}; M.no = {'@~cabeca': (0, 0, 0, 0, 1), **PE()}; no = {**M.no}
R = lambda P: {**P, 'cabeca': tuple(V(*P.get('cabeca', (0, 0, 0))) + (0, 0, T0))}
esp = lambda t: R({**no, **B(1.5 * S(t, 1, .1), 3 * S(t, 1, .3), 2.5 * S(t, 1, .2), .004 + .004 * S(t)), **FK(0, 0, 2 * S(t, 2, .1))}); Z = esp(0)
def andar(t): a, b = max(0., S(t)), max(0., -S(t)); c = .050 * np.cos(2 * np.pi * t); return R({**no, **PE((.030 * a, c), (.030 * b, -c)), **B(3 + 2 * S(t, 2, .1), 6 * S(t, 1, .25), 11 * S(t, 1, .02), .010 * abs(S(t))), **FK(2 * S(t, 2), 0, -5 * S(t, 1, -.1))})
arma = R({**no, **PE((0, -.02), (0, -.02)), **B(-19, 0, 5, -.004, -.050), **FK(-8)}); bate = R({**no, **PE((.012, .05), (0, .02)), **B(30, 0, -8, .012, .105), **FK(10)})
ataque = cena((0, Z), (.28, arma), (.40, {**arma, **D_('cabeca', 0, -.006, -.058)}), (.55, bate), (.62, R({**no, **B(17, 0, -2, .010, .080), **FK(0, 0, 9)})), (.70, R({**no, **B(10, 0, 0, .010, .05), **FK(0, 0, -7)})), (.84, R({**no, **B(-5, 0, 3, .004), **FK(0, 0, 3)})), (1, Z))
susto = R({**no, **PE((.02, -.03), (0, -.05)), **B(-20, 10, 9, .020, -.055), **FK(-9, 0, 9)}); dano = cena((0, Z), (.18, susto), (.38, R({**no, **PE((0, -.04), (0, -.05)), **B(9, -5, -9, 0, -.045), **FK(6, 0, -7)})), (.64, R({**no, **B(-3, 0, 5, .003, -.015), **FK(0, 0, 3)})), (1, Z))
def vitoria(t): h = max(0., S(t, 2)); g = max(0., -S(t, 2)); return R({**no, 'salto': .11 * h, **PE((.010 * h, 0), (.010 * h, 0)), **B(-6 * h + 5 * g, 0, 15 * S(t), .012 * h - .006 * g), **FK(0, 0, -8 * S(t, 1, -.1))})
tomba = R({**no, **PE((0, .01), (0, .02)), **B(6, 0, 31, -.018, .015), **FK(0, 0, 8)}); queda = cena((0, Z), (.12, susto, 'bate'), (.32, R({**no, **B(3, 0, -16, .006, -.02), **FK(0, 0, -6)})), (.54, {**tomba, 'cabeca': (8, 0, T0 + 35)}, 'cai'), (.65, {**tomba, 'cabeca': (4, 0, T0 + 25)}, 'bate'), (.76, tomba), (1, tomba))
M.faz(dict(espera=2.2, andar=.62, ataque=1.0, dano=.8, vitoria=1.2, queda=1.6), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda)
# natural: encosta o ouvido para um lado, para o outro, e o diapasao responde. reacao (zumbido do chao): pula para tras e treme inteiro
M.gesto('natural', 72, (10, {**B(4, 0, -20, 0), **FK(0, 0, 4)}), (22, {**B(6, 10, -40, .002), **FK(0, 0, 5)}), (28, {**B(6, 10, -38, .002), **FK(0, 0, -5)}), (32, {**B(6, 10, -40, .002), **FK(0, 0, 4)}), (42, {**B(2, -6, 0, .004), **FK()}), (52, {**B(5, -12, 12, .001), **FK(0, 0, -5)}), (57, {**B(5, -12, 11, .001), **FK(0, 0, 5)}), (64, {**B(-3, 0, -3, .003), **FK(0, 0, -2)}))
M.gesto('reacao', 40, (3, {**B(5, 0, 0, -.008), **FK(0, 0, 5)}, 'bate'), (8, {'salto': .075, **PE((.012, -.03), (.012, -.03)), **B(-14, 0, -9, .016, -.040), **FK(-6, 0, -8)}, 'bate'), (13, {**PE((0, -.03), (0, -.03)), **B(2, 0, -5, -.012, -.040), **FK(4, 0, 7)}, 'cai'), (17, {**PE((0, -.03), (0, -.03)), **B(-5, 0, -9, .002, -.040), **FK(0, 0, -7)}), (21, {**PE((0, -.03), (0, -.03)), **B(-5, 0, -5, .002, -.040), **FK(0, 0, 6)}), (25, {**PE((0, -.03), (0, -.03)), **B(-4, 0, -8, .002, -.038), **FK(0, 0, -4)}), (33, {**PE((.014, -.01), (0, -.012)), **B(0, 0, 3, .002, -.012), **FK(0, 0, 2)}))
P0 = mc.deita(V(55, 246, mc.fz(55, 246) - 9.4)); rv.separa_forro(m); rv.margem(m)
pinta, MED = olho_r(m, A, 'tinim', 'cabeca', (59.4, 268, P0[2] + 9.4 + (268 - P0[1]) * .235 / .972 + mc.fundo(59.4)), V(mc.OLHA, -.235 / .972, 1), 36.5, 42.5, foco=(-.34, .37), zoom=1.62, pup=(.22, .31))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_r(0., 2.4, .30), folga=2))
