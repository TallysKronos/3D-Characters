"""413 Borealvo bebe, Gelo: cabecinha de urso polar lapidada como pedra de gelo que flutua, faixa marinho atravessada na testa, gola azul-gelo em V, meia moldura dourada, patinhas soltas de punho turquesa e pincel pendurado num no vermelho. A arte so mostra a boca em traco: nao tem mandibula.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=709)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni, vira
from cavaleiro_vivo import *
from feras import *
from cenas import *
from corpos import *
from anima import cena, S
from vivo import *
from maka import Molde, risco
from canino_vivo import corpo, perna, olho_solto, plano, mecha, sem_espelho
from potro import casco
from voo import poli, molde, anima_voa
from preguica import Peles, SV
import rosto_vivo as rv
from tiras import *
_CR, _AZ, _TQ, _MA, _OU, _VM = ('fdf3e2', 'd6c2b0'), ('b4cfdc', '8aa5b8'), ('39b4b6', '24868c'), ('263860', '18233e'), ('f0ae5e', 'b8763a'), ('d83a34', '9a2028')
creme, azul, turq, mari, ouro, verm = (dupla(*c) for c in (_CR, _AZ, _TQ, _MA, _OU, _VM)); CR, CRE, AZ, AZE, TQ, TQE, MA, MAE, TINTA = map(c1, (*_CR, *_AZ, *_TQ, *_MA, '1a1c2c'))
R = Regua(.0019, 1030, 540); K = R.k; I = np.interp; m = Mascote('Borealvo bebe', (1024, 1024), 15000, min_tri=300); P = Peles(m, R); p = P.p; M = Molde(m, R)
m.osso('cabeca', None, p(0, 1030, 240)); m.osso('orelha', 'cabeca', p(76, 1036, 146), True); m.osso('pata', 'cabeca', p(122, 1042, 284), True); m.osso('cauda1', 'cabeca', p(0, 1006, 372)); m.osso('cauda2', 'cauda1', p(0, 1007, 432))
# ---- pedra lapidada: em cada altura, frente, costas, linha da moldura e meia largura
YS = [98, 104, 113, 123, 136, 150, 168, 188, 208, 228, 245, 264, 284, 303, 321, 338, 354, 368, 378, 384]
T_ = dict(f=([98, 110, 130, 150, 175, 205, 230, 260, 290, 320, 350, 376, 384], [1021, 1012, 990, 972, 957, 947, 943, 945, 952, 967, 984, 1000, 1010]), b=([98, 115, 133, 180, 232, 280, 323, 350, 376, 384], [1025, 1046, 1062, 1085, 1110, 1096, 1083, 1053, 1022, 1012]), w=([98, 104, 123, 150, 228, 245, 321, 376, 384], [0, 18, 57, 99, 147, 144, 104, 16, 0]), c=([98, 162, 232, 321, 384], [1023, 1047, 1064, 1035, 1011]))
v_ = lambda k, Y: float(I(Y, *T_[k]))
def pt(g, Y): f, b, w, c = (v_(k, Y) for k in 'fbwc'); s, q = np.sin(g), np.cos(g); return (w * max(0, s) ** .8 if 0 < g < 3.14 else 0, c - ((c - f) if q > 0 else (b - c)) * np.sign(q) * abs(q) ** .92, Y)
cl = np.array([pt(g, Y) for Y in np.linspace(99, 383, 170) for g in np.linspace(0, np.pi, 150)])
def pele_(a, Y, h=0., tras=False):
    q = cl[(cl[:, 1] > np.interp(cl[:, 2], *T_['c'])) == tras]; d = np.hypot(q[:, 0] - abs(a), q[:, 2] - Y); i = np.argsort(d)[:4]; w = 1 / (d[i] + .05); return p(a, (q[i, 1] * w).sum() / w.sum() + (h if tras else -h), Y)
def pele(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(CRE, t.n[..., 1] < -.45); q = Y > I(a, [0, 60, 101, 150], [331, 292, 305, 321]); t.cor(AZ, q); t.cor(AZE, q & (t.n[..., 1] < -.62) | q & (a < 1.2)); return t.img
molde(m, 'cabeca', [[p(*pt(g, Y)) for g in np.linspace(0, np.pi, 17)] for Y in YS], pele, 3.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# ---- faixa marinho da testa: passa por cima e desce atras
E1 = [(-54, 185), (-27, 161), (4, 135), (33, 113)]; E2 = [(-54, 185), (-9, 171), (24, 147), (56, 124)]; L = [(e1, e2, False) for e1, e2 in zip(E1, E2)] + [(e1, e2, True) for e1, e2 in zip(E1[::-1], E2[::-1])]
L = [tuple(np.array(L[i][k]) * (1 - f) + np.array(L[i + 1][k]) * f for k in (0, 1)) + (L[i][2] if f < .5 else L[i + 1][2],) for i in range(len(L) - 1) for f in (0, .33, .67)] + L[-1:]
def fora_(q, h): q = V(*q); return q + uni(q - V(*p(0, 1034, 220))) * h * K
chapa(m, 'cabeca', [[fora_(pele_(*(np.array(a) * (1 - c) + np.array(b) * c), 0., tr), 2.6) for c in (0, .25, .5, .75, 1)] for a, b, tr in L], 6 * K, mari, (0, .9, .1), False, 1.6)
# ---- focinho lapidado, nariz e boca de traco
FO = [(0, 224), (20, 226), (36, 233), (44, 246), (45, 260), (37, 273), (20, 281), (0, 284)]
def anel_(k, X, c=254): return [p(a * k, X + .22 * max(0, (c + (Y - c) * k) - 246), c + (Y - c) * k) for a, Y in FO]
def foc(t): Y, a = R.Y(t.y), abs(t.x) / K; t.cor(CR); t.cor(AZ, Y > 272 - .10 * a); t.cor(TINTA, (t.n[..., 2] > .2) & risco(a, Y, [(0, 253.4, 1.3), (5, 257.6, 1.3), (10, 258, 1.3), (17, 254.4, 1.)])); return t.img
molde(m, 'cabeca', [anel_(1.0, 966), anel_(1.0, 948), anel_(.95, 937), anel_(.80, 930), anel_(.5, 927.4), anel_(.02, 927)], foc, 4.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
elip(m, 'cabeca', p(0, 929, 234), (18 * K, 9.6 * K, 9 * K), lambda t: (t.cor(MA), t.cor(c1('5a6c96'), (t.n[..., 1] > .55) & (t.n[..., 2] > .1)), t.img)[-1], False, 12)
# ---- orelhas redondas
disco(P, 'orelha', (90, 1038, 126), (.12, .05, 1), (39, 39), creme, azul, 17); elip(m, 'orelha', p(88, 1053, 127), (27 * K, 27 * K, 6 * K), creme, True, 14)
# ---- moldura dourada: so a metade de baixo
MO = [(148, 1065, 230), (146, 1062, 246), (105, 1036, 321), (12, 1012, 380)]; M.fio('cabeca', [tuple(np.array(a) * (1 - f) + np.array(b) * f) for a, b in zip(MO, MO[1:]) for f in ((0, .5) if b is not MO[-1] else (0, .33, .66, 1))], 6.4, ouro, True, 6)
# ---- patinhas soltas de punho turquesa
def pun(t): Y = R.Y(t.y); t.cor(CR); t.cor(TQ, Y < 293 - 5 * np.cos(t.x / K / 16)); return t.img
elip(m, 'pata', p(145, 1042, 288), (32 * K, 25 * K, 27 * K), pun, True, 14)
for d in (-14, 14): elip(m, 'pata', p(145 + d, 1040, 305), (15.5 * K, 13.5 * K, 21 * K), creme, True, 10)
# ---- no vermelho trancado, cordao e pincel
def noz(o, c, n, r):
    """No em bola: miolo e gomos em volta, dos dois lados."""
    c, n = V(*p(*c)), uni(V(*n)); u = uni(np.cross(n, V(0, 1, .01))); v = np.cross(u, n); elip(m, o, tuple(c), (r * .82 * K,) * 3, verm, False, 9)
    for g in np.radians((0, 60, 120, 180, 240, 300)): elip(m, o, tuple(c + (u * np.cos(g) + v * np.sin(g)) * r * .60 * K), (r * .44 * K,) * 3, verm, False, 8)
    for s in (-1, 1): elip(m, o, tuple(c + n * s * r * .62 * K), (r * .42 * K,) * 3, verm, False, 8)
noz('cauda1', (0, 1001, 378), (0, .1, 1), 28)
m.tubo('cauda1', [(*p(0, X, Y), q * K, q * K) for Y, X, q in ((392, 1006, 8), (410, 1007, 8), (424, 1007, 8.6))], verm, 9, livre=True); m.tubo('cauda2', [(*p(0, 1007, Y), q * K, q * K) for Y, q in ((421, 9), (424, 13.6), (431, 14.6), (437, 12), (439, 8))], verm, 11, livre=True)
def pin(t): t.cor(CR); t.cor(CRE, (t.x < 0) & (t.n[..., 1] < -.35)); q = t.x > 0; t.cor(TQ, q); t.cor(TQE, q & ((t.n[..., 1] < -.35) | (t.n[..., 0] > .86))); return t.img
sem_espelho(m, 'cauda2', 'cauda1', [(*p(0, 1007, Y), a * K, b * K) for Y, a, b in SV([(434, 9, 8), (446, 20, 17), (460, 30, 26), (476, 32.5, 28), (492, 28, 24), (508, 19, 17), (524, 8, 7), (537, 0, 0)], 1)], pin, 1.8, n=12)
# ---- movimento: boia, e da uma cabecada
anima_voa(m, .09, bate=0., ritmo=2, golpe='mergulho', queda='costas', mexe={'orelha': (3, 0, 4), 'pata': (10, 0, 10), 'cauda1': (5, 0, 5), 'cauda2': (7, 0, 7)})
rv.separa_forro(m); rv.margem(m); EA, EY = 55, 214; f = pele_; NO = uni(np.cross(V(*f(EA + 7, EY)) - V(*f(EA - 7, EY)), V(*f(EA, EY - 7)) - V(*f(EA, EY + 7)))); NO = uni(NO * V(.8, .5, 1.1)); OC = V(*f(EA, EY)) + NO * 1.4 * K; print('olho', OC, NO); A, B, GIRO = 11.4 * K, 15.4 * K, 0
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '1c8488', _CR[0], '1a1c2c', (-.018, .0012, .0024, .0034, .0040), oval=True)
MED = rv.medidas('borealvinho', OC, NO, KO, iris=[[90, 200, 200], [28, 132, 136], [14, 78, 84]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 0, .0036, oval=True)
CARAS = rv.caras(dict(abre=2., bravo=0, pupila=.75, boca=0, sorriso=0), feliz=dict(arco=.9), bravo=dict(bravo=1.2), assustado=dict(pupila=.4), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0; c['sorriso'] = 0      # boca so de traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
