"""011 Jarabrasa refeita do zero pela ficha: serpente de seda dobrada em triangulos, cabeca em escudo de focinho curto, crista de placas largas, capelo de pipa com raio laranja, colar de contas com guizo, corpo numa volta so e duas fitas; olho dourado sem branco e boca so em traco.
Medidas lidas na ficha com regua (1 ponto = .00207). Do 011_jarabrasa.py so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from voo import *
from medidas import *
from vivo import *
RU, RUE, CR, CRE, LA, OU, OUE, VD, VDE, TINTA = map(c1, ('e0213c', 'a01334', 'fde3c2', 'e8bb8e', 'fb9a1e', 'fbb826', 'cc8210', '12915a', '0a6440', '26080e')); H = (0, 1, 0)
duas = lambda c, s, n=-.35: (lambda t: (t.cor(c), t.cor(s, t.n[..., 1] < n), t.img)[-1]); ouro, conta, verm = duas(OU, OUE), duas(CR, CRE), duas(RU, RUE, -.2)
m = Mascote('Jarabrasa', (1024, 1024), 8000, min_tri=300)
m.osso('tronco', None, (0, .56, 0)); m.osso('vela', 'tronco', (0, .56, -.05)); m.osso('pescoco', 'tronco', (0, .64, .02)); m.osso('cabeca', 'pescoco', (0, .765, .02)); m.osso('crista', 'cabeca', (0, .85, -.01))
# ---- cabeca em escudo
YY = [.948, .930, .905, .880, .855, .830, .808, .788, .770, .752, .736, .722, .712]
TB = np.array([(.950, .02, .07, .080, .000), (.930, .066, .100, .128, -.02), (.900, .098, .124, .160, -.045), (.870, .112, .134, .178, -.055), (.840, .114, .136, .186, -.055), (.810, .108, .134, .198, -.045), (.785, .098, .130, .212, -.030), (.765, .084, .124, .212, -.015), (.745, .066, .112, .196, .000), (.725, .042, .092, .156, .015), (.710, .012, .060, .080, .035)])
def anel(y):
    w, f0, f, b = (float(np.interp(-y, -TB[:, 0], TB[:, i])) for i in (1, 2, 3, 4)); o = []
    for g in np.linspace(0, np.pi, 17):
        x = w * np.sin(g) if 0 < g < 3.14 else 0; o.append((x, y, (f0 + b) / 2 + (f0 - b) / 2 * np.cos(g) + (g < 1.5) * (f - f0) * np.exp(-(x / .040) ** 2)))
    return o
def cara(t):
    a, y, z = abs(t.x), t.y, t.z; f = z > .02; t.cor(RU); t.cor(RUE, (z < .02) & (y < .80)); k = f & poli(a, y, [(-.01, .768), (.010, .772), (.020, .790), (.034, .786), (.075, .790), (.125, .806), (.125, .69), (-.01, .69)]); t.cor(CR, k); t.cor(CRE, k & (y < .727))
    t.cor(CR, f & poli(a, y, [(.030, .842), (.070, .868), (.108, .872), (.088, .852), (.050, .836)])); t.cor(RU, f & poli(a, y, [(.125, .785), (.072, .776), (.125, .768)])); t.cor(RU, f & poli(a, y, [(.125, .755), (.066, .757), (.125, .740)]))
    t.cor(LA, f & poli(a, y, [(-.01, .795), (0, .795), (.018, .832), (.010, .838), (.030, .885), (.012, .880), (.016, .925), (-.01, .90)])); t.cor(TINTA, (z > .17) & poli(a, y, [(.010, .776), (.022, .784), (.019, .775)]))
    s = np.clip(a / .062, 0, 1); t.cor(TINTA, (z > .10) & (a < .062) & (abs(y - .744 + .010 * np.sin(np.pi * s * 1.15) - .006 * s) < .0022)); return t.img
molde(m, 'cabeca', [anel(y) for y in YY], cara, 3.); m.pecas[-1]['solido'] = True; m.pecas[-1]['espelho'] = True
# ---- crista: placas largas de seda que varrem para tras
def pluma(a, b, c, w, fr, par=True, e=.34, n=6):
    a, b, c = V(*a), V(*b), V(*c); q = 2 * b - (a + c) / 2; m.tubo('crista', [(*(a * (1 - s) ** 2 + q * 2 * s * (1 - s) + c * s * s), w * r, w * r * e) for s, r in ((0, .55), (.22, 1.), (.52, .95), (.80, .50), (1, 0))], lambda t: (t.cor(RU), t.cor(RUE, (t.n @ uni(V(*fr))) < -.1), t.cor(RUE, (t.v > .30) & (t.v < .62) & (t.u < .5) & (t.v - .30 < t.u * .7)), t.img)[-1], n, fr, par, tampa=False, livre=not par)
lamina(m, 'crista', [(0, .842, .186, .002), (0, .915, .150, .026), (0, .996, .055, .050), (0, .994, -.070, .044), (0, .985, -.215, .002)], .026, lambda t: (t.cor(RU), t.cor(RUE, (t.r > .50) & (t.c < .5)), t.img)[-1], (0, .8, .5), .020, False, 1.4)
pluma((.044, .885, .110), (.086, .968, .010), (.104, .968, -.190), .050, (.4, .9, .2)); pluma((.088, .872, .060), (.116, .892, -.050), (.140, .880, -.220), .040, (.8, .6, .1)); pluma((.092, .815, .030), (.108, .812, -.060), (.112, .770, -.190), .036, (1, .2, 0)); pluma((0, .930, -.020), (0, .930, -.120), (0, .865, -.250), .064, H, False)
# ---- pescoco e corpo numa volta so
def gola(t): t.cor(RU); t.cor(RUE, (t.z < .0)); f = (t.n[..., 2] > .35) & (abs(t.x) < .046); t.cor(CR, f); t.cor(CRE, f & (t.y > .715)); return t.img
m.tubo('pescoco', [(0, .800, -.005, .062, .056), (0, .740, .000, .062, .058), (0, .690, .016, .066, .062), (0, .640, .036, .070, .066), (0, .600, .046, .060, .060)], gola, 11, tampa=False, dens=1.2)
W = suave([(0, .705, .012, .050), (.002, .655, .050, .068), (.030, .598, .084, .082), (.092, .562, .040, .086), (.098, .548, -.045, .088), (.022, .545, -.104, .088), (-.070, .535, -.090, .088), (-.108, .512, -.010, .086), (-.070, .484, .062, .076), (-.012, .455, .062, .056), (.006, .420, .020, .032)], 2)
T = uni(np.gradient(W[:, :3], axis=0)); la = [uni(np.cross(t, V(0, 1, 0)) + V(1e-6, 0, 0)) for t in T]
for i in range(1, len(la)): la[i] = -la[i] if la[i] @ la[i - 1] < 0 else la[i]
def cobra(t):
    v, u, s = t.v, t.u, np.arange(1); t.cor(RU); i, j = np.floor(v * 11), v * 11 % 1; t.cor(RUE, (i % 2 == 1) & (u > .30 + .5 * j)); t.cor(RUE, t.n[..., 1] < -.30)
    p = (v < .36) & (t.n[..., 2] > .20) & (t.x < .10); t.cor(CR, p); t.cor(CRE, p & (t.n[..., 1] < -.35)); t.cor(RU, p & (t.x > .035) & (((t.y * 9 + t.x * 7) % 1) < .38) & (t.x > .055))
    z = .16 * (abs((v * 13) % 1 - .5) * 2 - .5); e = ((v > .33) & (v < .47)) | ((v > .56) & (v < .68)) | ((v > .74) & (v < .89)); t.cor(LA, e & (abs(u - .44 - z) < .105)); return t.img
m.tubo('tronco', [(*w[:3], w[3], w[3]) for w in W], cobra, 10, H, livre=True, tang=T, corte=la, dens=1.5)
# ---- colar, guizo, folhas e hastes do pescoco
for i in range(12):
    a = 2 * np.pi * i / 12
    if i: elip(m, 'pescoco', (.084 * np.sin(a), .700 - .034 * np.cos(a), .020 + .084 * np.cos(a)), (.0235, .0225, .0235), conta, False, 8)
def guizo(t): t.cor(OU); t.cor(OUE, t.n[..., 1] < -.35); f = t.z > .13; t.cor(TINTA, f & ((t.x / .0105) ** 2 + ((t.y - .655) / .0105) ** 2 < 1)); t.cor(TINTA, f & (abs(t.x) < .0042) & (t.y < .655)); return t.img
elip(m, 'pescoco', (0, .650, .130), (.044, .044, .042), guizo, False, 12, 'z', 2.)
lamina(m, 'pescoco', [(.052, .678, .100, .004), (.070, .645, .112, .026), (.080, .612, .112, .024), (.084, .575, .100, .002)], .010, lambda t: (t.cor(VD), t.cor(VDE, t.c < .5), t.img)[-1], (.3, .1, 1), .008, True, 1.6)
friso(m, 'pescoco', [(.082, .690, .010), (.100, .625, -.010), (.112, .555, -.030)], .0125, ouro, True, 6); elip(m, 'pescoco', (.101, .620, -.012), (.022, .012, .022), conta)
# ---- capelo de pipa
A, C, L, B, M = V(0, .905, -.066), V(.170, .880, -.060), V(.230, .735, -.066), V(0, .490, -.096), V(0, .735, -.100); mix = lambda a, b, f: a + (b - a) * f
RAIO = [(-.01, .790), (.095, .790), (.178, .742), (.118, .728), (.146, .655), (.088, .668), (.090, .600), (.044, .622), (0, .555), (-.01, .555)]
def capelo(t): a, y = abs(t.x), t.y; t.cor(RU); t.cor(RUE, (y > .735 + .1 * a) & (a < .10 + .5 * (y - .735)) | (y < .640 - .1 * a)); t.cor(LA, poli(a, y, RAIO)); return t.img
grade = lambda a, b, c, d, n=3, k=3: [[mix(mix(a, b, j / k), mix(d, c, j / k), i / n) for j in range(k + 1)] for i in range(n + 1)]
chapa(m, 'vela', grade(A, C, L, M), .012, capelo, (0, 0, 1), True, 1.6); chapa(m, 'vela', grade(M, L, mix(L, B, .55), mix(M, B, .55)), .012, capelo, (0, 0, 1), True, 1.6); chapa(m, 'vela', grade(mix(M, B, .55), mix(L, B, .55), B, B), .012, capelo, (0, 0, 1), True, 1.4)
dz = V(0, 0, -.006)
for a, b in ((A, C), (C, L), (L, B)): friso(m, 'vela', [a + dz, mix(a, b, .5) + dz, b + dz], .0125, ouro, True, 6)
friso(m, 'vela', [A + V(0, .01, -.016), M + V(0, 0, -.018), B + V(0, -.01, -.016)], .0125, ouro, False, 6); friso(m, 'vela', [M + V(0, .01, -.016), L + V(0, 0, -.012)], .0105, ouro, True, 6)
for p, d in ((C, uni(V(.6, .5, 0))), (L, uni(V(1, -.12, 0)))): m.tubo('vela', [(*(p + d * k), r, r) for k, r in ((-.010, .017), (.030, .021), (.048, .019), (.054, .010))], ouro, 8, par=True); elip(m, 'vela', p, (.026, .026, .026), conta)
for p in (A, B): elip(m, 'vela', p + V(0, 0, -.012), (.030, .026, .028), conta, False)
# ---- no e duas fitas
for y, r, k in ((.424, .044, .020), (.396, .040, .019)): elip(m, 'tronco', (.006, y, .018), (r, k, r), conta, False, 10)
elip(m, 'tronco', (.044, .384, .030), (.020, .024, .020), conta, False, 8)
def seda(t): t.cor(RU); i, j = np.floor(t.v * 3), t.v * 3 % 1; w = np.where(t.x * 0 + t.u > .5, 1 - t.u, t.u); t.cor(RUE, (t.u > .78) | (i % 2 == 0) & (j > .25 + 1.6 * t.u) | (i % 2 == 1) & (t.u > .30) & (j < .5)); return t.img
for nome, pts in (('fitaA', [(-.004, .400, .010, .018), (-.036, .325, -.030, .034), (-.026, .240, -.040, .036), (-.075, .185, -.050, .042), (-.160, .165, -.080, .036), (-.232, .045, -.140, 0)]), ('fitaB', [(.014, .400, .020, .018), (.040, .315, .040, .036), (.070, .215, .080, .044), (.050, .120, .085, .046), (-.035, .085, .040, .038), (-.120, .000, .010, 0)])): rabiola(m, nome, 'tronco', [tuple(q[:3]) + (max(0, q[3]),) for q in suave(pts, 2)], seda, (0, 4, 6), 6, .34, (-.5, 0, .87))
src = open(AQUI + '/011_jarabrasa.py', encoding='utf8').read(); exec(compile(src[src.index('anima_voa(m, '):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); GIRO = 20; OC, NO = rv.pousa(m, cara, .062, .820, .024); NO = uni(NO * V(.9, .4, 1)); pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, .037, .027, GIRO, 'fbb41c', 'e0213c', '1c0810', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('jarabrasa', OC, NO, KO, iris=[[255, 206, 60], [250, 168, 26], [206, 104, 10]], longe=4.4); MED['olho'] = rente(m, OC, NO, .037, .027, GIRO, KO, 4)
CARAS = rv.caras(dict(abre=1.75, bravo=.55, pupila=.72, boca=0, sorriso=0), animado=dict(pupila=.9), bravo=dict(bravo=1.), assustado=dict(pupila=.45), dormindo=dict(arco=.3), desconfiado=dict(olharX=0))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
