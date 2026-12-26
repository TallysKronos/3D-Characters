"""115 Infusim refeito do zero pela ficha: cubo de porcelana que enche a xicara, topete de vapor em caracol facetado, uma folha erguida e outra deitada, alca, cordao dourado e etiqueta de cha; olho oval sem branco e boquinha pintada.
Medidas lidas na ficha com regua (1 ponto = .00405). Do 115_infusim.py so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from cenas import *
from medidas import *
from vivo import *
CR, CRE, RO, ROE, AG, AGE, TE, TEE, OU, OUE, TINTA = map(c1, ('fdeed2', 'ecc99c', 'fb7078', 'cf4a58', '1fd0c0', '109a92', '0b7276', '075054', 'fbc030', 'cc861a', '140c10')); H = (0, 1, 0)
duas = lambda c, s, n=-.35: (lambda t: (t.cor(c), t.cor(s, t.n[..., 1] < n), t.img)[-1]); ouro, agua = duas(OU, OUE), duas(AG, AGE)
m = Mascote('Infusim', (1024, 1024), 7000, min_tri=300)
m.osso('corpo', None, (0, .40, 0)); m.osso('cacho', 'corpo', (.0, .720, .10)); m.osso('asa', 'corpo', (.250, .300, .110), True); m.osso('alca', 'corpo', (.270, .510, -.140))
# ---- cubo de quina viva que enche a xicara
AN = [(.754, 0, 0, 0), (.752, .150, .120, -.120), (.736, .222, .200, -.196), (.690, .240, .226, -.222), (.640, .252, .244, -.238), (.590, .264, .260, -.252), (.540, .274, .272, -.264), (.490, .283, .281, -.274), (.440, .290, .287, -.282), (.390, .294, .290, -.287), (.340, .294, .288, -.288), (.290, .285, .278, -.280), (.220, .245, .235, -.240), (.180, 0, 0, 0)]
TH = np.radians([0, 9, 18, 27, 35, 42, 48, 56, 66, 78, 90, 102, 114, 124, 132, 140, 150, 165, 180]); pw = lambda c: np.sign(c) * abs(c) ** (2 / 4.6)
def cara(t):
    a, y, z = abs(t.x), t.y, t.z; w = .82 * np.interp(-y, [-q[0] for q in AN], [q[1] for q in AN]) + .012; f = (z > 0) & (a < w); b = (z < 0) & (a < w); t.cor(AG); t.cor(AGE, (y < .36)); t.cor(CR, f | b); t.cor(CRE, (f | b) & (y < .325)); topo = y > .728; t.cor(RO, topo | f & (y > .592 + .60 * a) | b & (y > .300 + 1.75 * a)); t.cor(TINTA, (abs(a - w) < .0032) & ~topo)
    t.cor(TINTA, f & ((a / .025) ** 2 + ((y - .372) / .037) ** 2 < 1)); t.cor(RO, f & ((a / .0185) ** 2 + ((y - .371) / .0295) ** 2 < 1)); return t.img
molde(m, 'corpo', [[(w * pw(np.sin(g)) if 0 < g < 3.14 else 0, y, (fr if g <= np.pi / 2 else -bk) * pw(np.cos(g))) for g in TH] for y, w, fr, bk in AN], cara, 2.6); m.pecas[-1]['solido'] = True; m.pecas[-1]['espelho'] = True
for x, y, c in ((.128, .690, CRE), (.156, .690, ROE), (.156, .662, CRE)):      # quadradinhos: so de um lado, como na ficha
    o, n_ = rv.pousa(m, cara, x, y, .012); la = uni(np.cross(H, n_)); al = np.cross(n_, la); m.placa('corpo', [o + n_ * .003 + (la * i + al * j) * .0135 for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))], lambda t, c=c: t.cor(c).img, olha=tuple(n_), livre=True)
# ---- xicara facetada, de borda erguida dos lados
GR = np.linspace(180, 540, 21); an = lambda y, sobe, w, d: [(w * np.sin(np.radians(g)), y + sobe * abs(np.sin(np.radians(g))) ** 3, d * np.cos(np.radians(g))) for g in GR]
def pires(t): t.cor(TE); t.cor(TEE, t.y < .135); t.cor(AG, t.r < .075); q = lambda x, y: (abs(t.x - x) + abs(t.y - y)) < .021; t.cor(AG, (t.z > 0) & (q(-.200, .205) | q(-.176, .182) | q(-.200, .160) | q(-.224, .182))); return t.img
chapa(m, 'corpo', [an(.262, .062, .402, .362), an(.205, .030, .368, .326), an(.145, .008, .280, .246), an(.100, 0, .165, .145), an(.082, 0, .070, .062), an(.080, 0, .004, .004)], .020, pires, (0, -1, 0), False, 2.4)
# ---- topete de vapor: fita grossa em caracol, de quinas
Cc = np.array([(-.052, .655, .282, 0), (-.012, .705, .262, .026), (.045, .765, .185, .054), (.088, .845, .105, .070), (.078, .930, .055, .074), (.010, .990, .025, .070), (-.080, .990, .005, .064), (-.150, .930, .0, .058), (-.158, .852, .0, .050), (-.105, .805, .004, .040), (-.050, .828, .010, .030), (-.048, .878, .014, .020), (-.078, .890, .016, .010)]); T = uni(np.gradient(Cc[:, :3], axis=0))
m.tubo('cacho', [(*q[:3], q[3], q[3] * .86 + .004 * (q[3] > 0)) for q in Cc], lambda t: (t.cor(RO), t.cor(ROE, (t.n[..., 1] < -.40) & (t.v < .55)), t.img)[-1], 8, livre=True, tang=T, corte=[uni(np.cross(t, V(0, 0, 1))) for t in T], dens=1.2)
# ---- folhas: a direita erguida, a esquerda deitada
def erguida(t): t.cor(RO); t.cor(CR, (t.c > .34 + .62 * t.r) & (t.r < .92)); q = lambda r, c: (abs(t.r - r) < .055) & (abs(t.c - c) < .075); t.cor(CR, q(.78, .20) | q(.89, .35)); t.cor(CRE, (t.c > .34 + .62 * t.r) & (t.c > .90)); return t.img
chapa(m, 'asa_D', [[(-.300, .500, .150), (-.285, .400, .205), (-.245, .255, .225)], [(-.400, .575, .165), (-.372, .455, .235), (-.330, .300, .240)], [(-.505, .600, .165), (-.462, .478, .235), (-.420, .335, .235)], [(-.610, .612, .150), (-.558, .490, .205), (-.512, .372, .205)]], .022, erguida, (.2, .3, 1), False, 1.8)
def deitada(t): t.cor(RO); t.cor(CR, (t.c > .52 - .10 * t.r) & (t.r > .12)); t.cor(CRE, (t.c > .86)); return t.img
chapa(m, 'asa_E', [[(.235, .345, .235), (.215, .310, .270), (.190, .275, .285)], [(.310, .405, .215), (.305, .345, .275), (.290, .290, .285)], [(.395, .410, .185), (.400, .350, .240), (.392, .305, .245)], [(.480, .382, .150), (.484, .376, .152), (.486, .370, .152)]], .022, deitada, (0, .5, 1), False, 1.8)
# ---- alca, cordao e etiqueta
friso(m, 'alca', [(.255, .605, -.140), (.330, .650, -.165), (.410, .640, -.185), (.440, .575, -.190), (.415, .490, -.180), (.345, .435, -.160), (.265, .430, -.140)], .036, agua, False, 6)
m.osso('fita1', 'corpo', (.0, .650, -.230)); m.tubo('corpo', [(0, .645, z, r, r) for z, r in ((-.215, .046), (-.246, .046), (-.252, .030))], agua, 10, H, livre=True)
friso(m, 'fita1', suave([(0, .645, -.240), (.040, .665, -.290), (.110, .735, -.300), (.190, .840, -.275), (.290, .905, -.245), (.420, .920, -.215)], 2), .0165, ouro, False, 7); elip(m, 'fita1', (.440, .918, -.210), (.044, .044, .044), ouro, False, 10); friso(m, 'fita1', [(.440 + .046 * np.cos(g), .918 + .046 * np.sin(g), -.210) for g in np.linspace(0, 2 * np.pi, 13)[:-1]], .0065, lambda t: t.cor(OUE).img, False, 4, fecha=True)
m.osso('fita2', 'fita1', (.452, .885, -.210)); c = V(.525, .775, -.205); a_, b_ = uni(V(1, -.50, 0)), uni(V(-.18, 1, 0)); chapa(m, 'fita2', [[c + a_ * .080 * i + b_ * .088 * j for i in (-1, 0, 1)] for j in (1, 0, -1)], .024, lambda t: (t.cor(RO), t.cor(CR, (abs(t.c - .5) < .27) & (abs(t.r - .5) < .29)), t.img)[-1], (0, 0, 1), False, 1.6)
src = open(AQUI + '/115_infusim.py', encoding='utf8').read(); exec(compile(src[src.index('vap = lambda a'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.separa_forro(m); rv.margem(m); OC, NO = rv.pousa(m, cara, .134, .480, .030); NO = uni(NO * V(.6, .4, 1)); pinta, KO, OLHO = amendoa(m, 'corpo', OC + NO * .001, NO, .040, .066, -6, '0f7478', 'fdeed2', '140c10', (-.020, .0015, .0028, .0042, .0050), oval=True)
m.pecas.pop(); la_, al_ = eixos(NO, -6); m.placa('corpo', [OC + NO * .0045 + la_ * .040 * np.sin(g) + al_ * .066 * np.cos(g) for g in np.linspace(0, 2 * np.pi, 17)[:-1]], pinta, olha=tuple(NO), par=True, dens=5.)      # folha sem espessura: fechado, o olho nao deixa contorno
MED = rv.medidas('infusim', OC, NO, KO, iris=[[34, 160, 156], [14, 116, 120], [8, 72, 78]], longe=4.4); MED['olho'] = OLHO
CARAS = rv.caras(dict(abre=2.1, bravo=0, pupila=.6, boca=0, sorriso=0), dormindo=dict(arco=.3), desconfiado=dict(olharX=0))
for c in CARAS.values(): c['boca'] = 0      # boquinha pintada, sem cavidade
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
