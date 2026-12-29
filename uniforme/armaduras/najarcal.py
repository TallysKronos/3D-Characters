"""Set Najarcal, pela prancha refs/outras-areas/03-*: capuz de cabeca de naja com leque de varas douradas, presas ao lado do rosto, capa curta com duas caudas, no verde-azulado, saia escura enrolada em panos creme e aros nos bracos."""
from gala import *
COR = dict(pano=('43384A', '2D2433', '675A70'), elmo=('FFEEDA', 'D8BDA8', 'FFFAF2'), creme=('FFEEDA', 'D8BDA8', 'FFFAF2'), sombra=('DDC3AE', 'BFA08F', 'FFEEDA'), jade=('1E8E88', '136561', '4FBDB3'), gola=('43384A', '2D2433', '675A70'), ouro=('F6CC4C', 'C9912C', 'FFEBA0'), sola=('F6CC4C', 'C9912C', 'FFEBA0'), noite=('2A2230', '1D1722', '43384A'))
class Pinta(Gala):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T):
        s.mat(T, 'elmo', -.14); a, y = s.az(T); b = np.stack([abs(a), y/s.hk], 1)
        for p in ([(30, -84), (60, -62), (92, -44)], [(24, -70), (52, -50), (80, -30)]): s.listra(T, b, p, 1.1, 'sombra')
    def p_camisa(s, T):
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1); s.forma(T, sdf(B, [(0, 326), (10, 300), (22, 278), (34, 276), (28, 302), (0, 346)]), 'creme', fr); s.tira(T, B, [(30, 282), (18, 312), (0, 336)], 1.8, 'jade', fr, 0); s.tira(T, B, [(18, 262), (10, 290), (0, 306)], 2., 'ouro', fr)
        C = np.stack([B[:, 0], B[:, 1]], 1); s.forma(T, sdf(C, [(0, 272), (30, 300), (0, 350)]), 'creme', 1-fr); s.risco(T, sdf(C, [(0, 284), (18, 302), (0, 330)]), 'jade', 2., 0, 1-fr); s.risco(T, sdf(C, [(0, 268), (36, 300), (0, 358)]), 'ouro', 1.8, .8, 1-fr)
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T): s.mat(T, 'pano', -.22); a, y = s.na_perna(T); s.risco(T, a*.6, 'ouro', 2.2, .9, (y > 700)*1.)
    def p_bota(s, T): s.mat(T, 'pano', -.2); a, y = s.na_perna(T); s.risco(T, a*.6, 'creme', 3., .9); s.risco(T, (abs(a)-34)*.6, 'jade', 1.4, 0)
    def p_pe(s, T): s.mat(T, 'pano', -.2); X, Y, H, L = s.pe_xy(T); A = np.stack([abs(X), Y], 1); s.tira(T, A, [(4, .74*L), (6, .52*L), (22, .30*L), (30, .16*L)], 2., 'ouro'); s.tira(T, A, [(9, .74*L), (13, .54*L), (30, .36*L)], 1.3, 'jade', None, 0)
MATERIAIS = ('elmo:tecido cobra:laca olho:nada presa:osso leque:seda tronco:tronco manga:manga gola:couro bacia:tecido perna:calca ombro:capa cauda:tecido faixa:tecido saia:tecido borda:tecido no:tecido borla:tecido mao:couro cano:couro pe:couro', 'ouro:ouro creme:tecido jade:tecido noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 7, 16, 30, 44, 56, 66, 78, 92, 115, 180], [e-64*k, e-65*k, e-66*k, e-67*k, e-65*k, e-60*k, e-52*k, e-44*k, e-34*k, e-18*k, e-6])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=34, feminino=14, robusto=26)[M.n])
def capacete(M, P):
    q = Topo(M); P.hk = q.k; W = {'Head': 1.}; L = capacho(M, P, _B(M), ('creme', 5.))[0]
    # cabeca da naja: ovo achatado que avanca sobre a testa, com dois olhos e as narinas
    n = [(-34, .10), (-30, .52), (-18, .86), (2, 1.), (22, .98), (40, .80), (54, .55), (62, .28), (64, .04)]; A = []
    for z, s in n: t = (z+34)/98; c = q(0, -101-9*np.sin(np.pi*min(t*1.1, 1))+22*t**2.2, 10-z*1.08); A.append([c+np.array([np.sin(G(a))*47*q.f*s, 0, np.cos(G(a))*(23 if np.cos(G(a)) > 0 else 15)*q.f*s**.8]) for a in np.arange(0, 360, 24)])
    V, F, U = anel(np.array(A), tampa0=True, tampa1=True, fora=None); cc = np.array(A).reshape(-1, 3).mean(0); F, U = orienta(V, F, U, lambda K: K-cc); L.append(cola(Peca('cobra', 'cobra', 'uniforme', V, F, U, 2.), W)); ex = [q(s*17, -84, -40) for s in (1, -1)]; na = [q(s*6, -80, -56) for s in (1, -1)]
    def cob(T, g): P.mat(T, 'creme', -.2); [T.tinta(TINTA, np.hypot((T.P[:, 0]-e[0])/1.5, (T.P[:, 1]-e[1])*.7)-3.4*q.f, (T.n[:, 2] > .02)*1.) for e in ex]; [T.tinta(TINTA, np.linalg.norm((T.P-e)*[1, .7, .4], axis=1)-1.5*q.f) for e in na]; T.tinta(COR['sombra'][0], abs(T.P[:, 2]-q(0, -90)[2]+(T.P[:, 1]-q.c[1])*.10)-.7, (T.n[:, 2] < .2)*(T.P[:, 1] < q.c[1]-8)*1.)
    ponto(P, 'cobra', cob); par_ = lambda x: dois(M, L, x)
    par_(chifre('dente', 'creme', [q(13, -78, -50), q(14, -69, -54), q(12, -60, -53)], 4.6*q.f, W, m=5, lados=7)); par_(chifre('presa', 'creme', [q(44, -54, -14), q(55, -28, -16), q(56, 8, -18), q(50, 44, -22), q(45, 62, -26)], 8.4*q.f, W, (.7, 1., 1., .74, .4, .03), 11, 8))
    for i, (a, b, c) in enumerate((((20, -90, -20), (46, -74, -8), (54, -44, 8)), ((16, -98, 0), (46, -86, 12), (56, -54, 26)))): par_(chifre(f'dobra{i}', 'creme', [q(*a), q(*b), q(*c)], 7.*q.f, W, (.4, 1., 1., .8, .5, .1), 8, 7))
    # leque: membrana inteira por tras da cabeca, varas com nos e a beira verde-azulada
    dz = dict(masculino=0, feminino=6, robusto=4)[M.n]; Rv = [q(46, 66, 56+dz), q(62, 18, 64+dz), q(80, -56, 62+dz), q(86, -126, 52+dz), q(74, -188, 42+dz)]; can = q(192, -28, 40+dz); b0 = q(50, 82, 54+dz); Rl = linha(Rv, 9); lt = lambda p, u, t: p*(1-t)+u*t
    fl = lambda t, a, m, b: a*(1-t)**2+2*m*t*(1-t)+b*t*t
    topo_ = lambda t: fl(t, Rl[-1], q(112, -96, 46+dz), can); base_ = lambda t: fl(t, Rl[0], q(96, 30, 50+dz), can)
    Q = [[lt(Rl[int(round(v*8))], can, 0)*(1-u)+0*can if u == 0 else (topo_(u)*v+base_(u)*(1-v) if False else None) for u in (0,)] for v in np.linspace(0, 1, 9)]
    # malha da asa do leque: v ao longo da vara, u da vara ate o canto; a borda de cima e a de baixo sao concavas
    Q = [];
    for j, v in enumerate(np.linspace(0, 1, 9)):
        li = []
        for u in np.linspace(0, 1, 8): e0, e1 = base_(u), topo_(u); r0 = Rl[j]*(1-u)+can*u; r1 = e0*(1-v)+e1*v; rz = Rl[0]*(1-u)+can*u; rt = Rl[-1]*(1-u)+can*u; li.append(r0+(e0-rz)*(1-v)+(e1-rt)*v+np.array([0, 10*np.sin(np.pi*u), 0]))
        Q.append(li)
    def memb(T, g):
        P.mat(T, 'creme', -.6); u, v = g['u'], g['v']
        for a, b in ((.16, .30), (.46, .56), (.74, .78)): T.tinta(COR['sombra'][0], np.maximum(a+(b-a)*u*0-v, v-a-.13*(1-u)**.7)*g['L'])
        d = np.minimum(v, 1-v)*g['L']*np.maximum(1-u, .0)+ (0)*u; d = np.minimum(np.minimum(v, 1-v)*2*0+np.minimum(P._t0(T), P._t1(T)), 99)-7; T.tinta(TINTA, d-1.); T.tinta(COR['jade'][0], d)
    dist = lambda C: (lambda T: np.min([np.linalg.norm((T.P*[-1 if T.P[:, 0].mean() < q.c[0] else 1, 1, 1]+[2*M.cab.X0 if T.P[:, 0].mean() < q.c[0] else 0, 0, 0])[:, [0, 2]]-c[[0, 2]], axis=1) for c in C], 0)); P._t0, P._t1 = dist([base_(t) for t in np.linspace(0, 1, 40)]), dist([topo_(t) for t in np.linspace(0, 1, 40)]); par_(lamina(P, 'leque', Q, [0, -1, 0], W, memb, dens=1.4))
    esp = lambda p: p*[-1, 1, 1]+np.array([2*M.cab.X0, 0, 0]); cu = lambda t: fl(t, Rl[-1], q(0, -40, 74+dz), esp(Rl[-1])); Q = [[(Rl[j]*(1-u)+esp(Rl[j])*u)*(1-v**2)+cu(u)*v**2+np.array([0, 16*np.sin(np.pi*u), 0]) for u in np.linspace(0, 1, 9)] for j, v in enumerate(np.linspace(0, 1, 9))]; cd = np.array([cu(t) for t in np.linspace(0, 1, 40)])
    def mm(T, g): P.mat(T, 'creme', -.6); d = np.min([np.linalg.norm(T.P[:, [0, 2]]-c[[0, 2]], axis=1) for c in cd], 0)-7; T.tinta(TINTA, d-1.); T.tinta(COR['jade'][0], d)
    L += lamina(P, 'leque_m', Q, [0, -1, 0], W, mm, dens=1.3); par_(bambu('vara', 'ouro', linha(Rv, 14), 9*q.f, W, (.36, .60, .80), 8, 5.)); par_(bola('vara_b', 'ouro', Rv[-1]+UP*5, 13*q.f, W, 11)); return L
def peitoral(M, P):
    L = tronco_(M, P, (11, 26, 13.)); R = P.R; r = R.r; ch = {'Chest': 1.}; WT = M.w_tronco; wo = w_ombro(M)
    y2 = lambda a: float(np.interp(abs(a), [0, 20, 40, 66, 90, 118, 150, 180], [316, 322, 340, 350, 352, 350, 334, 318]))
    def om(T, g): P.mat(T, 'creme', -.2); s_ = (g['v'] > .1)*1.; P.risco(T, g['fim']-26*r, 'jade', 4.4*r, 0, s_)
    for s in (1, -1): q, sm = manto(M, P, f'ombro{s}', 'creme', 26 if s > 0 else 206, 154 if s > 0 else 334, lambda a: y2(a if a <= 180 else a-360), wo, om, 'sombra', larg=lambda a: float(np.interp(abs(a if a <= 180 else a-360), [26, 60, 95, 130, 154], [.15, .62, .8, .7, .2])), nu=17, nv=7); L += q
    # as duas caudas compridas, com o avesso verde-azulado
    X = abs(M.p('RightUpperArm')[0])/r; cr = lambda T, g: (P.mat(T, 'creme', -.24), T.tinta(TINTA, abs(g['fim']-46*r-g['x']*.5)-.9), T.tinta(COR['jade'][0], g['fim']-46*r-g['x']*.5)); cauda(M, P, L, 'cauda', [(X-22, 300, 34), (X+18, 372, 48), (X+66, 470, 56), (X+102, 580, 54), (X+112, 640, 48), (X+100, 712, 40)], 96, [.45, -1, .1], w_capa(M), cr, None, 13)
    # faixa creme que cruza a cintura
    L.append(cinta(M, P, 'faixa0', 'creme', [(-104, 446, 4), (-60, 440, 4.5), (-10, 424, 5), (40, 404, 5), (90, 392, 4.5), (140, 398, 4), (190, 420, 4), (256, 446, 4)], 17, WT, .2, 30)); L.append(cinta(M, P, 'faixa1', 'creme', [(-40, 386, 3), (0, 392, 4), (44, 408, 4), (96, 430, 4), (150, 442, 3)], 11, WT, .2, 18))
    for s in (1, -1):
        for z, cs in ((26, False), (30, True)): b = R.f(s*42, 306, z, cs); f_ = norma([s*.25, 1 if cs else -1, .1]); L.append(torno(f'botao{s}{cs}', 'ouro', b, f_, UP, [(-14, 13*r), (0, 16*r), (3, 14.5*r), (3.4, 1)], ch, 14, dens=1.7)); L.append(voluta(f'boto_e{s}{cs}', 'ouro', b+f_*4.5, f_, UP, [(x*s*(1 if not cs else -1), y) for x, y in espi((0, 0), 2*r, 12*r, 0, 560, 14)], 2.8*r, 2.8*r, ch, (1, 1, 1), 22, 6)); L.append(chifre(f'corr{s}{cs}', 'ouro', [b-f_*2-UP*10*r, R.f(s*22, 334, 20 if not cs else 20, cs), R.f(s*4, 346, 18, cs)], 3.8*r, ch, (1, 1, 1), 7, 6))
        L.append(chifre(f'presa{s}', 'creme', [R.f(s*46, 322, 20), R.f(s*51, 350, 18), R.f(s*49, 376, 14), R.f(s*42, 398, 12)], 8*r, ch, (.7, 1., .95, .7, .4, .03), 9, 8))
    for cs in (False, True):
        c = R.f(0, 350, 22, cs); f_ = [0, 1 if cs else -1, .1]; o, fim = laco(f'no{cs}', 'jade', c, f_, UP, 24*r, ch, 1.5, .17, .40); L += o; [L.extend(borla(f'borla{cs}{i}', 'jade', p+UP*2, 8*r, 30*r, ch)) for i, p in enumerate(fim)]
    return L+punho(M, 'pano', None)
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_vestido(M, V); L = pernas(M, 'perna'); S = Cone(M, P, [(430, 4, 4), (520, 20, 14), (620, 42, 26), (720, 66, 38), (820, 86, 48), (900, 92, 52)]); esc = lambda T, g: (P.mat(T, 'pano', -.24), T.tinta(COR['noite'][0], abs(abs(g['x'])-g['h']*.5)-.9))
    for i, (a0, a1, y0, y1, yp) in enumerate(((-24, 22, 838, 862, 884), (20, 66, 846, 868, 852), (62, 112, 860, 840, 850), (108, 156, 850, 870, 838), (152, 204, 842, 864, 892), (200, 250, 868, 850, 840), (246, 300, 846, 862, 856), (296, 338, 866, 840, 852))):
        am = a0+(a1-a0)*.45; L += painel(M, P, S, f'saia{i}', [(a0, 446), (a0, 640), (a0, y0)], [(a1, 446), (a1, 640), (a1, y1)], (i % 2)*2.2, W, esc, 11, 9, barra=lambda u, yp=yp, y0=y0, y1=y1: max(0, 1-abs(u-.45)/.45)*(yp-min(y0, y1)-6)*.9)
    cr = liso(P, 'creme'); z_ = lambda A, z: [(a+z, y) for a, y in A]
    for z in (0, 180):
        L += faixa_saia(M, P, S, f'faixa_a{z}', z_([(-104, 560), (-60, 536), (-10, 500), (40, 466), (84, 446)], z), (38, 50, 50, 42, 26), 9, W, cr, 25, 4, None); L += faixa_saia(M, P, S, f'faixa_b{z}', z_([(-100, 712), (-66, 672), (-20, 612), (30, 560), (76, 524), (110, 506)], z), (38, 70, 70, 58, 46, 26), 13, W, cr, 28, 5, None)
        L += faixa_saia(M, P, S, f'faixa_c{z}', z_([(104, 588), (72, 640), (44, 694), (16, 742), (-10, 772), (-22, 784)], z), (28, 60, 66, 58, 50, 46), 8, W, cr, 24, 5, None)
        # ponta quadrada com a voluta
        C = np.array([(-30, 752), (6, 742), (20, 800), (-14, 838)]); f_ = 1; m = C.mean(0)+[z, 0]; E = [(a+z, y) for a, y in (C[0], C[3])]; D = [(a+z, y) for a, y in (C[1], C[2])]; k = lambda T, g: (P.mat(T, 'creme', -.24), T.linha(np.stack([g['u']*100, g['v']*100], 1), [(22, 24), (76, 26), (76, 72), (36, 72), (36, 46), (56, 46)], 3.6, TINTA)); L += painel(M, P, S, f'borda_p{z}', E, D, 16, W, k, 9, 7, tras=None)
        for s in (1, -1):
            for i, (c0, a0, a1, a2, y0, y1) in enumerate(((66, 44, 94, 88, 560, 910), (30, 12, 56, 34, 600, 856))): f_ = lambda x: (x if s > 0 else -x)+z; e, d = [(f_(c0-1), y0), (f_(a0), y0+150), (f_(a0+(a2-a0)*.6), y1-60), (f_(a2-.4), y1)], [(f_(c0+1), y0), (f_(a1), y0+150), (f_(a1+(a2-a1)*.6), y1-60), (f_(a2+.4), y1)]; L += painel(M, P, S, f'borda{z}{s}{i}', *((e, d) if s > 0 else (d, e)), lambda v: 4+3*v, W, cr if i else (lambda T, g: (P.mat(T, 'creme', -.24), T.tinta(TINTA, g['fim']-52-g['x']*.8-1), T.tinta(COR['jade'][0], g['fim']-52-g['x']*.8))), 10, 12, tras=None if i else 'jade')
        L += faixa_saia(M, P, S, f'faixa_j{z}', z_([(-100, 746), (-78, 720), (-52, 684), (-30, 650)], z), (40, 46, 30, 6), 10.5, W, liso(P, 'jade'), 14, 4, None)
    par(L, perna_ate(M, P, 'perna', 812, 905)); return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'pano', 'pano', .10, 4., 3.); 
    for i, (k, ra) in enumerate(((.24, 10.5), (.52, 9.5))): par(L, l.aro(f'aro{i}', 'ouro', k, ra*g, 8*g, 6*g))
    par(L, l.aro_m('aro2', 'ouro', -4, 10*g, 7.5*g, 4.)); C = [l.pt(k, a, 8*g) for k, a in ((.24, -30), (.33, 0), (.42, 34), (.52, 60))]; par(L, chifre('liga', 'ouro', C, 4.6*g, l.W, (1, 1, 1), 7, 6)); par(L, chifre('lig2', 'ouro', [l.pt(k, a, 8*g) for k, a in ((.52, -40), (.62, -6), (.72, 28), (.84, 50))], 4.6*g, l.W, (1, 1, 1), 7, 6)); return L
def botas(M, P):
    dy = lambda a: 13*max(np.cos(G(a)), 0)**4; b, L, y0, yn = bota_(M, P, 884, cano_=((0, 6.), (.4, 5.), (1., 4.6))); r = P.R.r; par(L, b.aro('boca', 'ouro', y0, 9*r, 6*r, 7.*r, dy)); par(L, b.aro('forro_b', 'ouro', y0+3, 5*r, 5*r, 3.*r)); return L
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
