"""Dober com a anatomia refeita: uma pele so do focinho a garupa e pernas com todas as juntas da prancha.
Frente: escapula, ombro, cotovelo para tras junto ao peito, punho e dedos. Tras: quadril, joelho para a frente, jarrete alto para tras e dedos.
Medidas lidas na vista de lado de dober_comparacao.png ampliada duas vezes (regua X, Y) e a largura (a) na vista de frente e de costas.
O dober.py original nao muda. Movimento em dober_clipes.py."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lowpoly import Mascote, V, uni
from pele import Pele
from dobra import *
from vivo import suave, degrau
K, XC, Y0 = .001343, 720, 1335
p = lambda a, X, Y: (a * K, (Y0 - Y) * K, (XC - X) * K)
m = Mascote('Dober', (1024, 1024), 16000, dz=.0, min_tri=300)
for n_, pai, c, d in (('quadril', None, (0, 850, 655), 0), ('cintura', 'quadril', (0, 720, 645), 0), ('lombo', 'cintura', (0, 615, 648), 0), ('peito', 'lombo', (0, 505, 640), 0), ('pescoco', 'peito', (0, 352, 575), 0), ('cabeca', 'pescoco', (0, 292, 365), 0),
                      ('escapula', 'peito', (62, 412, 585), 1), ('braco', 'escapula', (100, 322, 725), 1), ('antebraco', 'braco', (102, 398, 885), 1), ('mao', 'antebraco', (96, 371, 1165), 1), ('dedoa', 'mao', (72, 322, 1303), 1), ('dedob', 'mao', (114, 322, 1303), 1),
                      ('coxa', 'quadril', (82, 885, 690), 1), ('canela', 'coxa', (104, 852, 882), 1), ('pe', 'canela', (97, 1002, 1062), 1), ('dedota', 'pe', (72, 955, 1303), 1), ('dedotb', 'pe', (114, 955, 1303), 1)): m.osso(n_, pai, p(*c), bool(d))
m.osso('orelha', 'cabeca', (.07, 1.43, .60), True)
# ---------------------------------------------------------------- pele: (a, X, Y, meia largura, meia espessura) na regua
S = Pele(m, tri=10500, grao=.0088, une=.03, quad=2.15); L = lambda *Q: [(*p(*q[:3]), q[3] * K, q[4] * K) for q in Q]; CIMA = (0, 1, 0)
S.gomo('tronco', L((0, 905, 702, 62, 56), (0, 865, 698, 88, 74), (0, 780, 676, 84, 84), (0, 700, 676, 76, 78), (0, 600, 684, 84, 90), (0, 500, 690, 97, 128), (0, 420, 694, 104, 164), (0, 340, 716, 102, 148), (0, 280, 728, 84, 112), (0, 238, 728, 54, 66)), [('quadril', 0), ('cintura', 3), ('lombo', 4), ('peito', 5)], frente=CIMA)
S.gomo('pescoco', L((0, 352, 660, 92, 108), (0, 342, 575, 86, 108), (0, 333, 505, 73, 97), (0, 321, 440, 59, 72), (0, 312, 385, 52, 55), (0, 300, 335, 50, 48)), [('peito', 0), ('pescoco', 1), ('cabeca', 4)], .045)
S.gomo('cabeca', L((0, 305, 318, 50, 54), (0, 262, 305, 72, 66), (0, 215, 312, 77, 72), (0, 172, 330, 65, 65), (0, 134, 362, 50, 46), (0, 98, 379, 42, 34), (0, 62, 388, 33, 23)), 'cabeca', .025, frente=CIMA)
S.gomo('espadua', L((66, 412, 600, 26, 52), (92, 352, 705, 46, 64), (100, 345, 760, 47, 62)), [('escapula', 0), ('braco', 1)], .05)
S.gomo('braco', L((101, 345, 745, 46, 62), (105, 366, 820, 44, 56), (103, 386, 885, 38, 43)), 'braco', .045); S.gomo('cotovelo', L((104, 400, 872, 25, 24), (104, 408, 912, 21, 20)), 'antebraco', .025)
S.gomo('antebraco', L((103, 386, 885, 38, 43), (99, 380, 950, 34, 41), (96, 370, 1045, 30, 34), (95, 369, 1120, 29, 32), (95, 372, 1160, 31, 36)), 'antebraco', .03)
S.gomo('punho', L((95, 372, 1165, 31, 36), (94, 366, 1210, 29, 31), (93, 356, 1262, 34, 32)), 'mao', .03); S.gomo('palma', L((93, 354, 1296, 42, 34), (93, 322, 1300, 48, 31)), 'mao', .03, frente=CIMA)
S.gomo('coxa', L((74, 878, 662, 62, 58), (92, 873, 762, 60, 74), (102, 868, 845, 48, 68), (105, 864, 890, 41, 55)), 'coxa', .05)
S.gomo('canela', L((105, 864, 890, 41, 55), (104, 903, 945, 37, 53), (101, 948, 1002, 32, 42), (98, 990, 1052, 29, 34)), 'canela', .03); S.gomo('jarrete', L((97, 1004, 1040, 20, 18), (97, 1012, 1062, 22, 17)), 'pe', .025)
S.gomo('canhao', L((97, 998, 1064, 30, 32), (95, 1002, 1130, 28, 27), (94, 1002, 1200, 29, 27), (93, 997, 1262, 34, 31)), 'pe', .03); S.gomo('planta', L((93, 990, 1296, 42, 34), (93, 955, 1300, 48, 30)), 'pe', .03, frente=CIMA)
DED = ((-42, 6), (-14, 0), (14, 0), (42, 6))
for i, (d, r) in enumerate(DED):
    for nome, o, X in ((f'dedo{i}', 'dedoa' if i < 2 else 'dedob', 322), (f'dedot{i}', 'dedota' if i < 2 else 'dedotb', 955)): S.gomo(nome, L((93 + d * .92, X + r, 1291, 14, 26), (93 + d, X - 22 + r, 1298, 15.5, 30), (93 + d * 1.02, X - 38 + r, 1311, 14, 20)), o, .009, frente=CIMA)
# ---------------------------------------------------------------- pintura, na mesma regua
def dentro(x, y, Q):
    c = np.zeros(x.shape, bool)
    for (a, b), (e, f) in zip(Q, Q[1:] + Q[:1]): c ^= ((b > y) != (f > y)) & (x < (e - a) * (y - b) / (f - b + 1e-9) + a)
    return c
FR, TR = [f'dedo{i}' for i in range(4)], [f'dedot{i}' for i in range(4)]
OLHO = [V(.058, 1.362, .735), V(.62, .12, .77)]
def pelagem(t, preta=False):
    X, Y, a = XC - t.z / K, Y0 - t.y / K, abs(t.x) / K; nx = t.n[..., 0] * np.sign(t.x + 1e-9); ny, nz = t.n[..., 1], t.n[..., 2]; claro = t.luz * .55 + .38; cinza = t.luz * .5 + .42; vivo = t.luz * .4 + .46
    t.cor(NEGRO); cab = t.eh('cabeca'); pes = t.eh('pescoco'); fr = t.eh('espadua', 'braco', 'cotovelo', 'antebraco', 'punho', 'palma', *FR); tr = t.eh('coxa', 'canela', 'jarrete', 'canhao', 'planta', *TR); tor = t.eh('tronco')
    # barriga cinza que sobe em ponta e risco laranja
    t.cor(PRATA, ~fr & ~cab & (X > 400) & dentro(X, Y, [(400, 900), (452, 778), (570, 735), (660, 706), (742, 742), (800, 835), (800, 900)]) | (tor & (ny < -.72) & (X > 400)), luz=cinza); t.cor(LARANJA, tor & dentro(X, Y, [(566, 728), (702, 674), (584, 750)]), luz=vivo)
    # peito creme, com a garganta cinza
    largo = np.interp(Y, [470, 497, 640, 710, 800, 845], [36, 58, 130, 126, 66, 0]); frente = (nz > -.05) & (X < 345) & ~cab; t.cor(PAPEL, frente & (a < largo) & (Y > 470) & ~fr, luz=claro); t.cor(PRATA, frente & ~fr & (Y > 385) & (Y < 625) & (a < np.interp(Y, [385, 505, 625], [58, 52, 0])), luz=cinza); t.cor(NEGRO, frente & (Y < 470) & (a < np.interp(Y, [385, 470], [15, 0])))
    t.cor(PRATA, (pes | cab) & (nz < .15) & (X > 270) & (Y > 298) & (a < np.interp(Y, [298, 388, 515], [0, 62, 0])), luz=cinza)      # losango da nuca
    # pata da frente: o preto desce em ponta pela frente e por dentro
    u = np.clip(np.where(nx > 0, .80 * (X - 350) / 44 + .36 * np.clip((a - 84) / 44, 0, 1), .9), 0, 1); creme = fr & (Y > np.where(nx > -.25, 1085 - 235 * u, 890)); t.cor(PAPEL, creme, luz=claro - .10 * (nx < -.35))
    t.cor(PAPEL, (fr | tor) & (nx > .12) & dentro(X, Y, [(388, 612), (424, 706), (382, 860), (325, 706)]), luz=claro)
    # pata de tras
    t.cor(PRATA, tr & (nx < -.15) & (Y > 760) & (Y < 1140), luz=cinza); t.cor(PAPEL, t.eh('canhao', 'planta', 'jarrete', *TR) & (Y > np.where(nx > -.2, np.interp(X, [955, 985, 1028], [1062, 1172, 1062]), np.interp(X, [960, 1000, 1028], [1070, 1140, 1090]))), luz=claro - .08 * (nx < -.35))
    lado = (tr | tor) & (nx > .05); t.cor(PAPEL, lado & dentro(X, Y, [(806, 622), (916, 712), (912, 860), (822, 752)]), luz=claro); t.cor(LARANJA, lado & dentro(X, Y, [(888, 832), (914, 860), (966, 945), (994, 1050), (880, 965)]), luz=vivo)
    # dedos: unha preta em cima da ponta e o vao entre eles
    for c, nomes in ((322, FR), (955, TR)):
        d = t.eh(*nomes); q = (a - 93) / 28; vao = abs((q + 2) % 1 - .0); vao = np.minimum(vao, 1 - vao); t.cor(NEGRO, d & (X < c - 12 + 6 * (abs(q) > 1)) & (Y > 1272) & (vao > .16)); t.cor(NEGRO, d & (vao < .07) & (abs(q) < 1.3) & (X < c + 4), luz=.2)
    if preta: t.cor(NEGRO, t.eh('palma', *FR)); t.cor(NEGRO, t.eh('punho', 'antebraco') & (nx < .1) & (Y > 1130 + 100 * np.clip(nx + .5, 0, 1))); t.sombra(t.eh(*FR) & (vao < .10), .3)
    # cabeca
    f = X < 235; t.cor(PRATA, cab & (nz > -.1) & (abs(t.x) / .021 + abs(t.y - 1.432) / .046 < 1), luz=cinza)
    foc = cab & dentro(X, Y, [(20, 366), (62, 368), (126, 341), (196, 356), (210, 396), (150, 450), (20, 450)]); t.cor(PAPEL, foc & (a > np.interp(X, [60, 120, 165], [16, 20, 30])) | (cab & (ny < -.45) & (X < 230)), luz=claro)
    boca = np.interp(X, [50, 90, 140, 152], [404, 407, 396, 390]); t.cor(NEGRO, cab & (X < 152) & (abs(Y - boca) < 1.7), luz=.1)
    x, y, g = t.plano(OLHO[0], OLHO[1]); g = g & cab; t.cor(LARANJA, g & dentro(x, y, [(-.050, .022), (-.030, .046), (.030, .052), (.000, .034), (-.026, .030)]), luz=vivo); t.cor(LARANJA, g & dentro(x, y, [(-.034, -.040), (-.006, -.022), (.030, -.010), (.062, .026), (.046, -.012), (.016, -.034)]), luz=vivo)
    olho(t, OLHO[0], OLHO[1], .030, .0175, AMBAR, bravo=.42, giro=.16); return t.img
S.faz(pelagem, foco=[(p(0, 170, 340), .16, 2.2), (p(93, 305, 1300), .09, 1.7), (p(93, 940, 1300), .09, 1.7), (p(98, 1000, 1055), .06, 1.4), (p(100, 398, 890), .06, 1.4)])
OLHO[0] = S.pousa([OLHO[0]])[0]
# a pata direita da frente e preta: as cartas dela deixam de ser espelho
nomes = [o[0] for o in m.ossos]; alvo = [nomes.index(o + '_E') for o in ('mao', 'dedoa', 'dedob')]; outro = np.array([nomes.index(o[:-2] + '_D') if o.endswith('_E') else i for i, o in enumerate(nomes)])
for q in list(m.pecas):
    if np.isin(np.take_along_axis(q['J'], q['W'].argmax(2)[..., None], 2), alvo).mean() > .6:
        q['par'] = False; q['livre'] = True; d = dict(q); d.update(carta=(q['carta'] * [-1, 1, 1])[:, ::-1], q=q['q'][:, ::-1], J=outro[q['J']][:, ::-1], W=q['W'][:, ::-1], pinta=lambda t: pelagem(t, True), pele=S); m.pecas.append(d)
# ---------------------------------------------------------------- cordoes, flores e fitas presos na pele
def grade(G, J, W, pinta, par, dens=1.):
    """Tubo ou fita com peso por linha: G [linha][coluna], J e W [linha][3]."""
    G = np.asarray(G, float); R, C = G.shape[:2]; y = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=2).max(1))]; c = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G, axis=1), axis=2).max(0))]; Q = np.stack(np.broadcast_arrays(c[None], -y[:, None]), -1); T = []
    for i in range(R - 1):
        for j in range(C - 1): T += [[(i, j), (i, j + 1), (i + 1, j + 1)], [(i, j), (i + 1, j + 1), (i + 1, j)]]
    T = np.array([t for t in T if np.linalg.norm(np.cross(G[t[1]] - G[t[0]], G[t[2]] - G[t[0]])) > 1e-9]); r, k = T[..., 0], T[..., 1]; A = G[r, k]; eixo = G.mean(1); fora = (np.cross(A[:, 1] - A[:, 0], A[:, 2] - A[:, 0]) * (A.mean(1) - eixo[r].mean(1))).sum(); s = slice(None, None, 1 if fora > 0 else -1)
    class Oco_:
        G = []
        def campo(o, P, tudo=False): z = np.zeros(len(P)); return (z, z.astype(int), z) if tudo else z
        def normal(o, P): i = ((P[:, None] - eixo[None]) ** 2).sum(-1).argmin(1); return uni(P - eixo[i])
        def sombra(o, P, N): return np.zeros(len(P))
    J, W = np.asarray(J), np.round(np.asarray(W, float), 3); m.pecas.append(dict(osso=nomes[0], carta=A[:, s], q=Q[r, k][:, s], J=J[r][:, s], W=W[r][:, s], pinta=pinta, par=par, dens=dens, livre=not par, pele=Oco_()))
def pesos(P): J, W = S._pesa(np.array([[abs(q[0]) + 1e-5, q[1], q[2]] for q in P])); return J, W
def cano(P, r, J, W, pinta, par, n=5):
    P = np.array(P, float); T = uni(np.gradient(P, axis=0)); f = uni(V(.2, .5, .1)); A = uni(np.cross(T, f)); B = np.cross(T, A); th = np.linspace(0, 2 * np.pi, n + 1); grade([[q + (a * np.cos(x) + b * np.sin(x)) * r for x in th] for q, a, b in zip(P, A, B)], J, W, pinta, par, .7)
fio_t = lambda t: t.cor(OURO, luz=t.luz * .5 + .42).img
def cordel(pts, r=.0085, par=True, folga=.006, n=5): P = suave(np.array([p(*q) for q in pts]), n); P = np.array(S.pousa(P, folga)); J, W = pesos(P); cano(P, r, J, W, fio_t, par)
def no(q, r, normal, par=False, petalas=5):
    c = S.pousa([p(*q)], .012)[0]; J, W = pesos([c]); o = nomes[J[0][W[0].argmax()]]; flor(m, o[:-2] if o[-2:] == '_E' else o, c if par else c * [0, 1, 1], r, normal, par, petalas)
COL, OMB, PEI, LAT, BAI, GAR = (0, 434, 520), (100, 335, 570), (0, 210, 668), (72, 255, 745), (0, 290, 845), (0, 790, 586)
cordel([COL, (50, 405, 520), OMB]); cordel([OMB, (62, 262, 612), PEI]); cordel([PEI, (40, 222, 708), LAT]); cordel([LAT, (46, 262, 800), BAI]); cordel([OMB, (112, 370, 610), (112, 386, 640)])
cordel([(9, 440, 520), (9, 520, 565), (9, 620, 596), (9, 710, 598), (9, 784, 588)], .0080); cordel([(6, 792, 588), (70, 806, 612), (96, 822, 640)], .0080)
no(COL, .034, (0, 1, -.3)); no(OMB, .029, (.75, .35, .55), True); no(PEI, .030, (0, 0, 1)); no(LAT, .024, (.7, 0, .7), True); no(BAI, .025, (0, -.6, .8)); no(GAR, .034, (0, 1, -.2))
# cauda: dois cordoes ate a flor e duas fitas inteiras
for i, q in enumerate(((0, 790, 590), (0, 905, 570), (0, 1015, 512))): m.osso('cauda' + ('' if i == 0 else str(i + 1)), 'quadril' if i == 0 else 'cauda' + ('' if i == 1 else '2'), p(*q))
FE = [(0, 1012, 512, 5), (34, 1060, 482, 20), (84, 1130, 462, 36), (146, 1212, 476, 45), (206, 1292, 512, 47), (252, 1372, 556, 38)]; FD = [(0, 1012, 512, 5), (-34, 1066, 528, 21), (-84, 1130, 582, 38), (-146, 1200, 655, 48), (-206, 1286, 728, 50), (-252, 1384, 792, 40)]
for l, F in (('E', FE), ('D', FD)):
    for i, k in enumerate((0, 2, 4)): m.osso(f'fita{i + 1}_{l}', 'cauda3' if i == 0 else f'fita{i}_{l}', p(*F[k][:3]))
nomes = [o[0] for o in m.ossos]; ix = nomes.index
def reparte(s, ossos, juntas, passa=.10):
    g = [np.ones(len(s))] + [degrau(s, j - passa, j + passa) for j in juntas] + [np.zeros(len(s))]; W = np.array([a - b for a, b in zip(g, g[1:])]).T; return np.broadcast_to([ix(o) for o in ossos], W.shape).copy(), W
corre = lambda P: (lambda s: s / s[-1])(np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
for b in (((9, 790, 584), (9, 850, 583), (8, 920, 565), (5, 975, 535), (2, 1012, 512)), ((9, 790, 590), (10, 850, 606), (9, 915, 592), (6, 970, 552), (2, 1012, 516))): P = suave(np.array([p(*q) for q in b]), 4); J, W = reparte(corre(P), ('cauda', 'cauda2', 'cauda3'), (.5, .97), .14); cano(P, .0080, J, W, fio_t, True)
flor(m, 'cauda3', p(0, 1015, 512), .038, (.35, .3, -.85), petalas=5)
for l, F, e in (('E', FE, 1), ('D', FD, -1)):
    Q = suave(np.array([(*p(*q[:3]), q[3] * K) for q in F]), 4); P, w = Q[:, :3], np.maximum(Q[:, 3], .003); T = uni(np.gradient(P, axis=0)); N = uni(V(.62 * e, .70, .12) - T * (T @ V(.62 * e, .70, .12))[:, None]); C = uni(np.cross(T, N)); C = C * np.sign(C[:, 1:2] + 1e-9); s = corre(P); ponta = degrau(s, .80, 1.)[:, None]; de = T * .035 * ponta      # ponta cortada na diagonal
    G = np.stack([P - C * w[:, None] + de, P + N * .012 * (w / w.max())[:, None], P + C * w[:, None] - de, P - N * .004, P - C * w[:, None] + de], 1); J, W = reparte(s, [f'fita{i}_{l}' for i in (1, 2, 3)], (.36, .68))
    def fita_t(t, P=P, s=s, C=C, w=w, T=T, comp=np.linalg.norm(np.diff(P, axis=0), axis=1).sum()):
        i = ((t.p[..., None, :] - P) ** 2).sum(-1).argmin(-1); lado = ((t.p - P[i]) * C[i]).sum(-1) / w.max(); k = s[i] + ((t.p - P[i]) * T[i]).sum(-1) / comp + .07 * lado; t.cor(PAPEL, luz=.80 + .10 * lado); t.cor(PRATA, k + .14 * lado < .26, luz=.62); t.cor(LARANJA, k > .76, luz=.62 + .08 * lado); return t.img
    grade(G, J, W, fita_t, False, 2.2)
# ---------------------------------------------------------------- focinho, bochechas e orelhas de papel
m.tubo('cabeca', [(0, 1.300, .880, .024, .012), (0, 1.297, .908, .026, .020), (0, 1.288, .926, .013, .012)], liso(NEGRO, -.15), 8, (0, 1, 0))
bochecha(m, [(.098, 1.345, .665, .018), (.112, 1.235, .670, .036), (.100, 1.085, .690, 0)]); m.cone('cabeca', (.090, 1.365, .585), (.158, 1.325, .555), .032, liso(NEGRO), 4, True, tampa=False)
orelha(m, 'orelha_D', [(-.122, 1.385, .640), (-.170, 1.495, .630), (-.085, 1.755, .625), (-.058, 1.500, .655)], (-.008, 1.465, .620), (-.080, 1.500, .520), ((-.118, 1.40, .64), (-.085, 1.755, .625)), .010, quais=(0, 1))
orelha(m, 'orelha_E', [(.122, 1.385, .640), (.158, 1.495, .630), (.130, 1.560, .628), (.085, 1.720, .625), (.058, 1.500, .655)], (.008, 1.465, .620), (.080, 1.500, .520), ((.118, 1.40, .64), (.085, 1.720, .625)), .010, [(.085, 1.720, .632), (.132, 1.555, .645), (.198, 1.585, .610)], (0,))
SAI = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ferramentas', '_saida', 'dober', 'dober_novo.glb')      # prova; so vira dober_vivo.glb com aprovacao
if __name__ == '__main__':
    if os.environ.get('SO_CORPO'):
        for n_ in ('espera', 'andar', 'ataque', 'dano', 'vitoria', 'queda'): m.anim(n_, .5, lambda t: {})
    else: import dober_clipes; dober_clipes.guarda(m); dober_clipes.anima(m)
    sys.exit(0 if m.salva(SAI) else 1)
