"""967 Brasalvor, adulto: lorde carneiro de gelo e brasa. Ombros e cascos enormes na frente, chifres em caracol de cristal com brasa no miolo, juba branca de labaredas, barril de corda vermelha com costelas creme e fenda de lava, cauda de corda com cristal. A arte mostra as presas: tem mandibula.
O volume mora em brasalvor_corpo.py (medido na argila da prancha 3D); aqui ficam ossos, cores, rosto e movimento. Lorde: ate 30 mil triangulos."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni, vira
from cavaleiro_vivo import *
from feras import *
from cenas import *
from corpos import *
from anima import cena, S
from vivo import *
from corpos import dois, par
from maka import risco
from voo import poli
import rosto_vivo as rv
import brasalvor_corpo as bc
A = bc.A; K = A.U; p = lambda a, Y, z: tuple(A.p(a, Y, z)); I = np.interp; _CA = ('2b2350', '191436')
PT, PTE, CR, CRE, VM, VME, OU, OUE, RX, RXE, RXL, CA, CAE, CAL, JU, JUE, NV, NVE, TI, BOCA, GOELA, G0, G1, G2, G3, G4, F1, F2, F3, F4, F5 = map(c1, ('14536e', '0b3349', 'fbe8cc', 'd8b490', 'd81f30', '8e0f26', 'f4ae2c', 'b8701a', '4b2a86', '2e185c', '7a55bd', *_CA, '4a3f80', 'fdf3ea', 'b9a2dc', '2a3160', '191c40', '140e22', '8a1626', '3a0a18', 'e2f8ff', 'a8e2ff', '4fb6fa', '2488e4', '1560bc', 'fff27a', 'ffc02a', 'f4661c', 'b01e28', '4a1450'))
m = Mascote('Brasalvor', (1024, 1024), 30000, min_tri=300)
quadrupede(m, p(0, 744, -160), p(0, 730, -40), p(0, 694, 150), p(84, 730, 70), p(108, 815, 135), p(119, 892, 182), p(80, 756, -156), p(96, 834, -190), p(98, 898, -224))
for n_, pai, c in (('queixo', 'cabeca', (0, 712, 206)), ('juba1', 'cabeca', (0, 610, 20)), ('juba2', 'juba1', (0, 600, -76)), ('pano', 'tronco', (0, 790, -26)), ('gola', 'tronco', (0, 800, 160)), ('cauda1', 'quadril', (0, 744, -178)), ('cauda2', 'cauda1', (66, 664, -262)), ('cauda3', 'cauda2', (168, 590, -194)), ('pingo', 'cauda3', (222, 584, -270)), ('fitinha', 'cauda3', (188, 566, -224))): m.osso(n_, pai, p(*c))
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'corpo':
        if nome in ('braco', 'delta', 'triceps'): return 'braco' if Y < 812 else 'antebraco' if Y < 890 else 'mao'
        if nome == 'coxa': return 'coxa' if Y < 830 else 'canela' if Y < 896 else 'pe'
        return 'quadril' if z < -100 else 'tronco'
    if parte == 'juba': return 'cabeca' if z > 30 else 'juba1' if z > -84 else 'juba2'
    if parte == 'barba': return 'queixo' if nome == 'mecha' and a < 20 and Y > 725 else 'cabeca'
    if parte == 'no': return 'mao' if z > 100 else 'pe' if z < -100 else 'tronco'
    return dict(cabeca='cabeca', queixo='queixo', brasa='cabeca')[parte]
# ---- cores chapadas: uma cor e uma sombra por material
aYz = lambda t: (abs(t.x) / K, A.chao - t.y / K, t.z / K)
def duo(c, e, y=-.38, o=.56): return lambda t: (t.cor(c), t.cor(e, (t.n[..., 1] < y) | (getattr(t, 'oc', 0) > o)), t.img)[-1]
petr, crem, verme, our, roxo, azul = duo(PT, PTE), duo(CR, CRE), duo(VM, VME), duo(OU, OUE), duo(RX, RXE), duo(NV, NVE)
def chama(t, d, larg):
    """Labareda em quatro tons: d = distancia ao eixo, larg = meia largura em cada ponto."""
    for c, k in ((F4, 1.), (F3, .80), (F2, .56), (F1, .30)): t.cor(c, d < larg * k)
def lava(t):
    a, Y, z = aYz(t); s = -z; q = (a > 44) & (s > -6) & (s < 142); y = 728 + .30 * s + 3.5 * np.sin(s * .16); w = I(s, [-6, 10, 40, 80, 120, 142], [4, 12, 14, 10, 6, .3]) * (1 + .28 * np.sin(s * .52)); chama(t, np.where(q, abs(Y - y), 99), w); return t.img
def corpo_(t):
    a, Y, z = aYz(t); petr(t); q = t.eh('coxa'); t.cor(CR, q & (t.n[..., 0] * np.sign(t.x) > -.1) & (poli(z, Y, [(-158, 782), (-176, 822), (-172, 842), (-196, 838), (-214, 800), (-206, 852), (-222, 872), (-184, 860), (-164, 830)])))
    f = t.eh('tronco', 'peito') & (t.n[..., 2] > .1) & (z > 90); y = 842 - 1.35 * a; t.cor(RX, f & (Y > y - 34) & (Y < y)); t.cor(OU, f & (abs(Y - y) < 6)); t.cor(CR, t.eh('braco') & (t.n[..., 2] > .2) & poli(a, Y, [(92, 812), (106, 782), (118, 812)])); return t.img
def barril(t): petr(t); q = (t.u * 18 + 1 / 6) % 1; t.cor(VM); t.cor(VME, (q < .30) | (t.n[..., 1] < -.62)); return lava(t)
def aro_(t): crem(t); return lava(t)
def casco_(t):
    a, Y, z = aYz(t); g = abs(t.u - .5) * 2; t.cor(RX); b = I(g, [.07, .34, .46, .74, 1], [908, 938, 928, 946, 934]); t.cor(RXE, (Y > b) & (g < .74) | (t.n[..., 1] < -.5)); t.cor(RXL, (g > .055) & (g < .08) | (abs(Y - b) < 1.5) & (g < .74)); w = I(Y, [890, 930, 969], [.022, .034, .052]) * (1 + .14 * np.sin(Y * .55)); chama(t, g, w); return t.img
def cara(t):
    a, Y, z = aYz(t); a, Y, z = a / 1.28, 672 + (Y - 672) / 1.28, 170 + (z - 170) / 1.28; t.cor(CA); t.cor(CAE, (t.n[..., 1] < -.5) | (t.oc > .72)); cr = t.eh('cranio'); t.cor(CAL, cr & (a < 5) & (z > 226) & (t.n[..., 1] > .55) & (z < 254)); bra = t.eh('testa', 'crista', 'bochecha') | cr & ((z < 200) | (Y < 670)); t.cor(JU, bra); t.cor(JUE, bra & ((t.n[..., 1] < -.35) | (t.oc > .62)))
    c = t.eh('crista', 'cranio') & (z > 190); d = a / 7.6 + abs(Y - 652) / 19; t.cor(OU, c & (d < 1)); t.cor(RXL, c & (d < .52)); t.cor(RX, c & (d < .52) & (t.x > 0)); t.cor(OU, (t.n[..., 1] > -.2) & (z > 200) & (a < I(Y, [668, 684, 694], [4, 2.6, .2])) & (Y > 666)); t.cor(OU, t.eh('testa') & risco(a, Y, [(5, 691, .6), (13, 682, 1.6), (24, 673, 1.6), (34, 664, .4)]))
    t.cor(TI, t.eh('narina')); s = (t.n[..., 1] < -.52) & (Y > 706) & (z > 205) & (a < 11.5) & cr; t.cor(BOCA, s); t.cor(GOELA, s & (z < 222)); t.cor(TI, cr & (z > 214) & (abs(Y - I(z, [214, 236, 262], [708, 711.5, 712.5])) < .7) & (t.n[..., 1] > -.6)); return t.img
def queixo_(t): t.cor(CA); t.cor(CAE, t.n[..., 1] < -.4); a, Y, z = aYz(t); d = t.n[..., 1] > .55; t.cor(BOCA, d); t.cor(c1('f06a72'), d & (a < 9) & (z < 262) & (z > 216)); return t.img
def pelo(t):
    n, o = t.n, t.oc; a, Y, z = aYz(t); t.cor(JU); t.cor(JUE, (n[..., 1] < np.where(z < 60, -.12, -.30)) | (o > .42) | (n[..., 2] < -.55) & ((np.sin(a * .20 + Y * .07) > .35) | (o > .22)))
    chama(t, np.where(t.eh('fogo') & (z > 110) & (a < 30), a, 99), I(Y, [462, 500, 560, 610, 650, 668], [.5, 9, 15, 20, 15, 4]) * (.45 + .75 * (((Y - 462) / 38 + .012 * a) % 1)))      # labareda da testa
    for L in ([(150, 652, 4), (134, 622, 13), (116, 598, 13), (96, 580, 9), (84, 556, 5), (66, 534, .4)], [(70, 618, .5), (34, 590, 7), (2, 596, 12), (-34, 612, 11), (-70, 610, 7), (-104, 622, 5), (-140, 610, .4)]):
        P = np.array(L, float); C = bc.curva(P, 4); D = np.full(a.shape, 99.); W = np.zeros(a.shape)
        for A0, B0 in zip(C, C[1:]): d = B0[:2] - A0[:2]; w = np.clip(((z - A0[0]) * d[0] + (Y - A0[1]) * d[1]) / (d @ d), 0, 1); e = np.hypot(z - A0[0] - w * d[0], Y - A0[1] - w * d[1]); q = e < D; D = np.where(q, e, D); W = np.where(q, A0[2] + w * (B0[2] - A0[2]), W)
        chama(t, np.where((a > 34) & (n[..., 0] * np.sign(t.x) > -.2) & (n[..., 2] > -.62), D, 99), W * 1.25 * (.45 + .8 * (((z + Y * .35) / 30) % 1)))
    return t.img
def barba_(t): t.cor(JU); t.cor(JUE, (t.n[..., 1] < -.42) | (t.oc > .42)); return t.img
def rodamoinho(t, onde):
    a, Y, z = aYz(t); h, y = ((a - 100) - (z - 138)) / 2, 676 - Y; r = np.hypot(h, y); g = np.arctan2(y, h); q = r + 3.4 * np.sin(3 * g + r * .30)
    t.cor(F5, onde)
    for c, k in ((F4, 25), (F3, 19), (F2, 13), (F1, 6.5)): t.cor(c, onde & (q < k))
    t.cor(CR, onde & (abs(((g / 6.283 + r * .034) % 1) - .5) < .05) & (r > 6) & (r < 24)); return t.img
def chi(t):
    k, u = t.v * 14, t.u * 5; i, j = np.floor(k), np.floor(u); d = (k % 1 + u % 1) > 1; q = (i * 3 + j * 5 + d * 2) % 7; t.cor(G2); t.cor(G1, q == 1); t.cor(G3, (q == 2) | (q == 4)); t.cor(G4, q == 5); t.cor(G0, (k % 1 < .035) | (abs(k % 1 + u % 1 - 1) < .025)); return rodamoinho(t, t.v > .73 + .02 * np.sin(t.u * 12.566))
def brasa_(t): return rodamoinho(t, np.ones(t.u.shape, bool))
def pedra(t): x = 2 * t.u - 1; Y = t.v; b = abs(x) > .60; t.cor(G2); t.cor(G1, x < -.06); t.cor(G3, x > .28); t.cor(G0, abs(x) < .05); t.cor(OU, b); t.cor(OUE, b & (x > 0)); t.cor(OU, (t.v < .10) | (t.v > .88)); return t.img
def gemal_(t): c = np.sin(2 * np.pi * t.u); t.cor(G2); t.cor(G1, c < 0); t.cor(G0, abs(c) < .06); t.cor(OU, (abs(c) > .66) | (t.v < .12) | (t.v > .86)); return t.img
def pano_(cor):
    def f(t): c = abs(np.sin(2 * np.pi * t.u)); t.cor(cor); t.cor(VME if cor is VM else RXE, c < .16); t.cor(OU, (c > .70) | (t.v > .80)); return t.img
    return f
def panoc_(t): x = abs(2 * t.u - 1); t.cor(RX); t.cor(VM, x < .34); t.cor(OU, (x > .72) | (t.v > .86)); return t.img
def gemac_(t): t.cor(G2); u = (t.x / K - 222); y = A.chao - t.y / K; t.cor(G1, u < 0); t.cor(G3, (u > 0) & (y > 632)); t.cor(G0, abs(u) < 1.1); t.cor(CR, abs(u) > I(y, [596, 626, 684], [0, 12.5, 0])); t.cor(OU, y < 604); return t.img
PINTA = dict(corpo=(corpo_, 1.2), no=(verme, .8), cabeca=(cara, 2.3), queixo=(queixo_, 1.6), brasa=(brasa_, .8), barba=(barba_, 1.), juba=(pelo, .8))
u1 = lambda o, f, d=1.: (o, (), f, d); ca = (['cauda1', 'cauda2', 'cauda3'], (.34, .66))
FO = dict(casco=u1('mao', casco_, 1.7), cascot=u1('pe', casco_, 1.6), cremea=u1('braco', crem, .42), cremeb=u1('antebraco', crem, .42), cremec=u1('canela', crem, .42), ouroa=u1('antebraco', our, .42), ourob=u1('mao', our, .42), ourod=u1('pe', our, .42), ourocoxa=u1('coxa', our, .42), barril=(['tronco', 'quadril'], (.50,), barril, 1.3), aroct=u1('tronco', aro_, .9), arocq=u1('quadril', aro_, .9), lamina=u1('tronco', our, .45), laminab=u1('braco', our, .45), dente=u1('cabeca', duo(c1('fffaf0'), c1('d8c4a4')), .5), dentq=u1('queixo', duo(c1('fffaf0'), c1('d8c4a4')), .5), chifre=u1('cabeca', chi, 2.2),
    gemap=u1('gola', pedra, 1.8), pano=u1('pano', pano_(VM), 1.2), pano2_=u1('pano', pano_(RX), 1.2), gemal=u1('pano', gemal_, 1.8), pena=u1('pano', roxo, .5), panoc=u1('quadril', panoc_, 1.2), cordaa=(*ca, verme, .45), cordab=(*ca, azul, .45), cordac=(*ca, verme, .45), nocauda=u1('fitinha', verme, .42), penac=u1('fitinha', roxo, .5), gemac=u1('pingo', gemac_, 1.8), conta=u1('pingo', our, .42))
PL = A.monta(m, bc.TRI, osso, PINTA, FO)
# ---- movimento: empina com os dois cascos e crava os dois no chao, de boca aberta
def pisao(Z, pn, Pt):
    arma = {**Pt((.06, 0, .10, 0), None, (.06, 0, .06, 0)), 'pos': (0, 0, -.12 * pn.L), 'baixa': .18, 'quadril': (5, 0, 0), 'tronco': (3, 0, 0), 'cabeca': (12, 0, 0), 'cauda1': (6, 0, 0)}
    sobe = {'leva': .02, 'quadril': (-34, 0, 0), 'tronco': (-8, 0, 0), 'cabeca': (24, 0, 0), **par('braco', -44), **par('antebraco', 62), **par('mao', 20), **par('coxa', 30), **par('canela', 6), **par('pe', -2), 'cauda1': (18, 0, 0), 'juba1': (-6, 0, 0)}
    bate = {**Pt((.08, 0, .34, 0), (.08, 0, .34, 0), (0, 0, -.24, 16)), 'pos': (0, 0, .10 * pn.L), 'baixa': .26, 'leva': .06, 'quadril': (8, 0, 0), 'tronco': (6, 0, 0), 'cabeca': (-14, 0, 0), 'cauda1': (-10, 0, 0), 'juba1': (8, 0, 0)}
    return cena((0, Z), (.20, arma), (.38, sobe), (.46, {**sobe, 'quadril': (-37, 0, 0)}), (.55, bate, 'bate'), (.61, {**bate, 'baixa': .21}), (.68, bate), (.86, {**Z, 'baixa': .12}), (1, Z))
def passada_(Z, pn, Pt):                                                 # espera em passada: uma pata a frente, o peso nos ombros
    return lambda f: {**Pt((.02, 0, -.20, 0), (.04, 0, .22, 0), (.02, 0, .12, 0), (.04, 0, -.20, 0)), 'pos': (.006 * pn.H * S(f, 1, .1), 0, 0), 'baixa': .08 - .03 * S(f), 'leva': .01, 'quadril': (2 - .8 * S(f), 0, 0), 'tronco': (1.6 * S(f), 3, 0), 'cabeca': (4 - 3 * S(f, 1, -.1), 4 * S(f, 1, .3) - 3, 0)}
anima_quadrupede(m, 18, nuca=.3, queda='barriga', marcha='passo', deitado={**par('braco', -44, 0, 14), **par('antebraco', -6), **par('mao', 48), 'quadril': (5, 0, 0), **par('coxa', 64, 0, 26), **par('canela', -46), **par('pe', -4), 'cabeca': (6, 8, 4), 'gola': (78, 0, 0), 'pano': (-72, 0, 0)}, mexe={'juba1': (2, 0, 1.5), 'juba2': (3, 0, 2.5), 'pano': (4, 0, 0), 'gola': (2, 0, 0), 'pingo': (6, 0, 5), 'fitinha': (7, 0, 5)}, cenas=dict(espera=passada_, ataque=pisao), tempos=dict(espera=3., andar=1.2, ataque=1.6))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 26, 10. * K, 5.4 * K
def frente(a, Y):                                                          # pele da cabeca vista de frente
    Z = np.linspace(300, 190, 500); q = np.array([p(a, Y, z) for z in Z]); d = PL['cabeca'].campo(q); return q[np.argmax(d < 0)]
o_ = V(21, 690, 0); OC = V(*frente(*o_[:2])); q_ = [V(*frente(o_[0] + a, o_[1] + Y)) for a, Y in ((5, -2), (-5, 2), (0, -4), (0, 4))]; NO = uni(np.cross(q_[0] - q_[1], q_[2] - q_[3])); NO = uni((NO if NO[2] > 0 else -NO) * V(.55, .4, 1.5)); OC = OC + NO * max(0, max((q - OC) @ NO for q in q_)); print('olho', OC, NO)
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, 'ff7a1e', _CA[0], '140e22', (-.02, .0014, .0026, .0036, .0044))
LB = float(p(0, 724, 0)[1]); MED = rv.medidas('brasalvor', OC, NO, KO, dict(y=round(LB, 4), z=round(286 * K, 4), l=round(14 * K, 4), fim=round(226 * K, 4), k=.18, teto=round(LB + 4 * K, 4), pintada=0), iris=[[255, 206, 80], [255, 110, 30], [200, 34, 24]], longe=6.); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 14, .0044)
CARAS = rv.caras(dict(abre=1.5, bravo=1.1, pupila=.35, boca=0, sorriso=0), feliz=dict(boca=.5), animado=dict(boca=.8, bravo=.4), bravo=dict(boca=1.2, bravo=1.5), assustado=dict(abre=1.9, boca=.6, bravo=0), triste=dict(bravo=.1), piscadinha=dict(boca=0), dormindo=dict(arco=.25), ferido=dict(boca=.5))
for c_ in CARAS.values(): c_['pupila'] = .35
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
