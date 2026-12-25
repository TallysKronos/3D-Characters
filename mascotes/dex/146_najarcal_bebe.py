"""146 Najarcal bebe: serpente creme enrolada, capuz em meia-lua sobre a cabeca, queixo em gancho e cauda de corda com lua na ponta."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from feras import *
from cenas import *

CREM, TEAL, TINTA = rampa('b48c6c', 'd8b490', 'f2dcbc', 'fff2dc'), rampa('0a3c40', '0e5c60', '149094', '38b4b0'), rampa('0a1420'); IRIS = (rampa('0c3c80'), rampa('2c8ce0')); cr, te = liso(CREM, .10), liso(TEAL, .10)
m = Mascote('Najarcal bebe', (1024, 1024), 4200, min_tri=300)
m.osso('tronco', None, (0, .10, .06)); m.osso('pescoco1', 'tronco', (0, .290, .250)); m.osso('pescoco2', 'pescoco1', (0, .470, .110)); m.osso('cabeca', 'pescoco2', (0, .650, .050))
E = lambda g, A, B, y, r, z=.090: (A * np.sin(np.radians(g)), y, z + B * np.cos(np.radians(g)), r); rolo = []
for g in range(200, 721, 26): k = (g - 200) / 520; w = np.clip((k - .52) / .30, 0, 1); w = w * w * (3 - 2 * w); rolo.append(E(g, .212 - .072 * w, .236 - .080 * w, .112 + .160 * w, np.interp(k, [0, .10, .25, .8, 1], [.045, .080, .112, .100, .092]), .090 - .01 * w))
def esc(t): t.cor(CREM, luz=t.luz * .62 + .30); t.cor(CREM, abs(t.u - .5) > .44, luz=t.luz * .5 + .06 + .3); return t.img
cobra(m, [('tronco', 0, len(rolo) - 1)], rolo, [(-q[0], .10, .09 - q[2]) for q in rolo], esc, 12, 1.1)
p = Pele(m, 1500, .0110, .03); H = (0, 1, 0)
p.gomo('pescoco', [(.02, .270, .180, .090), (0, .300, .262, .090, .086), (0, .375, .245, .084, .080), (0, .455, .165, .076, .072), (0, .545, .085, .070, .066), (0, .640, .050, .070, .070), (0, .720, .080, .074, .080)], [('tronco', 0), ('pescoco1', 1), ('pescoco2', 4), ('cabeca', 5)], .02)
p.gomo('cabeca', [(0, .775, .000, .108, .100), (0, .765, .090, .140, .128), (0, .735, .190, .142, .112), (0, .705, .270, .112, .086), (0, .685, .320, .066, .056)], 'cabeca', .03, frente=H, quad=2.2)
p.gomo('queixo', [(0, .610, .130, .070, .056), (0, .545, .215, .062, .046), (0, .512, .290, .048, .034), (0, .528, .345, .032, .024), (0, .575, .355, .018, .015)], 'cabeca', .03, frente=H); p.gomo('orbita', [(.070, .720, .290, .020), (.130, .728, .212, .022)], 'cabeca', .02, cava=True)
def couro(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(CREM, luz=t.luz * .66 + .28); c = t.eh('cabeca', 'orbita'); f = c & (z > .05); t.cor(CREM, t.eh('pescoco') & (t.n[..., 2] > .3) & (y > .30) & (abs(((y * 21) % 1) - .5) < .06), luz=t.luz * .5 + .14)
    olho_pele(t, a, y, z, (.092, .724, .262), (.44, .05, .90), .040, .037, IRIS, c, bravo=.38, palpebra=.88, cilio=.9, tam=.74, pupila=.34, alta=1.7, fino=.003); t.cor(TINTA, c & (((a - .020) / .005) ** 2 + ((y - .706) / .007) ** 2 < 1) & (z > .28), luz=.1); t.cor(TINTA, t.eh('cabeca', 'queixo') & (z > .15) & (z < .285) & (abs(y - .640 - .10 * (z - .2)) < .0030) & (a > .002), luz=.0); return t.img
p.faz(couro, [((0, .72, .22), .16, 2.8)])
# capuz: casca em meia-lua, da ponta na testa ate a nuca
C = V(0, .748, .035); F = np.radians([14, 34, 58, 86, 116, 148, 180, 212, 244, 268]); R = [.335, .300, .268, .254, .248, .244, .240, .244, .262, .290]; I = [.330, .215, .165, .140, .118, .100, .095, .120, .185, .270]; W = [.002, .080, .160, .222, .252, .258, .240, .196, .124, .030]
G = [[C + V(w * np.sin(s), 0, 0) + V(0, np.sin(f), np.cos(f)) * (i + (r - i) * np.cos(s)) for s in np.radians([0, 30, 60, 90])] for f, r, i, w in zip(F, R, I, W)]
def lua_(t): t.cor(TEAL, luz=t.luz * .55 + .26 + .10 * (t.c < .3)); t.cor(TEAL, (t.u < .5) & (t.beira < .007), luz=.92); t.cor(TEAL, t.u > .54, luz=.10 + .2 * t.luz); return t.img
chapa(m, 'cabeca', G, .022, lua_, (0, 1, -.6), True, 1.2)
# cauda: corda torcida entre dois nos e lua creme
T = gira_y([(0, .195, -.200), (0, .300, -.225), (0, .420, -.235), (0, .520, -.290)], 30, -.150); Q = [V(*q) for q in T]; m.osso('cauda1', 'tronco', Q[0]); m.osso('cauda2', 'cauda1', Q[2]); s = V(*rolo[0][:3]); m.tubo('tronco', [(*s, .046, .046), (*((s + Q[0]) / 2), .036, .036), (*Q[0], .022, .022)], cr, 9, livre=True)
tranca(m, 'cauda1', Q[:3], .020, te, .042); tranca(m, 'cauda2', Q[2:], .020, te, .042); no(m, 'cauda1', Q[0], .034, te, Q[1] - Q[0], n=8); no(m, 'cauda2', Q[3], .034, te, Q[3] - Q[2], n=8)
d = uni(V(*gira_y([(0, 0, -1)], 30, 0)[0])); L_ = [(.010, .015, .052, .000), (.060, .040, .066, -.030), (.120, .040, .080, -.072), (.165, .000, .098, -.120), (.172, -.070, .110, -.150), (.130, -.150, .112, -.168), (.080, -.205, .083, -.212), (.040, -.236, .041, -.237)]
chapa(m, 'cauda2', [[Q[3] + d * a + V(0, b, 0), Q[3] + d * (a + c) / 2 + V(0, (b + e) / 2, 0) + np.cross(d, V(0, 1, 0)) * .020, Q[3] + d * c + V(0, e, 0)] for a, b, c, e in L_], .024, lambda t: t.cor(CREM, luz=t.luz * .5 + .36 + .10 * (t.c < .5)).img, tuple(np.cross(d, V(0, 1, 0))), False, 1.2)
P = lambda a, b, c, **k: {'pescoco1': a, 'pescoco2': b, 'cabeca': c, **k}; rab = lambda a, z=0: {'cauda1': (a, 0, z), 'cauda2': (a * 1.2, 0, z)}
def eclipse(Z):                                                            # balanca a lua, cobre a cabeca com o capuz, estica o bote e recolhe
    olha = P((-10, 0, 12), (-8, 0, -14), (12, -16, 0), **rab(-10, 14)); arma = P((-26, 0, -6), (-20, 0, 0), (52, 0, 0), pos=(0, 0, -.05), **rab(14, -10)); fundo = P((-32, 0, 0), (-24, 0, 0), (64, 0, 0), pos=(0, 0, -.08), **rab(22))
    bote = P((40, 0, 0), (34, 0, 0), (-60, 0, 0), pos=(0, 0, .16), **rab(-30)); crava = P((46, 0, 0), (32, 0, 0), (-34, 0, 0), pos=(0, 0, .18), **rab(-16)); sobe = P((-6, 0, 6), (-10, 0, 4), (14, 0, 0), pos=(0, 0, .04), **rab(12))
    return cena((0, Z), (.14, olha), (.29, arma), (.38, fundo), (.46, bote, 'bate'), (.53, crava, 'bate'), (.61, {**crava, 'cabeca': (-28, 0, 0)}), (.80, sobe), (1, Z))
def cede(Z):                                                               # o golpe joga para tras, o corpo balanca e o pescoco dobra ate o queixo pousar na frente do rolo
    leva = P((-24, 8, 8), (-18, 6, 6), (-10, -10, 8), pos=(0, 0, -.05), **rab(-14)); tonta = P((8, 0, -14), (10, 0, -10), (20, 0, -8), **rab(8, 8)); outra = P((14, 0, 10), (16, 0, 8), (22, 0, 8), **rab(4, -8))
    fim = P((90, 12, 8), (34, 8, 4), (-64, 10, 16), **rab(26, 20))
    return cena((0, Z), (.09, leva, 'bate'), (.25, tonta), (.40, outra), (.58, fim, 'cai'), (.65, {**fim, 'pescoco1': (76, 12, 8), 'cabeca': (-58, 10, 16)}, 'bate'), (.74, fim, 'cai'), (1, fim))
def desliza(Z):
    def f(t): u = lambda d=0., k=1: 2 * np.pi * (k * t + d); return P((9 + 4 * np.cos(u(0, 2)), 0, 13 * np.sin(u())), (-3 + 3 * np.cos(u(-.1, 2)), 0, -17 * np.sin(u(-.10))), (-5 + 4 * np.cos(u(-.2, 2)), 7 * np.sin(u(-.18)), 8 * np.sin(u(-.24))), tronco=(0, 11 * np.sin(u(.22)), 0), pos=(.035 * np.sin(u()), 0, .02 * np.cos(u(0, 2))), cauda1=(6 * np.cos(u(-.1, 2)), 0, 14 * np.sin(u(-.15))), cauda2=(8 * np.cos(u(-.2, 2)), 0, 18 * np.sin(u(-.28))))
    return f
anima_rasteja(m, mexe={'cauda1': (3, 0, 5), 'cauda2': (4, 0, 7)}, cenas=dict(ataque=eclipse, andar=desliza, queda=cede), tempos=dict(ataque=1.5, andar=1.1))
if __name__ == '__main__': salva(m, __file__)
