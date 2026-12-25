# Cabelos com desenho proprio, pintados e lidos de pranchas de 4 vistas (conceitos/cabelo_<nome>.png). Mesmas unidades de estilos.py: (az, v, h).
_K = dict(kael=.62, bento=.22).get(PERS, 1)          # gola e capuz mais grossos: o que cai na frente do ombro para antes
_curto = lambda pts: [(a, v if v < 2 else 2+(v-2)*_K, h+(.10 if v > 2 and _K < 1 else 0)) for a, v, h in pts]
_lado = lambda pts, s, da=0, dv=0, dh=0: [(s*(a+da*min(1, i/2)), v+dv*(i/len(pts))**2, h+dh*min(1, i/2)) for i, (a, v, h) in enumerate(pts)]
RETO = [(0, .3), (.22, .8), (.5, 1), (1, 1)]          # ponta cortada reta
PUXADA = [(0, .12), (.12, .60), (.35, 1), (.7, .85), (1, .4)]; CHEIA_ = [(0, .4), (.12, .85), (.40, 1), (.66, .92), (.84, .62), (.94, .32), (1, 0)]          # raiz fina; e larga ate perto da ponta
def _forro(c, s, v1=1.45): c.fita([(s*3,.48,.06), (s*22,.50,.10), (s*46,.76,.12), (s*62,1.06,.12), (s*68,v1,.14)], .24, n=20)          # sem fresta de pele na tempora
def _livre(c, pts, w, **k):         # mecha por pontos soltos no espaco
    k.setdefault('perfil', FITA); k.setdefault('gros', .42); k.setdefault('n', 36); k.setdefault('fios', 0); return c.fio(reparte(macia(pts, 240), 140), w, curvo=True, NT=7 if w > .2 else 5, **k)
def _puxa(c, alvo, w=.25, borda=1.12):       # tudo penteado para tras ate o ponto alvo, em mechas largas que seguem o cranio
    for i, a in enumerate(np.linspace(52, 308, 15)):
        d = alvo[0]-a; v0 = (borda if _ab(a) < 120 else borda+.34)-.10*(i % 2); m = max(alvo[1]+.12, v0-.34)
        c.fita([(a, v0, .0), (a+d*.18, m, .13), (a+d*.55, (m+alvo[1])/2, .15), (alvo[0], alvo[1], .08)], w, n=22, mola=False, perfil=PUXADA, luz=.42 if i % 2 else None)
    for i, a in enumerate((-46, -28, -9, 9, 28, 46)): c.fita([(a, .75, .0), (a*.95, .42, .13), (180-a*.8, .06, .14), (alvo[0], alvo[1], .08)], w, n=22, mola=False, perfil=PUXADA, luz=.30 if i % 2 else None)

def wolf(c):             # camadas viradas para fora: asa na altura dos olhos, outra na boca, nuca comprida
    c.LADO = 224; c.aperta = (.62, .70, .90); c.capa(.07, [(0,.74),(30,.78),(46,.92),(60,1.12),(74,1.12),(110,1.08),(180,1.08)]); R = _r(4)
    c.tinta = (.42, .74)
    for i, a in enumerate((56, 82, 106, 132, 157, 180, 203, 228, 254, 278, 304)):          # nuca comprida; do lado termina acima do ombro
        s = 1 if a <= 180 else -1; e = R.uniform(-.10, .10); b = _ab(a)
        if b < 60: p = _curto([(a, .95, .06), (a, 1.45, .12), (a-3*s, 1.95, .12), (a, 2.24+e, .24), (a+9*s, 2.44+e, .50)])
        elif b < 125: p = [(a, .95, .06), (a, 1.35, .13), (a, 1.66, .18), (a+3*s, 1.88+e*.5, .36), (a+8*s, 1.98+e*.5, .66)]
        else: p = [(a, .95, .06), (a, 1.45, .14), (a, 1.95, .16), (180+(a-180)*.9, 2.26+e, .30), (180+(a-180)*.95+(3 if a == 180 else 0), 2.50+e, .54)]
        c.fita(p, .25, n=26, perfil=CHEIA_)
    c.tinta = (.72, 1.06)
    for i, a in enumerate((66, 90, 116, 143, 170, 196, 221, 247, 271, 294)):          # camada da boca
        s = 1 if a <= 180 else -1; c.fita([(180+(a-180)*.8, .30, .08), (a, .80, .18), (a-4*s, 1.25, .24), (a, 1.54+.12*(i % 2), .32), (a+10*s, 1.72+.14*(i % 2), .74)], .29, n=28, perfil=CHEIA_)
    for i, a in enumerate((128, 158, 190, 222)):          # camada alta das costas
        s = 1 if a <= 180 else -1; c.fita([(180+(a-180)*.5, .10, .08), (a, .50, .20), (a, .92, .32), (a+3*s, 1.24+.10*(i in (1, 2)), .40), (a+12*s, 1.44+.12*(i in (1, 2)), .74)], .36, n=30, perfil=CHEIA_)
    for s in (1, -1):
        x = 0 if s > 0 else 1
        c.fita(_lado([(5,.38,.08),(44,.44,.18),(80,.78,.30),(87,1.16,.40),(98,1.38,1.06)], s, 3*x, -.05*x), .36, n=34, perfil=CHEIA_); c.fita(_lado([(5,.30,.08),(60,.32,.20),(104,.64,.34),(112,.94,.44),(124,1.12,.90)], s, -4*x, .06*x), .32, n=32, perfil=CHEIA_)
        c.fita(_lado([(4,.52,.08),(34,.56,.18),(62,.86,.25),(70,1.26,.32),(80,1.58,.86)], s, 2*x, .04*x), .27, n=30, perfil=CHEIA_); c.fita(_lado([(30,.70,.10),(52,1.0,.17),(59,1.4,.24),(47,1.80,.16)], s, 2*x, -.05*x), .19, n=24, nome='franja')
        c.tinta = None; _forro(c, s)
        for (a, v, w) in ((43,1.36,.21),(29,1.27,.19),(16,1.33,.15),(6,1.24,.10)): a += x*2; c.fita([(s*3, .42, .10), (s*a*.55, .62, .22), (s*a*.95, .90, .24), (s*a, v-.06*x, .17)], w, n=24, nome='franja')
        c.tinta = (.72, 1.06)
    c.tinta = None
    for s, a in ((1, 62), (-1, 78)): c.fita([(s*5, .30, .08), (s*a*.4, .24, .30), (s*a, .50, .36), (s*(a+6), .86, .34)], .022, n=20, nome='topo', mola=False)
def rabo_alto(c):        # rabo de cavalo alto em S, franja de lado e duas mechas no rosto
    c.LADO = 224; c.aperta = (.78, .78, .90); c.raspado(NATURAL, .024, .05); c.capa(.05, [(0,.74),(30,.76),(46,.92),(60,1.10),(74,1.14),(96,1.12),(112,1.32),(180,1.50)]); c.tinta = (2., 3.); _puxa(c, (180, .34)); q = P_(180, .34, .10); f = np.array([0, .62, .78])
    c.tinta = (.55, .88); C = [q, q+[.08,.34,.40], q+[.42,.95,.30], q+[.86,1.30,-.45], q+[.58,.98,-1.35], q+[.62,1.02,-2.05], q+[1.10,1.42,-2.75], q+[.74,1.40,-3.40]]
    m = c.corrente('rabo', c.junto(reparte(macia(C, 200), 60))); B = [(0, .34), (.12, .72), (.40, 1), (.66, .92), (.84, .66), (.94, .36), (1, 0)]
    for x, y, w, g, cp in ((0,.26,.44,(0,1,.25),1.),(-.32,.08,.40,(-1,.35,.1),.96),(.32,.08,.40,(1,.35,.1),.93),(-.14,-.20,.38,(-.35,-1,0),.90),(.18,-.20,.38,(.4,-1,0),.98),(-.44,.14,.16,(-1,.6,0),.80),(.44,.18,.15,(1,.7,0),.74)):
        k = np.linspace(0, 1, len(C)); D = [p+np.array([x, y, 0])*min(1., .22+2.6*u)*(1-.55*max(0, u-.45)) for p, u in zip(C, k*cp)]; D = np.array(D); D = D[:len(D)] if cp > .85 else D[:-1]; _livre(c, D, w, perfil=B, guia=g, n=44, corda=(m, [0, cp]), luz=.30 if w > .3 else None)
    c.tinta = None; e = np.cross(f, [1, 0, 0]); c.fio(np.array([q-f*.02, q+f*.07, q+f*.16]), .25, cor='M', perfil=[(0, .9), (.5, 1), (1, .9)], redondo=True, guia=e, fios=0, n=5, mola=False)
    c.fita([(-22,.58,.04),(0,.74,.10),(26,.92,.12),(52,1.02,.10)], .22, n=20, nome='franja', gros=.25); c.fita([(-24,.52,.08),(-8,.60,.24),(20,.78,.30),(46,.96,.28),(70,1.02,.17)], .25, n=30, nome='franja'); c.fita([(-24,.60,.08),(-14,.76,.22),(8,.95,.26),(34,1.08,.26),(60,1.16,.17)], .20, n=30, nome='franja'); c.fita([(-25,.66,.08),(-20,.86,.19),(-4,1.05,.20),(14,1.15,.19)], .11, n=22, nome='franja')
    c.fita([(-24,.50,.08),(-40,.66,.20),(-54,.92,.22),(-62,1.16,.16)], .19, n=26, nome='franja'); c.tinta = (.62, .92)
    for s in (1, -1): c.fita(_curto([(s*44,.86,.08), (s*59,1.12,.17), (s*63,1.45,.24), (s*54,1.84,.17), (s*60,2.16+.05*s,.32)]), .14, n=32, nome='franja')
def hime(c):             # franja reta, paineis na altura do queixo e comprimento liso de corte reto
    c.LADO = 224; c.aperta = (.72, .70, .97); c.capa(.06, [(0,.76),(30,.80),(46,.92),(60,1.12),(74,1.12),(110,1.08),(180,1.08)])
    for a in np.linspace(98, 262, 9): c.fita([(a, .9, .05), (a, 1.3, .07), (a, 1.65, .08), (a, 1.98, .09)], .25, cor='M', n=12, perfil=RETO, gros=.2)
    c.tinta = (.76, 1.02)
    for i, a in enumerate(np.linspace(112, 248, 7)):          # alternadas em altura: sem malhas na mesma superficie
        x = .055*(i % 2); g = lambda k: 180+(a-180)*k; c.fita([(g(.55), .10, .05+x), (a, .50, .12+x), (a, 1.0, .17+x), (g(.99), 1.6, .20+x)]+([(a, 2.04, .24)] if i in (0, 6) else [(g(.94), 2.25, .22+x), (g(.88), 2.92, .24+x)]), .40, n=22, perfil=RETO, gros=.22)
    for s in (1, -1):
        c.fita([(s*20, .24, .07), (s*82, .52, .17), (s*93, 1.0, .25), (s*94, 1.5, .27), (s*93, 2.0, .30)], .38, n=20, perfil=RETO, gros=.26)
        c.fita(_curto([(s*12, .34, .06), (s*56, .62, .12), (s*70, 1.0, .13), (s*66, 1.6, .16), (s*58, 2.2, .26), (s*54, 2.70, .36)]), .27, n=24, perfil=RETO, gros=.28, nome='franja')
        c.tinta = (2., 3.); _forro(c, s, 1.9); c.fita([(s*8, .40, .08), (s*42, .60, .17), (s*58, .92, .22), (s*62, 1.40, .23), (s*60, 1.95, .24)], .27, n=20, perfil=RETO, gros=.30, nome='franja', luz=.36); c.tinta = (.76, 1.02)
    c.tinta = (2., 3.)
    for i, a in enumerate((-40, -20, 1, 21, 41)): c.fita([(a*.15, .26, .08), (a*.6, .52, .18), (a*.95, .84, .23), (a, 1.20-.02*(i % 2), .20)], .27, n=18, perfil=[(0, .3), (.3, .8), (.7, 1), (1, .97)], gros=.30, nome='franja', luz=.62)
def topete(c):           # mechas grandes jogadas para tras e para a esquerda, lados raspados, uma caindo na testa
    c.LADO = 224; c.aperta = (.12, .60, .78); c.raspado(COBERTA); c.capa(.06, [(0,.66),(50,.70),(70,.72),(110,.76),(180,.88)]); c.tinta = (2., 3.); B = [(0, .55), (.2, .92), (.45, 1), (.68, .74), (.86, .38), (1, 0)]
    for a, v, m1, m2, p, w, l in ((-104,.66,(-1.10,.45,1.10),(-.72,1.10,1.30),(.25,1.65,1.15),.27,.4),(-74,.66,(-1.12,-.15,1.30),(-.78,.72,1.72),(.35,1.50,1.75),.33,.36),(-46,.68,(-1.05,-.82,1.42),(-.52,-.05,1.98),(.42,.85,2.16),.40,.34),(-20,.66,(-.45,-1.22,1.60),(.16,-.35,2.00),(1.05,.72,2.02),.40,.36),
        (6,.66,(.26,-1.26,1.52),(.80,-.30,1.80),(1.52,.86,1.58),.38,.36),(30,.66,(.72,-.98,1.36),(1.06,-.06,1.64),(1.58,1.02,1.50),.31,.36),(56,.64,(.98,-.50,1.16),(1.14,.25,1.32),(1.42,1.12,1.12),.24,None)):
        _livre(c, [P_(a, v, .02), np.array(m1), np.array(m2), np.array(p)], w, perfil=B, nome='topo', mola=False, gros=.5, n=30, luz=l)
    for k, (a, w, x) in enumerate(((-122,.30,.12),(-148,.33,.17),(-172,.34,.22),(164,.32,.17),(140,.28,.12))):          # leque da nuca para o alto, virado para a esquerda
        c.fita([(a, .90, .02), (a+6, .64, x+.10), (a+22, .38, x+.20), (a+58 if a < 0 else a-20, .24, x+.40), (a+100 if a < 0 else a-44, .34, x+.74)], w, n=30, nome='topo', mola=False, perfil=[(0, .05), (.12, .55), (.38, 1), (.68, .78), (.86, .42), (1, 0)], gros=.42, luz=.42 if k % 2 else None)
    c.fita([(34,.64,.10),(16,.62,.42),(-12,.82,.48),(-34,1.06,.42),(-46,1.36,.26)], .33, n=34, nome='franja', gros=.42, luz=.40); c.fita([(30,.68,.10),(20,.78,.30),(2,.96,.32),(-16,1.12,.24)], .17, n=24, nome='franja'); c.fita([(-6,.58,.10),(-30,.66,.24),(-50,.84,.24),(-60,1.06,.16)], .24, n=24, nome='franja', gros=.4)
def assimetrico(c):      # um lado raspado, tudo jogado para o outro em mechas ate o queixo
    c.LADO = 224; c.aperta = (.60, .62, .92); c.raspado(COBERTA); c.capa(.05, [(0,.62),(50,.58),(110,.56),(180,.62)]); c.tinta = (.74, 1.04); B = [(0, .5), (.15, .9), (.45, 1), (.72, .94), (.88, .60), (1, 0)]
    for p, w in (([(118,.34,.05),(178,.40,.20),(-156,.70,.24),(-146,1.05,.20),(-138,1.38,.20),(-128,1.62,.28)],.29),([(82,.34,.05),(-168,.16,.26),(-126,.58,.34),(-122,1.02,.34),(-118,1.45,.36),(-104,1.80,.28)],.34),([(58,.42,.05),(20,.16,.30),(-84,.52,.40),(-98,1.0,.50),(-99,1.50,.52),(-84,1.96,.36)],.36),
        ([(48,.52,.05),(6,.40,.34),(-54,.62,.44),(-76,1.02,.54),(-81,1.55,.56),(-63,2.10,.38)],.36),([(42,.62,.05),(8,.60,.34),(-34,.80,.42),(-57,1.14,.48),(-62,1.60,.48),(-46,1.98,.32)],.33),([(38,.70,.05),(14,.76,.28),(-16,.94,.34),(-37,1.20,.34),(-46,1.50,.32),(-37,1.76,.22)],.26)): c.fita(p, w, n=38, perfil=B, gros=.42, luz=.42, nome='franja' if _ab(p[-1][0]) < 75 else 'mecha')
    for p, w in (([(96,.44,.05),(120,.42,.13),(158,.60,.17),(-172,.86,.12)],.22),([(50,.48,.05),(-20,.50,.38),(-68,.80,.50),(-88,1.3,.52),(-86,1.76,.60)],.13),([(-60,.9,.08),(-70,1.2,.16),(-72,1.6,.20),(-62,1.88,.22)],.16)): c.fita(p, w, n=26, perfil=B)
def samurai(c):          # meio preso: coque no alto, franja repartida e nuca virada para fora
    c.LADO = 224; c.aperta = (.70, .72, .92); c.capa(.06, [(0,.74),(30,.78),(46,.92),(60,1.10),(74,1.12),(110,1.08),(180,1.08)]); c.tinta = (.66, 1.0)
    for i, a in enumerate((72, 92, 113, 135, 158, 180, 202, 225, 247, 268, 288)): s = 1 if a <= 180 else -1; d = .12*(i % 2); c.fita([(a, .80, .06), (a, 1.25, .12), (a-3*s, 1.58, .16), (a, 1.80+d*(_ab(a) > 125), .32), (a+11*s*(a != 180), 1.93+d*(_ab(a) > 125), .74)], .33, n=28, perfil=CHEIA_)
    c.tinta = (2., 3.); _puxa(c, (180, .30), .26, 1.10); f = np.array([0, .58, .81]); q = P_(180, .30, .04); e1 = np.array([1., 0, 0]); e2 = np.cross(f, e1); o = q+f*.24
    ap, c.aperta = c.aperta, (1, 1, .82); e1, e2 = e1*.82, e2*.82; o = q+f*.18          # coque menor por inteiro, sem achatar
    c.bola(o-f*.07, f, .30, 1., risco=False)
    for i in range(6):          # voltas do coque
        g = 2*math.pi*i/6+.3; r = lambda x, k, h: o+(e1*math.cos(g+x)+e2*math.sin(g+x))*k+f*h; _livre(c, [r(0,.10,.27), r(.7,.33,.22), r(1.5,.45,.04), r(2.3,.41,-.15)], .20, guia=f+(e1*math.cos(g+1.1)+e2*math.sin(g+1.1)), nome='topo', mola=False, n=16, perfil=[(0, .4), (.4, 1), (.8, .8), (1, .4)], gros=.5)
    for g, L, h in ((.2,.72,.10),(1.0,.66,.34),(1.9,.78,.30),(2.9,.70,.05),(4.0,.52,-.10),(5.3,.60,-.12)): d = e1*math.cos(g)+e2*math.sin(g); _livre(c, [o+d*.16, o+d*.42+f*.10, o+d*(L+.02)+f*h*.6, o+d*(L+.14)+f*(h+.24)], .10, guia=f, nome='topo', mola=False, n=14, gros=.6)
    c.aperta = ap
    for s in (1, -1):
        x = 0 if s > 0 else 1; _forro(c, s, 1.3); c.fita(_lado([(2,.46,.10),(16,.56,.24),(36,.84,.30),(51,1.16,.30),(60,1.52,.34),(50,1.92,.20)], s, 2*x, -.06*x), .30, n=36, nome='franja', luz=.40); c.fita(_lado([(1,.54,.10),(9,.68,.20),(20,.90,.23),(33,1.08,.22),(45,1.24,.20)], s, 2*x, .03*x), .13, n=26, nome='franja')
    c.fita([(-1,.52,.12),(3,.70,.24),(8,.92,.25),(5,1.12,.20)], .05, n=18, nome='franja')
_NOVOS = (wolf, rabo_alto, hime, topete, assimetrico, samurai); ESTILOS.update({f.__name__: f for f in _NOVOS}); RIGIDEZ_ESTILO.update(wolf=1.9, rabo_alto=1.5, hime=1.4, topete=2.4, assimetrico=1.9, samurai=1.9)
