"""Set Noveloz, pela prancha refs/campos-da-alma/02-*: gorro de trico com duas argolas e remendo, camiseta azul com faixas de trico cruzadas, bermuda creme de bolsos azuis e cinto de corda, mitene de trico, meia franzida e tenis."""
from roupa import *
COR = dict(pano=('55B6CB', '2F88A3', '8AD6E2'), trico=('FBC441', 'DC9420', 'FFE08C'), creme=('FCEBD0', 'DDBE98', 'FFF7E8'), azul=('4FA3C6', '2B749B', '86C8DE'), luva=('4391B4', '296A8C', '74B6D0'), ouro=('FBC441', 'D98E1E', 'FFE08C'), remendo=('F6D3AE', 'D6A981', 'FFE6CC'), costura=('5A3A28', '5A3A28', '5A3A28'), noite=('A9825E', '87664A', 'C6A07A'), gola=('55B6CB', '2F88A3', '8AD6E2'), tenis=('3F9FB9', '27728F', '73C2D4'))
class Pinta(Pano):
    LISO = dict(pano=('pano', -.2), creme=('creme', -.2), azul=('azul', -.2), sola=('creme', -.3), corda=('ouro', -.1), trico=('trico', -.15), punhol=('trico', -.15), meia=('creme', -.15), cad=('creme', -.2), argola=('trico', -.1))
    def __init__(s, M): super().__init__(M, COR)
    def p_perna(s, T):
        s.mat(T, 'creme', -.2); a, y = s.na_perna(T); T.tinta(COR['creme'][1], abs(a+4)*.55-.6, (y > 520)*1.)
    def p_camisa(s, T): s.mat(T, 'pano', -.2)
    def p_pe(s, T):
        s.mat(T, 'tenis', -.2); X, Y, H, L = s.pe_xy(T); s.forma(T, Y-.27*L+abs(X)**2*.005, 'creme'); s.fio(T, Y-.60*L+H*.25, 'A9DCE6')
    def p_cano(s, T): s.mat(T, 'tenis', -.2)
    def luva_(s, T, a, e): d = np.maximum(-e-6.5, e+.2); T.tinta(TINTA, abs(e+7)-.8, (e < 0)*1.); T.tinta(COR['trico'][0], d)
    def p_solado(s, T): s.mat(T, 'creme', -.3); T.tinta(COR['creme'][1], abs(T.P[:, 2]-7)-.8)
MATERIAIS = ('gorro:trico dobra:trico argola:trico faixa:trico volta:trico mao:trico punho:trico meia:trico tronco:tronco manga:manga bacia:tecido perna:calca canela:pele antebraco:pele bota:tecido cano:tecido', 'corda:liso pano:tecido creme:tecido azul:tecido cad:tecido solado:liso sola:liso noite:nada')
def _b(M): e = M.D['olho']['c'][1]; t = M.D['rosto'][0][0]; k = ((e-t)/97)**.6; return curva([0, 30, 55, 75, 92, 115, 145, 180], [e-50*k, e-49*k, e-43*k, e-35*k, e-28*k, e-19, e-11, e-8])
def _gorro(M):
    """casca do gorro: a cabeca engordada e um pouco mais alta, do alto ate a beira"""
    b = _b(M); t = M.D['rosto'][0][0]; cen = centro(M); th = np.r_[np.arange(-172, 181, 12.)]; z0 = M.zy(M.D['olho']['c'][1]-45)
    def f(a, v, e): y = (t+1.5)*(1-v)+float(b(abs(a)))*v; p = M.cabeca(a, M.linha(y), 13+e); p[:2] = cen[:2]+(p[:2]-cen[:2])*(1+.05*np.sin(np.pi*v)); p[2] += max(p[2]-z0, 0)*.10+3*(1-v); return p
    vs = np.r_[0, .05, .12, .21, .32, .45, .6, .76, .92, 1.]; return np.array([[f(a, v, 0) for a in th] for v in vs]), th, f, cen
def cabelo(M, m):
    A, th, f, cen = _gorro(M); V, F, U = anel(A, tampa0=True); return gorro_cabelo(M, m, triangulos([Peca('g', 'g', 'uniforme', V, F, U)]), A[-1], 5., 1.8)
def capacete(M, P):
    A, th, f, cen = _gorro(M); W = {'Head': 1.}; L = []; k = P.R.r; V, F, U = anel(A, tampa0=True, fora=None); F, U = orienta(V, F, U, lambda K: K-cen); L.append(cola(Peca('gorro', 'trico', 'uniforme', V, F, U, 1.5), W)); V, F, U = anel(np.array([[f(a, v, -6) for a in th] for v in (0, .1, .3, .6, .97, 1.)]), tampa0=True, fora=None); F, U = orienta(V, F, U, lambda K: cen-K); L.append(cola(Peca('forro', 'noite', 'uniforme', V, F, U, .6), W))
    B = lambda a, h, e: f(a, 1., e)+UP*h; Q = np.array([[B(a, h, e) for a in th] for h, e in ((2, -6), (-1, -3), (-3, 2), (-1, 6), (12, 7), (23, 6), (27, 3.5), (25, -3))]); V, F, U = anel(Q, fora=None); F, U = orienta(V, F, U, lambda K: (K-cen)*[1, 1, 0]); L.append(cola(Peca('dobra', 'trico', 'uniforme', V, F, U, 1.7), W))
    R = float(max(r[3] for r in M.D['rosto']))
    for s in (1, -1): x = s*(R+4); c = np.array([x, cen[1]+2, M.zy(M.D['rosto'][0][0])+13]); d = norma([s*.55, 0, .84]); la = norma(np.cross(d, [0, -1, 0])); L.append(aro(f'argola{s}', 'argola', np.array([c+(d*np.cos(t)+la*np.sin(t))*19*k**.5 for t in G(np.arange(18)*20.)]), 8.6*k**.5, 8.6*k**.5, [0, -1, 0], W, 9))
    L.append(remendo(P, 'remendo_g', lambda x, y, z: B(-35+x*1.05, 14+y, 7.+z), np.array([(-14, 14), (12, 17), (14, -13), (-12, -15)]), W)); return L
def peitoral(M, P):
    R = P.R; r = R.r; L = camisa(M, P, 'camisa', None, 0., 3, 'camisa', 5.); par(L, barra_braco(M, P, 'barra_m', 'pano', .19, .345, 7.)); par(L, antebraco(M, .20)); L.append(rolo(M, P, 'golinha', 'pano', 4, 1.03, 4.5, 3.6)); L += gola(M, P, -4, 2, 20, False); Wt = w_ombro(M, .75, 1.4, .3)
    A = [(168, 402), (205, 352), (233, 312), (250, 291), (270, 283), (292, 290), (311, 306), (336, 336), (362, 366), (392, 398), (420, 416), (446, 424)]
    L.append(cinta(M, P, 'faixa0', 'trico', [(a, y, 3.) for a, y in A], 19, Wt, .21, 34)); L.append(cinta(M, P, 'faixa1', 'trico', [(-a, y, 5.4) for a, y in A], 19, Wt, .21, 34))
    for i, (y0, am, e, w) in enumerate(((409, 15, 5.4, 15), (412, -15, 7.6, 14))): C = np.array([M.tronco(R.Y(y0+am*np.sin(G(a))), a, e*r) for a in np.arange(0, 360, 12.)]); L.append(aro(f'volta{i}', 'trico', C, 3.2*r, w*r, fora_de(C), M.w_tronco, 8))
    return L
def calca(M, P):
    R = P.R; k = R.r; T = T_(M); W = lambda V: w_saia(M, V); ch = {'Hips': 1.}; L = calcao(M, P, 'perna', [(585, 9), (610, 14), (635, 18), (655, 21), (668, 21), (672, 16)], 5.); par(L, barra(M, P, 'barra', 'creme', 665, 696, 23.5))
    # cos com passantes, corda e laco
    Q = np.array([[T(R.Y(y), a, e*k) for a in np.arange(0, 360, 15.)] for y, e in ((452, -3), (450, 2.6), (462, 3.6), (482, 3.4), (494, 1.), (496, -5))]); V, F, U = anel(Q, fora=lambda K: (K-[0, R.cx, 0])*[1, 1, 0]); L.append(cola(Peca('cos', 'creme', 'uniforme', V, F, U, 1.3), W))
    for i, a in enumerate((-34, 34, 88, -88, 140, -140)): C = np.array([T(R.Y(y), a, e*k) for y, e in ((451, 3), (453, 10.5), (465, 12), (477, 10.5), (479, 3))]); L.append(cano(f'passante{i}', 'creme', C, 1.8*k, 4.2*k, norma((C[2]-[0, R.cx, C[2][2]])*[1, 1, 0]), 6, W, 1.6))
    L.append(cinto_(M, P, 'corda', 'corda', 465, 6.4, 5., W, 26)); c = T(R.Y(466), 0, 11*k); q, fim = laco('lacod', 'corda', c, [0, -1, .15], UP, 27*k, ch, 1.5, .16, .50); L += q
    for i, p in enumerate(fim): L += borla(f'borla{i}', 'corda', p+UP*2, 6.*k, 22*k, ch)
    # bolsos cargo
    sup = lambda x, y, z: M.perna(R.Y(612-y*k*50/(R.Y(640)-R.Y(590))), 292+x*1.25, (17+(-y)*.13)*k+z); q = laje('bolso', 'azul', sup, cheio([(-20, 24), (20, 24), (21, -24), (15, -31), (-15, -31), (-21, -24)], 2), M.w_perna, (-6., 4., 5.5), .93, 1.9, True); par(L, q); q = laje('aba', 'azul', sup, cheio([(-22, 30), (22, 30), (23, 14), (-23, 14)], 2), M.w_perna, (-3., 7., 8.5), .92, 1.9, True); par(L, q)
    par(L, canela(M, 664, 885, 12)); return L
def luvas(M, P): return luvinha(M, P, 'punhol', 2.2, .7, 1.6, .955, 1.12)[0]
def botas(M, P):
    R = P.R; k = R.r; b, o = tenis(M, P, 908, 'cano', 'solado', 19, 3., 4.4, 5); L = []; par(L, o); an = np.arange(20)*18.; f = nu_perna(M)
    A = [[M.perna(R.Y(806), a, f(R.Y(806))) for a in an]]+[[M.perna(R.Y(y), a, e*k+.9*k*np.sin(G(a*3)+y)) for a in an] for y, e in ((804, 1.5), (808, 3.8), (828, 4.2), (836, 2.6), (846, 5.2), (854, 3.), (864, 6.2), (872, 3.4), (882, 6.4), (891, 5.4), (900, 5.8), (912, 2.))]; V, F, U = anel(np.array(A)); par(L, cola(Peca('meia', 'meia', 'uniforme', V, F, U, 1.5), M.w_perna)); par(L, canela(M, 780, 830, 4))
    par(L, cadarco(b, o, 'cad', (32, 44, 56, 68), 10, 2.5, b.W, .95)); return L
ESCONDE = SO_A_MAO; COS = ('cos', 'passante', 'corda', 'laco', 'borla')
TEX = dict(peitoral=1024, calca=1024, capacete=1024, botas=1024, luvas=512)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
