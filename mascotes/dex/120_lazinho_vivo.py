"""120 Lazinho com rosto vivo: rosto de filhote de lobo dentro do capuz, mandibula e 10 caras; capuz refeito em curva. O corpo vem de 120_lazinho.py sem o rosto antigo; o original nao muda."""
import os, sys, types
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
from lowpoly import V, rampa, uni
from cordeiro import *
from corpos import *
from cenas import *
# o rosto sai antes de a pele do corpo ser costurada
FORA = ("p.gomo('rosto'", "m.tubo('cabeca'", "chapa(m, 'cabeca'", "m.tubo('orelha'"); src = open(AQUI + '/120_lazinho.py', encoding='utf8').read().split('\n'); assert sum(l.startswith(FORA) for l in src) == 4
base = types.ModuleType('lazinho_corpo'); base.__file__ = AQUI + '/120_lazinho.py'; exec(compile('\n'.join(l for l in src if not l.startswith(FORA)), base.__file__, 'exec'), base.__dict__); m = base.m; m.max_tri = 9000
c1 = lambda h: rampa(h); PE, PEE, PEC, BR, BRE, VE, VEE, PANO, PANOE, PANOC = map(c1, ('4c4450', '342e3a', '625866', 'fdeed4', 'e8cba4', 'ec2430', 'b01420', 'fbe8cc', 'e6c8a0', 'fff4e0')); NARIZ, BOCA, GOELA, LING, LING2 = map(c1, ('14101a', '9a2c40', '54142a', 'f08890', 'c85a68'))
E, L = .392, .348; K = rv.Cranio([rv.massa((0, .465, .400), (.275, .225, .225, .272, .21)), rv.massa((.100, .378, .520), (.120, .088, .088, .118, .20)), rv.massa((0, E, .610), (.108, .080, .088, .155, .20), 2.2)], E, L, .640, ceu=.030)
def cabeca(t):
    a, y, z = abs(t.x), t.y, t.z; f = z > .34; t.cor(PE); t.cor(PEE, (y < .36) | (z < .42)); t.cor(PEC, (z > .60) & (y > .455) & (a < .030))
    t.cor(BR, f & poli(a, y, [(-.01, .425), (.034, .440), (.075, .418), (.110, .385), (.185, .365), (.165, .305), (.110, .20), (-.01, .20)])); t.cor(BRE, f & (z < .60) & (y < .322) & poli(a, y, [(-.01, .36), (.170, .36), (.110, .20), (-.01, .20)]))
    t.cor(VE, f & poli(a, y, [(.135, .392), (.195, .425), (.262, .470), (.248, .428), (.300, .425), (.250, .385), (.275, .335), (.215, .350), (.205, .305), (.170, .362)]))
    t.cor(BR, f & poli(a, y, [(.058, .540), (.100, .566), (.106, .552), (.068, .528)])); t.cor(NARIZ, (z > .712) & ((a / .034) ** 2 + ((y - .430) / .024) ** 2 < 1)); d = K.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (z < .66)); return t.img
K.molda(m, molde, cabeca, [.225, .290, .360, .430, .485, .530, .570, .605, .630, .642, .656, .670, .690, .712], 2.4)
m.osso('queixo', 'cabeca', (0, .345, .600))
def queixo(t): t.cor(BR); t.cor(BRE, (t.y < .318) | (t.z < .60)); d = (t.u < .297) & (t.z < K.zl - .012); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < .66)); return t.img
K.mandibula(m, molde, queixo, [.605, .642, .660, .680, .700, .718], 1.5)
m.tubo('queixo', [(0, .328, .640, .052, .009), (0, .332, .655, .056, .012), (0, .333, .685, .048, .012), (0, .331, .706, .026, .008), (0, .329, .716, 0, 0)], lambda t: (t.cor(LING), t.cor(LING2, (abs(t.x) < .004) & (t.n[..., 1] > .4)), t.img)[-1], 10, (0, 1, 0))
m.tubo('cabeca', [(0, .420, .725, .022, .014), (0, .424, .750, .040, .026), (0, .418, .768, .030, .018), (0, .410, .768, 0, 0)], lambda t: t.cor(NARIZ).img, 10, livre=True)
m.tubo('cabeca', [(0, .300, .200, .260, .170), (0, .300, .400, .250, .135), (0, .285, .470, .200, .085), (0, .280, .500, 0, 0)], lambda t: t.cor(PEE).img, 12, (0, 1, 0), tampa=False)       # peito de pelo escuro embaixo do queixo
# capuz: a mesma forma, com a curva arredondada; a boca do capuz mantem o bico da testa
suave = lambda P, n: np.stack([refina.pchip(np.arange(len(P)) * 1., np.asarray(P, float).reshape(len(P), -1), np.linspace(0, len(P) - 1, n))[:, i] for i in range(np.asarray(P).reshape(len(P), -1).shape[1])], 1)
R = np.array([suave(l, 13) for l in (base.BO, base.M1, base.M2, base.M3)]); R = suave(R.reshape(4, -1), 8).reshape(8, 13, 3)
def capuz(t): t.cor(PANO); t.cor(PANOE, t.y < .300 + .10 * (.5 - t.z) + .25 * np.clip(abs(t.x) - .30, 0, 1)); d = abs(t.x) / .084 + abs(t.y - .690) / .099; t.cor(VE, (t.z > .4) & (d < 1) & (d > .42)); t.cor(PANOE, t.u > .5); return t.img
chapa(m, 'cabeca', list(R), .024, capuz, (.3, .4, 1), True, 1.5)
def ore(t): t.cor(PE); t.cor(PEE, t.n[..., 2] < -.2); f = (t.n[..., 2] > .30) & (t.y > .735); w = .070 * (1 - (t.y - .735) / .235); t.cor(VE, f & (abs(t.x - .176) < w)); t.cor(VEE, f & (t.x - .176 > .2 * w) & (abs(t.x - .176) < w)); return t.img
m.tubo('orelha', [(.170, .690, .400, .130, .070), (.177, .760, .408, .122, .062), (.184, .840, .415, .094, .048), (.192, .930, .420, .054, .030), (.198, 1.000, .420, .022, .014), (.200, 1.030, .420, 0, 0)], ore, 12, (.15, 0, 1), True, 1.5)
print('forros separados:', rv.separa_forro(m))
OL, NO = rv.pousa(m, cabeca, .128, .478, .038)
MED = rv.medidas('lazinho', OL, NO, .52, dict(y=L + .005, z=K.ponta(), l=.075, fim=.655, k=.36, teto=.40, pintada=0), iris=[[255, 208, 60], [246, 168, 20], [150, 80, 8]], longe=4.4)
CARAS = rv.caras(dict(abre=1.9, bravo=.6, sorriso=.45))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cabeca, MED, CARAS) else 1)
