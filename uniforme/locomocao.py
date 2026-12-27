# trecho executado dentro do leve/animar.py (mesmas funcoes e medidas): andar, correr, pular, cair e aterrissar dos tamers de uniforme, no lugar dos de leve/.
# Tudo passa por curvas sem parada nas poses-chave: quadril primeiro, depois tronco, ombro, cotovelo e mao, cada um um pouco atrasado.
_J = 1. if not GORDO else .8
def rumo(t, y, x, m0=None, m1=None):
    """curva suave por poses-chave (t crescente); passa sem parar. m0, m1 = velocidade nas pontas"""
    t = np.array(t, float); y = np.array(y, float); y = y.reshape(len(t), -1); d = np.diff(y, axis=0)/np.diff(t)[:, None]; h = np.diff(t)[:, None]; m = np.zeros_like(y); m[1:-1] = (d[:-1]*h[1:]+d[1:]*h[:-1])/(h[1:]+h[:-1]); m[0] = 0 if m0 is None else m0; m[-1] = 0 if m1 is None else m1
    i = np.clip(np.searchsorted(t, x, 'right')-1, 0, len(t)-2); H = np.diff(t)[i]; u = ((np.asarray(x)-t[i])/H)[:, None]; H = H[:, None]; return (2*u**3-3*u*u+1)*y[i]+(u**3-2*u*u+u)*H*m[i]+(-2*u**3+3*u*u)*y[i+1]+(u**3-u*u)*H*m[i+1]
def macia(t, y, m0, m1):
    """como rumo, mas com aceleracao continua (spline cubica presa nas pontas)"""
    t = np.array(t, float); y = np.array(y, float); h = np.diff(t); d = np.diff(y, axis=0)/h[:, None]; n = len(t); A = np.eye(n); b = np.zeros_like(y); b[0], b[-1] = m0, m1
    for i in range(1, n-1): A[i, i-1:i+2] = h[i], 2*(h[i]+h[i-1]), h[i-1]; b[i] = 3*(h[i]*d[i-1]+h[i-1]*d[i])
    m = np.linalg.solve(A, b)
    def f(x): i = int(np.clip(np.searchsorted(t, x, 'right')-1, 0, n-2)); H = h[i]; u = (x-t[i])/H; return (2*u**3-3*u*u+1)*y[i]+(u**3-2*u*u+u)*H*m[i]+(-2*u**3+3*u*u)*y[i+1]+(u**3-u*u)*H*m[i+1]
    return f
def ciclo_pe(DC, ini, SC, bate, sai, u0, volta):
    """tornozelo (m) e inclinacao por fase: apoiado recua em velocidade constante; no ar segue as poses de volta = (fase do voo, tras em pernas, cima em pernas, inclinacao)"""
    def chao(u): g = bate*(1-smooth(u/.22)) if u < .22 else sai*((u-u0)/(1-u0))**2*(1.5-.5*(u-u0)/(1-u0)) if u > u0 else 0.; piv = CALC if g < 0 else BOLA; return np.r_[v3(0, 0, (ini+SC*u)*LP)+piv-rx(-g)@piv, g]
    e = .01; k = (1-DC)/DC; a, b = chao(1.), chao(0.); ma, mb = (a-chao(1-e))/e*k, (chao(e)-b)/e*k; t = [0.]+[v[0] for v in volta]+[1.]; y = [a]+[np.array([0, v[2]*LP, v[1]*LP, v[3]]) for v in volta]+[b]
    voo = macia(t, y, ma, mb)
    def f(p): p %= 1; r = chao(p/DC) if p < DC else voo((p-DC)/(1-DC)); return r[:3], r[3]
    f.chao, f.voo, f.DC, f.ini, f.SC = chao, voo, DC, ini, SC; return f
def braco_fk(q, k, s, t, c, tm, fora, dentro, dedos):    # t = braco para a frente, c = cotovelo, tm = giro da mao, em graus; fora = afasta o cotovelo, dentro = traz a mao para o meio
    t, c, tm = rad(t), rad(c), rad(tm); u = un(v3(s*fora, -math.cos(t), -math.sin(t))); fo = un(v3(-s*dentro, -math.cos(t+c), -math.sin(t+c))); m = un(v3(-s*dentro*.8, -math.cos(tm), -math.sin(tm)))
    q['mp_'+k] = tuple(v3(s*(KS+.03), 0, 0)+.52*u+.48*fo); q['md_'+k] = tuple(m); q['mn_'+k] = tuple(un(v3(-s, -.12, .10))); q['co_'+k] = (s*(.35+fora), -.5, 1); q['dedos_'+k] = dedos
def assenta2(qs, TC, DC):                                # encosta a sola no chao sem afundar
    for i, q in enumerate(qs):
        for _ in range(2):
            V = pele(*resolve(q)[:2])
            for l, k, d in (('left', 'e', 0.), ('right', 'd', .5)):
                y = V[de(l+'Foot', l+'Toes')][:, 1].min(); p = q['pe_'+k]; ap = ((i/TC+d) % 1) < DC-1e-9
                if ap or y < .003: q['pe_'+k] = (p[0], p[1]-(y if ap else y-.003)/LP, p[2])
    return qs
# -- andar: solto e confiante. f = 0: calcanhar esquerdo encosta
TA2, DA2, SA2 = 28, .60, (.80 if not GORDO else .70); _pa = ciclo_pe(DA2, -.45*SA2, SA2, -20, 42, .52, [(.22, .47*SA2, .185, 58), (.50, .02, .135, 30), (.76, -.44*SA2, .085, -10)])
def pose_anda(f, baixa):
        G_ = 1. if not GORDO else 1.35; q = P(N, quad=(-.022*G_*cs_(f-.30), -.024-baixa-.020*cs_(2*(f-.07)), .006*sn_(2*(f-.05))), rq=(-9*cs_(f-.01), 2.5+1.0*cs_(2*(f-.08)), 4.2*G_*cs_(f-.24)), tr=(20*cs_(f-.045), 1.5+2.2*cs_(2*(f-.13)), -6.5*G_*cs_(f-.27)), cab=(2.0*cs_(f-.10), 1.8*cs_(2*(f-.20)), 1.6*G_*cs_(f-.33)), face=dict(mouthSmileLeft=.22, mouthSmileRight=.22))
        for k, d, s in (('e', 0., -1), ('d', .5, 1)):
            z, g = _pa(f+d); q['pe_'+k] = tuple(z/LP-v3(s*(.022 if not GORDO else .008), 0, 0)); q['rp_'+k] = (-s*5, g, 0); a, a2, a3 = (-cs_(f+d-x) for x in (.03, .085, .13)); q['jo_'+k] = (s*.12, 0, -1)
            braco_fk(q, k, s, 1+(27 if a > 0 else 24)*a, 27+15*a2, 24+39*a3, .17+.05*a, .10+.16*a2, 26+6*a3)
        return q
def andar2(baixa): return [pose_anda((i % TA2)/TA2, baixa) for i in range(TA2+1)]
# -- correr: seis poses por passo, como no ciclo classico de corrida: contato (perna da frente esticada), baixo (.10), passagem (.25), alto (.35, perna de tras esticada, na ponta), voo e o outro contato (.5)
TC2, DC2, SC2 = 16, .375, (.91 if not GORDO else .80); _pc = ciclo_pe(DC2, -.46*SC2, SC2, -14, 62, .34, [(.16, .60*SC2, .285, 92), (.36, .36*SC2, .455*_J, 106), (.57, -.07, .43*_J, 72), (.75, -.46*SC2, .28*_J, 18), (.90, -.53*SC2, .095, -10)])
def pose_corre(f, baixa):
        B = .10; M = DC2/2; q = P(N, quad=(-.014*cs_(f-M), -.050-baixa-.042*cs_(2*(f-B)), -.02+.010*sn_(2*(f-B))), rq=(-14*_J*cs_(f+.01), 17+2.5*cs_(2*(f-B-.02)), 4.5*cs_(f-M)), tr=(32*_J*cs_(f-.025), 11+3.5*cs_(2*(f-B-.06)), -7*cs_(f-M-.04)), cab=(2.5*cs_(f-.08), 5+2.5*cs_(2*(f-B-.13)), 1.5*cs_(f-M-.10)), face=dict(browDownLeft=.30, browDownRight=.30, jawOpen=.16, mouthSmileLeft=.35, mouthSmileRight=.35))
        for k, d, s in (('e', 0., -1), ('d', .5, 1)):
            z, g = _pc(f+d); q['pe_'+k] = tuple(z/LP-v3(s*(.040 if not GORDO else .005), 0, 0)); q['rp_'+k] = (-s*3, g, 0); q['jo_'+k] = (s*.14, .2, -1); a, a2, a3 = (-cs_(f+d-x) for x in (.00, .045, .08)); t = -14+(52 if a > 0 else 58)*_J*a; c = 84+26*a2
            braco_fk(q, k, s, t, c, -14+55*_J*a2+84+36*a3, .30-.10*a, .20+.20*a2, 52+8*a3)
        return q
def correr2(baixa): return [pose_corre((i % TC2)/TC2, baixa) for i in range(TC2+1)]
def alcanca(fn, tol, mx=.13): return next((b for b in np.arange(0, mx, .004) if solta_pe(fn(b)) < tol), mx)
_ba, _bc = alcanca(andar2, .003), alcanca(correr2, .005); ANDA2, CORR2 = assenta2(andar2(_ba), TA2, DA2), assenta2(correr2(_bc), TC2, DC2); VA2, VC2 = SA2*LP/(DA2*TA2/FPS), SC2*LP/(DC2*TC2/FPS)
CLIPES['andar'] = ((np.arange(TA2+1)/FPS, ANDA2), dict(repete=True, velocidade=round(float(VA2), 3), pisa=dict(esquerdo=0., direito=round(TA2/FPS/2, 3))))
CLIPES['correr'] = ((np.arange(TC2+1)/FPS, CORR2), dict(repete=True, velocidade=round(float(VC2), 3), pisa=dict(esquerdo=0., direito=round(TC2/FPS/2, 3))))
# -- pular, cair, aterrissar: sai do chao em 5 quadros, joelho direito puxa, braco esquerdo sobe; no ar os bracos equilibram; na volta amortece, passa um pouco do ponto e assenta
SAI2, TOPO2, PE2 = 5/30, 17/30, 2/30
def pta(g): return (BOLA-rx(-g)@BOLA)/LP
def pe_(k, x, y, z, g): s = -1 if k == 'e' else 1; return {'pe_'+k: tuple(pta(max(g, 0))+v3(s*x, y, z)), 'rp_'+k: (-s*7, g, 0)}
def br_(q, **k):
    q = P(q)
    for a, v in k.items(): braco_fk(q, a, -1 if a == 'e' else 1, *v)
    return q
def mao_(k, p, d, n, co, dedos=16., abre=4.): s = -1 if k == 'e' else 1; m = lambda v: (s*v[0],)+tuple(v[1:]); return {'mp_'+k: m(p), 'md_'+k: m(d), 'mn_'+k: m(n), 'co_'+k: m(co), 'dedos_'+k: dedos, 'abre_'+k: abre}
_F1 = dict(browDownLeft=.6, browDownRight=.6, mouthPressLeft=.5, mouthPressRight=.5); _F2 = dict(browInnerUp=.35, eyeWideLeft=.35, eyeWideRight=.35, jawOpen=.30, mouthSmileLeft=.55, mouthSmileRight=.55); _JF = dict(jo_e=(-.22, 0, -1), jo_d=(.22, 0, -1))
def queda2(f):                                           # pedala devagar e os bracos giram em tempos diferentes, um alto e outro baixo
    s, c = sn_(f), cs_(f); s2 = sn_(f-.12); q = P(N, quad=(.008*s, .05+.008*sn_(2*f), 0), rq=(6*s, 13+2*c, 3.5*c), tr=(-13*s2-3, 3+3*sn_(f-.2), -8*cs_(f-.08)), cab=(5*sn_(f-.2), 13, 3*c), face=dict(browInnerUp=.5, eyeWideLeft=.6, eyeWideRight=.6, jawOpen=.32, mouthSmileLeft=.15, mouthSmileRight=.15), jo_e=(-.30, 0, -1), jo_d=(.42, .1, -1))
    q.update(pe_('d', .08, (.29+.06*s)*_J, -.19-.08*c, 14+12*s)); q.update(pe_('e', .06, .09-.06*s, .22-.07*c, 50-12*s))
    for k, d in (('e', .12), ('d', .55)):
        a, b = sn_(f+d), cs_(f+d); a2 = sn_(f+d-.09); q.update(mao_(k, (KS+.55-.06*a, .30+.26*a, -.10-.24*b), (.50-.12*a2, .75+.35*a2, -.30-.45*b), (.35, -.8, -.5), (.75, -1., .55), 16+8*a2, 9))
    return q
def pes2(q): v = pele(*resolve(q)[:2]); return [v[de(l+'Foot', l+'Toes')][:, 1].min() for l in ('left', 'right')]
def sobe_(q, d): return P(q, quad=(q['quad'][0], q['quad'][1]+d/LP, q['quad'][2]), **{c: (q[c][0], q[c][1]+d/LP, q[c][2]) for c in ('pe_e', 'pe_d')})
def quadros2(ks):
    x = np.arange(int(round(ks[-1][0]*FPS))+1)/FPS; t = [k[0] for k in ks]; o = [{} for _ in x]
    for c in BASE:
        if c == 'face': continue
        r = rumo(t, [np.atleast_1d(k[1][c]) for k in ks], x)
        for i in range(len(x)): o[i][c] = tuple(r[i]) if isinstance(ks[0][1][c], tuple) else float(r[i][0])
    fs = sorted({n for k in ks for n in k[1]['face']}); r = np.clip(rumo(t, [[k[1]['face'].get(n, 0) for n in fs] for k in ks], x), 0, 1)
    for i in range(len(x)): o[i]['face'] = dict(zip(fs, r[i]))
    return x, o
TQ2 = 26; _q2 = [queda2((i % TQ2)/TQ2) for i in range(TQ2+1)]; _mn = min(min(pes2(q)) for q in _q2); QUE2 = (np.arange(TQ2+1)/FPS, [sobe_(q, -_mn) for q in _q2]); k0 = QUE2[1][0]; g2 = .85 if GORDO else 1.
p1 = br_(P(N, quad=(.004, -.17*g2, .035), rq=(-3, 24, 0), tr=(4, 14, 0), cab=(0, 2, 0), face=_F1, **_JF), e=(-42, 34, -4, .22, .02, 36), d=(-50, 38, -8, .22, .02, 36))
p2 = br_(P(N, quad=(0, .15, -.06), rq=(9, 9, -2), tr=(-14, -2, 2), cab=(0, -9, 0), face=_F2, jo_e=(-.1, 0, -1), jo_d=(.2, .1, -1), **pe_('e', 0, 0, 0, 48), **pe_('d', .0, .22*g2, -.10, 30)), e=(52, 62, 120, .20, .15, 30), d=(-38, 60, 18, .35, .05, 36))
p3 = P(p2, quad=(0, .14, -.05), rq=(15, 6, -4), tr=(-26, -6, 5), cab=(2, -8, 0), jo_d=(.2, .3, -1), **pe_('e', .02, .10, .27, 72), **pe_('d', .02, .50*g2, -.27, 14)); p3.update(mao_('e', (KS+.10, .42, -.74), (.05, .92, -.38), (-.9, -.1, -.4), (.9, -.7, .3), 22)); p3.update(mao_('d', (KS+.52, -.36, .30), (.70, -.60, .10), (-.4, -.7, .4), (.6, .2, 1), 26))
p4 = P(p3, quad=(0, .11, -.03), rq=(11, 9, -1), tr=(-17, 2, 1), cab=(1, 0, 0), face=P(_F2, jawOpen=.22), **pe_('e', .03, .27, .29, 74), **pe_('d', .04, .46*g2, -.25, 12)); p4.update(mao_('e', (KS+.42, .44, -.42), (.60, .78, -.30), (-.2, -.6, -.8), (.7, -.8, .4), 16, 7)); p4.update(mao_('d', (KS+.64, .02, .12), (.92, .05, -.05), (0, -1, 0), (.4, -.5, .9), 18, 7))
PUL2 = quadros2([(0, N), (.095, p1), (SAI2, p2), (.29, p3), (.42, p4), (TOPO2, k0)])
_pou = {**pe_('d', .03, 0, -.13, 0), **pe_('e', .03, 0, .10, 20)}
r1 = P(k0, quad=(0, -.075, .0), rq=(0, 17, 0), tr=(-4, 12, 0), cab=(0, 12, 0), face=_F1, **_JF); r1.update(_pou); r1.update(mao_('e', (KS+.68, .16, -.20), (.85, .10, -.4), (.1, -1, -.2), (.4, -.7, .8), 14, 8)); r1.update(mao_('d', (KS+.68, .10, -.16), (.85, .05, -.4), (.1, -1, -.2), (.4, -.7, .8), 14, 8))
r2 = P(r1, quad=(0, -.315*g2, .035), rq=(-4, 34, 0), tr=(2, 22, 0), cab=(0, 6, 0), face=P(_F1, eyeSquintLeft=.6, eyeSquintRight=.6)); r2.update(mao_('e', (KS+.44, -.52, -.30), (.45, -.80, -.35), (-.2, -.7, .3), (.9, -.1, .7), 24, 5)); r2.update(mao_('d', (KS+.48, -.50, -.14), (.50, -.80, -.20), (-.2, -.7, .3), (.9, -.1, .7), 24, 5))
r3 = br_(P(r2, quad=(0, -.24*g2, .03), rq=(-4, 28, 0), tr=(3, 20, 0), cab=(0, 6, 0), face=_F1), e=(-30, 26, -10, .30, .02, 28), d=(-36, 28, -14, .30, .02, 28))
r4 = br_(P(N, quad=(.010, -.040, .0), rq=(-1, 6, 1), tr=(2, 2, -1), cab=(0, -3, 0), face=dict(mouthSmileLeft=.45, mouthSmileRight=.45), jo_e=(-.18, 0, -1), jo_d=(.2, 0, -1), **pe_('d', .03, 0, -.13, 0), **pe_('e', .02, .045, .05, 30)), e=(13, 30, 36, .20, .06, 24), d=(9, 28, 32, .20, .06, 24))
r5 = br_(P(N, quad=(-.012, -.012, 0), rq=(0, 0, -1), tr=(0, -3, 1), cab=(0, -2, 0), face=dict(mouthSmileLeft=.35, mouthSmileRight=.35), **pe_('d', .01, .035, -.05, 6)), e=(4, 20, 20, .16, .06, 18), d=(2, 20, 18, .16, .06, 18))
ATE2 = quadros2([(0, k0), (PE2, r1), (.165, r2), (.265, r3), (.43, r4), (.57, r5), (.80, N)])
APO = dict(pul=dict(e=(0, SAI2), d=(0, .10)), ate=dict(e=[(PE2, .33), (.52, 9)], d=[(PE2, .45), (.66, 9)]))
def chao_(x, qs, ap):
    """pes apoiados encostam a sola; no ar nunca furam o chao; perna sem alcance baixa o quadril"""
    e = lambda q: max(np.linalg.norm(J[l+'Foot']-(P0[l+'Foot']+v3(*q['pe_'+k])*LP)) for J in (resolve(q)[2],) for l, k in (('left', 'e'), ('right', 'd'))); fo = e(N)
    for _ in range(3):
        ds = np.zeros(len(x))
        for i, q in enumerate(qs):
            if q['quad'][1] > .2: continue
            for _ in range(8):
                h = e(q)-fo
                if h < .001: break
                z = q['quad']; q['quad'] = (z[0], z[1]-1.05*h/LP, z[2])
        for i, (t, q) in enumerate(zip(x, qs)):
            if i in (0, len(x)-1) and ap is not APO['pul']: continue
            if i == 0: continue
            for k, y in zip('ed', pes2(q)):
                iv = ap[k] if isinstance(ap[k], list) else [ap[k]]; c = any(a-1e-6 <= t <= b+1e-6 for a, b in iv); p = q['pe_'+k]
                if c or (y < 0 and ap is not APO['pul']) or (y < 0 and t < TOPO2-1e-6): q['pe_'+k] = (p[0], p[1]-y/LP, p[2])
chao_(*PUL2, APO['pul']); chao_(*ATE2, APO['ate']); PUL2[1][-1] = P(k0); ATE2[1][0] = P(k0); ALT2 = 1.15*LP
CLIPES.update(pular=(PUL2, dict(sai=round(SAI2, 4), topo=round(TOPO2, 4), altura=[round(float(ALT2*(1-((min(max(t, SAI2), TOPO2)-TOPO2)/(TOPO2-SAI2))**2)), 4) for t in PUL2[0]])), cair=(QUE2, dict(repete=True)), aterrissar=(ATE2, dict(pisa=round(PE2, 4))))
# -- transicoes: o pe que pisa fica preso no mundo enquanto a velocidade muda; avanco = quanto a origem andou (m) em cada quadro. Comecam e terminam na fase 0 (calcanhar esquerdo encostando) do ciclo de que saem e em que entram
smo = lambda x: float(np.clip(x, 0, 1)**2*(3-2*np.clip(x, 0, 1)))
def mista(a, b, w):
    if w <= 0: return P(a)
    if w >= 1: return P(b)
    q = {c: (tuple(np.array(a[c], float)*(1-w)+np.array(b[c], float)*w) if isinstance(a[c], tuple) else a[c]*(1-w)+b[c]*w) for c in BASE if c != 'face'}; q['face'] = {n: a['face'].get(n, 0)*(1-w)+b['face'].get(n, 0)*w for n in {*a['face'], *b['face']}}; return q
_xl = lambda k, w: (-1 if k == 'd' else 1)*((.022 if not GORDO else .008)*(1-w)+(.040 if not GORDO else .005)*w)
def passa(nome, NF, f0, f1, r0, r1, v0, v1, w, pose, ini, fim, frente=lambda u: 0., curto=lambda u: 1., prende=None):
    """NF quadros; fase f0 -> f1 com ritmo r0 -> r1 (ciclos/s); velocidade v0 -> v1; w(u) = 0 andar, 1 correr; pose(u, f) = corpo; ini, fim = poses exatas das pontas; prende = pe que tem de acabar no lugar do ciclo seguinte"""
    S = 12; n = NF*S; T = NF/FPS; h = T/n; u = np.arange(n+1)/n; g = np.array([smo(x) for x in u]); sn = np.sin(np.pi*u)**2; ig = lambda y: np.r_[0, np.cumsum((y[1:]+y[:-1])/2*h)]
    r = r0+(r1-r0)*g; r = r+sn*((f1-f0)-ig(r)[-1])/ig(sn)[-1]; F = f0+ig(r); F[-1] = f1; vb = v0+(v1-v0)*g
    def corre(am, grava=False):
        X = ig(np.maximum(vb+am*sn, 0)); pes_t = {}
        for k, d, l in (('e', 0., 'left'), ('d', .5, 'right')):
            q0 = v3(*ini['pe_'+k])*LP-v3(_xl(k, w(0)), 0, 0)*LP; pp = (f0+d) % 1; o = []; solto_ = None
            def alvo(p, x):                            # pe do ciclo misturado nesta fase
                W = w(x); c = curto(x); D = _pa.DC*(1-W)+_pc.DC*W; z = []
                for fn in (_pa, _pc): z.append(fn.chao(min(p/D, 1)) if p < D else fn.voo((p-D)/(1-D)))
                m = z[0]*(1-W)+z[1]*W; m = m*[1, 1, c, 1]; return m, p < D
            def preso(zc, x): W = w(x); uu = [np.clip((zc/LP-fn.ini)/fn.SC, 0, 1) for fn in (_pa, _pc)]; b = _pa.chao(uu[0])*(1-W)+_pc.chao(uu[1])*W; zz = (_pa.ini+_pa.SC*uu[0])*(1-W)+(_pc.ini+_pc.SC*uu[1])*W; return np.array([b[0], b[1], zc+(b[2]-zz*LP), b[3]])
            el = np.zeros(4); a, ap = alvo(pp, 0.); q0 = np.r_[q0, ini['rp_'+k][1]]; err = q0-a; ie = 0; mundo = q0[2] if ap else None
            if ap: mundo = q0[2]-(preso(q0[2], 0.)[2]-q0[2])
            ant = pp
            for i in range(n+1):
                p = (F[i]+d) % 1; x = u[i]
                if i == n and p > .999: p = 0.
                a, ap = alvo(p, x)
                if ap and mundo is None and p < .5:    # encostou agora: acha o ponto do chao que da a mesma posicao do fim do voo
                    zc = a[2]
                    for _ in range(6): zc += a[2]-preso(zc, x)[2]
                    mundo = zc-X[i]; el = a-preso(zc, x); ie = i; err = np.zeros(4)
                if ap:
                    b = preso(mundo+X[i], x); b = b+el*[1, 1, 0, 1]*(1-smo((i-ie)*h/.10))
                    if ie == 0 and i: b = b+np.array([err[0], err0[1], 0, err0[3]])*(1-smo((i-ie)/(.45*n)))
                    if i == 0: err0 = q0-b; b = q0.copy()
                    ult = b
                else:
                    if mundo is not None: err = ult-a; ie = i; mundo = None
                    D = _pa.DC*(1-w(x))+_pc.DC*w(x); b = a+err*(1-smo((i-ie)*h/max(.04, (1-D)/r[i]*.85)))
                if i % S == 0: o.append(b.copy())
            pes_t[k] = o
        return X, pes_t
    am = 0.
    if prende:
        al = fim['pe_'+prende][2]*LP; e = lambda q: corre(q)[1][prende][-1][2]-al; a0, a1 = 0., .3; e0, e1 = e(a0), e(a1)
        for _ in range(12):
            if abs(e1) < 1e-4 or abs(e1-e0) < 1e-9: break
            a0, a1, e0 = a1, float(np.clip(a1-e1*(a1-a0)/(e1-e0), -2, 6)), e1; e1 = e(a1)
        am = a1
    X, pes_t = corre(am); qs = []
    for i in range(NF+1):
        x = i/NF; q = pose(x, float(F[i*S])); W = w(x)
        for k in 'ed': b = pes_t[k][i]; q['pe_'+k] = tuple(b[:3]/LP+v3(_xl(k, W), 0, 0)); q['rp_'+k] = (q['rp_'+k][0], float(b[3]), 0)
        a = q['rq']; q['rq'] = (a[0], a[1]+frente(x), a[2]); qs.append(q)
    fe = [fim['pe_'+k][j]-qs[-1]['pe_'+k][j] for k in 'ed' for j in range(3)]; ge = [fim['rp_'+k][1]-qs[-1]['rp_'+k][1] for k in 'ed']; print('   ', nome, 'ajuste final do pe (mm)', np.round(np.array(fe)*LP*1000).astype(int).tolist(), 'graus', np.round(ge).astype(int).tolist(), 'avanco %.2f m' % X[-1], 'v extra %.2f' % am)
    for i, q in enumerate(qs):
        c = smo((i-(NF-5))/5)
        for j, k in enumerate('ed'): q['pe_'+k] = tuple(np.array(q['pe_'+k])+c*np.array(fe[3*j:3*j+3])); q['rp_'+k] = (q['rp_'+k][0], q['rp_'+k][1]+c*ge[j], 0)
    qs[0], qs[-1] = P(ini), P(fim); return qs, X[::S]
def firma(qs):
    """sola nao fura o chao; perna sem alcance baixa o quadril, sem degrau"""
    e = lambda q: max(np.linalg.norm(J[l+'Foot']-(P0[l+'Foot']+v3(*q['pe_'+k])*LP)) for J in (resolve(q)[2],) for l, k in (('left', 'e'), ('right', 'd')))
    for _ in range(2):
        d = np.zeros(len(qs))
        for i, q in enumerate(qs):
            if i in (0, len(qs)-1): continue
            for k, y in zip('ed', pes2(q)):
                p = q['pe_'+k]
                if y < 0 or (y < .012 and p[1] < .10): q['pe_'+k] = (p[0], p[1]-y/LP, p[2])
            z = P(q)
            for _ in range(10):
                h = e(z)
                if h < .004: break
                d[i] += h/LP; z['quad'] = (q['quad'][0], q['quad'][1]-d[i], q['quad'][2])
        m = np.maximum(d, np.maximum(np.r_[0, d[:-1]], np.r_[d[1:], 0])*.6); m[0] = m[-1] = 0
        for q, x in zip(qs, m): q['quad'] = (q['quad'][0], q['quad'][1]-x, q['quad'][2])
    return qs
def poe_t(nome, qs, X, de_, para, **k):
    X = np.asarray(X, float); CLIPES[nome] = ((np.arange(len(qs))/FPS, firma(qs)), dict(avanco=[round(float(a), 4) for a in X], distancia=round(float(X[-1]), 3), de=de_, para=para, **k))
ra, rc = FPS/TA2, FPS/TC2; anda_, corre_ = (lambda f: pose_anda(f % 1, _ba)), (lambda f: pose_corre(f % 1, _bc)); A0, C0_ = ANDA2[0], CORR2[0]
sobe1 = lambda a, b: (lambda x: smo((x-a)/(b-a)))
poe_t('parado_andar', *passa('parado_andar', 15, .52, 1., .55*ra, ra, 0., VA2, lambda x: 0., lambda x, f: mista(N, anda_(f), smo(x/.75)), N, A0, lambda x: 4*math.sin(math.pi*x)**2, prende='d'), 'espera', 'andar')
poe_t('andar_parado', *passa('andar_parado', 17, 0., .5, ra, .55*ra, VA2, 0., lambda x: 0., lambda x, f: mista(anda_(f), N, smo((x-.12)/.88)), A0, N, lambda x: -4*math.sin(math.pi*x)**2, curto=lambda x: 1-sobe1(.25, .95)(x), prende='e'), 'andar', 'espera')
poe_t('andar_correr', *passa('andar_correr', 22, 0., 1., ra, rc, VA2, VC2, sobe1(.05, .85), lambda x, f: mista(anda_(f), corre_(f), sobe1(.05, .85)(x)), A0, C0_, lambda x: 7*math.sin(math.pi*x)**2), 'andar', 'correr')
poe_t('correr_andar', *passa('correr_andar', 24, 0., 1., rc, ra, VC2, VA2, lambda x: 1-sobe1(.05, .85)(x), lambda x, f: mista(corre_(f), anda_(f), sobe1(.05, .85)(x)), C0_, A0, lambda x: -9*math.sin(math.pi*x)**2, prende='d'), 'correr', 'andar')
poe_t('parado_correr', *passa('parado_correr', 24, .55, 2., 1.25*rc, rc, 0., VC2, lambda x: .55+.45*smo(x/.6), lambda x, f: mista(N, corre_(f), smo(x/.32)), N, C0_, lambda x: 11*math.sin(math.pi*min(1, x/.9))**2*(1-.3*x), curto=lambda x: .55+.45*smo(x/.75)), 'espera', 'correr')
# -- frear: pe direito vai a frente e segura, corpo para tras, quadril baixo; o peso passa um pouco do ponto, a perna de tras fecha e ele assenta
def frear():
    k = SC2/.91; XF = 1.32*k; TF = .72; e_ = VC2*TF/(XF*LP)-1; NF = 32; x = np.arange(NF+1)/FPS; X = XF*(1-(1-np.clip(x/TF, 0, 1))**(e_+1)); Xt = lambda t: float(np.interp(t, x, X)); b0 = C0_; zl = b0['pe_e'][2]-float((CALC-rx(-b0['rp_e'][1])@CALC)[2])/LP; plant = 7/30; zr = -.50*k-Xt(plant); fim_e = -XF; gz = lambda z, t: z+Xt(t)
    def pose(qd, rq, tr, cab, be, bd, f=None, **kk): return br_(P(N, quad=qd, rq=rq, tr=tr, cab=cab, face=f or _F1, jo_e=(-.18, .1, -1), jo_d=(.24, .1, -1), **kk), e=be, d=bd)
    ks = [(0, b0),
          (.10, pose((-.01, -.13, .02), (-4, 9, 2), (10, 8, -4), (0, 3, 1), (-6, 72, 60, .30, .15, 48), (-12, 74, 58, .34, .15, 48))),
          (plant, pose((0, -.13, .13), (15, -9, 2), (-22, 7, 2), (0, 7, 0), (34, 62, 88, .42, .05, 30), (-44, 50, 4, .46, .02, 32))),
          (.37, pose((.012, -.225*g2, .185), (12, -7, 3), (-14, 21, 0), (0, 4, 0), (46, 46, 84, .50, .02, 22), (-16, 48, 34, .52, .02, 26))),
          (.52, pose((.012, -.15*g2, .12), (7, 4, 2), (-8, 17, 0), (0, 2, 0), (30, 40, 62, .40, .02, 22), (10, 42, 50, .42, .02, 24))),
          (.70, pose((.004, -.030, .0), (1, 7, 1), (-2, 5, -1), (0, -1, 0), (-10, 26, 14, .24, .04, 24), (-12, 28, 14, .26, .04, 24), dict(mouthSmileLeft=.3, mouthSmileRight=.3))),
          (.87, pose((-.006, -.012, .0), (0, 1, 0), (0, -1.5, 0), (0, -1, 0), (6, 20, 20, .17, .06, 18), (4, 20, 18, .17, .06, 18), dict(mouthSmileLeft=.25, mouthSmileRight=.25))),
          (NF/30, N)]
    _, qs = quadros2(ks); L0 = np.array(b0['pe_e']); R0_ = np.array(b0['pe_d']); gl, gr = b0['rp_e'][1], b0['rp_d'][1]; sol = .27; ch = .62
    zs = _pc.chao(1.)[2]/LP
    for i, (t, q) in enumerate(zip(x, qs)):
        # esquerdo: preso onde pisou ate sol, depois fecha ao lado do direito
        z = gz(zl, t); g = max(gl*(1-smo(t/.07)), 0)+min(gl, 0)*(1-smo(t/.07))+52*smo((t-.10)/(sol-.10))
        if t <= sol: xyz = v3(L0[0], 0, z)+(pta(g) if g > 0 else (CALC-rx(-g)@CALC)/LP)
        else:
            m = zl+Xt(sol); a = v3(L0[0], 0, m)+pta(52); r = float(rumo([sol, ch], [[0], [1]], [min(t, ch)], (Xt(sol+.01)-Xt(sol-.01))/.02/(-m if abs(m) > .05 else 1)*0, 0)[0][0]); xyz = a*(1-r)+v3(0, 0, fim_e+Xt(t))*r; xyz[1] = float(rumo([sol, sol+.10, ch], [[a[1]], [.17], [0]], [min(t, ch)])[0][0]); g = float(rumo([sol, sol+.09, ch-.08, ch], [[52], [58], [6], [0]], [min(t, ch)], 60, 0)[0][0])
        q['pe_e'] = tuple(xyz); q['rp_e'] = (q['rp_e'][0], g, 0)
        # direito: vem de tras, estica a frente, bate o calcanhar e fica
        if t < plant: c = rumo([0, .08, .16, plant], [np.r_[R0_, gr], [.05, .40*_J, .26*k, 74], [.06, .24*_J, -.33*k, 14], np.r_[v3(.05, 0, -.50*k)+(CALC-rx(18)@CALC)/LP, -18]], [t], (np.r_[np.array(CORR2[1]['pe_d'])-R0_, CORR2[1]['rp_d'][1]-gr])*FPS, [0, -1.0, 1.2, 0])[0]; xyz, g = c[:3], float(c[3])
        else: g = -18*(1-smo((t-plant)/.09)); xyz = v3(.05*(1-smo((t-.5)/.4)), 0, gz(zr, t))+(CALC-rx(-g)@CALC)/LP
        q['pe_d'] = tuple(xyz); q['rp_d'] = (q['rp_d'][0], g, 0)
    r = qs[-1]['pe_d'][2]
    for t, q in zip(x, qs):                            # os ultimos centimetros: um passinho leve do direito
        c = smo((t-.66)/.24); p = q['pe_d']; q['pe_d'] = (p[0], p[1]+(.022*math.sin(math.pi*np.clip((t-.66)/.24, 0, 1)) if abs(r) > .01 else 0), p[2]-r*c)
    qs[0], qs[-1] = P(b0), P(N); return qs, X*LP
poe_t('frear', *frear(), 'correr', 'espera')
print('LOCO andar baixa %.3f %.2f m/s pe %.1f mm | correr baixa %.3f %.2f m/s pe %.1f mm' % (_ba, VA2, 1000*solta_pe(ANDA2), _bc, VC2, 1000*solta_pe(CORR2)))
