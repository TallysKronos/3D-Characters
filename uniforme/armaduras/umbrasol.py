"""Set Umbrasol (966), pelo concept refs/umbrasol_*.png: elmo de lua crescente, peito com o eclipse, ombreiras de asa de morcego, saia em bicos com corda e laco, garras douradas.
A argila do Umbrasol tem a mesma escala da prancha do masculino (1 px = 1 px)."""
from oficio import *
COR = dict(pano=('54206A', '35123F', '713788'), elmo=('4C1B62', '300F42', '6E3486'), gola=('54206A', '35123F', '713788'), ouro=('FBC02D', 'C47F17', 'FFE480'), mag=('B5127F', '7E0A60', 'D6409F'), verm=('DE2146', '9C1231', 'F5607A'), juba=('CFA9EC', '9C70C6', 'EBD6FB'), forro=('421B56', '30133F', '54206A'), noite=('220A2E', '180621', '3A1650'), preto=('140E18', '0C080F', '2A2230'), claro=('FFE9A0', 'F3C95A', 'FFF6D0'))
class Pinta(Tinta):
    LISO = dict(roxo=('pano', -.05, .95), forro=('forro', -.05), juba=('juba', .02), verm=('verm', -.16, .93), mag=('mag', -.25), preto=('preto', -.6))
    def __init__(s, M): super().__init__(M, COR)
    def p_lua(s, T):                                     # crescente: por fora roxo, por dentro e na ponta ouro
        s.mat(T, 'elmo', -.12); d = abs(T.s-.5); k = np.where(d < .06+.62*T.t**1.1, 1., 0.); b, so, br = COR['ouro']; T.tinta(b, T.t*0-9, k); T.tinta(so, (T.n@norma([-.28, -.42, .86])+.10)*13, k); T.tinta(TINTA, abs(d-.06-.62*T.t**1.1)*70-.9, (d < .49)*1.)
    def p_gema(s, T): b, so, br = COR['claro']; T.tinta(COR['ouro'][0], T.t*0-9); T.tinta(COR['mag'][1], .06-T.t); T.tinta(COR['elmo'][0], (T.t-.40)*30); T.tinta(b, (.40-T.t)*30); T.tinta(so, np.where((T.s > .25) & (T.s < .5), (.40-T.t)*30, 9))
    def p_saia(s, T): s.mat(T, 'pano', -.35); T.tinta(COR['mag'][0], np.maximum(.60-T.t, T.t-1.1)*T.ext[1], (T.s < .46)*1.); T.tinta(COR['mag'][1], (.74-T.t)*T.ext[1], (T.s < .46)*(T.t > .60)*1.)
def _bordas(M): e = M.D['olho']['c'][1]; k = (e-M.D['rosto'][0][0])/97; return curva([0, 26, 55, 85, 118, 146, 180], [e-54*k, e-63*k, e-71*k, e-72*k, e-62*k, e-60*k, e-73*k]), curva([0, 10, 24, 44, 60, 70, 76, 82, 90, 115, 180], [e-29, e-34, e-38, e-38, e-30, e-6, e+20, e+44, e+44, e+32, e+22])
JUBA = tuple((a, l*.70, w*.86, ab, c) for a, l, w, ab, c in BR.JUBA)
def capacete(M, P):
    D = M.D; W = {'Head': 1.}; e0 = D['olho']['c'][1]; B = _bordas(M); c, b = B; A, th, f = concha(M, B); L = []; V, F, U = anel(A, fora=None); L.append(cola(Peca('elmo', 'elmo', 'uniforme', V, F, U, 1.5), W))
    for n, g, r in (('beira_c', c, 4.4), ('beira_b', b, 4.4)): C = np.array([f(a, float(g(abs(a))), ELMO-.4) for a in th]); L.append(aro(n, 'ouro', C, r*.85, r, fora_de(C), W, 7))
    L += losango('gema', 'gema', f(0, e0-50, ELMO+4), [0, -1, .16], UP, 32, 30, 16, W, .74)
    # lua: nasce na testa, abre para os lados e fecha em ponta por cima
    R = float(max(r[3] for r in D['rosto'])); yo = M.yy(np.mean([q[0] for q in D['orelha']])); p = lambda x, y, z: np.array([-x, yo+y, M.zy(e0+z)]); C = linha([p(R*.58, -44, -50), p(R+10, -20, -58), p(R+30, 4, -84), p(R+30, 14, -122), p(R+9, 10, -157), p(R-29, -4, -182)], 18); t = np.linspace(0, 1, 18); r = np.interp(t, [0, .2, .42, .65, .85, 1], [9, 19, 23, 17, 8.5, .5]); o = norma(C-p(0, 5, -100)); par(L, cano('lua', 'lua', C, r, r*.62, o, 10, W, 1.7))
    # placa da face: abre para tras em ponta
    s = lambda u, v, e: (lambda a, y0, y1: f(-a, y0+(y1-y0)*v, ELMO+e+15*u**1.6))(79+44*u, e0-4-40*u, e0+42-74*u**1.2); q = placa('face', 'roxo', s, 7, 5, 4., W, fundo=-13.); par(L, q); C = [s(0, v, 5) for v in (1, .5)]+[s(u, 0, 5) for u in np.linspace(0, 1, 7)]; par(L, cano('face_f', 'ouro', C, 4.2, 3.6, [-1, 0, 0], 6, W)); C = [s(u, 1, 3) for u in np.linspace(0, 1, 6)]; par(L, cano('face_b', 'roxo', C, 3., 3., [-1, 0, 0], 5, W)); return L+juba(M, f, b, JUBA)
def cabelo(M, m): return cabelo_do_elmo(M, m, concha(M, _bordas(M)))
def ombro(M):
    k = dict(masculino=1., feminino=.95, robusto=1.32)[M.n]; o = M.p('RightUpperArm'); return o, k, {'RightShoulder': .45, 'RightUpperArm': .55}
def peitoral(M, P):
    L = malha_tronco(M)+gola(M, P, 13, 27, 13.); g = M.g; yt, yb, y1 = M.yt, M.yb, M.yb1; h = yb-yt; W = M.w_tronco; Y = lambda y: yt+(y-278)/157*h; fx = float(M.tronco(Y(380), 90)[0])/63
    # eclipse
    c = Y(341); R = 47*g; rs = lambda q: R*(1. if round(q/(2*np.pi)*48) % 4 == 0 else .74 if round(q/(2*np.pi)*48) % 2 else .60); L += [disco(M, 'sol', 'ouro', 0, c, rs, 3.2, W, 48), disco(M, 'disco', 'preto', 0, c, lambda q: R*.46, 5., W, 20, fundo=2.)]
    # frisos do corpete e da cintura, frente e costas
    for i, (F, r) in enumerate((([(0, 411), (14, 393), (28, 379), (42, 380), (56, 386)], 3.8),)): F = [(x*fx, Y(y)) for x, y in F]; C = np.array([frente(M, -x, y, 2.) for x, y in F[::-1]]+[frente(M, x, y, 2.) for x, y in F[1:]]); L.append(cano(f'friso{i}', 'ouro', C, r*g, 3., UP, 6, W, 1.6))
    L.append(aro('friso_c', 'ouro', np.array([M.tronco(Y(428)+15*max(1-min(a, 360-a)/42, 0)+9*max(1-abs(a-180)/42, 0), a, 2.) for a in np.arange(30)*12.]), 4.4*g, 3.4, UP, W, 6)); q = [(0, 389), (20, 374), (44, 362), (58, 352)]; q = [(x*fx, Y(y)) for x, y in q]; L.append(cano('ypsilon', 'ouro', np.array([frente(M, -x, y, 2., True) for x, y in q[::-1]]+[frente(M, x, y, 2., True) for x, y in q[1:]]), 3.6*g, 3., UP, 6, W, 1.6)); L.append(cano('haste', 'ouro', np.array([frente(M, 0, Y(y), 2., True) for y in (387, 402, 418, 434)]), 3.6*g, 3., [1, 0, 0], 6, W, 1.6)); L += losango('selo', 'gema', frente(M, 0, Y(333), 1.5, True), [0, 1, .02], UP, 30*g, 30*g, 18*g, W, .72)
    for x in (30, 40): par(L, cano(f'costura{x}', 'ouro', np.array([frente(M, -x*fx*(1-.10*v), Y(386+39*v), 1.) for v in (0, .33, .66, 1)]), 1.7, 1.7, [1, 0, 0], 5, W, 2.)) if x == 30 else 0
    l = Luva(M); T = lambda t, e: np.array([M.braco(t, a, e) for a in np.arange(14)*360/14]); par(L, aro('aro_braco', 'ouro', T(.34, 2.4), 6.4*g**.5, 5*g**.5, norma(l.J[1]-l.J[0]), l.W)); L += punho(M)
    # asas
    o, k, WO = ombro(M); q = lambda x, y, z: o+np.array([x, y, z])*k; ap = q(-27, 0, 52); pts = [q(23, -38, 2), q(-10, -49, -28), q(-54, -36, -45), q(-104, 0, -44), q(-54, 38, -45), q(-10, 48, -28), q(23, 38, 2)]; a, R, B = asa('asa', 'mag', 'ouro', ap, pts, q(-22, 0, -30), WO, 5.4*k**.5, 15*k, .30, 9*k**.5); par(L, a); C = np.array([q(23, -38, 2), q(25, -22, 25), q(22, 0, 34), q(25, 22, 25), q(23, 38, 2)]); par(L, cano('asa_i', 'ouro', linha(C, 9), 4.6, 4.6, [1, 0, 0], 6, WO)); par(L, leque('asa_t', 'roxo', [np.linspace(ap, x, 5) for x in linha(C, 7)], lambda K: K-q(-22, 0, -30), WO, 0., 4, 2)[0]); return L
def calca(M, P):
    D = M.D; g = M.g; L = pernas(M); T = T_(M); yb, y1 = M.yb, M.yb1; ye = max(t[0] for t in D['saia']); hs = (ye-y1)/110; W = lambda V: w_saia(M, V); y0 = yb+16
    # saia em bicos: um continuo por lado, do pano da frente ate o meio das costas
    N = [(17, 34), (72, 134), (100, 92), (126, 130), (153, 78), (180, 122)]; an = np.array([17, 27, 40, 56, 72, 81, 90, 100, 109, 117, 126, 135, 144, 153, 162, 171, 180.]); bx = lambda a: y1+hs*float(np.interp(a, *zip(*N))); at = lambda u: float(np.interp(u, np.linspace(0, 1, 17), an)); s = lambda u, v, e: (lambda a: T(y0*(1-v)+bx(a)*v, a, 5+e+5*v))(at(u))
    q = [verso('saia_v', 'forro', s, 17, 6, W, -2.5), placa('saia', 'saia', s, 17, 6, 3., W, fundo=0., dens=1.5)]; C = np.array([s(u, 1, 3.4) for u in np.linspace(0, 1, 17)]); q.append(cano('saia_f', 'ouro', C, 4.4*g, 3.8, norma((C-[0, M.yy(D['ym']), 0])*[1, 1, 0]), 6, W, 1.6)); C = np.array([T(y0+(bx(153)-y0)*v, 159-6*v, 9+5*v) for v in np.linspace(.08, 1, 6)]); q.append(cano('saia_l', 'ouro', C, 3.8*g, 3., [1, 0, 0], 6, W, 1.6)); [par(L, x) for x in q]
    # pano da frente, com bico, friso e losango
    bi = lambda x: 1-.30*abs(x); p, sp, wf = pano(M, 'tapa', 'teal', 27*g, y0, y1+136*hs, bi, 11., .66, tv='forro'); L += p; C = np.array([sp(0, v, 3.4) for v in (.05, .35, .7, 1)]+[sp(u, 1, 3.4) for u in (.25, .5, .75)]+[sp(1, v, 3.4) for v in (1, .7, .35, .05)]); L.append(cano('tapa_f', 'ouro', C, 4.2*g, 3.4, FR, 6, wf, 1.6)); L += losango('selo', 'gema', sp(.5, .70, 5.5), [0, -1, 0], UP, 25*g, 25*g, 12*g, wf, .72)
    # corda e laco
    a = np.arange(41)*9.; L.append(tranca('corda', 'verm', np.array([T(yb+15, x, 7.) for x in a]), 9.5, W, 22, 1.4, 7)); no = T(yb+16, 0, 20.); L.append(torno('no', 'verm', no+[0, 5, 0], FR, UP, [(-5, 8), (0, 13), (6, 13), (11, 8), (13, 2)], w_frente(M, 30), 10))
    for s_ in (1, -1): x = G(np.arange(12)*30.); u = norma(np.array([s_*.80, 0, -.60])); v = np.array([s_*.60, 0, .80]); C = [no+u*(27-24*np.cos(z))*g+v*12*np.sin(z)*g+FR*3 for z in x]; L.append(cano(f'laco{s_}', 'verm', C, 5.4, 5.4, FR, 7, w_frente(M, 30), 1.6, volta=True)); C = linha([no, no+np.array([s_*9, -3, -26]), no+np.array([s_*15, -1, -62*hs])], 8); L.append(tranca(f'ponta{s_}', 'verm', C, 5.6, w_frente(M, 30), 3, 1.5, 6))
    # losango na coxa
    yp = D['perna'][0][0]; yk = D['juntas']['joelho'][1]; yc = yp+(yk-yp)*.38; c = M.perna(yc, 276, 2.); par(L, losango('coxa', 'gema', c, M.perna(yc, 276, 9.)-M.perna(yc, 276, 0.), UP, 47*g, 47*g, 21*g, M.w_perna, .74)); return L
def luvas(M, P):
    l = Luva(M); g = M.g**.5; L = []; par(L, l.mao('roxo')); par(L, l.tubo('teal', .06, 4.5)); par(L, l.aro('boca', 'ouro', .06, 7.5*g, 6*g, 4.2)); par(L, l.aro('meio', 'ouro', .56, 6.6*g, 5.4*g)); par(L, l.aro_m('punho', 'ouro', 0, 7*g, 5.6*g)); par(L, garras_mao(l, 'ouro')); return L
def botas(M, P):
    b = Bota(M); g = M.g**.5; L = []; yk = M.D['juntas']['joelho'][1]; dy = lambda a: 26*max(np.cos(G(a)), 0)**5-4*np.sin(G(a))**2; y0 = yk+24; yn = b.yf-22; par(L, b.pe('roxo', 'noite')); par(L, b.cano('teal', [(y0, 4.), (y0+45, 3.4), (b.y0+6, 3.6), (b.y0+36, 3.6), (yn, 3.4)], dy)); par(L, b.aro('boca', 'ouro', y0, 6.4*g, 5*g, 4.4, dy))
    for i, y in enumerate((yn-6, yn+9)): par(L, b.aro(f'corda{i}', 'verm', y, 8., 7., 4.))
    for i, d in enumerate((-.66, .0, .66)):
        x = d*b.w; z = 8*abs(d); c = b.pt(x, b.f+22+z, b.so-17); e = norma(b.pt(x, b.f-20, b.so-15)-c); par(L, torno(f'dedo{i}', 'roxo', c, e, UP, [(-20, 9), (-10, 14), (4, 14.5), (14, 11), (20, 5)], M.c.peso_pe, 9)); par(L, b.garra(f'garra{i}', 'ouro', x, [(b.f+13+z, b.so-20), (b.f-3+z, b.so-21), (b.f-19+z, b.so-13), (b.f-29+z, b.so-1)], 9.))
    return L
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
