"""165 Conde da Ultima Hora refeito do zero pela ficha: corpo esguio, gola em leque, ombreiras de tres pontas, chevrons na frente e nas costas, capa inteira com barra em bicos, elmo em bico sobre um rosto lilas pequeno.
Medidas lidas na ficha com regua (1 ponto = .00248). Do 165_conde.py so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from feras import pano2
from couraca import veste, sino
from etrusco import tranca
from corpos import *
from cenas import *
from pele import Pele
from pipa import tom
from medidas import lamina
from lynx import saia_segue
from vivo import *
cor = lambda c: lambda t: t.cor(c).img
NE, NEE, PR, PRE, LI, LIE, RX, RXE, OSSO, TINTA, BOCA, GOELA, LING = map(c1, ('48434f', '2b2732', 'c4c3cc', '8b8994', 'ead9f4', 'c3a7da', '8a26ac', '581876', 'fff0d2', '100c16', '8c2444', '48101e', 'ec8494')); H = (0, 1, 0)
m = Mascote('Conde da Ultima Hora', (1024, 1024), 15000)
bipede(m, (0, .470, 0), (0, .530, 0), (0, .705, 0), (.090, .625, -.005), (.150, .515, -.005), (.195, .415, .010), (.046, .465, 0), (.065, .250, .012), (.072, .085, 0))
m.osso('espada', 'mao_D', (-.203, .385, .024)); m.osso('orelha', 'cabeca', (.036, .846, 0), True); m.osso('capa', 'tronco', (0, .445, -.100)); m.osso('saia', 'capa', (0, .280, -.190)); m.osso('aba', 'quadril', (.045, .480, .050), True)
# ---- corpo: cintura e canela finas, pata grande
p = Pele(m, 2300, .0085, .016)
p.gomo('tronco', [(0, .440, 0, .054, .044), (0, .485, 0, .058, .046), (0, .535, 0, .044, .038), (0, .585, 0, .064, .050), (0, .628, -.003, .084, .056), (0, .664, -.006, .054, .042), (0, .710, 0, .030, .032)], [('quadril', 0), ('tronco', 2), ('cabeca', 5)])
p.gomo('braco', [(.080, .634, -.005, .032, .036), (.120, .572, -.006, .025, .028), (.150, .515, -.005, .020, .022)], 'braco', .018); p.gomo('antebraco', [(.150, .515, -.005, .020, .022), (.170, .470, 0, .022, .024), (.195, .415, .010, .014, .016)], 'antebraco', .008)
p.gomo('mao', [(.195, .412, .010, .016, .019), (.203, .380, .014, .018, .027), (.205, .358, .016, .015, .025)], 'mao', .008)
for k in range(4): p.gomo('dedo', [(.205 + .002 * k, .360, .036 - .0135 * k, .0080), (.214, .334 - .004 * (k in (1, 2)), .040 - .0145 * k, .0074), (.206, .308 - .006 * (k in (1, 2)), .041 - .015 * k, .0030)], 'mao', .003)
p.gomo('dedo', [(.194, .388, .030, .0090), (.182, .364, .043, .0080), (.178, .340, .045, .0032)], 'mao', .004)
p.gomo('coxa', [(.044, .468, 0, .042, .046), (.054, .390, .008, .037, .042), (.062, .300, .013, .025, .030), (.065, .250, .012, .021, .026)], 'coxa', .02); p.gomo('canela', [(.065, .250, .012, .021, .026), (.069, .180, .001, .023, .028), (.072, .100, -.002, .0155, .019), (.072, .080, 0, .017, .021)], 'canela', .010)
p.gomo('pe', [(.073, .030, -.022, .023, .028), (.076, .042, .012, .028, .040), (.082, .032, .046, .034, .029)], 'pe', .010, frente=H)
for x0, x1, x2, z in ((.062, .062, .062, .150), (.084, .096, .108, .152), (.104, .128, .152, .122)): p.gomo('dedop', [(x0, .028, .046, .0155, .022), (x1, .027, z - .052, .0165, .022), (x2, .004, z, .0045, .0045)], 'pe', .003, frente=H)
p.gomo('juba', [(0, .728, -.018, .042, .034), (0, .690, .002, .060, .042), (0, .640, .030, .044, .030), (0, .600, .044, .026, .018)], 'tronco', .015)
def couro(t):
    a, y, z = abs(t.x), t.y, t.z; l = t.eh('juba', 'mao', 'dedo', 'pe', 'dedop') | (t.eh('tronco') & (y > .672)); l |= t.eh('coxa', 'canela') & (z > .012) & (abs(a - .065) < .021 * (1 - abs(y - .256) / .040)); l |= t.eh('braco') & (abs(y - .562) < .024) & (t.n[..., 2] > -.2)
    s = (t.oc > .50) | (t.n[..., 1] < -.45); t.cor(NE); t.cor(NEE, s); t.cor(LI, l); t.cor(LIE, l & s); return t.img
def pl(prata=.0042, base=NE, esc=NEE, onde='tudo', som=.70):
    """Chapa preta com fio de prata na beirada; onde='baixo' deixa o fio so na ultima linha."""
    def f(t):
        t.cor(base); t.cor(esc, (t.r > som) | (t.n[..., 1] < -.30)); b = t.beira < prata if onde == 'tudo' else (t.r > .91); t.cor(PR, b); t.cor(PRE, b & (t.u > .5)); t.cor(esc, t.u > .60); return t.img
    return f
# ---- costas: superficie comum dos chevrons e da capa
Yb, Rb, Db = (.40, .45, .50, .55, .60, .67), (.104, .090, .080, .080, .086, .092), (.152, .128, .104, .084, .068, .058)
def costa(x, y, f=0.): R, D = np.interp(y, Yb, Rb) + f, np.interp(y, Yb, Db) + f; g = np.arcsin(np.clip(x / R, -.98, .98)); return V(x, y, -D * np.cos(g))
def chevron(topo, base, f, osso='tronco'): full = lambda l: [(-x, y) for x, y in l[:0:-1]] + list(l); A, B = full(topo), full(base); chapa(m, osso, [[costa(x0 + (x1 - x0) * k, y0 + (y1 - y0) * k, f + .004 * k) for (x0, y0), (x1, y1) in zip(A, B)] for k in (0, .5, 1)], .007, pl(onde='baixo', som=2), (0, 0, -1), False)
X_ = lambda y, w=.066: [(0, y), (w * .38, y), (w * .68, y), (w * .84, y), (w, y)]
chevron(X_(.470), [(0, .408), (.028, .441), (.048, .462), (.055, .449), (.068, .466)], .010); chevron(X_(.515), [(0, .455), (.026, .483), (.044, .503), (.052, .490), (.066, .510)], .015); chevron(X_(.565), [(0, .500), (.026, .533), (.045, .557), (.053, .545), (.074, .575)], .019)
chevron([(0, .674), (.032, .674), (.058, .674), (.080, .672), (.100, .668)], [(0, .553), (.028, .588), (.050, .611), (.064, .595), (.106, .660)], .021)
# ---- capa inteira: um pano so, com barra em bicos; frente e verso com peso suave
def manto(m, linhas, juntas, frente, verso, esp=.007, dens=1.):
    """Pano (metade +X, espelhada sem emenda). linhas = grade [linha][coluna] do meio para fora; juntas = [(osso, y em que ele ja manda)]."""
    G = np.array(linhas, float); N = uni(np.cross(np.gradient(G, axis=1), np.gradient(G, axis=0))); N = N if (N @ V(.2, 0, -1)).sum() > 0 else -N; N[:, 0, 0] = 0; nomes = [o[0] for o in m.ossos]; J3 = [nomes.index(o) for o, _ in juntas]; ys = [y for _, y in juntas]
    W = np.stack([np.interp(-G[..., 1], [-y for y in ys], np.eye(3)[i]) for i in range(3)], -1); lar = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G, axis=1), axis=2).mean(0))]; com = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=2).mean(1))]
    for s, pinta in ((1, frente), (-1, verso)):
        A = G + N * (esp / 2 * s); k = []
        for i in range(len(G) - 1):
            for j in range(G.shape[1] - 1):
                for t in ([(i, j), (i, j + 1), (i + 1, j + 1)], [(i, j), (i + 1, j + 1), (i + 1, j)]): q = [A[c] for c in t]; k.append(t if np.cross(q[1] - q[0], q[2] - q[0]) @ N[i, j] * s > 0 else t[::-1])
        k = np.array(k); r, c = k[..., 0], k[..., 1]; m.pecas.append(dict(osso=juntas[0][0], carta=A[r, c], q=np.stack([lar[c], -com[r]], -1), J=np.broadcast_to(np.array(J3), r.shape + (3,)).copy(), W=np.round(W[r, c], 3), pinta=pinta, par=True, dens=dens, livre=False, pele=Plano()))
BARRA = [(0, .100, -.318), (.032, .150, -.306), (.064, .174, -.298), (.112, .158, -.294), (.150, .110, -.284), (.180, .058, -.268), (.206, .126, -.254), (.232, .152, -.236), (.260, .120, -.214), (.284, .056, -.188)]
PREGA = [.012, -.004, -.014, -.006, .006, .012, .0, -.004, .0, .002]; cols = []
for i, h in enumerate(BARRA):
    g = np.radians(104 * i / 9); q = lambda y: V(np.interp(y, Yb, Rb) * np.sin(g), y, -np.interp(y, Yb, Db) * np.cos(g)); c = q(.42); b = V(*h); meio = c * .42 + b * .58 + V(.004 * (i > 0), .0, -.022 if i < 6 else -.004); n = uni(V(np.sin(g), 0, -np.cos(g)))
    cols.append([*[q(y) for y in (.620, .540, .470)], *[x + n * PREGA[i] * f for x, f in zip(suave([c, meio, b], 3), (.1, .4, .7, 1, 1, .7, 0))]])
manto(m, [[c[r] for c in cols] for r in range(len(cols[0]))], [('tronco', .470), ('capa', .390), ('saia', .200)], lambda t: (t.cor(NE), t.cor(NEE, (abs(np.interp(t.u, np.linspace(0, 1, 10), PREGA)) > 9) | (np.interp(t.u, np.linspace(0, 1, 10), PREGA) < -.003)), t.img)[-1], lambda t: (t.cor(RX), t.cor(RXE, (np.interp(t.u, np.linspace(0, 1, 10), PREGA) > .004) | (t.v < .42)), t.img)[-1])
# ---- gola em leque: preta por fora, roxa por dentro, fio de prata
GB, GT = [(0, .664, -.062), (.040, .664, -.060), (.074, .664, -.048), (.090, .666, -.012)], [(0, .788, -.094), (.062, .779, -.104), (.116, .755, -.110), (.160, .722, -.098)]; GG = []
for k in (0, .5, 1): l = [V(*a) * (1 - k) + V(*b) * k + V(0, -.004, -.012) * np.sin(np.pi * k) - V(.010, 0, 0) * np.sin(np.pi * k) * (i == 3) for i, (a, b) in enumerate(zip(GB, GT))]; GG.append([q * V(-1, 1, 1) for q in l[:0:-1]] + l)
pano2(m, 'tronco', GG, .010, cor(NE), lambda t: (t.cor(RX), t.cor(RXE, (abs(t.c - .5) < .26) | (t.r < .3)), t.img)[-1], (0, 0, -1), False); friso(m, 'tronco', [*[l[0] for l in GG], *GG[2][1:], *[l[-1] for l in GG[1::-1]]], .0052, cor(PR), False, 5)
# ---- peito: chevrons de quilha, lapela roxa, cinto com rebites, bico e franja
for y, w, f in ((.462, .027, .008), (.492, .031, .010), (.520, .036, .012), (.550, .046, .014)): veste(m, p, 'tronco', [[(0, y + .034, .06), (w * .5, y + .044, .05), (w, y + .056, .04)], [(0, y, .06), (w * .5, y + .014, .05), (w, y + .028, .04)]], lambda r, c, f=f: f + .010 * (1 - c), .007, pl(onde='baixo', som=2))
def lapela(t): t.cor(RX); t.cor(RXE, t.c > .62); b = (t.c < .22) | (t.r > .90); t.cor(PR, b); t.cor(NEE, t.u > .60); return t.img
veste(m, p, 'tronco', [[(.106, .640, .03), (.070, .650, .05), (.036, .655, .06)], [(.094, .600, .04), (.066, .612, .05), (.034, .628, .06)], [(.040, .553, .05), (.034, .566, .05), (.028, .580, .05)]], .018, .008, lapela)
for s0, s1 in ((14, 100), (96, 178)): chapa(m, 'quadril', [[((.062 + d) * np.sin(g), y + .012 * np.sin(g), (.050 + d) * np.cos(g)) for g in np.radians(np.linspace(s0, s1, 6))] for y, d in ((.506, .0), (.490, .006), (.474, .002))], .007, lambda t: (t.cor(NE), t.cor(PR, abs(t.r - .5) > .30), t.cor(NEE, t.u > .6), t.img)[-1], (1, 0, .3))
m.tubo('quadril', [(.029, .492, z, r, r) for z, r in ((.050, .0135), (.060, .0135), (.064, .0095))], lambda t: (t.cor(PR), t.cor(PRE, t.y < .487), t.img)[-1], 8, H, True)
lamina(m, 'quadril', [(0, .486, .058, .020), (0, .450, .062, .015), (0, .378, .058, .001)], .007, pl(), (0, 0, 1), .006, False); lamina(m, 'quadril', [(.018, .480, .054, .013), (.020, .448, .057, .011), (.017, .398, .054, .001)], .006, pl(0), (.2, 0, 1), .004)
# abas do quadril e as duas caudas compridas da casaca, que abrem na diagonal
lamina(m, 'quadril', [(.044, .482, .046, .015), (.074, .450, .046, .021), (.122, .396, .030, .001)], .008, pl(), (.5, .2, 1), .008); lamina(m, 'quadril', [(.058, .482, -.018, .018), (.082, .452, -.024, .022), (.112, .408, -.030, .001)], .008, pl(), (1, .2, -.4), .008)
DE, FO = [(.032, .484, .052), (.064, .400, .060), (.104, .300, .058), (.136, .200, .042), (.150, .096, .014)], [(.058, .486, .042), (.100, .396, .046), (.140, .296, .040), (.164, .200, .026), (.153, .094, .012)]
DE, FO = suave(DE, 2), suave(FO, 2); ab = [[V(*a), (V(*a) + V(*b)) / 2 + V(0, 0, .008 * np.linalg.norm(a - b) / .06), V(*b)] for a, b in zip(DE, FO)]; pano2(m, 'aba', ab, .009, lambda t: (t.cor(NE), t.cor(NEE, t.c < .5), t.cor(PR, np.minimum(t.c, 1 - t.c) < .11), t.img)[-1], cor(RXE), (.2, 0, 1))
# ---- ombreiras: tres folhas que terminam em ponta para fora e para tras
def ombro(R0, y0, R1, y1, R2, y2, f=.008):
    C = V(.088, 0, -.006); an = np.array([-92, -72, -50, -26, 0, 26, 52, 80.]); bico = np.array([.1, .80, .16, .20, 1, .20, .06, 0]); G = []
    for k in (0, .5, 1): G.append([C + V(np.cos(np.radians(a)) * r, y, np.sin(np.radians(a)) * r * .98) for a, b in zip(an, bico) for r, y in [(R0 + ((R1 + (R2 - R1) * b) - R0) * k, y0 + ((y1 + (y2 - y1) * b) - y0) * k + .010 * np.sin(np.pi * k))]])
    return chapa(m, 'braco', G, f, pl(onde='baixo', som=.55), (.7, 1, 0))
ombro(.034, .612, .050, .576, .094, .546); ombro(.030, .640, .056, .612, .106, .588); ombro(.004, .672, .052, .646, .100, .676)
lamina(m, 'braco', [(.092, .622, .046, .012), (.094, .592, .055, .013), (.092, .546, .046, .001)], .007, pl(), (.2, 0, 1), .006); bola(m, 'braco', (.091, .628, .058), .0105, lambda t: (t.cor(PR), t.cor(PRE, t.y < .625), t.img)[-1], True, 8)
# ---- manoplas e grevas: boca larga, meio fino, punho que abre
def ferro(t): t.cor(NE); t.cor(NEE, (t.c < .20) | (t.c > .80)); t.cor(PR, (t.r < .11) | (t.r > .91) | ((abs(t.c - .5) < .022) & (t.r < .80))); t.cor(NEE, t.u > .60); return t.img
def manopla(a, b, rs):
    a, b = V(*a), V(*b); w = uni(b - a); u = uni(V(0, 0, 1) - w * w[2]); v = np.cross(w, u); v = v if v[0] > 0 else -v; th = np.radians(np.linspace(-178, 178, 11)) + np.pi / 4
    chapa(m, 'antebraco', [[a + (b - a) * k + (v * np.sin(h) + u * np.cos(h)) * r - w * bi * max(0, np.cos(h - np.pi / 4)) for h in th] for k, r, bi in rs], .008, ferro, (1, 0, .4))
manopla((.150, .515, -.005), (.195, .415, .010), ((-.04, .031, .022), (.16, .0285, .008), (.55, .0225, 0), (.86, .0175, 0), (.98, .0265, .010)))
sino(m, 'canela', [(.066, .200, .014, .041, .044, -.032), (.067, .172, .010, .035, .042, -.012), (.070, .128, .002, .0215, .029), (.072, .100, 0, .0180, .024), (.072, .080, 0, .027, .034, -.010)], .008, ferro, (-178, 182), 12, True, (0, 0, 1))
lamina(m, 'canela', [(.066, .176, .052, .015), (.066, .206, .066, .015), (.066, .242, .090, .001)], .008, pl(), (0, .3, 1), .007); lamina(m, 'canela', [(.092, .186, .006, .013), (.104, .206, -.004, .012), (.110, .238, -.018, .001)], .007, pl(), (1, 0, .3), .005)
# ---- cabeca: medida na ficha e aumentada em volta do pescoco
KH, PH = 1.12, V(0, .705, 0); h = lambda x, y, z: tuple((V(x, y, z) - PH) * KH + PH); hs = lambda L: [(*h(*q[:3]), *[r * KH for r in q[3:]]) for q in L]
AN = [(-.040, [(0, .775), (.010, .773), (.018, .767), (.021, .758), (.020, .748), (.015, .739), (.007, .734), (0, .733)]), (-.028, [(0, .794), (.018, .790), (.030, .777), (.034, .761), (.032, .745), (.024, .732), (.012, .726), (0, .724)]), (-.006, [(0, .807), (.018, .802), (.033, .786), (.039, .766), (.037, .747), (.029, .731), (.014, .722), (0, .720)]),
    (.016, [(0, .806), (.014, .800), (.029, .783), (.038, .763), (.035, .744), (.026, .729), (.013, .720), (0, .718)]), (.034, [(0, .794), (.010, .787), (.022, .771), (.0345, .754), (.0335, .739), (.024, .727), (.010, .7185), (0, .717)]), (.048, [(0, .776), (.007, .770), (.0170, .758), (.0285, .746), (.0275, .735), (.0190, .725), (.008, .7175), (0, .716)]),
    (.059, [(0, .755), (.0045, .751), (.0095, .744), (.0195, .737), (.0190, .7295), (.0130, .722), (.005, .717), (0, .716)]), (.067, [(0, .737), (.0024, .7355), (.0055, .732), (.0090, .7285), (.0088, .7245), (.0060, .720), (.0026, .7175), (0, .717)]), (.071, [(0, .7255), (.0008, .725), (.0014, .7245), (.0018, .7238), (.0018, .7228), (.0014, .7218), (.0008, .7212), (0, .721)])]
BICO = ([0, .004, .012, .024, .036, .050], [.7215, .7240, .7305, .7400, .7500, .760]); OV = []
def cabeca(t):
    a, y, z = ((abs(t.x), t.y, t.z) - PH[:, None, None]) / KH + PH[:, None, None]; b = np.interp(a, *BICO); t.cor(LI); t.cor(LIE, (y < b - .016) & (z < .040)); t.cor(NE, y > b); t.cor(NEE, (y > b) & (y < b + .0035)); f = (t.n[..., 1] < -.55) & (y < .7215) & (z > .038) & (z < .058); t.cor(BOCA, f); t.cor(GOELA, f & (z < .042))
    if OV: d = np.stack([abs(t.x), t.y, t.z], -1) - OV[0]; u, v = d @ OV[2], d @ OV[3]; t.cor(TINTA, (abs(d @ OV[1]) < .02) & poli(u, v, [(-.0215, -.0060), (-.0110, .0080), (.0050, .0115), (.0165, .0095), (.0290, .0120), (.0190, -.0015), (.0080, -.0085), (-.0080, -.0085)]))
    return t.img
molde(m, 'cabeca', [[(0, .755, -.047)] * 8] + [[h(x, y, z) for x, y in q] for z, q in AN] + [[h(0, .7235, .0725)] * 8], cabeca, 3.6); m.pecas[-1]['solido'] = True; m.pecas[-1]['espelho'] = True
m.osso('queixo', 'cabeca', h(0, .722, .012))
def queixo(t): y = (t.y - PH[1]) / KH + PH[1]; z = t.z / KH; f = (t.u < .40) & (z < .055) & (z > .036); t.cor(LI); t.cor(LIE, (y < .7085) & (z < .044)); t.cor(TINTA, ~f & (t.u < .47) & (z > .036)); t.cor(LING, f); t.cor(GOELA, f & (z < .030)); return t.img
molde(m, 'queixo', [[h(*q) for q in l] for l in ([(0, .7190, .008)] * 6, [(0, .7185, .014), (.010, .7185, .014), (.0200, .7225, .014), (.0185, .7130, .014), (.010, .7080, .014), (0, .7065, .014)], [(0, .7170, .034), (.008, .7170, .034), (.0185, .7225, .034), (.0150, .7105, .034), (.007, .7045, .034), (0, .7030, .034)], [(0, .7155, .048), (.006, .7155, .048), (.0145, .7215, .048), (.0110, .7090, .048), (.005, .7020, .048), (0, .7000, .048)], [(0, .7155, .058), (.0040, .7175, .058), (.0090, .7205, .058), (.0062, .7095, .058), (.0025, .7045, .058), (0, .7025, .058)], [(0, .7175, .0650)] * 6)], queixo, 3.); m.pecas[-1]['solido'] = True
# laminas do elmo: sobrancelha que sai do bico, pontas para tras e crista
el = lambda t: (t.cor(NE), t.cor(NEE, t.c < .5), t.img)[-1]; elm = lambda t: (t.cor(NE), t.cor(NEE, t.n[..., 1] < -.2), t.img)[-1]
E_ = lambda q, o, d=.007, par=True, f=el, e=.007: lamina(m, 'cabeca', hs(q), e, f, o, d, par)
E_([(.005, .7420, .0600, .0040), (.021, .7560, .0470, .0085), (.037, .7680, .0250, .0115), (.058, .7790, -.018, .0100), (.090, .7960, -.072, .001)], (.55, .35, .8), .006); E_([(.034, .7500, .0200, .0080), (.050, .7580, -.006, .0110), (.088, .7700, -.066, .001)], (.8, .1, .5), .006); E_([(.026, .784, .014, .009), (.044, .800, -.012, .010), (.060, .826, -.044, .001)], (.6, .4, .5), .006)
E_([(0, .752, .0560, .0050), (0, .780, .0420, .0120), (0, .808, .0200, .0130), (0, .846, -.014, .001)], (0, .4, 1), .012, False, elm); E_([(.010, .792, .026, .007), (.014, .814, .006, .008), (.018, .838, -.022, .001)], (.4, .4, 1), .006)
# chifres claros, juntas de prata e orelhas de pano
a0, a1, a2, a3 = V(*h(.032, .826, .002)), V(.060, .930, -.092), V(.090, .974, -.225), V(.128, 1.016, -.376); m.tubo('cabeca', [(*h(.016, .768, .036), .006, .006), (*h(.022, .790, .024), .0135, .012), (*(a0 + V(0, .004, 0)), .0100, .0100)], lambda t: (t.cor(LI), t.cor(LIE, t.u > .55), t.img)[-1], 7, par=True)
pr = lambda t: (t.cor(PR), t.cor(PRE, t.u > .55), t.img)[-1]
for a, b, r in ((a0, a1, .0082), (a1, a2, .0076), (a2, a3, .0070)): friso(m, 'orelha', [a, b], r, pr, True, 6)
for q, r in ((a0, .0135), (a1, .0135), (a2, .0120)): bola(m, 'orelha', q, r, pr, True, 8)
m.cone('orelha', tuple(a3 - uni(a3 - a2) * .006), tuple(a3 + uni(a3 - a2) * .034), .0115, pr, 6, True)
L_ = [a0 + V(.006, -.012, -.016), V(.050, .846, -.062), V(.066, .860, -.110), V(.112, .884, -.245), a3 + V(0, -.004, .004)]; T_ = [a0, (a0 + a1) / 2, a1, a2, a3]; asa = lambda t: (t.cor(RXE), t.cor(RX, (t.r > .52) & (t.c > .28 + .5 * (t.r - .52))), t.img)[-1]
chapa(m, 'orelha', [[a * (1 - f) + b * f + V(.010, 0, 0) * np.sin(np.pi * f) for f in (0, .5, 1)] for a, b in zip(T_, L_)], .006, asa, (1, 0, .2), True, 1.2)
# ---- juba: poucas mechas grossas em S, com a ponta virada
def mecha_(t):
    """Sombra em foice do lado de baixo (coluna 1 = lado de dentro) e na raiz, como na ficha."""
    t.cor(LI); t.cor(LIE, (t.c > .80 - .26 * np.sin(np.pi * np.clip(t.r * 1.15, 0, 1))) | (t.r < .13 + .10 * t.c) | (t.u > .60)); return t.img
def cacho(q, w, par=True, frente=(0, 0, 1), osso='cabeca'):
    P = suave(q, 3 if len(q) < 5 else 2); W = np.interp(np.linspace(0, 1, len(P)), [0, .16, .36, .60, .82, 1], [.62, .96, 1, .70, .32, 0]) * w; lamina(m, osso, [(*map(float, x), max(float(k), .001)) for x, k in zip(P, W)], .013, mecha_, frente, .013, par)
for q, w, f in (([(.016, .756, -.030), (.036, .752, -.056), (.060, .740, -.070), (.084, .738, -.078)], .019, (.3, .8, -.6)), ([(.026, .752, -.006), (.058, .756, -.022), (.086, .740, -.036), (.106, .732, -.046), (.128, .736, -.056)], .017, (.2, .6, 1)), ([(.028, .738, .006), (.064, .736, .004), (.094, .712, -.004), (.118, .700, -.012), (.144, .704, -.022)], .019, (.2, .4, 1)),
    ([(.024, .722, .018), (.064, .712, .024), (.096, .680, .024), (.120, .660, .016), (.150, .658, .002)], .024, (.2, .3, 1)), ([(.018, .712, .028), (.054, .692, .052), (.070, .650, .060), (.082, .616, .060), (.108, .592, .046)], .027, (.3, .2, 1)), ([(.004, .706, .036), (.034, .676, .070), (.032, .630, .084), (.042, .588, .084), (.068, .552, .068)], .028, (.2, .1, 1))): cacho(q, w, True, f)
cacho([(.004, .702, .038), (-.016, .660, .086), (.012, .612, .102), (-.004, .568, .098), (.012, .524, .080)], .027, False)
# ---- rabiola trancada com tres lacos, do lado da espada, como na ficha
R = [V(-.055, .452, -.020), V(-.115, .404, -.060), V(-.185, .386, -.120), V(-.242, .418, -.180), V(-.268, .480, -.225), V(-.288, .565, -.248), V(-.286, .630, -.254), V(-.268, .686, -.250)]; ks = (0, 2, 4, 7)
for i, (a, b) in enumerate(zip(ks, ks[1:])): m.osso(f'cauda{i + 1}', 'quadril' if i == 0 else f'cauda{i}', R[a]); tranca(m, f'cauda{i + 1}', [tuple(q) for q in R[a:b + 1]], .0105, lambda t: (t.cor(NE), t.cor(NEE, t.u > .5), t.img)[-1])
def laco(o, c, k, g):
    l, a, c = V(np.cos(g), np.sin(g), 0), V(-np.sin(g), np.cos(g), 0), V(*c)
    for s in (1, -1): chapa(m, o, [[c + l * s * k * u + a * w * k * q + V(0, 0, .20 * k * np.sin(np.pi * u) * (1 - abs(q))) for q in (-1, 0, 1)] for u, w in ((.08, .14), (.55, .44), (1.0, .56))], k * .16, lambda t: (t.cor(RX), t.cor(RXE, t.r < .42), t.img)[-1], (0, 0, 1), False)
    m.tubo(o, [(*(c + a * d), .0125, .0125) for d in (-.016, .016)], cor(PR), 6, livre=True)
laco('cauda3', R[7], .056, -.30); laco('cauda3', R[5], .056, 0); laco('cauda2', R[4] - V(0, .012, 0), .056, -.25)
# ---- relogio-espada
K0, KT = V(-.203, .385, .024), V(-.302, .040, .030); D = uni(KT - K0); W = uni(np.cross(D, V(0, 0, 1))); Z_ = np.cross(W, D); Z_ = Z_ if Z_[2] > 0 else -Z_; q = lambda s, w=0., z=0.: K0 + D * s + W * w + Z_ * z; CR = q(.056, 0, .012); rr = .047
def face(t):
    x, y = (t.p - CR) @ W, -((t.p - CR) @ D); d = np.hypot(x, y); a = np.arctan2(x, y); t.cor(OSSO); t.cor(TINTA, (d > rr * .58) & (d < rr * .82) & (abs(((a / (2 * np.pi) * 4 + .5) % 1) - .5) < .05))
    for g, c in ((-.95, .42), (.85, .62)): u = x * np.sin(g) + y * np.cos(g); t.cor(TINTA, (abs(x * np.cos(g) - y * np.sin(g)) < .0028) & (u > -.004) & (u < rr * c))
    t.cor(TINTA, d < .0050); return t.img
th = np.arange(12) * np.pi / 6; disc = lambda z: [CR + (W * np.sin(g) + D * np.cos(g)) * rr * .93 + Z_ * z for g in th]; m.placa('espada', disc(.011), face, livre=True, dens=1.8); m.placa('espada', disc(-.011), cor(PRE), olha=(0, 0, -1), livre=True)
m.tubo('espada', [(*(CR + Z_ * z), r, r) for z, r in ((-.012, rr * .90), (-.010, rr * 1.10), (.010, rr * 1.10), (.012, rr * .90))], pr, 12, tuple(D), tampa=False, livre=True, tang=[tuple(Z_)] * 4); friso(m, 'espada', [CR - D * (rr + .012) + (W * np.sin(g) - D * np.cos(g)) * .013 for g in np.arange(7) * 2 * np.pi / 7], .0038, pr, False, 4, True); bola(m, 'espada', CR - D * (rr + .004), .0100, pr, n=6)
def lam(t): t.cor(PR); t.cor(PRE, t.c > .5); t.cor(RX, t.r > .80); t.cor(RXE, (t.r > .80) & (t.c > .5)); return t.img
for z in (1, -1): chapa(m, 'espada', [[q(s, -w, .010), q(s, 0, .010 + z * g), q(s, w, .010)] for s, w, g in ((.098, .012, .009), (.120, .024, .011), (.142, .015, .010), (.250, .0155, .009), (.292, .011, .008), (.306, .0205, .009), (.382, .001, .001))], .004, lam, (0, 0, z), False)
p.faz(couro, [((.205, .360, .02), .05, 1.6)])
# ---- animacoes do original
src = open(AQUI + '/165_conde.py', encoding='utf8').read(); exec(compile(src[src.index('esp = lambda pose'):src.index("if __name__")], 'anim', 'exec'), globals()); saia_segue(m, lado=('aba',), folga=4.)
rv.margem(m); ox, oy, _ = h(.0200, .7305, 0); OC, NO = rv.pousa(m, cabeca, ox, oy, .006); NO = uni(NO * V(.75, .4, 1)); GIRO = 36; OV[:] = [OC, NO, *eixos(NO, GIRO)]
pinta, KO, OLHO = amendoa(m, 'cabeca', OC, NO, .0150, .0062, GIRO, 'e8301c', '5e586a', '100c16')
MED = rv.medidas('conde', OC, NO, KO, iris=[[255, 96, 60], [230, 44, 26], [140, 14, 16]], longe=4.6); MED['olho'] = OLHO
CARAS = rv.caras(dict(abre=1.45, bravo=.75, pupila=.5, boca=0), feliz=dict(boca=.3), animado=dict(abre=1.9, pupila=.7, boca=.6), bravo=dict(abre=1.4, bravo=.9, boca=.6, pupila=.45), assustado=dict(boca=.45, abre=2.4, pupila=.4), dormindo=dict(arco=.35), desconfiado=dict(olharX=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
