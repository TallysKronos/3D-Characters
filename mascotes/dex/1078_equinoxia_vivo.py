"""1078 Equinoxia, adulto: fita em oito com duas cabecas de juba, uma desperta e outra em repouso, presas por lacos de ouro. Serena: a onda passa de uma para a outra. Nome da ficha e numero provisorio.
O volume mora em equinoxia_corpo.py; cores em seda_vivo.py; movimento em fita.py (quatro cadeias fechadas por IK no cruzamento e atras da juba)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from seda_vivo import *
from seda import em
import equinoxia_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Equinoxia', (2048, 1024), 34000, min_tri=300)
JB = [0., .21, .37, .53, .69, .85]; JC = [0., .22, .44, .64, .84]; X = lambda t, s: V(*em(A, t + 'e', s)) * ([1, 1, 1] if s else [0, 1, 1])
m.osso('quadril', None, p(0, 462, 60)); m.osso('cabeca2', 'quadril', p(0, 454, 104)); ant = dict(E='quadril', D='quadril')
for i, s in enumerate(JB):
    for l, e in (('E', 1), ('D', -1)): q = X('baixo', s); m.osso(f'ba{i}_{l}', ant[l], p(e * q[0], q[1], q[2])); ant[l] = f'ba{i}_{l}'
m.osso('no', 'ba5_E', p(0, 236, 46)); ant = dict(E='no', D='no')
for i, s in enumerate(JC):
    for l, e in (('E', 1), ('D', -1)): q = X('cima', s); m.osso(f'ci{i}_{l}', ant[l], p(e * q[0], q[1], q[2])); ant[l] = f'ci{i}_{l}'
m.osso('nuca', 'ci4_E', p(0, 98, -78)); m.osso('colo1', 'no', p(0, 226, 52)); m.osso('colo2', 'colo1', p(0, 184, 68)); m.osso('cabeca', 'colo2', p(0, 142, 92))
JR = {'jua': (24, 100, 112), 'jub': (32, 112, 104), 'juc': (32, 132, 102)}; SR = {'soa': (16, 426, 120), 'sob': (28, 442, 120), 'soc': (28, 464, 128)}
for D_, pai in ((JR, 'cabeca'), (SR, 'cabeca2')):
    for n_, c in D_.items(): m.osso(n_, pai, p(*c), True)
m.osso('crista', 'cabeca', p(0, 92, 148)); m.osso('fitaa', 'no', p(0, 228, 76)); m.osso('fitab', 'cabeca2', p(0, 424, 156))
def rosto(t, a, Y, z, y0, dorme_=False):
    b = abs(a); s = t.n @ SD > .46; t.cor(FC); t.cor(FCE, s); h = z < y0[1]; t.cor(FV, h); t.cor(FVE, h & s); v = (b < .30 * (y0[0] - z)) & (b > .30 * (y0[0] - z) - 9) & (t.n[..., 1] > .1) & (z < y0[0]); t.cor(FT, v | (b < 3 + .16 * (y0[0] - 20 - z)) & (z < y0[0] - 20) & (t.n[..., 1] > .3)); t.cor(TT, (np.hypot(b - 6, z - y0[2]) < 1.8) & (t.n[..., 1] > -.2))
def cranio_t(t): a, Y, z = P_(A, t); rosto(t, a, Y, z, (212, 96, 220)); t.cor(TT, (abs(Y - 161 - .02 * abs(a) + .28 * (218 - z)) < 1.1) & (z > 172)); return t.img
def sono_t(t):
    a, Y, z = P_(A, t); rosto(t, a, Y, z, (236, 122, 244))
    for e in (1, -1): dorme(t, a, Y, z, (e * 25, 480, 196), (.80 * e, .42, .42), 15, .24, .12, -14 * e)
    return t.img
cb = lambda s, x: (s > .20) & (s < .80 + .16 * x); vb = lambda s, x: (abs(x) < .3) & (abs(s - .80) < .03)
cc = lambda s, x: (s > .22) & (s < .9); MR = lambda o, c=(FT, FTE), r=(FC, FCE), **k: u1(o, mecha_v(c, r, **k), 1.2); CRM = (FC, FCE); VMH = (FT, FTE)
FO = {**{'baixo' + l: (('quadril',), (), banda_t(A, 'baixo' + l, cb, [(.55, 0, 40, .52, True)]), 2.) for l in 'ed'}, **{'cima' + l: (('quadril',), (), banda_t(A, 'cima' + l, cc), 1.5) for l in 'ed'}, 'colo': (('quadril',), (), banda_t(A, 'colo', lambda s, x: abs(x) > 9), 1.2),
      'crista': u1('crista', mecha_v(), 1.), 'orelha': u1('cabeca', mecha_v(CRM), 1.), 'jubaa': MR('jua', r=None), 'jubab': MR('jua', CRM, VMH, de=.05, ate=.8, x0=-.5), 'jubac': MR('jub', de=.02, ate=.55, x0=.3), 'jubad': MR('juc', CRM, VMH, de=.25, ate=1.1, x0=.3), 'jubae': MR('juc', r=None),
      'sonoa': MR('soa', de=.0, ate=.6, x0=-.4), 'sonob': MR('soa', CRM, VMH, de=.3, ate=1.1, x0=.4), 'sonoc': MR('sob', de=.02, ate=.5, x0=.3), 'sonod': MR('sob', CRM, VMH, de=.35, ate=1.1, x0=.2), 'sonoe': MR('soc', r=None), **lacos_s('no', 'la', amarela_, 'fitaa'), **lacos_s('cabeca2', 'lb', amarela_, 'fitab')}
PL = A.monta(m, mc.TRI, lambda parte, *q: 'cabeca2' if parte == 'sono' else 'cabeca', dict(corpo=(cranio_t, 1.8), sono=(sono_t, 1.8)), FO)
veste(m, A, {**{'baixo' + l.lower(): ([*[f'ba{i}_{l}' for i in range(6)], 'no'], [*JB, .97]) for l in 'ED'}, **{'cima' + l.lower(): ([*[f'ci{i}_{l}' for i in range(5)], 'nuca'], [*JC, .97]) for l in 'ED'}, 'colo': (['no', 'colo1', 'colo2', 'cabeca'], [0, .1, .48, .84])})
BN, CN = (lambda l: [f'ba{i}_{l}' for i in range(6)]), (lambda l: [f'ci{i}_{l}' for i in range(5)]); sg, sc = [1, 0, .4, .6, .8, .9, 1], [1, 1, 1, 1, 1, 1]
M = Fita(m, cadeias={'E': (BN('E'), 'no', sg), 'D': (BN('D'), 'no', sg), 'U': (CN('E'), 'nuca', sc), 'W': (CN('D'), 'nuca', sc), 'C': (['colo1', 'colo2'], 'cabeca', [1, .8, .5])}, cabecas={'no': .7, 'nuca': .7, 'cabeca': .9, 'cabeca2': .7}, pes=('E', 'D'), leve=('fita', 'so'), molas={'jua': (1.7, .28, 12), 'jub': (1.5, .28, 13), 'juc': (1.8, .28, 13), 'crista': (2., .28, 9), 'soa': (1.8, .3, 10), 'sob': (1.6, .3, 10), 'soc': (1.9, .3, 9), 'fitaa': (1.6, .18, 24), 'fitab': (1.8, .2, 20)}); no = M.no
TP = lambda x=0, y=0, z=0, abre=0: topo(M, x, y, z, abre, ('C', 'U', 'W')); HC = lambda x=0, y=0, z=0: leva(M, 'C', x, y, z)
def CI(abre=0., y=0., z=0.): return {k: v for l, e in (('U', 1), ('W', -1)) for i, w in ((1, .5), (2, 1.), (3, 1.), (4, .6)) for k, v in J(l, i, e * abre * w, y * w, z * w).items()}      # as duas voltas de cima
JB_ = lambda k: {**lados('jua', (0, 0, 8 * k)), **lados('jub', (0, 0, 6 * k)), **lados('juc', (0, 0, -5 * k)), 'crista': (-6 * k, 0, 0)}
def ondas(t, k=1.):
    """A onda nasce na cabeca que dorme, sobe pelos dois lados, cruza no laco e chega na juba da desperta."""
    R = {}
    for l, e, d in (('E', 1, 0), ('D', -1, .0)): R = M.soma(R, M.onda(l, t, (.016 * k * e, .010 * k, .022 * k), .9, 1, d))
    for l, e in (('U', 1), ('W', -1)): R = M.soma(R, M.onda(l, t, (.012 * k * e, .012 * k, .016 * k), .8, 1, .45))
    return R
def olha_(t): f = lambda a, b: float(suave_((t - a) / b)); u = f(.14, .09) - f(.50, .10); return M.soma(CB(4 * u, 15 * u, 3 * u), HC(.03 * u, 0, .01 * u))
esp = lambda t: M.soma({**no, **TP(.012 * S(t, 1), .015 * S(t, 1, -.08), 0, -.006 * S(t, 1, -.08)), **PO(0, .004 + .004 * S(t, 1, .1), 0), **C2(1.4 * S(t, 1), 0, .8 * S(t, 1, .2)), **JB_(.35 * S(t, 1, -.35)), **HC(0, .008 * S(t, 1, -.3), 0)}, ondas(t), olha_(t)); Z = esp(0)
def andar(t):
    R, d, g = reveza(M, t, .34, .065, .64, .62); return M.soma({**no, **R}, Q(0, 4 * g, 2.2 * d), TP(.050 * d, .014 * S(t, 2, .1), .020 * S(t, 2), .010 * S(t, 2, .2)), ondas(t, 1.3), HC(-.028 * d, -.008 * S(t, 2, .1), 0), CB(1.5 * S(t, 2), 0, 1.5 * d), C2(2 * S(t, 2, .1), -3 * g, 1.5 * d), JB_(.5 * S(t, 2, -.15)))
arma = {**no, **TP(0, -.06, -.24, .07), **HC(0, -.02, -.10), **CI(.05, .04, -.04), **CB(-9), **C2(-3), **JB_(1.3)}; vai = {**no, **TP(0, -.13, .38, .04), **HC(0, -.07, .22), **CI(-.05, -.02, -.08), **CB(11), **JB_(-1.3), **PO(0, 0, -.02)}
ataque = cena((0, Z), (.34, arma), (.45, {**arma, **TP(0, -.07, -.27, .08), **CB(-12), **JB_(1.6)}), (.55, vai, 'bate'), (.63, {**vai, **TP(0, -.14, .40, .045), **CB(14)}), (.79, {**no, **TP(0, .02, .04, -.01), **CB(-3), **C2(-2), **JB_(.4)}), (1, Z))
bate = {**no, **TP(-.06, 0, -.20, .03), **HC(-.03, 0, -.08), **CI(.03, .02, 0), **CB(-13, 11, 9), **C2(-6, 4, 3), **JB_(1.4), **PO(0, .014, -.025)}
dano = cena((0, Z), (.17, bate, 'bate'), (.40, {**no, **TP(.06, -.12, -.03, .06), **HC(.02, -.03, .04), **CB(12, -7, -6), **C2(3, -2, -2), **JB_(-.8)}), (.64, {**no, **TP(-.025, .015, -.02, -.01), **CB(-3, 2, 2), **C2(-1.5)}), (.84, {**no, **TP(.008, -.008, 0), **CB(1)}), (1, Z))
def vitoria(t): e = S(t, 1); h = abs(e); g = (1 - h) ** 2; return M.soma({**no, **J('E', 1, 0, .085 * max(0, e) ** 1.5, 0), **J('D', 1, 0, .085 * max(0, -e) ** 1.5, 0), **PO(-.025 * e, .034 * h, 0)}, Q(0, 0, 3 * e), TP(-.09 * e, .07 * h - .08 * g, 0, -.02 * h + .04 * g), CI(.05 * h, .05 * h, 0), HC(-.04 * e, .02 * h, 0), CB(-11 * h, 6 * e, 8 * e), C2(-3 * h, 0, 4 * e), JB_(1.7 * h - .5 * g))
fim = {**no, **TP(.12, -.68, .18, .28), **HC(.12, -.27, .24), **CI(.10, -.26, -.02), **CB(18, 14, 14), **C2(2, 0, 1), **JB_(-1.6)}
queda = cena((0, Z), (.12, bate, 'bate'), (.30, {**no, **TP(.07, -.10, .01, .06), **HC(.02, -.03, .02), **CB(10, 0, -9), **JB_(.3)}), (.45, {**no, **TP(-.05, -.09, .02, .06), **HC(-.02, -.03, .02), **CB(5, 0, 9), **JB_(.3)}), (.63, {**fim, **TP(.12, -.71, .18, .29), **CB(25, 14, 16)}, 'cai'), (.71, {**fim, **TP(.12, -.62, .175, .26), **CB(12, 14, 12)}, 'bate'), (.82, fim, 'cai'), (1, fim))
M.faz(dict(espera=4.4, andar=1.5, ataque=1.45, dano=1.15, vitoria=1.8, queda=2.5), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: uma onda lenta passa de uma cabeca a outra. reacao (mudanca de luz): as duas se aproximam do cruzamento e trocam a direcao do olhar
def corre(t):
    R = {}; d = lambda s: np.exp(-((t - s) / .075) ** 2)                    # pulso que sobe: baixo .28 a .50, cruzamento .52, voltas de cima .56 a .70
    for l, e in (('E', 1), ('D', -1)): R.update({k: v for i in range(2, 6) for k, v in J(l, i, e * .10 * d(.24 + .055 * i), .02 * d(.24 + .055 * i), .05 * d(.24 + .055 * i)).items()})
    for l, e in (('U', 1), ('W', -1)): R.update({k: v for i in range(1, 5) for k, v in J(l, i, e * .08 * d(.53 + .04 * i), .05 * d(.53 + .04 * i), 0).items()})
    return M.soma(R, C2(-9 * d(.24), 0, 0), JB_(1.8 * d(.74)))
M.gesto('natural', 120, (12, {**TP(0, -.03, 0, .02), **CB(5)}), (24, {**TP(0, -.05, .01, .03), **CB(20, 0, 0), **HC(0, -.05, .05)}), (48, {**TP(0, 0, 0), **CB(10, 0, 0), **HC(0, -.02, .02)}), (67, {**TP(0, .055, -.01, -.02), **HC(0, .04, -.02), **CB(-13, 0, 0), **C2(3)}), (73, {**TP(0, .055, -.01, -.02), **HC(0, .04, -.02), **CB(-13, 0, 0), **C2(3)}), (94, {**TP(0, .01, 0), **CB(-3, 10, 0), **C2(2)}), (108, {**TP(0, -.01, 0, .005), **CB(2, 4)}), mais=corre)
junto = {**TP(0, -.13, .10, .10), **HC(.03, -.17, .08), **PO(0, .10, .02), **J('E', 1, .03, -.015, 0), **J('D', 1, -.03, -.015, 0), **C2(-20, 0, 0), **CI(.03, 0, 0)}
M.gesto('reacao', 60, (4, {**CB(-6, 14, 0), **C2(-4, -5, 0), **JB_(.8)}, 'bate'), (16, {**junto, **CB(22, 24, 6), **C2(-18, -16, -5)}), (22, {**junto, **CB(22, 24, 6), **C2(-18, -16, -5)}), (27, {**junto, **CB(20, 0, 0)}), (34, {**junto, **CB(22, -24, -6), **C2(-18, 16, 5)}), (42, {**junto, **CB(22, -24, -6), **C2(-18, 16, 5)}), (52, {**TP(0, -.03, .02, .02), **CB(6, -6), **PO(0, .02, .004), **C2(-4, 3)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_u(m, A, PL, 'equinoxia', (26, 131, 172), (.74, .22, .60), 14.5, 11.5, 18, iris=BRASA, volta='fdebc8', w=.44, fecha=12, longe=4.6)
print('fita: falta', round(M.solto, 4))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_p4(.55, 1.2, 1., 0.), folga=2))
