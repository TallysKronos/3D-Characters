"""172 Raisoberano com rosto vivo: tigre-dentes-de-sabre adulto, cara curta e larga, focinho em bloco, olho pequeno e severo, sabres enormes, mandibula e 10 caras. O corpo e a juba vem de 172_raisoberano.py sem a cabeca antiga; o original nao muda."""
import os, sys, types
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
from lowpoly import V, rampa, uni
from voo import *
from feras import *
# a cabeca antiga sai antes de a pele do corpo ser costurada; a regua dela fica, para a juba e as orelhas
VELHO = "L, volta = felino(m, p, K, (0, .626, .300), 1.15, RUBI)"; src = open(AQUI + '/172_raisoberano.py', encoding='utf8').read(); assert src.count(VELHO) == 1
JUBA = "((.050, .012, .010), (.096, .030, -.010), (.142, .044, -.058), .026, (.5, .4, .7)), ((.054, -.022, .014), (.104, -.030, -.004), (.156, -.040, -.048), .029, (.6, .1, .8)), ((.046, -.056, .014), (.096, -.088, .004), (.146, -.134, -.030), .031, (.6, 0, .8))"; assert src.count(JUBA) == 1 == src.count('orelhas(m, L, K); ')
src = src.replace('orelhas(m, L, K); ', '').replace(JUBA, "((.054, .008, .000), (.092, .014, -.022), (.122, -.004, -.064), .024, (.5, .4, .7)), ((.054, -.022, .010), (.094, -.046, -.004), (.120, -.090, -.034), .028, (.6, .2, .8)), ((.046, -.050, .012), (.076, -.096, .006), (.092, -.152, -.018), .027, (.5, .1, .9))")      # juba caida, como na ficha
base = types.ModuleType('raisoberano_corpo'); base.__file__ = AQUI + '/172_raisoberano.py'; exec(compile(src.replace(VELHO, "from pele import regua; L, volta = regua(K, (0, 0, 0), (0, .626, .300))"), base.__file__, 'exec'), base.__dict__); m = base.m; m.max_tri = 13500
c1 = lambda h: rampa(h); PELO, PELOE, RUBI, NARIZ, NARIZC, TINTA, BOCA, GOELA, LING, DENTE, DENTEE = map(c1, ('fbf0e4', 'e2c8b6', 'e23c54', '4a3c40', '7c6a6c', '24161c', 'a03040', '501422', 'f08890', 'fff8ea', 'e2caa8'))
E, L = .596, .572; K = rv.Cranio([rv.massa((0, E, .295), (.114, .118, .036, .092, .11), 2.3), rv.massa((0, E, .345), (.062, .046, .066, .086, .14), 2.6), rv.massa((.036, .584, .360), (.040, .032, .030, .056, .08))], E, L, .366, ceu=.018, solda=5)
# olho da ficha: palpebra de cima reta, canto de fora alto e delineado em cunha. O eixo do olho gira (GIRO); OV recebe o plano depois que a pele existe
GIRO, KO, OV = np.radians(10), .205, []
def delineado(t):
    if not OV: return np.zeros(np.shape(t.x), bool)
    d = (np.stack([abs(t.x), t.y, t.z], -1) - OV[0]) / KO; u, v = d @ OV[2], d @ OV[3]
    return (abs(d @ OV[1]) < .5) & (poli(u, v, [(.085, .036), (.150, .052), (.255, .090), (.195, .036), (.140, -.008), (.118, -.012)]) | poli(u, v, [(-.112, -.040), (-.150, -.052), (-.225, -.104), (-.150, -.084), (-.112, -.074)]))
def cabeca(t):
    a, y, z = abs(t.x), t.y, t.z; f = z > .30; t.cor(PELO); t.cor(PELOE, (y < .560) | (z < .24) | ((z < .350) & (y < .586)))
    fr = lambda P, g: f & poli(a, y, P)
    t.cor(RUBI, fr([(.010, .664), (.018, .682), (.040, .698), (.062, .700), (.044, .686), (.026, .668)], 0)); t.cor(RUBI, (z > .24) & (a > .055) & poli(z, y, [(.345, .648), (.310, .660), (.268, .654), (.305, .640)])); t.cor(RUBI, (z > .23) & (a > .055) & poli(z, y, [(.352, .618), (.312, .628), (.262, .616), (.310, .604)]))
    t.cor(TINTA, delineado(t)); t.cor(TINTA, (z > .405) & (a < .0016) & (y < .592)); d = K.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (z < .380)); return t.img
K.molda(m, molde, cabeca, [.188, .200, .225, .255, .285, .310, .330, .344, .356, .366, .374, .381, .386, .392, .400], 3.4); m.pecas[-1]['P'][0] = (0, .640, .186)
m.osso('queixo', 'cabeca', (0, .572, .325))
def queixo(t): t.cor(PELO); t.cor(PELOE, (t.y < .546) | (t.z < .365)); d = (t.u < .297) & (t.z < K.zl - .010); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < .378)); return t.img
K.mandibula(m, molde, queixo, [.340, .355, .368, .382, .395, .406], 1.6, fundo=.014)
m.tubo('queixo', [(0, .558, .360, .028, .005), (0, .561, .376, .030, .007), (0, .561, .396, .023, .006), (0, .559, .408, 0, 0)], lambda t: t.cor(LING).img, 9, (0, 1, 0))
m.tubo('cabeca', [(0, .588, .420, .005, .005), (0, .598, .427, .014, .008), (0, .610, .426, .025, .010), (0, .617, .419, .021, .008), (0, .621, .410, 0, 0)], lambda t: (t.cor(NARIZ), t.cor(NARIZC, t.y > .614), t.img)[-1], 9, livre=True)
m.tubo('cabeca', [(.052, .586, .376, .016, .022), (.055, .560, .386, .0175, .0245), (.054, .515, .394, .0135, .018), (.051, .475, .391, .0065, .009), (.049, .452, .386, 0, 0)], lambda t: (t.cor(DENTE), t.cor(DENTEE, t.n[..., 2] < -.35), t.img)[-1], 9, par=True, tampa=False)
def orelha(t): t.cor(PELO); f = t.n[..., 2] > .25; d = abs((t.x * np.sign(t.x) - .078) - .45 * (t.y - .690)); t.cor(RUBI, f & (d < .020 * (1 - (t.y - .690) / .056))); t.cor(NARIZ, t.y > .734); return t.img
m.tubo('cabeca', [(.070, .672, .285, .036, .018), (.080, .700, .280, .031, .015), (.091, .728, .272, .020, .010), (.099, .748, .264, .008, .005), (.102, .757, .260, 0, 0)], orelha, 10, (.35, 0, 1), True)
lamina(m, 'cabeca', [(0, .690, .345, .010), (0, .716, .328, .021), (0, .756, .290, .001)], .012, lambda t: t.cor(PELO).img, (0, .5, 1), .008, False)      # petala da testa
print('forros separados:', rv.separa_forro(m)); OL, NO = rv.pousa(m, cabeca, .048, .637, .017); NO = uni(NO * V(.55, .35, 1))
MED = rv.medidas('raisoberano', OL, NO, KO, dict(y=L + .002, z=K.ponta(), l=.055, fim=.374, k=.10, teto=.592, pintada=0), iris=[[240, 84, 96], [200, 28, 52], [104, 8, 28]], longe=4.6)
_, _, LA, AL = map(np.array, MED['olho']); LA, AL = LA * np.cos(GIRO) + AL * np.sin(GIRO), AL * np.cos(GIRO) - LA * np.sin(GIRO); MED['olho'][2:] = [[round(float(x), 5) for x in v] for v in (LA, AL)]; OV[:] = [OL, NO, LA, AL]
CARAS = rv.caras(dict(abre=.66, bravo=.60, olharY=-.9, pupila=.62, sorriso=-.25), animado=dict(abre=.95, pupila=.95, olharY=-.3), bravo=dict(abre=.62, bravo=.9, olharY=-.9, pupila=.65), triste=dict(abre=.80, bravo=-.5), assustado=dict(abre=1.1, bravo=-.2, pupila=.5), desconfiado=dict(abre=.45, olharY=-.8), piscadinha=dict(abre=.75, bravo=.3, olharY=-.6), ferido=dict(olharY=-.8))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cabeca, MED, CARAS) else 1)
