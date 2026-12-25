"""120 Lazinho: filhote de lobo enrolado numa manta de la com faixa vermelha, capuz de losango, rolo nas costas e rabiola de pipas."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from cordeiro import *
from corpos import *
from cenas import *

m = Mascote('Lazinho', (1024, 1024), 5000)
quadrupede(m, (0, .400, -.220), (0, .420, .020), (0, .460, .260), (.165, .235, .270), (.170, .150, .280), (.172, .080, .290), (.185, .235, -.260), (.190, .150, -.275), (.192, .080, -.280))
m.osso('orelha', 'cabeca', (.170, .760, .400), True); m.osso('rolo', 'tronco', (0, .800, -.200)); p = Pele(m, 2100, .0160, .04); H = (0, 1, 0)
p.gomo('manta', [(0, .480, -.330, .180, .190), (0, .485, -.240, .300, .310), (0, .480, -.110, .372, .380), (0, .478, .060, .378, .386), (0, .470, .200, .340, .350)], [('quadril', 0), ('tronco', 2)], frente=H, quad=2.2)
p.gomo('rosto', [(0, .430, .260, .270, .250), (0, .425, .440, .272, .225), (0, .410, .570, .205, .175), (0, .392, .665, .110, .092), (0, .395, .735, .048, .042)], 'cabeca', .03, frente=H); p.gomo('orbita', [(.090, .470, .680, .030), (.180, .475, .615, .036)], 'cabeca', .03, cava=True)
for o0, o, o2, x, z in (('braco', 'antebraco', 'mao', .172, .270), ('coxa', 'canela', 'pe', .192, -.300)): p.gomo('perna', [(x - .012, .260, z - .004, .088, .092), (x, .195, z, .085, .090), (x, .120, z + .005, .078, .084)], [(o0, 0), (o, 1)], .015); pata(m, p, o2, x, z + .015, 1.55, None, .0, .85)
def couro(t):
    a, y, z = abs(t.x), t.y, t.z; t.cor(PELO, luz=t.luz + .06); mt = t.eh('manta'); t.cor(LA, mt, luz=t.luz * .62 + .30); k = z + .235 - 1.5 * (y - .47) ** 2; t.cor(VERM, mt & (abs(k) < .058 - .10 * (y - .45)) , luz=t.luz * .6 + .24); t.cor(LA, mt & ((abs(k - .064 + .10 * (y - .45)) < .006) | (abs(k + .064 - .10 * (y - .45)) < .006)), luz=.08); t.cor(TINTA, t.eh('pata', 'dedo') & (z > .02) & (t.oc > .6), luz=.1)
    r = t.eh('rosto', 'orbita'); f = r & (z > .30); t.cor(LA, f & poli(a, y, [(-.01, .405), (.040, .436), (.095, .400), (.180, .352), (.150, .285), (.080, .235), (-.01, .220)]), luz=t.luz * .4 + .50); t.cor(LA, f & poli(a, y, [(.215, .452), (.300, .470), (.300, .425), (.235, .420)]), luz=t.luz * .4 + .50)
    t.cor(VERM, f & poli(a, y, [(.150, .388), (.230, .448), (.222, .410), (.300, .420), (.248, .376), (.285, .330), (.215, .345), (.205, .300), (.180, .350)]), luz=t.luz * .4 + .42); t.cor(LA, f & poli(a, y, [(.070, .548), (.112, .572), (.106, .552), (.080, .538)]), luz=.8)
    olho_pele(t, a, y, z, (.125, .470, .640), (.46, .10, .90), .050, .060, IRIS, r, bravo=.24, palpebra=.94, cilio=.5, tam=.80, pupila=.30, alta=1.8, fino=.005)
    t.cor(TINTA, r & (z > .55) & (abs(y - .318 - 7. * (a - .034) ** 2) < .0055) & (a < .100), luz=0.); return t.img
p.faz(couro, [((0, .43, .62), .22, 2.8)])
m.tubo('cabeca', [(0, .418, .738, .020, .012), (0, .404, .770, .044, .024), (0, .382, .768, .020, .014)], lambda t: t.cor(TINTA, luz=t.luz * .6).img, 7, livre=True)
# capuz com espessura: da boca do capuz ate a nuca
BO = [(0, .515, .735), (.100, .592, .690), (.200, .555, .590), (.292, .420, .445), (.205, .285, .475), (.100, .215, .510), (0, .180, .515)]
M1 = [(0, .715, .690), (.130, .730, .630), (.262, .650, .500), (.362, .425, .330), (.270, .225, .350), (.140, .135, .380), (0, .110, .385)]; M2 = [(0, .850, .480), (.170, .830, .420), (.318, .700, .310), (.396, .440, .170), (.305, .195, .190), (.160, .095, .210), (0, .075, .215)]; M3 = [(0, .885, .180), (.190, .845, .150), (.338, .690, .100), (.400, .450, .010), (.310, .190, .030), (.165, .092, .050), (0, .076, .050)]
def cap(t): t.cor(LA, luz=t.luz * .60 + .30); t.cor(LA, (t.r < .04) & (t.u < .5), luz=.98); marca(t, t.x, t.y - .690, 1.12, t.z > .4); return t.img
chapa(m, 'cabeca', [BO, M1, M2, M3], .024, cap, (.3, .4, 1), True, 1.4)
def ore(t): t.cor(PELO, luz=t.luz * .6 + .24); t.cor(VERM, (t.n[..., 2] > .35) & (abs(t.x - .175) < .066 * (1 - (t.y - .74) / .24)) & (t.y > .74), luz=t.luz * .5 + .32); return t.img
m.tubo('orelha', [(.170, .710, .400, .128, .066), (.182, .815, .415, .100, .050), (.194, .925, .420, .054, .028), (.200, 1.030, .420, .0, .0)], ore, 8, (.15, 0, 1), True, 1.5)
# rolo de pano com pontas de ouro e fita que prende a rabiola
a, b = V(-.030, .800, -.370), V(.030, .935, .170); d = uni(b - a); m.tubo('rolo', [(*(a + (b - a) * k), .070, .064) for k in (0, .3, .7, 1)], lambda t: t.cor(LA, luz=t.luz * .6 + .30 - .16 * (abs(((t.u * 3) % 1) - .5) < .08)).img, 8, (0, 1, 0), livre=True, tang=[tuple(d)] * 4)
for q, s in ((a, -1), (b, 1)): m.tubo('rolo', [(*(q + d * s * k), .052 * w, .052 * w) for k, w in ((-.01, 1), (.030, 1), (.040, .8))], ou, 9, (0, 1, 0), livre=True, tang=[tuple(d)] * 3)
lamina(m, 'rolo', [(0, .790, -.330, .070), (0, .705, -.400, .062), (0, .655, -.440, .030)], .014, la, (0, 1, -1), .012, False)
C = gira_y([(0, .660, -.440, .0150), (0, .650, -.560, .0150), (0, .690, -.660, .0150), (0, .660, -.760, .0150), (0, .570, -.815, .0150), (0, .450, -.825, .0150)], 34, -.420); u = rabiola(m, 'cauda', 'quadril', C, ou, (0, 1, 3), 6, 1.); Q = [V(*q[:3]) for q in C]
for i, o in ((0, 'cauda1'), (1, 'cauda1'), (3, 'cauda2'), (4, 'cauda3'), (5, 'cauda3')): nozinho(m, o, Q[i], .036, (.8, .2, -.3))
pingente(m, 'cauda1', Q[1] - V(0, .020, 0), .088, .260, (.9, 0, .4)); pingente(m, u, Q[5] - V(0, .020, 0), .098, .320, (.9, 0, .4))
orel = lambda x, z=0: par('orelha', x, 0, z); rab = lambda a, y=0: {'cauda1': (a, y, 0), 'cauda2': (a, y, 0), 'cauda3': (a * .8, y, 0)}
def cabecada(Z, pn, P):                                                    # se esconde na la, espia, salta de cabeca e quica para tras
    some = {**P((.0, 0, .02, 0), None, (0, 0, .03, 0)), 'baixa': .42, 'pos': (0, 0, -.04), 'cabeca': (20, 0, 0), 'tronco': (4, 0, 0), **orel(-34, 6), **rab(10)}
    espia = {**some, 'baixa': .34, 'cabeca': (-6, 0, 0), **orel(6), **rab(2)}
    fundo = {**some, 'baixa': .55, 'pos': (0, 0, -.09), 'quadril': (-4, 0, 0), 'cabeca': (12, 0, 0), **orel(-24), **rab(16)}
    voa = {'pos': (0, 0, .24), 'salto': .17, 'quadril': (18, 0, 0), 'cabeca': (6, 0, 0), **par('braco', 26), **par('coxa', 34), **orel(-30), **rab(-24)}
    bate_ = {'pos': (0, 0, .40), 'salto': .08, 'quadril': (30, 0, 0), 'cabeca': (10, 0, 0), **par('braco', 30), **par('coxa', 40), **orel(16), **rab(-34)}
    volta_ = {'pos': (0, 0, .20), 'salto': .13, 'quadril': (-14, 0, 0), 'cabeca': (-8, 0, 0), **par('braco', -16), **par('coxa', -16), **orel(-12), **rab(22)}
    return cena((0, Z), (.15, some), (.27, espia), (.38, fundo), (.48, voa, 'cai'), (.54, bate_, 'bate'), (.67, volta_, 'bate'), (.79, {'baixa': .32, 'pos': (0, 0, .10), 'cabeca': (8, 0, 0), **orel(-18), **rab(-8)}, 'cai'), (.88, {'baixa': .08, 'pos': (0, 0, .06)}), (1, Z))
bam = marcha4(.60, (.34, .30), .56, 0, 16, 20, .0, (0, .5, .5, 0), (.16, .08), (0, 0), (3, 6), (3, 7), (0, 3), lambda u: {**orel(-4 + 7 * np.cos(2 * u(-.12))), 'cauda1': (4 * np.cos(2 * u(-.1)), 8 * np.sin(u()), 0), 'cauda2': (5 * np.cos(2 * u(-.2)), 10 * np.sin(u(-.1)), 0), 'cauda3': (7 * np.cos(2 * u(-.3)), 12 * np.sin(u(-.2)), 0)})
anima_quadrupede(m, 16, nuca=.6, cenas=dict(ataque=cabecada, andar=bam), tempos=dict(ataque=1.6, andar=.75))
if __name__ == '__main__': salva(m, __file__)
