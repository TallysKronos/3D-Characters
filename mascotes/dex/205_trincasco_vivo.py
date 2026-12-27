"""205 Trincasco, crianca Ganchofenda: besouro de seis patas em gancho, casco em cupula roxo com ondas rosadas e faixa rosa no meio, elmo de aba com chifre claro, olhos verdes em meia-lua de moldura vermelha e duas presas curvas ao lado da boca. A arte mostra a boca aberta com lingua, por isso tem mandibula, pequena.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=750)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from feras import *
from cenas import *
from vivo import *
from canino_vivo import *
from voo import poli
_RX, _RS, _ES, _MA, _VM, _CR = ('6e4266', '4e2c4a'), ('cf9aac', 'a8748a'), ('46333c', '2e1f28'), ('a87182', '7a4e60'), ('d84462', '9c2a44'), ('f6e4dc', 'd2b8ac')
RX, RXE, RS, RSE, ES, ESE, MA, MAE, VM, VME, CR, CRE, FT, FTE, TINTA, BOCA, GOELA, LING = map(c1, (*_RX, *_RS, *_ES, *_MA, *_VM, *_CR, 'ea84bc', 'c05e98', '140a12', '8c2440', '4e1226', 'f0809a')); creme, esc = duas(CR, CRE), duas(ES, ESE)
R = Regua(.0023, 1080, 508); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Trincasco', (1024, 1024), 15000, min_tri=300)
# ---- seis patas em gancho: (a, X, Y, raio) do corpo ate a ponta
FR = [(44, 1008, 420, 12), (54, 990, 434, 13), (64, 974, 446, 14), (72, 963, 451, 19), (82, 950, 462, 21), (87, 941, 478, 17), (84, 937, 493, 10.5), (78, 938, 503, 5.5), (76, 939, 508, 0)]
ME = [(70, 1070, 416, 12), (85, 1073, 430, 13), (98, 1076, 442, 14), (108, 1078, 448, 19), (121, 1081, 460, 21), (130, 1084, 477, 17), (131, 1086, 493, 10.5), (127, 1087, 503, 5.5), (125, 1087, 508, 0)]
TR = [(50, 1134, 418, 12), (61, 1148, 432, 13), (70, 1160, 443, 14), (78, 1169, 449, 19), (89, 1182, 461, 21), (95, 1193, 478, 17), (92, 1198, 493, 10.5), (87, 1197, 503, 5.5), (85, 1196, 508, 0)]
quadrupede(m, p(0, 1100, 400), p(0, 1050, 400), p(0, 1012, 384), *[p(*L[i][:3]) for L in (FR, TR) for i in (0, 3, 5)])
for o, pai, i in (('meia', 'quadril', 0), ('meia2', 'meia', 3), ('meia3', 'meia2', 5)): m.osso(o, pai, p(*ME[i][:3]), True)
def gancho(ossos, L, n=10):
    Q = suave(np.array([(*p(*q[:3]), q[3] * K) for q in L]), 2); Q[:, 3] = np.maximum(Q[:, 3], 0); C = Q[:, :3]; T = uni(np.gradient(C, axis=0)); w = uni(np.cross(V(0, 1, 0), C[6] - C[0])); G = []; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; s /= s[-1]
    for c, t, r in zip(C, T, Q[:, 3]): l = uni(w - t * (w @ t)); f = np.cross(t, l); G.append([c + (l * np.sin(g) + f * np.cos(g)) * r for g in np.linspace(0, 2 * np.pi, n + 1)])
    a, b = degrau(s, s[4], s[7]), degrau(s, s[8], s[11]); W = np.stack([1 - a, a - b, b], -1); up = np.sign(np.cross(T[8], w)[1])
    def f(t):
        v, c = t.v, np.cos(t.u * 2 * np.pi) * up; t.cor(MA); t.cor(MAE, (v > .55) & (c < -.15)); t.cor(ES, v < .33 - .03 * c); t.cor(ESE, (v < .33) & (c < -.3)); t.cor(VM, (v > .33 - .03 * c) & (c > .15 + .10 * np.sin(v * 60)) & (v < .54 + .03 * np.sin(t.u * 25))); t.cor(MAE, v > .86); return t.img
    couro(m, [o + '_E' for o in ossos], np.array(G), np.repeat(np.clip(W, 0, 1)[:, None], n + 1, 1), f, 2., tuple(C[7]))
gancho(('braco', 'antebraco', 'mao'), FR); gancho(('meia', 'meia2', 'meia3'), ME); gancho(('coxa', 'canela', 'pe'), TR)
# ---- corpo de gomos
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(ES); t.cor(ESE, t.n[..., 1] < -.55)
    for cx, w in ((1022, 31), (1094, 30), (1152, 17)): e = ((X - cx) / w) ** 2 + ((Y - 405) / 40) ** 2; q = (a > 30) & (e < 1); t.cor(MA, q); t.cor(MAE, q & (Y > 424))
    return t.img
corpo(m, R, [(1190, 402, 1190, 402, 0), (1178, 380, 1178, 428, 48 * K), (1145, 352, 1145, 444, 78 * K), (1095, 340, 1095, 449, 90 * K), (1040, 340, 1040, 449, 88 * K), (1000, 350, 1000, 444, 74 * K), (978, 368, 978, 434, 52 * K), (972, 400, 972, 400, 0)], (2.4, 3.6), (90, 91), pele, 1.6)
# ---- casco
O1 = [(1100, 236), (1130, 256), (1135, 272), (1122, 284), (1095, 283), (1070, 287), (1050, 302), (1075, 297), (1098, 301), (1130, 317), (1155, 321), (1178, 312), (1185, 296), (1182, 278), (1165, 255), (1130, 236)]; O2 = [(1088, 347), (1104, 338), (1124, 336), (1145, 345), (1165, 358), (1185, 362), (1200, 356), (1210, 335), (1212, 318), (1236, 380), (1220, 420), (1180, 406), (1130, 390), (1137, 370), (1126, 355), (1108, 347)]
def casco_(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(RX); t.cor(RXE, t.r > .955); q = (t.u < .6) & (poli(X, Y, O1) | poli(X, Y, O2)); t.cor(RS, q); t.cor(RSE, q & (t.r > .955)); return t.img
E = [tuple(q) for q in suave(np.array([(982, 316, 356, 34), (1006, 284, 366, 78), (1045, 258, 373, 102), (1095, 248, 377, 116), (1145, 260, 387, 116), (1185, 290, 399, 103), (1210, 334, 409, 78), (1222, 378, 412, 42), (1223, 402, 408, 5)], float), 2)]
chapa(m, 'tronco', [[p(w * np.sin(g) ** .92 if g else 0, X, Yb + (Yt - Yb) * np.cos(g) if g < 1.57 else Yb) for X, Yt, Yb, w in E] for g in np.radians([0, 11, 24, 38, 52, 66, 79, 90])], 6 * K, casco_, (.4, 1, -.1), True, 1.6)
chapa(m, 'tronco', [[p(s * 14 * min(1, w / 40), X + (1.5 if X > 1200 else 0), Yt - 2.5 + 2 * s * s) for X, Yt, Yb, w in E[:-2]] for s in (-1, 0, 1)], 5 * K, lambda t: (t.cor(FT), t.cor(FTE, R.X(t.z) > 1190), t.img)[-1], (0, 1, -.2), False, 1.3)
# ---- cabeca, com mandibula pequena
y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); LB = y_(402)
Kr = rv.Cranio([rv.massa((0, y_(376), z_(978)), (78 * K, 44 * K, 43 * K, 60 * K, 62 * K)), rv.massa((0, y_(398), z_(944)), (31 * K, 14 * K, 19 * K, 35 * K, 40 * K), 2.6)], y_(398), LB, z_(934), ceu=8 * K, solda=6)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < 1000; t.cor(ES); t.cor(ESE, (t.n[..., 1] < -.5) | (X > 1016)); t.cor(VM, f & poli(a, Y, [(12, 320), (72, 320), (62, 359), (77, 362), (64, 378), (44, 389), (22, 385), (11, 372)])); t.cor(TINTA, f & (np.hypot(a - 6, Y - 382) < 2)); d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 922)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1036, 1028, 1014, 998, 980, 962, 948, 939, 932, 926, 921, 917, 913)], 2.6); m.pecas[-1]['P'][0] = p(0, 1039, 377); m.pecas[-1]['espelho'] = True; m.osso('queixo', 'cabeca', p(0, 940, 404))
def queixo(t): t.cor(ES); t.cor(ESE, t.n[..., 1] < -.6); d = (t.u < .297) & (t.z < Kr.zl - 2 * K); t.cor(BOCA, d); t.cor(GOELA, d & (R.X(t.z) > 922)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (936, 930, 924, 919, 914)], 1.7, fundo=6 * K)
m.tubo('queixo', [(*p(0, 936, 407.5), 14 * K, 2.5 * K), (*p(0, 926, 406), 15 * K, 3 * K), (*p(0, 918, 406.5), 10 * K, 2.6 * K), (*p(0, 914.5, 407), 0, 0)], lambda t: t.cor(LING).img, 9, (0, 1, 0), livre=True)
m.tubo('queixo', [(*p(15, 917, 405), 3.2 * K, 3.2 * K), (*p(15, 916.5, 396), 0, 0)], creme, 6, par=True, tampa=False)
PR = suave(np.array([(29, 942, 389, 5), (40, 944, 389, 9), (50, 942, 397, 10.5), (52, 936, 410, 10), (44, 927, 420, 8), (32, 920, 424, 5), (19, 916, 421, 0)], float), 2); PP = np.array([p(*q[:3]) for q in PR]); PT = uni(np.gradient(PP, axis=0))
m.tubo('cabeca', [(*q, max(r, 0) * K, max(r, 0) * K) for q, r in zip(PP, PR[:, 3])], creme, 10, (0, 0, 1), True, 1.4, tang=list(PT), livre=True)
# ---- elmo de aba e chifre
def elmo(t): t.cor(RX); t.cor(RXE, (t.r > .90) | (t.c < .06) | (t.c > .95)); return t.img
HT = [(0, 940, 332), (22, 946, 326), (44, 958, 324), (62, 976, 328), (76, 1000, 338), (86, 1026, 352)]; HM = [(0, 918, 352), (22, 924, 347), (44, 938, 342), (64, 960, 340), (80, 990, 344), (89, 1028, 355)]; HB = [(0, 907, 372), (13, 909, 376), (38, 925, 361), (62, 950, 350), (80, 984, 349), (90, 1030, 361)]
HC = [(0, 1012, 306), (14, 1012, 306), (30, 1014, 309), (46, 1020, 316), (62, 1030, 328), (76, 1040, 346)]; HD = [(0, 972, 312), (18, 974, 311), (38, 982, 313), (56, 996, 319), (72, 1014, 331), (83, 1034, 349)]
chapa(m, 'cabeca', [[p(*q) for q in l] for l in (suave(np.array(L, float), 2) for L in (HC, HD, HT, HM, HB))], 5 * K, elmo, (.3, 1, .6), True, 1.7)
CH = suave(np.array([(0, 952, 344, 17, 16), (0, 934, 334, 22, 21), (0, 924, 317, 18, 17), (0, 926, 300, 12.5, 12), (0, 937, 286, 7, 7), (0, 949, 278, 0, 0)], float), 2); CP = np.array([p(*q[:3]) for q in CH]); CT_ = uni(np.gradient(CP, axis=0))
m.tubo('cabeca', [(*q, max(u, 0) * K, max(v, 0) * K) for q, u, v in zip(CP, CH[:, 3], CH[:, 4])], lambda t: (t.cor(CR), t.cor(CRE, (R.Y(t.y) > 330 + .3 * abs(t.x) / K) | (t.n[..., 1] < -.6)), t.img)[-1], 12, (1, 0, 0), livre=True, tampa=False, tang=list(CT_), corte=[uni(np.cross(g, V(1, 0, 0))) for g in CT_], dens=1.6)
# ---- movimento: ergue a frente e bate a borda do casco no chao
def bate_casco(Z, pn, P):
    arma = {**P((0, .10, .10, 0), (0, .10, .10, 0), (.03, 0, .05, 0)), 'pos': (0, 0, -.03), 'baixa': .10, 'quadril': (-13, 0, 0), 'tronco': (-5, 0, 0), 'cabeca': (-12, 0, 0)}; alto = {**P((.05, .55, .25, 0), (.05, .55, .25, 0), (.03, 0, .08, 0)), 'baixa': .02, 'quadril': (-24, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (-16, 0, 0)}
    bate = {**P((.20, 0, .25, 0), (.20, 0, .25, 0), (.03, 0, .05, 0)), 'leva': .08, 'baixa': .30, 'quadril': (13, 0, 0), 'tronco': (5, 0, 0), 'cabeca': (8, 0, 0)}; quica = {**bate, 'baixa': .20, 'quadril': (7, 0, 0), 'cabeca': (-2, 0, 0)}
    return cena((0, Z), (.18, arma), (.34, alto), (.40, {**alto, 'quadril': (-26, 0, 0)}), (.48, bate, 'cai'), (.55, quica, 'bate'), (.63, bate, 'cai'), (.72, {**bate, 'baixa': .26}), (1, Z))
tripe = marcha4(.50, (.22, .22), .56, 0, 0, 6, .0, (.0, .5, .0, .5), (.08, .03), (0, 0), (4, 3), (3, 2), (0, 4))
anima_quadrupede(m, 14, nuca=.5, queda='barriga', deitado={**par('meia', 0, 0, 40), **par('braco', -6, 0, 42), **par('antebraco', 0), **par('mao', 0), **par('coxa', 6, 0, 42)}, cenas=dict(ataque=bate_casco, andar=tripe), tempos=dict(ataque=1.5, andar=.7))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = 8, 17.5 * K, 15.5 * K; OC, NO = rv.pousa(m, cara, 33 * K, y_(367), 9 * K); NO = uni(NO * V(1, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '78ecbc', 'a83450', '140a12', (-.022, .0015, .0028, .0042, .0050), oval=True)
MED = rv.medidas('trincasco', OC, NO, KO, dict(y=round(LB - .003, 4), z=round(float(Kr.ponta()), 4), l=round(24 * K, 4), fim=round(z_(934), 4), k=.1, teto=round(LB + 9 * K, 4), pintada=0), iris=[[176, 255, 220], [120, 236, 188], [60, 176, 132]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 14, sobe=.004, oval=True)
CARAS = rv.caras(dict(abre=1.5, bravo=.75, pupila=.45, sorriso=0, boca=.55), animado=dict(abre=1.7, bravo=.6, pupila=.55, sorriso=0), bravo=dict(abre=1.4, bravo=1.3, boca=.9), feliz=dict(boca=.6, sorriso=0, arco=.35), piscadinha=dict(arco=.35, sorriso=0), triste=dict(pupila=.5, boca=.1), dormindo=dict(boca=0, arco=.3), desconfiado=dict(boca=.1))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
