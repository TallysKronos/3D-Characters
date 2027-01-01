"""Bases dos efeitos de golpe. golpe = o que voa, corta, bate, explode, protege e cura; aviso = a marca no chao antes do golpe.
 golpe('nome', '#a #b #c #d', 'bola', pinta=f, enfeita=f, fase='cheio')    a = centro, b = borda, c = faisca, d = rastro
 python efeito.py            todas as formas lisas, nas tres fases: _prova/efeito_neutras.jpg
Cada forma e uma conta do tempo: fase = nasce, cheio, some ou um numero de 0 a 1. A malha tem sempre os mesmos pontos, entao o jogo pode passar de uma fase para a outra sem salto.
Medidas: 1 = 1 metro de raio; o jogo aumenta ou diminui. O que voa vai para -y, com a origem no meio. O que sai do chao tem a origem no chao. Sem sombra pintada: efeito e luz."""
from masmorra import *
FASES = dict(nasce=.20, cheio=.50, some=.84)
lim = lambda x, a=0., b=1.: float(min(b, max(a, x))); mix = lambda a, b, q: a+(b-a)*q
class Luzido(Bloco):
    LUZ, CORTE, solto = np.zeros(3), -1., True
    def lingua(s, f, N, w, atraso=0., m=9, perfil=(.03, .6, 1, .7, .02), nucleo=.5, esp=.22, area='borda', meio='centro', janela=True):
        """pincelada solta no ar, com miolo claro. f(x) = caminho de 0 a 1, N(x) = para onde a face olha. Corre, enche e some pela ponta de tras; atraso = sai depois das outras"""
        q = max(.04, s.t*1.12-atraso); a, b = (lim((q-.5)/.55)*.8, lim((q/.42)**.7, .12)) if janela else (0., 1.); g = lim(q/.30, .15)*(1-.72*lim((q-.5)/.5))
        x = np.linspace(a, b, m); P = np.array([f(k) for k in x], float); D = un(np.gradient(P, axis=0)); n = np.array([N(k) for k in x], float); n = un(n-D*(n*D).sum(1)[:, None]); B = np.cross(D, n); L = np.maximum(np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(perfil)), perfil)*w*g, .0015)[:, None]
        s.grade(np.stack([P+B*L*i+n*L*esp*j for i, j in ((-1, 0), (0, 1), (1, 0), (0, -1))], 1), area, u=[0, .5, 1, .5, 0], fecha=True, tampas=True)
        if meio: T = np.full(m, nucleo); T[[0, -1]] = .03, .03; T = T[:, None]; Q = [(-1, 0), (-.9, .80), (0, 1.14), (.9, .80), (1, 0), (.9, -.80), (0, -1.14), (-.9, -.80)]; s.grade(np.stack([P+B*L*T*i+n*L*esp*j for i, j in Q], 1), meio, u=[(i+1)/2 for i, _ in Q]+[0], fecha=True, tampas=True)          # mesmas fileiras da de fora: o miolo nunca afunda
    def faisca(s, p, r, d=(0, 0, 1), area='faisca'): r = max(r, .004); s.torno([(-r*1.7, r*.02), (0, r), (r*1.7, r*.02)], 4, p, d, area)
    def solta(s, L, r, longe=1.35, cai=0.):
        """faiscas que se afastam do meio, cada uma na sua hora"""
        for i, p in enumerate(np.asarray(L, float)): q = lim(s.t*1.1-.05*(i % 4)); s.faisca(p*mix(.35, longe, q**.6)-[0, 0, cai*q*q], r*(.6+.4*((i*.618) % 1))*np.sin(np.pi*lim(q*.86+.08)), p+[1e-3, 0, 1e-3])
    def espinho(s, p, d, h, r, torce=0.):
        """ponta de quatro lados: face clara e face escura se revezam"""
        d = un(np.asarray(d, float)); l = un(np.cross(d, [.13, 1, .2])); k = np.cross(d, l); p = np.asarray(p, float); A = np.array([[p+d*h*z+(l*np.cos(a)+k*np.sin(a))*r*e for a in np.radians([45, 135, 225, 315])+torce*z] for z, e in ((0, .72), (.30, 1), (1, .012))])
        for i in range(4): j = (i+1) % 4; n = (A[1, i]+A[1, j])/2-p-d*h*.3; s.pele(A[:, [i, j]], n, ('centro', 'borda')[i % 2])
    def favo(s, p, n, r, e=.05, g0=0.):
        """placa de seis lados: borda e miolo"""
        r = max(r, .012); s.torno([(-e*.5, r*.90), (0, r), (e*.5, r*.90)], 6, p, n, 'borda', g0=g0); s.torno([(-e*.85, r*.55), (0, r*.66), (e*.85, r*.55)], 6, p, n, 'centro', g0=g0)
    def nuvem(s, p, r, k, luz=(-.25, -.45, .45)): r = max(r, .012); s.massa(r, p, area='borda', n=8, m=6, k=k, torto=.13); s.massa(r*.72, np.asarray(p)+np.array(luz)*r, area='centro', n=8, m=6, k=k, torto=.13)
class Golpe(Luzido):
    AREAS = dict(centro=(20, 20, 480, 430, 'CENTRO', 'o miolo claro|em cima: onde começa'), borda=(520, 20, 480, 430, 'BORDA', 'a cor do elemento|em cima: onde começa'), rastro=(20, 470, 480, 420, 'RASTRO', 'o que fica para trás'), faisca=(520, 470, 480, 420, 'FAÍSCA', 'gota, brasa, lasca ou folha'))
polar = lambda g, r=1., z=0.: np.array([np.sin(np.radians(g))*r, -np.cos(np.radians(g))*r, z])              # 0 grau = frente (-y)
# forma: (segundos sugeridos, giro da foto, altura da foto)
DURA = dict(bola=(0, 50, 20), lanca=(0, 62, 18), lua=(0, 30, 42), trio=(0, 62, 20), corte=(.5, 18, 42), fita=(.6, 48, 40), espiral=(.7, 20, 14), arranque=(.35, 62, 16), estrela=(.55, 12, 6), xis=(.55, 12, 6), coroa=(.85, 20, 20), raio=(.45, 10, 6), racha=(1.6, 20, 48), explosao=(.8, 20, 12), coluna=(1., 20, 12), onda=(.7, 20, 34), brota=(.9, 20, 18), puxa=(.8, 20, 48), broquel=(.5, 24, 8), domo=(.8, 20, 18), cura=(1.2, 20, 14), flor=(1., 20, 30))
def golpe(nome, cores, forma='bola', pinta=None, enfeita=None, fase='cheio', k=1, classe=Golpe):
    s = classe(nome, 'golpe', cores); t = s.t = FASES.get(fase, fase); R = np.random.default_rng(k); U = R.uniform; c, f = lim(t/.5), lim((t-.5)/.5); Z = lambda x: (0, 0, 1); F = lambda x: (0, -1, 0); s.ESTICA = {}; s.extra = dict(segundos=DURA[forma][0], fase=str(fase)); s.gira, s.alto = DURA[forma][1:]; cheio = c**.6*(1-f*.75)
    roda_y = lambda g: un(np.array([np.cos(np.radians(g)), 0, np.sin(np.radians(g))]))
    # ---- o que voa
    if forma == 'bola':
        s.massa(max(.012, .30*c**.6*(1-f)), (0, 0, 0), area='centro', n=10, m=7, k=3, torto=.05)
        for i in range(9):
            g, l = i*40+U(-9, 9), (1.15, .70, .92)[i % 3]*U(.9, 1.1); an = lambda x, g=g: g+75*x; r = lambda x, i=i: (.27+.10*np.sin(np.pi*min(1, x*1.5))-.20*x+(.10*x*x if i % 3 == 1 else 0))*mix(.55, 1, c); s.lingua(lambda x, l=l, an=an, r=r: roda_y(an(x))*r(x)+[0, -.10+l*x*mix(.5, 1, c)+.35*f, 0], lambda x, an=an: roda_y(an(x)), (.15, .11, .13)[i % 3], .03*(i % 3), janela=f > 0, m=8, meio=None if i % 3 == 1 else 'centro', nucleo=.38, area='rastro' if i % 3 == 1 else 'borda', perfil=(.35, 1, .85, .45, .02))
        s.solta([(U(-.4, .4), U(.35, .9), U(-.4, .4)) for _ in range(5)], .045, 1.5)
    if forma == 'lanca':
        h = .95*mix(.35, 1, c)*(1-.6*f); s.espinho((0, .30, 0), (0, -1, 0), h, max(.02, .135*cheio))
        for i in range(4): e = roda_y(45+i*90); s.lingua(lambda x, e=e: e*(.10+.24*np.sin(np.pi*x*.75))+[0, -.22+.95*x+.3*f, 0], lambda x, e=e: np.cross(e, [0, 1, 0]), .11, atraso=.06*(i % 2), perfil=(.05, .9, .8, .4, .02))
        s.lingua(lambda x: (.05*np.sin(x*9), .30+1.0*x, .04*np.cos(x*9)), Z, .07, .1, area='rastro', meio=None, perfil=(1, .8, .5, .2, .02)); s.solta([(U(-.3, .3), U(.5, 1.1), U(-.3, .3)) for _ in range(4)], .035, 1.4)
    def meia(r, w, g0, g1, atraso=0., z=0., recua=0., **q):
        """meia-lua: a beira de fora e um circulo exato e a de dentro engorda"""
        pf = np.array(q.pop('perfil', (.02, .55, 1, .62, .02))); W = lambda x: np.interp(x, np.linspace(0, 1, len(pf)), pf)*w; s.lingua(lambda x: polar(mix(g0, g1, x), r-W(x))+[0, recua, z], Z, w, atraso, perfil=pf, m=15, **q)
    if forma == 'lua':
        r = .9*mix(.6, 1, c); meia(r, .17, -82, 82, janela=False, perfil=(.02, .7, 1, .7, .02)); [meia(r*(.82-.16*i), .05, -58+9*i+U(-9, 9), 58-9*i, .08*i, .03*(-1)**i, .30*(i+1)*mix(.5, 1.25, t), area='rastro', meio=None) for i in range(2)]; s.solta([(U(-.8, .8), U(.1, .5), U(-.12, .12)) for _ in range(5)], .04, 1.3)
    if forma == 'trio':
        for i, (x, y, z) in enumerate(((0, -.30, .10), (-.27, .12, -.10), (.28, .30, -.02))): a = lim(t*1.15-.08*i, .1); q = (lim(a/.45)**.6)*(1-.75*lim((a-.55)/.45)); s.espinho((x, y+.16, z), (x*.15, -1, 0), .48*q+.04, .085*q+.006, .5*i); s.lingua(lambda u, x=x, y=y, z=z: (x+.03*np.sin(u*8+x*9), y+.18+.62*u, z), Z, .055, .05+.08*i, area='rastro', meio=None, perfil=(1, .7, .4, .15, .02))
        s.solta([(U(-.4, .4), U(.2, .9), U(-.3, .3)) for _ in range(4)], .03, 1.3)
    # ---- rastro
    if forma == 'corte': meia(1, .17, -128, 112, perfil=(.02, .25, .62, 1, .35)); meia(1.0-.38, .035, -95, 88, .07, .05, area='rastro', meio=None); meia(1.0-.50, .022, -60, 100, .12, -.05, area='rastro', meio=None); meia(1.11, .020, -70, 96, .04, .03, area='rastro', meio=None); s.solta([polar(U(20, 120), U(.9, 1.1), U(-.05, .15)) for _ in range(6)], .04, 1.22)
    if forma == 'fita':
        for i, (w, d, ar) in enumerate(((.17, 0, 'borda'), (.05, .22, 'rastro'), (.035, -.20, 'rastro'))): s.lingua(lambda x, d=d, i=i: (d*(1-.3*x)+.34*np.sin(x*7.5+i*.4+t*3)*(.35+.65*x), -1.1+2.2*x, .10*np.sin(x*5+i+t*2)), lambda x, i=i: (.5*np.sin(x*5+i), 0, 1), w, .07*i, m=17, area=ar, meio=None if i else 'centro', perfil=(.1, .9, 1, .6, .02))
        s.solta([(U(-.4, .4), U(-.8, 1.), U(-.2, .3)) for _ in range(5)], .035, 1.1)
    if forma == 'espiral':
        for i, (w, r, ar) in enumerate(((.13, .78, 'borda'), (.13, .78, 'borda'), (.04, .92, 'rastro'), (.04, .64, 'rastro'))): g = i*180+(45 if i > 1 else 0); an = lambda x, g=g: g+x*400+t*70; s.lingua(lambda x, r=r, an=an: polar(an(x), r*(.72+.40*np.sin(np.pi*x*.8)), .05+1.85*x), lambda x, an=an: polar(an(x)), w, .06*i, m=25, area=ar, meio=None if i > 1 else 'centro', perfil=(.02, .7, 1, .8, .02))
        s.solta([polar(U(0, 360), U(.6, 1), U(.3, 1.7)) for _ in range(6)], .04, 1.12)
    if forma == 'arranque':
        for i in range(9): g = i*137.5; r = (.10, .34, .52)[i % 3]; l = U(1.1, 2.0); y = U(-.9, -.4); e = roda_y(g); s.lingua(lambda x, e=e, r=r, l=l, y=y: e*r*(1-.35*x)+[0, y+l*x+.3*f, 0], lambda x, e=e: e, (.085, .05, .035)[i % 3], .035*(i % 4), m=6, area='borda' if i % 3 == 0 else 'rastro', meio='centro' if i % 3 == 0 else None, perfil=(.02, 1, .7, .4, .02))
    # ---- impacto
    if forma == 'estrela':
        for i in range(13): g = i*360/13+U(-8, 8); l = (1.1, .62, .85)[i % 3]*U(.85, 1.1); e = roda_y(g); s.lingua(lambda x, e=e, l=l: e*mix(.10, l, x)+[0, .05*np.sin(i), 0], F, .125 if i % 3 != 1 else .08, .03*(i % 4), m=6, perfil=(.5, 1, .55, .22, .02))
        s.massa(max(.012, .24*c**.4*(1-f*1.0)), (0, -.06, 0), (1, .5, 1), 'centro', k=2, torto=.06); s.solta([roda_y(i*360/7+14)*U(.7, 1.05) for i in range(7)], .05, 1.25)
    if forma == 'xis':
        for i, g in enumerate((48, 131)): e = roda_y(g); n = roda_y(g+90); s.lingua(lambda x, e=e, n=n: e*mix(1.1, -1.1, x)+n*.16*np.sin(np.pi*x)*(1, -1)[i]+[0, -.05*i, 0], F, .13, .13*i, m=13, perfil=(.02, .5, 1, .75, .02)); s.lingua(lambda x, e=e, n=n: e*mix(.8, -.9, x)+n*(.16*np.sin(np.pi*x)+.22)*(1, -1)[i], F, .025, .13*i+.05, m=9, area='rastro', meio=None)
        s.solta([roda_y(g)*U(.3, .8) for g in (5, 88, 178, 265, 30, 210)], .05, 1.35)
    if forma == 'coroa':
        for i in range(12): g = i*30+U(-4, 4); h = (.95, .50, .72)[i % 3]*U(.9, 1.1)*mix(.30, 1, c); s.lingua(lambda x, g=g, h=h: polar(g+6*x, mix(.25, .50, c)+.18*f+(.34+.20*f)*x**1.5, h*(1.25*x-(.25+.55*f)*x*x)), lambda x, g=g: polar(g, 1, -.5), .19 if i % 3 != 1 else .16, .02*(i % 3), m=10, janela=f > 0, nucleo=.34, perfil=(1, .78, .42, .24, .22, .34, .05))
        for i in range(6): g = i*60+12; s.lingua(lambda x, g=g: polar(g+(x-.5)*50, mix(.45, .92, c)+.12*f, .03), Z, .05, .04, m=7, area='rastro', meio=None, janela=False)
        s.solta([polar(U(0, 360), U(.5, .8), U(.8, 1.3)) for _ in range(8)], .055, 1.12, .5)
    def quebra(L): L = np.array(L, float); d = np.linspace(0, 1, len(L)); return lambda x: np.array([np.interp(x, d, L[:, j]) for j in range(3)])
    if forma == 'raio':
        P = [(.10, 0, 2.6), (-.24, 0, 1.86), (.10, 0, 1.98), (-.20, 0, 1.12), (.16, 0, 1.26), (0, 0, .02)]; s.lingua(quebra(P), F, .105, m=26, nucleo=.45, perfil=(.25, .9, 1, .9, .15))
        for j, (a, b) in enumerate(((P[1], [(-.34, 0, 1.52), (-.26, 0, 1.56), (-.52, 0, 1.10)]), (P[4], [(.34, 0, .92), (.25, 0, .95), (.56, 0, .50)]), (P[2], [(.30, 0, 1.80), (.25, 0, 1.84), (.50, 0, 1.52)]))): s.lingua(quebra([a, *b]), F, .048, .08*(j+1), m=10, meio=None, area='rastro', perfil=(1, .8, .6, .4, .02))
        for i in range(7): g = -12+i*34; e = roda_y(g); s.lingua(lambda x, e=e: e*mix(.03, (.52, .34)[i % 2], x), F, .06, .22+.02*(i % 3), m=5, perfil=(.6, 1, .5, .2, .02))
        s.solta([(U(-.6, .6), U(-.3, .3), U(.15, .5)) for _ in range(5)], .04, 1.2)
    if forma == 'racha':
        for i in range(8):
            g = i*45+U(-10, 10); L = [(0, 0, .02)]; l = U(.75, 1.)
            for j in range(1, 6): L.append(polar(g+(-1)**j*U(6, 15)*(1.5-j*.2), l*j/5, .02))
            s.lingua(quebra(L), Z, .075, .02*(i % 3), m=16, esp=.25, perfil=(1, .8, .55, .35, .02)); b = L[3]; s.lingua(quebra([b, polar(g+26*(-1)**i, l*.74, .02), polar(g+22*(-1)**i, l*.9, .02)]), Z, .03, .10, m=7, esp=.25, area='rastro', meio=None, perfil=(1, .8, .5, .3, .02))
    # ---- explosao
    if forma == 'explosao':
        for i in range(10):
            g = i*137.5; z = -.55+1.35*((i+.5)/10); h = np.sqrt(max(.05, 1-z*z)); d = polar(g, h, z); a = lim(t*1.1-.03*(i % 4), .05); s.nuvem(d*mix(.14, .50, lim(a/.5)**.6)*(1+.55*f)+[0, 0, .25*f], (.34+.09*((i*.618) % 1))*lim(a/.4)**.7*(1-.80*f*(.75+.35*(i % 3)/2)), i+2)
        for i in range(9): g = i*40+U(-10, 10); z = U(-.15, .75); d = un(polar(g, 1, z)); s.lingua(lambda x, d=d, g=g: d*mix(.45, 1.30, x)+polar(g+90, .10*np.sin(3*x)), lambda x, g=g: polar(g+90, .3, 1), .10, .05+.03*(i % 3), m=6, perfil=(.7, 1, .6, .25, .02))
        s.solta([un(polar(U(0, 360), 1, U(-.1, .9)))*U(.8, 1.05) for _ in range(9)], .055, 1.3, .15)
    if forma == 'coluna':
        for i in range(9): g = i*40+U(-8, 8); h = (2.3, 1.5, 1.9)[i % 3]*U(.9, 1.08); an = lambda x, g=g: g+75*x+40*t; s.lingua(lambda x, h=h, an=an: polar(an(x), .50*(1-.45*x)+.10*np.sin(x*7+i)+.12*f, h*x), lambda x, an=an: polar(an(x)), (.17, .10, .13)[i % 3], .035*(i % 4), m=12, area=('borda', 'rastro', 'borda')[i % 3], meio=(None if i % 3 == 1 else 'centro'), perfil=(.55, 1, .75, .45, .02))
        s.solta([polar(U(0, 360), U(.35, .7), U(.5, 2.2)) for _ in range(9)], .05, 1.1)
    if forma == 'onda':
        r = mix(.30, .82, c**.7)+.14*f
        for i in range(9): g = i*40+U(-6, 6); l = U(34, 52); h = U(.16, .30); s.lingua(lambda x, g=g, l=l, h=h: polar(g+(x-.5)*l, r+.05*np.sin(x*3.1), .06+h*np.sin(np.pi*x)*.5), lambda x, g=g, l=l: polar(g+(x-.5)*l, 1, .55), h*.62, .03*(i % 3), m=9, janela=False)
        for i in range(6): g = i*60+20; s.lingua(lambda x, g=g: polar(g+(x-.5)*38, r*.62, .03), Z, .035, .08, m=7, area='rastro', meio=None, janela=False)
        s.solta([polar(i*45+U(-9, 9), .85, U(.15, .35)) for i in range(8)], .05, 1.15)
    if forma == 'brota':
        for i in range(12):
            g = i*137.5; r = .12+.62*np.sqrt(i/11); a = lim(t*1.2-.22*r, .04); q = lim(a/.42)**.55*(1-.62*lim((a-.55)/.5)); h = (1.45-.95*r)*(.8+.35*((i*.618) % 1)); s.espinho(polar(g, r, -.05), polar(g, .18+.55*r, 1), h*q+.02, (.17-.07*r)*lim(q*1.15, .1), .4*(i % 3-1))
        for i in range(7): g = i*51+U(-9, 9); r = mix(.5, .95, t); s.faisca(polar(g, r, .05+.55*np.sin(np.pi*lim(t*1.05))*(.5+.5*(i % 2))), .06*(1-.5*f), polar(g+40, 1, .6), 'rastro')
    if forma == 'puxa':
        for i in range(10): g = i*36+U(-6, 6); an = lambda x, g=g: g+190*x+50*t; r0 = (1., .74)[i % 2]*U(.94, 1.04); s.lingua(lambda x, an=an, r0=r0: polar(an(x), mix(r0, .17, x**.8), .06+.20*x+.02*(i % 3)), Z, (.11, .055)[i % 2], .03*(i % 4), m=13, area=('borda', 'rastro')[i % 2], meio=(None if i % 2 else 'centro'), perfil=(.02, .7, 1, .6, .1))
        s.massa(.06+.15*c-.16*f, (0, 0, .30), area='rastro', k=4, torto=.06); s.solta([polar(U(0, 360), U(.7, 1), U(.1, .4)) for _ in range(6)], .04, mix(1.1, .3, t))
    # ---- protecao
    if forma in ('broquel', 'domo'):
        if forma == 'broquel': L = [((0, 0, 0), 0)]+[(roda_y(30+i*60)*.52, 1) for i in range(6)]+[(roda_y(i*60)*.90, 2) for i in range(6)]; P = [(np.array([p[0], .32*(p[0]**2+p[2]**2), p[2]]), n) for p, n in map(lambda q: (np.asarray(q[0], float), q[1]), L)]; C0 = np.array([0, 1.6, 0]); r0 = .285
        else: C0 = np.zeros(3); P = [(1.15*np.array([*(polar(g, np.cos(np.radians(e)))[:2]), np.sin(np.radians(e))]), n) for n, e, m, g0 in ((2, 14, 11, 0), (1, 42, 9, 18), (1, 68, 4, 10)) for g in g0+np.arange(m)*360/m]+[(np.array([0, 0, 1.17]), 0)]; r0 = .295
        for i, (p, n) in enumerate(P): a = lim(t*1.2-.07*n-.015*(i % 3), .05); q = lim(a/.40)**.6*(1-.72*lim((a-.58)/.5)); d = un(p-C0); s.favo(p+d*(.22*f*(.6+.5*(i % 3))-.10*(1-c)), d, r0*q*(1 if n < 2 or forma == 'domo' else .62), .05, 30 if forma == 'broquel' else 0)
        s.solta([P[i % len(P)][0]*1.05+[U(-.1, .1), 0, U(0, .1)] for i in range(1, 8)], .04, 1.18)
    # ---- cura
    if forma == 'cura':
        for i in range(3): g = i*120; an = lambda x, g=g: g+250*x+60*t; s.lingua(lambda x, an=an: polar(an(x), .62-.16*x, .10+1.55*x), lambda x, an=an: polar(an(x)), .075, .07*i, m=17, perfil=(.02, .7, 1, .6, .02))
        for i in range(5): g = i*72; s.lingua(lambda x, g=g: polar(g+(x-.5)*60+30*t, mix(.45, .80, c)+.08*f, .03), Z, .05, .02*(i % 2), m=9, area='rastro', meio=None, janela=False)
        for i in range(9): g = i*137.5; z = .10+(i*.53) % 1.25+.55*t; r = .09*np.sin(np.pi*lim(t*.86+.08))*(.7+.5*((i*.618) % 1)); s.faisca(polar(g, .30+.28*((i*.4) % 1), z), r)
    if forma == 'flor':
        for v, (n, l, w, e0, e1, e2) in enumerate(((6, .62, .17, 86, 62, 40), (8, 1.0, .20, 80, 30, 4))):
            e = mix(e0, e1, c) if t <= .5 else mix(e1, e2, f)
            for i in range(n): g = (i+.5*v)*360/n+U(-5, 5); E = np.radians(e+U(-6, 6)); cur = lambda x, E=E: E+.55*x-.95*x*x; pt = lambda x, g=g, E=E: polar(g, .05+.35*f*(.3+.5*(i % 3)/2)*v+l*x*np.cos(cur(x))*mix(.45, 1, c), .05+l*x*np.sin(cur(x))*mix(.45, 1, c)+.10*f*(i % 2)); s.lingua(pt, lambda x, g=g, E=E: polar(g, -np.sin(E), np.cos(E)), w, .03*(i % 3), m=8, janela=False, nucleo=.42, esp=.14, perfil=(.25, .8, 1, .75, .04))
        s.solta([polar(U(0, 360), U(.2, .7), U(.4, 1.)) for _ in range(8)], .05, 1.25)
    return s.fim(pinta, enfeita, borda='b', rastro='d', faisca='c')
# ---- aviso no chao: a beira fica EXATA onde o golpe acerta e nada passa dela. O enchimento e o relogio: encheu, o golpe sai
class Aviso(Luzido):
    AREAS = dict(selo=(20, 20, 480, 430, 'SELO', 'o fundo, visto de cima|embaixo: a frente'), carga=(520, 20, 480, 430, 'CARGA', 'enche até a borda|vermelho = perigo'), borda=(20, 470, 480, 420, 'BORDA', 'linha clara do limite'), risco=(520, 470, 480, 420, 'RISCO', 'pinceladas que mostram o rumo'))
CARGA = dict(nasce=.15, cheio=.60, some=1.)               # no aviso as fases sao: comeca, enche, bate
def aviso(nome, cores, forma='circulo', pinta=None, enfeita=None, fase='cheio'):
    s = Aviso(nome, 'aviso', cores); q = max(.02, CARGA.get(fase, fase)); s.t = .5; s.gira, s.alto = 20, 50; s.ESTICA = {}; s.extra = dict(carga=q); Z = lambda x: (0, 0, 1); B = .045
    def chapa(A, area):
        p = s.pele(A, (0, 0, 1), area); V = p['V'][p['T']]; m = max(1., np.abs(V[..., :2]).max()); p['U'] = np.stack([.5+V[..., 0]/m/2, .5-V[..., 1]/m/2], -1)
    setor = lambda r0, r1, g0, g1, z, n=49: np.array([[polar(g, r, z) for g in np.linspace(g0, g1, n)] for r in (r0, r1)]); reto = lambda x0, x1, y0, y1, z: np.array([[(x0, y0, z), (x1, y0, z)], [(x0, y1, z), (x1, y1, z)]])
    seta = lambda p, d, w: [s.lingua(lambda x, k=k: np.asarray(p, float)+np.array([k*w*x, 0, 0])@R2(d)-np.array([0, -w*.8*x, 0])@R2(d)+[0, 0, .030], Z, w*.20, m=4, janela=False, esp=.04, area='risco', meio=None, perfil=(1, .9, .6, .05)) for k in (-1, 1)]; R2 = lambda g: roda((0, 0, 1), g).T
    if forma in ('circulo', 'anel', 'abrigo'):
        r0 = .48 if forma == 'anel' else .001; chapa(setor(r0, 1, 0, 360, .006), 'selo'); chapa(setor(r0, mix(r0, 1, q), 0, 360, .014), 'carga')
        if forma == 'abrigo': [chapa(setor(1-B*1.7, 1, g+4, g+41, .024, 7), 'borda') for g in range(0, 360, 45)]; [seta(polar(g, .44, 0), g+180, .20) for g in range(0, 360, 90)]; [s.lingua(lambda x, g=g: polar(g+2+41*x, .93-.10*np.sin(np.pi*x), .03+.42*np.sin(np.pi*x)**.8), lambda x, g=g: polar(g+2+41*x, 1, .2), .050, m=11, janela=False, esp=.3, area='borda', meio=None, perfil=(.7, 1, 1, 1, .7)) for g in range(0, 360, 45)]
        else: chapa(setor(1-B, 1, 0, 360, .024), 'borda')
        if forma == 'anel': chapa(setor(r0, r0+B, 0, 360, .024), 'borda'); [s.lingua(lambda x, g=g: polar(g+x*46, .74+.10*(x-.5), .03), Z, .04, m=9, janela=False, esp=.04, area='risco', meio=None) for g in range(0, 360, 60)]
        if forma == 'circulo': [s.lingua(lambda x, g=g, r=r: polar(g+x*l, r+.06*x, .03), Z, w, m=11, janela=False, esp=.04, area='risco', meio=None) for r, l, w, n in ((.72, 84, .045, 3), (.40, 100, .035, 3)) for g in np.arange(n)*360/n+r*90]
    if forma == 'cone':
        a = 42; chapa(setor(.02, 1, -a, a, .006, 15), 'selo'); chapa(setor(.02, mix(.02, 1, q), -a, a, .014, 15), 'carga'); chapa(setor(1-B, 1, -a, a, .024, 15), 'borda'); w = np.degrees(B)
        for k in (-1, 1): e = polar(a*k, 1); n = np.array([-e[1], e[0], 0])*-k; chapa(np.array([[e*.0+[0, 0, .024], e*1+[0, 0, .024]], [e*.055+n*B+[0, 0, .024], e*.995+n*B+[0, 0, .024]]]), 'borda')
        [seta(polar(0, r, 0), 0, w) for r, w in ((.42, .13), (.66, .19), (.90, .24))]
    def faixa(g, l, w, cheia):
        R = roda((0, 0, 1), g).T; V = lambda A: A@R; y1 = -l; chapa(V(reto(-w, w, 0, y1, .006)), 'selo'); chapa(V(reto(-w, w, 0, y1*q, .014)), 'carga'); [chapa(V(reto(x, x+B*-np.sign(x), 0, y1, .024)), 'borda') for x in (-w, w)]; chapa(V(reto(-w, w, y1, y1+B, .024)), 'borda'); cheia and chapa(V(reto(-w, w, 0, -B, .024)), 'borda')
    if forma == 'linha': faixa(0, 3, .5, True); [seta((0, -y, 0), 0, .24) for y in (.75, 1.5, 2.25, 2.85)]
    if forma == 'cruz':
        w = .24; chapa(reto(-w, w, -w, w, .006), 'selo'); chapa(reto(-w, w, -w, w, .014), 'carga')
        for g in range(0, 360, 90):
            R = roda((0, 0, 1), g).T; V = lambda A: A@R; chapa(V(reto(-w, w, -w, -1, .006)), 'selo'); chapa(V(reto(-w, w, -w, mix(-w, -1, q), .014)), 'carga'); [chapa(V(reto(x, x+B*-np.sign(x), -w, -1, .024)), 'borda') for x in (-w, w)]; chapa(V(reto(-w, w, -1, -1+B, .024)), 'borda'); seta(polar(g, .88, 0), g, .13)
    return s.fim(pinta, enfeita, selo='d', carga='c', borda='a', risco='b')
BASES = dict(golpe=(golpe, ' '.join(DURA)), aviso=(aviso, 'circulo anel cone linha cruz abrigo'))
LISA = '#fffaf0 #b9b0c9 #e58a5a #8d83a6'
def tres(a, L=240, H=250, fundo=(232, 236, 242)):
    """as tres fases na mesma escala, lado a lado"""
    b, x = a; f = BASES[b][0]; O = [f(x, LISA, x, fase=q) for q in FASES]; R = roda((1, 0, 0), O[0].alto)@roda((0, 0, 1), -O[0].gira); M = [o.monta() for o in O]; V = [m['V']@R.T for m in M]; W = np.vstack(V); c = (W.max(0)+W.min(0))/2; d = np.ptp(W, axis=0); e = min((H-34)/d[2], (L-14)/d[0]); im = Image.new('RGB', (L*3, H), fundo); D = ImageDraw.Draw(im)
    for i, (m, v, q) in enumerate(zip(M, V, ('nasce', 'cheio', 'some') if b == 'golpe' else ('começa', 'enche', 'bate'))): im.paste(Image.fromarray(raster.render(dict(m, N=m['N']@R.T), [m['tex']], 0, 0, c[2]-11/e, e, L, H, contorno=1.3/e, fundo=fundo, V=v-[c[0], c[1], 0])), (i*L, 0)); D.text((i*L+L/2, H-6), (f'{x}  ' if i == 1 else '')+('' if i == 1 else q), font=fonte(17 if i == 1 else 12), fill='#3b2140', anchor='mb')
    D.line((L*3-1, 10, L*3-1, H-10), fill='#c9c2d6', width=2); return x, im, [len(m['T']) for m in M], [len(m['V']) for m in M]
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    fi = sys.argv[1:]; A = [(b, x) for b, (_, fs) in BASES.items() for x in fs.split() if not fi or x in fi]
    with ProcessPoolExecutor(8) as ex: R = list(ex.map(tres, A))
    w, h = R[0][1].size; co = min(3, len(R)); im = Image.new('RGB', (w*co, h*-(-len(R)//co)), '#e8ecf2'); [im.paste(r[1], (i % co*w, i//co*h)) for i, r in enumerate(R)]; im.save(f'{AQ}/_prova/efeito_neutras.jpg' if not fi else f'{AQ}/_prova/efeito_parte.jpg', quality=91)
    for x, _, T, V in R: print(x, T, '' if len(set(T)) == len(set(V)) == 1 else 'MALHA MUDA '+str(V))
    print(len(R), 'formas x 3 fases')
