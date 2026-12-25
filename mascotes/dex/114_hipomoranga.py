"""114 Hipomoranga: cavalo-marinho de abobora em S, gomos fundos com janelas acesas, asas de morcego em varetas e cauda em caracol."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from cenas import *
from pele import Pele, regua

LAR, ROXO, CREM, MAD = rampa('7c2c08', 'c04c0c', 'ee7418', 'fca044'), rampa('2c1024', '481c3a', '642c50', '8c4a70'), rampa('b8986c', 'e0c898', 'f8ecc4', 'fffae4'), rampa('7c4c14', 'b07c28', 'dcac50', 'f4d08c')
OLIVA, LUZ_, TINTA = rampa('2e3010', '4a4c1c', '6c6e2c', '94944a'), rampa('d88c08', 'fcc81c', 'fff080'), rampa('140a08'); la, rx, cr, md, ol = liso(LAR, .10), liso(ROXO, .12), liso(CREM, .08), liso(MAD, .10), liso(OLIVA, .12)
m = Mascote('Hipomoranga', (1024, 1024), 6000)
m.osso('corpo', None, (0, .540, 0)); m.osso('cabeca', 'corpo', (0, .715, -.040)); m.osso('broto', 'cabeca', (0, .915, -.010)); m.osso('asa', 'corpo', (.045, .660, -.080), True); m.osso('ponta', 'asa', (.225, .705, -.170), True); m.osso('gola', 'corpo', (.070, .655, .050), True)
p = Pele(m, 2300, .0105, .03); H = (0, 1, 0)
# abobora de gomos de verdade: um rolo por gomo em volta do miolo
p.gomo('miolo', [(0, .620, -.004, .100, .098), (0, .530, 0, .130, .126), (0, .440, -.006, .080, .080)], 'corpo')
for i in range(6):
    g = np.pi * i / 5; s, c = np.sin(g), np.cos(g); s = 0 if i in (0, 5) else s; p.gomo(f'g{i}', [(r * s, y, z0 + r * .96 * c, w) for y, r, w, z0 in ((.655, .046, .026, -.012), (.618, .092, .044, -.006), (.560, .118, .054, 0), (.495, .116, .052, 0), (.440, .084, .040, -.004), (.396, .036, .024, -.012))], 'corpo', .004)
L, volta = regua(1.36, (0, .800, -.03), (0, .822, -.03))
p.gomo('pescoco', [(0, .625, -.020, .060, .058), (0, .690, -.048, .050, .054), (0, .750, -.066, .046, .054), (0, .810, -.060, .050, .060)], [('corpo', 0), ('cabeca', 1)], .02)
p.gomo('cabeca', L((0, .838, -.080, .040, .046), (0, .846, -.020, .054, .064), (0, .838, .034, .044, .050), (0, .815, .085, .024, .027), (0, .803, .140, .018, .019), (0, .802, .180, .027, .027)), 'cabeca', .03, frente=H, quad=2.3); p.gomo('cenho', L((.012, .866, .066, .011), (.034, .874, .040, .014), (.052, .884, .004, .010)), 'cabeca', .015); p.gomo('orbita', L((.026, .842, .066, .011), (.052, .848, .034, .012)), 'cabeca', .012, cava=True); p.gomo('papada', L((0, .786, .020, .026, .020), (0, .782, -.030, .036, .024)), 'cabeca', .02, frente=H); p.gomo('narina', L((0, .802, .205, .013), (0, .802, .190, .013)), 'cabeca', .006, frente=H, cava=True)
G5 = tuple(f'g{i}' for i in range(6))
def couro(t):
    t.cor(LAR, luz=t.luz + .02); ab = t.eh('miolo', *G5); g = np.arctan2(abs(t.x), t.z); k = g / np.pi * 5; c = abs(k - np.round(k)); t.cor(TINTA, ab & (c > .455) & (t.y < .640), luz=0.); d = c / .27 + abs(t.y - .552) / .066; f = ab & (g < 2.2); t.cor(TINTA, f & (d < 1.22), luz=0.); t.cor(LUZ_, f & (d < 1), luz=.90 - .45 * d)
    a, y, z = volta(t); cab = t.eh('cabeca', 'cenho', 'orbita', 'papada', 'narina'); t.cor(LAR, t.eh('pescoco', 'cabeca') & (abs(a - .026) < .0018) & (z < .0), luz=.12)
    t.cor(ROXO, cab & (z > -.03) & poli(z, y, [(.160, .812), (.100, .836), (.066, .852), (.050, .892), (.036, .872), (.012, .912), (.004, .876), (-.026, .892), (-.012, .850), (-.030, .826), (.018, .818), (.060, .804), (.110, .798)]), luz=t.luz + .04)
    e = lambda k: cab & (a > .014) & (((z - .044) / (.025 * k)) ** 2 + ((y - .846 + .30 * (z - .044)) / (.0175 * k)) ** 2 < 1) & (y < .864 - .45 * (z - .044)); t.cor(TINTA, e(1.32), luz=0.); t.cor(LUZ_, e(1), luz=.55); t.cor(TINTA, e(1) & (abs(z - .048) < .0048), luz=0.); t.cor(BR_, e(1) & ((z - .056) ** 2 + (y - .851) ** 2 < .0036 ** 2), luz=.95); t.cor(TINTA, t.eh('narina'), luz=0.); return t.img
BR_ = rampa('fff8e8'); p.faz(couro, [(L((0, .84, .05))[0][:3], .10, 3.)])
[aro(m, o, c, r, r * 1.05, .0090, md, 12, n) for o, c, r, n in (('cabeca', (0, .775, -.066), .056, (0, 1, .15)), ('corpo', (0, .722, -.058), .057, (0, 1, .25)), ('corpo', (0, .666, -.030), .070, (0, 1, .2)))]
# talo em dois caracois verdes
for s, R, h, vo in ((1, .062, .115, 1.15), (-1, .044, .076, 1.05)):
    n = 11; c = V(.036 * s + R * s * .5, .925 + h, -.010); q = [(.010 * s, .900, -.010, .026), (.016 * s, .945, -.010, .022)]
    for i in range(n): k = i / (n - 1); a = np.pi + 2 * np.pi * vo * k; r = R * (1 - .68 * k); q.append((c[0] + s * r * np.cos(a), c[1] + r * np.sin(a), -.010, .0195 * (1 - .50 * k)))
    T = uni(np.gradient(np.array(q)[:, :3], axis=0)); m.tubo('broto', [(*w[:3], w[3], w[3]) for w in q], ol, 7, livre=True, tang=T, corte=[np.cross(t, V(0, 0, 1)) for t in T])
no_flor(m, 'cabeca', (0, .912, -.012), .030, .022, ol, (0, 1, 0), k=6)
# asas de morcego grandes: varetas curvas do ombro, pano roxo em gomos com barra creme
O = V(.045, .660, -.080); PT = [V(.150, .985, -.200), V(.275, .885, -.240), V(.310, .715, -.240), V(.250, .555, -.200)]
def as_(t): t.cor(ROXO, luz=t.luz * .6 + .22 + .12 * (abs(t.c - .5) > .3)); t.cor(CREM, (t.r > .76 - .16 * np.sin(t.c * np.pi)) & (t.u < .66), luz=t.luz * .4 + .48); return t.img
B_ = lambda q: O + (q - O) * .52 + V(0, .018, .030)
for a, b_ in zip(PT, PT[1:]): c = (a + b_) / 2; v = O + (c - O) * .80; chapa(m, 'asa', [[O, O + V(0, -.001, 0), O + V(0, -.002, 0)], [B_(a), O + (v - O) * .55 + V(0, .012, .012), B_(b_)], [a, v, b_]], .008, as_, (.4, 0, 1), True, 1.3)
for q in PT: friso(m, 'asa', [O, B_(q) + V(0, 0, .004), O + (q - O) * .82 + V(0, .010, .014), q], .0110, md, True, 6); bola(m, 'asa', q, .0190, md, True, 7)
m.tubo('ponta', [(.225, .705, -.182, .012, .012), (.240, .705, -.186, .012, .012)], md, 5, (0, 1, 0), True)
# golinha de asas pequenas na frente
Og = V(.030, .668, .078); QG = [V(.135, .725, .120), V(.205, .660, .105), V(.185, .575, .125), V(.108, .578, .165)]
for a, b_ in zip(QG, QG[1:]): c = (a + b_) / 2; v = Og + (c - Og) * .76; chapa(m, 'gola', [[Og, Og + V(0, -.001, 0), Og + V(0, -.002, 0)], [Og + (a - Og) * .5 + V(0, 0, .014), Og + (v - Og) * .52 + V(0, 0, .014), Og + (b_ - Og) * .5 + V(0, 0, .014)], [a, v, b_]], .007, as_, (.3, .2, 1), True, 1.3)
[friso(m, 'gola', [Og, Og + (q - Og) * .5 + V(0, 0, .018), q], .0080, md, True, 5) for q in QG]; friso(m, 'corpo', [(.106, .650, .040), (.066, .664, .084), (0, .668, .102)], .0110, ol, True, 5); [bola(m, 'corpo', q, .0175, ol, w, 7) for q, w in (((0, .668, .104), False), ((.062, .664, .088), True))]
# cauda anelada em caracol, virada para o lado
C0 = [(0, .420, -.016, .064), (0, .345, -.055, .060), (0, .260, -.078, .056), (0, .175, -.060, .052), (0, .112, .000, .047), (0, .104, .082, .042), (0, .150, .142, .036), (0, .222, .142, .031), (0, .262, .094, .026), (0, .240, .046, .021), (0, .200, .054, .016), (0, .192, .080, .010)]; C1 = gira_y(C0, 48)
def cd(t): t.cor(OLIVA, luz=t.luz * .8 + .10); w = (t.v * 3) % 1; t.cor(ROXO, abs(w - .5) < .28, luz=t.luz * .7 + .16); d = abs(w - .5) / .27 + abs(t.u - .45) / .26; t.cor(TINTA, d < 1.2, luz=0.); t.cor(LAR, d < 1, luz=t.luz * .5 + .42); return t.img
rabiola(m, 'cauda', 'corpo', C1, cd, (0, 3, 6), 9, 1., (.6, 0, -.8))
P = [V(*q[:3]) for q in C1]
for i, o in ((1, 'cauda1'), (2, 'cauda1'), (3, 'cauda2'), (4, 'cauda2'), (5, 'cauda2'), (6, 'cauda3'), (7, 'cauda3'), (8, 'cauda3'), (9, 'cauda3')): aro(m, o, P[i], C1[i][3] * 1.08, C1[i][3] * 1.08, .0085, md, 9, tuple(P[i + 1] - P[i - 1]))
u = P[4]; m.osso('fita1', 'cauda2', u - V(0, .040, 0)); friso(m, 'fita1', [u - V(0, .040, 0), u - V(.004, .062, 0), u - V(0, .080, 0)], .0110, ol, False, 6)
for s, c in ((-1, CREM), (1, LAR)):                                          # folhas de bordo: tres pontas
    b0 = u - V(0, .076, 0)
    for (dx, dy, w) in ((.050 * s, -.120, .034), (.088 * s, -.066, .024), (.006 * s, -.086, .020)): e = V(dx, dy, .004); lamina(m, 'fita1', [(*(b0 + V(.010 * s, -.012, 0)), .010), (*(b0 + e * .55), w), (*(b0 + e), .002)], .009, liso(c, .08), (0, 0, 1), .007, False)
gol = lambda z: par('gola', 0, 0, z); rab = lambda a, b_=None: {'cauda1': (a, 0, 0), 'cauda2': (a if b_ is None else b_, 0, 0), 'cauda3': (a if b_ is None else b_, 0, 0)}
def lanterna(Z):                                                           # concept: puxa as cordas, enche as janelas e da uma bicada com o corpo todo; rabada no fim
    g = lambda x, h, z, s, asa, go, c, y=0: {'corpo': (x, y, 0), 'cabeca': (h, -y * .5, 0), 'pos': (0, 0, z), 'salto': s, **par('asa', 0, asa * .5, asa), **par('ponta', 0, 0, 0), **gol(go), **rab(c), 'broto': (-h * .4, 0, 0)}
    return cena((0, Z), (.18, g(-16, 14, -.10, .14, 30, 24, 10)), (.30, g(-26, 22, -.16, .17, 42, 34, 16)), (.41, g(30, 14, .24, .09, -30, -24, -14), 'bate'), (.50, g(26, 24, .28, .08, -24, -16, -8)), (.62, g(-34, 26, .26, .16, 26, 10, -26, 0), 'bate'), (.70, g(-30, 24, .25, .15, 18, 6, -16)), (.86, g(6, -4, .08, .13, -8, 0, 4)), (1, Z))
def nada(Z):
    def f(t): u = lambda d=0., k=1: 2 * np.pi * (k * t + d); return {'corpo': (12 + 5 * np.sin(u()), 0, 3 * np.cos(u())), 'cabeca': (-8 - 5 * np.sin(u(-.12)), 0, 0), 'salto': .13 + .030 * np.cos(u(.1)), **par('asa', 0, 8 * np.cos(u(-.1, 2)), 24 * np.sin(u(0, 2))), **par('ponta', 0), **gol(9 * np.sin(u(-.15, 2))), 'cauda1': (9 * np.sin(u(-.16)), 0, 0), 'cauda2': (10 * np.sin(u(-.28)), 0, 0), 'cauda3': (12 * np.sin(u(-.40)), 0, 0), 'fita1': (8 * np.sin(u(-.45)), 0, 0), 'broto': (4 * np.sin(u(-.3)), 0, 0)}
    return f
anima_voa(m, .10, 20, ritmo=3, golpe='mergulho', queda='frente', cenas=dict(ataque=lanterna, andar=nada), tempos=dict(ataque=1.6, andar=1.2), mexe={'gola': (0, 0, 6), 'broto': (3, 0, 3)}, deita={'corpo': (6, -20, 84), 'cabeca': (10, 0, 14), 'asa_E': (0, 0, 20), 'asa_D': (0, 0, 60), 'cauda1': (8, 0, 0), 'cauda2': (10, 0, 0)})
if __name__ == '__main__': salva(m, __file__)
