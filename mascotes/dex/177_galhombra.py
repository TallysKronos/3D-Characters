"""177 Galhombra: inseto de galho e folha, mascara creme, tenda triangular de papel nas costas, seis patas de vara e rabiola de contas."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote
from medidas import *
CREM, FOLHA, OURO, TIJOLO, CASCO, CONTA = rampa('b49c80', 'dccab0', 'f6ecd8', 'fffcf2'), rampa('2c5410', '4c8018', '78ac24', 'acd44c'), rampa('8c5c10', 'c88c14', 'e8b024', 'fcdc70'), rampa('5c2010', '90381c', 'b45030', 'd87c54'), rampa('28140c', '482618', '6c3c28', '98644c'), rampa('700c14', 'ac1420', 'dc2834', 'f87468'); TINTA = rampa('141c08'); cr, fo, ou, ti, cs, cn = (liso(r, .08) for r in (CREM, FOLHA, OURO, TIJOLO, CASCO, CONTA))
m = Mascote('Galhombra', (1024, 1024), 8000)
PE = {'b': (.150, .380), 'm': (.400, -.030), 't': (.270, -.420)}
quadrupede(m, (0, .400, -.080), (0, .400, .030), (0, .520, .160), (.040, .390, .100), (.092, .345, .235), (.134, .070, .350), (.045, .385, -.110), (.150, .350, -.240), (.246, .070, -.386))
for o, pai, q in (('meia', 'quadril', (.050, .385, -.010)), ('meia2', 'meia', (.205, .360, -.020)), ('meia3', 'meia2', (.366, .070, -.030)), ('antena', 'cabeca', (.024, .640, .215)), ('asa', 'tronco', (.050, .560, -.070)), ('asab', 'tronco', (.056, .490, -.100))): m.osso(o, pai, q, True)
p = Pele(m, 900, .0100, .018)
p.gomo('tronco', [(0, .335, -.215, .024, .024), (0, .358, -.150, .066, .056), (0, .385, -.050, .082, .068), (0, .400, .050, .070, .062), (0, .430, .120, .040, .040)], [('quadril', 0), ('tronco', 2)], frente=H); p.gomo('pescoco', [(0, .425, .110, .034, .036), (0, .490, .160, .030, .032)], [('tronco', 0), ('cabeca', 1)], .016)
p.gomo('cabeca', [(0, .580, .165, .066, .064), (0, .578, .230, .078, .074), (0, .545, .300, .052, .052), (0, .500, .360, .026, .030), (0, .452, .392, .008, .010)], 'cabeca', .014, frente=H); p.gomo('cenho', [(.030, .612, .262, .016), (.072, .624, .206, .018)], 'cabeca', .012)
def couro(t):
    a, y, z = abs(t.x), t.y, t.z; lz = t.luz; t.cor(FOLHA, luz=lz * .64 + .26); s = z * 16; t.cor(FOLHA, t.eh('tronco') & (abs((s % 1) - .5) < .08), luz=.18); t.cor(FOLHA, t.eh('tronco') & (y < .36) & (a < .040), luz=lz * .5 + .46); c = t.eh('cabeca', 'cenho'); t.cor(CREM, c, luz=lz * .60 + .36)
    e = lambda z0, y0, rz, ry: ((z - z0 + .3 * (y - y0)) / rz) ** 2 + ((y - y0) / ry) ** 2 < 1; f = c & (a > .030); t.cor(TINTA, f & e(.252, .572, .040, .042), luz=0.); t.cor(FOLHA, f & e(.252, .572, .033, .035), luz=.42 + 6 * (.572 - y)); t.cor(TINTA, f & e(.256, .572, .014, .022), luz=0.); t.cor(CREM, f & e(.264, .586, .008, .009), luz=1.); t.cor(CREM, c & (z > .30) & (abs(a - .012) < .003) & (y < .52), luz=.25); return t.img
p.faz(couro, [((0, .560, .270), .08, 2.6)])
for s, a in ((1, .0),): m.tubo('cabeca', [(.026, .496, .310, .014, .012), (.030, .462, .330, .008, .008), (.022, .440, .345, 0, 0)], cr, 5, par=True, tampa=False)
# antenas com folha dupla
A = [(.024, .636, .212), (.040, .730, .196), (.036, .820, .250), (.052, .890, .330)]; friso(m, 'antena', A, .0125, ou, True, 6); fl = lambda t: (t.cor(FOLHA, luz=t.luz * .4 + .34 + .22 * (t.c > .5)), t.cor(FOLHA, abs(t.c - .5) < .05, luz=.18), t.img)[-1]
fol = lambda o, a, d, k, w, n: lamina(m, o, [(*(V(*a) + V(*d) * k * f), w * q) for f, q in ((0, .14), (.24, .74), (.52, 1.), (.80, .62), (1, .0))], .012, fl, n, .012); fol('antena', A[3], (.55, .45, .70), .165, .040, (.2, .8, -.5)); fol('antena', A[2], (.72, .30, .62), .120, .034, (.1, .9, -.4))
for o, a, d, k, w in (('asa', (.050, .550, -.070), (.56, .72, -.62), .430, .094), ('asab', (.056, .480, -.100), (.80, .56, -.66), .400, .088)): fol(o, a, tuple(uni(V(*d))), k, w, (.62, .10, .78))
# tenda: ripas de tijolo, papel creme e emblema de folha
TE, TF, TR = V(.092, .708, -.040), V(.120, .455, .150), V(.128, .372, -.170); esp = lambda P: V(-P[0], P[1], P[2])
def papel(t):
    t.cor(CREM, luz=t.luz * .4 + .50); z, y = t.z + .012, t.y - .508; k = 1.0; q = lambda P: poli(abs(z), y, P); t.cor(FOLHA, q([(0, .064), (.014, .034), (.040, .036), (.030, .012), (.044, -.006), (.016, -.030), (0, -.040)]), luz=.55); t.cor(FOLHA, (abs(z) < .004) & (y < .040) & (y > -.058), luz=.25); return t.img
L2 = lambda A_, B_, C_, n=4: [[mx(mx(A_, B_, u), mx(A_, C_, u), v) for v in (0, .5, 1)] for u in np.linspace(0.02, 1, n)]
chapa(m, 'tronco', L2(TE, TF, TR), .010, papel, (1, .2, 0), True, 1.6); chapa(m, 'tronco', [[TE, (0, .708, -.040), esp(TE)], [mx(TE, TF, .5), (0, .582, .058), esp(mx(TE, TF, .5))], [TF, (0, .455, .154), esp(TF)]], .010, cr, (0, .5, 1), False, 1.2); chapa(m, 'tronco', [[TE, (0, .708, -.040), esp(TE)], [mx(TE, TR, .5), (0, .540, -.106), esp(mx(TE, TR, .5))], [TR, (0, .372, -.176), esp(TR)]], .010, cr, (0, .4, -1), False, 1.2)
for a, b in ((TE, TF), (TF, TR), (TR, TE)): friso(m, 'tronco', [a, b], .0130, ti, True, 4)
for a in (TE, TF, TR): friso(m, 'tronco', [a, esp(a)], .0130, ti, False, 4)
for a, r in ((TE, .026), (TF, .019), (TR, .019)): bola(m, 'tronco', a, r, ou, True, 8)
# seis patas de vara com casco
for os_, a, b, c in ((('braco', 'antebraco', 'mao'), (.040, .390, .100), (.092, .345, .235), (.134, .070, .350)), (('meia', 'meia2', 'meia3'), (.050, .385, -.010), (.205, .360, -.020), (.366, .070, -.030)), (('coxa', 'canela', 'pe'), (.045, .385, -.110), (.150, .350, -.240), (.246, .070, -.386))):
    a, b, c = V(*a), V(*b), V(*c); friso(m, os_[0], [a, b], .0190, ou, True, 6); friso(m, os_[1], [b - uni(c - b) * .004, c + uni(c - b) * .012], .0175, ou, True, 6); bola(m, os_[1], b, .0215, ou, True, 6); d = uni(c - b); e = V(c[0], 0, c[2]) + V(d[0], 0, d[2]) * .050; m.tubo(os_[2], [(*(c - d * .010), .021, .021), (*(mx(c, e, .5)), .027, .029), (*(e + V(0, .008, 0)), .024, .028)], cs, 6, (0, 0, 1), True)
# rabiola: cordao, contas vermelhas e petalas creme e verdes
R = rabo(m, [(0, .392, -.180), (0, .405, -.260), (0, .352, -.350), (0, .290, -.440), (0, .200, -.510), (0, .120, -.560)], (0, 1, 3, 5), .0100, ou, n=5)
pet = lambda o, a, d, k, w, c, n=(1, 0, .2): lamina(m, o, [(*(V(*a) + V(*d) * k * f), w * q) for f, q in ((0, .3), (.45, 1.), (.75, .8), (1, 0.))], .010, c, n, .006, False)
for o, i, s in (('cauda1', 1, 1), ('cauda2', 3, 1), ('cauda3', 4, 1), ('cauda3', 5, 1)): bola(m, o, R[i], .0240, cn, n=8); pet(o, R[i], uni(V(.30, -.62, -.62)), .130, .030, cr); pet(o, R[i], uni(V(-.30, -.90, -.10)), .112, .026, fo)
an = lambda a, z=0.: par('antena', a, 0, z); AZ = lambda y, z: {**par('asa', 0, y, z), **par('asab', 0, y * .8, z * .8)}
def investida(Z, pn, P):                                                   # recua agachado, folhas fecham; dispara, espeta com a mascara e abre as quatro folhas de susto
    arma = {**P((.02, 0, .14, 0), (.02, 0, .14, 0), (.03, 0, .14, 0)), 'baixa': .26, 'leva': -.06, 'quadril': (-4, 0, 0), 'tronco': (-4, 0, 0), 'cabeca': (-26, 0, 0), **an(-26), **AZ(-16, 0)}; trava = {**arma, 'baixa': .36, 'leva': -.09, 'cabeca': (-34, 0, 0), **an(-36)}
    fura = {**P((0, .04, .50, 0), (0, 0, .34, 0), (0, 0, -.30, 0)), 'baixa': .16, 'leva': .22, 'quadril': (10, 0, 0), 'tronco': (8, 0, 0), 'cabeca': (30, 0, 0), **an(30), **AZ(-20, -8)}; abre = {**P((0, 0, .46, 0), (0, 0, .30, 0), (0, 0, -.26, 0)), 'baixa': .02, 'leva': .20, 'quadril': (-12, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (-8, 0, 0), **an(-14, 14), **AZ(34, 20)}; treme = lambda s: {**abre, 'cabeca': (-8, 9 * s, 0), **AZ(34, 20 + 9 * s)}
    return cena((0, Z), (.16, arma), (.30, trava), (.40, fura, 'cai'), (.45, {**fura, 'baixa': .20}), (.56, abre, 'bate'), (.63, treme(1)), (.70, treme(-1)), (.86, {**P((0, .06, .10, 0), (0, 0, .04, 0)), 'baixa': .06, 'leva': .06, **AZ(8, 4)}), (1, Z))
tripe = marcha4(.46, (.16, .16), .56, 0, 0, 6, .0, (.0, .5, .0, .5), (.06, .02), (0, 0), (3, 2), (2, 2), (0, 3), lambda u: {**an(7 * np.cos(2 * u(-.12)), 3 * np.sin(u())), **AZ(4 * np.cos(2 * u(-.1)), 3 * np.cos(2 * u(-.2))), 'cauda1': (5 * np.cos(2 * u(-.1)), 8 * np.sin(u(-.1)), 0), 'cauda2': (5 * np.cos(2 * u(-.2)), 9 * np.sin(u(-.2)), 0), 'cauda3': (6 * np.cos(2 * u(-.3)), 10 * np.sin(u(-.3)), 0)})
anima_quadrupede(m, 14, nuca=.6, cenas=dict(ataque=investida, andar=tripe), tempos=dict(ataque=1.5, andar=.7), mexe={'antena': (6, 0, 3), 'asa': (0, 4, 3), 'asab': (0, 4, 3)})
if __name__ == '__main__': salva(m, __file__)
