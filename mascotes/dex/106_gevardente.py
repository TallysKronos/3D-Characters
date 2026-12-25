"""106 Gevardente: hiena vermelha de crina de laminas, mascara branca comprida, arreio de bambu e cauda de corda com lamina."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote, V, rampa, uni
from armadura import *
from cenas import *
from pele import Pele, reta, tomba

VERM, GRAF, BR, CINZA = rampa('4a0e18', '8a1c20', 'b8302e', 'e0604c'), rampa('120e18', '241d28', '3a313e', '655868'), rampa('a08080', 'dcc6b4', 'fbf0e0', 'fffcf6'), rampa('3e3a44', '6a666e', '94909a', 'c4c0c8'); TINTA = rampa('0e090c')
vm, gr, br, cz = liso(VERM, .06), liso(GRAF, .10), liso(BR, .08), liso(CINZA, .10); m = Mascote('Gevardente', (1024, 1024), 6500)
quadrupede(m, (0, .520, -.220), (0, .530, .030), (0, .555, .310), (.115, .480, .205), (.158, .285, .165), (.185, .062, .255), (.100, .470, -.260), (.150, .275, -.335), (.172, .060, -.395)); m.osso('orelha', 'cabeca', (.070, .645, .372), True); m.osso('crina1', 'tronco', (0, .610, .180)); m.osso('crina2', 'tronco', (0, .620, .0)); m.osso('crina3', 'quadril', (0, .610, -.180))
C0, G0 = (0, .600, .340), 34
p = Pele(m, 2300, .0105, .045)
p.gomo('corpo', [(0, .560, -.360, .050, .055), (0, .545, -.280, .092, .098), (0, .550, -.170, .082, .086), (0, .565, -.060, .066, .074), (0, .545, .050, .098, .118), (0, .520, .160, .126, .150), (0, .555, .260, .092, .112), (0, .590, .335, .066, .080)], [('quadril', 0), ('tronco', 3), ('cabeca', 6)], frente=(0, 1, 0))
p.gomo('ombro', [(.070, .600, .165, .060, .080), (.120, .490, .205, .066, .092), (.142, .390, .185, .050, .064)], 'braco', .05); p.gomo('perna', [(.146, .400, .182, .046, .054), (.158, .290, .165, .034, .040)], 'braco', .03)
p.gomo('punho', [(.158, .290, .165, .035, .040), (.168, .215, .190, .036, .042), (.178, .120, .232, .027, .031), (.183, .070, .250, .034, .036)], 'antebraco', .02); p.gomo('pata', [(.183, .056, .236, .040, .042), (.188, .040, .290, .056, .038)], 'mao', .02)
p.gomo('anca', [(.062, .580, -.250, .058, .090), (.108, .480, -.262, .070, .110), (.136, .380, -.262, .056, .078), (.150, .290, -.315, .036, .044)], 'coxa', .05); p.gomo('jarrete', [(.150, .295, -.318, .034, .042), (.158, .200, -.372, .028, .036), (.168, .110, -.404, .026, .030), (.171, .070, -.400, .033, .035)], 'canela', .02); p.gomo('pata', [(.171, .056, -.400, .038, .040), (.176, .040, -.350, .053, .036)], 'pe', .02)
for d in (-1, 0, 1): p.gomo('dedo', [(.188 + d * .036, .034, .290, .021, .026), (.190 + d * .044, .030, .345 - abs(d) * .014, .022, .026)], 'mao', .008); p.gomo('dedo', [(.176 + d * .034, .032, -.350, .020, .024), (.178 + d * .042, .029, -.300 - abs(d) * .012, .021, .025)], 'pe', .008)
p.gomo('cabeca', tomba([(0, .620, .345, .074, .078), (0, .632, .405, .082, .080), (0, .612, .465, .058, .062), (0, .590, .540, .037, .043), (0, .576, .620, .026, .031), (0, .572, .655, .021, .023)], G0, C0), 'cabeca', .03, frente=(0, 1, 0), quad=2.5)
p.gomo('cenho', tomba([(.012, .668, .470, .014), (.050, .682, .440, .017), (.082, .690, .395, .012)], G0, C0), 'cabeca', .02); p.gomo('face', tomba([(.066, .605, .420, .022), (.090, .585, .350, .026)], G0, C0), 'cabeca', .03)
p.gomo('orbita', tomba([(.036, .640, .488, .013), (.070, .650, .445, .012)], G0, C0), 'cabeca', .012, cava=True); p.gomo('boca', tomba([(.014, .553, .640, .0055), (.032, .553, .540, .0055), (.056, .568, .450, .005)], G0, C0), 'cabeca', .008, cava=True)
def couro(t):
    a, y, z = reta(t, G0, C0); cab = t.eh('cabeca', 'cenho', 'face', 'orbita', 'boca'); t.cor(VERM, luz=t.luz + .04)
    t.cor(GRAF, t.eh('corpo') & (t.y > .628 + .015 * np.sin(t.z * 42)), luz=t.luz + .08)
    for g, s0, s1 in (('ombro', .30, .36), ('anca', .30, .36)): t.cor(VERM, t.eh(g) & (abs(t.s - s0 - .10 * np.sin(t.p[..., 2] * 22)) < .014) & (t.n[..., 0] > .35), luz=.06)       # corte de musculo
    t.cor(CINZA, t.eh('punho', 'jarrete') & (t.s < .80), luz=t.luz + .05); t.cor(BR, t.eh('dedo'), luz=t.luz * .6 + .38)
    t.cor(BR, cab & ((z > .395) | (y > .655 + .5 * np.clip(.395 - z, 0, 1))), luz=t.luz * .62 + .36); f = cab & (z > .385)
    t.cor(VERM, f & poli(a, y, [(.016, .672), (.024, .720), (.046, .712), (.040, .676)]), luz=t.luz * .8); t.cor(VERM, f & poli(a, y, [(.054, .612), (.110, .650), (.110, .600), (.066, .586)]), luz=t.luz * .8)
    t.cor(TINTA, f & poli(a, y, [(.016, .624), (.032, .652), (.078, .676), (.072, .640), (.044, .622)]), luz=0.); t.cor(rampa('fff2ec'), f & poli(a, y, [(.026, .630), (.036, .646), (.066, .660), (.060, .638), (.042, .627)]), luz=.5); t.cor(rampa('d8203c'), f & (((a - .046) / .0125) ** 2 + ((y - .642) / .0135) ** 2 < 1) & poli(a, y, [(.026, .628), (.036, .646), (.066, .660), (.060, .638), (.042, .626)]), luz=.5); t.cor(TINTA, f & (((a - .046) / .004) ** 2 + ((y - .642) / .010) ** 2 < 1), luz=0.)
    t.cor(TINTA, cab & (z > .640) & (y > .570), luz=.0); t.cor(TINTA, t.eh('boca') & (t.oc > .25), luz=0.); return t.img
p.faz(couro, [(tomba([(0, .620, .470)], G0, C0)[0], .13, 3.2), ((.188, .035, .300), .07, 2.), ((.176, .035, -.340), .07, 1.8)])
# mascara: tufos da face, dentes, orelhas em lamina
tm = lambda *P: tomba(P, G0, C0)
for a, b_, c, r in (((.066, .640, .395), (.112, .655, .330), (.150, .715, .250), .028), ((.068, .600, .400), (.120, .585, .345), (.168, .600, .270), .030), ((.054, .560, .400), (.092, .530, .355), (.122, .510, .290), .024), ((.016, .700, .400), (.030, .775, .355), (.038, .850, .270), .026)): mecha(m, 'cabeca', *tm(a, b_, c), r, br, True, .45, 5)
garras(m, 'cabeca', [tuple(tm((.022, .560, .610), (.024, .534, .616))), tuple(tm((.030, .560, .560), (.033, .536, .564)))], .0065, br)
def ore(t): t.cor(BR, luz=t.luz * .5 + .44); t.cor(VERM, (t.u < .36) & (t.v < .90), luz=t.luz * .8 - .1); return t.img
m.tubo('orelha', tm((.064, .672, .362, .040, .022), (.086, .745, .342, .042, .020), (.110, .830, .306, .024, .012), (.128, .915, .262, 0, 0)), ore, 8, (.4, 0, 1), True, 1.4)
# crina: laminas largas que se cobrem, do alto da cabeca ate a garupa
def cr(t): t.cor(GRAF, luz=t.luz * .55 + .16 + .34 * t.r + .10 * (t.c < .5)); return t.img
for o, z, y, L, x0 in (('crina1', .315, .640, .27, 0), ('crina1', .235, .655, .37, 0), ('crina1', .145, .655, .43, 0), ('crina2', .055, .645, .43, 0), ('crina2', -.035, .640, .39, 0), ('crina3', -.125, .632, .33, 0), ('crina3', -.210, .622, .26, 0), ('crina1', .270, .640, .30, .050), ('crina1', .175, .640, .35, .062), ('crina2', .080, .632, .34, .066), ('crina2', -.015, .626, .31, .060), ('crina3', -.110, .620, .27, .056), ('crina3', -.190, .610, .21, .050)):
    e = V(x0 * 2.6, L * .80, -L * .74); w = .050 + .055 * L; a = V(x0, y - .04, z); lamina(m, o, [(*a, w * .75), (*(a + e * .30 + V(0, .018, .034)), w * 1.12), (*(a + e * .66 + V(0, .018, .020)), w * .86), (*(a + e), .002)], .016, cr, (1, .1, 0) if x0 else (1, 0, 0), .022 if x0 else .014, bool(x0))
# arreio de bambu: vareta do lombo, nos vermelhos, membrana recortada
L_ = [V(.036, .672, .330), V(.078, .668, .205), V(.090, .645, .060), V(.084, .632, -.080), V(.076, .628, -.220), V(.028, .612, -.365)]
def me(t): t.cor(GRAF, luz=t.luz * .4 + .30 + .16 * ((t.c * 4 % 1) < .5) - .10 * t.r); return t.img
T1 = L_[1:4]; chapa(m, 'tronco', [T1, [V(.186, .590, .225), V(.176, .575, .065), V(.140, .560, -.080)], [V(.226, .430, .245), V(.200, .490, .070), V(.166, .445, -.085)]], .010, me, (1, .2, 0), True, 1.1); T2 = [V(.086, .634, -.070), V(.078, .628, -.205), V(.040, .616, -.335)]; chapa(m, 'quadril', [T2, [V(.146, .560, -.075), V(.184, .570, -.225), V(.130, .555, -.370)], [V(.168, .440, -.090), V(.208, .480, -.235), V(.176, .400, -.420)]], .010, me, (1, .2, 0), True, 1.1)
cana(m, 'tronco', L_[:4], .0160, br, 1.35); cana(m, 'quadril', [L_[3], L_[4], L_[5]], .0155, br, 1.35)
for o, P in (('tronco', [L_[1], V(.190, .592, .227), V(.230, .428, .247), V(.204, .490, .070), V(.170, .442, -.085)]), ('tronco', [L_[2], V(.180, .577, .065), V(.204, .490, .070)]), ('quadril', [L_[4], V(.188, .572, -.225), V(.212, .480, -.235)]), ('quadril', [V(.170, .438, -.090), V(.212, .480, -.235), V(.180, .396, -.422), V(.134, .555, -.372), L_[5]])): friso(m, o, P, .0105, br, True, 4)
[no_flor(m, o, p_, .024, .0195, vm, (.8, .6, 0), True, 5) for o, p_ in (('tronco', L_[1]), ('tronco', L_[3]), ('quadril', L_[5]))]
# punhos em V, tornozeleira de corda, garras
chapa(m, 'antebraco', [arco((.160, .172), .050, .056, .318, -125, 145, 7, -.050), arco((.164, .180), .044, .050, .268, -125, 145, 7, .030)], .012, br, (0, 0, 1)); chapa(m, 'canela', [arco((.150, -.330), .046, .052, .318, -125, 145, 7, -.045), arco((.153, -.348), .040, .046, .268, -125, 145, 7, .030)], .012, br, (0, 0, 1))
[aro(m, o, c, .038, .042, .0115, vm, 8, (0, 1, .25 * s), True) for o, c, s in (('antebraco', (.177, .132, .226), -1), ('antebraco', (.180, .110, .236), -1), ('canela', (.165, .128, -.400), 1), ('canela', (.168, .106, -.402), 1))]
garras(m, 'mao', [((.190 + d * .044, .036, .352 - abs(d) * .014), (.192 + d * .050, .004, .418 - abs(d) * .018)) for d in (-1, 0, 1)], .0170, gr); garras(m, 'pe', [((.178 + d * .042, .035, -.294 - abs(d) * .012), (.180 + d * .048, .004, -.236 - abs(d) * .014)) for d in (-1, 0, 1)], .0155, gr)
# cauda de corda torcida, com lamina branca e vermelha
Q = [V(*p_) for p_ in ((0, .590, -.365), (.030, .575, -.460), (.105, .585, -.535), (.170, .660, -.565), (.175, .755, -.545), (.125, .830, -.515), (.060, .885, -.495), (.030, .960, -.490))]
for i, (a, b_) in enumerate(((0, 2), (2, 5), (5, 7))):
    m.osso(f'cauda{i + 1}', 'quadril' if i == 0 else f'cauda{i}', Q[a]); P = Q[a:b_ + 1]; D = np.r_[0, np.cumsum([np.linalg.norm(q - p_) for p_, q in zip(P, P[1:])])]; at = lambda s: V(*[np.interp(s, D, [p_[k] for p_ in P]) for k in range(3)]); n = max(3, round(D[-1] / .034))
    for k in range(n): p_, q = at(D[-1] * max(0, k - .2) / n), at(D[-1] * (k + 1.1) / n); d = uni(q - p_); l = uni(np.cross(d, V(.3, 1, .2))) * .008 * (1 if k % 2 else -1); m.tubo(f'cauda{i + 1}', [(*(p_ - l), .019, .019), (*((p_ + q) / 2 + l), .0305, .0305), (*(q - l), .019, .019)], [vm, gr][k % 2], 6, (1, .1, 0), tampa=False, livre=True)
m.osso('fita1', 'cauda3', Q[7]); bola(m, 'fita1', Q[7], .036, vm, n=7); lamina(m, 'fita1', [(.030, .965, -.490, .026), (-.004, 1.060, -.484, .058), (-.080, 1.135, -.470, .048), (-.210, 1.170, -.455, .002)], .014, lambda t: (t.cor(VERM, luz=t.luz * .6 + .26), t.cor(BR, t.c > .56, luz=t.luz * .5 + .44), t.img)[-1], (0, 0, 1), .014, False)
cri = lambda a: {'crina1': (a, 0, 0), 'crina2': (a, 0, 0), 'crina3': (a, 0, 0)}; rabo = lambda a, b=None, y=0: {'cauda1': (a, y, 0), 'cauda2': (a if b is None else b, y, 0), 'cauda3': (a if b is None else b, y, 0)}; orel = lambda x: par('orelha', x)
def contorna(Z, pn, P):                                                    # concept: contorna o alvo em arco, freia nas patas e morde de baixo para cima
    lado = {**P((.10, 0, .40, 0), (-.06, 0, .10, 0), (.05, 0, .20, 0), (.05, 0, -.10, 0)), 'pos': (.07, 0, -.10 * pn.L), 'baixa': .26, 'quadril': (3, 14, -5), 'tronco': (4, 16, -4), 'cabeca': (2, -30, 8), **cri(10), **rabo(6, 2, -14), **orel(-16)}
    freia = {**P((.10, 0, .54, 0), (.10, 0, .40, 0), (.08, 0, .16, 0), (.08, 0, .04, 0)), 'pos': (.05, 0, -.18 * pn.L), 'baixa': .40, 'quadril': (12, 8, 0), 'tronco': (6, 6, 0), 'cabeca': (6, -12, 0), **cri(-16), **rabo(18, 10), **orel(-26)}
    corre = {'leva': .20, 'salto': .10 * pn.H, 'quadril': (-4, 0, 0), 'tronco': (-4, 0, 0), 'cabeca': (-4, 0, 0), 'braco_D': (-66, 0, 0), 'braco_E': (-54, 0, 0), **par('antebraco', -2), **par('mao', -14), **par('coxa', 50), **par('canela', 6), **par('pe', 26), **cri(24), **rabo(26, 14), **orel(-34)}
    morde = {**P((.08, 0, .52, 0), (.08, 0, .36, 0), (.06, 0, -.30, 24), (.06, 0, -.46, 28)), 'baixa': .34, 'leva': .22, 'quadril': (6, -8, 0), 'tronco': (8, -12, 0), 'cabeca': (10, -16, -12), **cri(-14), **rabo(10, 4), **orel(-20)}
    ergue = {**morde, 'baixa': .18, 'quadril': (-4, 6, 0), 'tronco': (-6, 14, 0), 'cabeca': (-40, 18, 14), **cri(18), **rabo(-6, 6)}
    return cena((0, Z), (.16, lado), (.30, freia), (.37, {**freia, 'baixa': .46}), (.47, corre, 'bate'), (.55, morde, 'cai'), (.64, ergue, 'bate'), (.71, ergue), (.88, {**P((0, .10, .10, 6), (0, 0, .04, 0)), 'baixa': .12, 'leva': .05}), (1, Z))
ronda = marcha4(1.0, (.30, .24), .64, 4, 30, 40, .01, (.25, .75, .5, 0), (.12, .02), (2, 2), (5, 8), (4, 5), (2, 4), lambda u: {**cri(4 * np.cos(2 * u(-.15))), 'cauda1': (4, 8 * np.sin(u()), 0), 'cauda2': (2, 9 * np.sin(u(-.12)), 0), 'cauda3': (0, 10 * np.sin(u(-.24)), 0), **orel(-6 + 3 * np.cos(2 * u(-.2)))})
# sem prancha: ataque e andar feitos direto em codigo, pelas poses do concept
anima_quadrupede(m, 26, bote='mordida', nuca=.35, cenas=dict(ataque=contorna, andar=ronda), tempos=dict(ataque=1.7, andar=1.1), mexe={'crina1': (3, 0, 0), 'crina2': (3, 0, 0), 'crina3': (3, 0, 0), 'fita1': (4, 0, 4)})
if __name__ == '__main__': salva(m, __file__)
