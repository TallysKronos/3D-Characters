"""103 Gata lunar crianca, refeita do zero pela ficha: gatinha de cabeca-pipa com as quinas para tras, orelha enorme de beira creme, lua na testa, capinha magenta de barra creme, luas de prata nos ombros, losango creme no peito e cauda grossa em gancho de lua; boca so em traco.
Medidas lidas na ficha com regua: a arte mostra a gata sentada, e S() traz cada ponto para a pose de quatro patas. Do 103 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from lowpoly import Mascote, V, rampa, uni
from noctiluna import *
from cenas import *
from vivo import *
from canino_vivo import *
from voo import poli
NG, NGE, PR, PRE, BR, BRE, MG, MGE, OU, OUE, TINTA = map(c1, ('43354a', '2a1f30', 'd9d3de', 'aba2b6', 'fbeedd', 'dcc6b4', 'b0305e', '7a1e44', 'f6c05a', 'c98a34', '120a16')); negro, prata, branco, mag, ouro = duas(NG, NGE), duas(PR, PRE), duas(BR, BRE), duas(MG, MGE), duas(OU, OUE)
K_ = .00162; R = ReguaD(.001, 0, 1000); mm = lambda z, y: (z, 1000 - y); p = lambda x, z, y: (x, y / 1000, z / 1000); m = Mascote('NoctilunaCrianca', (1024, 1024), 15000, min_tri=300)
def S(x, X, Y, g=np.radians(34)): a, b = (X - 1150) * K_, (470 - Y) * K_; return V(x * K_, .405 - a * np.sin(g) + b * np.cos(g), .160 + a * np.cos(g) + b * np.sin(g))
quadrupede(m, (0, .285, -.120), (0, .290, .060), (0, .430, .150), (.080, .265, .125), (.082, .150, .118), (.084, .040, .135), (.110, .270, -.150), (.108, .140, -.180), (.104, .036, -.190)); m.osso('orelha', 'cabeca', (.150, .690, .040), True); m.osso('capa', 'tronco', (.060, .400, .130), True)
corpo(m, R, [(*mm(a, b), *mm(c, d), w) for a, b, c, d, w in ((-272, 280, -272, 280, 0), (-260, 350, -256, 212, .090), (-215, 396, -210, 178, .150), (-150, 406, -145, 165, .162), (-70, 402, -65, 176, .142), (10, 402, 25, 176, .120), (75, 418, 125, 172, .110), (110, 440, 195, 222, .104), (125, 465, 232, 290, .090), (132, 490, 250, 350, .076), (138, 515, 255, 390, .066), (140, 540, 250, 430, .060))], (3, 5), (8, 9.6), negro)
# ---- cabeca-pipa: as quinas ficam atras e o focinho avanca
yh = lambda Y: .427 + (440 - Y) * K_; zh = lambda X: .145 + (X - 1130) * K_
LADO = ([yh(v) for v in (185, 215, 330, 441)], [0, .066, .311, .004]); FRENTE = ([yh(v) for v in (185, 215, 250, 290, 318, 334, 352, 372, 400, 441)], [zh(v) for v in (1156, 1190, 1224, 1253, 1270, 1274, 1268, 1257, 1238, 1208)]); QUINA = ([yh(v) for v in (185, 330, 441)], [zh(v) for v in (1152, 990, 1204)]); COSTA = ([yh(v) for v in (185, 318, 340, 441)], [zh(v) for v in (1148, 966, 966, 1200)])
def corte(y):
    w, f, q, b = (float(np.interp(-y, [-v for v in L[0]], L[1])) for L in (LADO, FRENTE, QUINA, COSTA)); u = np.linspace(0, 1, 12); a = u * np.pi / 2; k = min(1, w / .05); q = q * k + f * (1 - k)
    return [(w * (.55 * s + .45 * v), y, q + (f - q) * (.86 * c ** .75 + .14 * (1 - v))) for s, c, v in zip(np.sin(a), np.cos(a), u)] + [(w * (1 - v), y, q + (b - q) * v) for v in (.34, .67, 1.)]
def cara(t):
    a, Y = abs(t.x) / K_, 440 - (t.y - .427) / K_; f = t.z > np.interp(Y, [185, 330, 441], [zh(1152), zh(990), zh(1204)]) + .004; t.cor(NG); t.cor(NGE, ~f & (Y > 330)); t.cor(NGE, f & (t.n[..., 1] < -.80))
    d = lambda c, r: a ** 2 + (Y - c) ** 2 < r * r; t.cor(BR, f & d(232, 47) & ~d(208, 50) & (Y > 226)); t.cor(BR, f & poli(a, Y, [(-1, 346), (9, 346), (-1, 357)]))
    k = np.clip(a / 27, 0, 1); t.cor(BR, f & (a < 27) & (abs(Y - (363 + 10 * np.sin(k * np.pi) ** .8 - 3 * k)) < 1.9 - .7 * k))
    for x0, y0, x1, y1 in ((74, 345, 118, 341), (80, 372, 106, 362)): k = np.clip((a - x0) / (x1 - x0), 0, 1); t.cor(BR, f & (a > x0) & (a < x1) & (abs(Y - (y0 + (y1 - y0) * k)) < 4.4 * np.sin(np.clip(k, .06, .94) * np.pi)))
    return t.img
molde(m, 'cabeca', [corte(yh(v)) for v in (185, 192, 203, 217, 233, 250, 268, 286, 304, 320, 331, 343, 356, 370, 386, 402, 418, 431, 441)], cara, 3.2); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
friso(m, 'cabeca', [(np.interp(v, [330, 441], [.312, .012]), yh(v) - .008, zh(np.interp(v, [330, 441], [992, 1206])) + .010 * np.sin((v - 330) / 111 * np.pi)) for v in (331, 358, 386, 414, 439)], .0115, ouro, True, 6)
# ---- orelhas de vela
E1 = [V(a * K_, yh(Y), zh(X)) for a, Y, X in ((158, 300, 996), (166, 230, 990), (166, 160, 998), (155, 92, 1022))]; E2 = [V(a * K_, yh(Y), zh(X)) for a, Y, X in ((14, 198, 1136), (52, 160, 1098), (100, 124, 1058), (154, 93, 1024))]
A_, B_ = suave(E1, 2), suave(E2, 2); C_, H_ = (A_ + B_) / 2, np.linalg.norm(A_ - B_, axis=1) / 2; la = uni(A_ - B_); la[-1] = la[-2]; nq = len(C_); zq = np.linspace(0, 1, nq)
def orelha_(t):
    x, y = abs(t.x) / K_, 440 - (t.y - .427) / K_; fr = t.n @ uni(V(.45, .1, 1)) > .05; t.cor(BR); t.cor(BRE, ~fr & (t.n[..., 1] < -.4)); t.cor(NG, fr & poli(x, y, [(144, 122), (150, 200), (150, 300), (60, 300), (58, 212), (98, 166)])); return t.img
m.tubo('orelha', [(*c, h, .040 * (1 - q) ** .6) for c, h, q in zip(C_, H_, zq)], orelha_, 10, (0, 0, 1), True, 2.4, tampa=False, tang=uni(np.gradient(C_, axis=0)), corte=la)
# ---- pernas e patinhas de tres dedos claros
perna(m, R, ('braco', 'antebraco', 'mao'), [(x, *mm(z, y), a, b) for x, z, y, a, b in ((.045, 112, 330, .035, .060), (.078, 120, 280, .052, .068), (.084, 122, 220, .050, .056), (.085, 122, 160, .045, .047), (.085, 127, 100, .041, .042), (.085, 132, 58, .042, .043), (.085, 134, 32, .044, .046))], (850, 950), negro)
def coxa(t): z, y = t.z, t.y; d = np.hypot(z + .120, y - .225); fino = np.clip((y - .195) / .11, 0, 1); t.cor(NG); t.cor(NGE, t.n[..., 1] < -.5); t.cor(BR, (t.n[..., 0] * np.sign(t.x) > .15) & (d < .142) & (d > .142 - .030 * fino) & (z < -.115) & (y > .195)); return t.img
perna(m, R, ('coxa', 'canela', 'pe'), [(x, *mm(z, y), a, b) for x, z, y, a, b in ((.060, -150, 385, .030, .070), (.105, -148, 340, .090, .125), (.128, -142, 270, .112, .145), (.125, -145, 205, .100, .122), (.113, -165, 145, .070, .078), (.105, -185, 95, .046, .048), (.103, -190, 55, .043, .045), (.103, -190, 32, .045, .047))], (860, 955), coxa)
unha = lambda t: t.cor(BR).img
def patinha(o, x, z0, z1): pata(m, R, o, x, z0, z1, 1000 - 72, .052, negro); L = (z1 - z0) / 1000; [elip(m, o, (x + d * .032, .030, z0 / 1000 + L * (.87 - .05 * abs(d))), (.0155, .025, .024), unha, True, 8) for d in (-1, 0, 1)]
patinha('mao', .086, 92, 208); patinha('pe', .104, -232, -112)
# ---- losango do peito com varetas e nos de corda
def corda(m, o, q, r, nn, par=False): q = V(*q); bola(m, o, q, r, mag, par, 9); no_flor(m, o, q + uni(V(*nn)) * r * .55, r * .52, r * .42, mag, nn, par, 5)
NF = uni(S(0, 1250, 470) - S(0, 1150, 470)); L_ = [[(0, 1212, 458), (4, 1212, 459), (8, 1211, 460)], [(0, 1232, 500), (20, 1230, 500), (38, 1224, 502)], [(0, 1244, 548), (40, 1240, 548), (74, 1226, 548)], [(0, 1238, 612), (20, 1236, 612), (38, 1228, 610)], [(0, 1224, 672), (4, 1224, 671), (8, 1223, 670)]]
chapa(m, 'tronco', [[S(*q) * V(-1, 1, 1) for q in l[:0:-1]] + [S(*q) for q in l] for l in L_], .010, duas(BR, BRE, -.9), tuple(NF), False, 1.8); lado = [S(*l[-1]) + NF * .004 for l in L_]; friso(m, 'tronco', lado, .0085, ouro, True, 6); bola(m, 'tronco', tuple(lado[2]), .0165, ouro, True, 8); corda(m, 'tronco', S(0, 1216, 456), .031, NF); corda(m, 'tronco', S(0, 1228, 676), .029, NF)
# ---- capinha aberta, de barra creme, e luas de prata
def capa(t): t.cor(MG); t.cor(MGE, t.n[..., 1] < -.55); t.cor(BR, t.r > .80 - .10 * abs(np.sin(t.c * 2 * np.pi))); t.cor(BR, (t.c < .07) | (t.c > .95)); return t.img
G = [[S(*q) for q in l] for l in ([(34, 1212, 484), (60, 1192, 478), (72, 1155, 474), (62, 1115, 474), (36, 1088, 480)], [(50, 1238, 545), (96, 1222, 530), (134, 1168, 540), (108, 1092, 535), (50, 1050, 560)], [(62, 1256, 636), (124, 1236, 590), (190, 1172, 626), (140, 1080, 592), (58, 1030, 660)])]
chapa(m, 'capa', G, .010, capa, (1, .2, .2), True, 2.)
for pts in (((30, 1062, 452), (62, 1088, 474), (86, 1130, 486), (86, 1172, 488), (56, 1206, 478), (22, 1222, 462)),):
    Q = np.array(suave([(*S(*q), r) for q, r in zip(pts, (0, .013, .022, .022, .013, 0))], 2)); Q[:, 3] = np.maximum(Q[:, 3], 0); m.tubo('tronco', [(*q[:3], q[3] * 1.25, q[3] * .7) for q in Q], prata, 8, tuple(NF), True, tampa=False)
# ---- cauda grossa em gancho de lua
C = [(0, .300, -.225, .040), (.030, .262, -.330, .038), (.112, .300, -.405, .036), (.168, .415, -.405, .036), (.182, .530, -.375, .037), (.158, .628, -.358, .043), (.092, .692, -.350, .043), (.012, .706, -.350, .030), (-.050, .682, -.350, .016), (-.090, .646, -.350, 0)]; Q = np.array(suave([(x * 1.55, y, z, r) for x, y, z, r in C], 2)); Q[:, 3] = np.maximum(Q[:, 3], 0); T = uni(np.gradient(Q[:, :3], axis=0)); Cc = [V(0, 1, 0)]
for t in T: c = Cc[-1] - t * (Cc[-1] @ t); Cc.append(uni(c))
Cc = Cc[1:]; n_ = len(Q) - 1; f4 = n_ // 9
for i, (a, b) in enumerate(((0, 2 * f4), (2 * f4, 4 * f4), (4 * f4, n_))): m.osso(f'cauda{i + 1}', 'quadril' if i == 0 else f'cauda{i}', Q[a][:3]); m.tubo(f'cauda{i + 1}', [(*q[:3], q[3], q[3]) for q in Q[a:b + 1]], negro, 10, livre=True, tampa=False, tang=T[a:b + 1], corte=Cc[a:b + 1])
XF = .100; m.osso('fita1', 'cauda3', (.180 + XF, .515, -.372)); [m.tubo('fita1', [(XF + .181 - .002 * i, .535 - .034 * i + h * r, -.372, r * k, r * k) for h, k in ((-.6, .2), (-.42, .85), (0, 1), (.42, .85), (.6, .2))], mag, 10, (0, 0, 1), livre=True) for i, r in enumerate((.050, .048, .034))]
for s, c in ((-1, BR), (1, NG)): m.tubo('fita1', [(XF + .177 + .004 * s, .452, -.372 - .004 * s, .006, .006), (XF + .177 + .026 * s, .360, -.372 - .016 * s, .030, .020), (XF + .177 + .034 * s, .262, -.372 - .020 * s, 0, 0)], lambda t, c=c: t.cor(c).img, 4, (0, 0, 1), livre=True, tampa=False, dens=1.4)
src = open(AQUI + '/103_gata_lunar_noctiluna_crianca.py', encoding='utf8').read(); exec(compile(src[src.index('rabo = lambda a, b=None'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO, A, B = 14, .070, .042; OC, NO = rv.pousa(m, cara, .116, yh(309), .026); NO = uni(NO * V(1, .6, 1))
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '4cb45c', '43354a', '120a16', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('noctilunaCrianca', OC, NO, KO, iris=[[140, 226, 136], [84, 182, 100], [32, 110, 62]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 8, sobe=.011)
CARAS = rv.caras(dict(abre=1.7, bravo=.35, pupila=.5, boca=0, sorriso=0), animado=dict(abre=2.2, pupila=.5), bravo=dict(abre=1.4, bravo=1., pupila=.28), assustado=dict(abre=2.4, pupila=.24), triste=dict(pupila=.6), dormindo=dict(arco=.35), desconfiado=dict(olharX=0))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
