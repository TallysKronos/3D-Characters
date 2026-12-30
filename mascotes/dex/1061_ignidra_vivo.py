"""1061 Ignidra (numero provisorio), adulto: ave-dragao robusta com um aro de gomos nas costas e uma cabeca de dragao no peito, cuja boca abre e mostra um canhao.
O volume mora em ignidra_corpo.py. Repouso = boca do peito fechada; quem abre sao os ossos maxila e mandibula (GP). O bico de cima e so traco."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from moldura_vivo import *
import ignidra_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Ignidra', (2048, 2048), 34000, min_tri=300)
JE, JD = (mc.OE, mc.CE, mc.ME), (mc.OD, mc.CD, mc.MD)
for n_, pai, c in (('quadril', None, (0, 234, -2)), ('tronco', 'quadril', (0, 208, 0)), ('cabeca', 'tronco', (0, 122, 0)), ('crista', 'cabeca', (0, 82, 14)), ('aro', 'tronco', (0, 113, -60)), ('maxila', 'tronco', tuple(mc.ABRE_['maxila'][0])), ('mandibula', 'tronco', tuple(mc.ABRE_['mandibula'][0])), ('abaF', 'quadril', (0, 238, 42)), ('abaT', 'quadril', (0, 232, -30))): m.osso(n_, pai, p(*c))
junta_b(m, A, 'tronco', JE, JD); [m.osso('dedos_' + s, 'mao_' + s, p(q * 118, 288, 16)) for s, q in (('E', 1), ('D', -1))]
for n_, pai, c in (('ombral', 'tronco', (56, 134, -10)), ('abaP', 'quadril', (28, 234, 30)), ('abaL', 'quadril', (40, 230, 4)), ('abaC', 'quadril', (22, 230, -28)), ('faixa1', 'quadril', (44, 264, -32)), ('faixa2', 'faixa1', (84, 346, -68)), ('coxa', 'quadril', (40, 262, 0)), ('canela', 'coxa', (49, 330, 0)), ('pe', 'canela', (54, 412, -8))): m.osso(n_, pai, p(*c), True)
RX, RXE, RXL, VM_, VMS, VML, CR_, CRE, CRL, OU, OUE, OUL, LA, LAE, AM, BR = map(c1, ('4a2350', '30153a', '5f3068', 'e8213c', '9e1230', 'ff5563', 'fdeacb', 'cfa08c', 'fff8e8', 'fcc010', 'c67e08', 'ffe472', 'ff7a10', 'd8420c', 'ffd21c', 'fff6b0'))
ouro_, rubro_, creme_ = par3(OU, OUE, OUL, .94, -.25), par3(VM_, VMS, VML), par3(CR_, CRE, CRL, .97, -.30)
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(RX); t.cor(RXE, t.n[..., 1] < -.35)
    t.cor(RXE, (Y > 150) & (Y < 208) & (b < 42) & (z > 12))                    # garganta atras do canhao
    for P in ([(27, 129), (46, 136), (48, 148), (38, 146)], [(36, 178), (46, 172), (52, 180), (44, 186)]): e = np.mean(P, 0); q = (z > -6) & (Y < 200); t.cor(LA, q & poli(b, Y, P)); t.cor(AM, q & poli(b, Y, [tuple(e + (V(*x) - e) * .58) for x in P]))
    t.cor(VM_, (Y < 142) & (b < 34) & (z > 10)); t.cor(VMS, (Y > 126) & (Y < 142) & (b < 34) & (z > 10) & (t.n[..., 1] < .1))
    cx = I(Y, [330, 368, 396, 430], [50, 50, 52, 56]); cz = I(Y, [330, 368, 396, 430], [-2, -9, -10, -6]); g_ = np.degrees(np.arctan2(b - cx, z - cz)); P_e = (Y > 326) & (b > 18)
    t.cor(VM_, P_e & (Y < 432) & (abs(g_) < 122)); t.cor(VMS, P_e & (Y < 432) & (abs(g_) < 122) & ((t.n[..., 1] < -.32) | (abs(g_) > 100))); w = I(Y, [340, 366, 396, 412], [44, 24, 34, 40]); c = P_e & (Y < 412) & (Y > 346) & (abs(g_ + 4) < w); t.cor(CR_, c); t.cor(CRE, c & (t.n[..., 1] < -.30))
    q = P_e & (Y > 420) & (z < -4) & (abs(g_) > 122); t.cor(VM_, q & (Y > 424 + (180 - abs(g_)) * .22)); t.cor(VMS, q & (Y > 446)); t.cor(RXE, (Y > 428) & (z > 26) & (t.oc > .55)); return t.img
def cabeca_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(RX); t.cor(RXE, t.n[..., 1] < -.30); t.cor(CR_, (Y > 101) & (Y < 138) & (b < I(Y, [101, 112, 126, 138], [9.5, 8, 7, 3])) & (z > 4) & (z < 32) & (t.n[..., 2] > .25)); t.cor(CRE, (Y > 101) & (Y < 110) & (b < 9.5) & (z > 4) & (z < 32) & (t.n[..., 2] > .25))
    bico = (Y < I(z, [-6, 6, 20, 36, 52], [97, 101, 104.5, 108, 118])) & (z > I(Y, [84, 92, 100], [4, -4, 0])) & (Y > 70); t.cor(CR_, bico); t.cor(CRE, bico & (t.n[..., 1] < -.28)); t.cor(VM_, bico & (Y < I(z, [0, 20, 32, 38], [87, 89, 92, 84])) & (b > 3.) | (Y < 92) & (z < 5) & (t.n[..., 1] > .1))
    t.cor(VMS, poli(z, Y, [(8, 88.5), (18, 86.5), (31, 92.0), (31, 93.4), (18, 89)]) & (b > 6)); t.cor(RXE, np.hypot((z - 46) / 2.4, (Y - 96.5) / 1.) < 1); return t.img
def crista_(t): q = t.n[..., 1]; t.cor(VM_); t.cor(VMS, q < -.10); t.cor(CR_, (q > .52) & (t.v > .05) | (t.v > .93)); return t.img
def chifre_(t): q = t.n[..., 1]; t.cor(VM_); t.cor(VMS, q < -.05); t.cor(CR_, (t.n @ LUZ_ > .86) & (t.v > .12) | (t.v > .92)); return t.img
def pena_(t): t.cor(RX); t.cor(RXE, t.n[..., 1] < -.05); t.cor(RXL, t.n @ LUZ_ > .93); return t.img
def pano_(t):
    a, Y, z = P_(A, t); x, y = a, 113 - Y; q = (np.degrees(np.arctan2(x, y)) % 360) * 11 / 360; i = np.floor(q).astype(int) % 11; k = (i - 6) % 11; r = (k % 2 == 0); r = np.where(i == 5, q % 1 > .5, r); t.cor(VM_); t.cor(CR_, ~r); h = np.hypot(x, y); s = (h > 82) & (y > 0) | (h < 21); t.cor(VMS, s & r); t.cor(CRE, s & ~r); return t.img
def no_(t): t.cor(VM_); t.cor(VMS, (t.n[..., 1] < -.25) | (t.v < .16) | (t.v > .84)); t.cor(VML, t.n @ LUZ_ > .95); return t.img
def concha_(tag):
    r, k = A.CO[tag]
    def f(t):
        u = 1 - t.u if r else t.u; q = u * 2 * k; fora = q < k - .5; s = abs(np.clip(q, 0, k - 1) / (k - 1) * 2 - 1); v = t.v
        if tag == 'maxila':
            lab = I(v, [0, .20, .36, .52, .66, .80, 1.], [.93, .66, .50, .62, .66, .40, -.1]) ; t.cor(VM_); t.cor(VMS, abs(s - lab + .05) < .05); t.cor(CR_, s > lab); t.cor(CRE, (s > lab) & (s > .90)); t.cor(CRE, (abs(s - .36) < .05) & (abs(v - .88) < .025))
            for P, c in (([(.33, .27), (.50, .30), (.74, .50), (.66, .63), (.46, .58)], VMS), ([(.38, .33), (.51, .35), (.71, .51), (.64, .60), (.48, .55)], LA), ([(.46, .40), (.53, .40), (.65, .51), (.61, .56), (.51, .52)], AM)): t.cor(c, poli(v, s, P))
        else: t.cor(CR_); t.cor(CRE, s < .52); t.cor(VM_, (v < .22) & (s > .60 + v)); t.cor(CRE, abs(s - .52) < .02)
        t.cor(BOC_, ~fora); t.cor(BOF_, ~fora & (v < .45)); return t.img
    return f
BOC_, BOF_ = c1('8e1f2e'), c1('4a0f22')
def canhao_(t):
    P = P_(A, t); z = P[2]; h = np.hypot(P[0], P[1] - 183); t.cor(OU); t.cor(OUE, (t.n[..., 1] < -.30) | (abs(z - 46.5) < 1.3) | (abs(z - 38) < 1.) | (z < 30)); d = (h < 11.6) & (z > 40) & (t.v > .80); t.cor(LAE, d); t.cor(LA, d & (h < 10.2)); t.cor(AM, d & (h < 7.4)); t.cor(BR, d & (h < 4.4)); return t.img
def braco_(t): t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.38) | (abs((t.v * 5) % 1 - .5) > .47) & (t.v > .2)); return t.img
def garra_(t): t.cor(CR_); t.cor(CRE, (t.n[..., 1] < -.30) | (abs(t.v - .44) < .012) | (t.v < .05)); t.cor(CRL, (t.n @ LUZ_ > .93) & (t.v > .5)); return t.img
def unha_(t): t.cor(CR_); t.cor(CRE, (t.n[..., 1] < -.22) | (t.v < .07)); t.cor(CRL, t.n @ LUZ_ > .955); return t.img
def mao_(t): t.cor(RX); t.cor(RXE, t.n[..., 1] < -.30); return t.img
C_, B_, F_, G_, X_ = (VM_, VMS), (CR_, CRE), (RX, RXE), (OU, OUE), (CR_, CRE)
def meia(lado=1, dente=.22):
    """Pena de duas cores: metade creme, metade vermelha, com o limite em zigue-zague."""
    def f(t, x, d, dentro): q = x * lado > 1.5 - 3 * (d > 24); t.cor(CR_, dentro & q); t.cor(CRE, dentro & q & (t.n[..., 1] < -.30)); t.cor(VM_, dentro & ~q); t.cor(VMS, dentro & ~q & (t.n[..., 1] < -.30))
    return f
def chama_(Y0, Y1):
    """Labareda creme no meio do campo vermelho, com um olho vermelho dentro."""
    def f(t, x, d, dentro): s = (d - Y0) / (Y1 - Y0); w = I(s, [0, .16, .42, .72, 1.], [0, 6.5, 8.5, 4.5, 0]); on = 2.6 * np.sin(s * 9); q = dentro & (s > 0) & (s < 1); t.cor(CR_, q & (abs(x - on) < w)); s2 = (s - .30) / .36; t.cor(VM_, q & (s2 > 0) & (s2 < 1) & (abs(x - on - 1.4) < 3.4 * np.sin(np.pi * np.clip(s2, 0, 1)) ** .8))
    return f
def bico_(t, x, d, dentro): q = dentro & (abs(x) < I(d, [0, 14, 30, 46, 62], [1, 6, 7, 3, 0])); t.cor(CR_, q); t.cor(CRE, q & (x > 0) & (abs(x) < 1.))
pl = lambda tag, C=C_, B=B_, b=5., extra=None, so=None, F=F_: placa_(A, tag, C, B, F, b, so, extra)
ABA = {'penac': 'abaF', 'penaA': 'abaF', 'penaB': 'abaP', 'penaC': 'abaP', 'penaD': 'abaL', 'penaE': 'abaC', 'penaF': 'abaC', 'penag': 'abaT', 'forro0': 'abaF', 'forro1': 'abaT', 'forro2': 'abaL'}
FO = {'gancho': u1('cabeca', creme_, 1.2), 'face': u1('cabeca', creme_, 1.2), 'crista': (('cabeca', 'crista'), (.30,), crista_, 1.3), 'pena': u1('cabeca', pena_, .9), 'pano': u1('aro', pano_, 1.2), 'aro': u1('aro', ouro_, .9), 'cubo': u1('aro', ouro_, 1.), 'raio': u1('aro', ouro_, .8), 'no': u1('aro', no_, .8),
      'maxila': u1('maxila', concha_('maxila'), 2.), 'mandibula': u1('mandibula', concha_('mandibula'), 1.6), 'presac': u1('maxila', creme_, 1.), 'presab': u1('mandibula', creme_, 1.), 'canhao': u1('tronco', canhao_, 1.6), 'chifre': u1('maxila', chifre_, 1.2), 'sobre': u1('maxila', crista_, 1.), 'colar': u1('tronco', creme_, 1.1), 'costela': u1('tronco', ouro_, 1.),
      'argola': u1('tronco', ouro_, 1.1), 'braco': (('tronco', 'braco', 'antebraco'), (.12, .54), braco_, 1.1), 'ombroa': u1('ombral', pl('ombroa'), 1.3), 'ombrob': u1('ombral', pl('ombrob', b=6, F=C_), 1.3), 'ombroc': u1('ombral', pl('ombroc', b=4, F=C_), 1.), 'pulseira': u1('antebraco', ouro_, 1.1), 'cotovelo': u1('antebraco', pl('cotovelo', b=4, F=C_), 1.1), 'mao': u1('mao', mao_, 1.), 'dorso': u1('mao', pl('dorso', b=4.5), 1.1), 'garra': u1('dedos', garra_, 1.),
      'cinto': u1('quadril', ouro_, 1.), 'nodo': u1('quadril', par3(OU, OUE, OUL, .93, -.10), 1.2), 'torno': u1('canela', ouro_, 1.1), 'ligax': u1('canela', ouro_, 1.1), 'quadro': u1('coxa', joia_(A, 'quadro', OU, OUE, OUL, .05, .86), 1.), 'joelho': u1('coxa', joia_(A, 'joelho', CR_, CRE, CRL), 1.2), 'unha': u1('pe', unha_, 1.1), 'faixa': (('quadril', 'faixa1', 'faixa2'), (.06, .50), pl('faixa', C_, C_, 3, chama_(62, 190), F=C_), 1.3),
      **{t_: (('quadril', o_), (.08,), pl(t_, extra=meia(-1) if t_ in ('penaB', 'penaD', 'penaE') else bico_ if t_ in ('penac', 'penag') else meia(1), B=C_ if t_ in ('penac', 'penag') else B_, b=3.4), 1.3) if t_[:4] == 'pena' else (('quadril', o_), (.10,), pena_, .8) for t_, o_ in ABA.items()}}
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cabeca': return 'cabeca'
    return 'pe' if nome in ('pe', 'dedo') else ('quadril' if a < 16 else 'coxa' if Y < 330 else 'canela' if Y < 414 else 'pe') if nome == 'coxa' else 'tronco' if Y < 214 else 'quadril'
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cabeca_, 2.6), corpo=(corpo_, 1.2)), FO)
T = Torto(m, A, JE, JD); AMAX, AMAN = -mc.ABRE_['maxila'][1], -mc.ABRE_['mandibula'][1]
GP = lambda w: {'maxila': (AMAX * w, 0, 0), 'mandibula': (AMAN * w, 0, 0)}                      # w = 0 fechada, 1 como na argila, ate 1,35 no tiro
FX = lambda x=0, z=0: {**lados('faixa1', (x, 0, z)), **lados('faixa2', (x * 1.5, 0, z * 1.4))}; SA = lambda x=0, z=0: {'abaF': (x, 0, 0), 'abaT': (-x * .8, 0, 0), **lados('abaP', (x * .8, 0, z * .5)), **lados('abaL', (0, 0, z)), **lados('abaC', (-x * .7, 0, z * .5))}
DE = lambda x=0: {'dedos_E': (0, 0, -x), 'dedos_D': (0, 0, x)}; OB = lambda z=0: lados('ombral', (0, 0, z)); CT = lambda x=0: {'crista': (x, 0, 0)}
def golpe(Z, pn):                                                          # fecha os punhos e enche o peito, abre a boca e dispara o canhao com coice
    enche = {**Z, **T.r(((.80, -.20, -.50), (.60, .10, .60)), ((.80, -.20, -.50), (.60, .10, .60))), **pes((.12, 0, .06, 0), (.12, 0, -.06, 0)), 'baixa': .10, 'leva': -.06, 'tronco': (-13, 0, 0), 'cabeca': (6, 0, 0), **GP(.12), **DE(14), **SA(5, 4), **FX(-5, 4), **OB(-7), **CT(-8)}
    abre = {**enche, 'baixa': .15, 'leva': .0, 'tronco': (3, 0, 0), 'cabeca': (-12, 0, 0), **GP(1.35), **SA(-2, 4), **FX(4, 6), **OB(3)}
    tiro = {**abre, **T.r(((.92, -.30, -.40), (.70, -.10, .50)), ((.92, -.30, -.40), (.70, -.10, .50))), 'leva': -.12, 'baixa': .20, 'tronco': (-9, 0, 0), 'cabeca': (-6, 0, 0), **GP(1.5), **DE(-10), **SA(-14, 9), **FX(16, 12), **OB(9), **CT(10)}
    return cena((0, Z), (.26, enche), (.36, {**enche, 'tronco': (-15, 0, 0), **GP(.0)}), (.46, abre), (.52, tiro, 'bate'), (.60, {**tiro, 'leva': -.09, 'tronco': (-6, 0, 0), **SA(-9, 6), **FX(10, 8)}), (.70, {**abre, 'leva': -.05, 'tronco': (0, 0, 0), **SA(3, 3), **FX(-3, 4), **GP(1.2)}), (.84, {**Z, 'baixa': .06, 'tronco': (5, 0, 0), **GP(.25), **SA(2, 1)}), (.90, {**Z, 'baixa': .03, **GP(0)}), (1, Z))
def festa(f, h, g): return {**T.r(((.80, .30 + .50 * h, .20), (.30, .92, .20)), ((.80, .30 + .50 * h, .20), (.30, .92, .20))), **GP(.55 + .55 * h), **DE(8 * S(f, 2)), **SA(9 * h - 7 * g, 5 * h), **FX(12 * h - 8 * g, 8 * h), **OB(-9 * h), **CT(-8 * h + 6 * g)}
braco_dor = ((.70, -.50, .40), (.30, -.50, .70)); braco_fim = ((.62, -.62, .44), (.30, -.72, .56))
T.anima(golpe, {'crista': (1.2, 0, .8), 'maxila': (-1.2, 0, 0), 'mandibula': (1.6, 0, 0), 'abaF': (2.2, 0, 0), 'abaT': (2.2, 0, 0), 'abaP': (1.8, 0, 1), 'abaL': (0, 0, 1.5), 'abaC': (1.5, 0, 1), 'faixa1': (2, 0, 1.6), 'faixa2': (3.4, 0, 2.6), 'ombral': (0, 0, 1.2), 'dedos_E': (0, 0, 2), 'dedos_D': (0, 0, -2)}, dict(espera=3.1, andar=1.20, ataque=1.7, vitoria=1.8), (braco_dor, braco_dor), (braco_fim, braco_fim), festa, 18, .45)
# natural: abre a boca do peito, espia para dentro dela, fecha num estalo e gira o aro. reacao: a boca do peito abre de susto e a cabeca de cima tapa com a mao
ol = {'baixa': .04, 'tronco': (-5, 0, 0), 'cabeca': (30, 0, 0), **GP(1.05), **SA(2), **OB(-3), **CT(-5)}
bt = {**T.r(((.86, .10, .16), (-.10, -.20, .98)), ((.86, .10, .16), (-.10, -.20, .98))), **DE(-8), 'tronco': (-6, 0, 0), 'cabeca': (-10, 0, 0), **GP(0), **OB(-6), **CT(4)}
gesto_b(m, 'natural', 126, (16, {**ol, **GP(.5), 'cabeca': (16, 0, 0)}), (28, ol), (40, {**ol, 'cabeca': (31, 0, 9)}), (52, {**ol, 'cabeca': (31, 0, -9), **GP(1.2)}), (60, {'baixa': .02, 'tronco': (3, 0, 0), 'cabeca': (-8, 0, 0), **GP(0), **SA(-4), **FX(4, 3)}, 'bate'), (76, bt), (88, {**bt, 'tronco': (-8, 0, 0), **OB(-9)}), (100, {**bt, **DE(6)}), (114, {'baixa': .02, 'tronco': (1, 0, 0), 'cabeca': (2, 0, 0), **SA(1)}))
mo = {**T.r(((.62, -.50, .60), (-.62, .30, .70)), None), 'baixa': .05, 'tronco': (3, -5, 0), 'cabeca': (12, 8, 7), **GP(.0), **DE(-6), **FX(3, 2), **CT(3)}
gesto_b(m, 'reacao', 90, (10, {'baixa': -.01, 'tronco': (-6, 0, 0), 'cabeca': (-8, 0, 0), **GP(1.15), **CT(-10), **OB(-6), **SA(-5, 3)}), (20, {'baixa': .0, 'tronco': (-5, 0, 0), 'cabeca': (10, 0, 0), **GP(1.0), **CT(-4), **OB(-4)}), (34, mo), (44, {**mo, **GP(.35), 'cabeca': (16, 6, 8)}), (52, mo), (62, {**mo, 'cabeca': (2, 8, 10), **OB(-3)}), (78, {'baixa': .01, 'tronco': (-1, 2, 0), 'cabeca': (-2, -2, 0)}))
from corpos import quat, qmul
def soma_(P, o, g): v = P.get(o, (0, 0, 0)); P[o] = qmul(tuple(v) if len(v) == 4 else quat(v), quat(g))
for n_, t_, Q in m.anims:                                                 # aro: uma volta no tiro e nos gestos; caido, panos e faixas sobem para nao empurrar o corpo do chao
    f_ = np.linspace(0, 1, len(Q)); f0, f1 = {'ataque': (.44, .92), 'natural': (.56, .92), 'vitoria': (0, 1)}.get(n_, (0, 0))
    for f, P in zip(f_, Q):
        if f1: P['aro'] = quat((0, 0, 360 * (f if n_ == 'vitoria' else suave_((f - f0) / (f1 - f0)))))
        if n_ == 'queda':
            w = suave_((f - .08) / .30); [soma_(P, o_, (g_ * w, 0, 0)) for o_, g_ in (('abaF', -46), ('abaT', 44), ('abaP_E', -40), ('abaP_D', -40), ('abaC_E', 40), ('abaC_D', 40), ('mandibula', 6))]; [soma_(P, o_ + s_, (x_ * w, 0, q_ * z_ * w)) for s_, q_ in (('_E', 1), ('_D', -1)) for o_, x_, z_ in (('abaL', 0, 40), ('faixa1', 30, 34), ('faixa2', 6, 22))]
CA = caras_p(.9, 1.7, .6, -.3); CA['dormindo'].update(abre=0., arco=.3, baixo=0); CA['piscadinha'].update(pisca=1., arco=.6)
rv.separa_forro(m); rv.margem(m); pinta, MED, OC, NO = olho_n(m, A, PL, 'ignidra', 'cabeca', 13.5, 89.3, 7.0, 3.2, 22, foco=(.0, .0), pup=(.13, .66), volta='7a0c28', cor='ffd21c', brilho=(.35, .3, .10, .2), de=(23, (.80, .16, .58)))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CA, folga=2))
