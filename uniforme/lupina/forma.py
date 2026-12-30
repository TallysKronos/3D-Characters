"""Forma Mid (Vinculo Selvagem): o tamer unido ao Breuivo. Um estado unico do corpo, nao e armadura nem peca de equipamento.
Desenhos em mascotes/refs/breuivo/{Azul,Verde,Laranja}-3D.png; pedido em conceitos/soulmonsters-online/formas/breuivo-mid (origin/main).
Linhas (y) e larguras (x) na prancha do masculino, como nas armaduras. x negativo = direita da pessoa; y negativo = frente; z = alto."""
import sys, os
AQL = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(AQL, '..', 'armaduras')]
from dobra import *
PELO = dict(pelo=('6A3C9A', '472474', '8A58BC'), creme=('F6E0BC', 'D3AE86', 'FFF4DC'), garra=('F6E3C0', 'CFAA80', 'FFF6E2'), verm=('E2362E', 'A81F22', 'FF7A6A'), calca=('43364E', '2C2236', '5C4C68'), noite=('241B30', '18111F', '3A2D48'), ciano=('2FD9F7', '12A9DC', 'C8FBFF'), miolo=('F6E0BC', 'D8B48C', 'FFF4DC'), pata=('5C3288', '3E1F66', '7A4AAC'))
CFG = dict(
    masculino=dict(cor=dict(tunica=('2F4C9E', '1F3273', '4E6CC0'), joia=('F08A3C', 'C05A20', 'FFC07A'), faixa=('2E2738', '1F1928', '453A54')), topete=0),
    feminino=dict(rabo_raio=True, cor=dict(tunica=('2C6684', '1B435A', '4A8AA8'), joia=('F6E0BC', 'D3AE86', 'FFF4DC'), faixa=('62B274', '3F8452', '8CD09A'))),
    robusto=dict(cor=dict(tunica=('EE8630', 'B8581C', 'FFAE62'), joia=('F6E0BC', 'D3AE86', 'FFF4DC'), faixa=('E8702A', 'A84818', 'FF9A58'))))
def raios(w0, L, n=3):
    """zigue-zague de raio: devolve pontos (a, y)"""
    return L
class Pinta(Dobra):
    gola_pele = True
    def __init__(s, M):
        super().__init__(M, {**PELO, **CFG[M.n]['cor'], 'pano': CFG[M.n]['cor']['tunica'], 'gola': PELO['creme']})
    def raio(s, T, A, pts, w, c='creme', ink=1.2, onde=None):
        """raio creme: poligono em zigue-zague, com contorno de tinta fino"""
        d = sdf(A, np.asarray(pts, float)); ink and T.tinta(s.C['pelo'][1], d-ink*1.6, onde); T.tinta(s.C[c][0], d, onde)
    def p_camisa(s, T):
        s.mat(T, 'tunica', -.22); A, fr = s.tronco(T); X = np.stack([abs(A[:, 0]), A[:, 1]], 1)
        T.poli(X, [(-2, 270), (15, 270), (0, 330)], s.C['pele'][0], fr); T.linha(X, [(17, 268), (1, 332)], 4.2, TINTA, fr); T.linha(X, [(17, 268), (1, 332)], 3.2, s.C['creme'][0], fr)
        if s.M.n == 'masculino': T.poli(X, [(-2, 396), (3, 392), (17, 470), (-2, 470)], s.C['noite'][0], fr)
        if s.M.n == 'feminino': s.risco(T, A[:, 0], 'creme', 2.4, 1.1, fr*(A[:, 1] > 330))
        if s.M.n == 'robusto': T.poli(X, [(-2, 280), (20, 300), (24, 470), (-2, 470)], s.C['creme'][0], fr); T.linha(X, [(20, 300), (24, 470)], 1.6, TINTA, fr); T.linha(X, [(0, 300), (0, 470)], 1., s.C['creme'][1], fr); [T.tinta(s.C['creme'][1], np.hypot(A[:, 0]-5, A[:, 1]-y)-2.4, fr) for y in (376, 404)]
    def p_manga(s, T): s.mat(T, 'tunica', -.22)
    def p_pelob(s, T):
        s.mat(T, 'pelo', -.16); k, a = s.no_braco(T); A = np.stack([a, k*100], 1)
        for d in (0,): s.raio(T, A, [(-52, 122), (-14, 146), (-2, 124), (34, 152), (48, 124), (82, 146), (116, 122), (100, 158), (72, 172), (54, 162), (30, 192), (14, 164), (-16, 174), (-34, 150)], 1)
    def p_pelop(s, T):
        s.mat(T, 'pelo', -.16); a, y = s.na_perna(T); A = np.stack([a, y], 1)
        s.raio(T, A, [(-62, 742), (-34, 770), (-22, 744), (2, 782), (18, 744), (34, 768), (58, 742), (44, 790), (22, 812), (8, 800), (-8, 838), (-24, 796), (-42, 806)], 1)
    def p_pelo(s, T): s.mat(T, 'pelo', -.10); T.tinta(s.C['pelo'][1], (T.t-.70)*T.ext[1])      # raiz na sombra: uma mecha nao some na outra
    def p_mao(s, T): s.mat(T, 'pelo', -.16)
    def p_pata(s, T): s.mat(T, 'pelo', -.16)
    def p_garra(s, T): s.mat(T, 'garra', -.24)
    def p_ciano(s, T): s.mat(T, 'ciano', -.30, .80)
    def p_calca(s, T): s.mat(T, 'calca', -.22)
def fio_sombra(P, c, k=.0):
    """tufo: cor chapada, metade na sombra e a tinta na beira"""
    def f(T, g): P.mat(T, c, -.20); T.tinta(P.C[c][1], np.maximum(g['x']-g['h']*.30, -(g['v']-.12)*60)); T.tinta(TINTA, g['d']-1.1)
    return f
# ---------------------------------------------------------------- pecas
def tunica(M, P):
    R = P.R; r = R.r; masc = M.n == 'masculino'; fc = dict(masculino='verm', feminino='faixa', robusto='faixa')[M.n]; L = camisa(M, P, 'camisa', corte=4, manga='manga', solta=5.); S = Cone(M, P, [(430, 4, 4), (480, 14, 10), (560, 44, 26)]); W = lambda V: w_saia(M, V)
    par(L, antebraco(M, .16)); par(L, barra_braco(M, P, 'cuff', 'creme', .33, .405, 11.))
    cr = P.C['creme'][0]; so = P.C['tunica'][1]
    def beira(T, g, w=6.5): P.mat(T, 'tunica', -.22); d = np.minimum(g['lado'], g['fim'])-w; T.tinta(TINTA, d-1.1); T.tinta(cr, d); T.tinta(P.C['creme'][1], np.maximum(d, (T.n@LZ+.10)*13))
    # casaquinho curto, aberto na frente, de bicos
    if masc: L += veste(M, P, 'casaco', beira, 'noite', 352, lambda a: 446+16*np.exp(-((a-14)/16)**2)+6*np.exp(-((a-180)/26)**2), [(0, 2), (.4, 6), (.8, 12), (1, 15)], 7., None, 29, 6)[0]
    # saia em quatro abas de beira creme
    f2 = lambda T, g: beira(T, g, 7.5)
    par(L, painel(M, P, S, 'aba_f', [(10, 452), (12, 500), (13, 556)], [(97, 452), (99, 500), (103, 536)], 5, W, f2, 10, 7)); par(L, painel(M, P, S, 'aba_t', [(92, 452), (91, 500), (90, 536)], [(178, 452), (175, 500), (170, 552)], 2, W, f2, 10, 7))
    # cinto, losango e as duas fitas
    L.append(cinta_(M, P, 'faixa', 'faixa', *((440, 462, 7) if masc else (428, 464, 8)))); H = {'Hips': .5, 'Spine': .5}; c = R.f(0, 452, 17*r); L.append(prisma(P, 'fivela_o', 'creme', c, FR, UP, np.array([(0, 21), (18, 0), (0, -21), (-18, 0)])*r, H, 5*r, 3*r)); L.append(prisma(P, 'fivela', 'joia', c+FR*3*r, FR, UP, np.array([(0, 13), (11, 0), (0, -13), (-11, 0)])*r, H, 5*r, 5*r))
    for i, (x, y, w) in enumerate(((-17, 604, 21), (15, 590, 19)) if masc else ((-20, 586, 30), (18, 574, 28))): C = [R.f(x*.25, 466, 13*r)]+[S(yy, x*k, 13*r) for yy, k in ((505, .45), (550, .75))]; C.append(C[-1]*[1, 1, 0]+[x*.3*r, -1*r, R.Z(y)]); L += fitaf(P, f'fita{i}', C, w*r, lambda V: [{'Ribbon1': 1.-k, 'Ribbon2': k} for v in V for k in [float(suave(-R.Z(480), -R.Z(560), -v[2]))]], fio_v(P, fc), (0, 0), (0, -1, .05), 9, 3, (.5, 1., 1., .9, .06))
    # gravatinha vermelha sob o casaquinho
    if masc: L += fitaf(P, 'gravata', [R.f(0, y, e*r) for y, e in ((338, 9), (372, 9), (402, 10), (436, 11))], 19*r, M.w_tronco, fio_v(P, 'verm'), (0, 0), FR, 8, 3, (.4, .8, 1., 1., .06))
    return L
def fio_v(P, c): return lambda T, g: (P.mat(T, c, -.9), T.tinta(P.C[c][1], g['x']+.6), T.tinta(TINTA, g['d']-1.))
def cinta_(M, P, nome, tipo, y0, y1, e):
    """faixa lisa em volta da cintura"""
    R = P.R; k = R.r; an = np.arange(28)*360/28; T = T_(M); A = np.array([[T(R.Y(y), a, z*k) for a in an] for y, z in ((y0, -2), (y0+1, e*.8), (y0+5, e), (y1-5, e+1), (y1-1, e*.8), (y1, -2))]); V, F, U = anel(A); return cola(Peca(nome, tipo, 'uniforme', V, F, U, 1.4), M.w_tronco)
def tufo_(nome, C, w, W, fora, tipo='pelo', esp=.52, forma=(.5, 1., .88, .50, .02), m=8, n=6, dens=1.5):
    """mecha de pelo cheia: larga no plano, com barriga, e em ponta"""
    C = linha(C, m); T = norma(np.gradient(C, axis=0)); S = norma(np.cross(T, np.broadcast_to(np.asarray(fora, float), C.shape))); k = np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(forma)), forma); return cano(nome, tipo, C, w/2*k, w/2*esp*np.sqrt(k), S, n, W, dens)
def juba(M, P):
    """gola de pelo em camadas de mechas cheias, com os raios creme por cima"""
    L = []; W = w_ombro(M, braco=.18); R = P.R; r = R.r; y2 = lambda a: 338-6*np.cos(G(a)); sm = capa_base(M, P, y2, lambda a: 1., 7.)
    q, _ = manto(M, P, 'manto', 'manto', 0, 360, lambda a: y2(a)-8, W, liso(P, 'pelo'), 'noite', larg=lambda a: .9, nu=33, nv=6, e0=4.); L += q
    dr = lambda a: np.array([np.sin(G(a)), -np.cos(G(a)), 0])
    def anelp(nm, n, v0, v1, w, e0, sai, fase, var, cai=0.):
        for i in range(n):
            a = 360*(i+fase)/n; b = (a+180) % 360-180; f = 1+var*(1 if i % 2 else -1); q = 1-.42*np.exp(-(b/24)**2); g = b+np.sign(b)*(0 if abs(b) > 165 else 4); at = lambda t: sm(b+(g-b)*t, v0+(v1-v0)*f*q*t, (e0+3*np.sin(np.pi*t))*r)
            p = [at(0), at(.4), at(.75)]; d = norma(p[2]-p[1])*.55+dr(b)*.75; p.append(p[2]+norma(d)*sai*r*f*q-UP*cai*r); L.append(tufo_(f'{nm}{i}', p, w*r*(.70+.30*q), W, norma(np.cross(np.cross(dr(b), UP), d)*-1.) if False else norma(at(.5)-(at(.5)-dr(b)*5-UP*4))))
    anelp('pj', 15, .42, .84, 60, 5, 50, .5, .16, -4); anelp('pi', 13, .04, .54, 60, 14, 50, 0., .14, -2)
    # raios creme: sobem do peito para o ombro e, atras, do meio das costas para fora
    for s in (1, -1):
        for i, (a0, v0, a1, v1, w, e) in enumerate(((15, .66, 72, .22, 30, 38), (21, .90, 86, .60, 28, 34), (174, .30, 116, .22, 30, 38), (170, .62, 106, .58, 28, 34))):
            at = lambda t, h=0: sm(s*(a0+(a1-a0)*t), v0+(v1-v0)*t+(.10 if t == .5 else 0), (e+h)*r); L.append(tufo_(f'raio{i}{s}', [at(0, -14), at(.25, -2), at(.5), at(.75, 2), at(1., 8)], w*r, W, norma(at(.5, 20)-at(.5)), 'creme', .42, (.25, .9, 1., .62, .04)))
    # tufos em pe em volta do pescoco
    n = 13
    for i in range(n): a = 34+292*i/(n-1); p = np.array(M.tronco(M.yt+10, a, 5*r)); d = dr(a); h = (30 if i % 2 else 44)*r; L.append(tufo_(f'pg{i}', [p-UP*14*r, p+d*9*r+UP*h*.30, p+d*26*r+UP*h*.75, p+d*56*r+UP*h*1.15], 50*r, W, d*.5+UP*.8))
    # gola de dentro: tufos curtos colados ao pescoco, para nao se ver o vao quando o peito inclina
    pc = np.mean([M.tronco(M.yt+4, a, 0) for a in range(0, 360, 30)], 0)
    for i in range(12): a = 15+30*i; p = np.array(M.tronco(M.yt+4, a, 0)); p = p+(pc-p)*[.20, .20, 0]; d = dr(a); h = (24 if abs((a+180) % 360-180) < 60 else 34)*r; L.append(tufo_(f'gl{i}', [p-UP*22*r-d*5*r, p-UP*2*r, p+UP*h*.6+d*4*r, p+UP*h+d*11*r], 46*r, {'Chest': 1.}, d*.8+UP*.4))
    # no vermelho, losango e fios
    T3 = no_tronco(P); ch = {'Chest': 1.}; c = T3(0, 312, 27); q, fim = laco('laco', 'verm', c, FR, UP, 25*r, ch, .05, .26, .3); L += q[:0]
    for s in (1, -1): ar, _, _ = roda(f'no{s}', 'verm', c+np.array([s*15*r, 0, 0]), FR+np.array([s*.15, 0, 0]), UP, 12*r, 4.4*r, ch, 16); L.append(ar)
    L.append(ovo('no_m', 'verm', c+FR*4*r, 8*r, 7*r, 8.5*r, ch, 10))
    for s in (1, -1): L.append(ovo(f'no_p{s}', 'verm', c+np.array([s*0*r, 3*r, -8*r]), 7*r, 6*r, 6*r, ch, 9))
    lo = T3(0, 345, 23); L.append(prisma(P, 'fan_losango', 'ciano', lo, FR, UP, np.array([(0, 25), (15, 0), (0, -25), (-15, 0)])*r, ch, 5*r, 7*r))
    return L
def braco_lobo(M, P):
    L = []; r = P.R.r; W = M.w_braco; r = r*(1.06 if M.n != 'robusto' else 1.); roxo, cr = fio_sombra(P, 'pelo'), fio_sombra(P, 'creme'); B = lambda t, a, e: braco_(M, t, a, e*r)
    par(L, tubo_b(M, P, 'pelo_b', 'pelob', [(.585, -5), (.59, 5), (.66, 11), (.78, 13), (.92, 11), (1.04, 7), (1.13, 7), (1.155, -2)], W, 18, 1.7))
    def tufo(nm, a, t0, t1, e0, e1, w, tp='pelo'): par(L, tufo_(nm, [B(t0+(t1-t0)*k, a, e0+(e1-e0)*k**1.7) for k in (0, .35, .7, 1)], w*r, W, B(.75, a, 9)-B(.75, a, 0), tp))
    for i, (a, t0, t1, e1, w) in enumerate(((-8, .82, .53, 46, 38), (32, .76, .55, 34, 34), (-48, .83, .55, 36, 36), (72, .74, .58, 22, 32), (-90, .83, .58, 24, 32), (-134, .81, .59, 16, 30), (118, .76, .60, 12, 28))): tufo(f'cot{i}', a, t0, t1, 8, e1, w)
    # cordao vermelho do punho, com no e pontas
    for i, t in enumerate((1.05, 1.12)): par(L, aro(f'cordao{i}', 'verm', np.array([B(t, a, 10-i*1.5) for a in np.arange(0, 360, 24)]), 4.2*r, 4.2*r, norma(B(1.1, 0, 0)-B(1.0, 0, 0)), W, 7))
    a = 52; c = B(1.085, a, 16); n = norma(B(1.085, a, 20)-B(1.085, a, 0)); H = {'RightLowerArm': 1.}
    for s in (1, -1): q, _, _ = roda(f'pno{s}', 'verm', c+np.cross(UP, n)*s*9*r, n, UP, 7*r, 3.6*r, H, 12); par(L, q)
    par(L, ovo('pno_m', 'verm', c+n*3*r, 5.5*r, 5.5*r, 6*r, H, 8))
    for i, x in enumerate((-9, 8)): la = np.cross(UP, n); par(L, fitaf(P, f'pfita{i}', [c, c+la*x*.6*r-UP*18*r+n*3*r, c+la*x*r-UP*(42+i*6)*r+n*3*r], 9*r, {'RightCord': 1.}, fio_v(P, 'verm'), (0, 0), n, 6, 3, (.5, .9, 1., 1., .7)))
    return L
def maos_lobo(M, P):
    l = Luva(M); L = []; g = M.g**.5; par(L, l.mao('mao', 3.2*g)); o = []
    for b, J, d, z in l.dedos(): h = 7.4*g if 'Thumb' not in b else 6.6*g; f = np.array([0, -1., 0]) if 'Thumb' not in b else np.array([-.3, -.6, -.3]); pal = np.array([.55, -.15, 0]); C = linha([J+d*(z-10), J+d*(z+4), J+d*(z+20*g)+pal*3*g, J+d*(z+34*g)+pal*11*g], 8); k = np.interp(np.linspace(0, 1, 8), [0, .2, .5, .8, 1], [.8, 1.04, .82, .44, .04]); o.append(cano('garra_'+b[5:], 'garra', C, h*k, h*k, FR, 7, {b: 1.}, 2.))
    par(L, o); d = l.dw
    for i, (a, w) in enumerate(((0, 30), (40, 24), (-40, 24))): c = l.m(1., 6*g, 5)[0]; par(L, [])
    return L
def perna_lobo(M, P):
    R = P.R; r = R.r; L = []; W = M.w_perna; roxo, cr = fio_sombra(P, 'pelo'), fio_sombra(P, 'creme'); F = lambda y, a, e: M.perna(R.Y(y), a, e*r)
    b = infla(M.org['bacia'], .5, 'calca', grupo='calca'); L += calcao(M, P, 'calca', [(556, 7), (600, 19), (640, 31), (668, 35), (690, 27), (703, 6)], 1.4, 3.); par(L, barra(M, P, 'barra', 'faixac', 698, 713, 9, 0, 1.)); par(L, barra(M, P, 'barra2', 'faixac', 712, 726, 6, 0, 1.))
    an = np.arange(18)*20.; A = [[F(y, a, e) for a in an] for y, e in ((716, -8), (722, 3), (745, 9), (780, 8), (820, 2), (860, -3), (890, -4), (915, -3), (930, -4))]; par(L, aneis('pelo_p', 'pelop', A, W, 1.6, False, False))
    k = 0
    for a, ys in ((-90, (738, 786, 834, 876)), (-138, (760, 812, 862)), (176, (742, 792, 842, 884)), (128, (764, 816, 866)), (88, (742, 792, 842))):
        for y in ys: q = 1-(y-730)/330; par(L, tufo_(f'can{k}', [F(y-16+(18+44*q+16)*t, a, -3+(25*q+5)*t**1.5) for t in (0, .35, .7, 1)], 36*q*r, W, F(780, a, 9)-F(780, a, 0))); k += 1
    # pata: corpo, quatro dedos e garras
    b = P.bota = Bota(M); so, w = b.so, b.w; Wp = b.W; f0 = b.f-4*r; m = (b.f+b.t)/2
    def anel_pe(h, wk, fr, tr, n=2.5): x = G(np.arange(20)*18.); s_ = lambda z: np.sign(z)*abs(z)**(2/n); return [b.pt((w*wk)*s_(np.sin(z)), (fr+tr)/2-(tr-fr)/2*s_(np.cos(z)), so-h*r) for z in x]
    x_ = np.arange(20)*18.; t = b.t; A = [anel_pe(0, .96, f0+10*r, t-6*r), anel_pe(4, 1.24, f0+2*r, t+3*r), anel_pe(16, 1.38, f0, t+6*r), anel_pe(30, 1.34, f0+10*r, t+5*r), anel_pe(44, 1.18, f0+32*r, t+1*r), anel_pe(57, .96, f0+58*r, t-3*r), [F(912, a+180-180, 1) for a in x_], [F(890, a, -9) for a in x_]]
    par(L, aneis('pata', 'pata', A, Wp, 1.7, True, False)); wp = M.c.peso_pe(np.array([b.pt(0, b.f+10, so-20)]))[0]
    for i, x in enumerate((-1.08, -.37, .37, 1.08)):
        rr = (18. if abs(x) < .5 else 16.)*r; av = (0 if abs(x) < .5 else 11)*r; c = b.pt(x*w, f0+4*r+av, so-14*r); par(L, ovo(f'dedo{i}', 'pata', c, rr, rr*1.25, rr*1.05, wp, 12)); p = f0+av; par(L, chifre(f'unha{i}', 'garra', [b.pt(x*w*1.02, p-3*r, so-18*r), b.pt(x*w*1.05, p-15*r, so-19*r), b.pt(x*w*1.08, p-26*r, so-12*r), b.pt(x*w*1.09, p-31*r, so-1.5*r)], 9.8*r, wp, (.9, 1., .82, .5, .04), 8, 8))
    return L
Pinta.p_faixac = lambda s, T: s.mat(T, 'calca', -.16)
def orelhas(M, P):
    q = Topo(M); L = []; f = q.f; ro, cr = P.C['pelo'], P.C['miolo']
    def pin(T, x, t, fr, la): P.mat(T, 'pelo', -.14); d = np.maximum(abs(x)-.60+.10*np.sin(t*40), np.maximum(.10-t, t-.80))*20; T.tinta(ro[1], np.where(fr, d-2, 9)); T.tinta(cr[0], np.where(fr, d, 9)); T.tinta(cr[1], np.where(fr & (x > .05), d+2., 9))
    X = dict(masculino=((50, -52, 6), (74, -146, 14), 27), feminino=((44, -70, 0), (66, -150, 10), 26), robusto=((44, -78, 2), (62, -150, 12), 25))[M.n]
    for s, n in ((1, 'Left'), (-1, 'Right')): (a, b, w) = X; L.append(orelha4(P, f'orelha{n}', q(a[0]*s, *a[1:]), q(b[0]*s, *b[1:]), w*f*1.12, 15*f, {n+'Ear': 1.}, (lambda T, x, t, fr, la, s=s: pin(T, x, t, fr, la)), ((0, .78), (.22, 1.), (.58, .66), (.84, .30), (1., .02)), (.62*s, -1, .1)))
    return L, {n+'Ear': ('Head', q(X[0][0]*s, *X[0][1:])) for s, n in ((1, 'Left'), (-1, 'Right'))}
def cauda_(M, P):
    """cauda grossa em S, para o lado direito da pessoa, com a chama na ponta"""
    R = P.R; r = R.r; o = np.array(T_(M)(R.Y(478), 180, 2*r)); K = 1.55*r; D = norma(np.array([-.80, .60, 0])); pt = lambda q, y, z=0.: o+D*q*K+UP*(312-y)*K+np.array([0, z, 0])*r
    C = linha([pt(-2, 306), pt(16, 334), pt(48, 366), pt(92, 374), pt(124, 346), pt(126, 306), pt(118, 272), pt(136, 246), pt(166, 252), pt(174, 276), pt(162, 288)], 34); t = np.linspace(0, 1, 34); ra = r*np.interp(t, [0, .10, .25, .42, .55, .66, .78, .9, 1], [10, 22, 38, 47, 42, 32, 24, 13, 1.]); S = norma(np.cross(D, UP))
    n = 7; J = {}; kj = np.interp(np.linspace(0, .84, n), t, np.arange(34)); pj = [C[int(k)] for k in kj]
    for i, p in enumerate(pj): J[f'Tail{i+1}'] = ('Hips' if i == 0 else f'Tail{i}', p)
    tj = np.linspace(0, .84, n)
    def W(V):
        out = []
        for v in V:
            i = int(((C-v)**2).sum(1).argmin()); u = float(np.interp(t[i], tj, np.arange(n))); a = min(int(u), n-1); f = u-a; w = float(suave(.25, .75, f)); out.append(mistura((1-w, {f'Tail{max(a, 1) if a else 1}': 1.}) if a else (1-w, {'Tail1': 1.}), (w, {f'Tail{min(a+1, n)}': 1.})))
        return out
    # peso: entre a junta i e a i+1 manda o osso i
    def W(V):
        out = []
        for v in V:
            i = int(((C-v)**2).sum(1).argmin()); u = float(np.interp(t[i], tj, np.arange(n))); i0 = int(np.floor(u-.5+1e-9)); f = u-.5-i0; w = float(suave(.2, .8, f)); a, b = np.clip([i0, i0+1], 0, n-1)
            if u < .3: k = u/.3; out.append(mistura((1-k, {'Hips': 1.}), (k, {'Tail1': 1.})) if k < 1 else {'Tail1': 1.})
            else: out.append(mistura((1-w, {f'Tail{a+1}': 1.}), (w, {f'Tail{b+1}': 1.})))
        return out
    P.CF = CF = np.stack([np.interp(np.linspace(0, 1, 200), t, C[:, j]) for j in range(3)], 1); raio_ = CFG[M.n].get('rabo_raio', False)
    def pin(T, g): P.mat(T, 'pelo', -.12)
    ponto(P, 'cauda', pin); L = [cano('cauda', 'cauda', C, ra, ra*.92, S, 14, W, 1.4)]
    roxo, cr = fio_sombra(P, 'pelo'), fio_sombra(P, 'creme'); Tn = norma(np.gradient(C, axis=0)); No = np.cross(S, Tn)
    # tufos que seguem o corpo e escapam da silhueta
    def tufo(nm, u0, u1, lado, sai, w, p='pelo', z=0.):
        i = [np.interp(u, t, np.arange(34)) for u in np.linspace(u0, u1, 4)]; at = lambda A, k: A[int(k)]*(1-k % 1)+A[min(int(k)+1, 33)]*(k % 1); rr = [float(np.interp(u, t, ra)) for u in np.linspace(u0, u1, 4)]; e = norma(at(No, i[1])*lado+S*z); C_ = [at(C, k)+e*(rr[j]*.80+sai*r*(j/3)**1.5) for j, k in enumerate(i)]; C_[3] = C_[2]*.35+C_[3]*.65+norma(at(Tn, i[2]))*8*r; L.append(tufo_(nm, C_, w*r*1.25, W, e, p, .5))
    k = 0; ex = np.sign((No[14]@(C[14]-C.mean(0)))) or 1
    for u0, u1, l, s, w, z in ((.10, .30, ex, 16, 34, .5), (.10, .30, ex, 14, 34, -.5), (.20, .42, ex, 24, 44, .3), (.22, .44, ex, 22, 42, -.6), (.30, .52, ex, 30, 46, 0.), (.38, .60, ex, 26, 42, .6), (.40, .60, ex, 24, 40, -.6), (.50, .70, ex, 20, 36, 0.), (.30, .50, -ex, 10, 34, .7), (.32, .52, -ex, 10, 34, -.7), (.56, .76, ex, 16, 30, .7), (.58, .78, ex, 16, 30, -.7), (.70, .92, ex, 14, 26, 0.)): tufo(f'rab{k}', u0, u1, l, s*1.7, w, 'pelo', z); k += 1
    if raio_:
        for i, (u0, u1, z) in enumerate(((.26, .46, 1.5), (.36, .56, 1.5), (.30, .50, -1.5), (.46, .64, 1.5))): tufo(f'rabc{i}', u0, u1, ex*.6, 8, 24, 'creme', z)
    b = pt(124, 246); Pf = [b-UP*8*r, pt(112, 224), pt(118, 204), pt(138, 192), pt(140, 172), pt(120, 160), pt(108, 170)]; q = chama('fan_rabo', Pf, 15*r, S, ('TailFlame1', 'TailFlame2')); L.append(q); J['TailFlame1'] = ('Tail5', b); J['TailFlame2'] = ('TailFlame1', np.asarray(Pf[3], float))
    return L, J
def chama(nome, P_, r, n, ossos):
    C = linha(P_, 18); t = np.linspace(0, 1, 18); k = r*np.interp(t, [0, .12, .35, .6, .85, 1], [.35, .95, 1., .72, .36, .03]); a, b = ossos; d2 = lambda v: float(t[int(((C-v)**2).sum(1).argmin())]); return cano(nome, 'ciano', C, k, k*.72, np.cross(norma(np.gradient(C, axis=0)), np.broadcast_to(np.asarray(n, float), C.shape)), 9, lambda V: [mistura((1-w, {a: 1.}), (w, {b: 1.})) if 0 < w < 1 else {b if w >= 1 else a: 1.} for v in V for w in [float(suave(.35, .65, d2(v)))]], 1.6)
def chamas(M, P):
    R = P.R; r = R.r; L = []; J = {}; X = abs(M.p('RightUpperArm')[0])/70
    # as medidas do desenho a partir do meio do peito; a base nasce entre os tufos
    ps = [(50, 292), (74, 268), (98, 252), (108, 228), (92, 206), (98, 180), (124, 172), (132, 190)]
    y0 = R.cx+8*r
    for s, n in ((1, 'Left'), (-1, 'Right')): C = [np.array([s*x*(X if x < 200 else 1), y0+(12*r if i < 2 else 6*r), R.Z(278)+(278-y)*r]) for i, (x, y) in enumerate(ps)]; L.append(chama(f'fan_{n}', C, 13.5*r, FR, (n+'Flame1', n+'Flame2'))); J[n+'Flame1'] = ('Chest', C[1]); J[n+'Flame2'] = (n+'Flame1', C[4])
    return L, J
def fios(M, P):
    """fio ciano do losango ao punho: preso nas duas pontas, folgado no meio"""
    R = P.R; r = R.r; T3 = no_tronco(P); a = T3(-9, 352, 25)*1.; a[0] = -abs(a[0]); c = braco_(M, 1.08, 66, 15*r); m = (a+c)/2; C = linha([a, a*.72+c*.28+np.array([2*r, -14*r, -16*r]), m+np.array([0, -20*r, -15*r]), a*.25+c*.75+np.array([0, -14*r, -6*r]), c], 20); t = np.linspace(0, 1, 20)
    def W(V):
        o = []
        for v in V: u = float(t[int(((C-v)**2).sum(1).argmin())]); w = float(suave(.02, .98, u)); o.append(mistura((1-w, {'Chest': 1.}), (w, {'RightLowerArm': 1.})) if 0 < w < 1 else {'Chest' if w <= 0 else 'RightLowerArm': 1.})
        return o
    L = []; par(L, cano('fan_fio', 'ciano', C, 3.4*r, 3.4*r, UP, 7, W, 1.5)); return L
def presas_(M, P):
    """caninos: atras do labio, so aparecem com a boca aberta"""
    D = M.D; L = []; b = np.array([M.cab.frente(0, D['olho']['c'][1]+q, 0) for q in (0,)])
    return L
def cabelo_solto(M, P):
    """o cabelo arrepia: mechas nas temporas e na nuca (so no Azul; os outros ja tem volume)"""
    if M.n != 'masculino': return []
    q = Topo(M); L = []; H = {'Head': 1.}; f = q.f; P.C['cab'] = ('35497C', '24315C', '7C88C8'); P.C['cab2'] = ('34363D', '1D2029', '4A4D58')
    if not hasattr(Pinta, 'p_cab'): Pinta.p_cab = lambda s, T: s.mat(T, 'cab', -.16); Pinta.p_cab2 = lambda s, T: s.mat(T, 'cab2', -.16)
    for s in (1, -1):
        for i, (a, y0, b, y1, e, w, c) in enumerate(((58, -52, 74, 6, 20, 24, 'cab2'), (74, -62, 92, -20, 34, 30, 'cab'), (92, -46, 112, 2, 32, 32, 'cab2'), (118, -44, 134, 16, 30, 34, 'cab2'), (142, -34, 154, 34, 26, 34, 'cab2'), (100, -78, 124, -46, 40, 34, 'cab'), (134, -78, 148, -24, 38, 46, 'cab'), (164, -74, 168, -4, 36, 52, 'cab'), (168, -26, 172, 48, 20, 32, 'cab2'))): S = lambda t, z: q.sup(s*(a+(b-a)*t), y0+(y1-y0)*t, z*f); L.append(tufo_(f'mec{i}{s}', [S(0, 2+5*(c == 'cab')), S(.4, 10+6*(c == 'cab')), S(.75, 8+e*.35+3*(c == 'cab')), S(1, e)], w*f, H, S(.4, 20)-S(.4, 0), c, .5))
    return L
def forma(M, P):
    L = cabelo_solto(M, P)+tunica(M, P)+juba(M, P)+braco_lobo(M, P)+maos_lobo(M, P)+perna_lobo(M, P)+fios(M, P); J = {}
    for f in (orelhas, cauda_, chamas): q, j = f(M, P); L += q; J.update(j)
    R = P.R; J['Ribbon1'] = ('Hips', R.f(0, 466, 13*R.r)); J['Ribbon2'] = ('Ribbon1', R.f(0, 466, 16*R.r)*[1, 1, 0]+[0, 0, R.Z(535)])
    c = braco_(M, 1.085, 52, 16*R.r); J['RightCord'] = ('RightLowerArm', c); J['LeftCord'] = ('LeftLowerArm', c*[-1, 1, 1]); return L, J
