"""Traje de lava, pela prancha refs/lava.jpg: roupa escura com frisos laranja, capinha termica, capacete com lampiao e visor ambar, reator nas costas, joelheiras e caneleiras claras.
Duas formas: com o capacete (lava) e sem ele (lava_sem_capacete)."""
from comum import *
COR = dict(carvao=('3D3D45', '29292F', '5C5C67'), laranja=('FF7F1E', 'D65A10', 'FFB268'), areia=('D3C6B5', 'A69883', 'F1E8DA'), verde=('3D6B40', '28492D', '558857'), amar=('FFD028', 'DDA014', 'FFF08A'), cinza=('7C736E', '58514E', 'A29994'), metal=('9A938E', '6C6662', 'D0CAC4'), noite=('1E1E23', '141418', '3D3D45'), ciano=('35D2D8', '1E9FB4', 'DDFBFF'), preto=('32323A', '212127', '55555F'), chama=('FFF6C8', 'FFD66A', 'FFFFFF'))
class Pinta(Tinta2):
    LISO = {k: (k, -.24, .96) for k in ('carvao', 'laranja', 'areia', 'cinza', 'metal', 'preto')}
    def __init__(s, M): super().__init__(M, COR); s.m = Med(M); cores(s, dict(forro_l=('laranja', -.4), escuro_=('noite', 2.)))
    def friso(s, T, d, w=2.3): q = d-w; T.tinta(TINTA, q-1.2); T.tinta(COR['laranja'][0], q); T.tinta(COR['laranja'][1], np.maximum(q, (T.n@LZ+.24)*13))
    def p_teal(s, T):                                    # tronco escuro, peito verde em ponta e frisos
        s.mat(T, 'carvao', -.26); y = s.inv(s.M.D['sola']-T.P[:, 2]); x = abs(T.P[:, 0])/s.m.k; fr = T.P[:, 1] < s.m.zo
        b = np.interp(x, [0, 5, 12, 20, 28, 36, 44], [388, 402, 374, 380, 352, 346, 318]); d = np.where(fr, np.maximum(np.maximum(y-b, x-40), 297-y)*.8, 9); s.faixa(T, 'verde', d); s.friso(T, np.where(fr, x-.2, 99), 1.7); q = np.interp(y, [300, 352, 380, 440], [40, 38, 45, 46]); s.friso(T, np.where(fr & (T.n[:, 1] < .2) & (y > 340), abs(x-q), 99), 1.7)
    def p_manga(s, T):
        s.mat(T, 'carvao', -.26); t, a, v, w = s.no_braco(T); q = np.interp(t, [0, .25, .42, .5, .75, .85, 1], [0, 2, -5, 5, 3, -4, -3]); s.friso(T, np.where((a < 90) | (a > 270), abs(v-q*s.m.r), 99))
    def p_calca(s, T): s.lados(T); y = s.inv(s.M.D['sola']-T.P[:, 2]); T.tinta(COR['noite'][0], np.where(y < 535, abs(T.P[:, 0])-.9, 9))
    def p_perna(s, T): s.lados(T)
    def lados(s, T):                                     # friso da frente e o de tras, com um joelho quebrado
        s.mat(T, 'carvao', -.26); y, a = s.na_perna(T); r = 34*s.M.g**.7/57.3; k = np.interp(y, [540, 625, 655, 672, 740, 762, 800], [324, 326, 336, 344, 344, 336, 330]); s.friso(T, abs((a-k+180) % 360-180)*r); k = np.interp(y, [470, 560, 640, 668, 730, 760, 800], [214, 212, 208, 196, 212, 206, 204]); s.friso(T, abs((a-k+180) % 360-180)*r)
    def p_aba_l(s, T):                                   # aba do casaco, com friso na beira de baixo e da frente
        s.mat(T, 'carvao', -.26); d = np.minimum(T.s*T.ext[0]-T.dobra[0], (1-T.t)*T.ext[1]-T.dobra[1]); s.friso(T, np.maximum(d-1, -d)*1., 3.4)
    def p_capa(s, T):
        s.mat(T, 'areia', -.24); a = np.degrees(np.arctan2(T.P[:, 0], -(T.P[:, 1]-s.m.zo))); z = T.P[:, 2]; q = T.t*T.ext[1]
        L = T.ext[1]; s.friso(T, np.where(q < L*.5, 99, abs(L*s.fc-q)), 2.6); y = s.inv(s.M.D['sola']-z)          # beira laranja
        g = s.M.g**.6; v = T.P[:, 1]-s.m.zo-3; o = s.M.zy(s.m.Y(303)); d = np.maximum(abs(z-(o-abs(v)*.55*0)+abs(v)*.62-4*g)-7*g, abs(v)-22*g); d = np.where(abs(T.P[:, 0]) > 40*s.m.k, d, 9); T.tinta(TINTA, d-1.4); T.tinta(COR['amar'][0], d); T.tinta(COR['amar'][1], np.maximum(d, (T.n@LZ+.1)*13))
        for k in (28, 62, 122, 150): T.tinta(COR['areia'][1], np.maximum(abs(abs(a)-k)*.8-.9, L*.12-q))
    def p_gola_l(s, T): s.mat(T, 'carvao', -.26); s.friso(T, np.where(T.t*T.ext[1] < s.gl+9, np.minimum(abs(T.t*T.ext[1]-s.gl), np.minimum(T.s, 1-T.s)*T.ext[0]), 99), 3.2)
    def p_caneleira(s, T):                               # cano claro com a moldura laranja na frente
        s.mat(T, 'areia', -.24); y, a = s.na_perna(T); r = 32*s.M.g**.7/57.3; q = ((a+180) % 360-180)*r; w = np.interp(y, [806, 826, 848, 853, 888, 893, 925], [19, 18, 13, 10, 11, 13, 21]); s.friso(T, np.where((abs(q) < 40) & (y > 822), abs(abs(q)-w), 99), 2.3); s.friso(T, np.where(abs(q) < 17, np.minimum(abs(y-851), abs(y-890)), 99), 2.1)
    def p_joelho_l(s, T): s.mat(T, 'areia', -.2, .95)
    def p_fenda(s, T): T.tinta('26262C', T.t*0-9)
    def p_pilha(s, T): T.tinta('2FD8DC', T.t*0-9); T.tinta('A9F7F6', (.3-T.n[:, 2])*-9); T.tinta('149EAE', (T.n[:, 2]+.5)*9)
    def p_farol(s, T): T.tinta('FFD257', T.t*0-9); T.tinta('FFF3B8', (.45-T.t)*30); T.tinta('FFFFFF', (.72-T.t)*30)
    def p_grelha(s, T): s.mat(T, 'carvao', -.2); z = (T.P-s.rg)@s.ru; x = T.P[:, 0]; k = np.maximum(abs(np.mod(z, 6.2)-3.1)-1.5, np.maximum(abs(x)-9, abs(z)-9.4)); T.tinta(COR['laranja'][0], k)
class Capacete:
    """casco redondo com aba, abertura do visor e queixeira. th = angulo em volta (0 = frente, + = esquerda da pessoa), y = linha da prancha"""
    def __init__(s, M):
        s.m = m = Med(M); s.M = M; s.c = m.h(0, 178, 616)
        s.w = curva([72, 80, 96, 120, 150, 185, 215, 240, 262], [6, 33, 52, 66, 72, 73, 69, 58, 44]); s.f = curva([72, 80, 96, 120, 150, 185, 215, 240, 262], [610, 579, 556, 541, 535, 533, 536, 546, 562]); s.t = curva([72, 80, 96, 120, 150, 185, 215, 240, 262], [618, 655, 676, 691, 697, 696, 688, 672, 658])
        s.cima = curva([0, 30, 60, 90, 180], [156, 157, 162, 172, 172]); s.baixo = curva([0, 20, 45, 66, 80, 90, 180], [236, 235, 224, 206, 182, 168, 168])
    def p(s, th, y, e=0.):
        w, f, t = float(s.w(y)), float(s.f(y)), float(s.t(y)); q = G(th); me = (f+t)/2; n = 2/2.15; S, C = np.sin(q), np.cos(q); x = w*np.sign(S)*abs(S)**n; d = -(t-f)/2*np.sign(C)*abs(C)**n; p = s.m.h(x, y, me+d); return p+norma((p-s.c)*[1, 1, .8 if y > 90 else 2])*e
def base_y(a): a = abs((a+180) % 360-180); return float(np.interp(a, [0, 25, 50, 80, 110, 150, 180], [264, 262, 256, 246, 240, 248, 250]))
def capacete(M, P, m):
    k = Capacete(M); W = {'Head': 1.}; L = []; ab = 84.; th = np.r_[np.linspace(-ab, ab, 17), np.linspace(ab, 360-ab, 17)[1:-1]]; dif = lambda a: (a+180) % 360-180
    # casca de cima (ate o visor) e casca de baixo (queixeira e nuca), cada uma com o avesso
    def casca(nm, g0, g1, vs, topo=False):
        A = np.array([[k.p(a, g0(a)*(1-v)+g1(a)*v, 0.) for a in th] for v in vs]); I = np.array([[k.p(a, g0(a)*(1-v)+g1(a)*v, -5.) for a in th] for v in vs]); V, F, U = anel(A, tampa0=topo, fora=lambda K: K-k.c); L.append(cola(Peca(nm, 'carvao', 'uniforme', V, F, U, 1.4), W)); V, F, U = anel(I, tampa0=topo, fora=lambda K: k.c-K); L.append(cola(Peca(nm+'_f', 'escuro_', 'uniforme', V, F, U, .5), W))
    ci = lambda a: float(k.cima(abs(dif(a)))); ba = lambda a: float(k.baixo(abs(dif(a)))); casca('casco', lambda a: 72, ci, (0, .05, .14, .28, .45, .64, .82, 1.), True); casca('nuca', ba, base_y, (0, .15, .35, .6, .82, 1.))
    # beiras
    C = np.array([k.p(a, base_y(a), -1.5) for a in np.arange(36)*10.]); L.append(aro('beira', 'preto', C, 4.2, 4.2, UP, W, 7)); ar = np.linspace(-ab, ab, 19); C = np.array([k.p(a, float(k.cima(abs(a))), -.5) for a in ar]+[k.p(a, float(k.baixo(abs(a))), -.5) for a in ar[::-1]]); L.append(aro('beira_v', 'preto', C, 3.6, 3.6, norma(C-k.c)*[1, .4, 1], W, 7))
    q = lambda f, e0=0.: (lambda u, v, e: k.p(*f(u, v), e+e0)); L_ = []
    # aba clara sobre o visor
    L.append(placa('aba_v', 'joelho_l', lambda u, v, e: k.p((u-.5)*2*70, float(k.cima(70*abs(2*u-1)))-26*(1-.25*abs(2*u-1)**2)+(23+3*abs(2*u-1))*v, e+3+5*v), 13, 4, 3.4, W, fundo=-2., dens=1.7)); par(L, placa('fenda_v', 'fenda', q(lambda u, v: (-40+12*u, 142+5*v-1*u), 8.), 3, 3, 1.5, W, fundo=-2., dens=1.5))
    # crista escura no meio com dois frisos laranja, do lampiao ate atras; faixa clara de cada lado
    def meridiano(x, t): a = G(t); z = 178-106*np.cos(a); f = lambda y: (float(k.f(y)), float(k.t(y))); y = float(np.clip(z, 72.5, 230)); f_, t_ = f(y); w = float(k.w(y)); s_ = np.sqrt(max(1-min(abs(x)/max(w, 1), .98)**2.15, 0))**(2/2.15*1.0); me = (f_+t_)/2; p = m.h(x, y, me+(t_-f_)/2*s_*(1 if a > 0 else -1)); return p
    def sobre(xs, ts, e): return np.array([[(lambda p: p+norma(p-k.c)*e)(meridiano(x, t)) for x in xs] for t in ts])
    tc = np.linspace(-46, 58, 12)
    for nm, tp, xs, e in (('crista', 'preto', np.linspace(-15, 15, 5), 6.5),):
        A = np.concatenate([sobre(xs[:1], tc, -1), sobre(xs, tc, e), sobre(xs[-1:], tc, -1)], 1); V, F, U = anel(A, tampa0=False, fecha=False, fora=lambda K: K-k.c); L.append(cola(Peca(nm, tp, 'uniforme', V, F, U, 1.5), W))
    A = lambda x0, x1, ts, e: np.concatenate([sobre([x0], ts, -1), sobre(np.linspace(x0, x1, 3), ts, e), sobre([x1], ts, -1)], 1)
    V, F, U = anel(A(-25, -17, np.linspace(-36, 50, 10), 4.4), fecha=False, fora=lambda K: K-k.c); par(L, cola(Peca('friso_c', 'laranja', 'uniforme', V, F, U, 1.5), W))
    def lado(u, v, e): y = 98+(34+4*u)*v+u*14; a = -34-92*u; return k.p(a, y, e)
    par(L, placa('faixa_c', 'joelho_l', lado, 9, 5, 3.6, W, fundo=-2., dens=1.6)); L.append(placa('faixa_t', 'joelho_l', lambda u, v, e: k.p(180+(u-.5)*2*(56-16*v), 112+16*abs(2*u-1)**2*(1-v)+44*v, e), 9, 5, 4.4, W, fundo=-2., dens=1.6)); L.append(placa('faixa_n', 'joelho_l', lambda u, v, e: k.p(180+(u-.5)*2*66, 190+20*abs(2*u-1)**2.5+22*v, e), 11, 4, 4.4, W, fundo=-2., dens=1.6))
    par(L, placa('seta', 'laranja', lambda u, v, e: k.p(-72-62*u, 146+4*u+12*v, e+1), 6, 3, 6., W, fundo=-2., dens=1.6))
    # orelheira clara com o recorte
    c = k.p(-97, 201, 1.); n = norma([-1, -.05, 0]); fr_ = norma(np.array([0, -1, .32])); up = norma(np.cross(n, fr_)); up = up*np.sign(up[2]); hx = lambda s_, z, w=1.: np.array([c+n*z+fr_*x*s_*w+up*y*s_ for x, y in ((-9, 31), (9, 31), (18, 17), (18, -19), (8, -31), (-9, -31), (-18, -17), (-18, 19))]); A = np.array([hx(1., -9), hx(1., 4), hx(.88, 6.5), hx(.6, 6.6), hx(.55, 4.)]); V, F, U = anel(A, fora=None); F, U = orienta(V, F, U, lambda K: K-c+n*8); par(L, cola(Peca('orelha_c', 'joelho_l', 'uniforme', V, F, U, 1.8), W)); V, F, U = anel(np.array([hx(.62, 3.5), hx(.02, 3.6)]), fora=n); par(L, cola(Peca('orelha_v', 'fenda', 'uniforme', V, F, U, 1.2), W)); par(L, caixa('orelha_b', 'joelho_l', c+n*4.4, (3.6, 3, 12), W, 8, 6., eixos=[fr_, n, up]))
    # queixeira: focinho com grelha e chapas claras dos lados
    c = m.h(0, 246, 541); n = norma([0, -1, -.22]); u = norma(np.cross([1, 0, 0], n)); u = u*np.sign(u[2]); P.rg = c+n*10; P.ru = u; fx = lambda s_, z, h=1.: np.array([c+n*z+np.array([1, 0, 0])*x*s_+u*y*s_*h for x, y in ((-11, 17), (11, 17), (20, 8), (18, -11), (11, -17), (-11, -17), (-18, -11), (-20, 8))]); A = np.array([fx(1.45, -16), fx(1.22, -2), fx(1., 7), fx(.86, 10)]); V, F, U = anel(A); F, U = orienta(V, F, U, lambda K: K-c+n*20); L.append(cola(Peca('focinho', 'preto', 'uniforme', V, F, U, 1.8), W)); V, F, U = anel(np.array([fx(.88, 9.8), fx(.03, 10.4)]), fora=n); L.append(cola(Peca('grelha', 'grelha', 'uniforme', V, F, U, 2.4), W))
    par(L, placa('queixo', 'joelho_l', lambda u_, v, e: k.p(-32-34*u_, 238-17*u_+(17-1*u_)*v, e), 6, 4, 4.6, W, fundo=-2., dens=1.7)); par(L, placa('queixo_f', 'fenda', lambda u_, v, e: k.p(-41-14*u_, 240.5-6.4*u_+4.4*v, e+3.6), 3, 3, 1.6, W, fundo=-2., dens=1.5))
    # lampiao
    c = k.p(0, 112, 2.); n = norma([0, -1, .10]); L.append(torno('lampiao', 'carvao', c, n, UP, [(-16, 17), (4, 18.5), (6, 21), (17, 21.5), (20, 19.5), (20.3, 15.5), (16, 14.5)], W, 18, dens=1.8, tampa=False)); L.append(torno('farol', 'farol', c, n, UP, [(15, 15.6), (18, 13), (20.5, 7), (21.2, .6)], W, 16, dens=2.)); L.append(caixa('lampiao_b', 'preto', c+[0, 8, 20], (12, 16, 8), W, 12, 5.)); return L
def vidro(M):
    """visor ambar: acompanha o casco, preso entre a aba e a queixeira"""
    k = Capacete(M); dif = lambda a: (a+180) % 360-180
    def f(r, psi, e):
        S, C = np.sin(G(psi)), np.cos(G(psi)); q = 2/3.2; u = np.sign(S)*abs(S)**q*r; v = np.sign(C)*abs(C)**q*r; a = u*82; y0, y1 = float(k.cima(abs(a))), float(k.baixo(abs(a))); return k.p(a, (y0+y1)/2-v*(y1-y0)/2, e-2.5)
    c = np.array([k.c[0], k.c[1]+0, k.c[2]]); v, te, td = cupula(f, c, k=8); a, b = tela_vidro([255, 176, 60], 56, 104, [(-.70, .10, .035, .30, -10)], [214, 128, 36, 190], faixas=((-.44, .045, .30, 120), (-.32, .016, .30, 110), (.52, .03, .30, 105))); return v, te, td, a, b
def cabelo(M, m):
    """cabelo recolhido dentro do casco"""
    k = Capacete(M); h, tp = so_cabelo(m); V = m['V'].copy(); W = list(m['W']); an = np.arange(36)*10.; ys = [72.5, 76, 84, 96, 112, 130, 150, 170, 190, 210, 230, 250]; X, F, _ = anel(np.array([[k.p(a, y, -7.5) for a in an] for y in ys]), tampa0=True); T = np.array([[X[f[0]], X[f[i]], X[f[i+1]]] for f in F for i in range(1, len(f)-1)]); c = k.m.h(0, 180, 624); a = V[h]-c; d = np.linalg.norm(a, axis=1); u = a/d[:, None]; el = raio(T, c, u); pe = raio(m['V'][m['T'][tp == 'pele']], c, u); pe = np.where(np.isfinite(pe), pe, 20); el = np.where(np.isfinite(el), el, pe+8); lim = np.maximum(el, pe+2.); ini = np.minimum(pe+4, lim-1); n = np.where(d > ini, ini+(lim-ini)*(1-np.exp(-np.maximum(d-ini, 0)/np.maximum(lim-ini, 1))), d); V[h] = c+u*n[:, None]
    for i in h: W[i] = {'Head': 1.}
    return V, W
def capinha(M, P, m):
    """capa curta sobre os ombros, aberta na frente, com avesso laranja; segue os ombros"""
    g = M.g**.8; r = m.r; an = np.linspace(17, 343, 31); O = M.braco(0, 0); k = m.k; zt = M.zy(M.yt); R = M.D['rosto'][-1]; c0 = np.array([0, M.yy((R[1]+R[6])/2), 0]); wo = abs(O[0]); L = []
    # perfis de cima para baixo: raio lateral, raio na frente, raio atras, linha
    prof = [(.30, .30, .34, 283), (.62, .66, .66, 285), (.88, .92, .90, 293), (1.10, 1.06, 1.0, 312), (1.33, 1.16, 1.08, 340), (1.50, 1.24, 1.16, 368)]; guarda = {}; fr0 = m.zo-M.tronco(m.Y(320), 0)[1]; tr0 = M.tronco(m.Y(320), 180)[1]-m.zo; ya = lambda a, v: 0
    def ponto(a, i, e):
        wl, wf, wt_, y = prof[i]; q = abs((a+180) % 360-180); S, C = np.sin(G(a)), np.cos(G(a)); f = float(suave(40, 0, q)) if False else float(1-suave(16, 46, q)); t = float(suave(128, 176, q)); dy = (-14*f-6*t)*(i/5.)**2+(9*np.exp(-((q-52)/14)**2)*(i/5.)**3); n = 2/2.3; ex = np.sign(S)*abs(S)**n*wo*wl; ey = -C*((fr0+7*g)*wf if C > 0 else (tr0+7*g)*wt_)*(abs(C)**(n-1) if abs(C) > .02 else 0)
        yb = m.Y(y)+dy*g-(8*g*abs(S)**3 if 1 <= i <= 3 else 0)*(M.n != 'robusto'); p = np.array([ex, m.zo+ey, M.zy(yb)]); 
        if 1 <= i <= 3 and e == 0:                       # nunca por dentro do ombro
            c = np.array([0, m.zo, p[2]-26*g]); w = p-c; h = m.toca(c, w)[0]; p = p if h is None else c+norma(w)*max(np.linalg.norm(w), min(np.linalg.norm(h-c), wo*1.45)+6*g)
        guarda[(round(float(a), 3), i)] = p if e == 0 else guarda.get((round(float(a), 3), i), p); return guarda[(round(float(a), 3), i)]+norma([S, -C, .4])*e
    A = np.array([[ponto(a, i, 0) for a in an] for i in range(6)]); D_ = np.linalg.norm(np.diff(A, axis=0), axis=2).max(1); fora = lambda K: (K-[0, m.zo, M.zy(m.Y(345))])*[1, 1, 1]; w = lambda V: w_capa(M, m, V); S_ = np.concatenate([A, [[ponto(a, 5, -2.6) for a in an]]]); V, F, U = anel(S_, fecha=False, fora=fora); L.append(cola(Peca('capa', 'capa', 'uniforme', V, F, U, 1.7), w)); tot = D_.sum()+np.linalg.norm(S_[6]-S_[5], axis=1).max(); P.fc = (D_.sum()-3.4)/tot
    B = np.array([[ponto(a, i, -2.8) for a in an] for i in range(6)]); V, F, U = anel(B, fecha=False, fora=lambda K: -fora(K)); L.append(cola(Peca('capa_v', 'forro_l', 'uniforme', V, F, U, .8), w)); par(L, cano('capa_b', 'laranja', np.array([ponto(17, i, -.6) for i in range(1, 6)])*[-1, 1, 1], 2.4*r, 2.4*r, FR, 6, w, 1.4)); return L
def w_capa(M, m, V):
    """a capa anda com o peito e levanta com os bracos"""
    b = abs(M.p('RightUpperArm')[0]); o = []
    for v in V:
        k = float(suave(b*.55, b*1.35, abs(v[0])))*.62; s = 'Right' if v[0] < 0 else 'Left'; o.append(mistura((1-k, {'Chest': 1.}), (k*.5, {s+'Shoulder': 1.}), (k*.5, {s+'UpperArm': 1.})))
    return o
def gola_alta(M, P, m):
    """gola em pe, aberta na frente, escura com friso laranja, e o pescoco justo"""
    R = M.D['rosto'][-1]; g = M.g**.8; yg = M.yt-R[0]; L = [pele_pescoco(M, 'preto', [(-2, -18, 1.2), (-2, -16, 4.), (-1, yg-8, 5), (-1, yg+8, 9*g)])]; cy = M.yy((R[1]+R[6])/2); an = np.linspace(31, 329, 25); f = lambda a, e, y: np.array([np.sin(G(a))*(R[3]+e), cy-np.cos(G(a))*((R[6]-R[1])/2+e), M.zy(M.yt+y)]); ab = lambda a: 1-suave(20, 66, abs((a+180) % 360-180)); alto = lambda a: (-23+3*float(ab(a)))*g; A = np.array([[f(a, 25*g+4*float(ab(a)), 22*g) for a in an], [f(a, 22*g, 2) for a in an], [f(a, 26*g, alto(a)*.7) for a in an], [f(a, 34*g+4*float(ab(a)), alto(a)) for a in an], [f(a, 31*g+3*float(ab(a)), alto(a)-1.5) for a in an], [f(a, 20*g, alto(a)*.4) for a in an], [f(a, 15*g, 8) for a in an]]); V, F, U = anel(A, fecha=False, fora=None); ce = np.array([0, cy, M.zy(M.yt-10*g)]); d = np.linalg.norm(np.diff(A, axis=0), axis=2).max(1)
    # lado de fora aponta para fora; o de dentro, para o pescoco
    F, U = orienta(V, F, U, lambda K: (K-ce)*[1, 1, 0]*np.where(np.arange(len(K)) < 24*3, 1, -1)[:, None]); L.append(cola(Peca('gola_l', 'gola_l', 'uniforme', V, F, U, 1.5), {'Chest': .82, 'Neck': .18})); P.gl = d[:3].sum(); return L
def traje(M, P, elmo=True):
    m = P.m; r = m.r; X, Y = m.X, m.Y; L = corpo_base(M, P, m); wt = M.w_tronco; wp = M.w_perna; ch = {'Chest': 1.}; L += gola_alta(M, P, m)+capinha(M, P, m)
    # fecho da capa
    c = m.tronco(X(-22), Y(308))[0]; c = np.array([-22*m.k, c[1]-9*M.g**.8, c[2]]); n = norma([-.12, -1, .08]); par(L, lente('lente_', 'preto', c, n, 13*r, ch)); L.append(caixa('barra', 'cinza', c*[0, 1, 1]+[0, -1, 0], (15*r, 2.6*r, 3.8*r), ch, 10, 6.)); L += cinto(M, m, 'preto', None)
    c = M.tronco((M.yb+M.yb1)/2, 0, 6.); L.append(caixa('fecho', 'cinza', c, (15*r, 3.6*r, 13.5*r), wt(np.array([c]))[0], 14, 7.)); L += bolsa(M)
    # abas do casaco nos quadris, soltas
    sup = lambda u, v, e: (lambda a: (lambda y: M.tronco(M.yb1-3, a, 1.5+e+v*20*r)*[1, 1, 0]+[0, 0, M.zy(y)]+np.r_[(m.coxaout(y, a) if False else 0)*np.array([1, 0, 0])])(M.yb1-3+v*(Y(520+58*float(suave(.0, .62, u))-10*float(suave(.75, 1, u)))-M.yb1)))(-(38+92*u))
    def wa(V): return [mistura((1-k, {'Hips': 1.}), (k, {'RightCoatSide1': .5, 'RightCoatSide2': .5})) for v in V for k in [float(suave(0, 60, M.zy(M.yb1)-v[2]))]]
    def sp(u, v, e): p = sup(u, v, e); y = M.D['sola']-p[2]; q = M.perna(max(y, M.D['perna'][0][0]), 270, 15*r); lim = q[0]*abs(np.sin(G(38+92*u)))**.8; p[0] = min(p[0], p[0]*(1-v)+lim*v) if v > 0 else p[0]; return p
    par(L, [verso('aba_f', 'forro_l', sp, 9, 6, wa), placa('aba_l', 'aba_l', sp, 9, 6, 2.6, wa, fundo=0., dens=1.7)])
    # luvas e punhos
    l = Luva(M); L += punho(M, 'preto', None); par(L, l.mao('carvao')); A = np.array([l.m(1., z, e) for z, e in ((-31*r, -2), (-30*r, 2.4), (-26*r, 3.2), (4*r, 3.2), (8*r, 2.4), (9*r, -3))]); V, F, U = anel(A); par(L, cola(Peca('punho_l', 'preto', 'uniforme', V, F, U, 1.5), l.WL))
    for i, z in enumerate((-31, 7)): par(L, l.aro_m(f'punho_a{i}', 'laranja', z*r, 5., 4., 3.6))
    # joelheira clara com dois rasgos
    f = lambda y, a, e: M.perna(y, a, e); q = [(-22, 672), (22, 672), (40, 690), (34, 716), (13, 738), (-13, 738), (-34, 716), (-40, 690)]; par(L, chapa('joelheira', 'joelho_l', f, [(x/M.g+354, Y(y)) for x, y in q], 7.*r, wp, fundo=-1., dens=1.9, furo=(.90, .55, .02), fr=FR)); wj = {'RightUpperLeg': .5, 'RightLowerLeg': .5}
    for i, x in enumerate((-11, 11)): c = f(Y(712), 354+x/M.g, 7.6*r); par(L, caixa(f'joelho_f{i}', 'fenda', c, (2.2*r, 1.6*r, 7.5*r), wj, 8, 4.))
    # caneleira: cano claro, frisos e duas tiras com presilha
    b = Bota(M); P.b = b; a = b.pe('carvao', 'preto')[0]; a.dens = 1.8; par(L, a); par(L, b.cano('caneleira', [(Y(803), 6*r), (Y(806), 7.6*r), (Y(822), 7*r), (Y(850), 4.6*r), (Y(885), 4.4*r), (Y(908), 6.*r), (Y(922), 5.*r)], lambda a: 0, dens=2.)); W = b.W
    for i, y in enumerate((827, 886)):
        y = Y(y); an = np.linspace(62, 298, 15); A = np.array([[f(y+dy*r, a, e*r) for dy, e in ((-7, 3), (-6.4, 9.4), (6.4, 9.0), (7, 3))] for a in an]); V, F, U = anel(A, tampa0=True, tampa1=True, fora=lambda K, y=y: (K-(f(y, 90, 0)+f(y, 270, 0))/2)*[1, 1, .2]); par(L, cola(Peca(f'tira{i}', 'preto', 'uniforme', V, F, U, 1.5), W))
        for j, a in enumerate((62, 298)): c = f(y, a, 8*r); n = norma((c-f(y, a, 0))*[1, 1, 0]); par(L, caixa(f'presilha{i}{j}', 'preto', c, (8*r, 4*r, 9*r), W(np.array([c]))[0], 10, 6., eixos=[np.cross(n, UP), n, UP]))
    x = G(np.arange(26)*360/26); mi, me = (b.f+b.t)/2, (b.t-b.f)/2; so = b.so; vo = lambda y, e, k=1.: [b.pt((b.w+e)*k*np.sign(np.sin(z))*abs(np.sin(z))**.8, mi-(me+e)*k*np.sign(np.cos(z))*abs(np.cos(z))**.8, y) for z in x]; A = np.array([vo(so-19*r, -1), vo(so-18*r, 3), vo(so-15*r, 5*r), vo(so-2, 5*r), vo(so, 3*r)]); V, F, U = anel(A, tampa1=True); par(L, cola(Peca('solado', 'preto', 'uniforme', V, F, U, 1.4), W))
    return L+reator(M, P, m)+(capacete(M, P, m) if elmo else [])
def reator(M, P, m):
    """mochila rigida com a pilha ciano acesa no meio"""
    k = dict(masculino=1., feminino=.95, robusto=1.2)[M.n]; W = {'Chest': 1.}; L = []; zc = M.zy(m.Y(362)); z = lambda y: zc-(y-362)*k; yb = max(m.tronco(0, m.Y(y), True)[0][1] for y in (310, 350, 400))+5*k; c = np.array([0, yb+17*k, z(364)]); pf = ((-1, .62), (-.93, .72), (-.72, .96), (-.3, 1.), (.45, .97), (.75, .84), (.95, .62), (1, .56)); L.append(caixa('reator', 'preto', c, (48*k, 21*k, 66*k), W, 22, 4.6, pf, dens=1.7)); fu = c[1]+21*k; bk = np.array([0, 1., 0])
    def hexa(nm, tp, pts, y0, e0, e1, cc=.86): C = np.array(pts, float)*k; me = C.mean(0); f = lambda s_, e: np.array([[0+(me[0]+(p[0]-me[0])*s_), y0+e, z(362)-(me[1]+(p[1]-me[1])*s_)] for p in C]); V, F, U = anel(np.array([f(1., e0), f(1., e1), f(cc, e1+2*k), f(.02, e1+2.2*k)]), fora=lambda K: (K-[me[0]*1., y0+e0-12, z(362)-me[1]])); return cola(Peca(nm, tp, 'uniforme', V, F, U, 1.8), W)
    L.append(hexa('chapa_c', 'joelho_l', [(-19, -58), (19, -58), (34, -44), (33, -32), (22, -30), (17, -25), (-17, -25), (-22, -30), (-33, -32), (-34, -44)], fu-6*k, -8*k, 7*k)); L.append(hexa('chapa_b', 'joelho_l', [(-17, 34), (17, 34), (24, 44), (31, 58), (24, 65), (-24, 65), (-31, 58), (-24, 44)], fu-6*k, -8*k, 7*k))
    for i, y in enumerate((-46, 54)): L.append(caixa(f'friso_r{i}', 'laranja', np.array([0, fu+4*k, z(362+y)]), (12*k, 2*k, 3.4*k), W, 10, 6.))
    for i, (y0, y1) in enumerate(((-22, 4), (10, 38))): par(L, caixa(f'chapa_l{i}', 'joelho_l', np.array([-43*k, c[1]+6*k, z(362+(y0+y1)/2)]), (7.5*k, 15*k, (y1-y0)/2*k), W, 12, 4.))
    L.append(caixa('poco_r', 'fenda', np.array([0, fu-1*k, z(366)]), (20*k, 3*k, 29*k), W, 14, 5.))
    for i, y in enumerate((-19, -6.5, 6, 18.5, 0)):
        if i < 4: L.append(caixa(f'pilha{i}', 'pilha', np.array([0, fu+2.5*k, z(366+y+.5)]), ((16-2*(i in (0, 3)))*k, 5*k, 5.4*k), W, 12, 4., dens=2.))
    C = np.array([[-24, 4], [-22, -9], [-14, -14], [14, -14], [22, -9], [24, 4]], float)*k; L.append(cano('alca', 'preto', linha([[x, c[1]-2*k, z(300)-y] for x, y in C], 12), 4.6*k, 4.6*k, bk, 7, W, 1.5)); return L
