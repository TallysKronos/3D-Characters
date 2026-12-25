"""154 Ossito: tiranossaurinho fossil de cabeca enorme, corpo de balao redondo armado em oito varetas de osso, com nos em cruz, argolas azuis e cauda de pipa."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from feras import *
from corpos import boia
from cenas import *

CREM, LARA, AZUL, COST, TINTA = rampa('bfa47c', 'dfcba4', 'fcf1d2', 'fffaea'), rampa('b8640c', 'dc8c0c', 'fcb414', 'ffd458'), rampa('2c3c5c', '40547c', '5c74a0', '8098bc'), rampa('b84c08', 'ec7414', 'ff9838'), rampa('1c1410'); IRIS = (rampa('0c6458'), rampa('1cc8ac')); cr, la, az, co = liso(CREM, .12), liso(LARA, .10), liso(AZUL, .12), liso(COST, .15)
m = Mascote('Ossito', (1024, 1024), 9000)
bipede(m, (0, .260, 0), (0, .425, .015), (0, .665, .010), (.168, .560, .085), (.215, .525, .125), (.215, .520, .200), (.150, .250, .010), (.160, .175, .015), (.166, .105, .000)); m.osso('cauda1', 'tronco', (0, .380, -.190)); m.osso('cauda2', 'cauda1', (0, .520, -.375)); m.osso('fita1', 'cauda2', (0, .500, -.436))
p = Pele(m, 2900, .0115, .02); H = (0, 1, 0); BC, BR_ = V(0, .425, .015), V(.248, .234, .238)
# balao: esfera de verdade, inteira no osso do tronco (nao entorta quando ele se inclina)
p.gomo('corpo', [(0, BC[1] + BR_[1] * np.sin(g), BC[2], BR_[0] * np.cos(g), BR_[2] * np.cos(g)) for g in np.radians([-60, -48, -32, -16, 0, 16, 32, 48, 64, 78])], 'tronco', quad=2, ponta=.25); p.gomo('bacia', [(0, .255, .010, .085, .080)], 'quadril', .02); p.gomo('pescoco', [(0, .640, .010, .062, .060), (0, .720, .010, .066, .064)], 'cabeca', .006)
p.gomo('cabeca', [(0, .800, -.225, .085, .060), (0, .830, -.150, .165, .132), (0, .845, -.045, .188, .156), (0, .832, .050, .176, .146), (0, .808, .115, .152, .088), (0, .800, .190, .128, .072), (0, .799, .262, .112, .066), (0, .794, .288, .092, .050)], 'cabeca', .03, frente=H, quad=2.2); p.gomo('nuca', [(.120, .792, -.180, .056)], 'cabeca', .035); p.gomo('focinho', [(.050, .826, .236, .036)], 'cabeca', .03)
p.gomo('queixo', [(0, .735, -.130, .120, .050), (0, .715, -.020, .152, .050), (0, .708, .090, .138, .042), (0, .715, .180, .112, .034), (0, .722, .234, .084, .026)], 'cabeca', .014, frente=H, quad=2.3)
p.gomo('ombro', [(.165, .560, .080, .036), (.215, .525, .125, .038)], 'braco', .008); p.gomo('punho', [(.215, .525, .125, .038), (.216, .520, .180, .034)], 'antebraco', .01); p.gomo('mao', [(.216, .520, .195, .046, .040), (.214, .512, .228, .046, .038)], 'mao', .01, frente=H)
for d in (-1, 0, 1): p.gomo('dedo', [(.214 + d * .031, .500, .240, .0205), (.214 + d * .034, .474, .254, .0180)], 'mao', .005)
p.gomo('coxa', [(.140, .250, .012, .062, .062), (.158, .200, .015, .054, .054)], 'coxa', .02); p.gomo('canela', [(.158, .190, .015, .050, .050), (.165, .115, .004, .050, .050)], 'canela', .01)
p.gomo('pe', [(.168, .050, -.060, .066, .046), (.172, .058, .015, .084, .056), (.176, .046, .070, .088, .042)], 'pe', .02, frente=H)
for d in (-1, 0, 1): p.gomo('unha', [(.176 + d * .056, .044, .090, .036, .041), (.177 + d * .062, .038, .146 - abs(d) * .016, .032, .035)], 'pe', .005, frente=H)
def couro(t):
    a, y, z = abs(t.x), t.y, t.z; lz = t.luz; b = t.eh('corpo', 'bacia'); t.cor(LARA, luz=lz * .35 + .52); t.cor(LARA, b & (y < .340 + .28 * t.x), luz=lz * .25 + .12); c = t.eh('cabeca', 'nuca', 'focinho'); q = t.eh('queixo'); t.cor(CREM, ~b, luz=lz * .55 + .42); t.cor(CREM, t.eh('pescoco'), luz=.16); t.cor(CREM, q & (y < .700), luz=.22)
    t.cor(LARA, c & (a < .042 - .20 * np.clip(z - .04, 0, .12)) & (t.n[..., 1] > -.4) & (z < .150) & (y > .80), luz=lz * .4 + .52); t.cor(COST, c & (a < .042 - .20 * np.clip(z - .04, 0, .12)) & (a > .026) & (t.x > 0) & (z < .150) & (y > .80), luz=.62); t.cor(CREM, t.eh('unha') & (y < .085) & (abs(abs(a - .176) - .029) < .0045) & (z > .09), luz=.05)
    lado = a > .08; arcoz = lambda P, g: (z > P[0][0]) & (z < P[-1][0]) & (abs(y - np.interp(z, [u[0] for u in P], [u[1] for u in P])) < g)      # riscos do cranio: crista por cima do olho e dobra da bochecha
    t.cor(CREM, c & lado & arcoz([(-.170, .872), (-.120, .918), (-.060, .942), (.0, .944), (.050, .930)], .0042), luz=.08); t.cor(CREM, (c | q) & lado & arcoz([(-.215, .770), (-.150, .748), (-.080, .772), (-.010, .760), (.040, .752)], .0045), luz=.08)
    t.cor(TINTA, c & poli(z, y, [(-.150, .812), (-.052, .898), (-.044, .812)]) & lado, luz=.2); t.cor(AZUL, c & poli(z, y, [(-.134, .819), (-.059, .884), (-.052, .819)]) & lado, luz=lz * .4 + .45)
    olho_pele(t, a, y, z, (.136, .850, .112), (.66, .08, .75), .0560, .0640, IRIS, c, bravo=.0, palpebra=1., cilio=.0, tam=.66, pupila=.42, alta=1.30, fino=.0050); t.cor(TINTA, c & (((a - .042) / .010) ** 2 + ((y - .838) / .015) ** 2 < 1) & (z > .23), luz=0.)
    b = np.interp(z, [.022, .036, .06, .12, .20, .27], [.806, .786, .772, .757, .752, .752]) + .012 * np.clip(1 - a / .05, 0, 1) * (z > .2); t.cor(TINTA, (c | q) & (z > .024) & (abs(y - b) < .0055), luz=0.); return t.img
p.faz(couro, [((.10, .83, .15), .13, 2.6)])
for x, y, z, g in ((.070, .756, .270, .010), (.130, .756, .170, .030)): m.tubo('cabeca', [(x, y, z, .021, .014), (x + g * .2, y - .030, z + .003, .012, .009), (x + g * .1, y - .056, z + .002, 0, 0)], liso(CREM, .40), 6, par=True, tampa=False)
# armacao: oito varetas de osso, aro de baixo, gola azul e nos em cruz em cada encontro
sup = lambda g, l, f=.004: BC + V(np.sin(np.radians(g)) * np.cos(np.radians(l)), np.sin(np.radians(l)), np.cos(np.radians(g)) * np.cos(np.radians(l))) * (BR_ + f)
for g in (19, 60, 104, 146): friso(m, 'tronco', [sup(g, l) for l in (70, 50, 28, 6, -16, -37, -54)], .0165, cr, True, 5)
friso(m, 'tronco', [sup(180, l) for l in (70, 45, 18)], .0165, cr, False, 5); friso(m, 'tronco', [sup(g, -54) for g in np.linspace(0, 360, 19)], .0165, cr, False, 5)
boia(m, 'cabeca', (0, .664, .012), .080, .0270, [az], 0, 14, 7)
for s in (1, -1): L = '_' + 'DE'[s > 0]; boia(m, 'braco' + L, (.186 * s, .548, .100), .048, .0185, [az], 0, 10, 6); boia(m, 'coxa' + L, (.152 * s, .220, .014), .068, .0250, [az], 0, 12, 6); boia(m, 'canela' + L, (.165 * s, .118, .004), .055, .0205, [az], 0, 11, 6)
def cruz(o, c, n, r, par=True, g=.0110):
    c, n = V(*c), uni(V(*n)); l = uni(np.cross(V(0, 1, 0), n)); u = np.cross(n, l); c = c + n * .012
    for e in (1, -1): friso(m, o, [c - (l + u * e) * r, c + n * .007, c + (l + u * e) * r], g, co, par, 5)
for g in (19, 60, 104, 146): cruz('tronco', sup(g, -54, .010), sup(g, -40) - BC, .026)
for g in (19, 60, 146): cruz('tronco', sup(g, 63, .012), sup(g, 40) - BC, .021, g=.0095)
# cauda de balao com varetas, argolas azuis, cordao laranja e dois losangos
C = [V(0, .365, -.180), V(0, .415, -.262), V(0, .470, -.325), V(0, .520, -.372)]; RC = (.105, .080, .055, .030); m.tubo('cauda1', [(*q, r, r) for q, r in zip(C, RC)], lambda t: (t.cor(LARA, luz=t.luz * .35 + .52), t.cor(LARA, t.n[..., 1] < -.35, luz=.18), t.img)[-1], 10, (1, 0, 0), livre=True)
T_ = uni(np.gradient(np.array(C), axis=0)); N_ = [np.cross(t, V(1, 0, 0)) for t in T_]
for h in (0, 90, 180, 270): friso(m, 'cauda1', [q + (V(1, 0, 0) * np.sin(np.radians(h)) + n * np.cos(np.radians(h))) * (r + .003) for q, n, r in zip(C, N_, RC)], .0120, cr, False, 5)
def anel(o, c, n, R, r, cor): friso(m, o, [c + (V(1, 0, 0) * np.sin(a) + n * np.cos(a)) * R for a in np.linspace(0, 2 * np.pi, 11)], r, cor, False, 5)
anel('cauda1', C[1], N_[1], .087, .0165, az); anel('cauda1', C[2], N_[2], .062, .0155, az); anel('cauda1', C[3], N_[3], .034, .0150, co); [bola(m, 'cauda1', C[k] - N_[k] * (RC[k] + .018), .0165, co, n=6) for k in (1, 2)]
m.tubo('cauda2', [(0, .520, -.372, .024, .024), (0, .550, -.392, .016, .016), (0, .555, -.418, .0135, .0135), (0, .530, -.434, .0125, .0125), (0, .488, -.436, .0120, .0120)], co, 7, (1, 0, 0), livre=True)
for y, f in ((.430, la), (.305, co)): m.tubo('fita1', [(0, y + .066, -.436, 0, 0), (0, y, -.436, .016, .048), (0, y - .066, -.436, 0, 0)], f, 4, (0, 0, 1), tampa=False, livre=True)
B = {**aponta(m, 'E', (.55, -.30, .60), (-.05, -.10, 1)), **aponta(m, 'D', (.55, -.30, .60), (-.05, -.10, 1))}; abre = {**aponta(m, 'E', (.90, .25, .15), (.55, .55, .60)), **aponta(m, 'D', (.90, .25, .15), (.55, .55, .60))}; tras = {**aponta(m, 'E', (.60, -.10, -.75), (.50, .10, -.60)), **aponta(m, 'D', (.60, -.10, -.75), (.50, .10, -.60))}; rab = lambda a, y=0: {'cauda1': (a, y, 0), 'cauda2': (a * .6, y, 0)}
def cabecada(Z, pn):                                                       # o cabecao puxa: recua, enche o peito, salta e morde; quase cai para a frente e se apruma
    recua = {**abre, **pes((.04, 0, .20, 0), (.04, 0, -.26, 10)), 'baixa': .20, 'leva': -.02, 'quadril': (-8, 0, 0), 'tronco': (-12, 0, 0), 'cabeca': (-20, 0, 6), **rab(-14)}; fundo = {**tras, **pes((.08, 0, .16, 0), (.08, 0, -.24, 14)), 'baixa': .42, 'leva': -.03, 'quadril': (6, 0, 0), 'tronco': (8, 0, 0), 'cabeca': (-26, 0, 0), **rab(-24)}
    voa = {**tras, 'pos': (0, 0, .10), 'salto': .20, 'quadril': (18, 0, 0), 'tronco': (8, 0, 0), 'cabeca': (-34, 0, 0), **par('coxa', 34), **par('canela', 20), **par('pe', 20), **rab(22)}; morde = {**B, **pes((.06, 0, .30, 0), (.06, 0, -.20, 12)), 'baixa': .34, 'leva': .20, 'quadril': (14, 0, 0), 'tronco': (16, 0, 0), 'cabeca': (24, 0, 0), **rab(34)}
    quase = {**abre, **pes((.06, 0, .26, 0), (.06, 0, -.20, 26)), 'baixa': .16, 'leva': .20, 'quadril': (12, 0, 5), 'tronco': (16, 0, 6), 'cabeca': (4, 0, 8), **rab(24, 10)}
    return cena((0, Z), (.16, recua), (.29, fundo), (.35, {**fundo, 'baixa': .47}), (.45, voa, 'bate'), (.53, morde, 'cai'), (.62, {**morde, 'baixa': .26, 'cabeca': (12, 8, 0)}), (.74, quase), (.88, {**B, **pes((.02, 0, .10, 0), (.02, 0, -.06, 0)), 'baixa': .08, 'leva': .06, 'tronco': (-4, 0, -3), 'cabeca': (-6, 0, -4)}), (1, Z))
gingado = marcha(m, .74, .40, .58, 12, 24, 14, .0, (.10, .07), 6, (12, 10), (9, 6), -5, 5, lambda c: {'E': ((.62, -.20, .50 + .20 * c), (.10, .10 + .15 * c, 1)), 'D': ((.62, -.20, .50 - .20 * c), (.10, .10 - .15 * c, 1))}, lambda c, s, t: {'cauda1': (4 * np.cos(4 * np.pi * t), 16 * c, 0), 'cauda2': (0, 12 * s, 0)})
anima_bipede(m, ((.55, -.30, .60), (-.05, -.10, 1)), 'garra', 'frente', passo=24, cenas=dict(ataque=cabecada, andar=gingado), tempos=dict(ataque=1.7, andar=.85), mexe={'cauda1': (2, 7, 0), 'cauda2': (0, 7, 0), 'fita1': (4, 0, 5)})
if __name__ == '__main__': salva(m, __file__)
