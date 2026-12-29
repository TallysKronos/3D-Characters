"""Set Rabbito Retalho, pela prancha refs/campos-da-alma/01-*: faixa com orelhas de losango, capinha de duas pontas com remendo e dois cordoes de laco atras, blusa creme de manga dobrada, calca fofa na canela, luva sem dedos, botina de cadarco."""
from roupa import *
COR = dict(pano=('1D6166', '12454C', '2F7D82'), creme=('FCE6CB', 'DDBB98', 'FFF5E6'), gola=('1D6166', '12454C', '2F7D82'), luva=('FCE6CB', 'DDBB98', 'FFF5E6'), ouro=('F9B31C', 'CC8410', 'FFDF82'), remendo=('FFE6C6', 'D9B48E', 'FFF5E6'), costura=('2B2320', '2B2320', '2B2320'), noite=('B08E70', '8F7058', 'C9A98A'))
class Pinta(Pano):
    LISO = dict(pano=('pano', -.2), creme=('creme', -.2), sola=('creme', -.3), ouro=('ouro', -.1))
    def __init__(s, M): super().__init__(M, COR)
    def p_perna(s, T): s.mat(T, 'pano', -.2)
    def p_blusa(s, T): s.mat(T, 'creme', -.2)
    def p_pe(s, T):
        s.mat(T, 'creme', -.2); X, Y, H, L = s.pe_xy(T); s.forma(T, Y-.30*L+abs(X)**2*.004, 'pano'); s.forma(T, np.maximum(.70*L-Y+H*.12, H-52), 'pano')
    def p_bota(s, T): s.mat(T, 'creme', -.2)
MATERIAIS = ('tiara:tecido orelha:tecido manto:capa tronco:tronco manga:manga bacia:tecido perna:calca barra:tecido rolo:tecido canela:pele antebraco:pele mao:tecido punho:tecido bota:tecido cano:tecido boca:tecido cad:tecido laco:tecido remendo:tecido', 'ouro:ouro sola:liso solado:liso noite:nada')
def tiara_(M): return Tiara(M, 22, 30, 4.5, 9, 24)
def cabelo(M, m): return tiara_(M).cabelo(m)
def capacete(M, P):
    t = tiara_(M); W = {'Head': 1.}; L = [t.faixa('creme')]; k = (M.D['olho']['c'][1]-M.D['rosto'][0][0])/97; fr = norma([0, -1, .12]); up = UP
    for s in (-1, 1):
        a = 17*s; b = t.pt(a, 0, -3); S = np.array([s, 1.])*k
        C = np.array([(-7, -6), (11, -6), (30, 10), (62, 48), (72, 80), (64, 122), (30, 84), (4, 30)])*S
        o = prisma(P, f'orelha{s}', f'orelha{s}', b, fr, up, C, W, 7*k, 7*k, dens=2., meio=np.array([34, 62])*S); L.append(o)
        def pinta(T, g, o=o, S=S):
            Q = o.local(T.P); X = Q[:, :2]/S; P.mat(T, 'pano', -.2); fr_ = (T.n[:, 1] < .6)*1.; P.forma(T, -(X[:, 1]-np.interp(X[:, 0], [-8, 12, 34, 62], [40, 14, 88, 140]))*.8+0, 'creme', fr_)
            P.forma(T, dseg(X, [(13, -4), (34, 84), (64, 122)])-3., 'ouro', fr_)
        solto(P, f'orelha{s}', pinta); tp = b+np.cross(up, fr)*C[5][0]+up*C[5][1]; L.append(bola(f'ponta{s}', 'ouro', tp, 6.2*k, W, 9))
        if s < 0:
            c = b+np.cross(up, fr)*(43*S[0])+up*66*k; g = G(-14); q = np.array([(-11, 10), (10, 13), (12, -9), (-9, -12)])*k; la = np.cross(up, fr); L.append(remendo(P, 'remendo_o', lambda x, y, z: c+la*x+up*y+norma(fr)*(z+8.5*k-abs(x)*.12), q, W, e=(-5, 1.5, 3)))
    c = t.pt(0, -2, t.e+.5); n = t.d(0)*.55-t.nv*0+np.array([0, -.8, 0]); L.append(sinal('losango', 'pano', c+norma(n)*1, n, UP, [(0, 11), (10, 0), (0, -11), (-10, 0)], W, (-6, 3, 4.5))); return L
def peitoral(M, P):
    R = P.R; r = R.r; ch = {'Chest': 1.}; L = camisa(M, P, 'blusa', 497, 7., 5, 'blusa', 3.); par(L, barra_braco(M, P, 'barra_m', 'creme', .42, .66, 7.5)); par(L, antebraco(M, .60))
    # barra da blusa: um rolinho
    T = T_(M); C = np.array([T(R.Y(491), a, 5.*r) for a in np.arange(0, 360, 15)]); L.append(aro('rolo_b', 'creme', C, 4.5*r, 6*r, UP, lambda V: w_saia(M, V), 8))
    y2 = lambda a: float(np.interp(abs(a), [0, 9, 20, 42, 66, 92, 118, 142, 160, 171, 180], [396, 410, 392, 352, 342, 352, 348, 362, 398, 408, 384]))
    q, sm = manto(M, P, 'manto', 'pano', -180.5, 180.5, y2, w_ombro(M, braco=.6), lambda T, g: P.mat(T, 'pano', -.24), 'pano', larg=lambda a: .34+.30*np.sin(G(min(abs(a), 180)))**2, nu=41, nv=9, e0=9., fora=5.); L += q
    L += [rolo(M, P, 'rolo0', 'pano', 2, 1.24, 9, 8, ch, 1.5, -5), rolo(M, P, 'rolo1', 'pano', 13, 1.06, 8, 8.5, None, 2., -7)]; L += [p for p in gola(M, P, 2, 6, 20, False)]
    f = lambda x, y, z: sm(.5+(-27+x*.44)/361, .60-y/86, 2.6+z); L.append(remendo(P, 'remendo_p', f, np.array([(-17, 14), (13, 18), (18, -13), (-12, -17)]), ch))
    # dois cordoes nas costas, com laco
    for i, (x0, P_) in enumerate(((22, [(4, 372, 40), (-34, 424, 50), (-72, 446, 52), (-97, 440, 48)]), (-6, [(-14, 340, 40), (-34, 372, 48), (-56, 388, 50), (-74, 386, 48)]))):
        a = R.f(x0, 303, 17, True); yb = a[1]; S_ = lambda x, y, d: np.array([x*float(R.k(R.Y(y))), yb+(d-24)*r, R.Z(y)]); L.append(bola(f'bolinha{i}', 'ouro', a, 6.5*r, ch, 9)); C = linha([a]+[S_(*p) for p in P_], 14); L.append(cano(f'cordao{i}', 'ouro', C, 3.1*r, 3.1*r, [0, 1, 0], 6, ch, 1.6)); q, _ = laco(f'lc{i}_', 'ouro', C[-1], [-.25, 1, .1], [-.25, 0, 1.], 21*r, ch, .95, .22, .45); L += q
    return L
def calca(M, P):
    R = P.R; k = R.r; L = calcao(M, P, 'perna', [(585, 2), (620, 6), (655, 10), (690, 14), (722, 18), (748, 20), (764, 18), (776, 9), (780, 6)], 1.5, 2.2); par(L, barra(M, P, 'barra', 'creme', 775, 806, 9.)); par(L, canela(M, 780, 880))
    f = lambda x, y, z: M.perna(R.Y(688-y*k*50/(R.Y(712)-R.Y(662))), 342+x*1.6, (15.5+(-y)*.06)*k+z); L.append(remendo(P, 'remendo_c', f, np.array([(-17, 22), (15, 25), (18, -20), (-15, -24)]), M.w_perna)); return L
def luvas(M, P): return luvinha(M, P, 'pano')[0]
def botas(M, P):
    b, o = tenis(M, P, 868, 'bota', 'sola', 21, 3.5, 5., 5); L = []; par(L, o); par(L, canela(M, 800, 900)); par(L, cadarco(b, o, 'ouro', (34, 48, 62, 76), 11, 2.9, b.W, 1.05)); return L
ESCONDE = SO_A_MAO
TEX = dict(peitoral=1024, calca=1024, capacete=1024, botas=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
