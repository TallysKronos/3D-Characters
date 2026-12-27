"""239 Bolhim, bebe: baleia-bolha azul de barriga creme pregueada e onda creme na testa, arco de bambu por cima, no vermelho com corda torcida e concha, manta vermelha atras, nadadeiras laranja e cauda em laco. A arte mostra a boquinha aberta com lingua: o queixo e uma tampa creme que escorrega para dentro da barriga.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=784)."""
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
_AZ, _CR, _VM, _BB, _LJ = ('274a92', '1a3168'), ('fef0de', 'dcc2b2'), ('c43544', '861f30'), ('f6cc78', 'cf9a48'), ('fc9850', 'd4702e')
azul, creme, verm, bambu, lar = (dupla(*c) for c in (_AZ, _CR, _VM, _BB, _LJ)); AZ, AZE, CR, CRE, VM, VME, BB, BBE, LJ, LJE, TINTA, LING, GOELA = map(c1, (*_AZ, *_CR, *_VM, *_BB, *_LJ, '101426', 'd8505c', '6a1828'))
R = Regua(.0025, 1047, 490); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Bolhim', (1024, 1024), 15000, min_tri=300)
m.osso('cabeca', None, p(0, 1047, 430)); m.osso('queixo', 'cabeca', p(0, 1047, 352)); m.osso('nadadeira', 'cabeca', p(84, 1008, 416), True); m.osso('leme', 'cabeca', p(0, 1156, 405)); m.osso('cauda1', 'cabeca', p(0, 1040, 256)); m.osso('cauda2', 'cauda1', p(0, 1098, 205))
def traco(u, v, pts, n=5):
    Q = suave(np.array(pts, float), n); d = np.zeros(np.shape(u), bool)
    for a, b in zip(Q, Q[1:]):
        e = b[:2] - a[:2]; k = np.clip(((u - a[0]) * e[0] + (v - a[1]) * e[1]) / (e @ e + 1e-9), 0, 1); d |= np.hypot(u - a[0] - k * e[0], v - a[1] - k * e[1]) < a[2] + k * (b[2] - a[2])
    return d
# ---- bola
RX, RY, RZ = 111, 104.5, 109; barr = lambda X: np.interp(X, [938, 955, 975, 1000, 1040, 1080, 1110, 1160], [384.5, 388, 401, 419, 443, 458, 465, 470])
def pele(t):
    X, Y, x = R.X(t.z), R.Y(t.y), t.x / K; a = abs(x); f = X < 1030; t.cor(AZ); b = Y > barr(X); t.cor(AZE, ~b & (((X - 1015) / 118) ** 2 + ((Y - 345) / 100) ** 2 > 1) & (X > 1050) & (Y > 330)); t.cor(CR, b); t.cor(CRE, b & ((t.n[..., 1] < -.66) | (Y > 470)))
    for c in (0, 1): t.cor(CRE, b & (Y > 418 - 12 * c) & (abs(a - c * (60 - .0030 * np.maximum(0, Y - 398) ** 2)) < .9))
    t.cor(CR, f & ~b & traco(x, Y, [(-80, 352, .5), (-60, 333, 4), (-40, 320, 8), (-16, 313, 9), (3, 308, 5.5), (16, 311, 4.6), (20, 320, 3.4), (14, 327, 2.2), (5, 326, 1)])); t.cor(CR, f & ~b & traco(x, Y, [(-24, 322, 8), (-19, 335, 8), (-5, 344, 8.5), (14, 346, 7.5), (34, 340, 6), (52, 328, 4), (65, 313, 1)]))
    u = f & (Y > 386) & ((a / 18.5) ** 2 + (np.maximum(0, Y - 392) / 25) ** 2 < 1); t.cor(GOELA, u); t.cor(LING, u & ((a / 14) ** 2 + ((Y - 409) / 17) ** 2 < 1)); return t.img
LA, VO = np.radians(np.linspace(0, 180, 17)), np.radians(np.linspace(-180, 180, 33)); ball = [[p(RX * np.sin(l) * np.sin(v), 1047 - RZ * np.sin(l) * np.cos(v), min(488.5, 386.5 - RY * np.cos(l))) for v in VO] for l in LA]
couro(m, ('cabeca',), ball, np.ones((17, 33, 1)), pele, 2., p(0, 1047, 386)); m.pecas[-1]['par'] = False      # inteira, sem espelho: a onda da testa e so de um lado
# ---- queixo: tampa da boca, gira para baixo e some dentro da barriga
def sup(a, Y, f=1.): q = 1 - (a / RX) ** 2 - ((Y - 386.5) / RY) ** 2; return p(a, 1047 - (RZ * np.sqrt(q) + f), Y)
chapa(m, 'queixo', [[sup(s * 25 * np.sqrt(1 - (r * .96) ** 2.6), 381.5 + 41 * r, -2.2 if abs(s) == 1 or r in (0, 1) else 1.) for s in (-1, -.8, -.5, -.25, 0, .25, .5, .8, 1)] for r in (0, .09, .25, .42, .6, .76, .89, 1)], 1.6 * K, lambda t: t.cor(CR).img, (0, 0, 1), False, 1.6)
# ---- arco de bambu
AR = suave(np.array([(0, 1028, 277), (34, 1030, 281), (64, 1034, 295), (89, 1040, 320), (107, 1046, 352), (115, 1050, 385), (113, 1052, 410)], float), 2); friso(m, 'cabeca', [p(-a, X, Y) for a, X, Y in AR[:0:-1]] + [p(*q) for q in AR], 8.2 * K, bambu, False, 9)
for i in (3, 7): c = V(*p(*AR[i])); e = uni(V(*p(*AR[i + 1])) - V(*p(*AR[i - 1]))); m.tubo('cabeca', [(*(c + e * h * K), r * K, r * K) for h, r in ((-5, 8), (-3, 10), (3, 10), (5, 8))], bambu, 9, (0, 0, 1), True, dens=.8, tang=[tuple(e)] * 4)
# ---- manta
MT = [[(0, 1032, 275), (10, 1032, 276), (20, 1033, 279), (29, 1035, 283)], [(0, 1064, 267), (20, 1064, 269), (42, 1064, 278), (61, 1063, 294)], [(0, 1098, 268), (27, 1097, 271), (56, 1095, 284), (82, 1093, 307)], [(0, 1130, 279), (25, 1129, 282), (54, 1123, 296), (80, 1108, 326)], [(0, 1152, 300), (22, 1151, 304), (50, 1141, 319), (70, 1120, 339)], [(0, 1156, 319), (18, 1155, 325), (42, 1147, 337), (56, 1132, 342)]]
MG = np.array(MT, float); MG = np.array([suave(l, 2) for l in MG]); MG = np.stack([suave(MG[:, i], 2) for i in range(MG.shape[1])], 1); MF = [[p(-a, X, Y) for a, X, Y in l[:0:-1]] + [p(*q) for q in l] for l in MG]
def manta(t): t.cor(VM); t.cor(VME, (t.r > .92) | (abs(abs(t.c - .5) - .27 * t.r) < .008 + .02 * t.r) & (t.r > .2)); return t.img
GM = chapa(m, 'cabeca', MF, 3.4 * K, manta, (0, 1, -.4), False, 1.5); forro(m, 'cabeca', GM, (0, 1, -.4), 4.8 * K, lambda t: t.cor(VME).img, False)
# ---- no, alca, corda torcida e concha
for a, X, Y, r in ((13, 1024, 263, 10.5), (9, 1042, 258, 10), (0, 1014, 268, 9.5), (0, 1030, 252, 11), (0, 1048, 263, 9)): elip(m, 'cabeca', p(a, X, Y), (r * K, r * .92 * K, r * K), verm, a > 0, 9)
friso(m, 'cabeca', [p(*q) for q in suave(np.array([(0, 1020, 262), (0, 1010, 270), (0, 1009, 281), (0, 1014, 291)], float), 2)], 6.8 * K, verm, False, 9)
CO = suave(np.array([(0, 1036, 256), (0, 1050, 240), (0, 1064, 223), (0, 1082, 210), (0, 1104, 204), (0, 1130, 202), (0, 1148, 198), (0, 1162, 191)], float), 3); CP = np.array([p(*q) for q in CO]); CT = uni(np.gradient(CP, axis=0)); meio = 11
def corda(o, i, j, volta):
    n = j - i
    def f(t): q = (t.u + t.v * volta) % 1; t.cor(VM); t.cor(AZ, q > .5); t.cor(TINTA, (q % .5 < .06)); return t.img
    m.tubo(o, [(*c, r * K, r * K) for c, r in zip(CP[i:j + 1], [6.8 + .7 * (k % 2) for k in range(n + 1)])], f, 9, (1, 0, 0), tampa=False, livre=True, dens=2., tang=list(CT[i:j + 1]))
corda('cauda1', 0, meio, 4); corda('cauda2', meio - 1, len(CO) - 1, 4); c, e = V(*p(0, 1163, 190)), uni(V(*p(0, 1178, 162)) - V(*p(0, 1163, 190)))
m.tubo('cauda2', [(*(c + e * h * K), r * K, r * K) for h, r in ((-9, 7), (-5, 10.5), (4, 10.5), (8, 7))], verm, 10, (1, 0, 0), livre=True, tang=[tuple(e)] * 4)
def concha(t): g = (t.c * 5) % 1; t.cor(CR); t.cor(CRE, (g < .10) | (g > .92)); t.cor(CRE, t.r < .12); return t.img
LQ = []
for r in (0, .4, .75, 1.):
    L = []
    for i in range(21): s = i / 10 - 1; g = np.radians(62) * s; lob = 1 - .10 * (1 - abs(np.sin(np.pi * i / 4))) * (r > .5) * (1.6 if r == 1 else .5); u = 46 * np.sin(g) * lob * r + 5 * s * (1 - r); w = 42 * np.cos(g) * lob * r; L.append(tuple(c + e * (4 + w) * K + V(u * .80 * K, 0, 0) - uni(V(0, e[2], -e[1])) * u * .55 * K + uni(V(0, e[2], -e[1])) * 2 * K * abs(np.sin(np.pi * i / 4)) * r))
    LQ.append(L)
chapa(m, 'cauda2', LQ, 5 * K, concha, (0, .6, 1), False, 2.)
# ---- nadadeiras em folha
def nad(t):
    s, v = t.r, abs(t.c - .5) * 2; t.cor(LJ); t.cor(LJE, t.c > .93); u, w = (s - .40) / .32, (t.c - .40) / .27; t.cor(CR, u * u + w * w < 1); t.cor(AZ, ((s - .44) / .23) ** 2 + ((t.c - .33) / .17) ** 2 < 1); return t.img
NS = [(0, 74, 1000, 412, 3), (.16, 87, 1012, 416, 17), (.34, 101, 1028, 421, 24), (.52, 114, 1044, 427, 25.5), (.70, 127, 1060, 433, 21), (.86, 139, 1074, 439, 12), (1, 149, 1086, 444, 1)]
GN = chapa(m, 'nadadeira', [[p(a + 3 * (1 - h * h), X - 4 * h - 4 * (1 - h * h), Y + b * h) for h in (-1, -.6, -.2, .2, .6, 1)] for s, a, X, Y, b in NS], 5 * K, nad, (1, .2, .7), True, 2.); forro(m, 'nadadeira', GN, (1, .2, .7), 6.4 * K, azul, True)
# ---- cauda em laco
elip(m, 'leme', p(0, 1156, 403), (15 * K, 17 * K, 14 * K), azul, False, 11, 'z')
def leque(t): v = t.c; t.cor(VM); t.cor(VME, v > .9); t.cor(CR, (v < .62 - .1 * t.r) & (t.r > .06)); t.cor(AZ, ((t.r - .46) / .34) ** 2 + ((v - .27) / .17) ** 2 < 1); return t.img
LS = [(3, 1167, 404, 7), (16, 1174, 403, 17), (32, 1182, 402, 23), (49, 1190, 402, 22), (65, 1198, 403, 14), (80, 1205, 405, 1)]; chapa(m, 'leme', [[p(a, X + 3 * (1 - h * h), Y + b * h) for h in (-1, -.5, 0, .5, 1)] for a, X, Y, b in LS], 5 * K, leque, (0, .1, -1), True, 1.8)
m.tubo('leme', [(*p(0, X, 404), r * K, r * 1.5 * K) for X, r in ((1160, 8), (1163, 11), (1172, 11), (1175, 8))], bambu, 11, (0, 1, 0), livre=True, tang=[(0, 0, 1)] * 4)
# ---- movimento: pulinhos; no ataque salta, cai de barriga e aperta o chao tremendo
c_ = lambda x=0, y=0, z=0, n=0, **k: {'cabeca': (x, y, z), **par('nadadeira', 0, 0, n), **k}
esp = lambda f: c_(2 * S(f), 0, 2.2 * S(f, 1, .2), 7 * S(f, 2))
def anda(f): h, g = pula(f); return c_(-9 * h + 7 * g, 0, 5 * S(f), 26 * h - 8 * g, salto=.09 * h)
def vit(f): h, g = pula(f); w = f * f * (3 - 2 * f); return c_(-12 * h + 8 * g, 360 * w, 0, 38 * h, salto=.20 * h)
Z = esp(0); ap = lambda z: c_(9, 0, z, -22, pos=(0, 0, .26))
at = cena((0, Z), (.20, c_(12, 0, 0, -14, pos=(0, 0, -.05))), (.38, c_(-26, 0, 0, 42, pos=(0, 0, .10), salto=.42)), (.44, c_(-16, 0, 0, 44, pos=(0, 0, .18), salto=.44)), (.54, c_(14, 0, 0, -24, pos=(0, 0, .26)), 'cai'), (.59, ap(4)), (.64, ap(-4)), (.69, ap(3)), (.74, ap(-2)), (.88, c_(-6, 0, 0, 10, pos=(0, 0, .08), salto=.05)), (1, Z))
leva = c_(-20, 12, 12, 30, pos=(0, 0, -.08)); dob = c_(10, -4, -6, -10, pos=(0, 0, -.06))
da = cena((0, Z), (.13, leva, 'bate'), (.24, {**leva, 'cabeca': (-16, 9, 15)}), (.46, dob), (.62, c_(6, 0, 4, pos=(0, 0, -.03))), (1, Z))
fim = c_(6, 16, 62, -8); qu = cena((0, Z), (.08, leva, 'bate'), (.22, c_(10, 0, -16, 16)), (.36, c_(0, 6, 22, 10)), (.54, fim, 'cai'), (.62, {**fim, 'cabeca': (6, 16, 53)}, 'bate'), (.72, fim, 'cai'), (1, fim))
fecha(m, dict(espera=esp, andar=anda, ataque=at, dano=da, vitoria=vit, queda=qu), {'cauda1': (3, 0, 3), 'cauda2': (5, 0, 5), 'leme': (0, 9, 0)}, {}, dict(espera=2.4, andar=.9, ataque=1.4, dano=.9, vitoria=1.6, queda=2.0), {})
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); GIRO, A, B = 0, 13 * K, 19.5 * K; OC = V(*sup(50, 371, 0)); NO = uni(np.cross(V(*sup(60, 371)) - V(*sup(40, 371)), V(*sup(50, 361)) - V(*sup(50, 381)))); print('olho', OC, NO); NO = uni(NO * V(.9, .4, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '8ee6ac', '35599f', '101426', (-.022, .0015, .0028, .0042, .0050), oval=True)
yb = R.p(0, 0, 386)[1]; MED = rv.medidas('bolhim', OC, NO, KO, dict(y=round(float(yb), 4), z=round(float(p(0, 938, 386)[2]), 4), l=round(18 * K, 4), fim=round(float(p(0, 948, 386)[2]), 4), k=.08, teto=round(float(yb), 4), pintada=0), iris=[[190, 250, 206], [142, 230, 172], [84, 180, 128]], longe=4.2); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 0, .004, oval=True)
CARAS = rv.caras(dict(abre=1.95, bravo=0, pupila=1., boca=.7, sorriso=0), feliz=dict(boca=.8, arco=.9, sorriso=0), animado=dict(boca=1., sorriso=0), bravo=dict(boca=.7, sorriso=0), assustado=dict(boca=.8), piscadinha=dict(boca=.7, sorriso=0), triste=dict(boca=0), dormindo=dict(boca=0, arco=.3), desconfiado=dict(boca=0), ferido=dict(boca=.6))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
