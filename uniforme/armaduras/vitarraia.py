"""Set Vitarraia, pelo conceito refs/vitarraia_*: tiara com gema e antenas, couraca de folhas com placas creme, asas largas com garras, saia de folhas com cauda, bracadeiras e grevas em ponta."""
from placas import *
COR = dict(pano=('45305F', '2F2044', '6A5089'), elmo=('45305F', '2F2044', '6A5089'), gola=('45305F', '2F2044', '6A5089'), ouro=('F7CC52', 'CF9430', 'FFEBA2'), noite=('2A1C3C', '1E142B', '45305F'), verde=('2FA177', '1F7458', '62C79C'), creme=('FFEBB8', 'DDBB80', 'FFF8E2'), coral=('FF6B78', 'D64558', 'FFA9AE'), veia=('7ADF9C', '52B878', 'B0F2C4'))
class Pinta(Tinta2):
    LISO = dict(creme=('creme', -.12, .95), roxo=('pano', -.20, .95), coral=('coral', -.15, .90), verde=('verde', -.2), sola=('ouro', -.3), fio=('ouro', -9.), gema=('verde', -.05, .75))
    def __init__(s, M): super().__init__(M, COR)
    def L_(s, T, A, p, w, o=None, c='ouro', ink=1.): ink and T.linha(A, p, w+ink, TINTA, o); T.linha(A, p, w, COR[c][0], o)
    def p_teal(s, T):
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1); e = lambda p: p+[(-x, y) for x, y in p[::-1]]
        for o, q in ((fr, [(42, 296), (49, 326), (51, 360), (45, 400), (20, 452)]), (1-fr, [(40, 296), (49, 330), (50, 360), (44, 400), (20, 446)])): s.forma(T, sdf(B, e(q)), 'verde', o); s.L_(T, B, q, 2.6, o)
        s.L_(T, B, [(80, 402), (54, 404), (36, 422)], 3., None); s.L_(T, B, [(49, 376), (38, 402), (22, 430)], 1.5, fr, 'creme', 0)
    def p_manga(s, T): s.mat(T, 'pano', -.22); k, a = s.no_braco(T); d = (abs(a-34-16*np.exp(-((k-1)/.12)**2))*.36-2.2); T.tinta(TINTA, d-1.); T.tinta(COR['ouro'][0], d)
    def p_perna(s, T): s.mat(T, 'pano', -.22); a, y = s.na_perna(T); d = abs(a+16)*.48-2.6; T.tinta(TINTA, d-1.); T.tinta(COR['ouro'][0], d)
    def p_greva(s, T):
        s.mat(T, 'verde', -.20); a, y = s.na_perna(T); A = np.stack([a*.55, y], 1); B = np.stack([abs(a)*.55, y], 1); s.L_(T, B, [(0, 918), (0, 850)], 1.8, None, 'creme', 0); s.L_(T, B, [(2, 916), (20, 890), (50, 850)], 1.8, None, 'creme', 0)
        c = np.cos(G(a)); d = y-(794+24*np.maximum(c, 0)**2-22*(1-c*c)+13); T.tinta(TINTA, d-1.); T.tinta(COR['creme'][0], d)
    def p_braca(s, T): s.mat(T, 'verde', -.20); k, a = s.no_braco(T); A = np.stack([abs(a)*.42, k*100], 1); s.L_(T, A, [(4, 190), (16, 160), (44, 134)], 2., None, 'creme', 0); d = (k-1.31-.10*np.sin(G(a))**2)*100; T.tinta(TINTA, d-1.); T.tinta(COR['creme'][0], d)
    def p_pe(s, T):
        s.mat(T, 'pano', -.18); b = s.bota; q = T.P-b.pt(0, b.f, b.so); g = -b.gi; c, n = np.cos(g), np.sin(g); X = q[:, 0]*c-q[:, 1]*n; Y = q[:, 0]*n+q[:, 1]*c; L_ = b.t-b.f; s.forma(T, np.maximum(abs(X)-np.interp(Y, [18, 34, .62*L_, .75*L_], [13, 25, 17, 14]), np.maximum(20-Y+abs(X)*.25, Y-.72*L_)), 'creme', (T.n[:, 2] > -.1)*1.); d = abs(Y-.80*L_+q[:, 2]*.22)-2.6; T.tinta(TINTA, d-1., (abs(X) > 14)*1.); T.tinta(COR['ouro'][0], d, (abs(X) > 14)*1.)
def folha_(P, w=5., nerv=True):
    def f(T, g):
        s = P; s.mat(T, 'verde', -.24); nerv and T.tinta(COR['creme'][0], np.maximum(abs(g['x'])-1.5, .12*g['L']-g['topo'])); d = np.where(g['v'] < .36, 9., np.minimum(g['lado'], g['fim'])-w); T.tinta(TINTA, d-.9); s.forma(T, d, 'creme', ink=0)
    return f
def cabelo(M, m): return m['V'].copy(), list(m['W'])
def capacete(M, P):
    D = M.D; W = {'Head': 1.}; L = []; e0 = D['olho']['c'][1]; hk = (e0-D['rosto'][0][0])/97; c = centro(M); ex = dict(masculino=0, feminino=7, robusto=5)[M.n]
    y = curva([0, 16, 40, 70, 100, 140, 180], [e0-45*hk, e0-47*hk, e0-46*hk, e0-40*hk, e0-34*hk, e0-28*hk, e0-26*hk]); e = curva([0, 50, 85, 130, 180], [5+ex, 6+ex, 7+ex, 8+ex, 8+ex]); f = lambda a, dy=0, z=0.: M.cabeca(a, M.linha(float(y(abs(a)))+dy), float(e(abs(a)))+z)
    A = np.array([f(a) for a in np.r_[np.arange(74, 180, 13), np.arange(-180, -73, 13)]]); L.append(cano('aro_t', 'ouro', A, 5.4, 3., UP, 7, W))
    # asas creme da testeira, de um contorno so de cada lado
    par(L, laje('testa', 'creme', lambda a, z, k: f(a, z, k), [(3, -6), (-10, -9), (-22, -15), (-34, -13), (-47, -3), (-36, 0), (-22, 0), (-8, 10), (3, 15)], W, (-3, 1.5, 4.5), .86))
    p = f(0, 0, 7); fr = norma(np.array([0, -1., .12])); L.append(losan(P, 'gem_m', p, fr, UP, 31*hk, 17, W, 'creme', None, (-5, 1.5, 4.5))); L.append(cristal('gema', 'gema', p+fr*4+UP*1, UP, [1, 0, 0], 20*hk, -20*hk, 10, 6, W))
    # antenas: saem da tiara, passam pela tempora, sobem e enrolam para dentro
    q = [f(-a, z, k) for a, z, k in ((26, 2, 1.5), (42, 3, 2), (58, 4, 4))]; X = -max(abs(q[2][0]), 56*hk); y1, z1 = q[2][1], q[2][2]; Q = q+[np.array([X-dx, y1+dy, z1+dz]) for dx, dy, dz in ((12, 8, -3), (28, 9, 1), (40, 8, 14), (41, 7, 30), (30, 6, 42), (18, 6, 38), (17, 6, 29), (23, 6, 26))]; C = linha(Q, 24); k = np.interp(np.linspace(0, 1, 24), [0, .2, .45, .62, .78, .92, 1], [2.6, 4.6, 7., 9.4, 6.4, 3.4, 2.2]); par(L, cano('antena', 'roxo', C, k, k, [0, 1, 0], 9, W, 1.8))
    b = C[15]; par(L, cano('coral_a', 'coral', C[13:20], k[13:20]*np.array([.55, 1.12, 1.2, 1.2, 1.18, 1.1, .5]), k[13:20]*np.array([.55, 1.12, 1.2, 1.2, 1.18, 1.1, .5]), [0, 1, 0], 10, W, 1.9)); return L
def peitoral(M, P):
    L = malha_tronco(M)+gola(M, P, 25, 40, 24.); R = P.R; r = R.r; ch = {'Chest': 1.}; WT = M.w_tronco; o = Ombro(M); X = abs(o.o[0])
    for p in L: p.tipo = 'manga' if p.nome.startswith('manga') else p.tipo
    for co in (False, True):
        for i, (w, y0, y1, e) in enumerate(((19, 398, 458, 0.), (28, 366, 430, 3.2), (37, 334, 400, 6.4), (43, 302, 368, 9.6)) if not co else ((17, 406, 460, 0.), (25, 372, 434, 3.2), (33, 338, 402, 6.4), (24, 292, 370, 9.6))): L += [kite(P, f'esf{i}{co}', 'escf', w+2.4, y0, y1+4., e-1.6, WT, co, alto=3.4), kite(P, f'esc{i}{co}', 'creme', w, y0, y1, e, WT, co, 12, alto=3.4)]
    P.geo['escf'] = (lambda T, g: T.tinta('8E6B3E', T.t*0-9),)+(np.array([0, 1.]),)*4+(np.ones(2), 1.)
    L.append(cristal('gema', 'gema', R.f(0, 304, 14), UP, [1, 0, 0], 17*r, -17*r, 11*r, 7*r, ch))
    # ombreiras: folhas verdes de beira creme em duas camadas, saindo do botao dourado
    for i, (a, t1, w, e0, dz) in enumerate(((62, .54, 50, 9, -5), (118, .54, 50, 9, -5), (0, .52, 54, 11, 1), (34, .34, 50, 17, 4), (-34, .34, 50, 17, 4))):
        a = -62 if i == 1 else a; b0 = np.array([-X*.60, o.o[1]-np.sin(G(a))*22*r, o.o[2]+(27+dz)*r]); m1 = M.braco(.02, a*.75, e0*r+5*r); m2 = M.braco(t1*.55, a, e0*r+6*r); fim = M.braco(t1, a, e0*r+17*r); par(L, petala(P, f'fol{i}', [b0, m1, m2, fim], w*r, np.array([m2-M.braco(t1*.55, a+180, 0)]*8), o.W, folha_(P, 5.6*r, False), (.50, .92, 1., .82, .03), .20, 8, 5, 'roxo'))
    par(L, [torno('botao', 'ouro', R.f(-46, 298, 21), [-.15, -.97, .18], UP, [(-16, 11*r), (0, 15.5*r), (4, 14*r), (4.5, 1)], ch, 14, dens=1.7), torno('botao_c', 'ouro', R.f(-46, 298, 25.5), [-.15, -.97, .18], UP, [(0, 9*r), (3, 7.5*r), (4, 1)], ch, 12, dens=1.7), torno('botao_t', 'ouro', R.f(-42, 296, 22, True), [-.1, .98, .15], UP, [(-16, 11*r), (0, 15.5*r), (4, 14*r), (4.5, 1)], ch, 14, dens=1.7)])
    # asas: raiz do botao ate o meio das costas, membrana com nervuras creme, beira coral, gancho e duas garras
    yb = R.f(-42, 296, 14, True)[1]; k = r**.75; ex = 0 if M.n != 'robusto' else X*.30; bx = lambda x, y, d: np.array([-(x*k+ex), yb+d*k, M.zy(R.Y(296))+(296-y)*k]); rz = lambda x, y: np.array([-(x+ex*.35), yb+2, M.zy(R.Y(y))]); Nv = 13; vs = np.linspace(0, 1, Nv); it = lambda P_, v: np.array([np.interp(v, np.linspace(0, 1, len(P_)), np.array(P_)[:, i]) for i in range(3)])
    I_ = [rz(40, 290), rz(45, 322), rz(54, 352), rz(64, 384)]; O_ = [bx(150, 262, 40), bx(158, 284, 44), bx(186, 312, 50), bx(206, 346, 54), bx(196, 376, 50), bx(190, 398, 48), bx(176, 430, 44), bx(158, 448, 38)]; G_ = []
    for v in vs:
        a, b = it(I_, v), it(O_, v); up = np.interp(v, [0, .3, .7, 1], [34, 16, 4, 12]); G_.append([a*(1-u)+b*u+UP*up*k*4*u*(1-u)*(1.15-.3*u)+np.array([0, 12*k*np.sin(np.pi*u), 0]) for u in np.linspace(0, 1, 9)])
    def memb(T, g):
        s = P; s.mat(T, 'verde', -9.); u, v = g['u'], g['v']; X_ = (1-u)*2*g['h']
        for v0, v1 in ((.16, .40), (.36, .72), (.62, .90)): T.tinta(COR['creme'][0], np.maximum(abs(v-(v0+(v1-v0)*u**1.2))*g['L']-(2.6-1.6*u), .06-u))
        d = np.minimum(np.minimum(X_, g['topo']), g['fim'])-9.5; T.tinta(TINTA, d-1.1); s.forma(T, d, 'coral', ink=0, corte=-9); e = u*2*g['h']-4.6; T.tinta(TINTA, e-1.); T.tinta(COR['ouro'][0], e)
    par(L, lamina(P, 'asa', G_, [0, 1, 0], ch, memb, dens=1.5)); G_ = np.array(G_); topo = G_[0]; par(L, cano('asa_t', 'coral', topo[1:], np.linspace(4.5, 7, 8)*k, np.linspace(4, 6, 8)*k, UP, 7, ch, 1.6)); t = topo[-1]; par(L, garra('gancho', 'coral', [topo[-2], t+UP*2*k, t+np.array([-16, 3, -6])*k, t+np.array([-22, 4, -22])*k, t+np.array([-13, 4, -30])*k], 8*k, [0, 1, 0], ch, 8, 10, (.8, 1., 1., .8, .45, .04)))
    for i, (x, y, q) in enumerate(((203, 340, 1.), (180, 410, .96))): c = bx(x, y, 53-6*i); par(L, garra(f'garra{i}', 'creme', [c+np.array([22, -2, 16])*k, c, c+np.array([-18, -2, -22])*k, c+np.array([-23, -4, -50])*k, c+np.array([-19, -6, -78])*k], 18*k*q, [0, 1, 0], ch, 9, 10, (.55, 1., .98, .72, .40, .03)))
    return L+punho(M, 'roxo', 'ouro')
def calca(M, P):
    L = pernas(M, 'perna'); R = P.R; r = R.r; W = lambda V: w_saia(M, V); Y = R.Y; T = T_(M)
    F_ = lambda nome, a0, a1, a2, y0, y1, y2, e0, e1: par(L, aba(M, P, nome, [(a0, y0), (a0+(a2-a0)*.12-4, y1), (a2-.5, y2)], [(a1, y0), (a1+(a2-a1)*.12+4, y1), (a2+.5, y2)], lambda v: e0+(e1-e0)*v, W, folha_(P, 5.2), 7, 8)[0])
    for i, (a0, a1, a2, y2) in enumerate(((8, 52, 38, 566), (44, 94, 74, 588), (86, 136, 106, 588), (128, 174, 142, 566))): F_(f'fa{i}', a0, a1, a2, 470, 520, y2, 5, 17)
    for i, (a0, a1, a2, y2) in enumerate(((4, 60, 50, 516), (54, 126, 90, 528), (120, 176, 130, 516))): F_(f'fb{i}', a0, a1, a2, 440, 478, y2, 12, 23)
    for c in (0, 180):
        for i, (w, y0, y1, e) in enumerate(((14, 476, 562, 17), (18, 438, 520, 21))): o, s = aba(M, P, f'bico{c}{i}', [(c-w, y0), (c-w*.9, y0+30), (c-.6, y1)], [(c+w, y0), (c+w*.9, y0+30), (c+.6, y1)], lambda v, e=e: e+2*v, w_frente(M, 60) if c == 0 else W, lambda T_a, g: (P.mat(T_a, 'creme', -.24), T_a.tinta(COR['creme'][1], abs(g['x'])-.8)), 7, 7); L += o
    for y, e, k in ((440, 12, 1.),): C = np.array([T(Y(y), a, e) for a in np.arange(0, 360, 20)]); L.append(aro('cinta', 'ouro', C, 7*r, 5*r, UP, W, 8))
    # cauda aberta no meio, roxa com nervuras verdes e beira coral dos dois lados
    def cauda(T_a, g):
        s = P; s.mat(T_a, 'pano', -.24); u, v = g['u'], g['v']
        for u0, u1 in ((.28, .16), (.52, .44), (.76, .74)): T_a.tinta(COR['veia'][0], abs(u-(u0+(u1-u0)*v+.05*np.sin(v*3.1)))*2*g['h']-1.7)
        d = np.minimum(np.minimum(u, np.where(v > .22, 1-u, 9))*2*g['h'], (1-v)*g['L']-14*np.sin(np.pi*u)*0)-8.5; T_a.tinta(TINTA, d-1.1); s.forma(T_a, d, 'coral', ink=0)
    TT = T_(M); E = curva2(linha([(92, 500), (96, 620), (100, 720), (106, 812)], 12)); D_ = curva2(linha([(179, 500), (178, 590), (168, 690), (156, 766)], 12)); ev = lambda v: 4+58*v**1.35
    def sup(u, v, e): a0, y0 = E(v); a1, y1 = D_(v); y = y0*(1-u)+y1*u-34*np.sin(np.pi*u)*max(v-.55, 0)/.45; return TT(Y(y), a0*(1-u)+a1*u, ev(v)+e)
    q = placa('cauda', 'cauda', sup, 13, 12, 2.6, W, fundo=0., dens=1.6); P.liga('cauda', q.V, 12, 13, 1, cauda); t = verso('cauda_v', 'cauda_v', sup, 13, 12, W, -.6, 1.4); P.liga('cauda_v', t.V, 12, 13, 0, cauda); par(L, [q, t])
    yk = M.D['juntas']['joelho'][1]; c = M.perna(yk-6, 350, 3.); par(L, losan(P, 'joelho', c, [-.17, -1, .04], UP, 48*r, 33*r, {'RightUpperLeg': .5, 'RightLowerLeg': .5}, 'creme', (COR['creme'][1], .62, .7), (-9, 2, 13), .30)); return L
def luvas(M, P):
    l = Luva(M); g = M.g**.5; L = []; par(L, l.mao('roxo', 1.8)); par(L, l.tubo('braca', .24, 6.5, lambda a: .10*np.sin(G(a))**2, 12, 5.4)); d = l.dw
    for i, (a, k0, k1, w, e) in enumerate(((0, .74, -.30, 36, 18), (72, .62, -.02, 34, 15), (-72, .62, -.02, 34, 15))): b = [l.pt(k, a, 4+z) for k, z in ((k0, 3), (k0-.22, 5), (k0-.42, 7))]; o = norma(l.pt(.2, a, 9)-l.pt(.2, a, 0)); fim = l.pt(.05, a, 6)+o*e*.8*g-d*(.05-k1)*100*g; par(L, petala(P, f'pt{i}', b+[l.pt(.05, a, 6)+o*e*.45*g, fim], w*g, o, l.W, (lambda T, g_: P.mat(T, 'creme', -.24)) if i else folha_(P, 8*g, False), (.04, .66, 1., .74, .03), .26, 8, 5))
    par(L, l.aro_m('punho', 'ouro', -2, 8.5*g, 6*g, 3.)); J, K = M.p('RightHand'), M.p('RightMiddleProximal') if 'RightMiddleProximal' in M.J else M.p('RightHand')+d*30; o = norma(M.braco(1., 0)-M.braco(1., 180)); q = norma(np.cross(d, o)); c = J+d*20*g+o*(11.5*g); par(L, laje('dorso', 'creme', lambda x, y, z: c+q*x*g+d*y*g+o*(z-abs(x)*.16)*g, [(-13, -16), (13, -16), (12, 0), (0, 21), (-12, 0)], {'RightHand': 1.}, (-4, 1, 2.6), .84)); return L
def botas(M, P):
    b = P.bota = Bota(M); R = P.R; r = R.r; L = []; Y = R.Y; y0 = Y(794); yn = b.yf-10; par(L, b.pe('pe', 'sola', 1.6)); par(L, solado2(b, 'sola', 21, 4., 6, 0.)); dy = lambda a: 24*max(np.cos(G(a)), 0)**2-22*np.sin(G(a))**2
    par(L, b.cano('greva', [(y0, 8.), (y0+34, 5.5), (Y(860), 4.), (yn-4, 4.4), (yn+3, 0.)], dy)); par(L, b.aro('boca', 'creme', y0, 5.4*r, 4*r, 8., dy)); WL = M.w_perna
    par(L, petala(P, 'ponta', [M.perna(y0+70, 352, 5), M.perna(y0+46, 352, 7), M.perna(y0+22, 352, 8), M.perna(y0-4, 352, 12), M.perna(y0-30, 352, 17)], 34*r, [-.14, -1, 0], WL, lambda T, g: (P.mat(T, 'creme', -.24), T.tinta(COR['creme'][1], abs(g['x'])-.8)), (.04, .66, 1., .72, .03), .22, 8, 5))
    par(L, b.aro('torn', 'ouro', yn-9, 8.5*r, 6*r, 6.4)); return L
TEX = dict(calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
