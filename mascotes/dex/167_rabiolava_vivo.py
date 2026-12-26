"""167 Rabiolava com rosto vivo: serpente de pipa de cabeca em cunha, mascara escura, olho todo laranja de fenda, focinho curto que abre e 10 caras; rabiolas em curva lisa. O corpo vem de 167_rabiolava.py com cores chapadas; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
from lowpoly import V, rampa, uni
from vivo import *
from voo import *
from medidas import tufo
from vivo import *
def crista(m):
    f = lambda c, s: (lambda t: (t.cor(c1(c)), t.cor(c1(s), t.c < .5), t.img)[-1]); C, U, R = ('d41c50', 'a0123c'), ('4e2c82', '361c5e'), ('fdebc8', 'e8c494')
    for a, b, c, w, k, par_ in (((0, .898, .050), (0, .940, .012), (0, 1.010, -.046), .030, C, False), ((.020, .902, .030), (.036, .940, -.012), (.054, .990, -.066), .026, U, True), ((.038, .892, .012), (.062, .920, -.026), (.092, .956, -.084), .026, C, True), ((.050, .872, .004), (.076, .886, -.034), (.112, .902, -.094), .024, U, True), ((.048, .850, .016), (.078, .856, -.012), (.118, .872, -.056), .024, R, True), ((0, .900, -.024), (0, .914, -.066), (0, .926, -.120), .028, C, False)): tufo(m, 'cabeca', a, b, c, w, f(*k), (.4 * par_, .6, .6), .010, .010, par_)
def rabiolas(m):
    """Duas fitas largas em S, inteiras: abrem, fecham, abrem de novo e acabam em ponta."""
    P = suave([(.016, .575, .010, .014), (.066, .512, .010, .027), (.138, .432, .018, .036), (.168, .345, .030, .041), (.128, .262, .026, .041), (.078, .190, .004, .039), (.076, .118, -.022, .036), (.126, .062, -.038, .030), (.172, .018, -.044, .019), (.176, -.034, -.044, .0008)])
    for i, (a, pai) in enumerate(((0, 'tronco'), (9, 'fita1'), (18, 'fita2'))): m.osso(f'fita{i + 1}', pai, tuple(P[a, :3]), True)
    def lado(U, LA, SO):
        def f(t): u = t.u; b = .50 + .46 * np.sin(2 * np.pi * (1.25 * t.v - .10)); t.cor(c1(LA)); t.cor(c1(SO), (u > b + .20) & (u < b + .46)); t.cor(c1(U), u < b); t.cor(c1(SO), u < b - .62); return t.img
        return f
    x = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P[:, :3], axis=0), axis=1))]; x /= x[-1]; fita(m, ['fita1_E', 'fita2_E', 'fita3_E'], [x[9], x[18]], P, (0, 14, -10, -24, 0, 22, 10, 0), lado('4e2c82', 'fe8c1a', 'ffc83a'), lado('361c5e', 'e8660e', 'f6a41e'))
T0 = "    c = t.eh('cabeca'"; src = open(DEX + '/167_rabiolava.py', encoding='utf8').read(); i, j = src.index(T0), src.index('p.faz(couro'); k, l = src.index('P = np.array([(.014'), src.index('Ff = lambda x')
base, m = corpo('167_rabiolava', [(src[i:j], '    return t.img\n'), ("'b8906c', 'e8ca9c', 'fcecc8', 'fffbf0'", "'e8c494', 'e8c494', 'fdebc8', 'fdebc8'"), ("'20103c', '361a5c', '4e2a80', '7448a8'", "'361c5e', '361c5e', '4e2c82', '4e2c82'"), ("'6c0828', 'a01038', 'd01c4c', 'f05074'", "'a0123c', 'a0123c', 'd41c50', 'd41c50'"), ("'a83c08', 'e86410', 'fc8c1c', 'ffb848'", "'e8660e', 'e8660e', 'fe8c1a', 'fe8c1a'"), ("'c87808', 'f4a818', 'fcc434', 'ffe884'", "'f6a41e', 'f6a41e', 'ffc83a', 'ffc83a'"), ("'7c4c20', 'b47c3c', 'dcac64', 'f8dca0'", "'b47c3c', 'b47c3c', 'e4b674', 'e4b674'"),
    (src[k:l], 'RABIOLAS(m)\n'), ("# asas: membrana", "CRISTA(m)\n# asas: membrana")], ("p.gomo('cabeca', [(0, .858", "for a, b, c, w, k, par_ in"), tri=15000, RABIOLAS=rabiolas, CRISTA=crista)
CR, CRE, UV, CM, TINTA, BOCA, GOELA, LING = map(c1, ('fdebc8', 'e8c494', '4e2c82', 'd41c50', '1a0c1c', 'a02a3c', '501020', 'f08078')); E, L = .840, .827; OV = []
K = rv.Cranio([rv.massa((0, .866, .006), (.060, .046, .050, .066, .060), 2.2), rv.massa((.030, .846, .030), (.037, .028, .030, .048, .05)), rv.massa((0, E, .050), (.042, .031, .034, .058, .07), 2.5)], E, L, .070, ceu=.011, solda=5)
def cabeca(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(CR); t.cor(CRE, (y < .820) & (z < .085)); topo = y > np.interp(z, [-.06, .0, .05, .10, .122], [.866, .853, .849, .852, .850]); c = .007 + .24 * np.clip(.106 - z, 0, .1)
    t.cor(UV, topo); t.cor(CM, topo & (z < .034) & (a > .040) & (y < .884)); t.cor(CR, topo & (a < c)); t.cor(CM, topo & (a < c * .52))
    if OV: d = np.stack([a, y, z], -1) - OV[0]; u, v = d @ OV[2], d @ OV[3]; t.cor(TINTA, (abs(d @ OV[1]) < .03) & poli(u, v, [(-.044, -.012), (-.020, .012), (.004, .021), (.030, .016), (.052, .012), (.032, -.006), (.010, -.017), (-.016, -.017)]))
    d = K.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (z < .078)); return t.img
K.molda(m, molde, cabeca, [-.049, -.038, -.020, 0, .020, .036, .050, .062, .073, .080, .086, .092, .097], 4.); m.pecas[-1]['P'][0] = (0, .866, -.054)
m.osso('queixo', 'cabeca', (0, .829, .040))
def queixo(t): t.cor(CR); t.cor(CRE, (t.y < .814) | (t.z < .070)); d = (t.u < .297) & (t.z < K.zl - .007); t.cor(TINTA, ~d & (t.y > L - .0020 - .25 * np.clip(.080 - t.z, 0, .02)) & (t.z > .067)); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < .078)); return t.img
K.mandibula(m, molde, queixo, [.050, .060, .069, .077, .084, .090], 2., fundo=.008)
m.tubo('queixo', [(0, .8195, .066, .017, .003), (0, .8210, .074, .018, .004), (0, .8210, .082, .013, .0035), (0, .8200, .089, 0, 0)], lambda t: t.cor(LING).img, 8, (0, 1, 0))
print('forros separados:', rv.separa_forro(m)); rv.margem(m); OC, NO = rv.pousa(m, cabeca, .040, .859, .009); NO = uni(NO * V(1, .5, 1)); OV[:] = [OC, NO, *eixos(NO, 20)]
pinta, KO, OLHO = amendoa(m, 'cabeca', OC, NO, .0230, .0122, 20, 'fb9414', '46306a')
MED = rv.medidas('rabiolava', OC, NO, KO, iris=[[255, 206, 64], [252, 148, 20], [206, 84, 10]], longe=4.4); MED['olho'] = OLHO
CARAS = rv.caras(dict(abre=1.15, bravo=.55, pupila=.55, sorriso=-.5), animado=dict(abre=1.8, pupila=.75), bravo=dict(abre=1.3, bravo=.9, boca=.7, pupila=.5), assustado=dict(abre=2.4, pupila=.4), dormindo=dict(arco=.35), desconfiado=dict(olharX=0))
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, CARAS, folga=2))
