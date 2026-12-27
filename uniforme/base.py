"""Ferramentas de malha em numpy: curvas, pecas em aneis (loft), costura e triangulos. Coordenadas: x (esquerda da pessoa = +), y (perfil, menor = frente), z (altura), tudo em pixels da prancha."""
import numpy as np
def curva(xs, ys):
    """interpolacao monotona (pchip): passa pelos pontos medidos sem ondular entre eles"""
    x = np.asarray(xs, float); y = np.asarray(ys, float); h = np.diff(x); d = np.diff(y)/h; m = np.zeros(len(x))
    if len(x) == 2: m[:] = d[0]
    else:
        for i in range(1, len(x)-1):
            if d[i-1]*d[i] > 0: a, b = 2*h[i]+h[i-1], h[i]+2*h[i-1]; m[i] = (a+b)/(a/d[i-1]+b/d[i])
        m[0], m[-1] = d[0], d[-1]
    def f(q):
        q = np.clip(np.asarray(q, float), x[0], x[-1]); i = np.clip(np.searchsorted(x, q, side='right')-1, 0, len(x)-2); t = (q-x[i])/h[i]
        return (2*t**3-3*t**2+1)*y[i]+(t**3-2*t**2+t)*h[i]*m[i]+(-2*t**3+3*t**2)*y[i+1]+(t**3-t**2)*h[i]*m[i+1]
    return f
suave = lambda a, b, x: (lambda t: t*t*(3-2*t))(np.clip((np.asarray(x, float)-a)/(b-a), 0, 1))
norma = lambda v: np.asarray(v, float)/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
def linha(P, n):
    """n pontos igualmente espacados numa curva suave (Catmull-Rom) por P"""
    P = np.asarray(P, float); Q = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); S = []
    for i in range(1, len(Q)-2):
        t = np.linspace(0, 1, 16, endpoint=False)[:, None]; a, b, c, d = Q[i-1:i+3]
        S.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(3*b-a-3*c+d)*t**3))
    S = np.vstack(S+[P[-1:]]); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(S, axis=0), axis=1))]; q = np.linspace(0, L[-1], n)
    return np.stack([np.interp(q, L, S[:, k]) for k in range(P.shape[1])], 1)
class Peca:
    """V vertices, F faces (listas de indices), U uv por canto (em pixels), tipo = regra de pintura, mat = atlas, W = pesos por vertice {osso: peso}, D = morphs {nome: deslocamento}"""
    def __init__(s, nome, tipo, mat, V, F, U, dens=3., W=None, D=None, grupo=None, espelha=None):
        s.nome, s.tipo, s.mat, s.V, s.F, s.U, s.dens = nome, tipo, mat, np.asarray(V, float), [list(f) for f in F], [np.asarray(u, float) for u in U], dens
        s.W = W if W is not None else [{} for _ in s.V]; s.D = D or {}; s.grupo = grupo or nome; s.uvde = None; s.lado = 0; s.dupla = False
    def tris(s): return sum(len(f)-2 for f in s.F)
    def espelho(s, nome):
        """copia do outro lado do corpo, com a mesma area de textura"""
        troca = lambda o: o.replace('Right', '@').replace('Left', 'Right').replace('@', 'Left') if ('Left' in o or 'Right' in o) else o
        p = Peca(nome, s.tipo, s.mat, s.V*[-1, 1, 1], [f[::-1] for f in s.F], [u[::-1] for u in s.U], s.dens, [{troca(k): v for k, v in w.items()} for w in s.W], {troca(k): d*[-1, 1, 1] for k, d in s.D.items()}, s.grupo)
        p.uvde = s; p.lado = 1; p.dupla = s.dupla; return p
def normais_faces(V, F): return np.array([np.cross(V[f[1]]-V[f[0]], V[f[2]]-V[f[0]])+(np.cross(V[f[2]]-V[f[0]], V[f[3]]-V[f[0]]) if len(f) > 3 else 0) for f in F])
def orienta(V, F, U, fora=None):
    """vira as faces para fora: pelo volume (peca fechada em anel) ou por uma direcao/funcao"""
    N = normais_faces(V, F); C = np.array([V[f].mean(0) for f in F])
    s = (N*(C-V.mean(0))).sum() if fora is None else (N*(fora(C) if callable(fora) else np.asarray(fora, float))).sum()
    return (F, U) if s > 0 else ([f[::-1] for f in F], [u[::-1] for u in U])
def anel(P, fecha=True, tampa0=False, tampa1=False, fora=None, pula=None, escala_u=1.):
    """grade de aneis P[linha, coluna] -> V, F, U. fecha: a ultima coluna liga na primeira. tampa: fecha a ponta em leque de quads. pula(r,c): buraco"""
    P = np.asarray(P, float); R, C = P.shape[:2]; V = P.reshape(-1, 3); q = C if fecha else C-1
    du = np.linalg.norm(np.roll(P, -1, 1)-P, axis=2)[:, :q].max(0)*escala_u; u = np.r_[0, np.cumsum(du)]
    dv = np.linalg.norm(np.diff(P, axis=0), axis=2).max(1) if R > 1 else []; v = np.r_[0, np.cumsum(dv)]
    F, U = [], []
    for r in range(R-1):
        for c in range(q):
            if pula and pula(r, c): continue
            d = (c+1) % C; F.append([r*C+c, r*C+d, (r+1)*C+d, (r+1)*C+c]); U.append([(u[c], v[r]), (u[c+1], v[r]), (u[c+1], v[r+1]), (u[c], v[r+1])])
    F, U = orienta(V, F, U, fora if fora is not None else (lambda K: K-_eixo(P, K)))
    x0 = u[-1]+2
    for liga, r in ((tampa0, 0), (tampa1, R-1)):
        if not liga: continue
        c = P[r].mean(0); e1 = norma(P[r, 0]-c); n = norma(np.cross(P[r, 0]-c, P[r, C//4]-c)); e2 = np.cross(n, e1); q2 = np.stack([(P[r]-c)@e1, (P[r]-c)@e2], 1); q2 -= q2.min(0); q2 += [x0, 0]; x0 = q2[:, 0].max()+2
        f = []; i, j = 0, C-1
        while j-i > 2: f.append([r*C+i, r*C+i+1, r*C+j-1, r*C+j]); i += 1; j -= 1
        if j-i == 2: f.append([r*C+i, r*C+i+1, r*C+j])
        g = [[q2[k-r*C] for k in w] for w in f]; viz = P[min(max(r+(1 if r == 0 else -1), 0), R-1)].mean(0); f, g = orienta(V, f, g, c-viz if fora is None else fora); F += f; U += g
    U = [np.array(u, float) for u in U]
    return V, F, U
def _eixo(P, K):
    """ponto do eixo mais perto de cada face, para saber o que e 'fora' num tubo curvo"""
    A = P.mean(1); L = np.vstack([A[:-1]+(A[1:]-A[:-1])*t for t in np.linspace(0, 1, 5)]) if len(A) > 1 else A
    return L[np.argmin(((K[:, None]-L[None])**2).sum(2), 1)]
def tubo(C, ra, rb, lado, n=8, ponta0=False, ponta1=False, giro0=0):
    """tubo por pontos C com raios ra (na direcao 'lado') e rb (perpendicular)"""
    C = np.asarray(C, float); T = norma(np.gradient(C, axis=0)); ra = np.broadcast_to(ra, len(C)); rb = np.broadcast_to(rb, len(C)); L = np.broadcast_to(np.asarray(lado, float), C.shape)
    A = norma(L-(L*T).sum(1, keepdims=True)*T); B = np.cross(T, A); a = np.arange(n)*2*np.pi/n+giro0
    return C[:, None]+A[:, None]*(np.cos(a)[None, :, None]*ra[:, None, None])+B[:, None]*(np.sin(a)[None, :, None]*rb[:, None, None])
def triangula(F):
    T, o = [], []
    for i, f in enumerate(F):
        for k in range(1, len(f)-1): T.append((0, k, k+1)); o.append(i)
    return np.array(T), np.array(o)
def cadeia(P, J, nomes, largura):
    """pesos ao longo de uma cadeia de juntas J (n+1 pontos para n ossos), misturando 'largura' px em volta de cada junta"""
    J = np.asarray(J, float); W = []; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(J, axis=0), axis=1))]; lg = np.broadcast_to(largura, len(J))
    for p in np.asarray(P, float):
        d = []
        for i in range(len(J)-1):
            e = J[i+1]-J[i]; t = ((p-J[i])@e)/(e@e); tc = np.clip(t, -9 if i == 0 else 0, 9 if i == len(J)-2 else 1); d.append((np.linalg.norm(p-J[i]-tc*e), L[i]+tc*(L[i+1]-L[i])))
        s = min(d)[1]; w = np.ones(len(nomes))
        for i in range(1, len(J)-1): k = suave(L[i]-lg[i], L[i]+lg[i], s); w[:i] *= 1-k; w[i:] *= k
        w = np.maximum(w, 0); W.append({n: a for n, a in zip(nomes, w/w.sum()) if a > .002})
    return W
def mistura(*ps):
    """soma ponderada de dicionarios de peso, com ate 4 influencias normalizadas"""
    r = {}
    for k, w in ps:
        for o, v in w.items(): r[o] = r.get(o, 0)+k*v
    return quatro(r)
def quatro(r):
    r = dict(sorted(((o, v) for o, v in r.items() if v > .004), key=lambda t: -t[1])[:4]); s = sum(r.values()); return {o: v/s for o, v in r.items()}
