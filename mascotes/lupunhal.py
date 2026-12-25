"""Familia Lupunhal (128 a 131): lobo grafite e prata, pano azul de barra creme, arcos de bambu com nos verdes, trancado e flamulas de pegada."""
from feras import *
GRAF, PRATA, CREM, AZUL, TEAL, BAMB, VERDE, TINTA = rampa('16151d', '2c2a35', '484552', '6a6674'), rampa('6c6c7a', '9696a4', 'bcbcc8', 'e2e2ea'), rampa('a07c58', 'd0ac84', 'f4d8b2', 'fff0d8'), rampa('08123e', '10246e', '1c3ea6', '3a64cc'), rampa('0c3a34', '185c50', '2a8270', '4cac94'), rampa('9c6a30', 'd09c58', 'f2cc8c', 'fee8b8'), rampa('2c7024', '54a83c', '86d862', 'b8f49a'), rampa('0c0a12')
IRIS = (rampa('0c5a3a'), rampa('3cc886')); gf, pr, cr, az, te, bb, vd = liso(GRAF, .10), liso(PRATA, .10), liso(CREM, .10), liso(AZUL, .10), liso(TEAL, .10), liso(BAMB, .10), liso(VERDE, .12)
CAB = ('cabeca', 'cenho', 'orbita', 'queixo', 'orelha', 'miolo', 'maca')
def cabeca(m, p, k, para, foc=1., bravo=.30, palpebra=.92, orelha=1., olho=1., une=.03, tinta=None):
    """Cabeca de lobo na pele, desenhada na regua da prancha do 129 (olhos em .078, .575, .70). foc estica o focinho. Devolve (pintura, L)."""
    L0, v0 = regua(k, (0, .58, .55), para); z0 = .66; L = lambda *P: L0(*[(q[0], q[1], z0 + (q[2] - z0) * foc if q[2] > z0 else q[2], *q[3:]) for q in P]); H = (0, 1, 0); u = lambda x: x * min(1., k * 1.15)
    p.gomo('cabeca', L((0, .590, .430, .120, .115), (0, .615, .520, .180, .150), (0, .600, .610, .160, .128), (0, .545, .690, .092, .078), (0, .502, .765, .050, .048), (0, .490, .815, .031, .031)), 'cabeca', u(une), frente=H, quad=2.3)
    p.gomo('maca', L((.070, .520, .620, .055), (.135, .555, .560, .050)), 'cabeca', u(.03)); p.gomo('cenho', L((.020, .628, .705, .018), (.080, .648, .690, .026), (.145, .668, .625, .018)), 'cabeca', u(.02)); p.gomo('orbita', L((.050, .575, .745, .018), (.115, .588, .705, .024)), 'cabeca', u(.02), cava=True); p.gomo('queixo', L((0, .452, .650, .058, .030), (0, .450, .745, .032, .022)), 'cabeca', u(.02), frente=H)
    y = lambda v: .70 + (v - .70) * orelha; p.gomo('orelha', L((.100, y(.700), .510, .092, .038), (.132, y(.810), .492, .078, .032), (.154, y(.920), .474, .044, .020), (.166, y(1.010), .460, .010, .010)), 'orelha', u(.02), frente=(.25, 0, 1), quad=1.9); p.gomo('miolo', L((.110, y(.745), .552, .052, .026), (.134, y(.820), .530, .050, .024), (.154, y(.920), .500, .018, .018)), 'orelha', u(.008), frente=(.25, 0, 1), cava=True)
    def rosto(t):
        a, y_, z = v0(t); z = np.where(z > z0, z0 + (z - z0) / foc, z); c = t.eh(*CAB); f = c & (t.n[..., 2] > -.2)
        if tinta: return tinta(t, a, y_, z, c, f)
        t.cor(GRAF, c, luz=t.luz + .04)
        t.cor(CREM, f & (z > .57) & (y_ < .535 - .10 * (a - .05)) & (a < .16), luz=t.luz * .5 + .44); t.cor(CREM, f & (z > .55) & poli(a, y_, [(-.01, .50), (.030, .520), (.022, .600), (.052, .672), (.110, .745), (.088, .762), (.040, .715), (.018, .770), (.006, .690), (-.01, .670)]), luz=t.luz * .45 + .48); t.cor(CREM, f & (z > .60) & poli(a, y_, [(.040, .640), (.120, .672), (.100, .690), (.052, .664)]), luz=t.luz * .4 + .5); t.cor(CREM, t.eh('miolo'), luz=t.luz * .6 + .34)
        olho_pele(t, a, y_, z, (.080, .578, .715), (.50, .08, .86), .044 * olho, .043 * olho, IRIS, c, bravo=bravo, palpebra=palpebra, cilio=.6, tam=.70, pupila=.30, alta=1.9, fino=.004)
        t.cor(TINTA, c & (z > .808) & (y_ > .484), luz=.1 + .5 * (y_ > .510)); t.cor(TINTA, c & (z > .665) & (abs(y_ - .462 - .22 * np.clip(.735 - z, 0, .1)) < .0050) & (a > .003), luz=0.)
    return rosto, L
def penugem(m, L, itens, cor=None, osso='cabeca', esp=.016):
    """Penas de pelo em volta do rosto: itens (raiz, ponta, meia largura) na regua da cabeca."""
    for a, b, w in itens:
        a, b = V(*a), V(*b); c = a * .52 + b * .48 + V(.012, .012, .010); q = L((*a, w * .7), (*c, w), (*(b * .72 + c * .28), w * .62), (*b, .002)); lamina(m, osso, q, esp * q[1][3] / .03, lambda t: t.cor(PRATA if cor is None else cor, luz=t.luz * .6 + .26 + .12 * (t.c < .5)).img, (.45, .25, 1), q[1][3] * .35, True)
GOLA = [((.125, .640, .600), (.300, .690, .470), .036), ((.135, .590, .610), (.315, .590, .490), .040), ((.125, .540, .625), (.290, .490, .530), .040), ((.095, .500, .640), (.215, .410, .580), .036)]
def bambu(m, osso, pts, r, nos=1.28, par=True): cana(m, osso, pts, r, bb, nos, par)
def rabo(m, pts, r, cortes, pai='quadril', nome='cauda'):
    """Trancado verde em ossos cauda1, cauda2...: pts sem raio; devolve o nome do ultimo."""
    P = [V(*q) for q in pts]; cs = list(cortes) + [len(P) - 1]
    for i, (a, b) in enumerate(zip(cs, cs[1:])): m.osso(f'{nome}{i + 1}', pai if i == 0 else f'{nome}{i}', P[a]); tranca(m, f"{nome}{i + 1}", P[a:b + 1], r, te, r * 2.1)
    return f'{nome}{len(cs) - 1}'
def adaga(m, osso, h, k=1.):
    """Punhal de cabo de bambu e lamina azul de fio creme, apontado para +Z a partir de h."""
    h = V(*h); q = lambda z, y=0., x=0.: tuple(h + V(x, y, z) * k); m.tubo(osso, [(*q(-.070), .0125 * k, .0125 * k), (*q(.060), .0125 * k, .0125 * k)], liso(TEAL, .15), 6, (0, 1, 0), livre=True); no(m, osso, q(-.076), .021 * k, bb, (0, 0, 1)); no(m, osso, q(.064), .024 * k, vd, (0, 0, 1))
    def f(t): t.cor(CREM, luz=.86 - .30 * (t.c < .5)); t.cor(AZUL, (abs(t.c - .5) > .10) & (abs(t.c - .5) < .34 - .16 * t.r) & (t.r < .72) & (t.r > .06), luz=.62 - .20 * (t.c < .5)); return t.img
    for s in (1, -1): chapa(m, osso, [[q(z, -w), q(z, 0, .012 * s * (w > .003)), q(z, w)] for z, w in ((.070, .022), (.105, .046), (.200, .034), (.330, .002))], .006, f, (s, 0, 0), False, 1.2)
# ------------------------------------------------------------ versao adulta (130 e 131)
def fera(m, p, k, para, une=.03, orelha=1.):
    """Cabeca de lobo adulto, medida no perfil das pranchas: cunha comprida, testa baixa, sobrancelha pesada sobre olho em fenda. Regua: olho em (.085, .592, .690), focinho ate z .875, queixo em y .42."""
    L, v = regua(k, (0, .58, .55), para); H = (0, 1, 0); u = lambda x: x * min(1., k * 1.15)
    p.gomo('cabeca', L((0, .585, .400, .105, .110), (0, .602, .500, .150, .128), (0, .588, .600, .136, .112), (0, .556, .680, .098, .086), (0, .522, .760, .066, .060), (0, .500, .830, .047, .042), (0, .492, .868, .032, .028)), 'cabeca', u(une), frente=H, quad=2.6)
    p.gomo('queixo', L((0, .462, .600, .078, .042), (0, .446, .730, .047, .028), (0, .450, .812, .030, .018)), 'cabeca', u(.015), frente=H); p.gomo('maca', L((.105, .520, .610, .058), (.146, .555, .530, .056)), 'cabeca', u(.03))
    p.gomo('orbita', L((.070, .588, .735, .016), (.120, .598, .680, .020)), 'cabeca', u(.012), cava=True); p.gomo('cenho', L((.022, .604, .738, .020), (.072, .636, .700, .027), (.128, .672, .628, .024), (.158, .700, .560, .012)), 'cabeca', u(.012))
    y = lambda q: .69 + (q - .69) * orelha; p.gomo('orelha', L((.092, y(.690), .500, .080, .040), (.118, y(.800), .480, .066, .032), (.140, y(.920), .458, .036, .020), (.154, y(1.040), .440, .006, .006)), 'orelha', u(.02), frente=(.30, 0, 1), quad=1.9); p.gomo('miolo', L((.104, y(.735), .545, .044, .026), (.122, y(.820), .520, .040, .024), (.141, y(.940), .485, .012, .014)), 'orelha', u(.006), frente=(.30, 0, 1), cava=True)
    def rosto(t):
        a, y_, z = v(t); c = t.eh(*CAB); f = c & (z > .47); pl = lambda *q: f & poli(a, y_, q); lz = t.luz
        t.cor(GRAF, c, luz=lz * .9 + .06); t.cor(CREM, t.eh('miolo'), luz=lz * .6 + .30); t.cor(GRAF, t.eh('miolo') & (y_ < .755 + .10 * abs(a - .110)), luz=lz * .9 + .06)
        t.cor(CREM, f & (z > .575) & (y_ < .512 + .12 * np.clip(.80 - z, 0, .2)) & (y_ > .425), luz=lz * .5 + .42)                                            # focinho de baixo claro
        t.cor(CREM, pl((-.01, .568), (.014, .560), (.030, .606), (.075, .652), (.140, .694), (.185, .752), (.110, .722), (.058, .694), (.022, .650), (-.01, .636)), luz=lz * .45 + .48)   # sobrancelha clara em V
        t.cor(TINTA, pl((.026, .588), (.075, .624), (.145, .664), (.140, .640), (.092, .604), (.040, .576)), luz=.2)                                          # sombra funda debaixo dela
        olho_pele(t, a, y_, z, (.082, .592, .700), (.70, .05, .71), .037, .021, IRIS, c, bravo=.42, palpebra=.42, cilio=.55, tam=.66, pupila=.20, alta=1.5, fino=.006)
        t.cor(TINTA, f & (z > .600) & (z < .800) & (abs(y_ - (.560 - .42 * (z - .690))) < .0045) & (z > .700), luz=.2)                                         # vinco do olho ao focinho
        t.cor(TINTA, c & (z > .848) & (y_ > .478), luz=.1 + .5 * (y_ > .508)); t.cor(TINTA, f & (z > .640) & (abs(y_ - .468 + .28 * np.clip(.690 - z, 0, .1)) < .0046), luz=0.)
    return rosto, L
def juba(m, L, itens, cor=None, osso='cabeca', esp=.014, cai=.035):
    """Tufos pontudos, largos na raiz e varridos para tras, com quilha: (raiz, ponta, meia largura) na regua da cabeca."""
    for a, b, w in itens:
        a, b = V(*a), V(*b); c = a * .66 + b * .34 + V(.020, .022, .010); d = a * .32 + b * .68 + V(.014, .014, 0); q = L((*a, w * .7), (*c, w), (*d, w * .55), (*(b - V(0, cai, 0)), .001)); lamina(m, osso, q, esp * q[1][3] / .03, lambda t: t.cor(PRATA if cor is None else cor, luz=t.luz * .62 + .16 + .16 * (t.c < .5) - .10 * (t.r < .3)).img, (.55, .35, 1), q[1][3] * .42, True)
COLAR = [((.125, .665, .540), (.400, .760, .260), .046), ((.138, .620, .580), (.470, .630, .300), .050), ((.138, .565, .600), (.460, .490, .350), .052), ((.125, .510, .615), (.390, .345, .410), .050), ((.095, .470, .625), (.270, .240, .480), .044), ((.050, .450, .620), (.120, .215, .540), .036)]
NUCA = [((.140, .650, .440), (.330, .760, .120), .064), ((.150, .570, .430), (.360, .590, .110), .068), ((.130, .490, .430), (.310, .400, .150), .064), ((.055, .730, .470), (.075, .900, .170), .054), ((.0, .725, .400), (.0, .800, .040), .064), ((.085, .690, .380), (.180, .730, .040), .066)]
def pano_f(barra=.017, cor=None, k=.5):
    """Pano grosso de barra creme continua, com um lado da quilha mais claro."""
    def f(t): t.cor(AZUL if cor is None else cor, luz=t.luz * k + .22 + .15 * (t.c < .5)); t.cor(CREM, t.beira < barra, luz=t.luz * .35 + .46 + .06 * (t.c < .5)); return t.img
    return f
def ponta(m, osso, a, b, c, w, esp, pinta, olha, quilha=.018, dens=1.15, par=True, sobe=.022):
    """Ponta de manto em lanca: larga ate a metade e fechando reta, de a (raiz) por b (ombro) ate c."""
    a, b, c = V(*a), V(*b), V(*c); return lamina(m, osso, [(*a, w * .72), (*b, w), (*(b * .45 + c * .55 + V(.010, sobe, 0)), w * .80), (*c, .003)], esp, pinta, olha, quilha, par, dens)
def bicuda(m, osso, topo, meio, baixo, w, esp, pinta, olha, quilha=.026, dens=1.2):
    """Placa em losango comprido (coxote, joelheira): bico em cima e em baixo."""
    a, b, c = V(*topo), V(*meio), V(*baixo); lamina(m, osso, [(*a, .004), (*(a * .35 + b * .65), w * .80), (*b, w), (*(b * .45 + c * .55), w * .74), (*c, .004)], esp, pinta, olha, quilha, True, dens)
