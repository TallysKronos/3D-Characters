"""Set Tufanocorte, pela prancha refs/dobracula-e-companhia/07-*: tiara de penas com discos de espiral, duas pipas de oito lados nas costas, faixa de penas cruzada, saia de folhas, cauda de pano listrado, calca bufante e cascos fendidos."""
from dobra import *
COR = dict(pano=('155260', '0C3540', '2F8090'), elmo=('155260', '0C3540', '2F8090'), verde=('2FA67A', '1C7455', '74D8AC'), creme=('FFEFD2', 'DFC6A0', 'FFFBF0'), verm=('F2452F', 'B92A20', 'FF8A72'), ama=('FFA821', 'D97C10', 'FFD27A'), gola=('155260', '0C3540', '2F8090'), ouro=('E88B22', 'A95C10', 'FFC670'), sola=('0F3E4A', '08272F', '2F8090'), noite=('0B3540', '062028', '155260'))
class Pinta(Dobra):
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'elmo', -.14)
    def p_camisa(s, T):
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); x, y = A[:, 0], A[:, 1]
        for p in ([(-34, 290), (-8, 328), (40, 400), (56, 440)], [(46, 372), (30, 410), (20, 440)], [(-58, 348), (-40, 400), (-34, 440)]): s.tira(T, A, p, 1.9, 'creme', fr)
        s.forma(T, sdf(A, [(-56, 384), (-20, 352), (30, 402), (-10, 440), (-50, 430)]), 'gola', fr, .8)
    def p_manga(s, T): s.mat(T, 'pano', -.22)
    def p_perna(s, T):
        """gomos claros e verdes que sobem da barra da calca"""
        s.mat(T, 'pano', -.22); a, y = s.na_perna(T); A = np.stack([(a+4)*.75, y], 1); s.forma(T, sdf(A, [(-66, 540), (-30, 600), (-34, 660), (-50, 706), (-72, 660)]), 'verde'); s.forma(T, sdf(A, [(48, 560), (74, 620), (60, 690), (38, 712), (46, 640)]), 'verde'); s.forma(T, sdf(A, [(-2, 582), (18, 640), (24, 690), (12, 716), (0, 676), (-14, 716), (-26, 690), (-18, 640)]), 'creme'); B = np.stack([(np.mod(a, 360)-180)*.75, y], 1); s.forma(T, sdf(B, [(0, 560), (22, 640), (24, 700), (0, 716), (-24, 700), (-22, 640)]), 'verde')
    def p_caneleira(s, T): s.mat(T, 'pano', -.22); a, y = s.na_perna(T); A = np.stack([(a+4)*.6, y], 1); s.forma(T, sdf(A, [(0, 742), (22, 776), (12, 820), (2, 858), (-8, 820), (-18, 780)]), 'creme'); s.forma(T, sdf(A, [(-30, 744), (-20, 790), (-10, 840), (-36, 800), (-46, 768)]), 'verde'); s.forma(T, sdf(A, [(36, 756), (44, 790), (22, 850), (26, 800)]), 'creme')
    def p_bota(s, T): s.mat(T, 'pano', -.2)
    def p_pe(s, T): s.mat(T, 'pano', -.2); X, Y, H, L = s.pe_xy(T); s.forma(T, abs(X)-4-.10*(.9*L-Y), 'creme', ((T.n[:, 2] > -.1) & (Y < .75*L))*1.)
    def p_braco(s, T): s.mat(T, 'pano', -.2)
MATERIAIS = ('elmo:tecido pena:liso pipa:seda disco:laca tronco:tronco manga:manga antebraco:pele gola:couro lenco:tecido bacia:tecido perna:tecido caneleira:couro folha:laca cauda:tecido cinta:tecido mao:couro cano:couro pe:couro casco:laca', 'ouro:ouro creme:laca verde:laca verm:laca ama:laca noite:nada sola:liso')
def _B(M): q = Topo(M); e, k = q.e, q.k; return (lambda a: q.t+1.5), curva([0, 10, 24, 38, 50, 60, 70, 84, 100, 130, 180], [e-50*k, e-56*k, e-60*k, e-60*k, e-54*k, e-46*k, e-38*k, e-28*k, e-18*k, e-6*k, e-4*k])
def cabelo(M, m): return cabelo_capacho(M, m, _B(M), dict(masculino=34, feminino=14, robusto=26)[M.n], 0., 70)
def pluma(P, c, raia=True):
    def f(T, g): P.mat(T, c, -.24); raia and T.tinta(P.C[c][1], np.maximum(abs(g['x'])-.8, g['v']*g['L']-g['L']*.86)); T.tinta(TINTA, g['d']-1.3)
    return f
def capacete(M, P):
    q = Topo(M); f = q.f; W = {'Head': 1.}; L = capacho(M, P, _B(M), ('creme', 4.6))[0]; b = _B(M)[1]; bb = lambda a: (float(b(abs(a)))-q.e)/q.k; s_ = q.sup
    # penas deitadas para tras, da testa ate o alto: creme, verde e azul
    for i, (C, w, c) in enumerate((([(5, bb(5)+4, 9), (24, bb(20)-16, 13), (46, -88, 16), (72, -92, 26)], 34, 'creme'), ([(26, bb(26)+2, 9), (46, -74, 13), (66, -76, 18), (90, -76, 32)], 32, 'verde'), ([(48, bb(48)+4, 9), (64, -60, 14), (82, -58, 22), (100, -58, 40)], 30, 'creme'))): dois(M, L, petala(P, f'pena_a{i}', [s_(*p) for p in C], w*f, norma(s_(C[1][0], C[1][1], 30)-s_(C[1][0], C[1][1], 0)), W, pluma(P, c), (.5, 1., .95, .6, .04), .16, 9, 5))
    for i, (C, w, c) in enumerate((([(0, -76, -60), (0, -104, -44), (0, -124, -10), (0, -156, 24)], 40, 'creme'), ([(0, -100, -26), (0, -116, 4), (0, -128, 34), (0, -140, 74)], 44, 'pano'), ([(0, -92, 14), (0, -98, 44), (0, -96, 70), (0, -104, 104)], 42, 'verde'), ([(0, -64, 44), (0, -58, 66), (0, -48, 84), (0, -48, 112)], 40, 'creme'))): L += petala(P, f'pena_m{i}', [q(*p) for p in C], w*f, [0, -.4 if i < 1 else .3, 1], W, pluma(P, c), (.5, 1., .95, .6, .04), .22, 9, 5)
    for i, (C, w, c) in enumerate((([(14, -90, -40), (28, -112, -18), (38, -132, 14), (54, -154, 46)], 36, 'verde'), ([(24, -88, -10), (42, -102, 18), (56, -112, 48), (74, -122, 82)], 36, 'creme'), ([(38, -66, 10), (56, -76, 34), (70, -80, 60), (86, -86, 92)], 34, 'pano'), ([(44, -40, 20), (60, -42, 42), (72, -40, 66), (86, -42, 94)], 34, 'verde'), ([(44, -16, 24), (56, -10, 46), (66, -2, 68), (78, 2, 92)], 30, 'creme'))): dois(M, L, petala(P, f'pena_l{i}', [q(*p) for p in C], w*f, [.7, -.3, .6], W, pluma(P, c), (.5, 1., .95, .6, .04), .22, 8, 5))
    # discos de espiral e a pena que desce pelo rosto
    for s in (1, -1):
        c = q(56*s, 0, 2); n = norma(np.array([s, -.30, .04])); L.append(torno(f'disco_o{s}', 'ouro', c, n, UP, [(-9*f, 19*f), (3*f, 20*f), (6*f, 18*f), (5*f, 15*f)], W, 16, tampa=False)); la = np.cross(UP, n)
        def es(T, g, c=c, n=n, la=la): v = T.P-c; x, y = v@la/f, v[:, 2]/f; h = np.hypot(x, y); P.mat(T, 'creme', -.3); T.tinta(COR['ouro'][1], np.maximum(abs(np.mod(h/7.5-np.degrees(np.arctan2(y, x))/360, 1)-.5)*7.5-1.5, h-13.5))
        ponto(P, f'disco_f{s}', es); L.append(torno(f'disco_f{s}', f'disco_f{s}', c, n, UP, [(0, 16*f), (4*f, 15*f), (6*f, 7*f), (6.6*f, .6)], W, 16, dens=2.4)); L += petala(P, f'pena_r{s}', [q(52*s, -34, -18), q(56*s, -8, -26), q(54*s, 20, -28), q(44*s, 48, -34)], 22*f, [s, -.5, 0], W, pluma(P, 'creme', False), (.7, 1., .9, .55, .04), .2, 7, 5)
    return L
def pipa(P, L, nome, c, r, s, W, k, fr):
    """pipa de oito lados: pano com redemoinho, varas nas beiras e rede de corda"""
    q, f, up, la = plano(c, fr, UP); V8 = [np.array(q(np.sin(G(22.5+45*i))*r, np.cos(G(22.5+45*i))*r)) for i in range(8)]; o = np.asarray(c, float)
    def pt(T, g):
        v = T.P-o; x, y = v@la/r*s, v@up/r; h = np.hypot(x, y); a = np.degrees(np.arctan2(y, x))/360; w = np.mod(a-.92*np.sqrt(h)*1.15, 1); px = r/8.; T.tinta(COR['ama'][0], T.t*0-9); [T.tinta(COR[c_][0], np.maximum(k0-w, w-k1)*h*r*6.28) for c_, k0, k1 in (('verm', .16, .30), ('creme', .30, .50), ('pano', .50, .76), ('creme', .76, .90))]; [T.tinta(TINTA, abs(np.mod(w-z+.5, 1)-.5)*h*r*6.28-1.) for z in (.30, .50, .76, .90, .16)]
        t = np.mod(np.degrees(np.arctan2(y, x)), 90); [T.tinta(COR[c_][0], np.maximum((.80-h)*r, abs(t-z)*h*r/57-14*k)) for c_, z in (('verm', 22), ('ama', 67))]; T.tinta(COR['pano'][0], np.hypot(x, y)*r-5*k)
    n = 25; G_ = [[o+(V8[i//3 % 8]*(1-(i % 3)/3)+V8[(i//3+1) % 8]*((i % 3)/3)-o)*z+f*(-7*k*(1-z)) for i in range(n)] for z in (.02, .25, .5, .75, 1.)]; L += lamina(P, nome, G_, f, W, pt, None, 1.8)
    for i in range(8): L.append(cano(f'{nome}_v{i}', 'ouro', np.array([V8[i], V8[(i+1) % 8]]), 3.8*k, 3.8*k, f, 6, W, 1.4)); L.append(ovo(f'{nome}_n{i}', 'ouro', V8[i], 6.6*k, 6*k, 6.6*k, W, 8))
    for i in range(8): a, b = V8[i], V8[(i+3) % 8]; L.append(cano(f'{nome}_c{i}', 'ouro', np.array([a+f*2*k, (a+b)/2+f*3.4*k, b+f*2*k]), 1.5*k, 1.5*k, f, 5, W, 1.2)); L.append(cano(f'{nome}_d{i}', 'ouro', np.array([a-f*2*k, (a+b)/2-f*9*k, b-f*2*k]), 1.5*k, 1.5*k, f, 5, W, 1.2))
    return V8
def peitoral(M, P):
    R = P.R; r = R.r; ch = {'Chest': 1.}; wo = w_ombro(M); T3 = no_tronco(P); L = camisa(M, P, 'camisa', None, 0., 2, 'manga', 3.); par(L, antebraco(M, .14)); L += gola(M, P, 10, 26, 15); L = [p for p in L if p.nome != 'beira_gola']; yc = M.zy(M.yt); sj = capa_base(M, P, lambda a: 360, lambda a: .9, 8.)
    # lenco enrolado no pescoco
    L.append(rolo(M, P, 'lenco_a', 'pano', -4, 1.34, 11, 13, ch, 2, 9)); L.append(rolo(M, P, 'lenco_b', 'verde', 8, 1.20, 8, 10, ch, 2, 5))
    # penas dos ombros em tres voltas
    for i, (a, v, c) in enumerate(((58, 1.42, 'pano'), (80, 1.62, 'verde'), (102, 1.60, 'creme'), (126, 1.46, 'pano'), (152, 1.40, 'verde'))): par(L, pena_ombro(P, sj, f'pena_a{i}', -a, .36, v, 42, 5, 30, wo, pluma(P, c), sobe=4))
    for i, (a, v, c) in enumerate(((44, 1.10, 'verde'), (66, 1.32, 'creme'), (90, 1.44, 'pano'), (114, 1.34, 'verde'), (138, 1.22, 'creme'), (166, 1.24, 'pano'))): par(L, pena_ombro(P, sj, f'pena_b{i}', -a, .22, v, 40, 11, 38, wo, pluma(P, c), sobe=10))
    # faixa de penas que cruza do ombro esquerdo ate a cintura
    for i, (x, y, dx, dy, w, c) in enumerate(((-34, 416, -26, 40, 28, 'creme'), (-14, 392, -34, 44, 30, 'verde'), (6, 370, -36, 46, 32, 'creme'), (20, 350, -30, 52, 32, 'pano'), (36, 340, -14, 62, 30, 'verm'), (32, 322, -46, 38, 34, 'creme'), (48, 314, -22, 60, 32, 'verde'), (48, 296, -52, 34, 34, 'creme'))): C = [T3(x+dx*t, y+dy*t, 11+i*1.3+10*t) for t in (0, .33, .66, 1.)]; L += petala(P, f'pena_f{i}', C, w*r, [x*.012, -1, .1], ch, pluma(P, c), (.55, 1., .92, .56, .04), .18, 7, 5)
    for s in (1, -1): ar, _, _ = roda(f'argola{s}', 'ouro', T3(s*50, 300, 22), [s*.3, -1, .2], UP, 11*r, 4.6*r, ch, 18); L.append(ar); L.append(corda_(f'arg_c{s}', 'ouro', [T3(s*50, 288, 22), np.array(M.tronco(M.yt+4, 118*s, 18*r)), R.f(s*30, 300, 20*r, True)], 4*r, ch, 9))
    # correias das costas com a argola no meio
    c = R.f(0, 336, 12*r, True)
    for s in (1, -1): L.append(cinta(M, P, f'cinta{s}', 'creme', [(180-s*8, 332, 5), (180-s*40, 312, 7), (180-s*66, 296, 9)], 6, ch, .4, 10)); L.append(cinta(M, P, f'cintb{s}', 'pano', [(180-s*8, 342, 5), (180-s*40, 374, 5), (180-s*74, 404, 5)], 6, M.w_tronco, .4, 10))
    ar, _, _ = roda('argola_t', 'ouro', c, [0, 1, 0], UP, 12*r, 4.6*r, ch, 18); L.append(ar)
    # as pipas
    k = r**.8; y = R.f(0, 330, 0, True)[1]
    for s in (1, -1):
        c = np.array([s*122*k, y+46*k, R.Z(300)+140*k]); V8 = pipa(P, L, f'pipa{s}', c, 122*k, s, ch, k, norma(np.array([-s*.16, -1, 0]))); b = sorted(V8, key=lambda p: abs(p[0])*1.+p[2]*.9)[0]; L.append(corda_(f'haste{s}', 'ouro', [np.array([s*34*r, y+3, R.Z(330)]), np.array([s*40*r, y+24*k, R.Z(300)]), b], 6*k, ch, 9, 7)); L.append(corda_(f'hast2{s}', 'ouro', [np.array([s*52*r, y-6, R.Z(296)]), (np.array([s*52*r, y-6, R.Z(296)])+c)/2-UP*20*k, c+np.array([0, 3, 0])], 4.4*k, ch, 7, 6))
    return L
def calca(M, P):
    R = P.R; r = R.r; W = lambda V: w_saia(M, V); WF = w_frente(M, 60); H = {'Hips': 1.}; L = calcao(M, P, 'perna', [(585, 10), (620, 20), (655, 27), (685, 29), (706, 25), (720, 12), (728, 5)], 3., 2.); q = canela(M, 716, 890, 12); q.tipo = 'caneleira'; par(L, q); S = Cone(M, P, [(430, 5, 4), (500, 22, 13), (580, 48, 26), (640, 60, 32)])
    for f, vi in (('f', lambda a: a), ('t', lambda a: 180-a)):
        ft = f == 't'; g4 = lambda nome, a0, a1, a2, y0, y1, e0, e1, c, nv=7: par(L, gomo(M, P, S, nome+f, *([vi(a1), vi(a0)] if ft else [a0, a1]), vi(a2), y0, y1, e0, e1, W, pluma(P, c), 5, nv, 'pano', .62))
        g4('folha_a', 40, 78, 66, 480, 626, 0, 4, 'pano'); g4('folha_b', 66, 94, 91, 480, 610, 2, 7, 'verde'); g4('folha_c', 10, 44, 30, 480, 616, 1, 4, 'verde' if not ft else 'creme'); g4('folha_d', 28, 66, 54, 466, 592, 6, 11, 'creme'); g4('folha_e', 58, 93, 84, 462, 566, 9, 15, 'creme'); g4('folha_f', 40, 76, 68, 456, 528, 13, 19, 'verde')
        z = 180 if ft else 0; w = W if ft else WF; L += painel(M, P, S, f'folha_g{f}', [(z-17, 466), (z-19, 530), (z-14, 570), (z-.4, 606)], [(z+17, 466), (z+19, 530), (z+14, 570), (z+.4, 606)], 9, w, bordo(P, 'pano', 'creme', 5.), 6, 7)
    for i, (y, e, c) in enumerate(((440, 12, 'pano'), (451, 15, 'creme'), (463, 13, 'pano'))): L.append(aro(f'cinta{i}', c, np.array([S(y+3*np.sin(G(a*2+i*70)), a, e*r) for a in np.arange(0, 360, 15)]), 7.4*r, 4.6*r, UP, W, 8))
    for z, s in ((0, -1), (180, 1)): ar, _, _ = roda(f'argola{z}', 'ouro', S(453, z, 24*r), [0, s, .05], UP, 15*r, 5.4*r, H, 20); L.append(ar)
    # ponta vermelha que sai da argola
    L += petala(P, 'pena_v', [S(456, 6, 22*r), S(500, 22, 26*r), S(560, 36, 28*r), S(622, 46, 30*r)], 34*r, S(500, 24, 40)-S(500, 24, 0), WF, faixas(P, [('creme', .45), ('verm', 1.)], None), (.4, .9, 1., .7, .04), .16, 8, 5)
    # cauda de pano: desce das costas e enrola para cima, a esquerda da pessoa
    y = S(480, 180)[1]; q = lambda x, yy, d: np.array([x*r, y+d*r, R.Z(yy)]); C = [q(*p) for p in ((8, 470, -2), (34, 540, 26), (80, 616, 48), (140, 656, 56), (196, 640, 52), (216, 596, 48), (196, 566, 46), (172, 574, 46))]; fx = faixas(P, [('ama', .24), ('verm', .46), ('creme', .74), ('pano', 1.)], None, 0, .08); L += fitaf(P, 'cauda', C, 62*r, H, lambda T, g: (fx(T, g), T.tinta(TINTA, g['lado']-1.3)), (10, 0, 0), (.1, -1, .1), 26, 6, (.35, .8, 1., 1., .9, .55, .05)); fy = faixas(P, [('creme', .35), ('ama', 1.)]); L += petala(P, 'caudb', [q(74, 620, 44), q(116, 672, 54), q(162, 696, 58), q(214, 684, 58)], 44*r, [0, -1, .1], H, lambda T, g: (fy(T, g), T.tinta(TINTA, g['d']-1.3)), (.4, 1., .9, .6, .04), .1, 9, 5)
    # corda com argola na barra da calca
    WL = M.w_perna; par(L, aro('liga', 'ouro', np.array([M.perna(R.Y(728), a, 6*r) for a in np.arange(0, 360, 20)]), 5*r, 4.6*r, UP, WL, 7)); c = M.perna(R.Y(728), 0, 11*r); ar, _, _ = roda('liga_a', 'ouro', c, norma(c-M.perna(R.Y(728), 180, 0)), UP, 12*r, 4.4*r, WL, 16); par(L, ar); return L
def luvas(M, P):
    l = Luva(M); L = []; g = M.g**.5; mao_(P, l, L, 'pano', 'pele'); par(L, l.tubo('braco', .16, 4., None, 12, 3.4)); par(L, l.aro('boca', 'ouro', .18, 4.4*g, 4.*g, 5.)); par(L, l.aro_m('punho', 'ouro', -9*g, 5.4*g, 5*g, 3.6)); par(L, l.aro_m('punh2', 'ouro', 4*g, 5.4*g, 5*g, 3.6))
    for i, (a, p, w, c) in enumerate(((0, [(.84, 5), (.50, 11), (.16, 17), (-.34, 30)], 38, 'creme'), (-40, [(.90, 5), (.66, 9), (.40, 13), (.06, 20)], 30, 'verde'), (42, [(.90, 5), (.66, 9), (.40, 12), (.10, 18)], 28, 'verde'))): par(L, lamina_braco(P, l, f'pena{i}', a, [(k, e*g) for k, e in p], w*g, l.W, pluma(P, c), (.4, .9, 1., .66, .04), 9, .3))
    return L
def botas(M, P):
    b, L, y0, yn = bota_(M, P, 866, 'sola', 1.6, 15, ((0, 6.), (.4, 5.), (1., 5.)), None, bico=0); r = P.R.r; WL = M.w_perna; yb = P.R.Y; casco_(M, P, b, L, 'creme', 18., 38, 29, 9)
    for i, (a, da, y1, y2, w, e, c) in enumerate(((0, 0, 922, 838, 38, 13, 'creme'), (44, 8, 918, 826, 32, 22, 'verm'), (-44, -8, 918, 826, 32, 22, 'verm'), (84, 8, 922, 850, 38, 28, 'verde'), (-84, -8, 922, 850, 38, 28, 'verde'), (134, 6, 918, 846, 42, 22, 'pano'), (-134, -6, 918, 846, 42, 22, 'pano'), (180, 0, 918, 842, 38, 18, 'creme'))): C = [M.perna(yb(y1+(y2-y1)*t), a+da*t, (7+e*t**1.6)*r) for t in (0, .33, .66, 1.)]; par(L, petala(P, f'pena{i}', C, w*r, C[1]-M.perna(yb(y1), a+180, 0), WL, pluma(P, c, False), (.8, 1., .85, .5, .04), .26, 7, 5))
    par(L, b.aro('corda', 'ouro', yb(912), 5*r, 4.4*r, 9*r, lambda a: 8*max(np.cos(G(a)), 0)**2)); c = b.volta(yb(918), 13*r)[0]; par(L, bola('corda_n', 'ouro', c, 8*r, b.W, 9)); return L
ESCONDE = {}
TEX = dict(peitoral=1024, calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
