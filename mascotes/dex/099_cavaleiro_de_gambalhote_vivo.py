"""099 Cavaleiro de Gambalhote refeito do zero: 8 cabecas de altura, ombro largo, cintura fina e perna longa; elmo de gamba com olhos vivos sobre um rosto humano que abre a boca.
Silhueta em quatro contrastes: ombreira de penas teal so de um lado, escamas do quadril em ponta, panos longos rasgados e a pipa viva por cima. Medidas da ficha: X = 1 ponto na horizontal, Y(ponto) = altura (pernas 15% mais longas).
Do 099_cavaleiro_de_gambalhote.py so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv, boca_humana as bh
from lowpoly import Mascote, V, rampa, uni
from gamba import *
from couraca import veste
from cenas import *
from pele import Pele
from gamba_vivo import orelha
c1 = lambda h: rampa(h); cor = lambda c: lambda t: t.cor(c).img
ESC, ESCE, ESCC, FUNDO, FUNDOE, OU, OUE, TL, TLE, TLC, CO, COE, CRM, CRME, COURO, COUROE, TINTA_, PELE_, PELEE, AMB, BOCA, LING, DENTE = map(c1, ('544a5c', '3a3142', '74687c', '2f2736', '221c28', 'f2a838', 'c07a20', '14868a', '0c5e66', '36aaa8', 'f8786c', 'cc5652', 'fcefd8', 'e0c49e', '6a4238', '4a2c28', '140e16', 'eeb488', 'c4805c', 'f0a02c', '54141e', 'd8707c', 'fff6ea'))
X = .0029; Y = lambda p: (443 - p) * .003335 if p > 280 else .5436 + (280 - p) * X
m = Mascote('CavaleiroGambalhote', (1024, 1024), 10000); H = (0, 1, 0)
bipede(m, (0, .572, 0), (0, .668, 0), (0, .872, 0), (.118, .828, -.006), (.158, .683, -.008), (.240, .572, .012), (.050, .575, 0), (.069, .377, .006), (.080, .098, -.014))
m.osso('orelha', 'cabeca', (.056, .990, 0), True); m.osso('aba', 'quadril', (.088, .610, -.015), True); m.osso('pipa', 'tronco', (0, 1.205, -.030)); m.osso('orelhap', 'pipa', (.085, 1.265, -.045), True)
# ---- malha escura por baixo: peito aberto, cintura fina, coxa cheia, joelho fino, panturrilha para tras
p = Pele(m, 1800, .0105, .020)
p.gomo('tronco', [(0, .530, 0, .066, .054), (0, .588, 0, .074, .058), (0, .655, 0, .051, .044), (0, .705, .003, .056, .046), (0, .770, .008, .094, .065), (0, .816, .002, .112, .063), (0, .848, -.006, .070, .044), (0, .872, -.002, .033, .034), (0, .892, .000, .030, .031)], [('quadril', 0), ('tronco', 2), ('cabeca', 7)])
p.gomo('peito', [(.046, .790, .046, .046, .030)], 'tronco', .02)
p.gomo('braco', [(.100, .828, -.006, .044, .046), (.128, .782, -.008, .042, .046), (.148, .724, -.010, .033, .037), (.158, .683, -.008, .027, .030)], 'braco'); p.gomo('antebraco', [(.158, .683, -.008, .027, .030), (.184, .648, -.002, .034, .037), (.240, .572, .012, .018, .020)], 'antebraco', .012); p.gomo('mao', [(.243, .566, .013, .018, .026), (.256, .530, .019, .017, .034)], 'mao', .010)
p.gomo('coxa', [(.046, .588, 0, .046, .056), (.057, .500, .010, .043, .054), (.065, .420, .012, .033, .040), (.069, .377, .008, .028, .034)], 'coxa'); p.gomo('canela', [(.069, .377, .006, .028, .034), (.075, .300, -.014, .039, .047), (.079, .195, -.014, .027, .032), (.080, .105, -.014, .024, .027)], 'canela', .012)
def malha(t): t.cor(FUNDO); t.cor(FUNDOE, (t.oc > .45) | (t.n[..., 1] < -.35)); t.cor(ESC, t.eh('braco') & (t.n[..., 0] > .15) & (t.n[..., 2] > -.2) & (t.s > .3)); t.cor(ESC, t.eh('canela') & (t.n[..., 2] > .25) & (t.y < .25)); t.cor(ESCC, t.eh('canela') & (abs(t.x - .079) < .005) & (t.n[..., 2] > .3) & (t.y < .235)); return t.img
def pl(base=ESC, esc=ESCE, claro=ESCC, ouro=0., som=.74):
    """Chapa chapada em tres tons: corpo, sombra embaixo e fio claro na quina; ouro = largura do debrum."""
    def f(t):
        t.cor(base); t.cor(esc, (t.r > som) | (t.n[..., 1] < -.30)); t.cor(claro, t.beira < .0034)
        if ouro: t.cor(OU, t.beira < ouro); t.cor(OUE, (t.beira < ouro) & (t.r > .5) & (t.beira > ouro * .62))
        t.cor(FUNDOE if base is not TL else TLE, t.u > .60); return t.img
    return f
def volta(c, rx, rz, y, gs, dy=lambda g: 0., dr=lambda g: 0.): return [(c[0] + (rx + dr(g)) * np.sin(np.radians(g)), y + dy(g), c[1] + (rz + dr(g)) * np.cos(np.radians(g))) for g in gs]
sino_ = lambda g, c, l: np.exp(-((g - c) / l) ** 2)
# ---- gola alta que abre para a frente
G = [[(r * np.sin(q), y - .012 * max(0, np.cos(q)), -.006 + rz * np.cos(q)) for q in np.radians(np.linspace(g0, 180, 9))] for r, rz, y, g0 in ((.056, .050, .838, 16), (.058, .052, .870, 26), (.078, .068, .918, 38))]; chapa(m, 'tronco', G, .008, pl(), (0, .4, 1)); friso(m, 'tronco', [*[l[0] for l in G], *G[2][1:]], .0062, cor(OU), True, 5)
# ---- couraca: losango creme em quilha, asas do peito, barriga em bico, costas em V
veste(m, p, 'tronco', [[(0, .846, .05), (.012, .846, .05), (.022, .844, .05)], [(0, .798, .07), (.030, .798, .07), (.054, .796, .06)], [(0, .745, .06), (.014, .747, .06), (.026, .750, .06)], [(0, .688, .05), (.003, .692, .05), (.006, .696, .05)]], lambda r, c: .014 + .012 * (1 - c), .008, lambda t: (t.cor(CRM), t.cor(CRME, (t.r > .72) | (abs(t.x) < .0022)), t.img)[-1])
veste(m, p, 'tronco', [[(.022, .848, .05), (.062, .846, .03), (.096, .834, .0)], [(.058, .800, .07), (.086, .800, .05), (.112, .786, -.005)], [(.030, .748, .06), (.064, .752, .05), (.092, .752, -.005)], [(.006, .690, .05), (.036, .704, .04), (.066, .716, -.005)]], lambda r, c: .016 + .014 * np.sin(np.pi * min(1, r * 1.3)), .010, pl())
veste(m, p, 'tronco', [[(0, .716, .05), (.034, .726, .04), (.064, .738, .0)], [(0, .668, .05), (.034, .676, .04), (.060, .688, .0)]], .010, .008, pl(FUNDO, FUNDOE, ESC))
veste(m, p, 'tronco', [[(0, .852, -.05), (.052, .850, -.05), (.098, .834, -.02)], [(0, .800, -.06), (.058, .806, -.06), (.112, .790, -.02)], [(0, .722, -.05), (.034, .748, -.05), (.090, .768, -.02)]], .016, .010, pl(), (0, 0, -1)); veste(m, p, 'tronco', [[(0, .742, -.05), (.040, .748, -.05), (.078, .752, -.02)], [(0, .672, -.05), (.034, .682, -.05), (.060, .690, -.02)]], .010, .008, pl(FUNDO, FUNDOE, ESC), (0, 0, -1))
C = [V(.100, .872, .046), *p.pousa([(.052, .826, .07)], .044), *p.pousa([(0, .784, .08)], .040), *p.pousa([(.032, .742, .07), (.060, .704, .04)], .030)]; friso(m, 'tronco', C, .0075, cor(OU), True, 6)
no_flor(m, 'tronco', C[2] + V(0, 0, .004), .0128, .0112, cor(CO), k=5); no_flor(m, 'tronco', (.102, .880, .046), .0118, .0102, cor(CO), (.2, .5, 1), True, 5)
# ---- ombreiras em pena: tres camadas teal na direita, duas escuras na esquerda
OMB = [[(.070, .846, .052), (.076, .874, .026), (.078, .884, -.006), (.076, .874, -.040), (.070, .846, -.066)], [(.108, .824, .074), (.136, .862, .038), (.146, .872, -.006), (.136, .862, -.052), (.108, .824, -.088)], [(.112, .774, .076), (.172, .818, .044), (.250, .796, -.010), (.172, .818, -.060), (.112, .774, -.090)]]
for o, s, f in (('braco_D', -1, pl(TL, TLE, TLC, .0068, .84)), ('braco_E', 1, pl())):
    for j in (2, 1, 0) if s < 0 else (1, 0):
        L = [[(x - .009 * j, y - .043 * j + .006 * (j > 1), z * (1 - .07 * j)) for x, y, z in l] for l in OMB[j > 0:]]; chapa(m, o, [[(x * s, y, z) for x, y, z in l] for l in L], .009, f, (.6 * s, 1, 0), False, 1.1)
# ---- argolas coral, manopla em sino com debrum e ponta no cotovelo, pulseira, luva
def eixo(a, b, t, r, r2=None): return (*(V(*a) * (1 - t) + V(*b) * t), r, r2 or r)
B0, B1, A0, A1 = (.128, .782, -.008), (.158, .683, -.008), (.158, .683, -.008), (.240, .572, .012)
for k in (.60, .80): m.tubo('braco', [eixo(B0, B1, k + d, r, r * 1.08) for d, r in ((-.075, .034), (-.05, .042), (.05, .042), (.075, .034))], cor(CO), 10, par=True, tampa=False)
m.tubo('antebraco', [eixo(A0, A1, *q) for q in ((.16, .034), (.10, .056, .060), (.20, .054, .058), (.52, .042, .045), (.86, .030, .032), (.90, .020))], lambda t: (t.cor(ESC), t.cor(ESCC, (t.u < .30) & (t.v > .3)), t.cor(ESCE, t.u > .62), t.cor(OU, (t.v < .36) & (t.v > .10)), t.cor(OUE, (t.v < .36) & (t.v > .10) & (t.u > .6)), t.img)[-1], 10, par=True, tampa=False)
lamina(m, 'antebraco', [(.186, .660, -.034, .018), (.204, .698, -.056, .014), (.212, .738, -.070, .002)], .009, pl(ESC, ESCE, OU), (.7, 0, -.6), .010, True)
m.tubo('antebraco', [eixo(A0, A1, *q) for q in ((.90, .026), (.915, .036), (.975, .036), (.99, .026))], cor(OU), 10, par=True, tampa=False)
for z, c, a in ((-.010, .062, -.16), (.008, .074, -.05), (.026, .072, .06), (.042, .056, .18)): b = V(.257, .520, z); d = uni(V(.30, -.94, a)); m.tubo('mao', [(*b, .0092, .0092), (*(b + d * c * .5 + V(.006, 0, 0)), .0092, .0092), (*(b + d * c), .0040, .0040)], cor(FUNDO), 6, par=True, tampa=False)
m.tubo('mao', [(.244, .552, .036, .0092, .0092), (.234, .522, .060, .0088, .0088), (.232, .494, .068, .0036, .0036)], cor(FUNDO), 6, par=True, tampa=False)
# ---- cintos cruzados e fivela
gs = np.linspace(0, 180, 9)
def cinto(t): t.cor(COURO); t.cor(COUROE, t.r > .62); return t.img
chapa(m, 'quadril', [volta((0, 0), .060, .052, .684, gs), volta((0, 0), .068, .058, .652, gs)], .008, cinto)
chapa(m, 'quadril', [[(x, y0 + .16 * x, .012 + .064 * np.sqrt(1 - (x / .090) ** 2)) for x in np.linspace(-.076, .076, 9)] for y0 in (.670, .638)], .008, cinto, (0, 0, 1), False)
chapa(m, 'quadril', [[(-.030, .676, .082), (-.014, .678, .084)], [(-.032, .632, .084), (-.016, .634, .086)]], .010, cor(OU), (0, 0, 1), False)
# ---- quadril: escamas em ponta que abrem para fora, tapa-coxa, saia em V atras
# as beiradas descem em diagonal do meio para fora e terminam em bico
bico_ = lambda a, b: (lambda g: np.interp(g, [a, 82, b], [0, 1, .30])); gl = np.array([10, 28, 48, 66, 82, 100, 122, 146.])
def escama(osso, c, rx, rz, y0, y1, desce, abre, gs):
    k = bico_(gs[0], gs[-1]); ponta = lambda g: np.exp(-((g - 82) / 20) ** 2); chapa(m, osso, [volta(c, rx, rz, y0, gs, lambda g: -.25 * desce * k(g)), volta(c, rx + .008, rz + .008, (y0 + y1) / 2, gs, lambda g: -.62 * desce * k(g), lambda g: .35 * abre * ponta(g)), volta(c, rx + .012, rz + .012, y1, gs, lambda g: -desce * k(g), lambda g: abre * ponta(g))], .009, pl(), (.8, 0, .6))
escama('quadril', (0, 0), .077, .066, .640, .592, .070, .026, gl); escama('quadril', (0, 0), .064, .060, .668, .632, .044, .020, gl)
for rx, rz, y0, y1, bico in ((.092, .076, .582, .528, .030), (.080, .066, .626, .586, .026), (.070, .060, .660, .632, .020)): gt = np.linspace(128, 180, 5); chapa(m, 'quadril', [volta((0, -.004), rx, rz, y0, gt), volta((0, -.004), rx + .012, rz + .012, y1, gt, lambda g: -bico * (g - 128) / 52)], .009, pl(), (0, 0, -1))
veste(m, p, 'quadril', [[(0, .645, .06), (.018, .645, .06), (.034, .643, .05)], [(0, .592, .06), (.016, .598, .06), (.030, .606, .05)], [(0, .526, .06), (.003, .534, .06), (.006, .542, .05)]], .012, .008, pl(ESCC, ESC, ESCC))
gc = np.array([-40, -14, 14, 38, 60, 82, 104, 130, 156.])
for cx, r, rz, y0, y1, desce in ((.064, .037, .046, .500, .474, .050), (.057, .044, .056, .568, .530, .058)): escama('coxa', (cx, .010), r, rz, y0, y1, desce, .018, gc)
# ---- panos longos e rasgados: teal na direita, coral na esquerda
def pano(b, e):
    def f(t): o = np.sin(t.c * 17 + 2.2 * t.r); t.cor(b); t.cor(e, (o < -.35) | (t.r < .10)); t.cor(e, t.u > .60); return t.img
    return f
K_ = [0, .14, .27, .40, .55, .69, .82, .91, 1.]; F_ = [.66, .84, .62, 1.10, .74, .92, .66, .84, .70]
def dobra(k, t, s): return V(s * (.082 + t ** .85 * (.030 + .172 * k)), .612 - .455 * t, .034 - .080 * (1 - k) * (1 - .3 * t) - .110 * t ** 1.2 + .020 * np.sin(k * 15) * min(1, 1.6 * t))
for s, o, f in ((-1, 'aba_D', pano(TL, TLE)), (1, 'aba_E', pano(CO, COE))): chapa(m, o, [[dobra(k, q * fk, s) for k, fk in zip(K_, F_)] for q in (0, .22, .48, .76, 1.)], .006, f, (s, 0, .4), False, 1.1)
# ---- pernas: joelheira de debrum dourado, faixa em diagonal, greva com quilha, punho da bota
gk = np.linspace(-84, 84, 7); pico = lambda h: (lambda g: h * (1 - abs(g) / 84))
chapa(m, 'canela', [volta((.069, .008), .034, .042, .374, gk, pico(.052)), volta((.070, .008), .043, .058, .352, gk, pico(.016)), volta((.071, .004), .037, .047, .310, gk, pico(-.012))], .010, pl(ouro=.0072), (0, 0, 1))
gw = np.linspace(-150, 170, 10); inc = lambda k: (lambda g: -k * np.sin(np.radians(g)))
chapa(m, 'canela', [volta((.072, -.002), .038, .046, .330, gw, inc(-.026)), volta((.075, -.010), .048, .058, .288, gw, inc(-.032)), volta((.077, -.012), .038, .046, .236, gw, inc(-.036))], .010, pl(), (0, 0, 1))
chapa(m, 'canela', [volta((.080, -.014), .030, .036, .112, gw, lambda g: .034 * max(0, np.cos(np.radians(g))) ** 2), volta((.080, -.013), .037, .044, .092, gw), volta((.081, -.012), .047, .057, .064, gw, lambda g: -.010 * abs(np.sin(np.radians(g))))], .009, pl(ouro=.0066), (0, 0, 1))
fora = lambda x, z: x + max(0, z + .010) * .46
PE = [(.080, .040, -.064, .026, .030), (.081, .054, -.034, .034, .046), (.083, .052, .014, .040, .046), (.088, .040, .066, .045, .032), (.093, .029, .108, .038, .021), (.096, .022, .136, .014, .012)]; PE = [(fora(x, z), y, z, a, b) for x, y, z, a, b in PE]
m.tubo('pe', PE, lambda t: (t.cor(ESC), t.cor(ESCC, t.u < .20), t.cor(ESCE, t.u > .55), t.img)[-1], 10, H, True)
m.tubo('pe', [(x, .010, z * 1.04, a + .006, .010) for x, y, z, a, b in PE], cor(OU), 10, H, True)
for a, b, h, w in ((.020, .064, .092, .046), (.058, .100, .066, .047)): chapa(m, 'pe', [[(fora(.085, a) - w, .026, a + .010), (fora(.085, a), h, a), (fora(.085, a) + w, .026, a - .010)], [(fora(.086, b) - w + .002, .022, b + .010), (fora(.086, b), h - .026, b + .012), (fora(.086, b) + w - .002, .022, b - .010)]], .008, pl(), (0, 1, .3))
# ---- cabeca: capuz escuro, rosto humano, elmo de gamba
h = .00334; pc = lambda x, y, z: (x * h, .880 + y * h, z * h - .004); L = lambda *q: [pc(*c) for c in q]
m.tubo('cabeca', [(*pc(0, 26, -1), 14 * h, 14 * h), (*pc(0, 14, -1), 14.5 * h, 13.5 * h), (*pc(0, 4, -2), 12.5 * h, 12 * h), (*pc(0, -4, -2), 9.5 * h, 10 * h)], cor(FUNDO), 12, tampa=False)
bh.rosto(m, (.00055, .00054, .00053), (0, .880 + 252 * .00054, .0025), PELE_, PELEE, TINTA_, BOCA, LING, DENTE)
ANEIS = [(-17.5, [(0, 22)] * 8), (-14.5, [(0, 33), (7, 31.5), (12, 26), (13.5, 18), (13, 8), (12, 3), (9, 3), (0, 5)]), (-6, [(0, 38), (5.6, 35.2), (12.2, 29), (16.4, 20), (16.4, 10), (15, 4), (12, 4), (0, 7)]), (3, [(0, 41), (4.6, 37), (11.6, 30.5), (17, 22), (18.2, 14.5), (17.2, 10), (13.5, 10), (0, 12)]),
    (10, [(0, 38.6), (3.8, 35), (9.8, 29.2), (15.2, 23), (17.4, 17.6), (16.4, 13), (13, 13), (0, 15)]), (16, [(0, 34), (3.2, 31), (7.6, 26.4), (11.8, 21.8), (14.2, 17.4), (13.2, 13), (10.6, 13), (0, 15)]), (21, [(0, 29), (3.4, 27), (6.8, 23.6), (9.0, 20.4), (10.4, 17.2), (9.8, 13.8), (7.8, 13.8), (0, 15.5)]), (25, [(0, 24.2), (2.4, 23), (4.6, 21), (6, 19), (7, 16.8), (6.6, 14.4), (5.2, 14.4), (0, 15.6)]), (28.5, [(0, 20), (1.6, 19.8), (3, 19), (3.8, 18), (4, 16.8), (3.6, 15.4), (2.6, 15.4), (0, 15.8)]), (30, [(0, 17.6)] * 8)]
def elmo(t):
    a, y, z = abs(t.x) / h, (t.y - .880) / h, (t.z + .004) / h; av = (t.u > .86) & (z > -9); t.cor(ESC); t.cor(ESCE, (y < 14) | (z < -10)); fr = z > 4.5 + .42 * np.clip(a - 4, 0, 12) - .5 * np.clip(20 - y, 0, 6); t.cor(CRM, fr); t.cor(CRME, fr & ((y < 15.2) | ((a < .55) & (y > 21))))
    t.cor(ESC, fr & poli(a, y, [(1.8, 19.4), (3.6, 25.0), (7.6, 30.2), (14.0, 32.6), (19.0, 30.0), (18, 26.6), (12.0, 24.6), (7.0, 21.8)])); t.cor(ESC, fr & poli(a, y, [(3.0, 29.6), (5.4, 34.8), (9.5, 38.0), (12.4, 35.6), (7.0, 32.4)])); t.cor(TINTA_, fr & poli(a, y, [(11.4, 21.6), (16.4, 25.0), (12.2, 19.8)])); t.cor(TINTA_, av & (z < 27)); return t.img
molde(m, 'cabeca', [[pc(x, y, z) for x, y in q] for z, q in ANEIS], elmo, 2.8); m.pecas[-1]['solido'] = True
chapa(m, 'cabeca', [L((12.0, 14, 13), (15.4, 14, 6), (15.8, 13, -3)), L((11.2, 6, 11), (14.0, 6, 5), (14.6, 5, -3)), L((9.6, -1, 10), (11.4, -2, 5), (12.2, -2, -1))], .005, pl(), (1, 0, .3))
m.tubo('cabeca', [(*pc(0, 17.6, z), r * h, r * h) for z, r in ((26, 3.0), (28.6, 3.2), (30, 2.5), (40, 2.1))], cor(OU), 9, H, tampa=False); m.tubo('cabeca', [(*pc(0, 17.6, z), r * h, r * h) for z, r in ((39.4, 2.1), (42, 3.1), (45, 2.4), (46.6, 0))], cor(CO), 9, H)
orelha(m, pc(22.5, 34, -2), (.55, .02, 1), 12.6 * h, ESC, FUNDO, FUNDOE, 14)
# ---- pipa viva: losango de quilha, membrana entre as varetas, orelhas teal
yp, zp = 1.205, -.030; P = lambda x, y, z=0.: (x, yp + y, zp + z)
def pipa_(t):
    a, y = abs(t.x), t.y - yp; f = t.z > zp - .002; t.cor(ESC); t.cor(CRM, f); t.cor(CRME, f & (y < -.045)); e = lambda q: f & poli(a, y, q)
    t.cor(ESC, e([(.012, .010), (.040, .038), (.084, .044), (.094, .024), (.050, .022)])); t.cor(ESC, e([(.018, .044), (.034, .070), (.052, .062), (.034, .052)])); t.cor(TINTA_, e([(.012, .008), (.044, .022), (.074, .022), (.056, -.004), (.034, -.006)])); t.cor(AMB, e([(.022, .007), (.046, .017), (.063, .016), (.052, .001), (.036, -.001)])); t.cor(TINTA_, f & (((a - .044) / .0052) ** 2 + ((y - .009) / .0085) ** 2 < 1))
    ym = -.038 + .30 * np.clip(a - .012, 0, .05) ** 1.0 * (a > .012); t.cor(TINTA_, f & (a < .046) & (abs(y - ym) < .0026)); t.cor(TINTA_, e([(.022, -.034), (.0265, -.050), (.032, -.031)])); t.cor(DENTE, e([(.0235, -.0355), (.0265, -.0455), (.0300, -.0335)])); return t.img
molde(m, 'pipa', [[P(w * k, y, d * z) for k, z in ((0, 1), (.34, .74), (.68, .38), (1, 0), (.6, -.2), (0, -.3))] for y, w, d in ((.108, .001, .006), (.055, .054, .028), (.030, .080, .040), (.0, .110, .050), (-.040, .066, .044), (-.075, .031, .028), (-.108, .001, .006))], pipa_, 2.4)
m.tubo('pipa', [(*P(0, -.012, z), r, r) for z, r in ((.030, .0135), (.052, .0135), (.056, .0105), (.110, .0085))], cor(OU), 9, H, tampa=False); m.tubo('pipa', [(*P(0, -.012, z), r, r) for z, r in ((.106, .0085), (.116, .0130), (.128, .0095), (.134, 0))], cor(CO), 9, H)
orelha_ = [tuple(q) for q in m.ossos if q[0] == 'orelhap_E']; n0 = len(m.pecas); orelha(m, P(.086, .092, -.018), (.18, .02, 1), .056, ESC, TL, TLE, 16); m.pecas[n0]['osso'] = 'orelhap'
for a, b, z in (((-.236, .118), (.206, -.128), -.022), ((.236, .118), (-.206, -.128), -.034)): m.tubo('pipa', [(*P(*a, z), .0105, .0105), (*P(*b, z), .0105, .0105)], cor(OU), 6, H, livre=True)
memb = lambda t: (t.cor(ESC), t.cor(ESCE, t.r > .55), t.cor(ESCC, t.beira < .003), t.img)[-1]
chapa(m, 'pipa', [[P(.040, .028, -.018), P(.110, .066, -.018), P(.196, .108, -.018)], [P(.040, .000, -.014), P(.108, .014, -.014), P(.146, .046, -.018)], [P(.040, -.026, -.018), P(.094, -.050, -.018), P(.142, -.014, -.018)], [P(.030, -.040, -.018), P(.100, -.064, -.018), P(.172, -.106, -.018)]], .006, memb)
chapa(m, 'pipa', [[P(.040, -.030, -.020), P(.100, -.062, -.020), P(.172, -.106, -.020)], [P(.016, -.070, -.016), P(.056, -.076, -.018), P(.110, -.080, -.020)], [P(.002, -.108, -.016), P(.028, -.090, -.018), P(.070, -.078, -.020)]], .006, memb)
for x, y in ((.180, .092), (.166, -.106)): m.tubo('pipa', [(*(V(*P(x, y, -.028)) + V(.82, .52 * (1 if y > 0 else -1), 0) * d), r, r) for d, r in ((-.011, .012), (-.007, .0175), (.007, .0175), (.011, .012))], cor(CO), 8, H, True, tampa=False)
no_flor(m, 'pipa', P(0, -.120, .0), .0200, .0165, cor(CO), k=5)
def anel_(t): t.cor(CO); t.cor(COE, (t.u > .55) | ((t.v * 7) % 1 < .12)); return t.img
rabiola(m, 'cauda', 'pipa', [(0, 1.082, -.034, .0200), (-.062, 1.044, -.062, .0205), (-.150, .985, -.110, .0205), (-.245, .955, -.150, .0200), (-.310, .895, -.170, .0190), (-.322, .820, -.170, .0180), (-.292, .760, -.158, .0165), (-.278, .705, -.150, .0150)], anel_, (0, 3), 9, 1.)
q0 = V(-.278, .700, -.150); m.osso('fita1', 'cauda2', q0); m.tubo('fita1', [(*(q0 + V(0, d, 0)), r, r) for d, r in ((.016, .014), (.009, .021), (-.009, .021), (-.016, .014))], cor(OU), 8, tampa=False, livre=True)
for d, c, e in ((V(-.105, -.165, .012), TL, TLE), (V(.012, -.205, .024), CO, COE)): d_, l = d, uni(np.cross(d, V(0, 0, 1))) * .036; chapa(m, 'fita1', [[q0 - l * .2, q0 + V(0, 0, .004), q0 + l * .2], [q0 + d * .45 - l, q0 + d * .45 + V(0, 0, .010), q0 + d * .45 + l], [q0 + d * .98 - l * .9, q0 + d * .74, q0 + d * 1.08 + l * .8]], .005, pano(c, e), (0, 0, 1), False)
fios(m, [('fio', 'pipa', P(.196, .098, -.020), 'antebraco', (.243, .580, .012)), ('gio', 'pipa', P(.176, -.112, -.020), 'tronco', (.100, .884, .040))], .0040, cor(OU))
p.faz(malha)
# ---- animacoes do original
src = open(AQUI + '/099_cavaleiro_de_gambalhote.py', encoding='utf8').read(); exec(compile(src[src.index('LADO = '):src.index("if __name__")], 'anim', 'exec'), globals())
rv.margem(m); OL, NO = rv.pousa(m, elmo, *pc(7.6, 19.6, 0)[:2], .010); MED = rv.medidas('cavaleiroGambalhote', OL, NO, .128, iris=[[255, 206, 84], [240, 160, 40], [150, 84, 20]], longe=4.4); _, _, LA, AL = map(np.array, MED['olho']); g = np.radians(17); MED['olho'][2:] = [[round(float(x), 5) for x in v] for v in ((LA * np.cos(g) + AL * np.sin(g)) / 1.22, AL * np.cos(g) - LA * np.sin(g))]
CARAS = rv.caras(dict(abre=.80, bravo=.9, pupila=.75), feliz=dict(boca=.2), animado=dict(abre=1.0, bravo=.5, boca=.45), bravo=dict(abre=.8, bravo=1.2, boca=.3), triste=dict(abre=.95, bravo=-.5), assustado=dict(abre=1.3, bravo=0, boca=.42), desconfiado=dict(abre=.5), piscadinha=dict(abre=.9, bravo=.5, boca=.12), ferido=dict(boca=.2))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', elmo, MED, CARAS, tudo=True) else 1)
