"""077 Chaspiral Imperial: espadachim mascarada de cartola-coroa, casaca rosa em petalas, corpete verde, asas de pano enormes e florete-cetro."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from chapeleira import *
from couraca import veste, cupula, beira, sino
from cenas import *
from pele import Pele

m = Mascote('Chaspiral Imperial', (1024, 1024), 8500); S, E, W, Q, K, T = (.092, .735, -.004), (.134, .605, -.008), (.166, .480, .016), (.044, .500, 0), (.074, .300, .010), (.094, .090, -.010)
bipede(m, (0, .530, 0), (0, .600, 0), (0, .790, .0), S, E, W, Q, K, T)
m.osso('capa', 'tronco', (.060, .745, -.045), True); m.osso('saia', 'quadril', (.050, .570, 0), True); m.osso('cetro', 'mao_D', (-.172, .446, .024))
# ---- corpo de esgrimista numa pele so: ombro aberto, cintura fina, perna muito longa
p = Pele(m, 2300, .0092, .020)
p.gomo('tronco', [(0, .470, 0, .050, .050), (0, .518, -.004, .079, .066), (0, .566, 0, .053, .045), (0, .614, .002, .0325, .0295), (0, .668, .004, .055, .042), (0, .718, .000, .071, .045), (0, .755, -.004, .052, .036), (0, .785, -.002, .021, .023), (0, .825, .002, .018, .020)], [('quadril', 0), ('tronco', 3), ('cabeca', 7)]); p.gomo('peito', [(.030, .694, .032, .030, .025)], 'tronco', .025)
corpo_dama(p, S, E, W, Q, K, T, 1.04, 1.04); rosto = cabeca_dama(m, p, .84, (0, .796, .004), True)
penteado(m, (.156, .848, -.030, .100), (.118, .838, -.024, .060)); espiral(m, 'cacho', (.086, .768, .012), .024, .0125, rs, -1, 90, 1.1, 7, haste=(.060, .812, .008)); cartola_alta(m, True); [aumenta(m, o, .84, (0, .742, 0), (0, .796, .004), True) for o in ('cabeca', 'cacho', 'cacho_D', 'cacho_E')]
def pinta(t):
    t.cor(CR, luz=t.luz * .55 + .40); arlequim_pele(t, 'coxa', 1.5, .10, .46); arlequim_pele(t, 'braco', 1.7, .2, .44); c = t.eh('tronco', 'peito'); a = abs(t.x); t.cor(ROSA, c & (t.y > .640), luz=t.luz + .04); t.cor(TEAL, c & (t.y < .655) & (t.y > .56), luz=t.luz + .04); t.cor(AMEIXA, c & (t.y < .56), luz=t.luz)
    t.cor(CR, c & (t.n[..., 2] > .2) & (a < np.interp(t.y, [.655, .680, .760], [.0, .006, .034])), luz=t.luz * .4 + .52); t.cor(TEAL, t.eh('antebraco'), luz=t.luz + .06); t.cor(CR, t.eh('antebraco') & (t.n[..., 0] > .55) & (abs(t.s - .5) < .30), luz=t.luz * .4 + .50)
    k = t.eh('canela'); t.cor(TEAL, k, luz=t.luz + .06); t.cor(CR, k & (t.n[..., 0] > .15) & (t.n[..., 2] > .15) & (abs(t.s - .52) < .40), luz=t.luz * .4 + .50); f = t.eh('pe'); t.cor(TEAL, f, luz=t.luz + .06); t.cor(CR, f & (t.z > .012) & (t.z < .050), luz=t.luz * .5 + .46); t.cor(CR, t.eh('mao'), luz=t.luz * .4 + .52); rosto(t); return t.img
# ---- gola em pe, lapelas largas de ponta, corpete verde de fivela em laco
sino(m, 'tronco', [(0, .752, -.004, .048, .042), (0, .778, -.004, .029, .030), (0, .812, -.010, .040, .040)], .008, lambda t: (t.cor(AMEIXA, luz=t.luz * .5 + .30), t.cor(OURO, (t.r > .86) | (t.beira < .005), luz=.62), t.img)[-1], (22, 180), 7, True, (0, .4, 1))
lap = lambda t: (t.cor(ROSA, luz=.66 - .22 * (t.c > .5)), t.cor(AMEIXA, t.beira < .003, luz=.15), t.img)[-1]
veste(m, p, 'tronco', [[(.024, .765, .04), (.050, .768, .035), (.080, .756, .02)], [(.030, .722, .05), (.062, .728, .045), (.092, .728, .01)], [(.016, .682, .05), (.046, .690, .05), (.080, .696, .01)], [(.001, .650, .05), (.022, .660, .05), (.052, .672, .01)]], lambda r, c: .006 + .008 * np.sin(np.pi * r), .009, lap)
def cop(t): t.cor(TEAL, luz=t.luz * .6 + .28); t.cor(CR, abs(t.c - .5) < .07, luz=.72); t.cor(OURO, (t.beira < .006) & (t.u < .62), luz=.62); return t.img
veste(m, p, 'tronco', [[(0, .652, .05), (.034, .668, .045), (.062, .676, .0)], [(0, .612, .04), (.026, .615, .035), (.043, .618, .0)], [(0, .545, .06), (.034, .565, .05), (.058, .575, .0)]], .005, .008, cop); veste(m, p, 'tronco', [[(0, .765, -.05), (.040, .760, -.045), (.078, .752, -.01)], [(0, .690, -.05), (.040, .690, -.045), (.076, .694, -.01)], [(0, .615, -.04), (.024, .615, -.035), (.043, .618, -.0)]], .005, .009, lap, (0, 0, -1))
no_laco(m, 'tronco', (0, .650, .070), .028, .0090, ou, (0, 0, 1), 4)
# ---- abas da casaca: petalas rosa compridas, forro verde aparecendo atras, varas de ouro no quadril
for ang, w, L, ab, s in ((28, .036, .100, .052, 1), (68, .044, .165, .092, 1), (108, .046, .205, .100, 1), (146, .046, .230, .090, 1), (28, .038, .120, .058, -1), (68, .048, .230, .115, -1), (108, .050, .255, .118, -1), (146, .046, .240, .090, -1)): petala_saia(m, 'saia_' + 'DE'[s > 0], ang, w, L, ab, ROSA, .556, .064, .054, False, s)
petala_saia(m, 'quadril', 180, .046, .220, .070, ROSA, .556, .064, .054); [petala_saia(m, 'saia', a, .040, L, .050, TEAL, .550, .056, .046, True) for a, L in ((160, .330),)]
cana(m, 'quadril', p.pousa([(.014, .562, .06), (.046, .592, .045), (.064, .580, .0), (.046, .590, -.045), (0, .594, -.05)], .016), .0100, ou, 1.7); bola(m, 'quadril', (.014, .560, .072), .017, ou, True, 7); losango(m, 'quadril', (0, .500, .088), .022, .062, CR, TEAL, borda=.008); cana(m, 'saia_D', [(-.064, .552, .066), (-.100, .460, .108), (-.122, .380, .124)], .0090, ou, 1.6, False); [bola(m, 'saia_D', q, .0165, ou, n=7) for q in ((-.064, .554, .066), (-.123, .375, .125))]
# ---- ombros: manto verde de debrum de ouro na direita, estrela rosa na esquerda
def con(t): t.cor(TEAL, luz=t.luz * .4 + .38); t.cor(CR, abs(t.c - .42 - .25 * t.r) < .06 + .06 * t.r, luz=.74); return t.img
G = [[(-x, y, z) for x, y, z in l] for l in cupula((.094, .716, -.004), (.088, .084, .074), (-34, 84), (-80, 80), 5, 7, .16, .018)]; chapa(m, 'braco_D', G, .012, con, (-.6, 1, 0), False); friso(m, 'braco_D', beira(G), .0110, ou, False, 5, True); [bola(m, 'braco_D', G[-1][c], .0170, ou, n=7) for c in (0, 3, 6)]
G = cupula((.100, .722, -.004), (.066, .062, .062), (-30, 80), (-78, 78), 4, 6, .14, .012); chapa(m, 'braco_E', G, .011, rs, (.6, 1, 0), False); friso(m, 'braco_E', G[-1], .0090, ou, False, 5)
for a, b, c, w in (((.060, .770, .030), (.112, .800, .022), (.172, .868, .004), .030), ((.090, .772, -.016), (.156, .782, -.024), (.226, .806, -.044), .032), ((.104, .752, .034), (.160, .730, .040), (.212, .686, .044), .030)): lamina(m, 'braco_E', [(*a, w), (*b, w), (*c, .002)], .012, rs, (.2, .4, .9), .014, False)
# ---- cotovelo e punho em cone de ouro, dedos longos
sino(m, 'antebraco', [(.124, .626, -.009, .0255, .0275, -.018), (.133, .609, -.008, .0220, .0240), (.138, .596, -.005, .0260, .0280)], .009, ou, (-175, 185), 8); sino(m, 'antebraco', [(.159, .509, .010, .0190, .0210), (.162, .497, .013, .0185, .0205), (.165, .486, .016, .0240, .0260)], .009, ou, (-175, 185), 8)
dedos_dama(m, 'mao_E', W, 1, True, 1.05); dedos_dama(m, 'mao_D', W, -1, False)
# ---- bota verde: joelheira creme em ponta, tornozelo de ouro e salto
sino(m, 'canela', [(.072, .330, .011, .0300, .0335, -.034), (.074, .306, .010, .0275, .0310), (.076, .288, .007, .0280, .0330, .024)], .009, lambda t: (t.cor(CR, luz=t.luz * .4 + .50), t.cor(OURO, (t.beira < .010) & (t.u < .62), luz=.62), t.img)[-1], (-120, 130), 8, True, (0, 0, 1)); losango(m, 'canela', (.075, .306, .046), .011, .022, OURO, CR, (.1, 0, 1), True, .006)
sino(m, 'canela', [(.091, .146, -.014, .0215, .026, .014), (.093, .121, -.012, .0205, .024), (.094, .101, -.010, .0265, .031, -.011)], .009, ou, (-172, 188), 8, True, (0, 0, 1)); salto_alto(m, T)
# ---- asas de pano enormes: a verde sobe num cano de ouro e cai ate a canela; a rosa abre em arco
X = lambda L, s: [(x * s, y, z) for x, y, z in L]
A = X([(.030, .775, -.050), (.110, .758, -.062), (.195, .706, -.078), (.275, .782, -.102), (.352, .862, -.125)], -1); asa_pano(m, 'capa_D', A, X([(.080, .395, -.115), (.180, .455, -.135), (.275, .385, -.155), (.375, .400, -.175), (.500, .275, -.205)], -1), pano_raios, .045, .018); cana(m, 'capa_D', A[1:], .0130, ou, 1.7, False); [bola(m, 'capa_D', q, .0230, ou, n=7) for q in (A[4], A[2])]
lamina(m, 'capa_D', [(-.352, .858, -.128, .012), (-.388, .780, -.136, .036), (-.420, .690, -.148, .002)], .009, te, (0, 0, 1), .010, False)
B = X([(.075, .400, -.110), (.160, .500, -.130), (.240, .420, -.150), (.325, .440, -.165), (.435, .265, -.190)], 1); A = X([(.030, .775, -.050), (.105, .770, -.058), (.185, .745, -.072), (.265, .690, -.092), (.335, .600, -.115)], 1); asa_pano(m, 'capa_E', A, B, pano_caracol(.232, .590, .092), .045, .018); cana(m, 'capa_E', [*A[1:], (.385, .470, -.165)], .0115, ou, 1.7, False); [bola(m, 'capa_E', q, .0200, ou, n=7) for q in ((.385, .470, -.165), A[3])]
guizo_(m, 'quadril', [(0, .510, -.058, .014), (.055, .385, -.115, .013), (.145, .310, -.140, .013), (.240, .285, -.135, .012), (.315, .225, -.120, .011)])
# ---- florete-cetro: caracol, meia-lua e haste afinada (repouso para +z)
H = V(-.172, .446, .024); P = lambda z, y=0.: tuple(H + V(0, y, z)); m.tubo('cetro', [(*P(-.050), .0095, .0095), (*P(.130), .0105, .0105), (*P(.340), .0080, .0080), (*P(.520), 0, 0)], lambda t: (t.cor(OURO, luz=t.luz * .5 + .40), t.cor(CR, (t.z > .20), luz=t.luz * .4 + .50), t.img)[-1], 7, (0, 1, 0), livre=True, tampa=False); [bola(m, 'cetro', P(z), r, ou, n=7) for z, r in ((-.056, .016), (.150, .0165), (.255, .0135), (.355, .0115))]
cetro_disco(m, 'cetro', H, .076, .042); friso(m, 'cetro', [P(.070, .078), P(.104, .062), P(.128, .034), P(.136, 0), P(.128, -.034), P(.104, -.062), P(.070, -.078)], .0115, ou, False, 6, ponta=True)
p.faz(pinta, [((0, .845, .05), .065, 3.0)])
proporcao(m, dict(cabeca=.96, coxa=(1, 1.40, 1), canela=(1, 1.36, 1)))
FIO = (0, 0, 1)
def guarda(f=0): return empunha(m, {**pes((.050, 0, .10, 0), (.012, 0, -.04, 0)), 'baixa': .022, 'quadril': (0, 8, 7), 'tronco': (-4, -10, -11), 'cabeca': (3, 4, 5)}, (.42, -.90, -.05), (.45, -.85, .20), (.30, -.88, .30), (.55, -.80, .15), (.45, .75, .50), 'cetro', FIO)
ar = lambda corpo, cD, fD, r, cE, fE: empunha(m, corpo, cD, fD, r, cE, fE, 'cetro', FIO)
asas = lambda a, z=0: {'capa_E': (a, 0, z), 'capa_D': (a, 0, -z), 'saia_E': (a * .5, 0, 0), 'saia_D': (a * .5, 0, 0)}
def estocada(Z, pn):                                                       # as seis poses de dex/pranchas/077_ataque.png
    Z = {**Z, **guarda()}; rabo = lambda a: {'cauda1': (a, 0, 0), 'cauda2': (a * .5, 0, 0)}
    sauda = ar({**pes((.01, 0, .06, 0), (.03, 0, -.08, 0)), 'baixa': .03, 'tronco': (-3, -6, 0), 'cabeca': (4, 6, 0), **asas(4)}, (.20, -.80, .55), (-.30, .45, .85), (.04, 1, .06), (.45, -.88, .05), (.45, -.85, .20))
    arma = ar({**pes((.08, 0, .52, 0), (.12, 0, -.52, 16)), 'baixa': .30, 'leva': -.03, 'quadril': (4, -14, 0), 'tronco': (8, -30, 0), 'cabeca': (-10, 42, 0), **asas(14, 6), **rabo(-6)}, (.50, -.70, -.50), (.30, -.82, -.45), (.25, -.40, -.88), (.10, -.05, 1), (-.10, .02, 1))
    fundo = {**arma, 'baixa': .36, 'leva': -.05}
    crava = ar({**pes((.10, 0, .92, 0), (.14, 0, -.92, 38)), 'baixa': .46, 'leva': .17, 'quadril': (4, 16, 0), 'tronco': (14, 26, 0), 'cabeca': (-16, -40, 0), **asas(34, 10), **rabo(24)}, (.02, .06, 1), (.0, .04, 1), (0, .03, 1), (.55, -.25, -.80), (.45, -.10, -.88))
    ergue = ar({**crava, 'baixa': .48, 'tronco': (8, 24, 0), 'cabeca': (-10, -36, 0), **asas(20, 6)}, (.05, .12, 1), (.0, .35, .95), (.02, .48, .88), (.55, -.35, -.75), (.45, -.15, -.88))
    chapeu = ar({**Z, 'baixa': .05, 'tronco': (5, 6, 0), 'cabeca': (10, -4, 0)}, (.42, -.90, -.05), (.45, -.85, .20), (-.30, -.88, .30), (.62, -.05, .60), (-.62, .72, .10))
    return cena((0, Z), (.13, sauda), (.20, sauda), (.33, arma), (.40, fundo), (.47, crava, 'bate'), (.55, {**crava, 'baixa': .48}), (.64, ergue), (.84, chapeu), (.90, chapeu), (1, Z))
susto = cena((0, guarda()), (.13, ar({}, (.8, -.3, .4), (.6, .1, .7), (-.6, .5, .5), (.8, -.3, .5), (.5, .2, .8)), 'bate'), (.44, ar({}, (.5, -.75, .4), (.1, -.6, .8), (-.3, -.3, .9), (.5, -.75, .4), (-.2, -.5, .85))), (1, guarda()))
cede = cena((0, guarda()), (.09, ar({}, (.8, -.3, .4), (.6, .1, .7), (-.6, .5, .5), (.8, -.3, .5), (.5, .2, .8)), 'bate'), (.42, ar({}, (.30, -.55, .78), (.05, -.50, .86), (-.12, -.22, .96), (.35, -.90, .25), (-.10, -.80, .60)), 'cai'), (1, ar({}, (.30, -.55, .78), (.05, -.50, .86), (-.12, -.22, .96), (.35, -.90, .25), (-.10, -.80, .60))))
vence = lambda f: ar({}, (.55, .70, .20), (.10, 1, .10), (-.08, 1, .08), (.62, -.62, .25), (.55, .60, .50))
desfile = marcha(m, .92, .34, .6, 16, 34, 26, .0, (.06, .045), 1, (9, 12), (4, 3), -2, 1.5, lambda c: {'E': ((.45, -.85, .25 - .10 * c), (.40, .72, .55)), 'D': ((.30, -.84, .42 + .14 * c), (.10, -.42, .90), 'cetro', FIO, (0, -.98, .16 + .18 * c))}, lambda c, s, t: {'cauda1': (6, 9 * s, 0), **asas(10 + 3 * np.cos(4 * np.pi * t), 2 * s)})      # dex/pranchas/077_andar.png
anima_bipede(m, ((.42, -.90, -.05), (.45, -.85, .20)), 'garra', 'joelho', passo=26, cenas=dict(ataque=estocada, andar=desfile), tempos=dict(ataque=1.9, andar=1.1), troca=dict(espera=guarda, dano=susto, queda=cede, vitoria=vence), mexe={'cacho': (2, 0, 3)})
if __name__ == '__main__': salva(m, __file__)
