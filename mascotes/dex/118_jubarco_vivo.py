"""118 Jubarco com rosto vivo: cabeca nova de leao pela arte, mandibula fechada em repouso e 10 caras. O corpo e a juba vem de 118_jubarco.py, sem a cabeca antiga; o original nao muda."""
import os, sys, types
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
from lowpoly import V, rampa, uni
from voo import *
from feras import *
# a pele do corpo e uma so: a cabeca sai antes de ela ser costurada
FORA = ("p.gomo('cabeca'", "p.gomo('queixo'", "m.tubo('queixo'", "for o, a, b, w in", "m.tubo('cabeca'", "m.tubo('orelha'"); src = open(AQUI + '/118_jubarco.py', encoding='utf8').read().split('\n'); assert sum(l.startswith(FORA) for l in src) == 6
base = types.ModuleType('jubarco_corpo'); base.__file__ = AQUI + '/118_jubarco.py'; exec(compile('\n'.join(l for l in src if not l.startswith(FORA)), base.__file__, 'exec'), base.__dict__); m = base.m; m.max_tri = 9000
c1 = lambda h: rampa(h); LAR, LARE, LARC, MAR, MARE, MARC = c1('f8a43c'), c1('d8802a'), c1('ffc060'), c1('46343a'), c1('32242a'), c1('5c464a'); VERM, VERME, OSSO, OSSOE = c1('d03c44'), c1('a02834'), c1('fff0d4'), c1('e0bc90'); BOCA, GOELA, LING, LING2, TINTA = c1('a43440'), c1('5c1420'), c1('f08890'), c1('c85a68'), c1('0c0808')
E, L = .480, .448; K = rv.Cranio([rv.massa((0, .560, .310), (.138, .118, .118, .128, .13)), rv.massa((.072, .478, .350), (.068, .066, .066, .075, .08)), rv.massa((0, E, .425), (.086, .056, .078, .108, .14), 2.4)], E, L, .345, ceu=.028)
def cabeca(t):
    a, y, z, n = abs(t.x), t.y, t.z, t.n; t.cor(LAR); t.cor(LARE, (z < .36) & (y < .50)); t.cor(LARC, (y > .635) & (z > .30) & (a > .045) & (a < .09))
    t.cor(MAR, poli(z, y, [(.60, .30), (.60, .528), (.455, .535), (.425, .505), (.385, .520), (.352, .560), (.335, .545), (.350, .490), (.372, .465), (.360, .30)]))             # mascara escura do focinho, que sobe atras do olho
    t.cor(LARC, (z > .425) & (a < .030 - .20 * (z - .44)) & (y > .515)); t.cor(MARC, (z > .470) & (y > .500) & (a > .016) & (a < .055))
    t.cor(MAR, (y > .650 + .9 * a) & (z > .28)); u, v = a - .058, y - .632 + .25 * (a - .058); t.cor(MAR, (z > .33) & ((u / .020) ** 2 + (v / .009) ** 2 < 1))
    t.cor(TINTA, (z > .47) & (((a - .034) / .011) ** 2 + ((y - .506 + .4 * (a - .034)) / .0065) ** 2 < 1)); d = K.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (z < .40)); return t.img
K.molda(m, molde, cabeca, [.200, .235, .270, .305, .335, .348, .370, .392, .412, .432, .452, .475], 2.2)
def queixo(t): t.cor(MAR); t.cor(MARE, (t.y < .415) | (t.z < .39)); d = (t.u < .297) & (t.z < K.zl - .012); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < .40)); return t.img
K.mandibula(m, molde, queixo, [.310, .345, .375, .405, .435, .465, .490], 1.4)
m.tubo('queixo', [(0, .430, .365, .036, .009), (0, .433, .410, .044, .012), (0, .434, .455, .036, .011), (0, .432, .482, .018, .007), (0, .430, .490, 0, 0)], lambda t: (t.cor(LING), t.cor(LING2, (abs(t.x) < .003) & (t.n[..., 1] > .4)), t.img)[-1], 9, (0, 1, 0))
osso = lambda t: (t.cor(OSSO), t.cor(OSSOE, t.v < .25), t.img)[-1]
for o, a, b, w in (('cabeca', (.044, .456, .500), (.049, .404, .512), .0135), ('cabeca', (.070, .454, .445), (.073, .424, .450), .010), ('queixo', (.050, .432, .470), (.046, .470, .474), .011)): m.tubo(o, [(*a, w, w), (*(V(*a) * .5 + V(*b) * .5), w * .75, w * .75), (*b, 0, 0)], osso, 6, par=True, tampa=False)
m.tubo('cabeca', [(0, .500, .508, .034, .028), (0, .518, .536, .034, .028), (0, .542, .558, .025, .021), (0, .566, .564, .013, .012), (0, .588, .554, 0, 0)], lambda t: (t.cor(VERM), t.cor(VERME, t.y < .528), t.img)[-1], 9, livre=True)                    # chifre do focinho
def orelha(t):
    d = np.hypot(abs(t.x) - .150, t.y - .655); f = t.n[..., 2] > .2; t.cor(MAR); t.cor(MARC, f); t.cor(LAR, f & (d < .058)); t.cor(LARE, f & (d < .058) & (t.y > .680 - .5 * (abs(t.x) - .150))); return t.img
m.tubo('orelha', [(.108, .590, .262, .034, .026), (.128, .616, .262, .064, .032), (.150, .655, .262, .078, .032), (.166, .690, .262, .060, .028), (.174, .712, .262, .028, .016), (.176, .718, .262, 0, 0)], orelha, 14, par=True)
for a_, b_, w in (((.105, .480, .345), (.172, .455, .285), .040), ((.098, .515, .335), (.168, .520, .275), .034)): lamina(m, 'cabeca', [(*a_, w * .8), (*(V(*a_) * .5 + V(*b_) * .5 + V(.012, 0, .010)), w), (*b_, .002)], .016, lambda t: t.cor(LAR).img, (.7, .1, .7), .014, True)      # tufos da bochecha
OL, NO = rv.pousa(m, cabeca, .068, .562, .028)
rv.fecha_boca(m)
MED = rv.medidas('jubarco', OL, NO, .37, dict(y=L + .005, z=K.ponta(), l=.10, fim=.40, k=.14, teto=.49, pintada=0), iris=[[130, 240, 226], [56, 204, 192], [16, 112, 112]], longe=4.6)
CARAS = rv.caras(dict(abre=1.45, bravo=.95, boca=.12, sorriso=-.1))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cabeca, MED, CARAS) else 1)
