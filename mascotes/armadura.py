"""Armadura com volume: chapas com espessura, frisos em relevo, mechas de pelo e nos de corda. Para os mons mais trabalhados."""
from voo import *

def chapa(m, osso, linhas, esp, pinta, olha=(0, 0, 1), par=True, dens=1.):
    """Placa com espessura. linhas: grade [linha][coluna] de pontos da face de fora; olha: para onde ela aponta. Devolve a grade.
    A pintura recebe t.c (coluna 0..1), t.r (linha 0..1) e t.beira (distancia aproximada ate a borda)."""
    G = np.array(linhas, float); R, K = G.shape[:2]; dr, dc = np.gradient(G, axis=0), np.gradient(G, axis=1); N = uni(np.cross(dr, dc)); N = N if (N @ V(*olha)).sum() > 0 else -N
    I = G - N * esp; anel = lambda a, b: np.concatenate([a, b[::-1], a[:1]]); P = np.array([anel(I[0], I[0])] + [anel(g, i) for g, i in zip(G, I)] + [anel(I[-1], I[-1])])
    W = np.linalg.norm(np.diff(G, axis=1), axis=2).sum(1).mean(); H = np.linalg.norm(np.diff(G, axis=0), axis=2).sum(0).mean(); q = dict(osso=osso, P=P, n=2 * K, par=par, dens=dens, tampa=False, livre=not par, solido=True)
    def f(t):
        t.c = np.clip(t.u * K / (K - 1), 0, 1); t.r = np.interp(t.v, q['v'], np.clip(np.arange(R + 2) - 1, 0, R - 1)) / (R - 1); t.beira = np.minimum(np.minimum(t.c, 1 - t.c) * W, np.minimum(t.r, 1 - t.r) * H); return pinta(t)
    q['pinta'] = f; m.pecas.append(q); return G
def metal(r, k=.50, b=.42, linha=.010, extra=None):
    """Chapa lisa com filete gravado perto da borda e quina clara."""
    def f(t):
        t.cor(r, luz=t.luz * k + b); (t.cor(r, abs(t.beira - linha) < .0022, luz=.10) if linha else None); t.cor(r, t.beira < .003, luz=.98); (extra(t) if extra else None); return t.img
    return f
def friso(m, osso, pts, r, pinta, par=True, n=4, fecha=False, ponta=False):
    """Fio em relevo (cano, cordao, debrum) por uma sequencia de pontos; ponta=True afina nas duas pontas."""
    P = [V(*p) for p in pts]; P = P + [P[0]] if fecha else P; T = np.gradient(np.array(P), axis=0)
    if fecha: T[0] = T[-1] = P[1] - P[-2]
    T = uni(T); f = V(.13, .31, .94); C = [uni(np.cross(t, f)) for t in T]
    for i in range(1, len(C)): c = C[i - 1] - T[i] * (C[i - 1] @ T[i]); C[i] = uni(c)
    if fecha: C[-1] = C[0]
    k = [0 if ponta and i in (0, len(P) - 1) else 1 for i in range(len(P))]; m.tubo(osso, [(*p, r * w, r * w) for p, w in zip(P, k)], pinta, n, tuple(f), par, tampa=not fecha and not ponta, livre=not par, tang=T, corte=C, dens=.8)
def cana(m, osso, pts, r, pinta, nos=1.5, par=True, afina=1.):
    """Bambu ou cano com aneis nos pontos."""
    friso(m, osso, pts, r, pinta, par, 5); [bola(m, osso, p, r * nos, pinta, par, 5) for p in pts[1:-1]]
def mecha(m, osso, a, b, c, r, pinta, par=True, achata=.5, n=4, frente=(0, 0, 1)):
    """Tufo de pelo curvo: raiz a, barriga b, ponta c."""
    a, b, c = V(*a), V(*b), V(*c); m.tubo(osso, [(*a, r * .75, r * .75 * achata), (*b, r, r * achata), (*c, 0, 0)], pinta, n, frente, par, tampa=False, livre=not par)
def fita_pelo(m, osso, pts, r, pinta, par=True, achata=.35, lado=(1, 0, 0)):
    """Mecha longa e ondulada (crina ao vento): pontos do eixo, larga no meio, fina na ponta; achatada na direcao lado."""
    n = len(pts); W = [r * (.6 + .4 * np.sin(np.pi * min(1, i / (n - 1) * 1.5))) for i in range(n - 1)] + [0]; m.tubo(osso, [(*p, w, w * achata) for p, w in zip(pts, W)], pinta, 6, lado, par, tampa=False, livre=not par)
def aro(m, osso, c, rx, rz, r, pinta, n=10, eixo=(0, 1, 0), par=False, lado=(1, 0, 0)):
    """Anel de corda em volta de um eixo."""
    c, w, u = V(*c), uni(V(*eixo)), V(*lado); u = uni(u - w * (u @ w)); v = np.cross(w, u); friso(m, osso, [c + u * rx * np.sin(a) + v * rz * np.cos(a) for a in np.arange(n) * 2 * np.pi / n], r, pinta, par, 4, True)
def no_laco(m, osso, c, R, r, pinta, normal=(0, 0, 1), k=5, par=False):
    """No de corda decorativo: argolas em flor em volta do miolo trancado."""
    c, w = V(*c), uni(V(*normal)); u = uni(np.cross(V(0, 1, 0), w)); v = np.cross(w, u)
    for i in range(k):
        a = 2 * np.pi * i / k; d, l = u * np.sin(a) + v * np.cos(a), u * np.cos(a) - v * np.sin(a); friso(m, osso, [c + d * R * p + l * R * q + w * r * s for p, q, s in ((.15, .30, .9), (.75, .42, .3), (1.12, 0, 0), (.75, -.42, .3), (.15, -.30, 1.3))], r, pinta, par, 3)
    bola(m, osso, c + w * r * .9, r * 1.7, pinta, par, 5)
def arco(c, rx, rz, y, g0, g1, n, bico=0., torce=0.):
    """Linha de pontos em volta de um membro: angulo 0 = frente, 90 = lado de fora; bico desce o meio da linha."""
    return [(c[0] + rx * np.sin(np.radians(g)), y - bico * (1 - abs(2 * i / (n - 1) - 1)), c[1] + rz * np.cos(np.radians(g))) for i, g in enumerate(np.linspace(g0, g1, n))]
def lamina(m, osso, eixo, esp, pinta, olha=(0, 0, 1), dobra=.0, par=True, dens=1.):
    """Petala, pena ou folha grossa: eixo = [(x,y,z,meia largura)]; dobra levanta o meio e faz a quilha."""
    E = np.array(eixo, float); T = uni(np.gradient(E[:, :3], axis=0)); o = V(*olha); L = []
    for p, t in zip(E, T): n = uni(o - t * (o @ t)); l = np.cross(t, n); w = max(p[3], .0015); L.append([p[:3] - l * w, p[:3] + n * dobra * min(1, w / max(E[:, 3].max(), 1e-6) + .15), p[:3] + l * w])
    return chapa(m, osso, L, esp, pinta, olha, par, dens)
def braceleta(m, osso, c0, c1, r0, r1, esp, pinta, par=True, n=9, fundo=1.):
    """Anel largo com espessura entre dois centros."""
    a, b = V(*c0), V(*c1); w = uni(b - a); u = uni(V(1, 0, 0) - w * w[0]); v = np.cross(w, u); th = np.arange(n + 1) * 2 * np.pi / n; G = [[c + u * r * np.sin(x) + v * r * fundo * np.cos(x) for x in th] for c, r in ((a, r0), ((a + b) / 2, (r0 + r1) / 2 + esp * .4), (b, r1))]
    P = [np.array([(a + u * (r0 - esp) * np.sin(x) + v * (r0 - esp) * fundo * np.cos(x)) for x in th])] + [np.array(g) for g in G] + [np.array([(b + u * (r1 - esp) * np.sin(x) + v * (r1 - esp) * fundo * np.cos(x)) for x in th])]
    m.pecas.append(dict(osso=osso, P=np.array(P), n=n, pinta=pinta, par=par, dens=1., tampa=False, livre=not par))
