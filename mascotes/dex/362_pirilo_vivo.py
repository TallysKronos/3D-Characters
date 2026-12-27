"""362 Pirilo, bebe Vento (linha Saciventim): pipa-gorro vermelha de quatro pontas com faixa creme na frente, rosto escuro redondo embaixo da aba, olho verde bravo, sorriso de duas presas, espiral vermelha na bochecha, rabiola vermelha amarrada na ponta e rabo de vento creme em S.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=721)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from corpos import *
from vivo import *
from voo import anima_voa, molde, poli
from maka import Molde, risco
import rosto_vivo as rv
SV = lambda L, n=2: suave(np.array(L, float), n)
_VM, _CR, _PR = ('d04944', '97302c'), ('fce8d3', 'd5bfb1'), ('493732', '33241f')
verm, creme, preto = (dupla(*c) for c in (_VM, _CR, _PR)); VM, VME, CR, CRE, PR, PRE, TINTA, GOELA, LING, FOR = map(c1, (*_VM, *_CR, *_PR, '1c1012', '6a1418', 'e0605a', '6e1c1c'))
R = Regua(.0021, 1000, 552); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); I = np.interp; m = Mascote('Pirilo', (1024, 1024), 15000, min_tri=300); M = Molde(m, R)
m.osso('corpo', None, p(0, 982, 392)); m.osso('cabeca', 'corpo', p(0, 990, 340)); m.osso('queixo', 'cabeca', p(0, 962, 256)); m.osso('fita1', 'cabeca', p(4, 1094, 114)); m.osso('fita2', 'fita1', p(62, 1123, 106)); m.osso('cauda1', 'corpo', p(-22, 974, 440)); m.osso('cauda2', 'cauda1', p(38, 1003, 484))
# ---- gorro: piramide de quatro quinas, da ponta a aba
AB = np.array([(0, 922, 257), (14, 923, 258.4), (28, 926, 262), (50, 936, 269), (75, 953, 278.6), (98, 976, 289.5), (118, 1000, 300), (125, 1009, 305), (119, 1019, 310.6), (96, 1034, 321), (70, 1049, 331), (46, 1061, 338), (24, 1070, 342.6), (0, 1072, 343.4)], float); PO = np.array((0, 1092, 112.)); n_ = len(AB)
def gor(t):
    a = abs(t.x) / K; X, Y = R.X(t.z), R.Y(t.y); r = np.clip((Y - 112) / 150, .001, 2); t.cor(VM); fr = t.u_ < 6.5 / 13; t.cor(VME, (t.u_ > 7.2 / 13)); q = t.u_ < 2 / 13; t.cor(CR, q); t.cor(VME, abs(t.u_ - 2.03 / 13) < .004); return t.img
def aneis(o, G, f, dens, solido=False):
    """Aneis fechados (meia volta da frente ate as costas, espelhada); f recebe t.u_ = 0 na frente e 1 nas costas, por coluna."""
    n = len(G[0]) - 1
    def g(t): t.u_ = 1 - abs(t.u * 2 - 1) if True else t.u; return f(t)
    molde(m, o, G, g, dens)
    if solido: m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
G = [[p(*(PO + (q - PO) * max(r, .012) + np.array((0, -2.5 if i < 7 else 3, 0)) * np.sin(np.pi * r))) for i, q in enumerate(AB)] for r in (0, .06, .2, .4, .6, .8, .93, 1)]
def cor_g(t):      # a faixa creme e uma cunha que nasce na ponta: |a| < 28 na aba
    a, Y = abs(t.x) / K, R.Y(t.y); f = t.n[..., 2] > 0; r = np.clip((Y - 112) / 149, .02, 2); t.cor(VM); t.cor(VME, ~f); c = f & (a < 27.5 * r); t.cor(CR, c); t.cor(VME, f & (abs(a - 27.5 * r) < 1.1)); t.cor(FOR, ~f & (abs(a - 23 * (Y - 112) / 230) < 1.1)); return t.img
molde(m, 'cabeca', G, cor_g, 2.4)
CE = np.array((0, 996, 302.)); DE = AB * 1.; DE = CE + (AB - CE) * .90 + (0, 0, 1); molde(m, 'cabeca', [[p(*q) for q in AB], [p(*(q + (0, 0, 3.4))) for q in CE + (AB - CE) * .985], [p(*q) for q in DE]], lambda t: t.cor(FOR).img, 1.)
# ---- cara: a frente estufa em bola, os lados descem em pano ate o bico do queixo
QX = np.array((0, 977, 396.)); BA = CE + (AB - CE) * .955 + (0, 0, 1.5); BA[:, 1] += 9 * np.clip(1 - BA[:, 0] / 90, 0, 1) * (BA[:, 1] < 1000)
def baixo(c, r):
    q = np.array([I(c, range(n_), BA[:, k]) for k in range(3)]); d = QX - q; e = q + d * r; f = np.clip(1 - (q[0] / 112) ** 2, 0, 1) * (c < 7); s = np.sin(np.pi * r ** 1.25); return e + np.array((16 * f * s * (q[0] / 80), -31 * f * s, 0)) + np.array((0, 5 * s * (c > 7), 0))
CO = [0, .5, 1, 1.6, 2.3, 3, 3.7, 4.4, 5, 5.6, 6.3, 7, 8, 9.5, 11, 13]; RS = [0, .06, .13, .21, .3, .39, .48, .57, .66, .75, .84, .92, .97, 1]
dn = np.array([[baixo(c, r) for c in np.linspace(0, 6.6, 90)] for r in np.linspace(0, 1, 160)]).reshape(-1, 3)
def frente(a, Y, f=0.): d = np.hypot(dn[:, 0] - abs(a), dn[:, 2] - Y); i = np.argsort(d)[:4]; w = 1 / (d[i] + .05); return p(a, (dn[i, 1] * w).sum() / w.sum() - f, Y)
sorri = lambda a: 341.5 + 6 * np.clip(1 - (a / 30) ** 2, 0, 1); funda = lambda a: 341.5 + 33 * np.clip(1 - (a / 29.5) ** 2, 0, 1) ** .62
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; ro = (X < 1006 - (Y - 303) * .36) & (a < I(Y, [262, 300, 330, 350], [80, 85, 84, 90])); t.cor(VM); t.cor(VME, X > 1006 - (Y - 303) * .36); t.cor(PR, ro); t.cor(PRE, ro & ((Y < I(a, [0, 80], [267, 292])) | (t.n[..., 1] < -.80)))
    dx, dy = a - 61, Y - 339; q = np.hypot(dx, dy); g = np.degrees(np.arctan2(dy, dx)) / 360; t.cor(VM, ro & (q < 19)); t.cor(PR, ro & (q < 19) & (q > 2.5) & (((q / 9.6 - g) % 1) < .30) & (q < 16.5))
    u = (X < 990) & (Y > sorri(a)) & (Y < funda(a)) & (a < 29); t.cor(GOELA, u); t.cor(LING, u & (np.hypot(a / 19, (Y - 376) / 15) < 1)); t.cor(TINTA, (X < 990) & risco(a, Y, [(0, 347.5, 1.1), (15, 346, 1.2), (24, 343.4, 1.2), (31, 339.4, .4)])); return t.img
molde(m, 'cabeca', [[p(*baixo(c, r)) for c in CO] for r in RS], cara, 3.6); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
def tampa_(t): t.cor(PR); return t.img
chapa(m, 'queixo', [[frente(s * w, min(Y0 + (Y1 - Y0) * 1., 379), -1.8 if abs(s) == 1 or i in (0, 6) else 1.) for s in (-1, -.8, -.5, -.25, 0, .25, .5, .8, 1)] for i, (w, Y0, Y1) in enumerate(((30, 0, 346.6), (29.6, 0, 350), (28, 0, 356), (24.6, 0, 362), (20, 0, 368), (14, 0, 373), (6, 0, 377)))], 1.4 * K, tampa_, (0, 0, 1), False, 1.6)
for a, Y0, Y1, r in ((20.5, 343.6, 354.4, 3.6),): q = V(*frente(a, Y0, -1)); m.tubo('cabeca', [(*q, r * K, r * K), (*(V(*frente(a - .6, (Y0 + Y1) / 2, 1.2))), r * .66 * K, r * .6 * K), (*V(*frente(a - 1.2, Y1, 1.4)), 0, 0)], dupla('fff6e6', 'e0cdb4'), 7, par=True, tampa=False)
# ---- amarra e rabiola vermelha, rabo de vento creme: os dois num plano a 45 graus, como na ficha
M.no('fita1', (2, 1094, 116), (.45, .75, -.45), 8.4, dupla('a83430', '7a2220'), False, 3); KD = .5; NF = uni(V(KD, 0, 1))
def fit(c, e):
    def f(t): t.cor(c); t.cor(e, t.n[..., 1] < -.42); return t.img
    return f
def tira(ossos, juntas, Q, X0, f, esp):
    """Fita inteira que dobra sem emenda nos ossos; juntas = onde (0..1) cada osso novo assume."""
    P = np.array([p(s, X0 + KD * s, Y) for s, Y, _ in Q]); T = uni(np.gradient(P, axis=0)); w = Q[:, 2:] * K; l = uni(np.cross(T, NF)); G = np.stack([P + l * w * c + NF * esp * K * (.5 - .32 * abs(c)) for c in (-1, -.5, 0, .5, 1)], 1); al = almofada(G, esp * K, tuple(NF)); i_ = np.clip(np.arange(len(al)) - 1, 0, len(Q) - 1); al = al - NF * (((al - P[i_][:, None]) @ NF) * (1 - np.clip(Q[i_, 2] / 8, .06, 1))[:, None])[..., None]; c = np.r_[0, np.linspace(0, 1, len(Q)), 1]; W = np.stack([np.ones(len(c))] + [degrau(c, q - .1, q + .1) for q in juntas] + [np.zeros(len(c))], 1); W = W[:, :-1] - W[:, 1:]; couro(m, ossos, al, np.repeat(W[:, None], al.shape[1], 1), f, 2., tuple(P.mean(0))); m.pecas[-1]['par'] = False; m.pecas[-1]['livre'] = True
RT = SV([(3, 120, 6), (13, 106, 9), (28, 102, 8.4), (46, 107, 8.6), (62, 106, 12), (74, 91, 12.4), (85, 66, 12.4), (98, 42, 11), (117, 32, 7.6), (142, 50, .5)], 3); tira(('fita1', 'fita2'), (.45,), RT, 1092, fit(VM, VME), 9)
RB = SV([(-5, 388, 15), (-22, 410, 15), (-28, 427, 14.4), (-19, 444, 13), (6, 454, 11), (32, 462, 10.6), (45, 477, 10.4), (34, 492, 10.4), (8, 501, 10.6), (-16, 513, 10), (-20, 529, 8.6), (-6, 542, 5.4), (17, 540, .5)], 3); tira(('corpo', 'cauda1', 'cauda2'), (.26, .56), RB, 984, fit(CR, CRE), 10)
# ---- movimento: paira, rodopia de susto no proprio vento
anima_voa(m, .10, bate=0., ritmo=2, golpe='giro', queda='costas', mexe={'fita1': (4, 0, 5), 'fita2': (5, 0, 7), 'cauda1': (4, 0, 5), 'cauda2': (6, 0, 7)})
rv.fecha_boca(m); rv.separa_forro(m); rv.margem(m); EA, EY = 38, 309; f = frente; NO = uni(np.cross(V(*f(EA + 8, EY)) - V(*f(EA - 8, EY)), V(*f(EA, EY - 8)) - V(*f(EA, EY + 8)))); NO = uni(NO * V(.85, .4, 1.1)); OC = V(*f(EA, EY)) + NO * 2.4 * K; print('olho', OC, NO); A, B, GIRO = 21 * K, 21 * K, 20
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'b4ecb0', _PR[0], '1c1012', (-.018, .0012, .0024, .0034, .0040), oval=True)
MED = rv.medidas('pirilo', OC, NO, KO, iris=[[206, 246, 200], [168, 230, 168], [104, 176, 122]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 12, .0036, oval=True)
yb = float(R.p(0, 0, 347)[1]); MED['boca'] = dict(y=round(yb, 4), z=round(float(frente(0, 347)[2]), 4), l=round(28 * K, 4), fim=round(float(frente(0, 347, -10)[2]), 4), k=.06, teto=round(yb, 4), pintada=0)
CARAS = rv.caras(dict(abre=1.9, bravo=1.05, pupila=.6, boca=1., sorriso=0), feliz=dict(boca=1., arco=.9, bravo=0, sorriso=0), animado=dict(boca=1., bravo=.5, sorriso=0), bravo=dict(bravo=1.4, boca=.7, sorriso=0), assustado=dict(abre=1.8, bravo=0, pupila=.3, boca=.9), piscadinha=dict(boca=1., sorriso=0), triste=dict(boca=0), dormindo=dict(boca=0, arco=.4), desconfiado=dict(boca=0, abre=.7), ferido=dict(boca=.6))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
