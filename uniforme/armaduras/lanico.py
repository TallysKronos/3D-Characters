"""Set Lanico, pela prancha refs/campos-da-alma/03-*: capuz de la com orelhas de lobo, poncho creme de zigue-zague com laco vermelho, blusa com barra de la, luva e bota escuras de punho de la, calca roxa."""
from roupa import *
COR = dict(pano=('3F3841', '29232C', '625865'), la=('FBECD4', 'DDC2A2', 'FFF9EC'), creme=('FBECD4', 'DDC2A2', 'FFF9EC'), verm=('D8282E', '9E1722', 'F4625E'), calca=('4D3445', '34222F', '6E4F64'), luva=('3F3841', '29232C', '625865'), noite=('8D7565', '6E5A4E', 'A9907E'), cinza=('4A4644', '312E2D', '6B6663'), gola=('3F3841', '29232C', '625865'))
class Pinta(Pano):
    LISO = dict(la=('la', -.15, .97), verm=('verm', -.15), escuro=('pano', -.2), sola=('cinza', -.3), manga=('pano', -.2), camisa=('la', -.2), dedo=('luva', -.2), perna=('calca', -.2))
    gola_pele = False
    def __init__(s, M): super().__init__(M, COR)
    def p_capuz(s, T): s.mat(T, 'la', -.15)
    def p_perna(s, T): s.mat(T, 'calca', -.2); a, y = s.na_perna(T); T.tinta(COR['calca'][1], abs(a)*.5-.7, (y > 500)*1.); T.tinta(COR['calca'][1], abs(abs(a)-180)*.5-.6, (y > 540)*1.)
    def p_mao(s, T): s.mat(T, 'luva', -.2)
    def p_pe(s, T):
        s.mat(T, 'pano', -.2); X, Y, H, L = s.pe_xy(T); q = (np.mod(X, 15) < 10)*1.; s.forma(T, np.maximum(abs(Y-.33*L+X**2*.004)-2.6, abs(np.mod(X+7.5, 15)-7.5)-5.4), 'verm', (T.n[:, 2] > .05)*1., .9); s.tracos(T)
    def p_cano(s, T): s.mat(T, 'pano', -.2); s.tracos(T)
    def tracos(s, T): X, Y, H, L = s.pe_xy(T); s.forma(T, np.maximum(abs(X)-2.7, abs(np.mod(H, 17)-8.5)-5.6), 'verm', (T.n[:, 1] < -.1)*(H > 38)*1., .9)
MATERIAIS = ('capuz:tecido beira:la gola_la:la gola_l1:la gola_l2:la poncho:capa poncho_v:tecido tronco:tecido manga:manga barra_l:la punho:la boca:la mao:couro bacia:tecido perna:calca bota:tecido cano:tecido borla:pelo', 'la:la verm:laca escuro:tecido solado:liso sola:liso noite:nada')
def _capuz(M):
    """capuz: ovo em volta da cabeca, aberto na frente. b = 0 na frente, 180 na nuca; t = volta da abertura (0 = alto)"""
    D = M.D; e0 = D['olho']['c'][1]; t0 = D['rosto'][0][0]; R = float(max(r[3] for r in D['rosto'])); ca, pe = pelo_(M); c = centro(M); c = np.array([c[0], c[1]+4, M.zy(e0+4)]); fz = M.yy(D['rosto'][4][1]); rx = R+(27 if M.n != 'feminino' else 29); zf = c[1]-fz+30; zb = M.yy(max(r[6] for r in D['rosto']))-c[1]+(26 if M.n != 'robusto' else 22); up = M.zy(t0)-c[2]+24; dn = c[2]-M.zy(M.yt-6)
    def S(b, t, e=0.): s, co = np.sin(G(b)), np.cos(G(b)); ct = np.cos(G(t)); v = np.array([rx*s*np.sin(G(t))*(1-.10*max(-ct, 0)), -(zf if co > 0 else zb)*co, (up if ct > 0 else dn)*s*ct]); n = norma(v/np.array([rx, zf if co > 0 else zb, up if ct > 0 else dn])**2); return c+v+n*e
    return S, c
ABRE = 56
def cabelo(M, m):
    S, c = _capuz(M); t = np.arange(0, 360, 15.); A = np.array([[S(b, x) for x in t] for b in (4, 20, ABRE, 75, 95, 115, 135, 155, 172)]); V, F, U = anel(A, tampa0=True, tampa1=True); TE = triangulos([Peca('g', 'g', 'uniforme', V, F, U)]); c0 = centro(M); tp = np.array([m['tipos'][i] for i in m['TP']]); k = np.unique(m['T'][np.isin(tp, CABELO)]); V = m['V'].copy(); W = list(m['W']); q = V[k]-c0; d = np.linalg.norm(q, axis=1); r = q/d[:, None]; L = raio(TE, c0, r)-9; pe = raio(pelo_(M)[1], c0, r); L = np.where(np.isfinite(L), np.maximum(L, np.where(np.isfinite(pe), pe+1.5, 0)), d); V[k] = c0+r*np.minimum(d, L)[:, None]
    for j in k: W[j] = {'Head': 1.}
    return V, W
def capacete(M, P):
    S, c = _capuz(M); k = P.R.r**.5; t = np.arange(0, 360, 15.); L = []; WH = lambda V: [mistura((1-q, {'Head': 1.}), (q, {'Neck': .6, 'Chest': .4})) for v in np.atleast_2d(V) for q in [float(suave(c[2]-45, c[2]-92, v[2]))]]
    ond = lambda b, x: 2.2*np.sin(G(b*5))*np.sin(G(x*.5))**2+1.4*np.sin(G(x*4+b*3))
    A = np.array([[S(b, x, ond(b, x)) for x in t] for b in (ABRE, 66, 78, 90, 102, 114, 126, 138, 150, 162, 173)]); V, F, U = anel(A, tampa1=True, fora=None); F, U = orienta(V, F, U, lambda K: K-c); L.append(cola(Peca('capuz', 'capuz', 'uniforme', V, F, U, 1.3), WH)); A = np.array([[S(b, x, -7) for x in t] for b in (ABRE, 75, 95, 120, 145, 170)]); V, F, U = anel(A, tampa1=True, fora=None); F, U = orienta(V, F, U, lambda K: c-K); L.append(cola(Peca('forro', 'noite', 'uniforme', V, F, U, .7), WH))
    x = np.arange(0, 360, 7.5); C = np.array([S(ABRE, a, -1) for a in x]); m = 11*k*(1+.13*np.sin(G(x*12))); L.append(cano('beira', 'la', C, m, m, fora_de(C), 9, WH, 1.6, volta=True))
    n = norma([0, -.86, .5]); L.append(losan(P, 'losango', S(ABRE, 0)+n*10.5*k, n, UP, 15*k, 14*k, {'Head': 1.}, 'la', (COR['verm'][0], .72, 2.3), (-6, 1.5, 2.6)))
    a, b = S(92, 38, -8), S(92, 34, 50*k); orelha_lobo(P, L, a*[-1, 1, 1]+np.array([2*c[0], 0, 0]), b*[-1, 1, 1]+np.array([2*c[0], 0, 0]), 21*k, 9*k, 'escuro', 'verm', {'Head': 1.}); return L
def peitoral(M, P):
    R = P.R; r = R.r; ch = {'Chest': 1.}; L = camisa(M, P, 'camisa', 486, 7., None, 'manga'); L += punho(M, 'escuro', None); T = T_(M); a = np.arange(0, 360, 10.); C = np.array([T(R.Y(487), x, 6.*r) for x in a]); m = 1+.13*np.sin(G(a*9)); L.append(cano('barra_l', 'la', C, 7.5*r*m, 11*r*m, fora_de(C), 9, lambda V: w_saia(M, V), 1.4, volta=True)); L += gola(M, P, 3, 6, 18, False)
    y2 = lambda a: float(np.interp(abs(a), [0, 24, 50, 72, 92, 115, 140, 180], [458, 446, 414, 394, 390, 398, 424, 440]))
    s_rob = M.n == 'robusto'
    def zig(T, g):
        P.mat(T, 'la', -.15); n = 22; u = g['u']*n; z = abs(np.mod(u, 1)-.5)*2; d = abs(g['v']*g['L']-g['L']*.80-(z-.5)*24*r)-4.6*r; T.tinta(COR['pano'][0], d*.8); a_ = (g['u']-.5)*361; b = np.minimum(abs(a_-180), abs(a_+180)); q = abs(b)/(12 if s_rob else 17)+abs(g['v']-.40)*g['L']/33; T.tinta(COR['verm'][0], abs(q-1)*15-3.)
    q, sm = manto(M, P, 'poncho', 'la', -180.5, 180.5, lambda a: y2(a)+2.6*np.sin(G(a*14)), w_ombro(M, braco=.62), zig, 'la', larg=lambda a: .55+.40*np.sin(G(min(abs(a), 180)))**2, nu=57, nv=9, e0=9., fora=6.); L += q
    L += [rolo(M, P, 'gola_la', 'la', 12, 1.80, 17, 13, ch, 2., -13, 26), rolo(M, P, 'gola_l1', 'la', 3, 1.42, 13, 11, ch, 2., -9, 28), rolo(M, P, 'gola_l2', 'la', -7, 1.18, 12, 10, ch, 1.5, -6, 30)]
    c = sm(.5, .17, 7); q, fim = laco('lacov', 'verm', c, [0, -1, .2], UP, 24*r, ch, 2., .19, .38); L += q
    for i, p in enumerate(fim): L += borla(f'borla{i}', 'verm', p+UP*2, 6.4*r, 20*r, ch)
    return L
def calca(M, P): return calcao(M, P, 'perna', [(585, 2), (620, 4), (655, 5), (690, 6), (712, 7.5), (735, 5.5), (770, 6), (800, 7), (830, 5), (850, 7.5), (872, 4)], 1.5, 1.5)
def luvas(M, P):
    l = Luva(M); g = M.g**.5; L = []; par(L, l.mao('mao', 2.)); C = l.m(1., 0, 4.); an = np.arange(len(C)); C = np.array(C); par(L, cano('punho', 'la', C, 8*g, 12*g, fora_de(C), 9, l.WL, 1.6, volta=True)); return L
def botas(M, P):
    b, o = tenis(M, P, 884, 'cano', 'sola', 21, 4., 6., 6); k = P.R.r; L = []; o = [p for p in o if p.nome != 'boca']; C = b.volta(P.R.Y(884), 5*k); x = np.arange(len(C)); o.append(cano('boca', 'la', C, 9*k, 14*k, fora_de(C), 9, b.W, 1.6, volta=True)); par(L, o); return L
TEX = dict(peitoral=1024, calca=1024, capacete=1024, botas=1024)
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
