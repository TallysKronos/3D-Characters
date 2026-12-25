"""129 Lupisco: lobinho baixo de capa-pipa azul, arco de bambu nas costas, leques nas patas da frente e trancado com duas flamulas."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from lupunhal import *
from couraca import veste
from cenas import *

m = Mascote('Lupisco', (1024, 1024), 7000)
quadrupede(m, (0, .470, -.340), (0, .480, -.050), (0, .530, .240), (.130, .450, .200), (.215, .285, .270), (.262, .085, .370), (.105, .440, -.360), (.150, .235, -.480), (.160, .080, -.480))
m.osso('orelha', 'cabeca', (.100, .705, .390), True); m.osso('vela', 'tronco', (0, .660, -.120)); p = Pele(m, 2700, .0135, .04); H = (0, 1, 0)
p.gomo('corpo', [(0, .455, -.450, .070, .080), (0, .470, -.360, .122, .140), (0, .465, -.210, .106, .118), (0, .465, -.040, .124, .132), (0, .455, .110, .146, .156), (0, .480, .220, .118, .128), (0, .560, .300, .096, .096)], [('quadril', 0), ('tronco', 2), ('cabeca', 6)], frente=H)
rosto, L = cabeca(m, p, 1., (0, .580, .430), bravo=.30, palpebra=.98)
p.gomo('ombro', [(.090, .490, .190, .070, .095), (.165, .390, .220, .070, .080), (.212, .290, .268, .052, .056)], 'braco', .04); p.gomo('punho', [(.215, .285, .270, .052, .056), (.240, .200, .312, .056, .058), (.258, .105, .358, .046, .048)], 'antebraco', .02); pata(m, p, 'mao', .266, .385, 1.50, cr)
p.gomo('coxa', [(.070, .490, -.360, .070, .110), (.120, .390, -.360, .072, .110), (.146, .280, -.440, .046, .058), (.150, .235, -.478, .042, .046)], 'coxa', .04); p.gomo('canela', [(.150, .235, -.480, .042, .046), (.158, .160, -.500, .046, .048), (.160, .090, -.480, .044, .046)], 'canela', .02); pata(m, p, 'pe', .164, -.470, 1.25, cr)
def couro(t): t.cor(GRAF, luz=t.luz + .04); rosto(t); return t.img
p.faz(couro, [(L((0, .56, .72))[0][:3], .20, 2.8), ((.27, .04, .47), .09, 1.4)]); penugem(m, L, GOLA); penugem(m, L, [((.060, .735, .560), (.045, .865, .440), .030), ((.0, .745, .560), (.0, .870, .430), .026)], GRAF)
# capa-pipa: azul em cima, saia creme em pontas, bico no peito
K = V(0, .665, -.330)
def capa(t): b = .56 + .10 * np.sin(t.c * 9); t.cor(AZUL, luz=t.luz * .5 + .32); t.cor(CREM, t.r > .60 - .16 * abs(t.c - .5), luz=t.luz * .35 + .48 - .12 * (((t.c * 3) % 1) < .4)); return t.img
B = lambda x, y, z: V(x, y, z)
G = [[B(0, .640, .160), B(0, .620, .030), B(0, .620, -.110), B(0, .625, -.240), K], [B(.150, .580, .180), B(.165, .560, .040), B(.155, .550, -.100), B(.130, .560, -.220), B(.040, .640, -.335)], [B(.215, .470, .170), B(.205, .440, .040), B(.190, .430, -.100), B(.175, .440, -.230), B(.090, .560, -.350)], [B(.225, .375, .110), B(.225, .285, .010), B(.205, .345, -.090), B(.200, .300, -.200), B(.135, .420, -.350)]]
chapa(m, 'tronco', G, .014, capa, (1, .6, 0), True, 1.2); friso(m, 'tronco', G[3], .0085, cr, True, 4)
P1 = [[V(0, .455, .345), V(.090, .470, .330), V(.200, .480, .230)], [V(0, .375, .355), V(.066, .400, .335), V(.150, .420, .270)], [V(0, .235, .330), V(.020, .275, .325), V(.060, .345, .310)]]; chapa(m, 'tronco', P1, .014, lambda t: (t.cor(AZUL, luz=t.luz * .5 + .32), t.cor(CREM, (t.r > .74) | (t.c > .84), luz=t.luz * .35 + .50), t.img)[-1], (0, .1, 1), True, 1.2)
# velas em tenda nas costas
def tenda(t): t.cor(CREM, luz=t.luz * .5 + .40 - .16 * (t.c > .5)); t.cor(TEAL, (t.r > .30) & (abs(t.c - .5) < .30 * t.r), luz=.60 - .16 * (t.c > .5)); return t.img
for a, b, c in ((K, V(.075, .895, -.020), V(.185, .640, .080)),): chapa(m, 'vela', [[a, a + V(.003, .002, 0), a + V(.006, 0, 0)], [a * .5 + b * .5, a * .5 + (b + c) * .25 + V(.030, 0, 0), a * .5 + c * .5], [b, (b + c) / 2 + V(.024, 0, -.040), c]], .010, tenda, (1, .4, 0), True, 1.2); friso(m, 'vela', [a, b, c], .0095, cr, True, 4)
no(m, 'tronco', K + V(0, .004, 0), .044, vd, (0, .4, -1), n=8); friso(m, 'tronco', [K, V(.150, .600, -.120), V(.260, .475, .100)], .0110, bb, True, 5)
# arco de bambu em volta da nuca
A = [(x, y, z) for x, y, z in ((.300, .465, .110), (.372, .560, .100), (.372, .680, .095), (.300, .800, .090), (.165, .875, .085), (0, .895, .085))]; bambu(m, 'tronco', A, .0165, 1.05); [no(m, 'tronco', A[i], .030, c, V(*A[min(i + 1, 5)]) - V(*A[i - 1]) if i else (.6, 1, 0), i < 5) for i, c in ((0, vd), (2, vd), (3, bb), (5, bb))]; friso(m, 'tronco', [A[0], (.262, .455, .150), (.195, .470, .200)], .0110, bb, True, 5)
# punhos azuis e leques de bambu
cf = lambda t: (t.cor(AZUL, luz=t.luz * .5 + .32), t.cor(CREM, (t.v < .30) | (t.v > .74), luz=t.luz * .4 + .48), t.img)[-1]
braceleta(m, 'antebraco', (.222, .262, .284), (.248, .165, .328), .076, .072, .014, cf, True, 9); braceleta(m, 'canela', (.151, .235, -.482), (.159, .130, -.492), .064, .062, .012, cf, True, 9)
a, b, c, d = V(.205, .285, .345), V(.350, .262, .300), V(.395, .070, .330), V(.262, .170, .400); chapa(m, 'antebraco', [[a, (a + b) / 2 + V(0, .010, .010), b], [(a + d) / 2, (a + b + c + d) / 4 + V(.006, 0, .014), (b + c) / 2 + V(.014, 0, 0)], [d, (c + d) / 2 + V(0, -.004, .016), c]], .008, orla(TEAL, TEAL, .0), (.3, .1, 1), True, 1.1)
friso(m, 'antebraco', [a, b, (b + c) / 2 + V(.016, 0, .004), c, c + (c - b) * .16], .0115, bb, True, 5); friso(m, 'antebraco', [a, d, c], .0095, bb, True, 5); [no(m, 'antebraco', q, .021, vd, e, True, 6) for q, e in ((a, b - a), (b, b - a), (d, c - d), (c, c - b))]
# trancado e flamulas, virados para o lado
T = gira_y([(0, .665, -.350), (0, .760, -.450), (0, .855, -.570), (0, .885, -.680), (0, .860, -.770)], 34, -.350); u = rabo(m, T, .034, (0, 2), 'quadril'); e = V(*T[-1]); no(m, u, e, .026, bb, (.4, .3, 1))
for dx, dz, y1, w in ((.020, .035, .545, .064), (-.050, -.070, .600, .060)): s = e + V(dx, -.055, dz); friso(m, u, [e, s], .0090, vd, False, 5); no(m, u, s, .019, vd); flamula(m, u, s, s + V(dx * .9, y1 - .805, dz * .9), w, GRAF, CREM, (.8, 0, .6), .010, CREM, .18, .10)
orel = lambda x, z=0: par('orelha', x, 0, z); rab = lambda a, y=0: {'cauda1': (a, y, 0), 'cauda2': (a * .8, y, 0)}
def bote(Z, pn, P):                                                        # prancha: aproxima rente ao chao, ataca e recua num unico salto
    ronda = {**P((.02, 0, .34, 0), (.02, 0, -.02, 0), (.05, 0, -.10, 0), (.05, 0, .16, 0)), 'baixa': .30, 'leva': .02, 'quadril': (-4, 0, 0), 'tronco': (8, 0, 0), 'cabeca': (4, 0, 0), **orel(-16), **rab(10)}
    fundo = {**P((.04, 0, .22, 0), (.04, 0, .10, 0), (.06, 0, .10, 0), (.06, 0, .02, 0)), 'pos': (0, 0, -.16 * pn.L), 'baixa': .42, 'quadril': (4, 0, 0), 'tronco': (4, 0, 0), 'cabeca': (-14, 0, 0), **orel(-28), **rab(20), 'vela': (-8, 0, 0)}
    voa = {**P((.0, .50, .95, 24), (.0, .34, .70, 24), (.02, 0, -.55, 40)), 'baixa': .06, 'leva': .28, 'quadril': (-12, 0, 0), 'tronco': (-8, 0, 0), 'cabeca': (4, 0, 0), **orel(-34), **rab(-18), 'vela': (12, 0, 0)}
    crava = {**P((-.02, 0, .82, 0), (.06, 0, .60, 0), (.04, 0, -.55, 30)), 'baixa': .34, 'leva': .36, 'quadril': (8, 0, 0), 'tronco': (8, 10, 0), 'cabeca': (4, -10, -8), **orel(-20), **rab(-22, 10), 'vela': (18, 0, 0)}
    recuo = {'salto': .17 * pn.H, 'pos': (0, 0, .04), 'quadril': (-16, 0, 0), 'tronco': (-4, 0, 0), 'cabeca': (16, 0, 0), **par('braco', -34), **par('antebraco', 40), **par('mao', 24), **par('coxa', -26), **par('canela', 30), **par('pe', 10), **orel(14), **rab(26), 'vela': (-14, 0, 0)}
    return cena((0, Z), (.16, ronda), (.30, fundo), (.40, voa, 'cai'), (.46, crava, 'bate'), (.55, {**crava, 'baixa': .38}), (.68, recuo, 'bate'), (.80, {**P((.04, 0, .06, 0), None, (.04, 0, .06, 0)), 'baixa': .30, 'cabeca': (-6, 0, 0), **orel(-10), **rab(8)}, 'cai'), (1, Z))
trota = marcha4(1.0, (.30, .26), .56, 2, 30, 36, .0, (0, .5, .5, 0), (.11, .035), (0, 2), (4, 7), (3, 4), (0, 3), lambda u: {'cauda1': (4 * np.cos(2 * u(-.1)), 8 * np.sin(u()), 0), 'cauda2': (5 * np.cos(2 * u(-.2)), 10 * np.sin(u(-.12)), 0), **orel(-5 + 5 * np.cos(2 * u(-.2))), 'vela': (4 * np.cos(2 * u(-.1)), 0, 0)})
anima_quadrupede(m, 26, nuca=.7, cenas=dict(ataque=bote, andar=trota), tempos=dict(ataque=1.7, andar=.85), mexe={'vela': (3, 0, 0)})
if __name__ == '__main__': salva(m, __file__)
