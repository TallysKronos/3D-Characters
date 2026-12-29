"""Lavra dos cajados: pecas recortadas direto da prancha (contorno, furos e cores vem do desenho) e infladas em relevo; hastes e pes torneados pela silhueta.
Medidas = pontos do painel da cabeca ampliada (o da direita) em refs/cajados/NN-Nome-Cajado.png. A vista inteira (a da esquerda) e trazida para a mesma escala por 'todo'.
-y = frente. Fundo das pecas (y) tambem em pontos."""
from oficina import *; from PIL import Image, ImageDraw, ImageFilter
CORES.update(tinta=('1B1420', '120D16', '2E2434'))
def lum(a): return a@np.array([.30, .59, .11])
def filtro(m, r, maior=True):
    if r <= 0: return m
    im = Image.fromarray((m*255).astype(np.uint8)); f = ImageFilter.MaxFilter if maior else ImageFilter.MinFilter
    while r > 0: k = min(r, 3); im = im.filter(f(2*k+1)); r -= k
    return np.asarray(im) > 127
def lacos(m, minimo):
    """contornos da mascara (de fora e de furos), em pontos"""
    m = np.pad(m, 1); ys, xs = np.nonzero(m); prox = {}
    for dy, dx, a, b in ((-1, 0, (0, 0), (1, 0)), (0, 1, (1, 0), (1, 1)), (1, 0, (1, 1), (0, 1)), (0, -1, (0, 1), (0, 0))):
        k = ~m[ys+dy, xs+dx]
        for y, x in zip(ys[k], xs[k]): prox.setdefault((x+a[0], y+a[1]), []).append((x+b[0], y+b[1]))
    o = []
    while prox:
        i = next(iter(prox)); c = [i]; p = i; ant = None
        while True:
            q = prox[p]; j = 0
            if len(q) > 1 and ant is not None: d = (p[0]-ant[0], p[1]-ant[1]); j = max(range(len(q)), key=lambda k: d[0]*(q[k][1]-p[1])-d[1]*(q[k][0]-p[0]))      # vira para dentro: separa pecas que so se tocam na quina
            n = q.pop(j); prox.pop(p) if not q else None; ant, p = p, n
            if p == i: break
            c.append(p)
        P = np.array(c, float)-1; a = abs((P[:, 0]*np.roll(P[:, 1], -1)-np.roll(P[:, 0], -1)*P[:, 1]).sum())/2
        if a >= minimo: o.append(P)
    return o
def alisa(P, k=2, tol=.9):
    Q = sum(np.roll(P, i, 0) for i in range(-k, k+1))/(2*k+1); n = len(Q); a = int(((Q-Q.mean(0))**2).sum(1).argmax()); Q = np.roll(Q, -a, 0); b = int(((Q-Q[0])**2).sum(1).argmax()); fica = {0, b}; pilha = [(0, b), (b, n)]; R = np.vstack([Q, Q[:1]])
    while pilha:
        i, j = pilha.pop()
        if j-i < 2: continue
        d = dseg(R[i+1:j], R[[i, j]]); k = int(d.argmax())
        if d[k] > tol: k += i+1; fica.add(k); pilha += [(i, k), (k, j)]
    return R[sorted(k for k in fica if k < n)]
def dentro(P, L):
    r = np.zeros(len(P), bool)
    for C in L:
        for a, b in zip(C, np.roll(C, -1, 0)): k = (a[1] > P[:, 1]) != (b[1] > P[:, 1]); r ^= k & (P[:, 0] < (b[0]-a[0])*(P[:, 1]-a[1])/(b[1]-a[1]+1e-12)+a[0])
    return r
def longe(P, L): return np.min([dseg(P, C, True) for C in L], 0)
def poligono(C, x0, y0, w, h): im = Image.new('L', (w, h), 0); ImageDraw.Draw(im).polygon([(x-x0, y-y0) for x, y in C], fill=255); return np.asarray(im) > 0
def amostra(A, X):
    h, w = A.shape[:2]; x, y = np.clip(X[:, 0]-.5, 0, w-1.001), np.clip(X[:, 1]-.5, 0, h-1.001); i, j = x.astype(int), y.astype(int); a, b = (x-i)[:, None], (y-j)[:, None]; return (A[j, i]*(1-a)+A[j, i+1]*a)*(1-b)+(A[j+1, i]*(1-a)+A[j+1, i+1]*a)*b
def preenche(A, ok, longe_=9):
    """cada ponto sem cor herda a do vizinho mais perto; bem longe de tudo, a cor mais comum da peca"""
    A = A.copy(); ok = ok.copy()
    if not ok.any(): return A
    q = (A[ok]//12).astype(int); v, n = np.unique(q[:, 0]*10000+q[:, 1]*100+q[:, 2], return_counts=True); comum = np.median(A[ok][(q[:, 0]*10000+q[:, 1]*100+q[:, 2]) == v[n.argmax()]], 0); volta = 0
    while not ok.all():
        volta += 1
        if volta > longe_: A[~ok] = comum; break
        for ax, d in ((0, 1), (0, -1), (1, 1), (1, -1)):
            r = np.roll(ok, d, ax); s = [slice(None)]*2; s[ax] = 0 if d > 0 else -1; r[tuple(s)] = False; n = r & ~ok; A[n] = np.roll(A, d, ax)[n]; ok |= n
    return A
def papel(I, claro):
    """fundo da prancha: branco sem cor nenhuma, em area larga; brilho de peca creme fica com a peca"""
    b = np.asarray(Image.fromarray(I.astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)), float); n = (b.min(2) > claro) & (b.max(2)-b.min(2) < 4.5); g = filtro(filtro(n, 4, False), 4); m = (I.min(2) > claro) & (I.max(2)-I.min(2) < 9)
    for _ in range(10): g = filtro(g, 1) & m
    return g
def ilhas(m, voltas=90):
    """numera as areas ligadas da mascara"""
    ys, xs = np.nonzero(m); L = np.zeros(m.shape, int); L[ys, xs] = np.arange(1, len(ys)+1)
    for _ in range(voltas):
        a = L.copy()
        for d, ax in ((1, 0), (-1, 0), (1, 1), (-1, 1)): L = np.where(m, np.maximum(L, np.roll(L, d, ax)), 0)
        if (a == L).all(): break
    return L
def brancos(I, cl):
    """branco pequeno: cercado de tinta e' papel; encostado numa cor e' brilho dela"""
    cl = cl.copy(); b = (I.min(2) > 243) & (I.max(2)-I.min(2) < 9) & (cl != -2); L = ilhas(b); viz = {}
    for d, ax in ((3, 0), (-3, 0), (3, 1), (-3, 1)):
        q = np.roll(L, d, ax); k = (q > 0) & ~b; u, n = np.unique(q[k]*100+cl[k]+2, return_counts=True)
        for a, c in zip(u, n): viz.setdefault(a//100, {}); viz[a//100][a % 100-2] = viz[a//100].get(a % 100-2, 0)+c
    novo = np.full(L.max()+1, -9)
    for i, v in viz.items(): t = sum(v.values()); c = {k: n for k, n in v.items() if k >= 0}; novo[i] = -2 if v.get(-1, 0)+v.get(-2, 0) > .5*t or not c else max(c, key=c.get)
    k = novo[L] > -9; k &= b; cl[k] = novo[L][k]; return cl
def donos(cl):
    """cada ponto de tinta passa para a cor mais perto: a divisa entre duas pecas fica no meio da linha do desenho"""
    ok = ~filtro(cl == -1, 1); d = cl.copy()
    for _ in range(14):
        if ok.all(): break
        for a, b in ((0, 1), (0, -1), (1, 0), (-1, 0)): r = np.roll(ok, (a, b), (0, 1)); n = r & ~ok; d[n] = np.roll(d, (a, b), (0, 1))[n]; ok = ok | n
    v = np.unique(d); K = np.stack([np.asarray(Image.fromarray(((d == k)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6)), float) for k in v]); return v[K.argmax(0)]
class Cajado(Arma):
    def __init__(s, nome, arq, cx, reg, fim, pega, cores, familias, tam=1.6, tex=2048, claro=243):
        """reg = (escala, x, y) do alinhamento da cabeca com a vista inteira; fim = (y de cima, y de baixo) e pega = y da mao, na vista inteira. familias = {nome: [cores medidas no desenho]}"""
        k, a, b = reg; Y = lambda y: (y-b)*k; Arma.__init__(s, nome, 'espada', 0, ((cx, Y(fim[1])), (cx, Y(fim[0]))), (cx, Y(pega)), tam, cores, tex, 1.); s.tipo = 'cajado'; s.cx = cx; s.I = np.asarray(Image.open(f'{AQ}/refs/cajados/{arq}-Cajado.png').convert('RGB'), float); s.fam = list(familias); s.td = ((cx-700)/k+a, b, k, 0.)
        h, w = s.I.shape[:2]; K = [(i, [int(c[j:j+2], 16) for j in (0, 2, 4)]) for i, f in enumerate(s.fam) for c in familias[f]]; D = np.stack([((s.I-np.array(c))**2).sum(2) for _, c in K]); s.cl = np.array([i for i, _ in K])[D.argmin(0)]; s.cl[s.I.max(2) < 56] = -1; s.cl[papel(s.I, claro)] = -2
        if 'negro' in s.fam: g = filtro(filtro(s.I.max(2) < 56, 5, False), 7) & (s.I.max(2) < 56); s.cl[g] = s.fam.index('negro')
        s.cl = brancos(s.I, s.cl); s.dono = donos(s.cl)
    def rec(s, limite, fams, y=0., esp=10., bis=12., borda=1.2, malha=26, fecha=1, mais=(), menos=(), dobra=None, verso=None, relevo=None, tol=.8, tras=1., minimo=150, sai=0, dens=2., dono='cab', furo=60, passo=26, alt=None, tapa=(), cobre=(), base=None):
        """recorta do desenho o que esta dentro de 'limite' e tem as cores de 'fams'. mais/menos = poligonos a juntar ou tirar; dobra(x, y) = quanto a peca vai para tras; esp = altura no meio; bis = largura da beira que sobe; relevo = [(x, y, raio, altura)]; tapa = familias de quem passa na frente: a peca segue inteira por baixo; cobre = o mesmo, por poligono; base = familias que podem pintar essa parte escondida"""
        todo = dono == 'todo'; f = s.td[2] if todo else 1.; L_ = np.asarray(limite, float); m0 = np.floor(L_.min(0)-12).astype(int); m0 = np.maximum(m0, 0); m1 = np.ceil(L_.max(0)+12).astype(int); x0, y0 = m0; w, h = np.minimum(m1, [s.I.shape[1], s.I.shape[0]])-m0
        cl = s.cl[y0:y0+h, x0:x0+w]; A = s.I[y0:y0+h, x0:x0+w]; lim = poligono(L_, x0, y0, w, h); ids = [s.fam.index(q) for q in ([fams] if isinstance(fams, str) else fams)]; do = s.dono[y0:y0+h, x0:x0+w]; M = np.isin(do, ids) & lim; M0 = M; tp = np.isin(do, [s.fam.index(q) for q in tapa]) & lim; tp = filtro(filtro(tp, 3), 3, False) & lim if tapa else tp
        for q in cobre: tp = tp | poligono(q, x0, y0, w, h)
        M = M | tp; bom = np.isin(cl, ids) & M; M = filtro(filtro(M, fecha), fecha, False) & lim; vis = M.copy()
        for q in mais: M = M | poligono(q, x0, y0, w, h)
        for q in menos: M = M & ~poligono(q, x0, y0, w, h)
        M = filtro(M, sai); 
        LL = lacos(M, 0); area = lambda P: (P[:, 0]*np.roll(P[:, 1], -1)-np.roll(P[:, 0], -1)*P[:, 1]).sum()/2; ff = [P for P in LL if (area(P) > minimo or area(P) < -furo)]
        L = [q for q in (alisa(P, 4, tol) for P in ff) if len(q) > 2]
        if not L: raise SystemExit(f'{s.nome}: recorte vazio perto de {L_.mean(0)}')
        N = filtro(M0, 7, False); fora = np.zeros_like(M0)
        for q in mais: fora |= poligono(q, x0, y0, w, h)
        fora = (fora | tp) & ~filtro(filtro(M0, 3, False), 3); 
        for q in cobre if base else (): fora = fora | poligono(q, x0, y0, w, h)          # com 'base', o que esta sob o poligono some mesmo que tenha a cor da peca
        bom = bom & ~filtro(fora, 2); limpo = bom & ~filtro(cl == -1, 2) & ~filtro(cl == -2, 2); limpo = limpo if limpo.sum() > 40 else bom; fc = filtro(filtro(fora, 8), 8, False) if fora.any() else fora; limpo = limpo & ~fc if (limpo & ~fc).sum() > 40 else limpo; fundo = preenche(A, limpo); fundo = fundo if base is None else np.where((filtro(fora, 3) | fc)[..., None], preenche(A, limpo & np.isin(cl, [s.fam.index(q) for q in base]), 4), fundo); ok = M0 & (cl != -2) & ~filtro(fora, 2) & ~(filtro(fora, 6) & (cl == -1)) & (~fc | (base is not None)); mo = np.asarray(Image.fromarray(fundo.astype(np.uint8)).filter(ImageFilter.GaussianBlur(2)), float); tinta = np.where(ok[..., None], A, mo); B = [reparte(q, passo/f) for q in L]; X = [np.vstack(B)]; nb = len(X[0]); bi = bis/f; ma = malha/f
        R = []
        for q in B:                                        # anel de dentro, no fim do bisel
            d = norma(np.roll(q, -1, 0)-q); n = np.stack([-d[:, 1], d[:, 0]], 1); n = norma(n+np.roll(n, 1, 0)); R.append(q+n*bi)
        R = np.vstack(R); R = R[dentro(R, L)]; R = R[longe(R, L) > bi*.8] if len(R) else R; u = L_.min(0); g = np.array([(x+(j % 2)*ma/2, yy) for j, yy in enumerate(np.arange(0, h, ma*.866)) for x in np.arange(0, w, ma)]); g = g[dentro(g, L)]; g = g[longe(g, L) > max(bi*1.15, ma*.45)] if len(g) else g; I = R
        def ralo(P, d):
            o = []
            for p in P:
                if not o or np.min(np.hypot(*(np.array(o)-p).T)) > d: o.append(p)
            return np.array(o).reshape(-1, 2)
        I = ralo(np.vstack([R.reshape(-1, 2), g.reshape(-1, 2)]), ma*.42); X = np.vstack([X[0], I]); quad = np.array([(-1e4, -1e4), (1e4, -1e4), (1e4, 1e4), (-1e4, 1e4)], float); T = triang(X, None, quad); T = T[dentro(X[T].mean(1), L)]
        d = np.r_[np.zeros(nb), longe(I, L)] if len(I) else np.zeros(nb); k = np.clip(d/bi, 0, 1); hh = borda+(esp-borda)*np.sqrt(1-(1-k)**2); G = X+m0; G = s.traz(G) if todo else G
        for x, yy, r, a in relevo or (): hh = hh+(d > 0)*a*np.clip(1-((G-[x, yy])**2).sum(1)/r**2, 0, 1)
        if alt is not None: hh = np.where(d > 0, hh+alt(G[:, 0], G[:, 1]), hh)
        do = np.full(len(X), float(y))+(0 if dobra is None else np.array([float(dobra(*p)) for p in G])); q = s.l2(G); n = len(X); fr = np.stack([q[:, 0], (do-hh)*s.esc, q[:, 1]], 1); at = np.stack([q[:, 0], (do+hh*tras)*s.esc, q[:, 1]], 1); T = [list(t) if np.cross(fr[t[1]]-fr[t[0]], fr[t[2]]-fr[t[0]])[1] < 0 else list(t[::-1]) for t in T]
        s.i += 1; tg = f'r{s.i}'; uv = np.stack([q[:, 0], -q[:, 1]], 1); V = np.vstack([fr, at]); F, U = [], []; i0 = 0; cen = G[:nb]
        for b in B:
            e = norma(np.roll(b, -1, 0)-b); nn = np.stack([-e[:, 1], e[:, 0]], 1); nn = norma(nn+np.roll(nn, 1, 0)); p = b+nn*(3.5/f)+m0; p = s.l2(s.traz(p) if todo else p); p = np.stack([p[:, 0], -p[:, 1]], 1); m = len(b)
            for i in range(m): j = (i+1) % m; F.append([i0+i, i0+j, n+i0+j, n+i0+i]); U.append(np.array([p[i], p[j], p[j], p[i]]))
            i0 += m
        def cor(T_, g_, img=tinta):
            P = s.px(T_); P = s.leva(P) if todo else P; T_.c[:] = amostra(img, P-m0)
        s.P.geo[tg] = (cor,); s.P.geo[tg+'w'] = (lambda T_, g_: cor(T_, g_, fundo),); w_ = cola(Peca(tg+'w', f'{tg}w@nada', 'uniforme', V, F, U, dens*.5), W0); w_.plano = False; s.L.append(w_)
        p = cola(Peca(tg, f'{tg}@nada', 'uniforme', fr, list(T), [uv[t] for t in T], dens), W0); p.plano = False; s.L.append(p); TT = [t[::-1] for t in T]; UU = [uv[t] for t in TT]
        if verso: c, _, mt = verso.partition('@'); r = cola(Peca(tg+'v', f'{c}@{mt or "nada"}', 'uniforme', at, TT, UU, dens*.45), W0); r.plano = False; s.L.append(r)
        else: r = cola(Peca(tg+'v', p.tipo, 'uniforme', at, TT, UU, dens), W0); r.uvde = p; r.grupo = p.grupo; r.plano = False; s.L.append(r)
        return p
    def traz(s, P): c, y, k, Y = s.td; return np.stack([(P[:, 0]-c)*k+s.cx, (P[:, 1]-y)*k+Y], 1)          # vista inteira -> painel
    def leva(s, P): c, y, k, Y = s.td; return np.stack([(P[:, 0]-s.cx)/k+c, (P[:, 1]-Y)/k+y], 1)
    def yt(s, y): return (y-s.td[1])*s.td[2]+s.td[3]
    def torneia(s, y0, y1, dono='todo', lados=12, faces=4, larg=None, chato=1., tol=.6, meia=None, dens=2., tampa=True, y=0., cx=None, passo=1.):
        """tornea a silhueta entre y0 e y1 (pontos do proprio painel) e repete o desenho em 'faces' lados. larg = [(y, raio)] se a silhueta estiver coberta; meia = ate onde procurar a silhueta"""
        todo = dono == 'todo'; c0 = (s.td[0] if todo else s.cx) if cx is None else cx; k = s.td[2] if todo else 1.; meia = meia or 60
        ys = np.arange(y0, y1+.01, passo); x0 = int(c0-meia); x1 = int(c0+meia)+1; cl = s.cl[:, x0:x1]; A = s.I[:, x0:x1]
        if larg is None:
            r = []
            for q in ys: l = cl[min(int(q), len(cl)-1)] != -2; i = int(c0-x0); a = i; b = i; 
            r = []
            for q in ys:
                l = cl[min(int(q), len(cl)-1)] != -2; a = b = int(c0-x0)
                while a > 0 and l[a-1]: a -= 1
                while b < len(l)-1 and l[b+1]: b += 1
                r.append((b-a+1)/2-1)
            r = np.maximum(np.array(r), .8)
        else: r = np.interp(ys, *np.array(larg, float).T)
        Q = np.stack([ys, r], 1); fica = {0, len(Q)-1}; pi = [(0, len(Q)-1)]
        while pi:
            i, j = pi.pop()
            if j-i < 2: continue
            d = dseg(Q[i+1:j], Q[[i, j]]); m = int(d.argmax())
            if d[m] > tol: m += i+1; fica.add(m); pi += [(i, m), (m, j)]
        Q = Q[sorted(fica)]; a0, a1 = int(max(y0-3, 0)), int(min(y1+4, len(cl))); sub = A[a0:a1]; cs = cl[a0:a1]; esc_ = (cs != -2); yy, xx = np.mgrid[0:a1-a0, 0:x1-x0]; rr = np.interp(yy+a0, ys, r); den = abs(xx+x0+.5-c0) < rr-(2. if todo else 4.); tinta = preenche(sub, esc_ & den)
        s.i += 1; tg = f't{s.i}'; g = lambda q: s.traz(np.array([[c0, q]], float))[0, 1] if todo else q; pf = [(-(g(q)-g(Q[0][0])), rad*k) for q, rad in Q]; pf = ([(pf[0][0], .01)] if tampa else [])+pf+([(pf[-1][0], .01)] if tampa else []); cxp = s.traz(np.array([[c0, y0]], float))[0] if todo else np.array([c0, y0]); c = s.p3([cxp], y*s.esc)[0]
        p = torno('t', f'{tg}@nada', c, UP, np.array([0, -1., 0]), [(a*s.esc, b*s.esc) for a, b in pf][::-1], W0, lados, chato, dens); p.nome = p.grupo = tg; p.plano = False; s.L.append(p); xe = c[0]
        def cor(T, g_):
            X = s.px(T); X = s.leva(X) if todo else X; th = np.degrees(np.arctan2(T.P[:, 0]-xe, -(T.P[:, 1]-y*s.esc))); v = 360/faces; th = (th+v/2) % v-v/2; ra = np.interp(X[:, 1], ys, r); u = np.sin(np.radians(th))/np.sin(np.radians(v/2)) if faces > 1 else np.sin(np.radians(th)); T.c[:] = amostra(tinta, np.stack([c0-x0+u*ra*.93, X[:, 1]-a0], 1))
        s.P.geo[tg] = (cor,); return p
    def contas(s, P, r, cor='ouro', vao=1., y=0., mat='ouro', alonga=1.35, n=6):
        """corrente de contas ovais pelo caminho P"""
        P = np.asarray(P, float); P = P if P.shape[1] == 3 else np.c_[P, np.zeros(len(P))]; L = np.linalg.norm(np.diff(linha(P, 60), axis=0), axis=1).sum(); m = max(2, int(round(L/(2*r*alonga*vao)))); Q = linha(P, m+1)
        for i in range(m): a, b = Q[i], Q[i+1]; c = (a+b)/2; e = r*alonga; s.giro((c[0], c[1], c[2]), [(-e, r*.35), (-e*.5, r*.93), (e*.5, r*.93), (e, r*.35)], cor, (a, b), y, n, mat, False, dens=1.2)
    def tubo(s, P, r, cor='ouro', y=0., mat=None, *a, **k): mat = mat or ('ouro' if cor == 'ouro' else 'metal' if cor == 'prata' else 'laca'); return Arma.tubo(s, P, r, cor, y, mat, *a, **k)
    def bola(s, p, r, cor='ouro', y=0., mat=None, *a, **k): return Arma.bola(s, p, r, cor, y, mat or ('ouro' if cor == 'ouro' else 'metal' if cor == 'prata' else 'laca'), *a, **k)
    def giro(s, p, perf, cor='ouro', eixo=None, y=0., n=10, mat=None, *a, **k):
        """p[1] = 0 e sem eixo: perf vem em y da prancha, de cima para baixo"""
        if eixo is None and p[1] == 0: perf = [(-y, r) for y, r in perf][::-1]
        perf = list(perf); perf = ([(perf[0][0], .4)] if perf[0][1] > 1 else [])+perf+([(perf[-1][0], .4)] if perf[-1][1] > 1 else [])
        return Arma.giro(s, p, perf, cor, eixo, y, n, mat or ('ouro' if cor == 'ouro' else 'metal' if cor == 'prata' else 'laca'), *a, **k)
    def espinha(s, x, y0, y1, r, cor, z=0., botao='ouro'):
        """haste que sobe por tras da cabeca, com botao na ponta"""
        q = r if np.ndim(r) else [r, r]; s.tubo([(x, y0, z), (x, (y0+y1)/2, z*.6), (x, y1, 0)], [q[0], (q[0]+q[-1])/2, q[-1]], cor, n=12); s.giro((x, 0, z), [(y0-22, .4), (y0-16, q[0]*.7), (y0-6, q[0]*1.12), (y0+5, q[0]*1.12), (y0+9, q[0]*.98)], botao, n=12)
    def penas(s, P, cor, z=0.):
        """penas ou folhas nas costas: P = [(x, y da raiz, comprimento, largura, inclinacao em graus, cor ou None)]"""
        for i, (x, y, h, w, g, c) in enumerate(P):
            a = np.radians(g); q = np.array([(0, -.06), (.42, .16), (.5, .45), (.3, .78), (0, 1.), (-.3, .78), (-.5, .45), (-.42, .16)])*[w, h]; q = q@np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])+[x, y]; s.placa(q, c or cor, (), 9, w*.3, (), z-i*.35, mat='tecido')
    def pingente(s, p, h, w, cor, y=0., moldura='ouro'): s.joia(p, h, w, cor, y, moldura, alto=.62, k=.72)
def cajado(f): f.cajado = True; return f
