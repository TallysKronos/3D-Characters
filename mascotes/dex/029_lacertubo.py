"""029 Lacertubo: crianca de terra, lagarto de lona com vela e canos nos ombros."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from voo import *

PET, OC, LAR, CR = rampa('0c2c2c', '07444a', '0a5c60', '18787a'), rampa('c47408', 'f09810', 'fcb430'), rampa('8c3408', 'd05410', 'f06c18', 'fc9040'), rampa('b8986c', 'dcc49c', 'f5e4bc', 'fff6dc')
TINTA, BOCA = rampa('140c10'), rampa('5c1c18', 'a44838')
m = Mascote('Lacertubo', (512, 512), 2400)
quadrupede(m, (0, .38, -.12), (0, .39, .08), (0, .47, .26), (.125, .31, .16), (.155, .19, .17), (.175, .070, .22), (.130, .32, -.16), (.155, .19, -.21), (.170, .070, -.20))
m.osso('queixo', 'cabeca', (0, .455, .34)); m.osso('vela', 'tronco', (0, .53, .08))
def lona(t, k=7.5):
    g = np.floor(t.z * k + abs(t.x) * 2) + np.floor((t.y - .5 * t.z) * k * 1.1); b = ((t.z * k + abs(t.x) * 2) % 1) + ((t.y - .5 * t.z) * k * 1.1) % 1; t.cor(PET, luz=t.luz * .6 + .28); t.cor(OC, (g % 2 == 0) & (b < 1), luz=t.luz * .6 + .26); return t
def corpo(t): lona(t); t.cor(CR, (t.y < .285) & (t.u > .5), luz=t.luz * .5 + .35); return t.img
m.tubo('quadril', [(0, .400, -.285, .050, .055), (0, .395, -.22, .110, .105), (0, .390, -.12, .135, .130), (0, .385, .0, .138, .138)], corpo, 9 if False else 8, (0, 1, 0)); m.tubo('tronco', [(0, .385, -.05, .136, .136), (0, .390, .10, .140, .145), (0, .420, .20, .115, .118), (0, .455, .27, .085, .085)], corpo, 8, (0, 1, 0))
m.tubo('cabeca', [(0, .445, .22, .082, .082), (0, .490, .33, .076, .072)], liso(CR, .05), 8, (0, 1, 0), tampa=False); [m.tubo('cabeca', [(0, .455 + .02 * i, .245 + .040 * i, .090 - .003 * i, .090 - .004 * i), (0, .463 + .02 * i, .262 + .040 * i, .090 - .003 * i, .090 - .004 * i)], liso(LAR, .05), 8, (0, 1, 0), tampa=False) for i in (0, 1)]
def cran(t):
    a = abs(t.x); t.cor(PET, luz=t.luz * .55 + .34); t.cor(LAR, (t.z < .385 - .5 * (t.y - .52)) & (t.y > .49), luz=t.luz * .6 + .3); t.cor(OC, (a < .035 * np.clip((.60 - t.z) * 8, 0, 1)) & (t.y > .50), luz=.75); t.cor(CR, (t.y < .478 + .15 * np.clip(t.z - .5, 0, 1)) & (t.z > .36), luz=.75)
    olhar(t, (.066, .530, .440), (.78, .36, .50), .033, .026, (rampa('0a2c34'), rampa('0c5058')), bravo=.40, cilio=.8, tam=.46, palpebra=.42); return t.img
m.tubo('cabeca', [(0, .520, .285, .070, .050), (0, .530, .330, .090, .066), (0, .522, .420, .082, .056), (0, .498, .510, .054, .036), (0, .482, .585, .032, .022), (0, .474, .612, .012, .010)], cran, 8, (0, 1, 0), dens=1.8)
m.cone('cabeca', (.055, .565, .340), (.070, .600, .260), .032, liso(LAR, .05), 4, True)
def queixo(t): t.cor(CR, luz=t.luz * .6 + .30); t.cor(BOCA, (t.u < .30) & (t.z < .565), luz=.5); return t.img
m.tubo('queixo', [(0, .440, .330, .072, .034), (0, .418, .420, .062, .028), (0, .402, .510, .038, .020), (0, .398, .570, .016, .010)], queixo, 7, (0, 1, 0), dens=1.2)
for x, z, o, y, h in ((.044, .53, 'cabeca', .474, -.028), (.026, .575, 'cabeca', .468, -.026), (.034, .515, 'queixo', .410, .026), (.018, .555, 'queixo', .404, .026)): m.cone(o, (x, y, z), (x, y + h, z + .004), .009, liso(CR, .3), 4, True)
# pernas
def perna(t): lona(t, 9.); return t.img
cinta_ = lambda o, y, x, z, r: m.tubo(o, [(x, y + .010, z, r, r), (x, y - .012, z, r, r)], liso(LAR, .08), 7, par=True, tampa=False)
for o1, o2, o3, z, s in (('braco', 'antebraco', 'mao', .165, 1.), ('coxa', 'canela', 'pe', -.190, 1.15)):
    zf = z + (.045 if s == 1 else -.010); m.tubo(o1, [(.090, .370, z, .060, .080 * s), (.135, .280, z, .062, .074 * s), (.152, .180, z + (zf - z) * .3, .050, .054)], perna, 7, par=True, tampa=False)
    m.tubo(o2, [(.150, .220, z + (zf - z) * .2, .052, .054), (.170, .070, zf, .054, .052)], perna, 7, par=True, tampa=False); cinta_(o2, .205, .152, z + (zf - z) * .25, .060); cinta_(o2, .110, .166, zf - .004, .060)
    pe(m, .180, zf - .060, zf + .070, .064, .078, liso(PET, .10), garra=.026, comp=.060, osso=o3)
def boca_(t): t.cor(CR, luz=t.luz * .6 + .34); t.cor(LAR, t.v < .22, luz=.5); return t.img
for o, x, y, z in (('tronco', .160, .335, .15), ('quadril', .165, .345, -.13)): m.tubo(o, [(x - .015, y + .01, z, .038, .038), (x + .010, y, z + .085, .044, .044), (x + .012, y, z + .105, .056, .056), (x + .013, y, z + .125, .056, .056)], boca_, 8, (0, 1, 0), True, tampa=False); m.tubo(o, [(x + .012, y, z + .118, .050, .050), (x + .012, y, z + .1185, .001, .001)], liso(TINTA), 8, (0, 1, 0), True, tampa=False)
# espinha e vela
esp = [(0, .555, .125), (0, .545, .0), (0, .500, -.150), (0, .440, -.260)]; osso_ = liso(CR, .1); no = liso(LAR, .08)
for i, (a, b) in enumerate(zip(esp, esp[1:])): vareta(m, 'tronco' if not i else 'quadril', a, b, .020, osso_, n=5); bola(m, 'tronco' if not i else 'quadril', b, .028, no, n=6)
B, T, P1, P2, F = (0, .540, .085), (0, .945, .035), (.150, .775, -.080), (.240, .575, -.150), (.060, .500, -.180)
def vela(c1, c2, k): return lambda t: (t.cor(c1, luz=.55), t.cor(c2, (t.x * .8 + (t.y - .54) * k) % .16 < .075, luz=.62), t.img)[-1]
def estrela(t): vela(OC, PET, .9)(t); x, y = t.u - .42, t.v - .55; t.cor(CR, abs(x) ** .55 + abs(y) ** .55 < .42, luz=.85); return t.img
for q, p in (([B, T, (.050, .835, -.010), P1], estrela), ([B, P1, (.170, .655, -.100), P2], vela(LAR, PET, -.7)), ([B, P2, (.130, .520, -.160), F], vela(PET, OC, .5))): pano(m, 'vela', q, p, lambda t, p=p: (p(t), (t.img * .72).astype(np.uint8) // 8 * 8)[-1], (.3, .1, 1), dens=1.2)
vareta(m, 'vela', B, T, .016, osso_, n=5); vareta(m, 'vela', B, P1, .010, osso_, True); vareta(m, 'vela', B, P2, .010, osso_, True); [bola(m, 'vela', p, r, no, True, 6) for p, r in ((P1, .024), (P2, .024))]; bola(m, 'vela', T, .030, no); bola(m, 'vela', (0, .74, .061), .024, no, n=5); bola(m, 'tronco', B, .034, no)
# cauda de ossos com bandeirinhas e ponta de pipa
K = [(0, .425, -.270), (0, .390, -.340), (0, .400, -.410), (0, .445, -.465), (0, .515, -.500), (0, .590, -.515)]; bon = (LAR, PET, OC, LAR, PET)
for i, (a, b) in enumerate(zip(K, K[1:])):
    if i in (0, 2, 4): m.osso(f'cauda{i // 2 + 1}', 'quadril' if not i else f'cauda{i // 2}', a)
    o = f'cauda{i // 2 + 1}'; A_, B_ = V(*a), V(*b); d = B_ - A_; q = uni(np.cross(d, V(1, 0, 0))); q = q if q[1] < 0 or q[2] < 0 else -q; vareta(m, o, a, b, .017 - .001 * i, osso_, n=5); bola(m, o, a, .022, no, n=5); m.placa(o, [A_ + d * .08, B_ - d * .05, (A_ + B_) / 2 + q * (.115 - .008 * i)], liso(bon[i], .05), liso(bon[i], .05), (1, 0, 0), livre=True)
c = V(*K[-1]); bola(m, 'cauda3', c, .022, no, n=5); [m.placa('cauda3', [c, c + V(s * .0, .055, .060), c + V(0, .165, -.055), c + V(0, .040, -.070)], lambda t: (t.cor(PET, luz=.6), t.cor(LAR, t.v < .55 + .4 * (t.u - .5), luz=.62), t.img)[-1], None, (s, 0, 0), livre=True) for s in (1, -1)]; m.placa('cauda3', [c, c + V(.050, .060, 0), c + V(0, .160, -.050), c + V(-.050, .060, 0)], liso(LAR, .1), liso(LAR, -.05), (0, 0, 1), livre=True)
abre = lambda a: {'queixo': (a, 0, 0)}
anima_quadrupede(m, 24, bote='mordida', nuca=.8, mexe={'queixo': (3, 0, 0), 'vela': (2, 0, 1)}, extra=dict(ataque=lambda f: abre(26 * np.clip(1 - abs(f - .38) / .14, 0, 1)), dano=lambda f: abre(18 * np.sin(np.pi * f)), queda=lambda f: abre(-6 * min(1, f / .6))))
if __name__ == '__main__': salva(m, __file__)
