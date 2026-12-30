"""Punho que carrega peso: a mao de um braco fica plantada no chao, com cinematica inversa, enquanto o corpo respira, anda e golpeia.
finca(m, A, l, base, planos): base = ponto (a, Y, z) da ficha em que a mao toca o chao; planos = {clipe: f -> (peso, lado, alto, frente, ponta, giro)}, em pontos da ficha e graus, contados do repouso.
Se o ombro se afasta demais, a mao inclina em volta do ponto de apoio em vez de sair do chao."""
import numpy as np
from lowpoly import V, matriz, qmul, quat, vira
from anima import inv, roda, mistura
def finca(m, A, l, base, planos, polo=(.75, -.10, -.65), inclina=34.):
    p = {o[0]: o[2] for o in m.ossos}; pai = {o[0]: o[1] for o in m.ossos}; e = 1 if l == 'E' else -1; o1, o2, o3 = (n + '_' + l for n in ('braco', 'antebraco', 'mao')); m.finca = dict(cede=0., tomba=0.)
    def filhos(o): return {o} | {x for q in pai if pai[q] == o for x in filhos(q)}
    fora = [i for i, o in enumerate(m.ossos) if o[0] in filhos(o3)]
    def f(m):
        P = {o[0]: V(*o[2]) for o in m.ossos}; B0 = V(*A.p(*base)) - V(0, 0, m.dz if hasattr(m, 'dz') else 0); S0, C0, H0 = P[o1], P[o2], P[o3]; a0, b0 = C0 - S0, H0 - C0; la, lb = np.linalg.norm(a0), np.linalg.norm(b0); J = m.J4[np.arange(len(m.J4)), m.W4.argmax(1)] if getattr(m, 'pele', None) is not None else m.dados['J']; resto = ~np.isin(J, fora)
        for nome, _, poses in m.anims:
            if nome not in planos: continue
            for t, ps in zip(np.linspace(0, 1, len(poses)), poses):
                w, dx, dy, dz, ponta, giro = planos[nome](float(t))
                if 'salto' in ps or 'pos' not in ps or not ps.get('~finca'): x, _, z = ps.get('pos', (0, 0, 0)); ps['pos'] = (x, 0, z); ps['pos'] = (x, float(-m.pose_pontos(ps)[resto, 1].min()), z)
                if w <= 0: continue
                G, T = {}, {}
                def mundo(o):
                    if o not in G:
                        a = pai[o]; q = quat(ps.get(o, (0, 0, 0)))
                        if a is None: G[o], T[o] = q, P[o] + V(*ps.get('pos', (0, 0, 0)))
                        else: mundo(a); T[o] = roda(G[a], P[o] - P[a]) + T[a]; G[o] = qmul(G[a], q)
                    return G[o], T[o]
                gp, _ = mundo(pai[o1]); _, S_ = mundo(o1)
                velho, sobe = {o: ps.get(o, (0, 0, 0)) for o in (o1, o2, o3)}, 0.
                for vez in range(3):
                    g = qmul(quat((ponta, 0, 0)), quat((0, giro, 0))); B = B0 + V(e * dx, dy, dz) * A.U + V(0, sobe, 0); h = roda(g, H0 - B0); lo, hi = abs(la - lb) * 1.08, (la + lb) * .990; D = np.linalg.norm(B + h - S_)
                    if not lo <= D <= hi:                                            # tomba em volta do apoio ate o punho caber
                        k = np.cross(h, S_ - B); k /= np.linalg.norm(k) + 1e-9; s = 1 if D > hi else -1; alvo = hi if D > hi else lo; w_ = S_ - B; reta = float(np.arccos(np.clip(h @ w_ / np.linalg.norm(h) / np.linalg.norm(w_), -1, 1))); a, b = 0., min(np.radians(inclina), reta) if s > 0 else np.radians(inclina); q_ = lambda r: (*(k * s * np.sin(r / 2)), float(np.cos(r / 2)))
                        for _ in range(18): c = (a + b) / 2; d_ = np.linalg.norm(B + roda(q_(c), h) - S_); a, b = (c, b) if (d_ > alvo) == (s > 0) else (a, c)
                        g = qmul(q_(b), g); h = roda(q_(b), h); m.finca['tomba'] = max(m.finca['tomba'], float(np.degrees(b)) * w)
                    v = B + h - S_; D = np.linalg.norm(v); d = float(np.clip(D, lo, hi)); m.finca['cede'] = max(m.finca['cede'], abs(D - d) / A.U * w); u = v / D; c = (la * la + d * d - lb * lb) / (2 * d); y = np.sqrt(max(0, la * la - c * c)); k = roda(gp, V(polo[0] * e, polo[1], polo[2])); k = k - u * (k @ u); k /= np.linalg.norm(k); j = u * c + k * y
                    g1 = qmul(vira(roda(gp, a0), j), gp); g2 = qmul(vira(roda(g1, b0), u * d - j), g1)
                    for o, q in ((o1, qmul(inv(gp), g1)), (o2, qmul(inv(g1), g2)), (o3, qmul(inv(g2), g))): ps[o] = mistura(velho[o], q, w)
                    y = float(m.pose_pontos(ps)[~resto, 1].min())                 # a quina da manopla nao entra no chao
                    if y > -.001: break
                    sobe -= y
    m.depois = [*getattr(m, 'depois', []), f]
