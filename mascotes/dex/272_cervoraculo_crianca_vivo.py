"""272 Cervoraculo, crianca: filhote de cervo creme de dobradura, pernas finas, olhos roxos, gola verde em V, galhada de bambu com duas bandeirolas de papel que levam um olho pintado, rabo de tranca verde com folha de duas pontas. A boca e so um traco: nao abre.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=701)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from anima import cena, S
from vivo import *
from canino_vivo import corpo, perna
from voo import poli, molde, anima_voa
import rosto_vivo as rv
def fio(m, o, L, r, cor, par=True, n=8, fecha_=False):
    """Cordao sem torcao: a frente do anel e a normal do plano da curva."""
    P = np.array([tuple(q) for q in L], float); T = np.gradient(P, axis=0)
    if fecha_: T[0] = T[-1] = P[1] - P[-2]
    T = uni(T); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]; r = np.broadcast_to(r, len(P)); m.tubo(o, [(*q, w, w) for q, w in zip(P, r)], cor, n, tuple(f), par, .8, livre=not par, tang=T, corte=C, tampa=not fecha_)
from potro import casco
_CR, _VD, _OU, _CS = ('fdeedd', 'cdb4a4'), ('5a9a62', '2f6040'), ('f2bc78', 'c48a48'), ('3a383e', '232228')
creme, verde, ouro, casc = (dupla(*c) for c in (_CR, _VD, _OU, _CS)); CR, CRE, VD, VDE, OU, OUE, TINTA, RX, LIN = map(c1, (*_CR, *_VD, *_OU, '26242a', '6a3888', '8c766a'))
R = Regua(.0028, 1000, 507); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Cervoraculo crianca', (1024, 1024), 15000, min_tri=300); SV = lambda L, n=2: suave(np.array(L, float), n)
quadrupede(m, p(0, 1072, 308), p(0, 975, 308), p(0, 945, 262), p(22, 948, 312), p(21, 943.5, 392), p(20, 945, 474), p(28, 1072, 318), p(38, 1104, 388), p(38, 1104, 472))
m.osso('orelha', 'cabeca', p(26, 958, 166), True); m.osso('galho', 'cabeca', p(14, 950, 156), True); m.osso('cauda1', 'quadril', p(0, 1088, 286)); m.osso('cauda2', 'cauda1', p(0, 1166, 222))
# ---- corpo e pescoco
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.45) | poli(X, Y, [(966, 318), (1030, 296), (1024, 316), (1030, 332), (966, 344)]) & (a > 14)); t.cor(CRE, (X > 1086) & (Y > 300) & (abs(a - 16) < 5))
    for A_, B_ in (((952, 296), (930, 318)), ((930, 318), (938, 342)), ((972, 292), (985, 308)), ((985, 308), (976, 336)), ((1030, 316), (1062, 291)), ((1062, 291), (1088, 309)), ((1030, 316), (1044, 340))): t.cor(LIN, (a > 12) & (linha(X, Y, *A_, *B_) < .8) & (X > min(A_[0], B_[0]) - .5) & (X < max(A_[0], B_[0]) + .5) & (Y > min(A_[1], B_[1]) - .5) & (Y < max(A_[1], B_[1]) + .5))
    return t.img
corpo(m, R, [(1100, 306, 1100, 306, 0), (1093, 290, 1097, 328, 21 * K), (1076, 280, 1080, 346, 35 * K), (1045, 277, 1045, 342, 37 * K), (1010, 281, 1010, 344, 36 * K), (975, 281, 972, 348, 39 * K), (945, 278, 940, 346, 37 * K), (917, 284, 919, 328, 25 * K), (904, 306, 904, 306, 0)], (2.2, 4.), (30, 31), pele, 1.5)
def pesc(t): Y, a = R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (t.n[..., 2] > .2) & (Y < 226 - .8 * a) | (t.n[..., 2] < -.3) & (Y < 250)); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for Y, X, a, b in ((296, 942, 27, 30), (275, 939, 24, 27), (252, 937, 20, 23), (230, 938, 17.5, 20), (210, 940, 17, 19.5), (190, 942, 18, 21))], pesc, 12, livre=True, tampa=False, dens=1.4)
# ---- cabeca
HX, HW, HT, HB = (970, 968, 956, 940, 925, 910, 895, 884, 876, 872, 871), (0, 13, 23.5, 27, 25, 19, 13.5, 10.5, 8, 4.5, 0), (170, 161, 152, 149.5, 153, 160.5, 169.5, 175, 178, 180.5, 184), (188, 197, 204, 206, 204, 199, 196, 195, 193.5, 190, 187)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, (Y > 201) & (X > 900) & (X < 950)); t.cor(TINTA, (abs(Y - 192.6 - .16 * (X - 876)) < .75) & (X < 887)); t.cor(TINTA, (X < 884) & (Y < 185.5) & (a < 7 - .85 * (Y - 178)) & (Y > 178)); return t.img
linha = lambda a, Y, a0, Y0, a1, Y1: abs((a - a0) * (Y1 - Y0) - (Y - Y0) * (a1 - a0)) / np.hypot(a1 - a0, Y1 - Y0)
molde(m, 'cabeca', [[p(w * abs(np.sin(q)) ** .9, X, (yt + yb) / 2 - (yb - yt) / 2 * np.cos(q)) for q in np.radians(np.linspace(0, 180, 13))] for X, w, yt, yb in zip(HX, HW, HT, HB)], cara, 3.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
lamina(m, 'cabeca', [(*p(18, 952, 182), 8 * K), (*p(30, 966, 187), 7 * K), (*p(46, 984, 191), .4 * K)], 4 * K, lambda t: (t.cor(CR), t.cor(CRE, t.c > .5), t.img)[-1], (.6, .3, .7), .010, True, 1.8)
# ---- orelhas de folha dobrada
def ore(t): t.cor(CR); t.cor(CRE, (t.r > .34) & (t.r < .60) & (t.c < .9)); return t.img
UP, RG, LO = [(24, 956, 160), (42, 972, 150), (62, 990, 137), (82, 1008, 133), (101, 1026, 130)], [(26, 952, 166), (44, 962, 162), (64, 978, 150), (84, 1002, 140), (101.4, 1026, 130.5)], [(26, 958, 172), (44, 972, 175), (64, 988, 173), (82, 1006, 156), (101.8, 1026, 131)]
G = chapa(m, 'orelha', [[p(*q) for q in L] for L in (UP, [tuple((np.array(a) + b) / 2) for a, b in zip(UP, RG)], RG, [tuple((np.array(a) + b) / 2) for a, b in zip(RG, LO)], LO)], 3 * K, ore, (.6, 0, 1), True, 1.8); forro(m, 'orelha', G, (.6, 0, 1), 4.5 * K, creme)
# ---- galhada de bambu com bandeirolas de olho
GA, GB, GC = V(14, 948, 160), V(26, 966, 114), V(31, 970, 109); u = lambda f: p(*(GA + (GB - GA) * f)); m.tubo('galho', [(*u(f), r * K, r * K) for f, r in ((0, 5.4), (1, 5.2))], ouro, 10, (0, 0, 1), True)
eg = uni(V(*u(1)) - V(*u(0)))
for f in (.36, .98): m.tubo('galho', [(*(V(*u(f)) + eg * h * K), r * K, r * K) for h, r in ((-4.5, 6), (-3, 8), (3, 8), (4.5, 6))], ouro, 10, (0, 0, 1), True, tang=[tuple(eg)] * 4)
FP = [V(29, 968, 111), V(69, 990, 58), V(125, 1022, 99)]
def band(t):
    a, Y = abs(t.x) / K, R.Y(t.y); u_, v_ = a - 77, Y - 89; q = lambda W, H: abs(v_) < H * (1 - np.clip(abs(u_) / W, 0, 1) ** 1.7); t.cor(CR); t.cor(CRE, (linha(a, Y, 29, 111, 125, 99) < 2.6) | (a < 42)); t.cor(TINTA, q(25, 11.5)); t.cor(CR, q(19.5, 7.6)); r = np.hypot(u_, v_); w = q(19.5, 7.6) ; t.cor(TINTA, w & (r < 8.2)); t.cor(RX, w & (r < 7)); t.cor(TINTA, w & (r < 3)); t.cor(CR, np.hypot(u_ + 2.4, v_ + 2.8) < 1.5); return t.img
G = chapa(m, 'galho', [[p(*((FP[0] * (1 - s) + FP[2] * s) * (1 - r) + FP[1] * r)) for s in np.linspace(0, 1, 5)] for r in (0, .33, .66, .97)], 2.4 * K, band, (.4, 0, 1), True, 4.); forro(m, 'galho', G, (.4, 0, 1), 3.6 * K, creme)
for q in FP: elip(m, 'galho', p(*q), (5 * K,) * 3, ouro, True, 9)
# ---- gola verde em V, com ponta nas costas
GG = np.linspace(-180, 180, 25); it = lambda g, *v: float(np.interp(abs(g), (0, 25, 55, 85, 115, 145, 180), v))
def gol(t): t.cor(VD); t.cor(VDE, (t.r > .86) & (abs(t.c - .5) > .04)); return t.img
G = chapa(m, 'tronco', [[(lambda s: p((it(g, 0, 17, 40, 50, 47, 30, 0) * (1 - r) + it(g, 0, 19, 38, 44, 41, 26, 0) * r) * s, it(g, 898, 902, 918, 944, 966, 982, 988) * (1 - r) + it(g, 896, 900, 914, 942, 964, 978, 984) * r, it(g, 286, 274, 261, 253, 249, 249, 250) * (1 - r) + it(g, 309, 298, 284, 276, 272, 273, 276) * r - 0))(1 if g > 0 else -1) for g in GG] for r in (0, .33, .67, 1)], 4 * K, gol, (0, 0, 1), False, 1.8)
G_ = np.array(G); forro(m, 'tronco', G_, (0, 0, 1), 6 * K, lambda t: t.cor(VDE).img, False)
lamina(m, 'tronco', [(*p(0, 978, 274), 16 * K), (*p(0, 1002, 278.5), 9 * K), (*p(0, 1034, 276), .4 * K)], 4 * K, verde, (0, 1, 0), .004, False, 1.6)
# ---- pernas finas e cascos
def per(t): t.cor(CR); t.cor(CRE, (t.n[..., 0] * np.sign(t.x) < -.62) & (R.Y(t.y) < 470)); return t.img
def membro(os_, L, J): perna(m, R, os_, [(a * K, X, Y, u * K, v * K) for a, X, Y, u, v in L], J, per, 1.6, 10)
membro(('braco', 'antebraco', 'mao'), [(20, 948, 296, 16, 22), (24, 946, 326, 15, 18), (22, 947, 360, 9.4, 11), (21, 947, 390, 9.8, 11), (20.5, 948, 414, 6.6, 7.6), (20, 947, 446, 6, 6.8), (20, 946, 470, 8.2, 9.2), (20, 943, 488, 7.4, 8.4)], (392, 474)); membro(('coxa', 'canela', 'pe'), [(22, 1068, 298, 18, 27), (31, 1074, 326, 18, 25), (35, 1086, 354, 13.5, 17), (38, 1105, 384, 9.8, 12.4), (38, 1106, 410, 6.8, 7.8), (38, 1103, 444, 6, 6.8), (38, 1105, 468, 8.2, 9.2), (38, 1101, 488, 7.4, 8.4)], (388, 472))
def cas(t): t.cor(c1(_CS[0])); t.cor(c1('8a7a78'), (abs((t.u + .5) % 1 - .5) < .02)); return t.img
casco(m, R, 'mao', 20 * K, 941, 485, 507, (11.5 * K, 13.5 * K), cas, 3 * K); casco(m, R, 'pe', 38 * K, 1099, 485, 507, (11.5 * K, 13.5 * K), cas, 3 * K)
# ---- rabo de tranca, no e folha
Q = SV([(0, 1086, 288), (0, 1106, 281), (0, 1128, 274), (0, 1146, 258), (0, 1156, 236), (0, 1160, 226)], 3); P = np.array([p(*q) for q in Q]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; Tg = uni(np.gradient(P, axis=0)); n = 10
fio(m, 'cauda1', [p(*q) for q in Q[::2]], 3.6 * K, lambda t: t.cor(VDE).img, False, 6)
for i in range(n):
    f = s[-1] * (i + .5) / n; c = np.array([np.interp(f, s, P[:, k]) for k in range(3)]); tg = uni(np.array([np.interp(f, s, Tg[:, k]) for k in range(3)])); e = 1 if i % 2 else -1; up = uni(np.cross(tg, V(1, 0, 0))); d = uni(tg + V(e * .55, 0, 0) + up * .25 * e); m.tubo('cauda1', [(*(c + V(e * 1.8 * K, 0, 0) + d * h * K), r * K, r * K) for h, r in ((-6, 0), (-3.4, 4), (0, 5.2), (3.4, 4), (6, 0))], verde, 7, (0, 1, 0), livre=True, tampa=False, tang=[tuple(d)] * 5)
elip(m, 'cauda2', p(0, 1164, 220), (9 * K,) * 3, verde, False, 12); NF = (.80, 0, -.60)
def fol(t): t.cor(CR); t.cor(CRE, t.c > .62); return t.img
for L in ([(1161, 214, 5), (1163, 196, 11), (1172, 176, 10), (1198, 150, .4)], [(1168, 214, 5), (1178, 200, 9), (1194, 190, 9), (1220, 171, .4)]):
    q = SV(L, 2); sd = 5 if L[0][0] > 1165 else -3; G = lamina(m, 'cauda2', [(*p(sd * .4, X, Y), w * K) for X, Y, w in q], 3 * K, fol, NF, .004, False, 1.8); forro(m, 'cauda2', G, NF, 4.5 * K, fol, False)
def olho_claro(m, osso, OC, NO, A, B, giro, reto, pele_, iris, nome, longe):
    """Olho com branco nos cantos: folha da cor da pele, maior que o olho, e a abertura inteira do desenho (2A por 2B) dentro dela."""
    from vivo import eixos
    LA, AL = eixos(NO, giro); k = B / .084; s = .135 * k / A; f = lambda v: [round(float(x), 5) for x in v]
    def pinta(t):
        d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ LA / A, d @ AL / B; l = np.clip(1 - abs(u) ** 1.75, 0, 1); t.cor(c1(pele_))
        if not rv.LIMPA: w = (abs(v) < .84 * l) & (abs(u) < .92); t.cor(TINTA, abs(v) < l); t.cor(c1('fffaf2'), w); r = np.hypot((u + .15) / .5, v); t.cor(c1('%02x%02x%02x' % tuple(iris[1])), w & (r < 1)); t.cor(TINTA, w & (r < .5))
        return t.img
    amendoa(m, osso, OC + NO * .001, NO, A * 1.32, B * 1.34, giro, pele_, pele_, '1a1420', (-.022, .0015, .0028, .0042, .0050), oval=True); m.pecas[-1]['pinta'] = pinta; rente(m, OC, NO, A * 1.22, B * 1.30, giro, k, reto, .0028, oval=True); LA, AL = eixos(NO, reto)
    MED = rv.medidas(nome, OC, NO, k, iris=iris, longe=longe); MED['olho'] = [f(OC - LA * .005 * k / s + AL * .006 * k), f(NO), f(LA * s), f(AL)]; return pinta, MED
# ---- movimento
reta = lambda Z, pn, P: lambda f: {**P(), 'pos': (.010 * pn.H * S(f, 1, .1), 0, 0), 'baixa': .008 - .006 * S(f), 'tronco': (1.2 * S(f), 0, 0), 'cabeca': (-3 * S(f, 1, -.1), 5 * S(f, 1, .3), 0)}      # filhote de patas retas: agachar pouco, senao o joelho dobra
anima_quadrupede(m, 20, cenas=dict(espera=reta), nuca=.7, queda='lado', marcha='passo', mexe={'orelha': (0, 4, 4), 'galho': (1, 0, 1), 'cauda2': (0, 8, 0)}, tempos=dict(espera=2.6, andar=.95))
rv.separa_forro(m); rv.margem(m)
OC = V(*p(21, 916.5, 173)); NO = uni(V(.86, .10, .50))
pinta, MED = olho_claro(m, 'cabeca', OC, NO, 14.2 * K, 7 * K, 4, 2, _CR[0], [[150, 96, 176], [106, 54, 136], [66, 28, 92]], 'cervoraculoCrianca', 5.)
CARAS = rv.caras(dict(abre=1., bravo=.05, pupila=.8, boca=0, sorriso=0), animado=dict(abre=1.25, pupila=.95), bravo=dict(abre=.95, bravo=.8), assustado=dict(abre=1.5, pupila=.5), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # boca em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
