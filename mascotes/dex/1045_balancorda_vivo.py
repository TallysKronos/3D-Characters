"""1045 Balancorda, adulto: fera de juba creme e chifres varridos, sem pernas, que voa com velas de pano presas em corda dourada e leva o tamer numa rede pendurada. Nome e numero provisorios; elemento nao informado.
O volume mora em balancorda_corpo.py. A rede tem osso proprio e fica sempre a prumo: o corpo inclina e ela balanca embaixo. Osso sem malha 'assento': o tamer vira filho dele (balanco.py faz os clipes do tamer)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from pao_vivo import *
from astro_vivo import traco
from nectar_vivo import Flor, elos
import balancorda_corpo as mc
CJ, CJE, LA_, LAE, VC, VCE, VCF, PC, PCE, OR1, ORS, ORL, MZ, MZE, MZL, NZ = map(c1, ('fde0c0', 'cfa184', 'f87a24', 'c4500f', 'b82c39', '8e1d2b', '74182a', 'fddcb8', 'd9ac8a', 'f8bf22', 'c67f12', 'ffe27a', '7a4537', '4e2a24', 'a0624b', '3a2020'))
JADE = ((40, 176, 128), (18, 126, 92), (12, 26, 26))
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Balancorda', (2048, 2048), 32000, min_tri=300)
NF, NB = mc.NF, mc.NB; ASS = (0, 446, 26)
for n_, pai, c, d in (('quadril', None, (0, 214, 24), 0), ('rabo1', 'quadril', (0, 284, 24), 0), ('rabo2', 'rabo1', (-3, 322, 13), 0), ('cabeca', 'quadril', (0, 160, 16), 0), ('juba', 'cabeca', (52, 150, -6), 1), ('asa', 'quadril', (92, 186, -88), 1), ('topo', 'asa', mc.sobre(86, 70), 1), ('barra', 'asa', mc.sobre(190, 180), 1),
                      ('rede', 'quadril', (0, 247, 10), 0), ('assento', 'rede', ASS, 0), ('borlaf', 'rede', tuple(NF), 1), ('borlat', 'rede', tuple(NB), 1)): m.osso(n_, pai, p(*c), *([True] if d else []))
EF = [(60, 209, -42), *[mc.q3(*q, 9) for q in ((104, 231), (139, 256), (171, 276), (194, 302), (213, 335), (224, 370), (226, 402), (218, 435), (200, 463))]]; EP = [mc.q3(*q, 3) for q in ((176, 288), (174, 328), (176, 351), (186, 371), (216, 403))]
def corrente_(nome, pai, L, fr):
    a = pai; R = [(0, pai)]
    for i, (f, q) in enumerate(zip(fr, elos(A, L, fr))): m.osso(f'{nome}{i + 1}', a, p(*q), True); a = f'{nome}{i + 1}'; R.append((f if i else 0, a + '_E'))
    return R[1:]
CF = corrente_('f', 'quadril', EF, (.04, .28, .50, .70)); CP = corrente_('g', 'f2', EP, (.02, .45))
m.encaixes = ('assento',); m.pendura = ['rede', 'borlaf_E', 'borlaf_D', 'borlat_E', 'borlat_D']
# ---- pintura
som = lambda t, c, e, y=-.22: (t.cor(c), t.cor(e, t.n[..., 1] < y))
def cara_(t):
    a, Y, z = P_(A, t); b = abs(a); som(t, CJ, CJE, -.62); t.cor(CJE, (Y > 134) & (Y < 152) & (z > 50) & (b < 20 - (Y - 134) * .7)); f = (z > 6) & (Y < 122)
    t.cor(LA_, f & poli(b, Y, [(-1, 70), (46, 70), (44, 99), (30, 102), (25, 100), (21, 101), (12, 105), (8, 109), (6, 114), (-1, 114)])); t.cor(LA_, f & poli(b, Y, [(23, 106), (30, 104), (42, 108), (38, 110.5), (46, 113.5), (30, 114.5), (16, 113.5), (20, 111)]))
    t.cor(CJ, f & poli(b, Y, [(9, 97), (16, 98.5), (20, 100.5), (12, 103.5), (9, 106)])); t.cor(NZ, f & poli(b, Y, [(18, 115), (28, 113.8), (37, 114), (44, 114.8), (34, 117), (27, 117.6)]))
    t.cor(TT, (z > 92) & poli(b, Y, [(-1, 111.5), (6.4, 112), (6.6, 114.5), (3, 118.6), (-1, 119.6)])); t.cor(c1('6a4238'), (z > 92) & poli(b, Y, [(-1, 112.4), (4.6, 112.8), (3, 114.2), (-1, 114)])); traco(t, b, Y, [(0, 118), (0, 123.8), (4, 126.2), (9, 126.3), (12.5, 123.8)], .62, z > 66, TT); return t.img
def corpo_(t):
    a, Y, z = P_(A, t); g = np.degrees(np.arctan2(abs(a), z - 30)); lim = I(g, [0, 22, 50, 90, 140, 180], [208, 226, 262, 278, 280, 290]) + 17 * serra(g / 30) - 7; som(t, CJ, CJE, -.40); t.cor(CJE, (Y > 290) & (a > 3 + (Y - 330) * .10) & (z > 0)); t.cor(LA_, Y < lim); t.cor(LAE, (Y < lim) & ((t.n[..., 1] < -.40) | (Y < 226 + 5 * serra(g / 24)))); return t.img
def pelo_(t): som(t, CJ, CJE, -.30); q = t.v < .40 + .14 * serra(t.u * 4); t.cor(LA_, q); t.cor(LAE, q & (t.n[..., 1] < -.30)); return t.img
def pelom_(t): som(t, CJ, CJE, -.30); return t.img
def anca_(t): som(t, LA_, LAE, -.30); q = t.v > .70 + .14 * serra(t.u * 3); t.cor(CJ, q); t.cor(CJE, q & (t.n[..., 1] < -.25)); return t.img
def mecha_(t): t.cor(CJ); t.cor(CJE, (t.n[..., 1] < -.16) | (t.v > .93)); return t.img
def nuca_(t): x = np.sin(2 * np.pi * t.u); t.cor(CJ); t.cor(CJE, (abs(x) > .78) & (t.v > .35) | (t.v > .90)); return t.img
def chif_(t): t.cor(MZ); t.cor(MZL, t.n @ uni(V(-.2, .75, .45)) > .80); t.cor(MZE, t.n[..., 1] < -.18); return t.img
def petal_(t): c = np.cos(2 * np.pi * t.u); s = np.sin(2 * np.pi * t.u); t.cor(OR1); t.cor(c1('e29a14'), s * np.sign(t.x) > .05); t.cor(ORS, (c < 0) | (abs(s) < .06) & (t.v < .72) & (t.v > .16)); return t.img
def corda_(t): t.cor(OR1); t.cor(ORL, t.n[..., 1] > .80); t.cor(ORS, t.n[..., 1] < -.22); return t.img
def malha_(t): t.cor(c1('e0a21c')); t.cor(c1('a8690f'), t.n[..., 1] < -.10); return t.img
def tranca_(n):
    def f(t): t.cor(OR1); t.cor(ORL, t.n[..., 1] > .84); t.cor(ORS, (t.n[..., 1] < -.25) | ((t.v * n + t.u * 1.) % 1 < .16)); return t.img
    return f
def borla_(t): t.cor(OR1); t.cor(ORL, abs((t.u * 7 + .5) % 1 - .5) < .10); t.cor(ORS, (abs((t.u * 7) % 1 - .5) < .10) & (t.v > .16) | (t.n[..., 1] < -.6) | (t.v < .07)); return t.img
def xale_(t):
    w = 1 - abs(2 * t.u - 1); f = t.n[..., 0] * np.sign(t.x) > -.2; t.cor(VC); t.cor(VCE, w < .34); q = I(t.v, [0, .06, .20, .45, .75, 1.], [1.1, .84, .72, .68, .62, .46]); t.cor(PC, w > q); t.cor(PCE, (w > q) & (t.n[..., 1] < -.45)); t.cor(VC, (w > .80) & (t.v > .80)); t.cor(VCF, ~f); return t.img
CLAROS = [[(87, 34), (107, 55), (117, 62), (135, 59), (152, 65), (168, 79), (180, 98), (174, 106), (150, 92), (118, 79), (96, 76), (101, 62), (98, 48)], [(86, 78), (99, 88), (112, 106), (121, 126), (124, 150), (118, 184), (96, 192), (88, 150)], [(152, 126), (158, 140), (157, 153), (150, 148)], [(195, 124), (204, 136), (222, 160), (234, 184), (241, 206), (232, 194), (212, 164), (190, 134)],
          [(100, 184), (117, 180), (142, 176), (167, 177), (202, 187), (222, 207), (234, 236), (233, 265), (229, 292), (222, 292), (224, 262), (212, 230), (190, 206), (150, 192), (100, 200)]]
FUNDO = [(211, 226), (221, 243), (226, 266), (224, 292), (219, 326), (205, 310), (200, 240)]
RUBROS = [[(56, 184), (104, 196), (134, 238), (128, 255), (104, 242), (74, 226), (56, 216)], [(130, 234), (152, 246), (175, 266), (192, 300), (180, 304), (150, 288), (142, 262)], [(176, 302), (206, 315), (229, 338), (240, 366), (243, 392), (230, 434), (200, 466), (204, 402), (196, 352)]]
def pol(t, L, c, e=None):
    a, Y, z = P_(A, t); q = poli(abs(a), Y, L); t.cor(c, q)
def vela_(t): t.cor(VC); [pol(t, L, PC) for L in CLAROS]; pol(t, FUNDO, VCF); return t.img
def velinha_(t): a, Y, z = P_(A, t); t.cor(VC); t.cor(PC, Y > 96 + 9 * serra(abs(a) / 13.)); return t.img
def fita_(t): t.cor(PC); [pol(t, L, VC) for L in RUBROS]; return t.img
def fitinha_(t): w = 1 - abs(2 * t.u - 1); t.cor(VC); t.cor(PC, (w > .62) & (t.v > .20) | (t.v > .66 + .2 * (1 - w))); return t.img
# ---- ossos
W1 = lambda o: u1(o, corda_, .9); CQ = ('cabeca', 'quadril')
FO = dict(mecha=(('cabeca', 'juba'), (.45,), mecha_, .9), nuca=(('cabeca', 'juba'), (.5,), nuca_, .8), peito=(CQ, (.55,), nuca_, .9), peitoc=(CQ, (.55,), nuca_, .9), nucac=u1('cabeca', nuca_, .8), topete=u1('cabeca', liso(LA_, LAE, -.3), 1.), chifre=u1('cabeca', chif_, 1.), corpo=(('quadril', 'rabo1', 'rabo2'), (.52, .80), corpo_, 1.1), pelo=(('quadril', 'rabo1'), (.75,), pelo_, .8), peloc=(('quadril', 'rabo1'), (.75,), pelom_, .8), anca=u1('quadril', anca_, .8),
    xale=u1('quadril', xale_, 1.2), forro=u1('quadril', liso(VCE, VCF, -.3), .7), forroc=u1('quadril', liso(VC, VCE, -.3), .7), petala=u1('quadril', petal_, 1.3), miolo=u1('quadril', liso(ORL, OR1, -.1), 1.3), alca=W1('quadril'), nos=W1('quadril'), arco=u1('cabeca', lambda t: corda_(t), .9), corda=W1('asa'), no=W1('asa'), pingente=W1('asa'), conta=u1('asa', liso(OR1, ORS, -.3, ORL, .86), 1.), vela=u1('asa', vela_, 1.35), velinha=u1('asa', velinha_, 1.),
    fita=u1('f1', fita_, 1.2), fitinha=u1('g1', fitinha_, 1.1), sobe=(('quadril', 'rede'), (.5,), tranca_(16), .8), sobeb=(('quadril', 'rede'), (.5,), tranca_(16), .8), noc=W1('rede'), canto=u1('rede', liso(OR1, ORS, -.3, ORL, .86), 1.), malha=u1('rede', malha_, .55), beira=u1('rede', tranca_(18), .9), beiral=u1('rede', tranca_(18), .9), borlac=u1('borlaf', corda_, .9), borla=u1('borlaf', borla_, 1.1))
PL = A.monta(m, mc.TRI, lambda parte, nome, q: 'quadril' if nome == 'juba' and q[1] > 165 else 'cabeca', dict(cabeca=(cara_, 1.7)), FO); cadeia(m, 'f1', CF); cadeia(m, 'g1', CP)
nm = [o[0] for o in m.ossos]; ix = lambda o: nm.index(o if o in nm else o + '_E')
def poe(sel, ossos, f):
    """Pesos por lugar nas pecas escolhidas: f(a, Y, z) = pesos dos ossos depois do primeiro, que leva a sobra; ficam os tres mais fortes."""
    k = np.array([ix(o) for o in ossos] + [0, 0])
    for q in m.pecas:
        if 'carta' in q and sel(q):
            P = q['carta']; W = [np.asarray(w, float) * np.ones(P.shape[:-1]) for w in f(P[..., 0] / K, A.chao - P[..., 1] / K, P[..., 2] / K)]; W = np.stack([np.clip(1 - sum(W), 0, 1), *W, W[0] * 0, W[0] * 0], -1); i = np.argsort(-W, -1)[..., :3]; w = np.take_along_axis(W, i, -1); q['W'] = (w / w.sum(-1, keepdims=True)).round(3); q['J'] = k[i]
def campo_asa(a, Y, z): perto = suave_((92 - a) / 26); return [perto * (Y < 166), perto * (Y >= 166), suave_((72 - Y) / 46) * (1 - perto * .0), suave_((Y - 176) / 90) * suave_((a - 120) / 80)]
asa_ = lambda q: q.get('osso') == 'asa'
def campo_so(a, Y, z): c, k, t_, b = campo_asa(a, Y, z); s = suave_((72 - Y) / 46); return [c * (1 - s), k, s, b]
poe(asa_, ('asa', 'cabeca', 'quadril', 'topo', 'barra'), campo_so); poe(lambda q: q.get('pinta') is FO['arco'][2], ('cabeca', 'asa_E', 'asa_D'), lambda a, Y, z: [1 - suave_((92 - a) / 34), 1 - suave_((92 + a) / 34)])
for q in m.pecas:                                                          # borla de tras tem osso proprio
    if q.get('osso') == 'borlaf' and q['carta'][..., 2].mean() < 0: q['J'] = np.where(q['J'] == ix('borlaf'), ix('borlat'), q['J'])
# ---- movimento
M = Flor(m, .16, {'f': 4, 'g': 2}); F = lambda x=0, y=0, z=0, q=.15: M.c('f', x, y, z, q); G_ = lambda x=0, z=0: M.c('g', x, 0, z, .3); CB = lambda x=0, y=0, z=0: {'cabeca': (x, y, z)}; Q = lambda x=0, y=0, z=0: {'quadril': (x, y, z)}
AS = lambda x=0, y=0, z=0, t=0., b=0.: {**lados('asa', (x, y, z)), **lados('topo', (x * .3, y * .3, z * .5 + t)), **lados('barra', (x * .4 + b, y * .4, z * .5))}
R_ = lambda x=0, z=0, s=1.: {'rede': (x, 0, z), **{o + e: (x * .8 * s, 0, z * .8 * s) for o in ('borlaf', 'borlat') for e in ('_E', '_D')}}; J_ = lambda x=0, z=0: lados('juba', (x, 0, z)); RB = lambda x=0, z=0: {'rabo1': (x, 0, z), 'rabo2': (x * 1.4, 0, z * 1.4)}
def vivo_(t, f):                                                           # nada para: vela, fita, juba, rabo, rede e borla respondem um atras do outro
    f = min(f, 2.3); return {**AS(1.5 * f * S(t, 1, -.02), 2.5 * f * S(t, 1, -.06), 3.2 * f * S(t, 1, 0), 2 * f * S(t, 1, -.16), 3.5 * f * S(t, 1, -.22)), **G_(3 * f * S(t, 1, -.45), 4 * f * S(t, 1, -.40)), **J_(1.6 * f * S(t, 1, -.18), 2.2 * f * S(t, 1, -.14)), **RB(3 * f * S(t, 1, -.15), 2.4 * f * S(t, 1, -.28)),
        'rede': (1.8 * f * S(t, 1, -.20), 0, 1.4 * f * S(t, 1, .02)), **{o + e: (2.6 * f * S(t, 1, d), 0, 2.2 * f * S(t, 1, d + .2)) for o, d in (('borlaf', -.32), ('borlat', -.36)) for e in ('_E', '_D')}}
def golpe(Z):                                                              # abre as velas para tras, junta o vento e o joga para a frente; a rede vem depois, no embalo
    arma = {**M.no, 'salto': .42, 'pos': (0, 0, -.34), **Q(-15), **CB(-4), **AS(-4, 20, 13, 6, 8), **F(4, 5, 7), **J_(-4, 6), **RB(-8), **R_(9)}; bate = {**M.no, 'salto': .20, 'pos': (0, 0, .46), **Q(19), **CB(-13), **AS(8, -44, -8, -8, -14), **F(-9, -12, -3), **J_(8, -4), **RB(18), **R_(-15)}
    return cena((0, Z), (.30, arma), (.40, {**arma, 'salto': .47, **Q(-17), **AS(-5, 24, 16, 8, 12), **F(6, 6, 9)}), (.57, bate, 'cai'), (.67, {**bate, 'pos': (0, 0, .42), **Q(11), **AS(6, -36, -5, 6, 8), **F(5, -8, 4), **RB(-6), **R_(13)}), (.80, {**M.no, 'salto': .20, 'pos': (0, 0, .14), **Q(-4), **CB(3), **AS(0, 6, 5), **F(3, 2, 2), **RB(4), **R_(-7)}), (.91, {**M.no, 'salto': .15, 'pos': (0, 0, .03), **R_(3)}), (1, Z))
Z = M.clipes(dict(espera=3.6, andar=1.8, ataque=1.9, dano=1.1, vitoria=2.4, queda=2.6), golpe, vivo_, voa={**AS(3, 7, 4, 2, 5), **F(7, 3, 2), **G_(8), **J_(4, 3), **RB(12), **R_(7)}, dor={**AS(-3, -10, 10), **F(-5, 0, 6), **J_(-6, 5), **RB(-10), **R_(10, 3)}, festa=lambda t, h: {**AS(0, 12 * h * S(t, 2, -.1), 16 * h * S(t, 2), 5 * h, 6 * h * S(t, 2, -.2)), **F(4 * h, 0, 8 * h), **J_(-5 * h, 6 * h), **RB(-8 * h, 9 * h * S(t, 2, -.2)), **R_(6 * h * S(t, 2, -.2), 5 * h * S(t, 2, .1))}, murcha={**CB(9, 5, 7), **Q(5, 0, 5), **D_('rede', 0, .56, 0), **AS(6, -14, -20, -13, -4), **F(2, -5, 13, .0), **G_(-2, 8), **J_(6, -5), **RB(-20, 6)}, gira=0, inclina=13)
# natural: empurra a rede e brinca de balanco, cada vez mais alto, e a segura quieta. reacao: olha para baixo e desce a rede ate o chao, para alguem subir
M.gesto('natural', 120, (14, {**Q(4), **CB(10), **R_(-9), **AS(0, 6, 6)}), (28, {**Q(-3), **CB(5), **R_(13), **AS(0, -4, -2), **F(-3)}), (44, {**Q(5), **CB(9), **R_(-18), **AS(0, 9, 8), **F(4)}), (62, {**Q(-5), **CB(2), 'salto': .05, **R_(20), **AS(0, -7, -4), **F(-4), **RB(-7)}), (80, {**Q(3), **CB(8), **R_(-13), **AS(0, 6, 5), **F(3)}), (94, {**CB(5), **R_(7)}), (107, {**CB(1), **R_(-3)}))
desce = {'salto': -.115, **Q(9), **CB(8, 12, 5), **AS(0, 13, 10, 4, 5), **F(2, 3, 4), **RB(-10), **R_(1.5), **J_(5, 4)}
M.gesto('reacao', 60, (6, {**CB(-6, 8), **AS(0, -5, 4), **J_(-4, 4)}), (19, {**desce, 'salto': -.10}), (26, desce), (36, {**desce, **CB(4, 8, 3)}), (43, {**desce, **CB(9, 11, 5)}), (53, {'salto': .03, **CB(-2), **AS(0, 3, 5), **R_(-3)}))
rv.separa_forro(m); rv.margem(m)
def olho_g(a, Y, L, H, giro):                                               # olho rasgado, de iris jade com fenda; a palpebra e a mascara laranja
    pinta0, MED = olho_b(m, A, PL, 'balancorda', a, Y, L, H, giro, volta='f87a24', iris=JADE, longe=5.2, solta=(.9, .5, 1.), sobe=.7, folga=(1.30, 1.40)); q = m.pecas[-1]; NO = V(*MED['olho'][1]); LA, AL = eixos(NO, giro); kk = H * K / .084; OC = V(*MED['olho'][0]) + LA * .005 * L * K / .135 - AL * .0075 * kk
    def pinta(t):
        d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ LA / (L * K), d @ AL / (H * K); t.cor(LA_); t.cor(CJ, (v < -.3) & (u < .5))
        if not rv.LIMPA:
            c = np.clip(1 - abs(u) ** 1.9, 0, 1); alto, baixo = .92 * c, -.80 * c; t.cor(TT, (v < alto + .40 - .12 * u) & (v > baixo - .16) & (abs(u) < 1.12) | (u > .7) & (u < 1.34) & (abs(v - .12 - .30 * (u - .7)) < .30 * (1.34 - u) / .64)); d_ = (v < alto - .10) & (v > baixo) & (abs(u) < .98); t.cor(BR, d_); r = np.hypot((u + .08) / .56, (v - .04) / .98)
            t.cor(c1('0c4a3a'), d_ & (r < 1)); t.cor(c1('1fa878'), d_ & (r < .86)); t.cor(c1('57dba6'), d_ & (r < .80) & (v < -.16)); t.cor(TT, d_ & (np.hypot((u + .08) / .15, (v - .04) / .70) < 1)); t.cor(BR, d_ & (np.hypot((u + .30) / .13, (v - .34) / .20) < 1))
        return t.img
    q['pinta'] = pinta; return pinta, MED
pinta, MED = olho_g(16.6, 107.8, 8.2, 4.1, 23)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_g(.75, 1.0, .5, .3, -.45), folga=2))
