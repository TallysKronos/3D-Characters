"""126 Lobo em pele de cordeiro: lobo escuro sob flocos de la, capuz de losango, remendos, guizo de ouro e estandarte de varetas no lombo."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from cordeiro import *
from lupunhal import cabeca
from corpos import *
from cenas import *

m = Mascote('Lobo em pele de cordeiro', (1024, 1024), 9000)
quadrupede(m, (0, .520, -.270), (0, .530, -.020), (0, .630, .280), (.105, .500, .230), (.135, .310, .270), (.142, .085, .330), (.100, .490, -.280), (.135, .280, -.360), (.142, .085, -.360))
m.osso('orelha', 'cabeca', (.085, .800, .455), True); m.osso('fita', 'tronco', (.215, .490, .060), True); m.osso('guizo', 'cabeca', (0, .520, .470)); p = Pele(m, 2600, .0118, .035); H = (0, 1, 0)
p.gomo('corpo', [(0, .520, -.340, .080, .090), (0, .530, -.260, .120, .125), (0, .525, -.120, .106, .108), (0, .515, .040, .118, .125), (0, .510, .170, .135, .148), (0, .560, .260, .110, .120), (0, .640, .330, .095, .100)], [('quadril', 0), ('tronco', 2), ('cabeca', 6)], frente=H)
def cara_(t, a, y, z, c, f):
    t.cor(PELO, c, luz=t.luz + .06); t.cor(LA, f & (z > .58) & (y < .528 - .10 * (a - .05)) & (a < .150), luz=t.luz * .4 + .50); t.cor(LA, f & (z > .55) & poli(a, y, [(.050, .652), (.110, .690), (.100, .664), (.062, .640)]), luz=.8)
    t.cor(VERM, t.eh('miolo'), luz=t.luz * .6 + .24); t.cor(VERM, f & (z > .45) & poli(a, y, [(.090, .528), (.150, .580), (.142, .548), (.215, .560), (.160, .515), (.200, .470), (.138, .490), (.118, .455)]), luz=t.luz * .4 + .42)
    olho_pele(t, a, y, z, (.080, .578, .715), (.50, .08, .86), .043, .038, IRIS, c, bravo=.46, palpebra=.76, cilio=.6, tam=.70, pupila=.30, alta=1.8, fino=.004); t.cor(TINTA, c & (z > .800) & (y > .478), luz=.1 + .5 * (y > .510)); t.cor(TINTA, c & (z > .665) & (abs(y - .462 - .22 * np.clip(.735 - z, 0, .1)) < .0055) & (a > .003), luz=0.)
rosto, L = cabeca(m, p, .80, (0, .700, .470), bravo=.4, tinta=cara_)
p.gomo('ombro', [(.080, .530, .200, .066, .095), (.115, .420, .250, .066, .074), (.135, .310, .270, .050, .054)], 'braco', .035); p.gomo('punho', [(.135, .310, .270, .052, .056), (.140, .200, .290, .056, .058), (.142, .105, .318, .050, .052)], 'antebraco', .015); pata(m, p, 'mao', .144, .340, 1.18, la)
p.gomo('coxa', [(.066, .530, -.290, .066, .110), (.105, .420, -.280, .070, .104), (.130, .320, -.340, .048, .058), (.135, .280, -.362, .044, .050)], 'coxa', .035); p.gomo('canela', [(.135, .280, -.362, .044, .050), (.140, .190, -.385, .050, .052), (.142, .100, -.368, .048, .050)], 'canela', .015); pata(m, p, 'pe', .144, -.345, 1.10, la)
def couro(t): t.cor(PELO, luz=t.luz + .06); t.cor(LA, t.eh('corpo') & (t.y < .47), luz=t.luz * .6 + .28); t.cor(LA, t.eh('punho', 'canela') & (t.y > .115 + .030 * np.sin(t.x * 90 + t.z * 60)), luz=t.luz * .6 + .30); rosto(t); return t.img
p.faz(couro, [(L((0, .56, .72))[0][:3], .15, 3.0)])
# capuz de la facetado com aba em V e losango
X = lambda *q: L(q)[0][:3]
def cap(t): t.cor(LA, luz=t.luz * .62 + .28); marca(t, t.x, t.y - .800, .72, t.z > .45); remendo(t, t.z - .420, t.y - .770, .85, (abs(t.x) > .10)); return t.img
BO = [(0, .690, .632), (.050, .742, .600), (.110, .752, .545), (.150, .700, .470), (.160, .620, .420)]; M1 = [(0, .800, .600), (.062, .812, .565), (.125, .800, .495), (.176, .735, .400), (.182, .620, .360)]; M2 = [(0, .885, .480), (.080, .880, .450), (.150, .840, .390), (.196, .750, .310), (.196, .620, .290)]; M3 = [(0, .860, .330), (.090, .850, .300), (.160, .800, .260), (.196, .720, .220), (.190, .600, .220)]
chapa(m, 'cabeca', [BO, M1, M2, M3], .020, cap, (.3, .5, 1), True, 1.4)
# juba, lombo, barriga e pernas em flocos
for i, (c, r) in enumerate((((.150, .860, .330), .070), ((.205, .770, .300), .072), ((.225, .665, .310), .074), ((.200, .560, .330), .072), ((.130, .490, .390), .066), ((.080, .880, .270), .070), ((.170, .800, .200), .076), ((.210, .680, .200), .078))): tufo(m, 'cabeca', c, r, True, (1, .92, 1), i * 1.3)
for i, c in enumerate(((0, .900, .290), (0, .830, .190), (0, .455, .400))): tufo(m, 'cabeca', c, .074, False, (1, .9, 1), i)
for i, (o, c, r) in enumerate((('tronco', (.165, .560, .130), .084), ('tronco', (.140, .440, .160), .080), ('tronco', (.075, .390, .230), .070), ('tronco', (.130, .400, .010), .074), ('tronco', (.120, .425, -.110), .070), ('quadril', (.130, .560, -.300), .084), ('quadril', (.075, .640, -.290), .080), ('quadril', (.150, .470, -.240), .072), ('tronco', (.080, .660, .110), .078), ('braco', (.178, .450, .235), .074), ('coxa', (.160, .410, -.300), .080), ('coxa', (.120, .440, -.380), .066), ('antebraco', (.176, .285, .285), .056), ('antebraco', (.186, .195, .290), .054), ('canela', (.172, .285, -.375), .054), ('canela', (.180, .190, -.385), .052), ('antebraco', (.135, .180, .345), .040), ('canela', (.105, .200, -.425), .040))): tufo(m, o, c, r, True, (1, .9, 1), i * 1.7)
for c in ((0, .610, .020), (0, .625, -.150), (0, .360, .120), (0, .620, -.370), (0, .530, -.425), (0, .385, -.080)): tufo(m, 'tronco' if c[2] > -.3 else 'quadril', c, .080, False, (1.1, .8, 1), c[2] * 9)
def rem(t): t.cor(LA, luz=.8); remendo(t, (t.c - .5) * .10, (t.r - .5) * .10, .98); return t.img
for o, C, n in (('antebraco', (.226, .245, .315), (.8, 0, .6)), ('canela', (.224, .245, -.365), (.95, 0, .2))): relevo_ = V(*C); w = uni(V(*n)); u_ = uni(np.cross(V(0, 1, 0), w)); chapa(m, o, [[relevo_ + u_ * x + V(0, y, 0) for x in (-.042, .042)] for y in (.044, -.044)], .010, rem, tuple(w), True, 1.4)
# estandarte: varetas de ouro, pano com losango e leques
N = [V(.045, .800, -.130), V(.060, .745, .150), V(.215, .490, .070), V(.205, .570, -.120), V(.190, .640, -.270)]
def est(t): t.cor(LA, luz=t.luz * .5 + .42); d = abs(t.c - .5) / .30 + abs(t.r - .5) / .36; t.cor(VERM, (d < 1) & (d > .44), luz=t.luz * .5 + .38); t.cor(LA, t.u > .55, luz=.3); return t.img
g = lambda r, c: (N[0] * (1 - c) + N[1] * c) * (1 - r) + (N[3] * (1 - c) + N[2] * c) * r + V(.045, .030, 0) * np.sin(np.pi * r); chapa(m, 'tronco', [[g(r, c) for c in (0, .5, 1)] for r in (0, .33, .67, 1)], .012, est, (1, .6, 0), True, 1.4)
g2 = lambda r, c: (N[0] * (1 - r) + (N[4] * (1 - c) + N[3] * c) * r) + V(.030, .022, 0) * np.sin(np.pi * r); chapa(m, 'tronco', [[g2(r, c) + V(0, 0, -.001 * (1 - c)) for c in (0, .5, 1)] for r in (0, .5, 1)], .012, ve, (1, .6, 0), True)
friso(m, 'tronco', [g(r, 0) + V(.006, .006, 0) for r in (0, .33, .67, 1)], .0100, ou, True, 5); friso(m, 'tronco', [g(r, 1) + V(.006, .006, 0) for r in (0, .33, .67, 1)], .0100, ou, True, 5); friso(m, 'tronco', [N[4], N[3], N[2]], .0100, ou, True, 5); friso(m, 'tronco', N[:2], .0100, ou, True, 5); friso(m, 'tronco', [g2(r, 0) for r in (0, .5, 1)], .0090, ou, True, 5); [nozinho(m, 'tronco', q + V(.006, 0, 0), .034, (1, .4, 0), True) for q in N]
for q, w, h in ((N[4], .072, .170), (N[3], .078, .180), (N[2], .064, .180)): leque(m, 'fita', q + V(.018, -.010, 0), w, h)
# coleira e guizo
aro(m, 'cabeca', (0, .520, .395), .110, .085, .0150, ve, 12, (0, 1, .45)); G = V(0, .432, .520)
m.tubo('guizo', [(*(G + V(0, y, 0)), r, r) for y, r in ((.062, .012), (.052, .034), (.012, .052), (-.030, .062), (-.040, .050))], lambda t: t.cor(OURO, luz=t.luz * .6 + .28 - .3 * (abs(t.y - G[1] + .012) < .005)).img, 10, livre=True); bola(m, 'guizo', G - V(0, .052, 0), .020, ou); aro(m, 'guizo', G + V(0, .072, -.006), .017, .017, .0065, ou, 8, (1, 0, 0))
# cauda: la, pipas e nos
C = gira_y([(0, .700, -.330), (0, .765, -.440), (0, .720, -.540), (0, .590, -.610), (0, .450, -.640), (0, .345, -.640)], 22, -.330); Q = [V(*q) for q in C]
for n_, pai, i in (('cauda1', 'quadril', 0), ('cauda2', 'cauda1', 2), ('cauda3', 'cauda2', 4)): m.osso(n_, pai, Q[i])
friso(m, 'cauda1', Q[:3], .0110, ou, False, 5); friso(m, 'cauda2', Q[2:5], .0110, ou, False, 5); friso(m, 'cauda3', Q[4:], .0110, ou, False, 5)
for i, (q, r) in enumerate((((Q[0] + Q[1]) / 2, .074), (Q[1], .080), ((Q[1] + Q[2] * 2) / 3, .062))): tufo(m, 'cauda1', q, r, False, (1, .9, 1), i * 2)
tufo(m, 'cauda2', (Q[2] + Q[3]) / 2, .066, False, (1, 1.1, 1), 1.); [nozinho(m, o, Q[i], .034, (.9, .2, .3)) for i, o in ((0, 'cauda1'), (2, 'cauda2'), (3, 'cauda2'), (4, 'cauda3'), (5, 'cauda3'))]
pingente(m, 'cauda1', Q[2] + V(0, -.02, 0), .058, .190, (.9, 0, -.4)); pingente(m, 'cauda2', Q[3] - V(0, .015, 0), .070, .140, (.9, 0, .4)); pingente(m, 'cauda3', Q[5] - V(0, .015, 0), .088, .220, (.9, 0, .4))
orel = lambda x, z=0: par('orelha', x, 0, z); rab = lambda a, y=0: {'cauda1': (a, y, 0), 'cauda2': (a * .8, y, 0), 'cauda3': (a * .7, y, 0)}
def disfarce(Z, pn, P):                                                    # finge pastar, ergue o focinho, da o bote, morde e sacode a presa
    pasta = {**P((0, 0, .06, 0)), 'baixa': .14, 'quadril': (6, 0, 0), 'tronco': (6, 0, 0), 'cabeca': (34, 0, 0), **orel(-6, 4), **rab(12), 'guizo': (-20, 0, 0)}
    vira_ = {**pasta, 'cabeca': (12, 0, 0), 'baixa': .20, **orel(12)}
    fundo = {**P((.03, 0, .16, 0), (.03, 0, .16, 0), (.04, 0, .16, 0), (.04, 0, .06, 0)), 'pos': (0, 0, -.16 * pn.L), 'baixa': .36, 'quadril': (4, 0, 0), 'tronco': (4, 0, 0), 'cabeca': (-10, 0, 0), **orel(-30), **rab(18), 'guizo': (14, 0, 0)}
    voa = {**P((.0, .56, .80, 24), (.0, .46, .72, 24), (.03, 0, -.52, 42)), 'baixa': .04, 'leva': .24, 'quadril': (-16, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (-6, 0, 0), **orel(-30), **rab(-16), 'guizo': (30, 0, 0)}
    morde = {**P((.02, 0, .74, 0), (.02, 0, .60, 0), (.05, 0, -.50, 30)), 'baixa': .32, 'leva': .34, 'quadril': (10, 0, 0), 'tronco': (10, 0, 0), 'cabeca': (22, 0, 0), **orel(-10), **rab(-26), 'guizo': (-24, 0, 0)}
    sac = lambda s: {**morde, 'tronco': (8, 7 * s, 0), 'cabeca': (10, 24 * s, 20 * s), **rab(-8, -12 * s), 'guizo': (0, 0, 30 * s)}
    return cena((0, Z), (.14, pasta), (.23, vira_), (.34, fundo), (.44, voa, 'cai'), (.50, morde, 'bate'), (.58, sac(1), 'bate'), (.66, sac(-1), 'bate'), (.73, sac(.5)), (.87, {**P((.02, .08, .26, 10), (.02, 0, .20, 0), (.02, 0, -.06, 0)), 'baixa': .14, 'leva': .10}), (1, Z))
ronda = marcha4(.92, (.34, .26), .62, 0, 28, 40, .0, (.25, .75, .5, 0), (.09, .03), (2, 1), (4, 7), (3, 4), (6, 4), lambda u: {**orel(-4 + 4 * np.cos(2 * u(-.2))), 'cauda1': (4 * np.cos(2 * u(-.1)), 7 * np.sin(u()), 0), 'cauda2': (6 * np.cos(2 * u(-.2)), 9 * np.sin(u(-.1)), 0), 'cauda3': (8 * np.cos(2 * u(-.3)), 12 * np.sin(u(-.2)), 0), 'guizo': (10 * np.cos(2 * u(-.15)), 0, 8 * np.sin(u())), **par('fita', 0, 0, 5 + 5 * np.cos(2 * u(-.15)))})
anima_quadrupede(m, 24, nuca=.7, cenas=dict(ataque=disfarce, andar=ronda), tempos=dict(ataque=1.8, andar=1.05), mexe={'guizo': (4, 0, 5), 'fita': (0, 0, 3)})
if __name__ == '__main__': salva(m, __file__)
