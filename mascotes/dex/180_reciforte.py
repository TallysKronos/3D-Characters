"""180 Reciforte: caranguejo-fortaleza de casco verde com friso de ouro em degraus, no da sorte, folhas-pipa, seis patas de gomo e uma foice so."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lowpoly import Mascote
from medidas import *
MAR, OURO, CREM, CARVAO, ROSA = rampa('0c3834', '16544e', '24746a', '4ca898'), rampa('90580c', 'cc8c14', 'f4b824', 'fce07c'), rampa('b0987c', 'dcc8a8', 'f6ecd4', 'fffcf0'), rampa('1c161c', '322a34', '4a404c', '746878'), rampa('842058', 'c04080', 'e878ac', 'fcb8d4'); TINTA = rampa('0c1412'); ma, ou, cr, ca = (liso(r, .08) for r in (MAR, OURO, CREM, CARVAO))
m = Mascote('Reciforte', (1024, 1024), 9000)
quadrupede(m, (0, .440, -.060), (0, .440, .060), (0, .420, .240), (.210, .365, .150), (.300, .345, .260), (.250, .075, .400), (.210, .365, -.140), (.340, .355, -.250), (.410, .075, -.360))
for o, pai, q, l in (('meia', 'quadril', (.250, .370, -.005), True), ('meia2', 'meia', (.450, .375, -.020), True), ('meia3', 'meia2', (.590, .075, -.030), True), ('folha', 'tronco', (.110, .690, -.030), True), ('folhab', 'tronco', (.240, .640, -.040), True), ('foice1', 'tronco', (-.270, .400, .190), False), ('foice2', 'foice1', (-.400, .390, .240), False)): m.osso(o, pai, q, l)
# corpo creme por baixo
m.tubo('tronco', [(0, .230, -.300, .060, .030), (0, .300, -.200, .210, .110), (0, .310, .0, .280, .130), (0, .320, .200, .230, .110), (0, .340, .310, .130, .070)], cr, 12, (0, 1, 0), dens=1.1)
# casco: domo baixo com bico na frente; faixa de degraus em ouro
anel = lambda o, c, d, r, par_=True, h=.012: m.tubo(o, [(*(V(*c) + uni(V(*d)) * k * h), r * q, r * q) for k, q in ((-1, .90), (-.6, 1.), (.6, 1.), (1, .90))], ou, 8, tuple(uni(np.cross(V(*d), V(.31, .2, .9)))), par_, livre=not par_)
n = 18; hs = np.linspace(-np.pi, np.pi, n + 1); rr = lambda h: 1 + .13 * abs(np.sin(h)) ** 5 + .04 * np.cos(h); y0 = lambda h: .478 + .030 * np.cos(h) - .036 * abs(np.sin(h)) ** 3; Pc = lambda h, k, e=0.: V((.405 + e) * np.cos(k) ** 1.15 * np.sin(h) * (1 + (rr(h) - 1) * np.cos(k) ** 5), mx(y0(h), .715 + e, np.sin(k)), .020 + (.375 + e) * np.cos(k) ** 1.15 * np.cos(h) * rr(h))
def casco(t):
    t.cor(MAR, luz=t.luz * .60 + .26); ang = (t.c - .5) * 2 * np.pi; q = abs(ang) / np.pi; b = .20 + .055 * (((q * 4 + .25) % 1) > .5) + .05 * (q > .16) - .04 * (q < .08); t.cor(OURO, (t.r > b) & (t.r < b + .105), luz=t.luz * .5 + .40); t.cor(OURO, t.r < .055, luz=t.luz * .5 + .40); t.cor(MAR, (t.r < b) & (t.r > .055), luz=t.luz * .4 + .12); return t.img
chapa(m, 'tronco', [[Pc(h, k) for h in hs] for k in np.radians((0, 14, 32, 52, 72, 88))], .018, casco, (0, 1, 0), False, 1.6)
chapa(m, 'tronco', [[Pc(h, 0) for h in hs], [V(.27 * np.sin(h), .400, .02 + .25 * np.cos(h)) for h in hs]], .010, liso(CARVAO, .0), (0, -1, 0), False, .7)
# rosto: viseira verde de borda em degraus, olhos rosados, queixo creme e presas
def viseira(t):
    t.cor(MAR, luz=t.luz * .5 + .26); x, y = abs(t.x), t.y; b = .338 + .30 * x + .018 * (np.floor(x * 26) % 2); t.cor(OURO, y < b + .020, luz=t.luz * .5 + .40); t.cor(TINTA, poli(x, y, [(.058, .392), (.082, .420), (.172, .462), (.196, .452), (.180, .408), (.130, .382), (.080, .378)]), luz=0.); w = poli(x, y, [(.072, .394), (.092, .413), (.170, .449), (.182, .443), (.168, .412), (.128, .391), (.088, .386)]); t.cor(CREM, w, luz=1.); t.cor(ROSA, w & (((x - .126) / .026) ** 2 + ((y - .413) / .028) ** 2 < 1), luz=.52); t.cor(TINTA, w & (((x - .124) / .009) ** 2 + ((y - .413) / .017) ** 2 < 1), luz=0.); t.cor(CREM, w & (((x - .136) / .006) ** 2 + ((y - .424) / .006) ** 2 < 1), luz=1.); return t.img
xs = (-.300, -.200, -.100, 0, .100, .200, .300); chapa(m, 'cabeca', [[(x, .500 - .02 * abs(x), .405 - 1.5 * x * x) for x in xs], [(x, .430 + .10 * abs(x), .432 - 1.55 * x * x) for x in xs], [(x, .335 + .32 * abs(x), .440 - 1.6 * x * x) for x in xs]], .014, viseira, (0, 0, 1), False, 2.6)
def queixo(t): x, y = abs(t.x), t.y; t.cor(CREM, luz=t.luz * .5 + .22); t.cor(TINTA, (x < .070) & (y > .285 + .35 * x) & (y < .330) , luz=0.); t.cor(ROSA, (((x) / .032) ** 2 + ((y - .292) / .014) ** 2 < 1) & (y > .285 + .35 * x), luz=.5); t.cor(OURO, y < .185 + .42 * x, luz=t.luz * .5 + .40); return t.img
chapa(m, 'cabeca', [[(x * 1.0, .390 + .10 * abs(x), .405 - 1.5 * x * x) for x in xs], [(x * .72, .270 + .22 * abs(x), .400 - 1.5 * x * x) for x in xs], [(x * .16, .160 + .10 * abs(x), .330 - .3 * x * x) for x in xs]], .014, queixo, (0, -.3, 1), False, 1.8)
for x, k in ((.090, 1.), (.150, .72)): m.tubo('cabeca', [(x, .358, .408 - x * .28, .025 * k, .021 * k), (x + .003, .358 - .050 * k, .428 - x * .28, .021 * k, .018 * k), (x - .004, .358 - .120 * k, .418 - x * .28, 0, 0)], liso(CREM, .16), 6, par=True, tampa=False)
# placa de tras em losango
def placa_(t): t.cor(CREM, luz=t.luz * .5 + .38); t.cor(CREM, abs(((t.x / (.02 + abs(t.y - .16)) * 2.6 + .5) % 1) - .5) < .05, luz=.24); t.cor(OURO, (abs(t.x) > (.215 - .85 * abs(t.y - .335) * (t.y > .335) - 1.02 * np.maximum(.335 - t.y, 0)) - .026), luz=t.luz * .5 + .40); return t.img
chapa(m, 'quadril', [[(-.120, .440, -.318), (0, .450, -.352), (.120, .440, -.318)], [(-.215, .335, -.300), (0, .335, -.382), (.215, .335, -.300)], [(-.100, .222, -.312), (0, .222, -.360), (.100, .222, -.312)], [(0, .140, -.318)] * 3], .012, placa_, (0, 0, -1), False, 1.6)
# corda do alto com amarras, no da sorte e folhas-pipa
ar_ = [Pc(np.pi / 2 * s, k, .014) + V(0, 0, -.045) for s, k in ((-1, .30), (-1, .62), (-1, 1.0), (1, 1.555), (1, 1.0), (1, .62), (1, .30))]; friso(m, 'tronco', ar_, .0155, cr, False, 6); [no(m, 'tronco', tuple(ar_[i]), .026, ou, tuple(uni(V(1, 0, 0) if i == 3 else ar_[i + 1] - ar_[i - 1])), n=6) for i in (1, 2, 3, 4, 5)]
def pf(x, y, d=.020):                                                      # ponto na frente do casco
    k = np.arcsin(np.clip((y - .494) / (.715 - .494), 0, 1)); return Pc(np.arcsin(np.clip(x / (.405 * np.cos(k) ** 1.15), -1, 1)), k, d)
cs_ = lambda c, a, b, g, N=8: [pf(c[0] + a * np.cos(q) * np.cos(g) - b * np.sin(q) * np.sin(g), c[1] + a * np.cos(q) * np.sin(g) + b * np.sin(q) * np.cos(g)) for q in np.linspace(0, 2 * np.pi, N + 1)]
for c, a, b, g in (((-.052, .592), .044, .021, .0), ((.052, .592), .044, .021, .0), ((0, .632), .030, .021, np.pi / 2), ((0, .548), .034, .023, np.pi / 2)): friso(m, 'tronco', cs_(c, a, b, g), .0092, ou, False, 5)
bola(m, 'tronco', pf(0, .592, .024), .021, ou, n=8); friso(m, 'tronco', [pf(0, .655, .018), Pc(0, 1.25, .016), ar_[3]], .0105, ou, False, 5)
def fol(t): t.cor(MAR, luz=t.luz * .4 + .34); t.cor(OURO, (abs(t.c - .5) > .36) | (t.r > .92), luz=t.luz * .4 + .46); x, y = t.c - .5, t.r - .56; d = np.hypot(x * .8, y); t.cor(CREM, ((abs(d - .17) < .055) & (x > -.10)) | ((abs(x - .10 + .5 * (y + .16)) < .06) & (y < -.02) & (y > -.34)), luz=.80); return t.img
for o, a, b, w in (('folha', (.110, .690, -.030), (.200, 1.0, -.210), .074), ('folhab', (.240, .640, -.040), (.430, .870, -.220), .068)): a, b = V(*a), V(*b); lamina(m, o, [(*mx(a, b, f), w * k) for f, k in ((0, .30), (.30, .74), (.62, 1.08), (.86, .92), (1, .0))], .016, fol, (.50, .30, .82), .010, dens=1.3); anel(o, a, b - a, .034)
# seis patas de gomo com anel de ouro e casco creme
def perna(os_, a, b, c):
    a, b, c = V(*a), V(*b), V(*c); up = V(0, .030, 0); m1 = mx(a, b, .5) + up; m2 = mx(b, c, .42) + V((c[0] - b[0]) * .18, 0, (c[2] - b[2]) * .18)
    for o, P, r in ((os_[0], [a, m1, b], (.034, .040, .036)), (os_[1], [b, m2, c + V(0, .010, 0)], (.036, .037, .030))):
        friso(m, o, P, sum(r) / 3, ca, True, 7)
    anel(os_[1], b, uni(b - a) + uni(m2 - b), .045); anel(os_[0], mx(a, m1, .45), m1 - a, .044); anel(os_[1], m2, c - b, .043); anel(os_[2], c + V(0, .020, 0), (0, 1, 0), .042); m.tubo(os_[2], [(*(c + V(0, .020, 0)), .034, .034), (c[0], .046, c[2] + .004, .050, .052), (c[0], 0, c[2] + .010, .060, .064)], cr, 8, (0, 0, 1), True)
perna(('braco', 'antebraco', 'mao'), (.210, .365, .150), (.300, .345, .260), (.250, .075, .400)); perna(('meia', 'meia2', 'meia3'), (.250, .370, -.005), (.450, .375, -.020), (.590, .075, -.030)); perna(('coxa', 'canela', 'pe'), (.210, .365, -.140), (.340, .355, -.250), (.410, .075, -.360))
# foice da direita: braco de gomo e lamina em meia-lua
friso(m, 'foice1', [(-.250, .400, .180), (-.330, .430, .215), (-.410, .395, .245)], .036, ca, False, 7); anel('foice1', (-.330, .430, .215), (-1, .0, .3), .046, False)
P = [(-.385, .300, .240), (-.430, .385, .250), (-.525, .425, .262), (-.620, .372, .275), (-.664, .260, .288), (-.632, .148, .300), (-.560, .066, .310), (-.488, .020, .318)]; Rf = (.034, .072, .098, .106, .100, .078, .044, .0); Tn = uni(np.gradient(np.array(P), axis=0))
def foi(t): t.cor(CARVAO, luz=t.luz * .6 + .24); t.cor(CREM, (t.u < .40) & (t.v > .30), luz=t.luz * .4 + .48); t.cor(OURO, (abs(t.u - .44) < .05) & (t.v > .28) | (abs(t.v - .29) < .030), luz=t.luz * .4 + .44); return t.img
m.tubo('foice2', [(*q, r * .60, r) for q, r in zip(P, Rf)], foi, 10, (1, -.25, 0), tampa=True, tang=list(Tn), corte=[(0, 0, 1)] * len(P), livre=True, dens=1.6); bola(m, 'foice2', (-.386, .318, .252), .042, ou, n=9)
# cauda: cordao trancado que sobe para a esquerda e bandeira de raio
C = [V(*q) for q in ((.120, .600, -.250), (.200, .560, -.330), (.290, .560, -.400), (.370, .620, -.450), (.410, .710, -.480), (.420, .770, -.490))]; m.osso('cauda1', 'quadril', C[0]); m.osso('cauda2', 'cauda1', C[2]); m.osso('cauda3', 'cauda2', C[5])
def tran(t): k = (t.v * 2.6 + t.u) % 1; t.cor(CREM, luz=t.luz * .5 + .40); t.cor(MAR, k < .5, luz=t.luz * .5 + .26); return t.img
for o, i, j in (('cauda1', 0, 2), ('cauda2', 2, 5)): m.tubo(o, [(*q, .031, .031) for q in C[i:j + 1]], tran, 7, (0, 0, 1), tampa=False, livre=True, dens=1.4)
no(m, 'cauda1', tuple(C[0]), .040, ou, (1, -.4, -.8), n=7); no(m, 'cauda3', tuple(C[5]), .038, ou, (.1, 1, 0), n=7)
def raio_(t): t.cor(MAR, luz=t.luz * .4 + .34); t.cor(CREM, t.c > .34, luz=t.luz * .4 + .50); t.cor(OURO, t.c > .70, luz=t.luz * .4 + .46); return t.img
u, v = V(.115, .022, -.050), V(-.016, .058, .008); b0 = C[5] + V(.0, .028, 0); G = []
for i, e in ((0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)): q = b0 + u * i * .66 + v * e * .8; G.append([q + v * 1.7 * k - u * .12 * k for k in (0, .5, 1)])
chapa(m, 'cauda3', G, .014, raio_, (.4, 0, 1), False, 1.4)
fo = lambda y, z=0.: {**par('folha', y, 0, z), **par('folhab', y, 0, z)}; fc = lambda a, b=(0, 0, 0): {'foice1': a, 'foice2': b}; rab = lambda a, y=0: {'cauda1': (a, y, 0), 'cauda2': (a * .8, y, 0), 'cauda3': (a * .6, y, 0)}
def ceifa(Z, pn, P):                                                       # firma as seis patas, leva a foice para tras, varre na horizontal e trava a ponta no chao
    arma = {**P((.05, 0, .06, 0), (.05, 0, .06, 0), (.05, 0, .06, 0)), 'baixa': .22, 'leva': -.04, 'quadril': (-3, -14, 0), 'tronco': (-3, -12, -6), 'cabeca': (4, 14, 0), **fc((0, -40, -26), (0, -10, -46)), **fo(-10), **rab(-8, 10)}; trava = {**arma, 'baixa': .30, 'leva': -.06, 'quadril': (-4, -18, 0), 'tronco': (-4, -16, -8), **fc((0, -52, -34), (0, -14, -56))}
    varre = {**P((.06, 0, .30, 0), (.06, 0, .22, 0), (.05, 0, -.14, 0)), 'baixa': .26, 'leva': .10, 'quadril': (5, 14, 0), 'tronco': (5, 16, 4), 'cabeca': (-2, -12, 0), **fc((0, 62, 6), (0, 34, 16)), **fo(14, 4), **rab(16, -14)}; passa = {**varre, 'baixa': .32, 'quadril': (7, 18, 0), 'tronco': (7, 20, 5), **fc((0, 74, 8), (0, 42, 20))}
    return cena((0, Z), (.18, arma), (.33, trava), (.44, varre, 'cai'), (.51, passa, 'bate'), (.62, passa), (.84, {**P((.02, .05, .08, 0), (0, 0, .04, 0)), 'baixa': .08, 'leva': .03, **fc((0, 14, -6), (0, 6, -8)), **fo(-3)}), (1, Z))
tripe = marcha4(.40, (.16, .16), .60, 0, 0, 5, .0, (.0, .5, .0, .5), (.08, .03), (0, 0), (4, 3), (3, 3), (0, 2), lambda u: {**fo(5 * np.cos(2 * u(-.12)), 3 * np.sin(u(-.1))), **fc((0, 6 * np.sin(u(-.1)), -9 + 5 * np.cos(2 * u(-.1))), (0, 0, 6 * np.cos(2 * u(-.2)))), **rab(4 * np.cos(2 * u(-.2)), 7 * np.sin(u(-.15)))})
anima_quadrupede(m, 14, nuca=.4, queda='barriga', cenas=dict(ataque=ceifa, andar=tripe), tempos=dict(ataque=1.55, andar=.9), mexe={'folha': (3, 0, 3), 'folhab': (3, 0, 3), 'foice1': (0, 3, 3), 'foice2': (0, 0, 5)})
if __name__ == '__main__': salva(m, __file__)
