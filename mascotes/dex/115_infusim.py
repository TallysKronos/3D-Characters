"""115 Infusim: cubo de porcelana dentro da xicara de proa, topete rosa em caracol, folhas-braco, alca e etiqueta de cha."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from cenas import *
from pele import Pele

TEAL, AGUA, BR, ROSA = rampa('04484e', '08686e', '0e8284', '2ca49e'), rampa('0c8c86', '18bcae', '3ce0cc', '7cf4e4'), rampa('c8b49c', 'ecdfc4', 'fdf2d8', 'fffaec'), rampa('b83c44', 'dc5a60', 'fa7478', 'ff9c98')
OURO, TINTA = rampa('a86c08', 'dca014', 'f8c430', 'ffe07c'), rampa('120c10'); te, ag, br, rs, ou = liso(TEAL, .10), liso(AGUA, .10), liso(BR, .08), liso(ROSA, .12), liso(OURO, .10)
m = Mascote('Infusim', (1024, 1024), 3400, min_tri=300)
m.osso('corpo', None, (0, .40, 0)); m.osso('cacho', 'corpo', (.0, .640, .02)); m.osso('asa', 'corpo', (.215, .300, .080), True); m.osso('alca', 'corpo', (.240, .440, -.140)); p = Pele(m, 1100, .0125, .03)
# cubo de quina viva, um pouco mais largo embaixo, rosto cheio
p.gomo('corpo', [(0, .625, 0, .172, .150), (0, .600, 0, .205, .178), (0, .500, .004, .222, .194), (0, .380, .004, .232, .200), (0, .260, 0, .205, .175)], 'corpo', .03, quad=5.5, ponta=.25); p.gomo('bochecha', [(.125, .365, .150, .070, .058)], 'corpo', .06); p.gomo('orbita', [(.092, .448, .222, .038, .014), (.092, .438, .222, .038, .014)], 'corpo', .03, cava=True)
def cp(t):
    a, y, f = abs(t.x), t.y, abs(t.n[..., 2]) > .45; w = .150 + .10 * (.62 - y); t.cor(AGUA, luz=t.luz + .04); fr = f & (a < w); t.cor(BR, fr, luz=t.luz * .45 + .50); t.cor(ROSA, (t.y > .622) | (t.n[..., 1] > .6) | (fr & (y > .500 + a * .76)), luz=t.luz * .6 + .34); t.cor(TINTA, f & (abs(a - w) < .0045), luz=0.)
    f = fr & (t.z > 0); X, Z = a - .092, y - .440; e = lambda k: f & (((X + .12 * Z) / (.031 * k)) ** 2 + (Z / (.052 * k)) ** 2 < 1); t.cor(TINTA, e(1.18) & (Z > .012), luz=0.); t.cor(TEAL, e(1), luz=.26); t.cor(TEAL, e(.76) & (Z < .0), luz=.72); t.cor(BR, f & ((X - .008) ** 2 + (Z - .024) ** 2 < .0110 ** 2), luz=.95)
    t.cor(TINTA, f & ((a / .023) ** 2 + ((y - .345) / .031) ** 2 < 1), luz=0.); t.cor(ROSA, f & ((a / .015) ** 2 + ((y - .342) / .022) ** 2 < 1), luz=.55); t.cor(ROSA, f & (((a - .160) / .024) ** 2 + ((y - .372) / .015) ** 2 < 1), luz=.92); s = (t.x > 0) & f; t.cor(BR, s & (((abs(t.x - .140) < .013) & (abs(y - .592) < .013)) | ((abs(t.x - .115) < .011) & (abs(y - .568) < .011))), luz=.9); return t.img
p.faz(cp, [((.06, .42, .2), .16, 2.2)])
# xicara de proa: barca funda, bordas dos lados mais altas, quilha embaixo
def pires(t): t.cor(TEAL, luz=t.luz + .02); t.cor(AGUA, (t.r < .10) & (t.u < .62), luz=.45); q = lambda x, y, k: (abs(t.x - x) + abs(t.y - y)) < k; t.cor(AGUA, (t.z > 0) & (q(-.130, .225, .024) | q(-.100, .193, .024) | q(-.158, .193, .017)), luz=.7); return t.img
TH = np.linspace(0, 360, 17); an = lambda y, sobe, w, d, z=0: [(w * np.sin(np.radians(g)) * (1 + .10 * abs(np.sin(np.radians(g))) ** 6), y + sobe * abs(np.sin(np.radians(g))) ** 3, z + d * np.cos(np.radians(g))) for g in TH]
chapa(m, 'corpo', [an(.300, .125, .340, .290), an(.235, .085, .315, .265), an(.160, .040, .235, .195), an(.105, .010, .130, .105), an(.080, 0, .004, .004)], .016, pires, (0, -1, 0), False, 1.2)
# topete de vapor em caracol, grosso
C = [(-.01, .610, .02, .020), (.030, .690, .02, .066), (.090, .780, .015, .092), (.100, .900, .01, .100), (.018, .990, .005, .098), (-.105, .975, .0, .088), (-.155, .870, .0, .074), (-.105, .785, .005, .060), (-.030, .805, .01, .046), (-.022, .866, .015, .026)]; T = uni(np.gradient(np.array(C)[:, :3], axis=0))
m.tubo('cacho', [(*q[:3], q[3], q[3] * .9) for q in C], lambda t: t.cor(ROSA, luz=t.luz + .06).img, 8, livre=True, tang=T, corte=[np.cross(t, V(0, 0, 1)) for t in T], dens=1.1)
# folhas-braco abertas para cima, em calha
def fo(t): t.cor(BR, luz=t.luz * .4 + .52); t.cor(ROSA, (t.r > .30 + .9 * abs(t.c - .5)) | (t.c > .86), luz=t.luz * .5 + .38); q = (abs(t.r - .80) < .07) & (abs(t.c - .42) < .10) | (abs(t.r - .66) < .06) & (abs(t.c - .60) < .09); t.cor(BR, q, luz=.85); t.cor(TINTA, (t.beira < .005) & (t.u < .62) & (t.r < .985) & (t.r > .015), luz=0.); return t.img
chapa(m, 'asa', [[(.200, .270, .215), (.245, .270, .150), (.265, .340, .060)], [(.310, .300, .290), (.375, .320, .190), (.390, .440, .070)], [(.455, .400, .290), (.510, .420, .185), (.505, .560, .090)], [(.545, .530, .250), (.580, .550, .180), (.560, .640, .130)]], .022, fo, (-.6, .7, .3), True, 1.4)
# alca e etiqueta
friso(m, 'alca', [V(.215, .530, -.150), V(.310, .600, -.180), V(.410, .565, -.205), V(.415, .450, -.205), V(.340, .375, -.185), V(.255, .360, -.150)], .040, ag, False, 6)
m.osso('fita1', 'corpo', (.100, .610, -.100)); friso(m, 'fita1', [(.100, .600, -.090), (.150, .690, -.115), (.225, .735, -.135), (.290, .800, -.145), (.370, .835, -.150)], .0175, ou, False, 6); bola(m, 'fita1', (.382, .838, -.150), .042, ou, n=8)
m.osso('fita2', 'fita1', (.390, .815, -.150)); c = V(.460, .710, -.150); u, v = uni(V(1, -.45, 0)), uni(V(.45, 1, 0)); chapa(m, 'fita2', [[c - u * .070 + v * .088, c + u * .070 + v * .088], [c - u * .070 - v * .088, c + u * .070 - v * .088]], .022, lambda t: (t.cor(ROSA, luz=.60), t.cor(BR, (abs(t.c - .5) < .28) & (abs(t.r - .5) < .30), luz=.8), t.img)[-1], (0, 0, 1), False, 1.4)
vap = lambda a, z=0: {'cacho': (a, 0, z), 'fita1': (a * .4, 0, z * .5), 'fita2': (a * .6, 0, -z)}
def respingo(Z):                                                           # concept: encolhe, espia, e joga o cha para a frente
    g = lambda x, r, z, s, a, c, w=0: {'corpo': (x, 0, r), 'pos': (0, 0, z), 'salto': s, **par('asa', 0, 0, a), **vap(c, w)}
    return cena((0, Z), (.18, g(-14, -8, -.10, .10, 26, -14)), (.32, g(-30, -6, -.16, .13, 38, -26)), (.44, g(48, 4, .20, .24, -30, 34), 'bate'), (.53, g(54, 4, .24, .20, -34, 22)), (.66, g(12, 8, .16, .12, 14, -20, 8)), (.78, g(-10, -6, .06, .18, 20, 10, -6)), (1, Z))
def boia_(Z):
    def f(t): u = lambda d=0.: 2 * np.pi * (t + d); return {'corpo': (8 + 5 * np.cos(2 * u()), 5 * np.sin(u()), 11 * np.sin(u())), 'pos': (.02 * np.sin(u(-.1)), 0, 0), 'salto': .11 + .045 * abs(np.sin(u(.25))), **par('asa', 0, 0, 14 * np.cos(2 * u(-.1))), **vap(9 * np.cos(2 * u(-.2)), -10 * np.sin(u(-.14)))}
    return f
anima_voa(m, .10, 16, ritmo=2, golpe='mergulho', queda='frente', cenas=dict(ataque=respingo, andar=boia_), tempos=dict(ataque=1.4, andar=1.0), mexe={'cacho': (3, 0, 4), 'alca': (0, 0, 0)}, deita={'corpo': (6, 16, -82), 'asa_E': (0, 0, 50), 'asa_D': (0, 0, -75), 'cacho': (0, 0, -14)})
if __name__ == '__main__': salva(m, __file__)
