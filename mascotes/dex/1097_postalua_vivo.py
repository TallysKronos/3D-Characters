"""1097 Postalua, jovem: coruja mensageira que voa com as cartas presas nas asas. Nome da ficha e numero provisorio.
O volume mora em postalua_corpo.py; cores em lacre_vivo.py; movimento em correio.py (asa em cadeia ombro, cotovelo e punho; corpo atrasado em relacao a batida; cabeca firme; patas e fitas por IK)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lacre_vivo import *
import postalua_corpo as mc
A = mc.A; A_[0] = A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Postalua', (2048, 1024), 34000, min_tri=300); AP_ = mc.AS_
for n_, pai, c, d in (('quadril', None, (0, 224, -4), 0), ('pesc1', 'quadril', (0, 186, 4), 0), ('pesc2', 'pesc1', (0, 172, -4), 0), ('cabeca', 'pesc2', (0, 156, 10), 0), ('rabo', 'quadril', (0, 254, -30), 0), ('leque', 'rabo', (18, 256, -26), 1), ('borla', 'quadril', (49, 218, 36), 1), ('asa', 'quadril', AP_(32, 182), 1), ('asa2', 'asa', AP_(97, 122), 1), ('asa3', 'asa2', AP_(140, 84), 1), ('carta0', 'asa2', AP_(148, 100, -7), 1), ('carta1', 'asa2', AP_(128, 143, -9), 1), ('carta2', 'asa', AP_(102, 172, -11), 1), ('coxa', 'quadril', (16, 250, 0), 1), ('canela', 'coxa', (17, 280, 9), 1), ('pe', 'canela', (17, 304, 16), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
G1, W1 = ossos_fita(m, A, 'fita', 'fi', [0, .14, .28, .43, .58, .73, .87], 'quadril')
def corpo_t(t):
    a, Y, z = P_(A, t); b = abs(a); s = t.n @ SD > .52; duo(t, t.v > -9, RX2, s); duo(t, Y > 166, PP2, s | (Y > 236)); duo(t, (z > 16) & ((b / 40) ** 2 + ((Y - 138) / 34) ** 2 < 1.1), PP2, (Y > 164) | s); duo(t, (z < 4) & (b < 33) & (Y < 168), PP2, Y > 150); v = np.where(z > 6, b < (125 - Y) * .95, b < (128 - Y) * .9); duo(t, v, LC2, z < -8); return t.img
def carta_t(t):
    """Envelope: aba em V com o verso vermelho aparecendo e um lacre pequeno."""
    a, Y, z = P_(A, t); k = min(mc.A.CA, key=lambda q: float(np.linalg.norm(V(float(np.mean(abs(a))), float(np.mean(Y)), float(np.mean(z))) - mc.A.CA[q][0]))); c, x, y, w, h, n = A.CA[k]; d = np.stack([abs(a), Y, z], -1) - c; u, v = d @ x / w, d @ y / h; b = t.n @ SD > .6; duo(t, t.v > -1, PP2, b); e = .95 - 1.05 * (1 - abs(u))
    duo(t, (v < e) & (v > e - .24) & (abs(u) < .93), LC2, b); t.cor(CIZ, abs(v - e) < .055); t.cor(LC, np.hypot(u * w / h, v + .06) < .24); t.cor(LCF, abs(np.hypot(u * w / h, v + .06) - .24) < .035); return t.img
pp = lambda o, d=1., **k: u1(o, papel(**k), d); lc = lambda o, d=1.: u1(o, papel(LC2, .3, False), d); lg = lambda o, d=1.: u1(o, papel(PP2, .55, True, LC2, .56), d)
FO = {'elmo': u1('cabeca', tom(PP2, .60), 1.5), 'orelha': pp('cabeca', 1.3), 'bico': u1('cabeca', ou_, 1.2), 'face': u1('cabeca', roxo_, 1.), 'facb': u1('cabeca', roxo_, 1.), 'peito': pp('quadril', 1.2), 'costa': pp('quadril', 1.), 'costb': pp('quadril', 1.), 'rabo0': pp('rabo', 1.1), 'rabo1': pp('leque', 1.1), 'rabo2': pp('leque', 1.1), 'rabv0': lc('rabo'), 'rabv1': lc('leque'), 'rabv2': lc('leque'),
      'haste': (('asa', 'asa2'), (.62,), pano_(A, 'haste', LC2, LC2, 2., 0, 1, None, (LCE, LCF)), 1.2), 'penaa': u1('asa3', pena_ouro, 1.3), 'penab': u1('asa3', pena_ouro, 1.3), 'penac': pp('asa3', 1.1), 'penad': pp('asa2', 1.1), 'penae': pp('asa2', 1.1), 'penaf': pp('asa', 1.1), 'penag': pp('asa', 1.1), 'fundoc': lg('asa3', .8), 'fundod': lg('asa2', .8), 'fundoe': lg('asa2', .8), 'fundof': lg('asa', .8), 'penb': pp('asa', 1.1),
      'carta0': u1('carta0', carta_t, 1.6), 'carta1': u1('carta1', carta_t, 1.6), 'carta2': u1('carta2', carta_t, 1.6), 'rosa': u1('quadril', lacre('rosa'), 2.4), 'tira': u1('quadril', lacre_, 1.), 'cordao': u1('quadril', lacre_, 1.), 'borla': u1('borla', ou_, 1.2), 'fita': u1('fi0', pano_(A, 'fita', LC2, LC2, 2., 0, 1, None, (LCE, LCF)), 1.3), 'coxa': pp('coxa', 1., dobra=False), 'canela': (('canela', 'pe'), (.45,), ou_, 1.), 'dedo': u1('pe', ou_, 1.), 'garra': u1('pe', garra_, 1.)}
PL = A.monta(m, mc.TRI, lambda *q: 'quadril', dict(corpo=(corpo_t, 1.9)), FO); s_ = suave_; veste(m, A, {**W1})
pesap(m, A, PL, 'corpo', ('quadril', 'pesc1', 'pesc2', 'cabeca'), lambda a, Y, z: (lambda x, y, c: [x - y, y - c, c])(s_((192 - Y) / 14), s_((184 - Y) / 14), s_((176 - Y) / 14)))
M = Correio(m, fitas={**G1}, piso=.11, sem_peso=('fi',), est=.85, leve=('fi', 'asa', 'carta'), molas={'borla': (1.9, .20, 24), 'rabo': (2.2, .34, 9), 'leque': (2.4, .34, 10), 'fi5': (1.7, .26, 12), 'fi6': (1.6, .26, 16)}); no = M.no; L = M.L
PV = lambda x=0, y=0, z=0: {'pos': (x, 0, z), 'salto': y, '@E': (x / L, 0, z / L, 0, 1), '@D': (-x / L, 0, z / L, 0, 1)}; HD = lambda x=0, y=0, z=0: {'@cab': (x, y, z, 0, 1)}; PE = lambda k, x=0, y=0, z=0, g=0, w=1: {'@' + k: (x, y, z, g, w)}; RB = lambda x=0, y=0, z=0: {'rabo': (x, y, z)}
AS = lambda x=0, y=0, z=0, c=None, w=None: {**lados('asa', (x, y, z)), **lados('asa2', (0, 0, z * .3 if c is None else c)), **lados('asa3', (0, 0, z * .25 if w is None else w))}
FI = lambda x=0, y=0, z=0: {'@p_fi_E': (x, y, z, 0, 1), '@p_fi_D': (-x, y, z, 0, 1)}
CT = lambda i, l, x=0, y=0, z=0: {f'@~carta{i}_{l}': (x, y, z, 0, 1)}
ON = lambda t, a=1., v=1: M.ondula('fi', t, 6. * a, .8, v)
BASE = M.soma({**no}, PE('E', 0, 1.30, 0), PE('D', 0, 1.86, .06, -10), {'salto': .05})
def olha_(t): f = lambda a, b: float(s_((t - a) / b)); u = f(.22, .05) - f(.50, .05); v = f(.50, .05) - f(.80, .06); return CB(2 * u, 26 * u - 22 * v, -8 * u + 7 * v)
def bate_a(t, k, amp, dobra, sobe, meio=0): return M.soma(M.asas(k * t % 1, amp, dobra, .55, meio), M.voo(k * t % 1, sobe, .55, .03))
esp = lambda t: M.soma(BASE, bate_a(t, 2, 11, 9, .045), Q(1.5 * S(t, 2, -.2)), HD(0, 0, 0), RB(3 * S(t, 2, -.3)), PE('E', 0, .05 * S(t, 2, -.25), .05 * S(t, 1)), PE('D', 0, .05 * S(t, 2, -.3), -.04 * S(t, 1)), ON(t), olha_(t)); Z = esp(0)
def andar(t): return M.soma(BASE, bate_a(t, 1, 27, 24, .085, 4), Q(30 + 3 * S(t, 1, -.3)), CB(-3), HD(0, 0, .02), RB(12 + 5 * S(t, 1, -.35)), PE('E', 0, .42 + .06 * S(t, 1, -.3), -.62, 40), PE('D', 0, .10 + .06 * S(t, 1, -.35), -.62, 34), FI(-.10, .30, -.52), ON(t, 1.7))
arma = M.soma(BASE, PV(0, .10, -.16), Q(-20), CB(6), AS(-4, 10, 30, 12, 10), RB(-8), PE('E', 0, .25, .35, -20), PE('D', 0, 0, .30, -20), FI(.10, .16, -.10)); vai = M.soma(BASE, PV(0, -.05, .34), Q(-26), CB(-4), AS(6, -26, -8, -10, -14), RB(20), PE('E', .05, .55, 1.25, -52), PE('D', .05, .02, 1.25, -52), FI(-.05, .10, -.30))
ataque = cena((0, Z), (.28, arma), (.38, M.soma(arma, PV(0, .03, -.02), AS(0, 2, 7, 4, 6))), (.50, vai, 'bate'), (.62, M.soma(vai, PV(0, .01, .02), AS(0, -4, -6, -6, -8), FI(0, .10, .24))), (.78, M.soma(BASE, PV(0, .05, .10), Q(4), AS(0, 2, 16, 6, -4), RB(-4), PE('E', 0, .10, .10), FI(.05, .06, .05))), (1, Z))
bate = M.soma(BASE, PV(-.06, .02, -.24), Q(-17, 9, 9), CB(-14, 10, 9), AS(0, 14, 26, 6, -10), RB(14), PE('E', .10, .15, .30, -10), PE('D', 0, .05, .24), FI(.12, .20, .22))
dano = cena((0, Z), (.17, bate, 'bate'), (.38, M.soma(BASE, PV(.02, -.13, -.16), Q(12, -5, -7), CB(8, -6, -6), AS(0, -8, -16, -10, -10), RB(-8), FI(-.04, .10, -.04))), (.62, M.soma(BASE, PV(0, .03, -.05), Q(-3, 0, 2), AS(0, 2, 14, 6, -6), CB(-2), FI(0, -.04, .03))), (1, Z))
def vitoria(t): e = S(t, 1); return M.soma(BASE, bate_a(t, 2, 30, 24, .13, 6), PV(.05 * e, .08, 0), Q(-6, 13 * e, 9 * e), CB(-7, 0, 7 * e), RB(6 * S(t, 2, -.3)), PE('E', 0, .10 * S(t, 2, -.3), .15), PE('D', 0, .10 * S(t, 2, -.35), .10), FI(.12, .16 + .10 * S(t, 2, -.35), .02), ON(t, 1.4, 2))
fim = M.soma({**no}, {'pos': (0, 0, -.02), 'salto': -.26}, Q(24, 0, 5), PE('E', .14, .32, .55, -20), PE('D', .14, .32, .55, -20), CB(26, 22, 12), HD(.03, -.12, .08), AS(-6, -20, -44, -12, -8), RB(-6), FI(.10, -.05, .10))
queda = cena((0, Z), (.11, bate, 'bate'), (.26, M.soma(BASE, PV(.02, .04, -.14), Q(10, 0, -9), CB(8, 0, -7), AS(0, 6, 30, 14, 6), FI(0, .14, .04))), (.44, M.soma(fim, {'salto': .16}, Q(-14, 0, -4), CB(-12, -10, -6), HD(-.02, .10, -.05), AS(4, 14, 52, 20, 14), FI(.05, .30, 0))), (.58, M.soma(fim, {'salto': -.02}, CB(6), AS(0, 0, 6, 2, 4)), 'cai'), (.68, M.soma(fim, {'salto': .02}, CB(-5), AS(0, 0, 4, 3, 4)), 'bate'), (.80, fim, 'cai'), (1, fim))
M.faz(dict(espera=3.4, andar=.92, ataque=1.25, dano=1.1, vitoria=1.7, queda=2.2), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: solta as cartas num arco, separa uma com a garra e reorganiza as outras. reacao (assobio): inclina a asa de dentro e vira a face sem perder a carta
def arco(k=1., sep=0., sobe=0.):      # as seis cartas saem das asas e param num arco por cima da cabeca; sep = uma delas desce ate a garra
    P = {'0': (-.60, .22, .72), '1': (-.33, .34, .62), '2': (-.05, .32, .50)}; R = {}
    for i, (x, y, z) in P.items():
        for l, e in (('E', 1), ('D', -1)): q = sep if (i, l) == ('2', 'E') else 0; R.update(CT(i, l, e * x * k - .38 * q, y * k + sobe * (1 + .5 * int(i)) - .92 * q, z * k + .16 * q))
    return R
ga = M.soma(AS(0, 4, 10, 6, 2), Q(-10), CB(16, 6, 6), PE('E', -.16, .62, 1.10, -26))
M.gesto('natural', 96, (10, M.soma(Q(5), CB(5), AS(0, -6, -10, -8, -8))), (19, M.soma(AS(0, 6, 16, 8, 8), Q(-6), CB(-4), arco(.30, 0, .03))), (32, M.soma(AS(0, 2, 6, 2, 0), CB(4), arco(1.))), (44, M.soma(ga, PE('E', 0, -.10, -.20), arco(1., .85))), (54, M.soma(ga, arco(1., 1.)), 'bate'), (60, M.soma(ga, CB(2, 2, 4), arco(1., 1.))), (70, M.soma(ga, PE('E', .08, -.32, -.60), CB(-6, -8, -4), arco(1., .3, .04))), (82, M.soma(AS(0, 4, 12, 6, 6), Q(-4), CB(-3), arco(.35, 0, .02))), (90, M.soma(AS(0, -3, -5, -3, -4), Q(1))))
vi = M.soma(PV(.03, .02, 0), Q(0, 10, -15), CB(3, 40, 15), {'asa_E': (0, -6, -16), 'asa_D': (0, -4, -10), 'asa2_E': (0, 0, -8), 'asa2_D': (0, 0, -4)}, RB(4, 8, 0), PE('E', 0, .10, .05), FI(.03, .04, .02))
M.gesto('reacao', 48, (4, M.soma(CB(-6, 14, 0), AS(0, 0, 8, 3, 2)), 'bate'), (12, M.soma(Q(0, 4, -6), CB(0, 34, 8), {'asa_E': (0, -3, -7), 'asa_D': (0, -2, -4)})), (22, vi), (33, M.soma(vi, CB(0, 3, 4), Q(0, 1, -2))), (41, M.soma(Q(0, 2, -4), CB(0, 10, 4), {'asa_E': (0, -1, -3), 'asa_D': (0, -1, -2)})))
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_v(m, A, PL, 'postalua', 22, 130, 12.4, 12.8, 10, parte='corpo', iris=CIA, volta='fce8ca', z1=90, w=.64)
print('pescoco: falta', round(M.estica, 4))
if __name__ == '__main__': r = grava(m, __file__, pinta, MED, caras_p4(.55, 1.15, .95, 0.), folga=2); print('fitas: ponta fora do alcance %.1f cm' % (100 * M.sobra)); sys.exit(r)
