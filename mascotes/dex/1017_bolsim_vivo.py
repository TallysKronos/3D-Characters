"""1017 Bolsim, bebe: espirito de um olho so que mora num saco de lanche com laco vermelho. Esquivo: a cabeca sobe e escorrega para dentro da bolsa. Sem boca. Numero provisorio.
O volume mora em bolsim_corpo.py; cores, olho e pesos da familia em truque_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from truque_vivo import *
import bolsim_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q))
m = Mascote('Bolsim', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 520, 0), 0), ('saco', 'quadril', (0, 440, 0), 0), ('borda', 'saco', (0, 340, 0), 0), ('laco', 'borda', (172, 290, -86), 0), ('cabeca', 'quadril', (0, 380, 10), 0), ('olho', 'cabeca', (0, 226, 137), 0), ('topete', 'cabeca', (0, 156, -44), 0), ('orelha', 'cabeca', (80, 190, 14), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def cara_(t): a, Y, z = P_(A, t); b = abs(a); pele_t(t, 9); t.cor(CD, (z > 20) & (abs(b - 92) / 44 + (282 - Y) / 60 < 1)); return t.img
def tira(a, Y, p0, p1, r): p0, p1 = np.array(p0, float), np.array(p1, float); d = p1 - p0; w = np.clip(((a - p0[0]) * d[0] + (Y - p0[1]) * d[1]) / (d @ d), 0, 1); return np.hypot(a - p0[0] - w * d[0], Y - p0[1] - w * d[1]) < r
def saco_(t): a, Y, z = P_(A, t); t.cor(RO); t.cor(ROE, Y > 446 - .34 * a * np.clip(z / 90, -.15, 1) + .0011 * (a - 60) ** 2); t.cor(CD, (z > 0) & (tira(a, Y, (143, 356), (141, 394), 9) | tira(a, Y, (136, 428), (106, 472), 9))); return t.img
def borda_(t):
    a, Y, z = P_(A, t); r = np.hypot(a + 4, z + 2); y = np.interp(-z, (-180, -100, 0, 55, 105, 145, 175), (268, 258, 238, 208, 164, 134, 126)); d = Y - y; g = np.degrees(np.arctan2(abs(a + 4), abs(z))); t.cor(RO); t.cor(ROE, (d > 64) & (d < 92) & (r > 145)); t.cor(ROC, (d < 9) & (r > 150)); t.cor(FRE, (r < 150) & (d < 66) | (r < 140)); x = np.clip(abs(g - 30) - 8.5, 0, 99) * 3.1; t.cor(CD, (r > 160) & (np.hypot(x, d - 50) < 7.5)); return t.img
FO = dict(saco=u1('saco', saco_, 1.2), borda=u1('borda', borda_, 1.2), orelha=u1('orelha', orelha_c(RO), 1.1), topete=u1('topete', mecha_r, .9), laco=u1('laco', verm_, .9), lacon=u1('laco', verm_, .8))
PL = A.monta(m, mc.TRI, lambda *q: 'cabeca', dict(cabeca=(cara_, 2.)), FO); pesos(m, A, 'saco', ('quadril', 'saco', 'borda'), lambda a, Y, z: [suave_((520 - Y) / 90) * (1 - suave_((400 - Y) / 80)), suave_((400 - Y) / 80)]); pesos(m, A, 'borda', ('borda', 'saco'), lambda a, Y, z: [suave_((Y - 300) / 50) * .45])
M = Maquina(m, {}); no = M.no
CB = lambda y=0., x=0, g=0, z=0, dz=0.: {**D_('cabeca', 0, y, dz), 'cabeca': (x, g, z)}; BO = lambda y=0., x=0, z=0: {**D_('borda', 0, y * .65), **D_('saco', 0, y * .35), 'borda': (x, 0, z)}; OR = lambda x=0, y=0, z=0: par_('orelha', x, y, z); LA_ = lambda x=0, z=0: {'laco': (x, 0, z)}; TO = lambda x=0, z=0: {'topete': (x, 0, z)}; SOME = -.135
esp = lambda t: {**no, **BO(.006 * S(t), 0, 1.2 * S(t, 1, .2)), **CB(-.006 + .010 * S(t, 1, -.08), 1.5 * S(t, 1, .1), 5 * S(t, 1, .3), 1.5 * S(t, 1, .1)), **OR(0, 0, 3 * S(t, 1, -.1)), **TO(3 * S(t, 1, -.2), 2 * S(t)), **LA_(4 * S(t, 1, -.15), 4 * S(t, 1, -.25))}; Z = esp(0)
def andar(t): h, g = max(0., S(t)), max(0., -S(t)); return {'salto': .085 * h, 'quadril': (7 * S(t, 1, .1), 0, 0), **BO(.035 * h - .045 * g), **CB(-.030 + .040 * h - .030 * g, -4 * h), **OR(0, 0, -8 * h + 6 * g), **TO(-12 * S(t, 1, -.15)), **LA_(0, 16 * S(t, 1, -.2))}      # pula agachado dentro da bolsa
some = {**BO(-.030), **CB(SOME, 0), **OR(0, 0, 10), **TO(8), **LA_(0, -10)}; pula = {'salto': .13, 'pos': (0, 0, .16), 'quadril': (22, 0, 0), **BO(.030), **CB(.055, 10, dz=.02), **OR(0, 0, -10), **TO(-16), **LA_(0, 20)}      # some na bolsa e salta de cabeca
ataque = cena((0, Z), (.16, {**some, **CB(-.06)}), (.28, some), (.38, {**some, **BO(-.040), 'quadril': (-8, 0, 0)}), (.56, pula), (.66, {**pula, 'salto': .03, 'pos': (0, 0, .15), 'quadril': (14, 0, 0), **BO(-.02), **CB(.01, 6)}), (.82, {'pos': (0, 0, .05), 'quadril': (-3, 0, 0), **BO(.008), **CB(-.02, -3), **OR(0, 0, 5), **LA_(0, -6)}), (1, Z))
susto = {'pos': (0, 0, -.05), 'quadril': (-13, 5, 7), **BO(-.02), **CB(-.085, -6), **OR(0, 0, 12), **TO(12), **LA_(0, 16)}
dano = cena((0, Z), (.16, susto, 'bate'), (.42, {'pos': (0, 0, -.04), 'quadril': (7, -4, -6), **BO(.015), **CB(-.045, 5), **OR(0, 0, -5), **LA_(0, -10)}), (.68, {'pos': (0, 0, -.01), 'quadril': (-2, 0, 2), **CB(-.02), **LA_(0, 4)}), (1, Z))
def vitoria(t): h, g = max(0., S(t, 2)), max(0., -S(t, 2)); return {'salto': .15 * h, 'quadril': (0, 0, 9 * S(t)), **BO(.03 * h - .045 * g), **CB(.055 * h - .05 * g, -5 * h, 12 * S(t, 1, .1)), **OR(0, 0, -9 * h + 8 * g), **TO(-10 * S(t, 2, -.15)), **LA_(0, 20 * S(t, 2, -.2))}
fim = {'quadril': (0, 6, 0), **BO(-.085, 0, 6), **CB(-.110, 12, 0, 10), 'orelha_E': (0, 0, -24), 'orelha_D': (0, 0, 14), **TO(18, 10), **LA_(0, -16)}
queda = cena((0, Z), (.12, susto, 'bate'), (.34, {'salto': .02, 'quadril': (-4, 0, -8), **BO(.03), **CB(.03, -8), **OR(0, 0, -8), **LA_(0, 12)}), (.54, {**fim, **BO(-.10, 0, 7), **CB(-.125, 14, 0, 12)}, 'cai'), (.66, {**fim, **BO(-.070, 0, 4), **CB(-.095, 9, 0, 7)}, 'bate'), (.78, fim), (1, fim))
M.faz(dict(espera=2.4, andar=.7, ataque=1.2, dano=.8, vitoria=1.2, queda=1.7), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda)
# natural: some na bolsa, eleva o olho acima da borda, procura uma saida e escorrega para dentro. reacao (voz proxima): so as orelhas emergem e apontam cada uma para um lado
espia = lambda g, y=0., r=0: {**BO(-.006, 0, r * .3), **CB(.028 + y, -4, g, r), **OR(0, 0, -4), **TO(-4, -r)}
M.gesto('natural', 72, (6, {**BO(-.014), **CB(-.065, 3)}), (14, {**BO(-.024), **CB(-.125, 4), **OR(0, 0, 9), **LA_(0, -8)}), (18, {**BO(-.020), **CB(-.125, 4), **OR(0, 0, 9)}), (27, {**BO(-.004), **CB(-.030, 0, -10), **LA_(0, 5)}), (33, espia(-22, 0., 4)), (38, espia(-20, .004, 4)), (43, espia(18, .006, -4)), (47, espia(22, .002, -4)), (54, {**BO(-.018), **CB(-.055, 4, 8), **LA_(0, 6)}), (60, {**BO(-.026), **CB(-.120, 5), **OR(0, 0, 10), **LA_(0, -8)}), (64, {**BO(-.022), **CB(-.115, 4), **OR(0, 0, 8)}))
ouve = lambda e, d: {**BO(-.018), **CB(-.128, 2), **D_('topete', 0, -.095), **dpar('orelha', .012, .100), 'orelha_E': (0, e, -14), 'orelha_D': (0, d, 14), **LA_(0, -6)}
M.gesto('reacao', 36, (4, {**BO(-.010), **CB(-.055, 2), **OR(0, 0, 6)}, 'bate'), (9, {**ouve(14, 10), **dpar('orelha', 0, .010)}), (15, ouve(44, 30)), (18, ouve(50, 34)), (22, ouve(36, 46)), (27, {**ouve(20, 16), **CB(-.095, 1), **dpar('orelha', 0, .020), **D_('topete', 0, -.05)}), (32, {**BO(-.003), **CB(-.030, -2)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_c(m, A, PL, 'bolsim', 226, 62, 50)
if __name__ == '__main__': sys.exit(grava_c(m, __file__, pinta, MED, caras_t(0., 1.9, .68, olha=.53), folga=2))
