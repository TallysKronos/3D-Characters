"""Set Pastor (Lobo-Pastor), pelo conceito refs/pastor_*: capuz com orelhas de lobo, chifres de carneiro, mascara e juba de blocos de la; peitoral de escamas creme com manto, broches, asa vermelha e guizo; caudas longas; luvas de chifre dourado; botas de faixas cruzadas."""
from placas import *
COR = dict(pano=('46343F', '2F222B', '6A5260'), elmo=('FFECD6', 'E3BE9F', 'FFFAF0'), gola=('46343F', '2F222B', '6A5260'), ouro=('FFC81E', 'DD9410', 'FFE98A'), noite=('2A1E27', '1D141B', '46343F'), la=('FFECD6', 'E3BE9F', 'FFFAF0'), fio=('A87F68', '8A6450', 'C9A48E'), verm=('E3242C', 'A91822', 'FF6158'))
class Pinta(Tinta2):
    LISO = dict(fio=('fio', -9.), creme=('elmo', -.16, .96), chifre=('ouro', -.12, .93), verm=('verm', -.20), escuro=('pano', -.20), sola=('ouro', -.3), mascara=('pano', -.35))
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T): s.mat(T, 'elmo', -.14, .97); a, y = s.az(T); x = T.P[:, 0]; d = (abs(x)/14+abs(y+68)/21); f = (T.n[:, 1] < .2)*1.; T.tinta(COR['verm'][0], (abs(d-1)*16-4.2), f)
    def p_teal(s, T):
        s.mat(T, 'pano', -.22); A, fr = s.tronco(T); B = np.stack([abs(A[:, 0]), A[:, 1]], 1); L_ = lambda p, w, o, c='ouro': (T.linha(B, p, w+1., TINTA, o), T.linha(B, p, w, COR[c][0], o))
        L_([(80, 398), (52, 398), (36, 410), (22, 436)], 2.3, fr); L_([(80, 420), (52, 420), (40, 434)], 2.3, fr); L_([(0, 454), (26, 432), (52, 420), (80, 420)], 2.3, 1-fr); L_([(0, 436), (30, 408), (56, 398), (80, 398)], 2.3, 1-fr)
    def p_manga(s, T): s.mat(T, 'pano', -.22); k, a = s.no_braco(T); d = (abs(a-28-14*np.sin(k*4))*.36-2.); T.tinta(TINTA, d-1.); T.tinta(COR['ouro'][0], d)
    def p_perna(s, T): s.mat(T, 'pano', -.22); a, y = s.na_perna(T); d = np.maximum(abs(a)*.45-2.4, 738-y); T.tinta(TINTA, d-1.); T.tinta(COR['ouro'][0], d)
    def p_bota(s, T): s.mat(T, 'pano', -.20)
    def p_pe(s, T):
        s.mat(T, 'pano', -.18); b = s.bota; q = T.P-b.pt(0, b.f, b.so); g = -b.gi; c, n = np.cos(g), np.sin(g); X = q[:, 0]*c-q[:, 1]*n; Y = q[:, 0]*n+q[:, 1]*c; d = Y-30+abs(X)*.75; s.forma(T, np.maximum(d, 0-T.n[:, 2]*20-6), 'elmo'); e = np.maximum(abs(X+0)*0+abs(Y-(b.t-b.f)*.74)-2.2, 0); T.tinta(TINTA, e-1.); T.tinta(COR['ouro'][0], e)
def _bordas(M): e = M.D['olho']['c'][1]; t = M.D['rosto'][0][0]; k = ((e-t)/97)**.6; return (lambda a: t+1.5), curva([0, 7, 14, 26, 44, 56, 63, 69, 76, 90, 115, 180], [e-20*k, e-30*k, e-38*k, e-44*k, e-42*k, e-39, e-35, e-30, e-20, e-6, e+20, e+22])
def cabelo(M, m):
    V, W = cabelo_do_elmo(M, m, concha(M, _bordas(M), True, 1.6), 6.5, dict(masculino=1., feminino=1., robusto=1.)); tp = np.array([m['tipos'][i] for i in m['TP']]); k = np.unique(m['T'][np.isin(tp, CABELO)]); V[k, 2] = np.minimum(V[k, 2], M.zy(M.D['rosto'][0][0])-1); return V, W
def capacete(M, P):
    from basalto import fechado
    D = M.D; e0 = D['olho']['c'][1]; W = {'Head': 1.}; L, f, th, cen = fechado(M, P, _bordas(M), ('creme', 4.2)); R = float(max(r[3] for r in D['rosto'])); t = D['rosto'][0][0]; hk = (e0-t)/97; L += mascara(M, 'mascara', 'mascara', W); par(L, chifre_espiral(M, W, dx=15, dy=-42*hk, r=1.06, giro=62, frente=14)); orelha_lobo(P, L, [-(R*.62), cen[1]-6, M.zy(t+17)], [-(R*.70), cen[1]+2, M.zy(t-58)], 25, 11, 'escuro', 'verm', W)
    # juba: blocos de la da nuca ate o meio das costas; os de baixo seguem o peito
    tb = M.tronco(P.R.Y(330), 180, 0)[1]-46; y0 = cen[1]; zq = M.zy(D['rosto'][8][0]) if len(D['rosto']) > 8 else M.zy(e0+70); WB = lambda y: (lambda k: mistura((1-k, W), (k, {'Chest': 1.})))(.80*float(suave(212, 306, y))); r = P.R.r**.6
    for i, (x, y, d, w, h, a, inc, g, vira) in enumerate(((0, 112, 50, 33, 27, 180, .75, 0, 1), (-31, 146, 68, 39, 33, -166, .35, 8, 1), (38, 150, 65, 37, 31, 160, .30, -8, -1), (-70, 164, 54, 31, 29, -126, .15, 0, 1), (70, 166, 54, 31, 29, 126, .15, 0, -1), (6, 206, 88, 49, 41, 178, .02, 6, 1), (-62, 202, 68, 37, 34, -150, 0, -6, 1), (68, 206, 66, 37, 34, 148, 0, 6, -1), (-88, 212, 34, 30, 28, -104, 0, 6, 1), (88, 212, 34, 30, 28, 104, 0, -6, -1), (-90, 254, 42, 30, 27, -112, -.05, 0, 1), (90, 254, 42, 30, 27, 112, -.05, 0, -1), (-46, 262, 80, 37, 32, -164, -.05, 8, 1), (48, 264, 78, 37, 32, 164, -.05, -8, -1), (0, 246, 66, 34, 30, 180, 0, 0, 1), (2, 296, 82, 41, 35, 180, -.10, 4, 1), (-34, 330, 68, 30, 26, -170, -.15, 0, 1), (32, 338, 67, 30, 26, 170, -.15, 0, -1), (0, 366, 62, 26, 22, 180, -.2, 0, 1))):
        q = suave(236, 300, y); n = np.array([np.sin(G(a)), -np.cos(G(a)), inc]); c = np.array([x*(1+.18*q*(M.n == 'robusto')), y0+d+tb*float(q), M.zy(P.R.Y(y))]); L.append(bloco(P, f'la{i}', c, n, UP, w*r, h*r, 19*r, WB(y), g, 1.3, vira))
    return L
def cano_ouro(nome, a, b, r, W): return cano(nome, 'ouro', np.linspace(a, b, 5), r, r, [0, 1, 0] if abs(b[1]-a[1]) < 30 else UP, 7, W)
def peitoral(M, P):
    L = malha_tronco(M)+gola(M, P, 12, 22, 12.); R = P.R; r = R.r; ch = {'Chest': 1.}; WT = M.w_tronco; wo = w_ombro(M)
    for p in L: p.tipo = 'manga' if p.nome.startswith('manga') else p.tipo
    # escamas creme em V
    for i, (w, y0, y1, e) in enumerate(((15, 398, 450, 0.), (21, 362, 420, 3.2), (28, 328, 388, 6.4), (34, 296, 356, 9.6))): L += [kite(P, f'esf{i}', 'fio', w+2.6, y0, y1+4.2, e-1.6, WT, alto=3.4), kite(P, f'esc{i}', 'creme', w, y0, y1, e, WT, alto=3.4)]
    c = R.f(0, 310, 15); L.append(losan(P, 'joia', c, FR, UP, 12*r, 12*r, ch, 'elmo', (COR['fio'][0], .55, .6), (-3, 1, 3)))
    # manto com losangos vermelhos; do lado esquerdo ele e mais curto e deixa ver a asa
    y2 = lambda a: float(np.interp(a, [-180, -160, -140, -118, -96, -72, -48, -26, 26, 48, 72, 96, 118, 140, 160, 180], [404, 388, 378, 380, 392, 372, 346, 322, 322, 334, 338, 342, 356, 372, 388, 404]))
    def pm(T, g):
        s = P; s.mat(T, 'elmo', -.24); u = g['u']*g['h'].max()*2
        for uc, vc in ((.10, .66), (.225, .70), (.36, .66), (.64, .66), (.78, .66), (.90, .66)): d = abs(u-uc*g['h'].max()*2)/22+abs(g['v']-vc)*g['L']/16; T.tinta(COR['verm'][0], abs(d-1)*12.8-3.4)
    q, sm = manto(M, P, 'manto', 'creme', 26, 334, lambda a: y2(a if a <= 180 else a-360), wo, pm, 'verm', larg=lambda a: float(np.interp(a, [26, 60, 90, 130, 180, 230, 268, 300, 334], [.1, .7, .72, .8, 1., 1., 1.12, .9, .1])), nu=35); L += q
    # blocos de la sobre os ombros
    for s in (-1, 1): L.append(bloco(P, f'omb{s}', R.f(s*50, 284, 14)+UP*3, [s*.42, -.85, .42], UP, 25*r, 20*r, 12*r, ch, -s*10, 1.4, s)); L.append(bloco(P, f'omc{s}', R.f(s*36, 270, 13)+np.array([s*30*r, 26*r, 4*r]), [s*.6, -.35, .75], UP, 24*r, 19*r, 12*r, ch, 0, 1.4, s))
    # broches, pingentes e borlas
    for s in (-1, 1):
        b = R.f(s*41, 304, 25); L.append(torno(f'broche{s}', 'ouro', b, [s*.18, -.98, .08], UP, [(-14, 13*r), (0, 16.5*r), (3, 15*r), (3.5, 1.)], ch, 16, dens=1.8)); fb = norma(np.array([s*.18, -.98, .08])); lb = norma(np.cross(UP, fb)); ub = np.cross(fb, lb); an_ = G(np.linspace(0, 560, 20)); L.append(cano(f'broch_e{s}', 'ouro', np.array([b+fb*5.4+(lb*np.cos(x)*s+ub*np.sin(x))*k*r for x, k in zip(an_, np.linspace(13.2, 2.5, 20))]), 2.9*r, 2.9*r, fb, 6, ch, 1.9)); k = R.f(s*42, 345, 22); L.append(laje(f'ping{s}', f'ping{s}', lambda x, y, z, k=k: k+np.array([x*r, -z, y*r]), [(-5, 24), (5, 24), (17, -12), (0, -22), (-17, -12)], ch, (-4, 1, 4), .84)); P.geo[f'ping{s}'] = (lambda T, g, k=k: (P.mat(T, 'elmo', -.3), T.tinta(COR['verm'][0], (7.5+(T.P[:, 2]-k[2])/r*-.02-abs(T.P[:, 0]-k[0])/r)*(1)*1.)),)+(np.array([0, 1.]),)*4+(np.ones(2), 1.)
        t = R.f(s*42, 370, 21); L += [bola(f'nob{s}', 'ouro', t+UP*4*r, 6.4*r, ch, 9), torno(f'borla{s}', 'verm', t, -UP, FR, [(-2, 5*r), (4*r, 9*r), (12*r, 9*r), (34*r, 13*r), (36*r, 10*r), (35*r, 1)], ch, 12, dens=1.6)]
    # asa vermelha do ombro esquerdo: tres varetas e a membrana recortada
    o = -Ombro(M).o*[1, -1, -1]; o = np.array([abs(o[0]), M.p('RightUpperArm')[1], M.p('RightUpperArm')[2]]); X = lambda x, y, z: o+np.array([x, y, z])*r; H = X(-8, 0, 22); PT = [X(50, -46, -36), X(72, -14, -40), X(106, 10, 26), X(74, 44, -30), X(34, 66, -62)]; WA = mistura((.35, {'Chest': 1.}), (.30, {'LeftShoulder': 1.}), (.35, {'LeftUpperArm': 1.})); G_ = []
    for i, (a, b) in enumerate(zip(PT, PT[1:])):
        for t in (0, .25, .5, .75): m = a*(1-t)+b*t; k = 1-.26*np.sin(np.pi*t); G_.append([H+(m-H)*k*x+UP*10*np.sin(np.pi*x)*r for x in (.15, .45, .75, 1.)])
    G_.append([H+(PT[-1]-H)*x+UP*10*np.sin(np.pi*x)*r for x in (.15, .45, .75, 1.)]); L += lamina(P, 'asa', G_, norma([.5, 0, .8]), WA, lambda T, g: P.mat(T, 'verm', -.35))
    for i, p in enumerate(PT): C = np.array([H+(p-H)*x+UP*(10*np.sin(np.pi*x)+2)*r for x in (.1, .3, .5, .75, 1.)]); L += [cano(f'vareta{i}', 'ouro', C, 3.4*r, 3.4*r, [0, .6, .8], 6, WA), bola(f'ponta{i}', 'ouro', p, 6.6*r, WA, 9)]
    # laco, contas, dois losangos e o guizo
    n = PT[2]; L.append(bola('no', 'ouro', n, 7.5*r, WA, 10))
    for s in (1, -1): L.append(cano(f'laco{s}', 'creme', np.array([n+np.array([s*(4+15*(1-np.cos(x))*.5+3*np.sin(x)), 0, 16*(1-np.cos(x))*.72+s*0-8*np.sin(x)*1.])*r for x in G(np.arange(12)*30.)]), 3.6*r, 3.6*r, FR, 6, WA, 1.6, volta=True)); L.append(garra(f'pta{s}', 'creme', [n, n+np.array([s*9, 0, 4])*r, n+np.array([s*19, 0, -5])*r], 4*r, FR, WA, 6, 5, (.8, 1, .9, .8, .7, .5)))
    z = -14
    for i in range(2):
        c = n+UP*(z-19)*r; L.append(cristal(f'los{i}', f'los{i}', c, UP, [1, 0, 0], 19*r, -19*r, 13*r, 8*r, WA)); P.geo[f'los{i}'] = (lambda T, g, c=c: (P.mat(T, 'elmo', -.35), T.tinta(COR['verm'][0], 5.2*r-abs(T.P[:, 0]-c[0]))),)+(np.array([0, 1.]),)*4+(np.ones(2), 1.); L.append(bola(f'cta{i}', 'ouro', n+UP*(z-42)*r, 4.6*r, WA, 8)); z -= 46
    c = n+UP*(z-17)*r; L += [bola('guizo', 'guizo', c, 18*r, WA, 14), aro('guizo_a', 'ouro', np.array([c+np.array([np.cos(x), np.sin(x), 0])*18.4*r for x in G(np.arange(14)*360/14)]), 3*r, 2.4*r, UP, WA, 6)]; P.geo['guizo'] = (lambda T, g: (P.mat(T, 'chifre', -.15, .93) if 'chifre' in P.C else P.p_chifre(T), T.tinta(TINTA, np.minimum(np.hypot(T.P[:, 0]-c[0], T.P[:, 2]-c[2]+7*r)-3.4*r, np.maximum(abs(T.P[:, 0]-c[0])-1.3*r, abs(T.P[:, 2]-c[2]+11*r)-6*r)))),)+(np.array([0, 1.]),)*4+(np.ones(2), 1.)
    return L+punho(M, 'escuro', None)
def calca(M, P):
    L = pernas(M, 'perna'); R = P.R; r = R.r; W = lambda V: w_saia(M, V); Y = R.Y
    liso = lambda c, b=None, w=0: (lambda T_, g: P.beirada(T_, g, c, b, w) if b else P.mat(T_, c, -.24))
    los = lambda vc, k=1.: (lambda T_, g: (P.mat(T_, 'elmo', -.24), T_.tinta(COR['verm'][0], abs(abs(g['x']+13)/(15*k)+abs(g['v']-vc)*g['L']/(27*k)-1)*13*k-3.6)))
    for nome, vira, c in (('f', lambda a: a, 0), ('t', lambda a: 180-a, 180)):
        q = lambda C: [(vira(a), y) for a, y in C]; Wc = w_frente(M, 60) if c == 0 else W
        o, s = aba(M, P, f'painel_{nome}', q([(12, 470), (20, 560), (30, 634)]), q([(72, 470), (62, 540), (31.5, 634)]), lambda v: 5+9*v, W, liso('pano', 'ouro', 5.2), 9, 8); par(L, o)
        o, s = aba(M, P, f'lado_{nome}', q([(40, 462), (62, 510), (72, 590)]), q([(91, 462), (91, 520), (76, 590)]), lambda v: 11+11*v, W, liso('elmo'), 8, 7); par(L, o)
        o, s = aba(M, P, f'lad2_{nome}', q([(30, 446), (52, 480), (70, 536)]), q([(91, 446), (91, 490), (76, 536)]), lambda v: 16+9*v, W, liso('elmo'), 8, 6); par(L, o)
        o, s = aba(M, P, f'bico_{nome}', [(c-32, 440), (c-22, 476), (c, 548)], [(c+32, 440), (c+22, 476), (c+.6, 548)], lambda v: 14+3*v, Wc, lambda T_, g: (P.mat(T_, 'elmo', -.24), T_.tinta(COR['fio'][0], abs(g['v']*g['L']-52+abs(g['x'])*.8)-.8)), 9, 7); L += o
    # pano pendurado atras, com dois losangos
    def dois(T_, g):
        P.mat(T_, 'elmo', -.24)
        for vc, a in ((.40, 1.), (.72, .72)): T_.tinta(COR['verm'][0], abs(abs(g['x'])/(12*a)+abs(g['v']-vc)*g['L']/(23*a)-1)*10*a-2.8)
    o, s = aba(M, P, 'fralda', [(163, 500), (160, 590), (166, 650), (179.4, 716)], [(197, 500), (200, 590), (194, 650), (180.6, 716)], lambda v: 9+16*v, W, dois, 9, 9, tras='verm'); L += o
    # caudas longas, creme por fora e vermelhas por dentro
    o, s = aba(M, P, 'cauda', [(72, 528), (51, 620), (62, 725), (86, 812)], [(124, 528), (118, 640), (106, 725), (87, 812)], lambda v: 12+55*v**1.4, W, los(.42, 1.15), 9, 11, tras='verm'); par(L, o)
    o, s = aba(M, P, 'forro', [(92, 540), (96, 650), (106, 752)], [(160, 540), (150, 650), (108, 752)], lambda v: 3+22*v**1.4, W, liso('verm'), 6, 7, tras='verm'); par(L, o)
    # cos creme
    C = [np.array([T_(M)(Y(y), a, 9) for a in np.arange(0, 360, 20)]) for y in (440,)]; L.append(aro('cos', 'creme', C[0], 9*r, 4.6*r, UP, W, 8))
    yk = M.D['juntas']['joelho'][1]; WK = {'RightUpperLeg': .5, 'RightLowerLeg': .5}; par(L, losan(P, 'joelho', M.perna(yk-10, 352, 5.), [-.14, -1, .04], UP, 45*r, 34*r, WK, 'elmo', (COR['fio'][0], .46, .9), (-9, 2, 8)))
    for i, (a, b) in enumerate(((44, 316), (316, 44))): p = [(yk+(10 if i == 0 else 10), a), (yk+2, 90 if i == 0 else 270), (yk+14, 180), (yk+34, 270 if i == 0 else 90), (yk+30, b)]; p = [(y, x) for y, x in ((yk-14, 50), (yk-4, 95), (yk+12, 180), (yk+30, 265), (yk+32, 310))] if i == 0 else [(y, 360-x) for y, x in ((yk-14, 50), (yk-4, 95), (yk+12, 180), (yk+30, 265), (yk+32, 310))]; par(L, faixa(M, f'tira{i}', 'creme', p, 8*r, M.w_perna))
    return L
def luvas(M, P):
    l = Luva(M); g = M.g**.5; L = []; par(L, l.mao('escuro', 1.8)); par(L, l.tubo('escuro', .06, 6., None, 12, 3.4))
    sup = lambda a, k, z: l.pt(k, a, z); par(L, laje('placa_b', 'placa_b', lambda a, k, z: l.pt(k, a, z), [(-62, .26), (0, .16), (62, .26), (50, .60), (56, .92), (0, .95), (-56, .92), (-50, .60)], l.W, (-2, 6.+2.5*(M.n == 'robusto'), 7.5+2.5*(M.n == 'robusto')), .88, segue=True)); c = l.pt(.56, 0, 7.5); d = l.dw
    P.geo['placa_b'] = (lambda T, g_: (P.mat(T, 'elmo', -.24), T.tinta(COR['verm'][0], abs(abs((T.P-c)@FR)/(10.5*g)+abs((T.P-c)@d)/(20*g)-1)*9-3.)),)+(np.array([0, 1.]),)*4+(np.ones(2), 1.)
    # chifre dourado do cotovelo
    par(L, l.aro('boca', 'chifre', .08, 9*g, 6.5*g, 9.)); o = norma(l.pt(.1, 0, 9)-l.pt(.1, 180, 9)); b = l.pt(.10, 0, 6); par(L, garra('chifre', 'chifre', [b-o*4+d*14, b+o*10-d*2, b+o*17-d*24, b+o*11-d*44, b+o*17-d*62], 15*g, FR, l.W, 9, 10, (.6, .95, 1., .70, .36, .03)))
    par(L, l.aro_m('punho', 'chifre', -2, 9*g, 6*g, 3.)); return L
def botas(M, P):
    b = P.bota = Bota(M); R = P.R; r = R.r; L = []; Y = R.Y; y0 = Y(800); yn = b.yf-10; par(L, b.pe('pe', 'sola', 1.6)); par(L, solado2(b, 'sola', 21, 4., 6, 0.)); par(L, b.cano('bota', [(y0, 5.), (y0+20, 3.8), (Y(860), 3.8), (yn-4, 4.4), (yn+6, 1.)]))
    par(L, b.aro('boca', 'creme', y0, 6*r, 4.4*r, 5.2)); WL = M.w_perna; Q = ((y0+4, 50), (y0+10, 95), (y0+22, 180), (y0+40, 265), (y0+52, 318), (y0+62, 352)); par(L, faixa(M, 'fx0', 'creme', Q, 8.5*r, WL, 6.)); par(L, faixa(M, 'fx1', 'creme', [(y, 360-a) for y, a in Q], 8.5*r, WL, 6.6)); p = M.perna(y0+24, 312, 10.); n = M.perna(y0+24, 312, 20.)-p; par(L, bloco(P, 'fivela', p, n, UP, 15*r, 17*r, 7*r, WL([p])[0], 12, 1.8, 1))
    p = M.perna(y0+70, 352, 7.); par(L, losan(P, 'canela', p, [-.12, -1, .12], UP, 40*r, 21*r, WL([p])[0], 'elmo', None, (-7, 1.5, 6))); c = p.copy(); P.geo['canela'] = (lambda T, g: (P.mat(T, 'elmo', -.24), T.tinta(COR['verm'][0], abs(abs(T.P[:, 0]-c[0])/(9*r)+abs(T.P[:, 2]-c[2])/(19*r)-1)*8*r-2.6*r)),)+(np.array([0, 1.]),)*4+(np.ones(2), 1.)
    par(L, b.aro('torn', 'creme', yn-14, 9*r, 5*r, 7., lambda a: 16*max(np.cos(G(a)), 0)**3)); return L
TEX = dict(calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
