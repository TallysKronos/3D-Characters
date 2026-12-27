"""Ferramentas das armaduras: superficies do corpo (tronco, braco, perna, cabeca), placas com espessura, tubos, mechas, cristais e a pintura chapada.
Tudo em pixels da prancha, como em corpo.py. Cada peca nasce com o peso do que esta por baixo, entao dobra junto com o corpo."""
import sys, os, copy, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); UN = os.path.join(AQ, '..'); sys.path[:0] = [UN]
from base import *
import medidas, corpo, cabeca, montagem, raster
from pintar import Tela, prepara
G = np.radians; TINTA = '14131A'
class Molde:
    """corpo original (juntas e medidas) e as consultas de superficie. e = quanto a peca fica por fora do tecido"""
    def __init__(s, n):
        s.n = n; s.D = D = medidas.TODOS[n]; s.c = corpo.Corpo(D); s.org = {p.nome: p for p in s.c.pecas}; s.cab = cabeca.Cabeca(s.c); s.J = s.c.J; s.p = s.c.p; s.yy, s.zy = s.c.yy, s.c.zy; s.nq = 2.25 if n == 'robusto' else 2.35; s.g = 1.28 if n == 'robusto' else 1.
        P = D['perna']; B = [q for q in D['bota'] if q[0] > P[-1][0]]; L = P+B; s.fp = [curva([q[0] for q in L], [q[k] for q in L]) for k in range(1, 5)]
        T = D['tronco']; s.yt, s.yb, s.yb1 = T[0][0], D['cinto']['y'][0], D['cinto']['y'][1]; M = D['manga']; q = np.linspace(0, 1, len(M)); s.fm = [curva(q, [m[k] for m in M]) for k in range(5)]
    def tronco(s, y, a, e=0.): w, f, b = [float(g(y)) for g in s.c.fT]; return np.array(s.c.secao(w+e, f-e, b+e, s.D['ym'], a, y+float(s.c.cai(y, a)), s.nq))
    def perna(s, y, a, e=0.):                            # lado direito da pessoa (x negativo). a: 0 = frente, 270 = fora
        o, i, f, t = [float(g(y)) for g in s.fp]; return np.array([-(o+i)/2+((o-i)/2+e)*np.sin(G(a)), s.yy((f+t)/2)-((t-f)/2+e)*np.cos(G(a)), s.zy(y)])
    def braco(s, t, a, e=0.):                            # t: 0 no ombro, 1 no punho. a: 0 = por fora/cima, 90 = frente, 180 = por dentro
        ox, oy, ix, iy, d = [float(g(t)) for g in s.fm]; my = s.D['mangay']; O, I = np.array([-ox, s.zy(oy)]), np.array([-ix, s.zy(iy)]); c, h = (O+I)/2, (O-I)/2; h = h*(1+e/np.linalg.norm(h)); q = c+h*np.cos(G(a)); return np.array([q[0], s.yy(my[0]+(my[1]-my[0])*t)-(d+e)*np.sin(G(a)), q[1]])
    def cabeca(s, th, l, e=0.):                          # th > 0 = esquerda da pessoa; l = linha do rosto (0 = alto)
        c = np.array([s.cab.X0, s.yy(s.D['rosto'][4][5]), s.zy(s.D['rosto'][4][0])]); p = s.cab.sup(th, l); d = p-c; d[2] *= 1 if d[2] > 0 else .25; return p+norma(d)*e
    def linha(s, y): R = s.D['rosto']; return float(np.interp(y, [r[0] for r in R[:9]], range(9))) if y < R[8][0] else float(np.interp(y, [r[4] for r in R[8:17]], range(8, 17)))
    # ---- pesos
    def w_tronco(s, V, ys=None, th=None):
        ys = s.D['sola']-V[:, 2] if ys is None else ys; th = np.degrees(np.arctan2(V[:, 0], -(V[:, 1]-s.yy(s.D['ym']))))%360 if th is None else th; W = s.c.peso_tronco(V, np.minimum(ys, s.yb1-3), th); bw = s.c.peso_bacia(V); r = []
        for w, b, y in zip(W, bw, ys): k = float(suave(s.yb1-6, s.yb1+40, y))*.8; r.append(mistura((1-k, w), (k, b)))
        return r
    def w_perna(s, V):
        cw = cadeia(V, [s.p('RightUpperLeg'), s.p('RightLowerLeg'), s.p('RightFoot')], ['RightUpperLeg', 'RightLowerLeg'], [0, 24, 0]); bw = s.c.peso_bacia(V); z = s.zy(s.D['perna'][0][0]); return [mistura((k, b), (1-k, c)) for v, b, c in zip(V, bw, cw) for k in [float(suave(z-28, z+22, v[2]))]]
    def w_braco(s, V): return cadeia(V, [s.p('RightUpperArm'), s.p('RightLowerArm'), s.p('RightHand')], ['RightUpperArm', 'RightLowerArm'], [0, 17, 0])
def cola(p, W): p.W = W(p.V) if callable(W) else [dict(W) for _ in p.V]; return p
def placa(nome, tipo, sup, nu, nv, e, W, fundo=-1.5, dens=2., cola_uv=True):
    """placa que acompanha o corpo: sup(u, v, afastamento) com u, v de 0 a 1; e = afastamento (numero ou funcao de u, v). As bordas dobram para dentro ate 'fundo', dando espessura"""
    us, vs = np.linspace(0, 1, nu), np.linspace(0, 1, nv); f = e if callable(e) else (lambda u, v: e); P = []
    for r in range(-1, nv+1):
        v = vs[min(max(r, 0), nv-1)]; P.append([sup(us[min(max(k, 0), nu-1)], v, fundo if (r in (-1, nv) or k in (-1, nu)) else f(us[k], v)) for k in range(-1, nu+1)])
    P = np.array(P, float); I = np.array([[sup(u, v, -20.) for u in np.r_[us[0], us, us[-1]]] for v in np.r_[vs[0], vs, vs[-1]]]).reshape(-1, 3); Q = P.reshape(-1, 3); m = lambda K: norma(np.array([(Q-I)[np.argmin(((Q-k)**2).sum(1))] for k in K])); V, F, U = anel(P, fecha=False, fora=m); q = cola(Peca(nome, tipo, 'uniforme', V, F, U, dens), W); q.dobra = (np.linalg.norm(P[1:-1, 1]-P[1:-1, 0], axis=1).max(), np.linalg.norm(P[1, 1:-1]-P[0, 1:-1], axis=1).max()); return q
def verso(nome, tipo, sup, nu, nv, W, fundo=0., dens=.6):
    """o lado de dentro de uma placa solta (aba, pano), que o jogo nao desenharia"""
    A = np.array([[sup(u, v, fundo) for u in np.linspace(0, 1, nu)] for v in np.linspace(0, 1, nv)]); I = np.array([[sup(u, v, fundo+9) for u in np.linspace(0, 1, nu)] for v in np.linspace(0, 1, nv)]).reshape(-1, 3); Q = A.reshape(-1, 3); V, F, U = anel(A, fecha=False, fora=lambda K: norma(np.array([(Q-I)[np.argmin(((Q-k)**2).sum(1))] for k in K]))); return cola(Peca(nome, tipo, 'uniforme', V, F, U, dens), W)
def cano(nome, tipo, C, ra, rb, lado, n, W, dens=2., volta=False):
    """tubo por C; volta=True fecha o anel"""
    C = np.asarray(C, float); L = np.broadcast_to(np.asarray(lado, float), C.shape)
    if volta: m = len(C); X = np.vstack([C[-2:], C, C[:3]]); LX = np.vstack([L[-2:], L, L[:3]]); f = lambda r: np.r_[np.broadcast_to(r, m)[-2:], np.broadcast_to(r, m), np.broadcast_to(r, m)[:3]]; B = tubo(X, f(ra), f(rb), LX, n)[2:m+3]; B[-1] = B[0]; V, F, U = anel(B)
    else: V, F, U = anel(tubo(C, ra, rb, L, n), tampa0=True, tampa1=True)
    return cola(Peca(nome, tipo, 'uniforme', V, F, U, dens), W)
def mecha(nome, tipo, pts, larg, esp, lado, W, n=8, m=8, dens=1.6, raiz=.8, forma=(.8, 1, .9, .52, .02)):
    """mecha de juba: curva pelos pontos, cheia no comeco e em ponta no fim; barriga chata e lombada em cima"""
    C = linha(pts, m); t = np.linspace(0, 1, m); k = np.interp(t, [0, .25, .55, .8, 1], forma if raiz == .8 else [raiz, 1, .9, .52, .02]); return cano(nome, tipo, C, larg*k, esp*np.sqrt(k), lado, n, W, dens)
def tranca(nome, tipo, C, r, W, voltas, dens=1.8, n=8):
    """corda torcida: um tubo que gira ao longo do caminho, com os gomos na silhueta"""
    C = np.asarray(C, float); T = norma(np.gradient(C, axis=0)); A = norma(np.cross(T, [0, 0, 1.] if abs(T[:, 2]).mean() < .5 else [1, 0, 0])); B = np.cross(T, A); a = np.arange(n)*2*np.pi/n; R = []
    for i in range(len(C)): f = voltas*2*np.pi*i/(len(C)-1); q = r*(1+.20*np.cos(2*(a-f))); R.append(C[i]+A[i]*(np.cos(a)*q)[:, None]+B[i]*(np.sin(a)*q)[:, None])
    V, F, U = anel(np.array(R), tampa0=True, tampa1=True); return cola(Peca(nome, tipo, 'uniforme', V, F, U, dens), W)
def cristal(nome, tipo, c, eixo, lado, h0, h1, larg, prof, W, dens=2.5):
    """losango lapidado: 6 lados, ponta em cima e embaixo"""
    eixo, lado = norma(eixo), norma(lado); fr = np.cross(eixo, lado); a = G(np.arange(6)*60+30); A = [[c+eixo*z+(lado*np.cos(x)*larg+fr*np.sin(x)*prof)*r for x in a] for z, r in ((h0, .04), (h0*.25, 1.), (h1*.12, 1.), (h1, .04))]; V, F, U = anel(np.array(A)); return cola(Peca(nome, tipo, 'uniforme', V, F, U, dens), W)
def flor(nome, tipo, c, fora, up, r, W):
    """no de corda em flor: quatro lacos e um miolo"""
    fora, up = norma(fora), norma(up); la = np.cross(up, fora); o = []
    for i in range(4):
        a = G(45+90*i); q = c+(la*np.cos(a)+up*np.sin(a))*r*.62; C = [q+(la*np.cos(x)+up*np.sin(x))*r*.36 for x in G(np.arange(7)*360/7)]; o.append(cano(f'{nome}{i}', tipo, C, r*.21, r*.21, fora, 5, W, volta=True))
    an = G(np.arange(6)*60); B = np.array([[c+fora*z+(la*np.cos(x)+up*np.sin(x))*r*k for x in an] for z, k in ((0, .34), (r*.3, .3), (r*.42, .1))]); V, F, U = anel(B, tampa1=True, fora=fora); o.append(cola(Peca(nome+'m', tipo, 'uniforme', V, F, U, 2.), W)); return o
def par(L, p):                                           # p = lado direito da pessoa; junta o espelho
    for q in p if isinstance(p, list) else [p]: q.nome += ''; L += [q, q.espelho(q.nome+'_e')]
def infla(p, e, tipo, nome=None, grupo=None):
    """copia de uma peca do uniforme, um pouco maior"""
    q = copy.deepcopy(p); N = np.zeros_like(q.V)
    for f, k in zip(q.F, normais_faces(q.V, q.F)): N[f] += k
    q.V = q.V+norma(N)*e; q.tipo = tipo; q.nome = nome or q.nome; q.uvde = None; q.lado = 0; q.grupo = grupo or q.nome; return q
# ---------------- elmo comum: todos os elmos partem desta casca, entao um so cabelo recolhido serve para qualquer um
ELMO = 8.5
def beira(M):
    D = M.D; oy = D['olho']['c'][1]; lb = M.linha(oy-dict(masculino=40, feminino=41, robusto=41)[M.n]); o = D['orelha'][7][1]; lq, ln = M.linha(o+14), M.linha(o+6); return curva([0, 34, 52, 66, 78, 96, 130, 180], [lb-.35, lb+.05, lb+.9, lq-1.2, lq, lq-.4, ln, ln]), lb       # testa, desce na frente da orelha e fecha a nuca
def casca(M, tipo, W={'Head': 1.}):
    """elmo aberto liso; devolve a peca, a funcao da superficie (angulo, 0 a 1 do alto a beira, afastamento) e os angulos"""
    b, lb = beira(M); th = np.array([0, 9, 20, 32, 44, 54, 62, 70, 80, 92, 106, 122, 140, 160, 180.]); th = np.r_[-th[:0:-1], th][:-1]; oe = M.linha(M.D['olho']['c'][1]+10)
    def f(a, v, e): l = float(b(abs(a)))*v; q = (abs(a)-92)/20, (l-oe)/2.2; return M.cabeca(a, l, e+(5*np.exp(-q[0]**2-q[1]**2) if e > 4 else 0))
    vs = np.r_[.015, np.linspace(.12, 1, 11)]; A = np.array([[f(a, v, ELMO) for a in th] for v in vs]); A = np.concatenate([A, [[f(a, 1., 2.) for a in th]], [[f(a, .8, 1.) for a in th]]]); cen = centro(M); V, F, U = anel(A, tampa0=True); F, U = orienta(V, F, U, lambda K: K-cen); return cola(Peca('elmo', tipo, 'uniforme', V, F, U, 1.7), W), f, th
centro = lambda M: np.array([M.cab.X0, M.yy(M.D['rosto'][4][5]), M.zy(M.D['rosto'][4][0])])
CABELO = ('cabelo', 'escuro', 'cacho', 'lisa', 'trevo')
def raio(T, c, d):                                       # distancia de c, no rumo de cada d, ate a malha T
    o = np.full(len(d), np.inf); a, u, v = T[:, 0], T[:, 1]-T[:, 0], T[:, 2]-T[:, 0]; w = c-a; k = np.cross(w, u); vk = (v*k).sum(1)
    for i, r in enumerate(d):
        h = np.cross(r, v); q = (u*h).sum(1); q = np.where(abs(q) < 1e-9, 1e-9, q); x = (w*h).sum(1)/q; y = (k@r)/q; t = vk/q; b = (x > -1e-5) & (y > -1e-5) & (x+y < 1.00001) & (t > .5)
        if b.any(): o[i] = t[b].max()
    return o
def cabelo_sob(M, m):
    """cabelo recolhido para dentro da casca comum: devolve V novo da malha m (pose da prancha). O que fica abaixo da beira continua solto"""
    tp = np.array([m['tipos'][i] for i in m['TP']]); h = np.zeros(len(m['V']), bool); h[np.unique(m['T'][np.isin(tp, CABELO)])] = True; T = m['V'][m['T'][tp == 'pele']]; e = casca(M, 'x')[0]; TE = np.array([[e.V[f[0]], e.V[f[a]], e.V[f[a+1]]] for f in e.F for a in range(1, len(f)-1)]); c = centro(M); k = np.nonzero(h)[0]; a = m['V'][k]-c; d = np.linalg.norm(a, axis=1); r = a/d[:, None]; pe, el = raio(T, c, r), raio(TE, c, r); V = m['V'].copy(); D = M.D
    ye = D['olho']['c'][1]-24; y = D['sola']-m['V'][k][:, 2]; fr = np.clip((-r[:, 1]-.15)/.3, 0, 1); L = np.where(np.isfinite(el), np.maximum(el-3.2, np.minimum(pe+1.2, el-1.5)), np.inf); testa = np.isfinite(pe) & ~np.isfinite(el) & (y < ye+26) & (fr > 0); L = np.where(testa, pe+2.6, L); solto = ~np.isfinite(L); bz = D['orelha'][7][1]+4; q = np.clip((y-bz)/34, 0, 1); lim = np.where(np.isfinite(pe), pe, 48)+4+(d*0+60)*q; L = np.where(solto, lim, L); V[k] = c+r*np.minimum(d, L)[:, None]; return V
# ---------------- pintura
class Tinteiro:
    def __init__(s, cores): s.C = cores
    def mat(s, T, c, corte=-.30, luz=None):             # cor + uma sombra de borda dura + um filete de luz opcional
        b, so, br = s.C[c]; T.tinta(b, T.t*0-9); T.tinta(so, (T.n@norma([-.28, -.42, .86])-corte)*13); luz is not None and T.tinta(br, (luz-T.n@norma([-.45, -.45, .77]))*26)
    def borda(s, T, w, c='ouro', ink=.9): d = s.dist(T); b, so, br = s.C[c]; T.tinta(TINTA, d-w-ink); T.tinta(b, d-w); T.tinta(so, np.maximum(d-w, (T.n@norma([-.28, -.42, .86])+.12)*13))
    def dist(s, T): (a, b), (p, q) = T.ext, T.dobra; return np.minimum(np.minimum(T.s, 1-T.s)*a-p, np.minimum(T.t, 1-T.t)*b-q)
def atlas(m, D, pinta, tam):
    """pinta(tipo, tela) preenche cada peca; devolve a textura"""
    I = np.zeros((tam, tam, 3), np.float32); OK = np.zeros((tam, tam), bool); T, V, N, TU, TP = (m[k] for k in ('T', 'V', 'N', 'TU', 'TP'))
    for ip, p in enumerate(m['pecas']):
        if p.uvde is not None: continue
        k = np.nonzero(TP == ip)[0]; Q = np.stack([TU[k][:, :, 0]*tam, (1-TU[k][:, :, 1])*tam], 2); a = Q.reshape(-1, 2); loc = (Q-a.min(0))/np.maximum(a.max(0)-a.min(0), 1e-6); loc = loc[:, :, ::-1] if p.gir else loc; ys, xs, P, NN, L = [], [], [], [], []
        def em(i, y, x, B): j = k[i]; ys.append(y); xs.append(x); P.append(B@V[T[j]]); NN.append(B@N[T[j]]); L.append(B@loc[i])
        raster.pinta(Q, tam, tam, em); 
        if not ys: continue
        y, x = np.concatenate(ys), np.concatenate(xs); d = p.dens*m['dens']['uniforme']; tl = Tela(D, np.vstack(P), norma(np.vstack(NN)), np.vstack(L), 1/d); e = (a.max(0)-a.min(0))/d; tl.ext = e[::-1] if p.gir else e; tl.dobra = getattr(p, 'dobra', (0, 0)); tl.P = np.vstack(P); pinta(p.tipo, tl); I[y, x] = tl.c; OK[y, x] = True
    for _ in range(6):
        for ax, d in ((0, 1), (0, -1), (1, 1), (1, -1)): o2 = np.roll(OK, d, ax) & ~OK; I[o2] = np.roll(I, d, ax)[o2]; OK = OK | o2
    I[~OK] = I[OK].mean(0); return np.clip(I, 0, 255).astype(np.uint8)
def forja(pecas, D, pinta, tam=512):
    """lista de Pecas -> malha montada com textura propria"""
    v = montagem.TAM['uniforme']; montagem.TAM['uniforme'] = tam
    try: m = montagem.monta(pecas)
    finally: montagem.TAM['uniforme'] = v
    m['tex'] = atlas(m, D, pinta, tam); m['tipos'] = [p.tipo for p in pecas]; m['nomes'] = [p.nome for p in pecas]; return m
