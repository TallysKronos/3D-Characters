"""152 Orelavela com rosto vivo: filhote de morcego-raposa, focinho curto, duas laminas de osso nascendo do nariz, olho vermelho severo, uma presa e 10 caras. O corpo vem de 152_orelavela.py sem a cabeca antiga e com cores chapadas; o original nao muda."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
from lowpoly import V, rampa, uni
import vespergume
from voo import *
from medidas import lamina
from vivo import *
dois(vespergume.ROXO, '3c1f33', '5a2d47'); dois(vespergume.VERM, '8e2236', 'bc3049'); dois(vespergume.CREM, 'dcb89e', 'fae2ce'); dois(vespergume.OSSO, 'dcc0aa', 'f8e6d4')
base, m = corpo('152_orelavela', [("vela_orelha(m, 'orelha', G)", "vela_orelha(m, 'orelha', FINA(G))"), ("pano2(m, 'vela', A,", "pano2(m, 'vela', FINA(A),"), ('rosto, L = cabeca(m, p, 1., (0, .530, .200))', 'rosto = lambda t: t')], tri=11000, FINA=fina)
RX, RXE, RXC, CR, CRE, OSSO, OSSOE, TINTA, DENTE, BOCA, GOELA, LING = map(c1, ('5a2d47', '3c1f33', '6f415b', 'fae2ce', 'dcb89e', 'fbead8', 'dcc0aa', '1c0c16', 'fff6ea', '9a2438', '4c0e1e', 'f07c88'))
i0 = len(m.pecas); E, L = .576, .557; GIRO, FINO, KO, OV = 13, 1.22, .245, []
K = rv.Cranio([rv.massa((0, .636, .190), (.088, .074, .072, .086, .090)), rv.massa((.046, .608, .214), (.046, .042, .038, .058, .07)), rv.massa((0, E, .226), (.066, .066, .042, .092, .09), 2.1)], E, L, .240, ceu=.018, solda=5)
def plano(t): d = (np.stack([abs(t.x), t.y, t.z], -1) - OV[0]) / KO; return d @ OV[2], d @ OV[3], d @ OV[1]
def cabeca(t):
    a, y, z = abs(t.x), t.y, t.z; f = z > .20; t.cor(RX); t.cor(RXE, (z < .150) | ((y < .560) & (z < .23)))
    t.cor(CR, f & poli(a, y, [(-.01, .660), (.006, .652), (.018, .618), (.040, .604), (.050, .53), (-.01, .53)])); t.cor(CR, (a > .030) & poli(z, y, [(.40, .604), (.250, .603), (.166, .612), (.206, .588), (.176, .566), (.226, .53), (.40, .53)])); t.cor(CRE, f & (y < .545) & (z < .262))
    if OV: u, v, n = plano(t); s = np.clip((u + .13) / .27, 0, 1); t.cor(CR, (abs(n) < .5) & poli(u, v, [(-.04, .165), (.10, .215), (.30, .330), (.16, .245), (.02, .205)])); t.cor(RXE, (abs(n) < .3) & poli(u, v, [(-.24, -.125), (-.15, .010), (-.06, .100), (.06, .122), (.16, .096), (.32, .140), (.21, .005), (.13, -.060), (0, -.108), (-.12, -.108)]) & ~((abs(u - .005) < .135) & (abs(v - .066 * s + .03) < .10)))
    if OV: t.cor(RXC, (abs(n) < .3) & (((u - .005) / .150) ** 2 + ((v - .066 * s + .032) / .092) ** 2 < 1) & (y > .604))      # palpebra mais clara: sem isso o olho fechado some
    d = K.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (z < .262)); return t.img
K.molda(m, molde, cabeca, [.104, .118, .142, .168, .194, .214, .228, .241, .254, .266, .277, .287, .296, .304], 2.8); m.pecas[-1]['P'][0] = (0, .636, .100); jq = m.pecas[-1]
def queixo(t): t.cor(CR); t.cor(CRE, (t.y < .543) | (t.z < .242)); d = (t.u < .297) & (t.z < K.zl - .012); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < .262)); return t.img
K.mandibula(m, molde, queixo, [.220, .240, .256, .270, .284, .297], 1.6, fundo=.013); de = lambda t: t.cor(DENTE).img
m.tubo('queixo', [(0, .5485, .232, .025, .004), (0, .5505, .252, .028, .005), (0, .5505, .268, .022, .0045), (0, .5490, .281, 0, 0)], lambda t: t.cor(LING).img, 9, (0, 1, 0))
m.tubo('cabeca', [(0, .600, .303, .007, .006), (0, .597, .314, .014, .008), (0, .588, .322, .008, .006), (0, .581, .321, 0, 0)], lambda t: t.cor(TINTA).img, 9, livre=True); m.tubo('cabeca', [(.031, L + .006, .284, .0066, .0066), (.032, L - .009, .287, .0050, .0050), (.031, L - .024, .287, 0, 0)], de, 7, par=True, tampa=False)
def osso(t): t.cor(OSSO); t.cor(OSSOE, t.c < .20); return t.img
lamina(m, 'cabeca', [(.006, .600, .313, .006), (.016, .632, .322, .018), (.034, .672, .318, .030), (.060, .714, .300, .026), (.090, .764, .272, .0012)], .020, osso, (.40, .10, 1), .008, True)
ml = lambda p: V(0, .612, .195) + (V(*p) - V(0, .53, .20)) * .82
for a, b, w, c in (((.088, .555, .205), (.200, .592, .095), .031, RX), ((.090, .520, .215), (.205, .520, .110), .032, RX), ((.080, .485, .220), (.172, .442, .130), .029, RX), ((.060, .462, .225), (.112, .395, .160), .024, RXE), ((.078, .592, .195), (.150, .672, .105), .027, RX), ((.030, .606, .175), (.044, .676, .060), .028, RX)):
    a, b = ml(a), ml(b); lamina(m, 'cabeca', [(*a, w * .6), (*(a * .55 + b * .45 + V(.006, .008, .010)), w), (*b, .0012)], .010, lambda t, c=c: (t.cor(c), t.cor(RXE, t.r < .14), t.img)[-1], (.5, .2, 1), .014, True)
lamina(m, 'cabeca', [(0, .688, .225, .018), (0, .714, .180, .024), (0, .738, .105, .0012)], .010, lambda t: t.cor(RX).img, (0, .4, 1), .010, False)
OV[:] = rv.pousa(m, cabeca, .053, .630, .018); OV[1] = uni(OV[1] * V(.85, .5, 1)); OV.extend(eixos(OV[1], GIRO, FINO)); OV[3] = uni(OV[3])
ESC = 1.16; pa = leva(m, i0, ESC, (0, .628, .195), (0, .540, .205)); m.osso('queixo', 'cabeca', tuple(pa((0, .556, .220))))
MED = rv.medidas('orelavela', pa(OV[0]), OV[1], KO * ESC, dict(y=float(pa((0, L + .0006, 0))[1]), z=float(pa((0, 0, K.ponta()))[2]), l=.080 * ESC, fim=float(pa((0, 0, .250))[2]), k=.13, teto=float(pa((0, .582, 0))[1]), pintada=0), iris=[[255, 110, 110], [232, 40, 62], [120, 12, 32]], longe=4.4); olho(MED, OV[2], OV[3] * FINO)
rv.separa_forro(m); rv.margem(m)
CARAS = rv.caras(dict(abre=.95, bravo=.75, sorriso=-.1, pupila=.6))
if __name__ == '__main__': sys.exit(grava(m, __file__, jq['pinta'], MED, CARAS, tudo=True))
