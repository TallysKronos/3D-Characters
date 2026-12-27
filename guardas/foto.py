# trecho executado dentro do leve/animar.py (o nome do arquivo e o que o motor de uniforme/ procura): os clipes proprios dos guardas de rota.
# maos a partir do meio dos ombros, em bracos (x para fora, y para cima, -z para a frente); quadril e pes em pernas; giros em graus (esquerda, frente, inclina para a direita)
QUEM = os.path.basename(CAMJ).replace('_camera.json', ''); _ps = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'npcs', 'passos.py'), encoding='utf8').read(); _cp = lambda a, b: _ps[_ps.index(a):_ps.index(b)]
exec(_cp('# ---------- o corpo por fora', '# ---------- idle')); exec(_cp('def anda(', '# ---------- acabamento')); _res = resolve; exec(_cp('def resolve(q):', 'def balanca(')); exec(_cp('def arco(', 'def idle('))
for _k, _e in CLIPES.values():
    for _q in (_k[1] if isinstance(_k, tuple) else [z[1] for z in _k]): _q.setdefault('aponta_e', 0.); _q.setdefault('aponta_d', 0.)
GO = GORDO; SER = dict(browDownLeft=.45, browDownRight=.45); BRAVO = dict(browDownLeft=1, browDownRight=1, eyeSquintLeft=.2, eyeSquintRight=.2); FALA = dict(BRAVO, jawOpen=.45, fala_A=.35); FIRME = dict(BRAVO, mouthPressLeft=.4, mouthPressRight=.4)
def firma(x, o):                                       # a perna alcanca o chao e a sola nao afunda
    for _ in range(3):
        for i, q in enumerate(o):
            J = resolve(q)[2]; e = max(np.linalg.norm(J[l+'Foot']-(P0[l+'Foot']+v3(*q['pe_'+k])*LP)) for l, k in (('left', 'e'), ('right', 'd'))); q['_f'] = e
        w = np.array([q.pop('_f') for q in o])/LP
        if w.max()*LP < .0015: break
        w = np.array([w[max(0, i-3):i+4].max() for i in range(len(w))]); w = np.convolve(np.pad(w, 3, 'edge'), np.ones(7)/7, 'valid')*1.15
        for q, a in zip(o, w): q['quad'] = (q['quad'][0], q['quad'][1]-a, q['quad'][2])
    for q in o:
        V = pele(*resolve(q)[:2])
        for l, k in (('left', 'e'), ('right', 'd')): y = V[de(l+'Foot', l+'Toes')][:, 1].min(); p = q['pe_'+k]; q['pe_'+k] = (p[0], p[1]-min(0, y)/LP, p[2])
    return x, o
def vivo(x, o, sopra=1.):                              # respiracao e piscadas por cima das poses
    T = x[-1]; nr = max(1, round(T/3.2)); pi = [.12 if T < 3.1 else .7]+[.7+k*T/max(1, round(T/2.8)) for k in range(1, max(1, round(T/2.8)))]
    for t, q in zip(x, o):
        r = sopra*(1-cs_(nr*t/T))/2; b = pisca(t, *pi); q['tr'] = (q['tr'][0], q['tr'][1]-1.8*r, q['tr'][2]); q['cab'] = (q['cab'][0], q['cab'][1]+1.*r, q['cab'][2]); q['quad'] = (q['quad'][0], q['quad'][1]-.004*r, q['quad'][2]); q['face'] = dict(q['face'], **{'eyeBlink'+l: max(b, q['face'].get('eyeBlink'+l, 0)) for l in ('Left', 'Right')})
        for k in 'ed': m = q['mp_'+k]; q['mp_'+k] = (m[0], m[1]+.005*r, m[2])
    return x, o
faz = lambda ks, sopra=1.: firma(*vivo(*quadros(arco(ks)), sopra))
TOP = QX[1]+(.36 if not GO else .40)                    # altura da aba do quepe
def aba(k, x=.33, z=-.02, giro=0.): return mao(k, (x+(.10 if GO else .02), TOP-.10, QX[2]+z), (-.86, .40, -.18), (.05, -.75, -.65+giro), (1, -.35, -.1), 5)
def punho(k, x=.10, y=-.50, z=-.34): return mao(k, (KS+x, y, z), (-.10, .25, -1), (-1, .1, 0), (.8, -.4, .8), 80)
def mira(k, x=-.10, y=.10, z=-1.30, dedo=1.): return dict(mao(k, (KS+x, y, z), (-.06, .06, -1), (-.25, -1, .05), (.8, -.7, .3), 10, 0., dedo), **{'ax_'+k: 1.})
aberta = lambda k, x=.30, y=-.40, z=-.35: mao(k, (KS+x, y, z), (.45, -.25, -.85), (-.3, -.9, -.2), (1, -.4, .5), 10, 6)
LAR = .05 if GO else .035; FRENTE = dict(pe_e=(-LAR, 0, -.24), pe_d=(LAR, 0, .20), rp_e=(4, 0, 0), rp_d=(-34, 0, 0), jo_e=(-.2, 0, -1), jo_d=(.45, 0, -1))      # perna esquerda na frente, base de luta
# ---------- parado e patrulha: cada guarda do seu jeito
def id_iara():                                         # mao na cintura, peso numa perna; varre a rota com os olhos e confirma com a cabeca
    a = P(P(N, **apoio('e', .7)), **quadril('d'), **solta('e', 3), cab=(0, 2, 0), face=SER); e = soma(a, tr=(8, 0, 0), cab=(30, 1, 2)); d = soma(a, tr=(-9, 0, 0), cab=(-32, 1, -2)); return [(0, a), (1.3, soma(a, cab=(2, 1, 0))), (2.1, e), (3.4, soma(e, cab=(5, 1, 0))), (4.4, d), (5.6, soma(d, cab=(-4, 0, 0))), (6.4, soma(a, cab=(0, 8, 0))), (6.8, a), (8, a)]
def id_sargento_bento():                               # maos no cinto, barriga para a frente; alisa a ponta do bigode
    a = P(P(N, **aberto(.05, 12)), **cinto('e', .24, -.02), **cinto('d', .24, -.02), tr=(0, -3, 0), cab=(0, 2, 0), face=SER); m = lambda x, y, g=0.: P(a, **mao('d', (x, QX[1]+y, QX[2]+.04), (-.62, .74, -.10), (-.45, -.15, .85), (1, -.7, .0), 46), tr=(3, -2, 0), cab=(-6, 3+g, 4)); return [(0, a), (1.4, soma(a, cab=(14, 0, 0))), (2.4, soma(a, cab=(-6, 2, 0))), (3.4, m(.40, -.13)), (4.0, m(.47, -.06, -3)), (4.5, m(.42, -.12)), (5.1, m(.49, -.04, -4)), (6.2, a), (6.9, soma(a, tr=(0, -4, 0), quad=(0, .004, 0), cab=(0, -4, 0))), (7.6, a), (8.5, a)]
def id_dario():                                        # atento: ajeita a aba do quepe e olha longe
    a = P(P(N, **aberto(.03, 8)), **solta('e', 4), **solta('d', 4), cab=(0, 2, 0), face=SER); b = P(a, **aba('d'), tr=(4, 2, 0), cab=(0, 9, 0)); v = soma(b, tr=(14, 0, 0), cab=(26, -8, 0)); return [(0, a), (1.2, soma(a, cab=(-18, 0, 0), tr=(-5, 0, 0))), (2.2, soma(a, cab=(-14, 1, 0), tr=(-4, 0, 0))), (3.3, b), (3.8, soma(b, cab=(0, 2, 0))), (4.7, v), (5.7, soma(v, cab=(6, 0, 0))), (6.8, a), (8, a)]
A_ = dict(ta=28, pa=.60, bal=.020, gin=1., sobe=.019, larg=0., pon=4, inc=3.5, tor=13, br=(26, 19), fora=0, curto=.03, dedos=24, cab=(0, 1, 0), fixo={}, face=SER, du=.62, ritmo=0)
E_ = {**A_, **dict(iara=dict(ta=30, pa=.62, bal=.016, sobe=.016, inc=2, tor=9, br=(20, 16), cab=(0, 2, 0)), sargento_bento=dict(ta=33, pa=.50, bal=.034, gin=1.4, inc=0, tor=8, br=(17, 13), fora=5, larg=.012, pon=12, dedos=36), dario=dict(ta=27, inc=4, tor=12))[QUEM]}
def balanco(n, a, b): return [(0, a)]+[(i, b if i % 2 else a) for i in range(1, n)]
# ---------- em servico
av1 = P(N, quad=(0, -.02, .02), cab=(24, -3, 0), tr=(8, -3, 0), face=dict(eyeWideLeft=.7, eyeWideRight=.7, browInnerUp=.4)); av2 = P(N, **FRENTE, quad=(-.01, -.12, -.05), rq=(6, 8, 0), tr=(10, 9, 0), cab=(0, 2, 0), **mira('d'), **aberta('e', .16, -.62, .02), face=FALA)
AVISTAR = [(0, N), (.16, av1), (.34, av1), (.58, av2), (.80, soma(av2, tr=(0, -2, 0))), (1.15, P(av2, face=FIRME)), (1.6, N)]
ab1 = P(N, quad=(.01, -.05, .05), rq=(-8, 2, 0), tr=(-10, -3, 0), pe_e=(-LAR, .04, -.06), **mao('d', (KS+.12, -.22, -.24), (.1, .9, -.3), (-.2, .3, -1), (1, -.6, .4), 30), face=BRAVO); ab2 = P(N, **FRENTE, quad=(-.01, -.10, -.06), rq=(8, 5, 0), tr=(12, 4, 0), cab=(0, 3, 0), ax_d=1., **mao('d', (KS-.08, .14, -1.10), (.03, 1, -.22), (0, -.2, -1), (.8, -.7, .2), 2, 8), **(cinto('e', .24, -.02) if GO else quadril('e')), face=FALA)
ABORDAR = [(0, N), (.24, ab1), (.44, ab2), (.60, soma(ab2, mp_d=(0, -.01, .03))), (1.0, P(ab2, face=FIRME)), (1.75, soma(P(ab2, face=FIRME), cab=(0, 3, 0))), (2.3, N)]
li = P(P(N, **apoio('d', .6)), rq=(0, 2, 0), tr=(-6, 4, 0), cab=(4, 5, 0), **mao('e', (KS-.06, -.40, -.74), (.12, .10, -1), (.05, 1, .15), (.5, -1, .3), 8, 3), **(cinto('d', .24, -.02) if GO else quadril('d')), face=dict(SER, jawOpen=.25, fala_E=.3)); l2 = P(soma(li, mp_e=(0, .05, -.03), tr=(-2, 2, 0), cab=(0, 4, 0)), face=dict(BRAVO, jawOpen=.2))
LICENCA = [(0, N), (.55, li), (1.05, P(li, face=SER)), (1.45, l2), (1.70, soma(li, mp_e=(0, -.02, 0))), (1.95, l2), (2.3, P(li, face=FIRME)), (3.0, P(li, face=FIRME)), (3.6, N)]
de1 = P(N, **FRENTE, quad=(.01, -.08, .02), rq=(16, 4, 0), tr=(20, 6, 0), cab=(-8, 6, 0), **mao('d', (.02, -.16, -.52), (-.85, .45, -.2), (0, -.3, 1), (.9, -.4, -.1), 30), **solta('e', -6), face=BRAVO); de2 = P(de1, quad=(-.01, -.12, -.03), rq=(-10, 3, 0), tr=(-14, -3, 0), cab=(6, 0, 0), **mao('d', (KS+.62, -.12, -.36), (.80, .10, -.55), (0, -.9, -.3), (.6, -.8, .5), 6, 8), **aberta('e', .12, -.60, .04), face=dict(BRAVO, jawOpen=.3)); de3 = P(de2, rq=(6, 7, 0), tr=(12, 7, 0), cab=(0, 3, 0), **mira('d'), **punho('e', .12, -.62, -.12), face=FALA)
DESAFIAR = [(0, N), (.36, de1), (.62, de2), (.86, de2), (1.12, de3), (1.30, soma(de3, tr=(0, -2, 0))), (1.95, P(de3, face=FIRME)), (2.5, N)]
bt = P(N, **FRENTE, quad=(0, -.13, 0), rq=(-14, 7, 0), tr=(-10, 8, 0), cab=(3, 3, 0), **aberta('e', .02, -.36, -.62), **punho('d', .14, -.52, -.22), face=BRAVO); bb = soma(bt, quad=(.012, -.035, -.012), tr=(3, 3, 0), mp_e=(0, -.03, -.02), mp_d=(0, -.03, .02)); BATALHA = [(0, bt), (.5, bb), (1., soma(bt, quad=(-.012, 0, 0), cab=(3, 0, 0))), (1.5, soma(bb, quad=(-.018, 0, 0))), (2., bt)]
at1 = P(bt, quad=(.01, -.09, .05), rq=(-18, -2, 0), tr=(-16, -8, 0), cab=(6, 6, 0), **mao('d', (KS+.12, .86, -.10), (-.05, 1, .15), (-.4, 0, -1), (.9, -.2, .3), 6, 4), face=dict(BRAVO, jawOpen=.2)); at2 = P(bt, quad=(-.01, -.19, -.10), rq=(12, 14, 0), tr=(18, 14, 0), cab=(0, 2, 0), pe_e=(-LAR, 0, -.32), ax_d=1., **mao('d', (KS-.06, .10, -1.30), (-.02, .08, -1), (-.55, -.8, -.1), (.8, -.7, .3), 3, 5), **mao('e', (KS+.22, -.52, .28), (.3, -.7, .5), (-.8, 0, -.3), (.8, .1, 1), 40), face=dict(BRAVO, jawOpen=.7, fala_A=.4))
ATACAR = [(0, bt), (.36, at1), (.50, at1), (.68, at2), (.86, soma(at2, tr=(0, -3, 0))), (1.25, P(at2, face=FIRME)), (1.75, bt)]
co = P(N, quad=(0, 0, 0), pe_e=(.035, 0, 0), pe_d=(-.035, 0, 0), rp_e=(16, 0, 0), rp_d=(-16, 0, 0), tr=(0, -4, 0), cab=(0, 0, 0), **aba('d', .30, .02), **solta('e', 0, -2), face=SER)
CONTINENCIA = [(0, N), (.42, co), (.56, soma(co, mp_d=(0, .012, 0))), (1.35, co), (1.62, P(co, **solta('d', 6))), (2.0, N)]
pr = P(P(N, **apoio('e', .3)), quad=(0, -.05, -.02), rq=(0, 6, 0), tr=(0, 8, 0), cab=(0, 0, 0), **aba('d', .34, -.10), **solta('e', 6, 4), face=dict(SER, eyeSquintLeft=.4, eyeSquintRight=.4)); pe = soma(pr, rq=(8, 0, 0), tr=(16, 0, 0), cab=(38, 2, 0)); pd_ = soma(pr, rq=(-8, 0, 0), tr=(-16, 0, 0), cab=(-38, 2, 0)); PROCURAR = [(0, pr), (.8, pe), (1.7, soma(pe, cab=(5, 2, 0))), (2.7, pd_), (3.6, soma(pd_, cab=(-5, 2, 0))), (4.4, pr)]
def vi_iara():                                         # braco cruza a capa para o lado e volta a mao na cintura, queixo erguido
    a = P(P(N, **apoio('d', .8)), **quadril('e'), **mao('d', (.05, -.22, -.50), (-.9, .4, -.1), (0, -.2, 1), (.9, -.5, -.1), 24), rq=(8, 0, 0), tr=(14, 2, 0), cab=(-6, 4, 0), face=SER); b = P(a, **mao('d', (KS+.58, -.26, -.16), (.85, -.10, -.40), (0, -.9, -.3), (.6, -.7, .6), 8, 6), rq=(-6, 0, 0), tr=(-10, -5, 0), cab=(4, -5, 0)); c = P(a, **quadril('d'), rq=(0, 0, 0), tr=(0, -5, 0), cab=(0, -5, -2), face=dict(mouthSmileLeft=.45, mouthSmileRight=.25, browDownLeft=.3, browDownRight=.3)); return [(0, N), (.45, a), (.78, b), (1.05, b), (1.55, c), (2.3, soma(c, cab=(0, 6, 0))), (2.6, c), (3.0, c)]
def vi_sargento_bento():                               # gargalhada com as maos na barriga
    a = P(P(N, **aberto(.06, 14)), **cinto('e', .20, .05), **cinto('d', .20, .05), tr=(0, -7, 0), cab=(0, -10, 0), face=dict(mouthSmileLeft=.8, mouthSmileRight=.8, jawOpen=.5, eyeSquintLeft=.7, eyeSquintRight=.7)); return [(0, N), (.55, a)]+[(.75+.18*i, soma(a, tr=(0, 5 if i % 2 else -2, 0), quad=(0, -.008 if i % 2 else 0, 0), cab=(0, 5 if i % 2 else -2, 0))) for i in range(9)]+[(2.6, P(a, tr=(0, -3, 0), cab=(0, 0, 0), face=dict(mouthSmileLeft=.6, mouthSmileRight=.6))), (3.2, P(a, tr=(0, -3, 0), cab=(0, 0, 0), face=dict(mouthSmileLeft=.6, mouthSmileRight=.6)))]
def vi_dario():                                        # punho fechado puxado para baixo, depois bate continencia curta
    a = P(N, quad=(0, -.04, 0), **mao('d', (KS+.12, .42, -.42), (-.15, 1, -.1), (-.3, 0, 1), (1, -.6, .1), 80), **solta('e', 6), tr=(-8, -6, 0), cab=(-4, -6, 0), face=dict(mouthSmileLeft=.7, mouthSmileRight=.7, jawOpen=.35)); b = P(P(a, **aberto(.05, 8)), **mao('d', (KS+.10, -.32, -.46), (-.15, .7, -.7), (-.5, .1, .8), (1, -.6, .4), 82), tr=(6, 10, 0), cab=(2, 4, 0)); b['quad'] = (0, -.11, 0); c = P(N, **aba('d', .30, .02), tr=(0, -4, 0), face=dict(mouthSmileLeft=.6, mouthSmileRight=.6)); return [(0, N), (.38, a), (.58, b), (.95, b), (1.55, c), (2.2, c), (2.7, P(N, face=dict(mouthSmileLeft=.4, mouthSmileRight=.4))), (3.0, P(N, face=dict(mouthSmileLeft=.4, mouthSmileRight=.4)))]
r1 = P(N, quad=(0, -.05, .07), rq=(-4, -4, 0), tr=(-6, -8, 0), cab=(-6, -8, 0), pe_d=(.05, 0, .16), rp_d=(-20, 6, 0), **aberta('e', .10, -.60, -.10), **aberta('d', .14, -.56, -.08), face=dict(eyeWideLeft=.6, eyeWideRight=.6, browInnerUp=.7, jawOpen=.3)); r2 = P(N, quad=(0, -.10 if not GO else -.07, .05), rq=(0, 16 if not GO else 10, 0), tr=(0, 20 if not GO else 12, 2), cab=(0, 26, 4), pe_d=(.05, 0, .16), rp_d=(-20, 0, 0), **solta('e', 10, 0, .02, 36), **(solta('d', 12, 0, .02, 74)), face=dict(eyeBlinkLeft=.6, eyeBlinkRight=.6, browInnerUp=.6, mouthFrownLeft=.7, mouthFrownRight=.7)); r3 = P(soma(r2, tr=(0, -4, 0), cab=(0, -5, 0)), face=dict(browInnerUp=.5, browDownLeft=.3, browDownRight=.3, mouthFrownLeft=.7, mouthFrownRight=.7))
DERROTA = [(0, N), (.22, r1), (.42, r1), (1.05, r2), (1.7, soma(r2, tr=(0, 2, 0))), (2.4, r3), (3.0, r3)]
CL = dict(idle=(faz(globals()['id_'+QUEM]()), dict(repete=True)))
_ta = (TA, PA, DU); TA, PA, DU = E_['ta'], E_['pa'], E_['du']; BXG = next((b for b in np.arange(0, .09, .006) if solta_pe(anda(b)[1]) < .0015), .09); CL['walk'] = (assenta(anda(BXG)), dict(repete=True, velocidade=round(float(PA*LP/(DU*TA/FPS)), 3), pisa=dict(esquerdo=0., direito=round(TA/FPS/2, 3)))); TA, PA, DU = _ta
CL.update(avistar=(faz(AVISTAR, 0), dict(ve=.16, aponta=.58)), procurar=(faz(PROCURAR), dict(repete=True)), abordar=(faz(ABORDAR, .5), dict(segura=[.44, 1.75], voz=.44)), pedir_licenca=(faz(LICENCA), dict(segura=[.55, 3.0], mao='leftHand')), desafiar=(faz(DESAFIAR, .4), dict(segura=[1.12, 1.95], voz=1.12)), batalha=(faz(BATALHA, 0), dict(repete=True)), atacar=(faz(ATACAR, 0), dict(ordem=.68, sai_de='batalha')), continencia=(faz(CONTINENCIA, .5), dict(segura=[.42, 1.35])), vitoria=(faz(globals()['vi_'+QUEM](), .6), dict(fica=True)), derrota=(faz(DERROTA), dict(fica=True)))
CLIPES.update(CL)
for n_, (ks_, ex_) in CL.items():
    al_ = max(1000*np.linalg.norm(r_[2][l+'Hand']-(r_[2]['chest']+r_[3]['chest']@(PEITO-P0['chest'])+r_[3]['chest']@v3(*q['mp_'+k])*AR)) for q in ks_[1] for r_ in (resolve(q),) for l, k in (('left', 'e'), ('right', 'd'))); print('GUARDA %-14s %.2fs pe fora %.1f mm  mao nao alcanca %.0f mm' % (n_, ks_[0][-1], solta_pe(ks_[1])*1000, al_))
NOVOS = tuple(CL)
