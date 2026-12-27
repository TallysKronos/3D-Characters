"""222 Viuva-negra / Seraf Seda, bebe Sombra: aranhinha-pipa que flutua, cabeca redonda com faixa creme em V e queixo creme, olhos vermelhos e seis olhinhos, corpo em gota com ampulheta, V de bambu amarrado, oito patas em foice com corda e rabiola de tranca com losango. Boca so em traco, sem cavidade.
Medidas lidas na ficha com regua (perfil para a esquerda; frente com centro em X=773)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from cavaleiro_vivo import *
from chas_vivo import cranio
from corpos import *
from cenas import marcha4
from vivo import elip, suave
from voo import anima_voa, molde, poli
_NG, _CR, _VM, _OU = ('3a2835', '251a22'), ('faf0e1', 'd6c4b2'), ('d82648', '96182f'), ('f0b255', 'b87f3c')
negro, creme, verm, ouro = (dupla(*c) for c in (_NG, _CR, _VM, _OU)); NG, NGE, CR, CRE, VM, VME, OU, OUE, TINTA = map(c1, (*_NG, *_CR, *_VM, *_OU, '120a10'))
R = Regua(.0016, 1047, 407); K = R.k; p = lambda a, X, Y: tuple(R.p(a * K, X, Y)); m = Mascote('Seraf Seda bebe', (1024, 1024), 15000, min_tri=300)
m.osso('tronco', None, p(0, 1047, 240)); m.osso('cabeca', 'tronco', p(0, 1047, 200))
PT = [[(60, 1056, 203), (69, 1068, 188), (95, 1104, 162), (129, 1140, 176), (141, 1154, 203), (72, 1072, 201), (101, 1106, 183)], [(64, 1056, 233), (79, 1072, 221), (109, 1108, 206), (142, 1138, 223), (150, 1146, 254), (82, 1072, 237), (111, 1108, 229)], [(62, 1058, 266), (77, 1070, 260), (109, 1108, 253), (136, 1134, 281), (137, 1132, 311), (77, 1070, 275), (105, 1106, 275)], [(44, 1050, 291), (60, 1062, 285), (89, 1098, 299), (105, 1112, 328), (99, 1104, 356), (54, 1058, 297), (77, 1088, 317)]]
for i, L in enumerate(PT): m.osso(f'pata{i + 1}', 'tronco', p(*L[0]), True)
m.osso('cauda1', 'tronco', p(0, 1027, 324)); m.osso('cauda2', 'cauda1', p(0, 1027, 360))
def fila(m, o, c, eixo, r, n=3, passo=.8, par=True, cor=None):      # no de corda: gomos lado a lado no eixo da vareta
    c, e = V(*c), uni(V(*eixo)); f = V(0, 0, 1) if abs(e[2]) < .8 else V(0, 1, 0)
    for i in range(n): b = c + e * r * passo * (i - (n - 1) / 2); m.tubo(o, [(*(b + e * r * s), r * w, r * w) for s, w in ((-.46, .66), (-.2, 1), (.2, 1), (.46, .66))], cor or verm, 9, tuple(f), par, livre=not par, tang=[tuple(e)] * 4, dens=.8)
def trancinha(m, o, P, r, n):      # corda trancada: gomos alternados
    P = np.array([V(*q) for q in P]); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; at = lambda s: V(*[np.interp(s, L, P[:, i]) for i in range(3)])
    for i in range(n):
        a, b = at(L[-1] * max(0, i - .2) / n), at(L[-1] * (i + 1.1) / n); d = uni(b - a); l = uni(np.cross(d, V(0, .2, 1))) * r * .34 * (1 if i % 2 else -1); m.tubo(o, [(*(a - l), r * .5, r * .5), (*((a + b) / 2 + l), r, r), (*(b - l), r * .5, r * .5)], verm, 7, (0, .1, 1), tampa=False, livre=True)
def rosto(t, a, Y, F):      # faixa em V, tracinho da boca; a e Y na regua do bebe
    t.cor(NG); t.cor(NGE, (t.n[..., 1] < -.66)); lo, hi = np.interp(a, [0, 15, 30, 47, 70], [163, 141.5, 127, 117, 113]), np.interp(a, [0, 15, 30, 38.5, 38.6, 70], [139.5, 123.5, 114.5, 111.5, 101, 101]); t.cor(CR, (Y < lo) & (Y > hi)); t.cor(CRE, (Y < lo) & (Y > hi) & ~F & (t.n[..., 2] < -.3))
    t.cor(TINTA, F & (a < 8.4) & (abs(Y - (183 + 3 * np.sin(np.pi * np.clip(a / 8.4, 0, 1)))) < 1.1))
# ---- corpo em gota
CO = suave(np.array([(190, 1050, 1044, 0), (196, 1072, 1024, 32), (206, 1083, 1015, 54), (220, 1089, 1009, 64.5), (238, 1092, 1006, 67), (258, 1090, 1005.5, 62), (280, 1079, 1009, 47), (300, 1062, 1014, 30), (316, 1044, 1019, 15), (325, 1031, 1027, 0)], float), 2)
def corpo_(t):
    Y, a, X = R.Y(t.y), abs(t.x) / K, R.X(t.z); t.cor(NG); t.cor(NGE, (t.n[..., 1] < -.35) | (X > 1062)); f = X < 1047; t.cor(CR, f & poli(a, Y, [(20, 200), (46, 200), (64, 222), (70, 236), (60, 242), (48, 222), (24, 209)])); h = abs(Y - 248.5); t.cor(VM, f & (h < 22) & (a < 5 + .66 * h)); return t.img
G = []
for Y, b, f, l in CO: c, d = (b + f) / 2, (f - b) / 2; G.append([R.p(max(0, l) * K * np.sin(g) ** .92 if 0 < g < 3.14 else 0, c + d * np.cos(g), Y) for g in np.linspace(0, np.pi, 17)])
molde(m, 'tronco', G, corpo_, 3.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# ---- V de bambu, no e rabiola
def pele(a, Y, s=3.): b, f, l = (np.interp(Y, CO[:, 0], CO[:, i]) for i in (1, 2, 3)); c, d = (b + f) / 2, (b - f) / 2; return c - d * np.sqrt(max(0, 1 - min(1, a / max(l, 1)) ** 2)) - s
VB = [(a, pele(a, Y), Y) for a, Y in ((61, 236), (55, 248), (46, 264), (36, 282), (26, 298), (16, 311), (6, 322))]; friso(m, 'tronco', [p(*q) for q in VB], 4.6 * K, ouro, True, 8)
ex = lambda i: np.array(p(*VB[i + 1])) - np.array(p(*VB[i - 1]))
for i in (1, 3): fila(m, 'tronco', p(*VB[i]), ex(i), 6.4 * K, 1, cor=ouro)
fila(m, 'tronco', p(63, 1034, 231), (.3, 1, .2), 9 * K); fila(m, 'tronco', p(6.5, 1016, 323), (1, .85, 0), 8.4 * K, 3, .72); trancinha(m, 'cauda1', [p(0, 1022, 329), p(0, 1027, 346), p(0, 1027, 366)], 6.4 * K, 6)
for s, c in ((-1, negro), (1, creme)):      # losango: metade negra, metade creme
    for z in (1, -1): m.placa('cauda2', [p(0, 1027, 361), p(0, 1027 - 8 * z, 384), p(0, 1027, 407), p(18 * s, 1027, 384)], c, None, (s * .4, 0, z), False, 2., livre=True)
# ---- oito patas em foice, amarradas com corda
def foice(t): t.cor(NG); t.cor(NGE, t.c > .72); t.cor(CR, (t.c < .30) | (t.r > .93)); return t.img
for i, (B0, u0, u1, u2, tip, l0, l1) in enumerate(PT):
    o = f'pata{i + 1}'; q = lambda a, b, f: np.array(a, float) * (1 - f) + np.array(b, float) * f; U = [u0, q(u0, u1, .5), u1, q(u1, u2, .5), u2, q(u2, tip, .55), tip]; W = [l0, q(l0, l1, .5), l1, q(l1, tip, .34), q(l1, tip, .60), q(l1, tip, .84), tip]
    chapa(m, o, [[p(*(q(a, b, f) - np.array([0, 5.5 * (1 - (2 * f - 1) ** 2) * min(1, abs(b[1] - a[1]) / 2 + abs(b[2] - a[2]) / 12), 0]))) for f in (0, .30, .62, 1)] for a, b in zip(U, W)], 5 * K, foice, (.35, .15, 1), True, 2.2)
    e = np.array(p(*q(u0, l0, .5))) - np.array(p(*B0)); c = np.array(p(*q(q(u0, l0, .5), B0, .30))); m.tubo(o, [(*(np.array(p(*B0)) - e * .7), 5 * K, 5 * K), (*(c + e * .2), 5 * K, 5 * K)], ouro if i == 0 else negro, 8, (0, 0, 1), True); fila(m, o, c, e, 10.5 * K, 3, .62)
# ---- cabeca
def cara(t): X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / K; F = X < 1047; rosto(t, a, Y, F); t.cor(CR, F & (a < 44) & (Y > np.interp(a, [0, 12, 26, 36, 44], [192, 191, 186.5, 180.5, 173]))); return t.img
def ovo(c, H, rx, W): return [(c - H * np.cos(g), 0, 0, 0) if False else (c - H * np.cos(g), CX + rx * np.sin(g), CX - rx * np.sin(g), W * np.sin(g)) for g in np.linspace(0, np.pi, 11)]
CX = 1047; cranio(m, R, ovo(149.5, 57.5, 61.5, 66), cara, 3.4)
for a, Y in ((51, 139.5), (54, 153.5), (51, 167.5)): z = 61.5 * np.sqrt(1 - (a / 66) ** 2 - ((Y - 149.5) / 57.5) ** 2); elip(m, 'cabeca', p(a, 1047 - z, Y), (5 * K, 5 * K, 3.6 * K), lambda t: (t.cor(VM), t.cor(VME, t.n[..., 1] < -.4), t.img)[-1], True, 11)
# ---- movimento: gira de lado feito catavento para ganhar impulso
def catavento(Z):
    g = lambda z, dz, s, x=0: {**Z, 'tronco': (x, 0, z), 'pos': (0, 0, dz), 'salto': .07 * s}
    return cena((0, Z), (.22, {**g(-46, -.10, 1.5), 'cabeca': (0, 0, 14)}), (.32, g(50, -.06, 1.7), 'cai'), (.39, g(150, .06, 1.5), 'reto'), (.46, g(250, .22, 1.1, 14), 'reto'), (.53, g(345, .34, .9, 20), 'reto'), (.62, {**g(372, .32, .9, 14), 'cabeca': (0, 0, -12)}, 'bate'), (.80, g(356, .12, 1.2)), (1, {**Z, 'tronco': (Z['tronco'][0], Z['tronco'][1], 360 + Z['tronco'][2])}))
anima_voa(m, .07, mexe={'pata1': (0, 4, 7), 'pata2': (0, 4, 6), 'pata3': (0, 4, 6), 'pata4': (0, 4, 7)}, cenas=dict(ataque=catavento), tempos=dict(ataque=1.2), extra=dict(ataque=lambda f: {f'pata{i}_{l}': (0, 0, s * 16 * np.sin(np.pi * np.clip((f - .2) / .5, 0, 1))) for i in (1, 2, 3, 4) for l, s in (('E', 1), ('D', -1))}, dano=lambda f: {f'pata{i}_{l}': (0, 0, s * 20 * np.sin(np.pi * f)) for i in (1, 2, 3, 4) for l, s in (('E', 1), ('D', -1))}))
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 34, 17.5 * K, 8 * K; OC, NO = rv.pousa(m, cara, 26 * K, R.p(0, 0, 164)[1], .02); NO = uni(NO * V(1, .5, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, 'e02a4c', '3a2835', '120a10', (-.022, .0012, .0022, .0032, .0040))
MED = rv.medidas('seraf_seda_bebe', OC, NO, KO, iris=[[250, 84, 100], [224, 42, 76], [168, 22, 52]], longe=6.); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 22, .0045)
CARAS = rv.caras(dict(abre=1.5, bravo=.25, pupila=.10, boca=0, sorriso=0), bravo=dict(bravo=1.3), assustado=dict(abre=1.7, bravo=0), dormindo=dict(arco=.2))
for c in CARAS.values(): c.update(boca=0, pupila=.10)      # boca so em traco; olho todo vermelho
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
