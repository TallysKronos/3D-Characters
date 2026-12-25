"""078 Chavalsa: bailarina-pipa sorridente, de caracol gigante, cartola-xicara, casaca rosa cruzada, asas de pano e batuta de guizo."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from chapeleira import *
from couraca import veste, cupula, beira, sino
from cenas import *
from pele import Pele

m = Mascote('Chavalsa', (1024, 1024), 7500); S, E, W, Q, K, T = (.074, .668, 0), (.122, .565, -.004), (.164, .470, .020), (.040, .445, 0), (.068, .280, .010), (.090, .085, -.008)
bipede(m, (0, .480, 0), (0, .540, 0), (0, .735, .0), S, E, W, Q, K, T)
m.osso('capa', 'tronco', (.055, .655, -.045), True); m.osso('saia', 'quadril', (.045, .500, 0), True); m.osso('pano', 'quadril', (0, .500, .040)); m.osso('batuta', 'mao_D', (-.170, .438, .028))
# ---- corpo de bailarina numa pele so: ombro estreito, cintura de ampulheta, perna longa
p = Pele(m, 2300, .0092, .018)
p.gomo('tronco', [(0, .425, 0, .044, .046), (0, .468, -.004, .074, .062), (0, .512, 0, .049, .042), (0, .556, .002, .0290, .0265), (0, .608, .004, .049, .038), (0, .655, .000, .060, .040), (0, .690, -.004, .044, .032), (0, .720, -.002, .019, .021), (0, .765, .002, .017, .019)], [('quadril', 0), ('tronco', 3), ('cabeca', 7)]); p.gomo('peito', [(.026, .636, .030, .027, .023)], 'tronco', .025)
corpo_dama(p, S, E, W, Q, K, T, .92, .92); rosto = cabeca_dama(m, p, 1.0, (0, .742, 0))
penteado(m, (.158, .858, -.030, .104), (.116, .836, -.024, .056)); cartola_alta(m)
def pinta(t):
    t.cor(CR, luz=t.luz * .55 + .40); arlequim_pele(t, 'coxa', 1.5, .10, .42); arlequim_pele(t, 'canela', 1.3, .55, .30); arlequim_pele(t, 'braco', 1.6, .2, .40); arlequim_pele(t, 'antebraco', 1.4, .3, .34)
    e = t.eh('antebraco') & (t.s > .42) & (t.p[..., 0] > 0); t.cor(TEAL, t.eh('antebraco') & (t.s > .46) & (t.s < .86), luz=t.luz + .06)
    c = t.eh('tronco', 'peito'); a = abs(t.x); t.cor(ROSA, c & (t.y > .545) & (t.y < .712) & ((a > .012) | (t.n[..., 2] < .2)), luz=t.luz + .04); t.cor(AMEIXA, c & (abs(a - .030) + abs(t.y - .528) * .55 < .015), luz=t.luz); t.cor(AMEIXA, c & (t.n[..., 2] < -.1) & (abs(a - .0) + abs(t.y - .600) * .45 < .024), luz=t.luz); t.cor(CR, t.eh('mao'), luz=t.luz * .4 + .52)
    f = t.eh('pe'); t.cor(TEAL, f, luz=t.luz + .06); t.cor(CR, f & (t.z > .010) & (t.z < .048), luz=t.luz * .5 + .46); t.cor(CR, t.eh('mao'), luz=t.luz * .4 + .52); rosto(t); return t.img
# ---- casaca rosa: gola em pe, lapelas que cruzam na cintura e a cauda da frente em ponta
sino(m, 'tronco', [(0, .690, -.004, .040, .038), (0, .716, -.004, .026, .027), (0, .742, -.008, .036, .036)], .008, lambda t: (t.cor(AMEIXA, luz=t.luz * .5 + .30), t.cor(OURO, t.r > .86, luz=.62), t.img)[-1], (24, 180), 7, True, (0, .4, 1))
lap = lambda t: (t.cor(ROSA, luz=.66 - .22 * (t.c > .5)), t.cor(AMEIXA, t.beira < .003, luz=.15), t.img)[-1]
veste(m, p, 'tronco', [[(.016, .705, .04), (.036, .706, .035), (.060, .694, .02)], [(.016, .655, .05), (.044, .655, .045), (.070, .652, .01)], [(.008, .605, .05), (.034, .602, .045), (.056, .602, .01)], [(.0, .550, .04), (.018, .552, .035), (.034, .556, .01)]], lambda r, c: .005 + .006 * np.sin(np.pi * r) * (1 - c) * (r < .6), .008, lap)
veste(m, p, 'tronco', [[(0, .700, -.04), (.034, .698, -.035), (.060, .692, -.01)], [(0, .630, -.05), (.036, .630, -.045), (.064, .634, -.01)], [(0, .555, -.04), (.018, .555, -.035), (.034, .556, -.01)]], .005, .008, lap, (0, 0, -1))
lamina(m, 'pano', [(0, .560, .044, .026), (0, .490, .070, .034), (0, .420, .084, .030), (0, .290, .088, .002)], .010, lambda t: (t.cor(ROSA, luz=.64 - .20 * (t.c > .5)), t.cor(CR, abs(t.x) / .017 + abs(t.y - .470) / .085 < 1, luz=.75), t.cor(AMEIXA, t.beira < .003, luz=.15), t.img)[-1], (0, 0, 1), .012, False)
# ---- saiote de petalas: verde comprido na direita, curto e rosa na esquerda, verde atras
for ang, w, L, ab, c, s in ((40, .036, .125, .052, TEAL, -1), (80, .042, .185, .085, TEAL, -1), (124, .042, .190, .075, TEAL, -1), (40, .034, .090, .045, ROSA, 1), (80, .038, .115, .068, TEAL, 1), (124, .040, .150, .070, ROSA, 1)): petala_saia(m, 'saia_' + 'DE'[s > 0], ang, w, L, ab, c, .498, .058, .050, False, s)
petala_saia(m, 'quadril', 180, .042, .215, .060, TEAL, .498, .058, .050); cana(m, 'quadril', p.pousa([(.0, .528, .05), (.034, .514, .04), (.056, .506, .0), (.040, .512, -.04), (0, .520, -.05)], .012), .0085, ou, 1.7); bola(m, 'quadril', (.058, .506, .038), .018, ou, True, 7)
# ---- ombros: concha verde e creme de um lado, pontas rosa do outro
def con(t): t.cor(TEAL, luz=t.luz * .4 + .38); t.cor(CR, t.c > .60, luz=.74); t.cor(OURO, (t.beira < .006) & (t.u < .62), luz=.62); return t.img
G = [[(-x, y, z) for x, y, z in l] for l in cupula((.080, .664, 0), (.062, .062, .056), (-30, 82), (-76, 76), 4, 6, .16, .012)]; chapa(m, 'braco_D', G, .010, con, (-.6, 1, 0), False); bola(m, 'braco_D', (-.070, .690, .056), .017, ou, n=7)
for a, b, c, w in (((.040, .706, .026), (.074, .735, .020), (.104, .790, .006), .022), ((.052, .700, -.012), (.100, .712, -.016), (.150, .738, -.030), .024), ((.060, .690, .024), (.100, .672, .030), (.136, .640, .034), .024)): lamina(m, 'braco_E', [(*a, w), (*b, w), (*c, .002)], .010, rs, (.2, .4, .9), .012, False)
# ---- cotovelo e punho em cone de ouro, dedos longos
sino(m, 'antebraco', [(.112, .584, -.005, .0215, .0235, -.016), (.121, .569, -.004, .0190, .0210), (.126, .557, .000, .0225, .0245)], .008, ou, (-175, 185), 8); sino(m, 'antebraco', [(.153, .496, .014, .0165, .0185), (.158, .485, .017, .0165, .0185), (.162, .475, .020, .0215, .0235)], .008, ou, (-175, 185), 8)
dedos_dama(m, 'mao_E', W, 1, True); dedos_dama(m, 'mao_D', W, -1, False)
# ---- tornozelo de ouro em bico e salto
sino(m, 'canela', [(.0875, .138, -.011, .0195, .023, .012), (.089, .116, -.010, .0185, .021), (.090, .098, -.008, .024, .028, -.010)], .008, ou, (-172, 188), 8, True, (0, 0, 1)); salto_alto(m, T)
# ---- asas: verde de raios, grande e armada; rosa de caracol, menor
X = lambda L, s: [(x * s, y, z) for x, y, z in L]
A = X([(.025, .690, -.045), (.090, .672, -.055), (.165, .636, -.070), (.240, .715, -.095), (.312, .800, -.115)], -1); asa_pano(m, 'capa_D', A, X([(.070, .400, -.100), (.165, .450, -.120), (.260, .395, -.140), (.350, .385, -.160), (.500, .255, -.190)], -1), pano_raios); cana(m, 'capa_D', A[1:], .0115, ou, 1.75, False); [bola(m, 'capa_D', q, .021, ou, n=7) for q in (A[4], A[2])]
lamina(m, 'capa_D', [(-.312, .796, -.118, .010), (-.352, .735, -.125, .034), (-.392, .655, -.135, .002)], .008, te, (0, 0, 1), .010, False)
A = X([(.025, .690, -.045), (.085, .678, -.052), (.145, .655, -.062), (.205, .625, -.078), (.268, .588, -.098)], 1); asa_pano(m, 'capa_E', A, X([(.060, .425, -.090), (.130, .500, -.110), (.195, .440, -.125), (.255, .475, -.138), (.305, .375, -.155)], 1), pano_caracol(.178, .558, .068)); cana(m, 'capa_E', A[1:], .0100, ou, 1.6, False); bola(m, 'capa_E', A[4], .018, ou, n=7)
guizo_(m, 'quadril', [(0, .470, -.052, .014), (.050, .370, -.100, .013), (.140, .335, -.125, .013), (.230, .330, -.125, .012), (.300, .270, -.115, .011)])
# ---- batuta: cabo, caracol e bolinha (repouso para +z)
H = V(-.170, .438, .028); P = lambda z: tuple(H + V(0, 0, z)); friso(m, 'batuta', [P(-.050), P(.0), P(.285)], .0088, ou, False, 6); [bola(m, 'batuta', P(z), r, ou, n=7) for z, r in ((-.054, .016), (.292, .021), (.170, .0135))]; cetro_disco(m, 'batuta', H, .074, .038)
p.faz(pinta, [((0, .80, .05), .075, 3.2)])
proporcao(m, dict(cabeca=.94, coxa=(1, 1.40, 1), canela=(1, 1.36, 1)))
FIO = (0, 0, 1)
def guarda(f=0): return empunha(m, {**pes((.115, 0, .09, 0), (.095, 0, -.05, 0)), 'baixa': .045, 'quadril': (0, 8, 8), 'tronco': (-4, -10, -13), 'cabeca': (3, 4, 7)}, (.62, -.70, -.10), (.80, -.35, .35), (.95, .15, .10), (.80, -.35, .30), (.85, .30, .45), 'batuta', FIO)
ar = lambda corpo, cD, fD, r, cE, fE: empunha(m, corpo, cD, fD, r, cE, fE, 'batuta', FIO)
asas = lambda a, z=0: {'capa_E': (a, 0, z), 'capa_D': (a, 0, -z), 'saia_E': (a * .5, 0, 0), 'saia_D': (a * .5, 0, 0)}
def pirueta(Z, pn):                                                        # as seis poses de dex/pranchas/078_ataque.png
    Z = {**Z, **guarda()}; rabo = lambda a: {'cauda1': (a, 0, 0), 'cauda2': (a * .5, 0, 0)}
    agacha = ar({**pes((.05, 0, .30, 0), (.08, 0, -.30, 26)), 'baixa': .50, 'leva': -.02, 'quadril': (8, -10, 0), 'tronco': (22, -18, 0), 'cabeca': (-22, 26, 0), **asas(10, 6), **rabo(-4)}, (.65, -.45, -.60), (.60, -.20, -.75), (.55, .05, -.84), (.30, -.75, .60), (.25, -.60, .75))
    salta = ar({'@E': (0, 0, .02, 32, 1), 'baixa': -.10, 'leva': .02, 'quadril': (-3, 0, 0), 'tronco': (-6, -10, 0), 'cabeca': (-2, 10, 0), 'coxa_D': (-92, 0, 0), 'canela_D': (112, 0, 0), 'pe_D': (26, 0, 0), **asas(-6, 14), **rabo(14)}, (.75, -.20, -.60), (.70, .20, -.65), (.62, .30, -.70), (.30, .82, .45), (-.05, .95, .30))
    crava = ar({**pes((.10, 0, -.92, 38), (.08, 0, .90, 0)), 'baixa': .42, 'leva': .15, 'quadril': (4, 14, 0), 'tronco': (14, 22, 0), 'cabeca': (-16, -34, 0), **asas(34, 12), **rabo(26)}, (.02, .05, 1), (0, .04, 1), (0, .03, 1), (.70, .10, -.70), (.65, .30, -.70))
    cruza = ar({**pes((-.10, 0, .14, 0), (-.06, 0, -.16, 16)), 'baixa': .06, 'leva': .06, 'quadril': (0, 20, 0), 'tronco': (-2, 14, 0), 'cabeca': (0, -30, 0), **asas(10, 8), **rabo(-8)}, (.85, -.10, -.50), (.80, .15, -.55), (.80, .25, -.55), (.35, -.10, .92), (.30, .10, .95))
    reve = ar({**pes((.0, 0, .10, 0), (.02, 0, -.06, 0)), 'baixa': .07, 'quadril': (6, 0, 0), 'tronco': (20, 6, 0), 'cabeca': (16, -4, 6), **asas(6, 4)}, (.70, -.60, -.35), (.75, -.40, -.45), (.75, .10, -.60), (.60, -.02, .62), (-.55, .78, .12))
    return cena((0, Z), (.15, agacha), (.22, {**agacha, 'baixa': .54}), (.33, salta, 'bate'), (.40, salta), (.48, crava, 'cai'), (.58, {**crava, 'baixa': .45}), (.70, cruza), (.84, reve), (.91, reve), (1, Z))
susto = cena((0, guarda()), (.13, ar({}, (.8, -.2, .4), (.6, .3, .6), (.8, .5, .2), (.8, -.2, .4), (.6, .4, .6)), 'bate'), (.44, ar({}, (.5, -.75, .4), (.1, -.5, .8), (.4, -.2, .9), (.5, -.75, .4), (-.2, -.4, .85))), (1, guarda()))
cede = cena((0, guarda()), (.09, ar({}, (.8, -.2, .4), (.6, .3, .6), (.8, .5, .2), (.8, -.2, .4), (.6, .4, .6)), 'bate'), (.42, ar({}, (.35, -.88, .30), (.20, -.90, .35), (.60, -.62, .50), (.35, -.88, .30), (-.20, -.70, .65)), 'cai'), (1, ar({}, (.35, -.88, .30), (.20, -.90, .35), (.60, -.62, .50), (.35, -.88, .30), (-.20, -.70, .65))))
vence = lambda f: ar({}, (.60, .65, .10), (.35, .92, .10), (.35 * onda(f, 2), 1, .15), (.80, .30, .20), (.55, .80, .20))
danca = marcha(m, .92, .42, .58, 10, 36, 34, -.02, (.04, .05), 1, (11, 14), (5, 4), -2, 2, lambda c: {'E': ((.55, -.55, .55 + .15 * c), (.45, .15, .85)), 'D': ((.65, -.65, -.42), (.55, -.40, -.62), 'batuta', FIO, (-.50, .02, -.86))}, lambda c, s, t: {'cauda1': (5, 12 * s, 0), **asas(12 + 4 * np.cos(4 * np.pi * t), 3 * s)})      # dex/pranchas/078_andar.png
anima_bipede(m, ((.62, -.70, -.10), (.80, -.35, .35)), 'garra', 'joelho', passo=28, cenas=dict(ataque=pirueta, andar=danca), tempos=dict(ataque=1.9, andar=.95), troca=dict(espera=guarda, dano=susto, queda=cede, vitoria=vence), mexe={'cacho': (2, 0, 4)})
if __name__ == '__main__': salva(m, __file__)
