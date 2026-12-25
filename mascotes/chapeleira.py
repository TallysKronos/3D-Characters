"""Familia da Chaspiral crescida (Chavalsa, Chaspiral Imperial): rosto, cartola-xicara, caracois de cabelo, asas de pipa, pernas de arlequim e guizo."""
from armadura import *
CR, ROSA, TEAL, OURO = rampa('c8a482', 'e8cba6', 'fceccc', 'fff8e8'), rampa('9c2c44', 'd04c60', 'f87478', 'fc9c98'), rampa('084048', '0c6c70', '10a09c', '30c8bc'), rampa('985c08', 'd08c18', 'f4b428', 'ffdc78')
AMEIXA, TINTA = rampa('241018', '45222e', '5e3040', '784458'), rampa('1c0a12'); cr, rs, te, ou, am = liso(CR, .08), liso(ROSA, .10), liso(TEAL, .10), liso(OURO, .10), liso(AMEIXA, .10)
def cabeca(m, mascara=False):
    """Queixo em y .742, aba em .868; escale com aumenta(..., plano=True)."""
    def rosto(t):
        a, y, z = abs(t.x), t.y, t.z; t.cor(ROSA, luz=t.luz * .5 + .34); pele = (z > .012) & (y < .838 + .5 * np.minimum(a, .026) - 1.6 * np.clip(a - .042, 0, 1)) & (a < .058); t.cor(CR, pele, luz=t.luz * .3 + .56); t.cor(CR, pele & (y < .752), luz=.35)
        if mascara:
            t.cor(TINTA, (z > .0) & (abs(y - .814 - .10 * a) < .017 - .10 * a), luz=0.); t.cor(TEAL, (z > .03) & poli(a, y, [(.010, .811), (.018, .817), (.040, .822), (.030, .812)]), luz=.95); t.cor(ROSA, (z > .05) & (a < .012) & (abs(y - .7655) < .0022), luz=.10)
        else:
            olhar(t, (.0285, .803, .058), (.42, 0, .91), .0165, .0170, (rampa('064c50'), rampa('18b0a8')), bravo=.40, cilio=.9, palpebra=.80, tam=.72, pupila=.34, fino=.0022); t.cor(AMEIXA, (z > .03) & (abs(y - .826 - .40 * (a - .02)) < .0026) & (a > .010) & (a < .046), luz=.2)
            bo = poli(a, y, [(-.01, .7715), (.004, .7705), (.0185, .7760), (.013, .7640), (.004, .7580), (-.01, .7575)]); t.cor(TINTA, (z > .045) & bo, luz=0.); t.cor(ROSA, (z > .045) & bo & (y < .7655), luz=.7)
        return t.img
    molde(m, 'cabeca', [[(0, .815, -.070)] * 6, [(0, .850, -.058), (.030, .845, -.058), (.046, .815, -.056), (.040, .785, -.052), (.022, .770, -.046), (0, .766, -.044)], [(0, .886, -.020), (.046, .876, -.020), (.068, .826, -.020), (.060, .784, -.018), (.030, .758, -.010), (0, .754, -.008)], [(0, .888, .020), (.046, .876, .020), (.068, .826, .016), (.060, .782, .018), (.026, .750, .026), (0, .746, .028)],
        [(0, .878, .048), (.034, .868, .046), (.055, .824, .036), (.048, .780, .036), (.018, .746, .046), (0, .742, .048)], [(0, .850, .064), (.020, .846, .062), (.034, .814, .054), (.029, .780, .052), (.012, .748, .056), (0, .744, .057)], [(0, .806, .067), (.006, .804, .066), (.009, .794, .065), (.008, .784, .063), (.005, .776, .062), (0, .774, .062)], [(0, .787, .076)] * 6], rosto, 2.6)
    n = uni(V(.55, .05, .84))                                                    # caracois: tambor facetado com a espiral pintada nas duas faces
    def cacho(c, R, h):
        c = V(*c)
        def f(t):
            t.cor(ROSA, luz=t.luz * .5 + .34); x, y, _ = t.plano(c, n); w = (t.p - c) @ n; d, g = np.hypot(x, y), np.arctan2(y, x) / (2 * np.pi); e = abs(w) > h * .80; t.cor(AMEIXA, e & (d < R * .74) & (((d / (R * .40) - g) % 1) < .30), luz=.45); return t.img
        m.tubo('cacho', [(*(c + n * k * h), R * r, R * r) for k, r in ((-1.12, 0), (-1, .82), (-.45, 1), (.45, 1), (1, .82), (1.12, 0))], f, 8, (0, 1, 0), True, 2.0, tampa=False, livre=True, tang=[tuple(n)] * 6); m.pecas[-1]['solido'] = True
    m.osso('cacho', 'cabeca', (.052, .845, -.015), True); cacho((.128, .838, -.030), .074, .036); m.tubo('cacho', [(.030, .868, -.010, .026, .030), (.070, .872, -.024, .030, .034), (.105, .862, -.030, .024, .030)], rs, 6, (0, 1, 0), True)
    espiral(m, 'cacho', (.082, .775, .010), .022, .0115, rs, -1, 90, 1.1, 7, haste=(.056, .815, .008)); espiral(m, 'cacho', (.066, .745, -.022), .016, .0085, rs, -1, 90, 1.1, 6, haste=(.052, .785, -.020)); mecha(m, 'cabeca', (.052, .842, .030), (.062, .812, .034), (.058, .778, .030), .015, rs)
def cartola(m, coroa=False):
    """Xicara virando cartola: gomos creme e verde, borda de ouro, alca em argola; coroa=True: aba larga e picos."""
    R = .108 if coroa else .088
    def aba(t): t.cor(CR if coroa else OURO, luz=t.luz * .5 + .40); (t.cor(OURO, np.hypot(t.x, t.z) > R * .93, luz=.62) if coroa else None); return t.img
    m.tubo('cabeca', [(0, .872, 0, .055, .055), (0, .866 - .006 * coroa, .004, R, R * 1.02), (0, .874 - .006 * coroa, .004, R * 1.02, R * 1.05), (0, .884, 0, .050, .050)], aba, 12, tampa=False, dens=1.2, tang=[(0, 1, 0)] * 4)
    def copa(t): t.cor(CR, luz=t.luz * .4 + .48); t.cor(TEAL, (t.u > .22) & (t.u < .56), luz=t.luz * .5 + .32); t.cor(AMEIXA, t.y < .893, luz=.4); return t.img
    m.tubo('cabeca', [(0, .878, 0, .048, .048), (0, .925, -.004, .053, .053), (0, .966, -.008, .064, .064)], copa, 8, tampa=False, dens=1.3); m.tubo('cabeca', [(0, .966, -.008, .060, .060), (0, .955, -.008, 0, 0)], am, 8, tampa=False); aro(m, 'cabeca', (0, .966, -.008), .064, .064, .0065, ou, 10)
    aro(m, 'cabeca', (.078, .958, -.012), .030, .034, .0075, ou, 9, (0, 0, 1), False, (1, 0, 0))
    for g, h in (((0, .052), (52, .034), (-52, .034), (128, .034), (-128, .034)) if coroa else ((-62, .050),)):
        s, c = np.sin(np.radians(g)), np.cos(np.radians(g)); d, l = V(s, 0, c), V(c, 0, -s); b = V(0, .962, -.008) + d * .062; m.placa('cabeca', [b - l * .030, b + d * .010 + V(0, h, 0), b + l * .030], liso(OURO, .12), liso(OURO, -.05), tuple(d), livre=True)
def guizo_(m, pai, pts):
    u = rabiola(m, 'cauda', pai, pts, te, (0, 2, 4), 6, .9); x, y, z = pts[-1][:3]; bola(m, u, (x, y - .008, z), .016, ou, n=5)
    def f(t): t.cor(OURO, luz=t.luz * .6 + .30); t.cor(TINTA, (t.z > z) & (((abs(t.x - x) < .004) & (t.y < y - .055)) | (np.hypot(t.x - x, t.y - y + .055) < .009)), luz=0.); return t.img
    bola(m, u, (x, y - .050, z), .036, f, n=8)
    for i, (k, c, d) in enumerate(((2, CR, None), (3, ROSA, None), (4, TEAL, OURO))[:3]):
        a = V(*pts[k][:3]) if k < 4 else (V(*pts[3][:3]) + V(*pts[4][:3])) / 2; o = 'cauda1' if k < 2 else 'cauda2'; vareta(m, o, a, a - V(0, .030, 0), .0055, ou); losango(m, o, a - V(0, .068, 0), .022, .040, c, d, borda=.012)
def rosto_asa(cor, raio=None):
    """Pano da asa: verde com raios creme ou rosa com a espiral de ameixa (raio = centro, tamanho)."""
    def f(t):
        t.cor(cor, luz=.42 + .16 * (t.c + .5 * t.r < .80))
        if raio is None: t.cor(CR, abs(t.c - .46 + .34 * (t.r - .5)) < .01 + .10 * t.r, luz=.72)
        else: c, R = raio; x, y = t.x - c[0], t.y - c[1]; d, g = np.hypot(x, y), np.arctan2(y, x) / (2 * np.pi); t.cor(AMEIXA, (d < R) & (((d / (R * .52) + g) % 1) < .36), luz=.45)
        return t.img
    return f
def salto(m, x, z=0., bico=.100, sola=OURO):
    """Sapato de salto com sola de ouro."""
    def f(t): t.cor(TEAL, luz=t.luz * .5 + .34); t.cor(CR, (t.z > z + .035) & (t.z < z + .062) & (t.y > .012), luz=.7); t.cor(sola, t.y < .009, luz=.6); return t.img
    m.tubo('pe', [(x, .070, z - .040, .013, .018), (x, .062, z - .012, .025, .034), (x, .042, z + .022, .027, .030), (x + .004, .020, z + .062, .029, .020), (x + .006, .010, z + bico, .010, .010)], f, 8, (0, 1, 0), True, 1.3); m.tubo('pe', [(x, .056, z - .030, .015, .017), (x, .0, z - .036, .012, .012)], ou, 5, par=True)
def arlequim(base, cor, k=2, fase=0.): return lambda t: (t.cor(base, luz=t.luz * .5 + .38), t.cor(cor, abs(((t.v * k + fase) % 1) - .5) + abs(((t.u * 2) % 1) - .5) < .40, luz=t.luz * .5 + .30), t.img)[-1]
# ------------------------------------------------------------ as crescidas (077, 078): corpo numa pele so, cachos grandes e desiguais, asas de pano com volume
def membro(a, b, ts, rs_, tras=0.):
    """Pontos entre duas juntas: ts = posicoes 0..1, rs_ = (meia largura, meia fundura); tras empurra a barriga para -z."""
    a, b = V(*a), V(*b); return [(*(a + (b - a) * t - V(0, 0, tras * np.sin(np.pi * min(1, max(0, t))))), *r) for t, r in zip(ts, rs_)]
def corpo_dama(p, S, E, W, Q, K, T, g=1., f=1.):
    """Bracos, pernas, maos e pes de salto a partir das juntas; g engrossa os bracos, f as pernas."""
    H = (0, 1, 0); e = lambda k, *R: [(a * k, b * k) for a, b in R]
    p.gomo('braco', membro(S, E, (-.12, .38, 1), e(g, (.024, .028), (.0215, .024), (.0165, .018))), 'braco', .02); p.gomo('antebraco', membro(E, W, (0, .30, .72, 1), e(g, (.0165, .018), (.0215, .024), (.0155, .017), (.0125, .0145))), 'antebraco', .010)
    w = V(*W); p.gomo('mao', [(*(w + V(.001, -.010, .001)), .015, .018), (*(w + V(.005, -.042, .008)), .017, .025)], 'mao', .008)
    p.gomo('coxa', membro(Q, K, (-.08, .22, .62, 1), e(f, (.047, .056), (.043, .050), (.0285, .032), (.0215, .0235))), 'coxa', .025); p.gomo('canela', membro(K, T, (0, .28, .68, 1), e(f, (.0215, .0235), (.0265, .031), (.0165, .0185), (.0135, .0155)), .014), 'canela', .012)
    x, y, z = T; p.gomo('pe', [(x, y - .022, z - .026, .0145, .020), (x + .001, y - .036, z + .016, .0205, .026), (x + .003, .028, z + .064, .0235, .018), (x + .004, .015, z + .116, .0110, .010)], 'pe', .010, frente=H)
def salto_alto(m, T, cor=OURO):
    x, y, z = T; o = liso(cor, .10); m.tubo('pe', [(x, y - .030, z - .036, .0135, .015), (x, .0, z - .046, .0085, .0095)], o, 6, par=True)
    chapa(m, 'pe', [[(x - .015, .010, z + .030), (x + .003, .010, z + .030), (x + .022, .010, z + .030)], [(x - .022, .008, z + .070), (x + .004, .008, z + .070), (x + .029, .008, z + .070)], [(x - .007, .008, z + .122), (x + .004, .008, z + .132), (x + .015, .008, z + .122)]], .014, o, (0, 1, 0))
def dedos_dama(m, osso, W, s, aberta, k=1.):
    """Dedos compridos sobre a palma da pele: aberta em leque ou fechada no punho."""
    W = V(W[0] * s, *W[1:])
    for i in range(4):
        b = W + V(.006 * s, -.052, .028 - .012 * i); L = (.060, .070, .064, .050)[i] * k; e = b + (V((.004 + .004 * i) * s, -L, .022 - .014 * i) if aberta else V(-.020 * s, -.018, .003)); q = (b + e) / 2 + V((.007 if aberta else .010) * s, 0, .002)
        m.tubo(osso, [(*(b + V(0, .012, 0)), .0078, .0078), (*q, .0078, .0078), (*e, 0 if aberta else .0050, 0 if aberta else .0050)], cr, 5, livre=True, tampa=False)
    m.tubo(osso, [(*(W + V(-.004 * s, -.020, .020)), .0085, .0085), (*(W + V(-.014 * s, -.044, .042)), .0072, .0072), (*(W + V(-.016 * s, -.064, .050)), 0, 0)], cr, 5, livre=True, tampa=False)
def cabeca_dama(m, p, k, para, mascara=False):
    """Rosto pequeno de queixo fino e a massa do cabelo na mesma pele. Regua: queixo em y .742, olhos em .803, aba do chapeu em .872. Devolve a pintura."""
    from pele import regua
    L, volta = regua(k, (0, .742, 0), para); u = .016 * k
    p.gomo('cranio', L((0, .872, .000, .048, .050), (0, .830, .002, .056, .060), (0, .796, .008, .051, .053), (0, .768, .022, .033, .035), (0, .750, .034, .015, .018)), 'cabeca', u)
    p.gomo('cabelo', L((0, .884, -.012, .058, .058), (0, .836, -.026, .070, .062), (0, .788, -.040, .052, .044)), 'cabeca', .006 * k); p.gomo('franja', L((.034, .872, .042, .020, .018), (.058, .832, .030, .018, .020), (.056, .786, .022, .009, .014)), 'cabeca', .008 * k)
    p.gomo('nariz', L((0, .802, .058, .0050), (0, .786, .066, .0075)), 'cabeca', .010 * k); p.gomo('orbita', L((.018, .806, .072, .010), (.040, .808, .064, .010)), 'cabeca', .012 * k, cava=True)
    def rosto(t):
        a, y, z = volta(t); cab = t.eh('cranio', 'cabelo', 'franja', 'nariz', 'orbita'); t.cor(ROSA, cab, luz=t.luz + .04)
        pele = t.eh('cranio', 'nariz', 'orbita') & (z > -.004) & (y < np.minimum(.838 + 1.0 * a, .884 - .60 * a)); t.cor(CR, pele, luz=t.luz * .42 + .50); f = pele & (z > .020); d = lambda cx, cy, rx, ry: ((a - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 < 1
        if mascara:
            t.cor(TINTA, pele & (abs(y - .812 - .12 * a) < .0165 - .06 * a), luz=0.); t.cor(TEAL, f & poli(a, y, [(.010, .808), (.020, .816), (.044, .822), (.032, .809)]), luz=.95); t.cor(ROSA, f & (a < .012) & (abs(y - .7655 - .10 * a) < .0024), luz=.10); return
        c = .803 + .34 * (a - .029); g = lambda s: ((a - .029) / (.0165 * s)) ** 2 + ((y - c) / (.0185 * s)) ** 2 < 1; pal = y < c + .0135
        t.cor(TINTA, f & ((g(1.22) & (y > c - .002)) | poli(a, y, [(.040, .822), (.060, .838), (.046, .806)])), luz=0.); t.cor(CR, f & g(1) & pal, luz=1.); i = lambda rx, ry: ((a - .027) / rx) ** 2 + ((y - c) / ry) ** 2 < 1
        t.cor(TEAL, f & g(1) & pal & i(.0115, .0172), luz=.12); t.cor(TEAL, f & g(1) & pal & i(.0098, .0150) & (y < c - .002), luz=.85); t.cor(TINTA, f & g(1) & pal & i(.0045, .0085), luz=0.); t.cor(CR, f & g(1) & (((a - .0305) / .0032) ** 2 + ((y - c - .006) / .0040) ** 2 < 1), luz=1.)
        t.cor(AMEIXA, f & (abs(y - .8285 - .42 * (a - .02)) < .0026) & (a > .011) & (a < .046), luz=.15); bo = poli(a, y, [(-.01, .7725), (.004, .7715), (.0200, .7775), (.014, .7640), (.004, .7575), (-.01, .7570)]); t.cor(TINTA, f & bo, luz=0.); t.cor(ROSA, f & bo & (y < .7650), luz=.6); t.cor(CR, f & bo & (y > .7705) & (a < .012), luz=1.)
    return rosto
def espiral_plana(m, osso, c, R, n, cor, risca, vira=1, passo=.62, larg=.40, borda=9., esp=.005):
    """Disco com espiral de verdade (a textura dos tubos e espelhada ao meio e so da aneis; a da chapa nao)."""
    c, n = V(*c), uni(V(*n)); l = uni(np.cross(V(0, 1, 0), n)); u = np.cross(n, l); A = np.radians(np.linspace(0, 360, 10))
    def f(t): q = np.stack([t.x, t.y, t.z], -1) - c; x, y = q @ l, q @ u; d, g = np.hypot(x, y), np.arctan2(y, x) * vira / (2 * np.pi); t.cor(cor, luz=.62); t.cor(risca, ((((d / (R * passo) - g) % 1) < larg) & (d < R * .94)) | (d > R * borda), luz=.42 if risca is AMEIXA else .65); return t.img
    chapa(m, osso, [[c + (l * np.cos(a) + u * np.sin(a)) * R * r for a in A] for r in (.03, .50, 1.)], esp, f, tuple(n), False, 1.6)
def caracol(m, osso, c, R, h, n, vira=1):
    """Cacho em tambor facetado, com a espiral larga nas duas faces."""
    c, n = V(*c), uni(V(*n)); m.tubo(osso, [(*(c + n * k * h), R * r, R * r) for k, r in ((-1, 0), (-1, .82), (-.5, 1), (.5, 1), (1, .82), (1, 0))], rs, 9, (0, 1, 0), tampa=False, livre=True, tang=[tuple(n)] * 6); m.pecas[-1]['solido'] = True
    for k in (-1, 1): espiral_plana(m, osso, c + n * k * (h + .003), R * .80, n * k, ROSA, AMEIXA, vira * k)
def penteado(m, gd, pq):
    """Cacho gigante do lado direito e pequeno do esquerdo, com pontas em volta: gd, pq = (x, y, z, raio)."""
    m.osso('cacho', 'cabeca', (.052, .845, -.015), True)
    for s, o, (x, y, z, R) in ((-1, 'cacho_D', gd), (1, 'cacho_E', pq)):
        m.tubo(o, [(.030 * s, .866, -.016, .030, .034), ((.4 * x + .02) * s, .5 * (.866 + y) + .012, z, R * .50, .036), (x * .85 * s, y, z, R * .55, .036)], rs, 7, (0, 1, 0), livre=True); caracol(m, o, (x * s, y, z), R, .040 + .10 * R, (.30 * s, .06, .95), s)
        a = V(x * .80 * s, y - R * .55, z + .012); lamina(m, o, [(*a, R * .34), (*(a + V(-R * .22 * s, -R * .50, .012)), R * .30), (*(a + V(-R * .02 * s, -R * .98, .016)), .002)], .018, rs, (0, 0, 1), .016, False); lamina(m, o, [(*(a + V(R * .20 * s, .0, -.02)), R * .30), (*(a + V(R * .45 * s, -R * .38, -.02)), R * .22), (*(a + V(R * .85 * s, -R * .62, -.022)), .002)], .018, rs, (0, 0, 1), .014, False)
def cartola_alta(m, coroa=False):
    """Cartola-xicara: aba de chapeu que levanta dos lados, copa em oito gomos que abre para cima, alca e bicos de ouro."""
    R = .126 if coroa else .112; N = 14; th = np.linspace(0, 360, N + 1)
    an = lambda r, y, sobe: [(r * np.sin(np.radians(g)), y + sobe * abs(np.sin(np.radians(g))) ** 2.2, .004 + r * 1.04 * np.cos(np.radians(g))) for g in th]
    chapa(m, 'cabeca', [an(.052, .878, 0), an(R * .74, .868, .014), an(R, .864, .044)], .014, lambda t: (t.cor(CR if coroa else OURO, luz=t.luz * .5 + .42), t.cor(OURO, t.r > .80, luz=t.luz * .4 + .42), t.img)[-1], (0, 1, 0), False, 1.2)
    def copa(t): t.cor(CR, luz=t.luz * .4 + .48); t.cor(TEAL, ((t.u * 2 + .02) % 1 < .46), luz=t.luz * .5 + .32); t.cor(AMEIXA, t.y < .898, luz=.4); return t.img
    m.tubo('cabeca', [(0, .878, 0, .058, .058), (0, .925, -.004, .065, .065), (0, .978, -.008, .084, .084)], copa, 8, tampa=False, dens=1.3); m.tubo('cabeca', [(0, .976, -.008, .080, .080), (0, .962, -.008, 0, 0)], am, 8, tampa=False); aro(m, 'cabeca', (0, .978, -.008), .084, .084, .0090, ou, 10); aro(m, 'cabeca', (.106, .975, -.012), .032, .038, .0095, ou, 9, (0, 0, 1), False, (1, 0, 0))
    for g, h, w in (((0, .066, .034), (52, .040, .030), (-52, .040, .030), (128, .036, .030), (-128, .036, .030)) if coroa else ((-56, .062, .038),)):
        d = V(np.sin(np.radians(g)), 0, np.cos(np.radians(g))); b = V(0, .972, -.008) + d * .082; lamina(m, 'cabeca', [(*b, w), (*(b + d * .008 + V(0, h * .45, 0)), w * .55), (*(b + d * .014 + V(0, h, 0)), .002)], .012, ou, tuple(d), .010, False)
def asa_pano(m, osso, cima, baixo, pinta, barriga=.035, prega=.014, nr=5, esp=.008):
    """Asa de pano entre duas linhas de pontos: barriga para tras e pregas que abrem na barra."""
    A, B = [V(*q) for q in cima], [V(*q) for q in baixo]; ch = lambda c, t: A[c] + (B[c] - A[c]) * t - V(0, 0, barriga * np.sin(np.pi * t)) + V(0, 0, prega * (1 if c % 2 else -1) * (.25 + .75 * t))
    chapa(m, osso, [[ch(c, t) for c in range(len(A))] for t in np.linspace(0, 1, nr)], esp, pinta, (0, 0, 1), False, 1.4)
def pano_raios(t):
    t.cor(TEAL, luz=.40 + .20 * ((t.c * 4) % 1 < .5)); [t.cor(CR, abs(t.c - c0 - k * t.r) < .015 + w * t.r, luz=.64 + .14 * ((t.c * 4) % 1 < .5)) for c0, k, w in ((.26, .10, .070), (.50, .47, .085))]; t.cor(AMEIXA, (t.beira < .003) & (t.u < .62), luz=.15); return t.img
def pano_caracol(cx, cy, R):
    def f(t): t.cor(ROSA, luz=.42 + .18 * ((t.c * 4) % 1 < .5)); x, y = t.x - cx, t.y - cy; d, g = np.hypot(x, y), np.arctan2(y, x) / (2 * np.pi); t.cor(AMEIXA, (d < R) & (((d / (R * .56) + g) % 1) < .38), luz=.40); t.cor(AMEIXA, (t.beira < .003) & (t.u < .62), luz=.15); return t.img
    return f
def petala_saia(m, osso, ang, w, L, abre, cor, y0, rx, rz, par=False, s=1, bico=0.):
    """Aba da casaca em ponta comprida: sai do quadril no angulo ang (0 = frente), abre para fora e dobra no meio."""
    d = V(np.sin(np.radians(ang)) * s, 0, np.cos(np.radians(ang))); c0 = V(d[0] * rx, y0, d[2] * rz)
    lamina(m, osso, [(*(c0 + d * (.006 + abre * t ** .8) - V(0, L * t, 0)), w * h) for t, h in ((0, .70), (.32, 1.05), (.66, .85), (1, .03))], .010, lambda t: (t.cor(cor, luz=.44 + .20 * (t.c < .5) - .10 * t.r), t.cor(AMEIXA, t.beira < .003, luz=.15), t.img)[-1], tuple(d), .016, par)
def arlequim_pele(t, gomo, k, fase=0., larg=.40, base=CR, cor=AMEIXA):
    """Losangos compridos em volta do membro."""
    q = t.eh(gomo); u = np.arctan2(t.n[..., 2], t.n[..., 0]) / (2 * np.pi); t.cor(base, q, luz=t.luz * .55 + .40); t.cor(cor, q & (abs(((t.s * k + fase) % 1) - .5) + abs(((u * 2 + .25) % 1) - .5) < larg), luz=t.luz + .04)
def cetro_disco(m, osso, H, z0, R):
    c = V(*H) + V(0, 0, z0); m.tubo(osso, [(*(c + V(x, 0, 0)), r, r) for x, r in ((-.011, 0), (-.011, R), (.011, R), (.011, 0))], ou, 10, (0, 1, 0), livre=True, tampa=False)
    for k in (-1, 1): espiral_plana(m, osso, c + V(.0135 * k, 0, 0), R * .92, (k, 0, 0), TEAL, OURO, k, .50, .45, .86)
