"""237 Bobim, bebe: caracol-coelho azul, casco redondo com espiral creme dos lados, capuz creme com ziguezagues, orelhas de coelho (a esquerda dobra para tras), nariz em triangulo, dois pezinhos e cauda de corda com leque de papel. A boca e um risquinho pintado.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=765)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from anima import cena, S
from vivo import *
from voo import molde, poli
import rosto_vivo as rv
_AZ, _CR, _MG, _VD = ('3a3da6', '25266e'), ('fdead6', 'd4b4a4'), ('c93a76', '8c2852'), ('7cd8ba', '48a088')
azul, creme, mag, verd = (dupla(*c) for c in (_AZ, _CR, _MG, _VD)); AZ, AZE, CR, CRE, MG, MGE, VD, VDE, TINTA, DEN = map(c1, (*_AZ, *_CR, *_MG, *_VD, '0e0e2c', 'b8968c'))
R = Regua(.0022, 1070, 523); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Bobim', (1024, 1024), 15000, min_tri=300)
m.osso('corpo', None, p(0, 1080, 420)); m.osso('cabeca', 'corpo', p(0, 1030, 430)); m.osso('orelha', 'cabeca', p(46, 978, 286), True); m.osso('pe', 'corpo', p(50, 1000, 500), True); m.osso('cauda1', 'corpo', p(0, 1130, 272)); m.osso('cauda2', 'cauda1', p(0, 1153, 234))
def traco(u, v, pts, n=5):
    Q = suave(np.array(pts, float), n); d = np.zeros(np.shape(u), bool)
    for a, b in zip(Q, Q[1:]):
        e = b[:2] - a[:2]; k = np.clip(((u - a[0]) * e[0] + (v - a[1]) * e[1]) / (e @ e + 1e-9), 0, 1); d |= np.hypot(u - a[0] - k * e[0], v - a[1] - k * e[1]) < a[2] + k * (b[2] - a[2])
    return d
anel = lambda q, n=23: [p(q[4] * np.sin(g) ** .92 if 0 < g < 3.14 else 0, (q[0] + q[2]) / 2 + (q[0] - q[2]) / 2 * np.cos(g), (q[1] + q[3]) / 2 + (q[1] - q[3]) / 2 * np.cos(g)) for g in np.linspace(0, np.pi, n)]
def pele_(o, L, pinta, dens=2.): molde(m, o, [anel(q) for q in suave(np.array(L, float), 2).clip(0)], pinta, dens); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# ---- casco
ESP = [(1106, 505, 6), (1074, 490, 7), (1066, 460, 7.5), (1076, 430, 7.5), (1101, 415, 7.5), (1126, 425, 7.5), (1134, 446, 7), (1120, 463, 6), (1101, 465, 4), (1088, 455, .8)]
def casco_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; d = np.hypot(X - 1104, (Y - 424) * .97); t.cor(AZ); t.cor(AZE, (t.n[..., 1] < -.80)); ar = np.where(Y < 395, 60, 90 * np.sqrt(np.clip(1 - ((505 - np.clip(Y, 395, 505)) / 110) ** 2, 0, 1))); l = (X > 1008) & (a > np.where(X > 1120, ar, 60))
    t.cor(AZE, l & (d < 77) & (d > 64) & (Y < 418) & (X > 1084)); s = l & (Y < 384) & (d >= 90); t.cor(MG, s & (d < 114)); t.cor(CR, l & (d < 92) & (d > 78)); t.cor(CR, s & (d < 101) & (X > 1070)); t.cor(VD, s & (d < 104) & (d > 91) & (X < 1070)); t.cor(CR, l & (d < 84) & traco(X, Y, ESP))
    c = (t.z < 0) & (a <= 92) & (X > 1120); w = np.clip(1 - a / 92, 0, 1); zz = 7 * (abs((a / 23) % 2 - 1) - .5) * 2 * np.minimum(1, w * 3); cima, baixo = 372 - 12 * w, 397 - 3 * w; t.cor(MG, c & (Y > 336 - 10 * w + zz) & (Y < cima)); t.cor(CR, c & (Y >= cima) & ((Y < baixo) | (a > ar) & (Y > 380)) & (d > 78)); t.cor(CR, c & (Y >= cima) & (Y < baixo) & (a < 62)); return t.img
pele_('corpo', [(985, 385, 985, 385, 0), (990, 318, 1006, 482, 62), (1006, 283, 1022, 506, 100), (1036, 262, 1044, 515, 122), (1070, 255, 1076, 519, 130), (1108, 259, 1110, 519, 131), (1142, 274, 1144, 512, 122), (1172, 304, 1172, 492, 101), (1192, 342, 1190, 462, 68), (1202, 380, 1201, 424, 30), (1204, 401, 1204, 401, 0)], casco_, 2.1)
# ---- cara redonda dentro do capuz
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(AZ); t.cor(AZE, (Y > 478 + .10 * a) | (Y < 389 + .0035 * a * a)); f = X < 975
    t.cor(TINTA, f & traco(a, Y, [(0, 463, 1.2), (6, 462.4, 1.2), (12, 458, .7)])); return t.img
pele_('cabeca', [(927, 414, 927, 414, 0), (929, 390, 932, 440, 30), (936, 364, 944, 466, 57), (952, 342, 962, 489, 79), (976, 326, 986, 506, 93), (1008, 320, 1014, 514, 97), (1036, 330, 1040, 508, 86), (1052, 420, 1052, 420, 0)], cara, 3.)
m.tubo('cabeca', [(*p(0, 935, 443), 9.5 * K, 2.6 * K), (*p(0, 929, 444), 9 * K, 3.4 * K), (*p(0, 925, 448), 3.6 * K, 3 * K), (*p(0, 927, 454), .5 * K, .5 * K)], mag, 8, (0, 1, 0), livre=True, dens=2.)
# ---- capuz com ziguezagues
AT = suave(np.array([(0, 972, 283), (30, 975, 286), (60, 986, 296), (88, 1006, 314), (110, 1030, 338), (124, 1046, 362)], float), 3); FR = suave(np.array([(0, 908, 371), (30, 911, 375), (60, 921, 387), (88, 943, 405), (110, 971, 423), (124, 1003, 436)], float), 3); CC = np.array((0, 1040, 420.))
def cap(i, r): q = AT[i] * (1 - r) + FR[i] * r; d = (q - CC) * V(1, 1, 1); return p(*(q + d / np.linalg.norm(d) * 15 * np.sin(np.pi * r) * V(1, 1, 1))) if i else p(0, *(q + d / np.linalg.norm(d) * 15 * np.sin(np.pi * r))[1:])
def capuz(t):
    c, r = abs(t.c - .5) * 2, t.r; z = .11 * (abs((c * 4.5) % 2 - 1) - .5) * 2; t.cor(CR); t.cor(MG, r < .34 + z); q = (r > .50 + z) & (r < .68 + z) & (c > .16) & (c < .90); t.cor(VD, q); t.cor(CRE, (c > .95) & (r > .2)); return t.img
GH = chapa(m, 'cabeca', [[V(*cap(abs(i), r)) * V(-1 if i < 0 else 1, 1, 1) for i in range(1 - len(AT), len(AT))] for r in (0, .17, .34, .5, .67, .84, 1)], 4.4 * K, capuz, (0, .6, 1), False, 2.); forro(m, 'cabeca', GH, (0, .6, 1), 5.6 * K, lambda t: t.cor(DEN).img, False)
# ---- orelhas: a direita em pe, a esquerda dobrada para tras
def orelha_(L, s, dobra):
    Q = suave(np.array(L, float), 3); P = np.array([p(*q[:3]) for q in Q]); E = V(.92 * s, -.36, 0)
    def f(t):
        t.cor(CR); w = abs(t.c - .5); l = np.interp(t.r, [.06, .45, .62, .86], [.05, .30, .28, 0]); t.cor(MG, (w < l) & (t.c < .99) & (t.r > .06) & (t.r < dobra)); t.cor(MGE, (w < l) & (t.c < .99) & (t.r > dobra - .10) & (t.r < dobra)) if dobra < .8 else None; t.cor(CRE, t.c > .995); return t.img
    T = uni(np.gradient(P, axis=0)); N = uni(np.cross(E, T)) * s
    GO = chapa(m, 'orelha_E' if s > 0 else 'orelha_D', [[P[i] + E * Q[i, 3] * K * h - N[i] * (1 - h * h) * Q[i, 3] * .22 * K for h in (-1, -.5, 0, .5, 1)] for i in range(len(Q))], 4.4 * K, f, (0, .3, 1), False, 2.); forro(m, 'orelha_E' if s > 0 else 'orelha_D', GO, (0, .3, 1), 5.6 * K, lambda t: (t.cor(CR), t.cor(CRE, abs(t.c - .5) > .36), t.img)[-1], False, 1.2)
orelha_([(-46, 979, 292, 9), (-60, 980, 256, 17), (-76, 984, 220, 21), (-90, 989, 188, 17), (-105, 995, 152, 1)], -1, .86)
orelha_([(46, 978, 292, 9), (59, 981, 256, 17), (74, 987, 222, 21), (86, 1000, 192, 21), (92, 1028, 178, 20), (95, 1060, 186, 16), (98, 1092, 214, 1)], 1, .56)
# ---- pezinhos
elip(m, 'pe', p(51, 996, 509), (21 * K, 14 * K, 24 * K), mag, True, 11)
# ---- cauda de corda e leque de papel
def gomo(o, c, e, r, cor=verd, k=2):
    c, e = V(*c), uni(V(*e)); f = V(0, 0, 1) if abs(e[2]) < .8 else V(0, 1, 0)
    for i in range(k): b = c + e * r * .72 * (i - (k - 1) / 2); m.tubo(o, [(*(b + e * r * s), r * w, r * w) for s, w in ((-.46, .66), (-.2, 1), (.2, 1), (.46, .66))], cor, 10, tuple(f), False, livre=True, tang=[tuple(e)] * 4, dens=.9)
gomo('cauda1', p(0, 1130, 270), (0, .6, -1), 14 * K); friso(m, 'cauda1', [p(*q) for q in suave(np.array([(0, 1132, 266), (0, 1148, 258), (0, 1156, 246), (0, 1155, 234)], float), 3)], 7.4 * K, verd, False, 9); gomo('cauda2', p(0, 1154, 229), (0, 1, .05), 12.5 * K)
def papel(t): g = np.clip((t.c * 5).astype(int), 0, 4); t.cor(CR); t.cor(MG, (g == 2) | (g == 4) & (t.r > .45)); t.cor(CRE, abs((t.c * 5 + .5) % 1 - .5) < .05); t.cor(MGE, (g == 2) & (t.c * 5 % 1 > .62)); return t.img
LQ = [[], [], []]; topo = [(-46, 164), (-27, 153), (-26, 146), (-9, 138), (0, 132), (9, 138), (24, 144), (26, 152), (46, 164)]
for i, (u, Y) in enumerate(topo):
    for j, r in enumerate((0, .55, 1)): w = 5 * (i / 4 - 1) * (1 - r) + u * r; dob = (3 if i % 2 else -3) * r; LQ[j].append(p(w * .95 + dob, 1154 + 14 * r + w * .95 - dob, 222 * (1 - r) + Y * r))
chapa(m, 'cauda2', LQ, 3 * K, papel, (1, 0, 1), False, 2.2)
# ---- movimento: pulinhos; no ataque recolhe e rola como bola
c_ = lambda x=0, y=0, z=0, h=(0, 0, 0), **k: {'corpo': (x, y, z), 'cabeca': h, **k}
esp = lambda f: c_(1.6 * S(f), 0, 2.4 * S(f, 1, .2), (-2.5 * S(f, 1, -.1), 4 * S(f, 1, .3), 0))
def anda(f): h, g = pula(f); return c_(-9 * h + 7 * g, 0, 5 * S(f), (5 * h, 0, -3 * S(f)), salto=.085 * h, **par('pe', 26 * h))
def vit(f): h, g = pula(f); w = f * f * (3 - 2 * f); return c_(-10 * h + 8 * g, 360 * w, 0, (-8 * h, 0, 6 * S(f)), salto=.17 * h, **par('pe', 30 * h))
Z = esp(0); rol = lambda x, z, s: c_(x, 0, 0, (10, 0, 0), pos=(0, 0, z), salto=s)
at = cena((0, Z), (.20, c_(-14, 0, 0, (12, 0, 0), pos=(0, 0, -.07))), (.30, c_(-18, 0, 0, (16, 0, 0), pos=(0, 0, -.09))), (.38, rol(80, .02, .10), 'cai'), (.45, rol(180, .12, .12), 'reto'), (.52, rol(280, .22, .08), 'reto'), (.60, rol(364, .28, 0), 'bate'), (.70, c_(370, 0, 0, (-8, 0, 0), pos=(0, 0, .28))), (.85, c_(356, 0, 0, (0, 0, 0), pos=(0, 0, .12), salto=.04)), (1, {**Z, 'corpo': (360, 0, 2.4 * S(0, 1, .2))}))
leva = c_(-20, 12, 12, (-12, -8, 6), pos=(0, 0, -.08)); dob = c_(10, -4, -6, (16, 4, -4), pos=(0, 0, -.06))
da = cena((0, Z), (.13, leva, 'bate'), (.24, {**leva, 'corpo': (-16, 9, 15)}), (.46, dob), (.62, c_(6, 0, 4, (8, 0, 0), pos=(0, 0, -.03))), (1, Z))
fim = c_(4, 14, 76, (8, 10, 4)); qu = cena((0, Z), (.08, leva, 'bate'), (.22, c_(10, 0, -16, (14, 0, -6))), (.36, c_(0, 6, 22, (12, 0, 6))), (.54, fim, 'cai'), (.62, {**fim, 'corpo': (4, 14, 66)}, 'bate'), (.72, fim, 'cai'), (1, fim))
fecha(m, dict(espera=esp, andar=anda, ataque=at, dano=da, vitoria=vit, queda=qu), {'cauda1': (3, 0, 3), 'cauda2': (5, 0, 5), 'orelha': (3, 0, 3)}, {}, dict(espera=2.4, andar=.9, ataque=1.2, dano=.9, vitoria=1.6, queda=2.0), {})
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 0, 19.5 * K, 26 * K; OC, NO = rv.pousa(m, cara, 40 * K, R.p(0, 0, 421)[1], .035); print('olho', OC, NO); NO = uni(NO * V(.9, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'b8ecfc', '484bbb', '0e0e2c', (-.022, .0015, .0028, .0042, .0050), oval=True)
MED = rv.medidas('bobim', OC, NO, KO, iris=[[214, 246, 255], [184, 236, 252], [126, 190, 232]], longe=4.2); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 0, .004, oval=True)
CARAS = rv.caras(dict(abre=1.95, bravo=0, pupila=.72, boca=0, sorriso=0, olharY=.75), dormindo=dict(arco=.3), feliz=dict(arco=.9))
for q in CARAS.values(): q['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
