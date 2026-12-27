"""Kit da familia do Pingo (969 a 972): corda trancada, borla, conta, boca de canhao com rebites, garra e pele de apoio. Tudo em medidas do desenho: a = lado, Y para baixo, z para a frente."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from argila import Argila, curva
I = np.interp; V = lambda *q: np.array(q, float); uni = lambda v: v / np.linalg.norm(v)
def eixos_(d): d = uni(V(*d)); u = uni(np.cross(d, (.02, .03, 1.) if abs(d[2]) < .9 else (0, 1., 0))); return d, u, np.cross(d, u)
def corda(A, tag, L, r, par=True, n=6, liso=3, fecha=False):
    """Corda por pontos; r = numero ou lista (da raiz a ponta). fecha: da a volta."""
    L = [tuple(q) for q in L]; r = r if hasattr(r, '__len__') else [r, r]; A.em(tag)
    if fecha:                                                              # anel sem emenda: a torcao que sobra se reparte pela volta
        k = len(L); C = curva(L[-2:] + L + L[:3], liso)[2 * liso:(2 + k) * liso]; t = np.roll(C, -1, 0) - np.roll(C, 1, 0); t /= np.linalg.norm(t, axis=1)[:, None]; F = [uni(np.cross(t[0], (.31, .2, .93)))]
        for q in [*t[1:], t[0]]: F.append(uni(F[-1] - q * (F[-1] @ q)))
        g = -np.arctan2(F[-1] @ np.cross(t[0], F[0]), F[-1] @ F[0]); G = []; w = np.linspace(0, 2 * np.pi, n + 1)
        for i in range(len(C) + 1): j = i % len(C); u = F[i]; v = np.cross(t[j], u); h = w + g * i / len(C); G.append(C[j] + (np.cos(h)[:, None] * u + np.sin(h)[:, None] * v) * r[0])
        A.grade(np.array(G), par)
    else: A.tubo(L, r, n, par, liso)
def conta(A, c, r, par=True, tag='conta', n=8): c = V(*c); w = np.linspace(.12, np.pi - .12, 6); A.em(tag); A.tubo([c - V(0, r * np.cos(q), 0) for q in w], list(r * np.sin(w)), n, par, 0)
def borla(A, topo, base, r, par=True, tag='borla', n=12):
    """Franja em gomos: nasce fina na conta, abre e termina arredondada."""
    a, b = V(*topo), V(*base); d, u, v = eixos_(b - a); L = np.linalg.norm(b - a); w = np.linspace(0, 2 * np.pi, n + 1); g = np.cos(w * n / 2); A.em(tag)
    A.grade(np.array([a + d * (L * s - L * .05 * (1 - g) * (s == .93))[:, None] + (np.cos(w)[:, None] * u + np.sin(w)[:, None] * v) * (r * k * (1 + .11 * g * (s > .1) * (s < .99)))[:, None] for s, k in ((0, .30), (.16, .56), (.45, .90), (.76, 1.), (.93, .80), (1., .34), (1.01, .01))]), par)
def borla_conta(A, c, rc, L, r, par=True, d=(0, 1, 0), tag=''): c = V(*c); d = uni(V(*d)); conta(A, c, rc, par, 'conta' + tag); borla(A, c + d * rc * .8, c + d * L, r, par, 'borla' + tag)
def canhao(A, c0, c1, r, tag='cano', fundo=None, degrau=False, n=14, par=True):
    """Anel grosso de metal de c0 ate c1; fundo = tag do buraco escuro (so no ultimo anel). Guarda em A.reb onde ficam os rebites."""
    c0, c1 = V(*c0), V(*c1); d, u, v = eixos_(c1 - c0); H = np.linalg.norm(c1 - c0); w = np.linspace(0, 2 * np.pi, n + 1); o = np.cos(w)[:, None] * u + np.sin(w)[:, None] * v
    S = [(0, .60), (.02, .97), (.34, .98), (.40, 1.06), (.95, 1.06), (1., 1.), (1.01, .78)] if degrau else [(0, .82), (.03, .96), (.14, 1.03), (.86, 1.03), (.97, .97), (1., .78)]
    P = np.array([(s * H, k * r) for s, k in S]); q = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; meio = .67 if degrau else .5; A.reb = getattr(A, 'reb', {}); A.reb[tag] = (float(I(meio * H, P[:, 0], q) / q[-1]), float(q[-1]), 2 * np.pi * r)
    A.em(tag); A.grade(np.array([c0 + d * s * H + o * r * k for s, k in S]), par)
    if fundo: A.em(fundo); A.grade(np.array([c0 + d * s * H + o * r * k for s, k in ((1., .79), (.45, .74), (.30, .30), (.30, .01))]), par)
def garra(A, L, tag='garra', n=6, par=True): C = curva([q[:3] for q in L], 2); A.em(tag); A.tubo(C, I(np.linspace(0, 1, len(C)), np.linspace(0, 1, len(L)), [q[3] for q in L]), n, par, 0)
def apoia(A, parte, L, folga):
    """Encosta pontos na pele de uma parte; folga levanta."""
    from types import SimpleNamespace
    from pele import Pele
    p = Pele(SimpleNamespace(), 100, .01, .02)
    for n, pts, une, k in A.G[parte]: p.gomo(n, pts, 'x', une, **k)
    return [tuple(q / A.U * [1, -1, 1] + [0, A.chao, 0]) for q in p.pousa([A.p(*q) for q in L], folga * A.U)]
def retalho(A, parte, c, w, h, tag, folga=1.3, q=9, n=6):
    """Remendo de pano de um lado so, moldado na pele: c = (a, Y, z) por perto; q alto = quadrado, 2 = redondo."""
    G = []; e = np.linspace(-1, 1, n + 1)
    for y in e: G += [(c[0] + x * w * (1 - (abs(y) ** 2 / 2 if q == 2 else 0)) ** .5, c[1] + y * h * (1 - (x * x / 2 if q == 2 else 0)) ** .5, c[2]) for x in (e if c[2] > 0 else -e)]
    P = np.array(apoia(A, parte, G, folga)).reshape(n + 1, n + 1, 3); A.em(tag); A.grade(P, False)
def volta(c, eixo, R, n=10, R2=None): c = V(*c); d, u, v = eixos_(eixo); return [tuple(c + (u * np.cos(w) + v * np.sin(w) * (R2 or R) / R) * R) for w in np.linspace(0, 2 * np.pi, n + 1)[:-1]]
def espelha(L): return [(-q[0], *q[1:]) for q in L]
def foto(A, TRI, n, alt):
    S = os.path.join(AQUI, '..', 'ferramentas', '_saida'); A.faz(TRI); A.retrato(os.path.join(S, f'vol{n}.png'), foco=(0, alt / 2, 0, 3.0 / alt))
