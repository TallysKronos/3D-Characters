"""427 Vortim, bebe Agua (linha Vortentaculo): polvinho em gota roxa com no de corda no alto, rabicho trancado de nadadeira em meia-lua, onda creme torta na testa, olhos azuis grandes com asa creme e oito bracos gordos em petala. A arte mostra a boca aberta.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=709)."""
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
from polvo import *
R = Regua(.0026, 1036, 510); K = R.k; m = Mascote('Vortim', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; TINTA, BOCA, LING = map(c1, ('1c0c22', '4a1024', 'fc7e7a'))
m.osso('corpo', None, p(0, 1030, 400)); m.osso('cabeca', 'corpo', p(0, 1030, 385)); m.osso('queixo', 'cabeca', p(0, 1012, 350)); m.osso('cauda1', 'cabeca', p(0, 1042, 192)); m.osso('cauda2', 'cauda1', p(60, 1094, 156)); m.osso('cauda3', 'cauda2', p(130, 1147, 187))
B = Bola(P, [(208, 1038, 1044, 0), (212, 1028, 1055, 13), (222, 1017, 1070, 26), (240, 999, 1088, 48), (262, 975, 1104, 69), (285, 955, 1117, 86), (308, 943, 1124, 97), (330, 938, 1124, 101), (350, 937, 1118, 99), (368, 938, 1108, 91), (384, 944, 1092, 76), (396, 960, 1072, 54), (402, 988, 1050, 26), (404, 1020, 1024, 0)])
C = Face(P, B, (359, 18, 23), 3.); OV, KO = [], 236 * K
ONDA = [tuple(q) for q in SV([(-2, 212), (-15, 244), (-31, 278), (-30, 306), (-6, 340)], 3)] + [tuple(q) for q in SV([(-6, 340), (-20, 322), (-21, 304), (-14, 288), (-2, 279), (10, 279), (14, 287), (8, 295), (-1, 299)], 3)] + [tuple(q) for q in SV([(-1, 299), (20, 302), (34, 292), (38, 274), (28, 257), (8, 252), (-12, 264)], 3)] + [(-4, 218)]
ASA = SV([(17, 350), (27, 330), (44, 317), (64, 312), (92, 303), (84, 326), (75, 347), (62, 364), (44, 370), (26, 367)], 1)
def cara(t):
    X, Y, x = R.X(t.z), R.Y(t.y), t.x / K; a = abs(x); fr = X < 1036; t.cor(RO); t.cor(ROE, (t.n[..., 1] < -.8)); t.cor(CR, fr & poli(x, Y, ONDA)); t.cor(CR, fr & poli(a, Y, [tuple(q) for q in ASA])); C.boca(t, X, Y, a, 1000, TINTA, BOCA, LING); olho_solto(t, OV, KO, '2aa6e6', '1c0c22'); return t.img
B.pele('cabeca', cara, 32, 2.8); C.tampa(lambda t: t.cor(RO).img)
# ---- oito bracos em petala
for i, L, o, g in ((1, [(16, 990, 384, 17, 14), (32, 968, 410, 32, 22), (43, 948, 440, 43, 23), (52, 932, 468, 34, 18), (58, 922, 490, 17, 10), (63, 917, 509, 0, 0)], (0, .25, 1), (.47, 74, 22)),
    (2, [(38, 1008, 382, 15, 14), (76, 1022, 400, 27, 23), (110, 1034, 421, 30, 24), (136, 1044, 446, 21, 16), (147, 1048, 475, 0, 0)], (0, .8, .7), (.50, 78, 19)), (3, [(44, 1042, 380, 14, 13), (84, 1062, 376, 21, 18), (124, 1096, 376, 21, 17), (152, 1120, 388, 14, 11), (168, 1132, 410, 0, 0)], (0, 1, .35), (.52, 80, 15)),
    (4, [(44, 1072, 376, 14, 13), (78, 1096, 356, 19, 16), (108, 1112, 336, 18, 14), (130, 1122, 326, 11, 9), (148, 1128, 340, 0, 0)], (.1, 1, .25), (.52, 80, 13))):
    comp = sum(np.hypot(*(np.array(a[:3:2]) - np.array(b[:3:2]))) for a, b in zip(L, L[1:])); T = Tenta(P, i, L, onda(comp, gancho=g, meia=max(q[3] for q in L) * 2.4), o, dens=2.2)
# ---- no do alto e rabicho
def no_(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.35); return t.img
no_redondo(P, 'cabeca', (0, 1041, 197), 16, 8.4, no_)
rabicho(P, ('cauda1', 'cauda2', 'cauda3'), [(2, 1043, 186), (10, 1052, 168), (30, 1070, 153), (54, 1088, 152), (78, 1106, 166), (98, 1122, 184), (116, 1136, 192), (132, 1149, 187)], 6.6, (74, 64), (36, 26))
anima_polvo(m, 300 * K, mexe={'cauda1': (2, 3, 3), 'cauda2': (4, 6, 0), 'cauda3': (5, 9, 4)}, tempos=dict(andar=.9))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = B.plano(45, 345); OV[0] = OV[0] + OV[1] * .6 * K; print('olho', OV)
MED = rv.medidas('vortim', OV[0], OV[1], KO, C.medida(), iris=[[140, 220, 255], [54, 170, 236], [16, 92, 170]], longe=4.4); MED['olho'] = plano(OV, 14)
CARAS = rv.caras(dict(abre=2., bravo=.35, pupila=.8, boca=1., sorriso=.3), feliz=dict(boca=1.), animado=dict(boca=1.), bravo=dict(bravo=1.3, boca=.8), assustado=dict(boca=.6, bravo=0, pupila=.6), triste=dict(bravo=0), dormindo=dict(arco=.4), ferido=dict(boca=.5))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, folga=2, tudo=True))
