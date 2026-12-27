"""1011 Reciforte dos sifoes, jovem (o caranguejo 180 e outro bicho): tartaruga serena de olhos fechados, casco de treliça dourada com barra e crista de espuma de sal, tres tubos e nadadeiras azuis de ponta creme. Precavido. Sem boca aberta. Numero provisorio.
O volume mora em reciforte_corpo.py; cores, olho e gestos da familia em mare_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from mare_vivo import *
import reciforte_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); D = mc.D; TB = {'c': ((0, 182, 0), (0, 18, 0)), 'd': ((106, 212, -106 * D), (143, 112, -143 * D)), 'e': ((-106, 212, 106 * D), (-143, 112, 143 * D))}
m = Mascote('Reciforte dos sifoes', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 340, -20), 0), ('casco', 'quadril', (0, 310, 0), 0), ('pescoco', 'quadril', (0, 344, 90), 0), ('cabeca', 'pescoco', (0, 336, 150), 0), *(('tub' + k, 'casco', b, 0) for k, (b, _) in TB.items()), ('coxaf', 'quadril', (102, 344, 36), 1), ('pef', 'coxaf', (226, 456, 140), 1), ('coxat', 'quadril', (98, 342, -132), 1), ('pet', 'coxat', (176, 454, -252), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def osso(parte, nome, q): return 'quadril' if parte == 'corpo' else 'cabeca' if nome != 'pescoco' else 'pescoco' if q[2] > 120 else 'quadril'
def cara(t): a, Y, z = P_(A, t); a = abs(a); t.cor(AZ_); t.cor(AZS, (t.n[..., 1] < -.45) | t.eh('pescoco') & (z < 150)); b = (z > 170) & (Y > 352 - .16 * a + 7 * abs((a / 26) % 1 - .5)) & (a < 60); t.cor(SA, b); t.cor(SAE, b & (t.n[..., 1] < -.55)); return t.img
def corpo_(t): a, Y, z = P_(A, t); t.cor(MR); t.cor(LIE, Y > 362); t.cor(LI, Y > 400); t.cor(MR, abs(Y - 400) < 2.4); return t.img
FO = dict(casco=u1('casco', casco_, 1.), espuma=u1('casco', espuma_, .7), crista=u1('casco', espuma_, .7), pinga=u1('casco', espuma_, .6), ouro=u1('casco', ouro_t, .6), nadaf=(('coxaf', 'pef'), (.62,), nada_(.50, .09), 1.1), nadat=(('coxat', 'pet'), (.62,), nada_(.50, .09), 1.), **tubos_f('c', 'd', 'e'))
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cara, 1.8), corpo=(corpo_, .8)), FO); N_ = lambda x, y=0, z=0: {'pescoco': (x, y, z)}; REC = lambda z, y=0.: {'@~pescoco': (0, y * .5, z * .5, 0, 1), '@~cabeca': (0, y * .5, z * .5, 0, 1)}
M = Mare(m, A, ['f_E', 'f_D', 't_E', 't_D'], {'f_E': 0, 't_D': .12, 'f_D': .5, 't_E': .62}, .21, TB, lambda t, f: {'pescoco': (1. * f * S(t, 1, .1), 0, 0)})
def leque(g): return {'tubd': (g * D, 0, g), 'tube': (-g * D, 0, -g)}       # g > 0 junta os tubos de fora ao do meio
def golpe(Z):                                                              # recolhe a cabeca, ergue a frente do casco e desaba com a barra no alvo
    guarda = {**M.no, 'pos': (0, -.05, -.10), 'quadril': (5, 0, 0), **REC(-.13), **leque(12), **M.todos(-.05)}; ergue = {**M.no, '@f_E': (0, .24, .10, 14, 1), '@f_D': (0, .24, .10, 14, 1), 'pos': (0, .16, .02), 'quadril': (-24, 0, 0), **REC(-.12), **leque(16), **M.todos(.02)}
    cai_ = {**M.abre(.06, 0, .10), 'pos': (0, -.13, .24), 'quadril': (13, 0, 0), **REC(-.05), **leque(-14), **M.todos(.09), 'cabeca': (-6, 0, 0)}
    return cena((0, Z), (.22, guarda), (.42, ergue), (.47, {**ergue, 'quadril': (-26, 0, 0)}), (.57, cai_, 'bate'), (.68, {**cai_, 'pos': (0, -.10, .20), 'quadril': (6, 0, 0), **M.todos(-.02)}), (1, Z))
M.clipes(dict(espera=3., andar=1.15, ataque=1.5, dano=1., vitoria=1.5, queda=2.1), golpe, .55, vit=lambda t, h, g: {**M.todos(.07 * h - .03 * g), **leque(-8 * h)}, fim={**leque(-9), **M.todos(-.06), **N_(3), 'cabeca': (1, 8, 6)}, dor={**REC(-.10), **leque(10), **M.todos(-.05)})
# natural: testa os tres tubos em ordem e afasta uma pata para drenar o casco. reacao (mare baixa): recolhe o pescoco e inclina as saidas para guardar a agua
V_ = lambda **k: {**M.pulso(**{**dict(c=-.03, d=-.03, e=-.03), **k})}; dre = {'@t_E': (.10, 0, -.06, 0, 1), 'quadril': (-5, 0, -9), 'pos': (.03, -.05, 0), **V_(d=.02), **leque(-5), **N_(-3, 10), 'cabeca': (-3, 14, 5)}
M.gesto('natural', 96, (8, {**V_(), 'pos': (0, -.03, 0), **N_(4)}), (15, {**V_(e=.09), **N_(-4, -12), 'cabeca': (-5, -10, 0)}), (21, V_()), (28, {**V_(c=.11), **N_(-8), 'cabeca': (-9, 0, 0)}), (34, V_()), (41, {**V_(d=.09), **N_(-4, 12), 'cabeca': (-5, 10, 0)}), (48, {**V_(), '@t_E': (.06, .12, -.03, 10, 1), 'quadril': (-1, 0, -3)}), (54, dre), (60, {**dre, 'quadril': (-6, 0, -10)}), (72, {**dre, 'quadril': (-4, 0, -7), 'cabeca': (0, 6, 2)}), (82, {'@t_E': (.03, .10, -.02, 8, 1), 'quadril': (0, 0, -1)}), (89, {'pos': (0, -.02, 0), **M.todos(-.01)}))
seco = {**REC(-.17, -.02), **leque(20), 'tubc': (-6, 0, 0), **M.todos(-.05), 'pos': (0, -.07, -.03), 'quadril': (-3, 0, 0)}
M.gesto('reacao', 48, (4, {**N_(5), 'cabeca': (8, 0, 0)}), (11, {**REC(-.08), **leque(6), 'pos': (0, -.02, 0)}), (22, seco), (32, {**seco, 'pos': (0, -.075, -.03), 'cabeca': (2, 0, 3)}), (41, {**REC(-.05), **leque(5), 'pos': (0, -.015, 0), 'cabeca': (-3, 0, 0)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_m(m, A, PL, 'reciforte_sifoes', 43, 318, 22, 20, 16, 16, longe=5., aperta=(1., .95), pup=(.2, .6), pinta_=lambda t, u, v: t.cor(NO_, (abs(v + .22 - .52 * u ** 2) < .11 * np.sqrt(np.clip(1 - (u / .84) ** 2, 0, 1))) & (abs(u) < .84)))
CA_ = caras_m(.05, 1.4, .6, .12)
for n_ in ('neutro', 'dormindo', 'ferido'): CA_[n_].update(SO)
CA_['piscadinha'].update(abre=1.6, arco=6.); CA_['feliz'].update(abre=1.25, baixo=.55, bravo=-.2); CA_['desconfiado'].update(abre=1.0, bravo=.3)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CA_, folga=2))
