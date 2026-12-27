"""1012 Salicraca, adulta: tartaruga-recife enorme, casco azul de treliça dourada com barra creme rebitada, crista de sal com cinco tubos grandes e quatro azuis pequenos, pescoco em aneis e quatro nadadeiras em lamina. Guardia da mare. Sem boca aberta. Numero provisorio.
O volume mora em salicraca_corpo.py; cores, olho e gestos da familia em mare_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from mare_vivo import *
import salicraca_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); D = mc.D; b_ = lambda a0, Y0, a1, Y1: ((a0, Y0, -8 - a0 * D), (a1, Y1, -8 - a1 * D)); TB = {'c': b_(0, 150, 0, 14)}
for k, s in (('d', 1), ('e', -1)): TB.update({'m' + k: b_(s * 98, 178, s * 137, 72), 'b' + k: b_(s * 166, 236, s * 219, 148), 'p' + k: b_(s * 54, 152, s * 66, 84), 'q' + k: b_(s * 134, 202, s * 160, 142)})
m = Mascote('Salicraca', (1024, 1024), 20000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 322, -30), 0), ('casco', 'quadril', (0, 290, -8), 0), ('pescoco', 'quadril', (0, 334, 96), 0), ('cabeca', 'pescoco', (0, 300, 170), 0), *(('tub' + k, 'casco', b, 0) for k, (b, _) in TB.items()), ('coxaf', 'quadril', (98, 328, 44), 1), ('pef', 'coxaf', (264, 468, 236), 1), ('coxat', 'quadril', (90, 324, -136), 1), ('pet', 'coxat', (200, 468, -298), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def osso(parte, nome, q): return 'quadril' if parte == 'corpo' else 'cabeca' if nome != 'pescoco' else 'cabeca' if q[2] > 170 else 'pescoco' if q[2] > 120 else 'quadril'
def cara(t):
    a, Y, z = P_(A, t); a = abs(a); pc = t.eh('pescoco'); r = np.sqrt(a ** 2 + (Y - 262) ** 2 + (.75 * (z - 215)) ** 2); q = (r % 30) / 30; t.cor(AZ_); t.cor(AZS, (t.n[..., 1] < -.35)); t.cor(LIE, pc); t.cor(SA, pc & (q < .20) & (Y > 300)); t.cor(LI, pc & (q >= .20) & (q < .58)); t.cor(AZS, pc & (Y < 272))
    lab = 306 - .17 * a - 5 * np.clip(1 - a / 14, 0, 1) * 0 + 5 * np.clip(1 - a / 16, 0, 1); b = ~pc & (z > 176) & (Y > lab - 15); t.cor(SA, b); t.cor(SAE, b & (Y > lab + 3)); t.cor(NO_, b & (abs(Y - lab - 3) < 1.1)); t.cor(NO_, ~pc & (np.hypot(a - 14, (Y - 282) * 1.5) < 2.6) & (z > 260)); return t.img
def corpo_(t): a, Y, z = P_(A, t); q = ((Y - 300) % 34) / 34; t.cor(MR); t.cor(LIE, Y > 334); t.cor(LI, (Y > 334) & (q > .5)); return t.img
FO = dict(casco=u1('casco', casco_, 1.), barra=u1('casco', fita_c(A, -8, 250.), 1.2), crista=u1('casco', espuma_, .7), ouro=u1('casco', ouro_t, .6), no=u1('casco', sal_, .7), nadaf=(('coxaf', 'pef'), (.62,), nada_(.56, .14, 4, 1), 1.1), nadat=(('coxat', 'pet'), (.62,), nada_(.56, .14, 4, 1), 1.), mangaf=u1('coxaf', manga_, .8), mangat=u1('coxat', manga_, .8), conta=u1('coxaf', sal_, .7), **tubos_f('c', 'md', 'me', 'bd', 'be', z=('pd', 'pe', 'qd', 'qe')))
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cara, 2.), corpo=(corpo_, .7)), FO); nm = [o[0] for o in m.ossos]
for q in m.pecas:                                                          # as contas de tras seguem a nadadeira de tras
    if q['osso'] == 'coxaf' and 'carta' in q and q['carta'][..., 2].max() < 0: q['osso'] = 'coxat'; q['J'] = np.where(q['J'] == nm.index('coxaf_E'), nm.index('coxat_E'), q['J'])
N_ = lambda x, y=0, z=0: {'pescoco': (x, y, z)}; REC = lambda z, y=0.: {'@~pescoco': (0, y * .5, z * .5, 0, 1), '@~cabeca': (0, y * .5, z * .5, 0, 1)}
M = Mare(m, A, ['f_E', 'f_D', 't_E', 't_D'], {'f_E': 0, 't_D': .14, 'f_D': .5, 't_E': .64}, .62, TB, lambda t, f: {'pescoco': (1.2 * f * S(t, 1, .1), 0, 0)})
def leque(g): return {'tub' + k + l: (s * g * w * D, 0, s * g * w) for k, w in (('m', .7), ('b', 1.), ('p', .4), ('q', .85)) for l, s in (('d', 1), ('e', -1))}
G_ = lambda c=0., m_=0., b=0., p_=0., q=0.: M.pulso(c=c, md=m_, me=m_, bd=b, be=b, pd=p_, pe=p_, qd=q, qe=q)
def golpe(Z):                                                              # mare: ergue-se nas nadadeiras de tras, abre as da frente e desaba, com os nove tubos em leque
    recua = {**M.no, 'pos': (0, -.10, -.22), 'quadril': (6, 0, 0), **N_(8), 'cabeca': (6, 0, 0), **REC(-.16), **leque(10), **G_(-.10, -.10, -.10)}
    ergue = {**M.no, '@f_E': (.24, .95, .35, 18, 1), '@f_D': (-.24, .95, .35, 18, 1), 'pos': (0, .42, -.05), 'quadril': (-27, 0, 0), **N_(14), 'cabeca': (14, 0, 0), **REC(.10, .05), **leque(14), **G_(-.06, -.06, -.06)}
    desaba = {**M.abre(.12, 0, .20), 'pos': (0, -.36, .55), 'quadril': (11, 0, 0), **N_(-6), 'cabeca': (-7, 0, 0), **REC(.14), **leque(-13), **G_(.26, .22, .20, .12, .12)}
    return cena((0, Z), (.20, recua), (.42, ergue), (.48, {**ergue, 'quadril': (-29, 0, 0)}), (.57, desaba, 'bate'), (.68, {**desaba, 'pos': (0, -.28, .48), 'quadril': (6, 0, 0), **leque(-6), **G_(.05, .05, .05)}), (.86, {**M.no, 'pos': (0, -.10, .14)}), (1, Z))
M.clipes(dict(espera=3.6, andar=1.6, ataque=1.9, dano=1.1, vitoria=2., queda=2.5), golpe, .42, vit=lambda t, h, g: {'pos': (0, .38 * h - .22 * g, 0), 'salto': 0., **M.abre(0, 0, 0), 'quadril': (-6 * h + 2 * g, 0, 3 * S(t)), **G_(.24 * h - .06 * g, .18 * h - .06 * g, .14 * h - .05 * g, .08 * h, .08 * h), **leque(-9 * h), **N_(-9 * h), 'cabeca': (-8 * h, 0, 0)}, fim={**leque(-7), **G_(-.13, -.12, -.10), **N_(3), 'cabeca': (1, 9, 6)}, dor={**REC(-.18), **leque(9), **G_(-.10, -.10, -.08)})
# natural: assenta as nadadeiras, expande a garganta e leva a pressao do centro as bordas. reacao (cardume perto): desvia o pescoco e reduz os pulsos a uma cascata suave
papo = {**REC(.10, -.05), **N_(-7), 'cabeca': (9, 0, 0)}
M.gesto('natural', 120, (8, {'@f_E': (.10, .16, .05, 8, 1), 'quadril': (0, 0, -2), 'pos': (-.03, 0, 0)}), (15, {'@f_E': (.12, 0, .06, 0, 1), '@f_D': (-.10, .16, .05, 8, 1), 'quadril': (0, 0, 2), 'pos': (.03, -.03, 0)}), (24, {**M.abre(.12, 0, .05), 'pos': (0, -.12, 0), **G_(-.10, -.10, -.08), **N_(6), 'cabeca': (5, 0, 0)}), (38, {**M.abre(.12, 0, .05), 'pos': (0, -.06, 0), **papo, **G_(-.06, -.08, -.08)}), (48, {**M.abre(.12, 0, .05), 'pos': (0, -.04, 0), **papo, **G_(.26, -.04, -.08, .02)}), (57, {**M.abre(.12, 0, .05), 'pos': (0, -.03, 0), **papo, **G_(.20, .22, -.02, .12, .03), **leque(-4)}), (67, {**M.abre(.12, 0, .05), 'pos': (0, -.02, 0), **papo, **G_(.20, .20, .20, .12, .12), **leque(-9)}), (73, {**M.abre(.12, 0, .05), 'pos': (0, -.02, 0), **papo, **G_(.17, .19, .22, .10, .12), **leque(-10)}), (90, {**M.abre(.10, 0, .04), 'pos': (0, -.10, 0), **G_(-.03, .02, .08), **leque(-3), **N_(4), 'cabeca': (3, 0, 0)}), (104, {'@f_E': (.05, .10, .02, 5, 1), '@f_D': (-.06, 0, .02, 0, 1), 'pos': (0, -.03, 0), **G_(-.03, -.03, -.02)}))
des = {**N_(3, -22, -4), 'cabeca': (5, -20, -5), 'quadril': (1, -4, 0), 'pos': (-.05, -.08, 0)}
M.gesto('reacao', 60, (4, {'cabeca': (-3, 10, 0), **G_(.10, .08, .06)}), (13, {**N_(1, -10), 'cabeca': (2, -9, -2), **G_(.02, .06, .04), **leque(3)}), (27, {**des, **G_(-.05, .03, .06, 0, .03), **leque(6)}), (35, {**des, **G_(-.03, -.03, .07, .03, 0), **leque(7)}), (43, {**des, **G_(.03, -.05, .02), **leque(5), 'cabeca': (6, -16, -4)}), (52, {**N_(0, -5), 'cabeca': (1, -4, 0), **G_(.01, .02, -.01)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_m(m, A, PL, 'salicraca', 47, 268, 24, 17, 21, 12, longe=6., sobe=.009, aperta=(1., .95), pup=(.15, .66))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_m(.65, 1.45, .5, .6), folga=2))
