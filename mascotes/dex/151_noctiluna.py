"""151 Noctiluna: guardia adulta de elmo de gata, gola de lua crescente, armadura negra de fio de prata, membranas magenta e cajado de lua."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
import chapeleira as ch
from noctiluna import *
from couraca import veste, cupula, sino
from etrusco import tranca
from cenas import *
from pele import Pele

PELE, BOCA, ROXO = rampa('7a3c22', 'b0653e', 'd68c5c', 'eeb284'), rampa('7c342c', 'a84c40'), rampa('2a1d30', '40304a', '5c4464', '7a5e80'); rx = liso(ROXO, .10)
m = Mascote('Noctiluna', (1024, 1024), 12000); S, E, W, Q, K, T = (.074, .752, -.002), (.116, .644, -.012), (.158, .540, .012), (.040, .545, 0), (.056, .325, .012), (.066, .085, -.006)
bipede(m, (0, .580, 0), (0, .650, 0), (0, .828, .004), S, E, W, Q, K, T); m.osso('capa', 'tronco', (.070, .640, -.040), True); m.osso('saia', 'quadril', (.045, .600, 0), True); m.osso('crista1', 'cabeca', (0, .905, -.050)); m.osso('cajado', 'mao_D', (-.164, .505, .020))
p = Pele(m, 3000, .0084, .016)
p.gomo('tronco', [(0, .528, 0, .042, .044), (0, .565, -.004, .070, .058), (0, .605, -.002, .060, .049), (0, .655, .002, .0365, .031), (0, .705, .004, .050, .039), (0, .745, .001, .060, .040), (0, .776, -.003, .043, .031), (0, .802, -.001, .0185, .020), (0, .850, .004, .0170, .019)], [('quadril', 0), ('tronco', 4), ('cabeca', 8)]); p.gomo('peito', [(.025, .728, .029, .027, .022)], 'tronco', .025)
ch.corpo_dama(p, S, E, W, Q, K, T, .86, .86)
# rosto humano adulto por baixo (nariz, boca e queixo aparecem) e casco do elmo; a mascara de gata e uma chapa facetada por cima
p.gomo('queixo', [(0, .905, .004, .044, .046), (0, .878, .010, .0405, .044), (0, .858, .018, .0325, .036), (0, .842, .029, .0215, .024), (0, .834, .036, .0110, .012)], 'cabeca', .010); p.gomo('nariz', [(0, .896, .052, .0045), (0, .876, .0625, .0058)], 'cabeca', .008); p.gomo('labio', [(0, .8605, .0515, .0070, .0040), (0, .8525, .0510, .0065, .0040)], 'cabeca', .006)
p.gomo('elmo', [(0, .966, -.014, .024, .028), (0, .948, -.010, .048, .050), (0, .922, -.006, .0600, .0590), (0, .900, -.004, .0590, .0580)], 'cabeca', .006)
def pinta(t):
    a, y, z = abs(t.x), t.y, t.z; lz = t.luz; t.cor(NEGRO, luz=lz + .10); c = t.eh('tronco', 'peito')
    t.cor(ROXO, c & (y < .640) & (y > .60), luz=lz + .02); t.cor(MAG, c & (y > .640) & (y < .800) & (abs(a - .030 - .30 * abs(y - .660)) < .0045), luz=lz + .05); t.cor(OURO, c & (z > 0) & (a < .0045) & (y > .640) & (y < .715), luz=lz * .4 + .45); t.cor(ROXO, t.eh('coxa'), luz=lz + .02); t.cor(PRATA, t.eh('coxa') & (abs(t.s - .52) < .020), luz=lz * .4 + .46); t.cor(MAG, t.eh('braco') & (abs(((t.s * 2.2) % 1) - .5) < .13) & (t.s > .3), luz=lz + .04)
    t.cor(PRATA, t.eh('pe') & (((z > .030) & (z < .040)) | (y < .012)), luz=lz * .4 + .46); t.cor(NEGRO, t.eh('mao'), luz=lz + .12)
    f = t.eh('queixo', 'nariz', 'labio'); t.cor(PELE, f, luz=lz * .45 + .50); t.cor(PELE, f & (((y < .846 - .5 * a) & (t.n[..., 1] < -.25)) | (y > .884)), luz=.18); t.cor(NEGRO, f & (z < .006 - .25 * (y - .85)), luz=.1); t.cor(PELE, f & (z > .03) & (a < .0065) & (y < .8735) & (y > .8685), luz=.10)
    t.cor(BOCA, f & (z > .03) & (a < .0135) & (abs(y - .8568 + .08 * a) < .0012), luz=.0); t.cor(PELE, f & (z > .03) & (a < .0070) & (y < .8510) & (y > .8490), luz=.22); t.cor(NEGRO, t.eh('elmo'), luz=lz + .14); return t.img
p.faz(pinta, [((0, .862, .045), .050, 3.8)])
# ---- mascara de gata: roxa quase preta, facetada, fio de prata fino, sobrolho em V, losango na testa, uma so ponta varrida em cada bochecha
def mascara(t):
    a, y = abs(t.x), t.y; k = t.luz * .55 + .22; t.cor(NEGRO, luz=k); t.cor(ROXO, (y > .9155 + .30 * a) & (y < .9400 - .10 * a), luz=k + .04); t.cor(ROXO, (y < .9000 + .16 * a) & (a < .034), luz=k + .10)
    v = .9125 + .30 * a; t.cor(PRATA, (abs(y - v) < .0016 + .020 * np.clip(a - .012, 0, .05)) & (a > .010) & (t.z > -.012), luz=.86); t.cor(PRATA, (t.r > .905) & (t.u < .62), luz=.86); t.cor(PRATA, a / .0080 + abs(y - .9360) / .0170 < 1, luz=1.)
    t.cor(TINTA, poli(a, y, [(.0085, .8935), (.022, .9035), (.040, .9160), (.0580, .9270), (.0560, .9120), (.046, .8990), (.030, .8930)]), luz=0.); o = poli(a, y, [(.0140, .8958), (.026, .9035), (.042, .9130), (.0535, .9205), (.0510, .9095), (.043, .9010), (.030, .8960)]); t.cor(VERDE, o, luz=.35); t.cor(VERDE, o & (y < .8985 + .42 * (a - .014)), luz=.95); return t.img
chapa(m, 'cabeca', [[(0, .950, .046), (.020, .950, .042), (.042, .944, .028), (.058, .934, .006), (.066, .926, -.018)], [(0, .918, .066), (.020, .922, .060), (.043, .930, .043), (.063, .932, .014), (.071, .926, -.018)], [(0, .902, .069), (.020, .906, .058), (.043, .913, .041), (.063, .917, .013), (.072, .912, -.020)], [(0, .884, .0765), (.018, .8875, .064), (.041, .8900, .046), (.063, .8870, .016), (.075, .888, -.022)]], .008, mascara, (.2, .1, 1), True, 3.4)
lamina(m, 'cabeca', [(.058, .901, .016, .0200), (.082, .884, -.014, .0165), (.118, .856, -.050, .001)], .009, lambda t: (t.cor(PRATA, luz=t.luz * .4 + .52), t.cor(NEGRO, (t.c > .62) & (t.r < .62), luz=.30), t.img)[-1], (.8, .1, .6), .006, True)
orelha_f = lambda t: (t.cor(NEGRO, luz=t.luz * .45 + .10), t.cor(ROXO, (t.c > .5) & (t.u < .5), luz=t.luz * .5 + .26), t.cor(PRATA, (t.beira < .0055) & (t.u < .62), luz=.84), t.img)[-1]
chapa(m, 'cabeca', [[(.006, .948, .028), (.032, .950, .032), (.064, .922, .004)], [(.024, .985, .008), (.043, .982, .014), (.066, .960, -.008)], [(.045, 1.018, -.012), (.054, 1.016, -.010), (.067, 1.004, -.020)], [(.066, 1.052, -.034), (.067, 1.052, -.034), (.068, 1.050, -.036)]], .010, orelha_f, (.25, .1, 1), True, 2.2)
# cabelo: poucas mechas grandes em ponta, varridas para os lados e para tras; duas moldam o rosto
cab = lambda t: (t.cor(NEGRO, luz=t.luz * .45 + .16), t.cor(ROXO, t.c > .54, luz=t.luz * .35 + .14), t.img)[-1]
for o, L, par_, olha in (('crista1', [(0, .955, -.050, .034), (0, .905, -.092, .050), (0, .820, -.122, .054), (0, .725, -.128, .040), (0, .610, -.108, .001)], False, (0, .1, -1)), ('crista1', [(.040, .935, -.050, .036), (.078, .880, -.080, .042), (.116, .805, -.096, .036), (.150, .715, -.096, .001)], True, (.6, .2, -1)), ('crista1', [(.026, .930, -.058, .036), (.056, .850, -.100, .042), (.080, .760, -.114, .034), (.096, .655, -.108, .001)], True, (.4, .1, -1)), ('cabeca', [(.058, .900, -.018, .026), (.080, .855, -.034, .030), (.104, .810, -.040, .022), (.128, .762, -.040, .001)], True, (.9, .1, .2)), ('cabeca', [(.049, .892, .004, .015), (.055, .850, .006, .017), (.053, .815, .010, .012), (.046, .785, .018, .001)], True, (.7, 0, .7))): lamina(m, o, L, .016, cab, olha, .016, par_)
# ---- gola de lua, peito de lua com varetas de ouro
crescente(m, 'tronco', (0, .912, -.024), .176, .0245, pt, (1, 0, 0), (0, -.80, .60), 112, n=11, achata=.55); crescente(m, 'tronco', (0, .752, .060), .050, .0150, br, (1, 0, 0), (0, -1, .10), 210, n=9, achata=.6)
for q in ([(0, .772, .082), (.034, .738, .066), (.060, .700, .030)], [(0, .772, .082), (.018, .742, .076), (.022, .712, .062)]): friso(m, 'tronco', q, .0040, ou, True, 4)
nozinho(m, 'tronco', (0, .772, .084), .0165); bola(m, 'tronco', (0, .672, .040), .0100, ou, n=7)
placa_ = lambda t: (t.cor(NEGRO, luz=t.luz * .55 + .28), t.cor(PRATA, (t.beira < .0055) & (t.u < .62), luz=.80), t.img)[-1]
veste(m, p, 'tronco', [[(.0, .708, .05), (.026, .706, .045), (.050, .702, .01)], [(.0, .676, .04), (.024, .674, .035), (.042, .674, .01)], [(.0, .632, .05), (.020, .640, .04), (.044, .650, .01)]], .006, .009, placa_); veste(m, p, 'tronco', [[(0, .776, -.04), (.034, .772, -.035), (.056, .764, -.01)], [(0, .710, -.04), (.030, .708, -.035), (.050, .706, -.01)], [(0, .640, -.04), (.018, .650, -.035), (.036, .660, -.01)]], .006, .009, placa_, (0, 0, -1))
# ---- ombreiras em duas camadas, cotoveleira e manopla de fio de prata
chapa(m, 'braco', cupula((.078, .748, -.002), (.048, .046, .046), (-20, 84), (-80, 80), 4, 6, .22, .010), .010, placa_, (.6, 1, 0), True, 1.3); chapa(m, 'braco', cupula((.090, .722, -.004), (.040, .042, .040), (-10, 60), (-80, 80), 3, 6, .22, .008), .009, placa_, (.8, .6, 0), True, 1.2)
sino(m, 'antebraco', [(.110, .662, -.012, .0215, .0235, -.010), (.120, .636, -.010, .0200, .0225), (.139, .588, .000, .0195, .0215), (.156, .548, .010, .0165, .0190), (.160, .536, .014, .0215, .0240)], .008, lambda t: (t.cor(NEGRO, luz=t.luz * .55 + .26), t.cor(PRATA, (t.r < .10) | (t.r > .90), luz=.80), t.cor(MAG, abs(t.r - .5) + abs(t.c - .5) * 2.2 < .26, luz=t.luz * .5 + .4), t.img)[-1], (-178, 182), 9); lamina(m, 'antebraco', [(.122, .640, -.030, .012), (.132, .660, -.052, .012), (.140, .692, -.072, .001)], .009, pt, (1, 0, 0), .005, True)
ch.cr = ng; ch.dedos_dama(m, 'mao_E', W, 1, True, .85); ch.dedos_dama(m, 'mao_D', W, -1, False, .85)
# ---- cinto trancado, saiote de pontas e membranas do cotovelo ao quadril
cinto = p.pousa([(.0, .612, .05), (.034, .616, .04), (.058, .622, .0), (.040, .618, -.04), (0, .612, -.05)], .010); friso(m, 'quadril', cinto, .0088, mg, True, 6); friso(m, 'quadril', [V(*q) + V(0, -.017, 0) for q in cinto], .0060, ou, True, 5); no_flor(m, 'quadril', (0, .606, .066), .020, .015, ou, (0, 0, 1)); no_flor(m, 'quadril', (0, .606, -.066), .018, .014, mg, (0, 0, -1)); bola(m, 'quadril', (.066, .616, .004), .0130, ou, True, 7)
aba = lambda t: (t.cor(ROXO, luz=.40 + .22 * (t.c < .5) - .10 * t.r), t.cor(PRATA, (t.beira < .0060) & (t.r > .06), luz=.80), t.img)[-1]
for ang, w, L, ab, o in ((0, .032, .118, .030, 'quadril'), (38, .036, .098, .045, 'saia'), (82, .040, .125, .060, 'saia'), (130, .040, .110, .055, 'saia'), (180, .034, .150, .045, 'quadril')):
    d = V(np.sin(np.radians(ang)), 0, np.cos(np.radians(ang))); c0 = V(d[0] * .064, .612, d[2] * .054); lamina(m, o, [(*(c0 + d * (.006 + ab * t ** .8) - V(0, L * t, 0)), w * h) for t, h in ((0, .72), (.35, 1.05), (.68, .80), (1, .03))], .010, aba, tuple(d), .014, o == 'saia')
lamina(m, 'quadril', [(0, .572, .086, .002), (0, .550, .094, .011), (0, .528, .098, .001)], .006, pt, (0, 0, 1), .004, False)
A, B, C, D = V(.112, .652, -.050), V(.202, .446, -.084), V(.152, .326, -.080), V(.074, .600, -.056); mm = lambda a, b, f: a + (b - a) * f - V(0, 0, .014 * np.sin(np.pi * f))
memb = lambda t: (t.cor(MAG, luz=t.luz * .5 + .26 + .10 * (t.c < .5)), t.cor(BR, (t.r > .62 + .20 * abs(t.c - .5)), luz=t.luz * .4 + .46), t.img)[-1]
chapa(m, 'capa', [[mm(A, D, f) for f in (0, .5, 1)], [mm(A * .5 + B * .5, D * .5 + C * .5, f) for f in (0, .5, 1)], [mm(B, C, f) for f in (0, .5, 1)]], .006, memb, (0, 0, 1), True, 1.3); [friso(m, 'capa', q, .0058, ou, True, 5) for q in ([A, B, C], [D, C], [A, D])]; [bola(m, 'capa', q, .0105, ou, True, 7) for q in (B, C, D)]; no_flor(m, 'capa', tuple(A), .014, .011, mg, (0, 0, 1), True, 5)
# ---- grevas: joelheira em ponta, losango e salto
def greva(t):
    k = abs(t.c - .5); t.cor(NEGRO, luz=t.luz * .55 + .24); t.cor(ROXO, k < .13, luz=t.luz * .55 + .24); t.cor(PRATA, (t.r < .045) | (abs(t.r - .93 + .35 * k) < .022) | ((abs(k - .20 * np.clip(1 - t.r / .46, 0, 1)) < .017) & (t.r < .90)), luz=.84); t.cor(BR, k / .070 + abs(t.r - .165) / .095 < 1, luz=.98); return t.img
sino(m, 'canela', [(.0555, .368, .010, .0205, .0240, .034), (.057, .325, .011, .0255, .0290), (.059, .262, .000, .0290, .0340), (.063, .170, -.006, .0205, .0230), (.066, .105, -.006, .0200, .0225, -.012)], .008, greva, (-172, 188), 10, True, (0, 0, 1)); lamina(m, 'canela', [(.057, .352, .042, .016), (.057, .322, .052, .020), (.058, .282, .044, .001)], .010, pt, (0, 0, 1), .008, True); ch.salto_alto(m, T, PRATA)
# ---- cauda negra que termina em lua, tranca magenta e dois pingentes
rabo_lua(m, [(0, .590, -.050, .017), (.014, .500, -.100, .016), (.050, .390, -.140, .0155), (.108, .300, -.155, .015), (.176, .262, -.150, .014), (.232, .272, -.145, .013)], ((0, 2), (2, 5)), 7); crescente(m, 'cauda2', (.228, .336, -.145), .064, .0165, ng, (1, 0, 0), (0, -1, 0), 215, n=10, achata=.7)
nozinho(m, 'cauda2', (.196, .264, -.140), .019); tranca(m, 'cauda2', [(.196, .254, -.140), (.196, .176, -.140)], .0125, mg, .026); m.osso('fita1', 'cauda2', (.196, .178, -.140)); [pingente(m, 'fita1', (.196 + d * .010, .182, -.140), .080, .017, BR, NEGRO, d * .030) for d in (-1, 1)]
# ---- cajado de lua (repouso para +z)
H = V(-.164, .505, .020); P = lambda z, x=0: tuple(H + V(x, 0, z)); friso(m, 'cajado', [P(-.40), P(0), P(.330)], .0095, ng, False, 7)
for z in (-.29, -.10, .10, .22): friso(m, 'cajado', [P(z), P(z + .020)], .0125, pt if z < 0 else ou, False, 7)
m.tubo('cajado', [(*P(-.40), .012, .012), (*P(-.43), .014, .014), (*P(-.475), 0, 0)], pt, 6, (0, 1, 0), livre=True, tampa=False); nozinho(m, 'cajado', P(.352), .020, (1, 0, 0)); crescente(m, 'cajado', P(.462), .098, .0270, pt, (1, 0, 0), (0, 0, -1), 304, n=17, achata=.5)
chapa(m, 'cajado', [[P(.492, x), P(.492 + h * .5, x), P(.492 + h, x)] for x, h in ((-.088, .003), (-.044, .024), (0, .046), (.044, .024), (.088, .003))], .010, lambda t: (t.cor(MAG, luz=.52), t.cor(OURO, t.beira < .0040, luz=.6), t.img)[-1], (0, -1, 0), False, 1.4)
chapa(m, 'cajado', [[P(.492, x), P(.492 - h * .5, x), P(.492 - h, x)] for x, h in ((-.088, .003), (-.044, .024), (0, .046), (.044, .024), (.088, .003))], .010, lambda t: (t.cor(MAG, luz=.30), t.cor(OURO, t.beira < .0040, luz=.6), t.img)[-1], (0, -1, 0), False, 1.4)
no_flor(m, 'cajado', P(.492), .016, .012, mg, (0, -1, 0)); [friso(m, 'cajado', [P(.366, .012 * s), P(.430, .050 * s), P(.492, .088 * s)], .0055, ou, False, 5) for s in (1, -1)]; [friso(m, 'cajado', [P(.262, .008 * s), P(.300, .030 * s), P(.342, .046 * s)], .0070, ou, False, 5) for s in (1, -1)]
m.tubo('cajado', [(*P(.268), .010, .010), (*P(.308), .021, .021), (*P(.345), .008, .008)], br, 4, (0, 1, 0), livre=True)
FIO = (0, 0, 1); ar = lambda corpo, cD, fD, r, cE, fE: empunha(m, corpo, cD, fD, r, cE, fE, 'cajado', FIO); mb = lambda a, z=0: {**par('capa', a, 0, z), **par('saia', a * .4)}; rab = lambda a, y=0: {'cauda1': (a, y, 0), 'cauda2': (a * .6, y, 0)}
def guarda(f=0): return ar({**pes((.085, 0, .10, 0), (.075, 0, -.10, 0)), 'baixa': .05, 'quadril': (0, 8, 5), 'tronco': (-2, -8, -7), 'cabeca': (3, 4, 3)}, (.55, -.78, .10), (.45, .10, .88), (.20, .96, .16), (.62, -.76, .05), (.50, -.45, .74))
def lua_cheia(Z, pn):                                                      # gesto de guarda, baixa felina com o cajado para tras, salto e meia-lua larga, volta a guarda
    Z = {**Z, **guarda()}
    gesto = ar({**pes((.06, 0, .16, 0), (.10, 0, -.16, 8)), 'baixa': .14, 'quadril': (2, 16, 0), 'tronco': (2, -10, 0), 'cabeca': (2, -6, 0), **mb(8)}, (.70, -.45, -.50), (.70, .10, -.60), (.30, .55, -.78), (.20, .10, .97), (.05, .25, .97))
    baixa_ = ar({**pes((.16, 0, .42, 0), (.18, 0, -.52, 34)), 'baixa': .56, 'leva': -.02, 'quadril': (10, -16, 0), 'tronco': (28, -22, 0), 'cabeca': (-32, 32, 0), **mb(26, 12), **rab(-26)}, (.72, .05, -.68), (.66, .25, -.70), (.62, .42, -.66), (.42, -.86, .30), (.30, -.80, .52))
    salta = ar({'@E': (0, 0, .10, 34, 1), 'baixa': -.08, 'leva': .05, 'quadril': (-4, -14, 0), 'tronco': (-8, -22, 0), 'cabeca': (2, 30, 0), 'coxa_D': (-86, 0, 0), 'canela_D': (104, 0, 0), 'pe_D': (24, 0, 0), **mb(-6, 16), **rab(18)}, (.60, .70, -.38), (.45, .86, -.22), (.30, .72, -.62), (.70, .10, .70), (.60, .25, .75))
    corta = ar({**pes((.10, 0, -.70, 34), (.10, 0, .72, 0)), 'baixa': .34, 'leva': .13, 'quadril': (4, 18, 0), 'tronco': (14, 30, 0), 'cabeca': (-14, -42, 0), **mb(34, 14), **rab(24, -16)}, (.10, -.12, .98), (-.20, .0, .98), (-.45, .10, .88), (.75, -.20, -.62), (.70, .10, -.70))
    passa = ar({**pes((.10, 0, -.66, 32), (.10, 0, .72, 0)), 'baixa': .30, 'leva': .13, 'quadril': (4, 26, 0), 'tronco': (8, 38, 0), 'cabeca': (-8, -56, 0), **mb(18, 8), **rab(8, -22)}, (-.35, .05, .93), (-.60, .20, .76), (-.80, .40, .42), (.75, -.30, -.58), (.72, .0, -.68))
    return cena((0, Z), (.14, gesto), (.28, baixa_), (.35, {**baixa_, 'baixa': .61}), (.44, salta, 'bate'), (.48, salta), (.56, corta, 'cai'), (.63, passa, 'bate'), (.72, passa), (.88, gesto), (1, Z))
susto = cena((0, guarda()), (.13, ar(mb(-10, 8), (.8, -.2, .4), (.5, .4, .7), (.5, .8, .3), (.8, -.2, .4), (.5, .5, .6)), 'bate'), (.44, ar(mb(6), (.5, -.75, .4), (.1, -.3, .9), (.3, .8, .5), (.5, -.75, .4), (-.2, -.3, .9))), (1, guarda()))
mole = ar({}, (.40, -.88, .24), (.25, -.60, .75), (.62, .10, .78), (.35, -.88, .30), (-.20, -.70, .65)); cede = cena((0, guarda()), (.09, ar({}, (.8, -.2, .4), (.5, .4, .7), (.5, .8, .3), (.8, -.2, .4), (.5, .5, .6)), 'bate'), (.42, mole, 'cai'), (1, mole))
vence = lambda f: ar({}, (.45, .72, .45), (.25, .95, .15), (.25 * onda(f, 2), .97, .10), (.60, -.70, .05), (-.10, -.55, .60))
passo = marcha(m, .88, .34, .60, 10, 34, 34, -.045, (.04, .045), 1, (12, 15), (5, 4), -2, 1.5, lambda c: {'E': ((.36, -.90, .42 * c), (.20, -.84, .28 + .42 * c)), 'D': ((.50, -.80, -.20 * c + .10), (.42, .06, .88), 'cajado', FIO, (-.12, .84, .52 + .05 * c))}, lambda c, s, t: {'cauda1': (4, 14 * s, 0), 'cauda2': (0, 12 * s, 0), **mb(7 + 4 * np.cos(4 * np.pi * t), 2 * s)})
anima_bipede(m, ((.55, -.78, .10), (.45, .10, .88)), 'garra', 'joelho', passo=26, cenas=dict(ataque=lua_cheia, andar=passo), tempos=dict(ataque=1.9, andar=1.05), troca=dict(espera=guarda, dano=susto, queda=cede, vitoria=vence), mexe={'crista1': (2, 0, 2), 'cauda1': (2, 6, 0), 'cauda2': (0, 8, 0), 'fita1': (3, 0, 4)})
if __name__ == '__main__': salva(m, __file__)
