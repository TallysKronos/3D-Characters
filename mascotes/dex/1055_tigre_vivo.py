"""1055 Tigre-de-Cristal (nome descritivo), adulto: tigre branco de listras roxas com montanhas nos ombros, manopla de cristal na mao direita e escudo de lona no braco esquerdo. Numero provisorio.
O volume mora em tigre_corpo.py. A bocarra e aberta em repouso, como na ficha; as caras calmas fecham o queixo."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from batuque_vivo import *
import tigre_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Tigre', (2048, 2048), 34000, min_tri=300)
JE, JD = (mc.OE, mc.CE, mc.ME), (mc.OD, mc.CD, mc.MD)
for n_, pai, c in (('quadril', None, (0, 268, -4)), ('tronco', 'quadril', (0, 236, -6)), ('cabeca', 'tronco', (0, 122, -10)), ('queixo', 'cabeca', (0, 98, 12)), ('nuca', 'cabeca', (0, 60, -40)), ('borlaF', 'tronco', tuple(mc.NO_)), ('borlaC', 'tronco', tuple(mc.NT)), ('abaF', 'quadril', (3, 250, 42)), ('abaM', 'quadril', (0, 250, -46)), ('r1', 'quadril', (0, 280, -44)), ('r2', 'r1', (-34, 304, -96)), ('r3', 'r2', (-120, 308, -154)), ('r4', 'r3', tuple(mc.RP))): m.osso(n_, pai, p(*c))
junta_b(m, A, 'tronco', JE, JD); m.osso('borlam', 'mao_D', p(-128, 224, 84))
for n_, pai, c in (('vela', 'tronco', (80, 116, -26)), ('abaL', 'quadril', (44, 250, 16)), ('abaC', 'quadril', (30, 250, -40)), ('coxa', 'quadril', (46, 288, 0)), ('canela', 'coxa', (72, 362, 0)), ('pe', 'canela', (100, 436, -18))): m.osso(n_, pai, p(*c), True)
BR, BRE, LI, LIE, LL, LLE, LLL, AN, ANE, OU, OUE, OUL, VM_, VMS, CR1, CR2, CR3, GA1, GA2, GA3, GO1, GO2, MF, MFE = map(c1, ('fbefec', 'dcc3cb', '4c2c86', '35205f', 'b98add', '9468bb', 'd7b3f0', '37307a', '241f55', 'f6be2c', 'bf8010', 'ffe482', 'e2202c', '9a1524', '5a57ae', '3a3880', '8482d2', '9d3fdf', '6a20ac', 'd99cff', '5c1226', 'e8737c', 'f6efe2', 'cdbda8'))
def par3(b, s, l, y=.94, k=-.22): return lambda t: (t.cor(b), t.cor(s, t.n[..., 1] < k), t.cor(l, t.n @ uni(V(-.35, .75, .5)) > y), t.img)[-1]
ouro_, rubro_, marfim = par3(OU, OUE, OUL), par3(VM_, VMS, VM_), par3(MF, MFE, BCO, .97)
def faceta(b, s, l):                                                       # uma cor por faceta: luz de cima e da esquerda
    def f(t): q = t.n @ uni(V(-.45, .70, .55)); t.cor(b); t.cor(s, q < -.05); t.cor(l, q > .72); return t.img
    return f
cris_, garra_g, gema_ = faceta(CR1, CR2, CR3), faceta(GA1, GA2, GA3), faceta(GA1, GA2, GA3)
def risca(t, b, Y, y0, cai, dentro, w, onde, fora=34.):
    """Listra de tigre: grossa na beira, some em ponta para o meio do corpo."""
    k = np.clip((b - dentro) / fora, 0, 1); d = abs(Y - y0 - cai * (b - dentro) - 2.5 * np.sin((b - dentro) / 11)); M = onde & (b > dentro) & (d < w * k ** .65); t.cor(LI, M); t.cor(LIE, M & (t.n[..., 1] < -.35))
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(BR); t.cor(BRE, t.n[..., 1] < -.42); f = z > -6; T_ = Y < 262
    for y0, cai, d, w in ((138, -.42, 36, 7), (166, -.40, 30, 7), (196, -.46, 18, 6.5), (224, -.46, 12, 5.5)): risca(t, b, Y, y0 + 4, cai, d, w, T_ & f, 30)
    for y0, cai, d, w in ((142, -.22, 12, 7.5), (172, -.28, 9, 7.5), (202, -.36, 7, 7), (228, -.36, 5, 5.5)): risca(t, b, Y, y0, cai, d, w, T_ & ~f, 30)
    t.cor(BRE, T_ & f & (b < 1.4) & (Y > 170) & (Y < 226)); t.cor(BRE, T_ & f & (abs(Y - 176 + (b - 26) ** 2 * .012) < 1.4) & (b < 44) & (b > 3))
    cx = I(Y, [288, 340, 392, 440], [40, 64, 84, 100]); g_ = np.arctan2(b - cx, z - I(Y, [288, 340, 392, 440], [0, 4, -14, -16])); q = np.clip(np.cos(g_ - 1.1) * .62 + .50, 0, 1)
    for y0, w in ((304, 8.5), (334, 8.5), (364, 7.5), (390, 6)): M = (Y > 264) & (abs(Y - y0 - 10 * np.cos(g_ - 1.1) + 6) < w * q ** .7) & (q > .06); t.cor(LI, M); t.cor(LIE, M & (t.n[..., 1] < -.35))
    return t.img
def cabeca_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(BR); t.cor(BRE, (t.n[..., 1] < -.45) | (Y > 128)); f = z > 14
    t.cor(LI, f & poli(b, Y, [(6, 62), (12, 57), (30, 51), (37, 55), (30, 59), (16, 63), (10, 70), (6, 72)]) & (z < 60)); t.cor(LI, f & poli(b, Y, [(28, 72), (50, 64), (50, 70), (36, 77)])); t.cor(LI, f & poli(b, Y, [(30, 82), (50, 77), (50, 84), (36, 88)])); t.cor(LI, poli(b, Y, [(24, 100), (46, 92), (46, 99), (28, 106)]) & (z < 40)); t.cor(LI, (z < 46) & poli(b, Y, [(16, 32), (22, 24), (32, 30), (24, 40)])); t.cor(LI, (z < -4) & (np.sin(Y * .30 + b * .06) > .35))
    t.cor(GO1, (z > 44) & (Y > 84.5) & (Y < 107) & (b < 17) & ((t.n[..., 1] < -.35) & (Y < 96) | (t.n[..., 1] > .35) & (Y > 96))); t.cor(LIE, (z > 80) & (b < 1.1) & (Y > 70) & (Y < 82)); return t.img
def juba_(t): t.cor(BR); t.cor(BRE, t.n[..., 1] < -.25); t.cor(LI, (t.v > .72)); t.cor(LIE, (t.v > .72) & (t.n[..., 1] < -.25)); return t.img
def nuca_(t): c = np.cos(2 * np.pi * t.u); t.cor(LI); t.cor(LIE, t.n[..., 1] < -.30); M = (abs(c) < .80 - t.v * .75) & (t.v < .82); t.cor(BR, M); t.cor(BRE, M & (t.n[..., 1] < -.30)); return t.img
def listra_(k, w=.44, u0=.25, fase=0.):
    def f(t): t.cor(BR); t.cor(BRE, t.n[..., 1] < -.40); q = .55 + .45 * np.cos(2 * np.pi * (t.u - u0)); M = abs((t.v * k + fase + .10 * np.cos(2 * np.pi * (t.u - u0))) % 1 - .5) < w * .5 * q; t.cor(LI, M); t.cor(LIE, M & (t.n[..., 1] < -.40)); return t.img
    return f
def rabo_(t): t.cor(BR); t.cor(BRE, t.n[..., 1] < -.35); M = ((t.v * 8 + .10 * np.sin(2 * np.pi * t.u)) % 1 < .48) | (t.v > .95); t.cor(LI, M); t.cor(LIE, M & (t.n[..., 1] < -.35)); return t.img
def vela_(tras):
    def f(t):
        a, Y, z = P_(A, t); b = abs(a); h = ((b - 80) * 23 - (Y - 120) * 118) / 14453.; s = ((b - 80) * 118 + (Y - 120) * 23) / 14453. - .16 * h; e = abs(s - .10 * 0); v = h + .30 * e; t.cor(LLE if tras else LL); t.cor(LLL if not tras else LL, (abs(s) < .012) | (s < 0) & ~np.array(tras))
        for x0, x1 in ((.12, .26), (.40, .54), (.66, .78)): t.cor(LI, (v > x0) & (v < x1 - .10 * e))
        c = h > .82 + .045 * abs(((s * 9) % 1) - .5) * 4 - .05; t.cor(BCO, c); t.cor(BRE, c & (s > .02)); return t.img
    return f
def lona_(t): x, y, _ = no_plano(A, 'escudo', t); g_ = np.arctan2(y, x); t.cor(LL); t.cor(LLE, (np.cos(g_ * 9 + .6) > .965) & (np.hypot(x, y) > 24)); t.cor(LLL, (np.cos(g_ * 9 - .2) > .985) & (np.hypot(x, y) > 34)); t.cor(LLE, np.hypot(x / mc.RU, y / mc.RV_) > .86); return t.img
def aro_(t): M = (t.v * 9 + t.u * .5) % 1 < .42; t.cor(BR); t.cor(BRE, t.n[..., 1] < -.3); t.cor(LI, M); t.cor(LIE, M & (t.n[..., 1] < -.3)); return t.img
def aba_(tag):
    def f(t): return aba__(t, t.u if A.AB[tag] >= 0 else 1 - t.u)
    return f
def aba__(t, u): fora = u < .503; x = abs(u - .25) / .25; t.cor(AN); t.cor(ANE, x < .10); t.cor(OU, fora & (x > .74)); t.cor(OUE, fora & (x > .93)); t.cor(OU, fora & (t.v > .93)); t.cor(ANE, ~fora); return t.img
def franjav(t): t.cor(VM_); t.cor(VMS, (abs((t.u * 5) % 1 - .5) > .40) & (t.v > .2) | (t.v < .08) | (t.n[..., 1] < -.7)); return t.img
def orelha_(t): t.cor(LI); t.cor(LIE, t.n[..., 2] < -.4); t.cor(c1('f3c4cc'), (t.n[..., 2] > .70) & (t.v > .08) & (t.v < .70)); return t.img
couro = par3(c1('3c2438'), c1('27162a'), c1('6a4a60')); unha_ = par3(c1('3f2d80'), c1('281b58'), c1('8a78cc'), .93)
FO = {'goela': u1('cabeca', liso(GO1, c1('3c0a18'), -.2), 1.), 'nariz': u1('cabeca', par3(c1('3c2a55'), c1('241838'), c1('8d7bb0'), .90), 1.), 'lingua': u1('queixo', liso(GO2, c1('bf4a5a'), -.2), 1.), 'dentec': u1('cabeca', marfim, .9), 'denteb': u1('queixo', marfim, .9), 'orelha': u1('cabeca', orelha_, 1.), 'cicatriz': u1('cabeca', lambda t: t.cor(c1('5b4a66')).img, .7), 'coroa': u1('cabeca', ouro_, 1.1), 'gema': u1('cabeca', gema_, 1.1), 'juba': u1('cabeca', juba_, .9), 'nuca': (('cabeca', 'nuca'), (.40,), nuca_, .9), 'crista': (('cabeca', 'nuca'), (.50,), juba_, .9), 'vela': u1('vela', vela_(False), 1.4), 'velat': u1('vela', vela_(True), 1.2), 'vara': (('tronco', 'vela'), (.62,), ouro_, .8), 'bola': u1('vela', ouro_, .8), 'nozinho': u1('tronco', rubro_, .8),
      **{f'laco{c}': u1('tronco', rubro_, .9) for c in 'FC'}, **{f'borla{c}': u1(f'borla{c}', rubro_, .8) for c in 'FC'}, **{f'borla{c}f': u1(f'borla{c}', franjav, .9) for c in 'FC'}, 'cinto': u1('quadril', ouro_, .8), 'abaF': (('quadril', 'abaF'), (.16,), aba_('abaF'), 1.2), 'abaM': (('quadril', 'abaM'), (.16,), aba_('abaM'), 1.1), 'abaL': (('quadril', 'abaL'), (.16,), aba_('abaL'), 1.1), 'abaS': (('quadril', 'abaL'), (.16,), aba_('abaS'), 1.1), 'abaC': (('quadril', 'abaC'), (.16,), aba_('abaC'), 1.1), 'unha': u1('pe', unha_, .9), 'torno': u1('canela', rubro_, .8), 'tornof': u1('canela', franjav, .8),
      'rabo': (('r1', 'r2', 'r3'), (.36, .72), rabo_, 1.), 'norabo': u1('r4', rubro_, .8), 'norabof': u1('r4', franjav, .9), 'anelr': u1('r4', ouro_, .8), 'cristal': u1('r4', gema_, 1.1), 'bracoD': (('tronco', 'braco_D', 'antebraco_D'), (.14, .56), listra_(3, .42, .25), 1.1), 'bracoE': (('tronco', 'braco_E', 'antebraco_E'), (.14, .56), listra_(3.4, .42, .25), 1.1), 'luva': u1('mao_D', liso(CR2, c1('2a2862'), -.3), .9), 'cris': u1('mao_D', cris_, .9), 'faixam': u1('mao_D', ouro_, .8), 'nom': u1('mao_D', rubro_, .8), 'borlam': u1('borlam', rubro_, .8), 'borlamf': u1('borlam', franjav, .9), 'nodo': u1('mao_D', liso(BR, BRE, -.3), .9), 'garrac': u1('mao_D', par3(GA1, GA2, GA3, .88), 1.),
      'lona': u1('mao_E', lona_, 1.5), 'lonat': u1('mao_E', lambda t: (t.cor(LLE), t.cor(c1('7a539e'), t.v > .8), t.img)[-1], 1.), 'aro': u1('mao_E', aro_, 1.1), 'vara_e': u1('mao_E', ouro_, .8), 'bola_e': u1('mao_E', ouro_, .8), 'gema_e': u1('mao_E', gema_, 1.2), 'copo': u1('mao_E', ouro_, .9), 'presa': u1('mao_E', marfim, 1.), 'pega': u1('mao_E', liso(LI, LIE, -.2), .8), 'maoE': u1('mao_E', liso(BR, BRE, -.3), .9), 'correia': u1('antebraco_E', couro, .9), 'fivela': u1('antebraco_E', ouro_, .8)}
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cabeca': return 'queixo' if nome == 'queixo' else 'cabeca'
    return 'pe' if nome in ('pe', 'dedo') else ('quadril' if a < 26 else 'coxa' if Y < 362 else 'canela' if Y < 438 else 'pe') if nome == 'coxa' else 'tronco' if Y < 240 else 'quadril'
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cabeca_, 2.2), corpo=(corpo_, 1.2)), FO)
pesap(m, A, PL, 'cabeca', ('cabeca', 'queixo'), lambda a, Y, z: [suave_((Y - 94) / 10) * suave_((z - 16) / 18)])
class Fera(Torto):
    """Torto cujo braco esquerdo leva o escudo em pe: E = (dx, dy, dz, giro x, y, z) em pontos e graus."""
    pior = 0.
    def r(s, E=None, D=None, wE=1., wD=1.):
        if E is None: E = (0,) * 6
        if len(E) == 2: v = V(*E[0]) - V(*s.R['E'][0]); E = (0, -60 * v[1] - 3, 55 * v[2], 16 * v[2], 0, 12 * v[1])
        d = np.array(E, float) * wE; G = giro_g((0, d[4], 0), (d[3], 0, 0), (0, 0, d[5])); q = s.leva('E', mc.ME, tuple(V(*mc.ME) + d[:3]), G, (.8, -.7, -.8)); s.pior = max(s.pior, np.linalg.norm(s.falta)); o = Torto.r(s, None, D, 1., wD); return {**o, **q}
T = Fera(m, A, JE, JD); RB = lambda x=0, y=0, z=0: {'r1': (x * .5, y * .6, z), 'r2': (x * .8, y, z), 'r3': (x, y * 1.3, z), 'r4': (x * 1.2, 0, y * .8)}; SA = lambda x=0, z=0: {'abaF': (x, 0, z), 'abaM': (-x * .8, 0, z), **lados('abaL', (x * .6, 0, z * .6)), **lados('abaC', (-x * .7, 0, z * .5))}; BO = lambda x=0, z=0: {'borlaF': (x, 0, z), 'borlaC': (-x * .6, 0, z), 'borlam': (x * 1.2, 0, z)}; VE = lambda x=0, y=0, z=0: lados('vela', (x, y, z)); NU = lambda x=0, z=0: {'nuca': (x, 0, z)}
def golpe(Z, pn):                                                          # abre a guarda com o escudo, arma a manopla la atras e rasga de cima para baixo
    arma = {**Z, **T.r((16, -36, 28, -6, 8, 0), ((.82, .42, -.40), (.34, .92, -.20))), **pes((.06, 0, .10, 0), (.10, 0, -.14, 0)), 'baixa': .13, 'leva': -.08, 'quadril': (0, -14, 0), 'tronco': (-6, -24, 0), 'cabeca': (4, 34, 0), **RB(-6, 10), **SA(5, 3), **BO(8, -5), **VE(-4, -5, 5), **NU(5)}
    bate = {**Z, **T.r((38, -38, -6, 0, 30, 0), ((.10, -.42, .90), (-.55, -.62, .56))), **pes((.08, 0, -.18, 12), (.08, 0, .34, 0)), 'baixa': .22, 'leva': .18, 'quadril': (4, 14, 0), 'tronco': (14, 30, 0), 'cabeca': (-12, -38, 0), **RB(8, -14), **SA(-9, 4), **BO(-20, 9), **VE(5, 6, -4), **NU(-6)}
    return cena((0, Z), (.26, arma), (.34, {**arma, 'baixa': .17, 'tronco': (-7, -27, 0)}), (.58, bate), (.65, {**bate, 'tronco': (16, 32, 0), **RB(-4, -8), **SA(6, 2), **BO(9, -5), **VE(-3, -2, 2)}, 'bate'), (.75, {**bate, 'baixa': .18, **RB(2, -4), **SA(-3, 1), **BO(-5, 3)}), (.88, {**Z, 'baixa': .07, **pes((.02, .05, -.06, 0), (.02, 0, .06, 0)), **RB(0, 2), **BO(2)}), (1, Z))
def festa(f, h, g): return {**T.r((24 + 4 * h, -32 - 18 * h + 4 * g, 22 + 4 * h, -4 * h, 6 * h, 0), ((.80, .20 + .5 * h, .20), (.42, .88, .25))), **RB(-8 * h + 6 * g, 10 * S(f, 1)), **SA(10 * h - 8 * g), **BO(-14 * h + 12 * g, 4 * S(f, 2)), **VE(-4 * h, -4 * h, 6 * h), **NU(6 * h - 5 * g)}
T.anima(golpe, {'nuca': (1.6, 0, 1.2), 'borlaF': (4, 0, 3), 'borlaC': (3, 0, 2), 'abaF': (3, 0, 2), 'abaM': (3, 0, 2), 'abaL': (2, 0, 2), 'abaC': (2.5, 0, 1.5), 'r1': (1, 2, 0), 'r2': (1.5, 3, 0), 'r3': (2, 4, 0), 'r4': (4, 0, 4), 'borlam': (5, 0, 3), 'vela': (1, 1, 1.6)}, dict(espera=2.9, andar=1.12, ataque=1.6, vitoria=1.7), ((40, -78, 44, 0, -4, 0), ((.86, .10, -.40), (.70, .60, -.10))), ((26, -110, 46, -26, 0, 0), ((.62, -.60, .50), (.30, -.62, .72))), festa, 20, .3); rv.fecha_boca(m)
# natural: afia as garras de cristal na frente do rosto e solta um rugido. reacao: bate o escudo no chao de leve e mostra a manopla
af = lambda e: {**T.r((4, -6, 4, 0, 4, 0), ((.52, -.30, .80), (-.02 + .10 * e, .66, .76 - .10 * e))), 'baixa': .04, 'tronco': (4, 8, 2 * e), 'cabeca': (8, -14, -5 * e), **RB(3, 7 * e), **BO(2 * e, 3 * e)}
ru = {**T.r((30, -24, 2, 0, 14, 0), ((.88, -.18, -.20), (.66, .10, .60))), 'baixa': .09, 'quadril': (2, 0, 0), 'tronco': (6, 0, 0), 'cabeca': (-14, 0, 0), **RB(-8, 0), **SA(-4), **VE(-5, -5, 7), **BO(-7), **NU(7)}
gesto_b(m, 'natural', 126, (16, af(0)), (26, af(1)), (36, af(-1)), (46, af(.8)), (56, af(0)), (66, {'baixa': .06, 'tronco': (10, 0, 0), 'cabeca': (14, 0, 0), **VE(3, 3, -3), **SA(2)}), (78, ru, 'bate'), (86, {**ru, 'cabeca': (-15, 5, 2), **VE(-3, -4, 5)}), (94, {**ru, 'cabeca': (-15, -5, -2), **VE(-5, -5, 7)}), (102, {**ru, 'cabeca': (-13, 0, 0), **BO(4)}), (116, {'baixa': .02, 'tronco': (1, 0, 0), 'cabeca': (2, 0, 0), **BO(-2), **RB(1)}))
mo = {**T.r((10, -4, -8, 0, 10, 0), ((.60, -.10, .78), (.20, .55, .80))), 'baixa': .05, 'leva': .02, 'quadril': (0, 8, 0), 'tronco': (3, 14, 0), 'cabeca': (4, -14, 6), **RB(2, -8), **BO(-4)}
gesto_b(m, 'reacao', 86, (10, {**T.r((0, -26, 6, 0, 0, 0), None), 'baixa': -.01, 'tronco': (-4, 0, 0), 'cabeca': (-6, 0, 0), **VE(-3, 0, 4)}), (18, {**T.r((0, 0, 4, 0, 0, 0), None), 'baixa': .05, 'tronco': (3, 0, 0), 'cabeca': (4, 0, 0), **SA(4), **BO(6)}, 'bate'), (36, mo), (50, {**mo, 'cabeca': (2, -12, 9), **RB(-2, 6)}), (62, {**mo, 'cabeca': (6, -15, 5), **RB(2, -4)}), (75, {'baixa': .01, 'tronco': (-1, 2, 0), 'cabeca': (-2, -2, 0), **BO(2)}))
for n_, t_, Q in m.anims:                                                 # caido, o rabo sobe para o cristal nao empurrar o corpo do chao
    if n_ == 'andar':                                                      # escudo mais para fora e para cima, longe da perna que passa
        for f, P in zip(np.linspace(0, 1, len(Q)), Q): P.update({k: v for k, v in T.r((22, -30 + 3 * S(f, 2), 18 + 5 * S(f, 1), -3, 5, 0), None).items() if k.endswith('_E')})
    if n_ == 'queda':
        from corpos import quat, qmul
        for f, P in zip(np.linspace(0, 1, len(Q)), Q):
            w = suave_((f - .08) / .30)
            for o_, g_ in (('r1', 20), ('r2', 14), ('r3', -6), ('r4', -28)): v = P.get(o_, (0, 0, 0)); P[o_] = qmul(tuple(v) if len(v) == 4 else quat(v), quat((g_ * w, 0, 0)))
print('escudo cede ate %.1f pontos' % T.pior)
CX = caras_n(1.05, 1.8, .7, 1.05, -.3)
rv.separa_forro(m); rv.margem(m); pinta, MED, OC, NO = olho_n(m, A, PL, 'tigre', 'cabeca', 20, 65, 13, 6.6, 24, foco=(-.02, .0), pup=(.12, .46), volta='35205f', cor='8fccf4', brilho=(.16, .36, .14, .22), solta=(.8, .5, 1), iris=((160, 218, 250), (84, 160, 230), (34, 78, 170)))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CX, folga=2))
