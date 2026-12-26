"""169 Raiatar com rosto vivo: tigre-dentes-de-sabre lutador de cara curta, olho rubi severo, flor na testa, sabres compridos, mandibula e 10 caras. O corpo vem de 169_raiatar.py sem a cabeca antiga e com cores chapadas; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
from lowpoly import V, rampa, uni
from vivo import *
import sakura
from voo import *
from medidas import lamina
from vivo import *
for r, a, b in ((sakura.PELO, 'dfc6b8', 'fdf0e6'), (sakura.ROSA, 'dc5c6c', 'fb838c'), (sakura.RUBI, '86182e', 'b52e46'), (sakura.CARVAO, '3e343c', '5a4c54'), (sakura.OURO, 'cf901c', 'f8c83e')): dois(r, a, b)
base, m = corpo('169_raiatar', [("L, volta = felino(m, p, 1.14, (0, .768, .020), 1.25)", "from pele import regua; L, volta = regua(1.14, (0, 0, 0), (0, .768, .020))"), (' pinta_felino(t, volta, 1.14);', ''), ('orelhas(m, L, 1.14); ', ''), ('((.050, .006, .006), (.086, .012, -.014), (.124, .022, -.052), .020, (.5, .4, .7)), ((.052, -.024, .012), (.090, -.030, -.008), (.130, -.036, -.046), .021, (.6, 0, .8)), ((.044, -.054, .012), (.074, -.074, .002), (.104, -.100, -.026), .020, (.5, -.2, .8))', '((.054, .004, .002), (.092, .008, -.018), (.128, .026, -.056), .027, (.5, .4, .7)), ((.052, -.026, .010), (.088, -.038, -.008), (.126, -.046, -.046), .028, (.6, 0, .8)), ((.040, -.054, .010), (.068, -.084, .002), (.092, -.128, -.022), .026, (.5, -.2, .8)), ((.040, .040, -.036), (.072, .040, -.070), (.100, .044, -.118), .030, (.6, .5, .2)), ((.050, .000, -.046), (.082, -.012, -.082), (.106, -.030, -.130), .032, (.8, .2, 0))'), ('(0, .700, .0, .054, .054)]', '(0, .700, .0, .054, .054), (0, .735, .004, .050, .050)]')], tri=15000)
PL, PLE, ROSA, CARV, NARIZ, NARIZC, TINTA, BOCA, GOELA, LING, DENTE, DENTEE = map(c1, ('fdf0e6', 'dfc6b8', 'fb838c', '5a4c54', '3a2e34', '6c5a60', '24161c', 'a03040', '501422', 'f08890', 'fff8ec', 'e6d0b4'))
E, L_ = .740, .720; GIRO, KO, OV = 12, .165, []
K = rv.Cranio([rv.massa((0, .778, .018), (.080, .066, .074, .076, .080), 2.2), rv.massa((0, E, .062), (.043, .038, .046, .088, .12), 2.5), rv.massa((.036, .757, .050), (.034, .032, .036, .048, .07))], E, L_, .084, ceu=.014, solda=5)
def cabeca(t):
    a, y, z = abs(t.x), t.y, t.z; f = z > .03; t.cor(PL); t.cor(PLE, (z < -.03) | ((z < .088) & (y < .726)))
    x, v = t.x, y - .817; d, an = np.hypot(x, v), np.arctan2(x, v); g = abs(((an / (2 * np.pi) * 5 + .5) % 1) - .5) * 2; t.cor(ROSA, f & (d < .021 * (1.05 - .62 * g ** 2)) & (d > .0025))
    for q in ([(.078, .764), (.052, .779), (.022, .784), (.048, .768)], [(.066, .747), (.042, .761), (.014, .765), (.038, .750)]): t.cor(ROSA, (a > .040) & poli(z, y, q))
    if OV: d = (np.stack([a, y, z], -1) - OV[0]) / KO; u, v = d @ OV[2], d @ OV[3]; t.cor(TINTA, (abs(d @ OV[1]) < .5) & (poli(u, v, [(.085, .036), (.150, .052), (.245, .088), (.195, .036), (.140, -.008), (.118, -.012)]) | poli(u, v, [(-.112, -.040), (-.150, -.052), (-.215, -.100), (-.150, -.084), (-.112, -.074)])))
    t.cor(TINTA, (z > .125) & (a < .0013) & (y < .738)); d = K.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (z < .096)); return t.img
K.molda(m, molde, cabeca, [-.056, -.046, -.026, 0, .024, .044, .060, .074, .085, .095, .104, .112, .119, .126, .133], 3.4); m.pecas[-1]['P'][0] = (0, .780, -.060)
m.osso('queixo', 'cabeca', (0, .722, .052))
def queixo(t): t.cor(PL); t.cor(PLE, (t.y < .698) | (t.z < .082)); d = (t.u < .297) & (t.z < K.zl - .008); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < .094)); return t.img
K.mandibula(m, molde, queixo, [.062, .075, .087, .098, .108, .118], 1.8, fundo=.011)
m.tubo('queixo', [(0, .709, .080, .021, .004), (0, .711, .094, .022, .0055), (0, .711, .110, .016, .005), (0, .710, .120, 0, 0)], lambda t: t.cor(LING).img, 9, (0, 1, 0))
m.tubo('cabeca', [(0, .734, .144, .004, .004), (0, .742, .150, .011, .006), (0, .751, .149, .019, .008), (0, .757, .143, .016, .006), (0, .760, .136, 0, 0)], lambda t: (t.cor(NARIZ), t.cor(NARIZC, t.y > .754), t.img)[-1], 9, livre=True)
m.tubo('cabeca', [(.034, .732, .098, .011, .015), (.037, .712, .106, .0118, .0165), (.0365, .672, .110, .0088, .012), (.034, .636, .106, .0045, .006), (.032, .612, .101, 0, 0)], lambda t: (t.cor(DENTE), t.cor(DENTEE, t.n[..., 2] < -.35), t.img)[-1], 9, par=True, tampa=False)
m.tubo('queixo', [(.016, .714, .116, .0036, .0040), (.016, .728, .118, 0, 0)], lambda t: t.cor(DENTE).img, 6, par=True, tampa=False)
for a, b, c, w, p_ in (((0, .832, .052), (0, .860, .028), (0, .892, -.006), .020, False), ((.022, .832, .046), (.034, .858, .016), (.042, .884, -.022), .017, True)): lamina(m, 'cabeca', [(*a, w * .7), (*b, w), (*c, .001)], .010, lambda t: (t.cor(PL), t.cor(PLE, t.c < .2), t.img)[-1], (.2 * p_, .5, 1), .008, p_)      # topo em ponta
def orelha(t): t.cor(PL); t.cor(CARV, t.y > .866 - .5 * abs(abs(t.x) - .066)); f = t.n[..., 2] > .25; t.cor(ROSA, f & (abs(abs(t.x) - .058 - .27 * (t.y - .822)) < .019 * (1 - (t.y - .822) / .082))); return t.img
m.tubo('cabeca', [(.050, .802, .008, .038, .020), (.058, .838, .002, .034, .016), (.068, .876, -.010, .020, .010), (.077, .910, -.024, .008, .005), (.082, .928, -.032, 0, 0)], orelha, 10, (.30, 0, 1), True)
print('forros separados:', rv.separa_forro(m)); rv.margem(m); OV[:] = rv.pousa(m, cabeca, .041, .783, .013); OV[1] = uni(OV[1] * V(.65, .4, 1)); OV.extend(eixos(OV[1], GIRO))
MED = olho(rv.medidas('raiatar', OV[0], OV[1], KO, dict(y=L_ + .0015, z=K.ponta(), l=.046, fim=.092, k=.10, teto=.738, pintada=0), iris=[[244, 90, 100], [206, 28, 50], [108, 8, 28]], longe=4.6), OV[2], OV[3])
CARAS = rv.caras(dict(abre=.72, bravo=.60, olharY=-.7, pupila=.55, sorriso=-.2, boca=.22), animado=dict(abre=1., pupila=.9, olharY=-.3), bravo=dict(abre=.65, bravo=.9, olharY=-.9, pupila=.5, boca=.9), triste=dict(abre=.85, bravo=-.5), assustado=dict(abre=1.15, bravo=-.2, pupila=.45), desconfiado=dict(abre=.48, olharY=-.8), piscadinha=dict(abre=.8, bravo=.3, olharY=-.5), ferido=dict(olharY=-.8))
if __name__ == '__main__': sys.exit(grava(m, __file__, cabeca, MED, CARAS, tudo=True))
