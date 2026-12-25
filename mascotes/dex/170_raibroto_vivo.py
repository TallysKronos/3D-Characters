"""170 Raibroto com rosto vivo: cara redonda de filhote de tigre-dentes-de-sabre, olho felino de cilio comprido, boquinha em "o" e 10 caras. O corpo vem de 170_raibroto.py sem a cabeca antiga; o original nao muda."""
import os, sys, types
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
from lowpoly import V, rampa, uni
from voo import *
from feras import *
# a cabeca e as presas antigas saem antes de a pele do corpo ser costurada
FORA = ("p.gomo('cabeca'", "m.tubo('cabeca'"); src = open(AQUI + '/170_raibroto.py', encoding='utf8').read().split('\n'); assert sum(l.startswith(FORA) for l in src) == 2
base = types.ModuleType('raibroto_corpo'); base.__file__ = AQUI + '/170_raibroto.py'; corpo = '\n'.join(l for l in src if not l.startswith(FORA)); G0 = 'guizo(m, \'cabeca\', (0, .122, .356), .078)'; assert G0 in corpo; corpo = corpo.replace(G0, 'guizo(m, \'cabeca\', (0, .088, .362), .070)')      # o guizo desce para nao tapar a boca
exec(compile(corpo, base.__file__, 'exec'), base.__dict__); m = base.m; m.max_tri = 9000
c1 = lambda h: rampa(h); PELO, PELOE, ROSA, TINTA, BOCA, GOELA, LING, DENTE, DENTEE = map(c1, ('fdefe2', 'ecd2c0', 'f98f94', '2a1a20', 'a83444', '5c1626', 'f58c92', 'fff8ec', 'e4cdb4'))
E, L = .262, .227; K = rv.Cranio([rv.massa((0, E, .245), (.182, .276, .084, .145, .17), 2.5), rv.massa((.070, .262, .270), (.084, .070, .068, .092, .11)), rv.massa((0, E, .300), (.072, .058, .082, .129, .17), 2.0)], E, L, .392, ceu=.020, solda=3.2)
def cabeca(t):
    a, y, z = abs(t.x), t.y, t.z; f = z > .22; t.cor(PELO); t.cor(PELOE, (y < .205 + .25 * np.clip(.37 - z, 0, 1)) | (z < .17))
    t.cor(ROSA, f & ((a / .042) ** 1.35 + (abs(y - .450) / .074) ** 1.35 < 1)); u, v = a - .142, y - .264 - .12 * (a - .142); t.cor(ROSA, f & ((abs(u) / .034) ** 1.6 + (abs(v) / .017) ** 1.6 < 1))
    t.cor(TINTA, f & (abs(y - .398 - .30 * (a - .108)) < .0030 * np.clip((.030 - abs(a - .108)) / .020, 0, 1)))
    d = K.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (z < .398)); return t.img
K.molda(m, molde, cabeca, [.078, .100, .135, .175, .215, .255, .285, .310, .332, .350, .364, .374, .381, .386, .391, .397, .405], 2.4); m.pecas[-1]['P'][0] = (0, .330, .076)
m.osso('queixo', 'cabeca', (0, .227, .300))
def queixo(t): t.cor(PELO); t.cor(PELOE, t.y < .200); d = (t.u < .297) & (t.z < K.zl - .008); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < .396)); return t.img
K.mandibula(m, molde, queixo, [.372, .384, .392, .399, .406], 1.6, fundo=.012)
m.tubo('queixo', [(0, .216, .388, .020, .004), (0, .218, .397, .021, .006), (0, .217, .406, .013, .005), (0, .216, .411, 0, 0)], lambda t: t.cor(LING).img, 9, (0, 1, 0))
m.tubo('cabeca', [(0, .262, .424, .004, .004), (0, .270, .428, .012, .006), (0, .277, .426, .014, .006), (0, .281, .420, 0, 0)], lambda t: t.cor(TINTA).img, 8, livre=True)
m.tubo('cabeca', [(.058, .238, .372, .0140, .0140), (.059, .212, .383, .0145, .0145), (.059, .184, .384, .0115, .0115), (.059, .172, .382, 0, 0)], lambda t: (t.cor(DENTE), t.cor(DENTEE, t.y < .184), t.img)[-1], 9, par=True, tampa=False)
print('forros separados:', rv.separa_forro(m)); OL, NO = rv.pousa(m, cabeca, .089, .318, .036)
MED = rv.medidas('raibroto', OL, NO, .42, dict(y=L + .003, z=K.ponta(), l=.050, fim=.400, k=.22, teto=.262, pintada=0), iris=[[250, 96, 100], [214, 32, 52], [120, 12, 32]], longe=4.4)
CARAS = rv.caras(dict(abre=1.2, bravo=.35, sorriso=-.6, boca=.35))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cabeca, MED, CARAS) else 1)
