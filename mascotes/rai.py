"""Rai / Saber: crianca, dentes-de-sabre branco com uma pipa viva presa nas costas e rabiola de flor."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lowpoly import Mascote, rampa, uni
from pipa import *

m = Mascote('Rai / Saber', (512, 512), 2100, dz=.03)
quadrupede(m, (0, .50, -.16), (0, .50, .04), (0, .74, .22), (.135, .46, .18), (.137, .28, .19), (.138, .11, .225), (.130, .46, -.17), (.137, .27, -.225), (.138, .10, -.195))
m.osso('pipa', 'tronco', (0, .69, .0)); m.osso('sino', 'tronco', (0, .545, .400))
pelo_, ouro = tom(ALVO, .72, .26), tom(OURO, .55, .40)
def cabeca(t):
    a = abs(t.x); t.cor(ALVO, luz=t.luz * .72 + .26); t.cor(CEREJA, (a / .020 + abs(t.y - .940) / .055 < 1) & (t.z > .36), luz=.62)
    x, y, f = t.plano((.088, .842, .490), (.52, .12, .85)); k, s = np.cos(.9), np.sin(.9); u, v = x * k + (y - .066) * s, -x * s + (y - .066) * k; t.cor(CEREJA, f & (abs(u - .004) / .034 + abs(v) / .013 < 1), luz=.62)
    u, v = (x - .056) * .94 + (y + .046) * .34, -(x - .056) * .34 + (y + .046) * .94; t.cor(CEREJA, f & (abs(u) / .040 + abs(v) / .013 < 1), luz=.62)
    olho(t, (.088, .842, .490), (.52, .12, .85), .042, .030, (rampa('8a1024'), rampa('e83448')), bravo=.55, giro=.18); return t.img
m.tubo('cabeca', [(0, .800, .572, .070, .050), (0, .836, .500, .128, .100), (0, .856, .400, .166, .144), (0, .850, .280, .176, .156), (0, .820, .160, .146, .136), (0, .800, .080, .070, .070)], cabeca, 10, (0, 1, 0), dens=1.9)
def focinho(t): t.cor(ALVO, luz=t.luz * .55 + .40); return t.img
m.tubo('cabeca', [(0, .752, .640, .050, .036), (0, .750, .590, .086, .058), (0, .758, .510, .090, .064), (0, .770, .430, .070, .060)], focinho, 8, (0, 1, 0)); m.tubo('cabeca', [(0, .788, .628, .036, .018), (0, .778, .656, .034, .024), (0, .762, .662, .012, .010)], liso(GRAFITE, -.05), 6, (0, 1, 0))
m.tubo('cabeca', [(0, .672, .545, .036, .020), (0, .672, .480, .056, .034), (0, .700, .380, .070, .050)], lambda t: (t.cor(ALVO, luz=t.luz * .6 + .18), t.cor(RUBRO, t.n[..., 1] > .6, luz=.3), t.img)[2], 6, (0, 1, 0))
m.tubo('cabeca', [(.058, .735, .575, .024, .030), (.057, .650, .578, .021, .025), (.047, .565, .552, 0, 0)], tom(ALVO, .5, .46), 5, par=True, tampa=False)
def orelha_(t): t.cor(ALVO, luz=t.luz * .72 + .26); t.cor(CEREJA, t.y > 1.045 - .03 * dentes(t, 3), luz=t.luz * .5 + .30); t.cor(RUBRO, (t.u < .20) & (t.y < 1.075) & (t.y > .93), luz=.62); return t.img
m.tubo('cabeca', [(.110, .915, .315, .070, .048), (.128, 1.000, .300, .054, .036), (.146, 1.135, .262, 0, 0)], orelha_, 6, (.25, 0, 1), par=True, tampa=False)
juba = lambda t: t.cor(ALVO, luz=t.luz * .62 + .30 - .10 * (t.u > .5)).img
tufos(m, 'cabeca', [((.135, .875, .330), (.232, .885, .200), .060), ((.150, .815, .340), (.258, .775, .215), .062), ((.140, .760, .350), (.228, .680, .255), .058), ((.095, .725, .340), (.140, .628, .285), .052),
    ((.120, .900, .200), (.185, .955, .060), .062), ((.120, .820, .180), (.205, .820, .035), .064), ((.105, .760, .190), (.165, .700, .055), .060), ((.045, .975, .330), (.060, 1.045, .245), .042)], pinta=juba)
tufos(m, 'cabeca', [((0, .955, .220), (0, .990, .075), .062), ((0, .860, .140), (0, .860, .020), .070)], par=False, pinta=juba)
# corpo
def corpo(t): t.cor(ALVO, luz=t.luz * .72 + .26); q = abs(t.z + .10) / .035 + (t.y - .595) / .055; t.cor(CEREJA, (q < 1) & (t.y > .595) & (t.n[..., 0] ** 2 > .1), luz=.62); return t.img
def perna(c):
    def f(t):
        t.cor(ALVO, luz=t.luz * .72 + .26); t.cor(CEREJA, (abs(t.y - .392) / .088 + abs(t.z - c) / .038 < 1), luz=.62); t.cor(GRAFITE, t.y < .185 - .045 * dentes(t, 3), luz=t.luz * .8 + .1); return t.img
    return f
m.tubo('quadril', [(0, .490, -.290, .070, .080), (0, .498, -.225, .130, .130), (0, .510, -.060, .142, .154), (0, .512, .020, .146, .158)], corpo, 8, (0, 1, 0)); m.tubo('tronco', [(0, .511, -.020, .143, .155), (0, .515, .120, .152, .168), (0, .500, .260, .150, .165), (0, .480, .360, .100, .130), (0, .480, .400, .045, .065)], corpo, 8, (0, 1, 0))
m.tubo('tronco', [(0, .790, .215, .115, .125), (0, .650, .235, .142, .150), (0, .500, .250, .150, .160)], lambda t: t.cor(ALVO, luz=t.luz * .72 + .26 - .26 * ((t.y > .565) & (t.u < .5))).img, 8, tampa=False)
tufos(m, 'tronco', [((.120, .600, .240), (.232, .570, .170), .062), ((.125, .530, .290), (.225, .470, .235), .062), ((.090, .480, .340), (.140, .365, .345), .058), ((.045, .450, .365), (.062, .315, .370), .055)], pinta=juba); tufos(m, 'tronco', [((0, .430, .365), (0, .270, .350), .062)], par=False, pinta=juba)
m.tubo('braco', [(.110, .570, .170, .050, .085), (.140, .460, .180, .064, .100), (.140, .330, .185, .056, .072), (.137, .235, .195, .050, .058)], perna(.182), 8, par=True, tampa=False); m.tubo('antebraco', [(.138, .330, .185, .055, .070), (.138, .190, .205, .048, .054), (.138, .060, .230, .052, .058)], perna(.182), 8, par=True, tampa=False)
patinha(m, 'mao', .138, .165, .375, .078, .100, GRAFITE)
m.tubo('coxa', [(.095, .580, -.150, .052, .095), (.138, .460, -.165, .068, .122), (.142, .340, -.185, .058, .090), (.138, .240, -.232, .046, .055)], perna(-.168), 8, par=True, tampa=False); m.tubo('canela', [(.138, .310, -.200, .054, .072), (.138, .215, -.240, .044, .050), (.138, .060, -.200, .050, .055)], perna(-.168), 8, par=True, tampa=False)
patinha(m, 'pe', .138, -.255, -.050, .076, .098, GRAFITE)
# coleira, arreio e sino
rubro = [tom(RUBRO, .6, .30)]; boia(m, 'tronco', (0, .615, .235), .168, .020, rubro, 26, 10, 4, 1.05); cinta(m, 'tronco', (0, .510, .040), .166, .184, .015, rubro[0])
bola(m, 'tronco', (.166, .455, .040), .030, rubro[0], True, 5); bola(m, 'tronco', (0, .690, .055), .032, rubro[0])
def sino(t): t.cor(OURO, luz=t.luz * .6 + .36); t.cor(PRETO, (t.u < .5) & (((abs(t.x) < .007) & (t.y < .488)) | (t.x ** 2 + (t.y - .488) ** 2 < .013 ** 2)), luz=0.); return t.img
m.tubo('sino', [(0, .550, .418, .018, .018), (0, .532, .420, .046, .046), (0, .492, .422, .056, .056), (0, .455, .420, .040, .040), (0, .440, .420, 0, 0)], sino, 8, tampa=False, dens=1.6)
# pipa viva: pontas laterais para tras, meio encaixado na nuca
T, L, M, B = (0, 1.205, -.075), (.275, .965, -.285), (0, .790, .055), (0, .670, -.085)
def branca(t):
    t.cor(ALVO, luz=.74); c = (V(*T) + V(*L) + V(*M)) / 3; nn = uni(np.cross(V(*L) - V(*T), V(*M) - V(*T))); up = uni(V(*T) - V(*M)); up = uni(up - nn * (up @ nn)); ld = np.cross(up, nn); d = t.p - c
    cerejeira(t, d @ ld, d @ up, .088); return t.img
seda = lambda b: lambda t: t.cor(RUBRO, luz=b).img
m.placa('pipa', [T, L, M], branca, seda(.55), olha=(1, 0, .6), par=True, dens=1.5); m.placa('pipa', [M, L, B], seda(.62), seda(.36), olha=(1, -.3, .2), par=True)
for a, b in ((T, L), (L, M), (L, B)): vareta(m, 'pipa', a, b, .0125, ouro, True)
for a, b in ((T, M), (M, B)): vareta(m, 'pipa', a, b, .0125, ouro)
bola(m, 'pipa', T, .034, ouro, n=8); bola(m, 'pipa', L, .032, ouro, True, 8); bola(m, 'pipa', B, .024, rubro[0], n=5)
# rabiola
flor_ = lambda t: (t.sombra(abs((t.u * 2) % 1 - .5) < .10, .16).cor(CEREJA, luz=t.luz * .7 + .28), t.img)[1]
Q = [(0, .540, -.265), (0, .400, -.355), (0, .225, -.455), (0, .035, -.590)]
for i in range(3): m.osso(f'cauda{i + 1}', 'quadril' if i == 0 else f'cauda{i}', Q[i]); petala(m, f'cauda{i + 1}', Q[i], tuple(V(*Q[i + 1]) + (V(*Q[i + 1]) - V(*Q[i])) * (.12 if i < 2 else 0)), (.062, .074, .084)[i], flor_)
for i in (1, 2): bola(m, f'cauda{i + 1}', Q[i], .023, tom(CEREJA, .4, .18), n=6)
QX = 64                                             # rabiola estendida: por baixo do corpo ela o levantaria
anima_quadrupede(m, 26, mexe={'pipa': (4, 0, 4), 'sino': (8, 0, 0)}, bote='mordida', rabo=30, extra=dict(andar={'cauda1': (28, 0, 0)}, ataque=lambda f: {'pipa': (-6 * np.sin(np.pi * f), 0, 0), 'cauda1': (40 * np.sin(np.pi * f), 0, 0)}, queda=lambda f: {'pipa': (-10 * min(1, f / .5), 0, 0), 'cauda1': (QX * min(1, f / .5), 0, 0)}))

if __name__ == '__main__': sys.exit(0 if m.salva(os.path.splitext(os.path.abspath(__file__))[0] + '.glb') else 1)
