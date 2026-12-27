# trecho executado dentro do leve/animar.py (mesmas funcoes e medidas): os quatro clipes de tirar foto. CAMJ = medidas de camera.py (como a camera pende, olho, maos e dedos)
CJ = json.load(open(CAMJ)); _a = lambda x: np.array(x, float); CR0, CT0, OLHO_, OCU = _a(CJ['R']), _a(CJ['T']), _a(CJ['olho']), _a(CJ['ocular']); MAOS_ = {k: CJ['maos'][l] for l, k in (('left', 'e'), ('right', 'd'))}
_resolve = resolve
def dedos_foto(loc, l, m, aperta=0.):                  # leva os dedos da pose solta para a pegada, com peso m; aperta = indicador no disparador
    if m <= 0: return
    s = 1 if l == 'left' else -1; D = MAOS_['e' if l == 'left' else 'd']['dedos']
    for n_ in ('Index', 'Middle', 'Ring', 'Little'):
        x, y, z, ab = D[n_]; k = aperta if n_ == 'Index' else 0.
        for j, R in (('Proximal', ry(-s*ab)@rz(s*(x+5*k))), ('Intermediate', rz(s*(y+7*k))), ('Distal', rz(s*(z+5*k)))): i = HB[l+n_+j]; loc[i] = meio(loc[i], R, m)
    for j, q in zip(('Proximal', 'Intermediate', 'Distal'), D['Thumb']): x, y, z, w = q; R = np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]]); i = HB[l+'Thumb'+j]; loc[i] = meio(loc[i], R, m)
def resolve(q):
    r = _resolve(q)
    for l, k in (('left', 'e'), ('right', 'd')): dedos_foto(r[0], l, q.get('garra_'+k, 0.), q.get('aperta', 0.) if k == 'd' else 0.)
    return r
FR_ = 1.15 if GORDO else 1.
# mirando: pe esquerdo a frente, tronco um pouco virado para a direita, a camera no olho esquerdo e o direito fechado
MIRA = P(N, quad=(.005, -.034, -.012), rq=(-12, 2, 0), tr=(-4, 5, 0), cab=(-25, 2, 12), pe_e=(-.01, 0, -.17), pe_d=(.05, 0, .13), rp_e=(4, 0, 0), rp_d=(-26, 0, 0), jo_e=(-.15, 0, -1), jo_d=(.35, 0, -1))
F_MIRA = dict(eyeBlinkRight=1., eyeSquintRight=.8, eyeLookOutLeft=.6, browDownRight=.65, cheekSquintRight=.5, browDownLeft=.35, mouthSmileLeft=.5, mouthSmileRight=.8, jawOpen=.6)
F_CLIC = dict(F_MIRA, jawOpen=.85, mouthSmileLeft=1., mouthSmileRight=1., browDownLeft=.1)
F_OLHA = dict(mouthSmileLeft=.45, mouthSmileRight=.45, browInnerUp=.15)
mistura = lambda a, b, t: {n: a.get(n, 0)*(1-t)+b.get(n, 0)*t for n in {*a, *b}}
def quadro_foto(b, w, md, me, resp=0., aperta=0., tranco_=0., arco=.055):
    """b: pose do corpo; w: 0 = camera no peito, 1 = no olho; md, me: quanto cada mao esta na camera; resp: respiracao (-1 a 1); tranco_: recuo do clique"""
    q = P(b); r = q['tr']; q['tr'] = (r[0], r[1]-1.1*resp, r[2]); c = q['cab']; q['cab'] = (c[0], c[1]-.5*resp-1.2*tranco_, c[2]); q.update(ch_e=0., ch_d=0.)
    _, _, J, W = _resolve(q); Hr, Hp = W['chest']@CR0, J['chest']+W['chest']@CT0; Ar = gira((.0, .35*resp-1.2*tranco_, 0)); olho = J['head']+W['head']@OLHO_; Ap = olho+v3(0, 0, -.004-.004*tranco_)-Ar@OCU
    R = meio(Hr, Ar, w); p = Hp*(1-w)+Ap*w+v3(0, -.01, -arco*FR_)*math.sin(math.pi*min(1, max(0, w)))**1.2
    for k, l, m, co, cp in (('d', 'right', md, (.95, -1, .05), (1, -.25, 1.1)), ('e', 'left', me, (-.62, -1, -.05), (-.8, -.7, .5))):       # cotovelo: com a camera no olho e com ela no peito
        co = tuple(v3(*cp)*(1-w)+v3(*co)*w)
        g = MAOS_[k]; s = 1 if l == 'left' else -1; d, n = R@_a(g['d']), R@_a(g['n']); a = p+R@_a(g['punho']); Rn = base(W['chest']@v3(*q['md_'+k]), W['chest']@v3(*q['mn_'+k])); Rm = meio(Rn, base(d, n), m); C = J['chest']+W['chest']@(PEITO-P0['chest']); livre = C+W['chest']@v3(*q['mp_'+k])*AR
        x = livre*(1-m)+a*m+v3(-s*.05, -.01, -.035)*math.sin(math.pi*m)       # a mao vem por fora e pela frente, sem raspar no casaco
        q.update({'ch_'+k: 1., 'mc_'+k: tuple(x/LP), 'md_'+k: tuple(Rm[:, 0]), 'mn_'+k: tuple(Rm[:, 1]), 'co_'+k: tuple(v3(*N['co_'+k])*(1-m)+v3(*co)*m), 'garra_'+k: smooth(m*1.6-.6)})
    q['aperta'] = aperta; return q
def pes_foto(x, qs, lev):                              # um pe de cada vez; a sola encosta no chao
    for i, q in enumerate(qs):
        for _ in range(2):
            v = pele(*resolve(q)[:2])
            for l, k in (('left', 'e'), ('right', 'd')): y = v[de(l+'Foot', l+'Toes')][:, 1].min(); p = q['pe_'+k]; q['pe_'+k] = (p[0], p[1]-(y-lev[i][k])/LP, p[2])
def corpo_foto(u, pe, pd, olha=0.):                    # u: quanto o corpo ja esta na pose de mirar; olha: baixa a cabeca para a camera
    q = {c: (N[c] if c == 'face' else tuple(np.array(N[c])*(1-u)+np.array(MIRA[c])*u) if isinstance(N[c], tuple) else N[c]*(1-u)+MIRA[c]*u) for c in BASE}
    for k, e in (('e', pe), ('d', pd)): q['pe_'+k] = tuple(np.array(N['pe_'+k])*(1-e)+np.array(MIRA['pe_'+k])*e); q['rp_'+k] = tuple(np.array(N['rp_'+k])*(1-e)+np.array(MIRA['rp_'+k])*e)
    c = q['cab']; q['cab'] = (c[0], c[1]+15*olha, c[2]); return q, {k: 4*e*(1-e)*.04*LP for k, e in (('e', pe), ('d', pd))}
rampa = lambda t, a, b: smooth((t-a)/(b-a)); PEGA, NO_OLHO, CLIQUE, SOLTA_ = 10/30, 24/30, 5/30, 21/30
def levar():
    x = np.arange(31)/FPS; o = []; lv = []
    for t in x:
        w = rampa(t, PEGA, NO_OLHO+.02); w = w+.018*math.sin(math.pi*min(1, max(0, (t-NO_OLHO+.02)/.18)))*0; b, l = corpo_foto(rampa(t, .12, .84), rampa(t, .16, .46), rampa(t, .44, .72), rampa(t, .02, .26)*(1-rampa(t, .38, .70))); f = rampa(t, .58, .80); q = quadro_foto(b, w, rampa(t, 0, PEGA), rampa(t, .22, .66)); q['face'] = mistura(mistura({}, F_OLHA, rampa(t, .05, .3)), F_MIRA, f); o.append(q); lv.append(l)
    pes_foto(x, o, lv); return x, o
def mirar():                                           # 3,2 s: uma respiracao e um balanco pequeno de quem segura peso
    n = 96; x = np.arange(n+1)/FPS; o = []
    for i in range(n+1):
        f = (i % n)/n; b, l = corpo_foto(1., 1., 1.); z = b['quad']; b['quad'] = (z[0]+.0035*sn_(f), z[1]-.0022*(1-cs_(f)), z[2]); r = b['rq']; b['rq'] = (r[0]+.5*sn_(f), r[1], r[2]+.3*sn_(f)); q = quadro_foto(b, 1., 1., 1., resp=sn_(f)*.5+(1-cs_(f))*.45, aperta=.25*(1-cs_(f))/2); q['face'] = dict(F_MIRA, jawOpen=.6-.06*(1-cs_(f))); o.append(q)
    pes_foto(x, o, [dict(e=0., d=0.)]*(n+1)); return x, o
def clicar():
    x = np.arange(19)/FPS; o = []
    for t in x:
        ap = rampa(t, .02, CLIQUE)*(1-rampa(t, CLIQUE+.07, CLIQUE+.24)); tr_ = rampa(t, CLIQUE-.02, CLIQUE+.05)*(1-rampa(t, CLIQUE+.05, CLIQUE+.30)); al = rampa(t, CLIQUE, CLIQUE+.10)*(1-rampa(t, .40, .60)); b, l = corpo_foto(1., 1., 1.); z = b['quad']; b['quad'] = (z[0], z[1]-.006*ap+.004*al, z[2]); q = quadro_foto(b, 1., 1., 1., aperta=ap, tranco_=tr_); q['face'] = mistura(dict(F_MIRA, eyeSquintLeft=.4*ap), F_CLIC, al); o.append(q)
    pes_foto(x, o, [dict(e=0., d=0.)]*len(x)); return x, o
def baixar():
    x = np.arange(40)/FPS; o = []; lv = []
    for t in x:
        w = 1-rampa(t, .10, SOLTA_-.04); u = 1-rampa(t, .12, 1.02); b, l = corpo_foto(u, 1-rampa(t, .66, .98), 1-rampa(t, .30, .62), rampa(t, .22, .50)*(1-rampa(t, .74, 1.12))); f = rampa(t, .04, .22); q = quadro_foto(b, w, 1-rampa(t, SOLTA_, 1.16), 1-rampa(t, .26, .74)); q['face'] = mistura(mistura(F_MIRA, dict(F_OLHA, mouthSmileLeft=.8, mouthSmileRight=.8), f), {}, rampa(t, .85, 1.2)); o.append(q); lv.append(l)
    pes_foto(x, o, lv); return x, o
_dv = lambda qs: max(np.linalg.norm(resolve(q)[2][l+'Hand']-v3(*q['mc_'+k])*LP) for q in qs for l, k in (('left', 'e'), ('right', 'd')))
FOTO = dict(foto_levar=(levar(), dict(pega=round(PEGA, 4), no_olho=round(NO_OLHO, 4), mao='rightHand', depois='foto_mirar')), foto_mirar=(mirar(), dict(repete=True, mao='rightHand')), foto_clicar=(clicar(), dict(clique=round(CLIQUE, 4), mao='rightHand', depois='foto_mirar')), foto_baixar=(baixar(), dict(solta=round(SOLTA_, 4), mao='rightHand', depois='espera')))
for _n, (_k, _) in FOTO.items(): print('%-12s mao fora do lugar ate %.1f mm' % (_n, 1000*_dv(_k[1])))
CLIPES.update(FOTO)
