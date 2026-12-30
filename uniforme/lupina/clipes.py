"""Os 28 clipes da forma Mid. Cada um devolve (poses a 60 por segundo, extras). Quadros do tutorial a 30/s. Poses em medidas do corpo (ver corpo_mid.py)."""
from corpo_mid import *
SERIO = dict(browDownLeft=.85, browDownRight=.85, mouthSmileLeft=.75, mouthSmileRight=.75, jawOpen=.38); FERA = dict(browDownLeft=1., browDownRight=1., jawOpen=.55, mouthSmileLeft=.6, mouthSmileRight=.6, mouthUpperUpLeft=.35, mouthUpperUpRight=.35, noseSneerLeft=.6, noseSneerRight=.6); UIVO = dict(jawOpen=.95, eyeBlinkLeft=.9, eyeBlinkRight=.9, mouthFunnel=.35, browInnerUp=.4)
CALMO = dict(jawOpen=.0); DOR = dict(eyeBlinkLeft=.85, eyeBlinkRight=.85, browDownLeft=1., browDownRight=1., jawOpen=.35, mouthStretchLeft=.5, mouthStretchRight=.5); PISCA = P(SERIO, eyeBlinkLeft=1., eyeBlinkRight=1.); FORCA = dict(browDownLeft=1., browDownRight=1., jawOpen=.18, mouthStretchLeft=.4, mouthStretchRight=.4); SOPRO = dict(eyeBlinkLeft=1., eyeBlinkRight=1., jawOpen=.45, browInnerUp=.5)
# ---------------------------------------------------------------- poses de base
EMPE = P(SOLTO, me=(-.30, -.90, -.10), md=(.30, -.90, -.10), chama=1.)
G = P(SOLTO, hip=(0, -.115, .02), rh=(14, -8, 0), sp=(12, 4, 0), hd=(2, 0, 0), me=(-.48, -.70, -.34), md=(.48, -.72, -.22), de=(-.15, -.9, -.55), dd=(.15, -.9, -.5), ne=(.9, 0, .3), nd=(-.9, 0, .3), pe=(-.075, 0, -.10), pd=(.075, 0, .12), fe=(4, 14), fd=(12, -16), je=(-.45, 0, -1), jd=(.45, 0, -1), ge=.34, gd=.34, ab=.75, rb=(6, 0, 0), orl=(0, 0))
Q4 = P(SOLTO, hip=(0, -.42, .16), rh=(76, 0, 0), sp=(28, 0, 0), hd=(14, 0, 0), we=1., wd=1., me=(-.09, .142, -.30), md=(.09, .142, -.20), de=(-.12, .10, -1), dd=(.12, .10, -1), ne=(0, -1, .12), nd=(0, -1, .12), ce=(-.5, .2, 1), cd=(.5, .2, 1), pe=(-.09, 0, .26), pd=(.09, 0, .38), fe=(38, 12), fd=(44, -12), je=(-.55, 0, -1), jd=(.55, 0, -1), ge=.22, gd=.22, ab=1., rb=(24, 0, 0), orl=(10, 0))
AR = P(SOLTO, hip=(0, .02, 0), rh=(26, 0, 0), sp=(10, 0, 0), hd=(6, 0, 0), me=(-.72, -.10, -.55), md=(.72, .02, -.50), de=(-.5, .1, -1), dd=(.5, .2, -1), ne=(.1, -1, -.3), nd=(-.1, -1, -.3), pe=(-.04, .30, .02), pd=(.04, .20, .26), fe=(38, 8), fd=(52, -8), je=(-.4, 0, -1), jd=(.4, 0, -1), ge=.25, gd=.25, ab=1., rb=(30, 0, 0), orl=(22, 0))
PAR = .34; Z_ = -PAR
PEND = P(SOLTO, hip=(0, -.07, .0), rh=(6, 0, 0), sp=(2, 0, 0), hd=(-14, 0, 0), we=1., wd=1., me=(-.06, 1.44, Z_+.045), md=(.06, 1.44, Z_+.045), de=(-.06, 1, -.12), dd=(.06, 1, -.12), ne=(0, -.15, -1), nd=(0, -.15, -1), ce=(-1, -.6, .5), cd=(1, -.6, .5), pe=(-.07, .30, -.16), pd=(.07, .20, -.16), fe=(-34, 16), fd=(-34, -16), je=(-.9, 0, -.8), jd=(.9, 0, -.8), ge=.36, gd=.36, ab=1., rb=(-6, 0, 0), orl=(4, 0))
CAIDO = P(SOLTO, hip=(0, -.60, .10), rh=(66, 0, 0), sp=(52, 0, 0), hd=(118, 0, 0), we=0, wd=0, me=(-.22, .80, -.16), md=(.22, .80, -.16), de=(.45, 1, .15), dd=(-.45, 1, .15), ne=(.2, .1, 1), nd=(-.2, .1, 1), ce=(-1, 0, -.3), cd=(1, 0, -.3), pe=(-.03, .02, .30), pd=(.03, .02, .36), fe=(80, 6), fd=(82, -6), je=(-.4, 0, -1), jd=(.4, 0, -1), ge=.35, gd=.35, ab=.4, rb=(-10, 0, 10), orl=(48, 10))
liso = lambda u: u*u*(3-2*u)
def corta(q, s): q = dict(q); q['face'] = s; return q
def caminho(o, cam):
    """poses feitas no mundo -> relativas a raiz, que anda (frente, cima)"""
    x = np.arange(len(o))*30/FPS; c = curva([a[0] for a in cam], [a[1:3] for a in cam], x)
    for q, (f, u) in zip(o, c):
        q['hip'] = (q['hip'][0], q['hip'][1]-u, q['hip'][2]+f)
        for k in 'ed': q['p'+k] = (q['p'+k][0], q['p'+k][1]-u, q['p'+k][2]+f); w = q['w'+k]; m = q['m'+k]; q['m'+k] = (m[0], m[1]-u*w, m[2]+f*w)
    return c
def vai(o, cam, K_, nome='avanco', **ex):
    c = caminho(o, cam)*K_.e; r = lambda v: [round(float(a), 4) for a in v]
    if nome == 'raiz': ex.update(raiz=[r(a) for a in c], fim=r(c[-1]))
    else:
        ex.update(avanco=r(c[:, 0]), distancia=round(float(c[-1, 0]), 3))
        if abs(c[:, 1]).max() > 1e-4: ex.update(altura=r(c[:, 1]))
    return o, ex
def giro(o, ang, p0, p1, K_):
    """vira a raiz: cada pe fica preso no mundo e troca de lugar num passo so. p0, p1 = (de, ate) em quadros, do pe direito e do esquerdo"""
    F = len(o)-1; x = np.arange(F+1)*30/FPS; T_ = x[-1]; g = [ang*liso(min(1, max(0, (t-1)/(T_-2)))) for t in x]
    for q, t, a in zip(o, x, g):
        for k, l, (i, f) in (('e', 'Left', p0), ('d', 'Right', p1)):
            u = min(1, max(0, (t-i)/(f-i))); b = K_.T[l+'Toes']*[1, 0, 1]/K_.e+v3(*q['p'+k])*[1, 0, 1]; r = ang*liso(u)-a; b2 = eu(0, r)@b; y = .11*math.sin(math.pi*u); q['p'+k] = tuple(b2-K_.T[l+'Toes']*[1, 0, 1]/K_.e+v3(0, y, 0)); q['f'+k] = (q['f'+k][0]+30*math.sin(math.pi*u), q['f'+k][1]+r)
    return o, dict(giro=[round(a, 2) for a in g], total=ang)
# ---------------------------------------------------------------- passadas
def pata(ph, duty, L, alt, pit=(6, 40, 62, 0), topo=.45):
    """ph 0 = toca o chao. Devolve (z, altura, giro da sola). Apoio em linha reta, na velocidade do chao; volta suave"""
    ph %= 1
    if ph < duty: u = ph/duty; return -L/2+L*u, 0., pit[0]+(pit[1]-pit[0])*max(0, (u-.45)/.55)**1.5
    u = (ph-duty)/(1-duty); m = L/duty*(1-duty); z = L/2*(2*u**3-3*u*u+1)+m*(u**3-2*u*u+u)-L/2*(3*u*u-2*u**3)+m*(u**3-u*u); y = alt*math.sin(math.pi*u**(math.log(.5)/math.log(topo)))**1.15; p = curva([0, .35, .8, 1], [[pit[1]], [pit[2]], [pit[3]], [pit[0]]], np.array([u]))[0, 0]; return z, y, p
def andar(ph, v=1.05, T=1.):
    duty = .60; L = v*T*duty; s, c = math.sin(2*np.pi*ph), math.cos(2*np.pi*ph); c2 = math.cos(4*np.pi*ph-.7); q = dict(G); ze, ye, fe = pata(ph, duty, L, .12, (2, 34, 48, -8)); zd, yd, fd = pata(ph+.5, duty, L, .12, (2, 34, 48, -8))
    q.update(pe=(-.02, ye, ze), pd=(.02, yd, zd), fe=(fe, 8), fd=(fd, -8), hip=(-.022*math.sin(2*np.pi*(ph-.05)), -.115-.022*c2, .02), rh=(16+2*c2, -9*c, 3*s), sp=(14-2*c2, 17*c, -3*s), hd=(4+1.5*c2, 0, 0), me=(-.46, -.74+.05*abs(c), -.10+.46*c), md=(.46, -.74+.05*abs(c), -.10-.46*c), rb=(4+3*c2, 13*c, 0), face=SERIO); return q
VG, TG = 5.4, 20/30
def galope(ph):
    """0 = traseiras tocam; .30 saem e o corpo voa esticado; .42 dianteiras tocam; .72 saem e o corpo recolhe no ar"""
    D = .20; L = VG*TG*D; tau = 2*np.pi; q = dict(Q4); per = lambda a: curva([0, .15, .32, .47, .62, .78, 1.], a+[a[0]], np.array([ph % 1.]), True)[0]
    ze, ye, fe = pata(ph, D, L, .20, (30, 56, 74, 20), .5); zd, yd, fd = pata(ph-.09, D, L, .20, (30, 56, 74, 20), .5); ha, hy, hp = pata(ph-.44, D, L*.86, .17, (0, 0, 0, 0), .55); hb, hby, _ = pata(ph-.54, D, L*.86, .17, (0, 0, 0, 0), .55)
    y, z, a, b, h = zip(*[(-.40, .10, 70, 44, 8), (-.36, .08, 66, 26, 4), (-.31, .04, 74, -2, 10), (-.36, .02, 86, 4, 14), (-.38, .02, 92, 24, 14), (-.32, .08, 82, 46, 10)]); f = lambda t: float(per([[c] for c in t])[0]); q.update(hip=(0, f(y), f(z)), rh=(f(a), 0, 2*math.sin(tau*ph)), sp=(f(b), 0, 0), hd=(f(h), 0, 0))
    q.update(pe=(-.03, ye, ze+.02), pd=(.03, yd, zd+.02), fe=(fe, 6), fd=(fd, -6)); sw = lambda y_: min(1, y_/.12)
    for k, s, zz, yy, p in (('e', -1, ha, hy, ph-.44), ('d', 1, hb, hby, ph-.54)): u = sw(yy); p %= 1; tr = 1 if D < p < .62 else 0; r = u*(1.5 if tr else .1); q['m'+k] = (s*.03, .135+yy, zz-.24); q['d'+k] = (s*.1, .10-r, -1+min(r, .9)+(.35*u if tr else 0)); q['n'+k] = (0, -1+min(.9, r*.6), .12+r*.8)
    q.update(ge=.18+.3*sw(hy), gd=.18+.3*sw(hby), rb=(30+12*math.cos(tau*(ph-.2)), 0, 0), orl=(34, 0), face=P(FERA, jawOpen=.35+.15*math.cos(tau*ph))); return q
def escala(ph, v=.55, T=.8):
    duty = .62; L = v*T*duty; s = math.sin(2*np.pi*ph); c = math.cos(2*np.pi*ph); q = dict(PEND)
    def mao(p): z, y, _ = pata(p, duty, L, 1., (0, 0, 0, 0)); return -z, y
    (ya, a), (yb, b) = mao(ph), mao(ph+.5); (yc, c_), (yd, d) = mao(ph+.5), mao(ph)
    q.update(me=(-.06, 1.40+ya, Z_+.045+.09*a), md=(.06, 1.40+yb, Z_+.045+.09*b), pe=(-.07, .24+yc, -.16+.09*c_), pd=(.07, .24+yd, -.16+.09*d), ge=.36-.2*a, gd=.36-.2*b, fe=(-34+22*c_, 16), fd=(-34+22*d, -16), hip=(.028*c, -.07+.012*math.cos(4*np.pi*ph), .01), rh=(6, 7*c, -5*c), sp=(2, -13*c, 7*c), hd=(-18, 5*c, 0), rb=(-6, 14*c, 0), face=FORCA); return q
def ciclo(f, F): n = F*FPS//30; o = [f(i/n) for i in range(n+1)]; o[-1] = dict(o[0]); return o
# ---------------------------------------------------------------- os clipes
def todos(K_):
    C = {}; e = K_.e; rd = lambda x: round(float(x), 4)
    def cl(nome, ks, F, rep=False, livre=(), **ex): o = chaves([(k[0], k[1], k[2] if len(k) > 2 else SERIO) for k in ks], F, rep, livre); C[nome] = (o, dict(repete=True, **ex) if rep else ex); return o
    # espera e alerta
    inspira = P(G, hip=(.012, -.098, .018), rh=(12, -8, 0), sp=(5, 5, 0), hd=(1, 5, 2), me=(-.52, -.68, -.32), md=(.52, -.70, -.20), ge=.24, gd=.24); vira = P(G, hip=(-.012, -.112, .02), hd=(3, -9, -2), sp=(11, 1, 0), olho=(-.4, 0))
    cl('mid_idle', [(0, G), (14, inspira), (30, vira), (44, P(inspira, hip=(-.004, -.10, .018), hd=(0, -3, 0))), (50, P(G, hip=(-.002, -.108, .02))), (52, G, PISCA), (55, G), (60, G)], 60, True, orelha=1)
    al = P(G, hip=(0, -.27, .05), rh=(34, -14, 0), sp=(24, 6, 0), hd=(6, 0, 0), me=(-.62, -.52, -.62), md=(.66, -.56, -.36), de=(-.1, -.5, -1), dd=(.2, -.6, -.9), ne=(.5, -.8, 0), nd=(-.5, -.8, 0), pe=(-.12, 0, -.20), pd=(.13, 0, .24), fe=(6, 16), fd=(34, -20), rb=(20, 0, 0), orl=(-8, 0), ge=.42, gd=.42)
    cl('mid_alerta', [(0, al, FERA), (9, P(al, hd=(4, 22, 4), sp=(23, 11, 0), hip=(-.015, -.265, .05), olho=(.8, 0)), FERA), (18, P(al, hip=(0, -.285, .055), ge=.3, gd=.5), SERIO), (27, P(al, hd=(4, -24, -4), sp=(23, -2, 0), hip=(.015, -.265, .05), olho=(-.8, 0)), FERA), (36, al, FERA)], 36, True)
    C['mid_andar'] = (ciclo(andar, 30), dict(repete=True, velocidade=rd(1.05*e), pisa=dict(esquerdo=0., direito=.5)))
    for n, s in (('mid_virar_e', 1), ('mid_virar_d', -1)):
        b = P(G, hip=(-.03*s, -.17, .02), rh=(16, 12*s, -5*s), sp=(14, 20*s, -4*s), hd=(4, 38*s, 0), rb=(12, -30*s, 0)); o = cl(n, [(0, G), (4, b), (8, P(b, hip=(.02*s, -.14, .02), rh=(16, 6*s, 0), sp=(12, 8*s, 0), hd=(3, 12*s, 0))), (12, G)], 12); C[n] = giro(o, 90*s, *(((6, 11), (1, 7)) if s > 0 else ((1, 7), (6, 11))), K_)
    # corrida
    C['mid_correr'] = (ciclo(galope, 20), dict(repete=True, velocidade=rd(VG*e), pisa=dict(traseiras=[0., .06], dianteiras=[.293, .36])))
    g0 = galope(0.); f0 = g0.pop('face'); W_ = lambda q, f, u=0: {**q, 'hip': (q['hip'][0], q['hip'][1]+u, q['hip'][2]-f), 'pe': (q['pe'][0], q['pe'][1]+u, q['pe'][2]-f), 'pd': (q['pd'][0], q['pd'][1]+u, q['pd'][2]-f), 'me': (q['me'][0], q['me'][1]+u*q['we'], q['me'][2]-f*q['we']), 'md': (q['md'][0], q['md'][1]+u*q['wd'], q['md'][2]-f*q['wd'])}
    imp = P(G, hip=(0, -.30, -.14), rh=(52, 0, 0), sp=(28, 0, 0), hd=(12, 0, 0), me=(-.40, -.5, -.75), md=(.40, -.6, .30), pd=(.075, 0, .12), pe=(-.075, .05, -.16), fd=(46, -10), fe=(10, 6), rb=(26, 0, 0), orl=(24, 0))
    o = cl('mid_arrancar', [(0, G), (3, imp, FERA), (7, W_(P(Q4, hip=(0, -.36, .06), sp=(10, 0, 0), pe=(-.05, .02, .28), pd=(.05, .10, .30), me=(-.06, .12, -.42), md=(.06, .12, -.38)), .66), FERA), (10, W_(g0, 1.16), f0)], 10, livre=('pe', 'pd')); C['mid_arrancar'] = vai(o, [(0, 0, 0), (3, .10, 0), (7, .66, 0), (10, 1.16, 0)], K_, de='mid_idle', para='mid_correr')
    fr1 = P(Q4, hip=(0, -.45, .20), rh=(74, 0, 0), sp=(32, 0, 0), hd=(4, 0, 0), me=(-.12, .142, -.34), md=(.12, .142, -.30), pe=(-.12, 0, -.06), pd=(.12, 0, .06), fe=(4, 16), fd=(8, -16), rb=(40, 0, 0), ge=.28, gd=.28, orl=(-6, 0))
    o = cl('mid_frear', [(0, g0, f0), (3, W_(P(fr1, hip=(0, -.42, .10), rh=(78, 0, 0)), .52), FORCA), (6, W_(fr1, .86), FORCA), (9, W_(P(fr1, we=0., wd=0., me=(-.5, -.6, -.5), md=(.5, -.6, -.4), hip=(0, -.28, .08), rh=(38, -4, 0), sp=(22, 0, 0)), .98), SERIO), (12, W_(G, 1.0))], 12, livre=('pe', 'pd', 'we', 'wd')); C['mid_frear'] = vai(o, [(0, 0, 0), (3, .52, 0), (6, .86, 0), (9, .98, 0), (12, 1.0, 0)], K_, de='mid_correr', para='mid_idle')
    # salto
    ag = P(G, hip=(0, -.40, .06), rh=(46, 0, 0), sp=(28, 0, 0), hd=(-6, 0, 0), me=(-.42, -.55, .45), md=(.42, -.55, .45), pe=(-.075, 0, .0), pd=(.075, 0, .08), fe=(24, 12), fd=(30, -12), rb=(-10, 0, 0), orl=(20, 0))
    es = P(AR, hip=(0, .16, -.04), rh=(8, 0, 0), sp=(-8, 0, 0), hd=(-12, 0, 0), me=(-.55, .62, -.45), md=(.55, .62, -.45), pe=(-.075, .02, .06), pd=(.075, .02, .12), fe=(66, 8), fd=(66, -8)); L6 = es
    cl('mid_saltar', [(0, G), (3, ag, FORCA), (6, es, FERA), (8, P(AR, hip=(0, .06, 0), pe=(-.05, .16, .14), pd=(.05, .12, .24)), FERA)], 8, sai=.2, depois='mid_ar')
    cl('mid_ar', [(0, P(AR, hip=(0, .06, 0), pe=(-.05, .16, .14), pd=(.05, .12, .24)), FERA), (9, P(AR, me=(-.76, .08, -.48), md=(.76, -.10, -.55), sp=(14, 0, 0), pe=(-.05, .22, .08), pd=(.05, .16, .28)), FERA), (18, P(AR, hip=(0, .06, 0), pe=(-.05, .16, .14), pd=(.05, .12, .24)), FERA)], 18, True, vento=1.5)
    cq = P(Q4, hip=(0, -.46, .06), rh=(58, 0, 0), sp=(38, 0, 0), hd=(24, 0, 0), me=(-.12, .142, -.30), md=(.12, .142, -.26), pe=(-.11, 0, .02), pd=(.11, 0, .12), fe=(22, 16), fd=(30, -16), rb=(34, 0, 0))
    cl('mid_pousar', [(0, P(AR, hip=(0, .06, 0), pe=(-.05, .16, .14), pd=(.05, .12, .24)), FERA), (2, P(AR, hip=(0, -.06, .02), rh=(34, 0, 0), sp=(20, 0, 0), we=1., wd=1., me=(-.14, .34, -.40), md=(.14, .34, -.36), pe=(-.10, 0, .0), pd=(.10, 0, .10), fe=(26, 14), fd=(30, -14)), FORCA), (4, cq, FORCA), (6, P(cq, hip=(0, -.40, .05), rh=(50, 0, 0)), SERIO), (10, G)], 10, livre=('we', 'wd'), pisa=.0667, corre=.2)
    # parede
    cl('mid_agarrar', [(0, P(AR, hip=(0, .06, 0), pe=(-.05, .16, .14), pd=(.05, .12, .24)), FERA), (3, P(PEND, hip=(0, .02, .02), rh=(0, 0, 0), pe=(-.07, .24, .0), pd=(.07, .14, .06), fe=(0, 10), fd=(10, -10), hd=(-8, 0, 0)), FORCA), (5, P(PEND, hip=(0, -.13, .05), rh=(14, 0, 0), hd=(-4, 0, 0)), FORCA), (8, PEND)], 8, livre=('we', 'wd'), contato=.1, parede=rd(PAR*e))
    cl('mid_pendurado', [(0, PEND), (10, P(PEND, hip=(.012, -.055, .006), sp=(-2, 0, 0), hd=(-10, 14, 0)), SERIO), (18, P(PEND, hip=(0, -.082, .0), hd=(-12, 4, 0)), SERIO), (28, P(PEND, hip=(-.012, -.058, .006), sp=(-2, 0, 0), hd=(-4, -16, 0)), SERIO), (36, PEND)], 36, True, parede=rd(PAR*e))
    C['mid_escalar'] = (ciclo(escala, 24), dict(repete=True, sobe=rd(.55*e), parede=rd(PAR*e)))
    B = 1.44; Zf = -(PAR+.36); T_ = lambda q: {**q, 'hip': (q['hip'][0], q['hip'][1]+B, q['hip'][2]+Zf), 'pe': (q['pe'][0], q['pe'][1]+B, q['pe'][2]+Zf), 'pd': (q['pd'][0], q['pd'][1]+B, q['pd'][2]+Zf)}
    bo = dict(we=1., wd=1., me=(-.08, B+.115, Z_-.10), md=(.08, B+.115, Z_-.10), de=(-.1, .1, -1), dd=(.1, .1, -1), ne=(0, -1, .1), nd=(0, -1, .1), ce=(-.6, .6, 1), cd=(.6, .6, 1))
    o = cl('mid_subir_borda', [(0, PEND), (4, P(PEND, **{**bo, 'ce': (-1, -.2, .8), 'cd': (1, -.2, .8)}, hip=(0, -.10, .02), rh=(8, 0, 0), hd=(-20, 0, 0)), FORCA), (9, P(PEND, **bo, hip=(0, .52, -.02), rh=(24, 0, 0), sp=(26, 0, 0), hd=(6, 0, 0), pe=(-.07, .72, -.16), pd=(.07, .60, -.14)), FORCA), (14, P(PEND, **bo, hip=(.03, .98, -.16), rh=(52, 0, 6), sp=(32, 0, 0), hd=(16, 0, 0), pe=(-.09, B, -.30), pd=(.07, .92, .02), fe=(20, 14), fd=(30, -8), rb=(20, 0, 0)), FORCA), (19, P(PEND, **{**bo, 'we': 0., 'wd': 0., 'me': (-.4, -.5, -.75), 'md': (.4, -.5, -.75)}, hip=(0, B-.36, Zf+.10), rh=(56, 0, 0), sp=(28, 0, 0), hd=(12, 0, 0), pe=(-.085, B, -.30-.40), pd=(.08, B, Zf+.14), fe=(12, 14), fd=(30, -14), rb=(28, 0, 0)), SERIO), (24, T_(G))], 24, livre=('pe', 'pd', 'we', 'wd')); C['mid_subir_borda'] = vai(o, [(0, 0, 0), (4, 0, 0), (9, .02, .56), (14, .16, 1.06), (19, -Zf-.04, B), (24, -Zf, B)], K_, 'raiz', borda=rd(B*e), parede=rd(PAR*e))
    ar0 = P(AR, hip=(0, .06, 0), pe=(-.05, .16, .14), pd=(.05, .12, .24))
    cl('mid_soltar', [(0, PEND), (2, P(PEND, hip=(0, -.06, .06), rh=(2, 0, 0), ge=0., gd=0., me=(-.10, 1.40, -.20), md=(.10, 1.40, -.20)), SERIO), (6, ar0, FERA)], 6, livre=('we', 'wd', 'pe', 'pd'), parede=rd(PAR*e), depois='mid_ar')
    o = cl('mid_salto_parede', [(0, PEND), (3, P(PEND, hip=(0, -.14, -.02), rh=(24, 0, 0), sp=(18, 0, 0), hd=(-20, 0, 0), me=(-.06, 1.34, Z_+.06), md=(.06, 1.34, Z_+.06), pe=(-.09, .34, -.16), pd=(.09, .30, -.16)), FORCA), (6, W_(P(AR, hip=(0, .10, .10), rh=(-24, 0, 0), sp=(-14, 0, 0), hd=(-16, 0, 0), me=(-.6, .5, -.3), md=(.6, .5, -.3), pe=(-.09, .24, -.38), pd=(.09, .18, -.36), fe=(-20, 10), fd=(-20, -10)), -.16, .06), FERA), (10, W_(ar0, -.62, .26), FERA)], 10, livre=('we', 'wd', 'pe', 'pd')); C['mid_salto_parede'] = vai(o, [(0, 0, 0), (3, 0, 0), (6, -.16, .06), (10, -.62, .26)], K_, sai=.1333, parede=rd(PAR*e), depois='mid_ar')
    # garras
    p1 = P(G, hip=(.05, -.18, .06), rh=(14, -34, 0), sp=(8, -40, 6), hd=(6, 6, 0), md=(.62, .42, .30), dd=(.4, 1, -.1), nd=(-.2, .3, -1), cd=(.8, .3, .8), me=(-.30, -.30, -.72), pd=(.075, .03, .10), gd=.45, rb=(10, 26, 0))
    p2 = P(G, hip=(-.02, -.24, -.16), rh=(28, 18, 0), sp=(20, 26, -6), hd=(6, -2, 0), md=(.16, .52, -.80), dd=(-.25, .35, -1), nd=(-.8, -.6, .1), cd=(1, 0, .4), me=(-.60, -.52, .30), pd=(.06, 0, -.30), pe=(-.075, 0, -.06), fd=(2, -6), fe=(26, 16), gd=.40, rb=(10, -20, 0), orl=(14, 0))
    p3 = P(p2, hip=(-.05, -.27, -.18), rh=(32, 36, 0), sp=(26, 42, -8), hd=(8, 4, 0), md=(-.58, -.02, -.76), dd=(-.9, -.2, -.5), nd=(-.5, .4, .8), cd=(1, .2, -.2)); p4 = P(p3, rh=(30, 40, 0), sp=(24, 46, -6), md=(-.66, -.34, -.52))
    cl('mid_garra_d', [(0, G), (4, p1, FORCA), (6, p2, FERA), (8, p3, FERA), (10, p4, FERA), (13, P(G, hip=(0, -.18, -.05), rh=(20, 12, 0), sp=(16, 14, 0), pd=(.075, .06, -.02), md=(.2, -.7, -.5)), SERIO), (16, G)], 16, contato=[rd(5/30), rd(8/30)], mao='rightHand', combo=rd(10/30), depois='mid_garra_e')
    s1 = P(G, hip=(-.06, -.30, .02), rh=(30, 34, 0), sp=(22, 34, -8), hd=(4, -8, 0), me=(-.55, -.72, .55), de=(-.3, -1, .3), ne=(.6, 0, -.8), ce=(-.8, 0, 1), md=(.30, -.30, -.70), rb=(8, -26, 0), ge=.45)
    s2 = P(G, hip=(.02, -.18, -.16), rh=(16, -14, 0), sp=(8, -22, 4), hd=(0, 2, 0), me=(-.25, -.02, -.97), de=(.2, .35, -1), ne=(.9, .3, .2), ce=(-1, -.3, .3), md=(.60, -.50, .30), pe=(-.06, 0, -.32), fe=(2, 6), fd=(34, -16), rb=(12, 20, 0), ge=.40, orl=(14, 0))
    s3 = P(s2, hip=(.05, -.12, -.17), rh=(8, -34, 0), sp=(-4, -42, 8), hd=(-6, -4, 0), me=(.38, .60, -.62), de=(.8, .8, -.2), ne=(.3, -.5, .9), ce=(-1, -.2, -.3))
    cl('mid_garra_e', [(0, G), (4, s1, FORCA), (7, s2, FERA), (9, s3, FERA), (11, P(s3, sp=(-4, -46, 8), me=(.44, .64, -.44)), FERA), (15, P(G, hip=(0, -.15, -.05), rh=(16, -14, 0), sp=(12, -10, 0), pe=(-.075, .06, -.18), me=(-.1, -.5, -.7)), SERIO), (18, G)], 18, contato=[rd(6/30), rd(9/30)], mao='leftHand')
    # bote
    c1 = P(Q4, hip=(0, -.50, .16), rh=(66, 0, 0), sp=(40, 0, 0), hd=(20, 0, 0), me=(-.12, .142, -.22), md=(.12, .142, -.18), pe=(-.10, 0, .10), pd=(.10, 0, .20), fe=(34, 14), fd=(40, -14), rb=(6, 0, 0), orl=(40, 6), ge=.28, gd=.28)
    v1 = P(AR, hip=(0, -.02, -.10), rh=(64, 0, 0), sp=(-6, 0, 0), hd=(4, 0, 0), me=(-.40, .55, -.72), md=(.40, .60, -.68), de=(-.1, .5, -1), dd=(.1, .5, -1), ne=(0, -.6, -.9), nd=(0, -.6, -.9), pe=(-.05, .02, .42), pd=(.05, .02, .50), fe=(74, 4), fd=(76, -4), rb=(34, 0, 0), ge=.1, gd=.1, orl=(36, 0))
    v2 = P(v1, hip=(0, .04, 0), rh=(74, 0, 0), sp=(-4, 0, 0), pe=(-.06, .42, .66), pd=(.06, .34, .74), fe=(100, 0), fd=(104, 0)); v3_ = P(Q4, hip=(0, -.10, .04), rh=(82, 0, 0), sp=(16, 0, 0), we=0., wd=0., me=(-.36, .20, -.94), md=(.36, .20, -.94), de=(-.1, -.3, -1), dd=(.1, -.3, -1), ne=(0, -1, -.3), nd=(0, -1, -.3), pe=(-.07, .26, .34), pd=(.07, .20, .44), fe=(60, 6), fd=(70, -6), orl=(30, 0))
    po = P(Q4, hip=(0, -.44, .10), rh=(80, 0, 0), sp=(34, 0, 0), hd=(20, 0, 0), me=(-.12, .142, -.34), md=(.12, .142, -.28), pe=(-.10, 0, .10), pd=(.10, 0, .22), ge=.25, gd=.25)
    o = cl('mid_bote', [(0, G), (3, c1, FORCA), (5, P(c1, hip=(0, -.52, .20)), FORCA), (7, W_(v1, .40, .08), FERA), (10, W_(v2, 1.35, .34), FERA), (12, W_(v3_, 2.0, .20), FERA), (14, W_(P(po, hip=(0, -.34, .06)), 2.45), FERA), (16, W_(po, 2.62), FORCA), (19, W_(P(po, hip=(0, -.26, .06), rh=(40, 0, 0), sp=(22, 0, 0), we=0., wd=0., me=(-.5, -.6, -.5), md=(.5, -.6, -.4), pe=(-.09, 0, -.02), pd=(.09, 0, .14)), 2.70)), (22, W_(G, 2.72))], 22, livre=('pe', 'pd', 'we', 'wd')); C['mid_bote'] = vai(o, [(0, 0, 0), (5, .0, 0), (7, .40, .08), (10, 1.35, .34), (12, 2.0, .20), (14, 2.45, 0), (16, 2.62, 0), (19, 2.70, 0), (22, 2.72, 0)], K_, contato=[.2, rd(13/30)])
    # sentidos
    fa = P(Q4, hip=(0, -.40, .20), rh=(80, 0, 0), sp=(38, 0, 0), hd=(58, 0, 0), me=(-.12, .142, -.24), md=(.12, .142, -.10), rb=(20, 0, 0), orl=(-6, 0), ge=.15, gd=.15); ch = dict(noseSneerLeft=.7, noseSneerRight=.7, browDownLeft=.4, browDownRight=.4)
    cl('mid_farejar', [(0, fa), (5, P(fa, hd=(64, 12, 0)), ch), (9, P(fa, hd=(58, 18, 4), hip=(-.012, -.395, .20))), (13, P(fa, hd=(64, 20, 4)), ch), (18, P(fa, hip=(0, -.41, .20))), (23, P(fa, hd=(64, -12, 0)), ch), (27, P(fa, hd=(58, -18, -4), hip=(.012, -.395, .20))), (31, P(fa, hd=(64, -20, -4)), ch), (36, fa)], 36, True)
    in_ = P(G, hip=(0, -.24, .03), rh=(30, 0, 0), sp=(36, 0, 0), hd=(48, 0, 0), me=(-.18, -.62, -.62), md=(.18, -.62, -.62), ge=.7, gd=.7, orl=(18, 0), rb=(-14, 0, 0))
    ui = P(G, hip=(0, -.07, -.04), rh=(-6, 0, 0), sp=(-28, 0, 0), hd=(-62, 0, 0), me=(-.74, -.46, .14), md=(.74, -.46, .14), de=(-.8, -.1, -.6), dd=(.8, -.1, -.6), ne=(.1, .8, -.6), nd=(-.1, .8, -.6), ce=(-.4, -.6, 1), cd=(.4, -.6, 1), ge=.48, gd=.48, orl=(36, 8), rb=(24, 0, 0))
    cl('mid_uivar', [(0, G), (8, in_, CALMO), (18, ui, UIVO), (24, P(ui, hd=(-66, 5, 0), sp=(-31, 0, 0)), UIVO), (31, P(ui, hd=(-62, -4, 0), me=(-.78, -.42, .16), md=(.78, -.42, .16)), UIVO), (37, P(G, hip=(0, -.16, .03), rh=(20, 0, 0), sp=(18, 0, 0), hd=(10, 0, 0))), (42, G)], 42, evento=.6)
    # reacoes
    cl('mid_dano', [(0, G), (2, P(G, hip=(.01, -.16, .13), rh=(-12, 10, 4), sp=(-16, 12, 6), hd=(-14, 16, 8), me=(-.75, -.25, -.25), md=(.60, -.10, -.50), pe=(-.075, .03, -.10), orl=(44, 10), rb=(26, 0, 0)), DOR), (5, P(G, hip=(.0, -.27, .13), rh=(22, 6, 2), sp=(28, 8, 2), hd=(24, 8, 4), me=(-.30, -.35, -.62), md=(.30, -.42, -.60), pe=(-.09, 0, -.08), orl=(38, 8)), DOR), (12, G)], 12)
    cl('mid_queda', [(0, G), (3, P(G, hip=(0, -.12, .10), rh=(-10, 8, 0), sp=(-18, 0, 0), hd=(-18, 0, 0), me=(-.8, -.1, -.3), md=(.8, -.1, -.3), orl=(40, 8)), DOR), (8, P(G, hip=(0, -.40, .02), rh=(34, 0, 0), sp=(34, 0, 0), hd=(50, 0, 0), me=(-.40, .1, -.75), md=(.40, .1, -.75), pe=(-.03, .02, .22), pd=(.03, .02, .30), fe=(56, 6), fd=(62, -6), orl=(44, 8)), DOR), (12, P(CAIDO, hip=(0, -.625, .10)), DOR), (15, P(CAIDO, hip=(0, -.59, .10)), DOR), (18, CAIDO, DOR)], 18, depois='mid_levantar')
    lv = P(Q4, hip=(0, -.56, .16), rh=(62, 0, 0), sp=(36, 0, 0), hd=(50, 0, 0), me=(-.12, .142, -.20), md=(.12, .142, -.20), pe=(-.03, .02, .30), pd=(.03, .02, .36), fe=(76, 6), fd=(78, -6), orl=(30, 0)); l2 = P(lv, hip=(0, -.42, .14), rh=(58, 0, 0), sp=(30, 0, 0), hd=(12, 0, 0), pe=(-.09, 0, -.06), fe=(4, 14), fd=(66, -8))
    cl('mid_levantar', [(0, CAIDO, DOR), (5, P(CAIDO, hd=(100, 0, 0), sp=(56, 0, 0)), DOR), (10, lv, FORCA), (15, l2, FORCA), (19, P(G, hip=(0, -.25, .06), rh=(36, 0, 0), sp=(24, 0, 0), hd=(8, 0, 0), pd=(.06, .04, .22), fd=(46, -12))), (24, G)], 24, livre=('we', 'wd'))
    # vinculo. orelha, cauda e chama = tamanho dessas partes (0 a 1)
    def pisca(o, c):                                     # olhos fechados quando o rosto troca
        for i, q in enumerate(o): q['face'] = {f: v if 'Blink' not in f else max(v, 0) for f, v in q['face'].items()}; z = float(np.clip(2.6-abs(i*30/FPS-c)*.8, 0, 1)); q['face'].update({f'eyeBlink{l}': max(z, q['face'].get(f'eyeBlink{l}', 0)) for l in ('Left', 'Right')})
    def surge(o, **k):
        x = np.arange(len(o))*30/FPS
        for c, pts in k.items():
            y = curva([a[0] for a in pts], [[a[1]] for a in pts], x)[:, 0]
            for q, v in zip(o, y): q['s_'+c] = float(max(v, 0))
    ab = P(EMPE, hip=(0, -.02, .02), rh=(-6, 0, 0), sp=(-20, 0, 0), hd=(-34, 0, 0), me=(-.84, -.34, -.10), md=(.84, -.34, -.10), de=(-1, .1, -.5), dd=(1, .1, -.5), ne=(.1, .9, -.4), nd=(-.1, .9, -.4), ce=(-.2, -1, .5), cd=(.2, -1, .5), pe=(-.06, 0, -.03), pd=(.06, 0, .05), fe=(0, 12), fd=(0, -12), ge=.12, gd=.12, ab=.8)
    pu = P(ab, hip=(0, -.05, -.05), rh=(-10, 0, 0), sp=(-32, 0, 0), hd=(-56, 0, 0), me=(-.62, -.66, .06), md=(.62, -.66, .06), de=(-.5, -.5, -.6), dd=(.5, -.5, -.6), ge=.42, gd=.42)
    ma = P(EMPE, hip=(0, -.13, .06), rh=(22, 0, 0), sp=(34, 0, 0), hd=(48, 0, 0), me=(-.05, -.52, -.62), md=(.05, -.62, -.52), de=(.25, -.45, -1), dd=(-.25, -.45, -1), ne=(.2, .9, -.2), nd=(-.2, .9, -.2), ce=(-1, -.2, .2), cd=(1, -.2, .2), pe=(-.06, 0, -.03), pd=(.06, 0, .05), fe=(0, 12), fd=(0, -12), ge=.40, gd=.40, ab=1.)
    q5 = P(Q4, hip=(0, -.46, .14), pe=(-.09, 0, .16), pd=(.09, 0, .26), fe=(34, 14), fd=(38, -14), hd=(20, 0, 0)); d6 = P(G, hip=(0, -.31, .05), rh=(34, 0, 0), sp=(20, 0, 0), hd=(8, 0, 0), me=(-.62, -.66, -.42), md=(.62, -.66, -.42), rb=(16, 0, 0))
    o = cl('mid_entrar', [(0, EMPE, CALMO), (4, P(EMPE, hip=(0, -.05, .03), rh=(4, -8, 0), sp=(4, -10, 0), md=(.20, -.55, -.20), hd=(2, 6, 0)), CALMO), (8, P(EMPE, hip=(0, -.03, 0), rh=(2, 8, 0), sp=(2, 14, 0), hd=(0, -6, 0), md=(.40, -.06, -.88), dd=(.2, .1, -1), nd=(-.5, .8, 0), gd=.02, pe=(-.06, 0, -.03), pd=(.06, 0, .05), fe=(0, 12), fd=(0, -12)), SERIO), (14, ab, SOPRO), (18, P(ab, sp=(-14, 0, 0)), SOPRO), (22, pu, UIVO), (26, P(pu, hip=(0, -.06, -.03), sp=(-24, 0, 0)), UIVO), (31, ma, SERIO), (35, P(ma, hip=(0, -.15, .06), ge=.62, gd=.62), FORCA), (40, P(q5, hip=(0, -.49, .13)), FORCA), (45, q5, FERA), (50, d6, FERA), (54, P(d6, hip=(0, -.33, .06), sp=(30, 0, 0), hd=(24, 0, 0), me=(-.3, -.7, -.5), md=(.3, -.7, -.5)), FERA), (58, ui, UIVO), (63, P(ui, sp=(-31, 0, 0), hd=(-66, 0, 0)), UIVO), (68, P(G, hip=(0, -.15, .03), sp=(16, 0, 0)), SERIO), (72, G)], 72, livre=('we', 'wd'), eventos=dict(some_parceiro=rd(17/30), losango=.6, troca_corpo=rd(26/30), impacto=rd(40/30), olho=1.5, uivo=rd(58/30), MID_ATIVA=rd(64/30)))
    pisca(o, 44)
    surge(o, orelha=[(0, 0), (26, 0), (31, 1.12), (34, 1), (72, 1)], cauda=[(0, 0), (34, 0), (43, 1.08), (47, 1), (72, 1)], chama=[(0, 0), (44, 0), (50, 1.25), (54, 1), (59, 1.3), (66, 1), (72, 1)])
    o = cl('mid_sair', [(0, G), (5, P(G, hip=(0, -.08, .02), sp=(-10, 0, 0), hd=(-20, 0, 0), me=(-.62, -.55, -.05), md=(.62, -.55, -.05), ge=.05, gd=.05), SOPRO), (10, P(G, hip=(0, -.16, .03), sp=(26, 0, 0), hd=(30, 0, 0), me=(-.24, -.60, -.55), md=(.24, -.60, -.55), ge=.6, gd=.6), DOR), (18, P(EMPE, hip=(0, -.12, .04), rh=(16, 0, 0), sp=(26, 0, 0), hd=(34, 0, 0), me=(-.12, -.58, -.55), md=(.12, -.58, -.55), pe=(-.05, 0, -.05), pd=(.05, 0, .06)), DOR), (24, P(EMPE, hip=(0, -.06, .03), rh=(8, 0, 0), sp=(14, 0, 0), hd=(16, 0, 0)), CALMO), (30, P(EMPE, hip=(0, -.012, 0), sp=(-4, 0, 0), hd=(-6, 0, 0)), CALMO), (36, EMPE, CALMO)], 36, eventos=dict(solta_fios=.3, troca_corpo=.8, volta_parceiro=.8))
    pisca(o, 12)
    surge(o, orelha=[(0, 1), (13, 1), (22, 0), (36, 0)], cauda=[(0, 1), (11, 1), (22, 0), (36, 0)], chama=[(0, 1), (4, 1.3), (10, 0), (36, 0)])
    o = cl('mid_cancelar', [(0, ma, FORCA), (3, P(EMPE, hip=(0, -.08, .08), rh=(-6, 0, 0), sp=(-14, 0, 0), hd=(10, 0, 0), me=(-.7, -.4, -.3), md=(.7, -.4, -.3), pe=(-.06, 0, -.03), pd=(.06, 0, .05), fe=(0, 12), fd=(0, -12)), DOR), (7, P(EMPE, hip=(0, -.07, .02), rh=(8, 0, 0), sp=(12, 0, 0), hd=(12, 0, 0), pe=(-.06, 0, -.03), pd=(.06, 0, .05)), CALMO), (12, EMPE, CALMO)], 12, troca_corpo=0.); surge(o, orelha=[(0, .8), (4, 0), (12, 0)], cauda=[(0, .01), (1, 0), (12, 0)], chama=[(0, .01), (1, 0), (12, 0)])
    return C
CRESCE = dict(orelha=('LeftEar', 'RightEar'), cauda=('Tail1',), chama=('LeftFlame1', 'RightFlame1', 'TailFlame1'))
def assa(K_, so=None):
    """clipe -> (giros locais, quadril, pesos do rosto, escalas, extras) e um relatorio do que nao alcancou ou afundou"""
    R_ = {}; rel = []; SEL = np.arange(0, len(K_.V), 4)
    for nome, (o, ex) in todos(K_).items():
        if so and nome not in so: continue
        F = len(o); R = np.zeros((F, K_.nj, 3, 3)); H = np.zeros((F, 3)); W = np.zeros((F, len(K_.nomes))); fal = 0.; onde = ''
        for i, q in enumerate(o):
            w, H[i] = K_.resolve(q); R[i] = K_.local(w, H[i])
            for k, f in K_.falta.items():
                if (('Hand' in k and q['we' if 'Left' in k else 'wd'] > .98) or 'Foot' in k) and f > fal: fal, onde = f, f'{k} q{i*30/FPS:.0f}'
            for f, v in q.get('face', {}).items(): W[i, K_.nomes.index(f)] = v
        R = secundario(K_, R, H, o, dict(ex, velocidade=ex.get('velocidade', ex.get('vento', 0.))), nome)
        if ex.get('repete'): R[-1], H[-1], W[-1] = R[0], H[0], W[0]
        S = {b: np.array([max(q[f's_{c}'], 1e-3) for q in o]) for c, bs in CRESCE.items() for b in bs if 's_'+c in o[0]}; R_[nome] = (R, H, W, S, ex); 
        lim = 1.44*K_.e if nome == 'mid_subir_borda' else None; y = K_.pele(*K_.mundo(R[::3], H[::3]), sel=SEL)[..., 1]; rel.append((nome, F, round(fal*1000), onde, 'baixo %d mm q%d' % (y.min()*1000, y.min(1).argmin()*3*30/FPS)))
    return R_, rel
