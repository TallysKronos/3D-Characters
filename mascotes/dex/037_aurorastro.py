"""037 Aurorastro: guardia da aurora, de cajado e asa-capa em arco."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from dobra import segura

PELO, ROXO, LILAS, OSSO = rampa('aa90b3', 'dcd0e2', 'f6eef8', 'fffcff'), rampa('241c40', '332956', '4c4072', '66588e'), rampa('9373ae', 'b88cd0', 'd8a1f1', 'ecc8fa'), rampa('b8a898', 'dccfc0', 'f9eced', 'fffaf4')
AURO, MENTA, BOCA, TINTA = rampa('0c6c74', '0c9298', '0eb6b7', '40d4cc'), rampa('58d0c0', '78e8d8', '9afbea', 'd0fff6'), rampa('a02838', 'd84c54'), rampa('140c24'); pl, rx, ll, os_ = liso(PELO, -.06), liso(ROXO), liso(LILAS, .06), liso(OSSO, .10)
m = Mascote('Aurorastro', (1024, 512), 5500)
bipede(m, (0, .43, 0), (0, .48, 0), (0, .665, .005), (.074, .605, 0), (.112, .500, -.005), (.136, .385, .015), (.040, .420, 0), (.078, .275, .035), (.102, .100, -.025))
m.osso('cajado', 'mao_D', (-.141, .355, .030)); m.osso('vela', 'tronco', (.045, .590, -.060)); m.osso('saia', 'quadril', (.045, .465, 0), True); m.osso('crista', 'cabeca', (0, .740, -.040))
pk = lambda k=.40: (lambda t: (t.cor(PELO, luz=t.luz * .55 + k - .22 * (t.v < .2)), t.cor(LILAS, t.v > .72, luz=.62), t.img)[-1]); pe_l = lambda t: (t.cor(LILAS, luz=t.luz * .6 + .22), t.cor(OSSO, t.beira < .007, luz=.85), t.img)[-1]; mo = metal(OSSO, .72, .20, .008)
def cara(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(PELO, luz=t.luz * .5 + .36); t.cor(ROXO, (z > .0) & poli(z, y, [(.0, .735), (.045, .745), (.085, .728), (.120, .706), (.080, .708), (.040, .712), (.0, .705)]), luz=.4); t.cor(ROXO, (z > .118) & (y > .692), luz=.1); t.cor(TINTA, (z > .045) & (abs(y - .684 + .10 * (z - .13)) < .0032), luz=0.); t.cor(BOCA, (z > .06) & (y < .681 - .10 * (z - .13)) & (y > .672), luz=.5)
    olhar(t, (.032, .727, .048), (.55, .20, .80), .017, .012, (rampa('6c2c9c'), rampa('c078f0')), bravo=.40, cilio=.6, palpebra=.62, pupila=.24); return t.img
molde(m, 'cabeca', [[(0, .690, .146)] * 6, [(0, .706, .128), (.009, .705, .127), (.013, .696, .124), (.012, .684, .120), (.007, .676, .116), (0, .674, .115)], [(0, .726, .082), (.016, .724, .080), (.025, .708, .076), (.024, .686, .072), (.014, .670, .070), (0, .667, .070)],
    [(0, .760, .040), (.026, .757, .038), (.045, .730, .028), (.042, .694, .026), (.024, .666, .030), (0, .660, .032)], [(0, .778, -.010), (.032, .772, -.012), (.054, .735, -.016), (.050, .690, -.016), (.030, .660, -.010), (0, .654, -.008)], [(0, .756, -.055), (.026, .750, -.055), (.044, .725, -.055), (.042, .690, -.052), (.026, .662, -.046), (0, .658, -.046)], [(0, .715, -.085)] * 6], cara, 2.5)
# visor de lua crescente, com o cristal na testa; orelhas e crina em mechas
VZ = ((.712, .172, .06), (.750, .134, .42), (.784, .096, .95), (.820, .060, .74), (.856, .018, .46), (.890, -.038, .24), (.905, -.110, .03))
L = [[(0, y, z + .004), (.030 * w, y + .006, z - .020 * w), (.044 * w, y + .010, z - .052 * w)] for y, z, w in VZ]
chapa(m, 'cabeca', L, .008, metal(OSSO, .85, .06, 0), (.3, .3, 1), dens=1.3); m.tubo('cabeca', [(0, .742, .150, 0, 0), (0, .770, .120, .015, .011), (0, .806, .082, 0, 0)], lambda t: (t.cor(AURO, luz=.42 + .4 * (t.y > .770)), t.cor(MENTA, abs(t.x) < .003, luz=.98), t.img)[-1], 4, (0, .5, 1), dens=1.6)
m.tubo('cabeca', [(.034, .768, .000, .016, .010), (.046, .794, -.004, .017, .010), (.050, .812, -.008, .008, .005)], lambda t: (t.cor(PELO, luz=t.luz * .4 + .4), t.cor(ROXO, (t.u < .3) & (t.v > .15) & (t.v < .8), luz=.3), t.img)[-1], 7, par=True)
for a, b, c, r in (((.036, .748, .010), (.066, .772, -.030), (.092, .806, -.075), .016), ((.044, .728, .000), (.082, .738, -.035), (.104, .746, -.085), .019), ((.042, .700, .006), (.074, .694, -.020), (.094, .664, -.050), .018), ((.032, .676, .016), (.052, .650, .000), (.060, .618, -.030), .016)): mecha(m, 'cabeca', a, b, c, r, pk())
for i, (q, r, d) in enumerate((([(0, .770, -.020), (0, .815, -.075), (0, .822, -.140), (0, .800, -.200), (0, .835, -.270)], .036, False), ([(.022, .752, -.035), (.042, .775, -.095), (.050, .765, -.165), (.056, .735, -.225), (.060, .765, -.300)], .038, True), ([(0, .730, -.050), (0, .735, -.115), (0, .705, -.180), (0, .672, -.230), (0, .690, -.300)], .042, False),
    ([(.024, .705, -.035), (.050, .700, -.090), (.060, .660, -.145), (.062, .615, -.185), (.070, .610, -.250)], .038, True), ([(0, .690, -.040), (0, .655, -.090), (0, .605, -.120), (0, .555, -.160)], .038, False))): fita_pelo(m, 'crista', q, r * .84, pk((.30, .02)[i % 2]), d)
aumenta(m, 'cabeca', 1.20, (0, .670, .0)); aumenta(m, 'crista', 1.20, (0, .670, .0))
def torso(t): a, y = abs(t.x), t.y; t.cor(PELO, luz=t.luz * .55 + .28); t.cor(ROXO, (a > .030 + .30 * abs(y - .545)) & (y < .600), luz=.35); t.cor(ROXO, (t.u < .4) & (abs(y - .500 - .5 * a) < .004), luz=.35); return t.img
m.tubo('tronco', [(0, .690, 0, .030, .032), (0, .645, 0, .040, .040), (0, .615, 0, .078, .050), (0, .570, .004, .070, .056), (0, .515, 0, .044, .040), (0, .470, 0, .046, .040)], torso, 9, dens=1.4)
for a, b, c, r, q in (((.026, .668, .022), (.050, .640, .048), (.062, .596, .058), .024, True), ((.036, .660, -.014), (.066, .628, -.044), (.080, .572, -.066), .028, True), ((0, .660, -.030), (0, .610, -.070), (0, .530, -.078), .030, False)): mecha(m, 'tronco', a, b, c, r, pk(), q)
chapa(m, 'tronco', [[(0, .650, .056), (.020, .628, .054), (.036, .618, .044)], [(0, .612, .076), (.034, .606, .068), (.064, .600, .042)], [(0, .565, .080), (.026, .562, .070), (.052, .566, .044)], [(0, .512, .064), (.010, .524, .060), (.028, .542, .046)], [(0, .470, .050), (.003, .484, .050), (.010, .510, .046)]], .008, mo, dens=1.3)
m.tubo('tronco', [(0, .580, .070, .024, .046), (0, .580, .088, .018, .036), (0, .580, .098, 0, 0)], lambda t: (t.cor(AURO, luz=.40 + .4 * (t.y > .58) - .15 * (t.u > .5)), t.cor(MENTA, (abs(t.x) < .0028) | (abs(t.y - .580) < .0028), luz=.98), t.img)[-1], 4, (0, 1, 0), dens=2.2)
for s in (-1, 1): friso(m, 'tronco', [(.052, .645, .040 * s), (.080, .640, .044 * s), (.092, .600, .046 * s), (.070, .560, .052 * s)], .008, os_, True, 5, ponta=True)
# ombro de penas em tres camadas
for k, (a, b, c, d, w) in enumerate((((.060, .640, 0), (.106, .664, 0), (.150, .652, -.004), (.200, .676, -.010), .046), ((.066, .618, 0), (.112, .634, 0), (.148, .612, -.004), (.188, .618, -.010), .042), ((.072, .596, 0), (.108, .602, 0), (.132, .574, -.004), (.156, .564, -.010), .036))): lamina(m, 'braco', [(*a, w * .7), (*b, w), (*c, w * .62), (*d, .002)], .007, pe_l if k % 2 else metal(PELO, .6, .26, .007), (.1, .55, .85), .014, dens=1.1)
m.tubo('braco', [(.074, .612, 0, .027, .029), (.094, .555, -.002, .026, .028), (.112, .495, -.005, .019, .020)], lambda t: (t.cor(PELO, luz=t.luz * .6 + .30), t.cor(ROXO, (abs(t.v - .55 - .10 * np.cos(t.u * 3)) < .17), luz=t.luz * .5 + .2), t.img)[-1], 7, par=True, tampa=False)
fx = lambda y: (.112 + (.500 - y) * .209, -.005 + (.500 - y) * .174)
chapa(m, 'antebraco', [arco(fx(.524), .036, .040, .520, 30, 220, 5, -.050), arco(fx(.496), .030, .034, .496, -40, 230, 5), arco(fx(.450), .025, .028, .450, -70, 240, 5), arco(fx(.402), .024, .027, .404, -80, 250, 5, .020)], .006, metal(PELO, .62, .26, .007, lambda t: t.cor(ROXO, (abs(t.c - .5) < .10 * np.sin(np.pi * np.clip(t.r * 1.2 - .1, 0, 1))), luz=.35)), (1, 0, 0), dens=1.1); m.tubo('antebraco', [(.112, .512, -.008, .019, .021), (.136, .385, .015, .014, .016)], rx, 6, par=True, tampa=False)
m.tubo('mao', [(.136, .392, .014, .014, .017), (.140, .355, .022, .021, .021), (.142, .338, .026, .016, .016)], rx, 6, par=True)
for d in (-1, 0, 1): a, b, c, e = V(.144 + d * .003, .344, .026 + d * .013), V(.154 + d * .003, .318, .034 + d * .015), V(.148 + d * .003, .296, .044 + d * .016), V(.134, .276, .054 + d * .016); m.tubo('mao', [(*a, .0078, .0078), (*b, .0082, .0082), (*c, .0064, .0064)], rx, 5, par=True, tampa=False); m.cone('mao', c - (c - b) * .1, e, .0062, os_, 4, True)
a, b, c = V(.126, .362, .034), V(.116, .338, .048), V(.118, .314, .058); m.tubo('mao', [(*a, .0078, .0078), (*b, .0074, .0074)], rx, 5, par=True, tampa=False); m.cone('mao', b, c, .0062, os_, 4, True)
m.tubo('quadril', [(0, .490, 0, .046, .040), (0, .440, 0, .062, .050), (0, .385, 0, .036, .034)], pl, 8)
def coxa(t): t.cor(PELO, luz=t.luz * .55 + .26); t.cor(ROXO, (np.hypot((t.v - .62) / .62, (t.u - .34) / .30) < 1) & (np.hypot((t.v - .78) / .60, (t.u - .24) / .22) > 1), luz=t.luz * .4 + .15); t.cor(ROXO, t.u > .90 - .35 * t.v ** 2, luz=.2); return t.img
m.tubo('coxa', [(.040, .440, 0, .038, .046), (.060, .350, .018, .036, .044), (.078, .270, .034, .024, .026)], coxa, 7, par=True, tampa=False, dens=1.2); m.tubo('canela', [(.077, .300, .044, .012, .012), (.080, .265, .032, .027, .029), (.094, .170, .0, .021, .024), (.102, .095, -.026, .017, .019)], lambda t: (t.cor(ROXO, luz=t.luz * .6 + .2), t.cor(PELO, t.y > .165 + .16 * abs(t.u - .35) * 2, luz=t.luz * .55 + .28), t.img)[-1], 7, par=True, tampa=False)
for a, b, c, r in (((.078, .300, -.004), (.086, .290, -.030), (.092, .318, -.062), .018), ((.098, .290, .020), (.112, .270, .010), (.124, .290, -.020), .014)): mecha(m, 'canela', a, b, c, r, pk())
m.tubo('pe', [(.102, .085, -.034, .020, .026), (.103, .060, -.022, .030, .040), (.106, .042, .022, .036, .036), (.107, .032, .050, .032, .028)], rx, 8, (0, 1, 0), True)
for d in (-1, 0, 1): a, b = V(.107 + d * .024, .034, .034), V(.108 + d * .029, .026, .076 - abs(d) * .010); m.tubo('pe', [(*a, .015, .020), (*(a + (b - a) * .55), .0165, .022), (*b, .012, .015)], rx, 6, (0, 1, 0), True); m.cone('pe', b - V(0, -.003, .008), b + V(d * .003, -.022, .036), .0115, os_, 4, True, frente=(0, 1, 0))
# saia de petalas e caudas
sp = lambda t: (t.cor(LILAS, luz=.50 + .26 * (t.u > .5)), t.cor(PELO, np.minimum.reduce(t.borda) < .006, luz=.8), t.img)[-1]
lamina(m, 'saia', [(.014, .490, .044, .014), (.060, .478, .062, .040), (.120, .420, .062, .040), (.165, .335, .046, .002)], .007, pe_l, (.3, .4, 1), .016); lamina(m, 'saia', [(.030, .492, .024, .014), (.082, .486, .024, .040), (.150, .440, .010, .036), (.212, .378, -.010, .002)], .007, pe_l, (.4, .8, .5), .016); lamina(m, 'saia', [(.030, .488, -.024, .014), (.074, .470, -.050, .040), (.120, .400, -.090, .038), (.150, .300, -.130, .002)], .007, pe_l, (.4, .5, -1), .016)
for q, w, o in ((((.034, .470, .010), (.090, .400, .000), (.150, .315, -.012), (.198, .220, -.030), (.214, .105, -.050)), .040, (.5, .3, 1)), (((.020, .465, -.040), (.052, .380, -.105), (.092, .280, -.160), (.118, .190, -.210), (.122, .080, -.262)), .042, (.4, .3, -1)), (((.036, .460, -.020), (.090, .370, -.055), (.140, .270, -.095), (.170, .170, -.140)), .034, (1, .3, -.3))): lamina(m, 'saia', [(*x, w * k) for x, k in zip(q, (.5, 1., .95, .62, .04) if len(q) == 5 else (.5, 1., .7, .04))], .007, pe_l, o, .014)
# asa-capa: haste ramificada e duas velas em arco
Z = -.120; hs = lambda *q: varal(m, 'vela', q, .012, os_, False); hs((.045, .590, -.055), (.105, .655, -.105), (.150, .755, Z), (.165, .872, Z)); hs((.130, .720, -.115), (.205, .755, Z), (.285, .748, Z)); bola(m, 'vela', (.165, .872, Z), .022, os_, n=6); bola(m, 'vela', (.285, .748, Z), .018, os_, n=5)
D1 = [(.180, .862), (.090, .888), (-.010, .880), (-.110, .850), (-.205, .785), (-.290, .690)]; F1 = [(.310, .880), (.225, .990), (.060, 1.050), (-.110, 1.022), (-.235, .905), (-.290, .690)]
def suave(P, n=2):                                                         # curva mais redonda, passando pelos mesmos pontos
    P = np.array(P, float); Q = np.concatenate([[2 * P[0] - P[1]], P, [2 * P[-1] - P[-2]]]); return [tuple(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u ** 2 + (3 * b - a - 3 * c + d) * u ** 3)) for a, b, c, d in zip(Q, Q[1:], Q[2:], Q[3:]) for u in np.arange(n) / n] + [tuple(P[-1])]
D1, F1 = suave(D1), suave(F1)
def pol1(x, y, C, D, F):
    ang = lambda q: (np.degrees(np.arctan2(q[0] - C[0], q[1] - C[1])), np.hypot(q[0] - C[0], q[1] - C[1])); g, r = np.degrees(np.arctan2(x - C[0], y - C[1])), np.hypot(x - C[0], y - C[1]); d = sorted(ang(q) for q in D); f = sorted(ang(q) for q in F); a = np.interp(g, *zip(*d)); return g, (r - a) / (np.interp(g, *zip(*f)) - a + 1e-6)
mancha = lambda g, w, g0, k, w0, h: (np.clip(g - g0, 0, None) / k) ** 2 + ((w - w0) / h) ** 2 < 1
def vela1(t): g, w = pol1(t.x, t.y, (0, .66), D1, F1); l = .55 + .16 * (t.c > .5); t.cor(LILAS, luz=l); t.cor(AURO, mancha(g, w, -14, 22, .42, .46), luz=l); t.cor(MENTA, mancha(g, w, -26, 22, .42, .28), luz=l); t.cor(AURO, mancha(g, w, -44, 16, .14, .20) | (g > 41) | ((w < .16) & (g > 16)), luz=l); return t.img
def arc3(D, F, bojo, z0=0.): G = [[V(x, y, Z + z0 + .20 * abs(x - .1) ** 1.5) for x, y in (a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b)] for a, b in zip(D, F)]; [l.__setitem__(1, l[1] + V(0, 0, bojo * min(1, np.linalg.norm(l[2] - l[0]) / .12))) for l in G]; return [[p + (l[1] - p) * (.0 if np.linalg.norm(l[2] - l[0]) > .01 else 0) + V((j - 1) * .002, 0, 0) for j, p in enumerate(l)] for l in G]
chapa(m, 'vela', arc3(D1, F1, .040), .006, vela1, par=False, dens=1.2)
def vela2(t): l = .55 + .16 * (t.c > .5); t.cor(LILAS, luz=l); t.cor(AURO, (t.r < .30) & (t.c < .55 + .8 * t.r), luz=l); t.cor(MENTA, (t.r > .50) & (t.c < .75 - .6 * abs(t.r - .7)), luz=l); t.cor(AURO, (t.r > .62) & (t.c < .50 - .9 * abs(t.r - .84)) | (t.r > .88), luz=l); return t.img
chapa(m, 'vela', arc3(suave([(.225, .845), (.284, .800), (.290, .735), (.255, .660), (.225, .600), (.310, .470)]), suave([(.225, .845), (.350, .820), (.408, .730), (.412, .630), (.375, .540), (.310, .470)]), .034), .006, vela2, par=False, dens=1.2)
chapa(m, 'vela', [[(.075, .612, -.085), (.100, .612, -.085), (.130, .604, -.090)], [(.110, .668, -.108), (.160, .650, -.090), (.180, .625, -.100)], [(.150, .735, -.118), (.215, .700, -.098), (.250, .640, -.112)]], .005, lambda t: (t.cor(LILAS, luz=.5 + .2 * (t.c > .5)), t.img)[-1], par=False)
cana(m, 'vela', [(.165, .872, Z), (.090, .884, Z + .012), (.000, .880, Z + .010), (-.070, .866, Z + .020)], .008, os_, 1., False)
# cajado
X, zz = -.141, .030; varal(m, 'cajado', [(X, .000, zz), (X + .010, .150, zz), (X - .006, .300, zz), (X, .460, zz), (X - .004, .600, zz)], .0095, os_, False); m.tubo('cajado', [(X, .150, zz, .007, .007), (X, .085, zz, .021, .013), (X, -.045, zz, 0, 0)], mo if False else os_, 4, livre=True); m.tubo('cajado', [(X, .125, zz + .008, 0, 0), (X, .085, zz + .012, .010, .008), (X, .045, zz + .008, 0, 0)], liso(AURO, .25), 4, livre=True)
friso(m, 'cajado', [(X + .008, .330, zz), (X + .022, .290, zz + .014), (X + .004, .250, zz + .020), (X - .018, .215, zz + .006), (X - .006, .180, zz - .008)], .0065, os_, False, 5, ponta=True); braceleta(m, 'cajado', (X, .572, zz), (X, .594, zz), .014, .017, .004, os_, False, 7)
for q in ([(X, .590, zz), (X - .034, .624, zz), (X - .052, .668, zz), (X - .064, .690, zz)], [(X, .590, zz), (X + .024, .640, zz), (X + .020, .700, zz), (X + .034, .752, zz)], [(X - .050, .664, zz), (X - .018, .690, zz), (X + .022, .706, zz)]): friso(m, 'cajado', q, .0115, os_, False, 5, ponta=len(q) == 4)
m.tubo('cajado', [(X - .010, .690, zz, 0, 0), (X - .010, .655, zz, .021, .012), (X - .002, .612, zz, 0, 0)], lambda t: (t.cor(AURO, luz=.4 + .45 * (t.y > .655)), t.cor(MENTA, abs(t.x - X + .010) < .0028, luz=.98), t.img)[-1], 4, livre=True, dens=1.6)
D_ = [(-.040, .665), (-.050, .735), (-.036, .820), (.020, .905), (.125, .975)]; F_ = [(-.066, .660), (-.112, .735), (-.110, .845), (-.040, .945), (.130, .980)]
chapa(m, 'cajado', [[(X + a[0], a[1], zz), (X + (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, zz + .016), (X + b[0], b[1], zz)] for a, b in zip(D_, F_)], .007, lambda t: (t.cor(LILAS, luz=.52 + .2 * (t.c > .5)), t.cor(MENTA, (t.c < .52 - .3 * t.r) & (t.r > .06), luz=.62), t.cor(AURO, (t.c < .42 - 1.1 * t.r), luz=.6), t.img)[-1], par=False, dens=1.3)
proporcao(m, dict(cabeca=.78, crista=.86, tronco=(1.08, 1.06, 1.05), quadril=(.95, 1., .95), braco=(1.12, 1.12, 1.05), antebraco=(1.05, 1.1, 1.05), coxa=(1.12, 1.22, 1.08), canela=(1.05, 1.22, 1.05), pe=1.12, saia=(1.18, 1.05, 1.12), vela=(1.22, 1.26, 1.15), cajado=1.12), dict(canela=(.034, 0, .008), pe=(.036, 0, 0)))        # cabeca pequena, base aberta, vela alta
sg = lambda c, f, r: segura(m, 'D', 'cajado', (0, 1, 0), c, f, r); firme = sg((.55, -.80, .15), (.45, .10, .88), (-.06, 1, .02)); alto = sg((.75, .45, -.35), (.20, .90, .10), (-.35, .85, -.40)); corta = sg((.10, -.10, 1.), (-.30, -.10, .95), (.45, .30, .95)); solta_ = sg((.70, -.60, .20), (.55, -.50, .55), (-.60, .75, .25)); festa = sg((.55, .65, .15), (.20, .95, .15), (-.10, 1, .05)); fixo = lambda f: firme
def foice(Z, pn):                                                          # as seis poses de dex/pranchas/037_ataque.png
    Z = {**Z, **firme, 'cabeca': (0, -26, 0)}; pano = lambda a: {'saia_E': (a, 0, 0), 'saia_D': (a, 0, 0)}
    def pose(corpo, cD, fD, rumo, cE, fE, g=GIRO): corpo = {**corpo, 'vela': (0, -1 * (corpo.get('quadril', (0, 0, 0))[1] + corpo.get('tronco', (0, 0, 0))[1]), 0)}; return mira(m, mira(m, corpo, 'E', cE, fE), 'D', cD, fD, 'cajado', (0, 1, 0), rumo, g)
    base = {**pes((.06, 0, .36, 0), (.08, 0, -.38, 12)), 'quadril': (0, -8, 0), **pano(8)}
    arma = pose({**base, 'baixa': .30, 'leva': -.05, 'tronco': (4, -20, 0), 'cabeca': (-2, 26, 0)}, (.45, .55, -.60), (.10, 1, -.05), (0, .85, -.50), (.20, -.30, 1), (.05, .05, 1))
    fundo = pose({**base, 'baixa': .38, 'leva': -.07, 'tronco': (6, -26, 0), 'cabeca': (-3, 34, 0)}, (.45, .55, -.70), (.10, 1, -.15), (0, .72, -.70), (.20, -.25, 1), (.05, .10, 1))
    passo = pose({**pes((.06, .40, .58, -12), (.08, 0, -.46, 30)), 'baixa': .05, 'leva': .05, 'quadril': (0, 2, 0), 'tronco': (-6, -6, 0), 'cabeca': (6, 6, 0), **pano(20)}, (.35, .90, .10), (.05, 1, .20), (0, .45, 1), (.25, -.25, 1), (.10, .10, 1))
    bate = pose({**pes((.08, 0, .86, 0), (.12, 0, -.80, 34)), 'baixa': .42, 'leva': .15, 'quadril': (0, 14, 0), 'tronco': (12, 26, 0), 'cabeca': (-12, -36, 0), **pano(34)}, (.08, -.02, 1), (.02, .04, 1), (0, .03, 1), (.45, -.45, -.80), (.20, -.35, -1))
    varre = pose({**pes((.08, 0, .86, 0), (.12, 0, -.80, 36)), 'baixa': .53, 'leva': .16, 'quadril': (6, 16, 0), 'tronco': (30, 30, 0), 'cabeca': (-30, -40, 0), **pano(38)}, (.05, -.45, 1), (-.05, -.35, 1), (.12, -.34, 1), (.45, .05, -.90), (.20, .10, -1))
    volta = {**Z, **pes((.03, 0, .34, 0), (.04, .08, -.16, 10)), 'baixa': .14, 'leva': .06, **pano(8)}
    return cena((0, Z), (.20, arma), (.32, fundo), (.40, passo, 'cai'), (.47, bate, 'bate'), (.53, {**bate, 'baixa': .44}), (.63, varre, 'cai'), (.73, {**varre, 'baixa': .50}), (.89, volta), (1, Z))
def procissao(Z, pn):                                                      # dex/pranchas/037_andar.png: o cajado apoia, fica no chao e so depois avanca
    p = {o[0]: o[2] for o in m.ossos}; X = np.concatenate([np.array(q['placa'][0] if 'placa' in q else q['P'], float).reshape(-1, 3) for q in m.pecas if q['osso'] == 'cajado']) - p['cajado']; pe = X[X[:, 1].argmin()]
    comp, ap, fica = .86, .62, .56; vel = comp / ap * pn.L
    def f(t):
        c, s = np.cos(2 * np.pi * t), np.sin(2 * np.pi * t); w = np.clip((t - fica) / (1 - fica), 0, 1); v = w * w * (3 - 2 * w); z = vel * fica * (.5 - t / fica if t < fica else v - .5); alto = .10 * pn.L * np.sin(np.pi * w) ** 1.3
        R = {**Z, **pes(pisa(t + .5, comp, .26, ap, 14, 30, 24), pisa(t, comp, .26, ap, 14, 30, 24)), **aponta(m, 'E', (.42, -.90, .22 * c), (.20, -.85, .35 + .25 * c)), 'baixa': .075 + .045 * np.cos(4 * np.pi * (t - .12)), 'quadril': (0, 5 * c, -3 * s), 'tronco': (4, -8 * c, 3 * s), 'cabeca': (4, -14 + 3 * c, 0), 'vela': (0, 3 * c, 0), 'saia_E': (9 - 6 * c, 0, 0), 'saia_D': (9 + 6 * c, 0, 0)}
        R = pn.rola(R); zc = ZC; k0, k1, rz = -.75, .95, 0.                                   # acha a altura da mao e a inclinacao que poem o pe do cajado no lugar
        for _ in range(16):
            k = (k0 + k1) / 2; b = mira(m, R, 'D', (.55, -.80, .15), (.35, k, .90), 'cajado', (0, 1, 0), (-.05, 1, rz)); T, G = onde(m, pn, b, 'cajado'); q = T + roda(G, pe)
            rz += .8 * (q[2] - (zc + z)) / abs(pe[1]); k0, k1 = (k0, k) if q[1] > alto + .004 else (k, k1)
        return b
    ZC = float(onde(m, pn, {**Z, **firme}, 'cajado')[0][2])
    return f
GIRO = 90
anima_bipede(m, ((.52, -.85, -.05), (.30, -.92, .26)), 'garra', 'joelho', cenas=dict(ataque=foice, andar=procissao), tempos=dict(ataque=1.5, andar=1.35), passo=22, mexe={'saia': (3, 0, 3), 'vela': (2, 3, 2), 'crista': (3, 0, 0)}, extra=dict(espera={'cabeca': (0, -26, 0), 'crista': (0, 0, 0)}, vitoria={'vela': (0, 0, -4)}, queda=lambda f: {'saia_E': (20 * min(1, f / .35), 0, 0), 'saia_D': (20 * min(1, f / .35), 0, 0)}),
    troca=dict(espera=fixo, dano=cena((0, firme), (.15, solta_, 'bate'), (1, firme)), vitoria=lambda f: festa, queda=cena((0, firme), (.30, solta_), (1, solta_))))
if __name__ == '__main__': salva(m, __file__)
