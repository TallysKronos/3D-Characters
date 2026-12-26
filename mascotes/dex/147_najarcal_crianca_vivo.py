"""147 Najarcal crianca, refeita do zero pela ficha: cabeca em cunha de lascas, bocarra aberta (da arte) com goela grafite que desce em ponta pelo peito, pescoco em S com golas em V nas costas, duas velas armadas em cana, corda trancada e meia-lua; olho azul-petroleo sem branco.
Medidas lidas na ficha com regua (1 ponto = .00304). Do 147 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from feras import *
from cenas import *
from armadura import chapa
from medidas import lamina
from vivo import *
import serpente as sp
K = .00304; Y = lambda y: (463 - np.asarray(y, float)) * K; Z = lambda x: (1055 - np.asarray(x, float)) * K
CR, CRE, GR, GRE, TE, TEE, BB, BBE, TINTA = map(c1, ('feecd0', 'cfae98', '4a464f', '322f38', '0f7f88', '0a5a64', 'fdc67e', 'd3924c', '100c14'))
duas = lambda c, s, n=-.35: (lambda t: (t.cor(c), t.cor(s, t.n[..., 1] < n), t.img)[-1]); cr, bb, te = duas(CR, CRE), duas(BB, BBE), duas(TE, TEE)
m = Mascote('Najarcal crianca', (1024, 1024), 12000, min_tri=300)
for o, pai, q, d in (('tronco', None, (0, .10, .0), 0), ('pescoco1', 'tronco', (0, .230, .175), 0), ('pescoco2', 'pescoco1', (0, .480, .115), 0), ('cabeca', 'pescoco2', (0, .770, .000), 0), ('queixo', 'cabeca', (0, .745, .030), 0), ('asa', 'pescoco2', (.080, .540, .045), 1)): m.osso(o, pai, q, bool(d))
# ---- corpo: ponta do rabo, roda no chao, meia volta por dentro e pescoco em S
E = lambda g, A, B, y, r: (A * np.sin(np.radians(g)), y, B * np.cos(np.radians(g)), r, r)
P = [(.298, .212, .020, .024, .024), (.297, .150, .055, .044, .044), E(64, .288, .262, .100, .058), E(36, .276, .262, .080, .068), E(6, .270, .262, .076, .074), E(-26, .270, .260, .077, .077), E(-58, .270, .256, .079, .079), E(-92, .266, .246, .082, .080), E(-126, .256, .232, .088, .080), E(-160, .238, .212, .098, .080), E(-194, .208, .186, .112, .080), E(-228, .176, .160, .128, .082), E(-262, .146, .140, .144, .085), E(-296, .108, .150, .160, .088),
    (.034, .205, .150, .092, .082), (-.012, .275, .172, .092, .074), (-.022, .345, .162, .091, .068), (-.016, .420, .122, .092, .063), (-.006, .495, .088, .092, .060), (0, .575, .042, .084, .058), (0, .655, .006, .075, .055), (0, .730, -.018, .070, .050), (0, .800, -.030, .066, .046)]
nb = 9; bar = [(-q[0], .10, -q[2]) for q in P[:-nb - 1]] + [(-.5, .3, .5)] + [(-.1, .1, 1), (0, .15, 1), (0, .3, 1), (0, .5, 1), (0, .5, 1), (0, .5, 1), (0, .4, 1), (0, .3, 1), (0, .2, 1)]
c = sp.Corpo(m, ['tronco', 'pescoco1', 'pescoco2', 'cabeca'], [(.034, .205, .150), (-.006, .495, .088), (0, .765, -.024)], P, bar, .05)
S0, S1, S2 = c.perto((-.016, .400, .130)), c.perto((0, .60, .03)), c.perto((0, .80, -.03))
def pele(t):
    t.cor(CR); t.cor(CRE, t.n[..., 1] < -.42); t.cor(CRE, (t.s > S0 - .20) & (t.ang > 118 - 70 * np.clip((t.s - S0) * 2, -.5, .3)) & (t.lado > 0) & (t.ang < 165)); g = np.interp(t.s, [S0 - .05, S0, S1, S2], [0, 18, 50, 78]); t.cor(GR, t.ang < g); t.cor(GRE, (t.ang < g) & (t.s > c.perto((0, .69, -.005)))); return t.img
c.pele(pele, 14, 1.3)
tp = np.array([(-.090, .165, -.120, .058, .050), (.000, .205, -.200, .056, .046), (.095, .222, -.236, .044, .036), (.180, .212, -.236, .027, .022), (.262, .186, -.205, 0, 0)])      # ponta do rabo por cima da roda
sp.Corpo(m, ['tronco'], [], tp, np.tile(V(0, -1, 0), (len(tp), 1)), n=3).pele(cr, 12, 1.2)
# ---- golas em V nas costas
def gola(sa, comp, bico, abre, a0=78):
    A = a0 + (180 - a0) * np.array([0, .12, .24, .39, .54, .70, .85, .985, 1]); G = []
    for f in np.linspace(0, 1, 4):
        l = []
        for a in A:
            k = (a - a0) / (180 - a0); d = np.interp(k, [0, .24, .54, 1], [.004, comp * 1.10, comp * .50, comp * .95 + bico]); s = 1 if c.ponto(sa, 90)[0][0, 0] > 0 else -1; p = c.ponto(sa - d * f, a * s, .010 + abre * f)[0][0]; l.append((-.010 if k > .999 else abs(p[0]), p[1], p[2] + .006 * (k > .999)))
        G.append(l)
    al = almofada(G, .011, (.4, 0, -1)); couro(m, ['pescoco2'], al, np.ones(al.shape[:2] + (1,)), lambda t: (t.cor(CR), t.cor(CRE, t.u > .5), t.img)[-1], 1.4, (0, .6, .02))
for y, z, k in ((.560, .050, 1.05), (.655, .006, .95), (.745, -.020, .85)): gola(c.perto((0, y, z)), .070 * k, .060 * k, .011)
# ---- cabeca em cunha
SZ = np.array([(-.100, .815, .805, 0), (-.085, .842, .775, .058), (-.045, .868, .752, .078), (0, .880, .748, .088), (.050, .882, .762, .086), (.095, .876, .778, .082), (.120, .870, .786, .075), (.145, .861, .791, .060), (.170, .849, .792, .046), (.190, .837, .790, .039), (.210, .822, .789, .030), (.222, .806, .792, .017), (.226, .799, .799, 0)]); OV = []
def fatia(z, a, b, w):
    o = []; me = b + (a - b) * .42
    for g in np.linspace(0, np.pi, 17): co, si = np.cos(g), np.sin(g); o.append((w * si ** .72 if 0 < g < 3.14 else 0, me + ((a - me) if co > 0 else (me - b)) * np.sign(co) * abs(co) ** .9, z))
    return o
def cara(t):
    a, y, z = abs(t.x), t.y, t.z; q = lambda i: np.interp(z, SZ[:, 0], SZ[:, i]); t.cor(CR); t.cor(CRE, (y < q(2) + .30 * (q(1) - q(2))) & (z < .12)); t.cor(CRE, (a > .030) & (y > .845 + .12 * a) & (z < .062) & (z > .0)); t.cor(GR, (y < q(2) + .014) & (a < q(3) * .82) & (z < .205) & (z > -.03))
    if OV: d = np.stack([a, y, z], -1) - OV[0]; u, v = d @ OV[2] / OV[4], d @ OV[3] / OV[5]; t.cor(TINTA, (abs(d @ OV[1]) < .03) & poli(u, v, [(-1.5, -.35), (-.7, .85), (.1, 1.15), (.8, 1.30), (1.75, 1.15), (1.06, .0), (.84, .42), (.4, .85), (-.4, .75)]))
    t.cor(TINTA, (((a - .015) / .0048) ** 2 + ((y - .820) / .0042) ** 2 < 1) & (z > .19)); return t.img
molde(m, 'cabeca', [fatia(*q) for q in SZ], cara, 3.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
def lasca(o, a, b, w, olha, par=True): a, b = V(*a), V(*b); lamina(m, o, [(*a, w * .75), (*(a * .55 + b * .45 + V(.010 * par, .004, 0)), w), (*b, .0015)], .018, lambda t: (t.cor(CR), t.cor(CRE, t.c < .42), t.img)[-1], olha, w * .30, par, 1.5)
for a, b, w, o in (((.030, .876, .030), (.066, .872, -.120), .030, (.3, 1, 0)), ((.066, .852, .050), (.142, .812, -.080), .036, (.8, .6, .1)), ((.072, .800, .020), (.128, .752, -.080), .034, (1, .2, .1))): lasca('cabeca', a, b, w, o)
lasca('cabeca', (0, .882, .010), (0, .862, -.140), .034, (0, 1, -.2), False)
# ---- presas e queixo
for a, b, w in (((.030, .800, .196), (.032, .738, .204), .0105), ((.050, .800, .150), (.052, .762, .158), .0075)): m.tubo('cabeca', [(*a, w, w), (*(V(*a) * .5 + V(*b) * .5 + V(0, 0, .006)), w * .82, w * .82), (*b, 0, 0)], cr, 6, par=True, tampa=False)
gx = np.array([(0, .765, .000, .068, .026), (0, .728, .034, .066, .024), (0, .694, .066, .058, .019), (0, .666, .096, .045, .015), (0, .650, .120, .028, .013), (0, .650, .137, .012, .010), (0, .656, .143, 0, 0)])
sp.Corpo(m, ['queixo'], [], gx, np.cross(uni(np.gradient(gx[:, :3], axis=0)), V(1, 0, 0)), n=2).pele(lambda t: (t.cor(CR), t.cor(CRE, t.ang > 120), t.cor(GR, (t.ang < 66) & (t.r > .020)), t.img)[-1], 14, 1.8)
m.tubo('queixo', [(.020, .658, .118, .006, .006), (.021, .686, .126, 0, 0)], cr, 5, par=True, tampa=False)
# ---- velas armadas em cana
C = np.array([(.080, .520, .045), (.095, .632, -.020), (.146, .745, -.080), (.190, .866, -.143), (.205, .936, -.165), (.186, .988, -.162)]); C2 = suave(C, 4); R = [.0165] * len(C2); TC = uni(np.gradient(C2, axis=0))
m.tubo('asa', [(*p, r, r) for p, r in zip(C2, R)], bb, 7, par=True, tang=uni(np.gradient(C2, axis=0)), dens=1.2); [m.tubo('asa', [(*(C2[i] + TC[i] * d), k, k) for d, k in ((-.016, .014), (-.010, .0225), (0, .0255), (.010, .0225), (.016, .014))], bb, 9, par=True, tang=[TC[i]] * 5, dens=1.2, tampa=False) for i in (4, 9, 14)]; elip(m, 'asa', C[-1] + V(-.004, .004, 0), (.019, .016, .018), bb, n=8)
O = np.array([(.086, .522, .040), (.137, .602, -.030), (.228, .669, -.110), (.350, .708, -.200), (.490, .698, -.290), (.415, .830, -.270), (.292, .934, -.215), (.194, .984, -.165)]); lt = lambda n, k: np.stack([np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(k)), k[:, i]) for i in range(3)], 1)
Oa, Ob = suave(O[:5], 3), suave(O[4:], 3); O2 = np.vstack([Oa, Ob[1:]]); C3 = lt(len(O2), C2); larg = np.linalg.norm(O2 - C3, axis=1)
def vela(t):
    L = np.interp(t.r, np.linspace(0, 1, len(larg)), larg); t.cor(CR); r = t.r; t.cor(CRE, (r < .50) & (t.c > .16 + 1.5 * abs(r - .33))); t.cor(CRE, (r > .62) & (r < .80) & (t.c < .55 - 3 * abs(r - .71))); t.cor(TE, (1 - t.c) * L < .020); return t.img
chapa(m, 'asa', [[a + (b - a) * k - V(0, 0, .030) * np.sin(np.pi * k) * min(1, l * 4) for k in np.linspace(0, 1, 6)] for a, b, l in zip(C3, O2, larg)], .009, vela, (0, -.1, 1), True, 1.5)
# ---- corda e meia-lua
q_ = [(.298, .207, .020), (.276, .283, .016), (.240, .365, .012), (.234, .435, .010), (.268, .484, .010), (.330, .498, .010)]; m.osso('cauda1', 'tronco', q_[0]); m.osso('cauda2', 'cauda1', q_[3])
def corda(t): t.cor(TE); t.cor(TEE, (t.v * 8 + t.u * .9) % 1 < .26); return t.img
Q = suave([(*p, .0205) for p in q_], 3); Q[:, 3] = .0205 + .0022 * np.sin(np.arange(len(Q)) * 2.1); m.tubo('cauda1', [(*p, p[3]) for p in Q[:11]], corda, 8, livre=True, tampa=False, dens=2.2); m.tubo('cauda2', [(*p, p[3]) for p in Q[9:]], corda, 8, livre=True, tampa=False, dens=2.2)
for o, p, d in (('cauda1', V(*q_[0]), uni(V(*q_[1]) - V(*q_[0]))), ('cauda2', V(*q_[5]), V(1, 0, 0))):
    for e in (-.013, .013): sp.argola(m, o, p + d * e, d, .023, .0145, te, 10, 6)
L = np.array([((x - 795) * K, float(Y(y)), .010, .030 * min(1, r / 14), r * K) for x, y, r in [(905, 300, 5), (922, 305, 11), (934, 317, 15), (936, 334, 16), (926, 351, 11), (909, 367, 0)]])
sp.Corpo(m, ['cauda2'], [], L, np.cross(uni(np.gradient(L[:, :3], axis=0)), V(0, 0, 1)), n=2).pele(cr, 10, 1.4)
src = open(AQUI + '/147_najarcal_crianca.py', encoding='utf8').read(); exec(compile(src[src.index('P = lambda a, b, c, q=0'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.margem(m); GIRO, A, B = 31, .031, .0145; OC, NO = rv.pousa(m, cara, .058, .842, .012); OV[:] = [OC, NO, *eixos(NO, GIRO), A, B]
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '1596b8', 'feecd0', '100c14', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('najarcal_crianca', OC, NO, KO, iris=[[52, 190, 214], [18, 146, 180], [10, 92, 122]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 8)
CARAS = rv.caras(dict(abre=1.7, bravo=.95, pupila=.62, boca=0, sorriso=0), bravo=dict(bravo=1.4), assustado=dict(pupila=.4), dormindo=dict(arco=.3), desconfiado=dict(olharX=0))
for n_, c_ in CARAS.items(): c_['boca'] = {'feliz': -1.7, 'dormindo': -1.7, 'triste': -1.2, 'desconfiado': -1.2, 'piscadinha': -.8, 'bravo': .3, 'assustado': .4}.get(n_, 0)      # a bocarra da arte e o repouso; negativo fecha o queixo
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
