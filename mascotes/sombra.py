"""Motor de mestre e sombra: a sombra repete o gesto meio tempo depois, a corda liga os dois e o dancarino se equilibra sobre um pe. Metas e fontes em tecnicas/SOMBRA.md.

1. Eco: `eco` = {osso da sombra: (osso do mestre, ganho)} e `atraso` em segundos. A sombra faz o que o mestre fez ha pouco, maior ou menor. O que a pose mandar na sombra soma por cima.
2. Corda: `cordas` = {nome: dict(ossos, P, prende, lembra, hz, freio, g, r)}. Cada no tem peso e mola; presilhas em `prende` = {no: (osso, ponto)} nunca soltam; os pedacos nao esticam. lembra = [(osso A, osso B, 0..1)] diz de quem cada no guarda o lugar (sem isso, so a gravidade).
3. Equilibrio: '@eq' = (1 ou -1, 0, 0, 0, 1) poe o centro de massa em cima da ponta do pe E ou D. A sombra nao pesa.
4. Joelho: '@abre_E' '@abre_D' = (graus, 0, 0, 0, 1) gira a perna em volta da reta quadril-tornozelo: o joelho abre para o lado sem o pe sair do lugar.
5. Limita = {osso solto: (osso da mao, ponto, osso preso, ponto, comprimento)}: a guia puxa a sombra de volta quando ela passa do comprimento.
6. Solta: ossos em `solta` = {osso: 0..1} vivem no espaco: ignoram (0) ou seguem (1) o giro do corpo. '@~osso' os leva, em metros.
"""
import numpy as np
from lowpoly import V, uni, quat, qmul, vira, matriz
from anima import S, cena, mistura, inv, un
from nado import gira, eixo_q
from ave import Ave
from fita import suave
class Regente(Ave):
    def __init__(s, m, eco={}, atraso=.18, cordas={}, solta={}, sem_peso=(), limita={}, **k):
        super().__init__(m, **k); s.eco, s.atraso, s.cordas, s.solta, s.limita, s.puxa = eco, atraso, cordas, solta, limita, 0.; s.no['@eq'] = (0, 0, 0, 0, 1); s.falta = {}
        if s.pe: s.no.update({'@abre_E': (0, 0, 0, 0, 1), '@abre_D': (0, 0, 0, 0, 1)})
        s.massa = s._massas(tuple(sem_peso)); m.depois = m.depois + [s._cordas]
    def _massas(s, fora):
        """Peso e centro de cada osso, pela area das pecas."""
        M = {}
        def poe(o, w, c): a, b = M.get(o, (0., V(0, 0, 0))); M[o] = (a + w, b + c * w)
        for q in s.m.pecas:
            if 'carta' not in q: continue
            A, J, W = np.array(q['carta'], float), q['J'], q['W']; ar = np.linalg.norm(np.cross(A[:, 1] - A[:, 0], A[:, 2] - A[:, 0]), axis=1) / 2; d = np.take_along_axis(J, W.argmax(2)[..., None], 2)[:, 0, 0]
            for j in np.unique(d):
                e = d == j; w = float(ar[e].sum()); c = (A[e].mean(1) * ar[e][:, None]).sum(0) / max(w, 1e-12); o = s.nomes[j]; poe(o, w, c)
                if q.get('par'): poe(o[:-2] + '_D' if o.endswith('_E') else o, w, c * [-1, 1, 1])
        return {o: (w, c / w) for o, (w, c) in M.items() if not o.startswith(fora) and w > 0} if fora else {o: (w, c / w) for o, (w, c) in M.items() if w > 0}
    def mundo(s, R):
        G, T = {}, {}
        for o in s.nomes:
            a = s.pai[o]; q = quat(R.get(o, (0, 0, 0)))
            if a: T[o] = gira(G[a], s.p[o] - s.p[a] + V(*R.get('~' + o, (0, 0, 0)))) + T[a]; G[o] = qmul(G[a], q)
            else: T[o] = s.p[o] + V(*R.get('pos', (0, 0, 0))); G[o] = q
        return G, T
    def centro(s, R): G, T = s.mundo(R); W = sum(w for w, _ in s.massa.values()); return sum((T[o] + gira(G[o], c - s.p[o])) * w for o, (w, c) in s.massa.items()) / W, G, T
    def resolve(s, ps, dep=None, dt=0):
        ps = dict(ps); eq = ps.pop('@eq', (0,))[0]; ab = {l: ps.pop('@abre_' + l, (0,))[0] for l in 'ED'}; D = {k[2:]: tuple(float(x) for x in ps.pop(k)[:3]) for k in [k for k in ps if k[:2] == '@~']} if s.pe else {}; R = super().resolve(ps, dep, dt)
        if abs(eq) > 1e-3 and s.pe:
            l = 'E' if eq > 0 else 'D'
            for _ in range(3):
                c, G, T = s.centro(R); sola = s.pe.sola['@'] * [1 if l == 'E' else -1, 1, 1]; sola = sola[sola[:, 1] < sola[:, 1].min() + .02 * s.L].mean(0); d = (T['pe_' + l] + gira(G['pe_' + l], sola) - c) * abs(eq); x, y, z = ps.get('pos', (0, 0, 0)); ps['pos'] = (x + d[0], y, z + d[2]); R = super().resolve(ps, dep, dt)
        for l, g in ab.items():
            if not s.pe or abs(g) < 1e-3: continue
            G, T = s.mundo(R); a, b, c = (o + '_' + l for o in ('coxa', 'canela', 'pe')); k = eixo_q(T[c] - T[a], g * (-1 if l == 'E' else 1)); ga, gb = qmul(k, G[a]), qmul(k, G[b]); R[a] = qmul(inv(G[s.pai[a]]), ga); R[b] = qmul(inv(ga), gb); R[c] = qmul(inv(gb), G[c])
        R.update({'~' + o: v for o, v in D.items()}); return R
    # ---------- eco
    def _eco(s, f, dur, laco):
        d = s.atraso / dur
        def g(t):
            P = dict(f(t)); Q = f((t - d) % 1 if laco else max(0., t - d)) if s.eco else {}
            for o, (de, k) in s.eco.items():
                q = quat(Q.get(de, (0, 0, 0))); q = tuple(q) if q[3] >= 0 else tuple(-x for x in q); n = np.linalg.norm(q[:3]); a = 2 * np.degrees(np.arctan2(n, q[3])); e = eixo_q(q[:3], a * k) if n > 1e-9 else (0., 0., 0., 1.); P[o] = qmul(e, quat(P.get(o, (0, 0, 0))))
            return P
        return g
    def faz(s, dur, **c): super().faz(dur, **{n: s._eco(f, dur[n], n in ('espera', 'andar', 'vitoria')) for n, f in c.items()})
    def gesto(s, nome, quadros, *cenas, mais=lambda t: {}):
        k = max(1, round(quadros / 24 / s.d)); f = cena((0, s.no), *[(q[0] / quadros, {**s.no, **q[1]}, *q[2:]) for q in cenas], (1, s.no)); h = s._eco(lambda t: s.soma(f(t), mais(t)), quadros / 24, False); g = lambda t: s.soma(s.esp((t * k) % 1), h(t)); s.m.anim(nome, quadros / 24, lambda t: s.resolve(g(t), g(min(1, t + 1 / quadros)))); s.m.gestos[nome] = k; s.tudo()
    # ---------- cordas e ossos soltos, depois do chao, das molas e da emenda
    def _cordas(s, m):
        if getattr(m, 'molas', None): return
        for _, _, C in m.anims:
            for R in C:
                for o, k in s.solta.items():
                    q0 = s.nomes[0]; a = s.pai[o]; G, T = s.mundo(R); g = mistura((0., 0., 0., 1.), G[q0], k); alvo = s.p[o] + V(*R.get('~' + o, (0, 0, 0))) + (T[q0] - s.p[q0]) * [1, 0, 1]; R['~' + o] = tuple(float(x) for x in gira(inv(G[a]), alvo - T[a]) - (s.p[o] - s.p[a])); R[o] = qmul(qmul(inv(G[a]), g), quat(R.get(o, (0, 0, 0))))
                    if o in s.limita:      # a sombra solta nunca passa do comprimento da guia
                        b, q, c, w, mx = s.limita[o]; G, T = s.mundo(R); h = T[b] + gira(G[b], V(*q) - s.p[b]); e = T[c] + gira(G[c], V(*w) - s.p[c]) - h; d = np.linalg.norm(e); f = .05 * mx; u = f * np.logaddexp(0, (d - mx + 2 * f) / f); s.puxa = max(s.puxa, float(u)); R['~' + o] = tuple(float(x) for x in V(*R['~' + o]) - gira(inv(G[a]), e / d * min(u, d * .9)))
        MU = {n: [s.mundo(R) for R in C] for n, _, C in m.anims}
        for c in s.cordas.values():
            Z = {}
            for nome, t, C in sorted(m.anims, key=lambda a: a[0] != 'espera'):
                X = s._simula(c, MU[nome], float(t[1] - t[0]), nome in ('espera', 'andar', 'vitoria')); n = len(X)
                if nome == 'espera': Z['e'] = X
                E = Z['e']; u = n - 1; q = m.gestos.get(nome)
                if nome not in ('espera', 'andar', 'vitoria'):
                    for i in range(n):
                        w = suave(1 - i / 4) if q else suave(1 - i / 3); w = max(w, suave(1 - (u - i) / 12) if nome != 'queda' else 0); y = (i / u * (q or 0) * (len(E) - 1)) % (len(E) - 1); j = int(y); b = y - j; X[i] = X[i] * (1 - w) + (E[j] * (1 - b) + E[(j + 1) % (len(E) - 1)] * b) * w
                        if w > 1e-4: X[i] = s._presa(c, X[i], MU[nome][i])
                s._grava(c, X, C, MU[nome])
    def _presa(s, c, x, F):
        """Depois de misturar com a espera: devolve as presilhas ao lugar, espalha a diferenca pela corda e acerta os comprimentos."""
        P = np.array(c['P'], float); N = len(P); fe = c.get('fecha', False); G, T = F; pr = c['prende']; k = np.array(sorted(pr)); pin = np.array([T[pr[j][0]] + gira(G[pr[j][0]], V(*pr[j][1]) - s.p[pr[j][0]]) for j in k]); d = pin - x[k]; i = np.arange(N); K, D = (np.r_[k - N, k, k + N], np.r_[d, d, d]) if fe else (k, d); x = x + np.stack([np.interp(i, K, D[:, e]) for e in range(3)], 1); a = np.arange(N if fe else N - 1); b = (a + 1) % N; L = np.linalg.norm(P[b] - P[a], axis=1) * c.get('folga', 1.); mole = np.ones(N); mole[k] = 0; r = c.get('r', 0.)
        for _ in range(30):
            for j in range(len(a)): u, v = a[j], b[j]; e = x[v] - x[u]; l = np.linalg.norm(e); q = e * ((l - L[j]) / max(l * (mole[u] + mole[v]), 1e-9)); x[u] += q * mole[u]; x[v] -= q * mole[v]
            if r: x[:, 1] = np.where(mole > 0, np.maximum(x[:, 1], r), x[:, 1])
        return x
    def _simula(s, c, F, dt, laco):
        P = np.array(c['P'], float); N = len(P); fecha = c.get('fecha', False); a = np.arange(N if fecha else N - 1); b = (a + 1) % N; L = np.linalg.norm(P[b] - P[a], axis=1) * c.get('folga', 1.); g, hz, fr, r = c.get('g', 0.), c.get('hz', 2.), c.get('freio', .3), c.get('r', 0.); n = len(F); pr = c['prende']; k = np.array(sorted(pr)); mole = np.ones(N); mole[k] = 0
        pt = lambda i, o, q: F[i][1][o] + gira(F[i][0][o], V(*q) - s.p[o]); pin = np.array([[pt(i, *pr[j]) for j in k] for i in range(n)]); me = c.get('lembra'); alvo = np.array([[(pt(i, A, q) * (1 - w) + pt(i, B, q) * w) for q, (A, B, w) in zip(P, me)] for i in range(n)]) if me else None
        x = (alvo[0] if me else P + (pin[0][0] - P[k[0]])).copy(); v = np.zeros_like(x); sub = 4; h = dt / sub; w0 = 2 * np.pi * hz; seq = list(range(n - 1)) * 3 + [n - 1] if laco else [0] * 40 + list(range(n)); ant = 0; Y = [None] * n; grupos = [a[0::2], a[1::2]] if not (fecha and N % 2) else [a[0:-1:2], a[1:-1:2], a[-1:]]
        for i in seq:
            for q in range(1, sub + 1):
                p = pin[ant] + (pin[i] - pin[ant]) * q / sub; f = np.zeros_like(x); f[:, 1] = -g
                if me: y = alvo[ant] + (alvo[i] - alvo[ant]) * q / sub; v = (v + h * (f + w0 * w0 * (y - x))) / (1 + 2 * h * fr * w0 + h * h * w0 * w0)
                else: v = (v + h * f) * np.exp(-h * fr * 12)
                z = x + h * v; z[k] = p
                for _ in range(24):
                    for e in grupos:
                        i0, i1 = a[e], b[e]; d = z[i1] - z[i0]; l = np.linalg.norm(d, axis=1); w1, w2 = mole[i0], mole[i1]; u = d * ((l - L[e]) / np.maximum(l * (w1 + w2), 1e-9))[:, None]; z[i0] += u * w1[:, None]; z[i1] -= u * w2[:, None]
                    if r: z[:, 1] = np.where(mole > 0, np.maximum(z[:, 1], r), z[:, 1])
                v = (z - x) / h; x = z
            ant = i; Y[i] = x.copy()
        if laco: Y[-1] = Y[0]
        l = np.array([np.linalg.norm(y[b] - y[a], axis=1) / L for y in Y]); s.falta[c['ossos'][0]] = max(s.falta.get(c['ossos'][0], 0.), float(abs(l - 1).max())); return Y
    def _grava(s, c, X, C, F):
        P = np.array(c['P'], float); N = len(P); fe = c.get('fecha', False); tg = lambda x: np.array([uni((x[(i + 1) % N] if fe or i < N - 1 else x[i]) - (x[i - 1] if fe or i else x[i])) for i in range(N)]); T0 = tg(P)
        for x, R, (G, T) in zip(X, C, F):
            T1 = tg(x)
            for i, o in enumerate(c['ossos']):
                a = s.pai[o]; g = qmul(vira(gira(G[a], T0[i]), T1[i]), G[a]); R[o] = qmul(inv(G[a]), g); R['~' + o] = tuple(float(y) for y in gira(inv(G[a]), x[i] - T[a]) - (s.p[o] - s.p[a]))
def ossos_corda(m, A, tag, nome, C, n, pai, fecha=False):
    """Cria os ossos da corda (um por no) e devolve (ossos, pontos em metros, lugares para `veste`)."""
    from arlequim import no_caminho
    q, P = no_caminho(C, n, fecha); O = [f'{nome}{i}' for i in range(n)]; P = [tuple(float(x) for x in A.p(*c)) for c in P]
    for o, c in zip(O, P): m.osso(o, pai, c)
    if fecha: q = q + [1.]; O2 = O + [O[0]]
    else: O2 = O
    return O, P, (O2, [0.] + [(a + b) / 2 for a, b in zip(q, q[1:])])
