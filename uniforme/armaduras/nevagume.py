"""Set Nevagume, pela prancha refs/dobracula-e-companhia/05-*: capuz de tigre das neves com rede dourada e orelhas de cristal, casaquinho listrado de fechos vermelhos, cristal no ombro esquerdo, cauda com ponta de cristal, patas e botas de pelo."""
from dobra import *
COR = dict(pano=('5E2F98', '3D1C69', '8A58C8'), elmo=('FCF3F2', 'D9C6CC', 'FFFFFF'), branco=('FCF3F2', 'D9C6CC', 'FFFFFF'), listra=('4B2882', '321858', '7048AE'), gola=('5E2F98', '3D1C69', '8A58C8'), ouro=('FFD42E', 'CE981A', 'FFF09A'), verm=('E02A2C', 'A3161E', 'FF7068'), cristal=('A05FE2', '6E35AE', 'DDB4FF'), gema=('A05FE2', '6E35AE', 'E6C8FF'), lilas=('CDAEF0', 'A17FCB', 'F0E2FF'), sola=('5E2F98', '3D1C69', '8A58C8'), noite=('331A56', '22103C', '5E2F98'))
def tigre(P, n=5, lados=True, fase=0., fundo='branco', w=.20):
    """listras em cunha que entram pelas beiras do pano"""
    def f(T, g):
        P.mat(T, fundo, -.24); u = np.minimum(g['u'], 1-g['u'])*2 if lados else g['u']; s = g['u'] > .5; v = g['v']*n+fase+s*.5+u*.35; d = (abs(np.mod(v, 1)-.5)-w*(1-u/.82))*g['L']/n; P.forma(T, np.where(u < .82, d, 9.), 'listra')
    return f
class Pinta(Dobra):
    def __init__(s, M): super().__init__(M, COR)
    def cunhas(s, T, a, y, L):
        for a0, y0, a1, y1, w in L: s.listra(T, np.stack([a, y], 1), [(a0, y0), ((a0+a1)/2, (y0+y1)/2-2), (a1, y1)], w, 'listra', None, (1., .75, .06), .9)
    def p_elmo(s, T): s.mat(T, 'elmo', -.14); a, y = s.az(T); s.cunhas(T, abs(a)*.8, y/s.hk, [(150, -70, 62, -66, 6.5), (150, -40, 66, -38, 7), (150, -10, 74, -6, 7.5), (150, 22, 80, 28, 7.5), (150, 52, 92, 60, 7)])
    def p_camisa(s, T): s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1); s.tira(T, B, [(32, 392), (26, 420), (30, 470)], 2.6, 'lilas', None); s.risco(T, A[:, 0], 'pano', 0, .8, fr)
    def p_manga(s, T): s.mat(T, 'branco', -.22); k, a = s.no_braco(T); s.cunhas(T, abs(np.where(a < -90, a+360, a)-90)*.55, k*100, [(-4, 62, 62, 66, 6.5), (104, 82, 40, 86, 6.5), (-4, 104, 62, 108, 6.5), (104, 126, 40, 130, 6.5), (-4, 148, 60, 152, 6)])
    def p_perna(s, T):
        s.mat(T, 'pano', -.22); a, y = s.na_perna(T); A = np.stack([a*.6, y], 1); s.tira(T, A, [(-50, 520), (-26, 590), (6, 640), (10, 676)], 3.6, 'lilas'); s.tira(T, A, [(44, 540), (30, 610), (18, 660)], 3.6, 'lilas'); s.tira(T, A, [(-28, 736), (-16, 770), (-2, 796), (0, 860)], 3.8, 'lilas'); s.tira(T, A, [(26, 736), (12, 770), (-1, 796)], 3.8, 'lilas'); s.tira(T, A, [(104, 480), (96, 600), (100, 800)], .1, 'pano')
    def p_bota(s, T): s.mat(T, 'branco', -.2); a, y = s.na_perna(T); s.cunhas(T, abs(a+4)*.5, y, [(90, 884, 14, 890, 6), (90, 908, 10, 914, 6), (90, 858, 20, 864, 6)])
    def p_pe(s, T): s.mat(T, 'branco', -.2); X, Y, H, L = s.pe_xy(T); s.risco(T, Y-.40*L-abs(X)*.12, 'branco', 0, 1.); s.cunhas(T, abs(X), Y/L*100, [(40, 56, 4, 52, 4.6), (40, 74, 6, 68, 4.6), (40, 92, 14, 86, 4.6)])
    def p_mao(s, T): s.mat(T, 'branco', -.2)
    def p_braco(s, T): s.mat(T, 'branco', -.2)
MATERIAIS = ('elmo:tecido orelha:laca tufo:laca casaco:tecido tronco:tronco manga:manga manguinha:tecido gola:couro bacia:tecido perna:calca saia:tecido cauda:tecido mao:tecido cano:tecido pe:tecido cuff:tecido', 'ouro:ouro cristal:gema gema:gema branco:laca verm:tecido noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 9, 20, 34, 48, 58, 66, 73, 80, 95, 120, 180], [e-44*k, e-52*k, e-58*k, e-56*k, e-46*k, e-28*k, e-4*k, e+26*k, e+54*k, e+62*k, e+62*k, e+62*k])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=34, feminino=14, robusto=26)[M.n], 0., 400)
def lapida(c1, c2, c3, k=.0):
    """facetas de cristal pintadas"""
    return lambda T, x, t, fr, la: (T.tinta(c1, T.t*0-9), T.tinta(c2, np.where(x > .05+.5*(t-.4), -9., 9.)), T.tinta(c3, np.where(fr & (x < -.35+.4*t), -9., 9.)))
def capacete(M, P):
    q = Topo(M); P.hk = q.k; f = q.f; W = {'Head': 1.}; L = capacho(M, P, _B(M), ('branco', 5.4))[0]; s_ = q.sup; pr = liso(P, 'branco'); c, so, lu = COR['cristal']; b = _B(M)[1]
    for s in (1, -1): L.append(orelha4(P, f'orelha{s}', q(38*s, -78, 4), q(62*s, -152, 10), 27*f, 13*f, W, (lambda T, x, t, fr, la, s=s: lapida(c, so, lu)(T, x*s, t, fr, la)), ((0, .9), (.2, 1.), (.6, .56), (1., .02)), (-.15*s, -1, .1)))
    # pedra do alto, da testa e a rede de contas
    topo = q(0, -101, -14); L.append(cristal('cristal_t', 'gema', topo+UP*26*f, UP, [1, 0, 0], 30*f, -26*f, 20*f, 13*f, W)); no = {0: (0, -78), 1: (22, -92), 2: (40, -74), 3: (58, -90), 4: (76, -62), 5: (90, -30)}; p = lambda i, s: s_(no[i][0]*s, no[i][1], ELMO+6*f); L.append(cristal('cristal_f', 'gema', s_(0, -74, ELMO+7*f), UP, [1, 0, 0], 23*f, -23*f, 16*f, 9*f, W))
    for s in (1, -1):
        for i, j in ((0, 1), (0, 2), (1, 2), (2, 3), (1, 3), (3, 4), (2, 4), (4, 5)): L.append(cano(f'rede{i}{j}{s}', 'ouro', np.array([s_((no[i][0]*(1-t)+no[j][0]*t)*s, no[i][1]*(1-t)+no[j][1]*t, ELMO+4*f) for t in np.linspace(0, 1, 5)]), 2.8*f, 2.8*f, UP, 6, W, 1.6))
        for i in (1, 2, 3, 4, 5): L.append(bola(f'conta{i}{s}', 'ouro', p(i, s), 5.6*f, W, 9))
        L.append(corda_(f'rede_t{s}', 'ouro', [p(1, s), q(8*s, -102, -16)], 2.8*f, W, 5))
    # pelo farto em volta do rosto, da tempora ate o queixo
    c0 = q.c
    for s in (1, -1):
        C = linha([s_(a*s, dy, ELMO+3) for a, dy in ((68, 0), (76, 22), (80, 46), (72, 66))]+[q(26*s, 84, -34)], 6); nuvem(L, f'tufo{"d" if s > 0 else "e"}', 'branco', linha(C, 8), 11.5*f, W, 1, lambda x: (x-c0)*[1, .4, 0]+np.array([0, -10, 0]))
    return L
def fecho(P, L, nome, c, fr, w, r, W, borla_=True):
    """fecho de cordao: duas argolas, a barra no meio e as borlas"""
    q, f, _, _ = plano(c, fr, UP)
    for s in (1, -1): ar, _, _ = roda(f'{nome}a{s}', 'verm', q(s*w, 0), f, UP, 7.5*r, 4*r, W, 12); L.append(ar); borla_ and L.extend(borla(f'{nome}b{s}', 'verm', q(s*w, -18*r, 1), 6.4*r, 30*r, W)); borla_ and L.append(cano(f'{nome}c{s}', 'verm', np.array([q(s*w, -8*r), q(s*w, -20*r)]), 2.6*r, 2.6*r, f, 6, W))
    L.append(cano(nome, 'verm', np.array([q(-w+6*r, 0, 1), q(0, -1.5*r, 2), q(w-6*r, 0, 1)]), 4.2*r, 4.2*r, UP, 7, W))
def peitoral(M, P):
    L = tronco_(M, P, (10, 20, 12.), False); R = P.R; r = R.r; ch = {'Chest': 1.}; wo = w_ombro(M); o = Ombro(M); k = o.k; T3 = no_tronco(P); pr = liso(P, 'branco')
    # casaquinho curto e as manguinhas bufantes por cima da manga
    def cs(T, g): a = abs(g['u']-.5)*2; P.mat(T, 'branco', -.24); [P.listra(T, np.stack([a*100, g['v']*100], 1), p, 6., 'listra', None, (1., .8, .06), .9) for p in ([(-4, 30), (30, 34), (56, 28)], [(-4, 62), (30, 66), (54, 60)], [(86, 60), (74, 58), (62, 62)], [(92, 88), (80, 84), (66, 86)])]; T.tinta(TINTA, abs(np.minimum(g['fim'], g['lado']*1.)-7)-.8)
    L += veste(M, P, 'casaco', cs, 'listra', 290, lambda a: 396+6*np.cos(G(a)), [(0, 4), (.4, 9), (.8, 13), (1, 15)], 5., None, 27, 7)[0]
    def mg(T, g): P.mat(T, 'branco', -.2); kk, a = P.no_braco(T); x = np.where(a < -90, a+360, a)-90; P.cunhas(T, x*.7, kk*100, [(-76, 26, 0, 32, 6), (76, 40, 10, 46, 6), (-76, 52, -8, 58, 5.5)])
    ponto(P, 'manguinha', mg); par(L, tubo_b(M, P, 'manguinha', 'manguinha', [(.02, 5), (.08, 13), (.22, 17), (.38, 17), (.47, 14), (.48, 11), (.44, 3)], M.w_braco))
    # punhos de pelo
    ax = norma(M.braco(1., 0)-M.braco(.8, 0)); par(L, barra_braco(M, P, 'tufo_p', 'branco', .80, 1.0, 12.)); C = [M.braco(.88, a, 13*r) for a in np.arange(0, 361, 45)]; cc = (M.braco(.88, 0)+M.braco(.88, 180))/2; nuvem(L, 'tufo_m', 'branco', C, 13.5*r, M.w_braco, 1, lambda x: (x-cc)-ax*((x-cc)@ax), True); nuvem(L, 'tufo_n', 'branco', [M.braco(.99, a+22, 11*r) for a in np.arange(0, 361, 45)], 12*r, M.w_braco, 1, lambda x: (x-cc)-ax*((x-cc)@ax), True)
    # gola de pelo em V
    for s in (1, -1): C = linha([T3(s*3, 306, 17), T3(s*24, 286, 19), T3(s*48, 272, 16)]+[np.array(M.tronco(M.yt+4, 90*s+d*s, 14*r)) for d in (10, 45, 80)], 8); nuvem(L, f'tufo_g{"d" if s > 0 else "e"}', 'branco', linha(C, 8), 17*r, ch, 2, lambda x: (x-np.array([0, R.cx, x[2]]))*[1, 1, 0]+UP*8)
    for i, y in enumerate((318, 356)): fecho(P, L, f'fecho{i}', T3(0, y, 16+i*3), FR, 25*r, r, ch, i == 1)
    # cauda para o alto, a esquerda da pessoa, com argola e cristal
    H = {'Spine': 1.}; S = Cone(M, P, [(430, 4, 4), (480, 14, 9)]); y = S(446, 180)[1]; q = lambda x, yy, d: np.array([x*r, y+d*r, R.Z(yy)]); C = linha([q(*p) for p in ((6, 428, -8), (48, 462, 34), (104, 432, 56), (136, 372, 62), (128, 306, 60), (120, 254, 56), (138, 220, 52), (166, 216, 50))], 30); t = np.linspace(0, 1, 30); ra = 15.5*r*np.interp(t, [0, .3, .8, 1], [1.1, 1.1, .95, .8])
    CF = np.stack([np.interp(np.linspace(0, 1, 240), t, C[:, j]) for j in range(3)], 1)
    ponto(P, 'cauda', lambda T, g: (P.mat(T, 'branco', -.24), P.forma(T, (abs(np.mod(((T.P[:, None]-CF[None])**2).sum(2).argmin(1)/239*8+.25, 1)-.5)-.22)*48*r*.9, 'listra'))); L.append(cano('cauda', 'cauda', C, ra, ra, [0, 1, 0], 11, H, 1.5)); e = norma(C[-1]-C[-3]); L.append(no_('cauda_a', 'ouro', C[-1], e, 14*r, 7*r, H, 11)); d = norma(np.array([.72, -.1, -.80])); p = C[-1]+e*7*r; L.append(cristal('cauda_c', 'gema', p+d*22*r, d, np.cross(d, [0, 1, 0]), 78*r, -26*r, 23*r, 17*r, H))
    # ombreira de cristal, so no lado esquerdo
    X = []; c = o(16, -4, 8); n = norma(np.array([-.66, -.52, .54])); hx = lambda a, b: [(np.sin(G(t))*(a if i % 2 == 0 else b)*k, np.cos(G(t))*(a if i % 2 == 0 else b)*k) for i, t in enumerate(range(0, 360, 36))]; X.append(sinal('ombro_o', 'ouro', c, n, UP, hx(50, 40), o.W, (-8*k, 2*k, 5*k), .92)); q, f, _, _ = plano(c, n, UP); H = hx(44, 32); A = np.array([[q(x*z, y*z, h*k) for x, y in H] for z, h in ((1., 3), (1., 7), (.52, 25), (.05, 35))])
    def cz(T, g): v = T.P-c; a = np.degrees(np.arctan2(v@np.cross(UP, n), v[:, 2])); i = np.floor(np.mod(a, 360)/36).astype(int); T.tinta(COR['cristal'][0], T.t*0-9); [T.tinta(COR['cristal'][w], np.where(np.isin(i, z), -9., 9.)) for w, z in ((1, (3, 4, 8, 2)), (2, (6, 9)))]; T.tinta(COR['cristal'][2], abs(np.mod(a, 36)*np.where(np.mod(a, 36) > 18, -1, 1)+np.where(np.mod(a, 36) > 18, 36, 0))*.5-1.)
    V, F, U = anel(A, tampa1=True, fora=n); cc = np.array(c)*[-1, 1, 1]; nn = n*[-1, 1, 1]
    def cz2(T, g): v = T.P-cc; a = np.degrees(np.arctan2(v@np.cross(UP, nn), v[:, 2])); i = np.floor(np.mod(a, 360)/36).astype(int); T.tinta(COR['cristal'][0], T.t*0-9); [T.tinta(COR['cristal'][w], np.where(np.isin(i, z), -9., 9.)) for w, z in ((1, (3, 4, 6, 1)), (2, (8, 9)))]
    ponto(P, 'ombro_c', cz2); X.append(cola(Peca('ombro_c', 'ombro_c', 'uniforme', V, F, U, 2.), o.W)); 
    for p in X: q = p.espelho(p.nome+'_e'); q.uvde = None; L.append(q)
    return L
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); L = pernas(M, 'perna'); H = {'Hips': 1.}; S = Cone(M, P, [(430, 4, 4), (480, 14, 9), (560, 40, 22), (620, 58, 30)])
    # saiote listrado de beira dourada, aberto na frente
    ti = lambda fa: (lambda T, g: (tigre(P, 4, True, fa)(T, g), [T.tinta(cc, d) for d in [np.minimum(g['d'], 99)-5] for cc, d in ((TINTA, d-1), (COR['ouro'][0], d))]))
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; q = lambda C: [(vi(a), y) for a, y in C]; pn = lambda nm, E, D, e, pt, nu=8, nv=8: par(L, painel(M, P, S, nm+f, *((q(E), q(D)) if not ft else (q(D), q(E))), e, W, pt, nu, nv, tras='listra'))
        pn('saia_a', [(12, 470), (20, 520), (30, 560), (46, 604)], [(74, 470), (72, 530), (66, 570), (47, 606)], 6, ti(.1)); pn('saia_b', [(56, 470), (60, 530), (68, 580), (82, 618)], [(94, 470), (94, 530), (93, 580), (83, 620)], 2, ti(.4))
        if ft: L += gomo(M, P, S, 'saia_t', 160, 200, 180, 470, 620, 9, 10, W, ti(.0), 7, 8, 'listra', .6)
    # cinto em trelica
    pt = lambda a, y, e=13: S(y, a, e*r); L.append(aro('cinto_a', 'ouro', np.array([pt(a, 446) for a in np.arange(0, 360, 15)]), 3.4*r, 3.4*r, UP, W, 7)); L.append(aro('cinto_b', 'ouro', np.array([pt(a, 478, 14) for a in np.arange(0, 360, 15)]), 3.4*r, 3.4*r, UP, W, 7)); A_ = np.arange(0, 360, 30)
    for i, a in enumerate(A_): L.append(bola(f'cinto_n{i}', 'ouro', pt(a, 446, 15), (8 if a in (0, 180) else 5.8)*r, W, 9)); L.append(bola(f'cinto_m{i}', 'ouro', pt(a+15, 478, 16), 5.8*r, W, 9)); [L.append(cano(f'cinto_x{i}{j}', 'ouro', np.array([pt(a, 446), pt(a+d/2, 462, 14), pt(a+d, 478, 14)]), 2.8*r, 2.8*r, UP, 6, W)) for j, d in enumerate((15, -15))]
    joelho_(M, P, L, 'joelho_o', 'ouro', [(0, -54), (22, -30), (44, -4), (22, 26), (0, 48), (-22, 26), (-44, -4), (-22, -30)], 6., 1., (0, -3), None, n=1); X = []; yk = M.D['juntas']['joelho'][1]; c = M.perna(yk-1*r, 0, 11*r); n = norma(c-M.perna(yk, 180, 0)); X.append(prisma(P, 'joelho', 'lilas', c, n, UP, [(0, 34*r), (18*r, 2*r), (0, -30*r), (-18*r, 2*r)], M.w_perna, 4*r, 9*r)); par(L, X); par(L, faixa(M, 'liga', 'ouro', [(yk-4*r+3*r*np.cos(G(a)), a) for a in np.linspace(40, 320, 15)], 4.4*r, M.w_perna, 4*r, .7, 20)); par(L, perna_ate(M, P, 'pano', 812, 895)); return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'mao', 'braco', .40, 3., 2.8); L = [p for p in L if not p.nome.startswith('mao')]; par(L, l.mao('mao', 4.6*g)); par(L, l.tubo('branco', .74, 3.4, None, 10, 4.)); par(L, [setattr(p, 'tipo', 'pano') or p for p in garras_mao(l, 'pano', 7.4*g, 20*g)]); par(L, l.aro_m('punho', 'ouro', 6*g, 5.*g, 4.4*g, 4.)); par(L, l.aro('boca', 'ouro', .76, 4.6*g, 4*g, 5*g)); d = l.dw; o = norma(l.pt(.9, 0, 9)-l.pt(.9, 180, 9))
    for i, a in enumerate((0, 180)): n = o if a == 0 else -o; c = l.pt(.90, a, 5*g); par(L, sinal(f'losa_o{i}', 'ouro', c, n, -d, [(0, 20*g), (15*g, 0), (0, -20*g), (-15*g, 0)], l.WL, (-3*g, 2*g, 4*g), .86)); par(L, prisma(P, f'losa{i}', 'pano', c+n*2*g, n, -d, [(0, 13*g), (9.5*g, 0), (0, -13*g), (-9.5*g, 0)], l.WL, 3*g, 5*g))
    return L
def botas(M, P):
    b, L, y0, yn = bota_(M, P, 846, 'sola', 5., 25, ((0, 10.), (.4, 8.), (1., 7.)), None, bico=12, gomo_=4.); r = P.R.r; WL = M.w_perna; pr = liso(P, 'branco'); par(L, barra(M, P, 'tufo_b', 'branco', 832, 866, 13.)); C = [M.perna(P.R.Y(844), a, 14*r) for a in np.arange(0, 361, 36)]; c0 = (C[0]+C[5])/2; nuvem(L, 'tufo', 'branco', C, 14*r, WL, 2, lambda x: (x-c0)*[1, 1, 0], True); par(L, aro('fita', 'verm', b.volta(P.R.Y(886), 9*r), 5.*r, 4*r, UP, b.W, 7))
    c = b.volta(P.R.Y(886), 13*r)[0]; fr = norma((c-M.perna(P.R.Y(886), 180, 0))*[1, 1, 0]); q, fim = laco('laco', 'verm', c, fr, UP, 23*r, b.W, .6, .19, .5); par(L, q); [par(L, borla(f'borla{i}', 'verm', p+UP*2, 6.6*r, 30*r, b.W)) for i, p in enumerate(fim)]; return L
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
