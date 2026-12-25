"""156 Pavioz: pipa-cara de morceguinho, bico de osso, orelhas de membrana, vela creme de quilha e no vermelho de duas fitas."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from vespergume import *
from cenas import *

m = Mascote('Pavioz', (1024, 1024), 4000, min_tri=300); m.osso('corpo', None, (0, .560, 0)); m.osso('asa', 'corpo', (.105, .705, -.045), True); m.osso('vela', 'corpo', (0, .580, .060))
T, M, L_, K, Q = V(0, .780, .010), V(.125, .700, -.030), V(.318, .590, -.170), V(0, .270, .000), V(0, .590, .120)
def cara(t):
    a, y = abs(t.x), t.y; t.cor(ROXO, luz=t.luz * .8 + .10); t.cor(TINTA, poli(a, y, [(.040, .612), (.062, .672), (.150, .700), (.140, .655), (.100, .616)]), luz=.1); t.cor(CREM, poli(a, y, [(.072, .722), (.104, .728), (.126, .706), (.100, .708)]), luz=.8)
    olho_pele(t, a, y, t.z, (.0930, .645, .068), (.45, .10, .88), .0400, .0300, IRIS, a < 1, bravo=.44, palpebra=.50, cilio=.5, tam=.78, pupila=.24, alta=1.6, fino=.0045); return t.img
w = lambda a, b, f: a + (b - a) * f
chapa(m, 'corpo', [[T, w(T, M, .5), M, w(M, L_, .5), L_], [V(0, .690, .085), V(.062, .672, .070), V(.130, .650, .015), V(.215, .622, -.075), L_ + V(-.002, -.004, .002)], [Q, V(.070, .592, .088), V(.145, .592, .032), V(.230, .588, -.070), L_ + V(-.004, -.010, .004)]], .012, lambda t: cara(t) if t.u.mean() < 9 else t.img, (.2, .2, 1), True, 2.2)
chapa(m, 'corpo', [[T, w(T, M, .5), M, w(M, L_, .5), L_], [V(0, .660, -.080), V(.070, .650, -.085), V(.140, .635, -.090), V(.220, .612, -.120), L_ + V(-.002, -.004, 0)], [V(0, .560, -.090), V(.075, .565, -.095), V(.150, .570, -.100), V(.230, .578, -.130), L_ + V(-.004, -.010, 0)]], .010, rx_, (0, .3, -1), True, 1.)
for q in ([T, M, L_], [T + V(0, -.004, .004), M, V(.030, .770, .0)]): friso(m, 'corpo', q, .0100, rx_, True, 5)
friso(m, 'corpo', [V(0, .558, -.090), V(.150, .568, -.100), L_ + V(-.004, -.011, 0)], .0085, rx_, True, 5)
def sv(t): t.cor(CREM, luz=t.luz * .45 + .42 + .06 * (t.c < .5)); t.cor(ROXO, t.beira < .006, luz=.25); return t.img
for z0, z1, s in ((1, 1, 1), (-1, 0, -1)):
    a, b, c = (Q + V(0, -.008, -.004), V(.145, .586, .028), L_ + V(-.004, -.012, .0)) if s > 0 else (V(0, .556, -.088), V(.150, .566, -.098), L_ + V(-.004, -.012, 0)); chapa(m, 'vela', [[a, b, c], [w(a, K, .40) + V(0, 0, .014 * s), w(b, K, .42), w(c, K, .42)], [w(a, K, .74) + V(0, 0, .008 * s), w(b, K, .75), w(c, K, .75)], [K, K, K]], .010, sv if s > 0 else rx_, (.2, -.2, s), True, 1.3)
m.tubo('corpo', [(0, .728, .052, .003, .004), (0, .655, .108, .036, .024), (0, .600, .140, .044, .034), (0, .540, .165, .026, .022), (0, .482, .172, 0, 0)], lambda t: (t.cor(OSSO, luz=t.luz * .6 + .34), t.cor(TINTA, (abs(t.y - .568 - .9 * abs(t.x)) < .004) & (t.z > .13), luz=.1), t.img)[-1], 6, tampa=False, dens=1.5)
G = [[V(.030, .715, .010), V(.130, .655, -.020), V(.215, .610, -.090), V(.296, .580, -.158)], [V(.030, .770, .000), V(.130, .706, -.040), V(.225, .650, -.105), V(.316, .594, -.172)], [V(.110, .842, -.035), V(.185, .775, -.070), V(.250, .740, -.115), V(.318, .690, -.165)], [V(.205, .915, -.080), V(.245, .865, -.100), V(.280, .835, -.125), V(.325, .790, -.155)], [V(.295, .975, -.125), V(.310, .950, -.130), V(.324, .925, -.138), V(.338, .890, -.150)], [V(.358, 1.015, -.160), V(.359, 1.012, -.160), V(.360, 1.009, -.160), V(.361, 1.005, -.160)]]
def mem(t): t.cor(ROXO, luz=t.luz * .6 + .22); t.cor(VERM, t.c > .50 - .12 * t.r, luz=t.luz * .15 + .48); t.cor(CREM, (t.c > .26) & (t.r < .60 * (1 - abs(t.c - .60) / .42)), luz=t.luz * .4 + .46); return t.img
pano2(m, 'asa', G, .011, mem, lambda t: (t.cor(ROXO, luz=t.luz * .6 + .16), t.cor(VERM, t.c > .86, luz=.42), t.img)[-1], (.1, 0, 1), True, 1.4); friso(m, 'asa', [l[0] for l in G], .0100, rx_, True, 5, ponta=True); friso(m, 'asa', [l[-1] for l in G], .0070, rx_, True, 5)
no(m, 'vela', (0, .250, 0), .040, vm, (0, 0, 1), n=9)
for nome, s in (('fita', 1), ('cauda', -1)): rabiola(m, nome, 'vela', [(.012 * s, .232, .0, .012), (.050 * s, .165, .010, .022), (.110 * s, .115, .0, .027), (.150 * s, .060, -.010, .030), (.165 * s, .010, -.012, .026)], vm, (0, 2), 6, .28)
fi = lambda x, z=0: {'fita1': (x, 0, z), 'fita2': (x * .7, 0, z), 'cauda1': (x, 0, -z), 'cauda2': (x * .7, 0, -z)}
def bicada(Z):                                                             # orelhas para tras, sobe de lado, cai em parafuso de bico e freia abrindo as orelhas
    g = lambda rx, ry, rz, x, z, s, asa, f, fz=0: {'corpo': (rx, ry, rz), 'pos': (x, 0, z), 'salto': s, **par('asa', asa * .10, 0, asa * .26), 'vela': (-rx * .15, 0, 0), **fi(f, fz)}
    return cena((0, Z), (.15, g(-16, 0, -10, -.04, -.10, .24, 14, 14)), (.28, g(-28, -18, -16, -.06, -.18, .30, 24, 24)), (.36, g(-10, 40, 60, 0, -.04, .32, -24, 0, 14)), (.46, g(56, 0, 0, .02, .24, .16, -36, -44), 'cai'), (.52, g(62, 0, 0, .02, .28, .14, -38, -50), 'bate'), (.62, g(-22, 0, 8, .02, .20, .20, 34, 30, 18), 'bate'), (.80, g(-8, 0, -4, 0, .08, .20, 12, 8, 6)), (1, Z))
def paira(Z):
    def f(t): u = lambda d=0., k=1: 2 * np.pi * (k * t + d); return {'corpo': (20 + 4 * np.sin(u(0, 2)), 5 * np.sin(u()), 9 * np.sin(u())), 'salto': .15 + .030 * np.cos(u(.1, 2)), **par('asa', 4 * np.sin(u(-.05, 2)), 0, 8 * np.sin(u(-.05, 2))), 'vela': (4 * np.sin(u(-.12, 2)), 0, 3 * np.sin(u(-.1))), 'fita1': (-24, 0, 9 * np.sin(u(-.1))), 'fita2': (-16, 0, 13 * np.sin(u(-.22))), 'cauda1': (-24, 0, 9 * np.sin(u(-.15))), 'cauda2': (-16, 0, 13 * np.sin(u(-.27)))}
    return f
anima_voa(m, .14, 7, ritmo=2, golpe='mergulho', queda='costas', cenas=dict(ataque=bicada, andar=paira), tempos=dict(ataque=1.35, andar=1.1), deita={'corpo': (-74, 16, 6), 'asa_E': (0, 0, -7), 'asa_D': (0, 0, 5), 'fita1': (0, 0, 18), 'fita2': (0, 0, 12), 'cauda1': (0, 0, -22), 'cauda2': (0, 0, -14)})
if __name__ == '__main__': salva(m, __file__)
