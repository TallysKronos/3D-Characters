"""Serpentes com rosto vivo: corpo inteirico que dobra sem emenda por varios ossos, vareta que acompanha o corpo, no de corda e a cabeca em lente da linha da Anaconda do retrato."""
import numpy as np
import rosto_vivo as rv
from lowpoly import V, uni
from vivo import c1, suave, eixos, elip
from voo import molde, poli

class Fio:
    """Faz as vezes da pele para um corpo comprido: a direcao de fora vem do proprio Corpo, na hora de pintar."""
    G = []
    def __init__(s, X, F, L, R, x): s.d = (np.concatenate([X, F, L, R], 1), x)
    def tinta(s, w, h):
        from lowpoly import Tinta
        D, x = s.d; uu, vv = np.meshgrid(np.linspace(0, 1, w), np.linspace(0, 1, h)); y = x[0] + vv[:, 0] * (x[-1] - x[0]); M = np.stack([np.interp(y, x, D[:, i]) for i in range(D.shape[1])], 1)[:, None]; g = 2 * np.pi * uu[..., None]
        d = M[..., 3:6] * np.cos(g) * M[..., 10:11] + M[..., 6:9] * np.sin(g) * M[..., 9:10]; return Tinta(M[..., :3] + d, uni(d), uu, vv)
    def campo(s, P, tudo=False): z = np.zeros(len(P)); return (z, z.astype(int), z) if tudo else z
    def sombra(s, P, N): return np.zeros(len(P))
    def normal(s, P): return np.broadcast_to(V(0, 1, 0), P.shape).copy()

class Corpo:
    """P = [(x, y, z, raio)] ou [(x, y, z, raio de lado, raio de frente)]; barriga = direcao da barriga em cada ponto (angulo 0; costas = 180). ossos na ordem do fio; juntas = ponto (x, y, z) onde cada osso seguinte assume."""
    def __init__(s, m, ossos, juntas, P, barriga, passa=.05, n=3):
        k = np.asarray(P, float); k = k if k.shape[1] == 5 else np.c_[k, k[:, 3]]; k = suave(k, n); s.X, s.R = k[:, :3], np.maximum(k[:, 3:], 0); F = suave(barriga, n)[:len(k)]
        s.T = uni(np.gradient(s.X, axis=0)); s.F = uni(F - s.T * (F * s.T).sum(1)[:, None]); s.L = np.cross(s.T, s.F); s.s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(s.X, axis=0), axis=1))]; s.m, s.ossos = m, ossos
        s.j = [s.perto(p) for p in juntas]; s.passa = passa
    def perto(s, p): return float(s.s[np.linalg.norm(s.X - V(*p), axis=1).argmin()])
    def em(s, x, G): return np.stack([np.interp(x, s.s, G[:, i]) for i in range(G.shape[1])], -1)
    def peso(s, x):
        e = lambda q: np.clip(q, 0, 1) ** 2 * (3 - 2 * np.clip(q, 0, 1)); x = np.asarray(x, float); g = np.array([np.ones(len(x))] + [e((x - j) / (2 * s.passa) + .5) for j in s.j] + [np.zeros(len(x))]); W = (g[:-1] - g[1:]).T; o = np.argsort(-W, 1, kind='stable')[:, :3]; w = np.take_along_axis(W, o, 1)
        if w.shape[1] < 3: o = np.c_[o, np.zeros((len(o), 3 - o.shape[1]), int)]; w = np.c_[w, np.zeros((len(w), 3 - w.shape[1]))]
        nomes = [q[0] for q in s.m.ossos]; w = np.round(w / w.sum(1, keepdims=True), 3); return np.array([nomes.index(q) for q in s.ossos])[o], w
    def pele(s, pinta, n=12, dens=1.6): s._tubo(s.X, s.R, s.F, s.L, s.s, pinta, n, dens); return s
    def ponto(s, x, ang, fora=0.):
        """Ponto da pele: x = metros ao longo do fio, ang = graus a partir da barriga (sinal = lado). Devolve (ponto, direcao de fora)."""
        x = np.atleast_1d(np.asarray(x, float)); a = np.radians(ang); X, R, F, L = (s.em(x, G) for G in (s.X, s.R, s.F, s.L)); d = F * R[:, 1:] * np.cos(a) + L * R[:, :1] * np.sin(a); N = uni(d); return X + d + N * fora, N
    def vareta(s, a, b, ang, r, pinta, contas=(), n=5, passo=.03, fora=.3, conta=1.7):
        """Cano que corre pela pele de a ate b (metros), engrossando em cada conta."""
        x = np.linspace(a, b, max(3, int(round(abs(b - a) / passo)) + 1)); k = [(q, 1.) for q in x if all(abs(q - c) > r * 1.6 for c in contas)] + [(c + d * r, e) for c in contas for d, e in ((-1.15, 1), (-.95, conta), (0, conta * 1.08), (.95, conta), (1.15, 1))]; k.sort(); x, e = np.array(k).T
        P, N = s.ponto(x, ang, r * fora); T = uni(np.gradient(P, axis=0)); N = uni(N - T * (N * T).sum(1)[:, None]); s._tubo(P, np.stack([r * e, r * e], 1), N, np.cross(T, N), x, pinta, n, .9)
    def _tubo(s, X, R, F, L, x, pinta, n, dens):
        th = np.linspace(0, 2 * np.pi, n + 1); A = X[:, None] + np.cos(th)[None, :, None] * F[:, None] * R[:, None, 1:] + np.sin(th)[None, :, None] * L[:, None] * R[:, None, :1]; J, W = s.peso(x); c = 2 * np.pi * R.max(); tr = []
        for i in range(len(X) - 1):
            for k in range(n):
                for t in ([(i, k), (i, k + 1), (i + 1, k + 1)], [(i, k), (i + 1, k + 1), (i + 1, k)]):
                    p = [A[q] for q in t]; N = np.cross(p[1] - p[0], p[2] - p[0])
                    if np.linalg.norm(N) > 1e-9: tr.append(t if N @ (sum(p) / 3 - (X[i] + X[i + 1]) / 2) > 0 else t[::-1])
        t = np.array(tr); r, k = t[..., 0], t[..., 1]
        def f(t, a=float(x[0]), b=float(x[-1])): t.s = a + t.v * (b - a); g = 360 * t.u; t.ang = 180 - abs(g - 180); t.lado = np.where(g < 180, 1, -1); t.r = np.interp(t.s, x, R[:, 0]); return pinta(t)
        s.m.pele = getattr(s.m, 'pele', None) or Fio(X, F, L, R, x); s.m.pecas.append(dict(osso=s.ossos[0], carta=A[r, k], q=np.stack([k / n * c, -x[r]], -1), J=J[r], W=W[r], pinta=f, par=False, dens=dens, livre=True, pele=Fio(X, F, L, R, x)))

def argola(m, osso, c, normal, R, r, pinta, n=10, lados=5, ref=(.13, 1, .07)):
    c, w = V(*c), uni(V(*normal)); u = uni(np.cross(V(*ref), w)); v = np.cross(w, u); g = np.linspace(0, 2 * np.pi, n + 1); d = np.outer(np.cos(g), u) + np.outer(np.sin(g), v); T = np.outer(-np.sin(g), u) + np.outer(np.cos(g), v); Ru, Rv = R if np.ndim(R) else (R, R)
    m.tubo(osso, [(*(c + u * np.cos(a) * Ru + v * np.sin(a) * Rv), r, r) for a in g], pinta, lados, tuple(w), livre=True, tampa=False, tang=T, corte=uni(np.cross(T, w)), dens=.8)
def no_corda(m, osso, c, R, normal, pinta, k=5):
    """No em flor: k voltas de corda trancadas em roda, iguais dos dois lados."""
    c, w = V(*c), uni(V(*normal)); u = uni(np.cross(V(0, 1, .01), w)); v = np.cross(w, u)
    for i in range(k): a = 2 * np.pi * i / k + .3; d, e = u * np.sin(a) + v * np.cos(a), u * np.cos(a) - v * np.sin(a); argola(m, osso, c + d * R * .50, w + e * .45, R * .42, R * .19, pinta)
    elip(m, osso, c, (R * .30,) * 3, pinta, False, 6)
def losango(m, osso, c, larg, alto, esp, fora, dentro, dl, da, lado=(1, 0, 0), cima=(0, 1, 0)):
    """Pipa macica: borda numa cor, miolo (meias medidas dl, da) em outra."""
    c, l, a = V(*c), uni(V(*lado)), uni(V(*cima)); f = np.cross(l, a)
    def p(t): d = t.p - c; t.cor(c1(fora)); t.cor(c1(dentro), abs(d @ l) / dl + abs(d @ a) / da < 1); return t.img
    for e in (1, -1):
        for x in (1, -1):
            for y in (1, -1): m.placa(osso, [c + f * e * esp, c + l * x * larg, c + a * y * alto], p, None, tuple(f * e), dens=2.4, livre=True)

VD, VDE, CR, CRE, OU, OUE, VI, VIE, TINTA = map(c1, ('24452f', '16301f', 'feefc8', 'd6bd90', 'fcc440', 'd6962a', '8f223e', '5e172a', '08100b'))
ouro = lambda t: (t.cor(OU), t.cor(OUE, t.n[..., 1] < -.45), t.img)[-1]; vinho = lambda t: (t.cor(VI), t.cor(VIE, t.n[..., 1] < -.30), t.img)[-1]
CILIO = [(.10, 1.0), (.70, 1.20), (1.50, 1.05), (1.02, .02), (.80, .42), (.45, .80)]      # unico preto fixo do olho: o rabo do cilio (o contorno e do olho vivo; fixo, o olho fechado vira buraco)
def lente(m, T, k, topo, cx, cz, aro, faixa, coroa, mancha, boca, OV):
    """Cabeca em lente. T = linhas da ficha (y, meia largura, frente, tras) em pontos; k = metros por ponto; topo = (y da ficha, altura no mundo); faixa = (a, y) da linha verde da testa; coroa = (z, rx, rz, miolo); mancha = (z, y, rz, ry); boca = (y, a, sobe)."""
    T = np.array(T, float); Y = lambda y: topo[1] - (np.asarray(y, float) - topo[0]) * k; fa = np.array(faixa, float); G = np.linspace(0, np.pi, 17)
    testa = lambda a, y, z: y > np.where(z > 0, np.interp(a / k, fa[:, 0], Y(fa[:, 1])), Y(aro))
    def cara(t):
        a, y, z = abs(t.x), t.y, t.z; t.cor(CR); t.cor(CRE, y < Y(T[-1, 0]) + (Y(aro) - Y(T[-1, 0])) * np.interp(z, [-.20, .0, .10], [.75, .20, -.1]))
        ve = testa(a, y, z); t.cor(VD, ve); d = np.hypot(t.x / coroa[1], (z - coroa[0]) / coroa[2]); t.cor(OU, (d < 1) & (d > coroa[3]) & (y > Y(aro)))
        c = np.radians(20); u, v = z - mancha[0], y - mancha[1]; t.cor(VD, ~ve & ((((u * np.cos(c) + v * np.sin(c)) / mancha[2]) ** 2 + ((v * np.cos(c) - u * np.sin(c)) / mancha[3]) ** 2) < 1))
        if OV: d = np.stack([a, y, z], -1) - OV[0]; u, v = d @ OV[2] / OV[4], d @ OV[3] / OV[5]; t.cor(TINTA, ~ve & (abs(d @ OV[1]) < .035) & poli(u, v, CILIO))
        t.cor(TINTA, (z > .05) & (a < boca[1]) & (abs(y - boca[0] - boca[2] * a / boca[1]) < .0030)); return t.img
    molde(m, 'cabeca', [[(w * k * np.sin(g) if 0 < g < 3.14 else 0, float(Y(y)), cz + (f + b) / 2 * k + (f - b) / 2 * k * np.cos(g)) for g in G] for y, w, f, b in T], cara, 3.); q = m.pecas[-1]; q['solido'] = q['espelho'] = True; q['P'] = q['P'] + V(cx, 0, 0); cara.testa = testa; return cara
def palpebra(m, pinta, cara):
    """Depois de `rente`: fechada, a palpebra continua o verde da testa em vez de cobrir com creme."""
    def nova(t): pinta(t); rv.LIMPA and t.cor(VD, cara.testa(abs(t.x), t.y, t.z)); return t.img
    for q in m.pecas:
        if q['pinta'] is pinta: q['pinta'] = nova
    return nova
def pele_ovais(ovais, losangos=(), claro=80, garganta=(9, 9)):
    """Verde nas costas, creme na barriga; ovais = [(s, angulo, meio comprimento, meia altura)] em metros."""
    def f(t):
        baixo = t.n[..., 1] < -.55; t.cor(VD); t.cor(VDE, baixo); c = t.ang < claro; t.cor(CR, c); t.cor(CRE, c & ((t.s > garganta[0]) & (t.s < garganta[1])))
        for s0, g, a, b in ovais: d = np.hypot((t.s - s0) / a, np.radians(t.ang - g) * t.r / b); t.cor(CR, (d < 1) & (d > .66))
        for s0, g, a, b in losangos: t.cor(CR, abs(t.s - s0) / a + abs(np.radians(t.ang - g)) * t.r / b < 1)
        return t.img
    return f
