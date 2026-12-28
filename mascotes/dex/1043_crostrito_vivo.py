"""1043 Crostrito, jovem: padeiro de punhos de pao, elmo em V, fileiras de casca nas costas e cauda que recolhe. Diligente. Numero provisorio.
O volume mora em crostrito_corpo.py; cores, olho e movimento da familia em pao_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from pao_vivo import *
import crostrito_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Crostrito', (1024, 1024), 20000, min_tri=300); J = [(46, 212, 0), (96, 232, 0), (126, 256, 26)]
bipede(m, p(0, 340, -4), p(0, 296, 0), p(0, 196, 10), *(p(*q) for q in J), p(66, 350, -4), p(78, 404, -4), p(84, 446, -4)); m.osso('queixo', 'cabeca', p(0, 166, 20))
for i, (n_, pai) in enumerate((('rabo1', 'quadril'), ('rabo2', 'rabo1'), ('rabo3', 'rabo2'), ('rabo4', 'rabo3'))): m.osso(n_, pai, p(*mc.T_[i]))
ONDE = dict(chifre='cabeca', nuca='cabeca', orela='cabeca', faceta='cabeca', ra='cabeca', rb='tronco', rbl='tronco', rc='tronco', rcl='tronco', rd='quadril', rdl='quadril', qa='quadril', qb='quadril', peitoral='tronco')
MOVE = ('ra', 'rb', 'rbl', 'rc', 'rcl', 'rd', 'rdl', 'qa', 'qb'); T = Telhas(m, A, {k: ONDE[k] for k in MOVE})
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cabeca': return 'cabeca'
    if parte == 'braco': return 'braco' if a < 92 else 'antebraco'
    return 'pe' if nome in ('pe', 'dedo') else ('coxa' if Y < 400 else 'canela' if Y < 446 else 'pe') if nome == 'coxa' else 'tronco' if Y < 300 else 'quadril'
def cabeca_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(CM); t.cor(CME, t.n[..., 1] < -.60); t.cor(MRE, z < 14); t.cor(BL, (z > 60) & (np.hypot((b - 59) / 9.5, (Y - 137) / 6) < 1)); boca_p(t, b, Y, z > 50, mc.BO, 5.5, z < 76, (1.9, .4)); return t.img
CO, COE = c1('8f5648'), c1('643831')
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(CO); t.cor(COE, (t.n[..., 1] < -.32) | (z < -18) & (Y < 380) | (t.n[..., 0] * np.sign(a) < -.55) & (Y > 380)); f = (z > 14) & (t.n[..., 2] > .05); t.cor(CM, f & ((np.hypot(b / 43, (Y - 342) / 62) < 1) | (Y < 236) & (b < 44 - .20 * (Y - 190)))); t.cor(CME, f & (np.hypot(b / 43, (Y - 342) / 62) < 1) & (Y > 380 + .006 * b * b))
    q = t.eh('pe', 'dedo') & (Y > 438) & (z > 14 - .3 * (Y - 440)); t.cor(CM, q); t.cor(CME, q & (t.n[..., 1] < -.30)); t.cor(UNH, q & (t.oc > .55) & (z > 34)); return t.img
FE, FC = mc.FE, V(*mc.FC); fx = uni(np.cross((0, -1, 0), FE)); fy = np.cross(FE, fx)
def punho_(t):
    a, Y, z = P_(A, t); d = np.stack([abs(a), Y, z], -1) - FC; h, x, y = d @ FE, d @ fx, d @ fy; t.cor(CM); t.cor(CME, (t.n[..., 1] < -.45) | (h < -44)); o = h > 2; t.cor(FLO, abs(h - 2) < 2.2); t.cor(CR, h > 4); t.cor(CRE, (h > 4) & (t.n[..., 1] < -.42)); g = lambda q: abs((q / 27. + .5) % 1 - .5) * 27 < 1.35; t.cor(c1('a55a24'), (h > 5) & (g((x + y) * .72) | g((x - y) * .72))); return t.img
def rabo_(k):
    def f(t): c = np.cos(2 * np.pi * t.u); t.cor(CR); t.cor(LD, c < -.05); t.cor(LDE, c < -.62); r = t.v > .80; t.cor(FB, (t.v > .66) & (c > -.05)); t.cor(LD, t.v > .84); t.cor(LDE, (t.v > .84) & (c < 0)); return t.img
    return f
def ponta_(t): t.cor(CR); t.cor(LD, t.n[..., 1] < .05); t.cor(LDE, t.n[..., 1] < -.55); return t.img
FO = {**T.folhas(A, risco=False), **{k: u1(ONDE[k], laje_(A, k, (0, 0, 33) if k == 'peitoral' else None, risco=False), .9) for k in ONDE if k not in MOVE}, 'lingua': u1('queixo', liso(LG, LGE, -.35), 1.), 'dente': u1('cabeca', liso(BR, CML, -.4), .5), 'punho': u1('mao', punho_, 1.1), 'caudaa': u1('rabo1', rabo_(0), .9), 'caudab': u1('rabo2', rabo_(1), .9), 'caudac': u1('rabo3', rabo_(2), .9), 'caudad': u1('rabo4', ponta_, .8)}
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cabeca_, 2.2), corpo=(corpo_, 1.), braco=(liso(CO, COE, -.30), .8)), FO); fecha_labio(m, A, PL, 'cabeca', 152, 184, 28, 50, cai=12)
d_ = lambda a, b: tuple(uni(V(*p(*b)) - V(*p(*a)))); REP = (d_(J[0], J[1]), d_(J[1], J[2])); ar = lambda c, f: dict(dois(m, c, f)); C0, F0 = REP
FI = [('ra',), ('rb', 'rbl'), ('rc', 'rcl'), ('rd', 'rdl'), ('qa', 'qb')]; fil = lambda *g: T.gira({k: x for r, x in zip(FI, g) for k in r}); RA = lambda x=0, y=0, z=0: {f'rabo{i}': (x * (1 + .2 * i) * .4, y * (1 + .3 * i) * .4, z * .4) for i in range(1, 5)}
um = lambda l, c, f: dict(aponta(m, l, c, f))
def golpe(Z, pn):                                                          # recua o punho, gira o tronco e soca com o corpo todo; a cauda puxa para o outro lado
    arma = {**um('E', (.55, -.45, -.70), (.30, .10, .95)), **um('D', (.45, -.50, .50), (-.10, .35, .92)), **pes((.10, 0, .10, 0), (.12, 0, -.16, 0)), 'baixa': .20, 'leva': -.06, 'quadril': (2, 16, 0), 'tronco': (0, 24, 0), 'cabeca': (4, -34, 0), **RA(0, -16), **fil(3, 6, 8, 9, 6)}
    bate = {**um('E', (.12, .02, .99), (-.10, .04, .99)), **um('D', (.62, -.55, -.45), (.30, -.10, .94)), **pes((.10, 0, .34, 0), (.12, 0, -.22, 14)), 'baixa': .16, 'leva': .16, 'quadril': (3, -16, 0), 'tronco': (6, -26, 0), 'cabeca': (0, 36, 0), **RA(0, 22), **fil(-1, -2, -3, -3, -2)}
    return cena((0, Z), (.28, arma), (.39, {**arma, 'baixa': .23, 'tronco': (-1, 27, 0)}), (.52, bate, 'bate'), (.63, {**bate, 'baixa': .19, 'tronco': (5, -22, 0), **RA(0, 28), **fil(1, 2, 2, 3, 2)}), (.84, {**Z, 'baixa': .06, **pes((.03, .05, .12, 0), (.03, 0, -.06, 0)), **RA(0, -6)}), (1, Z))
def larga(f):                                                              # na queda os punhos abrem e pesam no chao, um de cada lado, e a cabeca pende sem sumir
    w = suave_((f - .05) / .37); mix = lambda a, b: tuple(uni(V(*a) * (1 - w) + V(*b) * w)); w2 = suave_((f - .42) / .16); return {**ar(mix(C0, (.90, -.42, .02)), mix(F0, (.42, -.90, .12))), 'cabeca': (-8 * suave_(f / .1) * (1 - w) + 9 * w + 6 * w2, 0, 5 * w2), 'tronco': (-9 * suave_(f / .1) * (1 - w) + 13 * w + 5 * w2, 0, -3 * w2)}
anima_bipede(m, REP, queda='joelho', passo=24, mexe={'rabo1': (2, 5, 0), 'rabo2': (2, 6, 0), 'rabo3': (2, 7, 0), 'rabo4': (2, 8, 0)}, cenas=dict(ataque=golpe), troca=dict(queda=larga, vitoria=lambda f: {**dois(m, (.92, .10 + .16 * S(f, 2, -.1), .30), (.86, .58 + .12 * S(f, 2, -.2), .16)), 'baixa': .12 - .10 * S(f, 2, -.10)}), tempos=dict(espera=2.6, andar=.95, ataque=1.3, vitoria=1.6)); rv.fecha_boca(m)
# natural: amassa a massa no ar com golpes alternados e a cauda faz o contrapeso. reacao (cheiro de pao): junta os punhos no peito e aspira de olhos fechados
soca = lambda e, k=1.: {**um('E' if e > 0 else 'D', (.30, -.72, .62), (-.12, -.62 * k, .80)), **um('D' if e > 0 else 'E', (.52, -.30, .30), (.02, .30, .95)), 'baixa': .13 if k > .9 else .06, 'quadril': (4, -5 * e, 0), 'tronco': (9, -11 * e, 0), 'cabeca': (7, 9 * e, 0), **RA(-2, 17 * e), **fil(1, 2 * k, 3 * k, 3 * k, 2)}
meio_ = lambda e: {**um('E', (.46, -.42, .42), (-.02, .06, .98)), **um('D', (.46, -.42, .42), (-.02, .06, .98)), 'baixa': .03, 'tronco': (5, 0, 0), 'cabeca': (4, 0, 0), **RA(0, 4 * e)}
gesto_b(m, 'natural', 96, (9, {**meio_(1), 'baixa': .02}), (19, {**meio_(1), 'tronco': (3, 0, 0)}), (25, soca(1), 'cai'), (32, meio_(-1)), (38, soca(-1), 'cai'), (45, meio_(1)), (51, soca(1), 'cai'), (57, soca(1, 1.1)), (63, meio_(-1)), (69, soca(-1), 'cai'), (75, {**soca(-1, 1.1)}), (86, {'baixa': -.01, 'tronco': (-3, 0, 0), 'cabeca': (-4, 0, 0), **RA(0, -4)}))
junto = {**ar((.66, -.58, .34), (.16, .72, .62)), 'baixa': .02, 'tronco': (-3, 0, 0), 'cabeca': (-10, 0, 0), **RA(3, 5), **fil(2, 4, 5, 5, 3)}
gesto_b(m, 'reacao', 48, (5, {'cabeca': (-6, 8, 0), 'baixa': -.02}), (13, {**junto, 'cabeca': (-6, 4, 0), **fil(1, 2, 3, 3, 2)}), (22, junto), (30, {**junto, 'cabeca': (-15, 0, 3), 'tronco': (-6, 0, 0), 'baixa': -.03, **RA(5, -7), **fil(4, 7, 9, 9, 5)}), (38, {**junto, 'cabeca': (-2, 0, 0), 'tronco': (2, 0, 0), 'baixa': .07, **RA(0, -4), **fil(-1, -1, -1, -1, 0)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_v(m, A, PL, 'crostrito', 38, 116, 19, 21, 14, iris=LAR, volta='fedea6', solta=(1.1, .5, 1.), z1=240, fecha=8, dx=.004)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_p4(.75, 1.3, 1., .9), folga=2))
