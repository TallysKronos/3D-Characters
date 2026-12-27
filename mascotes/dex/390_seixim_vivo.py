"""390 Seixim, bebe Terra (linha Estratonte): anel de osso lilas com vidro verde no meio, pescoco curto e cabeca creme de filhote na frente, bolota nas costas, duas bolas de apoio, bola laranja embaixo, amarras laranja e pipa-losango na ponta do rabo. A arte mostra a boca aberta so na cara alegre: em repouso e um sorriso de traco.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=828)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from feras import *
from cenas import *
from corpos import *
from anima import cena, S
from vivo import *
from maka import Molde, risco
from canino_vivo import corpo, perna, olho_solto, plano, mecha
from potro import casco
from voo import poli, molde
from preguica import Peles, Rosto, SV
import rosto_vivo as rv
from tiras import *
_LI, _CR, _VE, _LA = ('eddcea', 'b6a0be'), ('fef4ec', 'dcc8c0'), ('b0ecc4', '70b08e'), ('f6a682', 'c87450')
lil, creme, verde, laran = (dupla(*c) for c in (_LI, _CR, _VE, _LA)); LI, LIE, CR, CRE, VE, VEE, LA, LAE, TINTA, BOCA, LING, LUZ = map(c1, (*_LI, *_CR, *_VE, *_LA, '2a1a34', '7a3038', 'ee9088', 'e2fbea'))
R = Regua(.0025, 1070, 463); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Seixim', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p
m.osso('corpo', None, p(0, 1046, 440)); m.osso('pescoco', 'corpo', p(0, 1056, 254)); m.osso('cabeca', 'pescoco', p(0, 1026, 196)); m.osso('queixo', 'cabeca', p(0, 984, 176)); m.osso('cauda1', 'corpo', p(0, 1136, 352)); m.osso('cauda2', 'cauda1', p(0, 1209, 345))
# ---- anel de osso inclinado, vidro, bolas e amarras
XR = lambda Y: I(Y, [225, 300, 395, 445], [1099, 1088, 1070, 1050]); an = lambda g: (97 * np.sin(np.radians(g)), float(XR(338 - 100 * np.cos(np.radians(g)))), 338 - 100 * np.cos(np.radians(g)))
def oss(t): t.cor(LI); t.cor(LIE, t.n[..., 1] < -.35); return t.img
P.fio('corpo', [an(g) for g in np.linspace(0, 180, 17)], 15, oss, True, 11, False)
def vid(t): X, Y, a = R.X(t.z), R.Y(t.y), t.x / K; t.cor(VE); t.cor(VEE, Y > 372 - .30 * a - .0032 * a * a); t.cor(LUZ, (X < 1075) & risco(a, Y, [(-62, 318, .6), (-56, 296, 4), (-42, 276, 4), (-26, 264, .6)])); return t.img
sem_espelho(m, 'corpo', 'pescoco', [(0, y_(338 - 93 * c), z_(float(XR(338 - 93 * c)) - 12), 90 * K * s, 56 * K * s) for c, s in ((np.cos(g), np.sin(g)) for g in np.linspace(0, np.pi, 13))], vid, 1.6, n=24)
esfera(P, 'corpo', (84, 1070, 393), 33.5, oss, True, 16, 10); esfera(P, 'corpo', (0, 1046, 440), 23, lambda t: (t.cor(LA), t.cor(LAE, t.n[..., 1] < -.4), t.img)[-1], False, 14, 9)
P.mc('corpo', [(0, 1078, 262, 13), (0, 1088, 250, 23), (0, 1096, 234, 22), (0, 1100, 216, 28), (0, 1100, 200, 25), (0, 1100, 187, 9), (0, 1100, 185, 0)], oss, 1., 14, False, 2)
for g in (60, 69): c, d = V(*p(*an(g))), uni(V(*p(*an(g + 3))) - V(*p(*an(g - 3)))); m.tubo('corpo', [(*(c + d * h * K), r * K, r * K) for h, r in ((-6.4, 14), (-5, 18.4), (-2, 20.4), (2, 20.4), (5, 18.4), (6.4, 14))], laran, 14, par=True, livre=True, tampa=False)
# ---- pescoco e cabeca de filhote
def pes_(t): t.cor(LI); g = ang(t); t.cor(LIE, (t.n[..., 1] < -.45) | (R.Y(t.y) < 200)); Y = R.Y(t.y); X = R.X(t.z); t.cor(LIE, abs(Y - 226 + .28 * (X - 1012)) < 1.1); return t.img
cobra(P, ('corpo', 'pescoco', 'cabeca'), [(0, 1070, 262, 8), (0, 1058, 256, 23), (0, 1046, 246, 26.5), (0, 1037, 230, 25), (0, 1031, 212, 23.4), (0, 1026, 194, 23), (0, 1022, 176, 20)], (.30, .72), pes_, 14)
C = Riso(P, [((0, 154, 1016), (47, 40, 41, 40, 42), 2.05), ((0, 166, 986), (33, 20, 27, 32, 44), 2.1)], 1014., 925., ([970, 1010], [166, 156]), (176, 18, 12)); C.alto = 6.5
def cara(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, t.n[..., 1] < -.86); t.cor(TINTA, (X < 990) & (np.hypot((a - 7.4 - .2 * (Y - 157)) / 1.8, (Y - 157) / 2.6) < 1)); C.boca(t, X, Y, a, 990, TINTA, BOCA, LING); return t.img
C.pele((C.costas(), 1057.4, 1054, 1046, 1034, 1022, 1010, 999, 989, 980, 972, 965, 960, 956.6, 954.6, C.ponta()), cara, 4.); C.tampa(lambda t: t.cor(CR).img)
# ---- rabo de contas e pipa-losango
esfera(P, 'corpo', (0, 1126, 350), 18, oss, False, 12, 8); esfera(P, 'cauda1', (0, 1146, 357), 12.6, oss, False, 11, 7); P.fio('cauda1', [(0, 1154, 356), (0, 1172, 347), (0, 1186, 336), (0, 1200, 336), (0, 1209, 345)], 2.4, laran, False, 6, 2); P.bola('cauda1', (0, 1208, 345), 4.6, laran, False, 7)
def pip(t): X = R.X(t.z); t.cor(CR); t.cor(VE, X > 1208); t.cor(VEE, (X > 1208) & (R.Y(t.y) > 384)); t.cor(TINTA, abs(X - 1208) < .9); return t.img
chapa(m, 'cauda2', [[p(0, 1208 + w * c, Y) for c in (-1, -.5, 0, .5, 1)] for Y, w in ((345, .3), (362, 12), (381, 25), (401, 12.6), (420, .3))], 4 * K, pip, (1, 0, 0), False, 3.)
# ---- movimento: balanca na bola laranja, recolhe o pescoco e da cabecada
fora_ = lambda k: {'pescoco': (-6 * k, 0, 0), 'cabeca': (5 * k, 0, 0)}; dentro_ = lambda k: {'pescoco': (34 * k, 0, 0), 'cabeca': (6 * k, 0, 0)}
def esp(f): a = S(f); return {'corpo': (1.4 * a, 0, 2.6 * S(f, 1, .25)), 'pescoco': (2 * S(f, 1, -.1), 3 * S(f, 1, .2), 0), 'cabeca': (-2 * S(f, 1, -.15), 5 * S(f, 1, .3), 3 * a), 'cauda1': (0, 7 * S(f, 1, -.1), 3 * a), 'cauda2': (0, 0, 0), 'salto': 0.}
Z = esp(0); H_ = 348 * K
def anda(f): h, g = pula(f, 1); return {**Z, 'corpo': (9 * h - 5 * g, 0, 9 * S(f)), 'pescoco': (-6 * h + 8 * g, 0, 0), 'cabeca': (-3 * h + 4 * g, 0, -7 * S(f)), 'cauda1': (12 * h - 6 * g, 6 * S(f), 0), 'cauda2': (14 * h, 0, 0), 'salto': .09 * H_ * h}
def vit(f): h, g = pula(f); return {**Z, 'corpo': (-5 * h + 5 * g, 360 * f * f * (3 - 2 * f), 6 * S(f) * h), 'pescoco': (-10 * h + 8 * g, 0, 0), 'cabeca': (-8 * h, 0, 8 * S(f)), 'cauda1': (18 * h, 0, 0), 'cauda2': (20 * h, 0, 0), 'salto': .20 * H_ * h}
fundo = {**Z, 'corpo': (-12, 0, 0), **dentro_(.9), 'cauda1': (-8, 0, 0)}
at = cena((0, Z), (.28, fundo), (.36, {**fundo, 'corpo': (-15, 0, 0)}), (.47, {**Z, 'corpo': (26, 0, 0), 'pos': (0, 0, .24), 'salto': .12 * H_, **fora_(1.6), 'cauda1': (24, 0, 0)}, 'cai'), (.58, {**Z, 'corpo': (18, 0, 0), 'pos': (0, 0, .32), 'pescoco': (10, 0, 0)}, 'bate'), (.76, {**Z, 'corpo': (-5, 0, 0), 'pos': (0, 0, .14)}), (1, Z))
da = cena((0, Z), (.14, {**Z, 'corpo': (-11, 0, 7), **dentro_(1.), 'cauda1': (16, 0, 0)}, 'bate'), (.36, {**Z, 'corpo': (6, 0, -6), **dentro_(.8)}), (.60, {**Z, 'corpo': (-3, 0, 3), **dentro_(.3)}), (1, Z))
C_ = {**Z, 'corpo': (0, 0, 23.5), 'pescoco': (30, 0, 12), 'cabeca': (22, 0, 16), 'cauda1': (0, 0, -14)}
qu = cena((0, Z), (.10, {**Z, 'corpo': (-9, 0, -5), 'pescoco': (-8, 0, 0), 'cabeca': (-10, 0, -8)}, 'bate'), (.28, {**Z, 'corpo': (5, 0, -13), 'cabeca': (12, 0, 6)}), (.42, {**Z, 'corpo': (0, 0, 8), 'pescoco': (8, 0, 4)}), (.56, {**C_, 'pescoco': (6, 0, 4), 'cabeca': (4, 0, 4)}, 'cai'), (.63, {**C_, 'corpo': (0, 0, 17)}, 'bate'), (.72, C_, 'cai'), (1, C_))
fecha(m, dict(espera=esp, andar=anda, ataque=at, dano=da, vitoria=vit, queda=qu), {}, {}, dict(espera=2.4, andar=.8, ataque=1.3, dano=.9, vitoria=1.5, queda=2.), {}); m.voa = True
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OC, NO = rv.pousa(m, cara, 29 * K, y_(143), 5 * K); print('olho', OC, NO); NO = uni(NO * V(.9, .4, 1)); OC = OC + NO * 1.6 * K; A, B, GIRO = 9.4 * K, 14.4 * K, -6
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '84d8aa', _CR[0], '2a1a34', (-.018, .0012, .0024, .0034, .0040), oval=True)
MED = rv.medidas('seixim', OC, NO, KO, dict(y=round(y_(176), 4), z=round(z_(957), 4), l=round(18 * K, 4), fim=round(z_(944), 4), k=.10, teto=round(y_(172), 4), pintada=0), iris=[[176, 240, 204], [116, 204, 156], [54, 132, 96]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 4, .0036, oval=True)
CARAS = rv.caras(dict(abre=2.2, bravo=0, pupila=.8, boca=0, sorriso=0), feliz=dict(boca=1., arco=1., sorriso=0), animado=dict(boca=1., sorriso=0), bravo=dict(bravo=1., boca=0, sorriso=0), assustado=dict(boca=.7, pupila=.6), piscadinha=dict(boca=.8, sorriso=0), triste=dict(boca=0), dormindo=dict(boca=0, arco=.4), desconfiado=dict(boca=0), ferido=dict(boca=.4))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
