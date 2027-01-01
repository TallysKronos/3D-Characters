"""1086 Duplarcano, adulto: maestro mascarado que rege com a espada; atras dele a sombra gigante repete cada gesto. Nome da ficha e numero provisorio.
O volume mora em duplarcano_corpo.py; cores em arlequim_vivo.py; movimento em sombra.py. A mascara nao tem olhos, como na ficha: quem mostra a expressao e o rosto da sombra."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from arlequim_vivo import *
from batuque_vivo import olho_n, caras_p
import duplarcano_corpo as mc
A = mc.A; A_[0] = A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Duplarcano', (2048, 2048), 34000, min_tri=300)
DK = list('abcp')
for n_, pai, c, d in (('quadril', None, (0, 238, -10), 0), ('tronco', 'quadril', (0, 214, -10), 0), ('cabeca', 'tronco', (0, 148, -10), 0), ('braco_E', 'tronco', (28, 171, -8), 0), ('braco_D', 'tronco', (-28, 171, -8), 0), ('antebraco_E', 'braco_E', (50, 203, -4), 0), ('antebraco_D', 'braco_D', (-52, 202, -6), 0), ('mao_E', 'antebraco_E', (87, 205, 25), 0), ('mao_D', 'antebraco_D', (-87, 230, 21), 0), ('coxa', 'quadril', (10, 246, -10), 1), ('canela', 'coxa', (8.5, 310, -5), 1), ('pe', 'canela', (8.5, 398, -11), 1),
                      ('pain', 'quadril', (15, 234, -14), 1), ('saia', 'quadril', (18, 240, -32), 1), ('saib', 'quadril', (20, 238, -36), 1), ('saic', 'quadril', (0, 238, -34), 0), ('sombra', 'quadril', (0, 230, -52), 0), ('stro', 'sombra', (0, 176, -54), 0), ('scab', 'stro', (0, 112, -48), 0), ('chif', 'scab', (13, 58, -50), 1), ('chig', 'chif', (70, 13, -80), 1), ('sbra', 'stro', (54, 146, -68), 1), ('sante', 'sbra', (116, 160, -118), 1), ('smao', 'sante', (187, 188, -159), 1), ('capx', 'sante', (158, 180, -146), 1), ('capy', 'sbra', (126, 200, -114), 1), ('capz', 'sbra', (82, 222, -86), 1), ('borla', 'smao', (200, 194, -148), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
for k in DK: P_d = mc.DD[k]; m.osso('sd' + k, 'smao', p(*P_d[0]), True); m.osso('sf' + k, 'sd' + k, p(*P_d[2]), True)
LO, LP, LV_ = ossos_corda(m, A, 'laco', 'l', mc.LACO, 20, 'quadril', True); KO, KP, KV_ = ossos_corda(m, A, 'lacob', 'k', mc.LACOB, 16, 'quadril', True)
def torso_t(t): a, Y, z = P_(A, t); b = abs(a); t.cor(AM_); t.cor(AME, t.n @ SD > .45); c = b < np.interp(Y, (140, 158, 172, 190, 208, 222, 236, 252), (9, 4, 13, 8, 3, 11, 8, 2)); t.cor(CR_, c); t.cor(CRE_, c & (t.n @ SD > .55)); return t.img
def gema_v(t): x = t.n[..., 0] * np.sign(t.x + 1e-6); t.cor(RG); t.cor(RGE, (t.v > .5) ^ (x > .2)); t.cor(c1('ff8d8d'), (t.v < .40) & (x < .0)); return t.img
def faixas(cor, *F):
    """Creme com faixas de outra cor em bico, ao longo da peca: F = (de, ate)."""
    def f(t): b = t.n @ SD > .45; w = .035 * np.cos(4 * np.pi * t.u); duo(t, t.v > -1, CR2, b); [duo(t, (t.v > a + w) & (t.v < c + w), cor, b) for a, c in F]; return t.img
    return f
def painel_v(e):
    d = uni(V(36, 180, 0))
    def f(t): a, Y, z = P_(A, t); x, y = abs(a) - 14, Y - 232; s = (x * d[0] + y * d[1]) / 17; w = (x * d[1] - y * d[0]) / 11.5; q = (np.floor((s + w) / 2 + .5) + np.floor((s - w) / 2)) % 2 > .5; b = t.n @ SD > .60; duo(t, t.v > -1, RG2, b); duo(t, q, AM2, b); return t.img
    return f
def noite_v(lim=.62, de=(-.35, .85, .40)):
    """Sombra escura com o lombo roxo, como o recorte da ficha."""
    de = uni(V(*de))
    def f(t): n = t.n * np.stack([np.sign(t.x + 1e-6), t.x * 0 + 1, t.x * 0 + 1], -1); noite_(t); t.cor(RX_, n @ de > lim); return t.img
    return f
def chifre_t(t): noite_(t); t.cor(RX_, (t.n[..., 1] < .10) & (t.n[..., 2] > .05) & (t.v > .10)); t.cor(BRA, (t.n[..., 1] > .90) & (abs(t.v - .40) < .10)); return t.img
def capa_t(t): a, Y, z = P_(A, t); b = abs(a); noite_(t); t.cor(RX_, (b > 40) & (Y < np.interp(b, (40, 92, 124, 176), (118, 114, 122, 152)))); return t.img
def ponta_t(t): noite_(t); t.cor(RX_, (np.sin(2 * np.pi * t.u) * np.sign(1) > .10) & (t.v > .25)); return t.img
def scab_t(t): a, Y, z = P_(A, t); b = abs(a); y = Y - 84; noite_(t); s = (np.hypot(b / 13.5, (y - 3) / 12.5) < 1) & (np.hypot(b / 15.5, (y + 3) / 12.8) > 1) & (y > 2) & (z > -46); t.cor(BRA, s); return t.img
CRF, OUF = creme_a, ouro2_; GZ = lambda o, c, r: u1(o, guizo_v(c, r), 1.)
FO = {'mascara': u1('cabeca', CRF, 1.6), 'maspa': u1('cabeca', CRF, 1.3), 'guizo': GZ('cabeca', (42, 124, -24), 3.8), 'gema': u1('cabeca', gema_v, 1.5), 'nuca': u1('cabeca', ameixa_, .9), 'golaa': u1('tronco', CRF, 1.1), 'golab': u1('tronco', CRF, 1.1), 'golac': u1('tronco', CRF, .8), 'peito': u1('tronco', CRF, 1.1), 'gemab': u1('tronco', gema_v, 1.4), 'broche': u1('tronco', OUF, 1.2), 'gemac': u1('tronco', gema_v, 1.4), 'brocheb': u1('tronco', OUF, .7), 'costas': u1('tronco', CRF, .7), 'cintura': u1('quadril', CRF, 1.), 'costab': u1('quadril', CRF, .7),
      'cabo': u1('mao_D', OUF, 1.), 'copo': u1('mao_D', OUF, 1.), 'gemad': GZ('mao_D', tuple(mc.cE), 6.5), 'lamina': u1('mao_D', verm_a, .9), 'mao': u1('mao_E', CRF, 1.), 'maod': u1('mao_E', CRF, .8), 'punho': u1('mao_D', CRF, 1.), **{f'dedo{i}': u1('mao_D', CRF, .8) for i in range(4)}, **{f'guarda{i}': u1('mao_D', OUF, .9) for i in range(3)},
      'coxa': (('coxa', 'canela'), (.90,), faixas(AM2, (-.2, .30), (.56, .78)), 1.1), 'canela': (('canela', 'pe'), (.97,), faixas(AM2, (.12, .22), (.62, .80)), 1.1), 'pe': u1('pe', faixas(AM2, (.10, .24)), 1.1), 'joelho': u1('canela', CRF, 1.1), 'gemae': u1('canela', gema_v, 1.2), 'coxap': u1('coxa', CRF, 1.), 'tornoz': u1('canela', CRF, 1.),
      'pescoco': (('stro', 'scab'), (.35,), noite_, .6), 'gorjal': u1('scab', noite_v(), .8), 'chifre': (('chif', 'chig'), (.45,), chifre_t, .9), 'capa': u1('stro', capa_t, .7), 'ombra': u1('sbra', noite_v(.35), .8), 'ouraa': u1('sbra', OUF, .9), 'ourab': u1('sbra', OUF, .9), 'ponta0': u1('capx', ponta_t, .7), 'ponta1': u1('capy', ponta_t, .7), 'ponta2': u1('capz', ponta_t, .7),
      'antes': u1('sante', noite_v(), .7), 'spulso': u1('smao', OUF, 1.), 'palma': u1('smao', noite_v(), .8), **{'sdedo' + k: (('sd' + k, 'sf' + k), (.52,), noite_v(.55), .8) for k in DK}, **{'garra' + k: u1('sf' + k, CRF, .9) for k in DK}, 'borlaf0': u1('borla', verm_a, .7), 'borlaf1': u1('borla', verm_a, .7), 'borla0': GZ('borla', (200, 232, -140), 7), 'borla1': GZ('borla', (216, 218, -146), 7),
      'fundoc': u1('saic', noite_, .6), 'espinha': u1('stro', CRF, .9), 'espinhb': u1('stro', CRF, .9), 'espinhc': u1('sombra', CRF, .9), 'brochec': u1('stro', OUF, 1.), 'laco': u1('l0', verm_a, 1.), 'lacob': u1('k0', verm_a, .9)}
for l, e in (('E', 1), ('D', -1)):
    FO.update({'braco' + l: (('braco_' + l, 'antebraco_' + l), (.48,), faixas(AM2, (.14, .34), (.58, .74)), 1.1), 'cotov' + l: u1('antebraco_' + l, CRF, 1.), 'pulso' + l: u1('mao_' + l, OUF, 1.), 'painel' + l: u1('pain_' + l, painel_v(e), 1.3), 'bola' + l: GZ('pain_' + l, (e * 50.5, 418, -30), 6.4), 'fundo' + l: u1('saia_' + l, noite_, .6)})
    for i, o in enumerate(('saia', 'saib', 'pain')): R = ((112, 410, -62), (146, 360, -86), (24, 366, -44))[i]; r = (6.2, 6.2, 4)[i]; FO[f'saia{i}{l}'] = u1(f'{o}_{l}', CRF, .9); FO[f'saig{i}{l}'] = GZ(f'{o}_{l}', (e * (R[0] + 1), R[1] + r - 1, R[2]), r)
PL = A.monta(m, mc.TRI, lambda *q: 'scab' if q[0] == 'scab' else 'tronco', dict(corpo=(torso_t, 1.2), scab=(scab_t, 1.8)), FO); s_ = suave_
pesap(m, A, PL, 'corpo', ('tronco', 'quadril', 'cabeca'), lambda a, Y, z: (lambda c, h: [h, c])(s_((156 - Y) / 12), s_((Y - 208) / 18)))
A.bandas['capa'] = (np.zeros((2, 3)), np.array([0, 1.]), np.array([0, 1.]), None)
nm = [o[0] for o in m.ossos]; b0 = len(m.pecas) - len(A.F)
for i, F in enumerate(A.F):
    if F[0] != 'capa': continue
    q = m.pecas[b0 + i]; a = q['carta'][..., 0] / K; b = abs(a); lado = a >= 0; w1, w2 = s_((b - 28) / 50), s_((b - 96) / 40); yy = 470 - q['carta'][..., 1] / K; w0 = s_((yy - 190) / 90); J = lambda o: np.where(lado, nm.index(o + '_E'), nm.index(o + '_D')); W = np.stack([(1 - w1) * (1 - w0), (1 - w1) * w0, w1 * (1 - w2), w2], -1); I = np.stack([np.full(b.shape, nm.index('stro')), np.full(b.shape, nm.index('sombra')), J('sbra'), J('sante')], -1); o = np.argsort(-W, -1)[..., :3]; w = np.take_along_axis(W, o, -1); q['J'] = np.take_along_axis(I, o, -1); q['W'] = (w / w.sum(-1, keepdims=True)).round(3)
veste(m, A, {'laco': LV_, 'lacob': KV_})
SMB = ('sombra', 'stro', 'scab', 'chif', 'chig', 'sbra', 'sante', 'smao', 'capx', 'capy', 'capz', 'borla', 'sd', 'sf', *(f'{x}{i}' for x in 'lk' for i in range(20))); LV = (*SMB, 'pain', 'saia', 'saib', 'saic', 'braco', 'antebraco', 'mao')
def perto(L, *c): return int(np.linalg.norm(np.array(L) - V(*p(*c)), axis=1).argmin())
n0 = perto(LP, 0, 208, 20); n1 = (n0 + 10) % 20; k0 = perto(KP, 0, 208, -96); k1 = (k0 + 8) % 16
LEM = [('tronco', 'stro', float(s_((8 - q[2] / K) / 130))) for q in LP]; LEK = [('stro', 'sbra_E' if q[0] > 0 else 'sbra_D', float(s_((abs(q[0]) / K - 30) / 90))) for q in KP]
M = Regente(m, eco={'stro': ('tronco', 1.1), 'scab': ('cabeca', .6), **{f'{a}_{l}': (f'{b}_{l}', g) for a, b, g in (('sbra', 'braco', .62), ('sante', 'antebraco', .45), ('smao', 'mao', .7)) for l in 'ED'}}, atraso=.25, sem_peso=SMB, est=.15,
            cordas=dict(laco=dict(ossos=LO, P=LP, fecha=True, prende={n0: ('tronco', LP[n0]), n1: ('tronco', LP[n1])}, lembra=LEM, hz=2.3, freio=.36), lacob=dict(ossos=KO, P=KP, fecha=True, prende={k0: ('stro', KP[k0]), k1: ('stro', KP[k1])}, lembra=LEK, hz=2.6, freio=.4)),
            molas={'pain': (1.7, .28, 18), 'saia': (1.5, .26, 20), 'saib': (1.4, .26, 20), 'saic': (1.5, .28, 14), 'chif': (1.8, .30, 8), 'chig': (1.4, .22, 16), 'capx': (1.4, .26, 16), 'capy': (1.5, .26, 16), 'capz': (1.6, .28, 14), 'borla': (2., .2, 26)}, leve=LV); no = M.no; L = M.L
TO = lambda x=0, y=0, z=0: {'tronco': (x, y, z)}
def BR(E=(0, 0, 0), D=(0, 0, 0), cE=0, cD=0, mE=(0, 0, 0), mD=(0, 0, 0)):
    """(gira x, frente, ergue) de cada braco; c = cotovelo para a frente; m = mao. O D segura a espada."""
    return {'braco_E': (E[0], -E[1], E[2]), 'braco_D': (D[0], D[1], -D[2]), 'antebraco_E': (0, -cE, 0), 'antebraco_D': (0, cD, 0), 'mao_E': (mE[0], -mE[1], mE[2]), 'mao_D': (mD[0], mD[1], -mD[2])}
def SD_(f=0, abre=0): return {f'{o}{k}_{l}': (f * g, 0, (1 if l == 'E' else -1) * abre * h) for o, g in (('sd', 1.), ('sf', .8)) for k, h in zip(DK, (.4, -.2, -.6, 1.)) for l in 'ED'}      # dedos da sombra: f > 0 fecha as garras
def SM(E=(0, 0, 0), D=None): D = E if D is None else D; return {'sbra_E': (E[0], -E[1], E[2]), 'sbra_D': (D[0], D[1], -D[2])}
SB = lambda x=0, y=0, z=0, g=(0, 0, 0): {'@~sombra': (x * K, y * K, z * K, 0, 1), 'sombra': g}
def PF(x=-.07, y=.60, z=.12, g=16, abre=58): return {'@E': (x, y, z, g, 1), '@abre_E': (abre, 0, 0, 0, 1)}
EQ = lambda w=-1.: {'@eq': (w, 0, 0, 0, 1)}
def SAI(a=0, b=0, c=0): return {'saia_E': (0, 0, a), 'saia_D': (0, 0, -a), 'saib_E': (0, 0, a * .8), 'saib_D': (0, 0, -a * .8), 'pain_E': (b, 0, a * .6), 'pain_D': (b, 0, -a * .6), 'saic': (c, 0, 0)}
BZ = M.soma({**PF(), **EQ()}, CB(-2, 0, 3))
esp = lambda t: M.soma({**no, **PO(0, .006 * L * S(t, 2), 0), **CB(1.2 * S(t, 2, -.1), 3 * S(t, 1, .1), 1.6 * S(t, 1, .2))}, BZ, TO(1.2 * S(t, 2, -.06), 2.5 * S(t, 1), 1.4 * S(t, 1, .1)), BR((0, 4 * S(t, 1, .12), 3 * S(t, 2, -.08)), (0, 2 * S(t, 1, .1), 2.4 * S(t, 2, -.08)), 4 * S(t, 2, -.14), 0, (0, 0, 6 * S(t, 2, -.2)), (2 * S(t, 1, .2), 0, 0)), SB(2 * S(t, 1, -.2), 3 * S(t, 2, -.2), 0, (0, 0, 1.2 * S(t, 1, -.2))), SM((0, 0, 3 * S(t, 2, -.25))), SD_(6 * S(t, 2, -.3), 2 * S(t, 1, -.3)), SAI(2 * S(t, 2, -.2), 1.5 * S(t, 2, -.2))); Z = esp(0)
C_, AP = .74, .62
def andar(t):
    b = np.sin(2 * np.pi * (t - AP / 2)); c = M.corpo(t, .026 * L, .026 * L, 2., 6, AP); return M.soma({**no, **M.passo(t, C_, .22, AP, 0, 14, 18, 0.), **c}, PO(0, -.040 * L), TO(3 + S(t, 2, .1), -9 * b, 1.6 * np.cos(2 * np.pi * (t - AP / 2))), CB(-3 + 1.2 * S(t, 2, .2), 6 * b, 0), BR((0, 10 - 16 * b, -6), (0, 6 + 7 * b, 0), 8, 0, (0, 0, 6 * S(t, 2, -.15)), (4, 0, 0)), SB(0, 0, -4, (5, 0, 0)), SM((0, 0, 4 * S(t, 2, -.2))), SD_(5 * S(t, 2, -.25)), SAI(4 + 4 * S(t, 2, -.1), 6 + 4 * S(t, 2, -.12), 8))
# ataque: estocada de esgrima. O braco estica antes do pe da frente; as garras da sombra fecham logo depois
arma = M.soma({**no, **PO(.0, -.14 * L, -.08 * L), **Q(0, 16, 0), **TO(-4, 18, 0), **CB(2, -26, 0), **PE('E', .04, 0, -.16), **PE('D', .02, 0, .14)}, BR((0, -20, 30), (-20, -14, 6), 0, 10, (0, 0, 10), (-16, 26, 0)), SM((-16, -10, 16)), SD_(-22, 6), SB(0, 6, -8, (-6, 0, 0)))
este = M.soma({**arma, **PO(.0, -.14 * L, .0), **Q(0, 6, 0), **TO(6, 4, 0), **CB(-4, -8, 0), **PE('D', .02, .10, .26, -6)}, BR((0, 20, -30), (-6, 60, 0), 0, -14, (0, 0, -10), (-22, 20, 0)))
vai = M.soma({**no, **PO(.0, -.22 * L, .24 * L), **Q(2, -10, 0), **TO(10, -10, 0), **CB(-9, 18, 0), **PE('E', .04, 0, -.24), **PE('D', .02, 0, .52)}, BR((0, -28, 20), (-28, 84, 4), 0, 6, (0, 0, 14), (-22, 14, 0)), SM((20, 26, 8), (16, -10, 14)), SD_(26, -4), SB(0, 4, 24, (12, 0, 0)), SAI(12, 8, 14))
ataque = cena((0, Z), (.26, arma), (.40, este), (.52, vai, 'bate'), (.68, {**vai, **TO(12, -13, 0), **SD_(38, -6)}), (.82, M.soma({**no, **PO(0, -.07 * L, .06 * L), **TO(2, -2, 0), **CB(-3, 4, 0), **PE('D', 0, 0, .02), **PE('E', -.03, .22, .06, 12), '@abre_E': (22, 0, 0, 0, 1)}, BR((0, 0, 6), (-8, 24, 0), 0, 0, (0, 0, 0), (-6, 4, 0)), SM((4, 8, 0)), SD_(6))), (1, Z))
bate = M.soma({**no, **PO(.02 * L, -.07 * L, -.12 * L), **Q(-4, -6, -4), **TO(-13, -8, -6), **CB(-13, -12, -8), **PE('D', .04, 0, .02), **PE('E', .06, .20, -.08, 4)}, BR((0, 20, 26), (0, 20, 18), 10, 6, (0, 0, 14), (-10, 0, 0)), SB(0, 0, -10, (-9, 0, 0)), SM((-8, -8, 14)), SD_(-20, 6), SAI(8, 5))
dano = cena((0, Z), (.17, bate, 'bate'), (.40, M.soma({**no, **PO(-.01 * L, -.14 * L, -.08 * L), **TO(11, 5, 4), **CB(12, 6, 5), **PE('D', .04, 0, .02), **PE('E', .06, 0, -.26)}, BR((0, 34, -20), (-6, 14, -4), 24, 0, (0, 0, -10), (-14, 0, 0)), SB(0, -4, 0, (7, 0, 0)), SM((6, 14, -8)), SD_(22))), (.66, M.soma({**no, **PO(0, -.05 * L, -.02 * L), **CB(-2, 0, 0), **PE('D', 0, 0, 0), **PE('E', -.02, .22, -.02, 12), '@abre_E': (20, 0, 0, 0, 1)}, SD_(4))), (1, Z))
def vitoria(t):
    h = s_(S(t, 1, 0) * .5 + .5); g = 1 - h; return M.soma({**no, **PF(-.07 * h + .03 * g, .60 * h + .10 * g, .12 * h + .18 * g, 16, 58 * h), **EQ(-h), **PO(0, -.11 * L * g, 0)}, TO(-7 * h + 5 * g, -6 * S(t, 1, .1), 0), CB(-9 * h + 5 * g, 8 * S(t, 1, .15), 4 * h), BR((0, 4, 58 * h - 10 * g), (-30 * h, 10 * h, 62 * h), 10 * h, 0, (0, 0, 16 * h), (-20 * h, 0, 20 * h)), SB(0, 8 * h, 0, (-3 * h + 4 * g, 0, 3 * S(t, 1, .15))), SM((0, 0, 6 * h)), SD_(-16 * h + 10 * g, 5 * h), SAI(9 * h - 4 * g, 4 * h))
fim = M.soma({**no, **PO(0, -.54 * L, -.06 * L), **Q(3, 0, -3), **TO(22, -5, -4), **CB(26, -10, -8), **PE('D', .06, 0, .30, 0), **PE('E', .14, .02, -.36, 48)}, BR((0, 34, -30), (-52, 14, 10), 20, 6, (0, 0, -20), (-10, 0, 0)), SB(0, -4, 4, (16, 0, 0)), SM((10, 16, 6)), SD_(34, -4), {'chif_E': (12, 0, -10), 'chif_D': (12, 0, 10)}, SAI(44, 0, 58), {'pain_E': (0, 0, 46), 'pain_D': (0, 0, -46)}, {'capx_E': (30, 0, 0), 'capx_D': (30, 0, 0), 'capy_E': (34, 0, 0), 'capy_D': (34, 0, 0), 'capz_E': (40, 0, 0), 'capz_D': (40, 0, 0)})
queda = cena((0, Z), (.12, bate, 'bate'), (.30, M.soma({**no, **PO(-.01 * L, -.12 * L, -.06 * L), **TO(8, 3, 4), **CB(10, 0, 5), **PE('D', .04, 0, .02), **PE('E', .08, 0, -.22)}, BR((0, 20, -16), (-20, 10, 0), 14, 0, (0, 0, 0), (-10, 0, 0)), SB(0, -2, 0, (5, 0, 0)), SM((4, 8, 0)), SD_(14), SAI(14, 0, 20))), (.44, {**fim, **PO(0, -.34 * L, -.06 * L), **TO(10, 0, -2), **CB(6, 0, -3), **PE('D', .06, .06, .16, 0), **PE('E', .12, 0, -.28, 32)}), (.60, {**fim, **PO(0, -.57 * L, -.06 * L), **TO(27, -5, -4), **CB(32, -8, -6)}, 'cai'), (.70, {**fim, **PO(0, -.52 * L, -.06 * L), **TO(18, -5, -4), **CB(18, -10, -8)}, 'bate'), (.82, fim, 'cai'), (1, fim))
M.faz(dict(espera=4.0, andar=1.1, ataque=1.45, dano=1.15, vitoria=1.8, queda=2.4), espera=esp, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=queda); rv.fecha_boca(m)
# natural: abre os bracos, rege, a sombra amplia o gesto e os dois encerram juntos. reacao (aliado sozinho): inclina a mascara e abre espaco sob o manto
jt = M.soma({**TO(5, 0, 0), **CB(6, 0, 0)}, BR((0, 34, -8), (-10, 34, 0), 26, 10, (0, 0, -8), (-10, 8, 0)), SM((4, 10, -4)), SD_(18)); ab = M.soma({**TO(-6, 0, 0), **CB(-8, 0, 0)}, BR((0, -24, 40), (-34, -10, 40), 0, 0, (0, 0, 14), (-20, 0, 12)), SM((-4, -8, 14)), SD_(-18, 6), SAI(8, 4))
M.gesto('natural', 120, (12, M.soma({**PO(0, -.03 * L, 0)}, jt)), (24, M.soma({**PO(0, -.04 * L, 0), **CB(3, 0, 0)}, jt)), (42, ab), (54, M.soma(ab, TO(0, 12, 3), CB(0, 14, 4), BR((0, 20, -34), (0, -6, 12), 14))), (67, M.soma(ab, TO(0, -12, -3), CB(0, -14, -4), BR((0, -6, 12), (0, 30, -26), 0, 10))), (73, M.soma(ab, TO(0, -12, -3), CB(0, -15, -4), BR((0, -6, 12), (0, 30, -28), 0, 10))), (90, M.soma({**PO(0, -.04 * L, 0), **TO(8, 0, 0), **CB(10, 0, 0)}, BR((0, 40, -14), (-6, 30, -2), 30, 8, (0, 0, -10), (-8, 6, 0)), SM((4, 12, -4)), SD_(28), SAI(-3)), 'bate'), (100, M.soma({**TO(5, 0, 0), **CB(7, 0, 0)}, BR((0, 34, -10), (-5, 24, -2), 26, 6), SM((3, 10, -3)), SD_(24))))
co = M.soma({**Q(0, 8, 0), **TO(3, 12, 6), **CB(8, 14, 16)}, BR((0, -30, 34), (0, 4, -2), 0, 0, (0, 0, 18)), SM((-8, -14, 26), (0, 0, 0)), SD_(-10, 6), SAI(6, 2))
M.gesto('reacao', 60, (4, {**CB(-2, 18, 4)}, 'bate'), (15, co), (27, {**co, **CB(9, 16, 19)}), (40, {**co, **CB(4, 12, 14)}), (51, M.soma({**TO(1, 4, 1), **CB(2, 5, 4)}, BR((0, -4, 6)), SM((-1, -2, 4), (0, 0, 0)))))
BC_ = ((255, 255, 255), (252, 250, 255), (236, 230, 246)); CX = caras_p(0., 1.25, .5, -.3)
for n, c in CX.items(): c.update(boca=0, pupila=.01, baixo={'assustado': 0, 'bravo': .25, 'desconfiado': .35, 'triste': .3}.get(n, .72), abre={'assustado': 1.9, 'bravo': 1.4, 'animado': 1.6, 'desconfiado': .8}.get(n, 1.25))
CX['dormindo'].update(abre=.25, baixo=.2); CX['piscadinha'].update(pisca=.8); CX['ferido'].update(abre=.5, baixo=.2, bravo=-.4)
rv.separa_forro(m); rv.margem(m); pinta, MED, OC_, NO_ = olho_n(m, A, PL, 'duplarcano', 'scab', 11, 80, 7.4, 5.8, -8, foco=(0, 0), pup=(.02, .02), volta='32192f', cor='ffffff', iris=BC_, solta=(.6, .5, 1), osso='scab')
if __name__ == '__main__': r = grava(m, __file__, pinta, MED, CX, folga=2); print('laco: estica no pior caso %.1f%% / %.1f%%' % (100 * M.falta['l0'], 100 * M.falta['k0'])); sys.exit(r)
