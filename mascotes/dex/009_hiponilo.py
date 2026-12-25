"""009 Hiponilo: crianca de agua, hipopotamo sob uma armacao de pipa."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from voo import *

ROXO, VERM, SAL = rampa('3c1450', '5c2070', '7c3090', '9c48a8'), rampa('8a2038', 'bc3850', 'ec5464', 'f87c78'), rampa('f08c70', 'fcac84')
OURO, TEAL, CR, TINTA = rampa('985808', 'dc9410', 'fcc820', 'ffe470'), rampa('08506c', '0c7090', '10a0bc', '40c8dc'), rampa('d0b084', 'f4e0b8', 'fff6e0'), rampa('240c28')
m = Mascote('Hiponilo', (512, 512), 2400)
quadrupede(m, (0, .50, -.16), (0, .52, .06), (0, .54, .26), (.20, .36, .19), (.215, .22, .19), (.215, .09, .19), (.20, .36, -.28), (.215, .22, -.29), (.215, .09, -.29))
def zig(t, c, l, am, k, w): return abs(t.y - c - am * (abs((t.z * k + t.x * k * .5) % 1 - .5) * 2 - .5)) < w
def casco(t): t.cor(VERM, luz=t.luz * .55 + .28); [t.cor(SAL, zig(t, c, 0, .05, 7., .012) & (np.floor(t.z * 5 + c * 9) % 3 > 0), luz=.6) for c in (.50, .64, .78)]; return t.img
m.tubo('quadril', [(0, .56, -.40, .14, .15), (0, .56, -.35, .245, .245), (0, .56, -.20, .315, .325), (0, .56, .0, .320, .340)], casco, 10, (0, 1, 0), dens=1.1); m.tubo('tronco', [(0, .56, -.06, .316, .336), (0, .56, .14, .310, .320), (0, .56, .27, .245, .250)], casco, 10, (0, 1, 0), dens=1.1)
m.tubo('quadril', [(0, .32, -.32, .20, .12), (0, .32, .02, .22, .13)], liso(ROXO, -.1), 8, (0, 1, 0)); m.tubo('tronco', [(0, .33, -.05, .215, .125), (0, .36, .28, .19, .13)], liso(ROXO, -.1), 8, (0, 1, 0))
# franjas em triangulo
fr = lambda l: (lambda t: t.cor(VERM, luz=l).img)
for o, zs in (('quadril', (-.34, -.24, -.13, -.02)), ('tronco', (.09, .20))):
    for i, z in enumerate(zs): m.placa(o, [(.290 - .06 * (z < -.3), .500, z + .085), (.290 - .10 * (z < -.3), .500, z - .085), (.350 - .07 * (z < -.3), .210 + .05 * (i % 2), z)], fr(.62 if i % 2 else .38), fr(.1), (1, .1, 0), True)
for x, y in ((.08, .25), (.20, .21)): m.placa('quadril', [(x - .07, .46, -.385 + x * .3), (x + .07, .46, -.365 + x * .3), (x, y, -.415 + x * .3)], fr(.5 if x < .1 else .34), fr(.1), (0, 0, -1), True)
m.placa('tronco', [(.06, .40, .285), (.24, .44, .24), (.19, .17, .30)], fr(.45), fr(.1), (.2, 0, 1), True)
# armacao
ou, no = liso(OURO, .02), liso(OURO, .12); Ta, Tb, Sa, Sb, Sc, D, R = (.135, .925, -.120), (.130, .925, .120), (.315, .690, -.260), (.350, .610, -.070), (.315, .745, .110), (.365, .360, .060), (0, .680, -.390)
for o, a, b in (('quadril', Ta, Sa), ('quadril', Ta, Sb), ('quadril', Sa, Sb), ('quadril', Ta, R), ('quadril', Sa, R), ('quadril', Sb, D), ('quadril', Ta, Tb), ('quadril', Sb, Sc), ('quadril', Tb, Sc), ('quadril', Tb, Sb)): vareta(m, o, a, b, .014, ou, True)
for a in (Ta, Tb): vareta(m, 'quadril', a, V(*a) * V(-1, 1, 1), .014, ou)
for p in (Ta, Tb, Sa, Sb, Sc, D): bola(m, 'quadril', p, .036, no, True, 6)
bola(m, 'quadril', R, .040, no); m.placa('tronco', [(.322, .52, .19), (.318, .52, .09), (.330, .42, .09), (.330, .42, .19)], lambda t: (t.cor(CR, luz=.62), t.cor(OURO, (np.minimum.reduce(t.borda) < .014) & ((t.u * 5 % 1 < .5) ^ (t.v * 5 % 1 < .5)), luz=.2), t.img)[-1], None, (1, .2, 0), livre=True)
# cabeca
def rosto(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(ROXO, luz=t.luz * .62 + .26); t.cor(ROXO, (z > .565) & (t.n[..., 1] > .5), luz=.80)
    olhar(t, (.112, .604, .522), (.42, .28, .86), .050, .054, (rampa('8c4c08'), rampa('f8bc1c')), bravo=.42, cilio=.35, palpebra=.52)
    t.cor(TINTA, (z > .66) & (((a - .072 - .5 * (y - .52)) / .016) ** 2 + ((y - .520) / .012) ** 2 < 1), luz=0.); t.cor(ROXO, (z > .50) & (abs(y - .356 - .28 * np.clip(.68 - z, 0, 1)) < .0055), luz=0.); return t.img
R_ = lambda z, *q: [(x, y, z + (d[0] if d else 0)) for x, y, *d in q]
molde(m, 'cabeca', [
    R_(.24, (0, .720), (.110, .700), (.185, .625), (.195, .52), (.130, .40), (0, .37)), R_(.34, (0, .768), (.120, .748), (.205, .660), (.220, .53), (.150, .37), (0, .34)), R_(.43, (0, .758), (.110, .738), (.195, .652), (.215, .53), (.160, .36), (0, .325)),
    R_(.50, (0, .690, .012), (.095, .674, .008), (.165, .602, -.015), (.205, .50, -.015), (.165, .345), (0, .315, .01)), R_(.55, (0, .566), (.085, .560), (.155, .528, -.015), (.215, .455, -.005), (.178, .325), (0, .300)),
    R_(.64, (0, .566), (.105, .556), (.190, .512), (.228, .430), (.178, .310), (0, .285)), R_(.72, (0, .540), (.098, .530), (.168, .488, -.01), (.192, .420, -.02), (.146, .325, -.02), (0, .305, -.01)),
    R_(.755, (0, .480), (.062, .474), (.102, .444, -.01), (.110, .410, -.015), (.080, .360, -.015), (0, .350, -.01)), [(0, .415, .762)] * 6], rosto, 1.5)
m.tubo('cabeca', [(.200, .345, .575, .034, .034), (.226, .400, .585, .046, .044), (.232, .470, .590, .026, .026), (.222, .535, .590, 0, 0)], liso(CR, .15), 6, par=True)
def orelha(t): t.cor(ROXO, luz=t.luz * .5 + .3); t.cor(VERM, (t.u < .28) & (t.v > .15) & (t.v < .8), luz=.7); return t.img
m.tubo('cabeca', [(.150, .690, .345, .040, .028), (.188, .755, .345, .068, .036), (.202, .810, .343, .054, .028), (.208, .838, .343, .020, .012)], orelha, 6, par=True)
corda = lambda t: t.cor(CR, luz=.50 + .35 * ((t.v * 16 + t.u * 2) % 1 > .4)).img; meia = [(.225, .440, .315), (.234, .545, .355), (.222, .635, .400), (.165, .712, .440), (.085, .760, .458)]; m.tubo('cabeca', [(*p, .021, .021) for p in [(-x, y, z) for x, y, z in meia] + [(0, .772, .462)] + meia[::-1]], corda, 4, (0, 0, 1), livre=True, tampa=False)
def gema(t): t.cor(OURO, luz=.7); t.cor(TEAL, np.minimum.reduce(t.borda) > .014, luz=.62 + .3 * (t.y > .752)); return t.img
m.placa('cabeca', [(0, .826, .474), (.056, .752, .502), (0, .668, .548), (-.056, .752, .502)], gema, gema, (0, .2, 1), livre=True, dens=1.4)
th = np.radians(np.linspace(105, 255, 7)); m.tubo('tronco', [(.225 * np.sin(a), .500 + .215 * np.cos(a), .315 - .05 * np.cos(a), .018, .018) for a in th], corda, 4, (0, 0, 1), livre=True, tampa=False)
def guizo(t): t.cor(OURO, luz=t.luz * .7 + .25); t.cor(TINTA, (t.u < .10) & (t.v > .45) | (t.u < .2) & (abs(t.v - .5) < .05), luz=0.); return t.img
bola(m, 'tronco', (0, .260, .400), .062, guizo, n=8)
# pernas e pes
perna = lambda t: (t.cor(ROXO, luz=t.luz * .6 + .26), t.cor(SAL, zig(t, .215, 0, .05, 9., .013), luz=.4), t.img)[-1]
for o1, o2, o3, z in (('braco', 'antebraco', 'mao', .19), ('coxa', 'canela', 'pe', -.285)):
    m.tubo(o1, [(.18, .42, z, .10, .12), (.21, .20, z, .108, .118)], perna, 8, par=True, tampa=False); m.tubo(o2, [(.21, .27, z, .106, .114), (.215, .09, z, .112, .118)], perna, 8, par=True, tampa=False)
    m.tubo(o3, [(.215, .125, z, .110, .116), (.218, .055, z + .010, .126, .136), (.218, .0, z + .010, .118, .128)], liso(ROXO, .02), 8, par=True)
    for d in (-1, 0, 1): bola(m, o3, (.218 + d * .066, .036, z + .128 - abs(d) * .022), .036, liso(CR, .15), True, 5)
bal = lambda t: t.cor(TEAL, luz=t.luz * .55 + .30).img if False else (t.cor(TEAL, luz=t.luz * .55 + .30), t.cor(CR, (t.u > .30) & (t.u < .55), luz=t.luz * .4 + .5), t.img)[-1]
pts = [((0, .600, -.400, .05), (0, .500, -.480, .125), (0, .400, -.480, .05)), ((0, .350, -.500, .05), (0, .270, -.600, .100), (0, .330, -.700, .095), (0, .430, -.690, .04)), ((0, .500, -.690, .04), (0, .600, -.720, .110), (0, .690, -.780, .100), (0, .690, -.880, 0))]
for i, q in enumerate(pts): m.osso(f'cauda{i + 1}', 'quadril' if not i else f'cauda{i}', q[0][:3]); P3 = np.array([p[:3] for p in q]); m.tubo(f'cauda{i + 1}', [(*p[:3], p[3], p[3]) for p in q], bal, 7, (1, 0, 0), livre=True, tampa=False)
bola(m, 'cauda1', (0, .372, -.490), .048, no); bola(m, 'cauda2', (0, .465, -.690), .046, no)
anima_quadrupede(m, 20, bote='mordida', queda='barriga', marcha='passo', nuca=.45, rabo=22, extra=dict(queda=lambda f: {'cauda1': (28 * min(1, f / .5), 0, 0)}))
if __name__ == '__main__': salva(m, __file__)
