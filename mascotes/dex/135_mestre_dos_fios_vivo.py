"""135 Mestre dos Fios refeito do zero pela ficha: raposa-fada de corpo em gota larga, capa creme de duas pontas, orelhas de vela com vareta de ouro e cordao de tres lacos; boca so em traco.
Medidas lidas na ficha com regua (1 ponto = .00265). Do 135_mestre_dos_fios.py so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from feras import *
from corpos import *
from cenas import *
from medidas import *
from vivo import *
TE, TEE, CR, CRE, OU, OUE, LI, TINTA = map(c1, ('12a0a6', '0b7680', 'fdf0dc', 'e6cdac', 'f9b42e', 'c4801a', 'b9a0dc', '0e1430')); H = (0, 1, 0)
duas = lambda c, s, n=-.35: (lambda t: (t.cor(c), t.cor(s, t.n[..., 1] < n), t.img)[-1]); ouro = duas(OU, OUE, -.40)
m = Mascote('Mestre dos Fios', (1024, 1024), 10000, min_tri=300)
m.osso('corpo', None, (0, .300, 0)); m.osso('cabeca', 'corpo', (0, .445, .010)); m.osso('asa', 'cabeca', (.090, .600, -.022), True); m.osso('braco', 'corpo', (.076, .365, .050), True); m.osso('perna', 'corpo', (.054, .115, .005), True)
def esfera(o, c, r, par=False, n=11): c = V(*c); a = np.radians([-90, -58, -20, 20, 58, 90]); m.tubo(o, [(*(c + V(0, r * np.sin(q), 0)), r * np.cos(q) * (abs(q) < 1.5), r * np.cos(q) * (abs(q) < 1.5)) for q in a], ouro, n, (0, 0, 1), par, livre=not par)
# ---- corpo em gota
def gota(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(TE); t.cor(TEE, (t.n[..., 1] < -.52) | (z < -.02) & (t.n[..., 1] < -.20)); t.cor(CR, (z > 0) & poli(a, y, [(-.01, .440), (0, .440), (.040, .372), (.020, .335), (.026, .270), (.018, .170), (0, .092), (-.01, .092)])); return t.img
m.tubo('corpo', [(0, .060, .002, 0, 0), (0, .078, .002, .015, .015), (0, .110, .002, .040, .040), (0, .145, .001, .068, .066), (0, .185, 0, .097, .092), (0, .230, -.002, .121, .112), (0, .275, -.003, .131, .118), (0, .320, -.002, .128, .115), (0, .360, 0, .110, .100), (0, .400, .004, .080, .076), (0, .435, .008, .055, .054), (0, .475, .012, .046, .046)], gota, 22, dens=1.6)
# ---- capa: aberta na frente, duas pontas para tras e para os lados
HA, HR, HY = [24, 52, 84, 112, 146, 180, 214, 248, 276, 308, 336], [.064, .108, .160, .200, .172, .148, .172, .200, .160, .108, .064], [.450, .420, .386, .354, .376, .394, .376, .354, .386, .420, .450]; hh = np.array(HA, float)
capa = lambda t: (t.cor(CR), t.cor(CRE, (t.r > .80) | (abs(t.c - .5) < .10)), t.img)[-1]
chapa(m, 'corpo', [[(np.sin(np.radians(h)) * (.050 + (r - .050) * f), .462 + (y - .462) * f - .010 * np.sin(np.pi * f), .008 + np.cos(np.radians(h)) * (.050 + (r - .050) * f)) for h, r, y in zip(HA, HR, HY)] for f in (0, .34, .68, 1)], .009, capa, (0, 1, .1), False, 1.2)
# ---- pernas, bracos e maos
m.tubo('perna', [(.054, .130, .002, 0, 0), (.055, .116, .002, .022, .022), (.056, .085, .004, .032, .031), (.057, .052, .005, .028, .027), (.058, .020, .006, .013, .013), (.058, .002, .006, 0, 0)], lambda t: (t.cor(CR), t.cor(CRE, abs(t.x) > .070), t.cor(TE, t.y > .088 - 6 * (abs(t.x) - .056) ** 2), t.cor(TEE, (t.y > .088 - 6 * (abs(t.x) - .056) ** 2) & (abs(t.x) > .070)), t.img)[-1], 11, par=True)
m.tubo('braco', [(.072, .372, .050, .030, .030), (.084, .352, .090, .031, .030), (.084, .335, .118, .026, .026)], duas(TE, TEE), 9, H, True)
def mao(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.45); t.cor(TINTA, (t.z > .135) & (t.y < .326) & ((abs(abs(t.x) - .071) < .0017) | (abs(abs(t.x) - .089) < .0017))); return t.img
m.tubo('braco', [(.080, .330, .088, 0, 0), (.080, .330, .096, .026, .024), (.080, .329, .116, .037, .035), (.080, .326, .136, .037, .034), (.080, .322, .152, .026, .024), (.080, .320, .160, 0, 0)], mao, 13, H, True, dens=2.)
# ---- cabeca: secoes medidas, pele fechada, boca so em traco
TOPO = ([-.082, -.058, -.020, .020, .055, .085, .108, .125, .138, .147], [.530, .570, .597, .603, .592, .566, .538, .508, .489, .474]); FIM = ([-.082, -.050, 0, .060, .105, .130, .147], [.505, .474, .454, .446, .449, .457, .470])
LARGO = ([-.082, -.058, -.020, .020, .050, .080, .105, .125, .138, .147], [.026, .062, .094, .101, .096, .080, .058, .035, .018, .0]); MEIO = ([-.082, 0, .080, .120, .147], [.518, .518, .500, .482, .472])
def secao(z, n=14):
    t, b, w, c = (float(np.interp(z, *q)) for q in (TOPO, FIM, LARGO, MEIO)); a = np.linspace(0, np.pi / 2, 120); y = np.linspace(0, 1, 121)[1:]; return [(*q, z) for q in rv.Cranio.passo(np.r_[np.c_[w * np.sin(a) ** .92, c + (t - c) * np.cos(a)], np.c_[w * (1 - y ** 2.2), c - (c - b) * y]], n)]
def cabeca(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(CR); t.cor(CRE, (z < -.045) | (y < .462)); t.cor(OU, (z > .03) & poli(a, y, [(.022, .552), (.038, .566), (.052, .564), (.044, .553)]))
    k = np.clip(a / .012, 0, 1); t.cor(TINTA, (z > .10) & (a < .012) & (abs(y - .4625 - .0018 * k * k) < .0010 - .0005 * k)); return t.img
molde(m, 'cabeca', [[(0, .518, -.088)] * 14] + [secao(z) for z in (-.080, -.064, -.042, -.016, .012, .038, .060, .080, .097, .110, .121, .130, .138, .144)] + [[(0, .472, .148)] * 14], cabeca, 3.6); m.pecas[-1]['solido'] = True; m.pecas[-1]['espelho'] = True
m.tubo('cabeca', [(0, .472, .1445, .001, .001), (0, .477, .1470, .0040, .0025), (0, .4825, .1455, .0068, .0035), (0, .485, .140, 0, 0)], ouro, 8, livre=True)
m.tubo('cabeca', [(.040, .506, .020, .036, .046), (.082, .504, -.010, .032, .034), (.116, .516, -.052, .022, .020), (.150, .538, -.102, 0, 0)], duas(CR, CRE, -.30), 9, H, True)
m.tubo('cabeca', [(.050, .562, .020, .034, .034), (.072, .592, .002, .028, .028), (.090, .618, -.018, .020, .020)], duas(CR, CRE), 9, (0, 0, 1), True); esfera('cabeca', (.094, .618, -.026), .031, True)
lamina(m, 'cabeca', [(0, .545, .1100, .002), (0, .572, .0920, .0130), (0, .600, .0620, .0230), (0, .616, .0280, .0260), (0, .640, -.004, .0150), (0, .652, -.026, .001)], .010, lambda t: (t.cor(TE), t.cor(TEE, t.r > .74), t.img)[-1], (0, .8, .6), .008, False); lamina(m, 'cabeca', [(0, .600, .012, .020), (0, .618, -.028, .016), (0, .622, -.062, .001)], .010, lambda t: t.cor(TEE).img, (0, .9, -.2), .006, False)
# ---- orelhas de vela
OI = [(.088, .628, -.018), (.114, .668, -.042), (.134, .716, -.062), (.146, .775, -.070), (.143, .835, -.062), (.126, .890, -.040), (.096, .938, -.012), (.052, .988, .014)]; OE = [(.080, .556, -.034), (.175, .572, -.092), (.262, .614, -.166), (.306, .692, -.203), (.300, .785, -.180), (.234, .868, -.122), (.145, .935, -.052), (.056, .990, .014)]
OI, OE = suave(OI, 2), suave(OE, 2)
def vel(t): c, r = t.c, t.r; t.cor(TE); t.cor(CR, (c < .58 + .82 * r) & (c > .14 + 1.13 * r) & (r > .03)); t.cor(LI, (r < .24) & (c > .86 + .10 * (r / .24))); return t.img
chapa(m, 'asa', [[V(*a) * (1 - c) + V(*b) * c + V(-.012, 0, -.032) * np.sin(np.pi * c) * np.sin(np.pi * min(1, .12 + i / 14)) for c in (0, .25, .5, .75, 1)] for i, (a, b) in enumerate(zip(OI, OE))], .009, vel, (0, 0, 1), True, 2.)
VR = OE[4:]; w = [.003, .008, .0115, .0135, .0145, .0145, .0140, .0130, .0120, .0115, .0110]; T = uni(np.gradient(VR, axis=0)); m.tubo('asa', [(*p, q, q) for p, q in zip(VR, w)], lambda t: (t.cor(OU), t.cor(OUE, (t.u > .28) & (t.u < .62)), t.cor(OUE, (abs(t.v - .30) < .006) | (abs(t.v - .60) < .006)), t.img)[-1], 8, (0, 0, 1), True, tang=T); esfera('asa', (.050, .994, .016), .0265, True)
# ---- cordao entre as maos, volta curta para tras e tres lacos
friso(m, 'corpo', suave([(-.080, .306, .146), (0, .297, .146), (.080, .306, .146)], 3), .0095, ouro, False, 6); friso(m, 'corpo', suave([(.080, .306, .146), (.142, .304, .112), (.172, .268, .040), (.150, .236, -.030), (.095, .232, -.080)], 3), .0095, ouro, False, 6)
C = [(-.080, .306, .146, .0105), (-.150, .262, .122, .0105), (-.225, .286, .100, .0105), (-.300, .326, .080, .0105), (-.345, .385, .064, .0105), (-.366, .425, .054, .0100)]; u = rabiola(m, 'fita', 'corpo', C, ouro, (0, 2, 3), 6, 1.)
def laco(o, c, k, g):
    c = V(*c); l0, a0 = uni(V(.92, 0, .39)), V(0, 1, 0); l, a = l0 * np.cos(g) + a0 * np.sin(g), a0 * np.cos(g) - l0 * np.sin(g); nn = np.cross(l, a); f = lambda t: (t.cor(OU), t.cor(OUE, (t.r < .28) | ((t.p - c) @ a < -.40 * k)), t.img)[-1]
    for s in (1, -1):
        chapa(m, o, [[c + l * s * k * (x - .20 * x * q * q) + a * k * (w * q + .16 * x) + nn * .20 * k * np.sin(np.pi * x * .9) * (1 - q * q) for q in (-1, -.5, 0, .5, 1)] for x, w in ((.06, .12), (.42, .36), (.84, .64), (1.10, .70))], k * .15, f, tuple(nn), False)
        lamina(m, o, [(*(c + l * s * .06 * k), .08 * k), (*(c + (l * s * .30 - a * .50) * k), .20 * k), (*(c + (l * s * .46 - a * .95) * k), .24 * k)], .010, lambda t: (t.cor(OU), t.cor(OUE, t.r < .4), t.img)[-1], tuple(nn), .004, False)
    esfera(o, c + nn * .006, k * .27)
laco('fita1', (-.222, .286, .106), .052, .22); laco('fita2', (-.298, .328, .086), .052, -.18); laco(u, (-.364, .424, .058), .060, .04)
src = open(AQUI + '/135_mestre_dos_fios.py', encoding='utf8').read(); exec(compile(src[src.index('fio = lambda x'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.margem(m); GIRO, KO, LAR = 17, .200, 1.50; OC, NO = rv.pousa(m, cabeca, .0520, .5110, .016); NO = uni(NO * V(.8, .5, 1))
MED = olho(rv.medidas('mestreDosFios', OC, NO, KO, iris=[[42, 68, 116], [18, 34, 74], [8, 14, 40]], longe=4.6), *(lambda e: (e[0] / LAR, e[1]))(eixos(NO, GIRO)))
CARAS = rv.caras(dict(abre=.88, bravo=.52, pupila=1.1, boca=0, sorriso=0), animado=dict(abre=1.2, pupila=1.25), bravo=dict(abre=.8, bravo=.9, pupila=.85), assustado=dict(abre=1.3, pupila=.7), desconfiado=dict(abre=.6))
for c in CARAS.values(): c['boca'] = 0      # boca so em traco: a expressao fica nos olhos
if __name__ == '__main__': sys.exit(grava(m, __file__, cabeca, MED, CARAS, tudo=True))
