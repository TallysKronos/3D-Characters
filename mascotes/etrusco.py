"""Familia Etruslanca (Etrupim, Etrusvara): cabeca de lobo verde e creme, juba em pontas, trancado e folhas."""
from armadura import *
VERDE, CREM, ROXO, PESS = rampa('163e28', '24603c', '348658', '54a878'), rampa('a88c70', 'd8bf9e', 'fbead0', 'fff8ec'), rampa('361828', '54243e', '74345a', '905078'), rampa('8c5030', 'c4804c', 'f2a470', 'fcc89c')
TINTA, VINHO = rampa('140810'), rampa('341024', '5c2040'); vd, cr, rx, ps = liso(VERDE, .10), liso(CREM, .08), liso(ROXO, .12), liso(PESS, .10)
CABECA = [[(0, .780, .02), (.070, .770, .02), (.100, .720, .02), (.090, .660, .025), (.050, .625, .03), (0, .615, .03)], [(0, .865, .115), (.082, .850, .115), (.138, .770, .110), (.130, .690, .115), (.062, .628, .120), (0, .618, .12)], [(0, .888, .200), (.078, .872, .198), (.142, .775, .190), (.132, .690, .195), (.062, .630, .205), (0, .620, .21)],
    [(0, .850, .270), (.062, .838, .266), (.118, .765, .250), (.112, .685, .255), (.056, .635, .265), (0, .628, .27)], [(0, .790, .312), (.036, .786, .309), (.072, .745, .300), (.070, .690, .300), (.040, .645, .308), (0, .638, .312)], [(0, .768, .365), (.025, .765, .363), (.042, .737, .357), (.041, .702, .355), (.025, .664, .356), (0, .658, .358)], [(0, .757, .402), (.018, .754, .401), (.028, .735, .398), (.026, .716, .394), (.014, .694, .390), (0, .688, .390)], [(0, .735, .414)] * 6]
def cabeca(m, bravo=.10, palpebra=1., foc=1., olho=(.040, .042), osso='cabeca'):
    """Cabeca de lobo com focinho, mascara verde e olho vinho; foc estica o focinho."""
    def cara(t):
        a, y, z = abs(t.x), t.y, np.where(t.z > .28, .28 + (t.z - .28) / foc, t.z); t.cor(VERDE, luz=t.luz * .5 + .32); t.cor(CREM, (z > .10) & (y < .712 + .30 * np.clip(.30 - z, 0, .06) - .20 * np.clip(a - .10, 0, 1)) | (z > .295) & (y < .775), luz=t.luz * .40 + .48)
        t.cor(CREM, (z > .16) & poli(a, y, [(.030, .765), (.070, .800), (.120, .795), (.160, .760), (.160, .690), (.030, .690)]), luz=t.luz * .40 + .48); t.cor(CREM, (z > .16) & poli(a, y, [(-.01, .800), (.010, .830), (.045, .850), (.030, .870), (.014, .900), (-.01, .900)]), luz=.80); t.cor(VERDE, (z > .10) & poli(a, y, [(.105, .730), (.150, .745), (.150, .690), (.120, .700)]), luz=.50)
        olhar(t, (.079, .762, .275), (.56, .10, .82), *olho, (rampa('5c0c20'), rampa('c43044')), bravo=bravo, cilio=.7, palpebra=palpebra, tam=.66, pupila=.34, fino=.004); t.cor(VINHO, (z > .392) & (y > .710), luz=.35 + .4 * (y > .738)); ym = .680 + .10 * np.clip(.36 - z, 0, .08) + .25 * np.clip(.300 - z, 0, .03); t.cor(TINTA, (z > .285) & (z < .395) & (abs(y - ym) < .0034) & (a > .006), luz=0.); return t.img
    molde(m, osso, [[(x, y, .28 + (z - .28) * foc if z > .28 else z) for x, y, z in r] for r in CABECA], cara, 2.2)
def orelha(m, osso='orelha', alto=1., x=.082):
    def f(t): t.cor(VERDE, luz=t.luz * .5 + .30); t.cor(CREM, (t.u < .36) & (t.v > .06) & (t.v < .90), luz=.72 - .28 * (t.u > .22)); return t.img
    Y = lambda k: .835 + (1.005 - .835) * k * alto; m.tubo(osso, [(x - .010, .830, .150, .062, .032), (x + .004, Y(.38), .142, .052, .026), (x + .012, Y(.74), .132, .027, .015), (x + .014, Y(1), .124, 0, 0)], f, 8, (.25, 0, 1), True, 1.4)
def juba(m, osso='cabeca', itens=None):
    """Pontas de pelo em volta da cabeca: (cor, raiz, ponta, raio, par)."""
    for c, a, b, r, p in itens or JUBA:
        a, b = V(*a), V(*b); mecha(m, osso, a, a + (b - a) * .45 + V(0, .012, 0), b, r, liso(c, .12), p, .42, 5, tuple(np.cross(uni(b - a), V(0, .9, .3))))
JUBA = [(VERDE, (.085, .815, .115), (.200, .862, .015), .046, True), (CREM, (.100, .765, .105), (.245, .765, -.025), .050, True), (CREM, (.090, .700, .105), (.232, .655, -.005), .052, True), (VERDE, (.075, .650, .100), (.170, .590, .015), .044, True), (CREM, (.100, .700, .190), (.172, .655, .110), .036, True), (VERDE, (.030, .820, .060), (.095, .835, -.075), .050, True), (CREM, (.030, .750, .030), (.105, .720, -.110), .056, True), (VERDE, (.030, .690, .030), (.080, .620, -.095), .050, True),
    (VERDE, (0, .850, .100), (0, .880, -.050), .050, False), (CREM, (0, .775, .030), (0, .735, -.115), .054, False), (CREM, (0, .872, .225), (0, .945, .150), .024, False), (CREM, (.038, .858, .215), (.052, .925, .140), .022, True), (VERDE, (.070, .845, .190), (.110, .895, .110), .024, True)]
def tranca(m, osso, pts, r, pinta, passo=.036):
    """Corda trancada: gomos alternados."""
    P = [V(*p) for p in pts]; L = np.r_[0, np.cumsum([np.linalg.norm(b - a) for a, b in zip(P, P[1:])])]; n = max(2, round(L[-1] / passo)); at = lambda s: V(*[np.interp(s, L, [p[i] for p in P]) for i in range(3)])
    for i in range(n):
        a, b = at(L[-1] * max(0, i - .15) / n), at(L[-1] * (i + 1.05) / n); d = uni(b - a); l = uni(np.cross(d, V(1, .2, .1))) * r * .30 * (1 if i % 2 else -1); m.tubo(osso, [(*a, r * .55, r * .55), (*((a + b) / 2 + l), r * 1.05, r * 1.05), (*b, r * .5, r * .5)], pinta, 6, (1, .1, 0), tampa=False, livre=True)
