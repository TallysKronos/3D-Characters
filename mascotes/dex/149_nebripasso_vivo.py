"""149 Nebripasso, refeito do zero pela ficha: cabritinho de nevoa de pele unica, mascara e manto creme, chifres em arco, cupula oca de tres janelas de verdade e rabiola dupla; olho azul, sem cavidade de boca.
Medidas lidas na ficha com regua (potro.py). Do 149 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from feras import *
from cenas import *
from vivo import *
from potro import *
GR, GRE, CR, CRE, CIN, AZ, AZE, CE, TINTA = map(c1, ('444650', '30323b', 'f7ede2', 'd8cbc0', '9b98a3', '5d7db8', '415a8e', 'c3d0e8', '0c0c14')); graf, creme = duas(GR, GRE), duas(CR, CRE)
R = Regua(.00133, 609, 778); p = lambda x, X, Y: tuple(R.p(x, X, Y)); m = Mascote('Nebripasso', (1024, 1024), 14000, min_tri=300)
quadrupede(m, (0, .455, -.150), (0, .465, .010), p(0, 480, 250), p(.074, 512, 420), p(.076, 514, 568), p(.082, 494, 706), p(.080, 735, 420), p(.086, 756, 560), p(.086, 758, 700)); m.osso('orelha', 'cabeca', p(.066, 496, 168), True); m.osso('crina', 'cabeca', p(.040, 510, 130), True)
DORSO = [[470, 495, 520, 545, 566, 576, 584, 602, 630, 660, 720, 760, 800], [425, 372, 348, 342, 362, 392, 430, 398, 372, 360, 360, 382, 425]]
def couro_(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / R.k; t.cor(GR); t.cor(GRE, Y > np.interp(X, [470, 530, 585, 650, 715, 788], [497, 518, 508, 492, 508, 500]) - 26); t.cor(CR, (Y < np.interp(X, *DORSO)) & (X > 470)); f = X < 500
    t.cor(CR, f & (Y < 476 - 1.45 * a)); g = poli(X, Y, [(400, 200), (536, 200), (538, 272), (500, 330), (446, 396), (400, 396)]); t.cor(GR, g); return t.img
corpo(m, R, [(790, 430, 790, 430, 0), (778, 378, 788, 500, .060), (755, 352, 765, 525, .082), (710, 345, 715, 508, .088), (650, 345, 650, 492, .083), (590, 340, 585, 508, .088), (560, 310, 530, 518, .096), (552, 280, 470, 497, .088), (548, 255, 427, 440, .070), (546, 235, 415, 385, .056), (546, 215, 432, 335, .048), (542, 195, 441, 285, .046), (530, 175, 438, 255, .042)], (2.5, 4.8), (8.5, 11), couro_)
MASC = [[320, 332, 345, 365, 385, 420, 455, 480, 512, 530], [272, 262, 250, 226, 202, 164, 144, 136, 134, 134]]
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / R.k; t.cor(GR); t.cor(GRE, (t.n[..., 1] < -.45)); k = (Y < np.interp(X, *MASC)) | (X < 430) & (a < np.interp(Y, [150, 190, 230, 268, 274], [60, 34, 18, 15, 0])); t.cor(CR, k); t.cor(CRE, k & (Y > 254) & (Y < 280))
    if 'OC' in globals(): d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = eixos(NO, GIRO); t.cor(GR, (d @ u / (A * 1.10)) ** 2 + (d @ v / (B * 1.16)) ** 2 < 1)      # o olho mora no cinza
    t.cor(TINTA, (((a - 12) / 4.) ** 2 + ((Y - 258) / 3.6) ** 2 < 1) & (X < 352)); t.cor(TINTA, (abs(Y - 277 + .10 * (X - 345)) < 1.7) & (X < 382)); return t.img
cabeca(m, R, [(522, 180, 522, 180, 0), (508, 138, 500, 215, .054), (475, 130, 484, 243, .074), (440, 137, 455, 256, .085), (410, 148, 425, 264, .084), (385, 165, 400, 278, .071), (365, 190, 383, 290, .053), (350, 220, 367, 293, .039), (338, 243, 352, 292, .032), (329, 256, 338, 286, .023), (327, 268, 327, 268, 0)], cara)
# ---- chifres, mechas e orelhas
def chif(t): t.cor(CR); t.cor(AZ, t.n[..., 1] < -.42); return t.img
def fundo(t): t.cor(AZ); t.cor(AZE, t.n[..., 1] < -.2); return t.img
mecha(m, 'cabeca', R, [(.036, 425, 138, 24), (.082, 462, 100, 27), (.114, 505, 66, 22), (.114, 550, 42, 15), (.090, 598, 34, 8), (.050, 644, 46, 0)], chif, .75, True, 10)
mecha(m, 'cabeca', R, [(.056, 440, 146, 8), (.100, 436, 140, 15), (.138, 432, 122, 10), (.152, 432, 90, 0)], creme, .7, True)
mecha(m, 'crina', R, [(.034, 490, 128, 22), (.066, 545, 98, 24), (.096, 605, 100, 15), (.120, 664, 128, 0)], chif, .6, True); mecha(m, 'crina', R, [(.030, 500, 150, 22), (.060, 555, 130, 24), (.086, 615, 132, 17), (.100, 652, 176, 0)], fundo, .6, True); mecha(m, 'crina', R, [(.030, 510, 175, 20), (.054, 560, 162, 22), (.066, 594, 186, 14), (.062, 572, 230, 0)], fundo, .6, True)
def orel(t): t.cor(GR); t.cor(GRE, t.n[..., 1] < -.1); return t.img
mecha(m, 'orelha', R, [(.056, 482, 176, 9), (.096, 500, 174, 19), (.140, 528, 164, 15), (.182, 560, 146, 0)], orel, .5, True)
# ---- cupula oca: cada janela e um anel entre a oval e o quadro em volta, na superficie de um domo
TOPO = [[540, 560, 600, 655, 710, 755, 782, 796], [330, 276, 240, 226, 238, 272, 318, 352]]; BASE = 372; CC = R.p(0, 665, 372)
def domo(X, h, d=0.): Y = BASE - h * (BASE - np.interp(X, *TOPO)); q = R.p(.100 * (1 - np.clip(h, 0, 1) ** 2.4) ** .62 * np.interp(X, [540, 620, 740, 796], [.88, 1, .92, .55]), X, Y); q = q + (CC - q) * V(1, 1, .5) * d; return q
def osso_(t): t.cor(CR); t.cor(CIN, (t.v > .44) & (t.v < .60)); t.cor(CIN, t.v >= .60); return t.img
for X0, X1, (cs, ch, rs, rh, gi) in ((540, 660, (.60, .47, .33, .37, -8)), (660, 752, (.46, .51, .44, .41, 12)), (752, 796, (.40, .46, .32, .38, 8))):
    A = np.linspace(0, 2 * np.pi, 25)[:-1]; A = np.r_[A, 0]; dentro, fora = [], []
    for a in A:
        u, v = np.cos(a), np.sin(a); g = np.radians(gi); s, h = u * rs * np.cos(g) + v * rh * np.sin(g) * .6, v * rh * np.cos(g) - u * rs * np.sin(g) * .6; dentro.append((cs + s, ch + h)); L = [((1 - cs) / s if s > 0 else -cs / s) if abs(s) > 1e-9 else 1e9, ((1 - ch) / h if h > 0 else -ch / h) if abs(h) > 1e-9 else 1e9]; f = min(L); fora.append([cs + s * f, ch + h * f])
    for c in ((0, 0), (0, 1), (1, 0), (1, 1)): i = min(range(24), key=lambda i: (fora[i][0] - c[0]) ** 2 + (fora[i][1] - c[1]) ** 2); fora[i] = list(c)      # os quatro cantos do quadro
    fora[-1] = fora[0]; G = []
    for f, d in ((0, 0), (.35, -.01), (.7, -.012), (1, .0), (1, .13), (.5, .15), (0, .13)): G.append([domo(X0 + (o[0] + (i[0] - o[0]) * f) * (X1 - X0), o[1] + (i[1] - o[1]) * f, d) for o, i in zip(fora, dentro)])
    G = np.array(G); w = 1 - degrau(G[..., 2], -.10, .05); couro(m, ['quadril', 'tronco'], G, np.stack([w, 1 - w], -1), osso_, 1.8, tuple(G.mean((0, 1)) - V(.05, 0, 0)))
# ---- pernas e cascos fendidos
def meia_(t, X, Y, f): z = 640 - 26 * np.cos(4 * np.arctan2(t.n[..., 0], f)); t.cor(CR, (Y > z) & (Y < 694 + 9 * np.cos(4 * np.arctan2(t.n[..., 0], f))) & (f > -.55)); t.cor(CIN, (Y > z) & (Y < 690) & (f < -.15) & (f > -.55))
def braco_(t): X, Y, f = R.X(t.z), R.Y(t.y), t.n[..., 2]; t.cor(GR); t.cor(GRE, f < -.62); meia_(t, X, Y, f); return t.img
def coxa_(t): X, Y, f = R.X(t.z), R.Y(t.y), t.n[..., 2]; t.cor(GR); t.cor(GRE, f > .75); meia_(t, X, Y, f); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(.056, 515, 366, .018, .026), (.082, 514, 400, .050, .056), (.092, 514, 445, .054, .064), (.086, 512, 490, .046, .050), (.078, 512, 532, .038, .037), (.076, 515, 570, .039, .037), (.077, 508, 616, .032, .031), (.080, 501, 662, .034, .033), (.083, 494, 702, .043, .042), (.084, 488, 728, .038, .038)], (568, 706), braco_)
perna(m, R, ('coxa', 'canela', 'pe'), [(.056, 735, 372, .018, .034), (.084, 733, 408, .054, .070), (.096, 730, 452, .062, .080), (.094, 728, 500, .052, .064), (.088, 740, 540, .042, .047), (.086, 757, 574, .038, .038), (.085, 765, 616, .031, .030), (.086, 765, 660, .034, .033), (.086, 758, 698, .043, .042), (.086, 750, 728, .038, .038)], (560, 700), coxa_)
def casco_(t): t.cor(GR); t.cor(GRE, (t.n[..., 2] < -.35) | (R.Y(t.y) > 771)); x = abs(t.x); t.cor(TINTA, (abs(x - x.mean()) < .0030) & (t.n[..., 2] > .1)); t.cor(TINTA, R.Y(t.y) < 718); return t.img
casco(m, R, 'mao', .085, 484, 716, 778, (.056, .060), casco_); casco(m, R, 'pe', .086, 748, 716, 778, (.056, .060), casco_)
# ---- rabiola dupla
def fx(t): t.cor(CE if t.y.mean() > .42 else AZ); t.cor(AZ, t.n[..., 1] < .15); return t.img
def fx2(t): t.cor(AZ); t.cor(CE, (t.n[..., 1] > .1) & (t.v > .35)); return t.img
for n, L, f in (('cauda', [(.000, 772, 385, 12), (.012, 828, 384, 14), (.036, 900, 374, 22), (.066, 965, 402, 24), (.098, 1012, 446, 20), (.130, 1062, 456, 16), (.160, 1112, 444, 11), (.186, 1164, 470, 0)], fx), ('fita', [(.000, 772, 388, 12), (-.014, 830, 392, 14), (-.044, 884, 416, 24), (-.080, 925, 472, 25), (-.114, 962, 524, 20), (-.150, 1012, 540, 15), (-.178, 1066, 534, 10), (-.190, 1126, 574, 0)], fx2)):
    q = suave([(*R.p(x, X, Y), r * R.k) for x, X, Y, r in L], 2); q[-1, 3] = 0; rabiola(m, n, 'quadril', [tuple(x) for x in q], f, (0, 7), 8, .30, (.35, 1, 0))
mecha(m, 'quadril', R, [(0, 762, 382, 20), (0, 790, 384, 16), (0, 822, 386, 0)], creme, 1., False)
src = open(AQUI + '/149_nebripasso.py', encoding='utf8').read(); exec(compile(src[src.index('rab = lambda a, y=0'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 30, .034, .026; OC, NO = rv.pousa(m, cara, .056, .762, .014)
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '4a90d8', '444650', '0c0c14', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('nebripasso', OC, NO, KO, iris=[[122, 186, 240], [64, 134, 212], [32, 82, 150]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 8)
CARAS = rv.caras(dict(abre=1.8, bravo=.3, pupila=.85, boca=0, sorriso=0), bravo=dict(bravo=1.), assustado=dict(pupila=.5), dormindo=dict(arco=.3), desconfiado=dict(olharX=0))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
