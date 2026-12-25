"""070 Caramund com rosto vivo: elmo canino de placas, com vinco no meio e olhos que mexem, por cima de um rosto humano que abre a boca.
O corpo vem de 070_caramund.py com outras proporcoes (8 cabecas de altura, tronco em V, cintura fina) e o acabamento de refina.py; o original nao muda.
A cabeca e desenhada nas medidas da ficha: 1 unidade = 1 ponto do desenho ampliado, Y = 0 no alto do elmo e negativo para baixo, z = 0 no eixo do pescoco."""
import os, sys, types
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina
refina.liga('070_caramund', sem=('olho',))
import rosto_vivo as rv
from lowpoly import V, rampa, uni
from voo import *
from pipa import bola
from armadura import chapa, friso, aro
# ---- corpo: o script original com outras proporcoes e a gola mais baixa e aberta
F = open(os.path.join(AQUI, '070_caramund.py'), encoding='utf8').read()
def troca(velho, novo):
    global F
    assert F.count(velho) == 1, velho; F = F.replace(velho, novo)
troca("cabeca=.84, orelha=.84, tronco=(1.0, 1.04, 1.0), braco=(.98, 1.04, .98), antebraco=(1.0, 1.05, 1.0)", "cabeca=.84, orelha=.84, quadril=(.90, 1, .94), tronco=(1.13, 1.04, 1.0), braco=(.98, 1.20, .98), antebraco=(.94, 1.02, .94)")
troca("coxa=(.98, 1.20, .98), canela=(.96, 1.20, .96)", "coxa=(1.0, 1.20, 1.02), canela=(.84, 1.20, .86)")
troca("dict(canela=(.008, 0, 0), pe=(.012, 0, 0))", "dict(coxa=(.004, 0, 0), canela=(.012, 0, 0), pe=(.020, 0, 0))")
troca("(.080 * np.sin(np.radians(g)) + .012 * (g < 40), .864 - .016 * (g < 40), -.010 + .080 * np.cos(np.radians(g)))", "(.082 * np.sin(np.radians(g)) + .014 * (g < 40), .842 - .014 * (g < 40), -.010 + .080 * np.cos(np.radians(g)))")
base = types.ModuleType('070_corpo'); base.__file__ = os.path.join(AQUI, '070_caramund.py'); exec(compile(F, base.__file__, 'exec'), base.__dict__)
m = base.m; m.max_tri = 9000; m.pecas = [q for i, q in enumerate(m.pecas) if q['osso'] not in ('cabeca', 'orelha', 'asa1', 'asa2', 'coxa', 'canela', 'pe') and not (q['osso'] == 'braco_D' and not q['par'])]
c1 = lambda h: rampa(h); LAR, LARE, LARC, CR, CRE, NARIZ, NARIZC, PELE, PELEE, TINTA, ESC, SOMB = map(c1, ('f5993d', 'cc742a', 'ffb45c', 'fce3c2', 'e0bc94', '3f304f', '6a5a80', 'e0a070', 'b87448', '2a1410', '2c1a24', '7a3c18')); BOCA, LING, DENTE = map(c1, ('54141e', 'd8707c', 'fff6ea'))
U, TOPO, Z0 = .00055, 1.014, .008                                           # ponto do desenho -> modelo
p = lambda x, y, z: (x * U, TOPO + y * U, Z0 + z * U); L = lambda *q: [p(*c) for c in q]
def regua(t): return abs(t.x) / U, (t.y - TOPO) / U, (t.z - Z0) / U
# ---- pernas: coxa com musculo, joelheira em bico, bota justa com punho em diagonal e sapato em placas
J = {o: q for o, _, q in m.ossos}; H, K, A = J['coxa_E'], J['canela_E'], J['pe_E']; X = lambda c, *q: [tuple(c + V(*e)) for e in q]
borda = lambda c, b, k=5 * U: lambda t: (t.cor(c), t.cor(b, t.beira < k), t.img)[-1]; anel3 = lambda c, d, r: (*(c + V(*d)), *r)
VERDE = c1('2c5844')
def coxa(t): t.cor(NARIZ); t.cor(CR, (t.u > .30) & (t.u < .62) & (t.v > .12 + .5 * abs(t.u - .46)) & (t.v < .66)); return t.img
m.tubo('coxa', [anel3(H, (0, .012, 0), (.050, .060)), anel3(H * .72 + K * .28, (.007, 0, .004), (.058, .070)), anel3(H * .35 + K * .65, (.004, 0, .004), (.048, .058)), anel3(K, (0, -.004, -.002), (.034, .040))], coxa, 10, par=True, tampa=False)
def canela(t): t.cor(CR); t.cor(CRE, (t.u > .60) & (t.v > .3)); t.cor(VERDE, (t.v > .66) & (t.v < .73)); return t.img
m.tubo('canela', [anel3(K, (0, .010, 0), (.036, .043)), anel3(K * .72 + A * .28, (.003, 0, -.010), (.043, .052)), anel3(K * .35 + A * .65, (0, 0, -.004), (.033, .040)), anel3(A, (0, -.010, 0), (.029, .036))], canela, 10, par=True, tampa=False)
chapa(m, 'canela', [X(K, (-.034, .058, .046), (.002, .088, .066), (.040, .058, .042)), X(K, (-.050, .012, .016), (.001, .016, .078), (.052, .012, .012)), X(K, (-.032, -.034, .040), (.001, -.056, .062), (.036, -.034, .036))], .008, borda(LAR, LARC), (0, 0, 1))
g = np.radians([-150, -100, -50, 0, 50, 100, 150]); chapa(m, 'canela', [[tuple(K + V(r * np.sin(q), y + .020 * np.sin(q) - b * max(0, np.cos(q)), -.006 + r * 1.16 * np.cos(q))) for q in g] for r, y, b in ((.046, -.036, .010), (.054, -.072, .016), (.050, -.100, .030))], .007, borda(CR, CRE), (0, 0, 1))
chapa(m, 'canela', [[tuple(A + V(r * np.sin(q), y + b * max(0, np.cos(q)), -.004 + r * 1.2 * np.cos(q))) for q in g] for r, y, b in ((.037, .056, .020), (.042, .034, .012), (.040, .012, .0))], .006, borda(LAR, LARE), (0, 0, 1))
P0 = V(A[0], 0, A[2] + .006); m.tubo('pe', [anel3(P0, (0, .034, -.056), (.026, .024)), anel3(P0, (0, .048, -.022), (.033, .044)), anel3(P0, (.002, .040, .030), (.036, .034)), anel3(P0, (.005, .028, .076), (.031, .021)), anel3(P0, (.007, .022, .100), (.018, .011))], lambda t: t.cor(CR).img, 9, (0, 1, 0), True)
m.tubo('pe', [anel3(P0, (0, .009, -.066), (.029, .010)), anel3(P0, (.002, .009, .030), (.040, .010)), anel3(P0, (.006, .009, .086), (.033, .010)), anel3(P0, (.008, .009, .112), (.016, .009))], lambda t: t.cor(LAR).img, 8, (0, 1, 0), True)
chapa(m, 'pe', [X(P0, (-.036, .026, .012), (.001, .084, .016), (.041, .026, .012)), X(P0, (-.036, .024, .040), (.003, .068, .048), (.042, .024, .040)), X(P0, (-.032, .022, .058), (.004, .046, .080), (.039, .022, .058))], .006, borda(LAR, LARE), (0, 1, .3))
# ---- ombreira direita em duas placas; no outro ombro, a asa de pipa aberta, plana, em panos recortados
E_ = lambda *q: [(-x, y, z) for x, y, z in q]
chapa(m, 'braco_D', [E_((.156, .796, .066), (.168, .806, 0), (.156, .796, -.072)), E_((.187, .758, .062), (.204, .762, 0), (.187, .758, -.068)), E_((.194, .698, .046), (.208, .680, 0), (.194, .698, -.052))], .008, borda(CR, LAR), (-.7, 1, 0), False)
chapa(m, 'braco_D', [E_((.084, .838, .068), (.086, .872, .050), (.086, .890, -.004), (.086, .872, -.058), (.084, .838, -.076)), E_((.136, .838, .078), (.140, .876, .056), (.142, .893, -.004), (.140, .876, -.064), (.136, .838, -.086)), E_((.180, .812, .076), (.190, .842, .050), (.194, .852, -.004), (.190, .842, -.058), (.180, .812, -.084)), E_((.196, .772, .066), (.208, .770, .042), (.216, .766, -.004), (.208, .770, -.050), (.196, .772, -.074))], .009, borda(CR, LAR), (-.7, 1, 0), False)
W = lambda s, y, n=0.: V(.112 + s * .74 + n * .67, y, -.052 - s * .67 + n * .74)      # plano da asa: s = distancia do ombro, n = para a frente
R = V(.106, .842, .020); T, C, D2, E2 = W(.150, .905), W(.300, .818), W(.312, .690), W(.205, .545)
m.ossos = [(o, q, C if o == 'asa2' else R if o == 'asa1' else c) for o, q, c in m.ossos]
def pano(c, b, folha=False):
    def f(t):
        t.cor(c); t.cor(b, (t.r > .88) | (abs(t.c - .5) < .007))
        if folha: x, y = (t.x - .112) / .74 - .150, t.y - .845; s, h = x * .85 + y * .52, y * .85 - x * .52; t.cor(VERDE, (abs(h) < .026) & (abs(s) < .013 * np.cos(np.clip(h / .026, -1, 1) * 1.57)))
        return t.img
    return f
def recorte(pts, k): return [q if i % 2 == 0 else ((pts[i - 1][0] + pts[i + 1][0]) / 2, (pts[i - 1][1] + pts[i + 1][1]) / 2 + k) for i, q in enumerate(pts)]      # beira em arcos, com bico nas varetas
for o, n, a, b, f in (('asa2', .000, [(.085, .690), (.120, .690), (.160, .680), (.205, .660), (.255, .622)], [(.150, .575), 0, (.176, .560), 0, (.206, .548)], pano(CRE, LAR)),
    ('asa2', .006, [(.030, .750), (.090, .760), (.150, .745), (.220, .745), (.312, .700)], [(.068, .628), 0, (.150, .612), 0, (.258, .618)], pano(CR, LAR)),
    ('asa1', .012, [(.010, .815), (.075, .825), (.150, .820), (.225, .825), (.302, .805)], [(.026, .700), 0, (.150, .692), 0, (.312, .692)], pano(LAR, LARE)),
    ('asa1', .018, [(.000, .855), (.075, .890), (.150, .905), (.230, .868), (.300, .818)], [(.008, .775), 0, (.150, .775), 0, (.306, .762)], pano(LAR, LARE, True))):
    a, b = np.array(a), np.array(recorte(b, .10 * (b[-1][0] - b[0][0]))); chapa(m, o, [[W(*q, n) for q in l] for l in (a, (a + b) / 2, b)], .005, f, (.67, 0, .74), False, 1.2)
for o, q in (('asa1', [R, V(.112, .882, -.020), W(.075, .892, .018), W(.150, .908, .018), W(.230, .870, .018), W(.300, .818, .012)]), ('asa2', [C, D2, E2])): friso(m, o, q, .0072, lambda t: t.cor(LAR).img, False, 5)
for o, q in (('asa1', C), ('asa2', D2), ('asa2', E2)): bola(m, o, q, .014, lambda t: t.cor(c1('e0683c')).img, n=6)
aro(m, 'asa1', R + V(0, 0, .022), .021, .021, .0066, lambda t: t.cor(LAR).img, 8, (.2, 0, 1))
# ---- elmo: cada linha e uma secao, de tras para a frente, do vinco do meio ate a borda e o avesso
ANEIS = [
    (-116, [(0, -95)] * 9),
    (-100, [(0, -42), (28, -46), (50, -62), (60, -90), (62, -118), (62, -142), (60, -165), (50, -160), (0, -150)]),
    (-60, [(0, -12), (44, -20), (82, -48), (100, -85), (102, -115), (100, -140), (97, -163), (86, -158), (0, -145)]),
    (-10, [(0, 0), (50, -8), (95, -42), (116, -85), (118, -115), (115, -140), (110, -160), (98, -155), (0, -140)]),
    (35, [(0, -3), (48, -12), (92, -46), (112, -85), (118, -115), (114, -138), (108, -156), (96, -150), (0, -135)]),
    (60, [(0, -12), (44, -20), (80, -52), (90, -85), (98, -115), (100, -138), (98, -154), (88, -149), (0, -132)]),
    (80, [(0, -24), (36, -32), (61, -54), (70, -85), (78, -115), (84, -138), (84, -154), (74, -149), (0, -132)]),
    (100, [(0, -40), (24, -45), (41, -56), (50, -85), (60, -115), (69, -138), (71, -156), (62, -151), (0, -134)]),
    (122, [(0, -66), (12, -67), (19, -72), (28, -88), (42, -116), (54, -140), (58, -160), (50, -155), (0, -138)]),
    (160, [(0, -95), (10, -96), (19, -102), (27, -114), (36, -130), (42, -148), (44, -168), (37, -162), (0, -150)]),
    (195, [(0, -117), (9, -118), (16, -123), (21, -132), (27, -145), (31, -160), (32, -179), (26, -172), (0, -165)]),
    (220, [(0, -132), (8, -133), (13, -137), (17, -145), (20, -155), (22, -166), (20, -180), (14, -176), (0, -174)]),
    (232, [(0, -140), (6, -141), (9, -144), (11, -149), (12, -156), (13, -166), (13, -177), (9, -174), (0, -172)]),
    (236, [(0, -163)] * 9)]
def cabeca(t):
    a, y, z = regua(t); f = z > 20; t.cor(LAR); t.cor(LARC, (a < 40) & (y > -30) & (z > -30)); t.cor(LARE, (z < -70) | ((z < 8) & (y < -128)))
    t.cor(CR, (y < np.interp(z, [-5, 20, 60, 100, 126, 150, 236], [-112, -118, -130, -122, -98, -88, -88])) & (z > -5 + .4 * (y + 112))); t.cor(CR, f & (a < 11) & (y < -60) & (z > 85))
    t.cor(CR, f & poli(a, y, [(18, -66), (44, -47), (84, -36), (114, -44), (84, -45), (46, -56)])); t.cor(CR, f & poli(a, y, [(3, -62), (12, -36), (27, -16), (21, -38), (9, -62)]))
    t.cor(CRE, (z > 30) & (y < np.interp(z, [30, 122, 236], [-146, -150, -168]))); t.cor(LARE, (a < 1.6) & (z < 118)); t.cor(CRE, (a < 1.4) & (z >= 118)); t.cor(ESC, dentro(t)); return t.img
def dentro(t): return (t.u > .80) & (regua(t)[2] < 200)                                             # avesso da borda
molde(m, 'cabeca', [L(*[(x, y, z) for x, y in q]) for z, q in ANEIS], cabeca, 3.0); m.pecas[-1]['solido'] = True
m.tubo('cabeca', [(*p(0, -133, 212), 8 * U, 5 * U), (*p(0, -137, 226), 16 * U, 9 * U), (*p(0, -146, 238), 13 * U, 9 * U), (*p(0, -158, 240), 0, 0)], lambda t: (t.cor(NARIZ), t.cor(NARIZC, regua(t)[1] > -135), t.img)[-1], 9, livre=True)
# aba da nuca em bico e guardas do rosto
chapa(m, 'cabeca', [L((119, -112, 2), (110, -106, -55), (72, -98, -100), (0, -94, -120)), L((121, -140, 0), (122, -142, -66), (106, -146, -116), (0, -136, -132)), L((114, -164, 4), (128, -174, -66), (138, -190, -122), (0, -170, -142))], .004, borda(LAR, LARE), (.5, 0, -1), True)
chapa(m, 'cabeca', [L((76, -138, 66), (85, -136, 30), (87, -136, -12)), L((74, -182, 54), (80, -184, 26), (80, -186, 0)), L((66, -230, 44), (67, -236, 36), (68, -230, 28))], .004, borda(LAR, LARE), (1, 0, .3), True)
# ---- touca roxa e rosto humano. O queixo continua por dentro do rosto: ao descer, mostra a boca pintada nele
refina.tubo0(m, 'cabeca', [(*p(0, -128, 0), 72 * U, 76 * U), (*p(0, -180, 0), 72 * U, 74 * U), (*p(0, -222, -4), 60 * U, 60 * U), (*p(0, -244, -10), 46 * U, 48 * U), (*p(0, -340, -26), 46 * U, 46 * U)], lambda t: t.cor(NARIZ).img, 14, tampa=False)
m.osso('queixo', 'cabeca', p(0, -165, -5))
# uma pele so, com um corte na linha da boca: no canto o corte fica preso, no meio o labio de baixo desce com o queixo
CANTO = 25.; sua = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1)); GR = np.radians([0, 6, 12, 18, 24.5, 33, 45, 58, 72, 88, 108])
labio = lambda x: -201.5 - 1.2 * np.minimum(abs(x) / CANTO, 1.3) ** 2
def pele(y, g):
    """Ponto da pele na altura y (medida no meio do rosto) e no angulo g: perfil e largura tirados da ficha."""
    zf = np.interp(y, [-252, -250, -246, -238, -228, -214, -207, -202, -196, -188, -170, -138], [70, 108, 121, 128.5, 129.5, 130, 135, 136, 138, 138, 142, 144]); w = np.interp(y, [-252, -250, -246, -238, -228, -214, -202, -180, -138], [16, 36, 43, 49, 53, 57, 59, 62, 63])
    s, c = np.sin(g), np.cos(g); r = (abs(s) ** 2.35 + abs(c) ** 2.35) ** (-1 / 2.35); x, z = w * r * s, 45 + (zf - 45) * r * c
    return x, y + (max(-202 - y, 0)) * .38 * sua((g - .55) / 1.0), z
def lado(y): return sua((-192 - y) / 50)                                     # quanto a bochecha acompanha o queixo
def malha_rosto(linhas, baixo, pinta, dens):
    G = np.zeros((len(linhas), len(GR), 3)); W = np.zeros(G.shape[:2])
    for i, y in enumerate(linhas):
        for j, g in enumerate(GR):
            x = pele(-202, g)[0]; k = np.clip(1 - abs(y + 202) / 26, 0, 1); G[i, j] = pele(y + (labio(x) + 202) * k, g); m_ = np.clip(1 - (x / CANTO) ** 2, 0, 1)
            W[i, j] = max(lado(y), .11 * (y <= -202)) if x >= CANTO - 1 else (lado(y) + (1 - lado(y)) * m_ if baixo else lado(y) * (x / CANTO) ** 2)
    U_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G, axis=1), axis=2).max(0))]; V_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=2).max(1))]; M = np.array([[p(*q) for q in l] for l in G]); nomes = [o[0] for o in m.ossos]; ic, iq = nomes.index('cabeca'), nomes.index('queixo'); T = []
    for i in range(len(linhas) - 1):
        for j in range(len(GR) - 1):
            for t in (((i, j), (i + 1, j), (i + 1, j + 1)), ((i, j), (i + 1, j + 1), (i, j + 1))): T.append(t)
    T = np.array(T); pega = lambda A: A[T[..., 0], T[..., 1]]; C = pega(M); n = np.cross(C[:, 1] - C[:, 0], C[:, 2] - C[:, 0]); fora = C.mean(1) - np.array(p(0, -200, 45)); vira = (n * fora).sum(1) < 0; T[vira] = T[vira][:, ::-1]
    uv = np.stack(np.meshgrid(U_ * U, -V_ * U), -1); w = pega(W); w3 = np.stack([1 - w, w, 0 * w], -1)
    def tinta(w_, h_):
        a = np.interp(np.linspace(0, U_[-1], w_), U_, np.arange(len(GR))); b = np.interp(np.linspace(0, V_[-1], h_), V_, np.arange(len(linhas))); j = np.clip(a.astype(int), 0, len(GR) - 2); i = np.clip(b.astype(int), 0, len(linhas) - 2); fa, fb = (a - j)[None, :, None], (b - i)[:, None, None]
        P = (M[i][:, j] * (1 - fa) + M[i][:, j + 1] * fa) * (1 - fb) + (M[i + 1][:, j] * (1 - fa) + M[i + 1][:, j + 1] * fa) * fb; return Tinta(P, np.broadcast_to(V(0, .3, .95), P.shape).copy(), *np.meshgrid(np.linspace(0, 1, w_), np.linspace(0, 1, h_)))
    m.pecas.append(dict(osso='cabeca', carta=pega(M), q=pega(uv), J=np.broadcast_to(np.array([ic, iq, 0]), w3.shape).copy(), W=w3, pinta=pinta, tinta=tinta, par=True, dens=dens, livre=False))
import pele as pele_, lowpoly
Tinta = lowpoly.Tinta; pele_.tinta_carta = lambda m_, q, w, h: q['tinta'](w, h)
sombra_elmo = lambda a, y: y > -183 - .05 * a                                # sombra do focinho sobre o rosto
fio = lambda a, k: k * np.sqrt(np.clip(1 - (a / (CANTO + 2)) ** 2, 0, 1))      # traco que afina nos cantos
def cima(t): a, y, z = regua(t); t.cor(PELE); t.cor(PELEE, sombra_elmo(a, y) | (z < 66)); t.cor(TINTA, (y < labio(a) + fio(a, .9)) & (a < CANTO + 1)); return t.img
def baixo(t): a, y, z = regua(t); t.cor(PELE); t.cor(PELEE, (z < 66) | (y < -245) | ((abs(y + 214.5) < fio(a * 2.7, 1.7)) & (z > 60))); t.cor(TINTA, (y > labio(a) - fio(a, 2.4)) & (a < CANTO + 2)); return t.img
malha_rosto([-138, -160, -176, -188, -196, -202], False, cima, 6.); malha_rosto([-202, -207, -214, -221, -228, -238, -246, -250, -252], True, baixo, 6.)
# dentro da boca: fundo com a lingua desce com o queixo; os dentes de cima ficam
def garganta(t): a, y, z = regua(t); t.cor(BOCA); t.cor(LING, (a / 15) ** 2 + ((y + 205) / 12) ** 2 < 1); return t.img
arco_ = lambda y, k, g, zc=45: [p(k * 58 * np.sin(q), y, zc + k * 90 * np.cos(q)) for q in np.radians(g)]
chapa(m, 'queixo', [arco_(y, k, np.linspace(-36, 36, 9)) for y, k in ((-165, .92), (-202, .92), (-222, .84))], .002, garganta, (0, 0, 1), False, 5.)
chapa(m, 'cabeca', [arco_(-188, .95, np.linspace(-24, 24, 7)), [p(56 * np.sin(q), -208.5 + 7 * (q / .42) ** 2, 45 + 85.5 * np.cos(q)) for q in np.radians(np.linspace(-24, 24, 7))]], .002, lambda t: t.cor(DENTE).img, (0, 0, 1), False)
# ---- orelhas: haste em pe com o miolo escuro e a ponta dobrada para fora
m.ossos = [(o, q, V(*p(70 * (1 if o.endswith('_E') else -1), -28, 0)) if o.startswith('orelha') else c) for o, q, c in m.ossos]
m.tubo('orelha', [(*p(72, -34, 2), 36 * U, 24 * U), (*p(78, 24, 0), 25 * U, 17 * U), (*p(84, 76, -4), 12 * U, 9 * U), (*p(86, 88, -5), 0, 0)], lambda t: (t.cor(LAR), t.cor(SOMB, (t.u < .30) & (t.v < .80) & (t.v > .04)), t.img)[-1], 8, (-.25, 0, 1), True, 1.6)
chapa(m, 'orelha', [L((64, 84, 14), (86, 94, -6), (104, 84, -36)), L((100, 32, 30), (152, 46, -14), (180, 36, -82)), L((118, -22, 30), (170, -14, -26), (206, -20, -112)), L((146, -82, 6), (176, -80, -38), (196, -78, -92)), L((170, -132, -46), (178, -138, -56), (184, -132, -68))], .0045, borda(LAR, LARC, 4 * U), (.4, 0, 1), True)
# o validador proibe triangulo entre dois ossos em mon de pecas; aqui vale so para o par cabeca e queixo
def confere(confere0=m.confere):
    J_, F_ = m.dados['J'], m.dados['F']; nomes = [o[0] for o in m.ossos]; mistos = F_[J_[F_].min(1) != J_[F_].max(1)]; par_ = {nomes[i] for i in np.unique(J_[mistos])}; m.pele = True if par_ <= {'cabeca', 'queixo'} else None
    try: return confere0()
    finally: m.pele = None
m.confere = confere
print('forros separados:', rv.separa_forro(m)); OL, NO = rv.pousa(m, cabeca, 58 * U, TOPO - 84 * U, .010)
MED = rv.medidas('caramundAdulto', OL, NO, .150, iris=[[255, 224, 110], [244, 176, 48], [150, 84, 20]], longe=4.4)
CARAS = rv.caras(dict(abre=.78, bravo=1.0, sorriso=.2), animado=dict(boca=.45), feliz=dict(boca=.2), bravo=dict(boca=0), assustado=dict(boca=.42), piscadinha=dict(boca=.12), ferido=dict(boca=.12))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cabeca, MED, CARAS) else 1)
