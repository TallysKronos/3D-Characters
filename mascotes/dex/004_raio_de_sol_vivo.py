"""004 Raio de Sol refeito do zero pela ficha: filhote de leao de capuz-pipa amarelo aberto dos lados, orelhas redondas, varetas e nos dourados, pelo em degraus nos bracos, leques nos punhos e duas fitas de seta; boca so em traco.
Medidas lidas na ficha com regua (1 ponto = .00232). Do 004_raio_de_sol.py so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from voo import *
from cenas import *
from medidas import *
from vivo import *
CR, CRE, LA, LAE, SO, SOE, OU, OUE, TINTA = map(c1, ('fdeacb', 'efcb9c', 'f78a24', 'd1621a', 'fdc232', 'e2951e', 'fbb830', 'c67f1a', '2a1410')); H = (0, 1, 0)
duas = lambda c, s, n=-.35: (lambda t: (t.cor(c), t.cor(s, t.n[..., 1] < n), t.img)[-1]); ouro, creme_ = duas(OU, OUE), duas(CR, CRE)
m = Mascote('Raio de Sol', (1024, 1024), 9000, min_tri=300)
bipede(m, (0, .26, 0), (0, .34, 0), (0, .575, .02), (.085, .530, .01), (.130, .430, .030), (.130, .350, .110), (.085, .250, 0), (.115, .150, -.01), (.130, .070, -.02))
m.osso('capuz', 'cabeca', (0, .72, -.05))
# ---- cabeca
yy = [.945, .925, .895, .855, .815, .775, .74, .71, .69, .672, .654, .636, .615, .597, .585]
cv = lambda y, q: float(np.interp(-y, [-.945, -.90, -.85, -.79, -.73, -.68, -.64, -.605, -.585], q))
def anel(y):
    w, f, b = cv(y, [.030, .100, .145, .168, .175, .168, .142, .092, .030]), cv(y, [.030, .100, .152, .184, .196, .194, .176, .128, .070]), cv(y, [-.0, -.02, -.045, -.08, -.10, -.10, -.08, -.05, -.01]); o = []
    for g in np.linspace(0, np.pi, 15):
        x = w * np.sin(g) if 0 < g < 3.14 else 0; z = (f if g < np.pi / 2 else -b) * np.cos(g); o.append((x, y, z + (g < 1.5) * .044 * np.exp(-(x / .055) ** 2 - ((y - .668) / .032) ** 2)))
    return o
def cara(t):
    a, y, z = abs(t.x), t.y, t.z; fr = z > .03; t.cor(CR); t.cor(SO, y > .83 + .1 * (a < .02)); t.cor(SO, fr & poli(a, y, [(.030, .795), (.055, .800), (.130, .826), (.185, .830), (.185, .96), (-.01, .96)]))
    t.cor(LA, fr & poli(a, y, [(-.01, .738), (0, .738), (.030, .790), (.082, .852), (.055, .905), (.012, .95), (-.01, .95)])); t.cor(LA, fr & poli(a, y, [(.128, .800), (.200, .826), (.200, .700), (.150, .738)])); t.cor(CRE, (y < .628) | fr & (a > .118) & (y < .672))
    t.cor(TINTA, (z > .20) & poli(a, y, [(-.01, .672), (.002, .672), (.016, .686), (.013, .693), (-.01, .693)])); t.cor(TINTA, (z > .16) & (a < .0016) & (y < .675) & (y > .655)); t.cor(TINTA, (z > .15) & (a < .030) & (abs(y - .655 + .0085 * np.sin(np.pi * np.clip(a / .029, 0, 1))) < .0026)); return t.img
molde(m, 'cabeca', [anel(y) for y in yy], cara, 2.6); m.pecas[-1]['solido'] = True; m.pecas[-1]['espelho'] = True
def orelha(t): x, y = t.x - .226, t.y - .858; t.cor(CR); t.cor(CRE, t.n[..., 2] < -.3); t.cor(LA, (t.n[..., 2] > .1) & ((x / .044) ** 2 + ((y + .006) / .054) ** 2 < 1)); t.cor(LAE, (t.n[..., 2] > .1) & ((x / .044) ** 2 + ((y + .006) / .054) ** 2 < 1) & (x - y * .5 < -.012)); return t.img
m.tubo('cabeca', [(.150, .775, .000, .050, .030), (.182, .800, .002, .070, .038), (.214, .845, .002, .082, .038), (.236, .890, .000, .072, .032), (.250, .922, -.002, .046, .022), (.258, .938, -.002, 0, 0)], orelha, 11, par=True, tampa=False, dens=1.6)
# ---- capuz-pipa: cada pano e uma chapa plana
A, N, F, S_, K, G1, B1 = V(0, .955, .020), V(.205, .782, .045), V(.150, .675, .140), V(.332, .677, -.085), V(0, .690, -.262), V(.108, .560, .070), V(0, .535, -.120); mix = lambda a, b, f: a + (b - a) * f
grade = lambda a, b, c, n=3: [[mix(mix(a, b, i / n), mix(a, c, i / n), j / n) for j in range(n + 1)] for i in range(n + 1)]
sol = lambda c, s, f: (lambda t: (t.cor(c), t.cor(s, f(t)), t.img)[-1])
chapa(m, 'capuz', grade(A, S_, K), .012, sol(SO, SOE, lambda t: t.z < -.16 + .25 * abs(t.x)), (.3, .6, -1), True, 1.3)
chapa(m, 'capuz', grade(S_, N, F), .014, sol(SO, SOE, lambda t: t.y < .690 + .22 * (abs(t.x) - .15)), (.3, .6, 1), True, 1.5)
chapa(m, 'capuz', grade(S_, F, G1), .014, sol(SOE, OUE, lambda t: t.y < .600), (.3, -.5, 1), True, 1.3)
chapa(m, 'capuz', [[S_, mix(S_, K, .5), K], [mix(S_, G1, .5), mix(mix(S_, G1, .5), mix(K, B1, .5), .5), mix(K, B1, .5)], [G1, mix(G1, B1, .5), B1]], .012, sol(SOE, OUE, lambda t: t.y < .60), (.4, -.6, -1), True, 1.2)
E = lambda f: mix(A + V(.01, .008, .012), N + V(.004, .008, .006), f); friso(m, 'capuz', [E(0), E(.5), E(1.03)], .0135, ouro, True, 7); elip(m, 'capuz', E(1.) , (.027, .027, .027), ouro)
friso(m, 'capuz', [A + V(0, .0, -.02), mix(A, K, .5) + V(0, .006, -.004), K], .0095, ouro, False, 6)
for x, y in ((.024, .008), (-.024, .008), (0, .030), (0, -.012)): elip(m, 'capuz', (x, .962 + y, .032 + .008 * (x == 0)), (.028, .026, .028), ouro, False)
# ---- corpo inteirico
CO = suave([(.605, .062, .062, -.060), (.555, .084, .086, -.074), (.500, .102, .104, -.094), (.420, .112, .118, -.122), (.340, .118, .122, -.130), (.270, .130, .114, -.122), (.210, .122, .098, -.100), (.170, .072, .060, -.056), (.155, 0, 0, 0)], 2)
G = np.array([[(w * np.sin(g) if 0 < g < 3.14 else 0, y, (f + b) / 2 + (f - b) / 2 * np.cos(g)) for g in np.linspace(0, np.pi, 13)] for y, w, f, b in CO]); qd = 1 - degrau(G[..., 1], .27, .40)
def corpo(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(CR); f = z > .0; zz = abs((a * 16) % 1 - .5) * .05; t.cor(CRE, f & (y > .465 + zz) & (y < .505 + zz)); t.cor(CRE, y < .205); t.cor(CRE, f & (a < .0022) & (y < .44)); t.cor(LA, (z < .055) & (((y * 8.5 + a * 3) % 1) < .40) & (y > .30) & (a > .02)); t.cor(LA, (y < .285) & (z < .020) & (a > .085)); return t.img
couro(m, ['tronco', 'quadril'], G, np.stack([1 - qd, qd], -1), corpo, 1.8, (0, .38, 0))
def pel(x, y, lado=1, e=.008):
    w, f, b = (float(np.interp(-y, -CO[:, 0], CO[:, i])) for i in (1, 2, 3)); c = np.sqrt(max(0, 1 - min(1, x / w) ** 2)); return V(x + e * .6 * min(1, x / w), y, (f + b) / 2 + lado * (f - b) / 2 * c + lado * e)
P0, P1, P2 = pel(.068, .553, 1, .014), pel(0, .182, 1, .010), pel(0, .388, -1, .012); lin = lambda pts, o, r=.0115: friso(m, o, pts, r, ouro, True, 6)
lin([P0, pel(.088, .47), pel(.098, .40), pel(.088, .33)], 'tronco'); lin([pel(.088, .335), pel(.062, .275), pel(.030, .220), P1], 'quadril'); lin([pel(0, .186), pel(.055, .235), pel(.100, .275), pel(.128, .300, 1, .010) * V(1, 1, .3), pel(.110, .335, -1), pel(.060, .365, -1), P2], 'quadril'); lin([pel(.070, .550, -1), pel(.045, .47, -1), P2], 'tronco')
for x, y in ((.013, .012), (-.013, .012), (0, -.012)): elip(m, 'tronco', P0 + V(x, y, 0), (.019, .019, .018), ouro, True, 8)
elip(m, 'quadril', P1, (.020, .020, .018), ouro, False)
for x, y in ((.018, .014), (-.018, .014), (0, -.018)): elip(m, 'tronco', P2 + V(x, y, -.004), (.024, .023, .022), ouro, False, 8)
def rem(t): x, y = (t.c - .5) * 2, (t.r - .5) * 2; b = np.maximum(abs(x), abs(y)); k = np.where(abs(x) > abs(y), y, x); t.cor(CR); t.cor(TINTA, (b > .60) & (abs((k * 1.0 + .5) % 1 - .5) < .10) & (abs(k) < .8)); return t.img
def lado_(g, y, e): w, f, b = (float(np.interp(-y, -CO[:, 0], CO[:, i])) for i in (1, 2, 3)); g = np.radians(g); return V((w + e) * np.sin(g), y, (f + b) / 2 + ((f - b) / 2 + e) * np.cos(g))
chapa(m, 'tronco', [[lado_(122 + 15 * i, .420 + .032 * j, .011) for i in (-1, 0, 1)] for j in (1, 0, -1)], .010, rem, (.9, 0, -.4), False, 2.4)
# ---- bracos de pelo em degraus, patas e leques
def pelo(o, a, b, rs):
    a, b = V(*a), V(*b); n = len(rs)
    for i, r in enumerate(rs): p, q = mix(a, b, i / n), mix(a, b, (i + 1.35) / n); m.tubo(o, [(*p, r * .62, r * .62), (*mix(p, q, .8), r * 1.08, r * 1.02), (*q, r * .55, r * .55)], (lambda i: lambda t: (t.cor(CR), t.cor(LA if i % 2 else CRE, (t.v < .42 + .22 * abs(((t.u * 4) % 1) - .5) * 2)), t.img)[-1])(i), 8, par=True)
pelo('braco', (.072, .552, .008), (.128, .435, .028), (.048, .056, .060)); pelo('antebraco', (.128, .440, .026), (.130, .362, .100), (.056, .052))
elip(m, 'mao', (.130, .330, .125), (.052, .046, .054), creme_, eixo='z')
for d in (-1, 0, 1): elip(m, 'mao', (.130 + d * .030, .318 - .003 * abs(d), .168 - .008 * abs(d)), (.0215, .027, .028), creme_, n=8, eixo='z')
AN = np.radians(np.linspace(-98, 98, 15)); CL = V(.143, .338, .128); raio_ = lambda r, z=0: [CL + V(r * np.sin(g), r * np.cos(g), .012 - .10 * r + z) for g in AN]
chapa(m, 'mao', [raio_(r) for r in (.102, .066, .030)], .012, lambda t: (t.cor(LA), t.cor(SO, (t.c * 7) % 1 < .5), t.cor(LAE, t.r > .78), t.img)[-1], (0, 0, 1), True, 1.6); friso(m, 'mao', raio_(.102, -.004), .0105, ouro, True, 6)
# ---- pernas e patas
def perna(t): t.cor(CR); t.cor(LA, (t.y > .150 + 1.3 * abs(abs(t.x) - .158)) & (abs(t.x) > .100)); t.cor(CRE, t.y < .085); return t.img
m.tubo('coxa', [(.070, .315, 0, .050, .072), (.098, .262, .004, .074, .092), (.112, .200, .002, .074, .088), (.122, .135, -.010, .056, .064), (.124, .110, -.012, .044, .050)], perna, 11, par=True); m.tubo('canela', [(.120, .165, -.006, .052, .058), (.128, .105, -.014, .050, .056), (.132, .050, -.016, .054, .060)], creme_, 11, par=True, tampa=False)
m.tubo('pe', [(.134, .036, -.082, 0, 0), (.134, .044, -.070, .040, .034), (.136, .046, -.020, .064, .046), (.140, .042, .050, .074, .042), (.142, .036, .085, .060, .034)], creme_, 11, H, True)
for d in (-1, 0, 1): elip(m, 'pe', (.142 + d * .046, .036, .088 - .012 * abs(d)), (.031, .036, .042), creme_, n=9, eixo='z')
m.tubo('quadril', [(0, .265, -.105, .040, .034), (0, .250, -.150, .036, .030), (0, .232, -.190, 0, 0)], creme_, 8, H, tampa=False)
# ---- fitas de seta
fit = lambda t: (t.cor(SO), t.cor(LA, abs(((t.v * 1.2 + t.u * .35) % 1) - .5) < .16), t.img)[-1]
for nome, pts, d in (('fitaA', [(.012, .395, -.145, .020), (.045, .455, -.205, .032), (.085, .468, -.275, .036), (.115, .425, -.335, .030), (.125, .380, -.365, .016)], V(.045, -.125, -.095)), ('fitaB', [(-.012, .385, -.145, .020), (-.045, .345, -.190, .032), (-.080, .322, -.245, .036), (-.100, .280, -.290, .030), (-.105, .238, -.312, .016)], V(-.030, -.125, -.075))):
    Q = suave(pts, 2); u = rabiola(m, nome, 'tronco', [tuple(q) for q in Q], fit, (0, 4), 8, .30, (1, 0, .3)); e = V(*pts[-1][:3]); elip(m, u, e, (.024, .024, .024), ouro, False); m.tubo(u, [(*(e + d * .08), .012, .010), (*(e + d * .94), .068, .020), (*(e + d), .060, .010)], duas(LA, LAE, .1), 4, (1, 0, .35), livre=True, dens=1.2)
src = open(AQUI + '/004_raio_de_sol.py', encoding='utf8').read(); exec(compile(src[src.index('anima_bipede(m, ('):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); KO, LAR, GIRO = .360, 1.12, 8; OC, NO = rv.pousa(m, cara, .083, .736, .030); NO = uni(NO * V(.8, .4, 1))
MED = olho(rv.medidas('raioDeSol', OC, NO, KO, iris=[[244, 170, 60], [206, 112, 26], [112, 46, 12]], longe=4.4), *(lambda e: (e[0] / LAR, e[1]))(eixos(NO, GIRO)))
CARAS = rv.caras(dict(abre=1.62, bravo=.50, pupila=.95, boca=0, sorriso=0), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, tudo=True))
