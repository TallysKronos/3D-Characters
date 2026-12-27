"""966 Umbrasol, adulto: lorde dragao do eclipse. Quatro bracos grandes de garra de ouro, quatro maozinhas brancas segurando o sol negro no peito, dois pares de asas de morcego, chifres em anel, juba lilas, casaca de pontas em foice e cauda trancada com dois pingentes. Boca so em traco.
O volume mora em umbrasol_corpo.py (medido na argila da prancha 3D); aqui ficam ossos, cores, rosto e movimento. Lorde: ate 30 mil triangulos."""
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
from sino import cede
import umbrasol_corpo as uc
A = uc.A; K = A.U; p = lambda a, Y, z: tuple(A.p(a, Y, z)); I = np.interp; _NO = ('3b2263', '241242')
NO_, NOE, PR, RX, RXE, MG, MGE, LI, LIE, OR, ORE, VR, VRE, CM, CME, BR, BRE, TI, AM, SOL = map(c1, (*_NO, '54258a', '7a1a92', '4f1068', 'b0148a', '7c0c62', 'dcc4f0', 'ac8cd2', 'f8b830', 'bd741c', 'dc2030', '981026', 'fdecd0', 'dcb698', 'fdf6fa', 'cdb6dc', '160a26', 'fff0a0', '120818'))
m = Mascote('Umbrasol', (1024, 1024), 30000, min_tri=300)
bipede(m, p(0, 262, 0), p(0, 236, 0), p(0, 126, -4), p(48, 146, -2), p(116, 148, 24), p(212, 128, 62), p(24, 262, 2), p(55, 352, 4), p(70, 424, -6))
for a, b, c in (('braco2', 'tronco', (46, 182, -2)), ('antebraco2', 'braco2', (116, 203, 16)), ('mao2', 'antebraco2', (200, 247, 50)), ('maozinha', 'tronco', (54, 184, 6)), ('asa', 'tronco', (38, 156, -40)), ('ponta', 'asa', uc.k1), ('asa2', 'asa', uc.k2), ('aba', 'quadril', (24, 250, 8)), ('aba2', 'aba', (140, 344, -26))): m.osso(a, b, p(*c), True)
for a, b, c in (('sol', 'tronco', (0, 176, 44)), ('juba1', 'cabeca', (0, 104, -50)), ('juba2', 'juba1', (0, 172, -84)), ('pano', 'quadril', (0, 248, 28)), ('fita1', 'quadril', (0, 250, -26)), ('cauda1', 'quadril', (4, 262, -26)), ('cauda2', 'cauda1', (84, 320, -96)), ('cauda3', 'cauda2', (178, 356, -160)), ('pingos', 'cauda3', (166, 396, -160))): m.osso(a, b, p(*c))
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'corpo': return {'braco': 'braco', 'braco2': 'braco2', 'bracinho': 'maozinha', 'coxa': 'coxa', 'placa': 'coxa', 'joelho': 'coxa' if Y < 352 else 'canela', 'canela': 'canela', 'panturrilha': 'canela'}.get(nome) or ('quadril' if Y > 230 else 'tronco')
    if parte in ('ante', 'ante2'): return ('antebraco' if nome == 'ante' else 'mao') + parte[4:]
    if parte == 'cabeca': return 'tronco' if nome == 'pescoco' and Y > 120 else 'cabeca'
    if parte == 'juba': return 'cabeca' if z > -38 and a + max(0, Y - 60) < 170 else 'juba1' if Y < 165 else 'juba2'
    if parte == 'bola': return 'asa2' if Y > 150 else 'ponta'
    return dict(maozinha='maozinha', pata='pe', sol='sol', faixa='quadril')[parte]
# ---- cores chapadas: uma cor e uma sombra por material; a sombra mora no lado de baixo e no fundo das dobras
aYz = lambda t: (abs(t.x) / K, A.chao - t.y / K, t.z / K)
def duo(c, e, y=-.38, o=.56): return lambda t: (t.cor(c), t.cor(e, (t.n[..., 1] < y) | (getattr(t, 'oc', 0) > o)), t.img)[-1]
our, verme, roxo, lilas = duo(OR, ORE), duo(VR, VRE), duo(RX, RXE), duo(LI, LIE, -.55, .50)
def corpo_(t):
    a, Y, z = aYz(t); duo(NO_, NOE)(t); f = t.n[..., 2] > .05
    t.cor(CM, t.eh('tronco', 'peito', 'barriga') & f & ((Y > 196) & (Y < 226) & (a < (226 - Y) * .34) | risco(a, Y, [(8, 128, 1), (20, 140, 3), (30, 152, .5)])))
    t.cor(CM, t.eh('braco') & f & poli(a, Y, [(52, 134), (76, 146), (58, 151), (70, 164), (46, 156)])); t.cor(CM, t.eh('bracinho') & f & (poli(a, Y, [(74, 172), (64, 184), (50, 176), (60, 172)]) | poli(a, Y, [(74, 206), (62, 218), (52, 212), (64, 204)])))
    c = I(Y, [280, 374, 414, 436], [47, 58, 67, 71]); w = I(Y, [278, 318, 346, 372, 384, 412, 430], [1, 17, 12, 2.6, 5, 5, 3]); q = t.eh('coxa', 'placa', 'joelho', 'canela') & (t.n[..., 2] > .0) & (Y > 278); t.cor(CM, q & (abs(a - c) < w)); d = abs(a - c) / 9.6 + abs(Y - 322) / 23; t.cor(PR, q & (d < 1) & (d > .50))
    return t.img
def ante_(E0, E1, C):
    e = uni(V(*E1) - V(*E0)); L = np.linalg.norm(V(*E1) - V(*E0)); G = np.linspace(0, 8, 15); esp = [(C[0] + 13 * np.cos(g + 2.4) * (1 - g / 10.5), C[1] + 13 * np.sin(g + 2.4) * (1 - g / 10.5), 2.4 - .16 * g) for g in G]
    def f(t):
        a, Y, z = aYz(t); duo(NO_, NOE)(t); s = (np.stack([a, Y, z], -1) - V(*E0)) @ e / L; t.cor(OR, t.eh('ante') & (t.n[..., 2] > .15) & risco(a, Y, esp)); t.cor(CM, t.eh('palma') & (t.n[..., 2] < .92) & (s > 1.02) & (s < 1.10)); d = t.eh('dedo'); t.cor(CM, d & (t.s > .16) & (t.s < .36)); t.cor(NOE, d & ((abs(t.s - .60) < .022) | (abs(t.s - .80) < .022))); return t.img
    return f
def maoz(t): duo(BR, BRE)(t); our_ = t.eh('punho'); t.cor(OR, our_); t.cor(ORE, our_ & (t.n[..., 1] < -.4)); return t.img
def pata_(t): duo(NO_, NOE, -.5)(t); t.cor(CM, t.eh('tendao') & (t.s < .82) & (t.oc < .42)); t.cor(CM, t.eh('dedo') & (t.s > .74) & (t.n[..., 1] > -.1)); return t.img
def cara(t):
    a, Y, z = aYz(t); duo(NO_, NOE, -.5, .7)(t); lado = I(z, [-24, 0, 20, 34, 46], [92, 104, 107.4, 110, 113.4]); cr = t.eh('cranio', 'queixo', 'bochecha', 'testa'); t.cor(CM, cr & (Y > lado) | t.eh('bochecha')); t.cor(CME, t.eh('queixo', 'cranio') & (Y > lado) & (t.n[..., 1] < -.55))
    t.cor(RX, t.eh('crista')); t.cor(RXE, t.eh('crista') & (t.oc > .5)); t.cor(OR, t.eh('testa', 'cranio') & (t.n[..., 1] > -.1) & risco(a, Y, [(2.4, 100, .5), (7, 91, 1.2), (15, 82, 2.), (26, 73, 2.), (39, 64, .6)])); t.cor(TI, cr & (z > 4) & (abs(Y - I(z, [4, 20, 34, 47], [111, 113, 113.8, 114.6])) < .75)); t.cor(TI, (z > 42) & (np.hypot((a - 3) / 1.5, (Y - 109.4) / 1.) < 1))
    n = t.eh('pescoco'); t.cor(NO_, n); t.cor(NOE, n & (t.oc > .5)); t.cor(CM, n & (t.n[..., 2] > 0) & risco(a, Y, [(5, 118, .5), (9, 128, 2.2), (13, 142, 2.6), (14, 152, .5)])); return t.img
def chi(t): d = t.n[..., 0] * np.sign(t.x) * .8 - .0 * t.v + t.n[..., 1] * (-.6 + 1.2 * t.v); t.cor(OR); t.cor(CM, d < .30); t.cor(RX, d < -.05); t.cor(RXE, d < -.75); t.cor(OR, t.v < .16 + .07 * np.cos(t.u * 6.283 * 3)); return t.img
def sol_(t): t.cor(OR); a, Y, z = aYz(t); r = np.hypot(a, Y - 176); t.cor(AM, r < 31); t.cor(ORE, r > 46); t.cor(SOL, t.eh('sol') & (r < 23)); return t.img
def bola_(t): our(t); q = t.eh('no'); t.cor(VR, q); t.cor(VRE, q & (t.n[..., 1] < -.4)); return t.img
# estrela de luz que abre do no de corda
def estrela(n, base, raio, giro=0., tom=MG):
    def f(t): t.cor(RX); t.cor(tom, t.v > .70 + .06 * np.sin(6.283 * t.u)); r = base + raio * abs(np.cos(np.pi * (n * t.u + giro))) ** 6 * (.72 + .28 * np.cos(np.pi * (3 * n * t.u + giro))); t.cor(OR, t.v < r + .035); t.cor(AM, t.v < r + .012); t.cor(CM, t.v < r); return t.img
    return f
def meio_(t): t.cor(RX); t.cor(MG, (t.u > .52) & (t.v > .20)); t.cor(CM, t.v < .16 + .20 * abs(t.u - .5)); return t.img
def raiz_(t): t.cor(RXE); t.cor(CM, abs(t.u - .5) < .24 * t.v); return t.img
def foice(t):
    w = 2 * np.pi * t.u; c = np.sin(w); fora = np.cos(w) > -.25; t.cor(RX); t.cor(MG, (abs(c) < .5) & (t.v > .5)); t.cor(PR, fora); dente = lambda k, q: abs(((t.v * k + q) % 1) - .5) * 2; t.cor(CM, fora & (c > .50 + .44 * dente(3.2, .15) ** .7) & (t.v > .04)); t.cor(CM, fora & (c < -.52 - .42 * dente(2.6, .5)) & (t.v < .6)); t.cor(CM, fora & (t.v > .86))
    d = abs(c) / .62 + abs(t.v - .70) / .125; t.cor(CM, fora & (d < 1)); t.cor(PR, fora & (d < .68)); t.cor(CM, fora & (d < .32)); t.cor(OR, abs(c) > .93); return t.img
def forro(t): t.cor(RX); t.cor(RXE, t.v < .22 + .10 * np.sin(5 * t.u)); t.cor(MG, t.v > .58 + .10 * np.cos(6.283 * t.u)); return t.img
def tira(t): c = np.sin(2 * np.pi * t.u); t.cor(RX); t.cor(RXE, t.v < .12); t.cor(MG, t.v > .56 + .16 * abs(c)); t.cor(CM, (c > .42) & (c < .42 + .5 * np.sin(np.pi * np.clip(t.v / .5, 0, 1))) & (t.v < .5)); return t.img
def losf(t): x = 2 * t.u - 1; t.cor(CM); t.cor(PR, (abs(x) < .66) & (t.v > .40 + .16 * abs(x))); d = abs(x) / .60 + abs(t.v - .27) / .17; t.cor(PR, (d < 1) & (d > .50)); t.cor(OR, d < .28); t.cor(OR, (abs(x) > .80) | (t.v > .93)); return t.img
def lost(t): x = 2 * t.u - 1; t.cor(PR); t.cor(MG, t.v > .84); d = abs(x) / .80 + abs(t.v - .40) / .36; t.cor(CM, d < 1); t.cor(PR, d < .64); t.cor(CM, d < .30); return t.img
def lost2(t): t.cor(RX); t.cor(MG, t.v > .62 + .1 * abs(2 * t.u - 1)); return t.img
def pingo(c, C0):
    def f(t): x, y = abs(t.x / K - C0[0]), abs(A.chao - t.y / K - C0[1]); t.cor(c); t.cor(OR, (t.v > .42) & (t.v < .58)); t.cor(OR, (x / 2.6 + y / 17 < 1) | (x / 8 + y / 4.4 < 1)); t.cor(AM, x / 2.4 + y / 5 < 1); return t.img
    return f
PINTA = dict(corpo=(corpo_, 1.3), ante=(ante_((118, 148, 24), (212, 128, 62), (167, 138)), 1.2), ante2=(ante_((118, 202, 16), (200, 246, 50), (161, 224)), 1.2), maozinha=(maoz, 1.1), pata=(pata_, 1.), cabeca=(cara, 2.3), juba=(lilas, .7), sol=(sol_, 1.3), faixa=(verme, .7), bola=(bola_, .8))
u1 = lambda o, f, d=1.: (o, (), f, d); FO = dict(bracel=u1('antebraco', our, .42), bracel2=u1('antebraco2', our, .42), garra=u1('mao', our, .45), garra2_=u1('mao2', our, .45), garrap=u1('pe', our, .4), torn=u1('canela', our, .42), corda=u1('pe', verme, .42), chifre=u1('cabeca', chi, 1.6), faixa=u1('quadril', verme, .42), vara=u1('ponta', our, .45),
    alto=u1('ponta', estrela(2, .36, .56, .0), 1.4), alto_v=u1('ponta', our, .4), meio=u1('ponta', meio_, 1.1), meio_v=u1('ponta', our, .4), raiz=u1('asa', raiz_, .9), raiz_v=u1('asa', our, .4), baixo=u1('asa2', estrela(2, .36, .46, .0), 1.4), baixo_v=u1('asa2', roxo, .5), baixo_v0=u1('asa2', our, .42), forro=(['aba', 'aba2'], (.45,), forro, 1.1), foice=(['aba', 'aba2'], (.45,), foice, 1.7), tira=u1('fita1', tira, 1.1),
    frente=u1('pano', roxo, .8), frente_v=u1('pano', our, .4), losf=u1('pano', losf, 2.2), lost=u1('fita1', lost, 1.5), lost2_=u1('fita1', lost2, .9), tranca=(['cauda1', 'cauda2', 'cauda3'], (.36, .74), roxo, .42), trancb=(['cauda1', 'cauda2', 'cauda3'], (.36, .74), our, .42), nopingo=u1('pingos', verme, .42), conta=u1('pingos', our, .42), pinga=u1('pingos', pingo(CM, (152, 448)), 1.6), pingb=u1('pingos', pingo(PR, (184, 442)), 1.6))
PL = A.monta(m, uc.TRI, osso, PINTA, FO)
# ---- movimento: abre os quatro bracos, junta o eclipse e fecha as garras de cima para baixo
cs, fs = repouso(m); B2 = lambda y, z, x=0: {**par('braco2', x, y, z), **par('antebraco2', 0, y * .8, 0)}
def eclipse(Z, pn):
    arma = {**dois(m, (.86, .10, -.50), (.80, .42, -.20)), **pes((.10, 0, .10, 0), (.12, 0, -.24, 8)), 'baixa': .16, 'leva': -.05, 'tronco': (-14, 0, 0), 'cabeca': (10, 0, 0), **B2(26, 38), **par('asa', 0, 14, 20), **par('asa2', 0, 10, 14), 'sol': (0, 0, -50), 'cauda1': (10, 0, 0)}
    bate = {**dois(m, (.80, .16, .62), (.10, -.12, .98)), **pes((.10, 0, .40, 0), (.12, 0, -.42, 22)), 'baixa': .24, 'leva': .11, 'tronco': (16, 0, 0), 'cabeca': (-12, 0, 0), **B2(-40, -14), **par('asa', 0, -22, -18), **par('asa2', 0, -16, -12), 'sol': (0, 0, 130), 'cauda1': (-12, 0, 0)}
    return cena((0, Z), (.26, arma), (.38, {**arma, 'baixa': .22, 'tronco': (-17, 0, 0), 'sol': (0, 0, -80)}), (.47, bate, 'bate'), (.60, {**bate, 'leva': .13, 'sol': (0, 0, 220)}), (.84, {**Z, 'baixa': .12, 'sol': (0, 0, 340)}), (1, {**Z, 'sol': (0, 0, 360)}))
anima_bipede(m, (cs, fs), 'pesado', 'joelho', passo=20, pesado=.4, cenas=dict(ataque=eclipse), troca=dict(vitoria=lambda f: {**dois(m, (.86, .42, .15), (.70, .70, .20)), **B2(0, 30), **par('asa', 0, 0, 10 * S(f, 2)), **par('asa2', 0, 0, 8 * S(f, 2, .1))}, queda=cede(m, cs, fs, (.90, -.35, .10), (.80, -.50, .30), -14)), tempos=dict(espera=2.8, andar=1., ataque=1.5), mexe={'asa': (0, 5, 4), 'ponta': (0, 3, 3), 'asa2': (0, 5, 4), 'braco2': (2, 2, 4), 'antebraco2': (0, 4, 2), 'maozinha': (1, 2, 0), 'aba': (3, 0, 3), 'aba2': (4, 0, 4), 'pano': (3, 0, 0), 'fita1': (3, 0, 2), 'juba1': (2, 0, 2), 'juba2': (3, 0, 3), 'cauda1': (2, 0, 3), 'cauda2': (2, 4, 3), 'cauda3': (3, 5, 4), 'pingos': (5, 0, 5)})
rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 24, 7.4 * K, 4.0 * K
def frente(a, Y):                                                          # pele da cabeca vista de frente
    Z = np.linspace(60, -10, 400); q = np.array([p(a, Y, z) for z in Z]); d = PL['cabeca'].campo(q); return q[np.argmax(d < 0)]
o_ = V(12.6, 96.5, 0); OC = V(*frente(*o_[:2])); q_ = [V(*frente(a, Y)) for a, Y in ((16.5, 95), (9, 98.5), (12.4, 93.6), (13., 99.4))]; NO = uni(np.cross(q_[0] - q_[1], q_[2] - q_[3])); NO = uni((NO if NO[2] > 0 else -NO) * V(.62, .5, 1.35)); OC = OC + NO * max(0, max((q - OC) @ NO for q in q_)); print('olho', OC, NO)
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, 'ffd21a', _NO[0], '160a26', (-.02, .0012, .0022, .0032, .0040))
MED = rv.medidas('umbrasol', OC, NO, KO, iris=[[255, 240, 120], [255, 206, 30], [230, 140, 20]], longe=5.4); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 14, .0040)
CARAS = rv.caras(dict(abre=1.5, bravo=1., pupila=.35, boca=0, sorriso=0), bravo=dict(bravo=1.4), assustado=dict(bravo=0, abre=1.9), triste=dict(bravo=.1), animado=dict(bravo=.4), dormindo=dict(arco=.2))
for c_ in CARAS.values(): c_['boca'] = 0; c_['pupila'] = .35      # a boca da arte e so um traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
