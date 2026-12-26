"""129 Lupisco, refeito do zero pela ficha: lobinho cinza de faixa creme na testa e bochecha clara em pontas, capa azul de barra creme, saia creme com pipa verde, tenda nas costas, arco de bambu, leques nas patas e cauda trancada com duas flamulas; boca so em traco.
Medidas lidas na ficha com regua (potro.py e canino_vivo.py). Do 129 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from lupunhal import *
from cenas import *
from vivo import *
from canino_vivo import *
from voo import poli
GR, GRE, CL, CLE, CR, CRE, AZ, AZE, TE, TEE, VD, VDE, BB, BBE, TINTA = map(c1, ('5c5762', '413d49', 'cbc9d2', 'a6a3b2', 'fbe4c8', 'dfc09c', '1f4ccc', '14318e', '2ba48e', '1c776a', '98d048', '6a9c2c', 'f4be60', 'c98c36', '140f16')); cinza, clara, creme, azul, teal, verde, ouro = duas(GR, GRE), duas(CL, CLE), duas(CR, CRE), duas(AZ, AZE), duas(TE, TEE), duas(VD, VDE), duas(BB, BBE)
R = Regua(.00215, 700, 489); p = lambda x, X, Y: tuple(R.p(x, X, Y)); m = Mascote('Lupisco', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 858, 270), p(0, 723, 266), p(0, 575, 250), p(.140, 605, 300), p(.195, 567, 382), p(.240, 522, 445), p(.115, 860, 285), p(.165, 895, 362), p(.200, 915, 445)); m.osso('orelha', 'cabeca', p(.115, 548, 188), True); m.osso('vela', 'tronco', p(0, 730, 200))
corpo(m, R, [(908, 275, 908, 275, 0), (897, 238, 900, 330, .07), (870, 218, 872, 355, .115), (820, 208, 822, 350, .125), (760, 205, 765, 345, .120), (700, 203, 705, 348, .130), (640, 200, 640, 352, .140), (600, 195, 580, 350, .135), (585, 180, 545, 340, .120), (575, 170, 525, 322, .110), (570, 165, 515, 310, .100)], (3, 4.5), (7.5, 9.5), cinza)
# ---- cabeca
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / R.k; t.cor(GR); t.cor(GRE, (t.n[..., 1] < -.45) & (X > 500)); t.cor(CR, ((a < np.interp(Y, [150, 160, 176, 200, 222, 254, 268], [3, 8, 10, 9, 15, 4, 0])) | poli(a, Y, [(5, 206), (29, 172), (25, 200), (14, 226), (4, 240)])) & (X < 505))
    mz = Y > np.interp(X, [389, 408, 432, 470, 520], [262, 266, 283, 294, 312]); t.cor(CR, mz); t.cor(CRE, mz & (t.n[..., 1] < -.5)); t.cor(TINTA, (abs(Y - np.interp(X, [394, 420, 447], [304, 305, 292])) < 1.4) & (X < 447)); return t.img
cabeca(m, R, [(590, 230, 590, 230, 0), (578, 182, 580, 290, .100), (545, 158, 548, 312, .150), (505, 152, 512, 318, .170), (470, 160, 480, 318, .165), (443, 180, 455, 317, .140), (428, 205, 440, 316, .108), (418, 235, 428, 315, .078), (408, 258, 418, 313, .056), (398, 271, 406, 308, .038), (391, 281, 395, 300, .022), (389, 290, 389, 290, 0)], cara)
nariz(m, R, 392, 280, (.024, .018, .019), TINTA, TINTA)
orelha(m, R, (.112, 545, 190), (.158, 575, 68), .086, GR, GRE, CR, (.30, 0, 1))
for c, q, f in ((clara, [(.120, 488, 236, 14), (.180, 512, 222, 23), (.225, 542, 208, 14), (.250, 562, 196, 0)], .4), (clara, [(.125, 480, 258, 14), (.190, 508, 254, 24), (.238, 542, 248, 14), (.268, 572, 243, 0)], .4), (clara, [(.110, 480, 278, 14), (.170, 506, 284, 22), (.208, 534, 292, 12), (.232, 555, 299, 0)], .4), (clara, [(.080, 478, 296, 12), (.122, 498, 309, 16), (.148, 518, 319, 9), (.165, 533, 327, 0)], .45),
    (cinza, [(0, 452, 172, 8), (0, 470, 146, 13), (0, 492, 128, 8), (0, 510, 118, 0)], .8), (cinza, [(.030, 462, 170, 9), (.046, 486, 148, 14), (.050, 514, 138, 9), (.050, 540, 136, 0)], .7), (cinza, [(.140, 520, 200, 12), (.172, 535, 188, 14), (.196, 552, 180, 8), (.210, 566, 170, 0)], .5)): mecha(m, 'cabeca', R, q, c, f, q[-1][0] > 0)
# ---- pernas, punhos e leques
perna(m, R, ('braco', 'antebraco', 'mao'), [(.080, 607, 262, .030, .050), (.124, 603, 300, .056, .064), (.156, 588, 338, .058, .062), (.188, 573, 372, .054, .056), (.206, 552, 402, .050, .052), (.224, 535, 425, .050, .052), (.240, 522, 448, .054, .054), (.245, 515, 466, .048, .050)], (385, 445), cinza)
perna(m, R, ('coxa', 'canela', 'pe'), [(.060, 862, 235, .030, .060), (.108, 858, 270, .074, .105), (.132, 862, 310, .082, .105), (.153, 880, 345, .066, .078), (.170, 899, 375, .050, .054), (.185, 911, 405, .048, .048), (.198, 915, 440, .052, .050), (.200, 908, 465, .048, .050)], (362, 445), cinza)
pata(m, R, 'mao', .247, 556, 446, 438, .084, cinza, lambda t: t.cor(CR).img); pata(m, R, 'pe', .203, 960, 862, 440, .080, cinza, lambda t: t.cor(CR).img)
def punho(t): t.cor(AZ); t.cor(AZE, t.n[..., 1] < -.35); t.cor(CR, (t.v < .36) | (t.v > .80)); return t.img
braceleta(m, 'antebraco', p(.192, 569, 376), p(.232, 529, 437), .078, .068, .013, punho, True, 10); braceleta(m, 'canela', p(.168, 897, 370), p(.198, 914, 437), .070, .064, .012, punho, True, 10); mecha(m, 'canela', R, [(.176, 908, 390, 15), (.184, 926, 368, 13), (.188, 934, 336, 0)], creme, .5)
a, b, c, d = V(*p(.262, 562, 384)), V(*p(.338, 540, 388)), V(*p(.366, 545, 474)), V(*p(.262, 506, 430)); chapa(m, 'antebraco', [[a, (a + b) / 2 + V(0, .008, .010), b], [(a + d) / 2, (a + b + c + d) / 4 + V(.008, 0, .014), (b + c) / 2 + V(.014, 0, 0)], [d, (c + d) / 2 + V(0, -.004, .016), c]], .008, teal, (.5, .1, 1), True, 1.1)
friso(m, 'antebraco', [a, b, (b + c) / 2 + V(.016, 0, .004), c, c + (c - b) * .10], .0110, ouro, True, 6); friso(m, 'antebraco', [a, d, (c + d) / 2 + V(0, -.004, .016), c], .0095, ouro, True, 6); [bola(m, 'antebraco', q, r, verde, True, 8) for q, r in ((a, .024), (b, .023), (d, .022), (c, .019))]
# ---- capa azul de barra creme, bico no peito, saia creme
def capa(t): t.cor(AZ); t.cor(AZE, t.n[..., 1] < .05); t.cor(CR, abs(t.c - .5) > .438); return t.img
def bico(t): t.cor(AZ); t.cor(AZE, t.r < .25); t.cor(CR, t.beira < .020); t.cor(AZ, t.r < .10); return t.img
def saia(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(CR); t.cor(CRE, (abs((X - .25 * Y) % 62 - 31) < 7 * np.clip((Y - 300) / 60, 0, 1))); t.cor(TE, poli(X, Y, [(836, 214), (712, 266), (780, 300)])); return t.img
K = V(*p(0, 846, 203))
chapa(m, 'tronco', [inteira(R, l) for l in ([(0, 575, 184), (.115, 578, 208), (.180, 585, 258), (.205, 588, 322)], [(0, 640, 190), (.115, 642, 208), (.180, 650, 246), (.206, 652, 294)], [(0, 700, 194), (.108, 705, 208), (.164, 712, 234), (.186, 716, 268)], [(0, 770, 198), (.090, 775, 206), (.138, 780, 220), (.158, 783, 240)], [(0, 842, 194), (.034, 842, 199), (.052, 842, 205), (.062, 842, 213)])], .013, capa, (0, 1, 0), False, 1.8)
chapa(m, 'tronco', [inteira(R, l) for l in ([(0, 505, 298), (.105, 535, 294), (.185, 590, 284)], [(0, 501, 325), (.092, 524, 324), (.170, 580, 318)], [(0, 501, 350), (.055, 512, 347), (.108, 545, 338)], [(0, 506, 386), (.008, 507, 384), (.016, 509, 381)])], .013, bico, (0, .1, 1), False, 1.8)
chapa(m, 'tronco', pontos(R, [[(.196, 592, 316), (.198, 650, 290), (.178, 715, 264), (.150, 782, 236), (.058, 838, 211)], [(.226, 594, 345), (.222, 650, 336), (.204, 712, 310), (.196, 775, 300), (.120, 830, 262)], [(.232, 600, 364), (.226, 648, 386), (.206, 692, 352), (.212, 795, 356), (.180, 822, 292)]]), .010, saia, (1, .2, 0), True, 1.8)
for X, r in ((836, .036), (846, .042), (857, .036)): elip(m, 'tronco', p(0, X, 204), (r, r, .013), verde, False, 10)
# ---- tenda das costas
b, c = V(*p(.004, 712, 116)), V(*p(.165, 655, 214)); a = K + V(.012, 0, 0)
def tenda(t): t.cor(CR); t.cor(TE, (t.r > .36) & (abs(t.c - .5) < .33 * (t.r - .30) / .7 + .02) & (t.r < .90)); return t.img
G = [[a, a + V(.003, .002, 0), a + V(.006, 0, 0)], [(a + b) / 2, a * .5 + (b + c) * .25 + V(.016, .010, 0), (a + c) / 2 + V(.02, 0, 0)], [b, (b + c) / 2 + V(.010, .010, 0), c]]; chapa(m, 'vela', G, .010, tenda, (1, .4, 0), True, 1.6)
m.placa('vela', [b + V(-.004, 0, .004), c + V(0, 0, .004), (c + c * V(-1, 1, 1)) / 2 + V(0, .03, .012), c * V(-1, 1, 1) + V(0, 0, .004)], lambda t: t.cor(GR).img, lambda t: t.cor(GRE).img, (0, .2, 1), False, 1.4, livre=True)
# ---- arco de bambu
A = suave([p(*q) for q in ((.292, 664, 290), (.338, 662, 250), (.345, 655, 205), (.302, 640, 168), (.222, 620, 143), (.112, 606, 129), (0, 600, 125))], 2); friso(m, 'tronco', [*A, A[-2] * V(-1, 1, 1)], .0150, ouro, True, 7); no_ = lambda i, r, c: (lambda T: m.tubo('tronco', [(*(A[i] + T * r * y), r * k, r * k) for y, k in ((-.8, .80), (-.5, 1), (.5, 1), (.8, .80))], c, 9, (0, .2, 1), 0 < A[i][0], livre=A[i][0] == 0))(uni(A[min(i + 1, len(A) - 1)] - A[max(i - 1, 0)]))
for i, r, c in ((0, .030, verde), (3, .027, teal), (4, .024, verde), (8, .022, ouro), (12, .022, ouro)): no_(i, r, c)
friso(m, 'tronco', [A[0], p(.250, 662, 292), p(.200, 656, 292)], .0130, ouro, True, 6)
# ---- cauda trancada e flamulas de pata
Q = [p(0, X, Y) for X, Y in ((858, 201), (886, 178), (916, 144), (955, 121), (1005, 123))]; m.osso('cauda1', 'quadril', Q[0]); m.osso('cauda2', 'cauda1', Q[2]); tranca(m, 'cauda1', Q[:3], .031, teal, .040); tranca(m, 'cauda2', Q[2:], .029, teal, .040); bola(m, 'cauda2', Q[4], .027, ouro, n=9)
def flama(o, topo, L, W, giro):
    g = np.radians(giro); n, u = V(np.cos(g), 0, -np.sin(g)), V(np.sin(g), 0, np.cos(g)); f = lambda a, b, s=0., k=1.: o_ + u * a * k + V(0, -b * k, 0) + n * s; o_ = V(*topo); P = [(0, 0), (W, L * .56), (0, L), (-W, L * .60)]; mei = L * .5
    m.placa(o, [o_ + u * a * 1.14 + V(0, -(mei + (b - mei) * 1.10), 0) for a, b in P], lambda t: t.cor(TINTA).img, lambda t: t.cor(TINTA).img, tuple(n), False, .8, livre=True)
    def pt(t):
        d = t.p - o_; x, y = d @ u, -d[..., 1]; t.cor(GR); t.cor(CR, y > L * .90 - abs(x) * .62); c = L * .56; q = W * .30; t.cor(CR, (x / q / 1.25) ** 2 + ((y - c - q * .5) / q) ** 2 < 1)
        for k, h in ((-1.5, -.45), (-.55, -1.15), (.55, -1.15), (1.5, -.45)): t.cor(CR, ((x - k * q) / (q * .42)) ** 2 + ((y - c - h * q) / (q * .56)) ** 2 < 1)
        return t.img
    for s in (1, -1): m.placa(o, [f(a, b, .004 * s) for a, b in P], pt, None, tuple(n * s), False, 2.6, livre=True)
for x, X, Y, gi in ((.050, 1010, 164, 40), (-.050, 1050, 148, 40)): friso(m, 'cauda2', [Q[4], p(x, X, Y)], .0100, teal, False, 6); bola(m, 'cauda2', p(x, X, Y), .021, verde, n=8); flama('cauda2', p(x, X, Y + 8), .205, .066, gi)
src = open(AQUI + '/129_lupisco.py', encoding='utf8').read(); exec(compile(src[src.index('orel = lambda x, z=0'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 30, .048, .036; OC, NO = rv.pousa(m, cara, .088, R.p(0, 0, 252)[1], .016)
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '2ca880', '5c5762', '140f16', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('lupisco', OC, NO, KO, iris=[[126, 226, 178], [48, 178, 132], [18, 104, 80]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 8, sobe=.010)
CARAS = rv.caras(dict(abre=1.7, bravo=.7, pupila=.55, boca=0, sorriso=0), bravo=dict(bravo=1.1), assustado=dict(pupila=.4), dormindo=dict(arco=.3), desconfiado=dict(olharX=0))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
