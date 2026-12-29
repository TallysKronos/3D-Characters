"""Set Fedim, pela prancha refs/campos-da-alma/04-*: faixa com orelhas redondas e topete creme, jaqueta coral aberta com as costas pretas e raio creme, pipa presa por cordao, bermuda bufante, luva sem dedos e tenis de cano alto."""
from roupa import *
COR = dict(pano=('3B3339', '27202A', '5C515B'), coral=('FA7667', 'CB4C49', 'FFA391'), creme=('FBEBCF', 'DDBF98', 'FFF7E6'), ouro=('F6B93A', 'CE8620', 'FFDC82'), teal=('177F86', '0E5A64', '3FA6A9'), gola=('F6B93A', 'CE8620', 'FFDC82'), luva=('3B3339', '27202A', '5C515B'), noite=('A44A44', '7E3438', 'C46C60'))
esp_ = lambda p: p+[(-x, y) for x, y in p[::-1]]
class Pinta(Pano):
    LISO = dict(escuro=('pano', -.2), pelo=('pano', -.05), coral=('coral', -.2), creme=('creme', -.2), sola=('creme', -.3), ouro=('ouro', -.1), cad=('coral', -.15), corda=('creme', -.15), teal=('teal', -.2))
    def __init__(s, M): super().__init__(M, COR)
    def ang(s, T): A, fr = s.tronco(T); return np.degrees(np.arctan2(T.P[:, 0], -(T.P[:, 1]-s.R.cx))), A[:, 1], A
    def jaqueta(s, T):
        s.mat(T, 'coral', -.2); a, y, A = s.ang(T); b = abs(a); s.forma(T, (np.interp(y, [280, 390, 540], [98, 106, 108])-b)*.95, 'pano'); s.forma(T, sdf(np.stack([b*.95, y], 1), [(50, 498), (80, 378), (94, 400), (108, 470), (104, 498)]), 'teal'); c = (T.n[:, 1] > .1)*1.; s.forma(T, sdf(np.stack([abs(A[:, 0]), y], 1), esp_([(17, 270), (15, 330), (24, 372), (9, 408), (12, 440), (.5, 508)])), 'creme', c)
    def p_corpo(s, T): s.jaqueta(T); a, y, A = s.ang(T); s.forma(T, abs(A[:, 0])-np.interp(y, [280, 330, 500], [15, 20, 26]), 'creme', (T.n[:, 1] < .2)*1.)
    def p_aberta(s, T): s.jaqueta(T); a, y, A = s.ang(T); s.forma(T, 517-y, 'creme')
    def p_perna(s, T): s.mat(T, 'pano', -.2); a, y = s.na_perna(T); T.tinta(COR['pano'][1], abs(a+50)*.5-.6, (y > 540)*1.)
    def p_pe(s, T): s.mat(T, 'pano', -.2); X, Y, H, L = s.pe_xy(T); s.forma(T, Y-.27*L+abs(X)**2*.005, 'creme'); s.forma(T, np.maximum(abs(X)-10, Y-.62*L), 'pano', (T.n[:, 2] > .2)*(Y > .27*L)*1.)
    def p_cano(s, T): s.mat(T, 'pano', -.2); X, Y, H, L = s.pe_xy(T); s.fio(T, abs(X)-13, 'A89A96', (T.n[:, 1] < 0)*1.)
    def p_solado(s, T): s.mat(T, 'creme', -.3); X, Y, H, L = s.pe_xy(T); T.tinta(COR['pano'][0], np.maximum(abs(H-8)-1.5, .38*L-Y))
MATERIAIS = ('tiara:tecido orelha:tecido pena:tecido tronco:tecido manga:manga aberta:tecido mao:couro punho:tecido canela:pele antebraco:pele bacia:tecido perna:calca bota:tecido cano:tecido boca:tecido', 'escuro:tecido pelo:pelo creme:tecido coral:tecido cad:tecido corda:tecido ouro:tecido solado:liso sola:liso noite:nada')
def tiara_(M): return Tiara(M, 30, 28, 4.5, 9, 22)
def cabelo(M, m): return tiara_(M).cabelo(m)
def capacete(M, P):
    t = tiara_(M); W = {'Head': 1.}; L = [t.faixa('escuro')]; k = (M.D['olho']['c'][1]-M.D['rosto'][0][0])/97
    for s in (-1, 1):
        c = t.pt(48*s, 0, 22*k); n = norma([s*.20, -.97, .10]); L.append(torno(f'orelha{s}', 'pelo', c, n, UP, [(-13*k, 5), (-11*k, 17*k), (-3*k, 26*k), (5*k, 26*k), (9*k, 21*k), (6*k, 15*k), (4*k, 1)], W, 16, dens=1.6))
    b = t.pt(0, -9, 5); fr = norma([0, -.80, .60]); C = np.array([(0, -12), (9, 2), (14, 18), (14, 34), (6, 30), (3, 46), (-4, 37), (-11, 41), (-15, 27), (-11, 8)])*k; q = prisma(P, 'pena', 'creme', b+fr*3, fr, UP, C, W, 6*k, 4*k, meio=np.array([0, 28*k])); L.append(q); return L
def peitoral(M, P):
    R = P.R; r = R.r; ch = {'Chest': 1.}; T = T_(M); Ws = lambda V: [a if M.D['sola']-v[2] < M.yb1 else b for v, a, b in zip(V, w_ombro(M, .8, 1.5, .3)(V), w_saia(M, V))]; L = camisa(M, P, 'corpo', 500, 4., 3, 'coral', 6.); par(L, barra_braco(M, P, 'barra_m', 'coral', .19, .345, 8.)); par(L, antebraco(M, .20))
    ab = lambda y: float(np.interp(y, [284, 330, 420, 535], [15, 20, 21, 20])); y0 = lambda a: float(np.interp(abs(a), [15, 44, 58, 72, 108, 122, 136, 180], [288, 291, 330, 384, 384, 330, 291, 288]))
    def sup(u, v, e): a0 = 21; a = a0+(360-2*a0)*u; a = a if a <= 180 else a-360; y = y0(a)*(1-v)+533*v; g = max(0, 1-(abs(a)-21)/40); a = np.sign(a)*(ab(y)+(abs(a)-21)*(180-ab(y))/159); return T(R.Y(y), a, (.8+6.5*min(1, v*2.2)+3*v*v)*r*(1+.3*g)+e)
    q = placa('aberta', 'aberta', sup, 41, 9, 2.6, Ws, fundo=0., dens=1.6); L += [q, verso('aberta_v', 'noite', sup, 41, 9, Ws, -.6)]
    for s in (0, 1): C = np.array([sup(s, v, 1.2) for v in np.linspace(0, 1, 12)]); L.append(cano(f'vivo{s}', 'ouro', C, 4.2*r, 3.6*r, [0, -1, 0], 7, Ws, 1.7))
    L += gola(M, P, 13, 18, 26, False); L.append(rolo(M, P, 'golinha', 'creme', 3, .80, 4., 3.4, ch))
    # bolsos
    for s in (-1, 1):
        u0 = .5-(.5-.115)*(1 if s > 0 else -1); f = lambda x, y, z, u0=u0: sup(u0+x/330, np.clip((478-y-290)/243, 0, 1), 1.5+z); L.append(laje(f'bolso{s}', 'creme', f, cheio([(-19, 20), (19, 20), (20, -22), (-20, -22)], 2), Ws, (-3., 3.5, 5.), .92, 1.9, True)); L.append(laje(f'abab{s}', 'creme', f, cheio([(-20, 25), (20, 25), (20, 8), (0, 2), (-20, 8)], 2), Ws, (-2., 6., 7.4), .92, 1.9, True)); c = f(0, 11, 7); L.append(torno(f'botao{s}', 'escuro', c, norma(f(0, 11, 20)-c), UP, [(-1, 4.4*r), (1.8, 4.2*r), (2.6, 1)], Ws(np.array([c]))[0], 8, dens=2.))
    # cordao: do ombro esquerdo ao quadril direito, pela frente e pelas costas
    fr = [(75, 283, 6), (50, 292, 9), (30, 318, 12), (5, 352, 11), (-25, 392, 13), (-52, 425, 13), (-80, 452, 13), (-105, 455, 13), (-135, 428, 13), (-160, 395, 13), (-190, 352, 15), (-205, 326, 16)]; L.append(cinta(M, P, 'cordao', 'corda', fr, 3.9, lambda V: w_ombro(M, .8, 1.5, .3)(V), 1., 38))
    for i, (a, y) in enumerate(((14, 340),)): c = M.tronco(R.Y(y), a, 13*r); L += [bola(f'no{i}', 'corda', c, 7*r, ch, 9), bola(f'nob{i}', 'corda', c+np.array([7, 0, -7])*r, 5.5*r, ch, 8)]
    # pipa nas costas, do lado esquerdo
    c = R.f(50, 318, 26, True); n = norma([.12, 1, .12]); up = norma([.20, 0, 1.]); up = norma(up-n*(up@n)); la = np.cross(up, n); Q = [c+up*50*r, c+la*40*r, c-up*58*r, c-la*40*r]; Wk = mistura((.8, {'Chest': 1.}), (.2, {'LeftShoulder': 1.})); m = c+n*7*r
    for i, (a, b) in enumerate(zip(Q, Q[1:]+Q[:1])): G_ = np.array([[m+(a-m)*x+(b-a)*x*y for y in (0, .5, 1.)] for x in (.02, .5, 1.)]); L += folha(f'pipa{i}', 'coral' if i % 2 else 'teal', G_, n, Wk, 1.7)
    for i, (a, b) in enumerate(((Q[0], Q[2]), (Q[1], Q[3]))): L.append(cano(f'vara{i}', 'corda', np.array([a, m+n*2, b]), 2.9*r, 2.9*r, n, 6, Wk, 1.6)); L.append(cano(f'varb{i}', 'corda', np.array([a, m-n*3, b]), 2.4*r, 2.4*r, n, 6, Wk, 1.6))
    L.append(aro('pipa_b', 'corda', np.array([a*(1-t)+b*t for a, b in zip(Q, Q[1:]+Q[:1]) for t in (0, .5)]), 2.*r, 2.*r, n, Wk, 5))
    for i, p in enumerate(Q+[m+n*3]): L.append(bola(f'pno{i}', 'corda', p, 5.*r, Wk, 8))
    for i, (cr, dx, h) in enumerate((('coral', 6, 72), ('teal', 24, 60))): p = Q[2]; L += fita(P, f'fita{i}', cr, [p, p+np.array([dx*.2, 4, -h*.35])*r, p+np.array([dx*1.3, 9, -h*.65])*r, p+np.array([dx, 5, -h])*r], 11*r, n, Wk)
    return L
def calca(M, P):
    R = P.R; k = R.r; T = T_(M); ch = {'Hips': 1.}; L = calcao(M, P, 'perna', [(580, 6), (605, 13), (632, 19), (655, 23), (674, 23), (686, 16), (691, 9)], 4., 2.); par(L, barra(M, P, 'barra', 'escuro', 684, 712, 10.)); par(L, canela(M, 690, 885, 11)); W = lambda V: w_saia(M, V)
    Q = np.array([[T(R.Y(y), a, e*k) for a in np.arange(0, 360, 15.)] for y, e in ((452, -3), (450, 2.), (462, 2.6), (484, 2.6), (494, .5), (496, -5))]); V, F, U = anel(Q, fora=lambda K: (K-[0, R.cx, 0])*[1, 1, 0]); L.append(cola(Peca('cos', 'escuro', 'uniforme', V, F, U, 1.3), W))
    c = M.perna(R.Y(530), 60, 8*k)*[0, 1, 1]+[0, -6, 0]; c[1] = min(c[1], T(R.Y(515), 0, 5*k)[1]); c[2] = R.Z(512); q, fim = laco('lacod', 'corda', c, [0, -1, .1], UP, 20*k, ch, 1.7, .14, .45); L += q
    for i, p in enumerate(fim): L.append(bola(f'ponta{i}', 'corda', p, 5*k, ch, 8))
    return L
def luvas(M, P): return luvinha(M, P, 'ouro', 1.2, 0., 1.6, 1.0, 1.09)[0]
def botas(M, P):
    b, o = tenis(M, P, 872, 'cano', 'solado', 20, 3., 4.6, 5, 'creme'); L = []; par(L, o); par(L, canela(M, 800, 900)); par(L, cadarco(b, o, 'cad', (32, 42, 52, 62, 72), 11, 2.7, b.W, 1.05)); return L
ESCONDE = SO_A_MAO; COS = ('cos', 'laco', 'ponta')
TEX = dict(peitoral=1024, calca=1024, capacete=512, botas=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
