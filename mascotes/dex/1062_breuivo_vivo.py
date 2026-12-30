"""1062 Breuivo (numero provisorio), Young: lobo roxo de chamas ciano, parceiro da forma Mid (Vinculo Selvagem, commit 79a23e3). A espera e em quatro apoios, como na prancha Bote-3D, e todos os clipes partem dela.
Clipes a mais: correr (galope em laco), uniao (salta para o peito do personagem; contato no ultimo quadro) e soltar (sai do personagem e pousa). O volume mora em breuivo_corpo.py. Boca so de traco."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from moldura_vivo import *
import breuivo_corpo as mc
from corpos import quat, qmul
from luz import instala_chapada
from fantasma import fantasma
from quatro import maos, clipe, trilha
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Breuivo', (2048, 2048), 34000, min_tri=200)
JE, JD = (mc.OE, mc.CE, mc.ME), (mc.OD, mc.CD, mc.MD)
for n_, pai, c in (('quadril', None, (0, 284, 7)), ('tronco', 'quadril', (0, 240, 6)), ('cabeca', 'tronco', (0, 128, 12)), ('juba1', 'cabeca', (0, 70, -10)), ('no', 'tronco', (0, 142, 30)), ('manto', 'tronco', (0, 112, -18)), ('chamaE', 'tronco', (50, 116, -30)), ('chamaD', 'tronco', (-48, 116, -30)), ('r1', 'quadril', mc.CA_[0]), ('r2', 'r1', mc.CA_[3]), ('r3', 'r2', mc.CA_[8])): m.osso(n_, pai, p(*c))
junta_b(m, A, 'tronco', JE, JD)
for s_, q in (('_E', 1), ('_D', -1)): m.osso('dedos' + s_, 'mao' + s_, p(q * 104, 360, 16)); m.osso('fita' + s_, 'antebraco' + s_, p(q * 108, 333, 14))
for n_, pai, c in (('orelha', 'cabeca', (17, 68, 24)), ('ombral', 'tronco', (36, 128, -4)), ('coxa', 'quadril', (35, 272, 6)), ('canela', 'coxa', (46, 390, 8)), ('pe', 'canela', (54, 474, -24))): m.osso(n_, pai, p(*c), True)
# Pintura de manga: uma cor e uma sombra dura por material; a sombra da pose vem de luz.instala_chapada. O ciano nao recebe sombra: e fantasma (fantasma.py).
RX, RXS, RXL, CR_, CRS, CI, CIL, VM_, VMS, PRE, UN_, UNS = (V(*[int(h[i:i + 2], 16) for i in (0, 2, 4)]) for h in ('74498a', '43285a', '9a6bb0', 'f0d8b6', 'b8958c', '1fd8f2', 'b4fbff', 'd6304a', '8c1a38', '1c1226', 'f4e6cc', 'b89a90'))
SOMBRAS = {tuple(int(x) for x in a): tuple(int(x) for x in b) for a, b in ((RX, RXS), (RXL, RX), (CR_, CRS), (VM_, VMS), (UN_, UNS))}
def poe(t, cor, onde=None): o = np.ones(t.u.shape, bool) if onde is None else onde & np.ones(t.u.shape, bool); t.img[o] = np.asarray(cor).astype(np.uint8); return t.img
def risco_(t, s=0): u = (t.u + .07 * np.sin(t.v * 3 + s)) % .5; return (abs(u - .20) < .020 * np.clip((.86 - t.v) / .5, 0, 1)) & (t.v > .20)          # sulco da mecha, some na ponta
def pelo_(s=0, k=1.): return lambda t: (poe(t, RX), poe(t, RXS, (t.v < .15 + .05 * np.sin(t.u * 25 + s)) | risco_(t, s)))[1]
creme_ = lambda t: (poe(t, CR_), poe(t, CRS, risco_(t, 1)))[1]
unha_ = lambda t: (poe(t, UN_), poe(t, UNS, t.v < .16))[1]
rubro_ = lambda t: poe(t, VM_)
def tufo_(x, y, s=0):                                                      # riscos de pelo soltos: tres tracos curtos em bico, espalhados
    i, j = np.floor(x), np.floor(y); h = np.sin(i * 12.9 + j * 78.2 + s) * 43758.5; h -= np.floor(h); u, v = x - i - .5, y - j; return (h > .52) & (v > .12) & (v < .88) & (abs(((u + .5) * 3) % 1 - .5) < .20 * (1 - (v - .12) / .76)) & (abs(u) < .42) & (v < .88 - .9 * abs(u))
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); poe(t, RX); poe(t, RXS, (Y < 460) & tufo_(np.where(Y < 296, np.arctan2(b, z - 6 + .001) * 30, np.arctan2(b - 42, z - 4) * 24) / 17, Y / 26)); return t.img
OL_ = [14., 83.5, 50., .50, .80]                                          # olho: lugar (a, Y, z) e para onde aponta (lado, frente); acertado depois de monta
def cabeca_(t):
    a, Y, z = P_(A, t); b = abs(a); poe(t, RX); bei = I(z, [40, 56, 70, 84], [103.5, 105.5, 107, 108.5])
    c = (z > 4) & (Y > I(z, [4, 26, 44, 58, 72, 84], [84, 88, 95, 99.5, 102.5, 105.5]) + 1.6 * abs((z / 9) % 1 - .5)) & (Y < bei) & (b > 4); dz_ = abs((Y / 7.5) % 1 - .5) * 5.5; c |= (z > 6) & (Y > 70) & (Y < bei) & (b > I(Y, [68, 78, 87, 95, 104], [26, 22.5, 17.5, 11, 5.4]) + dz_ * np.clip((102 - Y) / 14, 0, 1)); poe(t, CR_, c)
    poe(t, RXS, Y > bei + .4); g_ = 3.4 * np.sin(np.pi * np.clip((z - 52) / 30, 0, 1)); ab = (z > 52) & (Y > bei) & (Y < bei + g_) & (t.n[..., 1] < .6); poe(t, V(96, 22, 40), ab); poe(t, V(250, 236, 214), ab & (((z / 5.2) % 1) < .55 * (1 - (Y - bei) / 3.2))); poe(t, PRE, (z > 36) & (abs(Y - bei) < .55) & (t.n[..., 1] < .5))
    u, v = ((b - OL_[0]) * OL_[4] - (z - OL_[2]) * OL_[3]) / np.hypot(OL_[3], OL_[4]), OL_[1] - Y; g = np.radians(24); x, y = u * np.cos(g) + v * np.sin(g), -u * np.sin(g) + v * np.cos(g); f = (z > 26) & (b > 5)          # arcada: orbita escura e sobrancelha clara
    poe(t, RXS, f & (np.hypot(x / 12., (y + .8) / 5.2) < 1)); poe(t, RXL, f & (np.hypot((x - 1) / 11, (y - 6.4) / 2.2) < 1)); poe(t, PRE, f & (abs(y - 2.7 + .020 * (x - 1) ** 2) < 1.05) & (abs(x) < 9)); return t.img
def orelha_(t):
    a, Y, z = P_(A, t); b = abs(a); poe(t, RX); d = b - I(Y, [19, 34, 49, 63, 74], [37, 30, 23, 16, 11]); w = I(Y, [19, 34, 49, 63, 74], [.4, 7, 11.5, 10.5, 4]); fr = (t.n @ uni(V(.15, .1, 1.)) > .30)
    poe(t, RXS, fr & (d > -w * .12) & (d < w * .74) & (Y > 25)); poe(t, CR_, fr & (d > w * .02) & (d < w * .40 * np.clip((Y - 32) / 14, 0, 1)) & (Y > 32)); return t.img
def cauda_(t):
    u = (t.u + .10 * np.sin(t.v * 9)) % .333; v = t.v + .11 * (1 - 2 * abs((t.u * 4 + .25 * np.sin(t.v * 20)) % 1 - .5)) - .06; poe(t, RX); poe(t, RXS, (abs(u - .16) < .026 * np.clip(np.sin(t.v * 11) + .3, 0, 1)) & (v < .60)); poe(t, V(88, 84, 196), v > .645); poe(t, CI, v > .68); return poe(t, CIL, (v > .76) & (abs(t.u % .5 - .25) < .055))
def chama_(t): poe(t, CI); return poe(t, CIL, (t.v > .10) & (abs(((t.u + .06 * np.sin(t.v * 8)) % .5) - .25) < .06 * np.clip((1 - t.v) * 3, 0, 1)))
def braco_(t): poe(t, RX); return poe(t, RXS, tufo_(t.u * 5, t.v * 9, 3))
def garra_(k): return lambda t: (poe(t, RX), poe(t, UN_, t.v > k), poe(t, RXS, (t.v > k - .05) & (t.v <= k)), poe(t, UNS, (t.v > k) & (t.v < k + .06)))[3]
def mao_(t): a, Y, z = P_(A, t); poe(t, RX); b = abs(a); poe(t, CR_, (b > 99) & poli(z, Y, [(0, 330), (6, 344), (9, 338), (15, 360), (20, 340), (26, 350), (30, 330)])); return t.img
u_, R_ = u1, ('cabeca', 'juba1')
FO = {'nariz': u1('cabeca', lambda t: (poe(t, PRE), poe(t, RXL, t.n @ LUZ_ > .93))[1], 1.), 'bigode': u1('cabeca', lambda t: poe(t, PRE), .5), 'crista': u1('cabeca', pelo_(1, 1.05), 1.3), 'orelha': u1('orelha', orelha_, 1.8), 'tufo': u1('cabeca', pelo_(2), 1.4), 'tufoc': u1('cabeca', creme_, 1.2),
      'juba': (R_, (.4,), pelo_(3), 1.3), 'jubac': (('tronco', 'manto'), (.25,), pelo_(4), 1.3), 'jubao': u1('ombral', pelo_(5), 1.3), 'jubag': u1('tronco', pelo_(6, .85), 1.), 'creme': u1('ombral', creme_, 1.2),
      'braco': (('tronco', 'braco', 'antebraco'), (.14, .52), braco_, 1.2), 'pelob': u1('antebraco', pelo_(7), 1.2), 'cremeb': u1('antebraco', creme_, 1.2), 'corda': u1('antebraco', rubro_, .9), 'fita': u1('fita', rubro_, 1.), 'mao': u1('mao', mao_, 1.2), 'garra': u1('dedos', garra_(.52), 1.2),
      'flor': u1('no', rubro_, 1.1), 'losanguo': u1('no', lambda t: poe(t, CIL), 1.), 'losango': u1('no', lambda t: poe(t, CI), 1.3), 'fio': (('tronco', 'antebraco'), (.5,), lambda t: (poe(t, CI), poe(t, CIL, t.n @ LUZ_ > .62))[1], .8),
      'chamaE': u1('chamaE', chama_, 1.2), 'chamaD': u1('chamaD', chama_, 1.2), 'cauda': (('r1', 'r2', 'r3'), (.26, .56), cauda_, 1.3), 'caudap': u1('r2', pelo_(8), 1.1), 'unha': u1('pe', unha_, 1.),
      'dorso': u1('tronco', pelo_(9), 1.2), 'pelocoxa': u1('coxa', pelo_(10), 1.2), 'pelocanela': u1('canela', pelo_(11), 1.1), 'pelope': u1('pe', pelo_(12), 1.1)}
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cabeca': return 'cabeca'
    return 'pe' if nome in ('pe', 'dedo') else ('quadril' if a < 12 else 'coxa' if Y < 390 else 'canela' if Y < 474 else 'pe') if nome == 'coxa' else 'tronco' if Y < 246 else 'quadril'
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cabeca_, 3.2), corpo=(corpo_, 1.2)), FO)
nomes_ = [o[0] for o in m.ossos]
for q in m.pecas:                                                         # fio: um lado preso no peito, o outro no pulso, e o meio estica por igual
    if q.get('pinta') is FO['fio'][2]: w = np.clip((np.abs(q['carta'][..., 0]) / K - 8) / 74, 0, 1); q['W'] = np.stack([1 - w, w, 0 * w], -1); J = np.zeros(w.shape + (3,), int); J[..., 0] = nomes_.index('no'); J[..., 1] = nomes_.index('antebraco_E'); q['J'] = J
T = Torto(m, A, JE, JD); RB = lambda x=0, y=0, z=0: {'r1': (x * .5, y * .5, z), 'r2': (x * .8, y, z), 'r3': (x, y * 1.4, z)}
JU = lambda x=0, y=0: {'juba1': (x, y, 0), 'manto': (x * .8, y * .6, 0)}; OR = lambda x=0, z=0: lados('orelha', (x, 0, z)); DE = lambda x=0: {'dedos_E': (0, 0, -x), 'dedos_D': (0, 0, x)}; CH = lambda x=0, z=0: {'chamaE': (x, 0, z), 'chamaD': (x, 0, z)}
FT = lambda x=0, z=42: lados('fita', (x * .5, 0, z)); PF = lambda w, dz=0., ab=.10: {'@E': (ab, 0, dz, 0, w), '@D': (ab, 0, dz, 0, w)}
UNH = [((a - 96) * K, (326 - y) * K, (z - 10) * K) for a, y, z in ((110, 426, -12), (110, 426, 15), (110, 426, 42), (121, 406, 15), (124, 386, -11), (124, 386, 40), (68, 408, 48))]; clipe_ = clipe
def clipe(*a): clipe_(*a, unhas=UNH)
L_, PUL = 206 * K, .10                                                    # perna em metros; altura minima do pulso (as unhas decidem a certa)
PT = -.36                                                                  # pes atras da bacia, em pernas
def pe2(E=(0, 0, 0, 0), D=None, ab=.06): D = E if D is None else D; return {'@E': (E[0] + ab, E[1], E[2] + PT, E[3], 1), '@D': (D[0] + ab, D[1], D[2] + PT, D[3], 1)}
def quad(b=0., fundo=0., olha=0.):
    """Pose da prancha: bacia baixa, ombros altos, focinho para baixo. b = respiro, fundo = quanto agacha."""
    return {'baixa': .47 + .09 * fundo - .014 * b, 'leva': 0, 'no': (-56 - 8 * fundo - 1.4 * b, 0, 0), 'quadril': (30 + 6 * fundo, 0, 0), 'tronco': (37 + 8 * fundo + 1.4 * b, 0, 0), 'cabeca': (-33 - 16 * fundo + 1.6 * b, olha, 0), **pe2((0, 0, .04, 0), (0, 0, -.12, 0)), **RB(3 * b - 10 * fundo, 0), **JU(-8 - 3 * b), **OR(-8 * fundo), **CH(-60 - 14 * fundo), **DE(0), **FT(-30)}
ME_, MD_ = (.29, PUL, .54, 0), (.29, PUL, .66, 0)                          # onde os pulsos apoiam
def mm(*K): Te, Td = trilha(*[(k[0], k[1]) for k in K]), trilha(*[(k[0], k[2]) for k in K]); return lambda f: {'E': Te(f), 'D': Td(f)}
def soma3(v, d): return tuple(x + y for x, y in zip(v, d))
FIX = lambda f: {'E': ME_, 'D': MD_}
def anda_mao(f, z0, passo, alto, apoio):
    f %= 1.
    if f < apoio: s = f / apoio; return z0 + passo * (1 - 2 * s), PUL, -6 + 6 * min(1, s * 5) + 16 * max(0, (s - .8) / .2)
    s = (f - apoio) / (1 - apoio); return z0 - passo * np.cos(np.pi * s), PUL + (.24 + alto) * np.sin(np.pi * s), 16 * (1 - s) + 46 * np.sin(np.pi * s) - 6 * s
Q0 = quad()
T.anima(None if False else (lambda Z, pn: cena((0, Z), (1, Z))), {}, dict(espera=2.8, andar=1., ataque=1.4, vitoria=2.4), (((.66, -.60, .40), (.40, -.60, .62)),) * 2, (((.40, -.80, .46), (.06, -.94, .34)),) * 2, lambda f, h, g: {}, 24, .05)
m.quadrupede = True; m.anims.clear()                                                            # os clipes de pe nao servem: tudo parte dos quatro apoios
clipe(m, 'espera', 2.8, lambda f: {**quad(S(f), 0, 5 * S(f, 1, .2)), **RB(4 * S(f), 7 * S(f, 1, -.15), 4 * S(f, 1, .2)), **CH(-60 + 4 * S(f, 1, .1), 7 * S(f, 1, .3)), **OR(3 * S(f, 2)), **FT(-30 + 4 * S(f, 2))}, FIX)
def pp(f, comp, alto, ap): return passada(f, comp, alto, ap, 12)
def andar(f):
    a = S(f, 1, .25); return {**Q0, **pe2(pp(f, .86, .22, .62), pp(f + .5, .86, .22, .62)), 'baixa': .47 + .025 * S(f, 2, .1), 'quadril': (30, 5 * a, 3 * S(f)), 'tronco': (37 + 1.5 * S(f, 2), -9 * a, -4 * S(f)), 'cabeca': (-33 + 2 * S(f, 2, .2), 5 * a, 0), **RB(3 * S(f, 2, .1), -8 * a), **JU(-8 + 3 * S(f, 2, .3)), **CH(-66 + 4 * S(f, 2), 4 * a), **FT(-34 + 6 * S(f, 2, .2))}
clipe(m, 'andar', 1.04, andar, lambda f: {l: (.25, y, z, g) for l, d in (('E', .28), ('D', .78)) for z, y, g in [anda_mao(f + d, .60, .43 * L_, .16, .62)]})
FU = quad(0, 1.15)                                                         # ataque: agacha, salta de garras abertas, crava e rasga
ALTO = {**quad(), 'salto': .16, 'baixa': .10, 'leva': .05, 'quadril': (4, 0, 0), 'tronco': (10, 0, 0), 'cabeca': (-18, 0, 0), **pe2((0, 0, .10, 0), (0, .02, -.42, 26)), **RB(26), **JU(14), **OR(10), **CH(-20), **FT(20), **DE(-22)}
BATE = {**quad(0, .7), 'leva': .16, **pe2((0, 0, .30, 0), (0, 0, -.55, 20)), 'cabeca': (-34, 0, 0), **RB(-26, 6), **JU(-22), **DE(16), **FT(-60), **CH(-84)}
ATQ = cena((0, Q0), (.24, FU), (.30, {**FU, 'baixa': .56, **RB(-20)}), (.43, ALTO), (.53, BATE, 'bate'), (.64, {**BATE, 'baixa': .52, **RB(-10, -8)}), (.80, {**quad(0, .3), 'leva': .06, **pe2((0, .05, .16, 6), (0, 0, -.3, 6))}), (1, Q0))
clipe(m, 'ataque', 1.35, ATQ, mm((0, ME_, MD_), (.30, ME_, MD_), (.43, (.46, 1.16, .62, -70), (.52, 1.26, .50, -80)), (.53, (.20, PUL, 1.02, 0), (.18, PUL, 1.12, 0)), (.60, (.24, PUL, .84, 14), (.24, PUL, .92, 14)), (.68, (.28, PUL, .76, 4), (.28, PUL, .84, 4)), (.82, (.30, 0.39, .60, 14), (.30, PUL, .80, 0)), (.90, ME_, (.30, 0.38, .72, 14)), (1, ME_, MD_)))
REC = {**quad(), 'baixa': .34, 'leva': -.14, 'quadril': (18, 8, 0), 'tronco': (16, 8, 5), 'cabeca': (-44, -16, 12), **RB(24, 10), **JU(14), **OR(-22), **CH(-34, 10), **FT(6)}
DOB = {**quad(0, .7), 'leva': -.10, 'tronco': (40, 0, -4), 'cabeca': (-6, 6, -8), **RB(-24), **OR(-24)}
clipe(m, 'dano', .95, cena((0, Q0), (.14, REC, 'bate'), (.24, {**REC, 'tronco': (14, 9, 6)}), (.46, DOB), (.58, {**DOB, 'cabeca': (-8, -10, 6)}), (.70, {**DOB, 'baixa': .44, 'cabeca': (-14, 6, -3)}), (1, Q0)), mm((0, ME_, MD_), (.14, (.36, 0.55, .56, 36), (.36, 0.38, .52, 14)), (.26, (.36, 0.53, .52, 36), (.36, PUL, .50, 0)), (.44, (.36, PUL, .50, 0), (.36, PUL, .50, 0)), (.72, (.36, PUL, .50, 0), (.36, PUL, .50, 0)), (.86, ME_, (.33, 0.38, .58, 14)), (1, ME_, MD_)))
def vit(f):                                                                # vitoria: uivo, focinho para o ceu
    h = suave_(f / .26) * (1 - suave_((f - .78) / .20)); t = S(f, 8) * h; return {**quad(), 'baixa': .47 - .02 * h, 'quadril': (30 - 10 * h, 0, 0), 'tronco': (37 - 7 * h + .8 * t, 0, 0), 'cabeca': (-33 - 38 * h + 1.6 * t, 0, 4 * S(f) * h), **RB(12 * h, 14 * S(f, 2)), **JU(-8 + 26 * h + 2 * t), **OR(-20 * h), **CH(-60 + 34 * h, 8 * S(f, 2)), **FT(-30 + 16 * h)}
clipe(m, 'vitoria', 2.4, vit, FIX)
TON = {**quad(0, .3), 'quadril': (32, 0, -6), 'tronco': (36, 4, -6), 'cabeca': (2, 0, -12), **RB(-16), **OR(-20)}
CED = {**quad(0, 1.), 'baixa': .62, 'quadril': (44, 0, 3), 'tronco': (40, 0, 4), 'cabeca': (-34, 10, 8), **RB(-30), **OR(-24), **CH(-84)}
DEI = {**quad(), 'baixa': 0, 'leva': .0, 'quadril': (82, 0, 0), 'tronco': (4, 0, 4), 'cabeca': (-40, 30, 14), '@E': (.1, 0, -.3, 0, 0), '@D': (.1, 0, -.3, 0, 0), 'coxa_E': (-14, 0, 20), 'canela_E': (16, 0, 0), 'pe_E': (52, 0, 0), 'coxa_D': (-4, 0, -10), 'canela_D': (6, 0, 0), 'pe_D': (58, 0, 0), **RB(-44, 0), 'r2': (-22, 0, 0), 'r3': (-14, 20, 0), **OR(-26), **JU(-6), **CH(-60), **FT(-70)}
clipe(m, 'queda', 2.1, cena((0, Q0), (.08, REC, 'bate'), (.22, TON), (.36, CED, 'cai'), (.52, DEI, 'cai'), (.58, {**DEI, 'quadril': (79, 0, 0), 'salto': .02}), (.66, DEI, 'cai'), (1, DEI)), mm((0, ME_, MD_), (.08, (.36, .66, .56, 30), (.36, .60, .56, 30)), (.22, (.40, PUL, .58, 0), (.38, PUL, .70, 0)), (.36, (.44, PUL, .72, 0), (.40, PUL, .84, 0)), (.52, (.50, .16, .74, -66), (.36, .16, 1.00, -66)), (1, (.50, .16, .74, -66), (.36, .16, 1.00, -66))))
def galope(f):
    a = S(f, 1, .02); return {**quad(0, .1), **pe2(pp(f, 1.1, .34, .4), pp(f + .12, 1.1, .34, .4)), 'baixa': .30 + .07 * S(f, 1, .30), 'quadril': (36 - 11 * a, 0, 0), 'tronco': (30 + 15 * a, 0, 0), 'cabeca': (-40 - 4 * a, 0, 0), **RB(-24 + 14 * S(f, 1, -.12), 0), **JU(-14 + 9 * S(f, 1, -.1)), **OR(-18), **CH(-84 + 8 * a), **FT(-56 + 12 * a)}
clipe(m, 'correr', .60, galope, lambda f: {l: (.22, y, z, g) for l, d in (('E', .50), ('D', .62)) for z, y, g in [anda_mao(f + d, .66, .55 * L_, .20, .4)]})
SN = lambda y, c=8: {**quad(0, .75), 'cabeca': (c, y, 0), **RB(4, y * .8)}   # natural: fareja o chao de um lado e do outro, sacode a juba
clipe(m, 'natural', 4.6, cena((0, Q0), (.12, SN(0)), (.20, SN(18)), (.28, SN(12, 2)), (.38, SN(-18)), (.46, SN(-10, 2)), (.58, {**quad(1), 'cabeca': (-56, 0, 0), **OR(12), **RB(10)}), (.67, {**quad(), 'cabeca': (-32, 14, 18), **JU(-4, 16), **RB(0, -12)}), (.72, {**quad(), 'cabeca': (-32, -14, -18), **JU(-4, -16), **RB(0, 12)}), (.77, {**quad(), 'cabeca': (-32, 12, 14), **JU(-4, 12), **RB(0, -8)}), (.82, {**quad(), 'cabeca': (-32, -6, -8), **JU(-4, -8)}), (1, Q0)), FIX)
RE = lambda s, y=8: {**quad(0, .25), 'cabeca': (-40, y, 14), **RB(12, 18 * s), **OR(-12), **JU(2)}   # reacao: orelhas para tras, cabeca de lado e rabo abanando; a mao direita sobe um pouco
clipe(m, 'reacao', 3.4, cena((0, Q0), (.10, {**quad(1), 'cabeca': (-46, 0, 0), **OR(14), **RB(10)}), (.24, RE(1)), (.34, RE(-1, 11)), (.44, RE(1, 6)), (.54, RE(-1, 11)), (.64, RE(1)), (.74, RE(-.6)), (.86, {**quad(), **RB(4, 6)}), (1, Q0)), mm((0, ME_, MD_), (.14, ME_, MD_), (.26, ME_, (.24, 0.53, .74, 50)), (.44, ME_, (.24, 0.49, .76, 40)), (.62, ME_, (.24, 0.53, .74, 50)), (.76, ME_, MD_), (1, ME_, MD_)))
# uniao: comprime e vira uma flecha ate o peito do personagem (1,50 m a frente). soltar: o caminho de volta
VOO = {**quad(), 'baixa': 0, 'quadril': (64, 0, 0), 'tronco': (16, 0, 0), 'cabeca': (-50, 0, 0), '@E': (0, 0, -.2, 0, 0), '@D': (0, 0, -.4, 0, 0), **par('coxa', 30, 0, 4), **par('canela', 20), **par('pe', 40), **RB(-50), 'r2': (-24, 0, 0), **JU(-20), **OR(-20), **CH(-88), **FT(-60), **DE(-8)}
clipe(m, 'uniao', 1.4, cena((0, Q0), (.20, quad(0, .6)), (.46, {**quad(0, 1.2), 'pos': (0, 0, -.10)}), (.54, {**quad(0, 1.25), 'pos': (0, 0, -.12)}), (.76, {**VOO, 'pos': (0, 0, .60), 'salto': .42}), (1, {**VOO, 'pos': (0, 0, 1.50), 'salto': .40})), mm((0, ME_, MD_), (.56, ME_, MD_), (.76, (.12, .84, 1.42, -60), (.12, .84, 1.46, -60)), (1, (.08, .86, 2.34, -60), (.08, .86, 2.36, -60))))
PQ = lambda P, z: {**P, 'pos': (0, 0, z), '@E': (P['@E'][0], 0, P['@E'][2] + z / L_, 0, 1), '@D': (P['@D'][0], 0, P['@D'][2] + z / L_, 0, 1)}
clipe(m, 'soltar', 1.2, cena((0, {**VOO, 'salto': .40}), (.26, {**VOO, 'quadril': (48, 0, 0), 'pos': (0, 0, .34), 'salto': .36}), (.48, PQ(quad(0, 1.1), .62), 'cai'), (.66, PQ(quad(0, .5), .62)), (1, PQ(Q0, .62))), mm((0, (.08, .86, .84, -60), (.08, .86, .86, -60)), (.26, (.24, .60, 1.18, -30), (.24, .62, 1.24, -30)), (.42, soma3(ME_, (0, 0, .62, 0)), soma3(MD_, (0, 0, .62, 0))), (1, soma3(ME_, (0, 0, .62, 0)), soma3(MD_, (0, 0, .62, 0)))))
CA = caras_p(.75, 2.1, .12, -.3); CA['dormindo'].update(abre=0., arco=.3, baixo=0); CA['piscadinha'].update(pisca=1., arco=.6)
rv.separa_forro(m); rv.margem(m); pinta, MED, OC, NO = olho_n(m, A, PL, 'breuivo', 'cabeca', 12.2, 84, 7.8, 2.2, 24, foco=(-.05, .0), pup=None, volta='241532', cor='4aeeff', brilho=(-.25, .05, .24, .20), de=(49, (.50, .32, .80)), iris=((206, 255, 255), (70, 236, 252), (18, 160, 214)))
OL_[:3] = [OC[0] / K, 568 - OC[1] / K, OC[2] / K]; OL_[3:] = [NO[0], NO[2]]; instala_chapada(m, SOMBRAS, corte=.36)
if __name__ == '__main__': ok_ = grava(m, __file__, pinta, MED, CA, folga=2); fantasma(__file__[:-3] + '.glb'); sys.exit(ok_)
