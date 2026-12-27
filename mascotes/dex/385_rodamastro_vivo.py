"""385 Rodamastro, adulto (linha Saciventim): serpente de vento em S sobre a ponta do rabo, fio creme ao longo do corpo, cabeca de dragao com tufos, espiral vermelha na bochecha, lamina creme na testa, duas velas vermelhas em laco e asinhas de vareta creme. A arte mostra a boca aberta: tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=781)."""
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
_PR, _VM, _CR = ('4c3e3e', '2c2223'), ('dc4448', '96292e'), ('fce6c6', 'dcb48c')
preto, verm, creme = (dupla(*c) for c in (_PR, _VM, _CR)); PR, PRE, VM, VME, CR, CRE, TINTA, GOELA = map(c1, (*_PR, *_VM, *_CR, '160e10', '3c1216'))
R = Regua(.0038, 1040, 520); K = R.k; y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); I = np.interp; m = Mascote('Rodamastro', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p
m.osso('base', None, p(2, 1052, 500)); m.osso('corpo1', 'base', p(-10, 1040, 484)); m.osso('corpo2', 'corpo1', p(-56, 1008, 424)); m.osso('corpo3', 'corpo2', p(-46, 1072, 364)); m.osso('cabeca', 'corpo3', p(-6, 1034, 290)); m.osso('queixo', 'cabeca', p(0, 1008, 282)); m.osso('asa', 'cabeca', p(34, 1040, 286), True)
m.osso('vela1', 'cabeca', p(-9, 1030, 220)); m.osso('vela2', 'cabeca', p(0, 1046, 215)); m.osso('cauda1', 'base', p(28, 1074, 478))
mc = lambda o, L, cor, h=.6, par=True, n=7, v=2: P.mc(o, L, cor, h, n, par, v)
# ---- corpo em S com fio creme, e o laco do rabo que nasce no caracol de apoio
def corp(t): Y = R.Y(t.y); g = ang(t); t.cor(PR); t.cor(PRE, (g < -20) & (g > -130)); w = I(Y, [300, 330, 380, 430, 465, 484], [7, 18, 33, 40, 26, 6]); t.cor(CR, abs(g - 52) < w); return t.img
cobra(P, ('corpo1', 'corpo2', 'corpo3'), [(8, 1057, 489, 3), (-6, 1042, 486, 6), (-30, 1018, 473, 10.5), (-48, 1003, 452, 14.6), (-56, 1006, 428, 18.5), (-55, 1036, 396, 21.5), (-46, 1072, 366, 23.5), (-30, 1086, 338, 25), (-14, 1072, 312, 25.5), (-4, 1044, 294, 23), (0, 1026, 284, 18)], (.36, .68), corp, 14)
def lac(t): Y = R.Y(t.y); g = ang(t); t.cor(PR); t.cor(PRE, (g < -20) & (g > -130)); w = I(Y, [396, 440, 470, 492, 500], [58, 52, 34, 40, 80]); t.cor(CR, abs(g - 40) < w); return t.img
cobra(P, ('base', 'cauda1'), [(17, 1064, 509, 1.4), (15, 1061, 514, 2.8), (4, 1049, 516, 4), (-7, 1039, 507, 4.8), (-3, 1045, 495, 5.4), (14, 1062, 485, 6.4), (40, 1085, 470, 9.4), (60, 1103, 450, 12.6), (68, 1111, 427, 13.4), (60, 1107, 407, 12.8), (42, 1092, 396, 11), (17, 1070, 401, 7.4), (-12, 1050, 423, 0)], (.36,), lac, 10)
# ---- cranio, V de creme na testa e queixada
LB = y_(282); EX = y_(270); Kr = rv.Cranio([rv.massa((0, y_(262), z_(1012)), (36 * K, 32 * K, 37 * K, 30 * K, 28 * K), 1.95), rv.massa((0, EX, z_(988)), (14 * K, 9.5 * K, 33 * K, 32 * K, 40 * K), 1.9)], EX, LB, z_(1008), ceu=4 * K, solda=7); BO = []
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(PR); t.cor(PRE, t.n[..., 1] < -.6); t.cor(TINTA, (X < 966) & (np.hypot((a - 7) / 2.4, (Y - 266) / 1.6) < 1))
    if BO:
        d = (np.stack([abs(t.x), t.y, t.z], -1) - BO[0]) / K; x, y = d @ BO[2], d @ BO[3]; q = np.hypot(x, y); o = abs(d @ BO[1]) < 7; t.cor(VM, o & (q < 11)); g = np.degrees(np.arctan2(y, x)) / 360; t.cor(PRE, o & (q > 1.4) & (q < 6.4) & (((q / 6. - g) % 1) < .32))
    d = Kr.dentro(t); t.cor(VME, d); t.cor(GOELA, d & (X > 990)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1040, 1036, 1028, 1019, 1010, 1001, 993, 985, 978, 971, 965, 960)], 3.4); m.pecas[-1]['P'][0] = p(0, 1041, 262); m.pecas[-1]['espelho'] = True
def queixo(t): t.cor(PR); t.cor(PRE, t.n[..., 1] < -.6); d = (t.u < .297) & (t.z < Kr.zl - 1.2 * K); t.cor(VME, d); t.cor(VM, d & (abs(t.x) < 10 * K) & (R.X(t.z) < 992)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (1010, 1004, 996, 988, 980, 972, 966)], 2.4, fundo=4 * K)
def lado_(X): f = Kr.fatia(z_(X)); return f[np.argmin(abs(f[:, 1] - LB) + 9 * (f[:, 0] < .001)), 0] / K
for X, h, r in ((970, 7, 2.), (980, 11, 3.), (996, 9, 2.6)): a = lado_(X) - r * 1.1; m.tubo('cabeca', [(*p(a, X, 281), r * K, r * K), (*p(a, X, 285), r * .86 * K, r * .86 * K), (*p(a - .4, X + .6, 283 + h), 0, 0)], dupla('fff6e6', 'e0cdb4'), 6, par=True, tampa=False)
# ---- tufos: de um lado sobe, do outro abre, como na frente da ficha
for q in ([(16, 1026, 240, 14), (28, 1040, 224, 11.4), (42, 1050, 209, 8), (46, 1064, 186, 0)], [(-18, 1026, 242, 15), (-46, 1038, 234, 12), (-74, 1048, 230, 8), (-95, 1060, 212, 0)]): mc('cabeca', q, lambda t: t.cor(PR).img, .62, False, 7)
for q in ([(26, 1030, 248, 12), (42, 1046, 244, 9), (54, 1058, 234, 5), (60, 1070, 216, 0)], [(28, 1032, 260, 11), (44, 1048, 260, 8), (62, 1070, 252, 0)], [(28, 1034, 272, 10), (42, 1050, 277, 6.4), (57, 1064, 277, 0)], [(8, 1034, 252, 16), (12, 1054, 256, 11), (14, 1078, 250, 0)], [(8, 1034, 272, 15), (12, 1054, 280, 10), (14, 1074, 288, 0)]): mc('cabeca', q, lambda t: t.cor(PR).img, .62)
# ---- lamina da testa e velas em laco
mc('cabeca', [(0, 974, 256, 1.6), (-1, 985, 243, 5.4), (-5, 1006, 226, 9), (-9, 1026, 200, 9.4), (-9, 1042, 158, 8.4), (-6, 1062, 116, 7), (-2, 1088, 78, 5), (3, 1158, 36, 0)], lambda t: (t.cor(CR), t.cor(CRE, t.n[..., 0] > .6), t.img)[-1], .7, False, 8)
O1 = [(-12, 1024, 236), (-81, 1004, 202), (-133, 987, 163), (-118, 995, 128), (-75, 1052, 93), (-30, 1106, 67), (20, 1138, 56), (72, 1160, 64), (104, 1170, 86), (98, 1166, 117)]; I1 = [(-10, 1028, 228), (-30, 1034, 200), (-51, 1034, 172), (-54, 1038, 144), (-40, 1070, 122), (-8, 1098, 106), (30, 1126, 92), (76, 1142, 87), (99, 1160, 97), (98, 1166, 117)]
def v1(t): t.cor(VM); t.cor(VME, (t.r > .52) & (t.c > .62) | (t.r < .24) & (t.c < .5 - t.r) | (t.r > .90)); return t.img
def v2(t): t.cor(VM); t.cor(VME, (t.r > .60) & (t.c < .30) | (t.r > .70) & (t.c > .72)); return t.img
vela(P, 'vela1', O1, I1, v1, 2.4, (0, 0, 1), False, (0, .25, .5, .75, 1), 2, 1.7, 3, verm)
O2 = [(-31, 1058, 170), (20, 1075, 148), (79, 1118, 134), (130, 1158, 143), (161, 1176, 168), (140, 1160, 202), (100, 1120, 235), (46, 1060, 253)]; I2 = [(-31, 1058, 171), (10, 1068, 166), (45, 1082, 172), (78, 1098, 188), (96, 1108, 205), (98, 1110, 222), (84, 1096, 240), (46, 1060, 254)]
vela(P, 'vela2', O2, I2, v2, 2.4, (0, 0, 1), False, (0, .25, .5, .75, 1), 9, 1.7, 3, verm)
# ---- asinhas com vareta creme
TA = SV([(32, 1040, 282), (70, 1058, 275), (118, 1092, 296), (153, 1122, 337)], 4); BA = np.array([(32, 1040, 291), (45, 1045, 291), (58, 1051, 295), (72, 1060, 302), (85, 1068, 312), (94, 1074, 310), (104, 1082, 310.5), (114, 1090, 313), (124, 1098, 317), (134, 1106, 323), (143, 1113, 329), (149, 1118, 334), (153, 1122, 338)], float)
def asi(t): t.cor(VM); t.cor(VME, (t.c > .58) & (t.r < .55)); w = .13 * np.sin(np.pi * np.clip(t.r * 1.02, 0, 1)) + .03; t.cor(CR, abs(t.c - .30 - .10 * t.r) < w); return t.img
vela(P, 'asa', TA, BA, asi, 2., (.2, .3, 1), True, (0, .25, .5, .75, 1), 0, 2., 1, verm)
# ---- movimento: pousa na ponta do rabo como mola; salto em espiral no ataque e na vitoria
def esp(f): a = S(f); return {'base': (0, 0, 1.5 * a), 'corpo1': (2 * a, 0, -2 * a), 'corpo2': (-3 * a, 0, 2 * a), 'corpo3': (2 * S(f, 1, -.1), 0, -2 * a), 'cabeca': (-2 * S(f, 1, -.1), 5 * S(f, 1, .3), 0), 'vela1': (0, 0, 2.5 * S(f, 1, .1)), 'vela2': (0, 0, -2.5 * S(f, 1, .1)), **par('asa', 0, 0, 7 * S(f, 2)), 'cauda1': (0, 0, 4 * S(f, 1, -.1)), 'salto': 0.}
Z = esp(0); H_ = 480 * K
def enc(k): return {'corpo1': (9 * k, 0, -10 * k), 'corpo2': (-22 * k, 0, 16 * k), 'corpo3': (15 * k, 0, -8 * k)}
def anda(f): h, g = pula(f, 1); return {**enc(.9 * g - .35 * h), 'base': (15 * h - 4 * g, 0, 0), 'cabeca': (-8 * h + 4 * g, 0, 0), **par('asa', 0, 0, 26 * h - 10 * g), 'vela1': (6 * h, 0, 0), 'vela2': (6 * h, 0, 0), 'cauda1': (0, 0, -8 * h), 'salto': .08 * H_ * h}
def vit(f): h, g = pula(f, 1); w = f * f * (3 - 2 * f); return {**enc(1.1 * g - .4 * h), 'base': (0, 360 * w, 0), 'cabeca': (-10 * h, 0, 5 * S(f)), **par('asa', 0, 0, 34 * h - 8 * g), 'vela1': (0, 0, 7 * h), 'vela2': (0, 0, -7 * h), 'salto': .20 * H_ * h}
fundo = {**Z, **enc(1.3), 'cabeca': (8, 0, 0), **par('asa', 0, 0, -12)}; ar = lambda y, s, z: {**Z, **enc(-.4), 'base': (14, y, 0), 'pos': (0, 0, z), 'salto': s * H_, 'cabeca': (6, 0, 0), **par('asa', 0, 0, 36), 'vela1': (0, 0, 8), 'vela2': (0, 0, -8)}
at = cena((0, Z), (.26, {**fundo, 'base': (0, -40, 0)}), (.34, {**fundo, **enc(1.5), 'base': (0, -46, 0)}), (.43, ar(90, .16, .10), 'cai'), (.51, ar(200, .22, .20), 'reto'), (.59, ar(300, .14, .30), 'reto'), (.67, {**fundo, 'base': (8, 360, 0), 'pos': (0, 0, .32)}, 'bate'), (.82, {**Z, 'base': (0, 360, 0), 'pos': (0, 0, .12)}), (1, {**Z, 'base': (0, 360, 0)}))
da = cena((0, Z), (.14, {**Z, 'base': (-8, 0, 0), 'corpo1': (-8, 0, 4), 'corpo2': (-6, 0, 4), 'cabeca': (-14, 12, 8), **par('asa', 0, 0, 30)}, 'bate'), (.34, {**Z, **enc(.8), 'cabeca': (12, 0, -6)}), (.55, {**Z, 'corpo1': (-3, 0, 2)}), (1, Z))
C_ = {**Z, 'base': (0, 0, 66), 'corpo1': (0, 0, 12), 'corpo2': (4, 0, 6), 'corpo3': (0, 0, 4), 'cabeca': (6, 0, 10), 'asa_E': (0, 0, -24), 'asa_D': (0, 0, 40), 'vela1': (0, 0, -14), 'vela2': (0, 0, 0), 'cauda1': (0, 0, -30)}
qu = cena((0, Z), (.10, {**Z, 'base': (-6, 0, -6), 'corpo2': (-6, 0, -4), 'cabeca': (-12, 0, -8)}, 'bate'), (.28, {**Z, **enc(1.1), 'base': (0, 0, 6), 'cabeca': (14, 0, 8)}), (.40, {**Z, **enc(.5), 'base': (0, 0, -8), 'cabeca': (8, 0, -8)}), (.58, C_, 'cai'), (.65, {**C_, 'base': (0, 0, 60), 'salto': .015 * H_}, 'bate'), (.74, C_, 'cai'), (1, C_))
fecha(m, dict(espera=esp, andar=anda, ataque=at, dano=da, vitoria=vit, queda=qu), {}, {}, dict(espera=2.4, andar=.9, ataque=1.4, dano=.9, vitoria=1.5, queda=2.), {}); m.voa = True      # sem quadril: dispensa o encosto automatico da queda
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); BO[:] = rv.pousa(m, cara, 30 * K, y_(277), 4 * K); BO[1] = uni(BO[1]); BO[2:] = eixos(BO[1], 0)
GIRO, A, B = 26, 11 * K, 6.6 * K; OC, NO = rv.pousa(m, cara, 18.5 * K, y_(260), 4 * K); print('olho', OC, NO); NO = uni(NO * V(.85, .3, 1)); OC = OC - NO * .5 * K
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '98ecb0', _PR[0], '140c0e', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('rodamastro', OC, NO, KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(13 * K, 4), fim=round(z_(992), 4), k=.40, teto=round(LB + 4 * K, 4), pintada=0), iris=[[190, 248, 206], [140, 232, 168], [70, 168, 110]], longe=5.); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 12)
CARAS = rv.caras(dict(abre=1.6, bravo=.9, pupila=.55, boca=.9, sorriso=0), feliz=dict(boca=.6, arco=.8), animado=dict(boca=1.1, bravo=.3), bravo=dict(bravo=1.4, boca=1.), assustado=dict(bravo=0, pupila=.35, boca=.7), triste=dict(bravo=.1, boca=.2), dormindo=dict(arco=.3, boca=0), ferido=dict(boca=.4), piscadinha=dict(boca=.7), desconfiado=dict(boca=.1))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
