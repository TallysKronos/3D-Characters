"""062 Brumim, refeito do zero pela ficha: cabeca em gota de bico curto com mascara grafite, chifres em foice, crista e brincos, asa vazada numa pele so (braco, coluna e pano de baixo) que desce e vira a rabiola de fita; olho azul e nenhuma boca.
Medidas lidas na ficha com regua (1 ponto = .00262). Do 062 original so vem as animacoes; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from cenas import *
from vivo import *
K = .00262; CR, CRE, AZ, AZE, CE, CEE, GR, GRE, TINTA = map(c1, ('f8eee6', 'dfd2ca', '5277ab', '3c5a8a', 'd1d9e8', '9fb5d8', '444652', '30323c', '0c0e16'))
m = Mascote('Brumim', (1024, 1024), 9000, min_tri=300)
m.osso('cabeca', None, (0, .58, .06)); m.osso('asa', 'cabeca', (.120, .650, .03), True); m.osso('ponta', 'asa', (.250, .760, -.150), True)
# ---- cabeca em gota
TB = np.array([(.850, 0, .150, .150), (.835, .035, .205, .100), (.812, .070, .250, .060), (.778, .104, .274, .025), (.735, .138, .287, .008), (.690, .158, .300, .006), (.650, .166, .314, .015), (.605, .161, .321, .030), (.555, .143, .317, .052), (.505, .114, .303, .090), (.468, .084, .300, .140), (.440, .058, .302, .185), (.414, .038, .290, .212), (.388, .018, .264, .228), (.367, 0, .246, .246)])
def anel(y, w, f, b): return [(w * np.sin(g) ** .92 if 0 < g < 3.14 else 0, y, (f + b) / 2 + (f - b) / 2 * np.cos(g)) for g in np.linspace(0, np.pi, 17)]
def cara(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(CR); t.cor(CRE, z < .055); tr = np.interp(y, [.40, .43, .46, .50, .555, .59, .62, .645, .662], [.030, .036, .046, .049, .054, .069, .094, .128, .172]); tr = np.where((z < .12) | (y < .50) & (z < .222), np.interp(y, [.385, .43, .50, .58, .662], [0, .014, .046, .088, .128]), tr); O = (a > tr) & (y < .662); t.cor(GR, O); t.cor(GRE, O & (z < .10)); t.cor(CRE, ~O & (y < .412))
    t.cor(TINTA, (z > .22) & poli(a, y, [(.018, .432), (.027, .446), (.031, .432), (.022, .418)])); return t.img
molde(m, 'cabeca', [anel(*q) for q in TB], cara, 3.); m.pecas[-1]['solido'] = m.pecas[-1]['espelho'] = True
# ---- chifres, crista e brincos
def chifre(t): t.cor(CR); t.cor(AZ, t.n[..., 2] < -.30); t.cor(CEE, (t.n[..., 2] < -.05) & (t.n[..., 2] >= -.30)); return t.img
def corno(pts, n=9, par=True): q = suave(pts, 2); q[:, 3:] = np.maximum(q[:, 3:], 0); q[-1, 3:] = 0; m.tubo('cabeca', [tuple(x) for x in q], chifre, n, (0, 0, 1), par, 1.3, tampa=False, livre=False)
corno([(.110, .715, .205, .040, .056), (.156, .770, .218, .037, .054), (.200, .830, .206, .036, .046), (.212, .890, .176, .029, .034), (.184, .948, .136, .016, .020), (.108, .994, .090, 0, 0)])
corno([(0, .770, .190, .054, .060), (0, .825, .150, .044, .044), (0, .870, .115, .026, .027), (0, .916, .080, 0, 0)], 8, False)
corno([(.058, .775, .175, .030, .034), (.076, .815, .150, .018, .022), (.084, .846, .125, 0, 0)], 6)
corno([(.125, .672, .125, .030, .048), (.172, .698, .070, .027, .040), (.214, .738, .012, .017, .024), (.244, .796, -.038, 0, 0)], 8)
# ---- asa vazada: contornos do perfil, com a largura tirada da frente e das costas
e_ = lambda q: np.clip(q, 0, 1) ** 2 * (3 - 2 * np.clip(q, 0, 1))
def X(z, y):      # redoma: perto da cabeca manda a profundidade; atras, a altura (contorno da frente)
    k = e_((.10 - z) / .24); return np.interp(-z, [-.22, -.15, -.05, .03, .12], [.045, .060, .112, .152, .215]) * (1 - k) + np.interp(y, [.36, .47, .55, .63, .72, .80, .87, .93, .985], [.20, .262, .312, .335, .305, .262, .228, .180, .115]) * k
def vela(a, b, pinta, xs=None, col=5, dx=0., esp=.012, n=2, cai=(0, 0)):
    a, b = suave(a, n), suave(b, n); G = []
    for i, (p, q) in enumerate(zip(a, b)):
        l = []
        for k in np.linspace(0, 1, col): w = p + (q - p) * k; z, y = (996 - w[0]) * K, (512 - w[1]) * K; f = i / (len(a) - 1); x = X(z, y) * (1 if xs is None else np.interp(f, np.linspace(0, 1, len(xs)), xs)) - k * np.interp(f, np.linspace(0, 1, len(cai)), cai); l.append((x + dx, y, z))
        G.append(l)
    al = almofada(G, esp, (1, 0, .2)); x, y, z = al[..., 0], al[..., 1], al[..., 2]; po = e_((-.05 - z) / .14); ca = np.maximum(e_((z - .02) / .07), e_((.17 - x) / .13) * (y < .47)); po = po * (1 - ca); couro(m, ['cabeca', 'asa_E', 'ponta_E'], al, np.stack([ca, 1 - ca - po, po], -1), pinta, 1.3, (0, .6, 0))
def tinta(f):
    def p(t): t.c = np.minimum(t.u, 1 - t.u) * 2; t.r = t.v; t.fora = t.u < .5; f(t); return t.img
    return p
def braco(t): t.cor(CR); t.cor(CRE, ~t.fora); w = (t.r > .50) | (t.r > .30) & (t.c > 1.25 - 1.1 * t.r); t.cor(AZ, w); t.cor(AZE, w & ((t.c < .30) & (t.r > .62) | ~t.fora)); t.cor(CE, (t.r > .50) & (t.r < .66) & (t.c > .55 + 1.6 * abs(t.r - .58))); 
def coluna(t):
    t.cor(CR); t.cor(CE, (t.r < .09) | (t.r > .62 + .10 * t.c)); w = (t.c < .44 - 1.1 * t.r) & (t.r > .05); t.cor(AZ, w); t.cor(CEE, (t.r > .78) & (t.c < .36)); t.cor(CEE, ~t.fora & ~w)
def face(t): t.cor(CR); t.cor(AZ, t.c > .30 + .55 * t.r); t.cor(CEE, t.c > .72 + .2 * t.r); t.cor(AZE, ~t.fora & (t.c > .30 + .55 * t.r)); t.cor(CRE, ~t.fora & (t.c <= .30 + .55 * t.r))
def pano_(t): t.cor(CE); t.cor(AZ, t.c < .34 - .12 * t.r); t.cor(CEE, (t.c > .40 + .25 * t.r) & (t.c < .50 + .10 * t.r) | ~t.fora & (t.c >= .34 - .12 * t.r))
vela([(912, 232), (935, 201), (965, 176), (1000, 155), (1035, 142), (1065, 136), (1110, 139), (1158, 157), (1195, 187)], [(955, 238), (984, 224), (999, 198), (1014, 176), (1040, 158), (1080, 158), (1110, 172), (1152, 171), (1195, 188)], tinta(braco), dx=.004)
vela([(1078, 152), (1081, 180), (1062, 220), (1038, 252), (1043, 298), (1051, 332), (1047, 356), (1030, 372), (1004, 385), (972, 397)], [(1122, 166), (1086, 199), (1068, 235), (1062, 270), (1067, 298), (1078, 326), (1080, 352), (1056, 378), (1022, 391), (985, 402)], tinta(coluna), [1, 1, 1, 1, 1, .98, .90, .70, .40, .02])
vela([(962, 246), (988, 242), (1010, 250), (1036, 249), (1062, 272), (1076, 312)], [(966, 306), (984, 291), (1010, 285), (1034, 297), (1049, 320), (1053, 342)], tinta(face), dx=.009)
vela([(1066, 296), (1092, 327), (1128, 337), (1165, 325)], [(1046, 374), (1092, 377), (1135, 357), (1165, 326)], tinta(pano_), dx=.007, cai=(.075, .07, .035, 0))
# ---- rabiola de fita, continuacao do pano
def fit(t): t.cor(CE); h = t.y - .30 * t.x; t.cor(CEE, (h > .262) & (h < .300)); t.cor(AZ, (h > .110) & (h < .200)); return t.img
f = suave([(0, .318, .040, .020), (-.058, .312, .058, .032), (-.096, .272, .074, .034), (-.066, .230, .046, .034), (.004, .212, .004, .034), (.062, .180, -.050, .034), (.066, .140, -.096, .032), (.028, .106, -.092, .028), (-.004, .072, -.056, .022), (-.010, .036, -.036, .014), (0, .0, -.044, 0)], 2); rabiola(m, 'cauda', 'cabeca', [(*q[:3], max(0, q[3])) for q in f], fit, (0, 5, 10, 15), 8, .24, (.3, 0, 1))
src = open(AQUI + '/062_brumim.py', encoding='utf8').read(); exec(compile(src[src.index('def rasante(Z)'):src.index('if __name__')], 'anim', 'exec'), globals())
rv.margem(m); GIRO, A, B = 36, .049, .036; OC, NO = rv.pousa(m, cara, .092, .543, .022)
pinta, KO, OLHO = amendoa(m, 'cabeca', OC + NO * .001, NO, A, B, GIRO, '2f7ccc', '444652', '0c0e16', (-.022, .0015, .0028, .0042, .0050))
MED = rv.medidas('brumim', OC, NO, KO, iris=[[86, 168, 236], [44, 122, 204], [24, 78, 150]], longe=4.4); MED['olho'] = rente(m, OC, NO, A, B, GIRO, KO, 8)
CARAS = rv.caras(dict(abre=1.8, bravo=.35, pupila=.8, boca=0, sorriso=0), bravo=dict(bravo=1.), assustado=dict(pupila=.5), dormindo=dict(arco=.3), desconfiado=dict(olharX=0))
for c_ in CARAS.values(): c_['boca'] = 0      # sem boca
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
