"""291 Espirrodante, adulto: caracol de pescoco comprido com casco de pneu. A face da frente e uma roda-vela creme em redemoinho, com aro verde, tres varetas de bambu e no roxo; quatro laminas saem do aro, e atras pende uma tranca com folhas.
Medidas lidas na ficha com regua. A vista de frente da ficha esconde a cabeca e o "perfil" e um tres quartos: aqui o eixo da roda aponta para a frente e a cabeca sai adiante dela, como no Caracol pneu. Frente com centro em X=762; no perfil X menor = frente."""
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
def anel_(o, a, b, r, cor, n=10, w=2.2, par=True): a, b = V(*p(*a)), V(*p(*b)); e = uni(b - a); m.tubo(o, [(*(a + e * h * K), q * K, q * K) for h, q in ((-w, r - 1.4), (-w * .5, r), (w * .5, r), (w, r - 1.4))], cor, n, (1, 0, 0) if abs(e[0]) < .7 else (0, 1, 0), par, tang=[tuple(e)] * 4, livre=not par)
def risco(u, v, L):
    """Traco de largura variavel: L = (u, v, meia largura)."""
    q = np.zeros(u.shape, bool)
    for (a, b, w), (c, d, z) in zip(L, L[1:]): s = np.clip(((u - a) * (c - a) + (v - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2 + 1e-9), 0, 1); q |= np.hypot(u - a - s * (c - a), v - b - s * (d - b)) < w + s * (z - w)
    return q
def tranca(o, Q, r, cores, n):
    """Rabo de corda: um fio por dentro e gomos inclinados que alternam de lado."""
    P = np.array([p(*q) for q in Q]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; Tg = uni(np.gradient(P, axis=0)); h_ = s[-1] / n / K * .95; fio(m, o, [tuple(q) for q in P[::2]], r * .7 * K, cores[0], False, 6)
    for i in range(n):
        f = s[-1] * (i + .5) / n; c = np.array([np.interp(f, s, P[:, k]) for k in range(3)]); tg = uni(np.array([np.interp(f, s, Tg[:, k]) for k in range(3)])); e = 1 if i % 2 else -1; up = uni(np.cross(tg, V(1, 0, 0))); d = uni(tg + V(e * .55, 0, 0) + up * .25 * e); m.tubo(o, [(*(c + V(e * r * .33 * K, 0, 0) + d * h * h_ * K), q * r * K, q * r * K) for h, q in ((-1, 0), (-.55, .78), (0, 1), (.55, .78), (1, 0))], cores[i % 2], 7, (0, 1, 0), livre=True, tampa=False, tang=[tuple(d)] * 5)
SV = lambda L, n=2: suave(np.array(L, float), n)
_PN, _LI, _CR, _LA, _RX, _PA = ('42405a', '2a2840'), ('ccf000', '94b400'), ('fef0d0', 'd2b490'), ('fdb02a', 'c4780e'), ('9a2cae', '641672'), ('4a4866', '2e2c44')
pneu, lima, creme, lar, roxo, palp = (dupla(*c) for c in (_PN, _LI, _CR, _LA, _RX, _PA)); PN, PNE, LI, LIE, CR, CRE, LA_, LAE, TINTA = map(c1, (*_PN, *_LI, *_CR, *_LA, '1c1420'))
R = Regua(.0060, 1010, 475); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Espirrodante', (1024, 1024), 15000, min_tri=300)
m.osso('corpo', None, p(0, 1010, 462)); m.osso('casca', 'corpo', p(0, 1050, 300)); m.osso('cabeca', 'corpo', p(0, 965, 420)); m.osso('haste', 'cabeca', p(10, 880, 268), True); m.osso('cauda1', 'casca', p(0, 1126, 330)); m.osso('cauda2', 'cauda1', p(0, 1156, 392))
# ---- casco: disco na frente, banda com setas e fundo abaulado
AN = [(1004, .5, 299.5, 300.5), (1002, 42, 250, 350), (999, 84, 201, 402), (993, 91, 192, 408), (995, 101, 176, 415), (1012, 108, 158, 420), (1048, 110, 148, 422), (1080, 104, 152, 418), (1104, 86, 172, 404), (1120, 54, 214, 374), (1128, 0, 296, 296)]
def casca_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), t.x / K; r = np.hypot(a / 84, (Y - 301) / 100); g = np.arctan2(a, 301 - Y) / (2 * np.pi); t.cor(PN); s = abs(np.arctan2(a, 300 - Y)) * 122; v = (s + 12 - .62 * abs(X - 1052)) % 56; b = (abs(X - 1052) < 38) & (X < 1096)
    t.cor(PNE, (t.n[..., 1] < -.35) | b & (v > 26) & (v < 33)); t.cor(LI, b & (v < 26)); w = (Y + .55 * abs(a)) % 58; t.cor(LI, (X >= 1100) & (w < 20) & (abs(a) < 58) & (Y > 190) & (Y < 392)); t.cor(PNE, (X >= 1100) & (w > 20) & (w < 26)); t.cor(PNE, (X < 1000) & (r > 1))
    d = (X < 1006) & (r < 1.01); f = (g * 9 + .95 * r) % 1; t.cor(CR, d); t.cor(CRE, d & (f < .10 + .26 * np.sin(np.pi * np.clip(r, 0, 1)))); return t.img
molde(m, 'casca', [[p(w * np.sin(q), X, (yt + yb) / 2 - (yb - yt) / 2 * np.cos(q)) for q in np.radians(np.linspace(0, 180, 19))] for X, w, yt, yb in AN], casca_, 2.1); m.pecas[-1]['solido'] = True
def bloco(t): a, X = abs(t.x) / K, R.X(t.z); t.cor(PN); t.cor(PNE, t.n[..., 1] < .1); v = X - 1050 + .7 * a; t.cor(LI, (t.n[..., 1] > .3) & (abs(v - 6) < 12) & (a < 36)); return t.img
m.tubo('casca', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in ((1012, 158, 30, 6), (1020, 152, 42, 13), (1050, 145, 48, 15), (1078, 150, 42, 13), (1090, 160, 28, 6))], bloco, 8, (0, 1, 0), livre=True, dens=1.6)
fio(m, 'casca', [p(86 * np.sin(q), 996, 301 - 102 * np.cos(q)) for q in np.linspace(0, 2 * np.pi, 33)], 5 * K, lima, False, 7, True)
# ---- varetas, nos e laminas
VA = ([(0, 298), (8, 272), (5, 244), (-9, 224), (-29, 210)], [(0, 300), (-22, 304), (-48, 321), (-71, 353)], [(2, 302), (12, 325), (35, 341), (70, 348)])
for L in VA:
    Q = SV(L, 2); X = lambda a, Y: 998 - 5 * np.hypot(a / 84, (Y - 301) / 100) * 0 - 4; fio(m, 'casca', [p(a, X(a, Y), Y) for a, Y in Q], 4.6 * K, lar, False, 8)
    for i in (len(Q) // 3, 2 * len(Q) // 3): q0, q1 = Q[i], Q[i + 1]; anel_('casca', (q0[0], 994, q0[1]), (q1[0], 994, q1[1]), 6, lar, 9, 2.4, False)
no_bola(m, 'casca', p(0, 989, 300), 13 * K, *_RX, (0, 0, 1), False, .7)
for i in range(5): e = np.radians(72 * i + 18); fio(m, 'casca', [V(*p(9 * np.cos(e) + 6 * np.cos(g), 983, 300 + 9 * np.sin(e) + 6 * np.sin(g))) for g in np.linspace(0, 2 * np.pi, 9)], 2.5 * K, roxo, False, 6, True)
for a, Y in ((-29, 209), (-72, 354), (71, 349), (44, 214)): no_bola(m, 'casca', p(a, 994, Y), 8.6 * K, *_RX, (0, 0, 1), False, .8)
def lam_(t, v=False): c = 1 - t.c if v else t.c; t.cor(PN); t.cor(LI, c < .5); t.cor(PNE, (c > .5) & (t.r < .4)); return t.img
lam = lam_
for n_, u, v, w, inv in (((-30, 208), (-70, 155), (-97, 195), (-118, 124), 0), ((44, 214), (88, 184), (58, 158), (107, 122), 0), ((-72, 354), (-84, 395), (-114, 378), (-130, 420), 0), ((71, 349), (104, 378), (73, 396), (126, 426), 0)):
    me = (np.array(n_) * .52 + np.array(w) * .48); q = lambda c, X: p(c[0], X, c[1]); r_ = lambda c, f: tuple(np.array(c) * f + np.array(w) * (1 - f)); G = [[q(n_, 994)] * 3, [q(tuple((np.array(n_) + u) / 2), 997), q(tuple((np.array(n_) + me) / 2), 990), q(tuple((np.array(n_) + v) / 2), 1000)], [q(u, 1002), q(tuple(me), 991), q(v, 1006)], [q(r_(u, .5), 1007), q(r_(me, .5), 1001), q(r_(v, .5), 1010)], [q(w, 1012), q((w[0] + .3, w[1]), 1011), q((w[0] + .6, w[1]), 1012)]]
    chapa(m, 'casca', G, 4 * K, lam, (0, 0, 1), False, 1.6); G2 = np.array(G, float); G2[1:-1, :, 2] -= 6 * K; chapa(m, 'casca', G2[:, ::-1], 2 * K, lambda t: lam_(t, True), (0, 0, -1), False, 1.6)
# ---- tranca e folhas
no_bola(m, 'casca', p(0, 1127, 328), 9 * K, *_RX, (0, 0, -1), False, .8); tranca('cauda1', SV([(0, 1126, 330), (0, 1142, 340), (0, 1154, 360), (0, 1156, 388)], 3), 6.6, (roxo, roxo), 8); no_bola(m, 'cauda2', p(0, 1156, 392), 9 * K, *_RX, (0, 0, -1), False, .9)
for s, c in ((1, lima), (-1, creme)):
    Q = SV([(s, 1157, 396, 3), (s * 8, 1162, 412, 8), (s * 13, 1166, 428, 9), (s * 17, 1170, 440, 7)], 2); P = np.array([p(*q[:3]) for q in Q]); T = uni(np.gradient(P, axis=0)); L = uni(np.cross(T, V(.5 * s, .1, -1))); n = len(Q) - 1; G = [[P[k] + L[k] * Q[k, 3] * K * h + T[k] * 15 * K * abs(h) * (k == n) for h in (-1, -.5, 0, .5, 1)] for k in range(n + 1)]
    chapa(m, 'cauda2', G, 2.6 * K, c, (.5 * s, .1, -1), False, 1.6)
# ---- pe largo e pescoco
def pe_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(LA_); t.cor(LAE, (t.n[..., 2] < -.35) | (t.n[..., 1] < -.2)); q = Y > np.interp(X, (890, 940, 1000, 1060, 1120, 1165), (446, 438, 444, 452, 462, 474)) + .02 * a; t.cor(CR, q); t.cor(CRE, q & (((a * .55 + (X - 900) * .35 - (Y - 475) * .9) % 27) < 5)); return t.img
molde(m, 'corpo', [[p(w * (.30 * min(1, v * 7) + .70 * v ** 1.9), X, yt + (475 - yt) * v) for v in (0, .06, .14, .26, .4, .54, .68, .8, .91, 1)] + [p(w * .5, X, 475), p(0, X, 475)] for X, w, yt in ((1168, 0, 474), (1152, 20, 466), (1122, 48, 450), (1088, 74, 432), (1050, 92, 416), (1012, 102, 408), (978, 102, 408), (948, 88, 418), (920, 60, 440), (896, 26, 463), (884, 0, 474))], pe_, 1.7); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
def pesc(t): t.cor(LA_); t.cor(LAE, (t.n[..., 2] < -.1) & (abs(t.n[..., 0]) > .6)); q = (t.n[..., 2] > .30) & (abs(t.n[..., 0]) < .80); t.cor(CR, q); t.cor(CRE, q & ((t.n[..., 1] < -.35) | (R.Y(t.y) < 305))); return t.img
m.tubo('cabeca', [(*p(0, X, Y), a * K, b * K) for X, Y, a, b in SV([(1000, 436, 52, 26), (966, 424, 42, 31), (932, 398, 31, 30), (910, 366, 25, 26), (898, 332, 22, 23), (890, 302, 20.5, 21), (884, 284, 20, 20)], 2)], pesc, 13, (0, 1, 0), livre=True, tampa=False, dens=1.3)
HX, HW, HT, HB = (909, 905, 895, 880, 866, 855, 848, 845.5), (0, 13, 21, 25, 23, 17, 9, 0), (282, 270, 262, 260, 265, 272, 278, 285), (282, 297, 302, 304, 303, 300, 295, 285)
def cara_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(LA_); t.cor(CR, (Y > 276 + .28 * np.maximum(a - 8, 0) + .12 * (X - 850)) & (X < 890) | (Y > 298)); t.cor(CRE, (Y > 299)); t.cor(LAE, (X > 890) & (Y > 284)); t.cor(TINTA, (X < 872) & (abs(Y - np.interp(a, (0, 5, 11, 16), (289, 290, 288, 283.5))) < .9) & (a < 16)); return t.img
molde(m, 'cabeca', [[p(w * abs(np.sin(q)) ** .8, X, (yt + yb) / 2 - (yb - yt) / 2 * np.cos(q)) for q in np.radians(np.linspace(0, 180, 13))] for X, w, yt, yb in zip(HX, HW, HT, HB)], cara_, 3.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
for A_, B_ in (((13, 856, 288), (30, 840, 300)), ((9, 853, 294), (18, 838, 316))): m.tubo('cabeca', [(*p(*A_), 3.6 * K, 3.6 * K), (*p(*B_), 2.8 * K, 2.8 * K)], lar, 7, par=True); elip(m, 'cabeca', p(*B_), (5 * K,) * 3, lar, True, 9)
# ---- olhos nas hastes, com palpebra de aba
EX, EY = 26, 226
m.tubo('haste', [(*p(a, X, Y), r * K, r * K) for a, X, Y, r in ((11, 884, 270, 9), (14, 883, 258, 6), (19, 882, 246, 5), (EX, 881, 234, 5.4))], lar, 9, par=True, tampa=False)
m.tubo('haste', [(*p(EX, X, EY), r * K, r * .96 * K) for X, r in ((892, 0), (890, 7), (885, 12), (878, 13), (873.5, 11.6), (873, 0))], lambda t: t.cor(c1('ffb42a')).img, 14, (0, 1, 0), True, tampa=False, tang=[(0, 0, 1)] * 6)
m.tubo('haste', [(*p(EX + d, 880, Y), a * K, b * K) for Y, a, b, d in ((211, 0, 0, 1), (213, 7, 6, 1), (217, 14, 11.5, 1), (221.5, 23, 16, 2), (223, 23, 16, 2), (223, 10, 9, 0))], palp, 14, (0, 0, 1), True, tampa=False, tang=[(0, -1, 0)] * 6)
# ---- movimento: desliza; no ataque gira a roda-vela e avanca
c_ = lambda x=0, z=0, casca=(0, 0, 0), h=(0, 0, 0), o=(0, 0, 0), **k: {'corpo': (x, 0, z), 'casca': casca, 'cabeca': h, **par('haste', *o), **k}
esp = lambda f: c_(0, 0, (1.2 * S(f), 0, 1.6 * S(f, 1, .2)), (-3 * S(f, 1, -.1), 5 * S(f, 1, .3), 0), (3 * S(f, 1, .15), 0, 3 * S(f, 1, .4)))
anda = lambda f: c_(1.2 * S(f, 2), 0, (2 * S(f, 2, .2), 0, 6 * S(f)), (6 * S(f, 2, .1), 4 * S(f), 0), (-8 * S(f, 2, -.1), 0, 4 * S(f, 2)), pos=(0, 0, .03 * S(f, 2)))
def vit(f): h, g = pula(f); w = f * f * (3 - 2 * f); return {**c_(-6 * h + 4 * g, 0, (-3 * h, 0, 360 * w), (-12 * h, 0, 5 * S(f)), (-10 * h, 0, 8 * h), salto=.12 * h)}
Z = esp(0); g_ = lambda x, z: (x, 0, z); at = cena((0, Z), (.22, c_(-2, 0, g_(-4, -26), (12, 0, 0), (14, 0, 0), pos=(0, 0, -.12))), (.32, c_(-2, 0, g_(-5, -34), (15, 0, 0), (18, 0, 0), pos=(0, 0, -.15))), (.54, c_(3, 0, g_(3, 330), (-4, 0, 0), (-10, 0, 0), pos=(0, 0, .30)), 'cai'), (.62, c_(2, 0, g_(2, 372), (4, 0, 0), (8, 0, 0), pos=(0, 0, .32)), 'bate'), (.72, c_(1, 0, g_(1, 356), (2, 0, 0), (2, 0, 0), pos=(0, 0, .28))), (1, {**Z, 'casca': (Z['casca'][0], 0, 360 + Z['casca'][2])}))
leva = c_(-4, 5, (-6, 0, 10), (-14, -8, 6), (-22, 0, 8), pos=(0, 0, -.08)); dob = c_(4, -3, (3, 0, -6), (16, 4, -4), (18, 0, 0), pos=(0, 0, -.06)); da = cena((0, Z), (.13, leva, 'bate'), (.24, {**leva, 'casca': (-4, 0, 14)}), (.46, dob), (.62, c_(0, 0, (2, 0, 4), (8, 0, 0), (6, 0, 0), pos=(0, 0, -.03))), (1, Z))
fim = {**c_(0, 0, (0, 0, 0), (26, 14, 10), (44, 0, 20)), 'corpo': (0, 0, 70)}; qu = cena((0, Z), (.08, leva, 'bate'), (.22, c_(4, -10, (4, 0, -12), (14, 0, -6), (12, 0, 0))), (.36, c_(0, 16, (0, 0, 10), (12, 0, 6), (20, 0, 8))), (.54, fim, 'cai'), (.62, {**fim, 'corpo': (0, 0, 63)}, 'bate'), (.72, fim, 'cai'), (1, fim))
fecha(m, dict(espera=esp, andar=anda, ataque=at, dano=da, vitoria=vit, queda=qu), {'cauda1': (4, 0, 5), 'cauda2': (6, 0, 6)}, {}, dict(espera=2.8, andar=1.3, ataque=1.5, dano=.9, vitoria=1.6, queda=2.0), {})
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 0, 11 * K, 10.6 * K; OC, NO = V(*p(EX, 872.6, EY + .5)), V(.001, 0, 1)
pinta, KO, OLHO = amendoa(m, 'haste', OC, NO, A, B, GIRO, 'ffb42a', _PA[0], '14101c', (-.022, .0015, .0028, .0042, .0050), oval=True)
MED = rv.medidas('espirrodante', OC, NO, KO, iris=[[255, 206, 70], [255, 184, 40], [232, 146, 18]], longe=5.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 0, .003, oval=True)
CARAS = rv.caras(dict(abre=.62, bravo=.1, pupila=.7, boca=0, sorriso=0), feliz=dict(arco=.9), animado=dict(abre=1.1), bravo=dict(abre=.6, bravo=.9), assustado=dict(abre=2., pupila=.5), triste=dict(abre=.55, bravo=-.6), desconfiado=dict(abre=.42, olharX=0, baixo=0, bravo=0), piscadinha=dict(abre=.8), dormindo=dict(arco=.2), ferido=dict(abre=.45, bravo=.2))
for c in CARAS.values(): c['boca'] = 0      # boca em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
