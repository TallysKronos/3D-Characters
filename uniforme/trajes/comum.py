"""Ferramentas dos trajes de ambiente (mergulho, gelo e lava). Cada traje e uma peca UNICA, como o espacial, e usa a oficina dele e das armaduras.
As pranchas estao na escala do tamer masculino: as medidas nos scripts sao os pixels da prancha (linha y; x a partir do meio; p = perfil) e Med as leva para cada corpo."""
import sys, os
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'traje_espacial')]
from traje import *
del vidro, cabelo, textura_vidro                     # sao do espacial; cada traje daqui define os seus, se tiver
AQ = os.path.dirname(os.path.abspath(__file__))
MASC = medidas.TODOS['masculino']; LZ = norma([-.28, -.42, .86])
def marcos(D): J = D['juntas']; return [D['tronco'][0][0]-278, D['tronco'][0][0], sum(D['cinto']['y'])/2, D['cavalo'], J['joelho'][1], J['tornozelo'][1], D['sola']]
class Med(Medida):
    def __init__(s, M):
        super().__init__(M); a, b = marcos(MASC), marcos(M.D); s.Y = curva(a, b); s.k = float(M.tronco(s.Y(330), 90)[0])/66.57; s.X = lambda x: x*s.k; s.zo = M.yy(M.D['ym']); e, em = M.D['olho']['c'][1], MASC['olho']['c'][1]; s.H = lambda y: y+e-em; r, rm = M.D['rosto'][4][5], MASC['rosto'][4][5]; s.P = lambda p: M.yy(p+r-rm); s.r = M.g**.5
    def h(s, x, y, p): return np.array([x, s.P(p), s.M.zy(s.H(y))])                  # ponto da cabeca
    def volta(s, y, a): y = s.Y(y); p, q, r = s.M.tronco(y, a), s.M.tronco(y, a+4), s.M.tronco(y, a-4); d = q-r; return p, norma([d[1], -d[0], 0])*(1 if (d[1]*(p[0])-d[0]*(p[1]-s.zo)) > 0 else -1)       # ponto em volta do tronco (sem esbarrar no braco)
    def ombro(s, x, y, q): return s.toca([s.X(x), s.zo, s.M.zy(s.Y(y))], [0, -np.cos(G(q)), np.sin(G(q))])
def limpos(L): return [z for z in L if z[0] is not None]
def corpo_base(M, P, m):
    """macacao justo: tronco, mangas e calca; o resto e medido por cima dele"""
    L = malha_tronco(M)
    for p in L: p.tipo = 'manga' if p.nome.startswith('manga') else p.tipo
    q = [infla(M.org['bacia'], 0, 'calca', grupo='calca'), infla(M.org['perna'], 0, 'perna', grupo='calca')]; q[0].dens = q[1].dens = 1.3; q.append(q[1].espelho('perna_e')); L += q
    for p in L:                                          # a barra do tronco entra por baixo da calca, escondida pelo cinto
        if p.nome == 'tronco': k = np.clip((M.zy(M.yb1-1)-p.V[:, 2])/3, 0, 1); d = p.V[:, :2]-[0, m.zo]; p.V[:, :2] -= norma(d)*(5*k)[:, None]
    m.corpo(L); return L
class Tinta2(Tinta):
    giro = Pinta.giro
    def linha(s, T, cor, d): T.tinta(cor, d)
    def faixa(s, T, c, d, corte=-.22, ink=1.5):
        """pinta onde d < 0 com cor, sombra e um risco na beira"""
        if ink: T.tinta(TINTA, d-ink)
        b, so, _ = s.C[c]; T.tinta(b, d); T.tinta(so, np.maximum(d, (T.n@LZ-corte)*13))
    def no_braco(s, T):
        """t (0 ombro, 1 punho), angulo (0 = fora, 90 = frente), y a partir do meio e distancia em px ao longo do braco"""
        M = s.M; q = np.linspace(0, 1, 40); O, I = np.array([M.braco(t, 0) for t in q]), np.array([M.braco(t, 180) for t in q]); C = (O+I)/2; P = np.c_[-abs(T.P[:, 0]), T.P[:, 1:]]; ax = norma(C[-1]-C[0]); k = (C-C[0])@ax; w = (P-C[0])@ax; t = np.interp(w, k, q); c = np.stack([np.interp(t, q, C[:, j]) for j in range(3)], 1); h = np.stack([np.interp(t, q, (O-I)[:, j]) for j in range(3)], 1); u = ((P-c)*norma(h)).sum(1); return t, np.degrees(np.arctan2(-(P[:, 1]-c[:, 1]), u)) % 360, P[:, 1]-c[:, 1], w
    def divisa(s, T, t0=.20):
        """a divisa amarela da manga"""
        t, a, v, w = s.no_braco(T); M = s.M; g = M.g**.6; L = np.linalg.norm(M.braco(1, 0)-M.braco(0, 0)); d = np.maximum(abs(w-L*t0-abs(v)*.62)-6.2*g, abs(v)-19*g); d = np.where((a < 80) | (a > 280), d, 9); T.tinta(TINTA, d-1.4); T.tinta('FFD928', d); T.tinta('DDA414', np.maximum(d, (T.n@LZ+.1)*13))
    def na_perna(s, T): y = s.M.D['sola']-T.P[:, 2]; a, x = s.giro(T, y); return s.inv(y), a
    def inv(s, y): q = np.linspace(0, 985, 400); return np.interp(y, s.m.Y(q), q)      # linha do corpo -> linha da prancha
    def p_lente(s, T): c = s.C['ciano']; T.tinta(c[0], T.t*0-9); T.tinta(c[1], (T.n@LZ+.12)*13); T.tinta(c[2], (.90-T.n@norma([-.42, -.62, .66]))*30)
    def p_bolsa(s, T): s.mat(T, 'cinza', -.25, .95)
def lente(nome, aro_, c, n, r, W, up=UP):
    """botao de vidro turquesa com aro"""
    n = norma(n); return [torno(nome+'_a', aro_, c, n, up, [(-6, r*1.02), (2, r*1.10), (4.5, r*1.02), (4.8, r*.74)], W, 16, dens=1.8), torno(nome, 'lente', c, n, up, [(2, r*.82), (5.4, r*.72), (8, r*.42), (8.8, 1.)], W, 14, dens=2.4)]
def cinto(M, m, tipo='preto', fecho='metal', e=4.4, boca=(15, 13)):
    y0, y1 = M.yb+1, M.yb1-1; an = np.arange(28)*360/28; f = lambda y, z: np.array([M.tronco(y, a, z) for a in an]); A = np.array([f(y0, -1), f(y0+.5, e-1.4), f(y0+3, e), f(y1-3, e), f(y1-.5, e-1.4), f(y1, -2)]); V, F, U = anel(A); L = [cola(Peca('cinto', tipo, 'uniforme', V, F, U, 1.4), M.w_tronco)]; c = M.tronco((y0+y1)/2, 0, e+1.5); W = M.w_tronco(np.array([c]))[0]
    if fecho: L.append(fivela('fecho', c, UP, np.array([0, -1., 0]), boca[0]*m.r, boca[1]*m.r, W, 2.9)); L.append(caixa('pino', 'metal', c+[0, -.5, 0], (2., 2., boca[1]*.8*m.r), W, 8, 6.))
    return L
def bolsa(M): return [infla(M.org[a], 0, t) for a, t in (('bolsa', 'bolsa'), ('aba', 'bolsa'), ('botaob', 'metal'))]       # a mesma bolsa do uniforme, que balanca pelo osso Bag
def luva_mao(l, tipo): return l.mao(tipo)
def pele_pescoco(M, tipo, linhas, dens=1.4, nome='pescoco', n=20):
    """gola em volta do pescoco: linhas = [(anel do rosto, y a partir dele, folga)]"""
    R = M.D['rosto']; an = np.arange(n)*360/n; vo = lambda q, y, e: np.array([[np.sin(G(a))*(q[3]+e), M.yy((q[1]+q[6])/2)-np.cos(G(a))*((q[6]-q[1])/2+e), M.zy(y)] for a in an]); A = np.array([vo(R[i], R[i][0]+dy, e) for i, dy, e in linhas]); V, F, U = anel(A); return cola(Peca(nome, tipo, 'uniforme', V, F, U, dens), w_pescoco(M))
def w_pescoco(M): R = M.D['rosto']; return lambda V: [mistura((k, {'Neck': 1.}), (1-k, {'Chest': 1.})) for v in V for k in [float(suave(M.zy(R[-1][0]+14), M.zy(R[-2][0]), v[2]))]]
def w_correia(M, m):
    """correia de mochila: presa ao tronco ate o peito, e so no alto acompanha o ombro (senao o braco erguido estica a correia)"""
    a, b = M.zy(m.Y(345)), M.zy(m.Y(300)); return lambda V: [mistura((1-k, t), (k, p)) for v, t, p in zip(V, M.w_tronco(V), m.pesos(V)) for k in [float(suave(a, b, v[2]))]]
def w_caminho(C, K):
    """peso ao longo de um tubo: K = [(0 a 1, {osso: peso})]"""
    q = np.linspace(0, 1, len(C))
    def f(V):
        o = []
        for v in V:
            t = q[int(np.argmin(((C-v)**2).sum(1)))]; i = min(max(int(np.searchsorted([k for k, _ in K], t))-1, 0), len(K)-2); a, b = K[i], K[i+1]; z = float(np.clip((t-a[0])/(b[0]-a[0]), 0, 1)); o.append(mistura((1-z, a[1]), (z, b[1])))
        return o
    return f
def mangueira(nome, tipo, P, r, W, n=26, gomo=.17):
    C = linha(P, n); ra = r*(1+gomo*np.where(np.arange(n) % 2, 1, -1)); lado = norma(np.cross(np.gradient(C, axis=0).mean(0)+[.01, .02, 0], [.3, .2, 1.])); return cano(nome, tipo, C, ra, ra, lado, 8, W(C) if callable(W) else W, 1.4)
def tecido(nome, tipo, sup, ys, W, n=20, dens=1.4): A = np.array([[sup(y, a, e) for a in np.arange(n)*360/n] for y, e in ys]); V, F, U = anel(A); return cola(Peca(nome, tipo, 'uniforme', V, F, U, dens), W)
# ---------------------------------------------------------------- vidro
def cupula(f, c, W={'Head': 1.}, k=9, n=36, tr=2.4):
    """vidro em bolha: f(r, psi, e) = ponto, r de 0 (meio) a 1 (beira). Devolve a malha e os triangulos de fora e de dentro"""
    ps = np.arange(n)*360/n; V, U, N, T, te, td, B = [], [], [], [], [], [], 0
    for e, sinal, lista in ((0., 1, te), (-1., -1, td)):
        rs = np.sin(np.linspace(.0, 1, k)*np.pi/2); P = np.array([[f(max(r, .004), a, e) for a in ps] for r in rs]); Q = P.reshape(-1, 3); uv = np.array([[.5+.49*r*np.sin(G(a)), .5+.49*r*np.cos(G(a))] for r in rs for a in ps]); nn = np.zeros_like(Q); L = []
        for r in range(k-1):
            for j in range(n):
                d = (j+1) % n; q = [r*n+j, r*n+d, (r+1)*n+d, (r+1)*n+j]
                for t in ((q[0], q[1], q[2]), (q[0], q[2], q[3])):
                    x = np.cross(Q[t[1]]-Q[t[0]], Q[t[2]]-Q[t[0]])
                    if np.linalg.norm(x) < 1e-3: continue
                    s = np.sign(x@(Q[list(t)].mean(0)-c))*sinal; t = t if s > 0 else t[::-1]; nn[list(t)] += x*s; L.append(t)
        for t in L: lista.append(len(T)); T.append([B+i for i in t])
        V.append(Q); U.append(uv); N.append(norma(nn)); B += len(Q)
    T = np.array(T); U = np.vstack(U); V = np.vstack(V); return dict(V=V, N=np.vstack(N), T=T, TU=U[T], W=[W]*len(V)), np.array(te), np.array(td)
def tela_vidro(cor, a0, a1, brilhos, dentro, z=512, faixas=()):
    """texturas RGBA de fora e de dentro. brilhos = [(x, y, rx, ry, giro)] em -1..1; faixas = [(x0, largura, inclina, alfa)]"""
    y, x = np.mgrid[0:z, 0:z]/(z/2)-1; u, v = x/.98, -y/.98; r = np.hypot(u, v); a, b = np.zeros((z, z, 4)), np.zeros((z, z, 4)); a[..., :3] = cor; a[..., 3] = a0+(a1-a0)*suave(.55, 1., r); so = lambda d: np.clip(.5-d*z/3, 0, 1)
    for x0, w, i, f in faixas: k = (so(abs(u-x0-v*i)-w)*(r < .97))[..., None]; a = a*(1-k)+np.r_[np.array(cor)*.35+255*.65, f]*k
    for cx, cy, rx, ry, g in brilhos: c, s = np.cos(G(g)), np.sin(G(g)); p, q = (u-cx)*c+(v-cy)*s, -(u-cx)*s+(v-cy)*c; k = so((np.hypot(p/rx, q/ry)-1)*min(rx, ry))[..., None]; a = a*(1-k)+np.array([255, 255, 255, 225.])*k
    b[..., :] = dentro; return a.clip(0, 255).astype(np.uint8), b.clip(0, 255).astype(np.uint8)
def so_cabelo(m): tp = np.array([m['tipos'][i] for i in m['TP']]); return np.unique(m['T'][np.isin(tp, CABELO)]), tp
