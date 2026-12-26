"""186 Riscaz, refeito do zero pela ficha: ratinho de papel dobrado, casco em placas preto e creme com quinas no flanco, orelha de folha, barbatana verde, dentes de roedor e duas rabiolas; boca so em traco.
Medidas lidas na ficha com regua (potro.py e canino_vivo.py). Do 186 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from medidas import *
from vivo import *
from canino_vivo import *
from voo import poli
from armadura import lamina
NG, NGE, CR, CRE, VD, VDE, OU, OUE, TINTA = map(c1, ('454246', '2c2a30', 'fbdfbf', 'dcb893', '55986a', '35694a', 'f0a02c', 'c07418', '121014')); negro, creme, verde, ouro = duas(NG, NGE), duas(CR, CRE), duas(VD, VDE), duas(OU, OUE)
R = Regua(.0019, 760, 783); p = lambda x, X, Y: tuple(R.p(x, X, Y)); m = Mascote('Riscaz', (1024, 1024), 15000, min_tri=300)
quadrupede(m, p(0, 870, 560), p(0, 745, 545), p(0, 640, 500), p(.150, 672, 600), p(.188, 712, 668), p(.210, 655, 738), p(.150, 872, 600), p(.198, 912, 692), p(.212, 935, 740)); m.osso('orelha', 'cabeca', p(.115, 590, 435), True); m.osso('vela', 'quadril', p(0, 780, 425))
def pele(t): Y = R.Y(t.y); t.cor(NG); t.cor(CR, Y > 610); t.cor(CRE, (Y > 610) & (t.n[..., 1] < -.35)); return t.img
corpo(m, R, [(945, 560, 945, 560, 0), (925, 505, 925, 635, .100), (880, 468, 880, 662, .150), (800, 452, 800, 662, .160), (720, 436, 720, 662, .160), (660, 432, 650, 655, .145), (625, 430, 590, 625, .120), (605, 435, 565, 595, .100)], (2, 3.5), (5, 6.5), pele)
# ---- cabeca em facetas
def cara(t):
    X, Y, a = R.X(t.z), R.Y(t.y), abs(t.x) / R.k; t.cor(NG); t.cor(CR, poli(X, Y, [(404, 526), (479, 501), (507, 512), (548, 505), (512, 541), (404, 545)])); t.cor(CR, Y > 543 + np.clip(X - 507, 0, 999) * .32); t.cor(CRE, (Y > 543) & (t.n[..., 1] < -.35)); 
    if 'NO' in globals(): la, al = eixos(NO, GIRO); d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ la, d @ al; t.cor(CR, (abs(d @ NO) < .05) & (abs(v - .006) < B * 1.62 * (1 - np.clip(abs(u - .012) / (A * 1.95), 0, 1) ** 1.35)))      # mascara creme em volta do olho
    t.cor(TINTA, (abs(Y - np.interp(X, [410, 512], [536, 541])) < 1.4) & (X < 512) & (X > 416)); return t.img
molde(m, 'cabeca', [fatia(R, q, 11, .8) for q in ((685, 505, 685, 505, 0), (660, 440, 668, 585, .120), (612, 410, 612, 592, .156), (566, 412, 566, 575, .160), (534, 422, 534, 557, .138), (494, 443, 494, 549, .096), (456, 475, 456, 547, .062), (431, 500, 431, 543, .042), (413, 516, 414, 537, .024), (408, 527, 408, 527, 0))], cara, 3.); q = m.pecas[-1]; q['solido'] = q['espelho'] = True
nariz(m, R, 411, 519, (.022, .015, .016), TINTA, TINTA)
m.tubo('cabeca', [(*p(.0215, 434, Y), a, .013) for Y, a in ((532, .024), (552, .026), (566, .024))], creme, 4, (0, 0, 1), True, giro=np.pi / 4)
def ore(t): t.cor(CR); t.cor(CRE, t.r < .16); t.cor(VD, t.c > .55); t.cor(NG, t.c < .22); return t.img
lamina(m, 'orelha', [(*p(.105, 588, 446), .030), (*p(.176, 598, 410), .078), (*p(.216, 606, 372), .074), (*p(.284, 622, 284), .001)], .018, ore, (.45, 0, 1), .030, True, 2.)
# ---- casco de papel: duas placas com quina no flanco
def casco1(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(NG); t.cor(NGE, t.n[..., 1] < -.25); c = Y < np.interp(X, [545, 912], [652, 455]) - 3; t.cor(CR, c); t.cor(CRE, poli(X, Y, [(628, 499), (908, 455), (690, 524)])); return t.img
def casco2(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(NG); c = Y > np.interp(X, [775, 955], [612, 524]); t.cor(CR, c); t.cor(CRE, c & (t.n[..., 1] < -.30)); return t.img
chapa(m, 'tronco', [inteira(R, l) for l in ([(0, 640, 422), (.130, 630, 497), (.090, 552, 600), (.012, 543, 654)], [(0, 700, 411), (.182, 700, 486), (.216, 655, 590), (.150, 645, 662)], [(0, 800, 425), (.212, 800, 470), (.250, 778, 526), (.190, 772, 646)], [(0, 890, 446), (.250, 904, 451), (.272, 914, 456), (.240, 896, 482)])], .014, casco1, (0, 1, 0), False, 1.8)
chapa(m, 'quadril', [inteira(R, l) for l in ([(0, 800, 455), (.185, 800, 520), (.206, 790, 596), (.160, 778, 650)], [(0, 880, 462), (.205, 886, 502), (.222, 872, 562), (.165, 850, 640)], [(0, 944, 508), (.262, 954, 520), (.270, 957, 526), (.190, 906, 602)])], .014, casco2, (0, 1, 0), False, 1.8)
bola(m, 'tronco', p(0, 554, 664), .017, ouro, n=6)
def barb(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(VD); t.cor(NG, Y > 362 + (X - 716) * .60); return t.img
chapa(m, 'vela', pontos(R, [[(0, 716, 430), (0, 780, 442), (0, 842, 452)], [(0, 716, 350), (0, 752, 357), (0, 790, 366)], [(0, 715, 270)] * 3]), .022, barb, (1, 0, 0), False, 1.6)
# ---- pernas facetadas
def bra(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(NG); t.cor(NGE, t.n[..., 1] < -.35); t.cor(CR, (Y > 650 + (712 - X) * .5) & (Y < 692)); return t.img
def cox(t): X, Y = R.X(t.z), R.Y(t.y); t.cor(NG); t.cor(NGE, t.n[..., 1] < -.35); t.cor(CR, (Y > 672 - (X - 880) * .1)); return t.img
perna(m, R, ('braco', 'antebraco', 'mao'), [(.110, 665, 585, .040, .050), (.156, 685, 612, .076, .088), (.176, 703, 645, .076, .080), (.188, 710, 672, .062, .064), (.198, 695, 700, .054, .056), (.206, 670, 725, .050, .052), (.210, 652, 748, .050, .054)], (668, 736), bra, n=7)
perna(m, R, ('coxa', 'canela', 'pe'), [(.110, 870, 575, .050, .070), (.162, 870, 608, .086, .116), (.184, 880, 650, .084, .106), (.198, 908, 690, .060, .066), (.207, 930, 718, .052, .054), (.212, 935, 748, .052, .055)], (692, 738), cox, n=7)
braceleta(m, 'antebraco', p(.201, 684, 710), p(.208, 661, 733), .064, .062, .012, creme, True, 8); unha = lambda t: t.cor(CR).img
pata(m, R, 'mao', .212, 692, 578, 726, .092, negro, unha); pata(m, R, 'pe', .215, 974, 868, 726, .088, negro, unha)
# ---- rabiolas
def fai(t): t.cor(NG); t.cor(CR, (t.u > .62) & (t.u < .84)); return t.img
def rabi(nome, P, ks):
    Q = np.array(suave([(*R.p(x, X, Y), r * R.k) for x, X, Y, r in P], 2)); T = uni(np.gradient(Q[:, :3], axis=0))
    for i, (a, b) in enumerate(zip(ks, ks[1:])): m.osso(f'{nome}{i + 1}', 'quadril' if i == 0 else f'{nome}{i}', Q[2 * a][:3]); m.tubo(f'{nome}{i + 1}', [(*q[:3], q[3], q[3] * .7) for q in Q[2 * a:2 * b + 1]], fai, 8, tampa=False, livre=True, tang=list(T[2 * a:2 * b + 1]), corte=[np.cross(t, V(1, 0, 0)) for t in T[2 * a:2 * b + 1]])
def folha(o, a, b, w):
    a, b = R.p(*a), R.p(*b); d = b - a; m.tubo(o, [(*a, .010, .010), (*(a + d * .42), w * .45, w), (*b, 0, 0)], lambda t: (t.cor(VD), t.cor(VDE, t.n[..., 1] < -.1), t.cor(NG, np.linalg.norm(t.p - a, axis=-1) < np.linalg.norm(d) * .22), t.img)[-1], 4, (1, 0, 0), tampa=False, livre=True, dens=1.4)
bola(m, 'quadril', p(0, 945, 542), .034, creme, n=9)
rabi('cauda', [(.004, 945, 535, 13), (.020, 1000, 530, 17), (.040, 1060, 512, 20), (.050, 1100, 462, 21), (.036, 1085, 410, 19), (.016, 1030, 382, 16), (.004, 970, 372, 13), (0, 918, 371, 11), (-.010, 880, 336, 16), (-.006, 880, 290, 17), (.004, 912, 252, 13), (.010, 956, 238, 9)], (0, 3, 6, 9, 11))
bola(m, 'cauda3', p(0, 918, 371), .034, creme, n=9); folha('cauda3', (0, 926, 382), (.02, 1000, 474), .042); bola(m, 'cauda4', p(.010, 960, 237), .032, creme, n=9); folha('cauda4', (.010, 972, 232), (.040, 1096, 172), .050)
rabi('fita', [(-.010, 945, 545, 11), (-.040, 990, 566, 13), (-.060, 1040, 574, 9)], (0, 2)); bola(m, 'fita1', p(-.060, 1042, 574), .030, creme, n=9); folha('fita1', (-.062, 1048, 584), (-.080, 1105, 664), .044)
src = open(AQUI + '/186_riscaz.py', encoding='utf8').read(); exec(compile(src[src.index('rab = lambda a, y=0'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 26, .049, .035; OC, NO = rv.pousa(m, cara, .104, R.p(0, 0, 486)[1], .018); NO = uni(NO * V(.9, 1, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '55986a', 'fbdfbf', '121014', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('riscaz', OC, NO, KO, iris=[[140, 206, 156], [78, 154, 104], [36, 92, 60]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 8, sobe=.007)
CARAS = rv.caras(dict(abre=1.55, bravo=.85, pupila=.70, boca=0, sorriso=0), bravo=dict(bravo=1.5), assustado=dict(pupila=.45), dormindo=dict(arco=.3), desconfiado=dict(olharX=0))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
