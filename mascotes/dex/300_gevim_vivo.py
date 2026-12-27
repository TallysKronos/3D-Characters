"""300 Gevim, bebe (linha Gevoraz): bolinha vermelha de mascara creme, orelhas-asa escuras de barra creme e avesso vermelho, aro e chifrinho de bambu, no vermelho com corda torcida e uma folha roida na ponta, dois pes de sapatinho.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=800). A arte mostra a boquinha aberta com duas presas: o queixo e uma tampa creme que escorrega para dentro."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from anima import cena, S
from vivo import *
from canino_vivo import olho_solto, plano
from voo import molde, poli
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
_VM, _CR, _RX, _BA = ('b92c36', '861b2a'), ('fbe0ba', 'dcb286'), ('4e3a4c', '362736'), ('f4d49a', 'c99c5c')
verm, creme, roxo, bambu = (dupla(*c) for c in (_VM, _CR, _RX, _BA)); no_c = dupla('d62c38', '981a28'); VM, VME, CR, CRE, RX, RXE, BA, BAE, TINTA, BOCA, LING = map(c1, (*_VM, *_CR, *_RX, *_BA, '1c0c12', '5a1020', 'f07c70'))
R = Regua(.0026, 1062, 511); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); y_ = lambda Y: float(R.p(0, 0, Y)[1]); z_ = lambda X: float(R.p(0, X, 0)[2]); m = Mascote('Gevim', (1024, 1024), 15000, min_tri=300)
m.osso('corpo', None, p(0, 1062, 440)); m.osso('cabeca', 'corpo', p(0, 1062, 420)); m.osso('orelha', 'cabeca', p(52, 1052, 345), True); m.osso('pe', 'corpo', p(40, 1056, 486), True); m.osso('crina1', 'cabeca', p(0, 1043, 322)); m.osso('crina2', 'crina1', p(0, 1088, 250)); m.osso('fita1', 'crina2', p(0, 1140, 234))
# ---- bola com focinho curto
RX_, RY_, RZ_, XC, YC = 89, 89, 89, 1062, 417
def focinho(a, Y): return 13 * np.exp(-((a / 30) ** 2 + ((Y - 440) / 25) ** 2))
def sup(a, Y, f=1.): q = 1 - (a / RX_) ** 2 - ((Y - YC) / RY_) ** 2; return p(a, XC - (RZ_ * np.sqrt(max(q, 1e-4)) + f) - focinho(a, Y), Y)
def fora(a, X, Y, f=1.): d = np.array([a, X - XC, Y - YC], float); d = d / np.linalg.norm(d / np.array([RX_, RZ_, RY_])) * f; return p(d[0], XC + d[1], YC + d[2])
OV, KO = [], 128 * K; bt = lambda a: 441 - 2. * np.cos(np.pi * np.clip(abs(a) / 21, 0, 1)); qx = lambda a: 474 - .055 * abs(a) ** 2.1
MS = [(-1, 419), (18, 429), (32, 443), (58, 436), (84, 434), (60, 454), (30, 472), (-1, 484)]
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; f = X < XC; t.cor(VM); t.cor(VME, (t.n[..., 1] < -.55)); q = f & (poli(a, Y, MS) | poli(a, Y, [(16, 428), (15, 404), (26, 392), (44, 388), (40, 380), (62, 392), (68, 422), (60, 408), (56, 440), (30, 446)])); t.cor(CR, q); t.cor(CRE, q & (poli(a, Y, [(-1, 484), (30, 472), (60, 454), (84, 434), (50, 452), (22, 466), (-1, 472)]))); olho_solto(t, OV, KO, 'd970c4', '1c0c12')
    u = f & (a < 21) & (Y > bt(a) + .6) & (Y < qx(a)); t.cor(BOCA, u); t.cor(TINTA, f & (a < 23) & (abs(Y - bt(a)) < 1.1)); t.cor(LING, u & ((a / 13) ** 2 + ((Y - 468) / 13) ** 2 < 1)); return t.img
L_ = []
for l in np.radians([179.9, 168, 153, 137, 120, 103, 86, 70, 55, 42, 31, 21, 11, .1]):
    r = []
    for v in np.radians(np.linspace(0, 180, 21)): a, Y = RX_ * np.sin(l) * np.sin(v), YC - RY_ * np.sin(l) * np.cos(v); r.append(p(a, XC - RZ_ * np.cos(l) - (focinho(a, Y) if np.cos(l) > 0 else 0), Y))
    L_.append(r)
molde(m, 'cabeca', L_, cara, 2.8); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
chapa(m, 'queixo_' if 0 else 'cabeca', [[fora(0, 1062, 500, .9)] * 2] * 2, .1 * K, creme, (0, 0, 1), False) if 0 else None
m.osso('queixo', 'cabeca', p(0, 1004, 444))
chapa(m, 'queixo', [[sup(s * 25 * (1 - .93 * r ** 1.15), bt(s * 21) - .2 + (479 - bt(s * 21)) * r, -2.8 if abs(s) == 1 or r in (0, 1) else -.4 if r == .9 else 1.) for s in np.linspace(-1, 1, 13)] for r in (0, .06, .26, .44, .62, .78, .9, 1)], 1.6 * K, lambda t: t.cor(CR).img, (0, 0, 1), False, 2.4)
for a in (12.,): c = V(*sup(a, bt(a) + 1, .4)); m.tubo('cabeca', [(*(c + V(0, h * K, d * K)), r * K, r * K) for h, d, r in ((2, -2, 2.3), (-2, .2, 2.1), (-7, .3, 0))], dupla('fffaf0', 'd8c4b4'), 7, par=True, tampa=False)
# ---- pes de sapatinho
def sap(t): t.cor(VM); t.cor(VME, t.n[..., 1] < -.3); t.cor(CR, R.Y(t.y) > 503); return t.img
m.tubo('pe', [(*p(a, X, Y), u * K, v * K) for a, X, Y, u, v in ((36, 1060, 482, 14, 18), (41, 1057, 490, 18, 24), (44, 1055, 500, 21.5, 28), (45, 1054, 511, 23, 30))], sap, 8, (0, 0, 1), True, 2.)
# ---- bambu: vareta que passa por cima da cabeca, chifrinho na testa e aro ate as orelhas
VB = [fora(0, *q, f) for q, f in (((978, 390), 1.005), ((984, 372), 1.03), ((996, 352), 1.045), ((1015, 337), 1.05), ((1040, 328), 1.05), ((1070, 328), 1.04), ((1100, 336), 1.035), ((1126, 356), 1.035), ((1142, 384), 1.03), ((1149, 412), 1.005))]
fio(m, 'cabeca', VB, [k * K for k in (.6, 4, 6, 6.4, 5.6, 5, 5, 4.6, 3.6, .6)], bambu, False, 8)
AR = [fora(a, X, Y, 1.02) for a, X, Y in ((0, 1008, 346), (22, 1010, 348), (40, 1016, 354), (52, 1022, 361))]; fio(m, 'cabeca', [(-q[0], q[1], q[2]) for q in AR[:0:-1]] + AR, 4.6 * K, bambu, False, 7)
# ---- orelhas-asa
E0, E1, E2 = (SV(q, 2) for q in ([(56, 1088, 332), (102, 1108, 342), (136, 1132, 390), (157, 1150, 462)], [(50, 1046, 338), (92, 1070, 368), (124, 1104, 414), (157, 1149, 462)], [(50, 1004, 386), (82, 1040, 402), (116, 1084, 434), (157, 1148, 462.5)]))
def ore(t): c, r = t.c, t.r; t.cor(RX); t.cor(RXE, c > .72); q = (r > .82 - .12 * (c < .3)) | (c < .13) | (r < .05) & (c > .3); t.cor(CR, q); t.cor(CRE, q & (r > .95)); return t.img
G = [[p(*(a * (1 - r) ** 2 + (2 * b - (a + c) / 2) * 2 * r * (1 - r) + c * r * r)) for a, b, c in zip(E0, E1, E2)] for r in (0, .25, .5, .75, 1)]; chapa(m, 'orelha', G, 3.6 * K, ore, (.6, .5, .6), True, 2.2); forro(m, 'orelha', np.array(G), (.6, .5, .6), 4.6 * K, roxo)
E3 = SV([(52, 1050, 398), (86, 1074, 424), (106, 1100, 444), (157, 1149, 462)], 2)
chapa(m, 'orelha', [[p(*(a * (1 - r) + c * r)) for a, c in zip(E2 + np.array([-1, 2, 0]), E3)] for r in (0, .5, 1)], 2.4 * K, lambda t: (t.cor(VM), t.cor(VME, t.r > .5), t.img)[-1], (.2, -.5, 1), True, 1.4)
# ---- no, corda torcida e folha roida
def aro_(o, c, e, r, h=4.6): c, e = V(*c), uni(V(*e)); m.tubo(o, [(*(c + e * d * h * K), r * k * K, r * k * K) for d, k in ((-1.3, .78), (-.7, 1), (.7, 1), (1.3, .78))], no_c, 13, (1, 0, 0), livre=True, tang=[tuple(e)] * 4)
aro_('cabeca', p(0, 1043, 324), (0, 1, 0), 19.5); aro_('crina1', p(0, 1043, 313), (0, 1, .05), 17.5)
Q = SV([(0, 1043, 310), (0, 1045, 288), (0, 1056, 266), (0, 1077, 252), (0, 1100, 249), (0, 1122, 246), (0, 1138, 236)], 3); k = 11; tranca('crina1', Q[:k], 11.5, (no_c, roxo), 5); tranca('crina2', Q[k - 1:], 10.5, (no_c, roxo), 6)
aro_('fita1', p(0, 1138, 238), (0, .7, -.7), 12, 3.6); aro_('fita1', p(0, 1143, 232), (0, .7, -.7), 12.5, 3.6)
def folha(t):
    c, r = t.c, t.r; t.cor(VM); t.cor(VME, r > .62); b = abs(c - .34 - .16 * abs(((r * 1.6) % 1) * 2 - 1)) < .055; t.cor(CR, b); t.cor(CR, r < .05); return t.img
CU = SV([(0, 1142, 230), (0, 1139, 208), (0, 1144, 184), (0, 1160, 165), (0, 1182, 156), (0, 1207, 157)], 2); n = len(CU)
BO = np.array([(10, 1150, 236), (24, 1164, 230), (36, 1186, 226), (50, 1206, 234), (53, 1220, 220), (44, 1206, 208), (33, 1200, 206), (30, 1190, 196), (20, 1178, 188), (30, 1184, 180), (32, 1190, 172), (48, 1198, 170), (30, 1204, 162), (2, 1207, 157.5)], float); BO = np.array([[np.interp(x, np.linspace(0, 1, len(BO)), BO[:, i]) for i in range(3)] for x in np.linspace(0, 1, n)])
G = [[p(*(a * (1 - r) + b * r)) for a, b in zip(CU, BO)] for r in (0, .3, .65, 1)]; chapa(m, 'fita1', G, 3.4 * K, folha, (.7, 0, .7), True, 2.); forro(m, 'fita1', np.array(G), (.7, 0, .7), 4.2 * K, folha)
# ---- movimento: pulinhos batendo as orelhas; no ataque fareja o chao e da uma cabecada
c_ = lambda x=0, y=0, z=0, h=(0, 0, 0), **k: {'corpo': (x, y, z), 'cabeca': h, **k}
esp = lambda f: c_(1.6 * S(f), 0, 2.4 * S(f, 1, .2), (-2.5 * S(f, 1, -.1), 4 * S(f, 1, .3), 0), **par('orelha', 0, 0, 5 * S(f, 1, .1)))
def anda(f): h, g = pula(f); return c_(-7 * h + 7 * g, 0, 5 * S(f), (4 * h, 0, -3 * S(f)), salto=.10 * h, **par('pe', 24 * h), **par('orelha', 0, 0, 34 * h - 6 * g))
def vit(f): h, g = pula(f); w = f * f * (3 - 2 * f); return c_(-8 * h + 8 * g, 360 * w, 0, (-6 * h, 0, 6 * S(f)), salto=.20 * h, **par('pe', 28 * h), **par('orelha', 0, 0, 44 * h - 6 * g))
Z = esp(0)
at = cena((0, Z), (.16, c_(20, -8, 0, (14, 0, 0), pos=(0, 0, .02))), (.24, c_(20, 8, 0, (16, 0, 0), pos=(0, 0, .02))), (.36, c_(-20, 0, 0, (-10, 0, 0), pos=(0, 0, -.10), **par('orelha', 0, 0, 46))), (.46, c_(14, 0, 0, (16, 0, 0), pos=(0, 0, .16), salto=.12, **par('orelha', 0, 0, -10), **par('pe', 40)), 'cai'), (.53, c_(24, 0, 0, (18, 0, 0), pos=(0, 0, .30), **par('orelha', 0, 0, 10)), 'bate'), (.68, c_(12, 0, 0, (6, 0, 0), pos=(0, 0, .22))), (.84, c_(-4, 0, 0, pos=(0, 0, .08), salto=.05, **par('orelha', 0, 0, 24))), (1, Z))
leva = c_(-20, 12, 12, (-10, -8, 6), pos=(0, 0, -.08), **par('orelha', 0, 0, 30)); dob = c_(10, -4, -6, (14, 4, -4), pos=(0, 0, -.06))
da = cena((0, Z), (.13, leva, 'bate'), (.24, {**leva, 'corpo': (-16, 9, 15)}), (.46, dob), (.62, c_(6, 0, 4, (8, 0, 0), pos=(0, 0, -.03))), (1, Z))
fim = c_(8, 14, 62, (6, 8, 4), orelha_E=(0, 0, 40), orelha_D=(0, 0, 24)); qu = cena((0, Z), (.08, leva, 'bate'), (.22, c_(10, 0, -16, (14, 0, -6))), (.36, c_(0, 6, 22, (12, 0, 6))), (.54, fim, 'cai'), (.62, {**fim, 'corpo': (8, 14, 52)}, 'bate'), (.72, fim, 'cai'), (1, fim))
fecha(m, dict(espera=esp, andar=anda, ataque=at, dano=da, vitoria=vit, queda=qu), {'crina1': (3, 0, 3), 'crina2': (4, 0, 5), 'fita1': (5, 0, 6)}, {}, dict(espera=2.4, andar=.9, ataque=1.4, dano=.9, vitoria=1.6, queda=2.0), {})
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); OV[:] = rv.pousa(m, cara, 37 * K, y_(416), 8 * K); print('olho', OV); OV[1] = uni(OV[1] * V(.8, .4, 1))
MED = rv.medidas('gevim', OV[0], OV[1], KO, dict(y=round(y_(443), 4), z=round(z_(962), 4), l=.004, fim=round(z_(955), 4), k=.08, teto=round(y_(443), 4), pintada=0), iris=[[250, 180, 236], [216, 108, 196], [140, 48, 130]], longe=4.2); MED['olho'] = plano(OV, 8)
CARAS = rv.caras(dict(abre=1.9, bravo=.35, pupila=.8, boca=1., sorriso=0), feliz=dict(boca=1., sorriso=0), animado=dict(boca=1., sorriso=0), bravo=dict(boca=.7, sorriso=0, bravo=1.3), assustado=dict(boca=.9, pupila=.45), piscadinha=dict(boca=1., sorriso=0), triste=dict(boca=0), dormindo=dict(boca=0, arco=.35), desconfiado=dict(boca=0), ferido=dict(boca=.6))
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS))
