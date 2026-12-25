"""093 Etrusvara: lanceiro lobo esguio, peitoral roxo, membranas nos ombros e lanca com estandarte."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from etrusco import *

from cenas import *
MAD = rampa('7c5830', 'c09058', 'ecc48c', 'fce4b8'); md = liso(MAD, .10)
m = Mascote('Etrusvara', (1024, 512), 6200)
bipede(m, (0, .495, 0), (0, .540, 0), (0, .765, .005), (.128, .700, -.005), (.172, .565, -.015), (.186, .435, .010), (.058, .470, 0), (.088, .295, .015), (.104, .110, -.020))
m.osso('orelha', 'cabeca', (.052, .905, .06), True); m.osso('vela', 'tronco', (.080, .700, -.050), True); m.osso('lanca', 'mao_D', (-.190, .392, .022))
# ---- cabeca de lobo adulto: menor, focinho longo, olhar fechado
cabeca(m, .34, .72, 1.45, (.044, .036)); orelha(m, alto=1.22); juba(m, itens=[(c, a, tuple(V(*a) + (V(*b) - V(*a)) * 1.12), r, p) for c, a, b, r, p in JUBA] + [(CREM, (.060, .640, .090), (.110, .520, .070), .044, True), (CREM, (0, .640, .150), (0, .480, .165), .050, False)]); [aumenta(m, o, .64, (0, .640, .100), (0, .775, .020), True) for o in ('cabeca', 'orelha')]
m.tubo('tronco', [(0, .800, .000, .040, .044), (0, .745, -.004, .046, .048), (0, .700, -.004, .070, .056)], lambda t: (t.cor(VERDE, luz=t.luz * .5 + .30), t.cor(CREM, t.u < .36, luz=t.luz * .4 + .46), t.img)[-1], 9, tampa=False)
# ---- tronco: peitoral roxo de debrum pessego, barriga creme
def tor(t): t.cor(VERDE, luz=t.luz * .55 + .28); t.cor(CREM, (t.z > 0) & (abs(t.x) < .046), luz=t.luz * .4 + .46); return t.img
m.tubo('tronco', [(0, .735, -.004, .070, .050), (0, .700, -.004, .112, .066), (0, .640, .0, .100, .070), (0, .580, .0, .072, .056), (0, .525, .0, .064, .054)], tor, 11)
PEI = [[(0, .690, .078), (.040, .722, .066), (.082, .738, .036), (.112, .728, -.004)], [(0, .650, .096), (.054, .665, .086), (.104, .670, .050), (.122, .670, -.004)], [(0, .612, .092), (.052, .595, .080), (.092, .600, .046), (.106, .612, -.004)]]
def pl(t): t.cor(ROXO, luz=t.luz * .5 + .34); t.cor(ROXO, (t.c < .02), luz=.9); return t.img
chapa(m, 'tronco', PEI, .012, pl); friso(m, 'tronco', PEI[0], .0095, ps, True, 5); friso(m, 'tronco', PEI[2], .0095, ps, True, 5)
COS = [[(0, .735, -.060), (.050, .735, -.056), (.108, .725, -.010)], [(0, .670, -.078), (.056, .670, -.070), (.118, .668, -.008)], [(0, .620, -.072), (.050, .610, -.064), (.104, .612, -.008)]]; chapa(m, 'tronco', COS, .012, pl, (0, 0, -1)); friso(m, 'tronco', COS[2], .0085, ps, True, 4)
# ombreiras redondas com debrum e rebite
OM = [[(.078, .745, .046), (.092, .768, -.002), (.078, .745, -.050)], [(.128, .748, .060), (.146, .772, -.002), (.128, .748, -.066)], [(.172, .710, .054), (.192, .722, -.002), (.172, .710, -.060)], [(.186, .668, .042), (.204, .668, -.002), (.186, .668, -.048)]]
chapa(m, 'braco', OM, .012, pl, (.6, 1, 0)); friso(m, 'braco', [OM[0][0], OM[1][0], OM[2][0], *OM[3], OM[2][2], OM[1][2], OM[0][2]], .0100, ps, True, 5); bola(m, 'braco', (.102, .735, .062), .014, ps, True, 6)
# ---- bracos verdes com chama creme e cotovelo em ponta
def bra(t): t.cor(VERDE, luz=t.luz * .55 + .28); t.cor(CREM, (t.u > .22) & (t.u < .22 + .34 * np.sin(np.clip(t.v * 1.1, 0, 1) * np.pi)), luz=.74); return t.img
m.tubo('braco', [(.124, .725, -.004, .042, .046), (.146, .655, -.010, .042, .045), (.162, .600, -.014, .034, .037), (.172, .560, -.015, .031, .033)], bra, 8, par=True, tampa=False); m.tubo('antebraco', [(.170, .580, -.016, .033, .036), (.178, .520, -.006, .036, .038), (.184, .460, .006, .024, .026), (.186, .432, .010, .023, .025)], bra, 8, par=True, tampa=False); mecha(m, 'antebraco', (.176, .575, -.030), (.192, .580, -.060), (.196, .625, -.085), .024, vd, True, .6); mecha(m, 'antebraco', (.186, .500, -.010), (.206, .495, -.030), (.216, .535, -.045), .018, cr, True, .5)
m.tubo('mao', [(.186, .442, .010, .024, .028), (.190, .412, .016, .034, .038), (.191, .375, .022, .032, .036), (.188, .352, .022, .018, .022)], cr, 8, par=True)
for k in range(4): bola(m, 'mao', (.180, .412 - .015 * k, .048 - .003 * abs(k - 1.5)), .0115, cr, True, 5)
# ---- quadril e pernas
def qua(t): t.cor(VERDE, luz=t.luz * .55 + .28); t.cor(CREM, (t.z > 0) & (abs(t.x) < np.interp(t.y, [.41, .54], [.0, .056])), luz=t.luz * .4 + .46); return t.img
m.tubo('quadril', [(0, .560, 0, .062, .052), (0, .510, 0, .080, .062), (0, .465, 0, .086, .068), (0, .420, 0, .056, .052), (0, .400, 0, .02, .02)], qua, 10)
def cx(t): t.cor(VERDE, luz=t.luz * .55 + .28); t.cor(CREM, abs(t.u - .30) < .17 * np.sin(np.clip((t.v - .10) / .8, 0, 1) * np.pi), luz=.74); return t.img
m.tubo('coxa', [(.050, .490, 0, .052, .064), (.068, .425, .004, .062, .072), (.080, .350, .012, .048, .054), (.088, .290, .016, .036, .040)], cx, 9, par=True, tampa=False); m.tubo('canela', [(.088, .315, .015, .037, .042), (.095, .250, .002, .042, .048), (.100, .190, -.012, .032, .036), (.104, .095, -.020, .030, .034)], lambda t: (t.cor(VERDE, luz=t.luz * .55 + .28), t.cor(CREM, t.y < .12, luz=.7), t.img)[-1], 8, par=True, tampa=False)
braceleta(m, 'canela', (.100, .205, -.010), (.104, .110, -.018), .046, .043, .010, lambda t: t.cor(ROXO, luz=t.luz * .5 + .36).img); braceleta(m, 'canela', (.100, .222, -.008), (.100, .198, -.010), .049, .049, .010, ps); braceleta(m, 'canela', (.104, .116, -.018), (.104, .094, -.019), .046, .046, .010, ps)
m.tubo('pe', [(.105, .036, -.065, .034, .032), (.107, .058, -.020, .044, .054), (.110, .040, .040, .052, .036)], cr, 8, (0, 1, 0), True)
for d in (-1, 0, 1): m.tubo('pe', [(.110 + d * .030, .032, .020, .020, .028), (.112 + d * .036, .033, .072 - abs(d) * .010, .020, .029), (.112 + d * .037, .022, .092 - abs(d) * .012, .011, .016)], cr, 6, (0, 1, 0), True); m.tubo('pe', [(.112 + d * .036, .030, .078 - abs(d) * .010, .0115, .0125), (.113 + d * .038, .008, .118 - abs(d) * .012, 0, 0)], rx, 4, (0, 1, 0), True, tampa=False)
# ---- membranas nos ombros
A, B, C, D = V(.085, .715, -.055), V(.225, .765, -.130), V(.345, .560, -.200), V(.070, .610, -.062)
def ve(t): t.cor(VERDE, luz=.48); t.cor(CREM, abs(t.c - .55 + .35 * (t.r - .5)) < .10, luz=.72); return t.img
chapa(m, 'vela', [[A, B], [A + (D - A) * .4, B + (C - B) * .35 + V(-.030, 0, .008)], [A + (D - A) * .8, B + (C - B) * .72 + V(-.045, .012, .010)], [D, C + V(-.012, .004, 0)]][:0] or [[A, (A + B) / 2, B], [A + (D - A) * .55, V(.160, .672, -.105), V(.262, .665, -.155)], [D, V(.180, .628, -.120), C]], .009, ve, (0, 0, 1), True, 1.1)
friso(m, 'vela', [A, B], .0105, md, True, 5); friso(m, 'vela', [B, C], .0095, md, True, 5); friso(m, 'vela', [D, V(.180, .628, -.120), C], .0085, ps, True, 4); [bola(m, 'vela', p, .0175, md, True, 6) for p in (B, C)]
# ---- cauda trancada
Q = [(0, .470, -.060), (.010, .400, -.135), (.045, .330, -.175), (.100, .285, -.180), (.150, .285, -.170)]; m.osso('cauda1', 'quadril', Q[0]); m.osso('cauda2', 'cauda1', Q[2]); m.osso('fita1', 'cauda2', Q[4]); tranca(m, 'cauda1', Q[:3], .030, rx, .034); tranca(m, 'cauda2', Q[2:], .028, rx, .034); bola(m, 'fita1', Q[4], .028, ps, n=7)
def fo(t): t.cor(VERDE, luz=.42 + .24 * (t.c < .5)); t.cor(CREM, abs(t.c - .5) < .05, luz=.7); return t.img
for dy, z in ((.050, 0), (-.110, .02)): lamina(m, 'fita1', [(.155, .285, -.170, .008), (.215, .285 + dy * .5, -.175 - z, .036), (.285, .285 + dy, -.185 - z, .034), (.355, .285 + dy * 1.25, -.195 - z, .003)], .009, fo, (0, .25, 1), .010, False)
# ---- lanca (repouso apontada para +z)
H = V(-.190, .392, .022); P = lambda z, x=0., y=0.: tuple(H + V(x, y, z))
m.tubo('lanca', [(*P(-.260), .0115, .0115), (*P(.560), .0115, .0115)], lambda t: (t.cor(MAD, luz=t.luz * .5 + .36), t.cor(MAD, (abs((t.v * 9) % 1 - .5) < .05), luz=.1), t.img)[-1], 6, (0, 1, 0), livre=True)
for z, r in ((-.262, .022), (-.215, .0165), (.120, .0155), (.330, .0155), (.548, .024), (.420, .0165)): m.tubo('lanca', [(*P(z - .012), r * .8, r * .8), (*P(z), r, r), (*P(z + .012), r * .8, r * .8)], ps if z > .3 or z < -.2 else md, 7, (0, 1, 0), livre=True)
def lam(t): t.cor(CREM, luz=.86 - .30 * (t.p[..., 1] < H[1]) - .1 * (abs(t.x - H[0]) > .012)); return t.img
m.tubo('lanca', [(*P(.550), .010, .014), (*P(.610), .016, .046), (*P(.655), .014, .040), (*P(.780), 0, 0)], lam, 4, (0, 1, 0), livre=True, dens=1.4, tampa=False)
E1, E2, E3 = V(*P(.535)), V(*P(.400)), V(*P(.450, 0, -.110)); chapa(m, 'lanca', [[E1, (E1 + E2) / 2, E2], [E1 + (E3 - E1) * .6, (E1 + E2 + E3) / 3 + V(0, -.02, 0), E2 + (E3 - E2) * .6], [E3 + V(0, .012, .010), E3 + V(0, .010, 0), E3 + V(0, .012, -.010)]], .008, lambda t: (t.cor(VERDE, luz=.55), t.cor(CREM, abs(t.c - .5) < .10, luz=.72), t.img)[-1], (1, 0, 0), False); friso(m, 'lanca', [E1, E3, E2], .0075, md, False, 4); bola(m, 'lanca', E3, .0135, md, n=6)
FIO = (0, 0, 1)
def guarda(f=0): return empunha(m, {}, (.36, -.92, .12), (-.20, -.62, .74), (-.62, .66, .30), (.46, -.82, .30), (-.62, .42, .62), 'lanca', FIO)
ar = lambda corpo, cD, fD, r, cE, fE: empunha(m, corpo, cD, fD, r, cE, fE, 'lanca', FIO)
rabo = lambda a, y=0: {'cauda1': (a, y, 0), 'cauda2': (a * .5, y, 0)}
def lancada(Z, pn):                                                        # as seis poses de dex/pranchas/093_ataque.png
    Z = {**Z, **guarda()}
    arma = ar({**pes((.10, 0, .46, 0), (.13, 0, -.46, 14)), 'baixa': .42, 'leva': -.05, 'quadril': (4, -16, 0), 'tronco': (12, -26, 0), 'cabeca': (-12, 38, 0), **rabo(-6)}, (.40, -.72, -.50), (.10, -.35, .92), (0, .0, 1), (.10, -.62, .78), (-.35, -.05, .94))
    fundo = {**arma, 'baixa': .46, 'leva': -.08}
    passo = ar({**pes((.08, .24, .66, -12), (.12, 0, -.46, 26)), 'baixa': .18, 'leva': .03, 'quadril': (2, -8, 0), 'tronco': (8, -16, 0), 'cabeca': (-8, 22, 0), **rabo(8)}, (.38, -.80, -.25), (.10, -.25, .96), (0, .02, 1), (.10, -.55, .84), (-.30, .02, .95))
    crava = ar({**pes((.10, 0, .92, 0), (.14, 0, -.92, 38)), 'baixa': .47, 'leva': .17, 'quadril': (4, 16, 0), 'tronco': (16, 26, 0), 'cabeca': (-18, -40, 0), **rabo(24)}, (.02, .02, 1), (0, .0, 1), (0, .02, 1), (.60, -.30, -.70), (.50, -.20, -.80))
    ergue = ar({**pes((.08, 0, .40, 0), (.10, 0, -.42, 18)), 'baixa': .12, 'leva': .06, 'quadril': (-2, 6, 0), 'tronco': (-6, 12, 0), 'cabeca': (2, -16, 0), **rabo(-4)}, (.20, .30, .92), (.05, .68, .72), (.02, .74, .66), (.55, -.70, -.15), (.40, -.50, .60))
    return cena((0, Z), (.18, arma), (.29, fundo), (.38, passo, 'cai'), (.46, crava, 'bate'), (.56, {**crava, 'baixa': .49}), (.70, ergue), (.78, ergue), (1, Z))
susto = cena((0, guarda()), (.13, ar({}, (.8, -.3, .4), (.5, .1, .8), (-.7, .6, .3), (.8, -.3, .5), (.4, .3, .8)), 'bate'), (.44, ar({}, (.45, -.85, .2), (-.1, -.6, .8), (-.6, .5, .6), (.5, -.75, .4), (-.4, .1, .85))), (1, guarda()))
cede = cena((0, guarda()), (.09, ar({}, (.8, -.3, .4), (.5, .1, .8), (-.7, .6, .3), (.8, -.3, .5), (.4, .3, .8)), 'bate'), (.42, ar({}, (.40, -.45, .80), (.05, -.10, .99), (0, 1, .02), (.35, -.90, .25), (-.10, -.80, .60)), 'cai'), (1, ar({}, (.40, -.45, .80), (.05, -.10, .99), (0, 1, .02), (.35, -.90, .25), (-.10, -.80, .60))))
vence = lambda f: ar({}, (.60, .66, .15), (.15, .98, .10), (-.20, .96, .18), (.80, .30, .25), (.35, .92, .15))
ronda = marcha(m, .98, .34, .58, 10, 36, 28, .0, (.10, .05), 7, (8, 12), (4, 4), -8, 1.5, lambda c: {'E': ((.46, -.82, .30), (-.62, .42, .62)), 'D': ((.36, -.92, .12 - .06 * c), (-.20, -.62, .74), 'lanca', FIO, (.42, .66, .60 + .06 * c))}, lambda c, s, t: rabo(10 + 3 * np.cos(4 * np.pi * t), 9 * s))      # dex/pranchas/093_andar.png
anima_bipede(m, ((.36, -.92, .12), (-.10, -.70, .7)), 'garra', 'joelho', passo=26, cenas=dict(ataque=lancada, andar=ronda), tempos=dict(ataque=1.7, andar=1.0), troca=dict(espera=guarda, dano=susto, queda=cede, vitoria=vence), mexe={'vela': (3, 0, 3)})
if __name__ == '__main__': salva(m, __file__)
