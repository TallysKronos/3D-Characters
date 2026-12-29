"""Set Anubitie, pela prancha refs/dobracula-e-companhia/10-*: diadema de orelhas altas com flores e veu pregueado, peitoral de losango, balanca dourada nos ombros, faixa vermelha amarrada, saia de paineis e ataduras nos bracos."""
from dobra import *
COR = dict(pano=('2D2A5C', '1B1940', '56528E'), elmo=('2D2A5C', '1B1940', '56528E'), ouro=('FFCB34', 'CF901E', 'FFF0A0'), verm=('C81F44', '8E102C', 'F0607C'), creme=('FFEFD8', 'E0C4A4', 'FFFBF2'), gola=('2D2A5C', '1B1940', '56528E'), sola=('2D2A5C', '1B1940', '56528E'), noite=('1A1838', '100F26', '2D2A5C'))
class Pinta(Dobra):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'elmo', -.14)
    def p_camisa(s, T): s.mat(T, 'pano', -.22)
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T): s.mat(T, 'pano', -.22)
    def p_bota(s, T): s.mat(T, 'pano', -.2)
    def p_pe(s, T): s.mat(T, 'pano', -.2)
    def p_atadura(s, T): s.mat(T, 'creme', -.2); k, a = s.no_braco(T); z = (k-1)*100+7*np.sin(G(a)); s.risco(T, abs(np.mod(z, 17)-8.5)-7.6, 'creme', 0, .9)
MATERIAIS = ('elmo:tecido tiara:ouro orelha:laca flor:tecido veu:tecido tronco:tronco manga:manga antebraco:pele gola:couro peito:casco bacia:tecido perna:calca faixa:tecido saia:laca atadura:tecido mao:couro cano:couro pe:couro', 'ouro:ouro verm:tecido creme:tecido noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 12, 28, 42, 54, 64, 76, 90, 120, 180], [e-56*k, e-58*k, e-60*k, e-58*k, e-52*k, e-46*k, e-42*k, e-42*k, e-42*k, e-42*k])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=34, feminino=14, robusto=26)[M.n], 0., 400)
def capacete(M, P):
    q = Topo(M); f = q.f; W = {'Head': 1.}; L = capacho(M, P, _B(M), ('ouro', 5.))[0]; b = _B(M)[1]; bb = lambda a: (float(b(abs(a)))-q.e)/q.k; s_ = q.sup
    # diadema de pontas
    for s in (1, -1): L += piram(f'tiara{s}', 'ouro', lambda a, y, z, s=s: s_(a*s, y, z), [(0, bb(0)+15), (9, bb(9)+4), (26, bb(26)+4), (58, bb(58)+4), (64, bb(64)-8), (44, bb(44)-10), (31, bb(31)-26), (24, bb(24)-12), (12, bb(12)-10), (0, bb(0)-24)], ELMO+3*f, 5*f, W, (22, bb(22)-4), 2, None, fundo=2., fr=np.array([s*.5, -1, .3]))
    # orelhas: contorno dourado, vermelho em cima e claro embaixo, metade de dentro azul
    def pin(s):
        def g(T, x, t, fr, la):
            x = x*s; P.mat(T, 'pano', -.3); d = np.where(fr, -(x+.12)*24, 9.); P.forma(T, d, 'creme'); [T.tinta(COR['creme'][1], np.where(d < -1, abs(t-z+.06*x)*120-.8, 9.)) for z in (.16, .30, .60, .72)]; P.forma(T, np.maximum(d, (.44+.10*x-t)*120), 'verm'); P.forma(T, np.where(fr & (x > -.12), np.minimum((1-x)*26*f-5, (.86-t)*120), 9.), 'ouro'); T.tinta(COR['ouro'][0], np.where(~fr, (.90-t)*120, 9.))
        return g
    for s in (1, -1): L.append(orelha4(P, f'orelha{s}', q(36*s, -70, 6), q(70*s, -204, 16), 37*f, 16*f, W, pin(s), ((0, .62), (.18, .84), (.36, 1.), (.52, .76), (.68, .51), (.84, .27), (1., .02)), (-.18*s, -1, .08)))
    # flores e o veu pregueado
    for s in (1, -1):
        c = q(54*s, -40, -14); n = norma(np.array([s*.8, -.6, .1])); qq, _, _, _ = plano(c, n, UP); X = []
        for i in range(5): a = G(72*i); X.append(ovo(f'flor{i}{s}', 'verm', qq(np.sin(a)*11.5*f, np.cos(a)*11.5*f, 4*f), 9*f, 9*f, 9*f, W, 9))
        L += X; L.append(bola(f'flor_m{s}', 'verm', qq(0, 0, 10*f), 6*f, W, 9)); L.append(torno(f'flor_o{s}', 'ouro', qq(0, 0, 14*f), n, UP, [(0, 3*f), (2*f, .5)], W, 7))
    zi = lambda i: (0 if i % 2 else 1)
    def camada(nome, a0, a1, n, y0, y1, r0, r1, barra):
        an = np.linspace(a0, a1, n); G_ = []
        for v in np.linspace(0, 1, 7):
            R_ = r0+(r1-r0)*v**.8; G_.append([q(np.sin(G(a))*(R_+5*zi(i)*v), y0+(y1-y0)*v+(5*zi(i)-4)*v*v, 4-np.cos(G(a))*(R_*1.02+5*zi(i)*v)) for i, a in enumerate(an)])
        def ve(T, g): P.mat(T, 'creme', -.24); T.tinta(COR['creme'][1], (np.mod(g['u']*(n-1)/2, 1)-.5)*g['h']*4/(n-1)); P.forma(T, g['fim']-barra, 'verm'); T.tinta(TINTA, g['fim']-1.3)
        G_ = np.array(G_); cc = q(0, 0, 4); L.extend(lamina(P, nome, G_, lambda K: (np.asarray(K)-cc)*[1, 1, 0], W, ve, None, 1.6))
    camada('veu_a', 74, 286, 23, -44, 92, 55, 78, 9); camada('veu_b', 82, 278, 21, -46, 40, 60, 74, 0.1); 
    for s in (1, -1): G_ = [[q(s*(50+18*v+x*3), -34+116*v, -20+6*v+x*22) for x in (-.2, .3, .8, 1.3)] for v in np.linspace(0, 1, 6)]; L += lamina(P, f'veu_c{s}', G_, [s, -.3, 0], W, lambda T, g: (P.mat(T, 'creme', -.24), T.tinta(COR['creme'][1], abs(g['u']-.5)*2*g['h']-.8), P.forma(T, g['fim']-9, 'verm'), P.forma(T, g['lado']-3, 'verm')), None, 1.7)
    return L
def peitoral(M, P):
    R = P.R; r = R.r; ch = {'Chest': 1.}; T3 = no_tronco(P); WT = M.w_tronco; L = camisa(M, P, 'camisa', None, 0., 1, 'manga', 3.); par(L, antebraco(M, .06, .60)); par(L, tubo_b(M, P, 'manga_b', 'pano', [(.42, -6), (.43, 1.5), (.60, 1.5), (.80, 1.5), (1., 1.), (1.12, -3), (1.14, -6)])); L += gola(M, P, 16, 24, 13, False)
    par(L, aro('bracel', 'ouro', np.array([M.braco(.42, a, 1.5*r) for a in np.arange(16)*22.5]), 11*r, 5*r, norma(M.braco(.6, 0)-M.braco(.3, 0)), M.w_braco, 8)); o = Ombro(M); par(L, aro('cava', 'pano', np.array([M.braco(.09, a, 3*r) for a in np.arange(16)*22.5]), 5*r, 5*r, norma(M.braco(.3, 0)-M.braco(.05, 0)), o.W, 7))
    # gola de ouro em abas, losango lapidado e o V de baixo
    placa_t(M, P, L, 'peito_a', 'ouro', [(8, 296), (20, 276), (48, 278), (72, 292), (58, 312), (34, 318)], 7., 5., (40, 294), None); placa_t(M, P, L, 'peito_t', 'ouro', [(1, 372), (1, 344), (30, 310), (56, 286), (74, 292), (50, 326)], 7., 4., (42, 312), None, 2., True); placa_t(M, P, L, 'peito_b', 'ouro', [(1, 424), (1, 404), (36, 362), (58, 352), (50, 378)], 6., 4., (24, 388), None)
    c = T3(0, 340, 12); L.append(prisma(P, 'peito_l', 'verm', c, [0, -1, .02], UP, [(0, 52*r), (30*r, 26*r), (52*r, 4*r), (28*r, -28*r), (0, -54*r), (-28*r, -28*r), (-52*r, 4*r), (-30*r, 26*r)], ch, 8*r, 14*r, meio=(0, 2*r)))
    def lp(T, g): P.mat(T, 'verm', -.3); v = T.P-c; x, z = v[:, 0]/r, v[:, 2]/r-2; d = abs(x)/52+abs(z)/54; T.tinta(COR['verm'][1], np.where((x > 0) != (z > 0), -9., 9.)); T.tinta(COR['verm'][2], abs(d-.56)*38-1.3)
    ponto(P, 'peito_l', lp); L[-1].tipo = 'peito_l'; L.append(cristal('peito_g', 'creme', c+FR*13*r+UP*2*r, UP, [1, 0, 0], 23*r, -23*r, 13*r, 8*r, ch))
    # balanca: vara nas costas, nos e dois pratos
    y = R.f(0, 300, 0, True)[1]+15*r; z = R.Z(296); kk = r; V = lambda x, dz=0., d=0.: np.array([x*kk, y+d*kk, z+dz*kk]); L.append(cano('vara', 'ouro', np.array([V(x) for x in (-176, -150, -148, 0, 148, 150, 176)]), np.array([.6, 9, 7.4, 7.4, 7.4, 9, .6])*kk, np.array([.6, 9, 7.4, 7.4, 7.4, 9, .6])*kk, UP, 9, ch, 1.5)); L.append(no_('vara_s', 'ouro', V(0), [1, 0, 0], 10*kk, 16*kk, ch, 10))
    for s in (1, -1):
        X = lambda n_, q_: L.append(q_); [L.append(no_(f'no{i}{s}', 'verm', V(s*128+dx), [1, 0, 0], 11*kk, 4.4*kk, ch, 9)) for i, dx in enumerate((-6, 6))]; L.append(bola(f'nob{s}', 'verm', V(s*128, -20), 9*kk, ch, 9)); c = V(s*128, -88)
        for i, a in enumerate((90, 210, 330)): L.append(corda_(f'fio{i}{s}', 'verm', [V(s*128, -18), c+np.array([np.cos(G(a))*33, np.sin(G(a))*33, 2])*kk], 2.6*kk, ch, 4))
        def pr(T, g, c=c): v = T.P-c; P.mat(T, 'verm', -.3); a = np.degrees(np.arctan2(v[:, 0], abs(v[:, 1])*np.sign(-v[:, 1]))); P.forma(T, (abs(np.mod(a+45, 90)-45)*.45-(v[:, 2]/kk+16)*1.05), 'ouro')
        ponto(P, f'prato{s}', pr); L.append(torno(f'prato{s}', f'prato{s}', c, -UP, FR, [(-1*kk, 34*kk), (4*kk, 35*kk), (14*kk, 32*kk), (24*kk, 22*kk), (30*kk, 9*kk), (31*kk, .6)], ch, 18)); L.append(torno(f'prato_d{s}', 'verm', c, UP, FR, [(0, 34*kk), (-8*kk, 26*kk), (-12*kk, 1)], ch, 16)); L.append(aro(f'prato_o{s}', 'ouro', np.array([c+np.array([np.sin(G(a)), np.cos(G(a)), 0])*35*kk for a in np.arange(0, 360, 20)]), 4*kk, 5*kk, UP, ch, 7))
    return L
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); L = pernas(M, 'perna'); WF = w_frente(M, 60); H = {'Hips': 1.}; S = Cone(M, P, [(430, 4, 4), (500, 20, 12), (600, 54, 28), (700, 80, 42), (800, 98, 52)])
    def pan(c, k=.82, inc=.35, c2='ouro', lado=0): return lambda T, g: (P.mat(T, c, -.24), T.tinta(P.C[c][1], abs(g['u']-.5)*2*g['h']-.8), lado and P.forma(T, (g['u']-.42)*2*g['h']*lado+ (0 if lado > 0 else 0), 'verm'), P.forma(T, (k-g['v'])*g['L']-abs(g['x'])*inc, c2), T.tinta(TINTA, g['d']-1.3))
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; q = lambda C: [(vi(a), y) for a, y in C]
        def pn(nm, a0, a1, a2, y0, yl, yp, e0, e1, pt, nv=9): E, D = [(a0, y0), (a0+2, y0+(yl-y0)*.5), (a0+4, yl), (a2-.4, yp)], [(a1, y0), (a1, y0+(yl-y0)*.5), (a1+1, yl), (a2+.4, yp)]; par(L, painel(M, P, S, nm+f, *((q(E), q(D)) if not ft else (q(D), q(E))), lambda v: e0+(e1-e0)*v, W, pt, 6, nv, tras='verm'))
        pn('saia_a', 62, 94, 88, 460, 730, 800, 0, 2, pan('creme', .86)); pn('saia_b', 40, 74, 62, 460, 660, 726, 4, 6, pan('verm', .87)); pn('saia_c', 18, 50, 36, 460, 590, 646, 9, 12, pan('creme', .87)); pn('saia_d', 66, 95, 91, 460, 630, 696, 7, 11, pan('verm', .87)); pn('saia_e', 46, 80, 70, 460, 580, 630, 12, 16, pan('creme', .86)); ft and pn('saia_g', 2, 26, 12, 460, 640, 700, 3, 5, pan('creme', .87))
        z = 180 if ft else 0; w = W if ft else WF; L += painel(M, P, S, f'saia_f{f}', [(z-15, 466), (z-15, 550), (z-.4, 630)], [(z+15, 466), (z+15, 550), (z+.4, 630)], 6, w, bordo(P, 'verm', 'ouro', 7.), 6, 7, tras='verm')
    # faixa em voltas, no de lado e as duas pontas
    for i, (y, e, rb, inc) in enumerate(((432, 10, 11, 5), (446, 14, 12, -4), (461, 13, 11, 4))): L.append(aro(f'faixa{i}', 'verm', np.array([S(y+inc*np.sin(G(a+20)), a, e*r) for a in np.arange(0, 360, 14.4)]), rb*r, 5.4*r, UP, W, 8))
    c = S(446, 24, 26*r); n = norma((c-S(446, 24, 0))*[1, 1, 0]); L.append(ovo('faixa_n', 'verm', c, 16*r, 13*r, 17*r, H, 11)); fx = lambda T, g: (P.mat(T, 'verm', -.24), T.tinta(COR['verm'][1], np.minimum(abs(g['u']-.32), abs(g['u']-.70))*2*g['h']-.9), T.tinta(TINTA, g['d']-1.4)); L += petala(P, 'faixa_l', [c, S(436, 34, 30*r), S(436, 46, 32*r), S(446, 54, 28*r)], 30*r, n, H, fx, (.4, 1., 1., .6), .4, 6, 5)
    L += painel(M, P, S, 'faixa_p', [(18, 456), (16, 540), (16, 640), (26, 706)], [(34, 456), (42, 540), (44, 620), (26.8, 706)], lambda v: 22+2*v, W, fx, 6, 10, tras='verm'); L += painel(M, P, S, 'faixa_q', [(30, 456), (38, 510), (44, 566), (62, 594)], [(44, 456), (58, 510), (68, 556), (63, 594)], lambda v: 25+3*v, W, fx, 6, 8, tras='verm')
    placa_p(M, P, L, 'greva', 'ouro', [(-104, 760), (-58, 756), (-30, 774), (0, 786), (30, 774), (58, 756), (104, 760), (92, 782), (44, 800), (0, 846), (-44, 800), (-92, 782)], 6., 5., (0, 802), None); par(L, aro('greva_o', 'ouro', np.array([M.perna(R.Y(768), a, 4*r) for a in np.arange(0, 360, 20)]), 9*r, 4*r, UP, M.w_perna, 8)); par(L, perna_ate(M, P, 'pano', 812, 905)); return L
def luvas(M, P):
    l = Luva(M); L = []; g = M.g**.5; mao_(P, l, L, 'pano', 'creme'); par(L, l.tubo('atadura', .08, 5., None, 12, 4.4)); par(L, l.aro('boca', 'creme', .10, 9*g, 5.6*g, 5.6)); par(L, l.aro_m('punho', 'creme', -4, 9*g, 6*g, 4.)); return L
def botas(M, P):
    b, L, y0, yn = bota_(M, P, 876, 'sola', 1.6, 13, ((0, 3.6), (.4, 3.4), (1., 4.)), None, bico=0); r = P.R.r; dedos_(M, P, b, L, 'creme', 4, 11.5, 28, 30, 12); yb = P.R.Y; par(L, b.aro('torn', 'ouro', yb(892), 13*r, 5.6*r, 5.*r, lambda a: 6*np.cos(G(a)))); w0 = M.c.peso_pe(np.array([b.pt(0, b.f+14, b.so-30)]))[0]
    par(L, corda_('tira_a', 'ouro', [b.pt(x*r, b.f+p*r, b.so-h*r) for x, p, h in ((-36, 66, 14), (-34, 58, 34), (-18, 50, 50), (0, 47, 54), (18, 50, 50), (34, 58, 34), (36, 66, 14))], 7.6*r, w0, 15, 7)); par(L, corda_('tira_b', 'ouro', [b.pt(x*r, b.f+p*r, b.so-h*r) for x, p, h in ((-35, 70, 16), (-32, 84, 36), (-20, 88, 60))], 5*r, w0, 7, 7)); par(L, corda_('tira_c', 'ouro', [b.pt(x*r, b.f+p*r, b.so-h*r) for x, p, h in ((35, 70, 16), (32, 84, 36), (20, 88, 60))], 5*r, w0, 7, 7)); return L
ESCONDE = {}
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
