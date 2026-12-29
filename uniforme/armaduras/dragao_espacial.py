"""Set Dragao Espacial, pela prancha refs/dobracula-e-companhia/02-*: elmo branco de dois chifres compridos para tras, couraca azul com turbinas verdes e cristal, ombreiras em cupula, mochila com dois propulsores, laminas nos bracos e botas com discos."""
from dobra import *
COR = dict(pano=('2C3466', '1C2148', '4C5898'), elmo=('F4F5FC', 'BFC5E6', 'FFFFFF'), branco=('F4F5FC', 'BFC5E6', 'FFFFFF'), gola=('F4F5FC', 'BFC5E6', 'FFFFFF'), azul=('1C4FE0', '1233A4', '6E9CFF'), verde=('AEF01C', '76B80E', 'E2FF8C'), ouro=('AEF01C', '76B80E', 'E2FF8C'), folha=('4E9E14', '2F6A0C', 'AEF01C'), ciano=('56E4F6', '1FA4CC', 'D8FCFF'), gema=('56E4F6', '1FA4CC', 'D8FCFF'), sola=('2C3466', '1C2148', '4C5898'), noite=('181D40', '0F1230', '2C3466'))
class Pinta(Dobra):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T):
        s.mat(T, 'elmo', -.14); a, y = s.az(T); x = abs(T.P[:, 0]-s.M.cab.X0); z = T.P[:, 2]-centro(s.M)[2]; d = T.P[:, 1]-centro(s.M)[1]; s.forma(T, np.maximum(x-10-.18*(d+60), 28-z), 'azul'); s.risco(T, np.maximum(abs(a)-0, 0)*0+y-14, 'branco', 0, .8, (abs(a) > 100)*1.); s.risco(T, (abs(a)-128)*.8, 'branco', 0, .8, (y > -60)*1.)
    def p_camisa(s, T):
        """macacao branco de recortes, com faixas azul-marinho"""
        s.mat(T, 'branco', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1); s.forma(T, sdf(B, [(24, 370), (36, 356), (30, 420), (26, 470), (12, 470), (16, 410)]), 'pano', fr); s.forma(T, 62-B[:, 0], 'pano', (B[:, 1] < 372)*1.); s.tira(T, B, [(62, 384), (34, 396)], .1, 'branco', fr); s.forma(T, sdf(B, [(0, 372), (9, 392), (7, 470), (0, 470)]), 'branco', fr, .9)
        s.forma(T, sdf(B, [(26, 330), (44, 330), (36, 400), (30, 470), (16, 470), (20, 400)]), 'pano', 1-fr)
    def p_manga(s, T): s.mat(T, 'branco', -.22); k, a = s.no_braco(T); s.forma(T, np.maximum(.66-k, k-1.16)*100, 'pano'); s.risco(T, (k-.90)*100, 'pano', 0, .9); s.forma(T, (k-.10)*100, 'pano')
    def p_perna(s, T):
        s.mat(T, 'branco', -.22); a, y = s.na_perna(T); A = np.stack([a*.6, y], 1); s.forma(T, sdf(A, [(-44, 470), (-24, 500), (-22, 560), (-34, 622), (-50, 560)]), 'pano'); s.forma(T, sdf(A, [(58, 470), (70, 560), (56, 640), (46, 560)]), 'pano'); s.forma(T, np.maximum(664-y, y-712), 'pano'); s.tira(T, A, [(-34, 622), (-8, 590), (26, 640), (46, 560)], .1, 'branco'); s.risco(T, y-644+10*np.cos(G(a)), 'branco', 0, .9)
    def p_bota(s, T): s.mat(T, 'azul', -.2); a, y = s.na_perna(T); s.forma(T, 116-abs(a), 'branco'); s.risco(T, y-846, 'pano', 0, .9)
    def p_pe(s, T): s.mat(T, 'pano', -.2); X, Y, H, L = s.pe_xy(T); s.forma(T, np.maximum(abs(X)-22, Y-.78*L), 'azul'); s.forma(T, np.maximum(Y-.40*L+abs(X)*.0, .10*L-Y+H*0-6), 'branco'); s.forma(T, np.maximum(Y-.27*L, 11-H), 'azul'); s.forma(T, .74*L-Y, 'branco')
    def p_braco(s, T): s.mat(T, 'branco', -.2); k, a = s.no_braco(T); s.risco(T, (k-1.62)*100, 'branco', 0, .9)
    def p_punho(s, T): s.mat(T, 'pano', -.2)
MATERIAIS = ('elmo:casco testa:metal chifre:laca azul:laca face:laca aleta:laca tronco:tronco manga:manga gola:couro bacia:laca perna:laca peito:casco ombro:casco foguete:casco cinto:couro aba:metal greva:metal joelho:metal mao:couro tubo:metal cano:metal pe:couro lamina:metal', 'verde:laca ouro:laca folha:laca azul:laca branco:laca gema:gema noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 12, 28, 42, 54, 64, 74, 86, 100, 130, 180], [e-40*k, e-48*k, e-56*k, e-58*k, e-54*k, e-44*k, e-30*k, e-10*k, e+6*k, e+14*k, e+16*k])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=34, feminino=14, robusto=26)[M.n], 0., 96)
def turbina(P, L, nome, c, fr, r, W, pas=9):
    """anel verde com as pas escuras no fundo"""
    q, f, _, _ = plano(c, fr, UP); L.append(torno(nome, 'verde', c, fr, UP, [(-6*r/22, r*1.0), (4*r/22, r), (7*r/22, r*.90), (6*r/22, r*.72), (0, r*.66)], W, 18, dens=2., tampa=False))
    def g(T, _): v = T.P-np.asarray(c); la = np.cross(UP, f); u_ = np.cross(f, la); x, y = v@la, v@u_; a = np.degrees(np.arctan2(y, x)); h = np.hypot(x, y); P.mat(T, 'folha', -.9); T.tinta(COR['pano'][1], (abs(np.mod(a/360*pas+h/r*.35, 1)-.5)-.26)*h*4/pas*1.5); T.tinta(COR['pano'][1], h-.17*r); T.tinta(COR['verde'][0], h-.10*r)
    ponto(P, nome+'_f', g); L.append(torno(nome+'_f', nome+'_f', c, fr, UP, [(-3*r/22, r*.8), (1.*r/22, r*.70), (2*r/22, r*.3), (2.4*r/22, .6)], W, 18, dens=2.2))
def capacete(M, P):
    q = Topo(M); f = q.f; W = {'Head': 1.}; L = capacho(M, P, _B(M), ('branco', 3.))[0]; b = _B(M)[1]; s_ = lambda a, dy, z: q.sup(a, dy, z); bb = lambda a: (float(b(abs(a)))-q.e)/q.k
    # testeira em V: duas laminas grossas que viram os chifres
    for s in (1, -1):
        C = [(0, bb(0)+7), (13, bb(12)-1), (30, bb(28)-1), (48, bb(48)), (62, bb(62)-2), (56, bb(54)-14), (40, bb(40)-17), (22, bb(22)-22), (8, bb(8)-28), (0, bb(0)-22)]; L += piram(f'testa{s}', 'branco', lambda a, y, z, s=s: s_(a*s, y, z), C, ELMO+5*f, 7*f, W, (26, bb(26)-10), 2, None, fundo=3., fr=np.array([s*.5, -1, .3]))
        L.append(chifre(f'chifre{s}', 'branco', [q(9*s, -56, -52), q(32*s, -78, -48), q(56*s, -112, -28), q(71*s, -154, 16), q(76*s, -190, 76), q(74*s, -210, 126)], 15*f, W, (.72, 1.05, 1., .82, .55, .28, .03), 16, 9, 1.5)); L.append(chifre(f'azul{s}', 'azul', [q(10*s, -74, -40), q(24*s, -90, -28), q(34*s, -100, -4)], 8*f, W, (.5, 1., .8, .05), 7, 7))
    C = [(60, -30), (74, -34), (90, -18), (92, 14), (82, 40), (66, 58), (60, 40), (66, 14), (62, -8)]; rosto_(M, L, q, 'branco', C, 6.)
    disco_orelha(M, L, q, ([(-10, 23), (5, 24), (9, 22), (10, 18), (5, 15)], [(3, 16), (6, 14), (6.4, 6), (6.6, .6)]), ('verde', 'folha'), 54, -2, 5)
    for i, (C, w) in enumerate((([(46, -44, 26), (58, -58, 44), (68, -78, 66), (76, -98, 92)], 34), ([(48, -20, 28), (60, -28, 48), (68, -42, 70), (74, -58, 90)], 30))): dois(M, L, petala(P, f'aleta{i}', [q(*p) for p in C], w*f, [1, -.2, .2], W, liso(P, 'branco'), (.8, 1., .84, .5, .04), .2, 7, 5))
    an = np.linspace(-58, 58, 15); V, F, U = anel(np.array([[s_(a, dy, z) for dy, z in ((bb(a)+1, 5), (bb(a)+1, 8.5), (bb(a)+9, 8), (bb(a)+9, 5))] for a in an]), tampa0=True, tampa1=True); L.append(cola(Peca('visor', 'ciano', 'uniforme', V, F, U, 1.8), W)); return L
def peitoral(M, P):
    L = tronco_(M, P, (15, 30, 14.), False); R = P.R; r = R.r; ch = {'Chest': 1.}; o = Ombro(M); k = o.k; T3 = no_tronco(P); FT = np.array([0, -1., 0])
    L += piram('peito', 'azul', T3, [(-17, 288), (0, 306), (17, 288), (56, 290), (62, 318), (50, 344), (24, 372), (0, 404), (-24, 372), (-50, 344), (-62, 318), (-56, 290)], 7., 9., M.w_tronco, (0, 334), 2, 'azul', 3*r, fr=FT)
    for s in (1, -1): turbina(P, L, f'turbina{s}', T3(s*35, 322, 13), [s*.24, -1, .06], 20*r, ch); L.append(corda_(f'ombro_t{s}', 'branco', [T3(s*17, 286, 9), T3(s*24, 292, 13), T3(s*30, 298, 15)], 4*r, ch, 5, 7)); placa_t(M, P, L, 'costela', 'branco', [(30, 376), (56, 362), (54, 392), (22, 400)], 3., 3., None, None) if s > 0 else None
    L.append(cristal('gema', 'gema', T3(0, 338, 17), UP, [1, 0, 0], 23*r, -23*r, 13*r, 7*r, ch))
    # ombreiras em cupula com aba
    d = norma(np.array([-.42, .0, .92])); c = o(10, 0, 0); X = [torno('ombro', 'azul', c, d, FR, [(-9*k, 57*k), (-4*k, 60*k), (3*k, 56*k), (14*k, 46*k), (25*k, 31*k), (32*k, 15*k), (34*k, 1)], o.W, 18, 1.16)]; u = norma(FR-d*(FR@d)); v = np.cross(u, d); X.append(torno('ombro_d', 'pano', c, d, FR, [(-14*k, 38*k), (-10*k, 57*k), (-8*k, 57*k)], o.W, 18, 1.16, tampa=False)); par(L, X); m2 = M.braco(.40, 4, 7*r); par(L, petala(P, 'braco_v', [M.braco(.20, 4, 7*r), M.braco(.32, 4, 8*r), M.braco(.44, 4, 9*r), M.braco(.58, 4, 7*r)], 30*r, m2-M.braco(.40, 184, 0), o.W, bordo(P, 'folha', 'verde', 4.), (.6, 1., .8, .05), .2, 6, 5))
    # mochila: dois propulsores e a barbatana
    y = R.f(0, 340, 0, True)[1]; q = lambda x, yy, dd: np.array([-x*k, y+dd*k, R.Z(300)+(300-yy)*k]); a, b = q(27, 384, 24), q(82, 262, 70); e = norma(b-a); H = np.linalg.norm(b-a)
    par(L, torno('foguete', 'azul', a, e, FR, [(0, 24*k), (6*k, 31*k), (H*.45, 37*k), (H*.80, 36*k), (H*.98, 31*k)], ch, 16, dens=1.5, tampa=False)); par(L, torno('fogu_t', 'verde', a+e*H*.95, e, FR, [(-4*k, 34*k), (6*k, 33*k), (14*k, 27*k), (21*k, 16*k), (24*k, 1)], ch, 16)); par(L, torno('fogu_a', 'branco', a, e, FR, [(-2*k, 31*k), (8*k, 34*k), (13*k, 33*k)], ch, 16, tampa=False))
    par(L, torno('fogu_b', 'verde', a, -e, FR, [(-6*k, 25*k), (5*k, 30*k), (11*k, 29*k), (12*k, 23*k), (4*k, 19*k)], ch, 16, tampa=False)); par(L, torno('fogu_f', 'noite', a, -e, FR, [(3*k, 22*k), (4*k, 8*k), (4.4*k, 1)], ch, 14))
    L.append(aneis('mochila', 'branco', [[np.array([x*w*r, y+dd*r, R.Z(yy)]) for x, dd in ((-1, -4), (-.8, dp), (.8, dp), (1, -4))] for yy, w, dp in ((292, 18, 10), (310, 34, 24), (380, 30, 26), (420, 14, 12))], ch)); L += [aneis('barbatana', 'branco', [[np.array([sx*e_*k, 0, 0])+np.array([0, y+dd*k, R.Z(300)+(300-yy)*k]) for sx, dd in ((0, d0), (1, (d0+d1)/2), (0, d1), (-1, (d0+d1)/2))] for yy, e_, d0, d1 in ((330, 9, 14, 52), (290, 9, 18, 60), (250, 6, 34, 72), (206, 1, 66, 84))], ch)]
    return L+punho(M, 'pano', None)
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); L = pernas(M, 'perna'); S = Cone(M, P, [(430, 4, 4), (480, 12, 8), (540, 30, 14), (600, 48, 18)]); H = {'Hips': 1.}
    C = np.array([S(449, a, 6*r) for a in np.arange(0, 360, 15)]); L.append(aro('cinto', 'pano', C, 15*r, 5*r, UP, W, 8)); c = S(449, 0, 14*r); turb = [(-4*r, 19*r), (4*r, 19*r), (7*r, 16*r), (5*r, 11*r)]; L.append(torno('fivela', 'verde', c, FR, UP, turb, H, 16, tampa=False)); L.append(torno('fivela_f', 'pano', c, FR, UP, [(0, 13*r), (3*r, 11*r), (3.4*r, 1)], H, 14))
    dsn = lambda T, g: (P.mat(T, 'azul', -.24), P.forma(T, g['lado']-5.5, 'branco'), P.forma(T, np.maximum(.52-g['v'], g['v']-.93)*g['L'], 'verde', ((g['u'] > .5)*1.)))
    for f, vi, vz in (('f', lambda a: a, 1), ('t', lambda a: 180-a, -1)):
        d2 = lambda T, g, vz=vz: (P.mat(T, 'azul', -.24), P.forma(T, np.minimum(g['lado'], g['fim'])-5.5, 'branco'), P.forma(T, np.maximum(np.maximum(.50-g['v'], g['v']-.90)*g['L'], (.62-g['u'] if vz > 0 else g['u']-.38)*2*g['h']), 'verde'))
        g4 = lambda nome, a0, a1, a2, y0, y1, e0, e1, pt, nv=8, gd=.55: par(L, gomo(M, P, S, nome+f, *([vi(a1), vi(a0)] if vz < 0 else [a0, a1]), vi(a2), y0, y1, e0, e1, W, pt, 6, nv, 'pano', gd)); g4('aba_a', 34, 74, 74, 464, 594, 2, 14, d2); g4('aba_b', 22, 50, 46, 464, 552, 0, 5, liso(P, 'branco'))
    joelho_(M, P, L, 'joelho_a', 'verde', [(-70, -34), (-34, -30), (0, -28), (34, -30), (70, -34), (76, -14), (38, -6), (0, 2), (-38, -6), (-76, -14)], 7., 3., (0, -16), None); joelho_(M, P, L, 'joelho_b', 'branco', [(-44, -6), (0, 4), (44, -6), (40, 14), (22, 30), (0, 42), (-22, 30), (-40, 14)], 5., 6., (0, 14), None); par(L, perna_ate(M, P, 'pano', 812, 880)); return L
def luvas(M, P):
    l, L, g = luva_(M, P, 'branco', 'braco', .10, 5., 4.2); par(L, l.aro_m('punho', 'branco', -4, 9*g, 7*g, 5.)); par(L, l.aro_m('punh2', 'pano', 8*g, 6*g, 5*g, 2.6)); par(L, l.aro('boca', 'verde', .20, 4.*g, 3.6*g, 5.2)); b = lambda k, h: l.pt(max(k, 0), 0, 3)+norma(l.pt(.5, 0, 9)-l.pt(.5, 180, 9))*h*g-l.dw*max(-k, 0)*90
    # lamina do antebraco: chapa azul de beira branca, que passa do cotovelo
    placa_b(P, l, L, 'lamin_b', 'branco', [(-74, .30), (-44, .02), (0, -.72), (44, .02), (74, .30), (60, .70), (30, .90), (-30, .90), (-60, .70)], 5., 4., (0, .3), None, 2., g); placa_b(P, l, L, 'lamina', 'azul', [(-40, .26), (0, -.58), (40, .26), (30, .60), (0, .84), (-30, .60)], 9., 7., (0, .3), None, 2., g); placa_b(P, l, L, 'lamin_v', 'verde', [(-16, .52), (16, .52), (26, .66), (0, .96), (-26, .66)], 11., 4., None, None, 2., g); return L
def botas(M, P):
    dy = lambda a: 14*max(np.cos(G(a)), 0)**2-6; b, L, y0, yn = bota_(M, P, 742, 'sola', 2.4, 17, ((0, 8.), (.12, 8.), (.35, 6.6), (.75, 4.6), (1., 5.4)), dy, bico=8); r = P.R.r; WL = M.w_perna; par(L, b.aro('boca', 'branco', y0, 6*r, 5*r, 8.*r, dy)); q = desvira(solado2(b, 'branco', 24, 5., 9, 0.)); 
    for v in q.V: v[2] = max(v[2], 8*r)
    q.nome = 'vira'; par(L, q)
    placa_p(M, P, L, 'greva', 'branco', [(-46, 744), (0, 762), (46, 744), (52, 790), (30, 862), (0, 872), (-30, 862), (-52, 790)], 9., 6., (0, 790), None)
    par(L, b.aro('torn', 'branco', yn-8*r, 12*r, 6*r, 6.4*r, lambda a: 8*max(np.cos(G(a)), 0)**2)); X = []
    for nm, a in (('f', 280), ('d', 80)): p = M.perna(yn-6*r, a, 11*r); n = norma((p-M.perna(yn-6*r, a+180, 0))*[1, 1, 0]); X += [torno('disco'+nm, 'verde', p, n, UP, [(-6*r, 16*r), (3*r, 16*r), (6*r, 13*r), (4*r, 10*r)], WL, 14, tampa=False), torno('discf'+nm, 'folha', p, n, UP, [(0, 11*r), (3*r, 9*r), (3.4*r, 1)], WL, 12)]
    par(L, X); return L
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
