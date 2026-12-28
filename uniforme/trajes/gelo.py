"""Traje de gelo, pela prancha refs/gelo.jpg: casaco comprido com pala de neve, gola de pelo, lenco, alamares menta, mochila com rolo, luvas de dedo unico, calca fofa e botas de neve.
Duas formas do mesmo traje: capuz abaixado (gelo) e capuz erguido com oculos (gelo_capuz)."""
from comum import *
COR = dict(mata=('265840', '1A3D30', '357556'), creme=('FBF0DC', 'DCC9AC', 'FFFFFF'), lenco=('6FAEDA', '4A84B8', 'A6D3EE'), menta=('93E3BC', '63B793', 'CFF8E2'), oliva=('5B6B45', '414E33', '788A5C'), oliva2=('4A5A3A', '35422C', '6A7A50'), marinho=('2E3A63', '1F2849', '46548A'), preto=('35353D', '222229', '56565F'), cinza=('817C79', '5C5856', 'A8A3A0'), metal=('B4B4BC', '83838E', 'EFEFF4'), luva=('24504A', '183A38', '3A706A'), bege=('C9BCA8', '9C8F7D', 'E8DECC'), marrom=('6A5F50', '4B4339', '8A7D6A'), noite=('1C2A26', '131D1B', '2C3E38'), azul=('3E86D8', '2A5FAE', 'A8DCFF'), ciano=('35D2D8', '1E9FB4', 'DDFBFF'))
SOLA = ('6B6B70', '4A4A50', '8C8C92')
class Pinta(Tinta2):
    LISO = {k: (k, -.25, .96) for k in ('creme', 'lenco', 'menta', 'oliva', 'oliva2', 'marinho', 'preto', 'cinza', 'metal', 'luva', 'bege', 'marrom', 'azul')}
    def __init__(s, M): super().__init__(M, COR); s.m = Med(M); s.C['sola'] = SOLA; cores(s, dict(sola=('sola', -.2, .95), pelo_=('creme', .08), forrado=('mata', 2.)))
    def pala(s, T, x, y):
        """pala de neve: branco nos ombros com a beira escorrida"""
        b = np.interp(x, [0, 8, 16, 24, 33, 42, 52, 62, 72, 84, 96, 110], [290, 300, 326, 322, 334, 341, 330, 342, 330, 338, 326, 320]); d = (y-b)*.8; s.faixa(T, 'creme', d)
    def p_teal(s, T):                                    # casaco: verde, pala, as duas fitas creme da frente e a costura
        s.mat(T, 'mata', -.24); y = s.inv(s.M.D['sola']-T.P[:, 2]); x = abs(T.P[:, 0])/s.m.k; s.pala(T, x, y+(T.P[:, 1] > s.m.zo)*0); fr = T.P[:, 1] < s.m.zo
        z = np.where(fr, abs(x-13)-2.1, 9); T.tinta(TINTA, z-1.2); T.tinta(COR['creme'][0], z); T.tinta(TINTA, np.where(fr, x-.8, abs(x)-.9+(y < 470)*9)); h = np.maximum(abs(y-(s.bar-12))-.7, -9); T.tinta('174031', h)
    def p_manga(s, T):
        s.mat(T, 'mata', -.24); t, a, v, w = s.no_braco(T); q = (w-np.interp(a, [0, 40, 80, 130, 180, 230, 280, 320, 360], [26, 17, 28, 14, 10, 14, 27, 18, 26])*s.m.r); s.faixa(T, 'creme', q); s.divisa(T, .25)
    def p_calca(s, T): s.mat(T, 'marinho', -.25)
    def p_perna(s, T): s.mat(T, 'marinho', -.25); y, a = s.na_perna(T); T.tinta(COR['marinho'][1], abs(a-262)*.6-.9); [T.tinta(COR['marinho'][1], np.maximum(abs((y-y0)-(d_:=((a-c+180) % 360-180))*i)*1.-1.6*np.clip(1-abs(d_)/w, 0, 1)**.7, abs(d_)-w)) for y0, c, w, i in ((728, 40, 46, .16), (736, 200, 60, -.14), (757, 20, 40, -.14), (790, 330, 44, .12), (800, 160, 50, -.1), (640, 60, 40, -.2), (655, 170, 44, .15))]
    def p_mao(s, T): s.mat(T, 'luva', -.22, .97)
    def p_bota(s, T):                                    # cano verde com a costura no meio
        s.mat(T, 'oliva', -.25); y, a = s.na_perna(T); r = .45; T.tinta(COR['oliva'][1], np.minimum(abs((a-30+180) % 360-180), abs((a-325+180) % 360-180))*r-.8)
    def p_pe(s, T):                                      # preto com a faixa bege em curva
        s.mat(T, 'preto', -.22, .95); b = s.b; d = np.c_[-abs(T.P[:, 0]), T.P[:, 1]]-b.jz[:2]; c, n = np.cos(-b.gi), np.sin(-b.gi); yp = d[:, 0]*n+d[:, 1]*c+b.jz[1]; k = (yp-s.M.yy(b.f))/(b.t-b.f); al = (b.so-(s.M.D['sola']-T.P[:, 2]))/s.m.r; e = np.interp(k, [0, .12, .3, .5, .75, 1], [30, 31, 34, 40, 50, 55]); s.faixa(T, 'bege', np.maximum(abs(al-e)-5.5, (k-.62)*60))
    def p_joelho(s, T): s.mat(T, 'preto', -.2)
    def p_rolo(s, T): s.mat(T, 'lenco', -.25, .95)
    def p_espiral(s, T): s.mat(T, 'lenco', -2.); d = T.P[:, 1:]-s.cr; r = np.hypot(d[:, 0], d[:, 1])/s.rr; T.tinta(COR['lenco'][1], np.minimum(np.minimum(abs(r-.78), abs(r-.5)), abs(r-.22))*s.rr-1.1)
    def p_vidro_o(s, T): s.mat(T, 'azul', -.4); q = T.P[:, 0]+T.P[:, 2]*.75; k = np.mod(q-s.m.M_z, 46.)-23 if hasattr(s.m, 'M_z') else np.mod(q, 46.)-23; T.tinta(COR['azul'][2], np.minimum(abs(k)-4., abs(k-10)-1.6)); T.tinta(COR['azul'][1], (T.n@LZ+.25)*13)
    def p_luvaf(s, T): s.mat(T, 'menta', -.25)
def tufos(nome, C, fora, r, W, bump=.16, n=8, tipo='pelo_', dens=1.3, chapa=1.):
    """rolo de pelo: tubo fechado com bolotas em volta"""
    C = np.asarray(C, float); m = len(C); b = 1+bump*np.where(np.arange(m) % 2, -1, 1); return aro(nome, tipo, C, r*b*chapa, r*b, fora, W, n, dens)
def casaco(M, P, m):
    """tronco com saia larga, que balanca pelos ossos do casaco, e mangas fofas"""
    D = copy.deepcopy(M.D); g = M.g**.5; e = 4*g; y1 = M.yb1; YS = [m.Y(y) for y in (464, 486, 512, 540, 568, 592)]; s0 = D['saia']; w = curva([q[0] for q in s0], [q[1] for q in s0]); f = curva([q[0] for q in s0], [q[2] for q in s0]); t = curva([q[0] for q in s0], [q[3] for q in s0]); D['saia'] = [(y, float(w(y))+x, float(f(y))-x*.8, float(t(y))+x*.8) for y, x in zip(YS, np.array([2., 7, 10, 11.5, 13, 14.5])*g)]; D['tronco'] = [(q[0], q[1]+e*k, q[2]-e*k, q[3]+e*k, *q[4:]) for q in D['tronco'] for k in [float(np.interp(q[0], [M.yt+6, M.yt+34, M.yb-22, M.yb], [0, 1, 1, .4]))]]; D['fenda'] = (9999, 0, 0); D['barra'] = (YS[-1], YS[-1]); D['fita'] = (None, None); q = np.linspace(0, 1, len(D['manga'])); D['manga'] = [(o+x, a, i-x*.8, b, d+x) for (o, a, i, b, d), x in zip(D['manga'], np.interp(q, [0, .2, .8, 1], [0, 4*g, 5*g, 4*g]))]; P.bar = 592
    c = object.__new__(corpo.Corpo); c.D = D; c.pecas = []; c.zy, c.yy = M.zy, M.yy; c.J, c.p = M.J, M.p; c.casaco(); o = []
    for p in c.pecas:
        if p.nome.startswith('punho'): continue
        p.tipo = 'forrado' if p.nome == 'forro' else 'manga' if p.nome.startswith('manga') else 'teal'; p.dens = .7 if p.nome == 'forro' else 1.4; p.nome = {'casaco': 'tronco'}.get(p.nome, p.nome); o.append(p)
    m.corpo([p for p in o if p.nome != 'forro']); return o, D
def calca(M, P, m):
    """calca fofa: engorda acima e abaixo do joelho e franze na bota"""
    r = m.r; Y = m.Y; L = [infla(M.org['bacia'], 0, 'calca', grupo='calca')]; an = np.arange(24)*15.; y0 = M.D['perna'][0][0]; ys = [(552, 2), (590, 5), (620, 8), (646, 9), (672, 7), (700, 4.5), (720, 5.5), (743, 11), (768, 14.5), (790, 13.5), (808, 8.5), (822, 2)]
    sup = lambda y, a, e: M.perna(max(Y(y), y0-20), a, e*r+(1.6*np.sin(G(a*3+y*2.1)) if e > 3 else 0)); A = np.array([[sup(y, a, e) for a in an] for y, e in ys]); V, F, U = anel(A); par(L, cola(Peca('perna', 'perna', 'uniforme', V, F, U, 1.3), M.w_perna)); L[1].V = L[1].V
    q = [(-24, 668), (0, 660), (24, 668), (27, 690), (22, 722), (0, 745), (-22, 722), (-27, 690)]; f = lambda y, a, e: M.perna(y, a, e+float(np.interp(y, [Y(v) for v, _ in ys], [z*r for _, z in ys]))); par(L, chapa('joelheira', 'joelho', f, [(x*1.75/M.g+354, Y(y)) for x, y in q], 4.*r, M.w_perna, fundo=-2., dens=1.8, furo=(.94, .55, .05), fr=FR)); return L
def mitene(M, P, m):
    """luva de um dedo so: concha unica para os quatro dedos e o polegar separado"""
    l = Luva(M); L = punho(M, 'luva', None); r = m.r; ds = {b[5:-6]: (b, J, d, z) for b, J, d, z in l.dedos()}; J = lambda f: M.p(f'Right{f}Proximal'); base = np.mean([J(f) for f in ('Index', 'Middle', 'Ring', 'Little')], 0); pontas = [ds[f][1]+ds[f][2]*ds[f][3] for f in ('Index', 'Middle', 'Ring', 'Little')]; pt = np.mean(pontas, 0); W0 = M.p('RightHand'); la = J('Index')-J('Little'); d1 = norma(base-W0); d2 = norma(pt-base); la = norma(la-d1*(la@d1)); nr = norma(np.cross(la, d1)); larg = np.linalg.norm(J('Index')-J('Little'))/2+9.5*r; a = np.arange(18)*20.; fi = pt+d2*5*r
    C = linha([W0-d1*6, W0+d1*12, base, base*.45+pt*.55, fi], 10); q = np.linspace(0, 1, 10); wx = larg*np.interp(q, [0, .2, .45, .7, .88, .97, 1], [.78, .98, 1.10, 1.10, .95, .66, .2]); wn = 12.5*r*np.interp(q, [0, .2, .5, .8, .95, 1], [.95, 1.15, 1.22, 1.08, .74, .25]); A = np.array([[c+la*np.sin(G(x))*u+nr*np.cos(G(x))*v for x in a] for c, u, v in zip(C, wx, wn)]); V, F, U = anel(A, tampa1=True)
    def W(V):
        o = []; ks = [(f'Right{f}Proximal', f'Right{f}Intermediate') for f in ('Index', 'Middle', 'Ring', 'Little')]; xs = np.array([(J(f)-base)@la for f in ('Index', 'Middle', 'Ring', 'Little')]); mid = np.mean([M.p(b) for _, b in ks], 0)
        for v in V:
            h = float(suave(-7, 9, (v-base)@d1)); i2 = float(suave(-7, 9, (v-mid)@d2)); w = np.exp(-((xs-(v-base)@la)/12)**2)+1e-3; w /= w.sum(); w = np.where(w == np.sort(w)[-1], 1., 0)*.0+w; k = np.argsort(-w)[:2]; z = w[k]/w[k].sum(); o.append(mistura((1-h, {'RightHand': 1.}), *[(h*z[j]*(1-i2), {ks[k[j]][0]: 1.}) for j in range(2)], *[(h*z[j]*i2, {ks[k[j]][1]: 1.}) for j in range(2)]))
        return o
    par(L, cola(Peca('mitene', 'mao', 'uniforme', V, F, U, 1.7), W)); b, Jt, dt, z = ds['Thumb']; J0 = M.p('RightThumbProximal'); fim = Jt+dt*(z+3*r); C = linha([J0*.6+(W0+d1*10)*.4, J0, J0*.35+fim*.65, fim], 7); k = np.interp(np.linspace(0, 1, 7), [0, .3, .7, .9, 1], [.8, 1.06, 1.02, .8, .22]); par(L, cano('polegar', 'mao', C, 10.5*r*k, 10*r*k, nr, 10, lambda V: [mistura((1-h, {'RightHand': 1.}), (h, {'RightThumbProximal': 1.})) for v in V for h in [float(suave(-6, 12, (v-J0)@norma(fim-J0)))]], 1.7))
    # friso claro no dorso, perto do punho; o lado de fora da mao e o do corpo oposto
    fo = nr if nr[0] < 0 else -nr; c = W0+d1*17; an = np.linspace(-62, 62, 9); s_ = lambda x, e: c+la*np.sin(G(x))*(larg*1.0+e)+fo*np.cos(G(x))*(13.2*r+e)+d1*7*np.cos(G(x)*1.4); par(L, cano('friso', 'luvaf', [s_(x, .4) for x in an], 2.8*r*np.interp(an, [-62, -40, 40, 62], [.3, 1, 1, .3]), 1.8*r, d1, 6, {'RightHand': 1.}, 1.8)); return L, l
def botas(M, P, m):
    b = Bota(M); P.b = b; r = m.r; Y = m.Y; L = []; a = b.pe('pe', 'preto')[0]; a.dens = 1.8; par(L, a); par(L, b.cano('bota', [(Y(819), 7*r), (Y(822), 8.4*r), (Y(836), 6.5*r), (Y(858), 5.6*r), (Y(882), 7*r), (Y(890), 5*r), (Y(901), 3.2)], dens=1.5))
    f = lambda y, a, e: M.perna(y, a, e); y = Y(825); A = [(y-9*r, 0), (y-8.6*r, 9*r), (y-6*r, 10.6*r), (y+6*r, 10.4*r), (y+8.6*r, 8.8*r), (y+9*r, 0)]; par(L, tecido('cano_b', 'oliva', f, A, b.W, 20, 1.6)); par(L, b.aro('cano_f', 'creme', y-9.4*r, 2.6*r, 1.6*r, 8.6*r)); c = f(y, 352, 11.*r); par(L, caixa('fecho_b', 'metal', c, (7*r, 2.5*r, 7*r), b.W(np.array([c]))[0], 10, 5.)); par(L, caixa('fecho_b2', 'preto', c+[0, -2.4*r, 0], (1.1*r, .8*r, 4*r), b.W(np.array([c]))[0], 8, 5.))
    yt = Y(893); A = [(yt-9*r, 1), (yt-8.4*r, 7*r), (yt-6*r, 8.4*r), (yt+6*r, 8.4*r), (yt+8.4*r, 7*r), (yt+9*r, 1)]; par(L, tecido('tira_b', 'marrom', f, A, b.W, 20, 1.6)); c = f(yt, 340, 9.4*r); n = norma(c-f(yt, 340, 0)); W = b.W(np.array([c]))[0]; par(L, fivela('fivela_b', c, UP, n, 9.5*r, 8*r, W, 2.4)); par(L, caixa('fivela_p', 'metal', c, (1.4*r, 1.4*r, 6*r), W, 8, 5.))
    # laco do cordao, por fora
    c = f(Y(826), 268, 10*r); C = np.array([c+[-np.sin(G(x))*5.5*r-4*r, np.sin(G(x))*2, -20*r+np.cos(G(x))*19*r] for x in np.arange(12)*30.]); par(L, aro('laco', 'oliva2', C, 2.2, 2.2, [0, -1, 0], b.W(np.array([c]))[0], 5))
    # solado grosso com dentes
    x = G(np.arange(28)*360/28); mi, me = (b.f+b.t)/2, (b.t-b.f)/2; so = b.so; vo = lambda y, e, k=1.: [b.pt((b.w+e)*k*np.sign(np.sin(z))*abs(np.sin(z))**.8, mi-(me+e)*k*np.sign(np.cos(z))*abs(np.cos(z))**.8, y) for z in x]; A = np.array([vo(so-30*r, -1), vo(so-29*r, 4), vo(so-26*r, 6.6*r), vo(so-10*r, 7.4*r), vo(so-8*r, 6*r), vo(so-8*r, 0, .6)]); V, F, U = anel(A, tampa1=True); par(L, cola(Peca('solado', 'sola', 'uniforme', V, F, U, 1.5), b.W))
    for i, z in enumerate(np.arange(12)*30+15.): p = b.pt((b.w+2.5*r)*np.sign(np.sin(G(z)))*abs(np.sin(G(z)))**.8, mi-(me+2.5*r)*np.cos(G(z)), so-5*r); par(L, caixa(f'dente{i}', 'sola', p, (6.4*r, 6.4*r, 5*r), b.W(np.array([p]))[0], 6, 5., dens=1.))
    return L
def mochila(M, P, m):
    k = dict(masculino=1., feminino=.95, robusto=1.2)[M.n]; W = {'Chest': 1.}; Y = m.Y; L = []; zc = M.zy(Y(400)); z = lambda y: zc-(y-400)*k; yb = max(m.tronco(0, Y(y), True)[0][1] for y in (340, 390, 430))-2; pf = ((-1, .82), (-.9, .96), (-.75, 1.), (.7, 1.), (.88, .94), (1, .78)); D_ = 27*k; c = np.array([0, yb+D_, z(410)]); L.append(caixa('mala', 'oliva2', c, (50*k, D_, 53*k), W, 22, 5., pf, dens=1.7)); fu = c[1]+D_
    L.append(caixa('mala_aba', 'oliva', np.array([0, c[1]+4*k, z(380)]), (53*k, D_+3*k, 25*k), W, 22, 5., ((-1, .97), (-.88, 1.), (.5, 1.), (.85, .93), (1, .8)), dens=1.7)); L.append(caixa('mala_bolso', 'oliva', np.array([0, fu+3*k, z(432)]), (40*k, 8*k, 23*k), W, 18, 6., dens=1.7)); par(L, caixa('mala_lado', 'oliva', np.array([-56*k, c[1]+2*k, z(424)]), (12*k, 17*k, 27*k), W, 16, 4., dens=1.7)); par(L, caixa('mala_ladoa', 'oliva2', np.array([-57*k, c[1]+2*k, z(404)]), (13.5*k, 18.5*k, 9*k), W, 16, 4., dens=1.7)); par(L, torno('mala_b', 'metal', np.array([-70*k, c[1]+2*k, z(408)]), [-1, 0, 0], UP, [(-1, 3.4*k), (1.6*k, 3*k), (2.4*k, .6)], W, 8))
    # tiras de couro com fivelas e pontas menta
    for x in (-29,):
        q = [[x*k, c[1]+4*k+D_+3.6*k, z(y)] for y in (360, 384, 402)]+[[x*k, fu+12.4*k, z(y)] for y in (414, 436, 446)]; PN = [(np.array(p), np.array([0, 1., 0])) for p in q]; s_, C, T, N = fita('mala_t', 'preto', PN, 6*k, 2.4, W, 12, e=.4); par(L, s_); p = np.array([x*k, fu+15*k, z(403)]); par(L, fivela('mala_f', p, UP, np.array([0, 1., 0]), 9*k, 11*k, W, 2.8*k)); par(L, caixa('mala_f2', 'metal', p, (4*k, 1.6*k, 9*k), W, 8, 5.)); par(L, caixa('mala_m', 'menta', np.array([x*k, fu+15*k, z(424)]), (6.4*k, 3*k, 5.4*k), W, 10, 4.))
    # rolo de dormir
    rr = 24*k; cr = np.array([0, yb+rr+4*k, z(329)]); P.cr = cr[1:]; P.rr = rr; a = G(np.arange(18)*20.); A = np.array([[cr+[x*k, np.sin(t)*rr*e, np.cos(t)*rr*e] for t in a] for x, e in ((-71, .93), (-69, 1.), (-24, 1.02), (24, 1.02), (69, 1.), (71, .93))]); V, F, U = anel(A); L.append(cola(Peca('rolo', 'rolo', 'uniforme', V, F, U, 1.4), W)); par(L, torno('rolo_t', 'espiral', cr+[-70.5*k, 0, 0], [-1, 0, 0], UP, [(0, rr*.94), (.8, rr*.5), (.9, 1.)], W, 18, dens=2.))
    for x in (-29,): C = [cr+[x*k, np.sin(t)*(rr+2.2*k), np.cos(t)*(rr+2.2*k)] for t in a]; par(L, aro('rolo_c', 'preto', C, 6*k, 1.8*k, [1, 0, 0], W, 8))
    return L
def gola_baixa(M, P, m):
    """capuz caido nas costas com a beira de pelo em volta do pescoco, e o lenco azul"""
    R = M.D['rosto']; g = M.g**.8; yg = M.yt-R[-1][0]; W = {'Chest': .9, 'Neck': .1}; L = [pele_pescoco(M, 'lenco', [(-2, -3, 1), (-2, -7, 5*g), (-1, yg-22, 12*g), (-1, yg-15, 17*g), (-1, yg-8, 14*g), (-1, yg-1, 22*g), (-1, yg+8, 23*g), (-1, yg+20*g, 30*g), (-1, yg+36*g, 34*g)], nome='lenco', n=24)]
    c = np.array([0, M.yy((R[-1][1]+R[-1][6])/2)+3, 0]); an = np.arange(30)*360/30; wx = (R[-1][3]+51*g); C = []
    fq = max(50*g, c[1]-m.volta2(m.Y(296), 0)[1]+4)
    for a in an:
        q = np.cos(G(a)); fr = max(q, 0); tr = max(-q, 0); C.append([np.sin(G(a))*wx*(1-.30*fr**1.6), c[1]-q*(fq if q > 0 else 58*g), M.zy(M.yt-3+24*g*fr**1.5-10*g*tr+6*abs(np.sin(G(a)))**2)])
    C = np.array(C); ab = (an > 14) & (an < 346); C = C[ab]; f = norma((C-[0, c[1], 0])*[1, 1, 0]); n = len(C); b = 1+.17*np.where(np.arange(n) % 2, -1, 1); p = np.r_[.5, .9, np.ones(n-4), .9, .5]; L.append(cano('pelo', 'pelo_', C, 23*g*b*p, 21*g*b*p, UP, 9, W, 1.3))
    s_ = [[np.array([np.sin(G(a))*wx*k, c[1]-np.cos(G(a))*50*g*k2, M.zy(M.yt+y*g)]) for a in np.linspace(98, 262, 13)] for k, k2, y in ((.86, 1.1, -8), (1.0, 1.36, 4), (.99, 1.38, 22), (.86, 1.16, 38), (.72, .74, 46))]; V, F, U = anel(np.array(s_), fecha=False, fora=lambda K: K-[0, c[1], M.zy(M.yt+10)]); L.append(cola(Peca('capuz', 'capuz', 'uniforme', V, F, U, 1.2), {'Chest': 1.})); return L
def _raiz(s, T): c = s.M.D['cor']; h = lambda q: q if isinstance(q, str) else '%02X%02X%02X' % tuple(int(x) for x in q); T.tinta(h(c['cab']).lstrip('#'), T.t*0-9); T.tinta(h(c['cab_s']).lstrip('#'), (T.t-.55)*30)
Pinta.p_raiz = _raiz
Pinta.p_capuz = lambda s, T: s.mat(T, 'mata', -.24)
def tronco_extra(M, P, m, l):
    r = m.r; X, Y = m.X, m.Y; wt = M.w_tronco; L = []; ch = {'Chest': 1.}
    # alamares menta
    for i, y in enumerate((339, 385)):
        c, n = m.tronco(0, Y(y)); W = m.pesos([c])[0]; c = c+[0, -3.6, 0]; q = np.linspace(-1, 1, 11); C = [c+[x*23*r, 1.6*x*x, 0] for x in q]; k = np.interp(abs(q), [0, .5, .72, .82, 1], [1, .95, .9, 1.25, 1.0]); L.append(cano(f'alamar{i}', 'menta', C, 6.4*r*k, 4.6*r*k, UP, 9, W, 2.)); par(L, bola(f'alamar_b{i}', 'menta', c+[-23*r, .8, 0], 7.6*r, W, 10))
    # bolsos com aba e botao: seguem o balanco da saia
    par(L, chapa('bolso', 'bolso', lambda y, a, e: m.volta2(y, a, e), [(a, Y(y)) for a, y in ((-26, 505), (-60, 500), (-63, 570), (-31, 577))], 4.4*r, m.pesos, fundo=-1., dens=2.2, furo=(.96, .5, .012))); par(L, chapa('bolso_a', 'bolso', lambda y, a, e: m.volta2(y, a, e), [(a, Y(y)) for a, y in ((-25, 494), (-62, 489), (-63, 512), (-46, 526), (-27, 517))], 8.4*r, m.pesos, fundo=-1., dens=2.2, furo=(.96, .5, .012))); p = m.volta2(Y(515), -45, 9.4*r); par(L, torno('bolso_b', 'metal', p, norma((p-[0, m.zo, p[2]])), UP, [(-1, 4.2*r), (1.6*r, 3.8*r), (2.8*r, .6)], m.pesos([p])[0], 10))
    # correias da mochila
    PN = limpos([m.volta(y, a) for y, a in ((432, -142), (430, -122), (424, -104), (412, -88), (394, -74))]+[m.tronco(X(x), Y(y)) for x, y in ((-60, 372), (-56, 344), (-53, 318))]+[m.ombro(-50, 300, q) for q in (24, 45, 66, 88, 112, 135)]); q, C, T, N = fita('correia', 'oliva', PN, 9*r, 3., w_correia(M, m), 32, e=1.4); par(L, q); i = int(np.argmin(abs(C[:, 2]-M.zy(Y(338)))+(C[:, 1] > m.zo)*99)); par(L, fivela('correia_f', C[i], T[i], N[i], 12*r, 10*r, w_correia(M, m)(C[i:i+1])[0], 2.6))
    # cinto por cima do casaco, com fivela, e a bolsa
    y0, y1 = M.yb+1, M.yb1-1; an = np.arange(28)*360/28; f = lambda y, z: np.array([m.volta2(y, a, z) for a in an]); A = np.array([f(y0, -1), f(y0+.5, 3.4), f(y0+3, 4.8), f(y1-3, 4.8), f(y1-.5, 3.4), f(y1, -2)]); V, F, U = anel(A); L.append(cola(Peca('cinto', 'preto', 'uniforme', V, F, U, 1.4), wt)); c = m.volta2((y0+y1)/2, 5, 6.4); L.append(fivela('fecho', c, UP, FR, 15*r, 14*r, wt(np.array([c]))[0], 2.8)); L.append(caixa('pino', 'metal', c, (8*r, 1.6, 1.8), wt(np.array([c]))[0], 8, 5.)); B = bolsa(M)
    for b in B: b.V = b.V+[-1, -6*r, 0]
    L += B
    # punhos de pelo
    C = l.m(1., -4*r, 6*r); C = np.array([C[int(i)]*(1-i % 1)+C[(int(i)+1) % 16]*(i % 1) for i in np.arange(14)*16/14]); q = tufos('punho_p', C, l.dw, 16*r, l.WL, .16, 9); par(L, q); return L
def _bolso(s, T): s.mat(T, 'mata', -.24); T.tinta('122B22', T.t*T.ext[1]-(6.4 if T.ext[1] < 45 else 7.)*s.m.r-1.6)
Pinta.p_bolso = _bolso
class MedG(Med):
    """depois do casaco pronto, a superficie de referencia passa a ser a dele"""
    def usa(s, D): s.f = [curva([q[0] for q in D['tronco']]+[q[0] for q in D['saia']][1:], [q[k] for q in D['tronco']]+[q[k] for q in D['saia']][1:]) for k in (1, 2, 3)]; s.c = object.__new__(corpo.Corpo); s.c.D = D; s.c.zy, s.c.yy = s.M.zy, s.M.yy
    def volta2(s, y, a, e=0.): w, f, b = [float(g(y)) for g in s.f]; return np.array(corpo.Corpo.secao(s.M.c, w+e, f-e, b+e, s.M.D['ym'], a, y, s.M.nq))
    def volta(s, y, a): y = s.Y(y); p, q, r = s.volta2(y, a), s.volta2(y, a+4), s.volta2(y, a-4); d = q-r; n = norma([d[1], -d[0], 0]); return p, n*(1 if n[0]*p[0]+n[1]*(p[1]-s.zo) > 0 else -1)
# ---------------------------------------------------------------- capuz erguido
class Capuz:
    """capuz em volta da cabeca: abertura de pelo na frente (psi 0 = alto) e bico atras"""
    def __init__(s, M): s.m = m = Med(M); s.c = m.h(0, 186, 622); s.g = M.g
    def beira(s, psi): q = np.cos(G(psi)); x = np.sin(G(psi))*81; return np.array([x*(1-.22*max(-q, 0)**1.5), s.m.P(559+14*abs(np.sin(G(psi)))**2+10*max(-q, 0)), s.c[2]+(q*106 if q > 0 else q*87)])
    def casca(s, v, psi, e=0.):
        b = s.beira(psi); q = np.cos(G(psi)); a = v*np.pi/2; fundo = s.m.P(738); k = np.cos(a)**.75; cz = s.c[2]+8+26*v*0; x = b[0]*(k*(1+.16*np.sin(2*a))); z = cz+(b[2]-cz)*(k*(1+.10*np.sin(2*a)))+22*v**2*max(q, -.2); y = b[1]+(fundo-b[1])*np.sin(a); p = np.array([x, y, z]); return p+norma(p-s.c)*e
def capuz_alto(M, P, m):
    k = Capuz(M); W = {'Head': 1.}; L = []; ps = np.arange(32)*360/32; g = M.g**.5; vs = (0, .12, .28, .46, .64, .8, .92, .99); hem = np.array([k.beira(a) for a in ps]); wc = lambda V: [mistura((h, {'Head': 1.}), (1-h, {'Neck': .5, 'Chest': .5})) for v in V for h in [float(suave(M.zy(m.H(268)), M.zy(m.H(226)), v[2]))]]
    V, F, U = anel(np.array([[k.casca(v, a) for a in ps] for v in vs]), tampa1=True, fora=lambda K: K-k.c); L.append(cola(Peca('capuz', 'capuz', 'uniforme', V, F, U, 1.2), wc)); V, F, U = anel(np.array([[k.casca(v, a, -4.) for a in ps] for v in vs]), tampa1=True, fora=lambda K: k.c-K); L.append(cola(Peca('capuz_f', 'forrado', 'uniforme', V, F, U, .5), wc)); C = np.array([k.beira(a) for a in np.arange(40)*360/40]); L.append(tufos('pelo_c', C, norma((C-k.c)*[1, .3, 1]), 19, wc, .13, 8))
    # base do capuz ate os ombros
    R = M.D['rosto']; yg = M.yt-R[-1][0]; gg = M.g**.8; q = R[-1]; A = np.array([[np.array([np.sin(G(a))*(q[3]+e), M.yy((q[1]+q[6])/2)-np.cos(G(a))*((q[6]-q[1])/2+e), M.zy(q[0]+yg+dy)]) for a in np.linspace(58, 302, 19)] for dy, e in ((-34, 34*gg), (-14, 37*gg), (6, 40*gg), (24*gg, 44*gg))]); V, F, U = anel(A, fecha=False, fora=lambda K: (K-[0, M.yy((q[1]+q[6])/2), 0])*[1, 1, 0]); L.append(cola(Peca('capuz_b', 'capuz', 'uniforme', V, F, U, 1.2), w_pescoco(M))); L.append(pele_pescoco(M, 'lenco', [(-2, -3, 1), (-2, -7, 5*gg), (-1, yg-22, 9*gg), (-1, yg-16, 12.5*gg), (-1, yg-9, 9.5*gg), (-1, yg-1, 22*gg), (-1, yg+8, 23*gg), (-1, yg+20*gg, 30*gg), (-1, yg+36*gg, 34*gg)], nome='lenco', n=24))
    s_ = lambda u, v, e: M.cabeca((u-.5)*150, .35+(M.linha(m.H(149))-.35)*v, 5.); V, F, U = anel(np.array([[s_(u, v, 0) for u in np.linspace(0, 1, 11)] for v in np.linspace(0, 1, 6)]), fecha=False, fora=lambda K: K-centro(M)); L.append(cola(Peca('raiz', 'raiz', 'uniforme', V, F, U, 1.), W)); return L+oculos(M, P, m)       # raiz: o alto da cabeca, por baixo da franja recolhida
def oculos(M, P, m):
    W = {'Head': 1.}; L = []; y0 = m.H(196); m.M_z = 0; sup = lambda y, a, e: M.cabeca(a, M.linha(y), e); n = 28; t = G(np.arange(n)*360/n); w, h = 52, 17; f = lambda k, e, kx=1.: [sup(y0-np.cos(x)*h*k-(4 if abs(np.sin(x)) > .5 else 0)*0+(-np.cos(x) < 0)*0+ (np.cos(x) < -.2)*(-7*k*np.exp(-(np.sin(x)/.25)**2)), np.sign(np.sin(x))*abs(np.sin(x))**.75*w*k*kx, e) for x in t]
    fo = FR; A = np.array([f(1.12, 1), f(1.18, 7), f(1.16, 13), f(1.0, 15), f(.94, 11)]); V, F, U = anel(A, fora=None); F, U = orienta(V, F, U, lambda K: K-m.h(0, 196, 610)); L.append(cola(Peca('oculos', 'cinza', 'uniforme', V, F, U, 1.8), W)); A = np.array([f(.96, 11), f(.7, 13.5), f(.35, 14.6), f(.04, 15)]); V, F, U = anel(A, tampa1=True, fora=fo); L.append(cola(Peca('lente_o', 'vidro_o', 'uniforme', V, F, U, 2.2), W))
    PN = [(sup(y0-2, a, 9.), norma((sup(y0-2, a, 9.)-m.h(0, 198, 622))*[1, 1, 0])) for a in np.linspace(58, 128, 8)]; q, C, T, N = fita('oculos_t', 'preto', PN, 7., 2.6, W, 12); par(L, q); return L
def traje(M, P, capuz=False):
    m = P.m = MedG(M); L, D = casaco(M, P, m); m.usa(D); L += calca(M, P, m); q, l = mitene(M, P, m); return L+q+tronco_extra(M, P, m, l)+botas(M, P, m)+mochila(M, P, m)+(capuz_alto(M, P, m) if capuz else gola_baixa(M, P, m))
