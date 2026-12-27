"""962 Plim, bebe Agua: sininho dourado que flutua, com escama de onda anil, laco de corda vermelha e borla; embaixo da boca do sino, a carinha de tubarao turquesa de olhos amarelos nas pontas, nadadeirinhas e a perola do badalo.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=785)."""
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
from maka import Molde, risco
from canino_vivo import corpo, perna, olho_solto, plano, mecha
from potro import casco
from voo import poli, molde, anima_voa
from preguica import Peles, SV
import rosto_vivo as rv
from tiras import *
from polvo import Bola, Face, no_redondo
from sino import *
R = Regua(.0019, 1080, 448); K = R.k; m = Mascote('Plim', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; I = np.interp
m.osso('corpo', None, p(0, 1080, 250)); m.osso('cabeca', 'corpo', p(0, 1080, 300)); m.osso('queixo', 'cabeca', p(0, 1052, 326)); m.osso('asa', 'cabeca', p(58, 1086, 352), True); m.osso('cauda1', 'corpo', p(0, 1082, 366)); m.osso('laco', 'corpo', p(0, 1106, 112)); m.osso('fita1', 'corpo', p(-46, 1104, 116))
S_ = Sino(P, 'corpo', (0, 1100, 142), (0, -1, .26), 135, 168, ck=.215, n=32)
# ---- corda: argola de pendurar, nos e borla para um lado
P.bola('corpo', (0, 1106, 118), 9, ouro, False, 12)
aro(P, 'laco', elipse_((26, 1108, 62), (22, 0, 14), (12, 0, -30), 12), 9.6, False, 9, 9)
for c, r in (((15, 1106, 104), 16), ((-14, 1106, 104), 17), ((-2, 1119, 106), 16), ((2, 1093, 99), 13)): bolota(P, 'laco', c, r)
no_redondo(P, 'fita1', (-44, 1104, 112), 20, 12, trama(1.4))
borla(P, ['fita1'], [(-54, 1102, 118, 8, 8), (-74, 1098, 130, 14, 11), (-98, 1092, 150, 20, 14), (-120, 1086, 174, 25, 17)], olha=(0, 0, 1), n=14)
# ---- cabecinha: bola com olhos nas pontas
B = Bola(P, [(282, 1070, 1090, 0), (288, 1040, 1120, 42), (300, 1018, 1140, 70), (314, 1006, 1148, 84), (328, 1000, 1150, 89), (342, 1001, 1146, 84), (355, 1010, 1134, 68), (366, 1030, 1114, 42), (373, 1060, 1092, 0)])
C = Face(P, B, (335, 26, 25), 5.)
def cara(t):
    X, Y, x = R.X(t.z), R.Y(t.y), t.x / K; a = abs(x); fr = X < 1066; t.cor(AN); t.cor(ANE, t.n[..., 1] < -.75); t.cor(TQ, fr & poli(a, Y, [(-1, 326), (-1, 306), (8, 298), (16, 284), (24, 300), (38, 306), (60, 296), (92, 300), (96, 334), (84, 346), (60, 350), (44, 334)])); q = fr & (((a / 42) ** 2.3 + ((Y - 346) / 24) ** 2) < 1); t.cor(CR, q | fr & (a < 30) & (Y > 352)); t.cor(CRE, (fr & (Y > 364)))
    C.boca(t, X, Y, a, 1040, TINTA, BOCA, LING); u = fr & (Y > C.bt(a)); t.cor(BRANCO, u & (abs(a - 15) < 4.4 - .5 * (Y - C.bt(a))) & (Y < C.bt(a) + 9)); return t.img
B.pele('cabeca', cara, 32, 2.8); C.tampa(lambda t: t.cor(CR).img)
c_, n_ = (67, 1036, 325), (.42, .02, 1)
def aro_olho(t): t.cor(TQ); t.cor(TQE, t.n[..., 1] < -.5); return t.img
esfera(P, 'cabeca', (66, 1036, 325), 28, aro_olho, True, 18, 11)
nn = uni(V(*n_)); OC = V(*p(66, 1036, 325)) + nn * 28 * K; BE = np.array([[V(*p(66, 1036, 325)) + V(np.sin(f) * np.sin(g), -np.cos(f), np.sin(f) * np.cos(g)) * 28 * K for g in np.linspace(0, 2 * np.pi, 19)] for f in np.linspace(0, np.pi, 11)]); GIRO = 0; A, B_ = 20.5 * K, 22 * K
pinta, KO, OL = amendoa(m, 'cabeca', OC, nn, A, B_, GIRO, 'ffd21a', '14b2bc', '12122c', (-.004, .004, .010, .015, .017), oval=True)
assenta(P, BE, nn, 1.3)
# ---- nadadeirinhas e perola
def nad(t): t.cor(TQ); t.cor(TQE, t.c > .55); return t.img
P.folha('asa', [(54, 1078, 350, 7), (68, 1084, 364, 14), (86, 1092, 380, 13), (100, 1098, 393, 0)], (.3, .3, 1), nad, 5, 3, True, 2.)
for Y, r in ((374, 14), (381, 11), (391, 9)): m.tubo('cauda1', [(*p(0, 1080, Y + h * r * .55), r * w * K, r * w * K) for h, w in ((-1, .6), (-.5, 1), (.5, 1), (1, .6))], ouro, 12, livre=True)
perola(P, 'cauda1', (0, 1080, 420), 25)
# ---- movimento: balanca e toca
anima_voa(m, alto=.10, bate=16, golpe='giro', giro=1., deita={'corpo': (-74, 22, 0), 'cabeca': (6, 0, 4), **par('asa', 0, 0, -10)}, mexe={'cauda1': (7, 0, 7), 'laco': (3, 0, 4), 'fita1': (5, 0, 8)}, extra=dict(vitoria=lambda f: {'corpo': (0, 0, 14 * S(f, 4))}, andar=lambda f: {'corpo': (0, 0, 7 * S(f, 2))}), tempos=dict(espera=2.4, andar=1., ataque=1.2))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m)
MED = rv.medidas('plim', OC, nn, KO, boca_(P, C), iris=IRIS, longe=4.4); MED['olho'] = OL
CARAS = rv.caras(dict(abre=2.3, bravo=.12, pupila=.62, boca=1., sorriso=.4), feliz=dict(boca=1.), animado=dict(boca=1.), bravo=dict(bravo=1.2, boca=.8), assustado=dict(boca=.6, bravo=0, pupila=.4), triste=dict(bravo=0), ferido=dict(boca=.5))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
