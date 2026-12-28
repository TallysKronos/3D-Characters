"""1053 Lobo-Pastor (nome descritivo), adulto: lobo preto debaixo de uma montanha de la, mascara de carneiro na testa, cajado de foice na mao direita, manto de lona na esquerda com corrente de losangos e guizo. Numero provisorio.
O volume mora em lobopastor_corpo.py. A boca da arte e so um traco com presas: nao abre."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from batuque_vivo import *
from astro_vivo import traco
import lobopastor_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('LoboPastor', (2048, 2048), 32000, min_tri=300)
JE, JD = (mc.OE, mc.CE, mc.ME), (mc.OD, mc.CD, mc.MD)
for n_, pai, c in (('quadril', None, (0, 292, -10)), ('tronco', 'quadril', (0, 262, -14)), ('cabeca', 'tronco', (0, 196, 40)), ('la', 'tronco', (0, 212, -30)), ('la2', 'la', (-6, 110, -60)), ('rabo', 'quadril', (0, 262, -80)), ('asa', 'tronco', (84, 196, 0)), ('asa2', 'asa', (122, 146, -60)), ('c1', 'asa2', tuple(mc.TP)), ('c2', 'c1', (188, 193, -176)), ('c3', 'c2', (188, 250, -176)), ('c4', 'c3', (188, 308, -176))): m.osso(n_, pai, p(*c))
junta_b(m, A, 'tronco', JE, JD); m.osso('borla', 'mao_D', p(mc.XS, 246, mc.ZS + 12)); m.osso('orelha', 'cabeca', p(32, 148, 88), True); m.osso('aba', 'quadril', p(64, 262, -38), True); m.osso('pend', 'tronco', p(0, 249, 104))
for n_, pai, c in (('coxa', 'quadril', (40, 296, -4)), ('canela', 'coxa', (70, 352, 6)), ('pe', 'canela', (86, 442, -12))): m.osso(n_, pai, p(*c), True)
PR, PRE, PRL, LA, LAE, LAF, VM_, VMS, OU, OUE, OUL = map(c1, ('41343f', '2a2029', '5d4b59', 'fbeadb', 'dcb9a0', 'a9826c', 'e2202c', '9a1524', 'f5b81a', 'bd7a0c', 'ffe273'))
la_ = lambda t: (t.cor(LA), t.cor(LAE, (t.n[..., 1] < -.38) | (t.n @ uni(V(.75, -.1, -.3)) > .90)), t.img)[-1]
def escama_(t): x = np.cos(2 * np.pi * t.u); t.cor(LA); t.cor(LAE, (t.n[..., 1] < -.18) | (t.v < .16) | (t.n[..., 0] * np.sign(t.x) > .86)); return t.img
ouro_ = lambda t: (t.cor(OU), t.cor(OUE, t.n[..., 1] < -.25), t.cor(OUL, t.n @ uni(V(-.35, .75, .55)) > .93), t.img)[-1]
rubro_ = liso(VM_, VMS, -.20); preto_ = lambda t: (t.cor(PR), t.cor(PRE, (t.n[..., 1] < -.25) | (t.n[..., 2] < -.75)), t.img)[-1]
garra_c = liso(LA, LAE, -.25)
def linha(t, x, y, L, w, cor, onde=True):
    d = np.full(x.shape, 9e9)
    for (x0, y0), (x1, y1) in zip(L, L[1:]): dx, dy = x1 - x0, y1 - y0; k = np.clip(((x - x0) * dx + (y - y0) * dy) / (dx * dx + dy * dy), 0, 1); d = np.minimum(d, np.hypot(x - x0 - k * dx, y - y0 - k * dy))
    t.cor(cor, onde & (d < w))
ESP_ = [(-.62, .34), (-.46, -.44), (.40, -.50), (.52, .22), (-.12, .36), (-.14, -.10), (.18, -.14), (.20, .04)]
def gomo_(i, r):
    def f(t):
        la_(t); t.cor(LAE, t.v < .42); t.cor(LAF, t.v < .36); x, y, _ = no_plano(A, f'gomo{i}', t)
        if i in ESPIRAL: linha(t, x * (1 if i % 2 else -1), y, [(a * r, b * r) for a, b in ESP_], 1.9, LAF, t.v > .50)
        return t.img
    return f
ESPIRAL = {1, 2, 4, 5, 7, 8, 9, 11, 13, 14, 15, 16, 17, 19, 21, 23, 25}
def losa(x, y, w, h): return abs(x) / w + abs(y) / h
def tira_(n, w=.60, fora=None, k0=0., meio=.5):
    """Faixa clara com losangos vermelhos vazados ao longo do comprido; fora(t) = lado de fora, o avesso e vermelho."""
    def f(t):
        d = losa((t.v * n + k0) % 1 - .5, t.u - meio, .40, w / 2); t.cor(LA); t.cor(LAE, t.n[..., 1] < -.55); t.cor(VM_, (d < 1) & (d > .56) & (t.v > .04) & (t.v < .90))
        if fora is not None: t.cor(VMS, ~fora(t))
        return t.img
    return f
def lona_(t): t.cor(VM_); t.cor(VMS, (t.v < .16) | (t.u < .30) | (t.n[..., 1] < -.5)); return t.img
def leque_(tag, w, h):
    def f(t): x, y, _ = no_plano(A, tag, t); x = np.where(t.x < 0, -x, x) if tag == 'pendl' else x; t.cor(VM_); t.cor(VMS, x > w * .30 + (y + h) * .06); t.cor(LA, (abs(x) < (y + h) * .20)); t.cor(LAE, (abs(x) < (y + h) * .20) & (x > (y + h) * .08)); return t.img
    return f
def guizo_(t): a, Y, z = P_(A, t); ouro_(t); x = a - mc.CX; q = abs(z - mc.CZ) > 8; t.cor(OUE, Y > 354); t.cor(PRE, q & (np.hypot(x, Y - 350) < 4.6) | q & (abs(x) < 1.8) & (Y > 350) & (Y < 363)); return t.img
def mascara_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(LA); t.cor(LAE, (t.n[..., 1] < -.30) | (b > 47) | (t.v > .95)); d = losa(a, Y - 143, 12, 13); f = (z > 60) & (t.n[..., 2] > 0); t.cor(VM_, f & (d < 1) & (d > .52)); x = b - 19; t.cor(PRE, f & (abs(Y - 161 - 3.6 * (1 - (x / 9.) ** 2)) < 1.5 * np.clip(1.25 - abs(x) / 9., 0, 1)) & (abs(x) < 10)); return t.img
def cabeca_(t):
    a, Y, z = P_(A, t); b = abs(a); preto_(t); t.cor(LA, (z > 84) & (Y > 207 + (z - 95) * .165 - b * .02) & (t.n[..., 1] < .30) & (z < 160)); t.cor(LAE, (z > 84) & (Y > 209 + (z - 95) * .165) & (t.n[..., 1] < -.55) & (z < 160))
    t.cor(PT_, (z > 158) & (Y < 222)); t.cor(PRL, (z > 163) & (t.n[..., 1] > .75)); t.cor(PT_, (z > 96) & (abs(Y - 216 - (z - 100) * .10) < .9) & (z < 163))
    for z0 in (142, 122): t.cor(BCO, (abs(z - z0) < 3.4 * np.clip((226.5 - Y) / 7.5, 0, 1)) & (Y > 217) & (Y < 226) & (b > 5))
    t.cor(VM_, (z > 60) & poli(b, Y, [(30, 196), (41, 191), (38, 197), (47, 195), (36, 206), (39, 200), (28, 203)])); return t.img
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); preto_(t); f = t.n[..., 2] > -.1
    for c, y, w, h, q in ((70, 340, 15, 30, .52), (89, 428, 8.5, 17, .5)): d = losa(b - c + (Y - y) * -.10, Y - y, w, h); t.cor(LA, f & (d < 1)); t.cor(VM_, f & (d < q))
    t.cor(LAE, (Y < 300) & (b < 74) & (Y < 240)); return t.img
def orelha_(t): t.cor(PR); t.cor(PRE, t.n[..., 2] < -.3); x = np.sin(2 * np.pi * t.u); t.cor(VM_, (t.n[..., 2] > .62) & (t.v > .10) & (t.v < .74)); return t.img
def cabo_(t): a, Y, z = P_(A, t); ouro_(t); t.cor(OUE, (t.n @ uni(V(.8, 0, -.4)) > .62)); [t.cor(OUE, abs(Y - y) < 1.3) for y in (89, 352, 414, 460)]; return t.img
def foice_(t): ouro_(t); t.cor(LA, (t.v > .52) & (t.n @ uni(V(-.2, -.9, .2)) > .15)); t.cor(LAE, (t.v > .52) & (t.n[..., 1] < -.75)); return t.img
def franjav(t): t.cor(VM_); t.cor(VMS, (abs((t.u * 5) % 1 - .5) > .40) & (t.v > .2) | (t.v < .08) | (t.n[..., 1] < -.7)); return t.img
def braco_(t): preto_(t); return t.img
FO = {**{f'gomo{i}': u1('la2' if q[1] > 40 else 'la', gomo_(i, q[2]), 1.1) for i, q in enumerate(mc.GOMOS)}, 'bochecha': u1('cabeca', preto_, .9), 'mascara': u1('cabeca', mascara_, 1.8), 'aba': u1('cabeca', la_, 1.), 'chifre': u1('cabeca', ouro_, 1.), 'orelha': u1('orelha', orelha_, 1.1), 'saia': u1('quadril', escama_, .9), 'juba': u1('tronco', escama_, .9), 'rabo': (('quadril', 'rabo'), (.18,), tira_(2.6, .30, lambda t: t.u < .497, .1, .25), 1.2), 'abal': (('quadril', 'aba'), (.18,), tira_(3., .30, lambda t: t.u < .497, 0., .25), 1.2),
      'faixa': (('asa', 'asa2'), (.45,), tira_(4., .74), 1.4), 'lona': u1('asa', lona_, 1.1), 'vareta': u1('asa', ouro_, .8), 'bola': u1('asa', ouro_, .8), 'laco': u1('asa2', la_, .9), 'fio': u1('c1', ouro_, .7), **{f'elo{i}': u1(f'c{i + 1}', ouro_, .8) for i in range(3)}, 'eloc': u1('c4', ouro_, .8), **{f'los{i}': u1(f'c{i + 1}', leque_(f'los{i}', 18, 26), 1.3) for i in range(3)}, 'guizo': u1('c4', guizo_, 1.2), 'aro': u1('c4', ouro_, .8), 'colar': u1('tronco', ouro_, .8), 'contac': u1('tronco', ouro_, .8), 'pend0': u1('pend', leque_('pend0', 21, 27), 1.3), 'pendl': u1('pend', leque_('pendl', 17, 23), 1.2),
      'cabo': u1('mao_D', cabo_, .9), 'foice': u1('mao_D', foice_, 1.1), 'enrola': u1('mao_D', rubro_, .8), 'noc': u1('mao_D', rubro_, .9), 'cordel': u1('borla', rubro_, .7), 'contav': u1('borla', rubro_, .7), 'franja': u1('borla', franjav, .9), 'bracoD': (('tronco', 'braco_D', 'antebraco_D'), (.10, .50), braco_, .9), 'bracoE': (('tronco', 'braco_E', 'antebraco_E'), (.12, .56), braco_, .9), 'maoD': u1('mao_D', preto_, .9), 'maoE': u1('mao_E', preto_, .9), 'dedo': u1('mao_E', preto_, .8), 'garram': u1('mao_E', garra_c, .8), 'garra': u1('pe', garra_c, .9)}
for i, (tag, G, par_, f_) in enumerate(A.F):                              # garras da mao do cajado, e a lona presa na ponta
    if tag == 'garram' and G[..., 0].mean() < 0: A.F[i] = ('garramD', G, par_, f_)
FO['garramD'] = u1('mao_D', garra_c, .8)
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cabeca': return 'cabeca'
    return 'pe' if nome == 'pe' else ('quadril' if a < 24 else 'coxa' if Y < 352 else 'canela' if Y < 440 else 'pe') if nome == 'coxa' else 'tronco' if Y < 262 else 'quadril'
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cabeca_, 2.2), corpo=(corpo_, 1.)), FO)
# lona, varetas e bolas dobram com a ponta da asa
nm = [o[0] for o in m.ossos]
for q in m.pecas:
    if q.get('osso') == 'asa' and 'carta' in q: z = q['carta'][..., 2] / K; w = suave_((-32 - z) / 58); q['J'] = np.stack([np.full(z.shape, nm.index('asa')), np.full(z.shape, nm.index('asa2')), np.zeros(z.shape, int)], -1); q['W'] = np.stack([1 - w, w, w * 0], -1).round(3)
T = Torto(m, A, JE, JD); LAN = lambda x=0, z=0: {'la': (x, 0, z), 'la2': (x * 1.3, 0, z * 1.3)}; ASA = lambda x=0, y=0, z=0: {'asa': (x, y, z), 'asa2': (x * 1.2, y * 1.4, z * 1.4)}; COR = lambda x=0, z=0: {'c1': (x, 0, z), 'c2': (x * .7, 0, z * .7), 'c3': (x * .6, 0, z * .6), 'c4': (x * .5, 0, z * .5)}; SAI = lambda x=0, z=0: {'rabo': (-x, 0, 0), **lados('aba', (-x * .6, 0, z))}; BOR = lambda x=0, z=0: {'borla': (x, 0, z), 'pend': (x * .6, 0, z * .4)}
def golpe(Z, pn):                                                          # ergue o cajado para tras e ceifa em arco; la, manto e corrente chegam atrasados
    arma = {**Z, **T.r(((.80, .10, .25), (.50, .60, .40)), ((.62, .50, -.52), (.40, .90, -.10))), **pes((.04, 0, .06, 0), (.08, 0, -.16, 0)), 'baixa': .16, 'leva': -.10, 'quadril': (0, -12, 0), 'tronco': (-6, -18, 0), 'cabeca': (6, 26, 0), **LAN(-4, -3), **ASA(-4, -10, 4), **COR(6, -5), **SAI(6, 4), **BOR(14, -8)}
    bate = {**Z, **T.r(((.75, .20, -.50), (.70, .40, -.50)), ((.42, -.06, .90), (-.10, -.10, .99))), **pes((.05, 0, .34, 0), (.08, 0, -.22, 12)), 'baixa': .22, 'leva': .18, 'quadril': (4, 12, 0), 'tronco': (13, 22, 0), 'cabeca': (-8, -28, 0), **LAN(6, 4), **ASA(5, 14, 5), **COR(-9, 6), **SAI(-10, 5), **BOR(-20, 10)}
    return cena((0, Z), (.26, arma), (.36, {**arma, 'baixa': .20, 'tronco': (-7, -21, 0), **COR(4, -4)}), (.57, bate), (.64, {**bate, 'tronco': (15, 24, 0), **LAN(-3, -2), **COR(8, -5), **SAI(6, 3)}, 'bate'), (.74, {**bate, 'baixa': .18, **LAN(1.5, 1), **ASA(0, 6, 2), **COR(-8, 5), **SAI(-3), **BOR(10, -5)}), (.87, {**Z, **T.r(None, ((.70, .22, .48), (.42, .66, .62))), 'baixa': .07, **pes((.02, .05, .10, 0), (.02, 0, -.05, 0)), **LAN(-1, 0), **COR(4, -2), **BOR(-4, 2)}), (1, Z))
def festa(f, h, g): return {**T.r(((.72, .50 + .4 * h, .30), (.40, .90, .25)), ((.70, .20 + .4 * h, .45), (.25, .86, .40))), **LAN(-5 * h + 4 * g, 3 * S(f, 2) * h), **ASA(-6 * h, 8 * h, 14 * h), **COR(-12 * h + 14 * g, 8 * S(f, 2)), **SAI(8 * h, 8 * h), **BOR(-14 * h + 12 * g), **lados('orelha', (-8 * h, 0, 0))}
T.anima(golpe, {**{'la': (.8, 0, .8), 'la2': (1.2, 0, 1.1)}, 'asa': (1., 2.4, 1.8), 'asa2': (1.2, 3.2, 2.6), 'c1': (4, 0, 3), 'c2': (4, 0, 3), 'c3': (4, 0, 3), 'c4': (3, 0, 2), 'rabo': (4, 0, 2), 'aba': (3, 0, 2), 'borla': (5, 0, 4), 'pend': (3, 0, 1.5), 'orelha': (2.5, 0, 1.5)}, dict(espera=3.0, andar=1.20, ataque=1.7, vitoria=1.8), (((.80, .35, -.30), (.50, .80, -.10)), ((.80, .10, .20), (.40, .80, .45))), (((.70, -.66, .30), (.60, -.60, .50)), ((.66, -.55, .50), (.20, -.10, .95))), festa, 22, .15)
# natural: bate o cajado no chao, o guizo responde e ele confere o rebanho de um lado e do outro. reacao: inclina a mascara, como quem se finge de ovelha
B_ = lambda y: {**T.r(None, ((.70, .05 + y, .60), (.42, .62 + y, .66)))}
gesto_b(m, 'natural', 130, (14, {**B_(.30), 'baixa': -.01, 'cabeca': (-4, 0, 0), 'tronco': (-3, 0, 0), **BOR(-6)}), (22, {**B_(-.06), 'baixa': .05, 'tronco': (3, 0, 0), 'cabeca': (3, 0, 0), **LAN(3), **COR(12, 6), **BOR(14)}, 'bate'), (31, {**B_(.0), 'baixa': .02, **LAN(-1.5), **COR(-9, -5), **BOR(-8)}), (46, {'cabeca': (2, 26, 5), 'tronco': (1, 8, 0), 'baixa': .02, **COR(6, 3), **ASA(0, 5, 3), **lados('orelha', (-6, 0, 0))}), (62, {'cabeca': (3, 24, 3), 'tronco': (1, 9, 0), 'baixa': .03, **COR(-3, -2)}), (84, {'cabeca': (2, -26, -5), 'tronco': (1, -9, 0), 'baixa': .02, **COR(5, 4), **ASA(0, -5, 0), **lados('orelha', (-6, 0, 0))}), (100, {'cabeca': (4, -23, -3), 'tronco': (1, -8, 0), 'baixa': .03, **COR(-4, -2)}), (118, {'cabeca': (-2, -4, 0), **LAN(-.6), **COR(2, 1)}))
of = {**T.r(((.55, -.45, .70), (-.30, .45, .84)), None), 'baixa': .10, 'leva': .03, 'quadril': (3, 0, 0), 'tronco': (10, 6, 0), 'cabeca': (14, 4, 13), **LAN(3, 2), **ASA(0, -6, -4), **COR(-8, 4), **lados('orelha', (16, 0, 6))}
gesto_b(m, 'reacao', 84, (9, {'baixa': -.01, 'tronco': (-4, 0, 0), 'cabeca': (-7, 0, 0), **lados('orelha', (-10, 0, 0))}), (26, of), (40, {**of, 'cabeca': (11, 5, 17), **COR(5, -3)}), (52, {**of, 'cabeca': (15, 3, 11), **COR(-4, 2)}), (62, {**of, 'baixa': .08, 'cabeca': (10, 4, 13)}), (75, {'baixa': .02, 'tronco': (-1, 0, 0), 'cabeca': (-3, 0, 0), **LAN(-1), **COR(4, 0)}))
for n_, t_, Q in m.anims:                                                 # caido, a aba de tras do casaco sobe para nao empurrar o corpo do chao
    if n_ == 'queda':
        from corpos import quat, qmul
        for f, P in zip(np.linspace(0, 1, len(Q)), Q): v = P.get('rabo', (0, 0, 0)); P['rabo'] = qmul(tuple(v) if len(v) == 4 else quat(v), quat((34 * suave_((f - .10) / .28), 0, 0)))
CA = caras_p(.8, 1.9, .55, -.3); CA['dormindo'].update(abre=0., arco=.3, baixo=0, brabo=0) if 'brabo' in CA['dormindo'] else CA['dormindo'].update(abre=0., arco=.3, baixo=0); CA['piscadinha'].update(pisca=1., arco=.6)
rv.separa_forro(m); rv.margem(m); pinta, MED, OC, NO = olho_n(m, A, PL, 'lobopastor', 'cabeca', 21, 188, 13, 6.4, 22, foco=(.12, .02), pup=(.13, .62), volta='30252f', brilho=(.16, .40, .12, .22), solta=(.9, .5, 1), iris=((255, 224, 60), (252, 200, 24), (238, 156, 14)))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CA, folga=2))
