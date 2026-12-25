"""029 Lacertubo com rosto vivo: cabeca de pipa em facetas, mandibula fechada em repouso e 10 caras. O corpo vem de 029_lacertubo.py; o original nao muda."""
import os, sys, importlib
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import refina
refina.liga('029_lacertubo', sem=('olho', 'forma'))                      # pipa: as quinas ficam
import rosto_vivo as rv
from lowpoly import V, rampa, uni
from voo import *
base = importlib.import_module('029_lacertubo'); m = base.m; T = lambda r, **k: rv.tons(refina, '029_lacertubo', r, **k)
i = rv.peca(m, base.cran); fora = m.pecas[i:i + 7]; assert [q['osso'] for q in fora] == ['cabeca'] * 2 + ['queixo'] + ['cabeca'] * 2 + ['queixo'] * 2; m.pecas = m.pecas[:i] + m.pecas[i + 7:]
(PET, PETE, PETC), (OC, OCE, OCC), (LAR, LARE, LARC), (CR, CRE, CRC) = T(base.PET), T(base.OC), T(base.LAR), T(base.CR); TINTA, BOCA, GOELA, LING = rampa('140c10'), rampa('8a3428'), rampa('4a1814'), rampa('e08068')
L = .468; Z0 = .345                                                      # labio e canto da boca
#      z     topo   crista          lado            labio
S = [(.250, .575, (.058, .562), (.090, .515), .078), (.295, .622, (.068, .606), (.122, .535), .106), (.340, .628, (.072, .610), (.126, .530), .110), (.360, .624, (.072, .606), (.120, .528), .106), (.400, .614, (.070, .598), (.115, .526), .100),
     (.470, .578, (.044, .566), (.074, .512), .068), (.535, .548, (.036, .538), (.054, .503), .051), (.590, .528, (.033, .520), (.045, .496), .042), (.616, .512, (.025, .507), (.035, .490), .033)]
def anel(z, tp, cr, ld, lb):
    c = 0 if z < Z0 or z > .610 else .026; b = L if z >= Z0 else L - .060; return [(0, tp, z), (*cr, z), (*ld, z), (lb, L if z >= Z0 else L - .02, z), (lb * .85, b + c * .7, z), (lb * .5, b + c, z), (0, b + c, z)]
def cabeca(t):
    k, a, y, z = t.u * 6, abs(t.x), t.y, t.z; topo, face, bochecha = k < 1, (k >= 1) & (k < 2), (k >= 2) & (k < 3)
    t.cor(PET); t.cor(PETC, topo & (z > .52)); t.cor(LAR, topo & (z > .345) & (z < .530 - .9 * a)); t.cor(LARC, topo & (z > .400) & (z < .470) & (a < .02)); t.cor(PETE, topo & (z < .345))
    t.cor(OC, face & (z < .372) & (z > .372 - 1.1 * (y - .515))); t.cor(PETE, face & (z < .300)); t.cor(PETE, face & (z > .372) & (z < .47) & (y > .578 - .55 * (z - .42)))
    t.cor(CR, bochecha); t.cor(OC, bochecha & (z > .455)); t.cor(CR, bochecha & (z > .455) & (y < .480)); t.cor(OC, bochecha & (z < .400) & (z > .330)); t.cor(PET, bochecha & (z < .335)); t.cor(PETE, bochecha & (z < .300))
    t.cor(CR, face & poli(z, y, [(.372, .505), (.372, .535), (.455, .520), (.50, .50)])); t.cor(TINTA, (k > .8) & (k < 2) & poli(z, y, [(.346, .614), (.398, .594), (.392, .562), (.376, .536)]))        # mascara no canto de tras do olho
    t.cor(TINTA, (k > .55) & (k < 1.6) & (((z - .590) / .012) ** 2 + ((a - .029) / .007) ** 2 < 1)); d = (k >= 3.12) & (z > Z0 + .004) & (z < .608); t.cor(BOCA, d); t.cor(GOELA, d & (z < .42)); return t.img
molde(m, 'cabeca', [anel(*q) for q in S] + [[(0, .494, .626)] * 7], cabeca, 2.4); m.pecas[-1]['solido'] = True
def qx(z, w, b): return [(0, L - .018, z), (w * .80, L - .018, z), (w * .90, L - .001, z), (w * .97, L - .002, z), (w * .80, b + .010, z), (w * .36, b, z), (0, b - .002, z)]
def queixo(t): k = t.u * 6; t.cor(CR); t.cor(CRE, k > 4); d = (k < 1.95) & (t.z < .592); t.cor(BOCA, d); t.cor(GOELA, d & (t.z < .42)); t.cor(PET, (k > 3) & (t.z < .345)); return t.img
molde(m, 'queixo', [qx(*q) for q in ((.310, .100, .405), (.345, .108, .396), (.420, .089, .404), (.480, .066, .418), (.540, .050, .430), (.585, .042, .438), (.605, .036, .446))] + [[(0, L - .006, .616)] * 7], queixo, 1.4, tampa=True); m.pecas[-1]['solido'] = True
m.tubo('queixo', [(0, .450, .400, .044, .008), (0, .453, .470, .040, .009), (0, .454, .530, .026, .007), (0, .453, .565, 0, 0)], lambda t: t.cor(LING).img, 6, (0, 1, 0))
for x, z, h in ((.037, .592, .030), (.060, .515, .024)): m.cone('cabeca', (x, L + .004, z), (x + .002, L - h, z + .003), .0095, lambda t: t.cor(CRC).img, 5, True)
for x, z in ((.027, .572), (.036, .530)): m.cone('queixo', (x, L - .014, z), (x - .002, L + .014, z), .008, lambda t: t.cor(CRC).img, 4, True)
# crista de pano atras da cabeca e amarra da bochecha
aba = lambda c: (lambda t: t.cor(c).img)
m.placa('cabeca', [(.040, .622, .340), (.080, .632, .215), (.098, .590, .205), (.092, .586, .320)], aba(LAR), aba(LARE), (.6, 1, 0), True)
bola(m, 'cabeca', (.092, .590, .335), .019, aba(LAR), True, 7); vareta(m, 'cabeca', (.092, .590, .335), (.122, .492, .285), .008, aba(LAR), True); bola(m, 'cabeca', (.122, .488, .283), .016, aba(LAR), True, 7)
OL, NO = rv.pousa(m, cabeca, .078, .550, .016)
rv.fecha_boca(m)
MED = rv.medidas('lacertubo', OL, NO, .31, dict(y=L + .004, z=.62, l=.20, fim=.36, k=.12, teto=.50, pintada=0), iris=[[70, 150, 150], [24, 92, 96], [8, 40, 46]], longe=4.4)
CARAS = rv.caras(dict(abre=1.1, bravo=.95, sorriso=.2), animado=dict(abre=1.5), assustado=dict(abre=1.8), triste=dict(abre=1.35))
if __name__ == '__main__': sys.exit(0 if rv.grava(m, os.path.splitext(os.path.abspath(__file__))[0] + '.glb', cabeca, MED, CARAS) else 1)
