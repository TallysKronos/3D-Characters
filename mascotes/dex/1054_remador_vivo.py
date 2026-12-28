"""1054 Ornitorrinco-Remador (nome descritivo), adulto: ornitorrinco barrigudo de chapeu de lona, remo de duas pas nas duas maos, rolo amarrado nas costas e rabo listrado preso na faixa. Numero provisorio.
O volume mora em remador_corpo.py. O remo anda preso na mao direita e a esquerda e recalculada em cada quadro para nunca soltar."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from batuque_vivo import *
from corpos import quat, qmul, inv, matriz, roda
import remador_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Remador', (2048, 2048), 34000, min_tri=300)
JE, JD = (mc.OE, mc.CE, mc.ME), (mc.OD, mc.CD, mc.MD)
for n_, pai, c in (('quadril', None, (0, 310, 4)), ('tronco', 'quadril', (0, 276, 6)), ('cabeca', 'tronco', (0, 160, 12)), ('rolo', 'tronco', (0, 178, -44)), ('cauda', 'quadril', tuple(mc.RB)), ('cauda2', 'cauda', tuple(mc.RB + mc.dr * 60)), ('pingoF', 'quadril', tuple(mc.NF)), ('pingoC', 'quadril', tuple(mc.NC)), ('f0', 'cauda', (132, 320, -76)), ('f0b', 'f0', (180, 262, -136)), ('f1', 'cauda', (136, 328, -74)), ('f1b', 'f1', (200, 292, -132))): m.osso(n_, pai, p(*c))
junta_b(m, A, 'tronco', JE, JD)
for n_, pai, c in (('coxa', 'quadril', (66, 318, 2)), ('canela', 'coxa', (84, 382, 4)), ('pe', 'canela', (88, 434, -6))): m.osso(n_, pai, p(*c), True)
RX, RXE, RXL, TE, TEE, TEL, LJ, LJE, LJL, OU, OUE, OUL, CR_, CRE_, AÇ, AÇE = map(c1, ('4c2c7c', '331c58', '6a45a0', '1fa596', '117468', '46cdbd', 'fb9d1e', 'cc6a10', 'ffc25a', 'f7bd22', 'c0800e', 'ffe37a', 'f8dfc4', 'd9b190', '8fbde2', '3e6ea4'))
def roxo_(t): t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.42)); return t.img
def par3(b, s, l, y=.90): return lambda t: (t.cor(b), t.cor(s, t.n[..., 1] < -.22), t.cor(l, t.n @ uni(V(-.35, .75, .5)) > y), t.img)[-1]
laranja_, ouro_ = par3(LJ, LJE, LJL, .95), par3(OU, OUE, OUL, .94); teal_ = par3(TE, TEE, TEL, .97)
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); roxo_(t); w = I(Y, [140, 170, 205, 245, 290, 335, 385, 402], [30, 34, 58, 74, 74, 56, 44, 20]); f = (z > 14) & (b < w); t.cor(CR_, f); t.cor(CRE_, f & ((t.n[..., 1] < -.42) | (b > w - 4) | (Y > 372))); arco = lambda y, k, L: abs(Y - y + (b / L) ** 2 * k) < 1.3
    t.cor(CRE_, f & arco(216, 16, 40) & (b < 46)); t.cor(CRE_, f & arco(236, 8, 34) & (b < 30)); t.cor(RXE, (z < -20) & (b < 1.5) & (Y > 205) & (Y < 262)); return t.img
def cabeca_(t):
    a, Y, z = P_(A, t); b = abs(a); roxo_(t); f = (z > 14) & (b < I(Y, [122, 140, 160, 180], [26, 34, 34, 36])) & (Y > 124); t.cor(CR_, f); t.cor(CRE_, f & (Y < 152)); t.cor(RXE, Y < 98); return t.img
def bico_(t):
    a, Y, z = P_(A, t); laranja_(t); L = I(z, [48, 84, 120, 140], [124, 130, 134.5, 135]) + 5.5 * (abs(a) / 44) ** 2; t.cor(LJE, Y > L); t.cor(PT_, (abs(Y - L) < 1.1) & (z > 60)); [t.cor(LJE, np.hypot(abs(a) - 7, (z - 66) * .7) < 2.2) for _ in (0,)]; return t.img
def chapeu_(t):
    a, Y, z = P_(A, t); g_ = np.degrees(np.arctan2(a, z - mc.ZC)) % 360; s = np.floor(g_ / 45).astype(int); fora = t.v < .597; t.cor(TE); claro = np.isin(s, (0, 7, 2)); t.cor(TEL, claro); t.cor(TEE, np.isin(s, (1, 4))); t.cor(TE, np.isin(s, (3, 5, 6))); d = abs(((g_ / 45) % 1) - .5); t.cor(TEE, (d > .487) & (s % 2 == 0)); t.cor(RXE, ~fora & (Y > 60)); return t.img
def pa_(tag):
    def f(t):
        c, d, w_, n = A.PN[tag]; q = np.stack(P_(A, t), -1) - c; L = mc.LR * (.245 if tag == 'pa0' else .218); u, w = q @ d / L, q @ w_; r = w / np.maximum(u, .05); v = u + .030 * np.sin(w / 9.5) + abs(w) * .0012; t.cor(TE)
        for x0, x1, cor in ((.18, .38, RX), (.38, .56, CR_), (.56, .74, RX)): t.cor(cor, (v >= x0) & (v < x1))
        t.cor(TEE, ((v >= .70) | (v < .16)) & (w < -8)); return t.img
    return f
def cauda_(t): k = (t.u * 7) % 1; t.cor(RX); t.cor(RXE, t.n[..., 1] < -.45); T_ = k < .46; t.cor(TE, T_); t.cor(TEE, T_ & (t.n[..., 1] < -.45)); return t.img
def rolo_(t):
    q = np.stack(P_(A, t), -1) - mc.RO0; s = q @ mc.er; r = np.linalg.norm(q - s[..., None] * mc.er, axis=-1); tampa = (s < 2.2) | (s > mc.LL - 2.2); e2 = np.cross(mc.er, V(0, 1, 0)); gg = np.arctan2(q @ V(0, 1, 0), q @ e2) / (2 * np.pi); x = (s / 58 + t.u) % 1 < .5; t.cor(CR_); t.cor(CRE_, t.n[..., 1] < -.4); t.cor(TE, x); t.cor(TEE, x & (t.n[..., 1] < -.4)); t.cor(CR_, tampa); t.cor(TE, tampa & (((r / 33 * 2.4 - gg) % 1 < .42) | (r > 29))); return t.img
def manga_(t): t.cor(TE); t.cor(TEE, (t.n[..., 1] < -.25) | (t.v > .54)); t.cor(TEL, (t.v < .50) & (t.n @ uni(V(-.4, .6, .6)) > .93)); return t.img
def faixa_(t): t.cor(TE); t.cor(TEE, (t.n[..., 1] < -.10)); return t.img
def pe_(t): laranja_(t); a, Y, z = P_(A, t); g_ = np.degrees(np.arctan2(abs(a) - 88, z + 6)); t.cor(LJE, (z > 26) & (t.n[..., 1] > .1) & ((abs(g_ - 18) < 1.1) | (abs(g_ + 14) < 1.1))); t.cor(LJE, Y > 464); return t.img
fita_ = lambda t: (t.cor(TE), t.cor(TEE, (t.u < .22) | (t.n[..., 1] < -.3)), t.img)[-1]
FO = {'tufo': u1('cabeca', roxo_, .9), 'bico': u1('cabeca', bico_, 1.5), 'chapeu': u1('cabeca', chapeu_, 1.2), 'bolac': u1('cabeca', laranja_, .9), 'cordaC': u1('cabeca', ouro_, .8), 'cabo': u1('mao_D', ouro_, .9), 'pa0': u1('mao_D', pa_('pa0'), 1.4), 'pa1': u1('mao_D', pa_('pa1'), 1.4), 'vara': u1('mao_D', ouro_, .8), 'amarra': u1('mao_D', laranja_, .8), 'bracoD': (('tronco', 'braco_D', 'antebraco_D'), (.10, .50), roxo_, .9), 'bracoE': (('tronco', 'braco_E', 'antebraco_E'), (.10, .52), roxo_, .9), 'mangaD': u1('braco_D', manga_, 1.), 'mangaE': u1('antebraco_E', manga_, 1.), 'maoD': u1('mao_D', roxo_, .9), 'maoE': u1('mao_E', roxo_, .9),
      'faixa': u1('quadril', faixa_, .9), 'nof': u1('quadril', laranja_, .9), 'pingo': u1('pingoF', laranja_, .9), 'pingoc': u1('pingoC', laranja_, .9), 'corr': u1('cauda', ouro_, .9), 'cauda': (('cauda', 'cauda2'), (.30,), cauda_, 1.2), 'fita0': (('f0', 'f0b'), (.45,), fita_, 1.), 'fita1': (('f1', 'f1b'), (.45,), fita_, 1.), 'rolo': u1('rolo', rolo_, 1.4), 'alca': u1('tronco', ouro_, .8), 'alcar': u1('rolo', ouro_, .8), 'pe': u1('pe', pe_, 1.1), 'esporao': u1('pe', par3(AÇ, AÇE, BCO, .95), .9)}
for i, (tag, G, par_, f_) in enumerate(A.F):
    c = G.reshape(-1, 3).mean(0) / K
    if tag == 'pingo' and c[2] < 0: A.F[i] = ('pingoc', G, par_, f_)
    if tag == 'alca' and c[2] < -60: A.F[i] = ('alcar', G, par_, f_)
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cabeca': return 'cabeca'
    return ('quadril' if a < 34 else 'coxa' if Y < 382 else 'canela' if Y < 432 else 'pe') if nome == 'coxa' else 'tronco' if Y < 278 else 'quadril'
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cabeca_, 1.5), corpo=(corpo_, 1.1)), FO)
OSS = {o[0]: V(*o[2]) for o in m.ossos}; MEIO = (mc.GD + mc.GE) / 2; FX = V(1, -1, 1)
class Remo(Torto):
    """Torto cujo braco direito leva o remo: D = (dx, dy, dz, giro x, y, z) a partir do repouso, em pontos e graus."""
    pior = 0.
    def leme(s, *d): G = giro_g((0, d[4], 0), (d[3], 0, 0), (0, 0, d[5])); r = s.leva('D', tuple(mc.GD), tuple(MEIO + roda(G, (mc.GD - MEIO) * FX) * FX + V(*d[:3])), G, (.7, -1., -.5)); s.pior = max(s.pior, np.linalg.norm(s.falta)); return r
    def r(s, E=None, D=None, wE=1., wD=1.):
        if D is None: return s.leme(0, 0, 0, 0, 0, 0)
        if len(D) == 2: v = V(*D[0]) - V(*s.R['D'][0]); D = (0, -70 * v[1], 50 * v[2], 20 * v[2], 0, 34 * v[1])
        return s.leme(*(np.array(D, float) * wD))
T = Remo(m, A, JE, JD); RE = lambda *d: T.leme(*d); CA = lambda x=0, y=0, z=0: {'cauda': (x, y, z), 'cauda2': (x * .8, y * 1.1, z * .8), 'f0': (x * 1.2, y, z), 'f0b': (x * 1.6, y * 1.4, z), 'f1': (x * 1.1, y, z), 'f1b': (x * 1.5, y * 1.3, z)}; PG = lambda x=0, z=0: {'pingoF': (x, 0, z), 'pingoC': (x * .8, 0, z)}
def golpe(Z, pn):                                                          # puxa a pa de baixo para tras e varre a agua para a frente; o rabo serve de contrapeso
    arma = {**Z, **RE(-6, -14, 4, 0, -20, -6), **pes((.06, 0, .10, 0), (.08, 0, -.12, 0)), 'baixa': .15, 'leva': -.08, 'quadril': (0, -14, 0), 'tronco': (-4, -22, 0), 'cabeca': (4, 32, 0), **CA(4, 14, 0), **PG(6, 5)}
    bate = {**Z, **RE(-4, -30, 34, 0, 26, -30), **pes((.08, 0, -.20, 12), (.06, 0, .32, 0)), 'baixa': .22, 'leva': .16, 'quadril': (4, 14, 0), 'tronco': (10, 26, 0), 'cabeca': (-6, -34, 0), **CA(-6, -18, 0), **PG(-14, -6)}
    return cena((0, Z), (.26, arma), (.36, {**arma, 'baixa': .19, 'tronco': (-5, -25, 0)}), (.57, bate), (.64, {**bate, 'tronco': (12, 28, 0), **CA(4, -12, 0), **PG(8, 3)}, 'bate'), (.75, {**bate, 'baixa': .18, **CA(-2, -6, 0), **PG(-5, -2)}), (.88, {**Z, 'baixa': .07, **pes((.02, .05, -.06, 0), (.02, 0, .06, 0)), **CA(0, 0, 0), **PG(1)}), (1, Z))
def festa(f, h, g): return {**RE(0, -34 * h + 6 * g, 10 * h, -10 * h, 10 * S(f, 1), -14 + 14 * S(f, 1)), **CA(10 * h - 9 * g, 8 * S(f, 2), 0), **PG(-10 * h + 12 * g)}
T.anima(golpe, {'cauda': (1.5, 3, 0), 'cauda2': (2, 4, 0), 'f0': (3, 4, 2), 'f0b': (5, 6, 2), 'f1': (3, 4, 2), 'f1b': (5, 6, 2), 'pingoF': (4, 0, 3), 'pingoC': (3, 0, 2), 'rolo': (1.2, 0, .8)}, dict(espera=2.8, andar=1.16, ataque=1.65, vitoria=1.7), (None, (12, 6, -4, 0, -2, 4)), (None, (0, 2, 9, 2, 0, 20)), festa, 20, .25)
# natural: rema duas vezes no ar, uma pa de cada lado, com o corpo balancando. reacao: firma o remo de pe e puxa a aba com um aceno do chapeu
def rema(e, q): return {**RE(4 * e, -8 - 6 * q, 16 + 10 * q, -8 * q, -12 * e, -10 + 20 * e), 'baixa': .05 + .04 * q, 'quadril': (0, 0, 3 * e), 'tronco': (5 * q, -9 * e, -4 * e), 'cabeca': (-3 * q, 6 * e, 3 * e), **CA(2, 8 * e, 0), **PG(-5 * q, 4 * e)}
gesto_b(m, 'natural', 128, (16, rema(1, 0)), (28, rema(1, 1.)), (42, rema(-1, 0)), (54, rema(-1, 1.)), (68, rema(1, 0)), (80, rema(1, 1.)), (94, rema(-1, 0)), (106, rema(-1, .8)), (118, {**RE(0, -3, 4, 0, 0, -2), 'baixa': .02, **CA(1, -2, 0), **PG(2)}))
gr = {**RE(8, -10, 14, 0, 6, 16), 'baixa': .05, 'quadril': (2, 0, 0), 'tronco': (8, 4, 0), 'cabeca': (12, 6, 8), **CA(5, -6, 0), **PG(-6)}
gesto_b(m, 'reacao', 82, (10, {**RE(0, 5, -4, 0, 0, 3), 'baixa': .0, 'tronco': (-4, 0, 0), 'cabeca': (-8, 0, 0), **CA(-4, 0, 0)}), (26, gr), (40, {**gr, 'cabeca': (16, 5, 10), **CA(-3, 5, 0)}), (54, {**gr, 'cabeca': (10, 6, 7), **CA(4, -4, 0)}), (70, {**RE(1, -2, 2, 0, 0, 2), 'baixa': .02, 'tronco': (-1, 0, 0), 'cabeca': (-3, 0, 0), **CA(-1, 2, 0)}))
def tranca(P):
    """Mao esquerda no remo: acha onde a pegada de cima foi parar com a mao direita e resolve o braco esquerdo."""
    M = [matriz(P.get(n + '_D', (0, 0, 0))) for n in ('braco', 'antebraco', 'mao')]; S_, C, H = (OSS[n + '_D'] for n in ('braco', 'antebraco', 'mao')); q = V(*A.p(*mc.GE)); x = S_ + M[0] @ (C - S_ + M[1] @ (H - C + M[2] @ (q - H))); G = (0., 0., 0., 1.)
    for n in ('braco', 'antebraco', 'mao'): v = P.get(n + '_D', (0, 0, 0)); G = qmul(G, tuple(v) if len(v) == 4 else quat(v))
    P.update(T.leva('E', tuple(mc.GE), (x[0] / K, A.chao - x[1] / K, x[2] / K), G, (.8, -1., -.3))); return np.linalg.norm(T.falta)
for n_, t_, Q in m.anims: print(n_, 'mao esquerda solta ate %.1f pontos' % max(tranca(P) for P in Q), end=' | ')
print('direita ate %.1f' % T.pior)
CX = caras_p(1.0, 1.9, .5, -.3); CX['dormindo'].update(abre=0., arco=.3, baixo=0); CX['piscadinha'].update(pisca=1., arco=.6)
rv.separa_forro(m); rv.margem(m); pinta, MED, OC, NO = olho_n(m, A, PL, 'remador', 'cabeca', 30, 111, 13, 8.5, 14, foco=(.08, .0), pup=(.24, .56), volta='2b174c', brilho=(.14, .34, .14, .22), solta=(.9, .5, 1), iris=((255, 226, 60), (252, 206, 30), (238, 160, 14)))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CX, folga=2))
