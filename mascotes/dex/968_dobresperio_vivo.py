"""968 Dobresperio, adulto: lorde sino-catedral. Flutua dentro de uma saia de sino vinho com varetas de ouro e presas na beira, badalo creme em espigao, torres de orgao nos ombros, gola alta, barba branca, coroa de agulha com dois chifres em lamina, mangas de morcego em foice, garras compridas (uma erguida e uma baixa) e, de um lado so, a corda trancada com flores, fitas e guizo. A arte nao mostra boca.
O volume mora em dobresperio_corpo.py (medido na argila da prancha 3D); aqui ficam ossos, cores, rosto e movimento. Lorde: ate 30 mil triangulos."""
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
from maka import risco
from voo import anima_voa
import rosto_vivo as rv
import dobresperio_corpo as dc
A = dc.A; K = A.U; p = lambda a, Y, z: tuple(A.p(a, Y, z)); I = np.interp; _BR = ('fbf6f8', 'cbb6d4')
VI, VIE, RX, RXE, OU, OUE, CR, CRE, BR, BRE, DEN, DENC, TI, G0, G1, G2, VD, VDE, LA, LAE, VM, VME = map(c1, ('a01250', '640a34', '472268', '29103f', 'f6b832', 'bb731c', 'fcebcf', 'd8b490', *_BR, '3c0a2a', '72103e', '160a1c', 'ffb4ee', 'f04ccc', 'ac1688', '12867e', '0a4c52', 'f58a2a', 'b8541a', 'd8202e', '8e101e'))
m = Mascote('Dobresperio', (1024, 1024), 30000, min_tri=300)
for n_, pai, c in (('quadril', None, (0, 204, 2)), ('tronco', 'quadril', (0, 190, 2)), ('cabeca', 'tronco', (0, 118, -6)), ('barba1', 'cabeca', (0, 122, 18)), ('saia', 'quadril', (0, 200, 2)), ('badalo', 'saia', (0, 300, -4)), ('laco', 'tronco', (106, 136, -18)), ('guizo', 'laco', (186, 178, -46)),
    ('bracoE', 'tronco', (48, 142, -4)), ('anteE', 'bracoE', (97, 184, 14)), ('maoE', 'anteE', (112, 224, 56)), ('mangaE', 'bracoE', (92, 170, -48)), ('bracoD', 'tronco', (-48, 142, -4)), ('anteD', 'bracoD', (-140, 150, 48)), ('maoD', 'anteD', (-150, 100, 70)), ('mangaD', 'bracoD', (-104, 168, -16))): m.osso(n_, pai, p(*c))
def osso(parte, nome, q):
    a, Y, z = q
    if parte[:5] == 'braco': s = parte[5]; return 'mao' + s if nome in ('palma', 'dedo') else ('braco' if a < (100 if s == 'E' else 135) else 'ante' if (Y < 218 if s == 'E' else Y > 108) else 'mao') + s
    if parte == 'cabeca': return 'tronco' if nome == 'pescoco' and Y > 110 else 'cabeca'
    return dict(tronco='tronco', coroa='cabeca', mangaE='bracoE', mangaD='bracoD')[parte]
# ---- cores chapadas: uma cor e uma sombra por material
aYz = lambda t: (abs(t.x) / K, A.chao - t.y / K, t.z / K)
def duo(c, e, y=-.38, o=.56): return lambda t: (t.cor(c), t.cor(e, (t.n[..., 1] < y) | (getattr(t, 'oc', 0) > o)), t.img)[-1]
vinho, roxo, our, crem, branco_, verm = duo(VI, VIE), duo(RX, RXE), duo(OU, OUE), duo(CR, CRE), duo(BR, BRE), duo(VM, VME)
def saia_(t):
    g = t.u * 360; q = (t.u * 14) % 1; y = t.v * 200; r = I(t.v, [0, .15, .5, 1], [21, 42, 88, 150]) * .01745; t.cor(VI); t.cor(VIE, (q < .24) | (q > .90))
    d = np.minimum(np.minimum(g, 360 - g), abs(g - 180)) * r; e = np.minimum(q, 1 - q) * 25.7 * r                       # lirio na frente e atras; folha ao pe das outras varetas
    t.cor(CR, risco(d, y, [(3, 168, 1), (5, 148, 4.6), (12, 131, 6), (23, 124, 5.6), (33, 131, 3), (37, 143, .5)]) | risco(d, y, [(2, 138, 1), (4, 119, 4), (10, 105, 5), (18, 101, 4.2), (25, 107, 2), (27, 115, .5)])); t.cor(CR, (d > 30) & risco(e, y, [(2, 186, 5), (7, 166, 4), (15, 150, .5)])); return t.img
def dentro_(t): q = (t.u * 14) % 1; t.cor(DENC); t.cor(DEN, (q < .5) | (t.v < .16)); return t.img
def presa_(t): t.cor(CR); t.cor(CRE, (t.n[..., 0] > .55) | (t.n[..., 1] < -.55)); return t.img
def badalo_(t): a, Y, z = aYz(t); t.cor(CR); t.cor(CRE, t.n[..., 0] > .5); f = abs(t.n[..., 2]) > .3; [t.cor(TI, f & (np.hypot(a / w, (Y - y) / (w + .5)) < 1)) for y, w in ((376, 4.4), (394, 4.2), (411, 3.8), (427, 3.3))]; return t.img
def tronco_p(t):
    a, Y, z = aYz(t); vinho(t); f = t.n[..., 2] > .05; b = t.n[..., 2] < -.1; t.cor(VIE, f & (a > 13) & (Y > 146) & (Y < 200)); t.cor(RX, t.eh('ombro') & ~f); t.cor(OU, f & (risco(a, Y, [(38, 146, 2.2), (27, 160, 2.2), (14, 169, 2.2), (0, 172, 2.2)])))
    t.cor(OU, b & ((a < 2.1) & (Y > 152) | (abs(np.hypot(a / 1.7, Y - 140) - 11) < 2))); return t.img
def lirio_(t): t.cor(VI); t.cor(OU, t.v > .74); t.cor(CR, (t.v < .70) & (abs(((t.u * 4 + .5) % 1) - .5) < .16)); return t.img
def gola_(t): t.cor(VI); q = (t.u * 7) % 1; t.cor(VIE, q < .30); t.cor(CR, (t.v > .80) & (t.v < .88)); return t.img
def cara(t):
    a, Y, z = aYz(t); t.cor(VI); t.cor(VIE, t.n[..., 1] < -.4); q = t.eh('fundo') | (z > I(Y, [84, 96, 108], [4, -2, -6])) & t.eh('cranio', 'malar', 'orbita') & (Y > 88.5 - .32 * a); t.cor(BR, q); t.cor(BRE, q & ((t.n[..., 1] < -.5) | (t.oc > .66))); t.cor(OU, t.eh('cranio', 'malar', 'orbita') & (z > -4) & (Y <= 88.5 - .32 * a)); t.cor(VIE, t.eh('pescoco')); return t.img
def barba_(t): c = np.sin(2 * np.pi * t.u); t.cor(BR); t.cor(BRE, (t.v < .24) | (c < -.55) & (t.v < .9)); return t.img
def coroa_(t):
    a, Y, z = aYz(t); g = np.degrees(np.arctan2(t.x / K, z - I(Y, [8, 24, 44, 64, 88], [-33, -26, -18, -12, -7]))); q = abs(((g / 60 + .5) % 1) - .5); t.cor(RXE); t.cor(OU, (q < .16) | (Y < 27) | (Y > 77) | (abs(Y - 46) < 2.4)); t.cor(OUE, (Y < 27) & (t.n[..., 0] > .5)); t.cor(OU, t.eh('pinaculo', 'aba')); t.cor(OUE, (Y > 60) & (t.n[..., 1] < -.4))
    f = z > -14; d = a / 5.4 + abs(Y - 70) / 10; t.cor(OU, f & (d < 1)); t.cor(G1, f & (d < .66)); t.cor(G0, f & (d < .66) & (t.x < 0)); return t.img
def chi(t):
    c, l = np.cos(2 * np.pi * t.u), np.sin(2 * np.pi * t.u); t.cor(VI); t.cor(VIE, (c < -.5) & (t.n[..., 1] < -.1)); t.cor(OU, c > .58 - .3 * t.v); w = np.sin(np.pi * np.clip((t.v - .16) / .74, 0, 1)); t.cor(CR, abs(c + .02) < .40 * w); t.cor(VI, abs(c + .02 - .16 * np.sin(t.v * 16)) < .13 * np.sin(np.pi * np.clip((t.v - .34) / .34, 0, 1))); t.cor(OU, t.v < .09); return t.img
def tubo_o(t): t.cor(CR); t.cor(CRE, abs(t.n[..., 0]) > .74); k = np.where(t.v < .52, 1, np.sqrt(np.clip(1 - ((t.v - .52) / .10) ** 2, 0, 1))); t.cor(TI, (abs(t.n[..., 2]) > .5) & (abs(t.n[..., 0]) < .46 * k) & (t.v > .30) & (t.v < .62)); return t.img
def concha_(t): t.cor(RX); t.cor(VI, ((t.u * 6) % 1) < .5); t.cor(OU, t.v > .82); return t.img
def braco_(olha):
    d = uni(V(*olha))
    def f(t): roxo(t); a, Y, z = aYz(t); o = t.n @ d; t.cor(CR, t.eh('palma') & (o > .72) & (t.s > .30) & (t.s < .92)); t.cor(CR, t.eh('dedo') & (t.s > .16) & (t.s < .46) & (o > -.1)); return t.img
    return f
def punho(t): d = abs(((t.u * 5) % 1) - .5) * 2; t.cor(RX); t.cor(CR, t.v > .10 + .22 * d); t.cor(CRE, (t.v > .10 + .22 * d) & (t.n[..., 1] < -.5)); t.cor(OU, (t.v > .56) & (t.v < .80)); t.cor(RXE, t.v > .80); return t.img
ESP = [(62 + (15 - 1.75 * g) * np.cos(g * 1.0 + 1.2), 176 + (15 - 1.75 * g) * np.sin(g * 1.0 + 1.2), 4.4 - .34 * g) for g in np.linspace(0, 7.6, 15)]
def pano_(t):
    """Asa: faixa roxa por fora, vinho por dentro, risca creme entre as duas e um arabesco em caracol."""
    b = .40 + .10 * np.sin(t.v * 7.5 + .4) - .22 * np.clip((t.v - .72) / .28, 0, 1); q = (t.v * 5 + .15 * t.u) % 1; t.cor(VI); t.cor(VIE, (q < .34) & (t.u > .5)); t.cor(RX, t.u < b); t.cor(RXE, (t.u < .16) & (t.v > .5)); w = .055 * np.sin(np.pi * np.clip((t.v - .04) / .84, 0, 1)); t.cor(CR, abs(t.u - b) < w)
    x, y = t.u * 100, t.v * 430; t.cor(CR, risco(x, y, [(44, 262, .5), (60, 232, 4), (76, 204, 6), (77, 184, 5)]) | risco(x, y, ESP)); t.cor(RXE, t.u > .965); t.cor(OU, t.u < .022); return t.img
def gancho(t): t.cor(RX); t.cor(VI, t.u > .52); t.cor(CR, abs(t.u - .54) < .07 * np.sin(np.pi * np.clip(t.v / .92, 0, 1))); t.cor(OU, t.u > .95); return t.img
def frente_p(t): q = (t.v * 3) % 1; t.cor(VI); t.cor(VIE, (q < .34) & (t.u > .4)); t.cor(RX, t.u < .34 - .2 * t.v); t.cor(CR, abs(t.u - .36 + .2 * t.v) < .045 * np.sin(np.pi * np.clip(t.v, 0, .95))); t.cor(OU, t.u > .95); return t.img
def capa_(t): c = abs(np.sin(2 * np.pi * t.u)); t.cor(VI); t.cor(CR, (t.v > .22) & (c < .34 * np.sin(np.pi * np.clip((t.v - .2) / .75, 0, 1)))); t.cor(OU, c > .84); return t.img
def fita_(t): t.cor(LA); t.cor(CR, np.sin(2 * np.pi * t.u) > .1); t.cor(LAE, t.v < .12); return t.img
def gema_(t): t.cor(G1); t.cor(G0, t.v < .5); t.cor(G2, (t.v > .5) & (t.n[..., 0] > 0)); return t.img
def guizo_(t): Y = A.chao - t.y / K; a = t.x / K - 210; t.cor(OU); t.cor(OUE, t.n[..., 1] < -.5); f = abs(t.n[..., 2]) > .25; t.cor(TI, f & ((np.hypot(a, Y - 242) < 3.2) | (abs(a) < 1.5) & (Y > 242) & (Y < 252))); return t.img
PINTA = dict(tronco=(tronco_p, 1.2), cabeca=(cara, 2.6), coroa=(coroa_, 2.2), bracoE=(braco_((.2, .75, .6)), 1.), bracoD=(braco_((0, 0, 1)), 1.), mangaE=(roxo, .8), mangaD=(roxo, .8))
u1 = lambda o, f, d=1.: (o, (), f, d); FO = dict(saia=u1('saia', saia_, 1.5), dentro=u1('saia', dentro_, .8), vareta=u1('saia', our, .42), beira=u1('saia', our, .42), cinto=u1('saia', our, .42), capuz=u1('saia', our, .45), presa=u1('saia', presa_, .6), badalo=u1('badalo', badalo_, 1.7), flange=u1('saia', our, .5), aroc=u1('tronco', our, .42), lirio=u1('tronco', lirio_, 1.1), gemat=u1('tronco', gema_, 1.2), gemas=u1('saia', gema_, 1.2), aroat=u1('tronco', our, .42), aroas=u1('saia', our, .42), gola=u1('tronco', gola_, 1.2), golab=u1('tronco', our, .42),
    barba=(['cabeca', 'barba1'], (.55,), barba_, .9), florb=u1('cabeca', our, .5), flora=u1('tronco', our, .5), chifre=u1('cabeca', chi, 2.2), concha=u1('tronco', concha_, .9), prato=u1('tronco', our, .45), tubo=u1('tronco', tubo_o, 1.9), telha=u1('tronco', our, .45), capa=u1('tronco', capa_, 1.2), cordaa=u1('laco', duo(VD, VDE), .42), cordab=u1('laco', our, .42), florv=u1('laco', verm, .5), fita=u1('laco', fita_, .8), fitag=u1('guizo', fita_, .8), elo=u1('guizo', crem, .42), guizo=u1('guizo', guizo_, 1.4), guizob=u1('guizo', duo(OUE, OUE), .4))
for s in 'ED': FO.update({'garra' + s: u1('mao' + s, presa_, .6), 'argola' + s: u1('mao' + s, our, .42), 'ouro' + s: u1('mao' + s, our, .42), 'creme' + s: u1('ante' + s, punho, 1.), 'crema' + s: u1('braco' + s, punho, 1.), 'pano' + s: (['braco' + s, 'manga' + s], (.24,), pano_, 1.6), 'frente' + s: u1('braco' + s, frente_p, 1.1)})
FO.update(ganchoE=(['bracoE', 'mangaE'], (.30,), gancho, 1.1), ganchoD=u1('anteD', gancho, 1.1), ganchoF=(['bracoD', 'mangaD'], (.30,), gancho, 1.1))
PL = A.monta(m, dc.TRI, osso, PINTA, FO)
# ---- movimento: flutua; ergue as duas garras, badala a saia para a frente e fecha as garras
def badala(Z):
    H = Z['salto']; arma = {'bracoE': (-46, 0, 34), 'anteE': (-34, 0, 0), 'maoE': (20, 0, 0), 'mangaE': (0, 0, -14), 'bracoD': (-14, 0, -12), 'maoD': (16, 0, 0), 'mangaD': (0, 0, 8), 'quadril': (12, 0, 0), 'pos': (0, 0, -.18), 'salto': H + .16, 'tronco': (-9, 0, 0), 'cabeca': (-6, 0, 0), 'saia': (10, 0, 0), 'badalo': (16, 0, 0)}
    bate = {'bracoE': (-34, -24, 4), 'anteE': (-10, 0, 0), 'maoE': (24, 0, 0), 'mangaE': (14, 10, 6), 'bracoD': (52, 14, 6), 'anteD': (34, 0, 0), 'maoD': (26, 0, 0), 'mangaD': (-24, -10, -6), 'quadril': (-20, 0, 0), 'pos': (0, 0, .30), 'salto': H + .08, 'tronco': (28, 0, 0), 'cabeca': (4, 0, 0), 'saia': (-14, 0, 0), 'badalo': (-26, 0, 0)}
    volta = {**bate, 'quadril': (-6, 0, 0), 'saia': (12, 0, 0), 'badalo': (22, 0, 0), 'salto': H + .04, 'pos': (0, 0, .22)}
    return cena((0, Z), (.26, arma), (.38, {**arma, 'salto': H + .21, 'saia': (14, 0, 0)}), (.47, bate, 'bate'), (.58, volta), (.68, {**bate, 'badalo': (-18, 0, 0), 'saia': (-8, 0, 0), 'quadril': (-14, 0, 0)}), (.84, {**Z, 'badalo': (8, 0, 0)}), (1, Z))
anima_voa(m, .10, 0, 1, golpe='mergulho', queda='costas', giro=1., deita={'quadril': (16, 0, 34), 'tronco': (44, 6, 14), 'cabeca': (12, 0, 10), 'badalo': (0, 0, -16), 'mangaE': (-46, 0, 0), 'mangaD': (-30, 0, 0), 'bracoE': (-16, 0, -10), 'bracoD': (34, 0, 14), 'anteD': (30, 0, 0)}, cenas=dict(ataque=badala), mexe={'mangaE': (3, 3, 4), 'mangaD': (3, -3, -4), 'bracoE': (3, 0, 3), 'bracoD': (3, 0, -3), 'anteE': (3, 0, 0), 'anteD': (3, 0, 0), 'maoE': (5, 0, 3), 'maoD': (6, 0, 5), 'badalo': (6, 0, 4), 'saia': (2, 0, 2), 'laco': (2, 0, 3), 'guizo': (6, 0, 7), 'barba1': (3, 0, 2)}, tempos=dict(espera=3., andar=1.4, ataque=1.6, vitoria=1.9))
rv.separa_forro(m); rv.margem(m); GIRO, A_, B_ = 26, 7.6 * K, 4.3 * K
def frente(a, Y):                                                          # pele da cabeca vista de frente
    Z = np.linspace(40, -20, 400); q = np.array([p(a, Y, z) for z in Z]); d = PL['cabeca'].campo(q); return q[np.argmax(d < 0)]
o_ = V(8.4, 94, 0); OC = V(*frente(*o_[:2])); q_ = [V(*frente(o_[0] + a, o_[1] + Y)) for a, Y in ((2.6, -1), (-2.6, 1), (0, -2), (0, 2))]; NO = uni(np.cross(q_[0] - q_[1], q_[2] - q_[3])); NO = uni((NO if NO[2] > 0 else -NO) * V(.6, .45, 1.4)); OC = OC + NO * max(0, max((q - OC) @ NO for q in q_)); print('olho', OC, NO)
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A_, B_, GIRO, 'f03ad0', '9c7cb0', '8c0a70', (-.02, .0012, .0022, .0032, .0040))
MED = rv.medidas('dobresperio', OC, NO, KO, iris=[[255, 190, 244], [244, 70, 216], [214, 30, 180]], longe=5.4); MED['olho'] = rente(m, OC, NO, A_, B_, GIRO, KO, 14, .0040)
CARAS = rv.caras(dict(abre=1.8, bravo=.6, pupila=.12, boca=0, sorriso=0), bravo=dict(bravo=1., abre=2.), assustado=dict(bravo=0, abre=2.), triste=dict(bravo=.1), animado=dict(bravo=.4), dormindo=dict(arco=.2))
for c_ in CARAS.values(): c_.update(boca=0, pupila=.10)      # a arte nao tem boca, e o olho e todo aceso
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
