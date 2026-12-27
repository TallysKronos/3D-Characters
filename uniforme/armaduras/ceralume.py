"""Set Ceralume (996), pelo concept refs/ceralume_*.png: elmo fechado de cera com chifres, lampiao e juba de penas, lampiao no peito, asas que escorrem, saia de cera, gaiolas douradas.
Escala da argila: 0,985 px da prancha por px do desenho. O elmo segue o desenho das pecas soltas e deixa a franja do tamer aparecer."""
from oficio import *
COR = dict(pano=('87757C', '665660', 'A08E95'), elmo=('FBE8CF', 'CDB3AC', 'FFF8EC'), gola=('FBE8CF', 'CDB3AC', 'FFF8EC'), ouro=('FBC632', 'CB8B1E', 'FFE98C'), luz=('FFF3A6', 'FFC64A', 'FFFFF0'), asa=('FBB45A', 'E98A4C', 'FFD98A'), noite=('54454F', '3C3039', '6F5E68'))
class Pinta(Tinta):
    LISO = dict(cera=('elmo', -.20, .97), pena=('elmo', -.02), cinza=('pano', -.25), cera_s=('elmo', 2.))
    def __init__(s, M): super().__init__(M, COR)
    def p_elmo(s, T):
        s.mat(T, 'elmo', -.12, .97); e = s.M.D['olho']['c'][1]; so = COR['elmo'][1]; fr = (T.n[:, 1] < 0)*1.; A = np.stack([abs(T.x), T.y-e], 1); T.poli(A, [(0, -98), (6, -86), (0, -68), (-6, -86)], so, fr, .8); s.fio(T, A, [(9, -62), (20, -80), (38, -84), (50, -72)], .8, TINTA, fr); T.poli(A, [(0, -72), (8, -52), (0, -24), (-8, -52)], so, 1-fr, .8); s.fio(T, A, [(0, -96), (24, -66), (50, -40)], .7, TINTA, 1-fr)
    def fio(s, T, A, pts, w, cor, onde): T.linha(A, linha(pts, 18), w, 'A58A86', onde)
    def p_teal(s, T): s.mat(T, 'elmo', -.24)
    def p_manga(s, T): s.mat(T, 'pano', -.22); T.tinta(COR['pano'][1], (T.t-.42)*T.ext[1]); c = .36+.045*np.sin(T.s*2*np.pi*5); T.tinta(COR['elmo'][0], (T.t-c)*T.ext[1]); T.tinta(COR['elmo'][1], np.maximum((T.t-c)*T.ext[1], (T.n@norma([-.28, -.42, .86])+.2)*13)); T.tinta(TINTA, abs(T.t-c)*T.ext[1]-.8)
    def p_tronco(s, T):                                  # ondas de cera desenhadas no peito e nas costas
        s.mat(T, 'elmo', -.24); M = s.M; yt, h = M.yt, M.yb-M.yt; so = COR['elmo'][1]; w = M.D['tronco'][-1][1]/57; y = (T.y-yt)/h*157; A = np.stack([abs(T.x)/w, y], 1); fr = (T.n[:, 1] < 0)*1.
        T.poli(A, [(58, 84), (48, 83), (40, 86), (34, 94), (30, 104), (26, 118), (22, 132), (31, 112), (44, 98), (60, 98)], so, fr); s.fio(T, A, [(58, 84), (40, 86), (30, 104), (22, 132)], .8, TINTA, fr); T.poli(A, [(60, 116), (46, 122), (36, 146), (48, 132), (60, 128)], so, fr); s.fio(T, A, [(60, 116), (46, 122), (36, 146)], .7, TINTA, fr); s.fio(T, A, [(47, 6), (36, 30), (44, 56), (38, 72)], .7, TINTA, fr)
        T.poli(A, [(58, 78), (40, 84), (24, 80), (8, 100), (-8, 100), (0, 84), (20, 70), (40, 74)], so, 1-fr); s.fio(T, A, [(58, 78), (40, 84), (24, 80), (9, 100), (0, 86)], .8, TINTA, 1-fr); s.fio(T, A, [(56, 112), (34, 116), (20, 142)], .7, TINTA, 1-fr)
    def p_asa(s, T): s.mat(T, 'asa', -9); T.tinta(COR['asa'][1], (T.t-.40-.05*np.sin(T.s*9))*T.ext[1]); T.tinta(COR['asa'][2], (.86-T.t)*T.ext[1]); T.tinta('D9803C', abs(np.mod(T.s*3, 1)-.5)*T.ext[0]/3-.5, (T.t < .84)*(T.t > .1))
    def p_vidro(s, T): T.tinta(COR['luz'][1], T.t*0-9); T.tinta(COR['luz'][0], abs(np.mod(T.s*8, 1)-.5)*8-2.6); T.tinta(COR['luz'][2], abs(np.mod(T.s*8, 1)-.5)*8-1.1, (T.t > .3)*(T.t < .7))
def lampiao(nome, c, r, alt, W, k=8, pino=True, topo=1.):
    """de baixo para cima: pingente, prato, vidro com montantes, aba, cupula e argola; c = centro do vidro"""
    c = np.asarray(c, float); L = []; h = alt; g = lambda P, q, t, n=12: L.append(torno(f'{nome}_{q}', t, c, UP, FR, P, W, n, dens=2.))
    g([(-h*.5, r*.50), (h*.42, r*.86)], 'vidro', 'vidro', k); g([(-h*.62, r*.42), (-h*.60, r*.62), (-h*.50, r*.64), (-h*.47, r*.46)], 'prato', 'ouro'); g([(h*.36, r*.80), (h*.38, r*1.08), (h*.48, r*1.10), (h*.53, r*.80)], 'aba', 'ouro')
    if topo: g([(h*.50, r*.82), (h*(.50+.42*topo), r*.42)], 'cupula', 'vidro', k); q = .50+.42*topo; g([(h*q-1, r*.36), (h*q, r*.54), (h*q+r*.16, r*.54), (h*q+r*.22, r*.26), (h*q+r*.34, r*.24)], 'gola', 'ouro', 10); L.append(bola(nome+'_topo', 'ouro', c+UP*(h*q+r*.52), r*.27, W, 9))
    else: L.append(bola(nome+'_topo', 'ouro', c+UP*(h*.53+r*.40), r*.36, W, 9)); g([(h*.50, r*.84), (h*.60, r*.5), (h*.62, .5)], 'tampa', 'ouro', 10)
    if pino: g([(-h*.62-r*.70, .5), (-h*.62-r*.50, r*.10), (-h*.62-r*.30, r*.24), (-h*.62-r*.12, r*.16), (-h*.60, r*.30)], 'pino', 'ouro', 8)
    for i in range(k): x = G((i+.5)*360/k); d = np.array([np.sin(x), -np.cos(x), 0]); L.append(cano(f'{nome}_m{i}', 'ouro', np.array([c+d*r*.50+UP*(-h*.5), c+d*r*.86+UP*h*.42]), r*.07+.6, r*.07+.6, d, 4, W, 1.6))
    return L
def _bordas(M): e = M.D['olho']['c'][1]; t = M.D['rosto'][0][0]; k = ((e-t)/97)**.6; return (lambda a: t+1.5), curva([0, 12, 26, 44, 56, 63, 69, 76, 90, 115, 180], [e-54*k, e-61*k, e-66*k, e-60*k, e-42, e-14, e+24, e+36, e+36, e+28, e+20])
def capacete(M, P):
    D = M.D; W = {'Head': 1.}; e0 = D['olho']['c'][1]; B = _bordas(M); b = B[1]; A, th, f = concha(M, B, True); L = []; V, F, U = anel(A, tampa0=True, fora=None); cen = centro(M); F, U = orienta(V, F, U, lambda K: K-cen); L.append(cola(Peca('elmo', 'elmo', 'uniforme', V, F, U, 1.7), W))
    C = np.array([f(a, float(b(abs(a))), ELMO+.4) for a in th]); L.append(aro('beira', 'cera', C, 5.2, 5.6, fora_de(C), W, 8))
    D_ = np.array([[f(a, float(B[0](0))*(1-v)+float(b(abs(a)))*v, 5.) for a in th] for v in np.linspace(0, 1, 7)]); V, F, U = anel(D_, tampa0=True, fora=None); F, U = orienta(V, F, U, lambda K: cen-K); L.append(cola(Peca('forro', 'noite', 'uniforme', V, F, U, .6), W))
    # bicos do lado: tres ondas que viram para tras
    for i, (a, y, c, s) in enumerate(((84, -14, 44, 12), (98, -44, 46, 13))): p = f(-a, e0+y, ELMO-2); d = norma((p-cen)*[1, 1, 0]); par(L, mecha(f'bico{i}', 'cera', [p-UP*7, p+d*5+FR*-3, p+d*15+FR*-c*.5+UP*9, p+d*24+FR*-c*.92+UP*25], s, 6, UP, W, 7, 7, forma=(1, .95, .68, .36, .02)))
    # chifres finos, para fora e para tras
    q = lambda x, y, z: np.array([-x, M.yy(D['rosto'][4][5])+y, M.zy(e0)+z]); topo = -(D['rosto'][0][0]-e0); C = linha([q(33, 4, topo-14), q(39, 16, topo+22), q(43, 46, topo+48), q(60, 90, topo+60), q(98, 136, topo+54)], 16); t = np.linspace(0, 1, 16); r = np.interp(t, [0, .25, .6, 1], [13, 9.5, 5, .5]); par(L, cano('chifre', 'cera', C, r, r, FR, 9, W, 1.7)); par(L, aro('raiz', 'cera', [C[1]+np.array([np.sin(x), np.cos(x)*.9, .35*np.sin(x)])*13 for x in G(np.arange(10)*36.)], 4., 4., UP, W, 6))
    L += lampiao('lamp', q(0, 4, topo+ELMO+24), 19, 32, W, 8, False, 0); L.append(torno('pe', 'cera', q(0, 4, topo+ELMO), UP, FR, [(-6, 24), (0, 18), (5, 12)], W, 12))
    # juba de penas: fileiras que descem da nuca, cada uma por cima da de baixo
    hb = 'HairBack' if 'HairBack' in M.J else 'Head'; k = 0
    for j, (n, ab, z, c, la, sa) in enumerate(((3, 26, -112, 58, 13, 26), (4, 34, -84, 56, 14, 25), (5, 52, -57, 54, 14, 22), (6, 66, -30, 50, 14, 16), (7, 80, -4, 46, 13, 8))):
        for i in range(n):
            a = 180+((i/(n-1))*2-1)*ab; s = np.sign(a-180) or 1; p = f((a-360 if a > 180 else a), e0+min(-z-14, 16) if 0 else e0+10, ELMO-3); d = norma((p-cen)*[1, 1, 0]); p = np.array([p[0]*(1-.004*max(-z, 0)), p[1], M.zy(e0)+z+20])+d*(8+(-z)*.09); dn = norma(-UP+d*(.42+.004*(z+112))+np.array([-s*0, 0, 0])); w = float(suave(0, 90, -z)); L.append(mecha(f'pena{k}', 'pena', [p+UP*10+d*1.5, p+d*4, p+d*6+dn*c*.5, p+d*9+dn*c], la*1.15, 5.5, np.cross(d, UP), {'Head': 1-.6*w, hb: .6*w} if hb != 'Head' else W, 6, 6, 1.6, forma=(.75, 1, .95, .55, .02))); k += 1
    return L
def cabelo(M, m):
    V, W = cabelo_do_elmo(M, m, concha(M, _bordas(M), True), 6.5, dict(masculino=1., feminino=1., robusto=1.)); tp = np.array([m['tipos'][i] for i in m['TP']]); k = np.unique(m['T'][np.isin(tp, CABELO)]); V[k, 2] = np.minimum(V[k, 2], M.zy(M.D['rosto'][0][0])-1); return V, W      # nada fura o topo
def peitoral(M, P):
    L = malha_tronco(M); g = M.g; yt, yb, y1 = M.yt, M.yb, M.yb1; h = yb-yt; W = M.w_tronco
    for p in L: p.tipo = 'manga' if p.nome.startswith('manga') else 'tronco' if p.nome == 'tronco' else p.tipo
    L += gola(M, P, 19, 26, 13., False); D = M.D
    # beira de baixo em bico
    C = np.array([M.tronco(yb+3+16*max(1-min(a, 360-a)/60, 0), a, 1.5) for a in np.arange(26)*360/26]); L.append(aro('beira', 'cera', C, 5., 4., UP, W, 7))
    r = 30*g**.7; c0 = frente(M, 0, yt+h*.40, 0.); c = c0+FR*(r*.60); L += lampiao('lamp', c, r, 44*g**.7, presa(M, c0), 8); L.append(torno('presilha', 'ouro', frente(M, 0, yt+h*.05, 1.), norma(np.array([0, -1, .4])), UP, [(-4, 9), (6, 9), (9, 5)], W, 9))
    # asas de cera quente
    o = M.p('RightUpperArm'); k = dict(masculino=1., feminino=.95, robusto=1.32)[M.n]; WO = {'RightShoulder': .45, 'RightUpperArm': .55}; q = lambda x, y, z: o+np.array([x, y, z])*k; ap = q(10, 0, 38); pts = [q(24, -47, -2), q(3, -58, -34), q(-34, -42, -44), q(-82, -14, -38), q(-82, 14, -38), q(-34, 42, -44), q(3, 54, -34), q(24, 44, -2)]
    go = lambda u: 15*k*max(np.exp(-((u-.5)/.14)**2), 0)-3; a, R, B = asa('asa', 'asa', 'ouro', ap, pts, q(-12, 0, -30), WO, 5.2*k**.5, 15*k, .12, 0, 9, 7, go); par(L, a)
    for i, b_ in enumerate(B): par(L, cano(f'gota{i}', 'ouro', b_, 3.8*np.r_[1, .8, 1.15, 1.6, 1.15, .8, 1], 3.6*np.r_[1, .8, 1.1, 1.5, 1.1, .8, 1], FR, 6, WO, 1.6))
    par(L, [bola('no_f', 'ouro', q(15, -25, 28), 10*k**.5, WO), bola('no_t', 'ouro', q(15, 25, 28), 10*k**.5, WO)]); par(L, cano('arco', 'ouro', linha([q(16, -24, 26), ap+UP*3, q(16, 24, 26)], 7), 5., 5., [1, 0, 0], 7, WO)); return L+punho(M, 'cinza', None)
def calca(M, P):
    D = M.D; g = M.g; L = pernas(M, 'cinza'); T = T_(M); yb, y1 = M.yb, M.yb1; ye = max(t[0] for t in D['saia']); hs = (ye-y1)/110; wf = w_frente(M, 78*g)
    def W(V):                                            # na frente a saia e inteira: passa de um lado para o outro aos poucos, sem a fenda do casaco
        a = np.degrees(np.arctan2(abs(V[:, 0]), -(V[:, 1]-M.yy(D['ym'])))); return [mistura((k, p), (1-k, q)) for x, p, q in zip(a, wf(V), w_saia(M, V)) for k in [1-float(suave(35, 75, x))]]
    # saia de cera
    GS = [(0, 34, 24), (38, 12, 9), (59, 44, 10), (82, 16, 10), (104, 38, 10), (127, 14, 10), (149, 42, 10)]; GS += [(360-a, l-6*(i % 2), w) for i, (a, l, w) in enumerate(GS[1:])]+[(180, 24, 16)]; A, f = gotas([(a, l*hs, w) for a, l, w in GS], 48*hs); sup = lambda y, a, e: T(y, a, 4+e+5*float(suave(y1, ye, y))); h = lambda a: f(a)+8; h.base = f.base; s = cera('saia', 'cera', sup, y1-6, A, h, W, 4., dentro=-5.); L.append(s)
    # cinto de gaiola
    an = np.arange(26)*360/26; Rr = np.array([[T(y, a, e) for a in an] for y, e in ((yb-6, 1.5), (yb-6, 5), (y1, 6), (y1, 2))]); V, F, U = anel(Rr); L.append(cola(Peca('cinta', 'cera', 'uniforme', V, F, U, 1.3), W))
    for i, y in enumerate((yb-6, y1+2)): L.append(aro(f'cinto{i}', 'ouro', np.array([T(y, a, 10.) for a in an]), 6.2*g**.5, 5.6, UP, W, 8))
    for i in range(14): a = (i+.5)*360/14; L.append(cano(f'grade{i}', 'ouro', np.array([T(y, a, 9.5) for y in (yb-6, (yb+y1)/2, y1+2)]), 3.6*g**.5, 3.4, FR, 5, W))
    # anel de cera na coxa
    yp = D['perna'][0][0]; k = (D['juntas']['joelho'][1]-yp)/137; A, f = gotas([(a, l*k, w) for a, l, w in ((8, 26, 15), (48, 14, 12), (82, 34, 14), (122, 18, 13), (160, 34, 15), (204, 16, 14), (244, 38, 14), (284, 18, 12), (322, 46, 15))], 20*k); par(L, cera('coxa', 'cera', lambda y, a, e: M.perna(y, a, e), yp+4*k, A, f, M.w_perna, 4.)); return L
def luvas(M, P):
    l = Luva(M); g = M.g**.5; L = []; par(L, l.mao('cera')); par(L, l.tubo('cera', .10, 3.)); z = np.linalg.norm(l.J[2]-l.J[1]); A, f = gotas([(a, h, w) for a, h, w in ((0, 26, 22), (58, 12, 18), (108, 24, 20), (168, 12, 20), (228, 24, 20), (290, 12, 22))], 15); par(L, cera('cera', 'cera', lambda y, a, e: l.pt(.04+y/z, a, e+1.5), 0., A, f, l.W, 4.))
    for i, k in enumerate((.60,)): par(L, l.aro(f'aro{i}', 'ouro', k, 5.6*g, 5.2*g, 7.))
    par(L, l.aro_m('aro_m', 'ouro', 5, 6*g, 5.2*g, 5.)); a0, a1 = l.a(.60, 7.), l.m(1., 5, 5.)
    par(L, [cano(f'grade{i}', 'ouro', np.array([a0[i], a1[i]]), 2.9, 2.9, norma(a0[i]-a0.mean(0)), 5, l.WL) for i in range(0, 16, 2)]); return L
def botas(M, P):
    b = Bota(M); g = M.g**.5; L = []; y0 = M.D['juntas']['joelho'][1]+34; yn = b.yf-14; pe = b.pe('pe', 'ouro', 1.4); par(L, pe); par(L, b.solado('ouro', 17, 2.6)); par(L, b.cano('cera', [(y0, 4.5), (y0+40, 3.6), (b.y0+6, 3.8), (yn, 3.6)])); A, f = gotas([(a, h, w) for a, h, w in ((352, 32, 16), (38, 12, 14), (80, 26, 16), (124, 12, 15), (168, 28, 16), (214, 12, 15), (258, 26, 16), (306, 12, 14))], 19); par(L, cera('cera', 'cera', lambda y, a, e: M.perna(y, a, e+2.5), y0, A, f, b.W, 4.5))
    for i, y in enumerate((y0+76, y0+128)): par(L, b.aro(f'aro{i}', 'ouro', y, 5.6*g, 5.*g, 4.8))
    return L
def _pe(s, T):                                           # cano de cera e biqueira dourada
    s.p_cera(T); b = Bota(s.M); q = T.P[:, :2]-b.jz[:2]; c, n = np.cos(-b.gi), np.sin(-b.gi); y = b.jz[1]+q[:, 0]*n+q[:, 1]*c; x = b.jz[0]+q[:, 0]*c-q[:, 1]*n+s.M.D['pex']; d = y-s.M.yy(b.f+42)+(x/b.w)**2*16; o, so, br = COR['ouro']; T.tinta(o, d); T.tinta(so, np.maximum(d, (T.n@norma([-.28, -.42, .86])+.16)*13)); T.tinta(br, np.maximum(d, abs(x+b.w*.25+(y-s.M.yy(b.f+20))*.2)-3)); T.tinta(TINTA, abs(d)-.9)
Pinta.p_pe = _pe
TEX = dict(calca=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
