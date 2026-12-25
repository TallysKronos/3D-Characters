"""135 Mestre dos Fios: fada-raposa flutuante, orelhas de vela em vareta de ouro, corpo em gota e cordao de lacos entre as maos."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from feras import *
from corpos import *
from cenas import *

TEAL, CREM, OURO, LILA, TINTA = rampa('0a4450', '0c6c78', '14a0a4', '4cc8c0'), rampa('b89478', 'dcbc9c', 'f8e6cc', 'fff8ea'), rampa('8c4e08', 'd08a14', 'f8b42c', 'ffe084'), rampa('6c549c', 'a084cc', 'ccb4ec'), rampa('0a0c1c'); te, cr, ou = liso(TEAL, .10), liso(CREM, .10), liso(OURO, .10); IRIS = (rampa('0c1434'), rampa('24407c'))
m = Mascote('Mestre dos Fios', (1024, 1024), 5000, min_tri=300)
m.osso('corpo', None, (0, .300, 0)); m.osso('cabeca', 'corpo', (0, .435, .010)); m.osso('asa', 'cabeca', (.075, .590, -.005), True); m.osso('braco', 'corpo', (.070, .385, .030), True); m.osso('perna', 'corpo', (.054, .115, .005), True); p = Pele(m, 2300, .0088, .025); H = (0, 1, 0)
p.gomo('gota', [(0, .062, .014, .008), (0, .120, .010, .036, .038), (0, .210, .000, .086, .084), (0, .295, -.004, .106, .096), (0, .365, .000, .078, .070), (0, .425, .006, .044, .044)], 'corpo'); p.gomo('nuca', [(0, .420, .006, .044, .044), (0, .480, .012, .042, .042)], 'cabeca')
p.gomo('cabeca', [(0, .535, -.035, .080, .066), (0, .535, .035, .098, .076), (0, .512, .092, .070, .052), (0, .490, .134, .030, .026), (0, .488, .150, .014, .013)], 'cabeca', .025, frente=H, quad=2.2); p.gomo('bochecha', [(.070, .505, .040, .040, .030), (.130, .522, -.010, .026, .024), (.180, .545, -.055, .004, .006)], 'cabeca', .02, frente=H); p.gomo('orbita', [(.030, .515, .128, .013), (.074, .522, .092, .016)], 'cabeca', .016, cava=True); p.gomo('testa', [(.050, .570, .040, .034), (.072, .605, .010, .018)], 'cabeca', .02)
p.gomo('braco', [(.070, .380, .030, .030), (.105, .335, .070, .030), (.088, .318, .115, .026)], 'braco', .02); p.gomo('mao', [(.084, .318, .124, .036, .036), (.074, .318, .142, .030, .032)], 'braco', .008); [p.gomo('dedo', [(.074 + .018 * d, .322, .158, .014), (.074 + .018 * d, .306, .164, .012)], 'braco', .004) for d in (-1, 0, 1)]
p.gomo('perna', [(.056, .108, .006, .020, .022), (.063, .070, .008, .028, .032), (.067, .022, .014, .015, .017), (.068, .004, .016, .005, .005)], 'perna', .002)
def couro(t):
    a, y, z = abs(t.x), t.y, t.z; g = t.eh('gota'); t.cor(CREM, luz=t.luz * .62 + .30); t.cor(TEAL, g | t.eh('nuca'), luz=t.luz + .05); f = g & (z > 0); t.cor(CREM, f & poli(a, y, [(-.01, .400), (.020, .385), (.046, .310), (.026, .300), (.030, .230), (.010, .060), (-.01, .060)]), luz=t.luz * .5 + .44); t.cor(TEAL, t.eh('braco'), luz=t.luz + .05); t.cor(TEAL, t.eh('perna') & (y > .088 - .4 * (t.x - np.sign(t.x) * .056) ** 2), luz=t.luz + .05); t.cor(TINTA, t.eh('dedo', 'mao') & (t.oc > .60), luz=.2)
    c = t.eh('cabeca', 'bochecha', 'orbita', 'testa'); f = c & (z > -.02); t.cor(TEAL, c & (a < .034 * np.clip((y - .545) / .05, 0, 1)), luz=t.luz + .06); t.cor(OURO, f & poli(a, y, [(.026, .562), (.052, .574), (.056, .566), (.036, .555)]), luz=.6)
    olho_pele(t, a, y, z, (.054, .520, .112), (.56, .10, .82), .030, .026, IRIS, c, bravo=.46, palpebra=.82, cilio=1.0, tam=.86, pupila=.40, alta=1.4, fino=.0045); t.cor(OURO, c & (z > .148) & (y > .484), luz=.35); t.cor(TINTA, c & (z > .10) & (abs(y - .466 - .8 * a) < .0028) & (a < .022), luz=.0); return t.img
p.faz(couro, [((0, .515, .08), .11, 3.2)])
# topete, gola de pontas
lamina(m, 'cabeca', [(0, .580, .085, .022), (0, .625, .055, .034), (0, .650, .005, .026), (0, .650, -.050, .002)], .014, te, (0, 1, .5), .012, False); lamina(m, 'cabeca', [(0, .605, -.030, .034), (0, .600, -.085, .030), (0, .560, -.135, .002)], .012, te, (0, .6, -1), .010, False)
for a, b, w in (((.030, .425, .030), (.170, .330, .050), .036), ((.040, .425, -.005), (.175, .345, -.055), .038), ((.020, .425, -.035), (.090, .330, -.110), .036)): a, b = V(*a), V(*b); lamina(m, 'corpo', [(*a, w * .7), (*(a * .5 + b * .5 + V(.012, .014, 0)), w), (*b, .002)], .011, cr, (.5, 1, .2), .010, True)
# orelhas de vela: borda de dentro, listras, vareta de ouro por fora
O_ = [((.078, .592, -.002), (.092, .572, -.018)), ((.104, .632, -.018), (.196, .574, -.085)), ((.122, .688, -.036), (.282, .616, -.150)), ((.136, .752, -.045), (.330, .692, -.184)), ((.137, .815, -.040), (.336, .772, -.184)), ((.126, .875, -.024), (.300, .846, -.150)), ((.096, .932, .000), (.205, .920, -.080)), ((.048, .985, .030), (.056, .990, .024))]
def vel(t): t.cor(TEAL, luz=t.luz * .5 + .30 + .08 * (t.c < .4)); t.cor(CREM, (t.c > .42) & (t.c < .72) & (t.r < .93), luz=t.luz * .4 + .46); t.cor(LILA, (t.c > .85) & (t.r < .55), luz=t.luz * .5 + .36); return t.img
chapa(m, 'asa', [[V(*a) * (1 - c) + V(*b) * c + V(-.010, .0, -.030) * np.sin(np.pi * c) for c in (0, .33, .67, 1)] for a, b in O_], .011, vel, (0, 0, 1), True, 1.4)
VR = [b for a, b in O_[1:]]; friso(m, 'asa', VR, .0120, ou, True, 6); [bola(m, 'asa', q, r, ou, True, 7) for q, r in (((.082, .590, .000), .030), (O_[-1][1], .026), (VR[3], .0165), (VR[5], .0165))]
# cordao: preso nas maos, laco curto a esquerda, tres lacos de fita a direita dele
friso(m, 'corpo', [(-.074, .312, .160), (0, .302, .166), (.074, .312, .160)], .0110, ou, False, 6); friso(m, 'corpo', [(.074, .312, .160), (.130, .300, .140), (.146, .255, .115), (.118, .230, .100)], .0110, ou, False, 6)
C = [(-.074, .312, .160, .0115), (-.150, .262, .130, .0115), (-.215, .262, .100, .0115), (-.290, .310, .080, .0115), (-.345, .400, .060, .0115), (-.360, .440, .050, .0100)]; u = rabiola(m, 'fita', 'corpo', C, ou, (0, 2, 3), 6, 1.)
def lacinho(o, c, k, g):
    c = V(*c); R = lambda x, y: c + V(np.cos(g) * x - np.sin(g) * y, np.sin(g) * x + np.cos(g) * y, 0) * k
    for s in (1, -1): lamina(m, o, [(*R(.004 * s, 0), .010 * k), (*R(.034 * s, .016), .026 * k), (*R(.066 * s, .020), .034 * k)], .012, ou, (0, 0, 1), .010, False); lamina(m, o, [(*R(.004 * s, -.004), .008 * k), (*R(.026 * s, -.040), .015 * k), (*R(.038 * s, -.066), .018 * k)], .010, ou, (0, 0, 1), .006, False)
    bola(m, o, c + V(0, 0, .010), .019 * k, ou, False, 7)
lacinho('fita1', (-.212, .262, .106), .90, .25); lacinho('fita2', (-.288, .308, .086), .96, -.10); lacinho(u, (-.352, .424, .062), 1.12, .05)
fio = lambda x, y=0, z=0: {'fita1': (x, y, z), 'fita2': (x, y * .8, z * .8), 'fita3': (x, y * .6, z * .7)}; bra = lambda x, y=0, z=0: par('braco', x, y, z)
def chicote(Z):                                                            # recolhe o cordao, abre as orelhas, desliza e solta a ponta de lacos num estalo
    g = lambda rx, ry, x, z, s, asa, f, b, h=0: {'corpo': (rx, ry, 0), 'cabeca': (h, -ry * .6, 0), 'pos': (x, 0, z), 'salto': s, **par('asa', 0, asa * .4, asa), **fio(*f), **bra(b), **par('perna', -rx * .8)}
    return cena((0, Z), (.17, g(-10, -34, 0, -.08, .16, 18, (0, 20, -20), -20)), (.30, g(-14, -62, 0, -.13, .18, 26, (0, 30, -30), -30, 6)), (.41, g(18, 40, .02, .18, .12, -22, (0, -10, 34), -44, -8), 'bate'), (.48, g(22, 62, .02, .24, .11, -28, (10, 40, 20), -50, -10)), (.60, g(6, 74, .02, .20, .15, -4, (0, 54, -10), -30)), (.80, g(-6, 12, 0, .06, .16, 14, (0, -16, 10), -6)), (1, Z))
def plana(Z):
    def f(t): u = lambda d=0., k=1: 2 * np.pi * (k * t + d); return {'corpo': (17 + 3 * np.sin(u(0, 2)), 6 * np.sin(u()), 7 * np.sin(u())), 'cabeca': (-13 - 3 * np.sin(u(-.1, 2)), -4 * np.sin(u(-.1)), -4 * np.sin(u(-.1))), 'salto': .12 + .024 * np.cos(u(.1, 2)), **par('asa', 0, 7 * np.sin(u(-.1, 2)), 13 * np.sin(u(-.05, 2))), **par('perna', 22 + 7 * np.sin(u(-.2, 2))), **bra(-6 + 4 * np.sin(u(.1, 2))), 'fita1': (-14, 6 * np.sin(u(-.1)), 8 * np.sin(u(-.12))), 'fita2': (-12, 8 * np.sin(u(-.2)), 11 * np.sin(u(-.24))), 'fita3': (-10, 9 * np.sin(u(-.3)), 14 * np.sin(u(-.36)))}
    return f
anima_voa(m, .10, 10, ritmo=2, golpe='giro', queda='costas', cenas=dict(ataque=chicote, andar=plana), tempos=dict(ataque=1.5, andar=1.3), mexe={'perna': (4, 0, 0), 'braco': (2, 0, 0)}, deita={'corpo': (-74, 22, 0), 'cabeca': (10, 24, 6), 'asa_E': (0, 0, -20), 'asa_D': (0, 0, 20), 'braco_E': (20, 0, 16), 'braco_D': (20, 0, -16), 'perna_E': (-14, 0, 6), 'perna_D': (-6, 0, -6), 'fita1': (0, 0, 14), 'fita2': (0, 0, 10), 'fita3': (0, 0, 8)})
if __name__ == '__main__': salva(m, __file__)
