"""Motor de fita: corpo comprido que se apoia, levanta um pedaco e pousa adiante. Metas e fontes em tecnicas/FITA.md.

1. Cadeia: cada pedaco de fita e uma corrente de ossos de tamanho fixo. A pose diz para onde vai cada junta; `resolve` acha a curva que passa perto delas sem esticar e com as duas pontas no lugar.
2. Apoio: junta com segue = 0 esta plantada; o corpo se mexe e ela nao. `pisada` e o passo: parada no chao, depois erguida e pousada adiante, como a cobra que anda de lado.
3. Cabecas: cada uma tem um giro proprio no espaco (`cabecas` = quanto ignora o giro do corpo). A acordada mira; a que dorme so respira e e levada.

Chaves de pose novas: '@k3' = (x, y, z, 0, 1) desloca a junta 3 da cadeia k, em metros; '@~osso' = desliza o osso, em metros.
"""
import numpy as np
from lowpoly import V, uni, quat, qmul, vira
from anima import S, cena, mistura, inv, un
from nado import gira, eixo_q
from ave import Ave
suave = lambda x: float(np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1)))
def veste(m, A, juntas, meia=.42):
    """Pesos ao longo da fita. juntas = {tag: (ossos, [lugar 0..1 em que cada osso comeca])}. Rode depois de A.monta."""
    nm = [o[0] for o in m.ossos]; b = len(m.pecas) - len(A.F)
    for i, F in enumerate(A.F):
        if F[0] not in juntas: continue
        os_, j = juntas[F[0]]; _, k, v, L = A.bandas[F[0]]; q = m.pecas[b + i]; s = np.interp(-q['q'][..., 1] / L, v, k); g = [np.ones(s.shape)]
        for n in range(1, len(j)): h = meia * min(j[n] - j[n - 1], (j[n + 1] if n + 1 < len(j) else 1.) - j[n]); x = np.clip((s - j[n]) / (2 * h) + .5, 0, 1); g.append(x * x * (3 - 2 * x))
        W = np.stack([a - c for a, c in zip(g, g[1:] + [np.zeros(s.shape)])], -1); W = np.concatenate([W, np.zeros((*s.shape, 3))], -1); o = np.argsort(-W, -1)[..., :3]; w = np.take_along_axis(W, o, -1); q['J'] = np.array([nm.index(x) for x in os_] + [0] * 3)[o]; q['W'] = (w / w.sum(-1, keepdims=True)).round(3)
def pisada(f, comp, alto, apoio=.62):
    """Um passo: f = 0 e o toque. Parada no chao durante o apoio (vai para tras na velocidade do corpo); no ar, sobe e volta para a frente sem tranco. Devolve (alto, frente)."""
    f = f % 1; c = comp / 2
    if f < apoio: return 0., c - comp * f / apoio
    u = (f - apoio) / (1 - apoio); v = -comp / apoio * (1 - apoio); h = 2 * u ** 3 - 3 * u * u; return alto * np.sin(np.pi * u) ** 1.4, float(-c * (h + 1) + c * (-h) + v * (u ** 3 - 2 * u * u + u) + v * (u ** 3 - u * u))
class Fita(Ave):
    """cadeias = {k: (ossos, fim, segue)}: fim = osso em que a ultima junta termina (filho do ultimo osso, ou o no onde o aro se fecha); segue = quanto cada junta acompanha o corpo, da primeira ate o fim. cabecas = {osso: 0..1}. pes = cadeias em que a junta 1 e um pe: ela fica na altura e na frente que a pose manda, e so escorrega para o lado o que o tamanho do osso pede."""
    def __init__(s, m, cadeias={}, cabecas={}, pes=(), **k):
        super().__init__(m, **k); s.cad = {c: (o, f, list(g) if np.ndim(g) else [g] * (len(o) + 1)) for c, (o, f, g) in cadeias.items()}; s.cab, s.pes, s.solto = cabecas, pes, 0.; s.no = {f'@{c}{i}': (0, 0, 0, 0, 1) for c, (o, _, _) in s.cad.items() for i in range(1, len(o) + 1)}
    def resolve(s, ps, dep=None, dt=0):
        ps = dict(ps); r = s.nomes[0]; pos = V(*ps.get('pos', (0, 0, 0))); R = {o: quat(v) for o, v in ps.items() if o in s.nomes}; D = {o[2:]: V(*v[:3]) * v[4] for o, v in ps.items() if o[:2] == '@~'}; G, T = {r: R.get(r, (0., 0., 0., 1.))}, {r: s.p[r] + pos}; g0 = G[r]; dono = {o: (c, i) for c, (O, _, _) in s.cad.items() for i, o in enumerate(O)}; feito = {}
        def mundo(o):
            if o in G: return G[o], T[o]
            a = s.pai[o]; g, t = mundo(a); T[o] = t + gira(g, s.p[o] - s.p[a] + D.get(o, 0))
            if o in dono:
                c, i = dono[o]
                if i == 0: resolve_c(c)
                G[o] = feito[c][i]; R[o] = qmul(inv(g), G[o])
            elif o in s.cab: G[o] = qmul(mistura(g0, (0, 0, 0), s.cab[o]), R.get(o, (0., 0., 0., 1.))); R[o] = qmul(inv(g), G[o])
            else: G[o] = qmul(g, R.get(o, (0., 0., 0., 1.)))
            return G[o], T[o]
        def resolve_c(c):
            O, fim, seg = s.cad[c]; P = [s.p[o] for o in O] + [s.p[fim]]; X = []
            for i, (q, k) in enumerate(zip(P, seg)): d = ps.get(f'@{c}{i}', (0, 0, 0, 0, 0)); X.append(q + (s.p[r] + pos + gira(g0, q - s.p[r]) - q) * k + V(*d[:3]) * d[4])
            X[0] = T[O[0]]; X[-1] = mundo(fim)[1] if s.pai[fim] != O[-1] else X[-1]; L = [np.linalg.norm(b - a) for a, b in zip(P, P[1:])]; fi, n0 = X[-1], int(c in s.pes)
            if n0: d = X[1] - X[0]; e = 1 if P[1][0] >= 0 else -1; d[0] = e * np.sqrt(max(L[0] ** 2 - d[1] ** 2 - d[2] ** 2, (.25 * L[0]) ** 2)); X[1] = X[0] + uni(d) * L[0]
            ini = X[n0]
            for _ in range(40):
                X[-1] = fi
                for i in range(len(L) - 1, n0 - 1, -1): X[i] = X[i + 1] + uni(X[i] - X[i + 1]) * L[i]
                X[n0] = ini
                for i in range(n0, len(L)): X[i + 1] = X[i] + uni(X[i + 1] - X[i]) * L[i]
            s.solto = max(s.solto, float(np.linalg.norm(X[-1] - fi))); feito[c] = [un(qmul(vira(uni(gira(g0, b - a)), uni(y - x)), g0)) for a, b, x, y in zip(P, P[1:], X, X[1:])]
        for o in s.nomes: mundo(o)
        S_ = {**R, 'pos': (float(pos[0]), 0., float(pos[2])), 'salto': float(ps.get('salto', 0)) + float(pos[1])}; S_.update({'~' + o: tuple(float(x) for x in v) for o, v in D.items()}); return S_
    def junta(s, c, i, x=0., y=0., z=0.): return {f'@{c}{i}': (x, y, z, 0, 1)}
    def onda(s, c, t, amp=(0, 0, 0), k=1., voltas=1, fase=0.):
        """Onda que corre pela cadeia: amp = (lado, alto, frente) em metros, k = ondas ao longo dela. As pontas ficam quietas."""
        n = len(s.cad[c][0]); R = {}
        for i in range(1, n): u = i / n; e = np.sin(np.pi * u); w = e * np.sin(2 * np.pi * (voltas * t - k * u - fase)); R[f'@{c}{i}'] = (amp[0] * w, amp[1] * w, amp[2] * w, 0, 1)
        return R
