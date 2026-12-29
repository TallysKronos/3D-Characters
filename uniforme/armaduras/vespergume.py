"""Set Vespergume, pela prancha refs/dobracula-e-companhia/08-*: elmo de dois chifres em tres cores com barbatanas de osso, casaca de abas em farrapo, jabo claro de botao vermelho, asas de pipa com fitas e botas de bico."""
from dobra import *
COR = dict(pano=('541C3C', '361026', '86406A'), elmo=('541C3C', '361026', '8E4470'), verm=('DE1A3A', '9E1028', 'FF6078'), creme=('FFE9CE', 'DFBE9C', 'FFFAF0'), ouro=('FFE9CE', 'DFBE9C', 'FFFAF0'), gola=('541C3C', '361026', '86406A'), sola=('FFE9CE', 'DFBE9C', 'FFFAF0'), noite=('2A0C1E', '1A0612', '541C3C'))
class Pinta(Dobra):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'elmo', -.14)
    def p_camisa(s, T):
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1); s.forma(T, sdf(B, [(14, 292), (48, 310), (40, 352), (24, 412), (12, 412), (18, 350)]), 'verm', fr); s.tira(T, B, [(48, 310), (41, 352), (24, 412), (18, 440)], 1.7, 'creme', fr); s.risco(T, A[:, 0], 'pano', 0, .8, fr*(B[:, 1] > 360)); s.tira(T, B, [(52, 330), (30, 368), (0, 400)], .1, 'pano', 1-fr); s.tira(T, B, [(40, 296), (20, 330), (0, 352)], 2.4, 'creme', 1-fr)
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T): s.mat(T, 'pano', -.22); a, y = s.na_perna(T); s.risco(T, (a+6)*.6, 'pano', 0, .8)
    def p_bota(s, T): s.mat(T, 'pano', -.2); a, y = s.na_perna(T); A = np.stack([a*.6, y], 1); s.forma(T, sdf(A, [(-46, 750), (-24, 770), (-20, 810), (-32, 866), (-40, 810)]), 'verm'); s.forma(T, sdf(A, [(46, 750), (24, 770), (20, 810), (32, 866), (40, 810)]), 'verm')
    def p_pe(s, T): s.mat(T, 'pano', -.2)
    def p_braco(s, T): s.mat(T, 'pano', -.2)
MATERIAIS = ('elmo:casco chifre:casco tronco:tronco manga:manga gola:couro bacia:tecido perna:calca saia:tecido jabo:tecido vela:seda fita:seda ombro:casco mao:couro cano:casco pe:casco bico:casco', 'ouro:osso creme:osso verm:casco noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 10, 24, 38, 50, 60, 70, 84, 100, 130, 180], [e-40*k, e-50*k, e-58*k, e-58*k, e-50*k, e-42*k, e-34*k, e-20*k, e-2*k, e+12*k, e+16*k])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=34, feminino=14, robusto=26)[M.n], 0., 74)
def capacete(M, P):
    q = Topo(M); f = q.f; W = {'Head': 1.}; L = capacho(M, P, _B(M), ('creme', 4.4))[0]; b = _B(M)[1]; bb = lambda a: (float(b(abs(a)))-q.e)/q.k; s_ = q.sup; z0 = q(0, -78)[2]; H = (q(0, -200)[2]-z0)
    for s in (1, -1):
        L += piram(f'testa{s}', 'creme', lambda a, y, z, s=s: s_(a*s, y, z), [(0, bb(0)+5), (14, bb(14)-2), (40, bb(40)-2), (20, bb(20)-10), (7, bb(7)-22), (0, bb(0)-26)], ELMO+2.5*f, 4*f, W, (9, bb(9)-9), 2, None, fundo=3., fr=np.array([s*.3, -1, .3]))
        def ch(T, g, s=s): t = (T.P[:, 2]-z0)/H; x = (T.P[:, 0]-q.c[0])*s/f; P.mat(T, 'elmo', -.2); P.forma(T, np.maximum((.30-t)*110+(x-44)*.9, (t-.62)*110+(x-52)*1.0), 'creme'); P.forma(T, (.60-t)*110-(x-52)*1.0, 'verm')
        ponto(P, f'chifre{s}', ch); L.append(quilha(f'chifre{s}', f'chifre{s}', [q(24*s, -70, -22), q(40*s, -100, -14), q(54*s, -134, 4), q(60*s, -168, 32), q(56*s, -204, 72)], 46*f, 25*f, W, (.35*s, -1, .35), (.95, 1., .84, .50, .03), 13, 10, 1.8))
        for i, (C, w) in enumerate((([(52, -30, -14), (62, -40, 2), (74, -58, 18), (84, -80, 32)], 24), ([(52, -12, -14), (66, -16, 6), (82, -28, 24), (96, -44, 40)], 26), ([(52, 6, -16), (66, 8, 4), (80, 4, 22), (94, -6, 38)], 24), ([(50, 20, -20), (60, 28, -4), (70, 30, 12), (80, 26, 26)], 20))): L.append(quilha(f'barba{i}{s}', 'creme', [q(x*s, y, d) for x, y, d in C], w*f, 7*f, W, (.8*s, -.6, 0), (.8, 1., .8, .5, .03), 7, 7))
    rosto_(M, L, q, 'creme', [(64, -32), (78, -34), (86, -10), (84, 16), (74, 40), (62, 46), (66, 22), (66, -4)], 5.); return L
def peitoral(M, P):
    L = tronco_(M, P, (17, 32, 14.)); R = P.R; r = R.r; ch = {'Chest': 1.}; o = Ombro(M); k = o.k; T3 = no_tronco(P); wo = w_ombro(M)
    # jabo: leque de pregas e o botao
    pg = lambda T, g: (P.mat(T, 'creme', -.24), T.tinta(COR['creme'][1], g['x']), T.tinta(TINTA, g['d']-1.2)); c = T3(0, 302, 15)
    for i, (x, y, w) in enumerate(((-34, 356, 26), (34, 356, 26), (-19, 378, 26), (19, 378, 26), (0, 392, 28))): L += petala(P, f'jabo{i}', [c, T3(x*.35, 302+(y-302)*.35, 14+i*.6), T3(x*.72, 302+(y-302)*.7, 13+i*.6), T3(x, y, 9+i*.6)], w*r, FR, ch, pg, (.25, .75, 1., .95, .10), -.10, 7, 5)
    L.append(torno('botao_o', 'creme', c+FR*2, FR, UP, [(-4*r, 13*r), (3*r, 13*r), (5*r, 10*r)], ch, 14, tampa=False)); L.append(ovo('botao', 'verm', c+FR*6*r, 9.6*r, 6*r, 9.6*r, ch, 11))
    # ombreiras: petala escura de beira clara e o osso curvo por cima
    X = abs(o.o[0])
    for i, a in enumerate((2, 54, -50)): b0 = np.array([-X*.60, o.o[1]-np.sin(G(a))*21*r, o.o[2]+17*r]); m2 = M.braco(.24, a, 9*r); par(L, petala(P, f'ombro{i}', [b0, M.braco(.04, a, 10*r), m2, M.braco(.46, a, 18*r)], 58*r, m2-M.braco(.26, a+180, 0), o.W, bordo(P, 'pano', 'creme', 4.), (.6, .98, 1., .78, .04), .2, 7, 5, 'pano'))
    for s in (1, -1):
        for i, (C, w) in enumerate((([(16, 298, 17), (36, 290, 21), (58, 290, 24), (76, 300, 26)], 7.), ([(30, 306, 15), (46, 302, 20), (64, 308, 22), (78, 322, 20)], 5.6))): L.append(chifre(f'osso{i}{s}', 'creme', [T3(x*s, y, z) for x, y, z in C], w*r, wo, (.4, .9, 1., .8, .05), 10, 8))
    # asas de pipa: tres pontas, pano claro, varas de osso, cordao vermelho
    y = R.f(0, 330, 0, True)[1]; kk = r**.8; q = lambda x, yy, d: np.array([-x*kk, y+d*kk, R.Z(300)+(300-yy)*kk]); a, p1, p2, p3, a2 = q(48, 300, -4), q(108, 88, 44), q(154, 216, 48), q(122, 412, 40), q(56, 326, 0)
    ve = lambda T, g: (P.mat(T, 'creme', -.24), T.tinta(COR['creme'][1], abs(g['u']-.5+.12*np.sin(g['v']*3))*2*g['h']-1.), P.forma(T, g['fim']-0, 'creme', None, 0))
    par(L, vela(P, 'vela_a', p1, p2, a*.4+p2*.6, a, ch, ve, 8*kk, (0, -1, 0), None, 7, 7)); par(L, vela(P, 'vela_b', a, p2, p3, a2, ch, ve, 8*kk, (0, -1, 0), None, 7, 7))
    vr = lambda nm, A, w, t='creme': par(L, corda_(nm, t, A, w*kk, ch, 8, 7)); vr('vara_a', [a, (a+p1)/2+FR*4, p1], 6.4); vr('vara_b', [a, (a+p2)/2+FR*4, p2], 5.6); vr('vara_c', [a2, (a2+p3)/2+FR*3, p3], 4.6); vr('vara_d', [p1, p1*.5+p2*.5+np.array([-4, 0, 0])*kk, p2], 3.2, 'verm'); vr('vara_e', [p2, p2*.5+p3*.5+np.array([5, 0, 0])*kk, p3], 3.2, 'verm')
    for i, p in enumerate((p1, p2, p3)): e = norma(p-a); par(L, [bola(f'conta{i}', 'creme', p+e*7*kk, (9.5 if i == 0 else 7.6)*kk, ch, 10), no_(f'no{i}', 'verm', p-e*3*kk, e, 7.4*kk, 5*kk, ch, 9)])
    par(L, [no_('no_r', 'verm', a*.86+p1*.14, p1-a, 8*kk, 5*kk, ch, 9), no_('no_s', 'verm', a*.82+p2*.18, p2-a, 8*kk, 5*kk, ch, 9), chifre('vela_p', 'verm', [p3, p3-UP*26*kk, p3-UP*58*kk+np.array([4, 0, 0])], 4.6*kk, ch, (1., .8, .05), 6, 6)])
    fv = lambda T, g: (P.mat(T, 'verm', -.24), T.tinta(COR['verm'][1], (abs(np.mod(g['v']*2.2+.2, 1)-.5)-.16)*g['L']*.4), T.tinta(TINTA, g['lado']-1.2))
    par(L, fitaf(P, 'fita_a', [p1, q(150, 128, 52), q(176, 200, 56), q(172, 290, 50), q(196, 380, 56), q(186, 470, 52)], 21*kk, ch, fv, (0, 30, -30, 40, -10), nv=22, perfil=(.4, .9, 1., 1., .8, .04))); par(L, fitaf(P, 'fita_b', [p1, q(136, 140, 56), q(140, 190, 60), q(150, 238, 62)], 13*kk, ch, fv, (0, 20, -20), nv=12, perfil=(.4, 1., .8, .04)))
    return L+punho(M, 'pano', None)
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); L = pernas(M, 'perna'); WF = w_frente(M, 60); S = Cone(M, P, [(430, 3, 3), (500, 14, 9), (600, 44, 22), (720, 74, 36), (850, 96, 50)])
    def rasgo(c, borda=None):
        """barra em tres dentes"""
        return lambda T, g: (P.mat(T, c, -.24), T.tinta(P.C[c][1], abs(np.mod(g['u']*2, 1)-.5)*g['h']-.9), T.tinta(TINTA, g['d']-1.3), borda and P.forma(T, g['lado']-3, borda))
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; g4 = lambda nome, a0, a1, a2, y0, y1, e0, e1, pt, nv=8, tr='pano', gd=.5: par(L, gomo(M, P, S, nome+f, *([vi(a1), vi(a0)] if ft else [a0, a1]), vi(a2), y0, y1, e0, e1, W, pt, 6, nv, tr, gd))
        # camada de baixo, escura e comprida; por cima, a vermelha
        g4('saia_a', 70, 98, 92, 470, 836, -2, 0, rasgo('pano'), 11, 'noite'); g4('saia_b', 50, 84, 74, 470, 760, 1, 2, rasgo('pano'), 10, 'noite'); ft and g4('saia_c', 20, 56, 42, 470, 800, -1, 1, rasgo('pano'), 10, 'noite'); ft and g4('saia_d', 0, 30, 14, 470, 740, 3, 4, rasgo('pano'), 9, 'noite')
        g4('saia_e', 62, 96, 90, 462, 690, 5, 9, rasgo('verm'), 9); g4('saia_f', 40, 78, 66, 460, 650 if not ft else 700, 8, 12, rasgo('verm'), 9); g4('saia_g', 30 if not ft else 8, 66 if not ft else 48, 48 if not ft else 30, 456, 566 if not ft else 640, 12, 15, rasgo('verm'), 8); g4('saia_h', 62, 95, 82, 452, 556, 15, 19, rasgo('verm'), 7)
    # bico do colete e os cordoes cruzados
    par(L, painel(M, P, S, 'saia_j', [(-30, 452), (-26, 490), (-15.4, 536)], [(-1, 452), (-2, 490), (-14.6, 536)], 9, WF, bordo(P, 'pano', 'creme', 4.), 5, 6)); L += painel(M, P, S, 'saia_k', [(-7, 452), (-6, 486), (-.4, 520)], [(7, 452), (6, 486), (.4, 520)], 11, WF, liso(P, 'creme'), 4, 5)
    for s in (1, -1): L.append(corda_(f'cruz{s}', 'creme', [S(y, a*s, z*r) for a, y, z in ((-24, 432, 9), (0, 448, 11), (22, 462, 12))], 3.4*r, W, 8))
    C = np.array([S(452, a, 9*r) for a in np.arange(24, 337, 16)]); L.append(cano('cinta', 'creme', C, 4*r, 4*r, UP, 7, W, 1.5)); par(L, perna_ate(M, P, 'pano', 812, 880)); return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'pano', 'braco', .04, 4., 3.4); par(L, l.aro('boca', 'creme', .06, 4.6*g, 4*g, 5.)); par(L, l.aro_m('punho', 'creme', -3, 7.5*g, 5.6*g, 4.)); d = l.dw; o = norma(l.pt(.5, 0, 9)-l.pt(.5, 180, 9)); s = np.cross(d, o); b = lambda k, h: l.pt(max(k, 0), 0, 3)+o*h*g-d*max(-k, 0)*100*g
    for i, (A, w) in enumerate((([(.82, 2), (.50, 10), (.16, 17), (-.36, 34)], 34), ([(.96, 2), (.80, 12), (.62, 21), (.42, 34)], 24))): par(L, quilha(f'osso{i}', 'creme', [b(*p) for p in A], w*g, 11*g, l.W, s, (.55, 1., .85, .5, .03), 9))
    par(L, lamina_braco(P, l, 'osso_c', 0, [(.70, 7*g), (.88, 9*g), (1., 10*g), (1.0, 10.1*g)][:3], 26*g, l.W, liso(P, 'creme'), (.05, .8, 1.), 5, .2)); return L
def botas(M, P):
    dy = lambda a: -20*max(np.cos(G(a)), 0)**6; b, L, y0, yn = bota_(M, P, 748, 'sola', 1.6, 9, ((0, 6.), (.12, 5.6), (.4, 4.), (.8, 3.), (1., 4.)), dy, bico=16); r = P.R.r; WL = M.w_perna; yb = P.R.Y
    for i, (a, da, y1, y2, w, e) in enumerate(((0, 0, 772, 704, 40, 8), (42, 6, 766, 724, 34, 13), (-42, -6, 766, 724, 34, 13), (92, 8, 764, 730, 44, 13), (-92, -8, 764, 730, 44, 13), (144, 6, 764, 734, 44, 11), (-144, -6, 764, 734, 44, 11))): C = [M.perna(yb(y1+(y2-y1)*t), a+da*t, (6+e*t**1.4)*r) for t in (0, .33, .66, 1.)]; par(L, petala(P, f'osso{i}', C, w*r, C[1]-M.perna(yb(y1), a+180, 0), WL, liso(P, 'creme'), (.9, 1., .76, .4, .04), .26, 6, 5))
    par(L, chifre('osso_v', 'creme', [M.perna(yb(y), 0, z*r) for y, z in ((764, 9), (786, 8), (812, 7), (842, 5))], 7*r, WL, (1., .8, .5, .05), 8, 7)); par(L, b.aro('torn', 'creme', yn-14*r, 6.6*r, 5*r, 5.4*r))
    for i, (a, y1, y2, w, e) in enumerate(((0, 916, 852, 32, 9), (74, 910, 854, 32, 20), (-74, 910, 854, 32, 20), (180, 910, 862, 36, 14))): C = [M.perna(yb(y1+(y2-y1)*t), a, (6+e*t**1.4)*r) for t in (0, .33, .66, 1.)]; par(L, petala(P, f'osst{i}', C, w*r, C[1]-M.perna(yb(y1), a+180, 0), WL, liso(P, 'creme'), (.9, 1., .72, .4, .04), .26, 6, 5))
    # bico vermelho pontudo com friso claro
    w0 = M.c.peso_pe(np.array([b.pt(0, b.f+14, b.so-30)]))[0]; A = [[b.pt(np.sin(G(a))*w*r, b.f+p*r, b.so-9*r-max(np.cos(G(a)), -.02)*h*r) for a in np.arange(0, 360, 24)] for p, w, h in ((58, 33, 46), (36, 34, 41), (12, 29, 31), (-10, 18, 19), (-27, 7, 9), (-33, 1.5, 3))]; par(L, aneis('bico', 'verm', A, w0, 1.8)); X = np.array([b.pt(x*r, b.f+p*r, b.so-h*r) for x, p, h in ((-35, 74, 12), (-33, 62, 34), (-18, 48, 50), (0, 38, 47), (18, 48, 50), (33, 62, 34), (35, 74, 12))]); par(L, corda_('bico_f', 'creme', X, 5*r, w0, 15, 7)); return L
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
