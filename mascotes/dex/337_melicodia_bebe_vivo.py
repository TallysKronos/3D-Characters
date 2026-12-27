"""337 Melicodia, bebe: ovo de colmeia facetado cor de creme, hexagono ambar na testa, olhos em folha verdes sem pupila, dobrinha em V no lugar da boca, duas antenas escuras dobradas e um cabinho escuro de um lado so com pipa ambar em cruz de varetas. A boca da arte e so traco: nao tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=693)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from anima import cena, S
from vivo import *
from maka import Molde, risco
import rosto_vivo as rv
SV = lambda L, n=2: suave(np.array(L, float), n)
_CR, _LA, _BX, _AM, _ES, _VR = ('fff1d6', 'e6bc98'), ('ecc8a6', 'c2a487'), ('c8ab8e', 'a58768'), ('fbae35', 'c47e1e'), ('575562', '38353c'), ('fdf0d4', 'd9b494')
creme, lado_, ambar, escuro, vareta = (dupla(*c) for c in (_CR, _LA, _AM, _ES, _VR)); CR, CRE, LA_, LAE, BX, BXE, AM, AME, ES, ESE, VR, VRE, FIO, TINTA = map(c1, (*_CR, *_LA, *_BX, *_AM, *_ES, *_VR, '694a2a', '1a1418'))
R = Regua(.0024, 1008, 481); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Melicodia bebe', (1024, 1024), 15000, min_tri=300); M = Molde(m, R)
m.osso('cabeca', None, p(0, 1008, 450)); m.osso('orelha', 'cabeca', p(37, 1000, 304), True); m.osso('cauda1', 'cabeca', p(102, 1078, 380)); m.osso('cauda2', 'cauda1', p(155, 1147, 280))
# ---- cara: um painel so, abaulado, com a aresta marron em volta
XC = [(299, 1001), (316, 966), (354, 935), (376, 925), (397, 918), (416, 922), (434, 928)]; BD = [(56, 1005, 302), (69, 1003, 324), (87, 999, 357), (96, 997, 373), (104, 995, 388), (74, 977, 411), (43, 958, 434)]; FA = (0, .12, .28, .46, .66, .84, 1)
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(FIO, (t.u > .978) | (t.v > .984)); h = np.maximum(a, a * .47 + abs(Y - 333) * 1.02); q = h; hx = (a < 30) & (abs(Y - 333) < 28 - .47 * a); hi = (a < 27.6) & (abs(Y - 333) < 25.2 - .47 * a); t.cor(TINTA, hx); t.cor(AM, hi)
    t.cor(TINTA, risco(a, Y, [(0, 415, 1.5), (11, 406.5, 1.5)]) & (Y > 400)); return t.img
GC = [[p(b[0] * f, x + (b[1] - x) * f ** 2.1, y + (b[2] - y) * f) for f in FA] for (y, x), b in zip(XC, BD)]
couro(m, ('cabeca',), GC, np.ones((len(BD), len(FA), 1)), cara, 3., p(0, 1010, 390))
def liso(a, b):      # emendas de um mesmo painel nao levam risco
    return any(min(abs(a - i).sum() + abs(b - j).sum(), abs(a - j).sum() + abs(b - i).sum()) < 1e-6 for i, j in ((np.array(p(*u)), np.array(p(*v))) for u, v in ((T1, MB), (S_, BB), (S_, BF))))
# ---- paineis chapados dos lados, de baixo e de tras
def painel(pts, cor, olha, par=True, dens=1.2):
    Q = np.array([p(*q) for q in pts], float)
    def f(t):
        X = np.stack([t.x, t.y, t.z], -1); d = []
        for a, b in zip(Q, np.roll(Q, -1, 0)): e = b - a; d.append(np.linalg.norm(X - a - e * np.clip((X - a) @ e / (e @ e), 0, 1)[..., None], axis=-1) + (9 if abs(a[0]) + abs(b[0]) < 1e-9 or liso(a, b) else 0))
        t.cor(cor); t.cor(FIO, np.min(d, 0) < 1.1 * K); return t.img
    m.placa('cabeca', [p(*q) for q in pts], f, olha=olha, par=par, dens=dens)
T1, S_, L_ = (56, 1005, 302), (104, 995, 388), (43, 958, 434); BF, B0, BB, MB, TB = (63, 1004, 481), (30, 966, 481), (60, 1055, 481), (104, 1086, 390), (54, 1052, 304)
painel([T1, TB, MB], LA_, (1, .4, 0)); painel([T1, MB, S_], LA_, (1, .4, 0)); painel([S_, MB, BB], LAE, (1, -.4, 0)); painel([S_, BB, BF], LAE, (1, -.4, 0)); painel([L_, S_, BF], LAE, (.7, -.3, .6))
def baixo(t): t.cor(BX); t.cor(FIO, t.r < .04); return t.img
chapa(m, 'cabeca', [[p(-43, 958, 434), p(-22, 937, 434), p(0, 928, 434), p(22, 937, 434), p(43, 958, 434)], [p(-63, 1004, 481), p(-30, 970, 481), p(0, 962, 481), p(30, 970, 481), p(63, 1004, 481)]], 1.4 * K, baixo, (0, -.4, 1), False, 1.4)
painel([(56, 1005, 302), (0, 1001, 299), (0, 1052, 301), (54, 1052, 304)], CRE, (0, 1, 0)); painel([(0, 962, 481), B0, BF, BB, (0, 1055, 481)], BXE, (0, -1, 0))
I1, I2, I3 = (46, 1062, 318), (80, 1091, 389), (46, 1068, 448); painel([(0, 1062, 318), I1, I2, (0, 1096, 389)], CR, (0, .2, -1)); painel([(0, 1096, 389), I2, I3, (0, 1068, 448)], CRE, (0, -.2, -1))
painel([(0, 1052, 301), TB, I1, (0, 1062, 318)], CRE, (0, .6, -1)); painel([TB, MB, I2, I1], LA_, (.7, .3, -1)); painel([MB, BB, I3, I2], LAE, (.7, -.4, -1)); painel([(0, 1068, 448), I3, BB, (0, 1055, 481)], BX, (0, -.6, -1))
# ---- antenas dobradas, de quatro faces
def ant(t): t.cor(ES); t.cor(ESE, (t.n[..., 1] < -.1) | (t.n[..., 2] < -.4) | (abs(t.v - .5) < .02)); return t.img
AN = [((37, 1002, 309), 8.6, 9), ((40, 1000, 290), 10.4, 12), ((46, 996, 269), 13.4, 16), ((60, 990, 257), 15.4, 18), ((76, 984, 249), 15, 17)]; P_ = np.array([p(*q[0]) for q in AN]); m.tubo('orelha', [(*q, a[1] * 1.2 * K, a[2] * 1.2 * K) for q, a in zip(P_, AN)], ant, 4, (0, 0, 1), True, 1.8, giro=np.pi / 4, tang=uni(np.gradient(P_, axis=0)))
# ---- cabinho e pipa
M.fio('cauda1', SV([(100, 1078, 382), (107, 1088, 366), (120, 1104, 350), (136, 1124, 337), (148, 1139, 318), (153.5, 1146, 298), (155, 1147, 276)], 2), 5, escuro, False, 8)
U = np.array((.95, .33, 0)); C = np.array((155, 1147, 208.))
def pano(t): t.cor(AM); t.cor(AME, (t.c > .5) & (t.h < .5)); return t.img
M.losango('cauda2', (155, 1147, 270), tuple(U), (0, 0, -1), 55, 124, .5, pano, 3.)
for e, L in ((np.array((0, 0, 1.)), 62), (U, 54)):
    M.fio('cauda2', [tuple(C + e * L * s) for s in (-1, -.5, 0, .5, 1)], 5.4, vareta, False, 8)
    for s in (1, -1):
        for d, r in ((-3, 9.4), (6, 8.6)): elip(m, 'cauda2', p(*(C + e * s * (L + d))), (r * K,) * 3, vareta, False, 9)
elip(m, 'cauda2', p(*C), (9 * K,) * 3, vareta, False, 9)
# ---- movimento: pulinhos de pedra, com as antenas ouvindo; no ataque salta e da de testa
c_ = lambda x=0, y=0, z=0, n=0, **k: {'cabeca': (x, y, z), **par('orelha', n, 0, 0), **k}
esp = lambda f: c_(1.4 * S(f), 0, 2.4 * S(f, 1, .2), 6 * S(f, 2))
def anda(f): h, g = pula(f); return c_(-7 * h + 5 * g, 0, 7 * S(f), 20 * h - 10 * g, salto=.10 * h)
def vit(f): h, g = pula(f); w = f * f * (3 - 2 * f); return c_(-8 * h + 6 * g, 360 * w, 0, 26 * h, salto=.18 * h)
Z = esp(0); at = cena((0, Z), (.22, c_(-16, 0, 0, -22, pos=(0, 0, -.08))), (.38, c_(-20, 0, 0, 24, pos=(0, 0, .06), salto=.24)), (.50, c_(34, 0, 0, -30, pos=(0, 0, .30), salto=.05), 'cai'), (.58, c_(24, 0, 0, 14, pos=(0, 0, .26), salto=.04)), (.72, c_(-8, 0, 0, 8, pos=(0, 0, .14))), (.86, c_(4, 0, 0, -4, pos=(0, 0, .04))), (1, Z))
leva = c_(-18, 12, 10, 26, pos=(0, 0, -.08)); da = cena((0, Z), (.13, leva, 'bate'), (.26, {**leva, 'cabeca': (-14, 9, 14)}), (.48, c_(9, -4, -6, -10, pos=(0, 0, -.06))), (.64, c_(-4, 0, 3, pos=(0, 0, -.03))), (1, Z))
fim = c_(4, 14, 58, -16, cauda1=(-96, 0, 0)); qu = cena((0, Z), (.08, leva, 'bate'), (.24, c_(8, 0, -14, 12)), (.38, c_(0, 6, 20, 8)), (.56, fim, 'cai'), (.64, {**fim, 'cabeca': (4, 14, 50)}, 'bate'), (.74, fim, 'cai'), (1, fim))
fecha(m, dict(espera=esp, andar=anda, ataque=at, dano=da, vitoria=vit, queda=qu), {'cauda1': (4, 0, 4), 'cauda2': (6, 0, 7)}, {}, dict(espera=2.4, andar=.9, ataque=1.3, dano=.9, vitoria=1.5, queda=2.0), {})
def pousa_couro(G, pinta, *a):      # o pousa le a grade da pele, que o couro nao guarda
    q = m.pecas[rv.peca(m, pinta)]; q['P'] = np.array(G, float); s = rv.pousa(m, pinta, *a); del q['P']; return s
rv.separa_forro(m); rv.margem(m); GIRO, RET, A, B = 42, 24, 34 * K, 12.6 * K; OC, NO = pousa_couro(GC, cara, 48.5 * K, float(R.p(0, 0, 380)[1]), 16 * K); print('olho', OC, NO); OC = OC + NO * 2.2 * K
def folha(t):
    from vivo import eixos
    LA, AL = eixos(NO, GIRO); d = np.stack([abs(t.x), t.y, t.z], -1) - OC; t.cor(TINTA); u, v = d @ LA / A, d @ AL / B; t.cor(c1('21bc9e'), (abs(v) < .80 * np.clip(1 - abs(u) ** 1.75, 0, 1)) & (abs(u) < .92)); return t.img
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '21bc9e', 'fff1d6', '1a1418', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('melicodiaBebe', OC, NO, KO, iris=[[60, 214, 184], [33, 188, 158], [24, 150, 128]], longe=4.6); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, RET, .004)
CARAS = rv.caras(dict(abre=1.7, bravo=.3, pupila=.02, boca=0, sorriso=0), feliz=dict(arco=.8, sorriso=0), animado=dict(abre=1.95, bravo=0, sorriso=0), bravo=dict(bravo=1.2, sorriso=0), assustado=dict(abre=2., bravo=-.2, sorriso=0), piscadinha=dict(sorriso=0), triste=dict(sorriso=0), dormindo=dict(arco=.3, sorriso=0), desconfiado=dict(sorriso=0), ferido=dict(sorriso=0))
for q in CARAS.values(): q['boca'] = 0; q['pupila'] = .02      # a arte nao tem pupila nem boca que abre
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
