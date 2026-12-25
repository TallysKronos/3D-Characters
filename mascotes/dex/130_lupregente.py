"""130 Lupregente: lobo-rei de manto em pontas, aureola de bambu, casaca de abas compridas e duas foices de meia-lua presas em argolas."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from lupunhal import *
from couraca import *
from cenas import *

m = Mascote('Lupregente', (1024, 1024), 12000); p = corpo(m, 2900, True); H = (0, 1, 0)
m.osso('orelha', 'cabeca', (.045, 1.010, .010), True); m.osso('manto', 'tronco', (.110, .840, -.010), True); m.osso('saia', 'quadril', (.080, .530, 0), True); m.osso('pano', 'quadril', (0, .520, .085)); m.osso('foice', 'mao', (.308, .430, .034), True)
rosto, L = fera(m, p, .350, (0, .955, .070)); p.gomo('peito', [(.045, .885, -.030, .056, .050), (.150, .840, -.016, .052, .048)], 'tronco', .03); p.gomo('peito', [(0, .880, .000, .080, .074), (0, .940, .030, .062, .064)], [('tronco', 0), ('cabeca', 1)], .03)
def couro(t): t.cor(GRAF, luz=t.luz + .04); t.cor(TINTA, t.eh('mao') & (t.oc > .55), luz=0.); rosto(t); return t.img
rx = orla(AZUL, CREM, .016)
mt = pano_f(.019)
def tv(t): t.cor(TEAL, luz=t.luz * .55 + .20 + .14 * (t.c < .5)); return t.img
# juba de prata em volta do rosto e grafite atras
juba(m, L, COLAR); juba(m, L, NUCA, GRAF)
# aureola de bambu com nos e abas azuis
Ra, Ya = .235, .905; ar = lambda g, r=Ra: V(r * np.sin(np.radians(g)), Ya + r * np.cos(np.radians(g)), -.105); A = [ar(g) for g in np.linspace(0, 126, 9)]; bambu(m, 'tronco', A, .0135, 1.1); no(m, 'tronco', A[0], .025, bb, (1, 0, 0), False, 8); [no(m, 'tronco', A[i], .024, c, A[i + 1] - A[i - 1], True, 7) for i, c in ((2, te), (4, bb), (6, te))]
for g in (32, 63): bambu(m, 'tronco', [ar(g, .105), ar(g, Ra)], .0090, 1.1); no(m, 'tronco', ar(g, .185), .0165, te, ar(g) - ar(g, .1), True, 6)
for g, w in ((47, .085), (78, .105)): c = ar(g, Ra + .006); d = uni(ar(g) - V(0, Ya, -.105)); lamina(m, 'tronco', [(*c, .052), (*(c + d * .048), .042), (*(c + d * w + V(0, .022, 0)), .003)], .013, pano_f(.012), (0, 0, 1), .010, True, 1.2)
# gola, peitoral em dois Vs, ventre e costas
sino(m, 'tronco', [(0, .905, .012, .094, .090), (0, .865, .008, .118, .106, .010), (0, .815, .010, .150, .124, .050)], .013, orla(TEAL, CREM, .012), (0, 180), 7, True, (0, .5, 1))
veste(m, p, 'tronco', [[(0, .820, .09), (.060, .850, .08), (.125, .842, .05), (.168, .812, .0)], [(0, .765, .12), (.074, .795, .13), (.140, .775, .08), (.180, .752, .0)], [(0, .700, .11), (.064, .715, .11), (.118, .715, .07), (.150, .715, .0)], [(0, .650, .09), (.044, .672, .09), (.086, .688, .06), (.120, .700, .0)]], lambda r, c: .024 + .030 * np.sin(np.pi * min(1, r + .15)) * (1 - c) ** .7, .016, rx, dens=1.1)
veste(m, p, 'tronco', [[(0, .690, .10), (.060, .705, .09), (.112, .700, .03)], [(0, .640, .09), (.056, .660, .08), (.104, .660, .03)], [(0, .575, .09), (.044, .605, .08), (.100, .625, .03)]], .016, .013, rx); veste(m, p, 'tronco', [[(0, .845, -.09), (.080, .842, -.08), (.150, .820, -.03)], [(0, .745, -.10), (.090, .745, -.10), (.170, .745, -.03)], [(0, .620, -.08), (.060, .625, -.08), (.108, .640, -.03)]], .020, .014, rx, (0, 0, -1))
C = p.pousa([(.120, .865, .050), (.104, .790, .110), (.092, .720, .105)], .058); friso(m, 'tronco', C, .0115, bb, True, 5); [no(m, 'tronco', C[i], .021, te, C[1] - C[0], True, 7) for i in (0, 2)]
# manto: gola em chifres, duas fiadas de lancas azuis e a de baixo verde, abrindo como asas; pegada no ombro
F0 = (((.085, .892, .070), (.190, .945, .110), (.325, 1.000, .110), .062), ((.080, .900, -.050), (.200, .960, -.080), (.360, 1.030, -.120), .066))
F1 = (((.095, .872, .092), (.225, .885, .146), (.400, .800, .200), .086), ((.105, .895, .020), (.275, .925, .040), (.505, .870, .060), .096), ((.095, .890, -.062), (.250, .925, -.100), (.465, .890, -.170), .086))
F2 = (((.125, .830, .094), (.262, .800, .134), (.405, .625, .185), .084), ((.135, .840, .020), (.315, .825, .032), (.530, .690, .040), .100), ((.125, .835, -.066), (.295, .830, -.118), (.500, .700, -.190), .094), ((.080, .832, -.118), (.200, .812, -.200), (.350, .620, -.300), .074))
F3 = (((.140, .790, .064), (.268, .735, .098), (.365, .490, .140), .076), ((.150, .795, -.010), (.315, .745, -.010), (.470, .510, -.010), .090), ((.130, .790, -.084), (.285, .745, -.146), (.430, .520, -.230), .072))
def mtp(t): mt(t); t.cor(CREM, pata_marca((t.c - .5) / .20, (.60 - t.r) / .115), luz=.82); return t.img
for F, pt, e in ((F0, mt, .015), (F1, mt, .018), (F2, mt, .018), (F3, pano_f(.012, TEAL), .013)):
    for i, (a, b, c, w) in enumerate(F): ponta(m, 'manto', a, b, c, w, e, mtp if F is F2 and i == 0 else pt, (.35, .75, 7 * (a[2] - .01)), .028)
lamina(m, 'tronco', [(0, .890, -.080, .090), (0, .820, -.150, .124), (0, .690, -.180, .096), (0, .500, -.175, .003)], .018, mt, (0, 0, -1), .024, False, 1.1)
# bracos: placa, cotoveleira, manopla e bracelete verde
sino(m, 'braco', [(.236, .705, -.010, .084, .088), (.254, .655, -.010, .074, .078, .024)], .012, rx, (-120, 140), 8); sino(m, 'antebraco', [(.264, .650, -.012, .078, .082, .030), (.280, .600, -.002, .086, .090), (.294, .530, .012, .068, .072), (.300, .505, .018, .076, .080)], .014, pano_f(.016), (-165, 185), 9); bicuda(m, 'antebraco', (.352, .770, -.080), (.348, .620, -.020), (.352, .490, .014), .058, .018, pano_f(.016), (1, .1, .2), .028); no(m, 'antebraco', (.298, .498, .018), .058, vd, (.034, -.145, .034), True, 10, .5); dedos_punho(m, gf)
# cinto de cordas, fitas verdes, saiote
aro(m, 'quadril', (0, .575, .0), .128, .112, .0135, bb, 12, H); aro(m, 'quadril', (0, .545, .0), .134, .118, .0125, te, 12, H); no_laco(m, 'quadril', (0, .560, .130), .044, .0150, vd, (0, 0, 1), 4)
for x, y1, w in ((.022, .330, .020), (.0, .380, .016)): lamina(m, 'pano', [(x * .4, .540, .136, w * .8), (x, .450, .152, w), (x * 1.2, y1, .150, .004)], .009, vd, (0, 0, 1), .006, bool(x))
# casaca: abas compridas ate a canela, azuis de barra larga, com forro verde aparecendo entre elas; peplo curto de pontas por cima
def aba(ang, w, Lg, pt, esp, r0=0., abre=.185, y0=.575, qu=.022): d = V(np.sin(np.radians(ang)), 0, np.cos(np.radians(ang))); c0 = V(d[0] * (.118 + r0), y0, d[2] * (.100 + r0)); return lamina(m, 'saia', [(*(c0 + d * .010), w * .52), (*(c0 + d * abre * .42 - V(0, Lg * .32, 0)), w * .80), (*(c0 + d * abre * .82 - V(0, Lg * .70, 0)), w), (*(c0 + d * abre * .95 - V(0, Lg * .86, 0)), w * .72), (*(c0 + d * abre - V(0, Lg, 0)), .004)], esp, pt, tuple(d), qu, True, 1.1)
for a_, w, Lg in ((86, .100, .570), (122, .112, .610), (158, .092, .630)): aba(a_, w, Lg, pano_f(.019), .018, abre=.330)
for a_, w, Lg in ((66, .070, .500), (104, .100, .550), (140, .100, .585)): aba(a_, w, Lg, pano_f(.010, TEAL), .012, -.016, .275)
for a_, w, Lg in ((62, .056, .150), (98, .066, .190), (136, .066, .190)): aba(a_, w, Lg, pano_f(.014), .015, .022, .075, .585, .016)
# pernas: coxote de losango, joelheira de cordas, greva, tornozeleira
bicuda(m, 'coxa', (.138, .470, .106), (.152, .390, .124), (.142, .300, .110), .056, .018, pano_f(.014), (.30, 0, 1), .030)
sino(m, 'canela', [(.141, .270, .010, .086, .100), (.147, .215, -.008, .096, .108), (.152, .150, -.016, .080, .090, .012)], .014, pano_f(.015), (-92, 100), 7, True, (0, 0, 1)); bicuda(m, 'canela', (.141, .420, .150), (.143, .305, .134), (.152, .150, .080), .060, .020, pano_f(.018), (.05, 0, 1), .038); [lamina(m, 'canela', [(.143 + s * .058, .330, .092, .024), (.143 + s * .092, .385, .086, .020), (.143 + s * .108, .440, .070, .002)], .014, cr, (s * .4, 0, 1), .014, True) for s in (1, -1)]
sino(m, 'canela', [(.153, .138, -.016, .082, .090, -.020), (.155, .092, -.016, .110, .122, .020)], .015, orla(CREM, AZUL, .010), (-172, 188), 9, True, (0, 0, 1)); no(m, 'canela', (.153, .146, -.016), .078, te, H, True, 10, .35)
garras(m, 'pe', [((.172 + d * .078, .030, .160 - abs(d) * .026), (.176 + d * .086, .003, .218 - abs(d) * .030)) for d in (-1, 0, 1)], .021, cr)
# foices: argola de bambu na mao, lamina de meia-lua para fora
Hh = V(.308, .430, .034); U, W = V(.55, 0, .835), V(0, 1, 0)
q = lambda a, b, d=0.: tuple(Hh + U * a + W * b + V(.835, 0, -.55) * d); friso(m, 'foice', [q(.072 * np.cos(g), .072 * np.sin(g)) for g in np.radians(np.arange(0, 360, 36))], .0125, bb, True, 5, True); [no(m, 'foice', q(.072 * np.cos(g), .072 * np.sin(g)), .021, c, tuple(U * -np.sin(g) + W * np.cos(g)), True, 7) for g, c in ((np.radians(100), te), (np.radians(250), te), (np.radians(330), vd))]
fo = [(-.010, .180, .010, .185), (.065, .150, .100, .195), (.110, .070, .190, .100), (.115, -.030, .215, -.050), (.080, -.130, .165, -.190), (.010, -.215, .060, -.290), (-.075, -.300, -.072, -.306)]
def fl(t): t.cor(CREM, luz=t.luz * .4 + .46); t.cor(AZUL, (t.c > .22) & (t.c < .72) & (t.r > .10) & (t.r < .86) & (((t.r * 6) % 1) > .12), luz=t.luz * .5 + .30); return t.img
chapa(m, 'foice', [[q(a, b), q((a + c) / 2, (b + d) / 2, .010), q(c, d)] for a, b, c, d in fo], .012, fl, (.835, 0, -.55), True, 1.3); friso(m, 'foice', [q(a, b) for a, b, _, _ in fo[:-1]], .0085, bb, True, 5)
# trancado com tres flamulas
T = [V(.070, .560, -.110), V(.170, .500, -.200), V(.265, .440, -.265), V(.340, .420, -.300)]; u = rabo(m, T, .030, (0, 2)); e = T[-1]; no(m, u, e, .023, bb, (1, 0, -.4))
for i, (dx, dy, dz) in enumerate(((.045, .020, .010), (.030, -.060, .0), (.010, -.130, -.010))): s = e + V(dx, dy, dz); friso(m, u, [e, s], .0070, vd, False, 5); bola(m, u, s, .016, te); flamula(m, u, s, s + V(.120, -.095 - .02 * i, -.045), .046, GRAF, CREM, (.35, .2, 1), .010, CREM, .18, .10)
p.faz(couro, [(L((0, .56, .72))[0][:3], .09, 4.6), ((.17, .04, .11), .10, 1.4)])
proporcao(m, dict(cabeca=1.0, tronco=(1.08, 1.06, 1.06), braco=(1.05, 1.10, 1.05), coxa=(1.0, 1.44, 1.0), canela=(1.0, 1.38, 1.0)), dict(canela=(.026, 0, 0), pe=(.018, 0, 0)))
def duas(corpo_, D, E, gD=(0, 0, 0), gE=(0, 0, 0)):
    R = {**corpo_, **{}}; R = mira(m, mira(m, R, 'D', *D), 'E', *E); return {**R, 'foice_D': (gD[0], -gD[1], -gD[2]), 'foice_E': gE}
def guarda(f=0): return duas({**pes((.12, 0, .10, 0), (.12, 0, -.07, 0)), 'baixa': .08 + .02 * S(f)}, ((.62, -.78, .08), (.38, -.80, .45)), ((.80, -.42, .30), (.42, .55, .72)), (0, 0, 0), (62, 0, 0))
pano = lambda a, z=0: {**par('manto', 0, 0, z), **par('saia', a), 'pano': (-a * .3, 0, 0), 'cauda1': (a * .5, 0, 0)}
def abre(Z, pn):                                                           # prancha: planta o pe, varre com a foice baixa e gira para o segundo corte, abrindo espaco
    Z = {**Z, **guarda()}
    arma = duas({**pes((.14, 0, .40, 0), (.18, 0, -.46, 12)), 'baixa': .36, 'leva': -.05, 'quadril': (0, -24, 0), 'tronco': (10, -28, 0), 'cabeca': (-8, 48, 0), **pano(6, 6)}, ((.88, -.10, -.50), (.70, -.20, -.65)), ((.10, -.40, .90), (-.60, .10, .80)), (10, 0, 0), (40, 0, 0))
    corta = duas({**pes((.14, 0, .84, 0), (.20, 0, -.80, 34)), 'baixa': .48, 'leva': .16, 'quadril': (6, 24, 0), 'tronco': (20, 32, 0), 'cabeca': (-22, -50, 0), **pano(36, 16)}, ((.10, -.30, .95), (-.45, -.20, .87)), ((.95, .10, -.25), (.90, .20, .10)), (60, 0, 0), (30, 0, 0))
    segue = {**corta, 'baixa': .50, 'tronco': (22, 40, 0), 'cabeca': (-22, -60, 0), **pano(24, 8)}
    ergue = duas({**pes((.14, 0, .80, 0), (.20, 0, -.70, 26)), 'baixa': .30, 'leva': .10, 'quadril': (-2, 26, 0), 'tronco': (-6, 26, 0), 'cabeca': (4, -46, 0), **pano(8, 22)}, ((.40, -.80, .20), (.20, -.60, .75)), ((.55, .80, -.10), (.20, .95, -.20)), (10, 0, 0), (0, 0, 0))
    racha = duas({**pes((.14, 0, .88, 0), (.20, 0, -.84, 36)), 'baixa': .54, 'leva': .20, 'quadril': (8, -18, 0), 'tronco': (30, -28, 0), 'cabeca': (-30, 40, 0), **pano(40, 14)}, ((.90, -.20, -.40), (.85, -.20, -.10)), ((.10, -.40, .90), (-.20, -.65, .72)), (20, 0, 0), (70, 0, 0))
    return cena((0, Z), (.15, arma), (.25, {**arma, 'baixa': .42, 'leva': -.08}), (.35, corta, 'bate'), (.43, segue), (.56, ergue), (.65, racha, 'bate'), (.76, {**racha, 'baixa': .50}), (.91, {**Z, **pes((.05, 0, .22, 0), (.05, .07, -.10, 8)), 'baixa': .14, 'leva': .04, 'tronco': (6, 0, 0)}), (1, Z))
susto = cena((0, guarda()), (.13, duas({}, ((.85, -.3, .3), (.7, -.1, .7)), ((.85, -.2, .3), (.7, .3, .6)), (0, 0, 0), (40, 0, 0)), 'bate'), (.44, duas({}, ((.6, -.75, .2), (.1, -.5, .85)), ((.5, -.7, .5), (-.1, .1, 1.)), (0, 0, 0), (50, 0, 0))), (1, guarda()))
fim = duas(par('saia', 40), ((.55, -.80, .20), (.35, -.85, .35)), ((.45, -.72, .52), (.0, -.55, .85)), (-30, 0, 0), (30, 0, 0)); cede = cena((0, guarda()), (.09, duas({}, ((.85, -.3, .3), (.7, -.1, .7)), ((.85, -.2, .3), (.7, .3, .6)), (0, 0, 0), (40, 0, 0)), 'bate'), (.42, fim, 'cai'), (1, fim))
vence = lambda f: duas({}, ((.72, .55, .15), (.30, .95, .08)), ((.72, .55, .15), (.30, .95, .08)), (0, 0, 0), (0, 0, 0))
ronda = marcha(m, .90, .24, .63, 14, 30, 18, .05, (.09, .05), 6, (7, 12), (5, 5), -7, 1.2, lambda c: {'E': ((.66, -.72, .12 + .22 * c), (.42, -.40, .75)), 'D': ((.66, -.72, .12 - .22 * c), (.42, -.40, .75))}, lambda c, s, t: {**pano(16 + 5 * np.cos(4 * np.pi * (t - .1)), 4 * np.cos(4 * np.pi * (t - .15))), **par('foice', 30)})
anima_bipede(m, ((.62, -.78, .08), (.38, -.80, .45)), 'garra', 'joelho', passo=22, pesado=.15, cenas=dict(ataque=abre, andar=ronda), tempos=dict(ataque=1.9, andar=1.2), troca=dict(espera=guarda, dano=susto, queda=cede, vitoria=vence))
if __name__ == '__main__': salva(m, __file__)
