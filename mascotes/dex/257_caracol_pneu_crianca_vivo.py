"""257 Caracol e pneu, crianca: caracol laranja e creme de saia ondulada, olho em haste com palpebra pesada, casca de pneu em pe com setas verde-limao, aro com leque creme, tres varetas e no roxo de cada lado, duas pontas em cima e laco com duas folhas atras. O sorriso e so um traco: boca nao abre.
Medidas lidas na ficha com regua. O "perfil" da ficha e um tres quartos: o comprimento foi corrigido pela largura do aro (cos = .77). Frente com centro em X=729; aqui X=1000 e o centro do pneu, menor = frente."""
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
_PN, _LI, _CR, _LA, _RX, _PA = ('45455c', '2f2e42'), ('c8ee22', '93b814'), ('fdefcb', 'd9b588'), ('fdae1c', 'd07a10'), ('9a28a6', '641672'), ('55526e', '3a384e')
pneu, lima, creme, lar, roxo, palp = (dupla(*c) for c in (_PN, _LI, _CR, _LA, _RX, _PA)); PN, PNE, LI, LIE, CR, CRE, LA_, LAE, TINTA = map(c1, (*_PN, *_LI, *_CR, *_LA, '1c1420'))
R = Regua(.0033, 1000, 469); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Caracol e pneu', (1024, 1024), 15000, min_tri=300); SV = lambda L, n=2: suave(np.array(L, float), n)
m.osso('corpo', None, p(0, 1000, 460)); m.osso('casca', 'corpo', p(0, 1000, 420)); m.osso('cabeca', 'corpo', p(0, 865, 405)); m.osso('haste', 'cabeca', p(24, 772, 330), True); m.osso('cauda1', 'casca', p(0, 1126, 354))
# ---- pneu torneado: banda redonda no meio e aro mais baixo de cada lado
PF = [(0, 147), (22, 145.5), (40, 140), (54, 130), (63, 119), (69, 109), (71, 101), (79, 80), (85, 50), (88, 20), (88.5, 0)]; CY = lambda a: 264 + 21 * np.clip((abs(a) - 40) / 28, 0, 1); aro_ = lambda r: float(np.interp(r, [q[1] for q in PF[::-1]], [q[0] for q in PF[::-1]]))
def pneu_(t):
    a, X, Y = abs(t.x) / K, R.X(t.z), R.Y(t.y); dY = CY(a) - Y; r = np.hypot(X - 1000, dY); f = np.degrees(np.arctan2(abs(X - 1000), dY)); g = np.degrees(np.arctan2(dY, X - 1000)); t.cor(PN); t.cor(PNE, (a > 58) | (Y > 385)); t.cor(LI, ((f + .21 * a - 9) % 25.7 < 13.5) & (a < 40) & (f < 135))
    d = (r < 104) & (a > 70); t.cor(CR, d); t.cor(CRE, d & (((g / 40 + r / 104 * 1.15) % 1) < .34)); return t.img
T_ = [(-a, r) for a, r in PF[:0:-1]] + PF; m.tubo('casca', [(*p(a, 1000, CY(a)), r * K, r * K) for a, r in T_], pneu_, 36, (0, -1, 0), livre=True, tampa=False, tang=[(1, 0, 0)] * len(T_), dens=1.5)
D = lambda r, g, h=0.: p(aro_(r) + h, 1000 + r * np.cos(np.radians(g)), 285 - r * np.sin(np.radians(g)))
fio(m, 'casca', [D(105, g, 5) for g in np.linspace(0, 360, 33)], 8.2 * K, lima, True, 8, True)
for g0 in (62, 182, 302):
    fio(m, 'casca', [D(r, g0 + 52 * (r / 104) ** 1.2, 3) for r in np.linspace(8, 103, 9)], 5.6 * K, lar, True, 8); u, v = V(*D(66, g0 + 52 * (66 / 104) ** 1.2, 3)), V(*D(76, g0 + 52 * (76 / 104) ** 1.2, 3)); m.tubo('casca', [(*(u + (v - u) * h), r * K, r * K) for h, r in ((0, 6), (.15, 8), (.85, 8), (1, 6))], lar, 9, (1, 0, 0), True, tang=[tuple(uni(v - u))] * 4)
no_bola(m, 'casca', p(94, 1000, 285), 19 * K, *_RX, (1, 0, 0), True, .6)
# ---- pontas de cima e laco de tras
def ponta_(t): t.cor(PN); t.cor(LI, (t.c > .30) & (t.c < .86) & (t.r < .62) & (t.r > .10)); return t.img
A_, B_, C_ = (V(*p(*q)) for q in ((50, 1012, 150), (97, 1050, 137), (74, 1056, 198))); G = chapa(m, 'casca', [[A_ + (B_ - A_) * c + (C_ - A_ - (B_ - A_) * c) * r for c in (0, .33, .67, 1)] for r in (0, .33, .67, .97)], 4 * K, ponta_, (.3, 0, 1), True, 2.); forro(m, 'casca', G, (.3, 0, 1), 5.5 * K, ponta_)
no_bola(m, 'casca', p(0, 1127, 352), 15 * K, *_RX, (0, .1, -1), False, .8)
def folha(e, cor):
    b = 16 * (e < 0); Q = SV([(2 * e, 1132, 358, 3), (14 * e, 1152 + b * .4, 370 - b * .4, 12), (27 * e, 1172 + b, 388 - b, 17), (36 * e, 1186 + 1.6 * b, 408 - 1.4 * b, 13)], 3); P = np.array([p(*q[:3]) for q in Q]); T = uni(np.gradient(P, axis=0)); o_ = V(.78 * e, .15, -.62); L = uni(np.cross(T, o_)); n = len(Q) - 1
    chapa(m, 'cauda1', [[P[k] + L[k] * Q[k, 3] * K * h + T[k] * 16 * K * abs(h) * (k == n) for h in (-1, -.5, 0, .5, 1)] for k in range(n + 1)], 2.6 * K, cor, tuple(o_), False, 1.8)
folha(1, lima); folha(-1, creme)
# ---- saia ondulada, pescoco e cabeca
def pe_(t):
    X, Y = R.X(t.z), R.Y(t.y); t.cor(LA_); t.cor(LAE, (Y > 408) & (X > 860)); f = Y > 432 + 5 * np.sin(X / 58 * 2 * np.pi) - 34 * np.clip((850 - X) / 40, 0, 1); t.cor(CR, f); t.cor(CRE, f & ((((X - 1.5 * (Y - 432)) / 58) % 1) < .30) & (X > 856) & (X < 1160)); return t.img
molde(m, 'corpo', [[p(w * abs(np.sin(q)) ** .75 * (1 - .30 * (1 + np.cos(q)) / 2), X, (yt + yb) / 2 - (yb - yt) / 2 * np.sign(np.cos(q)) * abs(np.cos(q)) ** .8) for q in np.radians(np.linspace(0, 180, 15))] for X, w, yt, yb in ((1206, 0, 461, 463), (1196, 16, 450, 469), (1166, 45, 436, 469), (1120, 76, 420, 469), (1060, 96, 408, 469), (1000, 103, 404, 469), (930, 103, 402, 469), (880, 99, 400, 469), (842, 86, 414, 469), (806, 68, 442, 469), (778, 44, 455, 469), (754, 18, 461, 468), (744, 0, 463, 465))], pe_, 1.7); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
def pesc(t): Y, a = R.Y(t.y), abs(t.x) / K; t.cor(LA_); t.cor(CR, ((t.n[..., 2] > .10) | (t.n[..., 1] < -.35)) & (a < 40)); t.cor(CRE, (t.n[..., 1] < -.6) & (a < 40)); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((930, 415, 74, 26), (890, 408, 66, 36), (855, 397, 56, 38), (825, 382, 47, 34), (800, 367, 41, 29), (780, 357, 36, 26))], pesc, 16, (0, 1, 0), livre=True, tampa=False)
SO = lambda Y, a: (abs(Y - 364 + .024 * a * a) < 1.7) & (a < 18)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(LA_); f = (X < 788) & (Y > 344 - 8 * np.sin(np.pi * np.clip(a / 46, 0, 1)) + 16 * np.clip((a - 38) / 10, 0, 1)); t.cor(CR, f); t.cor(CRE, f & (Y > 378)); t.cor(TINTA, (X < 772) & SO(Y, a)); return t.img
molde(m, 'cabeca', [[p(49 * np.sin(l) * np.sin(v), 772 - 45 * np.cos(l), 354 - 33 * np.sin(l) * np.cos(v)) for v in np.radians(np.linspace(0, 180, 17))] for l in np.radians([179.9, 158, 136, 115, 95, 78, 62, 48, 34, 20, 9, .1])], cara, 3.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
m.tubo('cabeca', [(*p(32, 745, 363), 4 * K, 4 * K), (*p(45, 735, 371), 3.7 * K, 3.7 * K)], lar, 8, par=True); elip(m, 'cabeca', p(47, 733.5, 372), (6 * K,) * 3, lar, True, 9)
# ---- olhos nas hastes
m.tubo('haste', [(*p(a, X, Y), r * K, r * K) for a, X, Y, r in ((20, 775, 334, 15), (22, 774, 324, 10), (24, 773, 310, 7.6), (26, 772, 296, 7), (27, 771, 284, 8))], lar, 10, par=True, tampa=False)
m.tubo('haste', [(*p(27, X, 277), r * K, r * .95 * K) for X, r in ((782, 0), (779, 11.5), (773, 18), (765, 18.5), (760.6, 16.3), (760, 0))], lambda t: t.cor(c1('ffc02a')).img, 14, (0, 1, 0), True, tampa=False, tang=[(0, 0, 1)] * 6)
m.tubo('haste', [(*p(27, 770, Y), r * K, r * .82 * K) for Y, r in ((255, 0), (257, 10.5), (262, 17.6), (267, 21), (270, 21.6), (270, 16.7))], palp, 14, (0, 0, 1), True, tampa=False, tang=[(0, -1, 0)] * 6)
# ---- movimento: desliza ondulando; no ataque a casca pesa para tras e tomba para a frente
c_ = lambda x=0, z=0, casca=(0, 0, 0), h=(0, 0, 0), o=(0, 0, 0), **k: {'corpo': (x, 0, z), 'casca': casca, 'cabeca': h, **par('haste', *o), 'cauda1': (1.8 * max(0, -casca[0] - x), 0, 0), **k}      # a folha sobe quando a casca pende para tras
esp = lambda f: c_(0, 0, (1.5 * S(f), 0, 1.6 * S(f, 1, .2)), (-3 * S(f, 1, -.1), 5 * S(f, 1, .3), 0), (3 * S(f, 1, .15), 0, 3 * S(f, 1, .4)))
anda = lambda f: c_(1.5 * S(f, 2), 0, (3 * S(f, 2, .2), 0, 5 * S(f)), (6 * S(f, 2, .1), 4 * S(f), 0), (-8 * S(f, 2, -.1), 0, 4 * S(f, 2)), pos=(0, 0, .03 * S(f, 2)))
def vit(f): h, g = pula(f); w = f * f * (3 - 2 * f); return {**c_(-8 * h + 5 * g, 4 * S(f), (-6 * h + 6 * g, 0, 6 * S(f)), (-12 * h, 0, 5 * S(f)), (-10 * h, 0, 10 * h), salto=.13 * h), 'corpo': (-8 * h + 5 * g, 360 * w, 4 * S(f))}
Z = esp(0); at = cena((0, Z), (.22, c_(-1, 0, (-20, 0, 0), (10, 0, 0), (14, 0, 0), pos=(0, 0, -.10))), (.34, c_(-1, 0, (-25, 0, 0), (14, 0, 0), (18, 0, 0), pos=(0, 0, -.13))), (.46, c_(5, 0, (8, 0, 0), (4, 0, 0), (12, 0, 0), pos=(0, 0, .30)), 'cai'), (.52, c_(2, 0, (2, 0, 0), (0, 0, 0), (-4, 0, 0), pos=(0, 0, .32)), 'bate'), (.60, c_(4, 0, (6, 0, 3), (3, 0, 0), (9, 0, 0), pos=(0, 0, .32))), (.80, c_(-2, 0, (-7, 0, 0), (4, 0, 0), (4, 0, 0), pos=(0, 0, .12))), (1, Z))
leva = c_(-4, 5, (-14, 0, 6), (-14, -8, 6), (-22, 0, 8), pos=(0, 0, -.08)); dob = c_(4, -3, (3, 0, -4), (16, 4, -4), (18, 0, 0), pos=(0, 0, -.06)); da = cena((0, Z), (.13, leva, 'bate'), (.24, {**leva, 'casca': (-10, 0, 10)}), (.46, dob), (.62, c_(0, 0, (5, 0, 3), (8, 0, 0), (6, 0, 0), pos=(0, 0, -.03))), (1, Z))
fim = {**c_(0, 0, (0, 0, 6), (14, 12, 8), (52, 0, 26)), 'corpo': (0, 0, 74)}; qu = cena((0, Z), (.08, leva, 'bate'), (.22, c_(4, -10, (8, 0, -12), (14, 0, -6), (12, 0, 0))), (.36, c_(0, 16, (0, 0, 16), (12, 0, 6), (20, 0, 8))), (.54, fim, 'cai'), (.62, {**fim, 'corpo': (0, 0, 66)}, 'bate'), (.72, fim, 'cai'), (1, fim))
fecha(m, dict(espera=esp, andar=anda, ataque=at, dano=da, vitoria=vit, queda=qu), {'cauda1': (4, 0, 5)}, {}, dict(espera=2.8, andar=1.2, ataque=1.4, dano=.9, vitoria=1.6, queda=2.0), {})
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 0, 15.8 * K, 15.4 * K; OC, NO = V(*p(27, 759.6, 277)), V(.001, 0, 1)
pinta, KO, OLHO = amendoa(m, 'haste', OC, NO, A, B, GIRO, 'ffc02a', _PA[0], '14101c', (-.022, .0015, .0028, .0042, .0050), oval=True)
MED = rv.medidas('caracolPneuCrianca', OC, NO, KO, iris=[[255, 206, 70], [255, 190, 40], [240, 164, 22]], longe=4.2); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 0, .003, oval=True)
CARAS = rv.caras(dict(abre=.62, bravo=0, pupila=.8, boca=0, sorriso=0), feliz=dict(arco=.9), animado=dict(abre=1.1), bravo=dict(abre=.62, bravo=.7), assustado=dict(abre=2., pupila=.55), triste=dict(abre=.55, bravo=-.6), desconfiado=dict(abre=.42, olharX=0, baixo=0, bravo=0), piscadinha=dict(abre=.8), dormindo=dict(arco=.2), ferido=dict(abre=.45, bravo=.2))
for q in CARAS.values(): q['boca'] = 0      # o sorriso e um traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
