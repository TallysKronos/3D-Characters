"""Familia Vespergume (152, 153, 156): morcego-raposa roxo de mascara creme, orelhas de vela com lobulos vermelhos, laminas de osso na testa e olhos em brasa."""
from feras import *
ROXO, VERM, CREM, OSSO, TINTA = rampa('2a1523', '40202f', '5a2d47', '7a4460'), rampa('641626', '8e2236', 'b8304a', 'd85468'), rampa('b08c78', 'd8b8a2', 'fae2ce', 'fff2e6'), rampa('a88a74', 'd4b8a2', 'f6e2d0', 'fff6ec'), rampa('14080f')
IRIS = (rampa('7c0c1c'), rampa('f0344c')); rx_, vm, cr, os_ = liso(ROXO, .10), liso(VERM, .10), liso(CREM, .10), liso(OSSO, .10)
CAB = ('cabeca', 'maca', 'cenho', 'orbita', 'queixo')
def cabeca(m, p, k, para, presas=False, une=.022):
    """Cabeca em cunha, olhos na regua do 152: olho (.058, .530, .300), nariz z .385, queixo y .430. Devolve (pintura, L)."""
    L, v = regua(k, (0, .53, .20), para); H = (0, 1, 0); u = une * min(1., k)
    p.gomo('cabeca', L((0, .550, .130, .080, .080), (0, .555, .195, .098, .090), (0, .535, .260, .084, .070), (0, .502, .320, .054, .046), (0, .478, .362, .033, .030), (0, .474, .382, .019, .017)), 'cabeca', u, frente=H, quad=2.4)
    p.gomo('maca', L((.070, .505, .235, .040), (.095, .525, .185, .036)), 'cabeca', u); p.gomo('queixo', L((0, .455, .255, .044, .024), (0, .444, .325, .028, .016), (0, .446, .355, .016, .010)), 'cabeca', u * .5, frente=H)
    p.gomo('orbita', L((.050, .526, .318, .013), (.080, .536, .278, .013)), 'cabeca', u * .4, cava=True); p.gomo('cenho', L((.018, .540, .332, .014), (.052, .560, .312, .018), (.090, .586, .262, .013)), 'cabeca', u * .5)
    def rosto(t):
        a, y, z = v(t); c = t.eh(*CAB); f = c & (z > .16); lz = t.luz; t.cor(ROXO, c, luz=lz + .02)
        t.cor(CREM, f & (y < .496 + .10 * np.clip(a - .02, 0, .1) - .10 * np.clip(.30 - z, 0, .1)) & (z > .205 + .5 * a), luz=lz * .5 + .42)
        t.cor(CREM, f & (z > .30) & (a < .010 + .10 * np.clip(y - .49, 0, .1)) & (y < .575), luz=lz * .5 + .42)
        t.cor(CREM, f & poli(a, y, [(.040, .566), (.066, .592), (.104, .616), (.082, .584), (.054, .562)]), luz=.80)
        t.cor(TINTA, f & poli(a, y, [(.020, .520), (.046, .546), (.094, .572), (.104, .562), (.080, .528), (.050, .506)]), luz=.1)
        olho_pele(t, a, y, z, (.0600, .532, .300), (.62, .05, .78), .0300, .0210, IRIS, c, bravo=.40, palpebra=.52, cilio=.4, tam=.72, pupila=.24, alta=1.7, fino=.003)
        t.cor(TINTA, c & (z > .368) & (y > .474) & (a < .016), luz=.1); t.cor(TINTA, f & (z > .270) & (abs(y - .4585 - .16 * np.clip(.335 - z, 0, .1)) < .0036), luz=0.); return t
    for a, b, w in (((.012, .490, .374), (.105, .655, .292), .030),): a, b = V(*a), V(*b); lamina(m, 'cabeca', L((*a, w * .45), (*(a * .55 + b * .45 + V(.010, .012, .014)), w), (*b, .0015)), .012 * k, cr, (.35, .15, 1), .008 * k, True)
    for a, b, w in (((.088, .545, .215), (.180, .560, .110), .034), ((.088, .505, .215), (.172, .490, .120), .032), ((.070, .470, .225), (.128, .425, .145), .028), ((.078, .590, .205), (.135, .650, .120), .028), ((.030, .620, .175), (.040, .690, .080), .032)): a, b = V(*a), V(*b); lamina(m, 'cabeca', L((*a, w * .8), (*(a * .55 + b * .45 + V(.008, .008, .008)), w), (*b, .0015)), .014 * k, rx_, (.5, .2, 1), .012 * k, True)
    for x, y, z, r, h in (((.020, .470, .366, .0085, .070), (.036, .462, .330, .0065, .036)) if presas else ((.030, .464, .338, .0055, .020),)): q = L((x, y, z, r, r), (x + .001, y - h * .5, z + .005, r * .85, r * .85), (x, y - h, z - .001, 0, 0)); m.tubo('cabeca', q, os_, 6, par=True, tampa=False)
    return rosto, L
def vela_orelha(m, osso, G, corta=.60):
    """Orelha de vela: grade [linha][frente, meio, beirada], roxa na frente, creme no pano, vermelha nos lobulos; verso roxo com friso vermelho."""
    def frente(t): t.cor(CREM, luz=t.luz * .4 + .50 - .10 * (t.c > .45)); t.cor(VERM, t.c > corta + .16 * abs(np.sin(t.r * np.pi * 2.2)), luz=t.luz * .15 + .50); t.cor(ROXO, (t.c < .20) | (t.r > .93), luz=t.luz * .6 + .24); return t.img
    def costas(t): t.cor(ROXO, luz=t.luz * .6 + .16); t.cor(VERM, t.c > .86, luz=t.luz * .4 + .34); return t.img
    pano2(m, osso, G, .012, frente, costas, (.6, 0, .8), True, 1.2); friso(m, osso, [l[0] for l in G], .0105, rx_, True, 5)
def tufos(m, osso, itens, cor=None, olha=(.6, .3, .7), esp=.016):
    """Pontas de pelo grossas: (raiz, ponta, meia largura)."""
    for a, b, w in itens: a, b = V(*a), V(*b); s = 0 if abs(a[0]) < 1e-6 and abs(b[0]) < 1e-6 else 1; lamina(m, osso, [(*a, w * .75), (*(a * .52 + b * .48 + V(.008 * s, .010, .006)), w), (*b, .0015)], esp, liso(ROXO if cor is None else cor, .10), olha, w * .40, bool(s))
def garra_osso(m, osso, itens, r): garras(m, osso, itens, r, os_, n=5)
