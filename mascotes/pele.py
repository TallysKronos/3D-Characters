"""Pele continua: gomos (correntes de elipses) que se fundem num corpo so, como nos modelos de jogo da epoca seguinte ao low poly de pecas soltas.

    p = Pele(m, tri=1500)
    p.gomo('tronco', [(x, y, z, meia largura, meia profundidade), ...], 'tronco')               # x = 0: no meio do corpo
    p.gomo('braco', [...], [('braco', 0), ('antebraco', 2), ('mao', 4)], une=.03)               # ossos por indice do ponto; x > 0 sai em par
    p.gomo('orbita', [...], 'cabeca', cava=True)                                                # tira volume (olho fundo, boca)
    p.faz(pinta)

O volume liso vira malha (surface nets), a malha e simplificada onde a forma e simples, os pesos passam de um osso ao outro nas juntas
e a pintura recebe a luz e a sombra das dobras do volume liso. Na pintura: t.eh('braco') = mascara do gomo, t.s = 0..1 ao longo dele, t.oc = sombra de dobra.
"""
import numpy as np
from lowpoly import V, uni, Tinta, ESP
F4 = np.float32

class Gomo:
    def __init__(g, nome, pts, ossos, une, par, frente, quad, cava, ponta):
        A = np.array([(*p, p[3]) if len(p) == 4 else p for p in pts], float); g.nome, g.une, g.par, g.quad, g.cava, g.ponta = nome, une, par, quad, cava, ponta
        if len(A) == 1: A = np.concatenate([A, A + [0, 1e-3, 0, 0, 0]])
        g.A = A; g.C = A[:, :3]; g.R = np.maximum(A[:, 3:], 1e-3); d = np.diff(g.C, axis=0); g.L = np.linalg.norm(d, axis=1); t = d / g.L[:, None]; T = uni(np.gradient(g.C, axis=0)); f = V(*frente)
        def lado(t): fr = uni(f - t * (f @ t)); la = np.cross(t, fr); return (la if la[np.argmax(abs(la))] > 0 else -la), fr
        g.T = t; g.Q = [lado(uni(T[i] + T[i + 1])) for i in range(len(t))]; g.S = np.r_[0, np.cumsum(g.L)] / g.L.sum()
        o = [(ossos, 0)] if isinstance(ossos, str) else ossos; g.osso = [[n for n, i in o if i <= k][-1] for k in range(len(t))]; g.nomes = [n for n, _ in o]
        g.lo, g.hi = (g.C - g.R.max(1)[:, None]).min(0), (g.C + g.R.max(1)[:, None]).max(0)
    def dist(g, p, segs=False):
        """Distancia aproximada (negativa dentro), posicao 0..1 ao longo do gomo; segs=True devolve uma coluna por trecho."""
        D, S = [], []
        for i, t in enumerate(g.T):
            q = p - g.C[i].astype(F4); w = np.clip(q @ (t / g.L[i]).astype(F4), 0, 1); o = q - w[:, None] * (t * g.L[i]).astype(F4); la, fr = g.Q[i]; r0, r1 = g.R[i].astype(F4), g.R[i + 1].astype(F4)
            a, b = r0[0] + (r1[0] - r0[0]) * w, r0[1] + (r1[1] - r0[1]) * w; x, y = o @ la.astype(F4), o @ fr.astype(F4); z = o @ np.cross(la, fr).astype(F4); c = np.minimum(a, b) * F4(g.ponta)
            n = F4(g.quad); k = np.sqrt((x / a) ** 2 + (y / b) ** 2 + (z / c) ** 2) if g.quad == 2 else ((np.abs(x / a) + F4(1e-9)) ** n + (np.abs(y / b) + F4(1e-9)) ** n + (np.abs(z / c) + F4(1e-9)) ** n) ** (1 / n); h = np.sqrt(x * x + y * y + z * z); m = np.minimum(np.minimum(a, b), h / np.maximum(k, 1e-6))
            D.append(np.where(k > 1e-3, m * (k - 1), -np.minimum(a, b)).astype(F4)); S.append(F4(g.S[i]) + F4(g.S[i + 1] - g.S[i]) * w)
        D = np.stack(D, 1)
        if segs: return D
        i = D.argmin(1); r = np.arange(len(p)); return D[r, i], np.stack(S, 1)[r, i]

def reta(t, graus, centro):
    """Coordenadas (|x|, y, z) desfazendo a inclinacao da cabeca: a cara e pintada como se olhasse para a frente."""
    from lowpoly import matriz
    q = (t.p - V(*centro)) @ matriz((graus, 0, 0)) + V(*centro); return abs(q[..., 0]), q[..., 1], q[..., 2]
def tomba(pts, graus, centro):
    """Inclina uma lista de pontos (x, y, z, ...) em volta do centro; positivo = para baixo."""
    from lowpoly import matriz
    R = matriz((graus, 0, 0)); return [(*((V(*p[:3]) - V(*centro)) @ R.T + V(*centro)), *p[3:]) for p in pts]

def regua(k, de, para):
    """Modela numa regua comoda e leva para o lugar: L(*pontos) devolve os pontos levados (com raios), volta(t) as coordenadas (|x|, y, z) da regua para a pintura."""
    de, para = V(*de), V(*para); L = lambda *P: [(*((V(*q[:3]) - de) * k + para), *[r * k for r in q[3:]]) for q in P]
    def volta(t): q = (t.p - para) / k + de; return abs(q[..., 0]), q[..., 1], q[..., 2]
    return L, volta

class Pele:
    def __init__(s, m, tri=1500, grao=.0105, une=.03, quad=2.2):
        s.m, s.tri, s.h, s.une, s.quad, s.G = m, tri, grao, une, quad, []; m.pele = s; m.suave = True; m.max_cores = 6000
    def gomo(s, nome, pts, ossos, une=None, par=None, frente=(0, 0, 1), quad=None, cava=False, ponta=.9):
        s.G.append(Gomo(nome, pts, ossos, s.une if une is None else une, any(abs(p[0]) > 1e-4 for p in pts) if par is None else par, frente, quad or s.quad, cava, ponta)); return s
    # ---------- campo
    def campo(s, p, tudo=False):
        """Distancia ate a pele inteira (os dois lados). tudo=True: tambem o gomo dono de cada ponto e a posicao nele."""
        p = np.asarray(p, F4); Q = p.copy(); Q[:, 0] = np.abs(Q[:, 0]); D = np.full(len(p), 9., F4); B = np.full(len(p), 9., F4); dono = np.zeros(len(p), int); S = np.zeros(len(p), F4)
        for i, g in enumerate(s.G):                                         # so os pontos perto do gomo sao medidos
            v = np.flatnonzero(((Q > (g.lo - .11).astype(F4)) & (Q < (g.hi + .11).astype(F4))).all(1))
            if not len(v): continue
            q = Q[v]; d, w = g.dist(q)
            if g.par and g.lo[0] < g.une: d = np.minimum(d, g.dist(q * np.array([-1, 1, 1], F4))[0])
            k = g.une; Dv = D[v]
            if g.cava: e = np.maximum(k - np.abs(Dv + d), 0) / k; n = v[d < .004]; dono[n] = i; S[n] = w[d < .004]; D[v] = np.maximum(Dv, -d) + e * e * k / 4; continue
            n = d < B[v]; dono[v[n]] = i; S[v[n]] = w[n]; B[v] = np.minimum(B[v], d); e = np.maximum(k - np.abs(Dv - d), 0) / k; D[v] = np.minimum(Dv, d) - e * e * k / 4
        return (D, dono, S) if tudo else D
    def pousa(s, pts, folga=.0):
        """Encosta pontos na superficie da pele (varetas, faixas, nos que acompanham o corpo); folga levanta. Chame depois dos gomos."""
        P = np.array([p[:3] for p in pts], float)
        for _ in range(6): P = P - s.normal(P) * np.clip(s.campo(P), -.05, .05)[:, None]
        P = P + s.normal(P) * folga; return [V(*p) for p in P]
    def disco(s, nome, c, eixo, R, esp, ossos, **k):
        """Disco grosso (orelha redonda, prato): eixo = para onde a face olha."""
        c, e = V(*c), uni(V(*eixo)); return s.gomo(nome, [(*(c - e * esp * .5), R, R), (*(c + e * esp * .5), R, R)], ossos, ponta=esp / R * .6, frente=(0, 1, 0), **k)
    def normal(s, p, e=.004):
        K = np.array([(1, -1, -1), (-1, -1, 1), (-1, 1, -1), (1, 1, 1)], F4); return uni(sum(k * s.campo(p + k * e)[:, None] for k in K))
    def sombra(s, p, n):
        """0 = aberto, 1 = no fundo de uma dobra."""
        return np.clip(sum(w * np.clip(1 - s.campo(p + n * d) / d, 0, 1.4) for d, w in ((.022, .45), (.055, .40), (.11, .25))), 0, 1)
    # ---------- malha
    def _rede(s):
        h = s.h; g = [x for x in s.G if not x.cava]; lo = np.min([x.lo for x in g], 0) - 2 * h; hi = np.max([x.hi for x in g], 0) + 2 * h; n = [int(np.ceil(hi[0] / h)) + 2, *(np.ceil((hi - lo)[1:] / h).astype(int) + 1)]
        ax = [(np.arange(n[0]) - .5) * h, lo[1] + np.arange(n[1]) * h, lo[2] + np.arange(n[2]) * h]; f = np.zeros(n, F4); b = 14
        for j in range(0, n[1], b):                                        # em fatias: so os gomos por perto sao medidos
            for k in range(0, n[2], b): X = np.stack(np.meshgrid(ax[0], ax[1][j:j + b], ax[2][k:k + b], indexing='ij'), -1); f[:, j:j + b, k:k + b] = s.campo(X.reshape(-1, 3)).reshape(X.shape[:3])
        W = f < 0; nc = np.array(n) - 1; soma = np.zeros((*nc, 3)); cont = np.zeros(nc); at = lambda a, o: a[tuple(slice(x, (x - 1) or None) for x in o)]
        for e in range(3):
            for u in (0, 1):
                for v in (0, 1):
                    o = [u, v]; o.insert(e, 0); q = o.copy(); q[e] = 1; A, B = at(f, o), at(f, q); c = (A < 0) != (B < 0); w = np.where(c, A / np.where(c, A - B, 1), 0); P = np.array(o, float) * np.ones((*nc, 3)); P[..., e] += w; soma += P * c[..., None]; cont += c
        at_ = cont > 0; idx = np.full(nc, -1); idx[at_] = np.arange(at_.sum()); I = np.argwhere(at_); P = (I + soma[at_] / cont[at_][:, None]) * h + [ax[0][0], lo[1], lo[2]]; P[I[:, 0] == 0, 0] = 0; T = []
        for e in range(3):
            u, v = [(1, 2), (2, 0), (0, 1)][e]; a = np.take(W, range(n[e] - 1), e); b_ = np.take(W, range(1, n[e]), e); c = np.argwhere(a != b_); c = c[(c[:, u] > 0) & (c[:, v] > 0) & (c[:, u] < nc[u]) & (c[:, v] < nc[v])]
            if e == 0: c = c[c[:, 0] > 0]
            q = []
            for du, dv in ((1, 1), (0, 1), (0, 0), (1, 0)): k = c.copy(); k[:, u] -= du; k[:, v] -= dv; q.append(idx[tuple(k.T)])
            q = np.stack(q, 1); fora = a[tuple(c.T)]; q[~fora] = q[~fora][:, ::-1]; curto = np.linalg.norm(P[q[:, 0]] - P[q[:, 2]], axis=1) < np.linalg.norm(P[q[:, 1]] - P[q[:, 3]], axis=1); T += [q[curto][:, [0, 1, 2]], q[curto][:, [0, 2, 3]], q[~curto][:, [0, 1, 3]], q[~curto][:, [1, 2, 3]]]
        T = np.concatenate(T); T = T[(T >= 0).all(1)]; meio = P[:, 0] == 0
        for _ in range(3): P = P - s.normal(P) * np.clip(s.campo(P), -h, h)[:, None] * .8; P[meio, 0] = 0; P[:, 0] = np.maximum(P[:, 0], 0)
        a, b_, c = (P[T[:, i]] for i in range(3)); n_ = np.cross(b_ - a, c - a); viro = (n_ * s.normal((a + b_ + c) / 3)).sum(1).mean() < 0; T = T[:, ::-1] if viro else T
        return _maior(P, T)
    def _pesa(s, P):
        """Pesos por vertice: ate 3 ossos ligados entre si, com passagem larga como o membro."""
        m = s.m; nomes = [o[0] for o in m.ossos]; pai = {o[0]: o[1] for o in m.ossos}; ac = lambda n: n + '_E' if n + '_E' in nomes else n; L, D, R = [], [], []
        for g in s.G:
            if g.cava: continue
            d = g.dist(P.astype(F4), True)
            for i, o in enumerate(g.osso): L.append(nomes.index(ac(o))); D.append(d[:, i]); R.append(g.R[i:i + 2].max())
        D = np.array(D).T; L = np.array(L); os_ = np.unique(L); M = np.stack([D[:, L == o].min(1) for o in os_], 1); r = np.array(R)[D.argmin(1)]; W = np.clip(1 - (M - M.min(1, keepdims=True)) / np.clip(r * .85, .016, .07)[:, None], 0, 1) ** 2; dom = M.argmin(1)
        liga = np.array([[a == b or pai[nomes[a]] == nomes[b] or pai[nomes[b]] == nomes[a] for b in os_] for a in os_]); W *= liga[dom]
        for i in np.where(P[:, 0] < 1e-6)[0]:                               # na linha do meio, osso de um lado vira o pai do meio: a costura nao abre
            for k, o in enumerate(os_):
                n = nomes[o]
                if W[i, k] and n.endswith('_E'):
                    while n.endswith('_E'): n = pai[n]
                    j = np.where(os_ == nomes.index(n))[0]; W[i, j if len(j) else k] += W[i, k]; W[i, k] *= 0 if len(j) else 1
        J4 = np.argsort(-W, 1)[:, :3]; J4 = np.pad(J4, ((0, 0), (0, 3 - J4.shape[1]))); W4 = np.take_along_axis(W, J4, 1); W4[:, W.shape[1]:] = 0; W4 = np.round(W4 / W4.sum(1, keepdims=True), 3); W4[W4 < .03] = 0; return os_[J4], W4 / W4.sum(1, keepdims=True)
    def faz(s, pinta, foco=(), dens=1.):
        """foco: [(centro, raio, peso)] guarda mais triangulos e mais pixels ali (rosto, maos)."""
        P, T = s._rede(); s.cheia = len(T) * 2; w = np.ones(len(P)); fo = lambda X: np.max([np.ones(len(X))] + [1 + (k - 1) * np.clip(1.6 - np.linalg.norm((X * [1, 1, 1] - V(*c)), axis=1) / r, 0, 1) for c, r, k in foco], 0); w = fo(P)
        P, T = simplifica(P, T, s.tri // 2, w); s.P, s.T = P, T; J4, W4 = s._pesa(P); N = s.normal(P); s.pinta = pinta; C = _cartas(P, T, J4[np.arange(len(P)), W4.argmax(1)])
        for tr, e in C:
            q = P[T[tr]]; ei = [(2, 1), (0, 2), (0, 1)][e // 2]; q2 = q[..., list(ei)]; k = float(np.average(fo(q.mean(1)), weights=1e-9 + np.linalg.norm(np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]), axis=1)))
            s.m.pecas.append(dict(osso=s.m.ossos[0][0], carta=q, q=q2, J=J4[T[tr]], W=W4[T[tr]], pinta=pinta, par=True, dens=dens * k ** .5, livre=False, pele=s))
        return s

def tinta_carta(s, q, w, h):
    """Posicao no volume liso de cada pixel de uma carta (fora dos triangulos repete a beirada) -> Tinta."""
    if hasattr(q.get('pele'), 'tinta'): return q['pele'].tinta(w, h)               # corpo comprido em grade: a conta sai direto da curva
    Q = q['q']; lo, hi = Q.reshape(-1, 2).min(0), Q.reshape(-1, 2).max(0); e = np.maximum(hi - lo, 1e-9); X = (Q - lo) / e * [w - 1, h - 1]; X[..., 1] = h - 1 - X[..., 1]; uu, vv = np.meshgrid(np.arange(w), np.arange(h)); p = np.stack([uu, vv], -1).reshape(-1, 2).astype(float); melhor = np.full(len(p), -1e9); qual = np.zeros(len(p), int); B = np.zeros((len(p), 3))
    for i, t in enumerate(X):
        d = (t[1, 1] - t[2, 1]) * (t[0, 0] - t[2, 0]) + (t[2, 0] - t[1, 0]) * (t[0, 1] - t[2, 1])
        if abs(d) < 1e-9: continue
        a = ((t[1, 1] - t[2, 1]) * (p[:, 0] - t[2, 0]) + (t[2, 0] - t[1, 0]) * (p[:, 1] - t[2, 1])) / d; b = ((t[2, 1] - t[0, 1]) * (p[:, 0] - t[2, 0]) + (t[0, 0] - t[2, 0]) * (p[:, 1] - t[2, 1])) / d; bc = np.stack([a, b, 1 - a - b], 1); H = abs(d) / np.maximum([np.hypot(*(t[1] - t[2])), np.hypot(*(t[0] - t[2])), np.hypot(*(t[0] - t[1]))], 1e-9); m = (bc * H).min(1); k = m > melhor; melhor[k] = m[k]; qual[k] = i; B[k] = bc[k]
    fora = melhor < -1.5; B = np.where(fora[:, None], np.clip(B, 0, 1), B); B /= B.sum(1, keepdims=True); P = (q.get('carta0', q['carta'])[qual] * B[..., None]).sum(1); P[:, 0] = np.maximum(P[:, 0], 0 if q['par'] else -9); pl = q.get('pele') or s.pele                                       # a pele dona da carta: um mon pode ter mais de uma
    n = pl.normal(P); P = P - n * np.clip(pl.campo(P), -.012, .012)[:, None]; _, dono, S = pl.campo(P, True); t = Tinta(P.reshape(h, w, 3), n.reshape(h, w, 3), uu / max(1, w - 1), vv / max(1, h - 1)); t.s = S.reshape(h, w); dono = dono.reshape(h, w); nm = [g.nome for g in pl.G]
    t.eh = lambda *ns: np.isin(dono, [i for i, x in enumerate(nm) if x in ns]); return t

# ------------------------------------------------------------ malha: maior pedaco, simplificacao e cartas
def _pedacos(T, n):
    p = np.arange(n)
    while True:
        q = p.copy(); m = p[T].min(1)
        for i in range(3): np.minimum.at(q, T[:, i], m)
        q = q[q]
        if (q == p).all(): return p
        p = q
def _maior(P, T, minimo=60):
    r = _pedacos(T, len(P))[T[:, 0]]; u, c = np.unique(r, return_counts=True); T = T[np.isin(r, u[c >= minimo])]; k = np.unique(T); n = np.full(len(P), -1); n[k] = np.arange(len(k)); return P[k], n[T]
def simplifica(P, T, alvo, w):
    """Junta arestas pelo erro quadratico (Garland e Heckbert), em rodadas de arestas independentes. A linha x = 0 fica em x = 0."""
    P = P.copy(); meio = P[:, 0] < 1e-6; a, b, c = (P[T[:, i]] for i in range(3)); n = np.cross(b - a, c - a); ar = np.linalg.norm(n, axis=1); n = n / (ar[:, None] + 1e-12); pl = np.c_[n, -(n * a).sum(1)]; K = pl[:, :, None] * pl[:, None] * ar[:, None, None]; Q = np.zeros((len(P), 4, 4)); [np.add.at(Q, T[:, i], K) for i in range(3)]
    E = np.diag([-1., 1, 1, 1]); Q[meio] += E @ Q[meio] @ E; Q *= w[:, None, None] ** 2; F = [tuple(t) for t in T.tolist()]; viz = [set() for _ in P]
    for i, t in enumerate(F): [viz[v].add(i) for v in t]
    vivos = len(F); hb = .0; esc = float(np.median(ar)) * 1e-3
    while vivos > alvo:
        A = np.array([t for t in F if t is not None]); ed = np.sort(np.concatenate([A[:, [0, 1]], A[:, [1, 2]], A[:, [2, 0]]]), 1); ed, ct = np.unique(ed, axis=0, return_counts=True); i, j = ed.T; q = Q[i] + Q[j]; mm = meio[i] | meio[j]; ok = ~(meio[i] & meio[j] & (ct > 1)) & (ct < 3); d = P[i] - P[j]; L2 = (d * d).sum(1); md = (P[i] + P[j]) / 2; md[mm, 0] = 0
        M = q[:, :3, :3].copy(); tr = np.trace(M, axis1=1, axis2=2) * .003 + 1e-12; M[:, [0, 1, 2], [0, 1, 2]] += tr[:, None]; M[mm, 0, 0] += 1e3; x = np.linalg.solve(M, (-q[:, :3, 3] + md * tr[:, None])[..., None])[..., 0]; x[mm, 0] = 0; longe = ((x - md) ** 2).sum(1) > L2 * 1.2; x[longe] = md[longe]; x[:, 0] = np.maximum(x[:, 0], 0); xh = np.c_[x, np.ones(len(x))]; cu = np.einsum('ni,nij,nj->n', xh, q, xh) + L2 * esc * (w[i] + w[j]); cu[~ok] = 1e9; preso = set(); feitos = 0; lim = max(8, min(len(ed) // 7, (vivos - alvo) // 2 + 1))
        for e in np.argsort(cu, kind='stable'):
            if feitos >= lim or cu[e] >= 1e9: break
            u, v = int(i[e]), int(j[e])
            if u in preso or v in preso: continue
            fu, fv = viz[u], viz[v]; com = fu & fv; vu = {k for f in fu for k in F[f]} - {u, v}; vv = {k for f in fv for k in F[f]} - {u, v}
            if len(vu & vv) != len(com): continue
            r = [F[f] for f in (fu ^ fv)]; X = x[e]; R = P[np.array(r)]; N0 = np.cross(R[:, 1] - R[:, 0], R[:, 2] - R[:, 0]); m = np.array([[k == u or k == v for k in t] for t in r]); R[m] = X; N1 = np.cross(R[:, 1] - R[:, 0], R[:, 2] - R[:, 0]); l0, l1 = np.linalg.norm(N0, axis=1), np.linalg.norm(N1, axis=1); pe = sum(((R[:, a] - R[:, a - 1]) ** 2).sum(1) for a in range(3))
            if ((N0 * N1).sum(1) < .30 * l0 * l1).any() or (l1 < .06 * pe).any(): continue
            P[u] = X; meio[u] |= meio[v]; Q[u] += Q[v]; w[u] = max(w[u], w[v])
            for f in com:
                for k in F[f]: viz[k].discard(f)
                F[f] = None; vivos -= 1
            for f in list(viz[v]): F[f] = tuple(u if k == v else k for k in F[f]); viz[u].add(f)
            viz[v] = set(); preso |= vu | vv | {u}; feitos += 1
        if not feitos: break
    A = np.array([t for t in F if t is not None]); k = np.unique(A); n = np.full(len(P), -1); n[k] = np.arange(len(k)); return P[k], n[A]
def _cartas(P, T, osso):
    """Recorta a malha em pedacos vistos de frente por um dos 6 lados, sem sobrepor."""
    a, b, c = (P[T[:, i]] for i in range(3)); n = uni(np.cross(b - a, c - a)); E = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], float); R = n @ E.T; R[:, 4] += .06; l = R.argmax(1); ed = {}
    for i, t in enumerate(T):
        for x, y in ((0, 1), (1, 2), (2, 0)): ed.setdefault(tuple(sorted((t[x], t[y]))), []).append(i)
    pr = np.array([v for v in ed.values() if len(v) == 2])
    viz = [[] for _ in T]; [(viz[x].append(y), viz[y].append(x)) for x, y in pr]
    for _ in range(4):                                                      # alisa: triangulo cercado por outro lado passa para ele
        for i in range(len(T)):
            v = [l[k] for k in viz[i]]
            for o in set(v):
                if o != l[i] and v.count(o) >= 2 and R[i, o] > .30: l[i] = o; break
    def comps(rot):
        p = np.arange(len(T)); q = pr[[rot[x] == rot[y] for x, y in pr]]
        while True:
            z = p.copy(); m = p[q].min(1); np.minimum.at(z, q[:, 0], m); np.minimum.at(z, q[:, 1], m); z = z[z]
            if (z == p).all(): return p
            p = z
    for _ in range(3):
        co = comps(l.tolist()); u, ct = np.unique(co, return_counts=True)
        for x in u[ct < 6]:
            g = np.where(co == x)[0]; v = [l[k] for i in g for k in viz[i] if co[k] != x]; v = [o for o in set(v) if R[g, o].min() > .16]
            if v: l[g] = max(v, key=lambda o: R[g, o].sum())
    dom = np.array([np.bincount(osso[t]).argmax() for t in T]); co = comps(l.tolist()); S = []
    def sobra(g, e):
        X = P[T[g]][..., list([(2, 1), (0, 2), (0, 1)][e // 2])]; m = X.mean(1); d = 0
        for k, t in enumerate(X):
            q = (t[1, 1] - t[2, 1]) * (t[0, 0] - t[2, 0]) + (t[2, 0] - t[1, 0]) * (t[0, 1] - t[2, 1])
            if abs(q) < 1e-12: continue
            a = ((t[1, 1] - t[2, 1]) * (m[:, 0] - t[2, 0]) + (t[2, 0] - t[1, 0]) * (m[:, 1] - t[2, 1])) / q; b = ((t[2, 1] - t[0, 1]) * (m[:, 0] - t[2, 0]) + (t[0, 0] - t[2, 0]) * (m[:, 1] - t[2, 1])) / q; z = (a > .02) & (b > .02) & (a + b < .98); z[k] = False; d += z.sum()
        return d
    for x in np.unique(co):
        g = np.where(co == x)[0]; e = l[g[0]]
        if len(g) > 3 and sobra(g, e): 
            for y in np.unique(dom[g]):
                k = g[dom[g] == y]
                if len(k) > 3 and sobra(k, e): eixo = P[T[k]].mean(1)[:, [(0, 1, 2), (1, 0, 2), (2, 0, 1)][e // 2][0]]; md = np.median(eixo); S += [(k[z], e) for z in (eixo <= md, eixo > md) if z.any()]
                else: S.append((k, e))
        else: S.append((g, e))
    return S
