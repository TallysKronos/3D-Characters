"""1059 Azurak (numero provisorio), adulto: lobo de juba de fogo azul, armadura azul-petroleo e uma manopla de garras so no braco direito.
O volume mora em azurak_corpo.py. A boca e so traco, como na ficha: sem cavidade nem queixo."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from moldura_vivo import *
import azurak_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Azurak', (2048, 2048), 34000, min_tri=300)
JE, JD = (mc.OE, mc.CE, mc.ME), (mc.OD, mc.CD, mc.MD)
for n_, pai, c in (('quadril', None, (0, 214, -2)), ('tronco', 'quadril', (0, 182, 0)), ('cabeca', 'tronco', (0, 104, 24)), ('juba1', 'cabeca', (0, 80, -8)), ('juba2', 'juba1', (0, 74, -74)), ('ping', 'tronco', (0, 128, 64)), ('abaF', 'quadril', (0, 196, 40)), ('abaT', 'quadril', (0, 196, -34)), ('r1', 'quadril', (0, 244, -34)), ('r2', 'r1', (-92, 266, -78)), ('r3', 'r2', (-160, 321, -118)), ('r4', 'r3', (-180, 372, -128))): m.osso(n_, pai, p(*c))
junta_b(m, A, 'tronco', JE, JD); m.osso('garras', 'mao_D', p(-116, 204, 24))
for n_, pai, c in (('orelha', 'cabeca', (12, 58, 36)), ('abaP', 'quadril', (28, 196, 34)), ('abaL', 'quadril', (44, 196, 4)), ('abaC', 'quadril', (30, 198, -28)), ('coxa', 'quadril', (44, 232, 0)), ('canela', 'coxa', (56, 326, 2)), ('pe', 'canela', (66, 412, -10))): m.osso(n_, pai, p(*c), True)
NA, NAE, NAL, LI, LIE, LIL, CR_, CRE, PT, PTE, PTL, CI, AZ, AZE, OU, OUE, OUL, VM_, VMS, VML = map(c1, ('35275c', '241a42', '5a4690', 'dccdd4', 'a898b4', 'f3e9ea', 'fdecce', 'd9bd96', '156a90', '0e4a6a', '2f8fb0', '12e8ff', '0c3fd8', '0a2596', 'fcc642', 'c9861c', 'ffe58c', 'f12c36', 'a81626', 'ff6a62'))
ouro_, rubro_, garra_, creme_ = par3(OU, OUE, OUL), par3(VM_, VMS, VML), par3(NA, NAE, NAL, .955, .02), par3(CR_, CRE, CR_); petro_ = par3(PT, PTE, PTL)
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(NA); t.cor(NAE, t.n[..., 1] < -.35); f = z > 0
    M = (Y < 200) & (b < 58) & (Y > 132) & ((abs(Y - 146 - .62 * abs(b - 26)) < 7.5) & (b > 10) | f & poli(b, Y, [(-1, 150), (8, 146), (9, 160), (0, 182), (-1, 182)])); M |= (Y < 200) & (Y > 160) & (abs(Y - 188 + .8 * (b - 8)) < 5) & (b > 6)
    cx = I(Y, [250, 332, 388, 440], [50, 56, 61, 74]); g_ = np.arctan2(b - cx, z - I(Y, [250, 332, 388, 440], [4, 0, -14, 4])); on = 15 - 30 * np.minimum(abs(g_), np.pi - abs(g_)) / (np.pi / 2)
    for y0, w in ((296, 9), (334, 10), (366, 7)): M |= (Y > 262) & (abs(Y - y0 - on * (1 if y0 != 366 else .7)) < w)
    t.cor(LI, M); t.cor(LIE, M & ((t.n[..., 1] < -.30) | (t.n @ uni(V(.5, -.1, -.6)) > .62))); return t.img
def cabeca_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(LI); t.cor(LIE, t.n[..., 1] < -.38); t.cor(LIL, (z > 44) & (t.n @ uni(V(0, .9, .3)) > .93))
    t.cor(LIE, (Y > 96) & (z < 60)); q = (Y > 98) & (z < 66); t.cor(NA, q & (abs(((Y + b * .8) / 13) % 1 - .5) < .24)); t.cor(NAE, (Y > 112))
    zz = z + b * .5; t.cor(NAE, (abs(Y - I(zz, [56, 70, 86], [93, 92.5, 92])) < 1.15) & (zz > 55) & (Y > 80) & (t.n[..., 1] < .3)); t.cor(LIE, poli(b, Y, [(5, 78), (11, 80), (15, 84), (9, 83)]) & (z > 50)); t.cor(NAE, poli(b, Y, [(5.5, 75.5), (11, 68.5), (21, 63), (22.5, 66.5), (15, 74), (9, 77.5)]) & (z > 40)); return t.img
def tufo_(t): t.cor(LI); t.cor(LIE, t.n[..., 1] < -.15); return t.img
def orelha_(t): t.cor(LI); fr = t.n @ uni(V(.15, .1, 1.)); a = P_(A, t)[0]; t.cor(LIE, (fr > .2) & (np.abs(a) < 13.4)); t.cor(NA, t.n[..., 2] < -.25); t.cor(NAE, (t.v > .93)); return t.img
def braco_(k, fase):
    def f(t): c = np.cos(2 * np.pi * (t.u - .25)); t.cor(NA); t.cor(NAE, t.n[..., 1] < -.42); M = abs((t.v * k + fase + .24 * abs(c)) % 1 - .5) < .20; t.cor(LI, M); t.cor(LIE, M & (t.n[..., 1] < -.30)); return t.img
    return f
def maoE_(t): t.cor(LI); t.cor(LIE, t.n[..., 1] < -.35); q = t.n[..., 0] < -.05; t.cor(NA, q); t.cor(NAE, q & (t.n[..., 1] < -.35)); return t.img
def anel_l(Yc, hw, hh, w=.30):
    def f(t, x, d, dentro): r = abs(x) / hw + abs(P_(A, t)[1] - Yc) / hh; t.cor(CR_, dentro & (r < 1)); t.cor(PTE, dentro & (abs(r - 1.03) < .035)); t.cor(PT, dentro & (r < 1 - 1.55 * w)); return t
    return f
C_, B_, F_, G_ = (PT, PTE), (CR_, CRE), (NA, NAE), (OU, OUE)
def rolo_(t): petro_(t); return t.img
def torno_(t): ouro_(t); return t.img
def pingo_(t): ouro_(t); t.cor(OUE, abs(t.v - .72) < .03); return t.img
def tiara_(t): ouro_(t); return t.img
fogo1 = fogo_(A, CI, AZ, AZE, 1.7, .34); fogo2 = fogo_(A, CI, AZ, AZE, 1.4, .20)
FO = {'tufo': u1('cabeca', tufo_, 1.), 'orelha': u1('orelha', orelha_, 1.2), 'tiara': u1('cabeca', tiara_, 1.1), 'coroa': u1('cabeca', joia_(A, 'coroa', OU, OUE, OUL), 1.1), 'gema': u1('cabeca', joia_(A, 'gema', VM_, VMS, VML), 1.3), 'nariz': u1('cabeca', liso(NAE, NAE, -.2, NAL, .95), 1.), 'jubam': u1('juba1', lambda t: (t.cor(AZ), t.cor(AZE, t.n[..., 1] < -.2), t.img)[-1], .7), 'juba': (('juba1', 'juba2'), (.5,), fogo1, 1.1), 'ombro': u1('tronco', casca_p(C_, G_, F_, .385), 1.3), 'gola': u1('tronco', casca_p(C_, G_, F_, .30), 1.3), 'laco': u1('tronco', ouro_, .9), 'pontal': u1('ping', pingo_, .9), 'pingente': u1('ping', joia_(A, 'pingente', VM_, VMS, VML), 1.2), 'bico': u1('tronco', placa_(A, 'bico', C_, G_, F_, 4.5), 1.1),
      'cinto': u1('quadril', lambda t: (petro_(t), t.cor(OU, (t.v > .42) & (t.v < .90)), t.cor(OUE, (t.v > .42) & (t.v < .90) & (t.n[..., 1] < -.2)), t.img)[-1], 1.), 'saiaF': (('quadril', 'abaF'), (.10,), placa_(A, 'saiaF', C_, B_, F_, 6.5, None, anel_l(256, 19, 50)), 1.5), 'saia1': (('quadril', 'abaP'), (.10,), placa_(A, 'saia1', C_, B_, F_, 6.5), 1.2), 'saia2': (('quadril', 'abaL'), (.10,), placa_(A, 'saia2', C_, B_, F_, 9), 1.2), 'saia3': (('quadril', 'abaL'), (.10,), placa_(A, 'saia3', C_, B_, F_, 5.5), 1.1), 'saia4': (('quadril', 'abaC'), (.10,), placa_(A, 'saia4', C_, B_, F_, 7.5), 1.1), 'saiaC': (('quadril', 'abaT'), (.10,), placa_(A, 'saiaC', C_, B_, F_, 8., None, anel_l(268, 26, 54)), 1.4),
      **{f'forro{i}': (('quadril', o), (.12,), lambda t: (t.cor(NA), t.cor(NAE, t.n[..., 1] < -.2), t.img)[-1], .8) for i, o in enumerate(('abaP', 'abaL', 'abaC'))}, 'aba': u1('quadril', placa_(A, 'aba', C_, G_, F_, 5.5), 1.), 'flor': u1('quadril', rubro_, .9), 'borla': u1('abaP', lambda t: (rubro_(t), t.cor(VMS, (abs((t.u * 4) % 1 - .5) > .40) & (t.v > .28)), t.img)[-1], .9),
      'rabo': (('r1', 'r2', 'r3'), (.36, .72), fogo2, 1.1), 'rabom': u1('r2', fogo2, .9), 'rabop': u1('r4', fogo2, 1.), 'fita1': u1('r3', rubro_, .9), 'fita2': u1('r4', rubro_, .9),
      'bracoD': (('tronco', 'braco_D', 'antebraco_D'), (.14, .56), braco_(2., .76), 1.1), 'bracoE': (('tronco', 'braco_E', 'antebraco_E'), (.14, .52), braco_(2., .76), 1.1), 'cotoE': u1('antebraco_E', par3(CR_, CRE, CR_), .9), 'bracel': u1('antebraco_E', petro_, .9), 'punhoE': u1('antebraco_E', ouro_, .9), 'espora': u1('antebraco_E', ouro_, .8), 'maoE': u1('mao_E', maoE_, 1.),
      'bocal': u1('antebraco_D', ouro_, .9), 'luva': u1('mao_D', petro_, 1.), 'losouro': u1('mao_D', joia_(A, 'losouro', OU, OUE, OUL), 1.), 'gemam': u1('mao_D', joia_(A, 'gemam', VM_, VMS, VML), 1.2), 'lamina': u1('mao_D', par3(OU, OUE, OUL, .93, -.12), 1.), 'garrag': u1('garras', garra_, 1.), 'bainha': u1('mao_D', ouro_, .9), 'unha': u1('pe', garra_, .9), 'torno': u1('canela', ouro_, .9), 'tornope': u1('pe', ouro_, .9), 'calcanhar': u1('pe', ouro_, .8)}
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cabeca': return 'cabeca'
    return 'pe' if nome in ('pe', 'dedo') else ('quadril' if a < 18 else 'coxa' if Y < 328 else 'canela' if Y < 414 else 'pe') if nome == 'coxa' else 'tronco' if Y < 190 else 'quadril'
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cabeca_, 2.4), corpo=(corpo_, 1.1)), FO)
pesos(m, A, 'juba1', ('juba1', 'juba2'), lambda a, Y, z: [suave_((-z - 30) / 80)])
T = Torto(m, A, JE, JD); RB = lambda x=0, y=0, z=0: {'r1': (x * .4, y * .5, z), 'r2': (x * .7, y, z), 'r3': (x, y * 1.3, z), 'r4': (x * 1.2, y * .8, 0)}
SA = lambda x=0, z=0: {'abaF': (x, 0, 0), 'abaT': (-x * .8, 0, 0), **lados('abaP', (x * .8, 0, z * .4)), **lados('abaL', (0, 0, z)), **lados('abaC', (-x * .7, 0, z * .6))}
JU = lambda x=0, y=0, z=0: {'juba1': (x, y, z), 'juba2': (x * 1.6, y * 1.6, z)}; GA = lambda x=0: {'garras': (0, 0, x)}; PI = lambda x=0, z=0: {'ping': (x, 0, z)}; OR = lambda x=0, z=0: lados('orelha', (x, 0, z))
def golpe(Z, pn):                                                          # arma a manopla atras do ombro e varre da direita para a esquerda, baixo e longo
    arma = {**Z, **T.r(((.60, -.10, .62), (.10, .60, .80)), ((.86, .40, -.36), (.52, .84, -.10))), **pes((.06, 0, .14, 0), (.10, 0, -.14, 0)), 'baixa': .14, 'leva': -.08, 'quadril': (0, -14, 0), 'tronco': (-5, -26, 0), 'cabeca': (4, 34, 0), **GA(8), **RB(-4, 12), **SA(5, 4), **JU(-4, -6), **PI(6, -5), **OR(-6)}
    bate = {**Z, **T.r(((.70, -.30, -.60), (.60, -.10, .74)), ((.24, -.50, .86), (-.62, -.20, .76))), **pes((.08, 0, -.20, 12), (.10, 0, .32, 0)), 'baixa': .24, 'leva': .16, 'quadril': (4, 14, 0), 'tronco': (14, 32, 0), 'cabeca': (-12, -38, 0), **GA(-10), **RB(8, -16), **SA(-9, 6), **JU(6, 12), **PI(-16, 8), **OR(10)}
    return cena((0, Z), (.26, arma), (.35, {**arma, 'baixa': .18, 'tronco': (-6, -30, 0), **GA(12)}), (.57, bate), (.65, {**bate, 'tronco': (16, 34, 0), **RB(-4, -8), **SA(6, 2), **JU(-3, 4), **PI(9, -4)}, 'bate'), (.75, {**bate, 'baixa': .19, **RB(2, -4), **SA(-3, 1), **PI(-5, 3)}), (.88, {**Z, 'baixa': .07, **pes((.02, .05, -.06, 0), (.02, 0, .06, 0)), **RB(0, 2), **JU(1, -2)}), (1, Z))
def festa(f, h, g): return {**T.r(((.70, .10 + .3 * h, .40), (.30, .80, .50)), ((.80, .15 + .55 * h, .20), (.46, .86, .22))), **GA(10 * S(f, 2)), **RB(-6 * h + 5 * g, 10 * S(f, 1)), **SA(10 * h - 8 * g, 4 * h), **PI(-14 * h + 12 * g, 4 * S(f, 2)), **JU(-4 * h + 3 * g, 4 * S(f, 1)), **OR(-5 * h)}
T.anima(golpe, {'juba1': (1.4, 1.4, 1), 'juba2': (3., 3.4, 2), 'ping': (4, 0, 3), 'abaF': (2.5, 0, 0), 'abaT': (2.5, 0, 0), 'abaP': (2, 0, 1), 'abaL': (0, 0, 1.6), 'abaC': (1.5, 0, 1), 'r1': (1, 2, 0), 'r2': (1.6, 3, 0), 'r3': (2, 4, 0), 'r4': (1.5, 5, 0), 'garras': (0, 0, 2.5), 'orelha': (1.5, 0, 1)}, dict(espera=2.9, andar=1.10, ataque=1.6, vitoria=1.7), (((.80, .20, -.30), (.50, .80, .10)), ((.86, .12, -.40), (.70, .60, -.10))), (((.66, -.60, .40), (.40, -.60, .62)), ((.62, -.60, .50), (.40, -.60, .66))), festa, 20, .25)
# natural: abre e fecha as garras na frente do rosto e joga a juba. reacao: orelhas em pe, inclina a cabeca e fecha o punho no peito
af = lambda e: {**T.r(None, ((.62, -.24, .74), (.16 + .10 * e, .50, .84))), 'baixa': .04, 'tronco': (3, 9, 2 * e), 'cabeca': (8, -16, -5 * e), **GA(12 * e), **RB(2, 7 * e), **PI(2 * e, 3 * e), **JU(0, 3 * e)}
ur = {**T.r(((.72, -.30, -.40), (.70, .20, .20)), ((.86, -.10, -.20), (.72, .30, .40))), 'baixa': .06, 'quadril': (2, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (-24, 0, 0), **GA(14), **RB(-7), **SA(-4, 5), **JU(10), **PI(6), **OR(14)}
gesto_b(m, 'natural', 126, (16, af(0)), (26, af(1)), (36, af(-1)), (46, af(.8)), (56, af(0)), (66, {'baixa': .06, 'tronco': (9, 0, 0), 'cabeca': (14, 0, 0), **SA(2)}), (78, ur, 'bate'), (86, {**ur, 'cabeca': (-25, 6, 2), **JU(7, 5)}), (94, {**ur, 'cabeca': (-25, -6, -2), **JU(11, -5)}), (102, {**ur, 'cabeca': (-22, 0, 0), **PI(-3)}), (116, {'baixa': .02, 'tronco': (1, 0, 0), 'cabeca': (2, 0, 0), **RB(1), **JU(-2)}))
mo = {**T.r(((.44, -.50, .74), (-.56, .50, .66)), None), 'baixa': .05, 'quadril': (0, -5, 0), 'tronco': (4, -8, 0), 'cabeca': (7, 8, 9), **RB(2, -8), **PI(-4), **GA(-6), **OR(-8)}
gesto_b(m, 'reacao', 86, (10, {'baixa': -.01, 'tronco': (-4, 0, 0), 'cabeca': (-7, 0, 0), **OR(-12), **JU(4)}), (24, mo), (36, {**mo, 'cabeca': (5, 9, 12), **RB(-2, 6)}), (50, {**mo, 'cabeca': (14, 6, 6), **RB(2, -5), **JU(-3)}), (62, {**mo, 'cabeca': (6, 8, 9), **GA(4)}), (75, {'baixa': .01, 'tronco': (-1, 2, 0), 'cabeca': (-2, -2, 0), **PI(2)}))
for n_, t_, Q in m.anims:                                                 # caido, o rabo sobe para nao empurrar o corpo do chao
    if n_ == 'queda':
        from corpos import quat, qmul
        for f, P in zip(np.linspace(0, 1, len(Q)), Q):
            w = suave_((f - .08) / .30)
            for o_, g_ in (('r1', 24), ('r2', 16), ('r3', 8), ('r4', 0), ('abaT', 42), ('abaF', -44), ('abaP_E', -38), ('abaP_D', -38), ('abaC_E', 38), ('abaC_D', 38), ('juba1', -14), ('juba2', -10), ('abaL_E', None), ('abaL_D', None)): v = P.get(o_, (0, 0, 0)); P[o_] = qmul(tuple(v) if len(v) == 4 else quat(v), quat((g_ * w, 0, 0) if g_ is not None else (0, 0, (40 if o_[-1] == 'E' else -40) * w)))
CA = caras_p(.9, 1.7, .6, -.3); CA['dormindo'].update(abre=0., arco=.3, baixo=0); CA['piscadinha'].update(pisca=1., arco=.6)
rv.separa_forro(m); rv.margem(m); pinta, MED, OC, NO = olho_n(m, A, PL, 'azurak', 'cabeca', 13.5, 71.5, 7.4, 2.5, 28, foco=(-.10, .0), pup=(.13, .62), volta='241a42', cor='f4fbf4', brilho=(.3, .3, .10, .2), de=(58, (.62, .16, .77)), iris=((255, 255, 255), (214, 240, 226), (140, 206, 190)))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CA, folga=2))
