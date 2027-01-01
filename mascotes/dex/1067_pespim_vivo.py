"""1067 Pespim, bebe: pintinho em forma de ovo, enrolado na propria linha de costura, de bico aberto. Desastrado: todo passo quase vira tropeco. Nome da ficha e numero provisorio.
O volume mora em pespim_corpo.py; cores em bordado_vivo.py; movimento em ave.py (bamboleio de pintinho: pendulo que pende para o pe que segura)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from bordado_vivo import *
from ave import pisa
import pespim_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Pespim', (1024, 1024), 15000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 440, 0), 0), ('cabeca', 'quadril', (0, 400, 0), 0), ('queixo', 'cabeca', (0, 206, 60), 0), ('crista', 'cabeca', (0, 90, 30), 0), ('cristab', 'cabeca', (0, 122, -62), 0), ('alca', 'cabeca', (120, 320, -96), 1), ('alcab', 'cabeca', (100, 450, -80), 1), ('coxaf', 'quadril', (60, 436, 34), 1), ('pef', 'coxaf', (62, 472, 78), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def corpo_t(t): a, Y, z = P_(A, t); b = abs(a); t.cor(LN); t.cor(LNE, Y > 428 - 78 * (np.maximum(b, -z) / 170) ** 2); t.cor(AM, (z > 92) & (Y < 246) & (Y > 170) & (b < np.interp(Y, (180, 205, 246), (38, 37, 24)))); boca_p(t, b, Y, z > 40, mc.BO, 7., z < 122, (3.2, .7)); return t.img
fv = lambda o: u1(o, fio_v, 1.); FO = {'bico': u1('cabeca', ama_, 1.3), 'bicob': u1('queixo', ama_, 1.2), 'lingua': u1('queixo', liso(LX, LXE, -.35), 1.), 'cristaa': u1('crista', crista_v, 1.), 'cristab': u1('cristab', crista_v, 1.), 'cristac': u1('cristab', crista_v, 1.), 'perninha': u1('coxaf', ama_, .3), 'pata': u1('pef', ama_, 1.), 'linhaa': fv('cabeca'), 'linhab': fv('cabeca'), 'linhac': fv('cabeca'), 'alcaa': fv('alca'), 'alcab': fv('alcab')}
PL = A.monta(m, mc.TRI, lambda *q: 'cabeca', dict(corpo=(corpo_t, 1.8)), FO); fecha_labio(m, A, PL, 'corpo', 186, 276, 28, 96, cai=26)
m.pendura = {'alcab_E', 'alcab_D'}
M = Ave(m, pernas={'f_E': ('coxaf_E', [], 'pef_E', []), 'f_D': ('coxaf_D', [], 'pef_D', [])}, molas={'crista': (3.2, .26, 13), 'cristab': (3.6, .26, 14), 'alca': (2.6, .20, 20), 'alcab': (2.3, .22, 14)}, fios=('alcab',)); no = M.no
CB = lambda x=0, y=0, z=0: {'cabeca': (x, y, z)}; Q = lambda x=0, y=0, z=0: {'quadril': (x, y, z)}; PO = lambda x=0, y=0, z=0: {'pos': (x, y, z)}; PE = lambda k, x=0, y=0, z=0, g=0: {'@f_' + k: (x, y, z, g, 1)}; PP = lambda x=0, y=0, z=0, g=0: {**PE('E', x, y, z, g), **PE('D', -x, y, z, g)}
esp = lambda t: M.soma({**no, **PO(.004 * S(t, 1, .1), -.004 + .004 * S(t, 2) + .012, 0), **Q(1.2 * S(t, 2, -.1), 0, 2.4 * S(t, 1, .1))}, CB(-1.5 * S(t, 2, -.2), 5 * S(t, 1, .32), 1.5 * S(t, 1, 0))); Z = esp(0)
def andar(t):
    f = lambda q: (*pisa(q, .085, .042, .60, 2, 3, 14), 1); return M.soma({**no, '@f_E': f(t), '@f_D': f(t + .5)}, M.corpo(t, .008, .016, 7.5, 7., .60), CB(3 * S(t, 2, .15), -5 * np.sin(2 * np.pi * (t - .36)), 3 * np.cos(2 * np.pi * (t - .40))), PO(0, .026, .006 * S(t, 2, .1)))
arma = {**no, **PO(0, -.012, -.060), **Q(-17), **CB(-7), **PE('E', 0, .03, .02, -14)}; vai = {**no, **PO(0, .010, .150), **Q(27), **CB(9), **PE('E', 0, 0, .13), **PE('D', 0, .012, .03, 12)}
ataque = cena((0, Z), (.28, arma), (.38, {**arma, **PO(0, -.014, -.068), **Q(-20)}), (.52, vai, 'bate'), (.62, {**vai, **PO(0, .0, .142), **Q(31), **CB(3)}), (.72, {**no, **PO(.012, 0, .10), **Q(-6, 0, -9), **PE('E', 0, 0, .13), **PE('D', 0, .035, .10, 6)}), (.86, {**no, **PO(-.006, 0, .035), **Q(4, 0, 5), **PE('E', 0, .028, .05, 8), **PE('D', 0, 0, .05)}), (1, Z))
bate = {**no, **PO(-.01, .01, -.085), **Q(-24, 9, 9), **CB(-8, 8, 0), **PE('E', 0, .045, .02, -20), **PE('D', 0, 0, -.03)}
dano = cena((0, Z), (.17, bate, 'bate'), (.40, {**no, **PO(.012, -.004, -.075), **Q(9, -6, -10), **CB(5), **PE('E', 0, 0, -.06), **PE('D', 0, .02, -.05, 8)}), (.66, {**no, **PO(-.004, 0, -.03), **Q(-3, 0, 5), **PE('E', 0, .015, -.03), **PE('D', 0, 0, -.03)}), (1, Z))
def vitoria(t):                                                            # dois pulinhos rodando; a linha chega depois
    h = abs(np.sin(2 * np.pi * t)); g = 1 - h; w = t - np.sin(4 * np.pi * t) / (4 * np.pi); return M.soma({**no, 'salto': .13 * h ** 1.1, **PO(0, -.020 * g ** 2, 0), **PP(.01 * h, 0, -.01 * h, 26 * h)}, Q(-6 * h + 5 * g ** 2, 0, 9 * S(t, 1)), CB(-9 * h, 0, 5 * S(t, 1, -.1)), {'quadril': (0, 360 * w, 0)})
gd = lambda y, g, x=0: {'@f_E': (0, y, .02, g, 1), '@f_D': (0, y, .02, g, 1)}
fim = {**no, **PO(0, -.01, -.05), **Q(-86, 0, 10), **CB(-3, 4, 0), '@f_E': (0, 0, 0, -86, 0), '@f_D': (0, 0, 0, -86, 0)}
queda = cena((0, Z), (.13, bate, 'bate'), (.27, {**no, **PO(.014, 0, -.06), **Q(10, 0, -13), **PE('E', 0, 0, -.05), **PE('D', 0, .03, -.02, 6)}), (.38, {**no, **PO(0, 0, -.05), **Q(-18, 0, 5), **PE('E', 0, .03, .0, -18), **PE('D', 0, 0, -.04, -8)}), (.56, {**fim, **Q(-92, 0, 14)}, 'cai'), (.66, {**fim, 'salto': .018, **Q(-74, 0, 4)}, 'bate'), (.76, {**fim, **Q(-90, 0, 13)}, 'cai'), (.87, fim), (1, fim))
M.faz(dict(espera=2.6, andar=.52, ataque=1.1, dano=.85, vitoria=1.25, queda=1.8), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: o pe engancha na linha, ele olha para baixo e da uma voltinha para se soltar. reacao (ponta puxada): finca os dois pes e resiste
preso = lambda y, g=0: {**PE('E', .012, y, .05, g)}; gira_ = lambda g, k, h=.03: {'quadril': (0, g, 6 if k == 'E' else -6), **PO(.010 if k == 'D' else -.010, 0, 0), '@f_' + k: (0, h, 0, 8, 0), '@f_' + ('D' if k == 'E' else 'E'): (0, 0, 0, 0, 0)}
M.gesto('natural', 72, (7, {**Q(3, 0, 3), **CB(4, 6), **PO(-.008)}), (14, {**Q(2, 0, 7), **CB(9, 14, -3), **PO(-.018), **preso(.035, 6)}), (20, {**Q(5, 0, 9), **CB(16, 18, -4), **PO(-.020), **preso(.060, 12)}), (26, {**Q(4, 0, 6), **CB(14, 17, 0), **PO(-.018), **preso(.035, -6)}), (32, {**Q(6, 0, 10), **CB(17, 18, -4), **PO(-.021), **preso(.066, 14)}), (40, {**Q(7, 0, 11), **CB(20, 20, -5), **PO(-.022), **preso(.075, 16)}), (46, {**Q(7, 0, 11), **CB(21, 21, -5), **PO(-.022), **preso(.076, 17)}),
    (50, gira_(80, 'D')), (54, gira_(165, 'E')), (58, gira_(255, 'D')), (62, {**gira_(345, 'E', .012)}), (65, {**Q(6, 366, -4), **CB(5)}), (69, {**Q(-3, 360, 2), **CB(-6)}))
finca = {**PO(0, -.016, .045), **Q(-21), **CB(-9), **PP(.018, 0, .055)}
M.gesto('reacao', 36, (4, {**Q(-8, -8, 0), **CB(-5, -12), **PO(0, 0, -.028)}, 'bate'), (9, {**finca, **Q(-10), **PP(.018, .022, .055), **PO(0, 0, -.01)}), (13, {**finca, **Q(-24)}, 'cai'), (16, finca), (21, {**finca, **PO(.004, -.017, .040), **Q(-24, 3, 2)}), (25, {**finca, **PO(-.004, -.016, .044), **Q(-20, -3, -2)}), (31, {**Q(7), **CB(4), **PO(0, 0, .012), **PP(.004, .010, .012)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_u(m, A, PL, 'pespim', (76, 184, 100), (.50, .14, .85), 42, 48, 4, w=.52, olhar=(-.34, .24), fecha=2)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, {k: {**c, 'olharY': c.get('olharY', .42)} for k, c in caras_p4(0., 1.95, 1.05, 1.).items()}, folga=2))
