"""Set Bicavela, pela prancha refs/dobracula-e-companhia/04-*: elmo de lagarto do mar com barbatanas coral, boia de salva-vidas no pescoco com lenco amarrado, gola de penas azuis, bermuda de barra dobrada, cauda com vela e pes de garra."""
from dobra import *
COR = dict(pano=('2A6CC0', '1A4788', '62A0E8'), elmo=('2A6CC0', '1A4788', '7CB4F2'), azul=('2A6CC0', '1A4788', '62A0E8'), marinho=('30327A', '1E1F54', '5054A6'), coral=('F4544E', 'BE3038', 'FF938A'), creme=('FFF1E0', 'DDC6B0', 'FFFFFF'), branco=('F4F1F4', 'BFBCCB', 'FFFFFF'), menta=('AEE0C6', '7DB69E', 'DDF8EA'), gola=('1C5A5C', '103C3E', '3E8886'), pena=('3C4EB6', '27337F', '6C80E2'), claro=('93A9E8', '6C82C6', 'C4D2FA'), ouro=('F4F1F4', 'BFBCCB', 'FFFFFF'), sola=('30327A', '1E1F54', '5054A6'), noite=('1C2450', '121838', '30327A'))
class Pinta(Dobra):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'elmo', -.14); a, y = s.az(T); s.risco(T, T.P[:, 0]-s.M.cab.X0, 'branco', 4.4, .9, ((T.P[:, 1] > centro(s.M)[1]-10) & (y < 4))*1.)
    def p_camisa(s, T):
        """tronco azul com o ventre claro em gomos"""
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); x, y = A[:, 0], A[:, 1]; B = np.stack([abs(x), y], 1); s.forma(T, sdf(B, [(0, 292), (30, 292), (34, 340), (24, 392), (28, 470), (0, 470)]), 'creme', fr); s.forma(T, sdf(B, [(0, 290), (25, 290), (28, 340), (18, 394), (22, 470), (0, 470)]), 'menta', fr)
        for h in (336, 362, 386, 410): s.risco(T, np.maximum(abs(y-h-6*(1-(x/28)**2))-0, 0), 'menta', 0, .8, fr*(abs(x) < 24))
        s.forma(T, sdf(B, [(0, 330), (30, 316), (40, 380), (20, 440), (0, 452)]), 'pena', 1-fr); s.tira(T, B, [(30, 316), (40, 380), (20, 440)], 2., 'creme', 1-fr)
    def p_manga(s, T): s.mat(T, 'pano', -.22); k, a = s.no_braco(T); s.forma(T, 26-abs(abs(a)-90)*.4-9-(k > 9)*99, 'pano', None, 0)
    def p_perna(s, T): s.mat(T, 'marinho', -.22); a, y = s.na_perna(T); s.risco(T, (a+20)*.6, 'marinho', 0, .8); A = np.stack([a*.6, y], 1); s.tira(T, A, [(-52, 458), (-36, 480), (-34, 512)], 2.4, 'creme'); s.tira(T, A, [(52, 458), (40, 480), (40, 506)], .1, 'marinho')
    def p_bota(s, T): s.mat(T, 'pano', -.2)
    def p_pe(s, T): s.mat(T, 'pano', -.2); X, Y, H, L = s.pe_xy(T); x = abs(X); s.forma(T, np.maximum(x-9-.20*np.maximum(.86*L-Y, 0), np.maximum(.12*L-Y, Y-.72*L)), 'menta', (T.n[:, 2] > -.15)*1.); [s.risco(T, X-k*(8+.11*np.maximum(.86*L-Y, 0)), 'menta', 0, .8, ((x < 9+.20*np.maximum(.86*L-Y, 0)) & (T.n[:, 2] > -.1) & (Y < .72*L))*1.) for k in (-1, 0, 1)]
    def p_braco(s, T): s.mat(T, 'pano', -.2)
MATERIAIS = ('elmo:casco focinho:casco crista:laca face:laca tronco:tronco manga:manga gola:couro bacia:tecido perna:tecido barra:tecido canela:couro boia:casco lenco:tecido pena:liso cauda:couro vela:tecido corda:tecido mao:couro cano:couro pe:couro barbatana:laca', 'ouro:laca creme:laca branco:laca coral:laca noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 12, 28, 42, 54, 64, 74, 86, 100, 130, 180], [e-52*k, e-55*k, e-58*k, e-56*k, e-50*k, e-40*k, e-28*k, e-8*k, e+6*k, e+12*k, e+14*k])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=34, feminino=14, robusto=26)[M.n], 0., 96)
RAIAS = lambda P: lambda T, g: (P.mat(T, 'coral', -.24), T.tinta(P.C['coral'][1], abs(np.mod(g['u']*4, 1)-.5)*g['h']*.5-.7))
def capacete(M, P):
    q = Topo(M); f = q.f; W = {'Head': 1.}; L = capacho(M, P, _B(M), ('creme', 6.4))[0]
    # cabeca do lagarto: testa baixa que avanca, narinas e sobrancelhas
    A = [[q(x*w, (t+b)/2+(b-t)/2*h, d-5*(1-abs(x))) for x, h in ((-1, .6), (-1, -.1), (-.78, -.75), (-.36, -1), (0, -.86), (.36, -1), (.78, -.75), (1, -.1), (1, .6), (.5, 1), (0, 1), (-.5, 1))] for d, w, t, b in ((-14, 48, -95, -58), (-40, 47, -92, -52), (-58, 40, -87, -52), (-70, 31, -82, -55), (-76, 17, -76, -60))]
    def fo(T, g):
        P.mat(T, 'elmo', -.3); x, d = abs(T.P[:, 0]-q.c[0])/f, T.P[:, 1]-q.c[1]; z = (T.P[:, 2]-q(0, 0)[2])/q.k; T.tinta(COR['elmo'][1], np.maximum(abs(x-20-(d+66)*.15)-.8, d+30)); P.forma(T, np.hypot((d+40)/1.7, z-76)-4.4, 'noite', (x > 24)*1.); T.tinta('FFFFFF', np.hypot(d+42, z-77.4)-1.7, (x > 24)*1.)
    ponto(P, 'focinho', fo); L.append(aneis('focinho', 'focinho', A, W, 2.)); dois(M, L, ovo('narina', 'azul', q(13, -83, -66), 10*f, 9*f, 7*f, W, 10)); dois(M, L, ovo('narin2', 'noite', q(13, -80, -74), 4*f, 2.4*f, 2.6*f, W, 8))
    L.append(corda_('labio', 'creme', [q.sup(a, dy, ELMO+6) for a, dy in ((-74, -30), (-56, -48), (-38, -55), (-18, -50), (0, -46), (18, -50), (38, -55), (56, -48), (74, -30))], 5.2*f, W, 22, 7))
    for i, (C, w) in enumerate((([(0, -88, -18), (0, -120, -14), (0, -152, 2), (0, -188, 40)], 56), ([(0, -90, 24), (0, -116, 38), (0, -136, 58), (0, -152, 88)], 44), ([(0, -66, 46), (0, -78, 64), (0, -88, 84), (0, -92, 108)], 36))): L.append(quilha(f'crista{i}', 'coral', [q(*p) for p in C], w, 13*f, W)); 
    rosto_(M, L, q, 'branco', [(66, -30), (80, -34), (90, -14), (90, 16), (80, 44), (64, 58), (58, 38), (66, 12), (64, -8)], 7.); return L
def peitoral(M, P):
    L = tronco_(M, P, (17, 34, 15.)); R = P.R; r = R.r; ch = {'Chest': 1.}; wo = w_ombro(M); T3 = no_tronco(P)
    for p in L:
        if p.nome == 'beira_gola': p.tipo = 'creme'
    # penas do ombro, por baixo da boia
    sj = capa_base(M, P, lambda a: 356, lambda a: .9, 8.); pe = lambda T, g: (P.mat(T, 'pena', -.24), T.tinta(COR['pena'][1], abs(g['x'])-.8), T.tinta(TINTA, g['d']-1.2))
    for i, (a, v) in enumerate(((44, 1.10), (66, 1.42), (88, 1.5), (112, 1.45), (136, 1.36), (162, 1.40))): par(L, pena_ombro(P, sj, f'pena_a{i}', -a, .62, v, 46, 5, 22, wo, pe, sobe=6))
    for i, (a, v) in enumerate(((36, .90), (56, 1.12), (78, 1.26), (100, 1.26), (124, 1.16), (150, 1.12), (174, 1.1))): par(L, pena_ombro(P, sj, f'pena_b{i}', -a, .50, v, 44, 10, 26, wo, pe, sobe=16))
    # aba clara do colete, abaixo da boia, e o cos em bico
    for s in (1, -1): L.append(corda_(f'aba{s}', 'creme', [T3(s*x, y, 6) for x, y in ((16, 346), (26, 357), (42, 350), (58, 332))], 3.6*r, ch, 10))
    C = np.array([M.tronco(R.Y(440+(16*np.exp(-(min(a, 360-a)/16)**2))), a, 5*r) for a in np.arange(0, 360, 12)]); L.append(aro('cos', 'creme', C, 6*r, 3.8*r, UP, M.w_tronco, 8))
    # boia: aro grosso aberto na frente, com as pontas chanfradas
    cy = R.cx; zb = M.p('RightUpperArm')[2]; X = 82*r*(1.06 if M.n == 'robusto' else 1.); an = np.linspace(7, 353, 34)
    def cb(a): c = np.cos(G(a)); return np.array([X*np.sign(np.sin(G(a)))*abs(np.sin(G(a)))**.85, cy-c*(82 if c > 0 else 64)*r-2*r, zb+(4-(34 if c > 0 else 20)*c)*r+(26*r if M.n == 'robusto' else 22*r)])
    C = np.array([cb(a) for a in an]); ra = 20*r*np.r_[.9, 1.02, np.full(30, 1.04), 1.02, .9]; q = cano('boia', 'boia', C, ra, ra*.92, UP, 14, ch, 1.4); c0 = np.array([0, cy, 0])
    ponto(P, 'boia', lambda T, g: (P.mat(T, 'coral', -.24), P.forma(T, (abs(np.mod(np.degrees(np.arctan2(T.P[:, 0], -(T.P[:, 1]-cy)))/45, 1)-.5)-.25)*52*r, 'creme'))); L.append(q)
    # lenco amarrado atras, com as pontas voando para a esquerda da pessoa
    p = cb(142)+np.array([6, 14, 8])*r; L.append(ovo('lenco_n', 'coral', p, 11*r, 11*r, 13*r, ch, 10)); q2 = cb(160); L.append(corda_('lenco_v', 'creme', [cb(120)+np.array([14, 4, 16])*r, p+np.array([-3, 0, 4])*r, cb(168)+np.array([0, 14, 16])*r], 6*r, ch, 9, 7)); lp = lambda T, g: (P.mat(T, 'creme', -.24), T.tinta(COR['creme'][1], abs(g['x'])-.8, (g['v'] < .7)*1.), P.forma(T, (.70-g['v'])*g['L']+abs(g['x'])*1.1, 'coral'), T.tinta(TINTA, g['d']-1.4))
    for i, (D, w) in enumerate((([(0, 0, 0), (32, 20, 14), (78, 38, 32), (132, 44, 16)], 46), ([(0, 0, -4), (34, 22, -14), (76, 40, -40), (124, 48, -84)], 46))): L += petala(P, f'lenco{i}', [p+np.array(d)*r for d in D], w*r, [.2, -.7, .7], ch, lp, (.25, .8, 1., .8, .04), .16, 10, 5)
    return L+punho(M, 'pano', None)
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); H = {'Hips': 1.}; L = calcao(M, P, 'perna', [(585, 10), (608, 15), (630, 19), (648, 18)], 5., 1.4); par(L, barra(M, P, 'barra', 'marinho', 628, 666, 24, 3.)); q = canela(M, 640, 836, 12); q.tipo = 'azul'; par(L, q); S = Cone(M, P, [(430, 3, 3), (480, 8, 6)]); C = np.array([S(452, a, 4*r) for a in np.arange(0, 360, 15)]); L.append(aro('cos', 'marinho', C, 11*r, 4*r, UP, W, 8))
    # cauda: sai das costas, desce e vira para a esquerda da pessoa
    y = S(480, 180)[1]; k = r; q = lambda x, yy, d: np.array([x*k, y+d*k, R.Z(yy)]); X = [(2, 500, -8), (18, 556, 30), (56, 624, 58), (112, 662, 66), (172, 652, 60), (222, 616, 48), (246, 592, 42)]; C = linha([q(*p) for p in X], 22); t = np.linspace(0, 1, 22); ra = 27*k*np.interp(t, [0, .2, .5, .8, 1], [.9, 1., .86, .52, .34]); T_a = norma(np.gradient(C, axis=0))
    def ca(T, g): i = ((T.P[:, None]-C[None])**2).sum(2).argmin(1); v = T.P-C[i]; n = np.cross(T_a[i], [0, 1., 0]); n = n*np.where(n[:, 2:] > 0, 1, -1); h = (v*norma(n)).sum(1); P.mat(T, 'azul', -.2); P.forma(T, h+ra[i]*.22, 'claro'); T.tinta(COR['claro'][1], np.maximum(abs(np.mod(i/2.2, 1)-.5)*12-1., h+ra[i]*.3))
    ponto(P, 'cauda', ca); L.append(cano('cauda', 'cauda', C, ra, ra*.9, [0, 1, 0], 12, H, 1.4)); Q = lambda i, h, dx=0.: C[i]+norma(np.cross([0, 1., 0], T_a[i]))*(-1 if np.cross([0, 1., 0], T_a[i])[2] < 0 else 1)*h*k+T_a[i]*dx*k
    for j, (i, h, w) in enumerate(((9, 58, 44), (12, 66, 46), (15, 50, 36))): L.append(quilha(f'barbatana{j}', 'coral', [Q(i, 8), Q(i, h*.5, 3), Q(i, h, 18)], w*k, 9*k, H, (0, 1, 0), (1., .8, .5, .04), 7))
    a, b, c = Q(15, 14, 4), Q(20, 12, 0), Q(16, 138, 4)
    def ve(T, g, a=a, b=b, c=c):
        P.mat(T, 'creme', -.24); o = (a+b+c)/3; v = T.P-o; x, z = v[:, 0]/k, v[:, 2]/k; d = np.min([np.linalg.norm((T.P-p)-(np.clip(((T.P-p)@(s-p))/((s-p)@(s-p)), 0, 1))[:, None]*(s-p), axis=1) for p, s in ((a, b), (b, c), (c, a))], 0)/k; P.forma(T, d-7, 'coral'); T.tinta(TINTA, d-1.3); A = np.stack([x, -z], 1); P.listra(T, A, [(-25, 22), (-8, 18), (0, 2), (10, -6), (20, 0), (17, 9), (9, 7)], 6.5, 'azul', None, (.2, 1.3, 1.1, .8, .5, .1), 0); P.listra(T, A, [(-25, 23), (0, 22), (24, 21)], 3.4, 'azul', None, (.2, 1., .1), 0)
    L += lamina(P, 'vela', [[(a*(1-u)+b*u)*(1-v)+c*v+np.array([0, 5*np.sin(np.pi*u)*(1-v), 0])*k+(c-a)*0 for u in np.linspace(0, 1, 6)] for v in (0, .2, .4, .6, .8, .985)], [0, -1, 0], H, ve, None, 2.); L.append(corda_('vela_m', 'creme', [b-(c-b)*.05, (b+c)/2, c], 3.*k, H, 6))
    c = C[-2]; n = T_a[-2]; L.append(no_('corda_n', 'marinho', c, n, 14*k, 6*k, H, 10)); L.append(no_('corda_m', 'azul', c-n*10*k, n, 13*k, 5*k, H, 10)); L.append(cano('corda_l', 'marinho', np.array([c+np.array([np.sin(G(a))*15, 0, -34-np.cos(G(a))*-28])*k for a in np.arange(0, 360, 22.5)]), 4.4*k, 4.4*k, [0, 1, 0], 7, H, 1.7, volta=True)); return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'mao', None); L.clear(); mao_(P, l, L, 'azul', 'creme'); par(L, l.tubo('braco', .06, 5., None, 12, 4.)); par(L, l.aro_m('punho', 'branco', -3, 8.5*g, 7*g, 4.4)); dy = lambda a: .12-.26*np.exp(-((a+180) % 360-180)**2/900.); par(L, aro('boca', 'branco', np.array([l.pt(max(dy(a), 0), a, 6.5*g)+l.dw*min(dy(a), 0)*110*g for a in l.an]), 6*g, 5*g, l.dw, l.W)); d = l.dw; o = norma(l.pt(.5, 0, 9)-l.pt(.5, 180, 9)); s = np.cross(d, o)
    for i, (k0, h, z) in enumerate(((.26, 22, 52), (.62, 18, 40))): b = l.pt(k0, 0, 3); par(L, quilha(f'barbatana{i}', 'coral', [b, b+o*h*.6*g-d*z*.35*g, b+o*h*g-d*z*g], 34*g*(1-.2*i), 9*g, l.W, s, (1., .85, .5, .04), 7)); par(L, quilha(f'barbatan_b{i}', 'branco', [b+d*12*g, b+o*h*.35*g-d*z*.05*g, b+o*(h*.8+3)*g-d*z*.5*g], 13*g, 12*g, l.W, s, (.8, 1., .6, .05), 7))
    return L
def botas(M, P):
    dy = lambda a: 34*max(np.cos(G(a)), 0)**3-8; b, L, y0, yn = bota_(M, P, 742, 'sola', 2., 13, ((0, 9.), (.14, 8.), (.5, 5.), (1., 5.)), dy, bico=0); r = P.R.r; WL = M.w_perna; par(L, b.aro('boca', 'branco', y0, 7*r, 5.4*r, 9.*r, dy)); dedos_(M, P, b, L, 'creme', 3, 16., 25, 34, 14); par(L, b.aro('torn', 'branco', yn-22*r, 9*r, 7*r, 6*r, lambda a: 6*np.cos(G(a)))); par(L, b.aro('tor2', 'azul', yn+2*r, 8*r, 6*r, 4*r))
    c = M.perna(P.R.Y(812), 0, 9*r); par(L, voluta('onda', 'creme', c, norma(c-M.perna(P.R.Y(812), 180, 0)), UP, [(x*r, y*r) for x, y in ((-14, -34), (-17, -12), (-10, 10), (6, 18), (18, 6), (14, -8), (5, -4))], 8*r, 4*r, WL, (.1, 1., 1.2, 1.1, .8, .3), 18)); return L
ESCONDE = {}
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
