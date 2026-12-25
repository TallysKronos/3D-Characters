"""153 Ossavento com rosto vivo: cara de morcego: focinho curto e alto, osso em V nascendo do nariz (folha nasal), olhar bravo, presas, mandibula e 10 caras. O corpo vem de 153_ossavento.py sem a cabeca antiga; o original nao muda."""
import os, sys, types
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
from lowpoly import V, rampa, uni
from voo import *
from medidas import lamina
# a cabeca sai antes de a pele do corpo ser costurada
A0 = 'rosto, L = cabeca(m, p, .82, (0, .612, .195), True)'; src = open(AQUI + '/153_ossavento.py', encoding='utf8').read(); assert src.count(A0) == 1
base = types.ModuleType('ossavento_corpo'); base.__file__ = AQUI + '/153_ossavento.py'; exec(compile(src.replace(A0, 'rosto = lambda t: t'), base.__file__, 'exec'), base.__dict__); m = base.m; m.max_tri = 9000
c1 = lambda h: rampa(h); RX, RXE, RXC, CR, CRE, OSSO, OSSOE, TINTA, DENTE = map(c1, ('5a2d47', '3a1c30', '74405e', 'fae2ce', 'dcb89e', 'f8e6d4', 'd8b8a0', '1c0c16', 'fff6ea')); BOCA, GOELA, LING, LING2 = map(c1, ('9a2438', '4c0e1e', 'f07c88', 'c04c60'))
# medidas da ficha, em larguras de olho (.055): nariz 1,1 a frente do olho e 1 abaixo; queixo 1,6 abaixo; canto da boca embaixo do olho
E, L = .576, .558; K = rv.Cranio([rv.massa((0, .634, .190), (.084, .070, .070, .086, .085)), rv.massa((.046, .610, .216), (.044, .042, .036, .060, .07)), rv.massa((0, E, .228), (.076, .074, .046, .099, .09), 2.1)], E, L, .244, ceu=.020, solda=5)
# olho da ficha: fenda estreita que sobe para fora. O eixo do olho gira (GIRO) e a altura encolhe (FINO); OV recebe o plano depois que a pele existe
GIRO, FINO, KO, OV = np.radians(14), 1.30, .230, []
def plano(t): d = (np.stack([abs(t.x), t.y, t.z], -1) - OV[0]) / KO; return d @ OV[2], d @ OV[3], d @ OV[1]
def moldura(t):
    """Mancha escura em ponta em volta do olho. A palpebra fica na cor do pelo, senao o olho fechado some."""
    if not OV: return np.zeros(t.x.shape, bool)
    u, v, n = plano(t); s = np.clip((u + .130) / .270, 0, 1); k = 4 * s * (1 - s); c = -.056 + .066 * s
    return (abs(n) < .30) & poli(u, v, [(-.25, -.125), (-.15, .010), (-.06, .105), (.06, .128), (.16, .100), (.34, .150), (.22, .005), (.13, -.065), (.0, -.120), (-.12, -.112)]) & ~((u > -.13) & (u < .14) & (v < c + .096 * k) & (v > c - .066 * k))
def cabeca(t):
    a, y, z = abs(t.x), t.y, t.z; f = z > .20; t.cor(RX); t.cor(RXE, (y < .590) & (z < .235));
    t.cor(CR, f & poli(a, y, [(-.01, .656), (.008, .650), (.022, .618), (.046, .603), (.054, .53), (-.01, .53)])); t.cor(CR, (a > .035) & poli(z, y, [(.40, .603), (.240, .602), (.188, .610), (.222, .586), (.204, .568), (.226, .53), (.40, .53)])); t.cor(CRE, f & (y < .546) & (z < .27))
    t.cor(RXE, moldura(t))
    if OV: u, v, n = plano(t); t.cor(CR, (abs(n) < .45) & poli(u, v, [(-.235, .000), (-.165, .105), (-.140, .098), (-.03, .185), (.33, .345), (.06, .165), (-.08, .115)]))   # risca clara: nasce no canto de dentro e afina para fora
    d = K.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (z < .265)); return t.img
K.molda(m, molde, cabeca, [.108, .122, .145, .170, .195, .215, .230, .243, .256, .268, .280, .292, .303, .312], 2.6); m.pecas[-1]['P'][0] = (0, .634, .104)
m.osso('queixo', 'cabeca', (0, .556, .222))
def queixo(t): t.cor(CR); t.cor(CRE, (t.y < .543) | (t.z < .245)); d = (t.u < .297) & (t.z < K.zl - .012); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < .265)); return t.img
K.mandibula(m, molde, queixo, [.224, .244, .260, .276, .292, .306], 1.6, fundo=.014)
m.tubo('queixo', [(0, .5490, .236, .028, .004), (0, .5515, .256, .032, .0055), (0, .5515, .274, .025, .005), (0, .5500, .288, 0, 0)], lambda t: (t.cor(LING), t.cor(LING2, (abs(t.x) < .0025) & (t.n[..., 1] > .4)), t.img)[-1], 9, (0, 1, 0))
m.tubo('cabeca', [(0, .600, .310, .008, .006), (0, .597, .322, .017, .009), (0, .588, .331, .010, .007), (0, .579, .330, 0, 0)], lambda t: t.cor(TINTA).img, 9, livre=True)
de = lambda t: t.cor(DENTE).img
for x, z, h, r in ((.034, .306, .054, .0098),): m.tubo('cabeca', [(x, L + .006, z, r, r), (x + .001, L - h * .5, z + .004, r * .8, r * .8), (x, L - h, z, 0, 0)], de, 7, par=True, tampa=False)
m.tubo('queixo', [(.024, L - .006, .288, .0042, .0042), (.024, L + .010, .290, 0, 0)], de, 6, par=True, tampa=False)
# crista de osso em V saindo do focinho e tufos do rosto
ml = lambda p: V(0, .612, .195) + (V(*p) - V(0, .53, .20)) * .82
def folha(a, b, w, c, e, n, d=.010): a, b = V(*a), V(*b); lamina(m, 'cabeca', [(*a, w * .55), (*(a * .55 + b * .45 + V(.006, .008, .010)), w), (*b, .0012)], d, lambda t: t.cor(c).img, n, e, True)
PO = [(.007, .598, .320, .007), (.014, .628, .328, .013), (.030, .667, .322, .021), (.062, .712, .298, .018), (.098, .756, .262, .0012)]   # sai do nariz, avanca, abre em V por cima do olho e termina em ponta
def osso(t): t.cor(OSSO); t.cor(OSSOE, t.c < .16); return t.img
lamina(m, 'cabeca', PO, .026, osso, (.42, .10, 1), .006, True)
for a, b, w in (((.088, .545, .205), (.186, .566, .110), .030), ((.086, .505, .210), (.176, .488, .120), .028), ((.070, .470, .220), (.128, .420, .145), .025), ((.078, .590, .200), (.142, .652, .120), .025), ((.030, .612, .180), (.040, .690, .080), .026)): folha(ml(a), ml(b), w, RX, .009, (.5, .2, 1), .012)
print('forros separados:', rv.separa_forro(m)); OL, NO = rv.pousa(m, cabeca, .052, .628, .017); NO = uni(NO + V(.0, 0, 0))
MED = rv.medidas('ossavento', OL, NO, KO, dict(y=L + .0006, z=K.ponta(), l=.080, fim=.254, k=.13, teto=.582, pintada=0), iris=[[255, 120, 120], [236, 44, 70], [124, 12, 34]], longe=4.4)
_, _, LA, AL = map(np.array, MED['olho']); LA, AL = LA * np.cos(GIRO) + AL * np.sin(GIRO), (AL * np.cos(GIRO) - LA * np.sin(GIRO)) * FINO; MED['olho'][2:] = [[round(float(x), 5) for x in v] for v in (LA, AL)]; OV[:] = [OL, NO, LA, AL]
# a pele em volta do olho achata nesse plano: sem isso a borda ondula de frente e o olho some de lado
Q = m.pecas[rv.peca(m, cabeca)]['P']
for e in (1, -1):
    d = (Q * V(e, 1, 1) - OL) / KO; h = d @ NO; w = np.clip((1.6 - np.hypot(d @ LA / .150, d @ AL / .120)) / .6, 0, 1) * (Q[..., 0] * e > 0) * np.clip((.24 - abs(h)) / .12, 0, 1); Q -= (NO * V(e, 1, 1)) * (h * w * KO)[..., None]
CARAS = rv.caras(dict(abre=1.0, bravo=.85, sorriso=.25, pupila=.68))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cabeca, MED, CARAS) else 1)
