"""350 Ofirastro, jovem (linha Ofirante): serpente de seda em S, rubi com barriga creme, vareta de bambu correndo pelas costas com nos verdes, losangos creme de moldura, cabeca de dragao com crista creme e presas, duas velas de cana no pescoco e cordao trancado com ponta de seta.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=843)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from vivo import *
from voo import anima_rasteja, cena, par, molde, poli, onda
from maka import Molde, risco
import rosto_vivo as rv, serpente as sp
from potro import mecha as pmecha
SV = lambda L, n=2: suave(np.array(L, float), n)
_RB, _CR, _BB, _VD = ('991033', '6c0e24'), ('fdeedd', 'd6b293'), ('f2a05c', 'a06038'), ('57c481', '2c7d50')
rubi, creme, bambu, verde = (dupla(*c) for c in (_RB, _CR, _BB, _VD)); RB, RBE, CR, CRE, BB, BBE, TINTA, BOCA, GOELA, LING = map(c1, (*_RB, *_CR, *_BB, '24060e', '7a1426', '4a0a18', 'ef7f84'))
R = Regua(.0035, 1080, 571); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); I = np.interp; m = Mascote('Ofirastro', (1024, 1024), 15000, min_tri=300); M = Molde(m, R)
for o, pai, q, d in (('tronco', None, (0, 1090, 530), 0), ('pescoco1', 'tronco', (10, 1140, 418), 0), ('pescoco2', 'pescoco1', (-34, 1024, 358), 0), ('cabeca', 'pescoco2', (0, 1098, 222), 0), ('queixo', 'cabeca', (0, 1052, 240), 0), ('asa', 'pescoco2', (32, 1112, 226), 1), ('cauda1', 'tronco', (24, 1150, 398), 0), ('cauda2', 'cauda1', (18, 1184, 196), 0)): m.osso(o, pai, p(*q), bool(d))
# ---- corpo inteirico: ponta, roda no chao, volta por tras e pescoco em S
def anel_(g, rad, Y, r): g = np.radians(g); return (-32 + rad * np.sin(g), 1097 - rad * np.cos(g), Y, r)
P = [anel_(*q) for q in ((-232, 58, 560, 2), (-206, 76, 555, 13), (-180, 90, 547, 23), (-150, 95, 541, 29), (-115, 96, 538, 32), (-80, 96, 537, 33), (-45, 96, 536, 34), (-10, 96, 536, 34), (25, 97, 535, 35), (58, 98, 530, 36))] + [(63, 1112, 517, 37), (62, 1150, 494, 38), (57, 1178, 462, 38), (37, 1172, 430, 37), (6, 1134, 412, 36), (-22, 1086, 408, 35), (-38, 1045, 398, 34), (-41, 1025, 376, 33), (-32, 1028, 346, 31), (-16, 1052, 318, 29), (-4, 1084, 294, 28), (0, 1110, 268, 27), (0, 1116, 243, 26), (0, 1105, 222, 25), (0, 1086, 210, 23)]
inn = lambda q: uni(V(-(q[0] + 32), 0, (q[1] - 1097))) + V(0, .12, 0)
bar = [inn(q) for q in P[:11]] + [(-.8, .1, .55), (-.6, .1, .8), (-.35, -.35, .8), (0, -1, .3), (0, -1, .45), (.1, -.5, 1), (.1, 0, 1), (.05, .1, 1), (0, .2, 1), (0, .1, 1), (0, -.1, 1), (0, -.2, 1), (0, -.7, 1), (0, -1, .5)]
W = [(*p(*q[:3]), q[3] * K) for q in P]; c = sp.Corpo(m, ['tronco', 'pescoco1', 'pescoco2', 'cabeca'], [p(37, 1172, 430), p(-41, 1025, 376), p(0, 1112, 226)], W, bar, .06); s = lambda *q: c.perto(p(*q))
S1, S2, S3, SN = s(*P[8][:3]), s(37, 1172, 430), s(-41, 1025, 376), s(0, 1112, 226)
def pele(t):
    t.cor(RB); t.cor(RBE, t.n[..., 1] < -.35); b = t.ang < 58; t.cor(CR, b); f = (t.s * 11 + t.ang * .004) % 1; t.cor(CRE, b & (t.n[..., 1] < -.25)); t.cor(CRE, b & (f < .06)); e = (abs(t.s - S1 + .50) / .22 + abs(t.ang - 150) / 42 < 1) | (abs(t.s - S1 + 1.35) / .16 + abs(t.ang - 150) / 40 < 1); t.cor(CR, e); t.cor(CRE, e & (t.n[..., 1] < -.5)); return t.img
c.pele(pele, 14, 1.0)
def cana_(a, b, A0, A1, r, contas):
    """Vareta pela pele cujo angulo muda devagar de A0 para A1."""
    x = np.linspace(a, b, max(4, int((b - a) / .05))); k = [(q, 1.) for q in x if all(abs(q - z) > r * 1.7 for z in contas)] + [(z + d * r, e) for z in contas for d, e in ((-1.2, 1), (-.9, 1.5), (0, 1.65), (.9, 1.5), (1.2, 1))]; k.sort(); x, e = np.array(k).T; ang = I(x, np.linspace(a, b, len(A0) if A1 is None else 2), A0 if A1 is None else (A0, A1)); Q, N = c.ponto(x, ang[:, None], r * .3)
    T = uni(np.gradient(Q, axis=0)); N = uni(N - T * (N * T).sum(1)[:, None]); c._tubo(Q, np.stack([r * e, r * e], 1), N, np.cross(T, N), x, bambu, 6, .9); return lambda z: (lambda i: (Q[i], T[i]))(abs(x - z).argmin())
s0 = s(*anel_(-150, 95, 541, 0)[:3]); fim = s(0, 1116, 243); sinal = 1 if c.ponto(s(*P[7][:3]), 90)[0][0, 1] > p(0, 0, 536)[1] else -1
fio_ = cana_(s0, fim, np.array([108, 108, 110, 114, 122, 140, 165, 178, 180, 180, 180]) * sinal, None, 5.6 * K, [s(*anel_(-118, 96, 538, 0)[:3]), s(*anel_(-30, 96, 536, 0)[:3]), s(57, 1178, 462), s(-22, 1086, 408)])
def no_(z, o, r=9.): q, d = fio_(z); q = (q[0] / K, R.X(q[2]), R.Y(q[1])); M.no(o, q, d, r, verde, False, 3, .62)
no_(s(*anel_(-75, 96, 537, 0)[:3]), 'tronco'); no_(s(*anel_(52, 98, 531, 0)[:3]), 'tronco'); no_(s(6, 1134, 412), 'pescoco1'); no_(s(*anel_(-150, 95, 541, 0)[:3]) + .06, 'tronco'); no_(s(-16, 1052, 318), 'pescoco2', 8)
# ---- losangos creme com moldura de cana, colados na pele
def losa(o, s0, a0, ds, da, folga=2.4):
    """Losango curvo sobre a pele: ds em metros ao longo do corpo, da em graus."""
    G = [[c.ponto(s0 + ds * (u + v), a0 + da * (v - u), (folga + .8) * K)[0][0] for u in np.linspace(-.5, .5, 7)] for v in np.linspace(-.5, .5, 7)]; n = c.ponto(s0, a0)[1][0]
    def f(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.55); t.cor(BB, t.beira < .13 * ds + .8 * K); t.cor(BBE, t.c > .998); return t.img
    chapa(m, o, G, 2.6 * K, f, tuple(n), False, 1.8)
losa('tronco', s(*anel_(24, 97, 535, 0)[:3]), 134 * sinal, .150, 74); losa('tronco', s(62, 1150, 494), 150 * sinal, .150, 80); losa('pescoco2', s(-36, 1026, 362) + .03, 138 * sinal, .135, 80); losa('pescoco2', s(-36, 1026, 362) + .03, -138 * sinal, .135, 80); losa('tronco', s(*anel_(-108, 96, 538, 0)[:3]), 134 * sinal, .135, 70)
# ---- cordao trancado e ponta de seta
CD = SV([(26, 1150, 392), (30, 1166, 340), (28, 1172, 280), (22, 1178, 230), (19, 1184, 198), (16, 1202, 172), (12, 1209, 140), (10, 1208, 104)], 4); j = 16; M.no('cauda1', (26, 1152, 390), (.1, 1, -.3), 10, verde, False, 2); M.tranca('cauda1', CD[:j + 1], 9, (rubi, creme), 9); M.tranca('cauda2', CD[j - 1:], 9, (creme, rubi), 6); M.no('cauda2', (10, 1208, 94), (0, 1, 0), 8.2, verde, False, 3)
def seta(t): Y = R.Y(t.y); w = abs(t.c - .5) * 2; t.cor(RB); t.cor(CR, (w < .62 - .30 * abs(t.r - .5)) & (t.r > .10) & (t.r < .80)); t.cor(RB, (w < .10) & (t.r > .28) & (t.r < .62)); t.cor(RBE, t.c > .998); return t.img
def lin(Y0, Y1, w): return [p(10 + w * u * .72, 1208 - w * u * .72 + 4 * (1 - u * u), Y0 + (Y1 - Y0) * abs(u)) for u in (-1, -.66, -.33, 0, .33, .66, 1)]
chapa(m, 'cauda2', [lin(20, 24, 1.5), lin(38, 40, 15), lin(56, 57, 27), lin(68, 74, 43), lin(80, 62, 25), lin(90, 88, 6)][::1], 5 * K, seta, (-.7, 0, 1), False, 2.2)
# ---- cabeca com mandibula
LB = float(R.p(0, 0, 250)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); y_ = lambda Y: float(R.p(0, 0, Y)[1]); Kr = rv.Cranio([rv.massa((0, y_(212), z_(1064)), (35 * K, 36 * K, 34 * K, 47 * K, 44 * K)), rv.massa((0, y_(241), z_(1040)), (19 * K, 13 * K, 19.5 * K, 39.5 * K, 30 * K), 2.2)], y_(241), LB, z_(1043), ceu=5 * K, solda=6); OV = []
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(RB); t.cor(RBE, (t.n[..., 1] < -.5) & (X > 1052)); m_ = Y > I(X, [1000, 1018, 1030, 1046, 1062, 1080], [226, 231, 236, 233, 226, 219]); t.cor(CR, m_ | (Y > 225) & (X < 1018)); t.cor(CRE, m_ & (t.n[..., 1] < -.55)); t.cor(CR, risco(a, Y, [(6, 222, 1), (16, 212, 4.2), (30, 201, 4.6), (44, 196, 2)]) & (X < 1066))
    t.cor(TINTA, (X < 1016) & (np.hypot((a - 7.2) / 1.7, (Y - 239 + .8 * (a - 7.2)) / 2.8) < 1))
    if OV: d = np.stack([abs(t.x), t.y, t.z], -1) - OV[0]; u, v = d @ OV[2] / OV[4], d @ OV[3] / OV[5]; t.cor(TINTA, (abs(d @ OV[1]) < .05) & poli(u, v, [(-1.55, -.40), (-.7, .85), (.1, 1.15), (.8, 1.30), (1.9, 1.25), (1.06, .0), (.84, .42), (.4, .85), (-.4, .75)]))
    d = Kr.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (X > 1030)); return t.img
Kr.molda(m, molde, cara, [z_(X) for X in (1106, 1100, 1091, 1080, 1069, 1058, 1049, 1040, 1031, 1022, 1014)], 3.); m.pecas[-1]['P'][0] = p(0, 1108, 214); m.pecas[-1]['espelho'] = True
def queixo(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.5); d = (t.u < .297) & (t.z < Kr.zl - 2 * K); t.cor(BOCA, d); t.cor(LING, d & (abs(t.x) < 7 * K) & (R.X(t.z) < 1034)); return t.img
Kr.mandibula(m, molde, queixo, [z_(X) for X in (1045, 1038, 1030, 1022, 1014)], 2.4, fundo=4 * K)
for o, a, X, Y0, Y1, r in (('cabeca', 8.4, 1010, 247, 260, 2.4), ('cabeca', 13, 1024, 248, 255, 1.8), ('queixo', 7.4, 1014, 252, 243, 2.), ('queixo', 13, 1030, 252, 246, 1.6)): m.tubo(o, [(*p(a, X, Y0), r * K, r * K), (*p(a, X - .5, Y1), 0, 0)], dupla('fffdf4', 'e0d2b4'), 6, par=True, tampa=False)
def mj(o, L, pinta, ach=.8, par=True, n=8, dens=1.5, v=2): pmecha(m, o, R, [(a * K, X, Y, r) for a, X, Y, r in L], pinta, ach, par, n, dens, v)
mj('cabeca', [(0, 1015, 218, 3), (0, 1027, 195, 8), (0, 1048, 177, 12), (0, 1074, 166, 12), (0, 1096, 160, 7), (0, 1117, 156, 0)], creme, .8, False, 10, 1.6)
def guarda(t): t.cor(RB); t.cor(CR, R.Y(t.y) > I(R.X(t.z), [1040, 1060, 1090, 1120], [214, 206, 199, 203])); t.cor(CRE, (t.n[..., 1] < -.4) & (R.Y(t.y) > 200)); return t.img
mj('cabeca', [(24, 1048, 206, 12), (38, 1070, 197, 17), (49, 1094, 196, 12), (60, 1121, 204, 0)], guarda, .55, True, 9, 1.8); mj('cabeca', [(15, 1062, 184, 11), (24, 1086, 174, 9), (31, 1112, 158, 0)], rubi, .6); mj('cabeca', [(26, 1058, 230, 9), (36, 1078, 226, 8), (46, 1102, 224, 0)], rubi, .5)
# ---- velas de cana no pescoco
VR = SV([(26, 1114, 188), (44, 1124, 181), (64, 1138, 181), (84, 1156, 189), (104, 1178, 207), (122, 1196, 232), (134, 1208, 260)], 2); BX = SV([(35, 1088, 274), (46, 1100, 259), (61, 1118, 246), (80, 1140, 238), (99, 1162, 239), (118, 1186, 248), (134, 1208, 261)], 2)
def vela(t): t.cor(RB); z = .52 + .20 * abs(((t.c * 2.6 + .25) % 1) * 2 - 1); t.cor(CR, (t.r > z - .22) & (t.r < z + .16) & (t.c > .10) & (t.c < .86)); t.cor(RBE, (t.r < .18) & (t.c < .9)); t.cor(BB, t.r > .93); t.cor(BB, t.c < .035); return t.img
chapa(m, 'asa', [[p(*(np.array(a) * (1 - r) + np.array(b) * r + np.array((-4, 9, 0)) * np.sin(np.pi * r) * min(1, np.linalg.norm(np.array(a) - b) / 40))) for a, b in zip(VR, BX)] for r in (0, .2, .4, .6, .8, 1)], 3 * K, vela, (.4, 0, 1), True, 1.8); M.fio('asa', VR, np.linspace(5., 2.2, len(VR)), bambu, True, 7); M.fio('asa', BX, np.linspace(2.4, 1.6, len(BX)), bambu, True, 5); M.no('asa', (84, 1156, 189), np.array(p(*VR[7])) - np.array(p(*VR[5])), 8.4, verde, True, 3, .62)
# ---- movimento: fecha as velas, arma o S e estica num bote
Pz = lambda a, b, c_, z=0, y=0, **k: {'pescoco1': a, 'pescoco2': b, 'cabeca': c_, **par('asa', 0, y, z), **k}; rab = lambda a, z=0: {'cauda1': (a, 0, z), 'cauda2': (a * 1.2, 0, z)}
def bote(Z):
    arma = Pz((-10, 0, 0), (-16, 0, 0), (24, 0, 0), -26, 30, pos=(0, 0, -.06), **rab(8)); fundo = Pz((-14, 0, 0), (-24, 0, 0), (34, 0, 0), -34, 38, pos=(0, 0, -.10), **rab(14)); abre = Pz((2, 0, 0), (4, 0, 0), (-10, 0, 0), 22, -16, **rab(-6)); vai = Pz((22, 0, 0), (40, 0, 0), (-54, 0, 0), 12, 8, pos=(0, 0, .22), **rab(-28)); puxa = {**vai, 'pescoco2': (34, 6, 0), 'cabeca': (-46, -8, 6), **rab(-18)}
    return cena((0, Z), (.18, arma), (.30, fundo), (.38, abre, 'cai'), (.46, vai, 'bate'), (.60, puxa), (.82, Pz((-3, 0, 3), (-6, 0, 0), (9, 0, 0), 6, 0, **rab(6))), (1, Z))
def tomba(Z):
    leva = Pz((-10, 6, 6), (-18, 6, 6), (-10, -10, 8), 24, -14, pos=(0, 0, -.05), **rab(-12)); tonta = Pz((6, 0, -8), (12, 0, -12), (18, 0, -8), -16, 10, **rab(8, 8)); fim = {**Pz((80, 8, 4), (10, 8, 2), (-62, 10, 10), 6, 10), 'cauda1': (-14, 0, -82), 'cauda2': (0, 0, -34)}
    return cena((0, Z), (.09, leva, 'bate'), (.27, tonta), (.42, {**tonta, 'pescoco2': (14, 0, 10), **rab(4, -8)}), (.58, fim, 'cai'), (.65, {**fim, 'pescoco1': (72, 8, 4), 'cabeca': (-54, 10, 10)}, 'bate'), (.74, fim, 'cai'), (1, fim))
anima_rasteja(m, mexe={'cauda1': (2, 0, 3), 'cauda2': (3, 0, 5), 'asa': (0, 3, 4)}, cenas=dict(ataque=bote, queda=tomba), tempos=dict(ataque=1.4, andar=1.2, espera=2.6))
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = 33, 13.5 * K, 7.6 * K; OC, NO = rv.pousa(m, cara, 23 * K, y_(222.5), 3 * K); print('olho', OC, NO); NO = uni(NO * V(.8, .5, 1.1)); OV[:] = [OC, NO, *eixos(NO, GIRO), A, B]
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '3fae5e', _RB[0], '24060e', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('ofirastro', OC, NO, KO, dict(y=round(LB - .002, 4), z=round(float(Kr.ponta()), 4), l=round(12 * K, 4), fim=round(z_(1030), 4), k=.075, teto=round(LB + 5 * K, 4), pintada=0), iris=[[132, 232, 140], [66, 186, 98], [22, 98, 56]], longe=5.); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 14)
CARAS = rv.caras(dict(abre=1.6, bravo=.95, pupila=.6, boca=.4, sorriso=0), feliz=dict(boca=.5, arco=.8), animado=dict(boca=.9, bravo=.3, pupila=.85), bravo=dict(bravo=1.4, boca=1.), assustado=dict(boca=.6, bravo=0, pupila=.42), dormindo=dict(arco=.3, boca=0), triste=dict(boca=.15), ferido=dict(boca=.45), desconfiado=dict(olharX=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
