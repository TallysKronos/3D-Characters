"""054 Borealvo com rosto vivo: urso-polar adulto, focinho curto e grosso, sobrancelha pesada, olho pequeno e severo, mandibula com presas e 10 caras. O corpo vem de 054_borealvo.py sem a cabeca antiga; o original nao muda."""
import os, sys, types
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina, rosto_vivo as rv
refina.liga('054_borealvo', sem=('olho', 'cor'))
from lowpoly import V, rampa, uni
from voo import *
from feras import *
base = types.ModuleType('borealvo_corpo'); base.__file__ = AQUI + '/054_borealvo.py'; exec(compile(open(base.__file__, encoding='utf8').read().replace('t.cor(TEAL, luz=.36 + .16 * (t.c > .33) - .14 * (t.c > .70))', 't.cor(TEAL, luz=.50)'), base.__file__, 'exec'), base.__dict__); m = base.m; m.max_tri = 12000; m.atlas = (1024, 1024)
i0 = [i for i, p in enumerate(m.pecas) if p['osso'] == 'cabeca']; assert len(i0) == 7; m.pecas = [p for i, p in enumerate(m.pecas) if i not in i0[:5]]      # ficam so as duas mechas da nuca
c1 = lambda h: rampa(h); NV, NVE, AZ, AZC, TEAL, TINTA, BOCA, GOELA, LING, DENTE = map(c1, ('fdf5e8', 'c6cce0', '2a3260', '5a689c', '1a9faa', '12142a', 'a03848', '4c1424', 'f08c94', 'fffaf0'))
E, L = .915, .884; K = rv.Cranio([rv.massa((0, E, .020), (.072, .084, .052, .086, .090), 2.2), rv.massa((.034, .893, .040), (.038, .034, .036, .058, .07)), rv.massa((0, E, .070), (.041, .026, .060, .092, .12), 2.6)], E, L, .110, ceu=.012, solda=5)
def cabeca(t):
    a, y, z = abs(t.x), t.y, t.z; f = z > .03; t.cor(NV); t.cor(NVE, (y < .872) | (z < -.03) | ((z < .085) & (y < .880)))
    t.cor(AZ, f & poli(a, y, [(.012, .9450), (.033, .9535), (.074, .9700), (.069, .9830), (.040, .9720), (.014, .9595)]))
    t.cor(AZ, f & poli(a, y, [(-.01, .9660), (.002, .9660), (.018, .9820), (.008, .9775), (.0045, .9870), (.002, .9780), (-.01, .9780)]))
    t.cor(TINTA, (z > .150) & (a < .0012) & (y < .908)); t.cor(TINTA, ((t.u < K.u) | (z > K.zl - .003)) & (y < L + .0030) & (z > .104)); d = K.dentro(t); t.cor(BOCA, d); t.cor(GOELA, d & (z < .122)); return t.img
K.molda(m, molde, cabeca, [-.068, -.055, -.035, -.010, .015, .040, .060, .076, .088, .097, .104, .110, .118, .128, .138], 3.4); m.pecas[-1]['P'][0] = (0, .925, -.070)
m.osso('queixo', 'cabeca', (0, .882, .075))
def queixo(t): t.cor(NV); t.cor(NVE, (t.y < .864) | (t.z < .105)); d = (t.u < .297) & (t.z < K.zl - .006); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < .118)); t.cor(TINTA, (t.u > .27) & (t.y > L - .0022) & (t.z > .104)); return t.img
K.mandibula(m, molde, queixo, [.085, .100, .112, .124, .136, .146], 2., fundo=.012)
m.tubo('queixo', [(0, .873, .108, .018, .004), (0, .875, .122, .020, .005), (0, .875, .138, .014, .004), (0, .874, .148, 0, 0)], lambda t: t.cor(LING).img, 9, (0, 1, 0))
de = lambda t: t.cor(DENTE).img
for o, x, z, y0, y1 in (('cabeca', .022, .142, .888, .872), ('queixo', .023, .132, .876, .891)): m.tubo(o, [(x, y0, z, .0042, .0042), (x, y1, z, 0, 0)], de, 6, par=True, tampa=False)
m.tubo('cabeca', [(0, .9030, .1535, .008, .006), (0, .9100, .1600, .018, .010), (0, .9190, .1600, .0235, .011), (0, .9270, .1540, .020, .009), (0, .9310, .1460, 0, 0)], lambda t: (t.cor(AZ), t.cor(AZC, (t.y > .9215) & (abs(t.x) < .014)), t.cor(TINTA, (((abs(t.x) - .011) / .005) ** 2 + ((t.y - .912) / .0035) ** 2 < 1) & (t.n[..., 2] > .2)), t.img)[-1], 12, livre=True)
def orelha(t): d = np.hypot(abs(t.x) - .071, t.y - .990); t.cor(NV); t.cor(NVE, (t.n[..., 2] > .2) & (d < .0125)); return t.img
m.tubo('cabeca', [(.060, .962, -.004, .014, .011), (.067, .974, -.006, .0215, .013), (.071, .988, -.008, .0235, .013), (.073, 1.001, -.009, .018, .010), (.074, 1.010, -.009, .008, .005), (.074, 1.013, -.009, 0, 0)], orelha, 12, par=True, dens=1.6)
pelo = lambda t: (t.cor(NV), t.cor(NVE, (t.n[..., 1] < -.55) & (t.v > .3)), t.img)[-1]
for a_, b_, c_, r in (((.050, .930, .040), (.094, .940, .012), (.134, .934, -.034), .018), ((.050, .908, .046), (.096, .908, .018), (.140, .896, -.026), .021), ((.044, .888, .046), (.084, .876, .020), (.116, .852, -.014), .019)): mecha(m, 'cabeca', a_, b_, c_, r, pelo, n=6)
for a_, b_, c_, r, p in (((0, .982, .060), (0, 1.006, .046), (0, 1.040, .012), .016, False), ((.020, .984, .046), (.030, 1.004, .030), (.041, 1.030, -.006), .015, True), ((.012, .990, .006), (.018, 1.014, -.022), (.022, 1.028, -.066), .018, True), ((.026, .976, -.030), (.036, .990, -.062), (.046, .996, -.104), .018, True)): mecha(m, 'cabeca', a_, b_, c_, r, lambda t: t.cor(NV).img, p, .6, 6)      # topete em pontas
for q in m.pecas:                                                          # a boca da ficha cai nos cantos: o labio se curva na malha e a linha ja vem pintada nele
    if q['osso'] in ('cabeca', 'queixo') and 'placa' not in q: P = q['P']; q['P0'] = P; f = np.exp(-((P[..., 1] - L) / .016) ** 2) * np.clip((P[..., 2] - .085) / .03, 0, 1); q['P'] = P + (f * (.0035 - .0150 * np.clip(abs(P[..., 0]) / .036, 0, 1) ** 2))[..., None] * V(0, 1, 0)
OL, NO = rv.pousa(m, cabeca, .034, .9430, .012); NO = uni(NO * V(.7, .5, 1)); GIRO = np.radians(5)
MED = rv.medidas('borealvo', OL, NO, .135, None, iris=[[96, 220, 206], [28, 160, 156], [8, 78, 92]], longe=4.6); _, _, LA, AL = map(np.array, MED['olho']); LA, AL = LA * np.cos(GIRO) + AL * np.sin(GIRO), AL * np.cos(GIRO) - LA * np.sin(GIRO); MED['olho'][2:] = [[round(float(x), 5) for x in v] for v in (LA, AL)]
CARAS = rv.caras(dict(abre=.66, bravo=.55, olharY=-.9, pupila=.6, sorriso=-1.), feliz=dict(sorriso=.6), animado=dict(abre=.95, pupila=.8, olharY=-.3, sorriso=.6), bravo=dict(abre=.6, bravo=.85, olharY=-.9, pupila=.55, sorriso=-.1, boca=.8), triste=dict(abre=.8, bravo=-.4), assustado=dict(abre=1.05, bravo=-.1, pupila=.5), desconfiado=dict(abre=.45, olharY=-.8), piscadinha=dict(abre=.75, bravo=.3, olharY=-.6, sorriso=.5), ferido=dict(olharY=-.8))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cabeca, MED, CARAS, tudo=True) else 1)
