"""1072 Praterrante, crianca: quadrupede baixinho que anda com um prato fundo nas costas e uma ervilha solta em cima. Cuidadoso: o corpo se mexe, o prato quase nao. Nome da ficha e numero provisorio.
O volume mora em praterrante_corpo.py; cores em louca_vivo.py; movimento em carga.py (sequencia lateral de tartaruga; a ervilha rola de verdade)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from louca_vivo import *
import praterrante_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Praterrante', (1024, 1024), 20000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 250, 10), 0), ('cabeca', 'quadril', (0, 206, 226), 0), ('queixo', 'cabeca', (0, 180, 356), 0), ('orelha', 'cabeca', (86, 96, 300), 1), ('prato', 'quadril', (0, 160, 0), 0), ('ervilha', 'prato', mc.ER, 0), ('fitab', 'quadril', (152, 240, 178), 1), ('fitat', 'quadril', (176, 238, -100), 1), ('braco', 'quadril', (118, 285, 238), 1), ('antebraco', 'braco', (130, 342, 246), 1), ('mao', 'antebraco', (144, 398, 257), 1), ('coxa', 'quadril', (118, 285, -96), 1), ('canela', 'coxa', (131, 342, -95), 1), ('pe', 'canela', (144, 398, -115), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
def corpo_t(t):
    a, Y, z = P_(A, t); b = abs(a); s = t.n @ SD > .46; t.cor(CR); t.cor(CRE, s | (Y > 262 + .1 * (z - 200)) & (z > 190)); h = (z < 206 - .25 * (Y - 200)) & (Y < 292) | (b > 62) & (np.hypot((z - 252) / 66, (Y - 236) / 84) < 1); h &= ~((b > 62) & (np.hypot((z - 262 - .2 * (Y - 270)) / 23, (Y - 274) / 38) < 1)); h |= (b > 78) & (z < 316) & (z > 230) & (Y > 120) & (Y < 200) & (Y > 120 + (z - 230) * .5); t.cor(CO, h); t.cor(COE, h & (s | (Y > 262))); boca_p(t, b, Y, z > 330, mc.BO, 7., z < 398, (3.4, .8)); return t.img
pe_ = lambda z: pata_v(A, 366, 44, 4, (144, z)); PT = lambda o: (o, (.42, .84))
FO = {'lingua': u1('queixo', liso(LX, LXE, -.35), 1.), 'telha': u1('cabeca', co_, 1.), 'orelha': u1('orelha', pena_v(CR, COE, sombra=.05), 1.), 'prato': u1('prato', disco_louca(A, mc.PC, (0, 1, 0), 224, False, 12), 2.4), 'ervilha': u1('ervilha', erv_, 1.), **{f'{q}{l}': v for l, z, o in (('b', 257, ('braco', 'antebraco', 'mao')), ('t', -115, ('coxa', 'canela', 'pe'))) for q, v in (('pata', (o, (.42, .90), pe_(z), 1.)), ('casco', u1(o[2], pe_(z), 1.)))}, **lacos('quadril', 'lb', 'fitab'), **lacos('quadril', 'lt', 'fitat')}
PL = A.monta(m, mc.TRI, lambda *q: 'quadril', dict(corpo=(corpo_t, 1.7)), FO); s_ = suave_; lb_ = labio(160, 222, 40, 356, 26.)
def pele(a, Y, z): c = s_((z - 170) / 90); q = lb_(a, Y, z); return [c * (1 - q), c * q]
pesap(m, A, PL, 'corpo', ('quadril', 'cabeca', 'queixo'), pele)
M = Carga(m, nivela={'prato': .55}, rola=('ervilha', 'prato', 44 * K, .20, 1.15, .22), molas={'orelha': (3., .26, 16), 'fitab': (2.4, .20, 24), 'fitat': (2.2, .20, 24)}); no = M.no; L = M.L
def olha_(t): f = lambda a, b: float(suave_((t - a) / b)); u = f(.20, .08) - f(.62, .08); return CB(-5 * u, 15 * u, 4 * u)
esp = lambda t: M.soma({**no, **PO(.004 * S(t, 1, .1), -.012 + .005 * S(t, 2), 0), **Q(.8 * S(t, 2, -.1), 0, 1. * S(t, 1, .1)), **CB(-1.2 * S(t, 2, -.2))}, olha_(t)); Z = esp(0)
def andar(t): return M.soma({**no, **M.marcha(t, .78, .24, .72, 2, 12, 12)}, M.peso(t, .012, .014, 2.2, 1.4), PO(0, -.012), CB(2 * S(t, 2, .12), 3 * S(t, 1, .2), 1.5 * S(t, 1, .1)))
arma = {**no, **PO(0, -.045, -.085), **Q(-5), **CB(15)}; vai = {**no, **PO(0, -.020, .120), **Q(6), **CB(-13), **PE('bE', .05, 0, .42), **PE('bD', .05, 0, .36)}
ataque = cena((0, Z), (.30, arma), (.40, {**arma, **PO(0, -.052, -.095), **CB(18), **PE('bE', .05, .12, .12)}), (.52, vai, 'bate'), (.62, {**vai, **PO(0, -.024, .128), **CB(-17)}), (.76, {**no, **PO(0, -.022, .055), **Q(-2), **CB(4), **PE('bE', .05, .14, .24), **PE('bD', .05, 0, .30)}), (.88, {**no, **PO(0, -.016, .015), **PE('bD', .03, .12, .12)}), (1, Z))
bate = {**no, **PO(-.03, -.03, -.075), **Q(-7, 5, 8), **CB(-14, 12, 8), **PE('bE', .05, .20, -.05, -8)}
dano = cena((0, Z), (.16, bate, 'bate'), (.38, {**no, **PO(.022, -.055, -.055), **Q(4, -3, -6), **CB(10, -8, -5), **PE('bE', .12, 0, -.22), **PE('D', .12, 0, -.10)}), (.62, {**no, **PO(-.008, -.025, -.02), **Q(-1, 0, 2), **CB(-3, 3, 0), **PE('bE', .05, .12, -.10), **PE('D', .06, 0, -.05)}), (.82, {**no, **PO(0, -.016, 0), **PE('D', .03, .10, -.02)}), (1, Z))
def vitoria(t):                                                            # dois saltinhos: a ervilha pula com ele e o prato apara
    h = abs(np.sin(2 * np.pi * t)); g = (1 - h) ** 2; e = S(t, 1); return M.soma({**no, 'salto': .11 * h, **PO(0, -.045 * g, 0), **P4(.02 * h, 0, 0, 16 * h)}, Q(-6 * h * abs(e), 0, 5 * e), CB(-12 * h + 4 * g, 0, 7 * e))
deita = {**no, **PO(0, -.76 * L, -.01), **Q(1.5, 0, 2), '@E': (.34, 0, -.18, 0, 1), '@D': (.34, 0, -.18, 0, 1), '@bE': (.38, 0, .26, 0, 1), '@bD': (.38, 0, .26, 0, 1), **CB(15, 10, 9)}
queda = cena((0, Z), (.12, bate, 'bate'), (.30, {**no, **PO(.02, -.06, -.05), **Q(5, 0, -7), **CB(10, 0, -6), **PE('bE', .14, 0, -.10), **PE('D', .14, 0, -.05)}), (.46, {**deita, **PO(-.01, -.45 * L, -.02), **Q(7, 0, 6), **CB(4, 0, 6)}), (.60, {**deita, **PO(0, -.80 * L, -.01), **CB(20, 6, 4)}, 'cai'), (.69, {**deita, **PO(0, -.70 * L, -.01), **CB(8, 8, 6)}, 'bate'), (.80, deita, 'cai'), (1, deita))
M.faz(dict(espera=3., andar=1.0, ataque=1.15, dano=1., vitoria=1.3, queda=1.9), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: inclina o corpo em roda, uma pata de cada vez, para a ervilha circular, e a centraliza. reacao (esbarrao): cede e compensa com os joelhos do lado oposto
def roda_(t):
    k = float(suave_((t - .14) / .14) * suave_((.80 - t) / .14)); w = 2 * np.pi * 2.0 * np.clip((t - .14) / .62, 0, 1); return {**Q(6.5 * k * np.cos(w), 0, -6.5 * k * np.sin(w)), **PO(0, -.030 * k, 0), **EV(.085 * k * np.sin(w), .085 * k * np.cos(w)), **CB(-4 * k * np.cos(w), 20 * k * np.sin(w + .5), 5 * k * np.sin(w))}
M.gesto('natural', 84, (10, {**CB(-10), **PO(0, .006)}), (17, {**CB(-13), **PO(0, -.02)}), (47, CB(-13)), (53, CB(-13)), (66, {**CB(-9, 0, 5), **PO(0, -.012)}), (75, {**CB(5), **PO(0, .004)}), mais=roda_)
cede = {**PO(-.050, -.050, 0), **Q(0, 0, 8), **PE('D', .24, 0, 0), **PE('bD', .24, 0, 0), **CB(-3, 16, -9)}
M.gesto('reacao', 42, (4, {**PO(-.022, -.012, 0), **Q(0, 0, 5), **CB(-6, 14, 3)}, 'bate'), (9, {**cede, **PE('D', .24, .10, 0), **PE('bD', .24, .10, 0), **PO(-.038, -.032, 0)}), (13, {**cede, **PO(-.056, -.062, 0)}, 'cai'), (19, cede), (25, {**cede, **PO(.012, -.034, 0), **Q(0, 0, -4), **CB(-3, 6, 5)}), (31, {**cede, **PO(-.006, -.022, 0), **Q(0, 0, 2), **CB(-5, 0, 0)}), (37, {**PO(0, -.010, 0), **PE('D', .10, .10, 0), **PE('bD', .10, .10, 0)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_u(m, A, PL, 'praterrante', (56, 128, 424), (.36, .10, .93), 27, 36, 6, iris=AZUL, volta='f8ead0', w=.60, olhar=(-.10, .04), fecha=4)
print('ervilha (cm):', {k: round(v, 1) for k, v in M.log.items()})
if __name__ == '__main__': r = grava(m, __file__, pinta, MED, caras_p4(-.05, 1.8, 1.1, 1.), folga=2); print('ervilha (cm):', {k: round(v, 1) for k, v in M.log.items()}); sys.exit(r)
