"""Familia Lumicerno (127 e 132): cavalo de noite com elmo malva de janelas douradas, crina de chamas, peitoral-pipa e rabiola de ouro."""
from feras import *
NOITE, MALVA, OSSO, SOL, OURO, TINTA = rampa('0c0a16', '18152a', '27223e', '453c60'), rampa('3e1c34', '6c3a58', '98587c', 'c084a0'), rampa('8a6850', 'c8a688', 'f0d4b4', 'fff0dc'), rampa('b87818', 'e8b030', 'fcd850', 'fff29c'), rampa('8a5410', 'cc8c20', 'f2b83c', 'fce088'), rampa('08060e')
nt, mv, os_, sl, ou = liso(NOITE, .12), liso(MALVA, .10), liso(OSSO, .10), liso(SOL, .20), liso(OURO, .12); IRIS = (rampa('5c2a50'), rampa('c890b8')); CAB = ('cabeca', 'focinho', 'cenho', 'orbita', 'pescoco')
def janela(quais):
    """Placa malva com losango dourado: quais = (coluna, linha, meia coluna, meia linha)."""
    def f(t):
        t.cor(MALVA, luz=t.luz * .5 + .30 + .08 * (t.c < .5)); t.cor(MALVA, t.beira < .006, luz=.95); d = abs(t.c - quais[0]) / quais[2] + abs(t.r - quais[1]) / quais[3]; t.cor(MALVA, d < 1.28, luz=.12); t.cor(SOL, d < 1, luz=.62 + .25 * (t.c < quais[0])); return t.img
    return f
def cabeca(m, p, k, para, jovem=1.):
    """Cabeca na regua da prancha do 132 (olho em .078, .722, .315; focinho em .395, .665). Devolve (pintura, L)."""
    L, volta = regua(k, (0, .72, .25), para); H = (0, 1, 0)
    p.gomo('cabeca', L((0, .745, .150, .070, .075), (0, .755, .220, .098, .092), (0, .735, .285, .086, .074)), 'cabeca', .03 * k, frente=H); p.gomo('focinho', L((0, .725, .290, .066, .062), (0, .690, .345, .038, .042), (0, .668, .385, .030, .030), (0, .660, .400, .020, .022)), 'cabeca', .03 * k, frente=H, quad=2.4)
    p.gomo('cenho', L((.018, .752, .345, .012), (.055, .768, .325, .016), (.092, .778, .285, .012)), 'cabeca', .014 * k); p.gomo('orbita', L((.045, .715, .352, .014), (.085, .722, .312, .016)), 'cabeca', .014 * k, cava=True)
    def rosto(t):
        a, y, z = volta(t); c = t.eh(*CAB); f = c & (z > .18); t.cor(NOITE, c, luz=t.luz + .06); t.cor(MALVA, f & (y > .752 + .10 * (a - .02)) & (a < .11), luz=t.luz * .6 + .28); t.cor(MALVA, f & (a < .020) & (y > .715) & (z < .385), luz=t.luz * .6 + .30)
        olho_pele(t, a, y, z, (.066, .722, .330), (.62, .05, .78), .030, .030, IRIS, c, bravo=.42, palpebra=.86, cilio=.7, tam=.74, pupila=.32, alta=1.8, fino=.003)
        t.cor(TINTA, f & (((a - .017) / .006) ** 2 + ((y - .674) / .008) ** 2 < 1) & (z > .37), luz=0.); t.cor(TINTA, f & (z > .335) & (abs(y - .652 - .20 * (.40 - z)) < .0026) & (a > .004), luz=0.)
    # elmo: crista na testa, aba do lado do olho, bico na sobrancelha
    X = lambda x, y, z: V(*L((x, y, z))[0][:3])
    chapa(m, 'cabeca', [[X(0, .742, .378), X(.012, .744, .374), X(.030, .752, .360)], [X(0, .800, .352), X(.045, .802, .330), X(.082, .800, .292)], [X(0, .862, .322), X(.040, .850, .300), X(.085, .858, .255)], [X(0, .925, .285), X(.010, .915, .278), X(.022, .900, .268)]], .012 * k, janela((0, .50, .46, .32)), (0, .3, 1), True, 2.2)
    chapa(m, 'cabeca', [[X(.082, .762, .300), X(.092, .738, .285), X(.094, .708, .262)], [X(.120, .800, .250), X(.128, .745, .240), X(.120, .682, .228)], [X(.160, .838, .195), X(.158, .755, .190), X(.142, .660, .190)], [X(.212, .880, .150), X(.198, .775, .145), X(.205, .705, .150)]], .012 * k, janela((.46, .52, .26, .34)), (.75, .1, .65), True, 2.2)
    for a, b, c, w in (((.050, .800, .318), (.090, .862, .300), (.120, .930, .262), .022), ((.070, .770, .312), (.128, .812, .300), (.158, .870, .262), .018)): lamina(m, 'cabeca', [(*X(*a), w * k), (*X(*b), w * .8 * k), (*X(*c), .002)], .012 * k, mv, (.5, .2, .8), .008 * k, True, 1.4)
    return rosto, L
def crina(m, L, itens, ossos=('crina1', 'crina2')):
    """Chamas escuras: itens (raiz, barriga, ponta que vira para cima, raio, par)."""
    for i, (a, b, c, d, r, pr) in enumerate(itens): fita_pelo(m, ossos[i % 2], [q[:3] for q in L(a, b, c, d)], r, lambda t: t.cor(NOITE, luz=t.luz * .6 + .18 + .16 * (t.v < .4)).img, pr, .46)
def peitoral(m, osso, Q, r=.011, R=.021):
    """Pipa do peito: Q = (alto, lado, embaixo, meio) no lado +X; varetas de osso e nos redondos."""
    a, b, c, d = (V(*q) for q in Q); f = lambda t: (t.cor(SOL, luz=t.luz * .4 + .42 + .14 * (t.c < .5) - .12 * (t.r > .5)), t.img)[-1]
    chapa(m, osso, [[a, a + V(.001, 0, 0), a + V(.002, 0, 0)], [d, d * .5 + b * .5 + V(0, 0, .006), b], [c, c + V(.001, 0, 0), c + V(.002, 0, 0)]], .010, f, (0, 0, 1), True, 1.2); friso(m, osso, [a, b, c], r, os_, True, 6); bola(m, osso, b, R, os_, True, 8); bola(m, osso, c, R * .92, os_, False, 8); return a, b, c, d
def casco(m, osso, x, z, k=1.):
    """Casco fendido malva."""
    m.tubo(osso, [(x, .092 * k, z - .012 * k, .032 * k, .034 * k), (x, .066 * k, z + .002 * k, .044 * k, .048 * k), (x, .012 * k, z + .020 * k, .062 * k, .070 * k), (x, .0, z + .020 * k, .060 * k, .068 * k)], lambda t: (t.cor(MALVA, luz=t.luz * .6 + .30), t.cor(TINTA, (abs(t.x - x) < .0035) & (t.n[..., 2] > .3) & (t.y < .062 * k), luz=0.), t.cor(NOITE, t.y > .080 * k, luz=t.luz), t.img)[-1], 10, par=True)
def chama(m, osso, pts, w, cor=None, olha=(1, 0, 0), esp=.010):
    """Mancha em relevo que acompanha o corpo e termina em ponta: pts ja pousados na pele."""
    n = len(pts); W = [w * k for k in np.interp(np.linspace(0, 1, n), [0, .35, .75, 1], [.55, 1, .60, .05])]; lamina(m, osso, [(*q, u) for q, u in zip(pts, W)], esp, cor or mv, olha, w * .16, True)
def rabiola_ouro(m, pts, cortes, los, pai='quadril', r=.0125):
    """Cordao de ouro com nos na raiz e losango na ponta; los = (meia largura, meia altura)."""
    u = rabiola(m, 'cauda', pai, [(*q, r) for q in pts], ou, cortes, 6, 1., (1, 0, 0)); a, b = V(*pts[0]), V(*pts[1]); d = uni(b - a); [no(m, 'cauda1', a + d * s, .030 * w, ou, d, n=8, alto=.62) for s, w in ((.010, 1.15), (.048, .9))]
    e = V(*pts[-1]) - V(0, los[1] * .92, 0); m.tubo(u, [(*(e + V(0, los[1] * s, 0)), los[0] * w, los[0] * w * .55) for s, w in ((1, 0), (0, 1), (-1, 0))], lambda t: (t.cor(MALVA, luz=t.luz * .5 + .32), t.cor(SOL, (abs(t.y - e[1]) / (los[1] * .70) + abs(t.u - .0) / .20 < 1) | (abs(t.y - e[1]) / (los[1] * .70) + abs(t.u - 1.) / .20 < 1), luz=.75), t.img)[-1], 4, (1, 0, 0), livre=True, tampa=False, dens=1.6); return u
