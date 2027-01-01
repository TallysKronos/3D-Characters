"""1085 Lacombra, jovem: dancarina de arlequim que gira num pe so, com a sombra atras segurando o outro lado do laco. Nome da ficha e numero provisorio.
O volume mora em lacombra_corpo.py; cores em arlequim_vivo.py; movimento em sombra.py (equilibrio sobre a ponta do pe, sombra atrasada, laco com nos de verdade)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from arlequim_vivo import *
import lacombra_corpo as mc
A = mc.A; A_[0] = A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Lacombra', (2048, 2048), 30000, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 234, 0), 0), ('tronco', 'quadril', (0, 212, 0), 0), ('cabeca', 'tronco', (0, 140, -2), 0), ('queixo', 'cabeca', (0, 122, 4), 0), ('crista', 'cabeca', (0, 101, 0), 0), ('lobo', 'cabeca', (12, 109, -14), 1), ('lobob', 'cabeca', (10, 127, -12), 1), ('braco', 'tronco', (18, 180, 0), 1), ('antebraco', 'braco', (58, 180, 4), 1), ('mao', 'antebraco', (100, 179, 9), 1), ('coxa', 'quadril', (8.5, 240, 1), 1), ('canela', 'coxa', (8, 300, 6.5), 1), ('pe', 'canela', (8, 354, 0), 1),
                      ('peta', 'quadril', (20, 204, -10), 1), ('petb', 'quadril', (14, 210, -3), 1), ('petc', 'quadril', (0, 212, -12), 0), ('sombra', 'quadril', (0, 226, -44), 0), ('srab', 'sombra', (0, 256, -50), 0), ('stro', 'sombra', (0, 170, -46), 0), ('scab', 'stro', (0, 116, -66), 0), ('chif', 'scab', (13, 60, -80), 1), ('chig', 'chif', (62, 17, -108), 1), ('sbra', 'stro', (46, 150, -56), 1), ('sante', 'sbra', (100, 140, -98), 1), ('smao', 'sante', (150, 130, -134), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
LO, LP, LV_ = ossos_corda(m, A, 'laco', 'l', mc.LACO, 24, 'quadril', True)
def torso_t(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(CR_); t.cor(CRE_, (t.n[..., 1] < -.35) | (Y < 152)); tr = t.n[..., 2] < -.05; nk = tr & (Y < 172 - .3 * b); t.cor(AM_, nk); t.cor(AME, nk & (Y < 154)); q = (Y > 228 - .5 * b); t.cor(AM_, q); t.cor(AME, q & (t.n[..., 1] < -.2)); q = (Y > 188) & (Y < 226) & (b > 8 + .030 * (Y - 208) ** 2); t.cor(AM_, q); return t.img
def cab_t(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(CR_); t.cor(CRE_, (t.n[..., 1] < -.45) & (z < 14)); tr = z < 2 - .55 * (b) + .10 * (Y - 100); t.cor(AM_, tr); u = (t.n[..., 1] < -.32) & (z > 13); t.cor(AME, u); t.cor(LXE, u & (b < 5.2) & (z > 18) & (z < 44)); t.cor(RGE, (b < 3.2) & (abs(Y - 98.5 + .06 * (z - 12)) < 1.4) & (z > 8) & (z < 17) & (t.n[..., 1] > .3)); return t.img
def queixada_t(t): t.cor(CR_); t.cor(CRE_, t.n[..., 1] < -.4); m_ = (t.n[..., 1] > .25) & (t.v > .16) & (t.v < .93); t.cor(AME, m_); return t.img
def lobo_v(k=2.2, fase=.2):
    def f(t): b = t.n @ SD > .45; w = np.sin(2 * np.pi * t.u); duo(t, t.v > -1, AM2, b); duo(t, abs(((t.v * k + fase + .10 * w) % 1) - .5) < .16, CR2, b); return t.img
    return f
def manga_t(t): b = t.n @ SD > .55; w = np.sin(2 * np.pi * t.u); duo(t, t.v > -1, CR2, b); a, Y, z = P_(A, t); m_ = a * np.sign(a) < 40 + .55 * (Y - 178); duo(t, m_ & (t.v > .05), AM2, b); return t.img
def coxa_t(t): a, Y, z = P_(A, t); duo(t, t.v > -1, CR2, t.n @ SD > .45); d = Y < 262 + 13 * np.cos(2 * np.arctan2(abs(a) - 9, z - 2)); duo(t, d, AM2, t.n @ SD > .45); return t.img
def canela_t(t): a, Y, z = P_(A, t); b = t.n @ SD > .45; duo(t, t.v > -1, CR2, b); g = np.arctan2(abs(a) - 8, z - 1); y = Y + 9 * np.cos(2 * g); duo(t, (y > 330) & (y < 344), RG2, b); return t.img
def pe_c(t): a, Y, z = P_(A, t); b = t.n @ SD > .45; duo(t, t.v > -1, CR2, b); g = np.arctan2(abs(a) - 8, z - 1); duo(t, Y + 9 * np.cos(2 * g) < 356, RG2, b); return t.img
def petala_v(cor, de=.60, alto=.30, bico=1.):
    """Petala ameixa com a ponta de outra cor, em bico para cima."""
    def f(t): w = abs(np.sin(2 * np.pi * t.u)); b = t.n @ SD > .50; duo(t, t.v > -1, AM2, b); duo(t, t.v > de + alto * (w if bico > 0 else 1 - w) - .10, cor, b); return t.img
    return f
def scab_t(t):
    a, Y, z = P_(A, t); sombra_(t); f = z > -76; b = abs(a); y = Y - 84; e = np.hypot((b - 12) / 7.5, (y + 7) / 6.5); t.cor(BRA, f & (e < 1) & (np.hypot((b - 12) / 7.2, (y + 4.6) / 6.6) > 1) & (y < -6)); s = (np.hypot(b / 14, (y - 3) / 13) < 1) & (np.hypot(b / 16, (y + 3) / 14) > 1) & (y > 2); t.cor(BRA, f & s); return t.img
def chifre_t(t): sombra_(t); w = np.sin(2 * np.pi * t.u); t.cor(BRA, (t.n[..., 1] > .93) & (abs(t.v - .45) < .12)); return t.img
GZ = lambda o, c, r: u1(o, guizo_v(c, r), 1.)
FO = {'queixada': u1('queixo', queixada_t, 1.3), 'lingua': u1('queixo', liso(LX, LXE, -.35), 1.), 'crista': u1('crista', lobo_v(1.6, .75), 1.2), 'guizo': GZ('crista', (0, 79, -9), 5.2), 'lobo': u1('lobo', lobo_v(), 1.2), 'guizob': GZ('lobo', (26, 111, -49), 5.2), 'lobob': u1('lobob', lobo_v(1.8, .5), 1.2), 'guizoc': GZ('lobob', (15.5, 142, -45), 5.2), 'gema': u1('tronco', None, 1.4),
      'braco': (('braco', 'antebraco', 'mao'), (.42, .97), creme_a, 1.), 'manga': u1('braco', manga_t, 1.2), 'pulso': u1('antebraco', ouro2_, 1.), 'luva': u1('mao', luva_, 1.), 'luvad': u1('mao', luva_, .8), 'coxa': (('coxa', 'canela'), (.92,), coxa_t, 1.1), 'canela': (('canela', 'pe'), (.96,), canela_t, 1.2), 'pe': u1('pe', pe_c, 1.2),
      'petalaE': u1('peta_E', petala_v(CR2, .62, .34, -1), 1.2), 'petalaD': u1('peta_D', petala_v(CR2, .56, .34, -1), 1.2), 'petalbE': u1('petb_E', petala_v(CR2, .58, .34, -1), 1.2), 'petalbD': u1('petb_D', petala_v(RG2, .52, .34, -1), 1.2), 'bolaaE': GZ('peta_E', (143, 303, -47), 8), 'bolaaD': GZ('peta_D', (-143, 303, -47), 8), 'bolabE': GZ('petb_E', (73, 336, -14), 8), 'bolabD': GZ('petb_D', (-73, 336, -14), 8), 'petalc': u1('petc', ameixa_, .8), 'aba': u1('quadril', creme_a, 1.),
      'manto': u1('stro', sombra_, .7), 'rabo': u1('srab', sombra_, .7), 'pescoco': (('stro', 'scab'), (.45,), sombra_, .7), 'scab': u1('scab', scab_t, 1.5), 'chifre': (('chif', 'chig'), (.45,), chifre_t, .9), 'spulso': u1('smao', ouro2_, 1.), 'sluva': u1('smao', sombra_, .7), 'sluvad': u1('smao', sombra_, .7), 'laco': u1('l0', verm_a, 1.)}
def gema_v(t): x = t.n[..., 0] * np.sign(t.x + 1e-6); t.cor(RG); t.cor(RGE, (t.v > .5) ^ (x > .2)); t.cor(c1('ff8d8d'), (t.v < .40) & (x < .0)); return t.img
FO['gema'] = u1('tronco', gema_v, 1.4)
PL = A.monta(m, mc.TRI, lambda *q: 'cabeca' if q[0] == 'cabeca' else 'tronco', dict(corpo=(torso_t, 1.3), cabeca=(cab_t, 1.8)), FO); s_ = suave_
pesap(m, A, PL, 'corpo', ('tronco', 'quadril', 'cabeca'), lambda a, Y, z: (lambda c, h: [h, c])(s_((158 - Y) / 18), s_((Y - 206) / 18))); pesap(m, A, PL, 'cabeca', ('cabeca', 'queixo'), lambda a, Y, z: [0 * Y])
A.bandas['manto'] = (np.zeros((2, 3)), np.array([0, 1.]), np.array([0, 1.]), None)      # o manto vai de um punho ao outro: pesos pelo lado
nm = [o[0] for o in m.ossos]; b0 = len(m.pecas) - len(A.F)
for i, F in enumerate(A.F):
    if F[0] != 'manto': continue
    q = m.pecas[b0 + i]; a = q['carta'][..., 0] / K; b = abs(a); lado = a >= 0; w1, w2, w3 = s_((b - 24) / 44), s_((b - 82) / 36), s_((b - 138) / 14); J = lambda o: np.where(lado, nm.index(o + '_E'), nm.index(o + '_D')); yy = 394 - q['carta'][..., 1] / K; w0 = s_((yy - 190) / 90); W = np.stack([(1 - w1) * (1 - w0), (1 - w1) * w0, w1 * (1 - w2), w2 * (1 - w3), w3], -1); I = np.stack([np.full(b.shape, nm.index('stro')), np.full(b.shape, nm.index('sombra')), J('sbra'), J('sante'), J('smao')], -1); o = np.argsort(-W, -1)[..., :3]; w = np.take_along_axis(W, o, -1); q['J'] = np.take_along_axis(I, o, -1); q['W'] = (w / w.sum(-1, keepdims=True)).round(3)
veste(m, A, {'laco': LV_})
SMB = ('sombra', 'srab', 'stro', 'scab', 'chif', 'chig', 'sbra', 'sante', 'smao'); LV = (*SMB, 'l0', *(f'l{i}' for i in range(1, 24)), 'peta', 'petb', 'petc', 'braco', 'antebraco', 'mao', 'lobo')
PQ = np.array(LP); at_ = lambda a, Y, z: int(np.linalg.norm(PQ - V(*p(a, Y, z)), axis=1).argmin()); nE, nD = at_(156, 146, -128), at_(-156, 146, -128); zs = PQ[:, 2] / K
LEM = [('tronco', 'smao_E' if q[0] > 0 else 'smao_D', float(s_((34 - z) / 170))) for q, z in zip(PQ, zs)]
M = Regente(m, eco={'stro': ('tronco', 1.1), 'scab': ('cabeca', .55), 'sbra_E': ('braco_E', .75), 'sbra_D': ('braco_D', .75), 'sante_E': ('antebraco_E', .6), 'sante_D': ('antebraco_D', .6), 'smao_E': ('mao_E', .8), 'smao_D': ('mao_D', .8)}, atraso=.25, cordas=dict(laco=dict(ossos=LO, P=LP, fecha=True, prende={nE: ('smao_E', LP[nE]), nD: ('smao_D', LP[nD])}, lembra=LEM, hz=2.5, freio=.38, folga=1.)), sem_peso=(*SMB, 'l'), est=.2,
            molas={'crista': (3.4, .26, 12), 'lobo': (3., .24, 16), 'lobob': (3.2, .24, 14), 'peta': (1.9, .26, 20), 'petb': (2.1, .26, 18), 'petc': (1.8, .28, 16), 'srab': (1.8, .26, 16), 'chif': (2.2, .30, 9), 'chig': (1.7, .22, 18)}, leve=LV); no = M.no; L = M.L
TO = lambda x=0, y=0, z=0: {'tronco': (x, y, z)}
QX = lambda x=0: {'queixo': (x, 0, 0)}
def BR(E=(0, 0, 0), D=None, cE=0, cD=None, mE=(0, 0), mD=None):
    """(torce, frente, ergue) de cada braco; c = cotovelo para a frente; m = (frente, ergue) da mao. Os dois lados em espelho."""
    D = E if D is None else D; cD = cE if cD is None else cD; mD = mE if mD is None else mD; return {'braco_E': (E[0], -E[1], E[2]), 'braco_D': (D[0], D[1], -D[2]), 'antebraco_E': (0, -cE, 0), 'antebraco_D': (0, cD, 0), 'mao_E': (0, -mE[0], mE[1]), 'mao_D': (0, mD[0], -mD[1])}
SB = lambda x=0, y=0, z=0, g=(0, 0, 0): {'@~sombra': (x * K, y * K, z * K, 0, 1), 'sombra': g}
def PF(l='D', x=-.10, y=.60, z=.13, g=14, abre=42): return {'@' + l: (x, y, z, g, 1), '@abre_' + l: (abre, 0, 0, 0, 1)}      # pe de passe, junto do joelho que segura
EQ = lambda w=1.: {'@eq': (w, 0, 0, 0, 1)}
SAI = lambda a=0, b=0: {'peta_E': (0, 0, a), 'peta_D': (0, 0, -a), 'petb_E': (b, 0, a * .6), 'petb_D': (b, 0, -a * .6)}
BZ = M.soma({**PF(), **EQ(), **TO(-3, -6, 0)}, CB(-6, -40, 0), SB(5, 0, 0, (0, 0, -3)))
esp = lambda t: M.soma({**no, **PO(0, .008 * L * S(t, 2), 0), **CB(1.5 * S(t, 2, -.1), 3 * S(t, 1, .1), 2.5 * S(t, 1, .2))}, BZ, TO(1.4 * S(t, 2, -.06), 3 * S(t, 1), 2.2 * S(t, 1, .1)), QX(3 * S(t, 2, -.1)), BR((0, 3 * S(t, 1, .15), 5 + 5 * S(t, 2, -.08)), None, 4 + 3 * S(t, 2, -.14), None, (0, 5 * S(t, 2, -.2))), SB(3 * S(t, 1, -.2), 2 * S(t, 2, -.2), 0, (0, 0, 1.5 * S(t, 1, -.2))), SAI(3 * S(t, 2, -.15), 2 * S(t, 2, -.2))); Z = esp(0)
C_, AP = .78, .62
def andar(t):
    b = np.sin(2 * np.pi * (t - AP / 2)); c = M.corpo(t, .030 * L, .030 * L, 2.2, 7, AP); return M.soma({**no, **M.passo(t, C_, .26, AP, 0, 16, 20, -.03), **c}, PO(0, -.045 * L), TO(2 + S(t, 2, .1), -12 * b, 2 * np.cos(2 * np.pi * (t - AP / 2))), CB(-5 + 1.2 * S(t, 2, .2), 6 * b, 0), QX(-4 + 3 * S(t, 2)), BR((0, 14 - 16 * b, -10 + 5 * S(t, 2)), (0, 14 + 16 * b, -10 + 5 * S(t, 2)), 10, None, (0, 8 * S(t, 2, -.15))), SB(0, 0, -6, (7, 0, 0)), SAI(5 + 5 * S(t, 2, -.1), 7 + 5 * S(t, 2, -.12)))
# ataque: recolhe, estica a perna para a frente num passo largo e a sombra bate as maos logo depois
arma = M.soma({**no, **PO(-.02 * L, -.16 * L, -.10 * L), **Q(0, -14, 0), **TO(-6, -26, 0), **CB(2, 32, 0), **PE('E', .02, 0, .06), **PE('D', .02, 0, -.14)}, BR((0, -34, 16), (0, 50, 4), 0, 50), QX(-14), SB(0, 0, -12, (-8, 0, 0)))
vai = M.soma({**no, **PO(.0, -.20 * L, .24 * L), **Q(3, 18, 0), **TO(14, 26, 0), **CB(-14, -38, 0), **PE('E', .02, 0, -.22), **PE('D', .02, 0, .50, 4)}, BR((0, 74, 6), (0, 74, 6), 4, 4, (0, 8)), QX(8), SB(0, 8, 22, (12, 0, 0)), SAI(14, 10))
ataque = cena((0, Z), (.26, arma), (.38, {**arma, **PO(-.02 * L, -.19 * L, -.12 * L), **PE('D', .02, .12, .06)}), (.52, vai, 'bate'), (.66, {**vai, **TO(16, 29, 0), **BR((0, 82, 2), (0, 82, 2), 10, 10)}), (.80, M.soma({**no, **PO(0, -.08 * L, .08 * L), **TO(2, 6, 0), **CB(-4, -14, 0), **PE('E', 0, 0, -.04), **PE('D', -.04, .22, .16, 12), '@abre_D': (16, 0, 0, 0, 1)}, BR((0, 30, 4), None, 10))), (1, Z))
bate = M.soma({**no, **PO(-.02 * L, -.08 * L, -.14 * L), **Q(-4, 6, 4), **TO(-15, 10, 7), **CB(-14, 14, 8), **PE('E', .04, 0, .02), **PE('D', .06, .20, -.10, 4)}, BR((0, 34, 18), (0, 40, 30), 16, 20), QX(6), SB(0, 0, -10, (-10, 0, 0)), SAI(10, 6))
dano = cena((0, Z), (.17, bate, 'bate'), (.40, M.soma({**no, **PO(.01 * L, -.16 * L, -.10 * L), **TO(13, -6, -4), **CB(12, -8, -5), **PE('E', .04, 0, .02), **PE('D', .06, 0, -.30)}, BR((0, 34, -34), (0, 38, -38), 34, 40), QX(-12), SB(0, -4, 0, (8, 0, 0)))), (.66, M.soma({**no, **PO(0, -.06 * L, -.03 * L), **CB(-2, -10, 0), **PE('E', 0, 0, 0), **PE('D', 0, .22, -.02, 12), '@abre_D': (14, 0, 0, 0, 1)}, BR((0, 12, -8), None, 10))), (1, Z))
def vitoria(t):
    h = s_(S(t, 1, 0) * .5 + .5); g = 1 - h; return M.soma({**no, **PF('D', -.10 * h + .04 * g, .60 * h + .08 * g, .13 * h + .20 * g, 14, 42 * h), **EQ(h), **PO(0, -.14 * L * g, 0)}, TO(-8 * h + 7 * g, 8 * S(t, 1, .1), 0), CB(-12 * h + 6 * g, -30 * h), QX(4 * h - 6 * g), BR((0, 6, 62 * h - 28 * g), None, 26 * h + 10 * g, None, (0, 14 * h)), SB(0, 8 * h, 0, (-3 * h + 5 * g, 0, 4 * S(t, 1, .15))), SAI(12 * h - 6 * g, 6 * h))
fim = M.soma({**no, **PO(0, -.60 * L, -.06 * L), **Q(4, 0, 3), **TO(30, 5, 4), **CB(26, 14, 8), **PE('E', .06, 0, .34, 0), **PE('D', .14, .02, -.40, 52)}, BR((0, 34, -58), (0, 30, -60), 24, 28), QX(-15), SB(0, -18, 6, (22, 0, 0)), {'chif_E': (12, 0, -10), 'chif_D': (12, 0, 10)}, {'sbra_E': (0, 0, 20), 'sbra_D': (0, 0, -20), 'srab': (62, 0, 0), 'peta_E': (0, 0, 28), 'peta_D': (0, 0, -28), 'petb_E': (0, 0, 56), 'petb_D': (0, 0, -56), 'petc': (60, 0, 0)})
queda = cena((0, Z), (.12, bate, 'bate'), (.30, M.soma({**no, **PO(.01 * L, -.14 * L, -.08 * L), **TO(9, -3, -4), **CB(10, 0, -5), **PE('E', .04, 0, .02), **PE('D', .08, 0, -.24)}, BR((0, 20, -26), None, 20), QX(-10), SB(0, -6, 0, (6, 0, 0)))), (.44, {**fim, **PO(0, -.38 * L, -.06 * L), **TO(12, 0, 2), **CB(6, 0, 3), 'srab': (46, 0, 0), **PE('E', .06, .06, .18, 0), **PE('D', .12, 0, -.32, 34), '@~sombra': (0, -8 * K, 2 * K, 0, 1)}), (.60, {**fim, **PO(0, -.63 * L, -.06 * L), **TO(35, 5, 4), **CB(32, 10, 6)}, 'cai'), (.70, {**fim, **PO(0, -.58 * L, -.06 * L), **TO(26, 5, 4), **CB(18, 14, 8)}, 'bate'), (.82, fim, 'cai'), (1, fim))
M.faz(dict(espera=3.6, andar=1.0, ataque=1.35, dano=1.1, vitoria=1.6, queda=2.2), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: conduz o giro com o pulso e espera a sombra terminar meio tempo depois. reacao (parceiro imovel): oferece o laco e marca o ritmo com a ponta do pe
gi = {**Q(0, 34, 0), **TO(0, 18, -4), **CB(0, 26, 6)}
M.gesto('natural', 96, (10, M.soma({**PO(0, -.05 * L, 0), **Q(0, -16, 0), **TO(2, -14, 3), **CB(3, 8, 0)}, BR((0, 30, -14), (0, -14, 4), 20, 0))), (19, M.soma({**PO(0, -.06 * L, 0), **Q(0, -20, 0), **TO(2, -18, 3), **CB(4, 12, 0)}, BR((0, 42, -16), (0, -18, 4), 26, 0))), (34, M.soma(gi, BR((0, -22, 26), (0, 44, 6), 0, 20, (0, 26), (0, 0)))), (46, M.soma({**gi, **CB(-5, 34, 8)}, BR((0, -26, 40), (0, 50, 4), 0, 24, (0, 34), (0, 0)))), (54, M.soma({**gi, **CB(-5, 36, 9)}, BR((0, -26, 42), (0, 50, 4), 0, 24, (0, -14), (0, 0)))), (60, M.soma({**gi, **CB(-5, 36, 9)}, BR((0, -26, 42), (0, 50, 4), 0, 24, (0, -16), (0, 0)))), (78, M.soma({**Q(0, 8, 0), **TO(3, 4, 0), **CB(7, 8, 0)}, BR((0, 0, -8), None, 6))))
of = M.soma({**Q(0, 14, 0), **TO(5, 16, -3), **CB(4, 30, 8)}, BR((0, 40, 12), (0, -10, -14), 0, 0, (0, 16)))
def marca(t): k = float(s_((t - .22) / .08) * s_((.86 - t) / .08)); y = abs(np.sin(2 * np.pi * 2 * (t - .22))) ; return {'@D': (.16 * k, (-.60 + .15 * y) * k, .10 * k, -6 * k, 1), '@abre_D': (12 * k, 0, 0, 0, 1), '@eq': (-.25 * k, 0, 0, 0, 1)}
M.gesto('reacao', 48, (4, {**CB(0, 26, 0), **QX(-8)}, 'bate'), (13, of), (22, {**of, **CB(2, 34, 11)}), (32, {**of, **CB(6, 30, 4)}), (41, M.soma({**TO(1, 4, 0), **CB(1, 8, 2)}, BR((0, 10, 3), None))), mais=marca)
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_s(m, A, PL, 'lacombra', 14, 111, 7.6, 7.6, -14, volta='ffebcd', parte='cabeca', iris=((200, 90, 130), (138, 58, 92), (40, 14, 30)), grosso=.036, z1=60, solta=(1.5, .5, 1.), sobe=.6, malha=(11, 7))
if __name__ == '__main__': r = grava(m, __file__, pinta, MED, caras_s(1.1), folga=2); print('laco: estica no pior caso %.1f%%' % (100 * M.falta['l0'])); sys.exit(r)
