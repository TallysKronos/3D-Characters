"""Volume cinza antes da cor: monta as peles em paralelo, junta com laminas e tubos e tira o retrato de argila em quatro vistas (frente, 45, perfil, costas).
    A = Argila(U, chao); A.g('parte', 'nome', [(a, Y, z, w, d), ...], une)     # medidas do desenho: a = lado, Y para baixo, z para a frente
    A.lamina(...), A.tubo(...); A.faz({'parte': triangulos}); A.retrato(saida)"""
import numpy as np
from types import SimpleNamespace
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
from pele import Pele
from lowpoly import uni

def curva(L, n=4):
    """Curva lisa (Catmull-Rom) por pontos de qualquer tamanho."""
    L = np.array([(*q, *[0] * (max(map(len, L)) - len(q))) for q in L], float); Q = np.vstack([2 * L[0] - L[1], L, 2 * L[-1] - L[-2]]); o = []
    for i in range(1, len(Q) - 2):
        for t in np.arange(n) / n: a, b, c, d = Q[i - 1:i + 3]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(o + [L[-1]])

def _chave(gs, tri, grao, U):
    """Arquivo da pele pronta: muda quando qualquer gomo muda."""
    import hashlib, os
    h = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ferramentas', '_saida', 'peles'); os.makedirs(h, exist_ok=True)
    return os.path.join(h, hashlib.md5(repr([[(n, [[float(x) for x in q] for q in pts], float(u), sorted(k.items())) for n, pts, u, k in gs], tri, grao]).encode()).hexdigest())
def _malha(a):
    import os, pickle
    nome, gs, tri, grao, U = a; h = _chave(gs, tri, grao, U) + '.pkl'
    if os.path.exists(h): return pickle.load(open(h, 'rb'))                    # pele que nao mudou
    p = Pele(SimpleNamespace(), tri, grao, .02)
    for n, pts, une, k in gs: p.gomo(n, pts, 'x', une, **k)
    P, T = p._rede(); cheia = len(T) * 2
    from pele import simplifica
    P, T = simplifica(P, T, tri // 2, np.ones(len(P))); P[:, 1] = np.maximum(P[:, 1], 0); r = nome, P, T, p.normal(P), cheia; pickle.dump(r, open(h, 'wb')); return r

class Argila:
    def __init__(s, U, chao): s.U, s.chao, s.G, s.M, s.k, s.F, s.tag, s.um = U, chao, {}, [], {}, [], '', {}     # um = {parte: 1 ou -1}: pele de um lado so (modele com a > 0)
    def p(s, a, Y, z): return np.array([a * s.U, (s.chao - Y) * s.U, z * s.U])
    def g(s, parte, nome, pts, une=6, liso=0, **k):
        if liso: pts = [tuple(q) for q in curva(pts, liso)]
        s.G.setdefault(parte, []).append((nome, [(*s.p(*q[:3]), *[max(r, .4) * s.U for r in q[3:]]) for q in pts], une * s.U, k))
    def em(s, tag): s.tag = tag                                        # nome das laminas e tubos seguintes: decide osso e pintura em monta()
    def anel(s, parte, nome, c, eixo, r, esp, une=2, r2=None):
        """Faixa: disco um pouco mais largo que o membro, que nasce dele."""
        c, e = np.array(c, float), uni(np.array(eixo, float)); s.g(parte, nome, [(*(c - e * esp / 2), r, r2 or r), (*(c + e * esp / 2), r, r2 or r)], une, ponta=esp / r * .55)
    def tubo(s, L, r, n=8, par=True, liso=4):
        C = curva(L, liso) if liso else np.array(L, float); r = np.interp(np.linspace(0, 1, len(C)), np.linspace(0, 1, len(r)), r); t = uni(np.gradient(C, axis=0)); u = uni(np.cross(t, (.31, .2, .93))); v = np.cross(t, u); w = np.linspace(0, 2 * np.pi, n + 1)
        s.grade(C[:, None] + (np.cos(w)[None, :, None] * u[:, None] + np.sin(w)[None, :, None] * v[:, None]) * r[:, None, None], par)
    def aro(s, c, eixo, r, larg, alto, par=True, n=12, r2=None):
        """Argola lisa em volta do membro: larg ao longo dele, alto para fora."""
        c, e = np.array(c, float), uni(np.array(eixo, float)); u = uni(np.cross(e, (0, .02, 1))); v = np.cross(e, u); w = np.linspace(0, 2 * np.pi, n + 1); o = np.cos(w)[:, None] * u + np.sin(w)[:, None] * v * ((r2 or r) / r); S = [(-.5, -.4), (-.3, .9), (.3, .9), (.5, -.4)]
        s.grade(np.stack([c + o * (r + alto * h) + e * larg * q for q, h in S], 1), par)
    def mecha(s, L, centro, n=6, liso=2, par=True):
        """Mecha em S: larga e baixa, com quina no lado de fora; L = (a, Y, z, meia largura, meia altura)."""
        C = curva(L, liso); X = C[:, :3]; t = uni(np.gradient(X, axis=0)); f = (X - np.array(centro)) * [1, .35, 1]; f = uni(f - t * (f * t).sum(1)[:, None]); u = np.cross(t, f); w = np.linspace(0, 2 * np.pi, n + 1); r = np.maximum(C[:, 3:], .3)
        s.grade(X[:, None] + np.sin(w)[None, :, None] * u[:, None] * r[:, :1, None] + (np.sign(np.cos(w)) * abs(np.cos(w)) ** 1.5)[None, :, None] * f[:, None] * r[:, 1:2, None], par)
    def grade(s, G, par=True, faces=1):
        s.F.append((s.tag, G * [1, -1, 1] * s.U + [0, s.chao * s.U, 0], par, faces)); n, m = G.shape[:2]; i = np.arange(n * m).reshape(n, m); a, b, c, d = i[:-1, :-1].ravel(), i[:-1, 1:].ravel(), i[1:, 1:].ravel(), i[1:, :-1].ravel(); T = np.concatenate([np.c_[a, b, c], np.c_[a, c, d]]); Q = G.reshape(-1, 3) * [1, -1, 1] * s.U + [0, s.chao * s.U, 0]
        s.solta(Q, T, par, faces)
    def solta(s, Q, T, par, faces=1):
        f = np.cross(Q[T[:, 1]] - Q[T[:, 0]], Q[T[:, 2]] - Q[T[:, 0]]); T = T[np.linalg.norm(f, axis=1) > 1e-9]; N = np.zeros_like(Q); f = np.cross(Q[T[:, 1]] - Q[T[:, 0]], Q[T[:, 2]] - Q[T[:, 0]]); [np.add.at(N, T[:, i], f) for i in range(3)]; s.M.append((Q, T, uni(N + 1e-12), par, faces))
    def leque(s, V_, corte, barriga=0, nu=8, nv=3, par=True, r=3.):
        """Asa ou casaca: nervuras (listas de pontos) ligadas por panos com a beira recortada; corte < 0 = beira cheia."""
        N = [curva(v, 6) for v in V_]; N = [np.stack([np.interp(np.linspace(0, 1, 33), np.linspace(0, 1, len(c)), c[:, i]) for i in range(3)], 1) for c in N]; at = lambda c, u: np.stack([np.interp(u, np.linspace(0, 1, 33), c[:, i]) for i in range(3)], -1)
        for i, (A, B) in enumerate(zip(N, N[1:])):
            u, v = np.meshgrid(np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1), indexing='ij'); k = corte[i] if hasattr(corte, '__len__') else corte; q = u * (1 - k * (4 * v * (1 - v)) ** .8); X = at(A, np.minimum(q, 1)); Y = at(B, np.minimum(q, 1)); X = X + (X - A[0]) * np.maximum(q - 1, 0)[..., None]; Y = Y + (Y - B[0]) * np.maximum(q - 1, 0)[..., None]
            G = X * (1 - v[..., None]) + Y * v[..., None]; f = uni(np.cross(A[-1] - A[0], B[-1] - B[0])); t0 = s.tag; s.tag = f'{t0}{i}'; s.grade(G + f * (barriga * np.sin(np.pi * v) * np.sin(np.pi * np.minimum(u, .9)))[..., None], par, 2); s.tag = t0
        for i, c in enumerate(N):
            s.tag = f'{t0}_v{i}'
            if r: s.tubo(c[::4], [r, r, r * .8, .4], 4, par, 0)
        s.tag = t0
    def faz(s, tri, grao=.013, so=None):
        J = [(n, gs, tri[n], s.k.get(n, grao), s.U) for n, gs in s.G.items() if not so or n in so]
        with ProcessPoolExecutor(5) as ex:
            for n, P, T, N, c in ex.map(_malha, J): e = s.um.get(n, 1); s.M.append((P * [e, 1, 1], T[:, ::e], N * [e, 1, 1], n not in s.um, 1)); print(n, 'rede', c, '->', len(T) * 2, flush=True)
        print('triangulos', sum(len(T) * (2 if par else 1) * f for _, T, _, par, f in s.M))
    def monta(s, m, tri, osso, pinta, folhas, grao=.013, foco={}):
        """Leva o volume para o Mascote. osso(parte, nome, (a, Y, z)) = osso de cada ponto; pinta[parte](t); folhas[tag] = (ossos, onde cada um assume 0..1, pintura, dens)."""
        import pele as pl
        J = [(n, gs, tri[n], s.k.get(n, grao), s.U) for n, gs in s.G.items()]; nomes = [o[0] for o in m.ossos]; R = {}
        M = {r[0]: r for r in map(_malha, J)}                              # rode antes o arquivo do volume: ele deixa as peles prontas, em paralelo
        for n, gs in s.G.items():
            p = R[n] = Pele(m, tri[n], s.k.get(n, grao), .02)
            for nome, pts, une, k in gs:
                O = [osso(n, nome, (q[0] / s.U, s.chao - q[1] / s.U, q[2] / s.U)) for q in pts]; p.gomo(nome, pts, [(o, i) for i, o in enumerate(O) if not i or O[i - 1] != o], une, **k)
            _, P, T, N, _ = M[n]; lado = s.um.get(n, 1); T = T[:, ::lado]; J4, W4 = p._pesa(P); f, dens = pinta[n]
            def tinge(t, f=f): t.oc = t.dobra; return f(t)
            ch = _chave(gs, tri[n], s.k.get(n, grao), s.U)
            for i, (tr, e) in enumerate(pl._cartas(P, T, J4[np.arange(len(P)), W4.argmax(1)])): m.pecas.append(dict(osso=nomes[0], carta=P[T[tr]] * [lado, 1, 1], q=P[T[tr]][..., list([(2, 1), (0, 2), (0, 1)][e // 2])], J=J4[T[tr]], W=W4[T[tr]], pinta=tinge, par=n not in s.um, dens=dens, livre=n in s.um, pele=None)); m.pecas[-1]['pele'] = Carta(m, dict(m.pecas[-1], pele=p, carta=P[T[tr]]), f'{ch}_{i}')
        G = N = np.zeros((2, 2, 3)); v = np.zeros(2)                         # mon feito so de pele, sem lamina nem tubo
        for tag, G, par, faces in s.F:
            O, onde, f, dens = folhas[tag] if tag in folhas else folhas[tag.rstrip('0123456789')]; n, k = G.shape[:2]; v = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=2).max(1))]; L = v[-1]; v = v / L; la = np.linalg.norm(np.diff(G, axis=1), axis=2).sum(1).max()
            O = [O] if isinstance(O, str) else O; e = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1)); g = np.array([np.ones(n)] + ([1 - onde(v)] if callable(onde) else [e((v - j) / .3 + .5) for j in onde]) + [np.zeros(n)]); W = (g[:-1] - g[1:]).T; W = np.c_[W, np.zeros((n, 3 - len(O)))].round(3); I = np.array([nomes.index(o + '_E' if o + '_E' in nomes else o) for o in O] + [0] * (3 - len(O)))
            Q = np.stack(np.broadcast_arrays(np.linspace(0, la, k)[None], -(v * L)[:, None]), -1); fecho = np.allclose(G[:, 0], G[:, -1]); c = G[:, :-1].mean(1, keepdims=True) if fecho else None; N = uni(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)) + 1e-12)
            if fecho: N = uni(G - c + 1e-9)
            for lado in ((1, -1) if faces == 2 and not fecho else (1,)):
                A = G
                if faces == 2 and not fecho: b = np.minimum(np.sin(np.pi * np.linspace(0, 1, k))[None] * 3, 1) * np.minimum(np.sin(np.pi * np.linspace(0, 1, n))[:, None] * 3, 1); A = G + N * (lado * 1.3 * s.U * b)[..., None]
                tr = []
                for i in range(n - 1):
                    for j in range(k - 1):
                        for t in ([(i, j), (i, j + 1), (i + 1, j + 1)], [(i, j), (i + 1, j + 1), (i + 1, j)]):
                            q = [A[a] for a in t]; x = np.cross(q[1] - q[0], q[2] - q[0])
                            if np.linalg.norm(x) > 1e-9: tr.append(t if x @ (N[i, j] + N[i + 1, j + 1]) * lado > 0 else t[::-1])
                t = np.array(tr); r, q = t[..., 0], t[..., 1]; m.pecas.append(dict(osso=O[0], carta=A[r, q], q=Q[r, q], J=np.broadcast_to(I, r.shape + (3,)).copy(), W=W[r], pinta=f, par=par, dens=dens, livre=not par, pele=Folha(G, N, v, fecho)))
        m.pele = Folha(G, N, v, False); m.suave = False; return R
    def retrato(s, saida, vistas=(0, -45, -90, 180), alto=640, larg=760, foco=None):
        P, T, N, k = [], [], [], 0
        for Q, t, n, par, _ in s.M:
            for e in ((1, -1) if par else (1,)): P.append(Q * [e, 1, 1]); N.append(n * [e, 1, 1]); T.append(t + k); k += len(Q)
        P, T, N = map(np.concatenate, (P, T, N)); np.savez(saida + '.npz', P=P, T=T, N=N)
        with ProcessPoolExecutor(4) as ex: I = list(ex.map(_foto, [(P, T, N, g, alto, larg, foco) for g in vistas]))
        n = 2 if len(I) == 4 else len(I); F = Image.new('RGB', (larg * n, alto * -(-len(I) // n)))
        for i, x in enumerate(I): F.paste(Image.fromarray(x), (i % n * larg, i // n * alto))
        F.save(saida)

class Carta:
    """Uma carta da pele: guarda o volume de cada pixel, porque so a cor muda de uma prova para outra."""
    def __init__(s, m, q, arq): s.m, s.q, s.arq, s.G = m, q, arq, q['pele'].G
    def tinta(s, w, h):
        import os, pele
        from lowpoly import Tinta
        a = f'{s.arq}_{w}_{h}.npz'
        if not os.path.exists(a):
            t = pele.tinta_carta(s.m, s.q, w, h); p = s.q['pele']; _, dono, _ = p.campo(t.p.reshape(-1, 3), True); np.savez(a, p=t.p, n=t.n, u=t.u, v=t.v, s=t.s, d=dono.reshape(h, w), o=p.sombra(t.p.reshape(-1, 3), t.n.reshape(-1, 3)).reshape(h, w))
        z = np.load(a); t = Tinta(z['p'], z['n'], z['u'], z['v']); t.s, t.dobra = z['s'], z['o']; d = z['d']; nm = [g.nome for g in s.G]; t.eh = lambda *ns: np.isin(d, [i for i, x in enumerate(nm) if x in ns]); return t
    def campo(s, *a): return s.q['pele'].campo(*a)
    def normal(s, *a): return s.q['pele'].normal(*a)
class Folha:
    """Faz as vezes da pele para lamina ou tubo em grade: t.u atravessa, t.v vai da raiz a ponta."""
    G = []
    def __init__(s, G, N, v, fecho): s.g, s.N, s.v, s.fecho = G, N, v, fecho
    def tinta(s, w, h):
        from lowpoly import Tinta
        uu, vv = np.meshgrid(np.linspace(0, 1, w), np.linspace(0, 1, h)); n, k = s.g.shape[:2]; y = np.interp(vv[:, 0], s.v, np.arange(n)); x = uu[0] * (k - 1); i = np.minimum(y.astype(int), n - 2); j = np.minimum(x.astype(int), k - 2); a, b = (y - i)[:, None, None], (x - j)[None, :, None]
        f = lambda A: (A[i][:, j] * (1 - b) + A[i][:, j + 1] * b) * (1 - a) + (A[i + 1][:, j] * (1 - b) + A[i + 1][:, j + 1] * b) * a
        return Tinta(f(s.g), uni(f(s.N)), uu, vv)
    def campo(s, P, tudo=False): z = np.zeros(len(P)); return (z, z.astype(int), z) if tudo else z
    def normal(s, P): return np.broadcast_to(np.array([0., 1, 0]), P.shape).copy()
    def sombra(s, P, N): return np.zeros(len(P))
def _caixa(a, r):
    for e in (0, 1): b = np.concatenate([np.repeat(a.take([0], e), r + 1, e), a, np.repeat(a.take([-1], e), r, e)], e).cumsum(e); L = a.shape[e]; a = (b.take(range(2 * r + 1, 2 * r + 1 + L), e) - b.take(range(L), e)) / (2 * r + 1)
    return a
def _foto(a):
    P, T, N, g, H, W, fo = a; H, W = H * 2, W * 2; c, s_ = np.cos(np.radians(g)), np.sin(np.radians(g)); R = np.array([[c, 0, s_], [0, 1, 0], [-s_, 0, c]]); P, N = P @ R.T, N @ R.T; k = H / 3.42 * (fo[3] if fo else 1); cc = (np.array(fo[:3]) @ R.T if fo else np.array([0, 1.59, 0])); X = np.stack([W / 2 + (P[:, 0] - cc[0]) * k, H / 2 - (P[:, 1] - cc[1]) * k], 1); Z = np.full((H, W), -9.); C = np.zeros((H, W, 3))
    for t in T:
        q = X[t]; x0, y0 = np.maximum(np.floor(q.min(0)).astype(int), 0); x1, y1 = np.minimum(np.ceil(q.max(0)).astype(int) + 1, (W, H)); d = (q[1, 1] - q[2, 1]) * (q[0, 0] - q[2, 0]) + (q[2, 0] - q[1, 0]) * (q[0, 1] - q[2, 1])
        if abs(d) < 1e-9 or x1 <= x0 or y1 <= y0: continue
        yy, xx = np.mgrid[y0:y1, x0:x1]; u = ((q[1, 1] - q[2, 1]) * (xx - q[2, 0]) + (q[2, 0] - q[1, 0]) * (yy - q[2, 1])) / d; v = ((q[2, 1] - q[0, 1]) * (xx - q[2, 0]) + (q[0, 0] - q[2, 0]) * (yy - q[2, 1])) / d; w = 1 - u - v; z = u * P[t[0], 2] + v * P[t[1], 2] + w * P[t[2], 2]; o = (u >= -.001) & (v >= -.001) & (w >= -.001) & (z > Z[y0:y1, x0:x1])
        if o.any(): Z[y0:y1, x0:x1][o] = z[o]; C[y0:y1, x0:x1][o] = (u[..., None] * N[t[0]] + v[..., None] * N[t[1]] + w[..., None] * N[t[2]])[o]
    f = Z > -8; n = uni(C + 1e-9); n = np.where(n[..., 2:] < 0, -n, n); L = uni(np.array([-.45, .65, .62])); l = .30 + .62 * np.clip(n @ L, 0, 1) + .10 * n[..., 1]; z = np.where(f, Z, Z[f].min() - .1)
    oc = sum(np.clip((_caixa(z, r) - z) * e, 0, .30) for r, e in ((5, 5), (14, 2.2), (34, 1.0))); I = np.where(f, np.clip(l - oc, .05, 1) * 225, 226).astype(np.uint8); return np.asarray(Image.fromarray(I).resize((W // 2, H // 2), 1).convert('RGB'))
