# trecho executado dentro do leve/animar.py, depois de locomocao.py ate chao_ (rumo, quadros): clipes de luta com espada, escudo e arco. ENC = encaixe.json do tamer; EIXO = vrm.EIX
# Maos em eixos do mundo, a partir do meio dos ombros (em bracos). la = rumo da lamina (ou do topo do arco); a mao gira sozinha para o cabo ficar firme no punho.
_a = lambda x: np.array(x, float); PG = {'d': _a(ENC['espada']['posicao']), 'e': _a(ENC['arco']['posicao'])}; HY = .055      # HY = altura da flecha acima da pega
BASE.update(la_d=(0, 1, 0), la_e=(0, 1, 0), lw_d=0., lw_e=0., garra_d=0., garra_e=0., fio=0., puxa=0., mira=0., firme=0., gancho=0.)
_resolve = resolve; DEDO = ('Index', 'Middle', 'Ring', 'Little')
_pol = {l: [EIXO@m@EIXO.T for m in (eixo((1, 0, 0), rad(38))@eixo((0, 0, 1), rad(s*8)), eixo((0, 0, 1), rad(s*34)), eixo((0, 0, 1), rad(s*34)))] for l, s in (('left', 1), ('right', -1))}
def alinha(q, r):                                        # a lamina nunca pede que o punho vire mais que um quarto de volta: do lado errado, ela acompanha o antebraco
    U = dois(r[2]['rightUpperArm'], T0[HB['rightLowerArm']], T0[HB['rightHand']], r[2]['rightHand'], r[3]['chest']@v3(*q['co_d']), v3(0, 0, 1))[1]; f = U@v3(1, 0, 0); b = un(v3(*q['la_d'])); n0, m = U@v3(0, 0, -1), U@v3(0, 1, 0); c = b@n0; return f, un(f*(f@b)+m*(m@b)+n0*.5*(c+math.sqrt(c*c+.10)))
def firma(f, b): g = math.acos(float(np.clip(f@un(b), -1, 1))); lim = rad(12); return un(b) if lim < g < math.pi-lim else eixo(np.cross(f, b), (lim if g < 1.5 else math.pi-lim)-g)@un(b)
def mao_lamina(l, f, b):                               # f = rumo do antebraco, b = lamina: dedos seguem o antebraco, no plano da lamina
    b = firma(f, b); d = un(f-b*(f@b)); n = np.cross(b, d) if l == 'right' else np.cross(d, b); s = 1 if l == 'left' else -1; return base(d, n)@base(v3(-s, 0, 0), v3(0, -1, 0)).T
_x = lambda n: HB['right'+n]; _pi = (repouso(_x('IndexProximal'))+repouso(_x('MiddleProximal')))/2-P0['rightHand']; _ln = (T0[_x('IndexIntermediate')]+T0[_x('MiddleIntermediate')])/2; _ld = (T0[_x('IndexDistal')]+T0[_x('MiddleDistal')])/2
NOCK = _pi+rz(-22)@_ln+rz(-22-62)@(_ld*.55)+v3(0, -.002, 0)      # onde o fio passa na mao direita (pose T)
def resolve(q):
    if not (q['lw_d'] or q['lw_e'] or q['garra_d'] or q['garra_e'] or q['gancho']): return _resolve(q)
    q = P(q); r = _resolve(q); Rc = r[3]['chest']; C = r[2]['chest']+Rc@(PEITO-P0['chest'])
    if q['mira']:                                      # braco do arco esticado para a frente, a flecha na altura do queixo
        m = q['mira']; Rm = mao_lamina('left', v3(0, 0, -1), v3(*q['la_e'])); al = r[2]['head']+MIRA_; g = al-Rm@v3(0, 0, -HY); pu = g-Rm@PG['e']; o = r[2]['leftUpperArm']; L = AR*.985; dx = pu-o; pu = v3(pu[0], pu[1], o[2]-math.sqrt(max(1e-4, L*L-dx[0]**2-dx[1]**2))); Rx = meio(Rc, np.eye(3), q['ax_e']); q['mp_e'] = tuple(v3(*q['mp_e'])*(1-m)+Rx.T@(pu-C)/AR*m); r = _resolve(q)
    for l, k, sg in (('left', 'e', -1), ('right', 'd', 1)):
        w = q['lw_'+k]
        if not w: continue
        Rx = meio(Rc, np.eye(3), q['ax_'+k]); s = -sg; Rn = base(v3(*q['md_'+k]), v3(*q['mn_'+k]))
        if k == 'd' and q['fio']:                      # mao direita presa ao fio do arco
            Hl = r[3]['leftHand']; G_ = r[2]['leftHand']+Hl@PG['e']; up = Hl@v3(0, 0, -1); tras = Hl@v3(1, 0, 0); fr = -tras; nk = G_+up*HY+tras*q['puxa']; Rm = base(fr, np.cross(up, fr))@base(v3(1, 0, 0), v3(0, -1, 0)).T; pu = nk-Rm@NOCK; f = q['fio']; q['mp_d'] = tuple(v3(*q['mp_d'])*(1-f)+Rx.T@(pu-C)/AR*f); Ro = mao_lamina(l, r[3][l+'LowerArm']@v3(sg, 0, 0), v3(*q['la_'+k])); Rm = meio(Ro, Rm, f)
        elif k == 'd': Rm = mao_lamina(l, *alinha(q, r))
        else: Rm = mao_lamina(l, meia(r[3][l+'LowerArm']@v3(sg, 0, 0), v3(0, 0, -1), q['mira']), v3(*q['la_'+k]))
        Rn = meio(Rx@Rn@base(v3(-s, 0, 0), v3(0, -1, 0)).T, Rm, w); B = Rx.T@Rn@base(v3(-s, 0, 0), v3(0, -1, 0)); q['md_'+k] = tuple(B[:, 0]); q['mn_'+k] = tuple(B[:, 1])
        if k == 'e' and q['fio']: r = _resolve(q)
    loc, H, J, W = _resolve(q)
    if q['firme']:                                     # antebraco do escudo gira junto com a mao: a frente do escudo olha para onde a mao manda
        U, L_, M_ = (W['left'+n] for n in ('UpperArm', 'LowerArm', 'Hand')); D_ = L_.T@M_; tw = math.atan2((D_@v3(0, 1, 0))[2], (D_@v3(0, 1, 0))[1]); L2 = L_@eixo(v3(1, 0, 0), tw*q['firme']); W['leftLowerArm'] = L2; loc[HB['leftLowerArm']] = U.T@L2; loc[HB['leftHand']] = L2.T@M_
    for l, k in (('left', 'e'), ('right', 'd')):
        s = 1 if l == 'left' else -1; g, h = q['garra_'+k], q['gancho'] if k == 'd' else 0.
        for a, (A3, w) in ((0, ((72, 84, 50), g)), (1, ((22, 62, 40), h))):
            if w <= 0: continue
            for n_ in DEDO:
                for j, x in zip(('Proximal', 'Intermediate', 'Distal'), A3): i = HB[l+n_+j]; loc[i] = meio(loc[i], rz(s*x*(1.25 if a and n_ == 'Little' else 1)), min(1, w))
            for j, R in zip(('Proximal', 'Intermediate', 'Distal'), _pol[l]): i = HB[l+'Thumb'+j]; loc[i] = meio(loc[i], R, min(1, w)*(1 if not a else .8))
    return loc, H, J, W
_qx = VP[de('head')]; MIRA_ = v3(.112*ESC, .0, 0)   # linha da flecha em relacao a junta da cabeca: rente a bochecha direita
PES = ('pe_e', 'pe_d', 'rp_e', 'rp_d', 'jo_e', 'jo_d', 'fio', 'mira', 'garra_d', 'garra_e', 'gancho', 'lw_d', 'lw_e', 'firme', 'ax_d', 'ax_e', 'puxa')
def quadros3(ks, ida=None, volta=None):
    """pes e pegadas param nas chaves (nao escorregam); o resto passa sem parar. ida, volta = clipe vizinho, para emendar com a mesma velocidade"""
    x = np.arange(int(round(ks[-1][0]*FPS))+1)/FPS; t = [k[0] for k in ks]; o = [{} for _ in x]
    for c in BASE:
        if c == 'face': continue
        Y = [np.atleast_1d(k[1][c]) for k in ks]; m0 = ida(c) if ida and c not in PES else None; r = curva(t, Y, x) if c in PES else rumo(t, Y, x, m0)
        for i in range(len(x)): o[i][c] = tuple(r[i]) if isinstance(ks[0][1][c], tuple) else float(r[i][0])
    fs = sorted({n for k in ks for n in k[1]['face']}); r = np.clip(curva(t, [[k[1]['face'].get(n, 0) for n in fs] or [0] for k in ks], x), 0, 1)
    for i in range(len(x)): o[i]['face'] = dict(zip(fs, r[i]))
    return x, o
_fo = max(np.linalg.norm(J[l+'Foot']-P0[l+'Foot']) for J in (resolve(N)[2],) for l in ('left', 'right'))
_sp = np.nonzero(de('leftFoot', 'leftToes', 'rightFoot', 'rightToes'))[0]; _le = np.isin(dono[_sp], [HB['leftFoot'], HB['leftToes']])
def solas(loc, H):                                      # altura da sola esquerda e da direita (so os pontos dos pes: rapido)
    global VP, VJ, VW
    g = VP, VJ, VW; VP, VJ, VW = VP[_sp], VJ[_sp], VW[_sp]
    try: y = pele(loc, H)[:, 1]
    finally: VP, VJ, VW = g
    return y[_le].min(), y[~_le].min()
def desliza(o):                                         # a lamina passa rente ao rumo do antebraco sem virar de uma vez
    qs = o[1]; k = [i for i, q in enumerate(qs) if q['lw_d'] > .5 and not q['fio']]
    if len(k) < 5 or k[-1]-k[0]+1 != len(k): return o
    A_ = [alinha(qs[i], resolve(qs[i])) for i in k]; F_ = [a[0] for a in A_]; L = np.array([a[1] for a in A_])
    for _ in range(6): M = L.copy(); M[1:-1] = (L[:-2]+2*L[1:-1]+L[2:])/4; L = np.array([un(m) for m in M])
    for i, b in zip(k, L): qs[i]['la_d'] = tuple(b)
    return o
def pisa3(o):
    """a sola encosta no chao na altura pedida (y do pe); perna sem alcance baixa o quadril"""
    desliza(o)
    if RAPIDO: return o
    x, qs = o; al = [{k: max(0, q['pe_'+k][1]) for k in 'ed'} for q in qs]; ba = np.zeros(len(qs))
    for volta in range(2):
        for i, q in enumerate(qs):
            for _ in range(2):
                S_ = solas(*resolve(q)[:2])
                for y, k in zip(S_, 'ed'): p = q['pe_'+k]; q['pe_'+k] = (p[0], p[1]+al[i][k]-y/LP, p[2])
            h = 0.
            for _ in range(12):
                J = resolve(q)[2]; e = max(np.linalg.norm(J[l+'Foot']-(P0[l+'Foot']+v3(*q['pe_'+k])*LP)) for l, k in (('left', 'e'), ('right', 'd')))-_fo
                if e < .001: break
                z = q['quad']; q['quad'] = (z[0], z[1]-1.05*e/LP, z[2]); h += 1.05*e/LP
            ba[i] += h
    if ba.max() > .002: print('   quadril baixou ate %.1f cm' % (100*LP*ba.max()))
    return o
G9 = 1. if not GORDO else .85; XO = KS*0
BRAVO = dict(browDownLeft=.65, browDownRight=.65, mouthPressLeft=.25, mouthPressRight=.25); GRITO = dict(browDownLeft=1., browDownRight=1., jawOpen=.55, mouthStretchLeft=.35, mouthStretchRight=.35); DOI = dict(browDownLeft=1., browDownRight=1., eyeSquintLeft=.8, eyeSquintRight=.8, mouthStretchLeft=.5, mouthStretchRight=.5, jawOpen=.12)
# -- espada e escudo: pe esquerdo a frente
GU = P(N, quad=(.005, -.085, .02), rq=(-24, 5, 0), tr=(-12, 9, 0), cab=(-2, 4, 0), pe_e=(-.05, 0, -.19), rp_e=(4, 0, 0), jo_e=(-.15, 0, -1), pe_d=(.10, 0, .19), rp_d=(-44, 0, 0), jo_d=(.75, 0, -1),
       ax_d=1., mp_d=(.66, -.62, -.26), la_d=(-.08, .86, -.52), lw_d=1., garra_d=1., co_d=(.75, -.7, .7), ax_e=1., mp_e=(-.12, -.34, -.74), la_e=(.05, 1, -.06), lw_e=1., garra_e=1., firme=1., co_e=(-1, -.75, .10), face=BRAVO)
def oscila_guarda(b, T, amp=1.):                        # respiracao, joelhos vivos, arma que atrasa
    n = int(T*FPS); o = []
    at = lambda f, d: math.sin(TAU*(f-d))+math.sin(TAU*d)      # atrasado, mas parado em 0 na emenda
    for i in range(n+1):
        f = (i % n)/n; s, c = sn_(f), 1-cs_(f); q = P(b); z = b['quad']; q['quad'] = (z[0]+.007*amp*s, z[1]-.010*amp*c, z[2]-.006*amp*at(f, .1)); r = b['rq']; q['rq'] = (r[0]+1.6*amp*s, r[1]+.5*c, r[2]); r = b['tr']; q['tr'] = (r[0]-1.2*amp*at(f, .08), r[1]-1.4*amp*at(f, .05), r[2])
        for k, g, d in (('d', 1., .14), ('e', .7, .10)): p, l = b['mp_'+k], b['la_'+k]; q['mp_'+k] = (p[0]+.010*g*at(f, d), p[1]+.026*g*amp*at(f, d), p[2]); q['la_'+k] = (l[0]+.035*g*at(f, d+.08), l[1], l[2]+.05*g*at(f, d+.10))
        q['face'] = dict(b['face'], eyeBlinkLeft=pisca(i/FPS, T*.62), eyeBlinkRight=pisca(i/FPS, T*.62)); o.append(q)
    return np.arange(n+1)/FPS, o
_e = lambda **k: k
# 1: de cima da direita para baixo da esquerda
a1 = P(GU, quad=(.035, -.075, .055), rq=(-44, 0, 0), tr=(-30, -1, 3), cab=(-6, 3, 0), mp_d=(.58, .42, .16), la_d=(.10, .70, .72), co_d=(1, .1, .5), mp_e=(-.10, -.30, -.66), face=P(BRAVO, mouthPressLeft=.6, mouthPressRight=.6))
a0 = P(GU, quad=(.022, -.082, .04), rq=(-34, 2, 0), tr=(-21, 4, 1), mp_d=(.78, -.16, -.10), la_d=(.16, .95, -.05), co_d=(.9, -.3, .6))
a2 = P(a1, quad=(.012, -.10, .01), rq=(-24, 6, 0), tr=(-8, 9, 0), mp_d=(.52, .42, -.52), la_d=(.16, .98, -.10), co_d=(1, -.2, .5), face=GRITO)
a3 = P(a2, quad=(-.015, -.15, -.055), rq=(2, 12, 0), tr=(14, 16, -3), cab=(0, 6, 0), mp_d=(.10, -.06, -.93), la_d=(-.34, .14, -.95), mp_e=(-.52, -.40, -.34), la_e=(.15, 1, .1), rp_d=(-34, 16, 0))
a4 = P(a3, quad=(-.022, -.165, -.065), rq=(12, 14, 0), tr=(24, 19, -4), mp_d=(-.34, -.46, -.76), la_d=(-.84, -.44, -.36), mp_e=(-.80, -.30, .12))
a5 = P(a4, quad=(-.020, -.150, -.055), rq=(14, 12, 0), tr=(26, 16, -3), mp_d=(-.42, -.52, -.68), la_d=(-.93, -.34, -.02), face=BRAVO)
a6 = P(GU, quad=(-.004, -.115, -.01), rq=(-8, 8, 0), tr=(2, 11, 0), mp_d=(.18, -.56, -.62), la_d=(-.62, .62, -.55), mp_e=(-.66, -.36, -.26), rp_d=(-40, 5, 0))
# 2: volta da esquerda para a direita, na altura do peito
b1 = P(a5, quad=(-.026, -.135, -.045), rq=(20, 10, 0), tr=(34, 12, -3), cab=(2, 5, 0), mp_d=(-.46, -.32, -.62), la_d=(-.95, .12, .05), mp_e=(-.80, -.32, .14), face=P(BRAVO, mouthPressLeft=.6, mouthPressRight=.6))
b2 = P(b1, quad=(-.012, -.140, -.055), rq=(6, 11, 0), tr=(16, 12, 0), mp_d=(-.20, -.16, -.84), la_d=(-.85, .12, -.62), mp_e=(-.74, -.36, -.02), face=GRITO)
b3 = P(b2, quad=(.008, -.140, -.055), rq=(-14, 11, 0), tr=(-8, 11, 2), cab=(0, 5, 0), mp_d=(.34, -.10, -.90), la_d=(.12, .10, -1), co_d=(1, -.1, .3), mp_e=(-.52, -.42, -.34))
b4 = P(b3, quad=(.026, -.130, -.035), rq=(-34, 8, 0), tr=(-26, 8, 4), cab=(-4, 4, 0), mp_d=(.88, -.02, -.34), la_d=(.90, .16, -.28), co_d=(.7, -.6, .6), mp_e=(-.26, -.38, -.54))
b5 = P(b4, quad=(.030, -.120, -.025), rq=(-39, 7, 0), tr=(-30, 6, 4), mp_d=(.96, .02, -.12), la_d=(.84, .38, .20), face=BRAVO)
b6 = P(GU, quad=(.020, -.100, .01), rq=(-31, 5, 0), tr=(-20, 8, 1), mp_d=(.82, -.36, -.18), la_d=(.30, .94, -.05), mp_e=(-.16, -.36, -.62))
# 3: de cima, com passo da direita a frente
c1 = P(b5, quad=(.022, -.075, .02), rq=(-34, 0, 0), tr=(-22, -7, 2), cab=(-4, 4, 0), mp_d=(.66, .62, .08), la_d=(.52, .55, .66), co_d=(1, .3, .1), mp_e=(-.14, -.20, -.70), pe_d=(.09, .04, .10), rp_d=(-36, 26, 0), face=P(BRAVO, mouthPressLeft=.7, mouthPressRight=.7))
c2 = P(c1, quad=(.008, -.055, -.09), rq=(-14, 2, 0), tr=(-10, -4, 0), cab=(0, 6, 0), mp_d=(.58, .90, -.16), la_d=(.30, .84, .46), co_d=(.9, .4, -.3), pe_d=(.07, .09, -.14), rp_d=(-16, 12, 0), jo_d=(.25, 0, -1), mp_e=(-.34, -.30, -.52), rp_e=(12, 6, 0), face=GRITO)
c3 = P(c2, quad=(.004, -.115, -.17), rq=(-2, 12, 0), tr=(2, 12, 0), cab=(0, 6, 0), mp_d=(.20, .52, -.74), la_d=(-.03, .92, -.42), co_d=(.9, -.1, .1), pe_d=(.06, .02, -.36), rp_d=(-6, -8, 0), rp_e=(22, 18, 0), mp_e=(-.48, -.42, -.30))
c4 = P(c3, quad=(.004, -.215*G9, -.185), rq=(8, 22, 0), tr=(10, 24, 0), cab=(0, 6, 0), mp_d=(.08, -.16, -.94), la_d=(-.08, .0, -1), pe_d=(.06, 0, -.38), rp_d=(-5, 0, 0), rp_e=(26, 28, 0), jo_e=(-.4, 0, -1), mp_e=(-.60, -.48, -.10))
c5 = P(c4, quad=(.004, -.255*G9, -.185), rq=(12, 26, 0), tr=(14, 30, 0), cab=(0, 0, 0), mp_d=(.02, -.58, -.78), la_d=(-.14, -.55, -.83), mp_e=(-.66, -.46, .04))
c6 = P(c5, quad=(.004, -.248*G9, -.183), rq=(13, 25, 0), tr=(15, 28, 0), mp_d=(.01, -.60, -.75), la_d=(-.16, -.58, -.80), face=BRAVO)
c7 = P(GU, quad=(.010, -.13, -.06), rq=(-8, 12, 0), tr=(-2, 14, 0), mp_d=(.36, -.58, -.56), la_d=(-.24, .40, -.88), mp_e=(-.52, -.36, -.52), pe_d=(.09, .045, -.05), rp_d=(-24, 10, 0), rp_e=(14, 8, 0), jo_d=(.4, 0, -1))
c8 = P(GU, quad=(.004, -.098, .015), rq=(-21, 6, 0), tr=(-10, 10, 0), mp_d=(.62, -.62, -.32), la_d=(-.12, .80, -.58), mp_e=(-.22, -.35, -.70))
# defesa: escudo na frente do rosto, espada pronta atras
DE_ = P(GU, quad=(.0, -.165*G9, .045), rq=(-34, 10, 0), tr=(-14, 17, 0), cab=(-2, 2, 0), pe_e=(-.06, 0, -.21), pe_d=(.11, 0, .21), mp_e=(.10, -.06, -.74), la_e=(.02, 1, -.02), co_e=(-1, -.9, 0), mp_d=(.80, -.50, .02), la_d=(.10, .72, -.68), face=dict(browDownLeft=.8, browDownRight=.8, eyeSquintLeft=.3, eyeSquintRight=.3, mouthPressLeft=.5, mouthPressRight=.5))
_dm = P(DE_, quad=(.0, -.150*G9, .03), mp_e=(.04, -.03, -.80), la_e=(.05, 1, -.12))
i1 = P(DE_, quad=(.004, -.205*G9, .115), rq=(-42, 4, 0), tr=(-20, 12, 0), cab=(-6, 6, 0), mp_e=(.10, -.06, -.52), la_e=(.06, .97, .22), mp_d=(.86, -.42, .10), la_d=(.10, .78, -.60), rp_e=(4, -14, 0), face=DOI)
i2 = P(DE_, quad=(.002, -.190*G9, .085), rq=(-39, 8, 0), tr=(-17, 16, 0), mp_e=(.10, -.08, -.63), face=DOI)
i3 = P(DE_, quad=(.0, -.155*G9, .035), mp_e=(.10, -.03, -.77))
# -- arco: corpo de lado, braco do arco para a frente
AG = P(N, quad=(.0, -.060, .01), rq=(-38, 3, 0), tr=(-14, 7, 0), cab=(-2, 4, 0), pe_e=(-.04, 0, -.17), rp_e=(-8, 0, 0), jo_e=(-.15, 0, -1), pe_d=(.08, 0, .19), rp_d=(-66, 0, 0), jo_d=(.9, 0, -1),
       ax_e=1., mp_e=(-.42, -.52, -.76), la_e=(.12, .97, -.20), lw_e=1., garra_e=1., co_e=(-.9, -.5, .5), ax_d=1., mp_d=(.44, -.78, -.22), la_d=(-.10, .55, -.80), lw_d=1., gancho=.55, co_d=(.8, -.4, .9), face=P(BRAVO, browDownLeft=.45, browDownRight=.45))
SAC = P(AG, quad=(.010, -.075, .03), rq=(-44, 5, 0), tr=(-22, 7, 4), cab=(-6, 6, 0), mp_d=(.52, -.98, .16), la_d=(.10, .20, -1), co_d=(1, -.1, 1), gancho=.2, mp_e=(-.38, -.46, -.80), la_e=(.12, .98, -.16))
MI = P(AG, quad=(.004, -.070, .015), rq=(-52, 1, 0), tr=(-28, 0, 0), cab=(7, 3, -9), la_e=(.13, 1, 0), mira=1., fio=1., puxa=PUXA, co_e=(-.8, -.9, 0), co_d=(.7, .3, -.6), gancho=1., face=dict(browDownLeft=.55, browDownRight=.75, eyeBlinkRight=.0, eyeSquintRight=.55, eyeSquintLeft=.35, mouthPressLeft=.3, mouthPressRight=.3))
ENC1 = P(MI, quad=(.004, -.075, .015), rq=(-32, 3, 0), tr=(-4, 4, 0), cab=(3, 5, -3), mira=1., puxa=.235, la_e=(.14, .98, -.08), mp_e=(-.16, -.28, -.90), co_d=(.8, -.6, .1), face=AG['face'])
SOL = P(MI, fio=0., gancho=0., puxa=.235, mp_d=(.52, .10, .74), la_d=(.10, 1, 0), co_d=(.6, .2, 1), rq=(-55, 0, 0), tr=(-32, -2, 0), dedos_d=16., abre_d=8., face=dict(browDownLeft=.7, browDownRight=.7, eyeSquintRight=.2, jawOpen=.12))
_mpR = lambda q: tuple((lambda r: (r[2]['rightHand']-(r[2]['chest']+r[3]['chest']@(PEITO-P0['chest'])))/AR)(resolve(q)))
_mpL = lambda q: tuple((lambda r: (r[2]['leftHand']-(r[2]['chest']+r[3]['chest']@(PEITO-P0['chest'])))/AR)(resolve(q)))
MI['mp_e'] = _mpL(MI); MI['mp_d'] = _mpR(MI); SOL['mp_e'] = MI['mp_e']
so1 = P(SOL, la_e=(.10, .97, -.22), mp_d=(.66, .02, .88), la_d=(.20, .95, .0), rq=(-57, -1, 0), tr=(-35, -3, 0)); so2 = P(so1, la_e=(.04, .95, -.32), mp_d=(.70, -.08, .84), rq=(-56, 0, 0), tr=(-33, -2, 0)); so3 = P(AG, quad=(.002, -.066, .012), rq=(-45, 2, 0), tr=(-22, 4, 0), mira=.25, mp_e=(-.30, -.40, -.84), la_e=(.12, .95, -.28), mp_d=(.62, -.48, .34), la_d=(.0, .6, -.8))
SOL['mp_d'] = tuple(v3(*MI['mp_d'])+v3(.02, 0, .10))
def tremor(o):                                          # mirando: respira e segura a forca
    x, qs = o; T = x[-1]
    for i, q in enumerate(qs): f = i/(len(qs)-1); z = q['quad']; q['quad'] = (z[0]+.003*sn_(f), z[1]-.004*(1-cs_(f)), z[2]); r = q['tr']; q['tr'] = (r[0]+.7*(sn_(f-.1)-sn_(-.1)), r[1]-.9*(1-cs_(f))/2, r[2]); q['puxa'] += .006*(sn_(f-.05)-sn_(-.05))-.004*(1-cs_(f)); q['face'] = dict(q['face'], eyeBlinkLeft=pisca(x[i], T*.55), eyeBlinkRight=pisca(x[i], T*.55))
    return x, qs
E0 = P(N); _pg = lambda q, t: P(q, **t)
S1 = P(GU, quad=(.004, -.05, .01), rq=(-14, 3, 0), tr=(-8, 5, 0), pe_e=(-.03, .035, -.11), rp_e=(3, 8, 0), pe_d=(.04, 0, .04), rp_d=(-20, 0, 0), jo_d=(.3, 0, -1), mp_d=(.52, -.78, -.22), la_d=(-.10, .60, -.80), mp_e=(-.36, -.62, -.46), la_e=(.05, .95, -.30), lw_d=.85, lw_e=.85, firme=.85)
S2 = P(GU, quad=(.010, -.092, .01), rq=(-23, 6, 0), tr=(-12, 10, 0), pe_e=GU['pe_e'], pe_d=(.09, .03, .13), rp_d=(-38, 12, 0), mp_d=(.63, -.56, -.32))
T1 = P(AG, quad=(.004, -.04, .01), rq=(-18, 3, 0), tr=(-8, 5, 0), pe_e=(-.02, .035, -.10), rp_e=(0, 8, 0), pe_d=(.03, 0, .04), rp_d=(-22, 0, 0), jo_d=(.3, 0, -1), mp_e=(-.62, -.72, -.44), la_e=(.05, .85, -.52), mp_d=(.46, -.90, -.10), lw_d=.7, lw_e=.85)
T2 = P(AG, quad=(.006, -.068, .01), rq=(-36, 4, 0), pe_d=(.07, .03, .13), rp_d=(-56, 12, 0))
fim_ = lambda ks, T: [(round(T-t, 4), q) for t, q in ks[::-1]]
R9 = _e
CK = dict(
 guarda_entrar=([(0, N), (.20, S1), (.40, S2), (.58, GU)], dict(arma=.10, depois='guarda')),
 guarda_sair=([(0, GU), (.20, S2), (.42, S1), (.68, N)], dict(arma=.56, depois='espera')),
 golpe_1=([(0, GU), (.085, a0), (.17, a1), (.235, a2), (.295, a3), (.36, a4), (.45, a5), (.62, a6), (.88, GU)], dict(impacto=.295, encadeia=.45, depois='guarda', combo='golpe_2')),
 golpe_2=([(0, a5), (.12, b1), (.185, b2), (.24, b3), (.31, b4), (.41, b5), (.60, b6), (.86, GU)], dict(impacto=.24, encadeia=.41, depois='guarda', combo='golpe_3', de='golpe_1')),
 golpe_3=([(0, b5), (.17, c1), (.29, c2), (.355, c3), (.41, c4), (.48, c5), (.68, c6), (.92, c7), (1.08, c8), (1.24, GU)], dict(impacto=.41, depois='guarda', de='golpe_2')),
 defesa_entrar=([(0, GU), (.13, _dm), (.24, DE_)], dict(depois='defesa', protege=.12)),
 defesa_impacto=([(0, DE_), (.07, i1), (.20, i2), (.38, i3), (.54, DE_)], dict(impacto=.03, depois='defesa')),
 defesa_sair=([(0, DE_), (.32, GU)], dict(depois='guarda')),
 arco_entrar=([(0, N), (.20, T1), (.40, T2), (.58, AG)], dict(arma=.10, depois='arco_guarda')),
 arco_sair=([(0, AG), (.20, T2), (.42, T1), (.68, N)], dict(arma=.56, depois='espera')),
 arco_puxar=([(0, AG), (.20, SAC), (.27, P(SAC, gancho=1.)), (.52, ENC1), (.60, P(ENC1, rq=(-35, 3, 0), tr=(-9, 3, 0), puxa=.26)), (.92, MI)], dict(pega=.25, encaixa=.50, depois='arco_mirar')),
 arco_soltar=([(0, MI), (.035, SOL), (.12, so1), (.26, so2), (.52, so3), (.80, AG)], dict(solta=round(1/60, 4), depois='arco_guarda')))
def torce(q, r=None):                                    # giro da mao direita em relacao ao plano do cotovelo (0 = polegar do lado oposto ao cotovelo)
    r = r or resolve(q); U = dois(r[2]['rightUpperArm'], T0[HB['rightLowerArm']], T0[HB['rightHand']], r[2]['rightHand'], r[3]['chest']@v3(*q['co_d']), v3(0, 0, 1))[1]; D_ = U.T@r[3]['rightHand']; return math.degrees(math.atan2((D_@v3(0, 1, 0))[2], (D_@v3(0, 1, 0))[1]))
_ja = {}
def cotovelo(nome, q):
    """escolhe o rumo do cotovelo direito em que o punho torce menos, de preferencia para baixo e para fora"""
    if id(q) in _ja or q['lw_d'] < .99 or q['fio']: return
    _ja[id(q)] = q; r = resolve(q); Rc = r[3]['chest']; d = Rc.T@un(r[2]['rightHand']-r[2]['rightUpperArm']); u = un(np.cross(d, v3(.3, .9, .3))); w = np.cross(d, u); nat = un(v3(.70, -.60, .25)); m = None
    for g in range(0, 360, 15):
        e = u*math.cos(rad(g))+w*math.sin(rad(g)); q['co_d'] = tuple(e); r_ = resolve(q); t = torce(q, r_); er = math.degrees(math.acos(float(np.clip(r_[3]['rightHand']@v3(0, 0, -1)@un(v3(*q['la_d'])), -1, 1)))); c = (er/28)**2+ (max(0, abs(t)-45)/40)**2+1.6*(1-e@nat)+(2.5*max(0, .10-e[0]))**2; m = min(m or (9e9,), (c, t, tuple(e), er))
    q['co_d'] = m[2]; print('   cotovelo %-14s torce %4.0f  lamina fora %2.0f  rumo %s' % (nome, m[1], m[3], np.round(m[2], 2)))
for _n, (_ks, _ex) in CK.items(): [cotovelo('%s %.2f' % (_n, t), q) for t, q in _ks]
c6['co_d'] = c5['co_d']
CLIPES = {}
for _n, (_ks, _ex) in CK.items(): CLIPES[_n] = (pisa3(quadros3(_ks)), _ex)
CLIPES['guarda'] = (pisa3(oscila_guarda(GU, 1.6)), dict(repete=True)); CLIPES['defesa'] = (pisa3(oscila_guarda(DE_, 1.6, .7)), dict(repete=True)); CLIPES['arco_guarda'] = (pisa3(oscila_guarda(AG, 2.)), dict(repete=True)); _m = int(1.6*FPS)
CLIPES['arco_mirar'] = (pisa3(tremor((np.arange(_m+1)/FPS, [P(MI) for _ in range(_m+1)]))), dict(repete=True))
for _n, ((_x_, _qs), _ex) in CLIPES.items():
    al = [0., 0.]; dv = [0., 0.]; fi = []
    for q in _qs:
        r = resolve(q)
        for i, (l, sg) in enumerate((('left', -1), ('right', 1))): f = r[3][l+'LowerArm']@v3(sg, 0, 0); d = r[3][l+'Hand']@v3(sg, 0, 0); dv[i] = max(dv[i], math.degrees(math.acos(min(1, f@d))))
        g = r[2]['leftHand']+r[3]['leftHand']@PG['e']+r[3]['leftHand']@v3(0, 0, -HY); nk = r[2]['rightHand']+r[3]['rightHand']@NOCK; fi.append(round(float(np.linalg.norm(nk-g)), 4) if q['fio'] > .995 else 0.)
    if _n.startswith('arco') and max(fi): _ex['fio'] = fi
    print('%-15s punho dobra ate %.0f / %.0f graus  fio %.3f' % (_n, *dv, max(fi)))
    if RAPIDO:                                         # quadro:torcao da mao direita em relacao ao cotovelo / giro da mao no quadro
        RR = [resolve(q) for q in _qs]; tz = []
        for q, r in zip(_qs, RR):
            U = dois(r[2]['rightUpperArm'], T0[HB['rightLowerArm']], T0[HB['rightHand']], r[2]['rightHand'], r[3]['chest']@v3(*q['co_d']), v3(0, 0, 1))[1]; D_ = U.T@r[3]['rightHand']; tz.append(math.degrees(math.atan2((D_@v3(0, 1, 0))[2], (D_@v3(0, 1, 0))[1])))
        if not _ex.get('repete'): print('  ', ' '.join('%d:%d/%d' % (i, tz[i], math.degrees(2*math.acos(min(1, abs(quat(RR[i][3]['rightHand'].T@RR[max(0, i-1)][3]['rightHand'])[3]))))) for i in range(0, len(_qs), 2)))
if RAPIDO: raise SystemExit
