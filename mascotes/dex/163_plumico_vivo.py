"""163 Plumico refeito do zero pela ficha: bebe coruja-pipa, losango de costas em piramide e frente cheia, mascara de coracao, olho roxo bravo e bico curto fechado (sem boca).
Medidas lidas na ficha com regua (1 ponto = .00311). Do 163_plumico.py so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from feras import *
from cenas import *
from medidas import lamina
from vivo import *
AM, AME, AMF, CR, CRE, MG, MGE, TINTA = map(c1, ('643054', '46203c', '2c1428', 'fcead8', 'e2c6b0', 'a24a94', '7a3270', '180a14'))
m = Mascote('Plumico', (1024, 1024), 6000, min_tri=300); m.osso('corpo', None, (0, .580, 0)); m.osso('asa', 'corpo', (.190, .610, 0), True)
# ---- pipa: cada altura e um corte com a frente cheia, a quina do lado e as costas em cumeeira
YS = [1.0, .95, .90, .80, .70, .60, .50, .40, .30, .20, .165]; ZO = -.035
LADO, FRENTE, COSTA = ([1., .90, .80, .70, .62, .54, .44, .34, .25, .19, .165], [0, .100, .200, .312, .400, .312, .208, .122, .058, .016, 0]), (YS, [.035, .070, .108, .180, .238, .262, .246, .186, .108, .048, .030]), ([1., .90, .80, .70, .62, .54, .44, .34, .25, .165], [.035, -.012, -.070, -.140, -.190, -.130, -.050, .002, .020, .030])
def corte(y):
    w, f, b = (float(np.interp(-y, [-v for v in q[0]], q[1])) + s for q, s in ((LADO, 0), (FRENTE, ZO), (COSTA, ZO))); k_ = min(1, w / .10); q = f * (1 - k_) + .010 * k_; u = np.linspace(0, 1, 10); a = u * np.pi / 2
    return [(w * (.55 * s + .45 * v), y, q + (f - q) * (.62 * c + .38 * (1 - v))) for s, c, v in zip(np.sin(a), np.cos(a), u)] + [(w * (1 - v), y, q + (b - q) * v) for v in (.25, .5, .75, 1.)]
masc = [(-.01, .648), (0, .648), (.026, .705), (.056, .752), (.088, .784), (.078, .738), (.102, .765), (.136, .778), (.190, .768), (.162, .736), (.212, .728), (.256, .698), (.236, .645), (.239, .600), (.227, .535), (.192, .482), (.150, .447), (.100, .425), (.048, .394), (0, .352), (-.01, .352)]
def corpo_(t):
    a, y, f = abs(t.x), t.y, t.z > .012; t.cor(AM); t.cor(AME, (y < .60 - .30 * a) & f); t.cor(AME, ~f & (t.x < 0)); t.cor(TINTA, f & (a < .0032) & (y > .66)); t.cor(TINTA, ~f & (a < .0032))
    c = f & poli(a, y, masc); t.cor(CR, c); t.cor(CRE, c & ~poli(a, y + .022, masc) & (y < .56))
    t.cor(AMF, f & poli(a, y, [(.034, .536), (.060, .566), (.100, .606), (.138, .637), (.196, .660), (.166, .630), (.166, .578), (.148, .534), (.116, .510), (.074, .508)])); return t.img
Y_ = [1.0, .975, .94, .90, .85, .80, .755, .715, .675, .645, .62, .595, .565, .53, .49, .45, .41, .37, .33, .29, .25, .21, .185, .165]; molde(m, 'corpo', [corte(y) for y in Y_], corpo_, 3.2); m.pecas[-1]['solido'] = True; m.pecas[-1]['espelho'] = True
m.tubo('asa', [(.190, .600, -.01, .01, .01), (.200, .610, -.01, 0, 0)], lambda t: t.cor(AM).img, 4, par=True)      # o losango e inteirico: o osso da asa fica so para as animacoes
# ---- bico curto e fechado
def bico(t): t.cor(MG); t.cor(MGE, (t.y < .497) | (abs(t.x) > .030)); t.cor(AMF, (abs(t.y - .492 - .30 * abs(t.x)) < .0028) & (abs(t.x) > .010)); return t.img
m.tubo('corpo', [(0, .548, .212, .004, .004), (0, .524, .222, .021, .019), (0, .498, .230, .034, .025), (0, .474, .236, .022, .017), (0, .436, .234, 0, 0)], bico, 8, tampa=False, dens=2.)
# ---- duas penas listradas presas por no
def pena(t): k = t.y + .55 * (abs(t.x) - .20); t.cor(MG); t.cor(CR, (k > .130) & (k < .262)); t.cor(MGE, (k < .100) & (abs(t.x) < .232 + .2 * (.1 - t.y))); return t.img
for nome, s in (('fita', 1), ('cauda', -1)):
    B = V(.150 * s, .358, -.004); m.osso(nome + '1', 'corpo', B); m.osso(nome + '2', nome + '1', (.180 * s, .200, .0)); a = np.radians([-90, -55, -20, 20, 55, 90]); m.tubo(nome + '1', [(*(B + V(0, .031 * np.sin(q), 0)), .031 * np.cos(q) * (abs(q) < 1.5), .031 * np.cos(q) * (abs(q) < 1.5)) for q in a], lambda t: (t.cor(MG), t.cor(MGE, t.y < .348), t.img)[-1], 11, livre=True)
    P = [(.150, .338, .010), (.148, .295, .026), (.158, .245, .042), (.176, .200, .052), (.206, .145, .055), (.236, .095, .046), (.256, .048, .027), (.262, -.005, .001)]
    for o, g in ((nome + '1', P[:4]), (nome + '2', P[3:])): m.tubo(o, [(x * s, y, -.004, w, w * .42) for x, y, w in g], pena, 8, (0, 0, 1), livre=True, dens=1.6, tampa=False)
src = open(AQUI + '/163_plumico.py', encoding='utf8').read(); exec(compile(src[src.index('fi = lambda x'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.margem(m); GIRO = 27; OC, NO = rv.pousa(m, corpo_, .101, .571, .036); NO = uni(NO * V(1, .4, 1)); pinta, KO, OLHO = amendoa(m, 'corpo', OC + NO * .001, NO, .074, .044, GIRO, 'a850a0', '7a3e68', '180a14', (-.030, .0015, .0028, .0042, .0050))
MED = rv.medidas('plumico', OC, NO, KO, iris=[[206, 116, 200], [168, 80, 160], [104, 40, 104]], longe=4.4); MED['olho'] = OLHO
CARAS = rv.caras(dict(abre=1.6, bravo=.85, pupila=.45, boca=0), animado=dict(abre=2.2, pupila=.65), bravo=dict(abre=1.35, bravo=1.05, pupila=.38), assustado=dict(abre=2.7, pupila=.32), dormindo=dict(arco=.35), desconfiado=dict(olharX=0))
for c in CARAS.values(): c['boca'] = 0      # bico fechado, como na ficha
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
