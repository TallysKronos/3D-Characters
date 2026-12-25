"""094 Farpim com rosto vivo: almofada de pipa com cara de filhote de cachorro, olho em pe de iris em dois tons, focinho minimo, boquinha que abre e 10 caras. O corpo vem de 094_farpim.py sem a cara antiga; o original nao muda."""
import os, sys, types
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
refina.liga('094_farpim', sem=('olho',))
from lowpoly import Mascote
Mascote.tubo = lambda s, osso, *a, **k: (refina.tubo0 if osso == 'orelha_D' else refina.tubo)(s, osso, *a, **k)      # a orelha em pe continua pontuda
from lowpoly import V, rampa, uni
from voo import *
from feras import *
FORA = ("molde(m, 'cabeca'", "RA = ["); src = open(AQUI + '/094_farpim.py', encoding='utf8').read().split('\n'); assert sum(l.startswith(FORA) for l in src) == 2
base = types.ModuleType('farpim_corpo'); base.__file__ = AQUI + '/094_farpim.py'; exec(compile('\n'.join(l for l in src if not l.startswith(FORA)), base.__file__, 'exec'), base.__dict__); m = base.m; m.max_tri = 6000; m.atlas = (1024, 1024)
c1 = lambda h: rampa(h); CZ, CZE, BR, BRE, TINTA, BRILHO, BOCA, GOELA, LING = map(c1, ('54545c', '3c3c46', 'fbf8f5', 'd6cfce', '141216', '6a666e', 'a03444', '54141e', 'f08890'))
# a almofada: o mesmo contorno, com mais aneis e a curva cheia
Y0 = np.array(base.Y[::-1]); YS = np.r_[np.linspace(.150, .415, 9), np.linspace(.455, .500, 3), np.linspace(.540, .868, 11)][::-1]
q = lambda L, y: float(refina.pchip(Y0, np.array(L[::-1], float)[:, None], np.array([y]))[0, 0]); A = np.linspace(0, np.pi / 2, 9); T = np.linspace(np.pi / 2, np.pi, 5)[1:]
def anel(y):
    w, f, b, l = (q(L, y) for L in (base.W, base.ZF, base.ZB, base.ZL))
    return [(w * np.sin(a) ** .92, y, l + (f - l) * np.cos(a) ** .80) for a in A[:-1]] + [(w, y, l)] + [(w * np.sin(a) ** .92, y, l + (b - l) * abs(np.cos(a)) ** .80) for a in T]
MASC = [(-.01, .566), (.050, .556), (.100, .512), (.130, .462), (.205, .432)] + base.MASC[5:]
E, L = .486, .460; K = rv.Cranio([rv.massa((0, E, .190), (.080, .062, .068, .064, .10)), rv.massa((0, E, .175), (.044, .040, .042, .076, .09))], E, L, .234, ceu=.012, solda=5)
def cabeca(t):
    a = abs(t.x); y = t.y; fr = t.u < .68; W = np.interp(y, Y0, np.array(base.W[::-1])); t.cor(BR); t.cor(BRE, fr & (y < .47) & (a > .70 * W)); t.cor(CZ, fr & poli(a, y, MASC)); t.cor(CZ, ~fr); t.cor(CZE, ~fr & (y < .44))
    t.cor(BOCA, fr & ((a / .022) ** 2 + ((y - .452) / .008) ** 2 < 1)); return t.img
molde(m, 'cabeca', [anel(y) for y in YS], cabeca, 2.4)
def focinho(t): t.cor(BR); t.cor(TINTA, (t.x / .034) ** 2 + ((t.y - .505) / .023) ** 2 < 1); d = K.dentro(t); t.cor(BOCA, d); t.cor(TINTA, ((t.u < K.u) | (t.z > K.zl - .003)) & (t.y < L + .0040) & (t.z > .235)); return t.img
# o raio da testa e torto: vai numa faixa rente a pele, porque a textura do rosto e espelhada
AN = [np.array(anel(y)) for y in YS]
def pele(x, y): i = int(np.clip(np.searchsorted(-YS, -y, 'right') - 1, 0, len(YS) - 2)); k = (YS[i] - y) / (YS[i] - YS[i + 1]); A_ = AN[i] * (1 - k) + AN[i + 1] * k; return float(np.interp(abs(x), A_[:9, 0], A_[:9, 2]))
ESQ = [(.864, .000), (.845, -.012), (.676, -.108), (.672, -.044), (.643, -.057), (.639, -.033), (.545, -.058)]; DIR = [(.864, .016), (.845, .060), (.810, .086), (.721, .055), (.717, .090), (.552, .008), (.545, .004)]
em = lambda L, y: float(np.interp(-y, [-p[0] for p in L], [p[1] for p in L])); LIN = sorted({p[0] for p in ESQ + DIR} | {float(y) for y in YS if .55 < y < .86}, reverse=True)
chapa(m, 'cabeca', [[(x, y, pele(x, y) + .0032) for x in np.linspace(em(ESQ, y), em(DIR, y), 6)] for y in LIN], .005, lambda t: t.cor(BR).img, (0, .2, 1), False)
K.molda(m, molde, focinho, [.140, .160, .178, .194, .206, .216, .226, .2335, .236, .2385], 2.)
m.osso('queixo', 'cabeca', (0, .462, .140))
def queixo(t): t.cor(BR); t.cor(BOCA, (t.u < .297) & (t.z < K.zl - .006)); t.cor(TINTA, (t.u > .27) & (t.y > L - .0026) & (t.z > .235)); return t.img
K.mandibula(m, molde, queixo, [.170, .190, .205, .216, .226, .2335, .236, .2385], 1.6, fundo=.012)
m.tubo('queixo', [(0, .449, .204, .022, .003), (0, .452, .218, .023, .005), (0, .451, .232, .014, .004), (0, .450, .239, 0, 0)], lambda t: t.cor(LING).img, 9, (0, 1, 0))
m.tubo('cabeca', [(0, .500, .240, .020, .012), (0, .504, .255, .029, .018), (0, .505, .265, .023, .014), (0, .505, .271, 0, 0)], lambda t: (t.cor(TINTA), t.cor(BRILHO, ((t.x + .010) / .009) ** 2 + ((t.y - .513) / .005) ** 2 < 1), t.img)[-1], 12, (0, 1, 0), livre=True)
for q in m.pecas:                                                          # boquinha em w: o labio sobe no meio e nos cantos, na propria malha
    if q['osso'] in ('cabeca', 'queixo') and 'placa' not in q: P = q['P']; q['P0'] = P; a = abs(P[..., 0]); q['P'] = P + (np.exp(-((P[..., 1] - L) / .012) ** 2) * np.clip((P[..., 2] - .22) / .012, 0, 1) * (a < .06) * (.0060 * np.exp(-(a / .008) ** 2) + .0070 * np.clip((a - .012) / .020, 0, 1)))[..., None] * V(0, 1, 0)
OL, NO = rv.pousa(m, cabeca, .120, .563, .045); MED = rv.medidas('farpim', OL, NO, .53, None, iris=[[255, 198, 70], [214, 138, 44], [40, 20, 16]], longe=4.4)
MED['olho'][2] = [round(1.22 * x, 5) for x in MED['olho'][2]]                # olho em pe, mais alto que largo
CARAS = rv.caras(dict(abre=1.95, bravo=-.15, sorriso=.6))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cabeca, MED, CARAS, tudo=True) else 1)
