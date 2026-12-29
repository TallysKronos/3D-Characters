"""Set Eclipsarro, pela prancha refs/mage-10/07-*: elmo de lobo com lua, tambor do eclipse nas costas preso por chifres, manto de penas roxas, quimono cruzado, saia rasgada de luas, fitas soltas e faixas nas canelas."""
from mage import *
COR = dict(pano=('3F364F', '231F2E', '6A5C82'), elmo=('3F364F', '231F2E', '6A5C82'), pena=('4F4064', '30263F', '7C6A96'), roxo=('5C3C86', '3B2459', '8A66B8'), creme=('FBEEDA', 'D0B29A', 'FFFFFF'), bege=('ECCDB0', 'BE987C', 'FFF0E0'), corda=('A8866C', '6E5342', 'D8BCA4'), preto=('201E29', '14121A', '4A4658'), ouro=('ECCDB0', 'BE987C', 'FFF0E0'), gola=('3F364F', '231F2E', '6A5C82'), sola=('ECCDB0', 'BE987C', 'FFF0E0'), noite=('2A2436', '191522', '3F364F'))
class Pinta(Mage):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'elmo', -.14); a, y = s.az(T); y = y/(s.R.y_[1]-s.R.y_[0])*97; s.risco(T, abs(a)*.7-24-(y+60)*.3, 'elmo', 0, .8, (y < -56)*1.); s.forma(T, lua(np.stack([a*.95, y], 1), (0, -72), 12.5, 5, -4, 11), 'bege', (abs(a) < 40)*1.)
    def p_camisa(s, T): s.mat(T, 'pano', -.22); A, fr = s.tronco(T); s.tira(T, A, [(34, 290), (8, 350), (-24, 404), (-50, 446)], 9, 'bege', fr); s.tira(T, A, [(-34, 290), (-4, 352), (6, 372)], 2.6, 'bege', fr); s.forma(T, lua(A, (4, 346), 19, 7, -4, 15.5), 'bege', fr); s.risco(T, A[:, 0], 'pano', 0, .8, 1-fr)
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T): s.mat(T, 'pano', -.22)
    def p_bota(s, T): s.mat(T, 'creme', -.2); a, y = s.na_perna(T); d = np.mod(y+9*np.sin(G(a+30)), 15)-7.5; s.risco(T, d, 'creme', 0, .9)
    def p_pe(s, T): s.mat(T, 'pano', -.2); X, Y, H, L = s.pe_xy(T); s.risco(T, Y-.40*L-X**2*.004, 'bege', 5.); s.risco(T, Y-.72*L, 'bege', 3.4)
    def p_braco(s, T): s.mat(T, 'pano', -.2)
    def p_mao(s, T): s._mao = ('pano', 'pano', None); Dobra.p_mao(s, T)
MATERIAIS = ('pluma:laca orelha:laca pena:laca tambor:laca tronco:tronco manga:manga gola:couro bacia:tecido perna:tecido saia:tecido fita:seda mao:couro cano:tecido pe:couro dedo:couro', 'ouro:laca creme:laca bege:tecido corda:couro preto:laca roxo:seda noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 10, 24, 38, 50, 60, 70, 84, 100, 130, 180], [e-30*k, e-42*k, e-55*k, e-56*k, e-48*k, e-40*k, e-34*k, e-30*k, e-28*k, e-26*k, e-26*k])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=32, feminino=14, robusto=26)[M.n], 0., 62)
def capacete(M, P):
    q = Topo(M); f = q.f; L = capacho(M, P, _B(M), ('creme', 6.))[0]; b = _B(M)[1]; bb = lambda a: (float(b(abs(a)))-q.e)/q.k; s_ = q.sup; cr = liso(P, 'creme')
    for s in (1, -1): L.append(orelha4(P, f'orelha{s}', q(32*s, -76, -8*f), q(62*s, -150, 4*f), 21*f, 13*f, H1, lambda T, x, t, fr, la, s=s: (P.mat(T, 'creme', -.3), P.forma(T, np.where(fr, (abs(x-.10*s)-.52)*18, 9.), 'pena')), ((0, .8), (.30, 1.), (.62, .62), (1., .02)), (-.18*s, -1, .05)))
    for i, (C, w) in enumerate((([(52, -52, -14), (68, -62, -6), (82, -76, 4), (92, -96, 14)], 24), ([(54, -40, -12), (74, -46, -4), (94, -56, 6), (112, -74, 18)], 26), ([(54, -26, -10), (74, -26, -2), (94, -32, 10), (112, -44, 22)], 26), ([(54, -12, -8), (70, -6, 0), (88, -4, 10), (106, -10, 22)], 24), ([(52, 2, -4), (64, 12, 4), (76, 20, 14), (92, 22, 24)], 20))): dois(M, L, petala(P, f'pluma{i}', [q(x, y, d*f) for x, y, d in C], w*f, [.3, -1, .25], H1, cr, (.6, 1., .95, .6, .04), .26, 7, 5))
    for j, (dy, h) in enumerate(((-70, 34), (-46, 40), (-22, 38))):
        for i, x in enumerate((-34, -12, 12, 34) if j % 2 else (-44, -22, 0, 22, 44)): z = np.sqrt(max(1-(x/64)**2, .1)); t = 58*z+8; up_ = [6, -4, -16][2-j]; L += petala(P, f'pluma_t{j}{i}', [q(x, dy-6, (t-12)*f), q(x*1.12, dy+h*.2, (t+4)*f), q(x*1.26, dy+h*.5+up_*.3, (t+12)*f), q(x*1.42, dy+h*.7+up_, (t+22)*f)], 28*f, [x*.012, 1, .2], H1, cr if j else liso(P, 'pena'), (.7, 1., .95, .6, .04), .24, 6, 5)
    rosto_(M, L, q, 'creme', [(62, -30), (78, -30), (92, -14), (86, 14), (78, 34), (66, 50), (58, 58), (60, 30), (74, 12), (66, -6)], 6., None); return L
def peitoral(M, P):
    L = tronco_(M, P, (14, 30, 13.), True); R = P.R; r = R.r; T3 = no_tronco(P); o = Ombro(M); k = o.k; wo = w_ombro(M); sj = capa_base(M, P, lambda a: 356, lambda a: .85, 9.); pn = liso(P, 'pena'); cr = liso(P, 'creme'); X0 = M.cab.X0
    for p in L:
        if p.nome == 'beira_gola': p.tipo = 'creme'
    # penas do manto
    for i, (a, v, w) in enumerate(((44, 1.16, 36), (64, 1.42, 40), (84, 1.60, 42), (104, 1.60, 42), (124, 1.52, 42), (146, 1.54, 42), (168, 1.66, 42))): par(L, pena_ombro(P, sj, f'pena_a{i}', -a, .30, v, w, 7, 30, wo, pn, da=-6, sobe=4))
    for i, (a, v, w) in enumerate(((36, .94, 34), (56, 1.14, 38), (76, 1.32, 40), (96, 1.36, 40), (116, 1.28, 40), (138, 1.20, 40), (160, 1.24, 40), (179, 1.28, 38))): par(L, pena_ombro(P, sj, f'pena_b{i}', -a, .14, v, w, 13, 40, wo, pn, da=-6, sobe=16))
    for i, (a, h, u) in enumerate(((40, 14, 30), (64, 24, 44), (90, 28, 52), (118, 26, 46), (148, 24, 38))): b0 = sj(-a, .02, 6); d = np.array([-np.sin(G(a)), -np.cos(G(a)), 0]); par(L, petala(P, f'pena_g{i}', [b0-UP*8*r, b0+d*u*.35*r+UP*h*.5*r, b0+d*u*.75*r+UP*h*.8*r, b0+d*u*1.25*r+UP*h*.8*r], 38*r, UP*.7-d*.6, wo, pn, (.8, 1., .95, .6, .04), .22, 6, 5))
    for i, (a, da, v0, v1) in enumerate(((26, 6, .36, 1.02), (38, 4, .40, 1.16), (50, 2, .40, 1.10))): par(L, pena_ombro(P, sj, f'pluma_a{i}', -a, v0, v1, 26, 24, 30, wo, cr, da=da)); par(L, pena_ombro(P, sj, f'pluma_b{i}', -(180-a*.62+8), v0+.2, v1+.44-.12*i, 28, 40, 48, wo, cr, da=-da))
    for i, a in enumerate((4, 52, -46)): m2 = M.braco(.30, a, 11*r); par(L, petala(P, f'saia_o{i}', [M.braco(.02, a, 9*r), M.braco(.14, a, 11*r), m2, M.braco(.56, a, 19*r)], 56*r, m2-M.braco(.30, a+180, 0), o.W, bordo(P, 'pano', 'creme', 2.6, lambda T, g: P.forma(T, np.maximum(abs(g['x']-7*np.sin(g['v']*5))-9*g['v'], (.42-g['v'])*60), 'bege')), (.7, 1., .98, .7, .04), .2, 7, 5, 'pano'))
    # tambor do eclipse
    rr = 163*k**.5; hc = centro(M); c = np.array([0, hc[1]+dict(masculino=106, feminino=112, robusto=122)[M.n]*Topo(M).f, R.Z(126)]); F_ = np.array([0, -1., 0]); q, _, _, _ = plano(c, F_, UP); hub = (0, 30*r)
    def tb(T, g): v = T.P-c; X = np.stack([v[:, 0], v[:, 2]], 1); h = np.hypot(*X.T); P.mat(T, 'preto', -9.); L_ = np.maximum(h-rr*.93, rr*.80-np.hypot(X[:, 0]+rr*.24, X[:, 1]-rr*.05)); T.tinta(P.C['creme'][0], L_); T.tinta(P.C['creme'][1], np.maximum(L_, X[:, 1]*.6+X[:, 0]*-.2+rr*.42)); T.tinta(TINTA, abs(h-rr*.94)-1.4)
    an = np.arange(40)*9.; A = np.array([[q(np.sin(G(a))*rr*x, np.cos(G(a))*rr*x, z) for a in an] for x, z in ((.02, 2), (.5, 2), (.96, 2), (.96, -9), (.5, -9), (.02, -9))]); V, F, U = anel(A, tampa0=True, tampa1=True, fora=None); F, U = orienta(V, F, U, lambda K: (K-c)*[.02, 1, .02]+[0, 3.5, 0]); L.append(cola(Peca('tambor', 'tambor', 'uniforme', V, F, U, 1.3), CH)); ponto(P, 'tambor', tb); L.append(roda('tambor_o', 'creme', c+np.array([0, 3, 0]), F_, UP, rr, 8*r, CH, 40)[0])
    for j, z in ((0, 5), (1, -13)):
        L.append(roda(f'tambor_h{j}', 'corda', q(*hub, z), F_, UP, 8*r, 3*r, CH, 14)[0])
        for i in range(8): p = np.array([np.sin(G(45*i)), np.cos(G(45*i))])*rr; h = np.array(hub)+norma(p-hub)*8*r; L.append(cano(f'raio{j}{i}', 'corda', np.array([q(*h, z), q(*p, z)]), 2.2*r, 2.2*r, F_, 5, CH, 1.2))
    for i in range(8): d = np.array([np.sin(G(45*i)), 0, np.cos(G(45*i))]); L.append(no_(f'tambor_n{i}', 'corda', c+np.array([0, 3, 0])+d*rr, d, 10.5*r, 6*r, CH, 9))
    ym = c[1]-10*r; H = lambda x, y, d=0.: np.array([-x*k**.7, ym+d*r, R.Z(y)]); C = [np.array([-88*k**.7, o.o[1]+16*r, R.Z(296)]), H(122, 268, 0), H(150, 236, 0), H(168, 204, 0), H(168, 172, 0), H(156, 146, 0)]; par(L, chifre('chifre', 'creme', C, 12*r, CH, (.85, .8, 1., 1.1, .7, .04), 16, 10)); par(L, [no_(f'chifre_n{i}', 'corda', H(x, y), [-.7, 0, .8], 12.6*r, 4*r, CH, 10) for i, (x, y) in enumerate(((116, 274), (124, 265), (133, 255)))])
    return L+punho(M, 'pano', None)
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); WF = w_frente(M, 60); L = calcao(M, P, 'perna', [(585, 8), (640, 13), (700, 18), (752, 22), (790, 21), (814, 12), (824, 5)], 1.5, 2.2); S = Cone(M, P, [(430, 4, 4), (500, 22, 14), (600, 50, 28), (720, 80, 44), (860, 108, 60)])
    def rg(c, borda=None, moon=None):
        """pano com a barra rasgada em cunhas da cor escura"""
        def f(T, g0, vz=1):
            g = g0; P.mat(T, c, -.24); T.tinta(P.C[c][1], abs(np.mod(g['u']*3+.3, 1)-.5)*g['h']*.6-1.)
            if c == 'pano': P.forma(T, np.maximum(.62+.28*np.sin(g['u']*13)-g['v'], -9)*g['L']*.5, 'bege')
            if moon: X = np.stack([g['x'], (g['v']-moon)*g['L']], 1); P.forma(T, lua(X, (0, 0), 25, 9, -5, 20), 'pano')
            e = g['d']-3.; T.tinta(TINTA, e-.9); borda and T.tinta(P.C[borda][0], e); T.tinta(TINTA, g['d']-.9)
        return f
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; q = lambda C: [(vi(a), y) for a, y in C]
        def pn(nm, E, D, e, p, nu=8, nv=10, tr='pano', lados=(1, -1)):
            for s in lados: E_, D_ = [(s*a, y) for a, y in q(E)], [(s*a, y) for a, y in q(D)]; E_, D_ = (E_, D_) if (s > 0) != ft else (D_, E_); L.extend(painel(M, P, S, f'{nm}{f}{s}', E_, D_, e-3*ft, W, p, nu, nv, tras=tr))
        # os dois lados nao sao iguais: a direita da pessoa a saia cai em bicos longos
        pn('saia_a', [(30, 470), (40, 620), (58, 760), (82, 872)], [(97, 470), (97, 620), (97, 760), (92, 876)], 0, rg('pena')); pn('saia_b', [(0, 470), (4, 620), (16, 730), (36, 798)], [(50, 470), (52, 620), (52, 730), (40, 800)], -2, rg('pena'), 7, 9); pn('saia_c', [(14, 470), (22, 640), (30, 760), (46, 846)], [(66, 470), (70, 640), (66, 760), (50, 848)], -4, rg('noite'), 7, 9)
        pn('saia_d', [(4, 460), (14, 560), (34, 660), (62, 742)], [(97, 460), (97, 560), (97, 660), (92, 776)], 6, rg('bege', 'creme', .62), 10, 11, 'pano', (-1,)); pn('saia_d', [(12, 460), (28, 580), (52, 700), (84, 842)], [(97, 460), (97, 580), (97, 700), (95, 846)], 6, rg('bege', 'creme', .60), 10, 11, 'pano', (1,))
        pn('saia_e', [(0, 460), (2, 540), (8, 600), (24, 640)], [(50, 460), (54, 540), (48, 600), (26, 642)], 10, rg('bege', 'creme'), 7, 8, 'pano', (1,)); pn('saia_e', [(-6, 460), (2, 540), (18, 620), (46, 700)], [(56, 460), (64, 540), (66, 620), (50, 702)], 10, rg('pano', 'creme'), 7, 9, 'pano', (-1,))
        pn('saia_f', [(8, 456), (28, 500), (58, 552)], [(97, 456), (97, 510), (92, 580)], 14, rg('pano', 'creme'), 8, 7); pn('saia_g', [(16, 452), (44, 480), (76, 506)], [(97, 452), (97, 480), (96, 524)], 18, rg('pano', 'creme'), 8, 6)
    # cinto e lua
    C = lambda y, e: np.array([S(y, a, e*r) for a in np.arange(0, 360, 12)]); L.append(aro('cinto', 'pano', C(441, 9), 19*r, 5*r, UP, W, 9)); [L.append(aro(f'cinto{j}', 'creme', C(441+j*15, 11), 4*r, 4.6*r, UP, W, 7)) for j in (1, -1)]
    c = S(441, 0, 22*r); fr = norma((S(441, 0, 40)-S(441, 0, 0))*[1, 1, 0]); L.append(torno('fivela', 'preto', c, fr, UP, [(-6*r, 20*r), (0, 20*r), (1*r, 1)], HP, 20)); q_, _, _, _ = plano(c, fr, UP); t = np.linspace(-165, 165, 25); L.append(fitac('fivela_l', 'creme', [q_(np.sin(G(a-100))*18*r, np.cos(G(a-100))*18*r, 1) for a in t], 7.4*r*np.interp(abs(t), [0, 90, 165], [1, .72, .08]), 5*r*np.interp(abs(t), [0, 110, 165], [1, .9, .2]), fr, HP, 8))
    # fitas soltas a esquerda da pessoa
    y = S(470, 60, 22*r); q = lambda x, yy, d: np.array([y[0]+(x-62)*r, y[1]+d*r, R.Z(yy)]); fv = lambda T, g: (P.mat(T, 'roxo', -.24), T.tinta(P.C['roxo'][1], (g['v']-.52)*(.8-g['v'])*-90), T.tinta(TINTA, g['lado']-1.2))
    L += fitaf(P, 'fita_a', [S(452, 24, 24*r), q(66, 490, 0), q(96, 556, 6), q(138, 598, 14), q(178, 622, 20), q(200, 680, 24), q(244, 716, 26)], 34*r, HP, fv, (0, 10, 40, 10, -10), nv=22, perfil=(.4, .8, 1., 1., .8, .03)); L += fitaf(P, 'fita_b', [S(454, 18, 23*r), q(52, 520, 2), q(84, 600, 10), q(130, 660, 20), q(152, 720, 26), q(168, 764, 28), q(208, 800, 28)], 36*r, HP, fv, (0, 10, 30, -10, 10), nv=22, perfil=(.4, .8, 1., 1., .8, .03)); return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'mao', 'braco', .06, 4., 3.4)
    for i, k in enumerate((.12, .46)): placa_b(P, l, L, f'placa{i}', 'bege', [(-100, k+.18), (0, k-.10), (100, k+.18), (100, k+.30), (0, k+.05), (-100, k+.30)], 6., 2., None, 'creme', 2., g)
    par(L, l.aro_m('punho', 'creme', -4, 9*g, 7*g, 5.)); J = l.J[2]; d = l.dw; ow = norma(l.pt(.9, 0, 9)-l.pt(.9, 180, 9)); s = np.cross(d, ow); q = lambda x, y, z: J+d*y*g+s*x*g+ow*z*g; t = np.linspace(-140, 140, 17); par(L, fitac('lua', 'bege', [q(np.sin(G(a-60))*10, 30+np.cos(G(a-60))*10, 13.5) for a in t], 4.6*g*np.interp(abs(t), [0, 80, 140], [1, .7, .08]), 2.4*g, ow, {'RightHand': 1.}, 7)); return L
def botas(M, P):
    b, L, y0, yn = bota_(M, P, 834, 'sola', 2., 17, ((0, 6.), (.5, 5.), (1., 5.)), None, bico=6); r = P.R.r; dy = lambda a: 12*np.cos(G(a)); par(L, b.aro('boca', 'creme', y0-4*r, 7.6*r, 6*r, 9*r, dy)); par(L, b.aro('torn', 'creme', yn-16*r, 7*r, 5.4*r, 7*r, dy)); par(L, b.aro('tora', 'creme', yn+10*r, 6*r, 5*r, 6*r, dy)); X = []; c = M.perna(P.R.Y(842), 0, 14*r); X.append(bola('bot', 'corda', c, 5.4*r, M.w_perna, 8)); par(L, X)
    dedos_(M, P, b, L, 'pano', 4, 11.5, 27, 27, 15, 'dedo', 6); w0 = M.c.peso_pe(np.array([b.pt(0, b.f+14, b.so-30)]))[0]; par(L, corda_('tira', 'bege', [b.pt(x*r, b.f+p*r, b.so-h*r) for x, p, h in ((-39, 54, 14), (-34, 42, 34), (-16, 34, 43), (0, 32, 45), (16, 34, 43), (34, 42, 34), (39, 54, 14))], 6*r, w0, 15, 7)); return L
TEX = dict(peitoral=1536, calca=1536)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
