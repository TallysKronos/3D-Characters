# Receitas dos cabelos comuns. Cada funcao recebe c (Cabelo) e monta o penteado com mechas, bolas, capa e raspado; as unidades estao no topo de motor.py. s = lado: 1 esquerda dela, -1 direita.
_r = np.random.default_rng
CONT = [(56,430),(62,500),(68,590),(73,640),(78,600),(86,560),(98,560),(108,640),(118,760),(130,850),(150,905),(180,915)]       # costeleta, orelha e nuca
NATURAL = [(0,285),(32,290),(46,335)]+CONT; COBERTA = [(0,240),(44,240),(52,310)]+CONT
CHEIA = [(0,.76),(30,.78),(46,.92),(60,1.1),(74,1.22),(96,1.2),(112,1.42),(180,1.6)]          # ate onde a massa de baixo desce
BAIXA = [(0,.74),(30,.76),(46,.90),(60,1.12),(74,1.35),(110,1.6),(180,1.75)]
TAM = (1.32, .74, 1.08, .60, 1.18, .82)       # grande, pequena, media...: fileira de mechas iguais parece grama
def fila(c, quantas, az0, az1, v0, v1, w, h, seed=1, dv=.05, daz=5, gira=0, vario=1., **k):          # mechas lado a lado, da raiz (v0) a ponta (v1, numero ou funcao do az); vario = 0 deixa todas iguais
    R = _r(seed); vario *= 'perfil' not in k and k.get('mola', True); f = np.array([1+(TAM[(i+seed) % 6]-1)*vario for i in range(quantas)]); p = np.cumsum(f)-f/2; p = (p-p[0])/max(1e-9, p[-1]-p[0])      # a larga ocupa mais espaco
    for a, g in zip(az0+(az1-az0)*p, f):
        v = v1(a) if callable(v1) else v1; c.mecha((a-gira, v0), (a+R.uniform(-daz, daz), v+R.uniform(-dv, dv)+.10*vario*(g-1)*(v-v0)), w*g*R.uniform(.92, 1.08), tuple(x*(1+.25*vario*(g-1)) for x in h), **k)
_ab = lambda a: abs((a+180) % 360-180)
def cortina(c, pontas, w=.21, h=(.05, .20, .10), risca=0, **k):      # repartido: mechas que saem da risca e abrem para os lados; pontas = [(az, v)] da frente para tras
    for s in (1, -1):
        for i, (a, v) in enumerate(pontas): r = .70-.17*i; c.mecha((risca+3*s, r), (s*a, v), w, (h[0], h[1]-.015*i, h[2]), via=[(risca*.5+s*(16+12*i), max(.45, r-.02), 0), (s*(a*.80+6), .92+.06*i, 0)], **k)

def raspadinho(c): c.raspado(NATURAL, .030, .30)
def degrade(c):          # curto espetado em cima, lados raspados
    c.raspado(COBERTA); c.capa(.06, [(0,.70),(50,.72),(70,.74),(180,.80)]); R = _r(3)
    for v, n, L, d, w in ((.06,5,.50,.04,.105),(.20,11,.48,.08,.105),(.36,16,.46,.12,.105),(.52,20,.40,.14,.10),(.67,22,.30,.15,.10)):
        for a in np.arange(n)*360/n+R.uniform(0, 20): c.espeto(a+R.uniform(-6, 6), v+R.uniform(-.03, .03), L*R.uniform(.72, 1.2), d, w, R.uniform(-.12, .12), gros=.6)
    fila(c, 20, -171, 171, .60, .86, .13, (.05,.13,.17), 9, .03, 3, mola=False, n=9)
def moicano(c):          # crista do topo a nuca, com a nuca comprida
    c.raspado(COBERTA); R = _r(4)
    for i, u in enumerate(np.linspace(-.72, .92, 14)):       # u: da testa (-) a nuca (+)
        a, v = (0, -u) if u < 0 else (180, max(.01, u)); L = np.interp(u, [-.72, -.3, .2, .92], [.62, .88, .82, .42])
        for s in (-1, 0, 1): p = P_(a, v, -.03)+[.12*s, 0, 0]; n = p-_CC; n /= np.linalg.norm(n); tras = np.array([0, .30, .10]); c.fio(spline([p, p+n*L*.5+[.05*s, 0, 0], p+n*L*R.uniform(.72, 1.12)*(1-.16*abs(s))+tras*L*.8+[(.30*s+R.uniform(-.13, .13)), 0, 0]], 12), .17, 'topo', guia=(s*.5+.01, -.8, .1), gros=.75, n=10, mola=False)
    for a, v in ((-10,.92),(9,1.),(0,.86)): c.mecha((a*.5, .60), (a, v), .15, (.04,.22,.12), nome='franja')
    fila(c, 7, 126, 234, 1.15, lambda a: 2.0+.12*math.cos(math.radians(a*3)), .17, (.0,.10,.22), 6, .08, cola=.8, cor='M')
    fila(c, 6, 136, 224, .96, 1.74, .19, (.0,.14,.24), 8, .08, cola=.8)
def _pontos(n, baixo): return [(math.degrees(i*2.39996) % 360, math.degrees(math.asin(1-(1-math.sin(math.radians(baixo)))*(i+.5)/n))) for i in range(n)]       # espalha n pontos por igual da esfera ate a elevacao baixo
def cachinhos(c):        # cachos em bola, curtos e fofos
    borda = [(0,.80),(40,.84),(56,1.),(74,1.18),(96,1.2),(125,1.42),(180,1.5)]; c.raspado(NATURAL, .018, .1); c.capa(.12, [(a, v-.07) for a, v in borda]); R = _r(2)
    for a, e in _pontos(120, -58):
        v = 1-e/90; lim = I(_ab(a), borda)
        if v > lim: continue
        q = P_(a, v, .13+R.uniform(-.02, .05)); n = q-np.array([0, 0, min(.5, q[2])]); c.bola(q, n, .165*R.uniform(.88, 1.15), .85, giro=R.uniform(0, 6))
    for k in range(9): a = -46+92*k/8; q = P_(a, .80+.03*(k % 2), .15); c.bola(q, q-_CC, .145, .9, giro=k*1.3)
def black(c):            # black power: um volume so, com a borda em gominhos
    borda = [(0,.74),(42,.80),(56,1.0),(70,1.2),(96,1.24),(125,1.48),(180,1.55)]; c.raspado(NATURAL, .018, .1); c.capa(.40, [(a, v-.10) for a, v in borda], escura=False); R = _r(2)
    for a, e in _pontos(150, -62):
        v = 1-e/90; lim = I(_ab(a), borda)
        if v > lim: continue
        h = .33 if v < lim-.22 else .22; q = P_(a, v, h+R.uniform(-.02, .02)); c.bola(q, q-np.array([0, 0, min(.5, q[2])]), .235*R.uniform(.92, 1.08), .85, giro=R.uniform(0, 6), risco=False)
    for a in np.arange(0, 360, 15.): q = P_(a, I(_ab(a), borda)-.03, .20); c.bola(q, q-np.array([0, 0, min(.5, q[2])]), .20, .9, risco=False)
def dreads(c):
    c.raspado(NATURAL, .02, .1); c.capa(.05, CHEIA); D = dict(perfil=CORDA, redondo=True, fios=0, aneis=7, n=14)
    fila(c, 15, 66, 294, .55, lambda a: 1.80-.08*math.cos(math.radians(a*5)), .088, (.08,.17,.15), 1, .07, 3, **D); fila(c, 15, 58, 302, .28, 1.52, .088, (.12,.27,.25), 2, .09, 5, **D)
    fila(c, 9, -56, 56, .30, lambda a: 1.06+.40*(abs(a)/56)**2, .085, (.12,.27,.18), 3, .06, 3, nome='franja', **D); fila(c, 11, -165, 165, .06, lambda a: .98 if _ab(a) < 50 else 1.22, .088, (.16,.35,.32), 4, .06, 6, nome='topo', **D)
def lateral(c):          # repartido de lado, penteado para o outro
    c.raspado(NATURAL, .02, .1); c.capa(.07, CHEIA)
    fila(c, 13, 72, 288, .45, lambda a: 1.30 if _ab(a) < 100 else 1.62, .20, (.05,.12,.07), 1, .05, cola=.9, mola=False); fila(c, 10, 76, 284, .18, 1.20, .23, (.08,.18,.15), 2, .07, cola=.6)
    for i, (r, a, v, x) in enumerate([(.80,-40,.92,.30),(.74,-62,1.10,.26),(.62,-78,1.02,.30),(.48,-92,1.16,.22),(.34,-112,1.06,.26),(.18,-138,1.10,.22)]): c.mecha((32, r), (a, v), .23, (.03,.42-.03*i,x), via=[(12-10*i, .68-.11*i, 0), (-22-16*i, .70-.03*i, 0)], nome='franja', fios=2, sobe=.05)
    for i, (a, v) in enumerate([(56,.98),(70,1.22),(92,1.12),(122,1.18)]): c.mecha((34, .74-.16*i), (a, v), .20, (.05,.18,.16), fios=2)
def para_tras(c):        # penteado para tras, lados raspados
    c.raspado(COBERTA); c.capa(.06, [(0,.60),(48,.66),(62,.74),(110,.84),(180,1.08)]); B = [(0, .2), (.10, .8), (.35, 1), (.72, .8), (.9, .4), (1, 0)]
    for i, a in enumerate(np.linspace(-66, 66, 12)):
        k = abs(a)/66; c.mecha((a, .74+.10*k), (180-a*.75, .92+.10*(i % 2)), .19, (-.05,.40-.22*k*k,.10), via=[(a*1.02, .60, 0), (a*1.15, .34+.16*k, 0), (180-a*1.05, .42+.24*k, 0)], nome='topo', fios=2, n=20, mola=False, perfil=B)
    fila(c, 7, 122, 238, .62, 1.24, .17, (.06,.11,.09), 3, .05, cola=.9)
def tigela(c):           # corte reto em volta, franja reta
    c.raspado(NATURAL, .02, .1); c.capa(.08, CHEIA); lim = lambda a: 1.12 if _ab(a) < 50 else 1.12+.22*min(1, (_ab(a)-50)/40) if _ab(a) < 90 else 1.34+.10*min(1, (_ab(a)-90)/60)
    fila(c, 24, 0, 345, .10, lim, .185, (.10,.19,.13), 1, .0, 0, perfil=RETA, gros=.30, fios=1); c.capa(.155, [(a, lim(a)-.10) for a in (0, 50, 70, 90, 120, 150, 180)], escura=False)
def meio(c):             # repartido no meio, na altura da orelha
    c.raspado(NATURAL, .02, .1); c.capa(.07, CHEIA); fila(c, 13, 78, 282, .35, 1.55, .21, (.06,.14,.06), 1, .06, cola=.7); fila(c, 11, 70, 290, .10, 1.30, .24, (.09,.20,.13), 2, .07, cola=.4)
    cortina(c, [(40,1.30),(58,1.42),(76,1.46),(100,1.40)], .20, (.05,.22,.10), fios=2)
def repicado(c):         # curto, em camadas, franja solta
    c.raspado(NATURAL, .02, .1); c.capa(.07, CHEIA); fila(c, 14, 68, 292, .45, 1.62, .19, (.05,.13,.13), 1, .10, 6, cola=.7); fila(c, 13, 62, 298, .22, 1.34, .21, (.08,.20,.23), 2, .09, 7, sobe=.03)
    for a0, a, v, w in ((14,-50,1.24,.18),(4,-31,1.20,.19),(8,-11,1.25,.18),(10,10,1.17,.17),(16,29,1.24,.18),(20,50,1.27,.18)): c.mecha((a0, .30), (a, v), w, (.08,.20,.09), nome='franja', fios=2)
    fila(c, 10, -160, 164, .05, .98, .21, (.11,.24,.26), 5, .08, 8, nome='topo'); c.espeto(165, .06, .40, .22, .10)
def franja_longa(c):     # franja comprida de um lado so
    c.raspado(NATURAL, .02, .1); c.capa(.07, CHEIA); fila(c, 14, 66, 294, .42, 1.58, .19, (.05,.13,.11), 1, .10, 6, cola=.7); fila(c, 12, 64, 296, .18, 1.30, .22, (.08,.19,.20), 2, .08, 7)
    for i, (a, v, w) in enumerate(((-6,1.34,.17),(-21,1.56,.20),(-39,1.66,.21),(-56,1.54,.20),(-74,1.46,.20))): c.mecha((26, .70-.13*i), (a, v), w, (.05,.24-.01*i,.09), via=[(12-9*i, .66-.10*i, 0), (a*.9, .98, 0)], nome='franja', fios=2)
    for i, (a, v) in enumerate(((44,1.12),(60,1.36),(82,1.32))): c.mecha((28, .68-.17*i), (a, v), .17, (.05,.17,.12), fios=2)
    fila(c, 7, 100, 262, .05, .98, .21, (.11,.23,.24), 5, .07, 8, nome='topo')
def ondulado(c):         # medio, ondas soltas ate o queixo
    c.raspado(NATURAL, .02, .1); c.capa(.09, BAIXA); O = lambda i: (.085, 1.7, i*1.9)
    for i, a in enumerate(np.linspace(68, 292, 15)): c.mecha((a, .35), (a, 1.92+.07*math.sin(i*2.2)), .20, (.06,.15,.14), cola=.35, onda=O(i), cor='M' if i % 2 and _ab(a) < 150 else 'N')
    for i, a in enumerate(np.linspace(62, 298, 13)): c.mecha((a, .10), (a, 1.60+.09*math.sin(i*2.9)), .24, (.09,.23,.22), cola=.3, onda=O(i+.7))
    for s in (1, -1):
        for i, (a, v) in enumerate([(30,1.24),(47,1.50),(63,1.70),(82,1.62)]): c.mecha((6+3*s, .70-.16*i), (s*a, v), .165, (.05,.23,.13), via=[(s*(18+11*i), .62-.08*i, 0), (s*(a*.85+6), .95+.05*i, 0)], onda=(.065, 1.5, i*1.4+(s > 0)), fios=2)
def mullet(c):           # frente repicada, nuca comprida e virada
    c.raspado(NATURAL, .02, .1); c.capa(.07, BAIXA[:-2]+[(110,1.36),(180,1.40)])
    fila(c, 13, 102, 258, .62, lambda a: 2.28+.16*math.cos(math.radians(a*4)), .16, (.05,.12,.26), 1, .09, 6, cola=.75, cor='M'); fila(c, 11, 88, 272, .40, 1.92, .18, (.07,.17,.26), 3, .09, 6, cola=.6)
    fila(c, 13, 60, 300, .18, 1.36, .21, (.09,.22,.25), 2, .09, 7)
    for a0, a, v, w in ((8,-54,1.40,.18),(4,-35,1.26,.19),(6,-13,1.20,.18),(12,12,1.10,.16),(16,32,1.24,.18),(18,53,1.40,.18)): c.mecha((a0, .30), (a, v), w, (.08,.21,.10), nome='franja', fios=2)
    fila(c, 9, -150, 160, .05, .96, .21, (.11,.25,.27), 5, .08, 8, nome='topo')
def mullet_repartido(c):  # nuca comprida, franja aberta no meio
    c.raspado(NATURAL, .02, .1); c.capa(.07, BAIXA[:-2]+[(110,1.36),(180,1.40)])
    fila(c, 13, 102, 258, .62, lambda a: 2.18+.14*math.cos(math.radians(a*4)), .16, (.05,.12,.30), 1, .09, 6, cola=.75, cor='M'); fila(c, 11, 84, 276, .40, 1.86, .18, (.07,.17,.30), 3, .09, 6, cola=.6)
    fila(c, 13, 62, 298, .18, 1.32, .21, (.09,.23,.32), 2, .09, 7, sobe=.04); cortina(c, [(24,1.16),(42,1.30),(60,1.42),(80,1.36)], .18, (.05,.23,.17), fios=2)
    fila(c, 8, 80, 280, .05, .98, .21, (.11,.25,.30), 5, .08, 8, nome='topo')
def _longo(c, v1, onda=None, w=.21):
    c.raspado(NATURAL, .02, .1); c.capa(.07, BAIXA); O = lambda i, a=.12: None if onda is None else (a, onda, i*1.7)
    for i, a in enumerate(np.linspace(126, 234, 9)): c.mecha((a, .45), (a, v1-.10*(i % 2)), w, (.05,.10,.06), onda=O(i), cor='M', n=22)
    for i, a in enumerate(np.linspace(118, 242, 9)): c.mecha((180+(a-180)*.6, .12), (a, v1-.16+.08*(i % 2)), w*1.12, (.08,.17,.11), onda=O(i+.5), n=22, fios=2)
    for s in (1, -1):
        for i, a in enumerate((82, 96, 110)): c.mecha((s*a, .30), (s*(a+6), min(v1-.14, 2.16)-.06*(i % 2)), w, (.06,.13,.10), onda=O(i+s), n=22)       # fecha o lado, atras das da frente; para no ombro, senao a ponta fura a manga
        for i, (r, a, m, v) in enumerate([(.70,42,40,v1-.30),(.54,40,54,v1-.12),(.38,37,70,v1-.02),(.22,126,92,v1-.06)]):       # as da frente passam por cima do ombro, as de tras caem nas costas
            c.mecha((3*s, r), (s*a, v), w, (.05,.20-.01*i,.08+.02*i), via=[(s*(18+13*i), max(.42, r-.04), 0), (s*(m+4), .96, 0), (s*(m*.7+a*.3+6), 1.55, 0)], onda=O(i+s, .085), n=22, fios=2, nome='mecha', solta=.25)
def liso_longo(c): _longo(c, 2.42)
def liso_extra(c): _longo(c, 2.95, w=.22)
def ondulado_longo(c):   # franja em cortina, topo rente e poucas ondas grandes que abrem abaixo da orelha: conceitos/cabelo_ondulado_longo.png
    c.LADO = 256; c.tinta = (.62, .90); c.capa(.07, [(0,.74),(30,.78),(46,.92),(60,1.12),(74,1.3),(110,1.65),(180,1.8)]); R = _r(5)
    J = lambda pts, s, da=0, dh=0, dv=0: [(s*(a+da*min(1, i/2)), v+dv*(i/len(pts))**2, h+dh*min(1, i/2)) for i, (a, v, h) in enumerate(pts)]
    c.tinta = (.40, .72)          # por dentro: fecha o pescoco e aparece a segunda cor entre as da frente
    for a in np.linspace(66, 294, 13): k = R.uniform(-1, 1); c.fita([(a, .50, .04), (a, .95, .10), (a+6*k, 1.5, .12), (a-7*k, 2.0, .18), (a+7*k, 2.45+.08*k, .32)], .23, n=20)
    c.tinta = (.62, .90); k = dict(kael=.62, bento=.22).get(PERS, 1)          # gola e capuz mais grossos: a ponta da frente para antes de encostar
    TR = [(5,.24,.08),(80,.24,.14),(124,.70,.20),(136,1.10,.28),(120,1.50,.48),(137,1.94,.42),(122,2.34,.66),(134,2.70,.84)]
    AT = [(4,.38,.08),(52,.33,.14),(96,.72,.20),(114,1.10,.28),(100,1.50,.52),(115,1.86,.44),(103,2.12,.66),(112,2.28,.86)]
    LA = [(3,.50,.08),(32,.43,.14),(70,.70,.19),(93,1.02,.25),(80,1.44,.48),(92,1.80,.40),(82,2.04,.62),(90,2.16,.80)]
    FR = [(3,.60,.08),(20,.56,.14),(40,.80,.17),(57,1.08,.20),(67,1.40,.40),(51,1.82,.22),(64,2.22,.44),(45,2.64,.44)]
    CO = [(2,.50,.10),(10,.60,.18),(21,.84,.22),(33,1.05,.22),(47,1.26,.23),(57,1.50,.30),(52,1.78,.26)]          # franja: cortina que desce ate a sobrancelha e vai para a tempora
    CI = [(1,.56,.10),(6,.68,.17),(13,.88,.19),(23,1.04,.19),(37,1.17,.21)]
    FR = [(a, v if v < 2 else 2+(v-2)*k, h+(.10 if v > 2 and k < 1 else 0)) for a, v, h in FR]
    for s in (1, -1):
        x = 0 if s > 0 else 1
        c.fita([(s*3,.48,.06), (s*22,.50,.10), (s*46,.76,.12), (s*62,1.06,.12), (s*68,1.45,.14)], .22, n=24)          # forro da tempora: sem fresta de pele entre a franja e o lado
        c.fita([(s*170,.20,.05), (s*128,.60,.10), (s*131,1.1,.12), (s*127,1.6,.18), (s*133,2.1,.28)], .30, n=24)          # forro atras da orelha
        c.fita(J(TR, s, 3*x, 0, .05*x), .31); c.fita(J(AT, s, 3*x, .02*x, -.06*x), .30); c.fita(J(LA, s, -3*x, 0, .05*x), .28); c.fita(J(FR, s, 2*x, 0, -.10*x), .25, nome='franja')
        c.fita(J(TR, s, -10, .06, -.25), .13, n=42); c.fita(J(FR, s, 9, .06, -.26*k), .11, n=42, nome='franja')
        c.tinta = None; c.fita(J(CO, s, 2*x, 0, -.08*x), .19, n=34, nome='franja'); c.fita(J(CI, s, 3*x, .02, .04*x), .12, n=26, nome='franja'); c.tinta = (.62, .90)
    c.tinta = None; c.fita([(-2,.56,.12), (1,.72,.20), (5,.92,.22), (12,1.12,.22)], .055, n=20, nome='franja'); c.tinta = (.62, .90)          # fio solto, so de um lado
    def onda(a, w, h, dv, am, **k):          # costas: tres massas grandes que ondulam juntas e abrem embaixo
        f = (a-180)/36; e = am; g = lambda v, da, x: (a+da, v+(dv if v > .6 else 0), x+h)
        c.fita([(180+(a-180)*.5, .08, .08), g(.48, -.3*e, .14), g(.94, .8*e, .22), g(1.40, -1.*e, .40), g(1.86, 1.*e+4*f, .38), g(2.32, -.9*e+8*f, .56), g(2.76-.06*abs(f), .4*e+12*f, .66)], w, **k)
    for a, dv, am in ((180, .0, 15), (152, -.04, 14), (208, .05, 15)): onda(a, .40, 0, dv, am)
    for a, dv, am in ((167, .08, 17), (196, -.14, 17), (226, .06, 12)): onda(a, .19, .08, dv, am, n=42)
    c.tinta = None
    for s, a, h in ((1, 50, .24), (-1, 40, .25)): c.fita([(s*6, .36, .08), (s*(a*.45), .30, .20), (s*a, .52, h+.02), (s*(a+8), .86, h-.03)], .016, n=22, nome='topo', mola=False)       # fios soltos no alto
def selvagem(c):         # comprido e desfiado
    c.raspado(NATURAL, .02, .1); c.capa(.08, BAIXA); fila(c, 11, 118, 242, .45, 2.62, .19, (.05,.13,.26), 1, .14, 5, cor='M', n=20); fila(c, 11, 96, 264, .22, 2.12, .21, (.08,.22,.48), 2, .14, 7, cola=.2, n=20)
    fila(c, 13, 64, 296, .12, 1.52, .22, (.10,.27,.60), 3, .10, 8, sobe=.10)
    for s in (1, -1):
        for i, (a, v, x) in enumerate([(34,1.22,.16),(52,1.62,.30),(68,1.32,.56),(46,2.25,.14),(80,1.86,.46)]): c.mecha((4*s, .70-.13*i), (s*a, v), .19, (.05,.23,x), via=[(s*(18+12*i), .62-.08*i, 0), (s*(a*.8+12), .96, 0)], fios=2, sobe=.08 if x > .4 else 0)
    fila(c, 10, 60, 300, .05, .92, .20, (.12,.27,.52), 5, .08, 8, nome='topo', sobe=.06); c.espeto(170, .06, .42, .25, .10)
def _preso(c, alvo):     # cabelo todo puxado ate um ponto, sempre por tras; devolve o ponto
    c.raspado(NATURAL, .024, .05); c.capa(.07, [(0,.74),(30,.76),(46,.92),(60,1.12),(74,1.16),(96,1.16),(112,1.36),(180,1.52)])
    for i, a in enumerate(np.linspace(46, 312, 20)):
        d = alvo[0]-a; v0 = .22+.10*(i % 2); m = min(1.22, .72+.25*abs(d)/90); c.mecha((a, v0), alvo, .19, (.05,.14,.09), via=[(a+d*.16, m, 0), (a+d*.55, (m+alvo[1])/2, 0)], mola=False, fios=2, cola=.8)
    return P_(alvo[0], alvo[1], .09, .8)
def rabo_lateral(c):
    q = _preso(c, (128, 1.42)); f = _dir(118, 0); fora = np.array([0, 0, 1.])
    for i, (x, z, w) in enumerate([(.62,-1.02,.17),(.44,-1.22,.19),(.26,-1.30,.19),(.80,-.72,.15),(.10,-1.16,.17),(.52,-1.12,.16)]): l = np.cross(f, fora)*(.10*(i-2.5)); c.fio(spline([q-f*.06, q+f*(.22+.3*x)+fora*.10+l*.6, q+f*(.14+.62*x)+fora*z*.42+l*1.4, q+f*(.05+.55*x)+fora*z+l*1.2], 20), w, 'rabo', guia=f+l*2, fios=2, n=18, gros=.6)
    c.bola(q, f, .13, 1., 'M', risco=False)
    for a0, a, v, w in ((14,-58,1.62,.17),(12,-40,1.40,.18),(10,-18,1.22,.18),(16,24,1.20,.17),(18,46,1.46,.17)): c.mecha((a0, .42), (a, v), w, (.08,.20,.10), nome='franja', fios=2)
def tranca(c):
    q = _preso(c, (112, 1.62)); C = spline([q]+[P_(az, v, .20) for az, v in ((92,1.86),(66,2.10),(46,2.38),(38,2.66),(36,2.95))], 60); C = np.array([fora_da_roupa(p, .20) for p in C])
    for _ in range(12): C[1:-1] = (C[:-2]+2*C[1:-1]+C[2:])/4
    N_ = 11; C = reparte(C, 2*N_+1); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); m = c.corrente('tranca', C)
    for i in range(2*N_-1):           # gomos dos dois lados, meio passo desencontrados
        s = 1 if i % 2 else -1; p, g = C[i], T[i]; o = p-np.array([0, 0, p[2]]); o /= np.linalg.norm(o); o -= g*np.dot(o, g); o /= np.linalg.norm(o); l = np.cross(g, o); r = .165*(1-.012*i)
        c.fio(spline([p+l*s*r*.45-g*r*.75, p+l*s*r*.80+o*.05, p+l*s*r*.30+o*.09+g*r*.85, p-l*s*r*.30+o*.02+g*r*1.5], 12), r*.80, perfil=[(0, .3), (.3, 1), (.65, .95), (1, .15)], gros=.85, guia=o, n=8, corda=(m, i/(2*N_)))
    p, g = C[-1], T[-1]; o = p-np.array([0, 0, p[2]]); o /= np.linalg.norm(o); l = np.cross(g, o); c.fio(spline([p-g*.07, p, p+g*.07], 6), .10, cor='M', perfil=[(0, .8), (.5, 1), (1, .8)], redondo=True, guia=o, fios=0, n=5, corda=(m, 1.))
    for k in (-1, 0, 1): c.fio(spline([p, p+g*.16+l*.08*k, p+g*(.36-.04*abs(k))+l*.09*k], 10), .11, guia=o, n=9, corda=(m, 1.))
    for a0, a, v, w in ((14,-60,1.66,.17),(12,-42,1.42,.18),(10,-20,1.20,.17),(16,26,1.18,.16),(18,50,1.40,.16)): c.mecha((a0, .42), (a, v), w, (.08,.20,.10), nome='franja', fios=2)
def coque(c):            # preso no alto, lados raspados, duas mechas soltas na frente
    c.raspado([(0,285),(32,290),(46,335)]+CONT); c.capa(.05, [(0,.74),(44,.78),(60,.84),(110,.84),(180,.95)]); alvo = (180, .22)
    for a in np.linspace(0, 340, 18): c.mecha((a, I(_ab(a), [(0,.78),(44,.82),(60,.88),(110,.88),(180,1.)])), alvo, .17, (.02,.10,.10), mola=False, fios=2, n=12)
    q = P_(180, .22, .16); up = np.array([0, .45, .9]); up /= np.linalg.norm(up); R = _r(3); c.bola(q+up*.02, up, .20, .7, 'M', risco=False)
    for i in range(13): g = 2*math.pi*i/13; d = np.array([math.cos(g), math.sin(g)*.8, 0]); L_ = R.uniform(.34, .52); c.fio(spline([q, q+up*.18+d*.14, q+up*(.30+.12*R.uniform())+d*L_*.85, q+up*(.26+.34*R.uniform())+d*L_*1.4], 12), .15, 'topo', guia=up, n=10, gros=.6, mola=False)
    for i in range(5): g = 2*math.pi*i/5+.4; d = np.array([math.cos(g), math.sin(g), 0]); c.fio(spline([q+up*.10, q+up*.32+d*.10, q+up*(.70+.08*(i % 2))+d*.30], 12), .15, 'topo', guia=d+up*.3, n=10, gros=.6, mola=False)
    for s in (1, -1): c.mecha((s*16, .74), (s*46, 2.0), .085, (.04,.13,.08), via=[(s*36, .88, 0), (s*47, 1.4, 0)], nome='franja', n=20)
def antena(c):           # fofo, pontas viradas para fora e um fio em pe
    c.raspado(NATURAL, .02, .1); c.capa(.09, BAIXA[:-2]+[(110,1.36),(180,1.40)]); fila(c, 13, 74, 286, .45, 1.86, .18, (.06,.14,.24), 1, .07, 6, cola=.5, sobe=.05, cor='M'); fila(c, 13, 62, 298, .20, 1.56, .21, (.10,.25,.38), 2, .08, 7, sobe=.08); fila(c, 11, 66, 294, .10, 1.18, .22, (.12,.27,.34), 3, .07, 7, sobe=.05)
    for a0, a, v, w in ((6,-52,1.42,.19),(3,-33,1.25,.20),(0,-12,1.18,.18),(4,11,1.27,.18),(8,32,1.22,.19),(10,52,1.42,.19)): c.mecha((a0, .22), (a, v), w, (.10,.24,.12), nome='franja', fios=2)
    q = P_(0, .06, .10); c.fio(spline([q, q+[.10,.02,.30], q+[-.02,-.06,.52], q+[-.30,-.12,.50], q+[-.46,-.12,.34]], 24), .085, 'topo', n=18, gros=.7, guia=(0, -1, .2), perfil=FOLHA)
def espetado(c):         # estrela de pontas grandes
    c.raspado(NATURAL, .02, .1); c.capa(.08, CHEIA); R = _r(8); fila(c, 12, 70, 290, .60, 1.55, .19, (.05,.12,.20), 1, .07, 6, cola=.7)
    def ponta(g, f, L, w, cai=0., **k):      # g = angulo visto de frente (0 = esquerda dela, 90 = alto), f = para tras
        d = np.array([math.cos(math.radians(g)), f, math.sin(math.radians(g))]); d /= np.linalg.norm(d); r = _raio(_CC, d, bvh); c.fio(spline([_CC+d*(r*.72), _CC+d*(r+.25*(L-r)), _CC+d*(r+.68*(L-r))+[0, 0, cai*.35], _CC+d*L+[0, .08, cai]], 16), w, 'topo', perfil=[(0, .9), (.35, 1), (.62, .72), (.85, .32), (1, 0)], gros=.6, guia=(0, -1, .05) if abs(f) < .7 else (0, f, .4), n=12, fios=2, mola=False, **k)
    for g, L, cai in ((-14,1.55,.10),(14,1.78,.16),(42,1.62,-.06),(70,1.82,.05),(97,1.66,.02),(124,1.86,.02),(151,1.66,-.05),(176,1.82,.14),(198,1.50,.10)): ponta(g, .12, L, .36, cai)
    for g, L in ((0,1.60),(30,1.72),(58,1.70),(86,1.76),(114,1.70),(142,1.74),(170,1.62)): ponta(g, .75, L, .36)
    for g, L in ((20,1.55),(65,1.62),(115,1.62),(160,1.55)): ponta(g, 1.7, L, .34, -.05)
    for g, L in ((52,1.50),(80,1.62),(108,1.56),(134,1.46)): ponta(g, -.42, L, .27, .08)
    for a, v in ((-44,1.12),(-22,1.16),(-3,.98),(16,1.18),(38,1.08)): c.mecha((a*.6, .42), (a, v), .17, (.08,.24,.14), nome='franja', fios=2)
ESTILOS = {f.__name__: f for f in (raspadinho, degrade, moicano, espetado, cachinhos, dreads, lateral, para_tras, tigela, meio, repicado, franja_longa, black, ondulado, mullet, mullet_repartido, antena, liso_longo, liso_extra, ondulado_longo, selvagem, rabo_lateral, tranca, coque)}
# quanto o cabelo resiste ao balanco: comprido solto, medio, curto armado
RIGIDEZ_ESTILO = {**{q: 2.4 for q in ESTILOS}, **{q: 1.8 for q in ('dreads', 'ondulado', 'mullet', 'mullet_repartido', 'antena', 'franja_longa', 'rabo_lateral', 'tranca')}, **{q: 1.3 for q in ('liso_longo', 'liso_extra', 'ondulado_longo', 'selvagem', 'coque')}}
