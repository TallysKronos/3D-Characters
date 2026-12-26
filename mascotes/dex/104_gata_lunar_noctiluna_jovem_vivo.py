"""104 Gata lunar jovem, refeita do zero pela ficha: gata esguia de pescoco longo, orelha enorme de borda prateada, lua na testa, luas de prata, losango creme no peito, membrana de varetas no flanco e cauda em gancho de lua; boca so em traco.
Medidas lidas na ficha com regua (potro.py e canino_vivo.py). Do 104 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from noctiluna import *
from cenas import *
from vivo import *
from canino_vivo import *
NG, NGE, PR, PRE, BR, BRE, MG, MGE, OU, OUE, TINTA = map(c1, ('43354a', '2a1f30', 'd9d3de', 'aba2b6', 'fbeedd', 'dcc6b4', 'b0305e', '7a1e44', 'f6c05a', 'c98a34', '120a16')); negro, prata, branco, mag, ouro = duas(NG, NGE), duas(PR, PRE), duas(BR, BRE), duas(MG, MGE), duas(OU, OUE)
R = ReguaD(.00145, 800, 768); p = lambda x, X, Y: tuple(R.p(x, X, Y)); m = Mascote('NoctilunaJovem', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 690, 420), p(0, 815, 405), p(0, 1040, 330), p(.055, 960, 440), p(.062, 963, 560), p(.070, 998, 732), p(.060, 685, 440), p(.075, 594, 580), p(.080, 554, 728)); m.osso('orelha', 'cabeca', p(.062, 1072, 205), True); m.osso('asa', 'tronco', p(.100, 900, 405), True)
corpo(m, R, [(640, 430, 640, 430, 0), (655, 395, 665, 480, .045), (695, 372, 705, 500, .072), (750, 352, 755, 496, .068), (810, 349, 815, 490, .060), (870, 358, 875, 503, .064), (925, 368, 940, 528, .076), (975, 352, 1000, 538, .080), (1005, 330, 1055, 500, .068), (1015, 305, 1080, 430, .055), (1022, 280, 1088, 370, .047), (1030, 250, 1095, 320, .046)], (3, 5), (8.5, 10.5), negro)
# ---- cabeca de gato: focinho curto e queixo fino
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / R.k; f = (t.n[..., 2] > .05) & (X > 1100); t.cor(NG); t.cor(NGE, (t.n[..., 1] < -.55) & (Y > 280)); d = lambda c, r: a ** 2 + (Y - c) ** 2 < r * r; t.cor(BR, f & d(203, 20) & ~d(193, 21) & (Y > 196))
    t.cor(BR, f & (a < np.interp(Y, [264, 265, 274], [0, 8, 0]))); k = np.clip(a / 24, 0, 1); t.cor(BR, f & (a < 24) & (abs(Y - (279 + 6.5 * np.sin(k * np.pi) ** .8 - 2 * k)) < 1.5))
    for x0, y0, x1, y1 in ((40, 268, 68, 262), (40, 280, 62, 282)): k = np.clip((a - x0) / (x1 - x0), 0, 1); t.cor(BR, (X > 1080) & (a > x0) & (a < x1) & (abs(Y - (y0 + (y1 - y0) * k)) < 2.9 * np.sin(np.clip(k, .06, .94) * np.pi)))
    return t.img
cabeca(m, R, [(1026, 238, 1026, 238, 0), (1040, 200, 1042, 275, .066), (1070, 184, 1068, 290, .100), (1098, 181, 1095, 297, .110), (1122, 189, 1120, 301, .101), (1142, 203, 1138, 303, .080), (1156, 222, 1150, 302, .058), (1165, 243, 1158, 300, .040), (1173, 258, 1165, 296, .026), (1177, 266, 1170, 286, .015), (1177, 275, 1177, 275, 0)], cara, 3.4)
orelha(m, R, (.066, 1076, 208), (.130, 1050, 72), .062, PR, PRE, NG, (.25, 0, 1), mi=.74); mecha(m, 'cabeca', R, [(.082, 1090, 236, 14), (.108, 1082, 233, 11), (.136, 1072, 227, 0)], negro, .5)
# ---- pernas
perna(m, R, ('braco', 'antebraco', 'mao'), [(.030, 955, 400, .020, .040), (.052, 960, 440, .036, .056), (.060, 962, 490, .036, .048), (.062, 960, 540, .030, .038), (.062, 966, 590, .027, .032), (.064, 975, 640, .024, .028), (.067, 985, 690, .022, .025), (.070, 995, 728, .024, .026), (.070, 1002, 750, .026, .028)], (560, 730), negro)
perna(m, R, ('coxa', 'canela', 'pe'), [(.030, 705, 400, .020, .050), (.056, 690, 440, .046, .076), (.066, 665, 490, .046, .066), (.072, 625, 540, .034, .046), (.075, 592, 585, .026, .033), (.077, 575, 635, .023, .027), (.079, 560, 690, .022, .025), (.080, 553, 728, .024, .026), (.080, 550, 750, .026, .028)], (580, 726), negro)
unha = lambda t: t.cor(BR).img
pata(m, R, 'mao', .071, 974, 1062, 720, .050, negro, unha); pata(m, R, 'pe', .081, 516, 596, 720, .048, negro, unha)
for o, a, b in (('antebraco', p(.067, 986, 692), p(.069, 992, 712)), ('canela', p(.079, 562, 686), p(.080, 557, 708))): braceleta(m, o, a, b, .033, .035, .010, prata, True, 10)
# ---- luas de prata
crescente(m, 'tronco', p(0, 1092 - 70, 375 - 62), .137, .024, prata, (1, 0, 0), (0, -.66, .75), 236, n=17, achata=.7); crescente(m, 'braco', p(.078, 955, 352), .056, .017, prata, (0, .25, 1), (.75, -.65, 0), 200, True, n=11, achata=.7); crescente(m, 'antebraco', p(.0625, 968, 600), .037, .017, prata, (1, 0, 0), (0, -.35, .94), 270, True, n=13)
# ---- losango do peito e nos de corda
def corda(m, o, q, r, nn, par=False): q = V(*q); bola(m, o, q, r, mag, par, 9); no_flor(m, o, q + uni(V(*nn)) * r * .55, r * .52, r * .42, mag, nn, par, 5)
L_ = [[(0, 1096, 380), (.010, 1095, 383), (.018, 1093, 388)], [(0, 1098, 410), (.030, 1090, 410), (.052, 1072, 411)], [(0, 1100, 438), (.050, 1084, 438), (.088, 1042, 438)], [(0, 1088, 490), (.044, 1074, 488), (.076, 1040, 482)], [(0, 1052, 541), (.008, 1051, 539), (.016, 1048, 535)]]
chapa(m, 'tronco', [inteira(R, l) for l in L_], .010, duas(BR, BRE, -.62), (0, -.1, 1), False, 1.6); lado = [R.p(*l[-1]) for l in L_]; e_ = lado[2] + V(.004, 0, .006); friso(m, 'tronco', [lado[0] + V(0, 0, .004), lado[1] + V(.002, 0, .005), e_, lado[3] + V(.002, 0, .005), lado[4] + V(0, 0, .004)], .0085, ouro, True, 6); bola(m, 'tronco', e_, .015, ouro, True, 8)
corda(m, 'tronco', p(0, 1100, 378), .025, (0, -.1, 1)); corda(m, 'tronco', p(0, 1056, 543), .023, (0, -.4, 1))
# ---- membrana do flanco
G = pontos(R, [[(.112, 972, 395), (.126, 915, 420), (.130, 850, 431), (.126, 785, 422), (.114, 722, 400)], [(.134, 935, 443), (.142, 890, 452), (.147, 835, 466), (.152, 775, 474), (.160, 690, 490)], [(.150, 893, 490), (.153, 850, 485), (.162, 790, 497), (.178, 715, 533), (.200, 645, 582)]])
def memb(t): s = np.sin(np.pi * np.clip(t.c, 0, 1)); t.cor(MG); t.cor(BR, (t.r > .82 - .36 * s) & (t.r < .985 - .10 * s)); return t.img
chapa(m, 'asa', G, .009, memb, (1, .2, 0), True, 2.); f_ = V(.004, .002, 0)
for q in (G[0], [G[0][4], G[1][4], G[2][4]], [G[0][0], G[1][0], G[2][0]]): friso(m, 'asa', [x + f_ for x in q], .0090, ouro, True, 6)
[bola(m, 'asa', q, .0165, ouro, True, 8) for q in (G[2][0], G[2][4])]; aro(m, 'asa', G[0][4] + V(.004, .004, 0), .021, .021, .0075, ouro, 10, (1, .2, 0), True); corda(m, 'asa', G[0][0], .025, (1, .2, .3), True)
friso(m, 'tronco', [G[0][0], R.p(.104, 1008, 412), e_], .0085, ouro, True, 6)
# ---- cauda em gancho de lua
C = [(*R.p(0, X, Y), r * R.k) for X, Y, r in ((668, 425, 21), (590, 433, 18), (512, 410, 17), (465, 352, 16), (460, 290, 16), (485, 235, 17), (530, 200, 19), (580, 165, 23), (604, 120, 26), (590, 76, 21), (548, 50, 13), (500, 49, 7), (452, 70, 0))]; Q = np.array(suave(C, 2)); Q[:, 3] = np.maximum(Q[:, 3], 0); T = uni(np.gradient(Q[:, :3], axis=0))
for i, (a, b) in enumerate(((0, 6), (6, 12), (12, 24))): m.osso(f'cauda{i + 1}', 'quadril' if i == 0 else f'cauda{i}', Q[a][:3]); m.tubo(f'cauda{i + 1}', [(*q[:3], q[3], q[3]) for q in Q[a:b + 1]], negro, 10, livre=True, tampa=False, tang=T[a:b + 1], corte=[np.cross(t, V(1, 0, 0)) for t in T[a:b + 1]])
m.osso('fita1', 'cauda3', p(0, 538, 200)); [m.tubo('fita1', [(*(R.p(0, X, Y) + V(0, h * r, 0)), r * k, r * k) for h, k in ((-.6, .2), (-.42, .85), (0, 1), (.42, .85), (.6, .2))], mag, 10, (0, 0, 1), livre=True) for X, Y, r in ((533, 188, .040), (538, 207, .038), (543, 224, .026))]
for s, X, c in ((1, 527, BR), (-1, 570, NG)): m.tubo('fita1', [(*p(.006 * s, 543, 232), .004, .004), (*p(.010 * s, 543 + (X - 548) * .9, 285), .012, .026), (*p(.014 * s, X, 352), 0, 0)], lambda t, c=c: t.cor(c).img, 4, (0, 0, 1), livre=True, tampa=False, dens=1.4)
src = open(AQUI + '/104_gata_lunar_noctiluna_jovem.py', encoding='utf8').read(); exec(compile(src[src.index('rabo = lambda a, b=None'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 20, .036, .021; OC, NO = rv.pousa(m, cara, .056, R.p(0, 0, 241)[1], .012)
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '4cb45c', '43354a', '120a16', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('noctilunaJovem', OC, NO, KO, iris=[[140, 226, 136], [84, 182, 100], [32, 110, 62]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 8)
CARAS = rv.caras(dict(abre=1.7, bravo=.35, pupila=.35, boca=0, sorriso=0), animado=dict(abre=2.2, pupila=.5), bravo=dict(abre=1.4, bravo=1., pupila=.28), assustado=dict(abre=2.4, pupila=.24), triste=dict(pupila=.6), dormindo=dict(arco=.35), desconfiado=dict(olharX=0))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
