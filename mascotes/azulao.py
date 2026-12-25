"""A linha do Azulao (046 a 050): cores, cabeca de ave de bico longo, nuvem da rabiola e penas com caracol."""
from voo import *
AZ, CRE, OURO, TEAL = rampa('0a2c80', '0c3ca8', '0650dc', '2c78f8'), rampa('c49c70', 'e8ccaa', 'fbe7ca', 'fff4e0'), rampa('94600c', 'd48c1c', 'f0b42c', 'fcd860'), rampa('0c6c70', '10989c', '18bcb8', '58dcd4')
CORAL, UNHA, TINTA = rampa('b04020', 'e87048', 'fc9870'), rampa('1c1c2c', '3c3c50', '5c5c74'), rampa('101428')
ou = liso(OURO, .06); papel = facetas(CRE, .16, 9., .10); azul = facetas(AZ, .06, 9., .14)
def meio(z, o, k, *q): return [(o[0] + x * k, o[1] + y * k, o[2] + z * k) for x, y in q]
def garca(m, osso, o, k=1., aberto=.0):
    """Cabeca de garca: o = lugar do olho no eixo; bico para +Z."""
    L = lambda t: (abs(t.x) / k, (t.y - o[1]) / k, (t.z - o[2]) / k)
    def cara(t):
        a, y, z = L(t); t.cor(CRE, luz=t.luz * .4 + .52); t.cor(AZ, y > .030 - .10 * z, luz=t.luz * .5 + .34); t.cor(CRE, (abs(y - .046 - .10 * z) < .0075) & (z > -.07), luz=.85); t.cor(AZ, (z < -.030) & (y < .012 + .2 * z) & (y > -.030), luz=.45)
        t.cor(AZ, (abs(y - .012 - .22 * (z - .045)) < .024) & (z > .0) & (z < .095), luz=.45); olhar(t, (o[0] + .043 * k, o[1] + .014 * k, o[2] + .045 * k), (.78, .10, .60), .019 * k, .015 * k, (rampa('0c5c64'), rampa('30d0c8')), bravo=.35, cilio=.5, palpebra=.55, pupila=.30); return t.img
    M = lambda z, *q: meio(z, o, k, *q)
    molde(m, osso, [M(-.105, *[(0, -.004)] * 6), M(-.055, (0, .060), (.028, .055), (.050, .025), (.048, -.015), (.028, -.050), (0, -.055)), M(.010, (0, .070), (.030, .064), (.055, .030), (.052, -.012), (.028, -.045), (0, -.050)),
        M(.058, (0, .050), (.024, .046), (.043, .021), (.040, -.010), (.022, -.034), (0, -.038)), M(.095, (0, .024), (.014, .022), (.023, .006), (.020, -.010), (.012, -.022), (0, -.024))], cara, 2.2)
    p = lambda y, z, w, h: (o[0], o[1] + y * k, o[2] + z * k, w * k, h * k); m.tubo(osso, [p(.004, .080, .024, .016), p(.000, .130, .015, .012), p(-.022, .235, 0, 0)], ou, 6, (0, 1, 0)); m.tubo(osso, [p(-.014, .080, .019, .010), p(-.016 - aberto * .4, .125, .012, .008), p(-.030 - aberto, .200, 0, 0)], liso(OURO, -.12), 5, (0, 1, 0))
    for y, z, s in ((.020, -.050, .10), (-.020, -.045, .08)): folha(m, osso, (o[0] + .042 * k, o[1] + y * k, o[2] + z * k), (o[0] + .062 * k, o[1] + (y + .01) * k, o[2] + (z - s) * k), .05 * k, liso(CRE, .1), olha=(1, 0, 0))
def crista(m, o, pontas, larg, osso='crista', bol=.022, cor=None):
    """Penacho preso por um no: pontas = [(ponta, par)]."""
    bola(m, osso, o, bol, cor or liso(AZ, .05), n=6)
    for b, p in pontas: folha(m, osso, o, b, larg, azul, liso(AZ, -.12), (0, .3, 1) if abs(b[0] - o[0]) > .02 else (1, 0, 0), meio=.6, par=p, livre=not p)
def nuvem(m, osso, c, R, olha=(0, 0, 1)):
    """Nuvem de papel da ponta da rabiola: gomos chatos sobrepostos, contorno azul e dois caracois."""
    c, o = V(*c), uni(V(*olha)); u = uni(np.cross(V(0, 1, 0), o)); v = np.cross(o, u); G = [(.56, .12, .46), (-.56, .12, .46), (0, .34, .42), (0, -.32, .46)]
    def f(t):
        d = t.p - c; x, y = d @ u / R, d @ v / R; t.cor(AZ, luz=.62); t.cor(CRE, np.max([r - .12 - np.hypot(x - a, y - b) for a, b, r in G], axis=0) > 0, luz=.8)
        a = abs(x); r, g = np.hypot(a - .56, y - .10), np.arctan2(y - .10, a - .56); t.cor(AZ, ((abs(r - .17 - .035 * g) < .05) & (g > -2.2)) | (r < .06), luz=.62); return t.img
    for a, b, r in G: m.placa(osso, [c + (u * (a + r * np.sin(w)) + v * (b + r * np.cos(w))) * R for w in np.arange(8) * np.pi / 4 + .39], f, f, tuple(o), livre=True, dens=1.3)
def caracol(t, x, y, r, cor=AZ, luz=.6):
    """Espiral de papel; x, y = coordenadas com zero no centro."""
    d, g = np.hypot(x, y), np.arctan2(y, x); t.cor(cor, ((abs(d - r * (.62 + .10 * g)) < r * .17) & (g > -2.6)) | (d < r * .2), luz=luz)
def pes_ave(m, x, z, r, k=1.):
    """Pe de ave de vara: tres dedos na frente, um atras, unha escura."""
    for dx, dz in ((-.036, .055), (0, .072), (.036, .055), (0, -.050)): a, b = V(x, r * 1.6, z), V(x + dx * k, r * 1.0, z + dz * k); m.tubo('pe', [(*a, r, r), (*b, r * .9, r * .9)], ou, 4, (0, 1, 0), True, tampa=False); m.cone('pe', b - (b - a) * .1, b + (b - a) * .45 + V(0, -r * .9, 0), r * .95, liso(UNHA, .1), 4, True)
