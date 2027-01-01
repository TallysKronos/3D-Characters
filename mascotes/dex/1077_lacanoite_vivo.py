"""1077 Lacanoite, jovem: aro de fita com uma cabeca acordada em cima e outra que dorme embaixo. Cumplice: tudo que uma faz e para nao acordar a outra. Nome da ficha e numero provisorio.
O volume mora em lacanoite_corpo.py; cores em seda_vivo.py; movimento em fita.py (o aro se fecha por IK no laco de cima; anda revezando os dois lados da curva de baixo)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from seda_vivo import *
from seda import em
import lacanoite_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Lacanoite', (1024, 1024), 24000, min_tri=300)
JA = [0., .17, .34, .50, .66, .83]; X = lambda s: V(*em(A, 'aroe', s)) * ([1, 1, 1] if s else [0, 1, 1])
m.osso('quadril', None, p(0, 440, 30)); m.osso('cabeca2', 'quadril', p(72, 430, 70)); ant = dict(E='quadril', D='quadril')
for i, s in enumerate(JA):
    for l, e in (('E', 1), ('D', -1)): q = X(s); m.osso(f'ar{i}_{l}', ant[l], p(e * q[0], q[1], q[2])); ant[l] = f'ar{i}_{l}'
m.osso('no', 'ar5_E', p(0, 202, 52)); m.osso('colo1', 'no', p(0, 192, 64)); m.osso('colo2', 'colo1', p(0, 152, 79)); m.osso('cabeca', 'colo2', p(0, 112, 82))
for n_, pai, c, d in (('juba', 'cabeca', (30, 72, 90), 1), ('crista', 'cabeca', (0, 54, 116), 0), ('sonoa', 'cabeca2', (66, 402, 116), 0), ('sonob', 'cabeca2', (84, 430, 100), 0), ('fitaa', 'no', (0, 196, 88), 0), ('fitab', 'cabeca2', (114, 430, 112), 0)): m.osso(n_, pai, p(*c), *([True] if d else []))
def cranio_t(t): a, Y, z = P_(A, t); b = abs(a); s = t.n @ SD > .46; t.cor(FC); t.cor(FCE, s); h = (z < 62 + .3 * (100 - Y)); t.cor(FV, h); t.cor(FVE, h & s); v = (Y < 66 - 1.0 * b + .10 * (150 - z)) & (z < 168); t.cor(FT, v); t.cor(TT, (np.hypot(b - 5, Y - 88) < 1.3) & (z > 182)); t.cor(TT, (abs(Y - 104 - .05 * b) < 1.1) & (z > 150) & (b < 17)); return t.img
def sono_t(t):
    a, Y, z = P_(A, t); s = t.n @ SD > .48; t.cor(FC); t.cor(FCE, s); h = z < 88 + .5 * (Y - 430); t.cor(FV, h); t.cor(FVE, h & s); v = (Y < 416 - .9 * abs(a - 62 + .32 * (z - 112)) + .16 * (150 - z)) & (z < 172); t.cor(FT, v)
    dorme(t, a, Y, z, (80, 434, 146), (.80, .10, .60), 19, .26, .11, 8); dorme(t, a, Y, z, (16, 438, 156), (-.70, .10, .72), 16, .26, .11, 8); t.cor(TT, (np.hypot(a - 34, Y - 450) < 1.4) & (z > 196)); return t.img
c_e = lambda s, x: (s < .20) & (s > .09 + .03 * x) | (x > .10 + 2.2 * abs(s - .62)) | (s > .60) & (s < .88) & (x > -.75) | (s > .28) & (s < .44) & (x < -.35)
c_d = lambda s, x: (s > .56 + .10 * x) & (s < .96) | (s > .22) & (s < .56) & (x > .25)
v_e = lambda s, x: (abs(x - .25 + 3.2 * (s - .72)) < .30 * np.clip(1 - abs(s - .74) / .07, 0, 1))
ju = lambda o, r=None, d=1.1: u1(o, mecha_v((FT, FTE), r, .1, .8, .30, .45), d); cr_r = (FC, FCE)
FO = {'aroe': (('quadril',), (), banda_t(A, 'aroe', c_e, (), v_e), 2.), 'arod': (('quadril',), (), banda_t(A, 'arod', c_d, [(.76, 0, 34, .52, False)]), 2.), 'colo': (('quadril',), (), banda_t(A, 'colo', lambda s, x: abs(x) < .86), 1.2), 'gorro': u1('cabeca', fita_, 1.), 'gorrob': u1('cabeca2', fita_, 1.), 'plumaa': u1('crista', mecha_v(), 1.1), 'plumab': ju('juba'), 'plumac': ju('juba'), 'plumad': u1('juba', mecha_v((FV, FVE)), 1.1), 'orelha': u1('cabeca', mecha_v(cr_r), 1.), 'sonoa': ju('sonoa', cr_r), 'sonob': ju('sonob'), 'sonoc': ju('sonoa', cr_r), 'sonod': u1('sonob', mecha_v((FV, FVE)), 1.1), **lacos_s('no', 'la', solto='fitaa'), **lacos_s('cabeca2', 'lb', solto='fitab')}
PL = A.monta(m, mc.TRI, lambda parte, *q: 'cabeca2' if parte == 'sono' else 'cabeca', dict(corpo=(cranio_t, 1.8), sono=(sono_t, 1.8)), FO)
veste(m, A, {**{'aro' + l.lower(): ([*[f'ar{i}_{l}' for i in range(6)], 'no'], [*JA, .965]) for l in 'ED'}, 'colo': (['no', 'colo1', 'colo2', 'cabeca'], [0, .12, .48, .82])})
AN = lambda l: [f'ar{i}_{l}' for i in range(6)]
M = Fita(m, cadeias={'E': (AN('E'), 'no', [1, 0, .4, .6, .8, .9, 1]), 'D': (AN('D'), 'no', [1, 0, .4, .6, .8, .9, 1]), 'C': (['colo1', 'colo2'], 'cabeca', [1, .8, .5])}, cabecas={'no': .7, 'cabeca': .9, 'cabeca2': .7}, pes=('E', 'D'), leve=('fita', 'so'), molas={'juba': (2.6, .28, 14), 'crista': (2.6, .28, 12), 'sonoa': (2.4, .3, 12), 'sonob': (2.4, .3, 12), 'fitaa': (2.0, .18, 28), 'fitab': (2.2, .2, 24)}); no = M.no
TP = lambda x=0, y=0, z=0, abre=0: topo(M, x, y, z, abre, ('C',)); HC = lambda x=0, y=0, z=0: leva(M, 'C', x, y, z); JU = lambda k: {**lados('juba', (0, 0, 9 * k)), 'crista': (-9 * k, 0, 0), 'sonoa': (0, 0, 0)}
def olha_(t): f = lambda a, b: float(suave_((t - a) / b)); u = f(.12, .07) - f(.46, .07); v = f(.52, .07) - f(.86, .07); return M.soma(CB(9 * v - 3 * u, 24 * u + 16 * v, 4 * u), HC(.03 * u, 0, .02 * v))
esp = lambda t: M.soma({**no, **TP(.008 * S(t, 1), .012 * S(t, 1, -.05), 0, -.006 * S(t, 1, -.05)), **PO(0, .003 + .003 * S(t, 1, -.2), 0), **C2(2 * S(t, 1, -.22), 0, 1.2 * S(t, 1, .1))}, M.onda('E', t, (.010, 0, .010), 1.), M.onda('D', t, (-.010, 0, .010), 1.), olha_(t)); Z = esp(0)
def andar(t):
    R, d, g = reveza(M, t, .24, .050, .62, .60); return M.soma({**no, **R}, Q(0, 5 * g, 3 * d), TP(.035 * d, .012 * S(t, 2, .1), .015 * S(t, 2), .008 * S(t, 2, .2)), M.onda('E', t, (.012, .008, .022), 1., 1, .1), M.onda('D', t + .5, (-.012, .008, .022), 1., 1, .1), HC(-.018 * d, -.006 * S(t, 2, .1), 0), CB(2 * S(t, 2), 0, 2 * d), C2(3 * S(t, 2, .1), -4 * g, 2 * d))
arma = {**no, **TP(0, -.05, -.17, .05), **HC(0, -.02, -.07), **CB(-10), **C2(-3), **JU(.6)}; vai = {**no, **TP(0, -.10, .27, .03), **HC(0, -.05, .16), **CB(12), **JU(-.8), **PO(0, 0, -.02)}
ataque = cena((0, Z), (.32, arma), (.43, {**arma, **TP(0, -.06, -.19, .055), **CB(-13)}), (.53, vai, 'bate'), (.61, {**vai, **TP(0, -.11, .28, .035), **CB(15)}), (.78, {**no, **TP(0, .015, .03, -.01), **CB(-4), **C2(-3)}), (1, Z))
bate = {**no, **TP(-.05, .0, -.15, .02), **HC(-.03, 0, -.06), **CB(-16, 14, 12), **C2(-7, 5, 4), **JU(1), **PO(0, .012, -.02)}
dano = cena((0, Z), (.16, bate, 'bate'), (.38, {**no, **TP(.05, -.09, -.02, .05), **HC(.02, -.02, .03), **CB(14, -9, -8), **C2(4, -3, -2), **JU(-.5)}), (.62, {**no, **TP(-.02, .012, -.02, -.01), **CB(-4, 3, 3), **C2(-2)}), (.82, {**no, **TP(.006, -.006, 0), **CB(1.5)}), (1, Z))
def vitoria(t): e = S(t, 1); h = abs(e); g = (1 - h) ** 2; return M.soma({**no, **J('E', 1, 0, .075 * max(0, e) ** 1.5, 0), **J('D', 1, 0, .075 * max(0, -e) ** 1.5, 0), **PO(-.02 * e, .030 * h, 0)}, Q(0, 0, 4 * e), TP(-.07 * e, .06 * h - .07 * g, 0, -.02 * h + .035 * g), HC(-.03 * e, .01 * h, 0), CB(-10 * h, 8 * e, 12 * e), C2(-3 * h, 0, 5 * e), JU(.9 * h))
fim = {**no, **TP(.10, -.50, .14, .20), **HC(.10, -.27, .16), **CB(16, 18, 20), **C2(3, 0, 2), **JU(-.6)}
queda = cena((0, Z), (.12, bate, 'bate'), (.30, {**no, **TP(.06, -.08, .01, .05), **HC(.02, -.02, .02), **CB(12, 0, -11)}), (.45, {**no, **TP(-.04, -.07, .02, .05), **HC(-.02, -.02, .02), **CB(6, 0, 12)}), (.62, {**fim, **TP(.10, -.52, .14, .21), **CB(24, 18, 22)}, 'cai'), (.70, {**fim, **TP(.10, -.46, .135, .185), **CB(10, 18, 17)}, 'bate'), (.80, fim, 'cai'), (1, fim))
M.faz(dict(espera=3.4, andar=1.15, ataque=1.25, dano=1.05, vitoria=1.5, queda=2.1), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: ergue a que dorme numa volta de fita, confere o sono e baixa a alca. reacao (luz intensa): curva a volta de cima como sombra sobre o rosto que dorme
ergue = {**PO(0, .12, .03), **J('E', 1, .02, -.015, 0), **J('D', 1, -.02, -.015, 0), **TP(0, -.035, .02, .07), **C2(-9, 0, 6)}; espia = {**ergue, **HC(.13, -.16, .13), **CB(34, 14, -14)}
M.gesto('natural', 96, (10, {**TP(0, -.03, 0, .02), **CB(8, 10)}), (19, {**TP(0, -.05, .01, .04), **CB(14, 12, -4), **HC(.03, -.03, .02)}), (34, {**ergue, **HC(.05, -.05, .05), **CB(20, 12, -6)}), (46, espia), (54, {**espia, **C2(-9, 0, 8)}), (60, {**espia, **C2(-9, 0, 5)}), (74, {**PO(0, .05, .012), **TP(0, -.02, .01, .03), **HC(.04, -.05, .04), **CB(16, 10, -5), **C2(-4, 0, 3)}), (84, {**TP(0, -.012, 0, .01), **CB(6, 6), **C2(2)}))
sombra = {**TP(.05, -.17, .30, .07), **HC(.07, -.06, .10), **CB(22, -8, -6), **C2(5, 0, -3), **JU(.8)}
M.gesto('reacao', 48, (4, {**CB(-10, -14, 0), **TP(0, .02, -.03, -.01), **C2(-4, 0, 3)}, 'bate'), (14, {**sombra, **TP(.05, -.18, .31, .075)}), (22, sombra), (30, {**sombra, **CB(26, -4, -8)}), (40, {**TP(.01, -.02, .05, .02), **CB(6, -4), **C2(1)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_u(m, A, PL, 'lacanoite', (28, 87, 146), (.50, .06, .86), 18, 20, 8, iris=BRASA, volta='fdebc8', w=.48, fecha=6)
print('fita: falta', round(M.solto, 4))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_p4(.35, 1.45, 1., 0.), folga=2))
