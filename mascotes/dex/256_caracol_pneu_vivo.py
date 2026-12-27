"""256 Caracol e pneu, bebe: caracol laranja e creme de olho em haste e palpebra pesada, casca de pneu com faixa verde-limao, aro com vareta e no roxo de cada lado, laco com duas folhas atras. A arte mostra a boca em O: o sorriso fica numa tampa.
Medidas lidas na ficha com regua. O "perfil" da ficha e um tres quartos virado para a direita: aqui X = 2068 - X da ficha, e a cabeca foi levada para a frente da casca. Frente com centro em X=690."""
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
    T = uni(T); f = np.linalg.svd(P - P.mean(0))[2][2]; C = [uni(np.cross(t, f - t * (f @ t))) for t in T]; m.tubo(o, [(*q, r, r) for q in P], cor, n, tuple(f), par, .8, livre=not par, tang=T, corte=C, tampa=not fecha_)
_PN, _LI, _CR, _LA, _RX, _PA = ('45455c', '2f2e42'), ('c8ee22', '93b814'), ('fdefcb', 'd9b588'), ('fdae1c', 'd07a10'), ('9a28a6', '641672'), ('55526e', '3a384e')
pneu, lima, creme, lar, roxo, palp = (dupla(*c) for c in (_PN, _LI, _CR, _LA, _RX, _PA)); PN, PNE, LI, LIE, CR, CRE, LA_, LAE, TINTA, BOCA = map(c1, (*_PN, *_LI, *_CR, *_LA, '1c1420', '6e2030'))
R = Regua(.0023, 1040, 480); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Caracol e pneu', (1024, 1024), 15000, min_tri=300); SV = lambda L, n=2: suave(np.array(L, float), n)
m.osso('corpo', None, p(0, 1040, 465)); m.osso('casca', 'corpo', p(0, 1040, 440)); m.osso('cabeca', 'corpo', p(0, 960, 430)); m.osso('queixo', 'cabeca', p(0, 905, 380)); m.osso('haste', 'cabeca', p(33, 892, 348), True); m.osso('cauda1', 'casca', p(0, 1163, 400))
# ---- casca de pneu em ovo
YT = (132, 135, 142, 158, 180, 210, 250, 300, 350, 395, 425, 442, 448); WT = (0, 22, 46, 70, 90, 108, 121, 126, 117, 93, 66, 36, 0); FT = (1038, 1010, 978, 950, 928, 912, 903, 900, 910, 942, 980, 1012, 1040); BT = (1038, 1062, 1085, 1118, 1145, 1168, 1188, 1198, 1189, 1161, 1125, 1080, 1040); E = .92
g_ = lambda T, Y: np.interp(Y, YT, T); XM = 1046
def lado(X, Y, h=0.): f, b, w = g_(FT, Y), g_(BT, Y), g_(WT, Y); c = np.clip((XM - X) / (XM - f) if X < XM else (X - XM) / (b - XM), 0, 1) ** (1 / E); return p(w * max(0, 1 - c * c) ** (E / 2) + h, X, Y)
def frente(a, Y, h=0.): f, w = g_(FT, Y), g_(WT, Y); s = min(1, abs(a) / w) ** (1 / E); return p(a, XM - (XM - f) * max(0, 1 - s * s) ** (E / 2) - h, Y)
AZT = (0, 25, 45, 70, 100, 135, 155, 180); YL, YU = (226, 206, 204, 222, 224, 216, 226, 262), (194, 168, 164, 184, 186, 174, 182, 218)
def casca_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; g = np.degrees(np.arctan2(a / 126, (XM - X) / 148)); t.cor(PN); t.cor(PNE, Y > 408 - .12 * (X - 1040)); t.cor(LI, (Y < np.interp(g, AZT, YL)) & (Y > np.interp(g, AZT, YU)))
    t.cor(PNE, (abs(Y - 306 + .55 * (1196 - X)) < 3.2 * np.clip((X - 1148) / 40, 0, 1)) & (a > 20) | (a < 2.4 * np.clip((Y - 150) / 10, 0, 1)) & (X > XM) & (Y > 268) & (Y < 392))
    d = ((X - 1053) / 67) ** 2 + ((Y - 305) / 84) ** 2 < 1; d &= a > 55; t.cor(CR, d); t.cor(CRE, d & (((X - 1059) / 65) ** 2 + ((Y - 313) / 81) ** 2 > 1)); f = (X < 1000) & ((a / 74) ** 2 + ((Y - 326) / 96) ** 2 < 1); t.cor(CR, f); t.cor(CRE, f & ((a / 72) ** 2 + ((Y - 335) / 96) ** 2 > 1)); return t.img
molde(m, 'casca', [[p(g_(WT, Y) * np.sin(q) ** E, XM - (XM - g_(FT, Y)) * np.cos(q) ** E if q <= np.pi / 2 else XM + (g_(BT, Y) - XM) * abs(np.cos(q)) ** E, Y) for q in np.radians(np.linspace(0, 180, 25))] for Y in np.interp(np.linspace(0, 12, 19), range(13), YT)], casca_, 2.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# ---- aros verdes: um de cada lado e o arco da frente; vareta e no
q_ = np.linspace(0, 2 * np.pi, 25); fio(m, 'casca', [lado(1053 + 70 * np.cos(q), 305 + 87 * np.sin(q), 1.5) for q in q_], 6.5 * K, lima, True, 8, True)
fio(m, 'casca', [frente(77 * np.cos(q), 326 - 99 * np.sin(q), 1.5) for q in np.radians(np.linspace(-38, 218, 25))], 6.5 * K, lima, False)
fio(m, 'casca', [lado(X, Y, 5) for X, Y in SV([(1117, 342), (1086, 320), (1053, 307), (1020, 302), (990, 303)])], 8.5 * K, lar, True, 9)
c = V(*lado(1050, 306, 5)); e = uni(V(*lado(1040, 304, 5)) - V(*lado(1060, 309, 5))); m.tubo('casca', [(*(c + e * h * K), r * K, r * K) for h, r in ((-4.5, 9), (-3, 11), (3, 11), (4.5, 9))], lar, 10, (1, 0, 0), True, tang=[tuple(e)] * 4)
no_bola(m, 'casca', lado(986, 303, 9), 20 * K, *_RX, (.75, .1, .55), True, .6)
no_bola(m, 'casca', p(0, 1166, 398), 15 * K, *_RX, (0, .1, -1), False, .8)
def folha(e, cor):
    Q = SV([(2 * e, 1170, 404, 3), (11 * e, 1181, 416, 11), (21 * e, 1195, 432, 14), (29 * e, 1208, 448, 12)], 3); P = np.array([p(*q[:3]) for q in Q]); T = uni(np.gradient(P, axis=0)); L = uni(np.cross(T, V(.78 * e, .15, .62))); n = len(Q) - 1
    chapa(m, 'cauda1', [[P[k] + L[k] * Q[k, 3] * K * h + T[k] * 14 * K * abs(h) * (k == n) for h in (-1, -.5, 0, .5, 1)] for k in range(n + 1)], 2.6 * K, cor, (.78 * e, .15, .62), False, 1.8)
folha(1, lima); folha(-1, creme)
# ---- pe e pescoco
def pe_(t): Y = R.Y(t.y); t.cor(CR); t.cor(LA_, (Y < 453 + .02 * (R.X(t.z) - 1000)) & (R.X(t.z) > 945)); t.cor(CRE, Y > 474); return t.img
sg = lambda v, e: np.sign(v) * abs(v) ** e
molde(m, 'corpo', [[p(w * abs(np.sin(q)) ** .7, X, (yt + yb) / 2 - (yb - yt) / 2 * sg(np.cos(q), .7)) for q in np.radians(np.linspace(0, 180, 15))] for X, w, yt, yb in ((1146, 0, 464, 466), (1144, 34, 456, 476), (1136, 58, 448, 480), (1116, 73, 442, 480), (1070, 80, 438, 480), (1000, 80, 436, 480), (955, 76, 436, 480), (935, 64, 441, 480), (925, 40, 451, 476), (922, 0, 463, 465))], pe_, 1.8); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
def pesc(t): t.cor(LA_); t.cor(CR, (t.n[..., 2] > .25) & (abs(t.x) < 46 * K)); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((1010, 440, 60, 20), (975, 440, 62, 28), (945, 432, 58, 34), (920, 412, 54, 38), (900, 395, 50, 38))], pesc, 14, (0, 1, 0), livre=True, tampa=False)
# ---- cabeca, com a boca pintada sob a tampa que leva o sorriso
sup = lambda a, Y, h=0.: p(a, 895 - 50 * np.sqrt(max(0, 1 - (a / 66) ** 2 - ((Y - 392) / 47) ** 2)) - h, Y)
MS = [(-1, 371), (9, 364), (24, 356), (40, 358), (53, 372), (57, 392), (50, 414), (46, 445), (-1, 445)]; SO = lambda Y, a: (abs(Y - 407 + .021 * a * a) < 1.9) & (a < 23)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(LA_); f = X < 898; t.cor(CR, f & poli(a, Y, MS)); t.cor(TINTA, f & ((a / 12.6) ** 2 + ((Y - 403) / 13.6) ** 2 < 1)); t.cor(BOCA, f & ((a / 10.8) ** 2 + ((Y - 403) / 11.8) ** 2 < 1)); return t.img
molde(m, 'cabeca', [[p(66 * np.sin(l) * np.sin(v), 895 - 50 * np.cos(l), 392 - 47 * np.sin(l) * np.cos(v)) for v in np.radians(np.linspace(0, 180, 17))] for l in np.radians([179.9, 158, 136, 115, 95, 78, 62, 48, 34, 20, 9, .1])], cara, 2.8); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
def tampa_(t): Y, a = R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(TINTA, SO(Y, a)); return t.img
chapa(m, 'queixo', [[sup(s * 29 * (1 - abs(2 * r - 1) ** 4 * .75) ** .5, 384 + 36 * r, -2.6 if abs(s) == 1 or r in (0, 1) else 1.) for s in np.linspace(-1, 1, 13)] for r in (0, .1, .3, .5, .7, .9, 1)], 1.2 * K, tampa_, (0, 0, 1), False, 3.)
m.tubo('cabeca', [(*p(44, 858, 408), 5 * K, 5 * K), (*p(57, 848, 420), 4.6 * K, 4.6 * K)], lar, 8, par=True); elip(m, 'cabeca', p(59, 846, 422), (7.4 * K,) * 3, lar, True, 9)
# ---- olhos nas hastes
m.tubo('haste', [(*p(a, X, Y), r * K, r * K) for a, X, Y, r in ((28, 893, 356, 19), (31, 892, 345, 13.5), (35, 891, 333, 10), (38, 890, 322, 9), (40, 889, 312, 10))], lar, 10, par=True, tampa=False)
m.tubo('haste', [(*p(40, X, 301), r * K, r * .95 * K) for X, r in ((900, 0), (897, 13), (890, 20.5), (881, 21), (876, 18.5), (875.4, 0))], lambda t: t.cor(c1('ffc02a')).img, 14, (0, 1, 0), True, tampa=False, tang=[(0, 0, 1)] * 6)
m.tubo('haste', [(*p(40, 887, Y), r * K, r * .82 * K) for Y, r in ((276, 0), (278.5, 12), (284, 20), (290, 24), (293, 24.5), (293, 19))], palp, 14, (0, 0, 1), True, tampa=False, tang=[(0, -1, 0)] * 6)
# ---- movimento: desliza ondulando; no ataque a casca pesa para tras e tomba para a frente
c_ = lambda x=0, z=0, casca=(0, 0, 0), h=(0, 0, 0), o=(0, 0, 0), **k: {'corpo': (x, 0, z), 'casca': casca, 'cabeca': h, **par('haste', *o), 'cauda1': (1.8 * max(0, -casca[0] - x), 0, 0), **k}      # a folha sobe quando a casca pende para tras
esp = lambda f: c_(0, 0, (1.5 * S(f), 0, 1.6 * S(f, 1, .2)), (-3 * S(f, 1, -.1), 5 * S(f, 1, .3), 0), (3 * S(f, 1, .15), 0, 3 * S(f, 1, .4)))
anda = lambda f: c_(1.5 * S(f, 2), 0, (3 * S(f, 2, .2), 0, 5 * S(f)), (6 * S(f, 2, .1), 4 * S(f), 0), (-8 * S(f, 2, -.1), 0, 4 * S(f, 2)), pos=(0, 0, .03 * S(f, 2)))
def vit(f): h, g = pula(f); w = f * f * (3 - 2 * f); return {**c_(-8 * h + 5 * g, 4 * S(f), (-6 * h + 6 * g, 0, 6 * S(f)), (-12 * h, 0, 5 * S(f)), (-10 * h, 0, 10 * h), salto=.13 * h), 'corpo': (-8 * h + 5 * g, 360 * w, 4 * S(f))}
Z = esp(0); at = cena((0, Z), (.22, c_(-1, 0, (-20, 0, 0), (10, 0, 0), (14, 0, 0), pos=(0, 0, -.10))), (.34, c_(-1, 0, (-25, 0, 0), (14, 0, 0), (18, 0, 0), pos=(0, 0, -.13))), (.46, c_(5, 0, (8, 0, 0), (4, 0, 0), (12, 0, 0), pos=(0, 0, .30)), 'cai'), (.52, c_(2, 0, (2, 0, 0), (0, 0, 0), (-4, 0, 0), pos=(0, 0, .32)), 'bate'), (.60, c_(4, 0, (6, 0, 3), (3, 0, 0), (9, 0, 0), pos=(0, 0, .32))), (.80, c_(-2, 0, (-7, 0, 0), (4, 0, 0), (4, 0, 0), pos=(0, 0, .12))), (1, Z))
leva = c_(-4, 5, (-14, 0, 6), (-14, -8, 6), (-22, 0, 8), pos=(0, 0, -.08)); dob = c_(4, -3, (3, 0, -4), (16, 4, -4), (18, 0, 0), pos=(0, 0, -.06)); da = cena((0, Z), (.13, leva, 'bate'), (.24, {**leva, 'casca': (-10, 0, 10)}), (.46, dob), (.62, c_(0, 0, (5, 0, 3), (8, 0, 0), (6, 0, 0), pos=(0, 0, -.03))), (1, Z))
fim = {**c_(0, 0, (0, 0, 6), (14, 12, 8), (52, 0, 26)), 'corpo': (0, 0, 74)}; qu = cena((0, Z), (.08, leva, 'bate'), (.22, c_(4, -10, (8, 0, -12), (14, 0, -6), (12, 0, 0))), (.36, c_(0, 16, (0, 0, 16), (12, 0, 6), (20, 0, 8))), (.54, fim, 'cai'), (.62, {**fim, 'corpo': (0, 0, 66)}, 'bate'), (.72, fim, 'cai'), (1, fim))
fecha(m, dict(espera=esp, andar=anda, ataque=at, dano=da, vitoria=vit, queda=qu), {'cauda1': (4, 0, 5)}, {}, dict(espera=2.8, andar=1.2, ataque=1.4, dano=.9, vitoria=1.6, queda=2.0), {})
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = 0, 18 * K, 17.5 * K; OC, NO = V(*p(40, 875, 301)), V(.001, 0, 1)
pinta, KO, OLHO = amendoa(m, 'haste', OC, NO, A, B, GIRO, 'ffc02a', _PA[0], '14101c', (-.022, .0015, .0028, .0042, .0050), oval=True)
yb = y_(470); MED = rv.medidas('caracolPneu', OC, NO, KO, iris=[[255, 206, 70], [255, 190, 40], [240, 164, 22]], longe=4.2); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 0, .003, oval=True)
CARAS = rv.caras(dict(abre=.62, bravo=0, pupila=.8, boca=0, sorriso=0), feliz=dict(boca=0, arco=.9), animado=dict(abre=1.1, boca=.0), bravo=dict(abre=.62, bravo=.7, boca=0), assustado=dict(abre=2., pupila=.55, boca=1.), triste=dict(abre=.55, bravo=-.6, boca=0), desconfiado=dict(abre=.42, olharX=0, baixo=0, bravo=0, boca=0), piscadinha=dict(abre=.8, boca=0), dormindo=dict(boca=0, arco=.2), ferido=dict(abre=.45, bravo=.2, boca=1.))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
