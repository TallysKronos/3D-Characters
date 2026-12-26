"""Potros de casco feitos pela ficha: tudo e lido na regua do desenho (X, Y do perfil) e a largura vem da frente."""
import numpy as np
from lowpoly import V, uni
from armadura import chapa, friso, molde, bola
from vivo import couro, degrau, suave, elip, c1
import rosto_vivo as rv
class Regua:
    """k = metros por ponto da regua, Xc = X do meio do corpo, Y0 = chao."""
    def __init__(s, k, Xc, Y0): s.k, s.Xc, s.Y0 = k, Xc, Y0
    def p(s, x, X, Y): return V(x, (s.Y0 - Y) * s.k, (s.Xc - X) * s.k)
    def X(s, z): return s.Xc - z / s.k
    def Y(s, y): return s.Y0 - y / s.k
def fatia(R, q, n=15, e=.9):
    """Meia volta da pele entre dois pontos do perfil: q = (X, Y de cima, X, Y de baixo, meia largura)."""
    a, b = R.p(0, q[0], q[1]), R.p(0, q[2], q[3]); return [(a + b) / 2 + (a - b) / 2 * np.cos(g) + V(q[4] * np.sin(g) ** e if 0 < g < 3.14 else 0, 0, 0) for g in np.linspace(0, np.pi, n)]
def lisas(L, n=2): Q = suave(np.array(L, float), n); Q[:, 4] = np.maximum(Q[:, 4], 0); return Q
def corpo(m, R, L, quadril, cabeca, pinta, dens=1.9):
    """Pele unica do rabo a nuca. L = fatias (do rabo para a nuca); quadril e cabeca = (linha onde comeca a trocar de osso, linha onde acaba)."""
    n = 2; Q = lisas(L, n); i = np.arange(len(Q)) / n; c = degrau(i, *cabeca); q = 1 - degrau(i, *quadril); G = np.array([fatia(R, x) for x in Q]); W = np.stack([q, 1 - q - c, c], -1); couro(m, ['quadril', 'tronco', 'cabeca'], G, np.repeat(W[:, None], G.shape[1], 1), pinta, dens, (0, G[..., 1].mean(), G[..., 2].mean()))
def cabeca(m, R, L, pinta, dens=3.):
    molde(m, 'cabeca', [fatia(R, q, 17) for q in lisas(L)], pinta, dens); q = m.pecas[-1]; q['solido'] = q['espelho'] = True
def perna(m, R, ossos, L, juntas, pinta, dens=1.9, n=12, meia=.032):
    """Perna de uma pele so: L = (x, X, Y, raio de lado, raio de frente) de cima para baixo; juntas = alturas (Y) em que o osso seguinte assume."""
    Q = suave(np.array([(*R.p(x, X, Y), a, b) for x, X, Y, a, b in L]), 2); th = np.linspace(0, 2 * np.pi, n + 1); G = np.array([[(x + a * np.sin(g), y, z + b * np.cos(g)) for g in th] for x, y, z, a, b in Q]); h = Q[:, 1]
    w = [1 - degrau(-h, -(R.Y0 - j) * R.k - meia, -(R.Y0 - j) * R.k + meia) for j in juntas]; W = np.stack([w[0], w[1] - w[0], 1 - w[1]], -1); couro(m, [o + '_E' for o in ossos], G, np.repeat(np.clip(W, 0, 1)[:, None], n + 1, 1), pinta, dens, tuple(Q[len(Q) // 2, :3]))
def casco(m, R, osso, x, X, topo, base, r, pinta, frente=.010):
    """Casco redondo que abre para baixo e avanca na frente; r = (raio de lado, raio de frente) no chao."""
    y = lambda f: (R.Y0 - topo) * R.k * (1 - f) + (R.Y0 - base) * R.k * f; z = (R.Xc - X) * R.k
    m.tubo(osso, [(x, y(f), z + frente * f, r[0] * a, r[1] * a) for f, a in ((-.08, .50), (0, .74), (.30, .87), (.72, .98), (.95, 1), (1, .95))], pinta, 14, (0, 0, 1), True, 1.8)
def mecha(m, osso, R, pts, pinta, achata=.5, par=None, n=8, dens=1.2, voltas=3):
    """Mecha, chifre ou labareda: pts = (x, X, Y, raio em pontos da regua); raio 0 fecha em ponta."""
    P = np.array([(*R.p(x, X, Y), r * R.k) for x, X, Y, r in pts]); P = suave(P, voltas); P[:, 3] = np.maximum(P[:, 3], 0); P[-1, 3] = 0; par = pts[-1][0] > 0 if par is None else par
    m.tubo(osso, [(*q[:3], q[3], q[3] * achata) for q in P], pinta, n, (1, 0, 0), par, dens, tampa=False, livre=not par)
duas = lambda c, s, n=-.35: (lambda t: (t.cor(c), t.cor(s, t.n[..., 1] < n), t.img)[-1])
