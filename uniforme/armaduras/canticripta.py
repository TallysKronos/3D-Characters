"""Set Canticripta, pela prancha refs/mage-10/05-*: tiara de cigarra com antenas, asas de vitral, gola alta, estrela de cristal, mangas de folhas, estola roxa e saia de panos claros em ondas."""
from mage import *
COR = dict(pano=('591E58', '351036', '8E4A8C'), elmo=('591E58', '351036', '8E4A8C'), creme=('FBEEDA', 'D0AC96', 'FFFFFF'), roxo=('9537AB', '6A207E', 'C878DC'), lima=('C4E858', '8EB42A', 'F0FFA8'), claro=('DDF8C6', 'ACDCA0', 'FFFFFF'), verde=('2EA85A', '167238', '8CEBAA'), gema=('B06CE8', '7038B0', 'F0D4FF'), ouro=('F7C659', 'C48C28', 'FFEFB0'), gola=('591E58', '351036', '8E4A8C'), sola=('F7C659', 'C48C28', 'FFEFB0'), noite=('351036', '200A22', '591E58'))
def fol(X, p, q, w, k=.8):
    """distancia ate uma folha do ponto p ao q"""
    p, q = np.asarray(p, float), np.asarray(q, float); d = q-p; L = np.hypot(*d); d = d/L; v = X-p; t = v@d/L; s = v@np.array([d[1], -d[0]]); return np.maximum(abs(s)-w*np.sin(np.pi*np.clip(t, 0, 1)**k), np.maximum(-t, t-1)*L)
class Pinta(Mage):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'elmo', -.14)
    def p_camisa(s, T):
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1)
        for y in (0, 22): s.tira(T, B, [(62, 336+y), (40, 366+y), (0, 398+y)], 2.4, 'ouro', fr)
        s.forma(T, sdf(B, [(34, 300), (62, 318), (66, 352), (46, 366), (26, 340)]), 'creme', fr); s.tira(T, B, [(0, 296), (30, 330), (22, 400), (0, 440)], 2.4, 'ouro', 1-fr)
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T):
        s.mat(T, 'pano', -.22); a, y = s.na_perna(T); d = y+abs(np.mod(a+180, 360)-180)*.34
        for y0 in (762, 806): s.forma(T, abs(d-y0-12)-9, 'creme'); s.risco(T, d-y0, 'ouro', 2.6)
    def p_bota(s, T): s.mat(T, 'creme', -.2); a, y = s.na_perna(T); s.forma(T, np.maximum(abs(a)*.6-6-7*np.sin(np.clip((y-820)/80, 0, 1)*np.pi), 836-y), 'pano')
    def p_pe(s, T): s.mat(T, 'creme', -.2); X, Y, H, L = s.pe_xy(T); s.forma(T, abs(X)-3-11*np.sin(np.clip(Y/L*1.5, 0, 1)*np.pi)**.7, 'pano', (Y < .66*L)*1.); s.forma(T, Y-.12*L, 'ouro')
    def p_braco(s, T): s.mat(T, 'pano', -.2)
    def p_mao(s, T): s._mao = ('pano', 'pano', None); Dobra.p_mao(s, T)
MATERIAIS = ('petala:laca coroa:laca asa:seda tronco:tronco manga:manga gola:couro bacia:tecido perna:calca saia:tecido estola:seda folha:folha ombro:laca mao:couro cano:laca pe:couro', 'ouro:ouro creme:laca gema:gema verde:gema lima:folha noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 10, 24, 38, 50, 60, 70, 84, 100, 130, 180], [e-38*k, e-46*k, e-56*k, e-57*k, e-50*k, e-42*k, e-36*k, e-32*k, e-30*k, e-30*k, e-30*k])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=32, feminino=14, robusto=26)[M.n], 0., 62)
def capacete(M, P):
    q = Topo(M); f = q.f; L = capacho(M, P, _B(M), ('ouro', 4.6))[0]; b = _B(M)[1]; bb = lambda a: (float(b(abs(a)))-q.e)/q.k; s_ = q.sup; cr = bordo(P, 'creme', 'ouro', 2.4); rx = bordo(P, 'pano', 'ouro', 2.2)
    for i, (C, w, pt) in enumerate((([(2, bb(2)+3, 9), (18, bb(18)-9, 13), (42, -76, 17), (62, -92, 32)], 32, cr), ([(26, bb(26)+1, 9), (48, -64, 14), (70, -64, 20), (92, -74, 40)], 30, cr), ([(52, bb(52)+2, 9), (70, -44, 14), (90, -38, 24), (106, -46, 44)], 28, cr), ([(66, -30, 8), (84, -14, 14), (100, -6, 22), (112, -12, 38)], 24, cr), ([(14, -78, 10), (34, -88, 14), (56, -98, 20), (76, -112, 38)], 26, rx))): dois(M, L, petala(P, f'petala_a{i}', [s_(*p) for p in C], w*f, norma(s_(C[1][0], C[1][1], 30)-s_(C[1][0], C[1][1], 0)), H1, pt, (.6, 1., .9, .5, .04), .18, 8, 5))
    for i, (C, w, pt) in enumerate((([(16, -80, -52), (28, -96, -52), (38, -106, -46), (50, -116, -38)], 20, cr), ([(4, -84, -56), (12, -102, -56), (20, -114, -50), (24, -128, -44)], 20, rx))): dois(M, L, petala(P, f'coroa{i}', [q(x, y, d*f) for x, y, d in C], w*f, [.1, -1, .3], H1, pt, (.7, 1., .85, .45, .04), .26, 7, 5))
    for j, (dy, h) in enumerate(((-96, 40), (-66, 44), (-36, 40))):
        for i, x in enumerate((-36, -12, 12, 36) if j % 2 else (-46, -24, 0, 24, 46)): z = np.sqrt(max(1-(x/64)**2, .1)); t = (58 if j else 42)*z+8; L += petala(P, f'petala_t{j}{i}', [q(x, dy-8, (t-10)*f), q(x*1.12, dy+h*.2, (t+6)*f), q(x*1.24, dy+h*.6, (t+14)*f), q(x*1.36, dy+h*.95, (t+32)*f)], 32*f, [x*.012, 1, .1], H1, rx if (i+j) % 3 == 1 else cr, (.7, 1., .9, .5, .04), .24, 6, 5)
    L += losango('coroa_m', 'ouro', q(0, -88, -61*f), [0, -1, .2], UP, 40*f, 32*f, 15*f, H1); L += losango('coroa_g', 'gema', q(0, -88, -65*f), [0, -1, .2], UP, 32*f, 24*f, 11*f, H1)
    for s in (1, -1): C = [q(s*x, y, d*f) for x, y, d in ((14, -104, -44), (22, -124, -42), (30, -146, -38), (50, -176, -30), (84, -192, -20), (114, -182, -12), (128, -152, -6))]; L.append(chifre(f'antena{s}', 'creme', C, 3.2*f, H1, (1., 1., .9, .7, .5, .12), 26, 7)); L.append(bola(f'conta{s}', 'verde', C[2], 7*f, H1, 11))
    rosto_(M, L, q, 'creme', [(62, -30), (76, -32), (90, -12), (80, 0), (92, 18), (76, 26), (72, 46), (60, 52), (62, 28), (68, 0)], 6., 'ouro', 1.5); return L
def peitoral(M, P):
    L = [p for p in tronco_(M, P, (10, 26, 13.)) if p.nome != 'beira_gola']; R = P.R; r = R.r; T3 = no_tronco(P); o = Ombro(M); k = o.k; Q = Quadro(M, P); WM = w_manga(M)
    raiz = (56, 280); B = np.concatenate([linha(q, n)[:-1] for q, n in (([(70, 232), (92, 172), (122, 132)], 5), ([(122, 132), (138, 116), (163, 80)], 4), ([(163, 80), (170, 116), (180, 150)], 4), ([(180, 150), (190, 186), (211, 226)], 4), ([(211, 226), (198, 262), (198, 300)], 4), ([(198, 300), (178, 354), (172, 432)], 5), ([(172, 432), (130, 380), (92, 346)], 5), ([(92, 346), (72, 322), (62, 306)], 3))]+[np.array([(62, 306)])]); dp = lambda x, y: 24+(x-50)*.16
    cel = [((66, 246), (112, 160), 13, 'verde'), ((114, 190), (150, 118), 13, 'verde'), ((70, 262), (172, 172), 24, 'claro'), ((78, 272), (194, 230), 20, 'claro'), ((78, 284), (188, 282), 19, 'claro'), ((78, 294), (176, 330), 18, 'claro'), ((80, 306), (164, 400), 15, 'claro'), ((104, 238), (118, 176), 9, 'claro')]
    def vit(T, X, g):
        P.mat(T, 'pano', -.6); bd = g['fim']; P.forma(T, 13-bd, 'verde'); T.tinta(P.C['ouro'][0], abs(bd-13)-2.); T.tinta(TINTA, bd-1.6)
        for a, b, w, c in cel: d = fol(X, a, b, w); T.tinta(TINTA, d-3.8); T.tinta(P.C['ouro'][0], d-3.); T.tinta(TINTA, d-.6); T.tinta(P.C[c][0], d); v = (X-np.array(a, float))@norma(np.array([(b[1]-a[1]), -(b[0]-a[0])], float)); T.tinta(P.C[c][1], np.maximum(d+1.5, np.minimum(abs(v)-.8, 3-abs(v-0)+99)))
    par(L, recorte(P, 'asa', Q, np.repeat([raiz], len(B), 0), B, dp, CH, vit, 9, None, False, 1.9))
    par(L, [chifre('asa_h', 'creme', [Q(x, y, dp(x, y)-2) for x, y in ((58, 268), (76, 220), (96, 168), (124, 128), (146, 108), (166, 74))], 7.6*r, CH, (.8, 1., 1., .8, .5, .05), 16, 8)]); par(L, corda_('asa_v', 'ouro', [Q(x, y, dp(x, y)-3) for x, y in ((56, 282), (92, 346), (130, 380), (173, 436))], 3.6*r, CH, 14))
    L += gola_aberta(M, P, 'gola_a', 40, 34, 22, lambda T, d: (P.mat(T, 'pano', -.24), T.tinta(TINTA, d-7), T.tinta(P.C['ouro'][0], d-6)), 'ouro', {'Chest': .94, 'Neck': .06}, 27, 1.)
    c = T3(0, 318, 12); dm = lambda h, b, w: [(0, h*r), (w*.44*r, h*.46*r), (w*r, 0), (w*.46*r, -b*.42*r), (0, -b*r), (-w*.46*r, -b*.42*r), (-w*r, 0), (-w*.44*r, h*.46*r)]; L += [sinal('peito_m', 'ouro', c, FR, UP, dm(48, 62, 48), CH, (-12*r, 1*r, 3*r), .94), sinal('peito_c', 'creme', c+FR*2*r, FR, UP, dm(41, 53, 40), CH, (0, 1*r, 2.6*r), .94)]; L += losango('peito_g', 'gema', c+FR*2.5*r, FR, UP, 34*r, 36*r, 32*r, CH); L.append(bola('peito_b', 'verde', c+FR*17*r, 4*r, CH, 8)); L += losango('peito_v', 'verde', T3(0, 386, 11), FR, UP, 12*r, 16*r, 8*r, CH)
    [L.append(bola(f'peito_{s}', 'verde', T3(s*47, 318, 15), 6*r, CH, 9)) for s in (1, -1)]
    X = abs(o.o[0])
    # ombreira clara de ponta para fora, manga curta roxa e tres voltas de folhas
    for i, (C, w) in enumerate((([(24, -6, 14), (2, -2, 24), (-6, 0, 27), (46, 2, 26)], 46), ([(20, 22, 10), (2, 26, 18), (20, 28, 20), (44, 30, 16)], 42), ([(20, -28, 10), (4, -28, 16), (20, -28, 18), (42, -26, 14)], 42))): C = [(-26, C[0][1], 22), (4, C[1][1], 26), (26, C[2][1], 23), (56, C[3][1], 22-abs(C[3][1])*.3)]; par(L, petala(P, f'ombro{i}', [o(*p) for p in C], w*k, UP+np.array([0, C[1][1]*.02, 0]), o.W, bordo(P, 'creme', 'ouro', 3.6), (.7, 1., 1., .75, .05), .28, 7, 5))
    q, s_ = sino(M, P, 'manga_c', .02, lambda a: .46+.06*np.cos(G(a*2)), [(0, 5), (.5, 13), (1, 15)], lambda a: 6., lambda T, g: bordo(P, 'pano', 'ouro', 4.6, lambda T, g: P.risco(T, (np.mod(g['a']+30, 60)-30)*.5, 'ouro', 1.4, .9, (g['v'] > .45)*1.), lambda g: g['fim'])(T, g), 'noite', 25, 7, M.w_braco); par(L, q)
    for j, (t0, t1, n, e0, e1, w) in enumerate(((.40, .74, 6, 9, 26, 46), (.60, .94, 6, 9, 34, 50), (.80, 1.16, 6, 8, 40, 54))):
        for i in range(n):
            a = 360/n*(i+.5*(j % 2)); ou = max(np.cos(G(a)), 0); tt = t1+(.24 if j == 2 else .08)*ou; C = [braco_(M, t0+(tt-t0)*v, a, (e0+(e1-e0)*(.55+.75*ou)*v**1.2)*r) for v in (0, .33, .66, 1.)]; ci = (braco_(M, (t0+tt)/2, a)+braco_(M, (t0+tt)/2, a+180))/2; par(L, petala(P, f'folha{j}{i}', C, w*r, C[1]-ci, WM, lambda T, g: (P.mat(T, 'lima', -.24), T.tinta(P.C['lima'][1], abs(np.mod(g['u']*3, 1)-.5)*g['h']*.6-.7), T.tinta(TINTA, g['fim']-4.2), T.tinta(P.C['ouro'][0], np.minimum(g['fim'], g['lado']+3)-3.2), T.tinta(TINTA, g['d']-1.)), (.55, .9, 1.05, .98, .42 if j < 2 else .20), .26, 6, 5))
    return L+punho(M, 'pano', None)
def calca(M, P):
    R = P.R; r = R.r; W = WF = lambda V: w_vestido(M, V); L = pernas(M, 'perna'); S = Cone(M, P, [(430, 4, 4), (500, 24, 14), (600, 58, 32), (740, 96, 52), (890, 130, 70)]); pr = sombra(P, 'creme', 21.)
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; q = lambda C: [(vi(a), y) for a, y in C]; pn = lambda nm, E, D, e, p=pr, nu=8, nv=10, tr='pano': par(L, painel(M, P, S, nm+f, *((q(E), q(D)) if not ft else (q(D), q(E))), e-3*ft, W, p, nu, nv, tras=tr))
        pn('saia_a', [(20, 470), (30, 600), (54, 740), (80, 850), (90, 896)], [(97, 470), (97, 600), (97, 740), (96, 850), (92, 896)], 2); pn('saia_b', [(12, 466), (18, 560), (34, 680), (66, 772), (86, 808)], [(80, 466), (90, 560), (96, 680), (96, 770), (90, 814)], 8); pn('saia_c', [(14, 460), (22, 520), (44, 600), (76, 656)], [(97, 460), (97, 520), (97, 600), (92, 672)], 14); pn('saia_d', [(12, 456), (30, 490), (66, 530)], [(97, 456), (97, 490), (94, 540)], 19, pr, 8, 6); pn('saia_e', [(14, 480), (16, 620), (22, 760)], [(52, 480), (50, 620), (24, 764)], 4, pr, 7, 9)
    for z, fn, w in ((0, 'f', WF), (180, 't', W)):
        L += painel(M, P, S, f'saia_m{fn}', [(z-17, 470), (z-17, 700), (z-14, 850), (z-.5, 902)], [(z+17, 470), (z+17, 700), (z+14, 850), (z+.5, 902)], -1, w, pregas(P, 'creme', 5), 8, 10)
        def es(T, g): X = np.stack([abs(g['x']), g['v']*g['L']], 1); H = g['L']; P.mat(T, 'roxo', -.5); [P.tira(T, X, [(0, y+30), (12, y+12), (30, y-6), (60, y-16)], 1.6, 'ouro') for y in (60, H*.72)]; P.tira(T, X, [(0, 60), (0, H*.50)], 1.5, 'ouro'); P.forma(T, (abs(X[:, 0])/11+abs(X[:, 1]-H*.44)/16-1)*7, 'creme'); P.forma(T, (abs(X[:, 0])/19+abs(X[:, 1]-H*.60)/32-1)*14, 'ouro'); P.forma(T, (abs(X[:, 0])/12+abs(X[:, 1]-H*.60)/22-1)*9, 'verde'); P.tira(T, X, [(0, H*.70), (0, H*.92)], 1.5, 'ouro'); T.tinta(TINTA, g['d']-7); T.tinta(P.C['ouro'][0], g['d']-6)
        L += painel(M, P, S, f'estola{fn}', [(z-13, 446), (z-14, 580), (z-15, 700), (z-15.5, 750), (z-.4, 832)], [(z+13, 446), (z+14, 580), (z+15, 700), (z+15.5, 750), (z+.4, 832)], 24, w, es, 9, 14, tras='roxo')
        for j, (y, e) in enumerate(((456, 27), (474, 26), (436, 22))): L.append(fitac(f'cinto{fn}{j}', 'ouro' if j != 1 else 'creme', linha([S(y+(28 if j < 2 else 18)*(1-abs(a)/44)**1.4-8, z+a, e*r) for a in (-44, -28, -13, -5, 0, 5, 13, 28, 44)], 21), 4.6*r, 3.4*r, S(y, z, 30)-S(y, z, 0), HP, 7))
    L.append(aro('cinta', 'ouro', np.array([S(448, a, 17*r) for a in np.arange(0, 360, 12)]), 5*r, 4*r, UP, W, 7)); L.append(aro('cintb', 'creme', np.array([S(436, a, 11*r) for a in np.arange(0, 360, 12)]), 7*r, 4*r, UP, W, 7)); par(L, perna_ate(M, P, 'pano', 812, 880)); return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'mao', 'braco', .30, 3.6, 3.); placa_b(P, l, L, 'placa', 'creme', [(-80, .96), (0, .70), (80, .96), (70, 1.06), (0, .92), (-70, 1.06)], 6., 2., None, 'ouro', 2.6, g); par(L, l.aro_m('punho', 'ouro', -5, 6*g, 5*g, 4.)); par(L, l.aro('meio', 'ouro', .56, 4*g, 4*g, 3.6)); return L
def botas(M, P):
    dy = lambda a: 26*max(np.cos(G(a)), 0)**3; b, L, y0, yn = bota_(M, P, 830, 'sola', 2., 17, ((0, 6.), (.4, 4.), (1., 4.6)), dy, bico=6); r = P.R.r; par(L, b.aro('boca', 'ouro', y0, 5.6*r, 4.4*r, 6.4*r, dy)); par(L, b.aro('torn', 'ouro', yn-6*r, 6.6*r, 5*r, 6.4*r, lambda a: 8*np.cos(G(a)))); coroa_perna(P, M, L, 'petala_b', 'ouro', 918, 878, 24, 9, 15, 3, 0); return L
TEX = dict(peitoral=1536, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
