"""Familia Rai adulta (169, 172): cabeca de tigre-dentes-de-sabre, juba em laminas, guizo, rabiola de botoes de cerejeira."""
from medidas import *
PELO, ROSA, RUBI, CARVAO, OURO = rampa('b08e80', 'dcc0ae', 'f8e6d8', 'fffaf4'), rampa('b03850', 'e05870', 'f47888', 'fcaab0'), rampa('5c1024', '8c1c34', 'b82c48', 'd85068'), rampa('231e24', '3c343c', '564c54', '7c707a'), rampa('8c5c10', 'd09820', 'f4c038', 'ffe888'); TINTA = rampa('1c1218'); pe_, ro, ru, ca, ou = (liso(r, .08) for r in (PELO, ROSA, RUBI, CARVAO, OURO))
def felino(m, p, k, onde_, presa=1., cor=ROSA):
    """Gomos da cabeca; devolve (L, volta). Regua: zero no meio do cranio, +z = focinho."""
    L, volta = regua(k, (0, 0, 0), onde_); g = lambda n, P, *r, **q: p.gomo(n, L(*P), 'cabeca', *r, **q)
    g('cabeca', [(0, -.004, -.050, .062, .056), (0, .002, .0, .068, .058), (0, -.014, .046, .050, .044), (0, -.024, .092, .036, .030), (0, -.022, .126, .021, .018)], .014 * k, frente=H, quad=2.2, ponta=.6); g('testa', [(0, .050, -.006, .034, .020), (0, .030, .050, .026, .018), (0, .002, .108, .017, .014)], .014 * k)
    g('beico', [(.012, -.036, .118, .015, .016), (.030, -.044, .086, .017, .018), (.044, -.040, .050, .016, .018)], .010 * k); g('queixo', [(0, -.064, .020, .038, .020), (0, -.066, .066, .024, .014), (0, -.060, .096, .014, .012)], .010 * k, frente=H); g('cenho', [(.010, .016, .096, .009), (.036, .034, .070, .013), (.062, .046, .024, .011)], .010 * k); g('orbita', [(.026, .004, .088, .009), (.046, .016, .060, .011)], .008 * k, cava=True)
    for s in (0,): m.tubo('cabeca', [(*L((.027, -.044, .108))[0], .0105 * k, .0105 * k), (*L((.030, -.080, .114))[0], .0095 * k, .0095 * k), (*L((.030, -.078 - .062 * presa, .098))[0], 0, 0)], liso(rampa('c8b090', 'f0e2c8', 'fffaf0'), .1), 6, par=True, tampa=False)
    return L, volta
CABECA = ('cabeca', 'testa', 'beico', 'queixo', 'cenho', 'orbita')
def pinta_felino(t, volta, k, flor=ROSA):
    c = t.eh(*CABECA); a, y, z = volta(t); lz = t.luz; x = a * np.sign(t.x + 1e-9); f = c & (z > .010); t.cor(PELO, c, luz=lz * .62 + .32)
    for y0, inc in ((.020, .55), (.002, .25), (-.016, .0)): t.cor(flor, c & (a > .046) & (z < .060) & (z > -.045) & (abs(y - y0 - inc * (a - .046) - .16 * (.05 - z)) < .0062 * np.clip((z + .045) / .05, 0, 1)), luz=lz * .5 + .30)
    t.cor(flor, f & (abs(y - .050 - .7 * (a - .020)) < .0050) & (a > .016) & (a < .044), luz=lz * .5 + .3); u, v = x, y - .058 + .0 * z; d, an = np.hypot(u, v), np.arctan2(u, v); g = abs(((an / (2 * np.pi) * 5 + .5) % 1) - .5) * 2; t.cor(flor, f & (d < .0165 * (1.08 - .60 * g ** 2)) & (t.n[..., 1] < .97), luz=lz * .4 + .4)
    t.cor(TINTA, f & poli(a, y, [(.015, -.004), (.022, .009), (.046, .029), (.062, .035), (.055, .018), (.040, .003), (.027, -.004)]), luz=0.); w = f & poli(a, y, [(.021, -.001), (.027, .008), (.046, .0225), (.054, .025), (.049, .015), (.038, .004), (.028, -.0015)]); t.cor(PELO, w, luz=1.); t.cor(RUBI, w & (((a - .034) / .0080) ** 2 + ((y - .008) / .0110) ** 2 < 1), luz=.62); t.cor(TINTA, w & (((a - .034) / .0032) ** 2 + ((y - .009) / .0062) ** 2 < 1), luz=0.)
    t.cor(TINTA, c & (z > .112) & (a < .016 - .5 * np.maximum(-.010 - y, 0)) & (y > -.032) & (y < -.008), luz=0.); t.cor(CARVAO, c & (z > .125) & (a > .003) & (a < .010) & (y > -.016) & (y < -.010), luz=.8); t.cor(TINTA, c & (z > .040) & (abs(y + .054 - .10 * a) < .0028) & (a < .050), luz=0.); t.cor(TINTA, c & (z > .10) & (a < .0016) & (y < -.030) & (y > -.056), luz=0.)
def juba(m, L, k, linhas, osso='cabeca', esp=.012):
    """linhas: [(raiz, barriga, ponta, largura, olha)] na regua da cabeca."""
    def fio(t): t.cor(PELO, luz=.34 + .46 * t.r ** .6 + .5 * (t.luz - .5)); return t.img
    for a, b, c, w, o in linhas: tufo(m, osso, *(q[:3] for q in L(a, b, c)), w * k, fio, o, esp, .010 * k, abs(b[0]) > 1e-6)
def orelhas(m, L, k):
    out = lambda t: (t.cor(PELO, luz=t.luz * .6 + .30), t.cor(CARVAO, t.r > .52, luz=t.luz * .6 + .24), t.img)[-1]; q = lambda *P: [(*a[:3], a[3]) for a in L(*P)]
    lamina(m, 'cabeca', q((.040, .034, -.010, .026), (.050, .070, -.034, .021), (.064, .122, -.066, .001)), .016 * k, out, (.35, .2, 1), .010 * k); lamina(m, 'cabeca', q((.042, .044, .004, .014), (.050, .072, -.016, .011), (.060, .104, -.040, .001)), .006 * k, ro, (.35, .2, 1), .002)
def guizo(m, osso, c, r, par=False):
    c = V(*c); m.tubo(osso, [(*(c + V(0, y * r, 0)), k * r, k * r) for y, k in ((1, .15), (.78, .64), (.30, .97), (-.30, .97), (-.78, .64), (-1, .1))], lambda t: (t.cor(OURO, luz=t.luz * .6 + .34), t.cor(OURO, abs(t.y - c[1] - r * .10) < r * .07, luz=.10), t.cor(TINTA, (t.z > c[2]) & (((t.x - c[0]) ** 2 + (t.y - c[1] + r * .22) ** 2 < (r * .20) ** 2) | ((abs(t.x - c[0]) < r * .07) & (t.y < c[1] - r * .22))), luz=0.), t.img)[-1], 10, livre=True)
def botao(m, osso, a, b, r, olha=(0, 0, 1)):
    """Botao de cerejeira: gomo que abre em tres pontas."""
    a, b = V(*a), V(*b); d = b - a; e = uni(np.cross(d, V(*olha))); z = uni(np.cross(e, d)); lz = lambda t: (t.cor(ROSA, luz=t.luz * .6 + .30), t.img)[-1]
    m.tubo(osso, [(*a, r * .25, r * .25), (*(a + d * .34), r * .92, r * .52), (*(a + d * .68), r * 1.04, r * .50), (*(a + d * .84), r * .74, r * .34)], lz, 7, tuple(z), tampa=False, livre=True)
    for s, k in ((-1, .98), (0, 1.08), (1, .98)): p = a + d * .58 + e * r * .52 * s; m.tubo(osso, [(*p, r * .56, r * .34), (*(a + d * k + e * r * .62 * s), 0, 0)], lz, 5, tuple(z), tampa=False, livre=True)
