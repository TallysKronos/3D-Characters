"""162 Platyx refeito do zero pela ficha: ornitorrinco timido de cabeca-pipa fechada (sem aba), olho grande de sobrancelha caida, bico chato fechado (sem boca), mangas angulosas, barriga creme, balao listrado no rabo e pes de membrana.
Medidas lidas na ficha com regua (1 ponto = .00285). Do 162_platyx.py so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from feras import *
from cenas import *
from medidas import *
from vivo import *
AG, AGE, RX, RXE, CR, CRE, LJ, LJE, OU, OUE, TINTA = map(c1, ('30aeae', '1f8289', '4c437c', '352e5c', 'fdeccf', 'eccba0', 'fcb034', 'd8821c', 'f8b83c', 'c8821c', '161426')); H = (0, 1, 0)
duas = lambda c, s, n=-.35: (lambda t: (t.cor(c), t.cor(s, t.n[..., 1] < n), t.img)[-1]); ouro = duas(OU, OUE)
m = Mascote('Platyx', (1024, 1024), 9000, min_tri=300)
bipede(m, (0, .220, 0), (0, .330, 0), (0, .570, .010), (.165, .490, .030), (.245, .390, .060), (.285, .290, .085), (.110, .210, .0), (.122, .140, .010), (.122, .078, -.010)); m.osso('cauda1', 'quadril', (0, .315, -.200)); m.osso('fita1', 'cauda1', (0, .300, -.265))
# ---- corpo inteirico de pera
CO = suave([(.620, .100, .090, -.100), (.560, .140, .130, -.115), (.490, .205, .180, -.140), (.420, .262, .212, -.166), (.345, .300, .230, -.184), (.275, .300, .230, -.184), (.210, .262, .202, -.162), (.160, .190, .145, -.118), (.135, .090, .066, -.056), (.130, 0, 0, 0)], 2)
def anel_(y, w, f, b): return [(w * np.sin(g) if 0 < g < 3.14 else 0, y, (f + b) / 2 + (f - b) / 2 * np.cos(g)) for g in np.linspace(0, np.pi, 13)]
G = np.array([anel_(*q) for q in CO]); cb, qd = degrau(G[..., 1], .50, .60), 1 - degrau(G[..., 1], .20, .33)
def pele(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(RX); t.cor(RXE, (y < .235) | (z < -.02) & (y < .30)); t.cor(RXE, y > .545); f = z > .03; c = f & (y < .545) & (y > .165) & (a < np.interp(y, [.165, .24, .34, .44, .545], [.158, .166, .128, .076, .026])); t.cor(CR, c); t.cor(CRE, c & ((y < .270) | (y > .50))); t.cor(CRE, c & (a < .0022)); return t.img
couro(m, ['cabeca', 'tronco', 'quadril'], G, np.stack([cb, (1 - cb) * (1 - qd), qd * (1 - cb)], -1), pele, 1.6, (0, .35, .02))
# ---- cabeca-pipa: poliedro fechado, cada face plana
A, F, M_, S_, B_, C0, C1, Bb = V(0, .952, .010), V(0, .826, .218), V(.196, .738, .150), V(.373, .741, -.020), V(0, .712, -.260), V(0, .572, .165), V(.222, .578, .040), V(0, .553, -.110); mix = lambda a, b, f: a + (b - a) * f
def fileira(p): return [mix(p[0], p[1], k / 5) for k in range(5)] + [mix(p[1], p[2], k / 2) for k in range(2)] + [mix(p[2], p[3], k / 3) for k in range(4)]
R0, R1, R2 = [A] * 11, fileira((F, M_, S_, B_)), fileira((C0, C1, C1 + V(.004, 0, -.030), Bb)); mr = lambda a, b, k: [mix(p, q, k) for p, q in zip(a, b)]
def cara(t):
    a, y, z = abs(t.x), t.y, t.z; u, v = t.u * 10, t.v; ri = np.interp(v, [q_v[0], q_v[4], q_v[-1]], [0, 1, 2]); alto = ri < 1; t.cor(AG); t.cor(AGE, alto & (u > 5) & (u < 7)); t.cor(AG, alto & (u > 7)); t.cor(AGE, alto & (u > 7) & (z < -.13)); lo = ~alto; t.cor(AGE, lo & (u < 5)); t.cor(RX, lo & (u >= 5)); t.cor(RXE, lo & (u >= 7)); f = lo & (u < 5)
    c = f & poli(a, y, [(.014, .56), (.018, .650), (.030, .728), (.062, .768), (.110, .764), (.160, .726), (.186, .690), (.166, .640), (.120, .56)]); t.cor(CR, c); t.cor(CRE, c & (y < .640 - .1 * a))
    d = (a - .104) / .040; g = .800 - .016 * d - .010 * d * d; t.cor(TINTA, (z > 0) & (abs(d) < 1) & (abs(y - g) < .0085 * (1 - .75 * np.clip(d, 0, 1)) * (1 - .4 * np.clip(-d, 0, 1)))); return t.img
LN = [mr(R0, R1, k) for k in (0, .25, .5, .75, 1)] + [mr(R1, R2, k) for k in (.2, .4, .6, .8, 1)]; molde(m, 'cabeca', LN, cara, 2.8); q_ = m.pecas[-1]; q_['solido'] = True; q_['espelho'] = True; _d = np.linalg.norm(np.diff(np.array(LN), axis=0), axis=2).max(1); q_v = np.r_[0, np.cumsum(_d)] / _d.sum()
# ---- bico chato e fechado
bic = [(0, .690, .175, .012, .010), (0, .672, .196, .038, .022), (0, .640, .226, .056, .032), (0, .616, .268, .074, .024), (0, .604, .312, .086, .018), (0, .601, .342, .070, .014), (0, .600, .358, .030, .009), (0, .600, .362, 0, 0)]
m.tubo('cabeca', bic, lambda t: (t.cor(LJ), t.cor(LJE, t.n[..., 1] < -.30), t.cor(TINTA, (((abs(t.x) - .022) / .0075) ** 2 + ((t.z - .238) / .010) ** 2 < 1) & (t.n[..., 1] > .2)), t.img)[-1], 12, H, tampa=False, dens=1.8)
m.tubo('cabeca', [(0, .610, .150, .050, .030), (0, .594, .220, .062, .022), (0, .584, .290, .066, .013), (0, .586, .328, .044, .009), (0, .588, .340, 0, 0)], lambda t: t.cor(LJE).img, 10, H, tampa=False)
# ---- contas e varetas de ouro
def esfera(o, c, r, par=False, n=10): c = V(*c); a = np.radians([-90, -58, -20, 20, 58, 90]); m.tubo(o, [(*(c + V(0, r * np.sin(q), 0)), r * np.cos(q) * (abs(q) < 1.5), r * np.cos(q) * (abs(q) < 1.5)) for q in a], ouro, n, (0, 0, 1), par, livre=not par)
e0, e1 = A + V(.02, .022, .002), V(.216, .850, -.030); ex = lambda k: mix(e0, e1, k); esfera('cabeca', (0, .978, .006), .040); esfera('cabeca', ex(.24), .031, True); friso(m, 'cabeca', [ex(.2), ex(.6), ex(1.)], .0125, ouro, True, 8); friso(m, 'cabeca', [ex(.88), ex(.94), ex(1.06)], .0205, ouro, True, 8); friso(m, 'cabeca', [ex(.76), ex(.785), ex(.81)], .0175, ouro, True, 8)
# ---- mangas angulosas e maozinhas
def manga(t): t.cor(AG); t.cor(AGE, t.n[..., 1] < -.45); k = np.arctan2(t.n[..., 2], t.n[..., 0] * np.sign(t.x)); t.cor(RX, (k < -.20) | (k > 2.3)); return t.img
m.tubo('braco', [(.140, .530, .020, .030, .030), (.172, .490, .032, .062, .056), (.215, .435, .050, .074, .062), (.246, .392, .060, .070, .058)], manga, 9, (0, 0, 1), True); m.tubo('antebraco', [(.228, .432, .052, .030, .028), (.244, .398, .060, .082, .062), (.262, .345, .070, .080, .058), (.280, .300, .082, .058, .046), (.286, .284, .086, .046, .038)], manga, 6, (0, 0, 1), True)
m.tubo('mao', [(.282, .304, .084, .030, .028), (.288, .278, .088, .046, .038), (.298, .244, .098, .048, .038), (.304, .220, .102, .034, .028), (.306, .210, .104, 0, 0)], duas(RX, RXE), 9, (0, 0, 1), True)
for d in (-1, 0, 1): m.tubo('mao', [(.300 + d * .024, .240, .100, .017, .017), (.305 + d * .031, .208 + abs(d) * .006, .106, .0175, .0175), (.307 + d * .034, .186 + abs(d) * .008, .108, .011, .011), (.308 + d * .035, .180 + abs(d) * .008, .108, 0, 0)], duas(RX, RXE), 8, (0, 0, 1), True, tampa=False)
# ---- pernas curtas e pes de membrana
m.tubo('coxa', [(.105, .230, .0, .060, .066), (.114, .180, .002, .064, .066), (.120, .135, .004, .052, .054), (.122, .118, .004, .040, .042)], duas(RX, RXE), 10, par=True); m.tubo('canela', [(.120, .150, .006, .034, .036), (.122, .100, -.002, .033, .036), (.122, .050, -.010, .040, .042)], duas(LJ, LJE), 9, par=True, tampa=False)
PE = [[(.090, .030, -.062), (.106, .046, -.066), (.122, .050, -.068), (.138, .046, -.066), (.154, .030, -.062)], [(.074, .026, .000), (.098, .070, .004), (.122, .086, .008), (.146, .070, .004), (.170, .026, .000)], [(.046, .016, .080), (.086, .036, .084), (.126, .056, .088), (.166, .036, .084), (.208, .016, .076)], [(.018, .012, .150), (.076, .018, .134), (.130, .026, .160), (.186, .018, .130), (.244, .012, .138)], [(.010, .010, .172), (.076, .012, .146), (.132, .012, .190), (.190, .012, .142), (.258, .010, .156)]]
chapa(m, 'pe', PE, .018, lambda t: (t.cor(LJ), t.cor(LJE, (abs(t.c - .25) < .07) & (t.r > .45) | (abs(t.c - .75) < .07) & (t.r > .45)), t.img)[-1], H, True, 1.4)
# ---- balao listrado, no de ouro e fitas
TH = np.radians(np.linspace(0, 180, 9)); m.tubo('cauda1', [(0, .372 + .018 * (1 - np.cos(h)), -.450 + .185 * np.cos(h), .222 * np.sin(h) * (h < 3.1), .212 * np.sin(h) * (h < 3.1)) for h in TH], lambda t: (t.cor(AG), t.cor(RX, ((np.arctan2(t.y - .385, abs(t.x)) * 5 / np.pi + .25) % 2) < 1), t.cor(AGE, (((np.arctan2(t.y - .385, abs(t.x)) * 5 / np.pi + .25) % 2) >= 1) & (t.n[..., 1] < -.45)), t.cor(RXE, (((np.arctan2(t.y - .385, abs(t.x)) * 5 / np.pi + .25) % 2) < 1) & (t.n[..., 1] < -.45)), t.img)[-1], 16, H, tampa=False, livre=True, dens=1.3, tang=[(0, 0, -1)] * 9)
for z, y, r in ((-.218, .322, .050), (-.250, .332, .056), (-.280, .342, .050)): m.tubo('cauda1', [(0, y + .3 * q, z - q, r * w, r * w) for q, w in ((-.018, .78), (-.008, 1), (.008, 1), (.018, .78))], ouro, 11, H, livre=True)
for s in (1, -1): lamina(m, 'fita1', [(.012 * s, .305, -.262, .016), (.036 * s, .215, -.292, .030), (.066 * s, .110, -.302, .040)], .010, lambda t: (t.cor(AG), t.cor(AGE, t.r < .35), t.img)[-1], (0, 0, -1), .006, False)
src = open(AQUI + '/162_platyx.py', encoding='utf8').read(); exec(compile(src[src.index('proporcao(m, dict('):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); KO, LAR, GIRO = .455, 1.02, -4; OC, NO = rv.pousa(m, cara, .090, .706, .030); NO = uni(NO * V(.75, .5, 1))
MED = olho(rv.medidas('platyx', OC, NO, KO, iris=[[156, 92, 50], [104, 54, 28], [50, 22, 14]], longe=4.4), *(lambda e: (e[0] / LAR, e[1]))(eixos(NO, GIRO)))
CARAS = rv.caras(dict(abre=1.72, bravo=-.45, pupila=1.1, boca=0, sorriso=0), dormindo=dict(arco=.3))
for c in CARAS.values(): c['boca'] = 0      # bico fechado, como na ficha
if __name__ == '__main__': sys.exit(grava(m, __file__, cara, MED, CARAS, tudo=True))
