"""165 Conde da Ultima Hora: nobre adulto de elmo em bico, juba lilas, ombreiras em laminas, capa de morcego e um relogio-espada que so se mexe no golpe."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from feras import pano2, orla
from couraca import veste, cupula, sino
from etrusco import tranca
from corpos import *
from cenas import *
from pele import Pele
from pipa import tom
from medidas import lamina

NEGRO, PRATA, LILAS, ROXO, BREU = rampa('141119', '28242e', '3f3a46', '625c6c'), rampa('56545e', '8c8a94', 'bcbac2', 'eeeef4'), rampa('7c6494', 'b49cc8', 'dccbe8', 'f8f0fc'), rampa('2e0a40', '541470', '7a209a', 'a044c0'), rampa('0c0a10')
OSSO, BRASA = rampa('c8b48c', 'f0e2c0', 'fff6de'), rampa('8c1808', 'ff5a28', 'ffc890'); ne, pr, li = liso(NEGRO, .06), liso(PRATA, .06), liso(LILAS, .06)
m = Mascote('Conde da Ultima Hora', (1024, 1024), 12000)
bipede(m, (0, .470, 0), (0, .530, 0), (0, .735, .0), (.092, .652, -.005), (.172, .565, .0), (.232, .470, .010), (.052, .465, .0), (.066, .300, .012), (.084, .098, -.006))
m.osso('espada', 'mao_D', (-.243, .428, .014)); m.osso('orelha', 'cabeca', (.034, .845, -.010), True); m.osso('capa', 'tronco', (.080, .600, -.060), True); m.osso('saia', 'quadril', (0, .470, -.055))
p = Pele(m, 2330, .0090, .018); H = (0, 1, 0)
p.gomo('tronco', [(0, .440, .0, .062, .050), (0, .480, .0, .074, .056), (0, .535, .0, .050, .044), (0, .590, .0, .070, .056), (0, .640, -.004, .092, .062), (0, .680, -.006, .058, .046), (0, .735, .0, .036, .036)], [('quadril', 0), ('tronco', 2), ('cabeca', 5)])
p.gomo('braco', [(.086, .655, -.005, .036, .040), (.130, .612, -.004, .034, .036), (.172, .565, .0, .026, .028)], 'braco', .02); p.gomo('antebraco', [(.172, .565, .0, .026, .028), (.196, .528, .003, .026, .028), (.232, .470, .010, .018, .020)], 'antebraco', .010)
p.gomo('mao', [(.232, .470, .010, .020, .022), (.244, .438, .014, .021, .030), (.249, .418, .016, .017, .028)], 'mao', .008)
for k in range(4): p.gomo('dedo', [(.249 + .002 * k, .420, .038 - .015 * k, .0088), (.258 + .001 * k, .392 - .004 * (k in (1, 2)), .043 - .017 * k, .0084), (.253, .366 - .006 * (k in (1, 2)), .042 - .017 * k, .0052)], 'mao', .003)
p.gomo('dedo', [(.238, .446, .032, .0100), (.226, .420, .046, .0088), (.222, .398, .048, .0055)], 'mao', .004)
p.gomo('coxa', [(.046, .465, .0, .046, .052), (.056, .400, .008, .046, .052), (.064, .325, .012, .034, .040), (.066, .300, .012, .032, .038)], 'coxa', .02); p.gomo('canela', [(.066, .300, .012, .027, .036), (.073, .235, .002, .026, .036), (.081, .140, -.006, .019, .025), (.084, .098, -.006, .021, .026)], 'canela', .010)
p.gomo('pe', [(.086, .034, -.030, .030, .032), (.088, .044, .010, .038, .040), (.092, .032, .052, .042, .028)], 'pe', .012, frente=H); [p.gomo('dedop', [(.093 + d * .026, .030, .058 - abs(d) * .008, .017, .022), (.096 + d * .038, .026, .102 - abs(d) * .014, .017, .021), (.098 + d * .052, .007, .160 - abs(d) * .024, .006, .006)], 'pe', .003, frente=H) for d in (-1, 0, 1)]
p.gomo('juba', [(0, .765, -.030, .050, .040), (0, .715, -.012, .080, .048), (0, .668, .020, .050, .034)], 'cabeca', .015)
# elmo em bico: a testa desce reta do alto da crista ate a ponta, por cima da juba
p.gomo('elmo', [(0, .812, -.022, .036, .026), (0, .796, .012, .036, .024), (0, .778, .046, .027, .018), (0, .758, .074, .013, .010), (0, .741, .090, .003, .003)], 'cabeca', .006, frente=H, quad=2.0)
def couro(t):
    a, y, z = abs(t.x), t.y, t.z; lz = t.luz; t.cor(NEGRO, luz=lz * .75 + .16); t.cor(LILAS, t.eh('juba', 'mao', 'dedo', 'pe', 'dedop') | (t.eh('tronco') & (y > .690)), luz=lz * .62 + .30); t.cor(NEGRO, t.eh('pe') & (y > .044 - .1 * (z - .03)), luz=lz * .7 + .16)
    t.cor(LILAS, t.eh('coxa', 'canela') & (z > .012) & (abs(y - .335) < .034 - abs(a - .064) * .7), luz=lz * .62 + .30); t.cor(LILAS, t.eh('braco') & (abs(y - .600) < .008 + .2 * (a - .13)) & (z > .0), luz=lz * .6 + .30)
    e = t.eh('elmo'); t.cor(NEGRO, e, luz=lz * .7 + .18); o = e & (z > .0); t.cor(BREU, o & poli(a, y, [(.004, .754), (.008, .764), (.030, .789), (.029, .772), (.018, .759)]), luz=0.); t.cor(BRASA, o & poli(a, y, [(.0085, .7605), (.0115, .7665), (.0255, .7805), (.0245, .7710), (.0165, .7625)]), luz=.62); t.cor(BRASA, o & (((a - .0165) / .0030) ** 2 + ((y - .7690) / .0036) ** 2 < 1), luz=.95)
    t.cor(PRATA, e & (a < .010) & (a > .0045 - .3 * (y - .741)) & (y < .752) & (z > .05), luz=.55); return t.img
p.faz(couro, [((0, .765, .045), .06, 4.0), ((.250, .410, .02), .05, 1.6)])
# crista do elmo e chifres claros de onde saem as varetas
L_ = lambda q, esp=.010, o=(0, 0, 1), c=NEGRO, k=.7, b=.20, par=True, d=.010, osso='cabeca': lamina(m, osso, q, esp, tom(c, k, b), o, d, par)
L_([(0, .790, .044, .010), (0, .822, .022, .014), (0, .862, -.012, .001)], .014, par=False); L_([(.022, .780, .034, .011), (.046, .802, .004, .013), (.066, .826, -.060, .001)], .010, (.5, .4, .8)); L_([(.026, .766, .030, .010), (.050, .782, .0, .011), (.074, .792, -.050, .001)], .010, (.6, .3, .7))
m.tubo('cabeca', [(.017, .800, .034, .006, .006), (.026, .822, .012, .0115, .012), (.034, .850, -.012, .0100, .010)], li, 6, par=True)
# juba: camadas que abrem para os lados e para tras, e a barba em mechas grandes
def fio(t): t.cor(LILAS, luz=.30 + .55 * t.r ** .6 + .20 * (t.luz - .5) - .22 * (abs(t.c - .5) < .07) * (t.u < .6) * (t.r < .72)); return t.img
J = lambda a, b, c, w, o: lamina(m, 'cabeca', [(*a, w * .7), (*b, w), (*c, .001)], .012, fio, o, .012)
for a, b, c, w in (((.034, .772, -.004), (.064, .790, -.042), (.092, .800, -.090), .017), ((.050, .752, .010), (.094, .764, -.028), (.138, .757, -.074), .021), ((.056, .728, .020), (.092, .732, -.008), (.126, .716, -.040), .019), ((.030, .775, -.045), (.045, .785, -.100), (.058, .782, -.160), .020), ((.058, .740, -.040), (.080, .742, -.080), (.092, .728, -.122), .020)): J(a, b, c, w, (.4, .5, .5))
for a, b, c, w in (((.060, .728, .018), (.090, .698, .030), (.104, .672, .028), .019), ((.044, .728, .026), (.070, .686, .050), (.080, .646, .056), .020), ((.024, .728, .034), (.044, .680, .066), (.047, .628, .078), .020)): J(a, b, c, w, (.4, .1, 1))
lamina(m, 'cabeca', [(0, .734, .036, .012), (0, .680, .076, .024), (0, .606, .084, .001)], .014, fio, (0, .1, 1), .012, False); J((.012, .734, .040), (.022, .700, .072), (.020, .652, .094), .013, (.2, .1, 1))
# orelhas: varetas de prata, juntas em bola e pano roxo rasgado
a0, a1, a2, a3, a4 = V(.034, .848, -.012), V(.079, .950, -.118), V(.262, .992, -.415), V(.150, .872, -.262), V(.046, .828, -.050)
friso(m, 'orelha', [a0, a1], .0088, pr, True, 6); friso(m, 'orelha', [a1, a1 + (a2 - a1) * .97], .0080, pr, True, 6); [bola(m, 'orelha', q, r, pr, True, 8) for q, r in ((a0, .0125), (a1, .0170))]; m.cone('orelha', tuple(a1 + (a2 - a1) * .94), tuple(a2 + (a2 - a1) * .03), .0125, pr, 5, True)
def asa(t): t.cor(ROXO, luz=.30 + .34 * t.r + .10 * (t.c > .5)); return t.img
mx = lambda a, b, f: a + (b - a) * f; G = [[mx(q, r, f) + V(0, 0, .012) * np.sin(np.pi * f) for f in (0, .5, 1)] for q, r in ((a0, a4), (mx(a0, a1, .55), mx(a4, a3, .45) + V(0, .010, 0)), (a1, a3), (mx(a1, a2, .55), mx(a3, a2, .40)), (mx(a1, a2, .97), mx(a3, a2, .96)))]; chapa(m, 'orelha', G, .007, asa, (.2, 0, 1), True, 1.4)
# gola alta: preta por fora, roxa por dentro
gl = [[(R * np.sin(np.radians(g)), y + .022 * abs(np.cos(np.radians(g * .5 - 90))) * 0 + b * abs(np.sin(np.radians(g))) , -.012 + R * .86 * np.cos(np.radians(g))) for g in np.linspace(100, 260, 9)] for R, y, b in ((.082, .672, 0), (.104, .722, .004), (.132, .782, -.022))]
pano2(m, 'tronco', gl, .012, tom(NEGRO, .6, .24), tom(ROXO, .4, .30), (0, 0, -1), False); friso(m, 'tronco', gl[-1], .0052, pr, False, 4)
# couraca, faixas em V de prata e cinto com pontas
fv = [(.004, .32), (.34, .68)]
def peito(t): t.cor(NEGRO, luz=t.luz * .62 + .26); [t.cor(PRATA, (abs(t.r - r0 + .16 * t.c) < .022) & (t.c < .62), luz=t.luz * .4 + .46) for r0 in (.42, .60, .78)]; t.cor(PRATA, t.beira < .004, luz=t.luz * .4 + .42); return t.img
fr = [[(0, y, .1), (.034, y + .004, .09), (.066, y + .010, .05), (.088, y + .014, .0)] for y in (.655, .620, .585, .552, .522)]; veste(m, p, 'tronco', fr, lambda r, c: .010 + .012 * np.sin(np.pi * r) * (1 - c), .012, peito)
def costas(t): b_ = t.r > .84; t.cor(NEGRO, luz=t.luz * .62 + .24); t.cor(PRATA, b_, luz=t.luz * .4 + .46); return t.img
for ys, bi, f_ in (((.690, .665, .645), .065, .020), ((.640, .590, .570), .060, .012), ((.580, .540, .520), .058, .010)): veste(m, p, 'tronco', [[(x, y - bi * k * (1 - x / .09), -.1 + x * .9) for x in (0, .030, .058, .084)] for y, k in zip(ys, (.0, .7, 1.))], f_, .010, costas, (0, 0, -1))
cin = lambda t: (t.cor(NEGRO, luz=t.luz * .6 + .24), t.cor(PRATA, (t.r < .22) | (t.r > .78), luz=t.luz * .4 + .46), t.img)[-1]; sino(m, 'tronco', [(0, .550, .0, .062, .056), (0, .528, .0, .062, .057)], .012, cin, (-178, 182), 16, False, (0, 0, 1)); [m.tubo('tronco', [(.046, .539, .054, .012, .010), (.046, .539, .066, .009, .008)], pr, 6, par=True)]
abas = lambda t: (t.cor(NEGRO, luz=t.luz * .62 + .24), t.cor(PRATA, (t.beira < .0068) & (t.u < .62), luz=t.luz * .4 + .46), t.img)[-1]
lamina(m, 'quadril', [(0, .524, .060, .030), (0, .492, .072, .024), (0, .418, .070, .001)], .010, abas, (0, 0, 1), .008, False)
for a, b, c, w in (((.040, .522, .046), (.072, .484, .054), (.108, .432, .052), .036), ((.058, .520, -.014), (.092, .482, -.016), (.128, .440, -.026), .036)): lamina(m, 'quadril', [(*a, w * .8), (*b, w), (*c, .001)], .010, abas, uni(V(a[0], .02, a[2])), .008)
# ombreiras: tres laminas que varrem para tras, com fio de prata
chapa(m, 'braco', cupula((.092, .650, -.008), (.062, .052, .062), (-20, 78), (-85, 85), 4, 7, .12), .012, tom(NEGRO, .62, .22), (.6, 1, 0))
for a, b, c, w in (((.052, .682, .022), (.108, .722, -.052), (.156, .706, -.165), .030), ((.066, .664, .042), (.138, .690, -.030), (.176, .662, -.146), .032), ((.080, .642, .046), (.146, .658, -.020), (.176, .630, -.134), .030), ((.088, .616, .038), (.142, .622, -.022), (.158, .590, -.118), .024)):
    lamina(m, 'braco', [(*a, w * .55), (*b, w), (*c, .001)], .012, tom(NEGRO, .66, .20), (1, .35, .1), .010); q = [V(*a), V(*b), V(*c)]; n = uni(V(1, .35, .1)); friso(m, 'braco', [q[0] + n * .008, mx(q[0], q[1], .55) + n * .016 + V(0, .006, 0), q[1] + n * .014, mx(q[1], q[2], .5) + n * .010, q[2]], .0042, pr, True, 4, False, True)
# manoplas e grevas com quina central
def ferro(t): t.cor(NEGRO, luz=t.luz * .62 + .24); t.cor(PRATA, (t.r < .10) | (t.r > .90) | (abs(t.c - .5) < .020), luz=t.luz * .4 + .46); return t.img
def tubo_arm(osso, a, b, rs, esp=.010, bico=0.):
    a, b = V(*a), V(*b); w = uni(b - a); u = uni(V(0, 0, 1) - w * w[2]); v = np.cross(w, u); v = v if v[0] > 0 else -v; th = np.radians(np.linspace(-178, 178, 11)); chapa(m, osso, [[mx(a, b, k) + (v * np.sin(h) + u * np.cos(h)) * r * (1 + .10 * np.cos(h)) - w * bico * (k == 0) * max(0, np.cos(h) + np.sin(h)) for h in th - .9 * 0 + np.pi / 4] for k, r in rs], esp, ferro, (1, 0, .4))
tubo_arm('antebraco', (.178, .556, .001), (.229, .475, .009), ((0, .036), (.22, .029), (.62, .031), (.86, .023), (1, .030)), .008, .020)
def tubo_perna(osso, L): sino(m, osso, L, .010, ferro, (-178, 182), 12, True, (0, 0, 1))
tubo_perna('canela', [(.066, .300, .010, .032, .048, -.026), (.069, .262, .006, .028, .042), (.074, .200, .000, .028, .042), (.081, .132, -.006, .021, .030), (.083, .108, -.006, .027, .036)])
chapa(m, 'coxa', [[(.050 + .046 * np.sin(h), y, .008 + .056 * np.cos(h)) for h in np.radians(np.linspace(-30, 150, 7))] for y in (.440, .400, .366)], .008, tom(NEGRO, .6, .22), (1, 0, .5))
# capa de morcego: dois panos pretos de forro roxo e a aba roxa de tras em tres pontas
def fora(t): t.cor(NEGRO, luz=.40 + .13 * np.cos(t.c * np.pi * 4) + .10 * (1 - t.r)); return t.img
def dentro(t): t.cor(ROXO, luz=.44 - .15 * np.cos(t.c * np.pi * 4)); return t.img
C = lambda k, l: [[V(*mx(V(*a), V(*b), f)) + V(0, 0, -.018) * np.sin(np.pi * f) * k for f in (0, .33, .67, 1)] for a, b in l]
cp = C(1, (((.084, .640, .010), (.020, .650, -.090)), ((.100, .540, .000), (.040, .540, -.120)), ((.150, .430, -.020), (.070, .420, -.175)), ((.222, .320, -.080), (.110, .300, -.250)), ((.272, .220, -.160), (.180, .215, -.305)), ((.290, .126, -.290), (.272, .140, -.335)))); pano2(m, 'capa', cp, .010, fora, dentro, (.4, 0, -1), True, .9); friso(m, 'capa', [l[0] for l in cp], .0050, tom(NEGRO, .5, .40), True, 4)
rx = lambda t: (t.cor(ROXO, luz=.44 + .14 * np.cos(t.c * np.pi * 6) + .10 * (t.r - .5)), t.img)[-1]; X = np.array([-1, -.72, -.36, 0, .36, .72, 1]); Y = np.array([.118, .215, .205, .160, .205, .215, .118])
chapa(m, 'saia', [[(x * (.066 + .110 * k ** .9), .500 + (y - .500) * k, -.052 - .125 * k ** 1.2 * (1 - .30 * x * x) + .012 * np.cos(x * 9)) for x, y in zip(X, Y)] for k in (0, .3, .65, 1)], .009, rx, (0, 0, -1), False)
[chapa(m, 'saia', [[(e * (.066 + .110 * k - d * (.036 * (1 - k) + .022 * k)), .505 + (yy - .505) * k, -.045 - .100 * k + d * (.100 * (1 - k) + .060 * k) + .012 * np.sin(np.pi * d)) for d, yy in ((0, .118), (.33, .150), (.67, .225), (1, .300))] for k in (0, .35, .7, 1)], .008, rx, (e, 0, .5), False) for e in (1, -1)]
# rabiola trancada, do lado esquerdo, com tres lacos
R = [V(.030, .415, -.075), V(.150, .372, -.190), V(.245, .372, -.240), V(.312, .430, -.300), V(.325, .515, -.330), V(.318, .600, -.330), V(.290, .670, -.310), V(.258, .712, -.290)]; ks = (0, 2, 4, 7)
for i, (a, b) in enumerate(zip(ks, ks[1:])): m.osso(f'cauda{i + 1}', 'quadril' if i == 0 else f'cauda{i}', R[a]); tranca(m, f'cauda{i + 1}', [tuple(q) for q in R[a:b + 1]], .0125, liso(NEGRO, .14))
def laco(o, c, k, g):
    l, a = V(np.cos(g), np.sin(g), 0), V(-np.sin(g), np.cos(g), 0); c = V(*c)
    for s in (1, -1): chapa(m, o, [[c + l * s * k * u + a * w * k * h + V(0, 0, .22 * k * np.sin(np.pi * u) * (1 - abs(h))) for h in (-1, 0, 1)] for u, w in ((.08, .14), (.55, .50), (1.0, .62))], k * .22, tom(ROXO, .6, .26), (0, 0, 1), False)
    bola(m, o, c + V(0, 0, .004), k * .24, tom(ROXO, .5, .46), n=6)
laco('cauda3', R[7], .062, .35); laco('cauda3', R[5], .064, .1); laco('cauda2', R[4] - V(0, .035, -.01), .064, -.05)
# relogio-espada na mao direita
K0, KT = V(-.243, .428, .014), V(-.378, .020, .014); D = uni(KT - K0); W = np.cross(D, V(0, 0, 1)); q = lambda s, w=0., z=0.: K0 + D * s + W * w + V(0, 0, z); CR = q(.070); rr = .046
def face(t):
    x, y = (t.p - CR) @ W, -((t.p - CR) @ D); d = np.hypot(x, y); a = np.arctan2(x, y); t.cor(OSSO, luz=.80 - .15 * (d > rr * .72)); t.cor(BREU, (d > rr * .60) & (d < rr * .82) & (abs(((a / (2 * np.pi) * 4 + .5) % 1) - .5) < .055), luz=0.)
    for g, c in ((-.95, .42), (.85, .62)): u = x * np.sin(g) + y * np.cos(g); t.cor(BREU, (abs(x * np.cos(g) - y * np.sin(g)) < .0030) & (u > -.004) & (u < rr * c), luz=0.)
    t.cor(BREU, d < .0050, luz=0.); return t.img
th = np.arange(12) * np.pi / 6; disc = lambda z: [CR + (W * np.sin(h) + D * np.cos(h)) * rr * .95 + V(0, 0, z) for h in th]; m.placa('espada', disc(.012), face, livre=True, dens=1.8); m.placa('espada', disc(-.012), face, olha=(0, 0, -1), livre=True)
m.tubo('espada', [(*(CR + V(0, 0, z)), r, r) for z, r in ((-.013, rr * .90), (-.011, rr * 1.10), (.011, rr * 1.10), (.013, rr * .90))], pr, 12, tuple(D), tampa=False, livre=True, tang=[(0, 0, 1)] * 4); friso(m, 'espada', [q(-.030), q(.026)], .0085, pr, False, 6); friso(m, 'espada', [CR - D * rr + (W * np.sin(h) - D * np.cos(h)) * .015 for h in np.arange(7) * 2 * np.pi / 7], .0042, pr, False, 4, True); bola(m, 'espada', q(-.036), .0120, pr, n=6)
def lam(t): t.cor(PRATA, luz=t.luz * .5 + .30 + .16 * (t.c > .5)); t.cor(ROXO, t.r > .70, luz=t.luz * .5 + .34 + .16 * (t.c > .5)); return t.img
for z in (1, -1): chapa(m, 'espada', [[q(s, -w, 0), q(s, 0, z * h), q(s, w, 0)] for s, w, h in ((.112, .012, .010), (.140, .024, .012), (.165, .013, .011), (.280, .017, .010), (.335, .012, .009), (.350, .023, .010), (.432, .001, .001))], .004, lam, (0, 0, z), False)
esp = lambda pose, cD, fD, rumo, cE=None, fE=None: empunha(m, pose, cD, fD, rumo, cE, fE, 'espada', tuple(D)); rab = lambda a, y=0: {'cauda1': (a, y, 0), 'cauda2': (a * .5, y * .6, 0)}
def guarda(f=0): return esp({**pes((.14, 0, .14, 0), (.12, 0, -.10, 0)), 'baixa': .035 + .012 * onda(f), 'quadril': (0, -8, 0), 'tronco': (2, -4, 0), 'cabeca': (2, 12, 0)}, (.58, -.80, .10), (.30, -.95, .06), (.34, -.93, .10), (.70, -.62, .36), (.62, .52, .60 + .04 * onda(f)))
def estocada(Z, pn):                                                       # recua com a lamina parada, espera um instante, e ela dispara numa estocada comprida
    Z = {**Z, **guarda()}; arma = esp({**pes((.10, 0, .24, 0), (.14, 0, -.42, 10)), 'baixa': .24, 'leva': -.05, 'quadril': (2, -34, 0), 'tronco': (6, -26, 0), 'cabeca': (-4, 58, 0), 'capa': (12, 0, 0), **rab(-10)}, (.62, -.25, -.74), (.30, .10, -.95), (.05, .02, 1), (.30, -.10, .95), (.10, .40, .90)); tensa = {**arma, 'baixa': .30, 'leva': -.06}
    bate = esp({**pes((.14, 0, -.62, 36), (.08, 0, .66, 0)), 'baixa': .42, 'leva': .22, 'quadril': (8, 30, 0), 'tronco': (16, 24, 0), 'cabeca': (-20, -46, 0), **rab(22, 10)}, (.12, -.06, 1), (.02, .04, 1), (.0, .02, 1), (.78, .10, -.60), (.70, .40, -.55)); crava = {**bate, 'baixa': .46, 'leva': .245}
    volta = esp({**pes((.12, 0, -.20, 6), (.10, 0, .22, 0)), 'baixa': .16, 'leva': .08, 'quadril': (2, 6, 0), 'tronco': (4, 4, 0), 'cabeca': (-2, -8, 0)}, (.55, -.70, .40), (.35, -.60, .70), (.40, -.50, .75), (.60, -.65, .30), (.40, .10, .85))
    return cena((0, Z), (.20, arma), (.36, tensa), (.44, bate, 'cai'), (.50, crava, 'bate'), (.64, crava), (.80, volta), (1, Z))
susto = cena((0, guarda()), (.13, esp({}, (.80, -.45, .30), (.60, -.60, .50), (.60, -.70, .35), (.85, .0, .40), (.50, .70, .50)), 'bate'), (.45, guarda()), (1, guarda())); cede = cena((0, guarda()), (.10, esp({}, (.80, -.45, .30), (.60, -.60, .50), (.60, -.70, .35), (.85, .0, .40), (.50, .70, .50)), 'bate'), (.42, esp({}, (.42, -.66, .62), (.10, -.40, .90), (.05, -.98, .10), (.25, -.85, .45), (-.20, -.60, .75)), 'cai'), (1, esp({}, (.42, -.66, .62), (.10, -.40, .90), (.05, -.98, .10), (.25, -.85, .45), (-.20, -.60, .75))))
vence = lambda f: esp({}, (.55, .55, .30), (.12, .98, .12), (.05, 1, .05 + .05 * onda(f)), (.70, -.62, .30), (-.20, -.35, .90))
marcha_ = marcha(m, .82, .22, .64, 14, 26, 14, .03, (.05, .03), 3, (5, 9), (3, 4), -2, 1.2, lambda c: {'E': ((.42, -.88, .30 * c), (.30, -.80, .34 + .30 * c)), 'D': ((.46, -.86, -.16 * c), (.26, -.95, .16 - .12 * c), 'espada', tuple(D), (-.30, -.90, -.34 - .10 * c))}, lambda c, s, t: {'capa': (9 + 3 * np.cos(4 * np.pi * t), 5 * s, 0), 'saia': (8 + 3 * np.cos(4 * np.pi * t), 4 * s, 0), 'cauda1': (4 * np.cos(4 * np.pi * t), 7 * s, 0)})
anima_bipede(m, ((.46, -.86, .10), (.30, -.90, .30)), 'pesado', 'joelho', passo=24, pesado=.4, cenas=dict(ataque=estocada, andar=marcha_), tempos=dict(ataque=1.7, andar=1.2, vitoria=2.2), troca=dict(espera=guarda, dano=susto, queda=cede, vitoria=vence), extra=dict(queda=lambda t: {'capa': (26 * min(1, t * 2.4), 0, 0), 'saia': (34 * min(1, t * 2.4), 0, 0)}, vitoria=lambda f: {}), mexe={'capa': (3, 3, 0), 'saia': (3, 2, 0), 'orelha': (3, 0, 2)})
if __name__ == '__main__': salva(m, __file__)
