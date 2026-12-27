"""988 Cotobola, adulta: fera protetora de juba em mechas, bracos enormes de la enrolada e bocarra aberta; quatro carreteis, dois no alto e dois nos flancos, ligados por um fio creme. Numero provisorio.
O volume mora em cotobola_corpo.py; cores, olho e gestos da familia em novelo_vivo.py."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from novelo_vivo import *
import cotobola_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); BOCA, BOCAE, LI, LIE, DE, DEE = map(c1, ('7a1226', '560c1e', 'ff5468', 'd02c48', 'fffaf0', 'd8c4b4'))
m = Mascote('Cotobola', (1024, 1024), 20000, min_tri=300)
quadrupede(m, p(0, 300, -120), p(0, 270, -30), p(0, 244, 108), p(94, 270, 54), p(100, 350, 92), p(98, 404, 160), p(82, 312, -100), p(90, 372, -90), p(90, 430, -76))
for n_, pai, c, q in (('queixo', 'cabeca', (0, 276, 140), False), ('juba', 'tronco', (0, 230, 20), False), ('rabo1', 'quadril', (0, 250, -160), False), ('rabo2', 'rabo1', (0, 250, -300), False), ('carra', 'tronco', (70, 200, -30), True), ('carrb', 'quadril', (60, 330, -60), True), ('rodab', 'carrb', mc.CF, True)): m.osso(n_, pai, p(*c), q)
def osso(parte, nome, q):
    a, Y, z = q
    if parte in ('cabeca', 'queixo'): return parte
    if nome == 'braco': return 'braco' if Y < 340 else 'antebraco'
    if nome == 'coxa': return 'coxa' if Y < 372 else 'canela' if Y < 424 else 'pe'
    return 'quadril' if z < -90 else 'tronco'
AM, AR, AV, AMO = (CR, CRE), (RX, RXE), (VM, VME), (ML, MLE)
def cara_(t):
    a, Y, z = t.x / K, A.chao - t.y / K, t.z / K; t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.42) | (t.oc > .58)); t.cor(ML, (a < 9 + (240 - z) * .03) & (Y < 254) & (t.n[..., 1] > -.1)); t.cor(CR, poli(a, z, [(30, 186), (44, 166), (60, 140), (44, 146), (26, 172)]) & (Y < 250)); t.cor(ES, poli(a, Y, [(12, 250), (22, 236), (44, 226), (48, 238), (38, 252), (22, 256)]) & (z > 130)); t.cor(GAE, t.eh('nariz')); t.cor(BOCA, (t.n[..., 1] < -.62) & (Y > 262) & (z > 140) & (a < 22)); return t.img
def queixo_(t): a, Y, z = t.x / K, A.chao - t.y / K, t.z / K; t.cor(RX); t.cor(RXE, t.n[..., 1] < -.35); t.cor(BOCA, (t.n[..., 1] > .45) & (z > 136)); return t.img
listra = lambda t: (t.cor(CR), t.cor(CRE, t.n[..., 1] < -.4), t.img)[-1]
FO = dict(casaco4=u1('quadril', pelo_(9, lambda g: AV if g < 10 else AR), .8), casaco3=u1('quadril', pelo_(9, lambda g: AM if 20 < g < 110 else AR, 1.6), .8), casaco2=u1('tronco', pelo_(9, lambda g: AR), .8), casaco1=u1('tronco', pelo_(9, lambda g: AM if 15 < g < 100 else AR, 1.6), .8), juba2=u1('juba', pelo_(13, lambda g: AR), .8), juba1=u1('juba', pelo_(11, lambda g: AMO if g < 40 else AR, 1.6), .8),
    creme=u1('braco', mecha_(*AM), .8), rubro=u1('braco', mecha_(*AV), .8), fitaa=u1('juba', mecha_(*AV), .7), cauda=(('rabo1', 'rabo2'), (.5,), rubro_, .8), punho1=u1('antebraco', nuvem_(A, 'punho1'), .8), punho2=u1('antebraco', nuvem_(A, 'punho2'), .8), punho3=u1('mao', nuvem_(A, 'punho3'), .9), garra=u1('mao', garra_, .8), casco=u1('pe', roxa_, .7), meia=u1('pe', nuvem_(A, 'meia'), .7), boca=u1('cabeca', duo(BOCA, BOCAE), .8), lingua=u1('queixo', duo(LI, LIE), .8), dente=u1('cabeca', duo(DE, DEE), .5), dentq=u1('queixo', duo(DE, DEE), .5),
    crista=u1('cabeca', mecha_(*AR), .9), testac=u1('cabeca', mecha_(*AM), .9), chama=u1('cabeca', mecha_(*AV), .9), barbac=u1('cabeca', mecha_(*AR), .8), barba=u1('queixo', mecha_(*AR), .8), asaa=u1('carra', mecha_(*AM), .8), asab=u1('rodab', mecha_(*AM), .8), linha=(('carra', 'tronco', 'carrb'), (.35, .70), la_, .5), linhab=u1('carra', la_, .5), **roda('carra', 'a'), **roda('rodab', 'b', True))
PL = A.monta(m, mc.TRI, osso, dict(cabeca=(cara_, 2.), queixo=(queixo_, 1.4), corpo=(roxa_, .5)), FO); EF = tuple(mc.EF)
gira = lambda g: {'rodab_E': eixo_(EF, g), 'rodab_D': eixo_((-EF[0], *EF[1:]), -g)}
anima_quadrupede(m, 16, nuca=.4, queda='barriga', marcha='passo', deitado={**par('braco', -22, 0, 12), **par('antebraco', -14), **par('mao', 30), **par('coxa', 46, 0, 26), **par('canela', -30), **par('pe', 4), 'cabeca': (-4, 8, 6)}, mexe={'juba': (1.5, 0, 1), 'rabo1': (3, 6, 0), 'rabo2': (5, 9, 0), 'carra': (3, 0, 4), 'carrb': (2, 3, 2)}, extra=dict(ataque=lambda t: {'cabeca': (float(np.interp(t, (0, .3, .5, .7, 1), (0, 0, -30, -22, 0))), 0, 0), **lados('carra', (float(np.interp(t, (0, .33, .52, .7, 1), (0, -26, 34, 20, 0))), 0, 0)), **lados('carrb', (0, float(np.interp(t, (0, .33, .52, .7, 1), (0, 16, -20, -10, 0))), 0))}, queda=lambda t: {**lados('carra', (0, 0, float(np.interp(t, (0, .4, .6, 1), (0, 6, -46, -46))))), **lados('carrb', (0, 0, float(np.interp(t, (0, .4, .6, 1), (0, 0, 10, 10)))))}), tempos=dict(espera=3.2, andar=1.4, ataque=1.4))
rv.fecha_boca(m)
# natural: baixa os dois carreteis do alto, estende os do lado e trama uma barreira curta. reacao (aliado assustado): fecha os quatro num arco, sem encostar
abre = {**lados('carra', (24, 0, -26)), **lados('carrb', (0, -34, 12)), 'tronco': (3, 0, 0), 'cabeca': (6, 0, 0), 'juba': (-3, 0, 0)}
gesto(m, 'natural', 120, (24, {**lados('carra', (-10, 0, 6)), **lados('carrb', (0, 8, 0)), 'cabeca': (-8, 0, 0)}), (44, abre), (56, {**abre, **lados('carra', (34, 14, -22)), 'cabeca': (6, 10, 0)}), (67, {**abre, **lados('carra', (40, -10, -20)), **lados('carrb', (0, -42, 14)), 'cabeca': (5, 0, 0)}), (73, {**abre, **lados('carra', (40, -10, -20)), **lados('carrb', (0, -42, 14)), 'cabeca': (3, 0, 0)}), (88, {**abre, **lados('carra', (20, 10, -16)), 'cabeca': (4, -10, 0)}), (104, {**lados('carra', (-5, 0, 3)), 'cabeca': (-3, 0, 0)}))
arco = {**lados('carra', (52, 16, -10)), **lados('carrb', (0, -84, 6)), 'tronco': (5, 0, 0), 'cabeca': (15, 0, 0), 'juba': (-5, 0, 0)}
gesto(m, 'reacao', 60, (7, {'cabeca': (-7, 12, 0), **lados('carra', (-8, 0, 4))}, 'bate'), (24, arco), (27, {**arco, 'cabeca': (16, 4, 0)}), (38, {**arco, 'cabeca': (15, -6, 0)}), (52, {**lados('carra', (4, 0, 0)), 'cabeca': (2, 0, 0)}))
rv.separa_forro(m); rv.margem(m); pinta, MED = fenda(m, A, 'cabeca', 'cotobola', 27, 246, 11, 10, 24, 14, PL=PL, solta=(.40, .4, 1.5), sobe=.010, longe=6.)
LB = float(p(0, 276, 0)[1]); MED['boca'] = dict(y=round(LB, 4), z=round(240 * K, 4), l=round(16 * K, 4), fim=round(180 * K, 4), k=.18, teto=round(LB + 4 * K, 4), pintada=0)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_n(.8, boca=dict(feliz=-.25, animado=.3, bravo=.5, triste=-.7, assustado=.2, desconfiado=-.8, piscadinha=-.3, dormindo=-.9, ferido=-.1)), folga=2))
