"""164 Rabbitknight: coelho cavaleiro de couraca verde-agua com fios de ouro, orelhas de pipa, torso em V, coxas largas, luvas de boxe enormes e rabiola de lacos."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from feras import olho_pele, orla
from couraca import veste, cupula, sino
from pipa import laco_fita
from corpos import *
from cenas import *
from pele import Pele

CREM, AGUA, OURO, TERRA, TINTA = rampa('b8946c', 'dcbc94', 'feeccc', 'fff8e8'), rampa('08646a', '0a8c90', '14b4b8', '58d8d4'), rampa('9c6814', 'd49c28', 'f8bc34', 'ffe080'), rampa('4c300c', '7c5424'), rampa('0c1824'); AZ = rampa('0c1c2c', '1c3850', '34587c'); cr, ag, ou = liso(CREM, .10), liso(AGUA, .10), liso(OURO, .10)
m = Mascote('Rabbitknight', (1024, 1024), 12000)
bipede(m, (0, .300, 0), (0, .360, 0), (0, .548, .024), (.158, .498, .000), (.262, .440, .010), (.336, .376, .030), (.092, .285, .0), (.160, .168, .025), (.186, .086, -.015)); m.osso('orelha', 'cabeca', (.070, .690, -.010), True)
p = Pele(m, 3400, .0112, .022); H = (0, 1, 0); KH = 1.10; hp = lambda x, y, z, *r: (x * KH, (y - .6) * KH + .572, z * KH + .004, *[q * KH for q in r]); ho = lambda *P: [hp(*q) for q in P]
# torso em V: peito largo, cintura marcada; coxas enormes de agachado, canela curta, pata comprida
p.gomo('tronco', [(0, .245, .0, .098, .092), (0, .290, .0, .128, .106), (0, .338, .0, .112, .096), (0, .398, .005, .132, .108), (0, .458, .010, .164, .126), (0, .512, .004, .150, .112), (0, .556, .010, .095, .085), (0, .595, .018, .070, .070)], [('quadril', 0), ('tronco', 2), ('cabeca', 6)])
p.gomo('braco', [(.146, .500, .0, .066, .070), (.208, .470, .004, .080, .082), (.258, .442, .010, .068, .070)], 'braco', .02); p.gomo('punho', [(.262, .440, .010, .064, .066), (.318, .392, .025, .070, .072)], 'antebraco', .01)
PU, EI = V(.336, .376, .030), uni(V(.074, -.064, .020)); LU = lambda s, y=0., z=0.: tuple(PU + EI * s + V(0, y, z))
p.gomo('luva', [(*LU(-.004), .080, .082), (*LU(.040), .108, .112), (*LU(.095), .116, .120), (*LU(.140), .094, .098), (*LU(.168), .058, .062)], 'mao', .01); p.gomo('polegar', [(*LU(.034, -.052, .074), .036), (*LU(.095, -.040, .098), .034)], 'mao', .012)
p.gomo('coxa', [(.090, .290, .0, .092, .096), (.138, .232, .012, .108, .114), (.164, .172, .020, .082, .088)], 'coxa', .03); p.gomo('canela', [(.164, .165, .020, .078, .082), (.186, .092, -.012, .064, .070)], 'canela', .014)
p.gomo('pe', [(.188, .050, -.080, .068, .048), (.192, .062, .0, .094, .062), (.198, .050, .065, .108, .048)], 'pe', .02, frente=H); [p.gomo('dedo', [(.200 + d * .068, .044, .085, .043, .043), (.204 + d * .074, .036, .160 - abs(d) * .020, .037, .036)], 'pe', .006, frente=H) for d in (-1, 0, 1)]
# cabeca em cunha: topete alto atras, testa que desce reta ate o nariz, bochechas em ponta
p.gomo('cabeca', ho((0, .668, -.040, .088, .074), (0, .670, .015, .108, .082), (0, .648, .075, .098, .066), (0, .620, .130, .064, .042), (0, .606, .168, .028, .022)), 'cabeca', .02, frente=H, quad=2.4, ponta=.5); p.gomo('testa', ho((0, .752, -.012, .026, .040), (0, .728, .040, .030, .036), (0, .690, .096, .022, .022)), 'cabeca', .025)
p.gomo('cenho', ho((.016, .664, .130, .010), (.050, .688, .104, .015), (.088, .712, .060, .014)), 'cabeca', .012); p.gomo('orbita', ho((.036, .650, .130, .011), (.072, .660, .098, .013)), 'cabeca', .010, cava=True)
p.gomo('bochecha', ho((.088, .668, .030, .040, .034), (.130, .676, -.010, .026, .022), (.182, .690, -.058, .002, .002)), 'cabeca', .018); p.gomo('bochecha', ho((.086, .626, .030, .036, .034), (.122, .618, -.004, .022, .020), (.164, .612, -.040, .002, .002)), 'cabeca', .014)
def couro(t):
    a, y, z = abs(t.x), t.y, t.z; lz = t.luz; t.cor(CREM, luz=lz * .58 + .36); c = t.eh('cabeca', 'testa', 'cenho', 'orbita', 'bochecha'); ha, hy, hz = a / KH, (y - .572) / KH + .6, (z - .004) / KH; f = c & (hz > .0); t.cor(AGUA, c & (t.n[..., 1] > -.25) & (ha < .034 - .28 * np.clip(hz - .05, 0, .12)) & (hy > .660) & (hz > -.09), luz=lz * .6 + .32)
    giro = np.arctan2(t.n[..., 0] * np.sign(t.x), t.n[..., 2]); t.cor(AGUA, t.eh('coxa', 'canela') & (abs(giro - .95 - 5 * (y - .20)) < .46 * np.clip(1 - abs(y - .198) / .082, 0, 1) ** .7), luz=lz * .6 + .28)      # meia-lua verde na frente de fora da coxa
    g = t.eh('luva', 'polegar'); q = (a - PU[0]) * EI[0] + (y - PU[1]) * EI[1] + (z - PU[2]) * EI[2] + .42 * (y - PU[1] + .07) * .8 + .20 * (z - .05); t.cor(AGUA, g & ((q < .062) | (q > .132)), luz=lz * .6 + .30); t.cor(CREM, g & (q >= .062) & (q <= .132), luz=lz * .5 + .44); t.cor(CREM, t.eh('dedo') & (y < .080) & (abs(abs(a - .200) - .036) < .0048) & (z > .08), luz=.05)
    o = f & (hz > .03); t.cor(TINTA, o & poli(ha, hy, [(.016, .640), (.050, .668), (.104, .702), (.098, .672), (.084, .642), (.060, .624), (.034, .624)]), luz=0.); w = o & poli(ha, hy, [(.024, .641), (.050, .661), (.092, .689), (.087, .656), (.063, .631), (.036, .629)]); t.cor(CREM, w, luz=1.); t.cor(AZ, w & (((ha - .050) / .0150) ** 2 + ((hy - .645) / .021) ** 2 < 1), luz=.35); t.cor(TINTA, w & (((ha - .051) / .0070) ** 2 + ((hy - .649) / .011) ** 2 < 1), luz=0.); t.cor(CREM, w & (((ha - .058) / .0045) ** 2 + ((hy - .658) / .0045) ** 2 < 1), luz=1.)
    t.cor(TERRA, c & (hz > .166) & (ha < .015 - .3 * abs(hy - .614)) & (hy > .600), luz=.45); return t.img
p.faz(couro, [((0, .630, .09), .11, 3.0)])
# orelhas de pipa: varetas e bolas de ouro, pano verde e creme
E = lambda x, y, z: V(*hp(x, y, z)); b0, b1, i_, o_, tp = E(.040, .715, .005), E(.106, .690, -.010), E(.046, .845, -.040), E(.196, .800, -.115), E(.156, .985, -.150)
def vela(t): t.cor(AGUA, luz=t.luz * .45 + .36 + .12 * (t.c < .5)); t.cor(CREM, (t.r < .58 - .16 * np.sin(np.pi * t.c)) & (t.c > .24), luz=t.luz * .4 + .50); return t.img
mx = lambda a, b, f: a + (b - a) * f; J = lambda f, a, b: mx(a, b, f) + V(0, .0, -.022) * np.sin(np.pi * f)
chapa(m, 'orelha', [[J(f, b0, b1) for f in (0, .5, 1)], [J(f, mx(b0, i_, .5), mx(b1, o_, .5)) for f in (0, .5, 1)], [J(f, i_, o_) for f in (0, .5, 1)], [J(f, mx(i_, tp, .55), mx(o_, tp, .55)) for f in (0, .5, 1)], [tp, tp, tp]], .010, vela, (.2, 0, 1), True, 1.6)
friso(m, 'orelha', [b0, i_, tp, o_, b1], .0145, ou, True, 6); [bola(m, 'orelha', q, r, ou, True, 9) for q, r in ((i_, .0270), (o_, .0270), (tp, .0310))]
# elmo: viseira de ouro em bico, com duas janelas fundas de cada lado
def boc(t):
    t.cor(OURO, luz=t.luz * .45 + .44)
    for c0, c1 in ((.06, .44), (.54, .90)): j = (t.c > c0) & (t.c < c1) & (t.r > .24) & (t.r < .74) & (t.u < .6); t.cor(OURO, j, luz=.16); t.cor(OURO, j & (t.r < .34), luz=.02)
    return t.img
chapa(m, 'cabeca', [ho((0, .604, .196), (.036, .612, .176), (.078, .628, .122), (.118, .650, .040)), ho((0, .566, .194), (.044, .572, .172), (.090, .586, .114), (.120, .606, .030)), ho((0, .530, .160), (.040, .534, .142), (.080, .546, .092), (.104, .566, .020))], .014, boc, (.3, 0, 1), True, 1.8)
# gola em degraus: ouro, verde, ouro
gola = lambda t: (t.cor(AGUA, luz=t.luz * .55 + .32), t.cor(OURO, (t.r < .24) | (t.r > .74), luz=t.luz * .45 + .44), t.img)[-1]
sino(m, 'tronco', [(0, .574, .010, .100, .096), (0, .556, .010, .122, .110), (0, .530, .008, .150, .128), (0, .512, .006, .166, .138, -.012)], .016, gola, (-178, 182), 16, False, (0, 0, 1))
# couraca verde com faixas de ouro, losango grande, cinta em ponta
def peito(t):
    t.cor(AGUA, luz=t.luz * .55 + .32)
    for r0, r1 in ((.27, .33), (.60, .66), (.95, 1.01)): t.cor(OURO, (t.r > r0) & (t.r < r1), luz=t.luz * .45 + .44)
    return t.img
fr = [[(0, y, .1), (.06, y, .09), (.112, y, .05), (.150, y + .002, .0)] for y in (.522, .492, .462, .430, .398, .366)]
veste(m, p, 'tronco', fr, lambda r, c: .016 + .018 * np.sin(np.pi * min(1, r * 1.5)) * (1 - c), .016, peito); veste(m, p, 'tronco', [[(x, y, -z) for x, y, z in l] for l in fr], .014, .016, peito, (0, 0, -1))
for k, c, z in ((1., OURO, .0), (.68, CREM, .013)): lamina(m, 'tronco', [(0, .462 + .076 * k, .152 + z, .002), (0, .462, .176 + z, .056 * k), (0, .462 - .080 * k, .148 + z, .002)], .014, liso(c, .16), (0, 0, 1), .016, False)
cin = lambda t: (t.cor(AGUA, luz=t.luz * .55 + .32), t.cor(OURO, (t.r < .20) | (t.r > .66), luz=t.luz * .45 + .44), t.img)[-1]
sino(m, 'quadril', [(0, .366, .004, .132, .114), (0, .338, .004, .138, .120), (0, .304, .004, .156, .134, -.050)], .016, cin, (-178, 182), 18, False, (0, 0, 1))
# ombreiras largas em duas laminas com aba para fora; canhao da luva: verde entre dois aros grossos de ouro
omb = lambda t: (t.cor(AGUA, luz=t.luz * .55 + .32), t.cor(OURO, (t.r > .74) | (t.c < .10) | (t.c > .90), luz=t.luz * .45 + .44), t.img)[-1]
chapa(m, 'braco', cupula((.198, .478, .0), (.130, .104, .124), (-4, 66), (-80, 80), 4, 7, .20, .006), .018, omb, (.6, 1, 0), True, 1.2); chapa(m, 'braco', cupula((.162, .500, .0), (.108, .100, .124), (-22, 62), (-80, 80), 4, 7, .14, .004), .018, omb, (.6, 1, 0), True, 1.2)
u = uni(np.cross(EI, V(0, 0, 1))); v = np.cross(EI, u); th = np.linspace(0, 2 * np.pi, 15); ani = lambda s, r: [V(*LU(s)) + (u * np.cos(h) + v * np.sin(h)) * r for h in th]
m.tubo('antebraco', [(*LU(-.066), .082, .082), (*LU(-.036), .092, .092), (*LU(-.006), .094, .094)], ag, 12, (0, 0, 1), par=True, tang=[EI] * 3, corte=[v] * 3)
for s_, r, w in ((-.066, .084, .0190), (-.004, .096, .0215)): friso(m, 'antebraco', ani(s_, r), w, ou, True, 6)
for h in range(3, 14, 7): friso(m, 'antebraco', [V(*LU(q)) + (u * np.cos(th[h]) + v * np.sin(th[h])) * .095 for q in (-.062, -.034, -.006)], .0105, ou, True, 4)
# rabiola do lado direito, com tres lacos virados para a camera
R = [V(0, .285, -.095), V(-.070, .232, -.175), V(-.150, .240, -.215), V(-.205, .300, -.225), V(-.215, .385, -.225), V(-.205, .465, -.220), V(-.195, .545, -.215)]; ks = (0, 2, 4, 6)
for i, (a, b) in enumerate(zip(ks, ks[1:])): m.osso(f'cauda{i + 1}', 'quadril' if i == 0 else f'cauda{i}', R[a]); friso(m, f'cauda{i + 1}', R[a:b + 1], .0165, ou, False, 6)
for o, q, k in (('cauda2', R[3], .080), ('cauda3', R[4] + V(0, .035, 0), .080), ('cauda3', R[6], .086)): laco_fita(m, o, q, (.80, 0, .60), (0, 1, 0), k, ou); bola(m, o, q, k * .30, ou, n=8)
ar = lambda corpo, cE, fE, cD, fD: mira(m, mira(m, corpo, 'E', cE, fE), 'D', cD, fD); rab = lambda a, y=0: {'cauda1': (a, y, 0), 'cauda2': (a * .5, y, 0)}
def guarda(f=0): return ar({**pes((.17, 0, .15, 0), (.17, 0, -.12, 0)), 'baixa': .13 + .02 * onda(f), 'quadril': (0, -14, 0), 'tronco': (6, -8, 0), 'cabeca': (-4, 20, 0)}, (.86, -.42, .28), (.30, .90, .26), (.84, -.52, .14), (.10, -.62, .78))      # luva esquerda alta ao lado do rosto, direita baixa na frente do quadril
def direto(Z, pn):                                                         # guarda baixa, direto de esquerda, gira o quadril e entra o cruzado; volta com a guarda alta. As orelhas nao se mexem
    Z = {**Z, **guarda()}; carga = ar({**pes((.12, 0, .24, 0), (.14, 0, -.30, 12)), 'baixa': .34, 'leva': -.02, 'quadril': (4, -22, 0), 'tronco': (12, -20, 0), 'cabeca': (-14, 40, 0), **rab(-12)}, (.55, -.60, .58), (-.20, .55, .80), (.78, -.42, -.46), (.10, .40, .92))
    jab = ar({**pes((.10, 0, .44, 0), (.14, 0, -.30, 22)), 'baixa': .26, 'leva': .06, 'quadril': (2, -30, 0), 'tronco': (8, -30, 0), 'cabeca': (-8, 58, 0), **rab(8, 8)}, (.10, .02, 1), (.0, .05, 1), (.72, -.60, -.35), (-.05, .55, .83)); arma = ar({**pes((.10, 0, .44, 0), (.14, 0, -.32, 18)), 'baixa': .36, 'leva': .06, 'quadril': (4, -26, 0), 'tronco': (12, -34, 0), 'cabeca': (-12, 58, 0), **rab(-8, 12)}, (.60, -.62, .50), (-.30, .60, .74), (.80, -.20, -.56), (.45, .30, .84))
    cruza = ar({**pes((.10, 0, .52, 0), (.10, 0, -.44, 40)), 'baixa': .32, 'leva': .16, 'quadril': (6, 26, 0), 'tronco': (12, 34, 0), 'cabeca': (-12, -58, 0), **rab(20, -20)}, (.72, -.62, -.30), (-.10, .62, .78), (.06, .06, 1), (-.10, .08, 1)); alto = ar({**pes((.10, 0, .30, 0), (.10, 0, -.10, 0)), 'baixa': .16, 'leva': .08, 'quadril': (0, -4, 0), 'tronco': (2, -4, 0), 'cabeca': (-4, 8, 0), **rab(2)}, (.55, -.45, .70), (-.18, .90, .40), (.55, -.45, .70), (-.18, .90, .40))
    return cena((0, Z), (.17, carga), (.23, {**carga, 'baixa': .38}), (.30, jab, 'bate'), (.36, jab), (.46, arma), (.51, {**arma, 'baixa': .40}), (.59, cruza, 'cai'), (.69, {**cruza, 'baixa': .36}), (.83, alto), (.89, alto), (1, Z))
susto = cena((0, guarda()), (.13, ar({}, (.7, -.3, .6), (-.3, .8, .5), (.7, -.3, .6), (-.3, .8, .5)), 'bate'), (.45, guarda()), (1, guarda())); mole = ar({}, (.55, -.80, .25), (.20, -.80, .56), (.55, -.80, .25), (.20, -.80, .56)); cede = cena((0, guarda()), (.09, ar({}, (.8, -.1, .4), (.4, .6, .6), (.8, -.1, .4), (.4, .6, .6)), 'bate'), (.42, mole, 'cai'), (1, mole)); vence = lambda f: ar({}, (.55, -.45, .70), (-.18, .90, .40), (.45, .85, .20), (.15 * onda(f, 2), 1, .10))
marcha_ = marcha(m, .84, .32, .64, 8, 22, 14, .06, (.10, .06), 5, (9, 15), (7, 7), -4, 2, lambda c: {'E': ((.66, -.68, .30 + .28 * c), (.05, .05 + .15 * c, 1)), 'D': ((.66, -.68, .30 - .28 * c), (.05, .05 - .15 * c, 1))}, lambda c, s, t: {'cauda1': (4 * np.cos(4 * np.pi * t), 10 * s, 0), 'cauda2': (0, 9 * s, 0)})
anima_bipede(m, ((.64, -.64, .42), (-.03, .34, .94)), 'soco', 'joelho', passo=24, pesado=.4, cenas=dict(ataque=direto, andar=marcha_), tempos=dict(ataque=1.8, andar=1.1), troca=dict(espera=guarda, dano=susto, queda=cede, vitoria=vence), mexe={'cauda1': (2, 5, 0), 'cauda2': (0, 6, 0)})
if __name__ == '__main__': salva(m, __file__)
