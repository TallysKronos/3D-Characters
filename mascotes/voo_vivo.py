"""Asa de penas que arrasta no chao e abre em voo (1056 Aurivento).
Asas(m, A, CAD, pai): cada grupo de penas e uma cadeia de ossos <nome>a, <nome>b, <nome>c. Pousado, a ponta fica presa ao chao ('@<nome>E') e arrasta: a pena gira inteira na raiz, sem perder a curva.
abre(...) devolve a pose das duas asas abertas: o plano da asa e o das costas, entao o mesmo gesto serve em pe (brasao) e deitado (voo)."""
import numpy as np
import anima, corpos
from anima import S, cena, inv, mistura, pes, roda
from lowpoly import V, matriz, qmul, quat, uni, vira
espelha = lambda q: (q[0], -q[1], -q[2], q[3])
def q_de(R):
    t = np.trace(R); q = np.zeros(4)
    if t > 0: s = np.sqrt(t + 1) * 2; q[:] = ((R[2, 1] - R[1, 2]) / s, (R[0, 2] - R[2, 0]) / s, (R[1, 0] - R[0, 1]) / s, s / 4)
    else: i = int(np.argmax(np.diag(R))); j, k = (i + 1) % 3, (i + 2) % 3; s = np.sqrt(1 + R[i, i] - R[j, j] - R[k, k]) * 2; q[i] = s / 4; q[j] = (R[j, i] + R[i, j]) / s; q[k] = (R[k, i] + R[i, k]) / s; q[3] = (R[k, j] - R[j, k]) / s
    return tuple(q / np.linalg.norm(q))
def quadro(d, n): d = uni(V(*d)); n = V(*n); n = uni(n - d * (n @ d)); return np.stack([d, n, np.cross(d, n)], 1)
def giro_q(d0, n0, d1, n1): return q_de(quadro(d1, n1) @ quadro(d0, n0).T)
def eixo_q(e, g): a = np.radians(g) / 2; e = uni(V(*e)); return (*(e * np.sin(a)), float(np.cos(a)))
class Asas:
    """nos = {osso: (pai, direcao em repouso, angulo aberto, atraso, dobra[, normal em repouso])}; angulo em graus de 'para fora' (0) ate 'para os pes' (90)."""
    def __init__(s, m, U, n0, nos, cadeias, segue, cauda=None, fim={}): s.fim = fim; s.m, s.U, s.n0, s.nos, s.cad, s.seg, s.cauda = m, U, n0, nos, cadeias, segue, cauda
    def abre(s, bate=0., pulso=None, leque=1., fecha=0., torce=0., lado=None, frente=0., inclina=0.):
        """bate = graus acima do plano das costas (negativo = para a frente do peito); pulso(atraso) -> graus, para a ponta chegar depois; fecha = graus a mais para os pes; frente = leva a asa para a cabeca; inclina = desfaz esse tanto do tombo do tronco."""
        G, R = {}, {}
        for o, (pai, d0, th, at, dob, *nn) in s.nos.items():
            f = np.radians(pulso(at) if pulso else bate * (1 + dob)); t = np.radians((th - 40) * leque + 40 + fecha * (1 if th > 0 else .55) - frente); d = V(np.cos(t) * np.cos(f), -np.sin(t), -np.cos(t) * np.sin(f)); n = V(np.sin(f), 0, np.cos(f)); g = giro_q(d0, nn[0] if nn else s.n0, d, n); g = qmul(eixo_q(d, torce * at), g) if torce else g; g = qmul(eixo_q((1, 0, 0), -inclina), g) if inclina else g; G[o] = g; l = qmul(inv(G[pai]), g) if pai in G else g
            for x, q in (('E', l), ('D', espelha(l))):
                if lado in (None, x): R[f'{o}_{x}'] = q
        return R
    def pousa(s, f=0., k=1, amp=(6., 4.), puxa=0., sobe=0., peso=1.):
        """Pontas no chao: amp = quanto passeiam (lado, frente) em pontos; puxa = arrasto para tras."""
        R = {}
        for i, c in enumerate(s.cad):
            for l, a in (('E', 0.), ('D', .13)): R[f'@{c}{l}'] = (amp[0] * S(f, k, -.11 * i - a), sobe, -puxa * (1 - .10 * i) + amp[1] * S(f, k, -.11 * i - .2 - a), 0, peso)
        if s.cauda: R['@rabo'] = (amp[0] * .6 * S(f, k, -.3), 0, 0, 0, peso)
        return R
class PernasAsa(anima.Pernas):
    """Pernas de sempre, mais as penas presas no chao e o pescoco que divide o giro da cabeca."""
    A = None
    def resolve(s, ps):
        W = s.A; ps = dict(ps); chao = any(k in ps and ps[k][4] > 0 for k in ('@E', '@D')); cara = ps.pop('cara', None); mm = [*(c + l for c in W.cad for l in 'ED'), 'rabo'] if W else []; alvo = {k: ps.pop('@' + k) for k in mm if '@' + k in ps}; baixa = ps.get('baixa', 0.); x, _, z = ps.get('pos', (0, 0, 0)); ps = super().resolve(ps)
        if W and 'pesc1_' not in ps and 'pesc1' in s.p and 'pescoco' not in ps:
            q = quat(ps.get('cabeca', (0, 0, 0)))
            for o, w in (('pesc1', .30), ('pesc2', .34), ('cabeca', .36)): ps[o] = qmul(quat(ps.get(o, (0, 0, 0))) if o != 'cabeca' else (0., 0., 0., 1.), mistura((0, 0, 0), q, w))
        if cara is not None: ps['cabeca'] = qmul(quat(ps.get('cabeca', (0, 0, 0))), quat(cara))
        ps.pop('pescoco', None); G, T = {s.raiz: quat(ps.get(s.raiz, (0, 0, 0)))}, {s.raiz: s.p[s.raiz] + V(x, -baixa * s.L, z)}
        def mundo(o):
            if o not in G: a = s.pai[o]; mundo(a); T[o] = roda(G[a], s.p[o] - s.p[a]) + T[a]; G[o] = qmul(G[a], quat(ps.get(o, (0, 0, 0))))
            return G[o], T[o]
        for k, (dx, dy, dz, _, w) in alvo.items():
            if w <= 0: continue
            if k == 'rabo': o1, o2, o3 = W.cauda; e = 1
            else: o1, o2, o3 = (f'{k[:-1]}{i}_{k[-1]}' for i in 'abc'); e = 1 if k[-1] == 'E' else -1
            gp, _ = mundo(s.pai[o1]); _, h = mundo(o1); v0 = s.p[o3] - s.p[o1]; D = np.linalg.norm(v0); t = s.p[o3] + V(e * dx, dy, dz) * W.U - h; q = D * D - t[1] ** 2; folga = (35 * W.U) ** 2
            v0h = V(v0[0], 0, v0[2]); k0 = np.linalg.norm(v0h); hz = v0h + (V(t[0], 0, t[2]) - v0h) * .85 * k0 / (k0 + 60 * W.U); t = uni(hz * (np.sqrt(.5 * (q + np.sqrt(q * q + folga * folga))) / (np.linalg.norm(hz) + 1e-9)) + V(0, t[1], 0)); g1 = vira(v0, t)      # a pena guarda a curva e gira inteira: o corpo desce, a ponta escorre para longe rente ao chao
            for o, q in ((o1, qmul(inv(gp), g1)), (o2, (0., 0., 0., 1.)), (o3, inv(g1))): ps[o] = mistura(ps.get(o, (0, 0, 0)), q, w); G.pop(o, None)
            for o, w2 in W.seg.get(k[:-1], {}).items(): o = f'{o}_{k[-1]}'; ps[o] = qmul(mistura((0, 0, 0), qmul(inv(gp), g1), w2 * w), quat(ps.get(o, (0, 0, 0))))
        for l, e in (('E', 1), ('D', -1)) if W and chao and W.fim else ():       # com os pes no chao a ponta solta nunca atravessa o piso: o ombro da asa sobe o que falta
            G.clear(); T.clear(); G[s.raiz], T[s.raiz] = quat(ps.get(s.raiz, (0, 0, 0))), s.p[s.raiz] + V(x, -baixa * s.L, z); falta = 0.
            for c, fim in W.fim.items():
                o3 = f'{c}c_{l}'; g3, t3 = mundo(o3); y = (roda(g3, fim * V(e, 1, 1) - s.p[o3]) + t3)[1]; falta = max(falta, (.004 - y) / abs(s.p[f'{c}a_{l}'][0] - s.p[f'asa1_{l}'][0]))
            if falta > 0: a = f'asa1_{l}'; g1, _ = mundo(a); gp, _ = mundo(s.pai[a]); h = np.arctan(falta) / 2; ps[a] = qmul(inv(gp), qmul((0., 0., e * float(np.sin(h)), float(np.cos(h))), g1))
        return ps
def liga(asas): PernasAsa.A = asas; anima.Pernas = corpos.Pernas = PernasAsa
