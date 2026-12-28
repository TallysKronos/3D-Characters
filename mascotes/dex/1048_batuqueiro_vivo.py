"""1048 Batuqueiro, jovem da linha do batuque: dancarino magro de coxas abertas, baqueta na mao direita e uma pinca vermelha que serve de tambor. Exibido. Daqui saem o Rufarao e o Marasqui. Numero provisorio.
O volume mora em batuqueiro_corpo.py; cores, olho e movimento da linha em batuque_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from batuque_vivo import *
import batuqueiro_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Batuqueiro', (1024, 1024), 26000, min_tri=300)
JE, JD = (mc.OE, mc.CE, mc.ME), (mc.OD, mc.CD, mc.MD); PC, EX, EY, PN = A.PN['pinca']; DB = PC + EX * 66 + EY * 4
for n_, pai, c in (('quadril', None, (0, 262, -2)), ('tronco', 'quadril', (0, 236, 0)), ('cabeca', 'tronco', (0, 172, 10)), ('queixo', 'cabeca', mc.f(0, 286, 70))): m.osso(n_, pai, p(*c))
junta_b(m, A, 'tronco', JE, JD); m.osso('dedo', 'mao_E', p(*DB))
for n_, pai, c in (('coxa', 'quadril', (36, 268, -2)), ('canela', 'coxa', (122, 276, 38)), ('pe', 'canela', (152, 426, 4))): m.osso(n_, pai, p(*c), True)
m.osso('topete', 'cabeca', p(-6, 96, 50)); m.osso('fio', 'quadril', p(10, 266, 56), True); m.osso('franja', 'fio', p(34, 330, 60), True)
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cabeca': return 'cabeca'
    return 'pe' if nome == 'pe' else 'coxa' if nome == 'joelho' else ('quadril' if a < 40 else 'coxa' if Y < 290 else 'canela' if Y < 420 else 'pe') if nome == 'coxa' else 'tronco' if Y < 244 else 'quadril'
def corpo_(t):
    a, Y, z = P_(A, t); pele_a(t); musculo_(t, a, Y, z, [160, 180, 200, 222, 238, 256], [15, 30, 36, 29, 24, 20], (201, 214, 226, 238)); return t.img
def cabeca_(t): a, Y, z = P_(A, t); return cara_c(t, a, Y, z, .52, 150, 32, mc.BOCA_C)
def pinca_(t):
    x, y, f = no_plano(A, 'pinca', t); r = np.hypot(x, y); c = (t.u > .455) & (t.u < .545); t.cor(VM); t.cor(VME, (y > 50 + 8 * np.cos(x / 52)) & (abs(x) + y > 92)); t.cor(VME, t.n[..., 1] < -.75); t.cor(VMF, c)
    t.cor(VML, ~c & (abs(y + 100 - .0060 * (x - 6) ** 2 * (1 + .0016 * (x - 6))) < 3.4) & (x > -72) & (x < 56)); t.cor(CJ, ~c & (np.hypot(x - 60, y - 2) < 37)); caracol(t, x - 60, y - 2, 38, 250, 1.35, .13, -1, VM, ~c); g = np.arctan2(y - 2, x - 40); t.cor(CJ, ~c & (g > -.55) & (g < .80) & (abs(np.hypot(x - 40, y - 2) - 68 + (g + .55) * 2) < 6. * np.clip((.80 - g) / 1.35, 0, 1)))
    for q in ((-6, 40), (18, 62), (40, 82)): t.cor(PT_, ~c & oval(x, y, q, 11.5, 15.5, -8))
    return t.img
FO = {'lingua': u1('queixo', liso(LNG, LNGE, -.35), 1.), 'cenho': u1('cabeca', liso(MR_, MRE_, -.2), .9), 'mecha': u1('cabeca', mecha_, .9), 'nucam': u1('cabeca', mecha_, .9), 'nuca': u1('cabeca', mecha_, .9), 'topete': (('cabeca', 'topete'), (.35,), mecha_, .9), 'perna': u1('canela', perneira_(), 1.3), 'garra': u1('pe', azul_, 1.), 'punho': u1('mao_D', pele_a, 1.), 'baqueta': u1('mao_D', MAD, .8), 'baquetab': u1('mao_D', liso(CJ, CJE, -.30, c1('fffaf0'), .95), .8), 'bracoD': (('tronco', 'braco_D', 'antebraco_D'), (.13, .52), azul_, 1.), 'bracoE': (('tronco', 'braco_E', 'antebraco_E'), (.16, .62), azul_, 1.), 'pinca': (('dedo', 'mao_E'), (.44,), pinca_, 1.6), 'corda': u1('quadril', corda_(3), .9), 'no': u1('quadril', corda_(5), .9), 'rabicho': (('quadril', 'fio'), (.12,), corda_(3), .8), 'conta': u1('franja', liso(OR1, ORE, -.3, ORL_, .93), .8), 'borla': u1('franja', franja__, 1.)}
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cabeca_, 2.3), corpo=(corpo_, 1.2)), FO)
s_ = .52; y_ = lambda Y: mc.f(0, Y, 0)[1]; lab = labio(y_(276), y_(302), 32 * s_, mc.f(0, 0, 92)[2], 14 * s_); pesap(m, A, PL, 'cabeca', ('cabeca', 'queixo'), lambda a, Y, z: [lab(a, Y, z)])
T = Torto(m, A, JE, JD); DE = lambda g: {'dedo': gira_n(PN, g)}; PI = lambda x=0, y=0, z=0: {'mao_E': (x, y, z)}; fio = lambda x=0, z=0: {**lados('fio', (x, 0, z)), **lados('franja', (x * .7, 0, z * .7))}
def golpe(Z, pn):                                                          # gira, abre a pinca, avanca e fecha num estalo; a baqueta puxa o contrapeso
    arma = {**Z, **T.r(((.72, .10, -.68), (.55, .30, -.78)), ((.60, -.10, .78), (.10, .75, .65))), **pes((.06, 0, .02, 0), (.10, 0, -.12, 0)), 'baixa': .16, 'leva': -.06, 'quadril': (0, 14, 0), 'tronco': (-3, 22, 0), 'cabeca': (4, -32, 0), **DE(-26), **PI(0, 0, 6), **fio(6)}
    bate = {**Z, **T.r(((.30, .06, .95), (-.16, .02, .98)), ((.86, .10, -.50), (.55, .75, -.30))), **pes((.06, 0, .34, 0), (.10, 0, -.24, 12)), 'baixa': .20, 'leva': .15, 'quadril': (3, -14, 0), 'tronco': (9, -24, 0), 'cabeca': (-4, 34, 0), **DE(-30), **PI(0, -26, 0), **fio(-16)}
    return cena((0, Z), (.24, arma), (.34, {**arma, 'baixa': .20, 'tronco': (-4, 25, 0)}), (.54, bate), (.60, {**bate, **DE(20), 'tronco': (11, -26, 0)}, 'bate'), (.70, {**bate, **DE(12), 'baixa': .17, **fio(10)}), (.86, {**Z, 'baixa': .07, **pes((.02, .05, .10, 0), (.02, 0, -.05, 0)), **DE(-5), **fio(-4)}), (1, Z))
def festa(f, h, g): return {**T.r(((.80, .30 + .35 * h, .10), (.45, .85, .10)), ((.72, .40 + .3 * h, .30), (.42, .88, .20 - .5 * g))), **DE(-18 * h + 16 * g), 'topete': (-10 * h + 8 * g, 0, 0), **fio(-12 * h + 14 * g)}
T.anima(golpe, {'topete': (4, 0, 2), 'fio': (5, 0, 3), 'franja': (6, 0, 3), 'mao_E': (0, 1.5, 1.5), 'dedo': gira_n(PN, -2.)}, dict(espera=2.2, andar=.92, ataque=1.45, vitoria=1.5), (((.80, .35, -.30), (.50, .80, -.10)), ((.80, .20, -.30), (.60, .75, .20))), (((.78, -.60, .18), (.80, -.58, .30)), ((.55, -.80, .30), (.42, -.45, .78))), festa, 24); rv.fecha_boca(m)
# natural: bate no casco da pinca tres vezes e danca de lado. reacao: gira a baqueta e aponta para quem chegou
GP = giro_g((0, 47, 0), (-46, 0, 0)); BD = V(*mc.B1) - V(*mc.B0); PC_ = T.real('E', tuple(PC), (92, 158, 66), GP, (1., -.6, -.4)); PB = lambda k: (PC_[0] - 24 - 34 - 72 * k, PC_[1] + 32 + 22 * k, PC_[2] + 50 + 8 * k)
T.leva('D', mc.B1, PB(0), vira_g(BD, (.82, -.10, .34)), (.9, -.7, -.1)); print('pinca em', np.round(PC_), 'bola em', np.round(PB(0)), 'falta', np.round(T.falta))
def toca(k, e=1):                                                          # a pinca fica de lado, a face de dentro vira couro; k = quanto a bola esta longe dela
    return {**T.leva('E', tuple(PC), (92, 158, 66), GP, (1., -.6, -.4)), **T.leva('D', mc.B1, PB(k), vira_g(BD, (.82 - .25 * k, -.10 - .10 * k, .34 + .3 * k)), (.9, -.7, -.1)), 'baixa': .05 + .05 * (1 - k), 'quadril': (0, 0, 4 * e), 'tronco': (3, 4, -3 * e), 'cabeca': (2, 10, 7 * e), **fio(4 * e, 3 * e)}
gesto_b(m, 'natural', 104, (12, toca(1.)), (18, toca(0.), 'bate'), (25, toca(.9, -1)), (31, toca(0., -1), 'bate'), (37, toca(.6)), (41, toca(0.), 'bate'), (46, toca(.6, -1)), (50, toca(0., -1), 'bate'), (62, {**T.r(((.88, .20, .20), (.55, .80, .20)), ((.86, .10, .20), (.40, .90, .10))), 'baixa': .16, 'quadril': (0, 0, -6), 'tronco': (0, 0, 9), 'cabeca': (-4, 0, -10), **fio(-6, -8)}), (76, {**T.r(((.88, .25, .20), (.55, .80, .20)), ((.86, .15, .20), (.40, .90, .10))), 'baixa': .14, 'quadril': (0, 0, 6), 'tronco': (0, 0, -9), 'cabeca': (-4, 0, 10), **DE(-16), **fio(4, 8)}), (82, {**T.r(((.88, .25, .20), (.55, .80, .20)), ((.86, .15, .20), (.40, .90, .10))), 'baixa': .15, 'quadril': (0, 0, 5), 'tronco': (0, 0, -8), 'cabeca': (-4, 0, 9), **DE(16), **fio(2, 4)}, 'bate'))
mira = {**T.r(((.80, -.10, -.40), (.70, .40, -.40)), ((.58, -.22, .78), (.30, -.16, .94))), **pes((.02, 0, -.06, 0), (.02, 0, .18, 0)), 'baixa': .10, 'leva': .05, 'quadril': (0, 6, 0), 'tronco': (5, 12, 0), 'cabeca': (2, -16, 5), **fio(-6)}
gesto_b(m, 'reacao', 60, (7, {'baixa': -.01, 'tronco': (-5, 0, 0), 'cabeca': (-8, 0, 0), **DE(-14)}), (17, mira, 'bate'), (27, {**mira, 'cabeca': (4, -16, 9), **DE(-20)}), (33, {**mira, **DE(18), 'baixa': .13}, 'bate'), (43, {**mira, 'cabeca': (-4, -14, 2), 'baixa': .07}), (52, {'baixa': .03, 'tronco': (-2, 3, 0), 'cabeca': (-3, -3, 0), **fio(5)}))
rv.separa_forro(m); rv.margem(m); e_ = mc.f(56, 232, 0); pinta, MED, OC, NO = olho_n(m, A, PL, 'batuqueiro', 'cabeca', e_[0], e_[1], 18.5, 14, 24, foco=(-.22, -.05), pup=(.26, .66), brilho=(.12, .34, .12, .22), solta=(.95, .5, 1), iris=((255, 220, 50), (252, 200, 24), (240, 160, 14)))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_n(.85, 2.2, .62, 1.5, -.3), folga=2))
