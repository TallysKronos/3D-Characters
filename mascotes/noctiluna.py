"""Familia Noctiluna (102 a 104): gata preta com lua na testa, olhos verdes, membrana magenta, varetas de ouro e luas crescentes."""
from armadura import *
NEGRO, BR, MAG, OURO = rampa('17111d', '261d2e', '382c40', '4e4058'), rampa('a89c98', 'd8ccc4', 'fbf0e2', 'fffaf2'), rampa('4c1034', '6e1a48', '92285e', 'b44880'), rampa('9a6420', 'cc9434', 'eab850', 'fcdc8c')
VERDE, TINTA, PRATA = rampa('2c7a3c', '52b45c', '7cd880'), rampa('0c0810'), rampa('8c8894', 'bcb8c4', 'e0dce6', 'f8f6fc'); ng, br, mg, ou, pt = liso(NEGRO, .10), liso(BR, .08), liso(MAG, .12), liso(OURO, .10), liso(PRATA, .10)
def crescente(m, osso, c, R, r, pinta, u=(1, 0, 0), v=(0, -1, 0), abre=200, par=False, n=9, achata=.6):
    """Lua: arco de ponta fina nas duas pontas, com a barriga na direcao v."""
    c, u, v = V(*c), uni(V(*u)), uni(V(*v)); w = np.cross(u, v); A = np.radians(np.linspace(-abre / 2, abre / 2, n)); P = [c + (u * np.sin(a) + v * np.cos(a)) * R for a in A]; T = [u * np.cos(a) - v * np.sin(a) for a in A]
    m.tubo(osso, [(*p, r * k, r * k * achata) for p, k in zip(P, np.sin(np.linspace(0, np.pi, n)) ** .7)], pinta, 6, tuple(w), par, tampa=False, livre=not par, tang=T, corte=[u * np.sin(a) + v * np.cos(a) for a in A])
def pingente(m, osso, a, alt, larg, claro=BR, escuro=NEGRO, dx=0.):
    """Pipa de cristal: metade clara, metade escura."""
    x, y, z = a; m.tubo(osso, [(x, y, z, 0, 0), (x + dx * .35, y - alt * .38, z, larg, larg * .55), (x + dx, y - alt, z, 0, 0)], lambda t: (t.cor(escuro, luz=t.luz * .5 + .34), t.cor(claro, t.x < x + dx * (y - t.y) / alt, luz=t.luz * .3 + .62), t.img)[-1], 6, (1, 0, 0), tampa=False, livre=True)
def nozinho(m, osso, c, r, normal=(0, 0, 1), par=False): bola(m, osso, c, r, mg, par, 7); no_flor(m, osso, V(*c) + uni(V(*normal)) * r * .55, r * .50, r * .44, mg, normal, par, 5)
def rosto(t, a, y, f, oy=0., olho=(.105, .058, .040), abre=1., bravo=.16):
    """Lua, olhos, focinho e bigodes; a = |x|, y na regua da pipa da 102 (olhos em .632)."""
    y = y - oy; ox, rx, ry = olho; d = lambda cx, cy, r: (a - cx) ** 2 + (y - cy) ** 2 < r * r; t.cor(BR, f & d(0, .776, .066) & ~d(0, .806, .068), luz=.92)
    e = lambda k: f & (((a - ox) / (rx * k)) ** 2 + ((y - .632 - bravo * (a - ox)) / (ry * k)) ** 2 < 1); c = .632 + bravo * (a - ox); p = (y - c) < ry * (1 - 1.0 * (abs((a - ox) / rx)) ** 1.5) * .92; q = (y - c) > -ry * (1 - abs((a - ox) / rx) ** 1.8) * .80
    t.cor(TINTA, e(1.18) & (y > c - ry * .2), luz=0.); t.cor(TINTA, f & poli(a, y, [(ox + rx * .7, .632 + ry * .75), (ox + rx * 1.55, .632 + ry * 1.25), (ox + rx * 1.0, .632 + ry * .10)]), luz=0.)
    t.cor(VERDE, e(1) & p & q, luz=.55); t.cor(VERDE, e(1) & p & q & (y < c - ry * .15), luz=.9); t.cor(TINTA, f & p & q & (((a - ox + .006) / (rx * .17)) ** 2 + ((y - c) / (ry * .92)) ** 2 < 1), luz=0.); t.cor(BR, f & p & q & (((a - ox - rx * .22) / (rx * .14)) ** 2 + ((y - c - ry * .30) / (ry * .20)) ** 2 < 1), luz=.95)
    t.cor(BR, f & poli(a, y, [(-.01, .590), (.016, .590), (-.003, .570)]), luz=.9); t.cor(BR, f & (a < .044) & (abs(y - (.556 - .013 * np.sin(np.clip(a / .044, 0, 1) * np.pi))) < .0036), luz=.9); t.cor(BR, f & (a < .0035) & (y > .553) & (y < .572), luz=.9)
    for x0, y0, x1, y1 in ((.150, .580, .215, .598), (.142, .556, .190, .545)): k = np.clip((a - x0) / (x1 - x0), 0, 1); t.cor(BR, f & (a > x0) & (a < x1) & (abs(y - (y0 + (y1 - y0) * k + .006 * np.sin(k * np.pi))) < .0065 * np.sin(np.clip(k, .06, .94) * np.pi)), luz=.9)
def pipa_gata(m, p, k=1., de=(0, .62, 0), para=(0, .62, 0)):
    """Cabeca de almofada em losango: quinas vivas nos lados, focinho e testa cheios, orelhas de vela cavadas; olhos em y .632. Devolve a pintura."""
    from pele import regua
    L, volta = regua(k, de, para); p.gomo('cabeca', L((0, .852, 0, .012, .030), (0, .770, .0, .118, .105), (0, .695, .0, .222, .150), (0, .640, .0, .312, .165), (0, .570, .0, .222, .150), (0, .480, .0, .104, .095), (0, .402, .0, .022, .032)), 'cabeca', .03 * k, quad=1.55, ponta=.4)
    p.gomo('focinho', L((0, .572, .120, .044, .034), (0, .600, .115, .030, .030)), 'cabeca', .035 * k); p.gomo('bochecha', L((.075, .560, .100, .050, .036), (.150, .600, .070, .045, .036)), 'cabeca', .05 * k); p.gomo('cenho', L((.050, .700, .118, .018), (.110, .706, .096, .022), (.180, .690, .062, .016)), 'cabeca', .035 * k); p.gomo('orbita', L((.070, .634, .160, .024, .016), (.145, .646, .120, .024, .016)), 'cabeca', .025 * k, cava=True)
    p.gomo('orelha', L((.150, .735, -.004, .108, .046), (.160, .815, -.008, .082, .038), (.190, .915, -.014, .040, .026), (.214, 1.000, -.020, .010, .010)), 'orelha', .025 * k, frente=(.12, 0, 1), quad=1.9); p.gomo('miolo', L((.150, .785, .044, .062, .026), (.166, .840, .036, .048, .024), (.192, .915, .022, .020, .018)), 'orelha', .012 * k, frente=(.12, 0, 1), cava=True)
    friso(m, 'cabeca', L((.318, .640, .0), (.232, .568, .0), (.118, .478, .0), (.022, .396, .0)), .0125 * k, ou, True, 5)
    def pinta(t):
        a, y, z = volta(t); c = t.eh('cabeca', 'focinho', 'bochecha', 'cenho', 'orbita'); o = t.eh('orelha', 'miolo'); f = c & (z > .02) & (t.n[..., 2] > .05); t.cor(NEGRO, c, luz=t.luz + .02); rosto(t, a, y, f)
        t.cor(BR, o, luz=t.luz * .55 + .42); t.cor(NEGRO, o & (t.n[..., 2] > -.2) & poli(a, y, [(.040, .740), (.090, .820), (.194, .968), (.212, .800), (.200, .720)]), luz=t.luz - .02); return t
    return pinta, L
def patinhas(m, p, osso, x, z, k=1.):
    """Pata redonda de tres dedos claros."""
    H = (0, 1, 0); p.gomo('pata', [(x, .032 * k, z - .030 * k, .034 * k, .030 * k), (x, .038 * k, z + .010 * k, .046 * k, .038 * k), (x, .030 * k, z + .036 * k, .044 * k, .028 * k)], osso, .015, frente=H)
    for d in (-1, 0, 1): p.gomo('dedo', [(x + d * .027 * k, .026 * k, z + .036 * k, .0165 * k, .022 * k), (x + d * .030 * k, .024 * k, z + (.066 - abs(d) * .008) * k, .0165 * k, .021 * k)], osso, .005, frente=H)
def rabo_lua(m, C, cortes, n=9):
    """Cauda grossa que termina em lua crescente."""
    T = uni(np.gradient(np.array(C)[:, :3], axis=0)); f = [uni(np.cross(t, V(.2, .3, .93))) for t in T]
    for i, (a, b) in enumerate(cortes): m.osso(f'cauda{i + 1}', 'quadril' if i == 0 else f'cauda{i}', C[a][:3]); m.tubo(f'cauda{i + 1}', [(*q[:3], q[3], q[3]) for q in C[a:b + 1]], lambda t: t.cor(NEGRO, luz=t.luz + .06).img, n, (.2, .3, .93), livre=True, tampa=i == 0, tang=T[a:b + 1], corte=f[a:b + 1])
def pano(t): t.cor(MAG, luz=t.luz * .7 + .14); t.cor(BR, (t.r > .70 + .14 * np.sin(t.c * np.pi)) & (t.u < .7), luz=t.luz * .4 + .52); return t.img
