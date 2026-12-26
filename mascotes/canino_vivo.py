"""Caninos de quatro patas feitos pela ficha (092, 095 e 126): patas, orelhas, panos, flocos de la e bandeirolas sobre a regua do potro.py."""
from armadura import *
from voo import no_flor
from potro import *
class ReguaD(Regua):
    """Regua para perfil que olha para a direita."""
    def p(s, x, X, Y): return V(x, (s.Y0 - Y) * s.k, (X - s.Xc) * s.k)
    def X(s, z): return s.Xc + z / s.k
def inteira(R, l): P = [R.p(*q) for q in l]; return [q * V(-1, 1, 1) for q in P[:0:-1]] + P
def pontos(R, L): return [[R.p(*q) for q in l] for l in L]
def pata(m, R, osso, x, X0, X1, topo, w, pinta, unha=None):
    """Pata: calcanhar em X0, ponta dos dedos em X1; w = meia largura em metros."""
    H = (0, 1, 0); z0 = R.p(0, X0, 0)[2]; L = abs(X1 - X0) * R.k; h = (R.Y0 - topo) * R.k
    m.tubo(osso, [(x, h * .50, z0, w * .62, h * .42), (x, h * .56, z0 + L * .26, w * .92, h * .56), (x, h * .50, z0 + L * .56, w * .98, h * .50), (x, h * .38, z0 + L * .78, w * .80, h * .30)], pinta, 12, H, True)
    for d in (-1, 0, 1):
        c = V(x + d * w * .62, h * .40, z0 + L * (.76 - .05 * abs(d))); elip(m, osso, tuple(c), (w * .38, h * .40, L * .25), pinta, True, 8)
        if unha: m.tubo(osso, [(*(c + V(0, h * .06, L * .14)), w * .15, h * .15), (*(c + V(0, -h * .08, L * .25)), w * .13, h * .13), (c[0], h * .04, c[2] + L * .33, 0, 0)], unha, 6, H, True, tampa=False)
def orelha(m, R, base, ponta, w, cor, sombra, miolo, frente=(.30, 0, 1), curva=.010, mi=.56):
    a, b = R.p(*base), R.p(*ponta); f = uni(V(*frente)); ax = uni(b - a); lado = uni(np.cross(ax, f)); C = np.linalg.norm(b - a); W = lambda s: w * np.interp(s, [0, .3, .6, .85, 1], [.86, 1, .74, .34, 0])
    def pinta(t):
        d = np.stack([abs(t.x), t.y, t.z], -1) - a; s = d @ ax / C; q = abs(d @ lado); t.cor(cor); t.cor(sombra, t.n @ f < -.1); t.cor(miolo, (t.n @ f > .1) & (s > .10) & (s < .86) & (q < W(s) * mi)); return t.img
    m.tubo('orelha', [(*(a + (b - a) * s + lado * 0 + V(curva * np.sin(np.pi * s), 0, 0)), W(s), W(s) * .42) for s in (0, .15, .3, .45, .6, .75, .88, 1)], pinta, 10, tuple(f), True, 3.2)
def anel(m, osso, c, r, h, pinta, par=True):
    c = V(*c); m.tubo(osso, [(*(c + V(0, y * h, 0)), r * k, r * k) for y, k in ((-1, .88), (-.6, 1), (.6, 1), (1, .88))], pinta, 12, (0, 0, 1), par, livre=not par)
def floco(m, osso, R, x, X, Y, r, pinta, par=True, giro=0., esc=(1, .92, 1)):
    """Floco de la: pedra de poucas faces."""
    c = R.p(x, X, Y); r = r * R.k; g = V(np.cos(giro), 0, np.sin(giro)); m.tubo(osso, [(c[0] + dx * r, c[1] + y * r * esc[1], c[2] + dz * r, r * a * esc[0], r * a * esc[2]) for y, a, dx, dz in ((-.96, .46, .08, 0), (-.20, 1.08, -.03, .06), (.48, .90, .05, -.05), (.96, .34, -.06, .04))], pinta, 6, tuple(g), par, 1.2, livre=not par)
def losango(X, Y, cx, cy, a, b, giro=0.): u, v = X - cx, Y - cy; v = v + giro * u; return abs(u) / a + abs(v) / b
def remendo(t, X, Y, cx, cy, r, cor, linha, giro=.35, so=True):
    u, v = X - cx, Y - cy; u, v = u * np.cos(giro) + v * np.sin(giro), v * np.cos(giro) - u * np.sin(giro); d = np.where(so, np.maximum(abs(u), abs(v)), 9e9); t.cor(cor, d < r); t.cor(linha, (abs(d - r) < r * .09)); t.cor(linha, (abs(d - r) < r * .24) & (np.minimum(abs(((u / r * 2) % 1) - .5), abs(((v / r * 2) % 1) - .5)) < .10))
def rolo(m, osso, a, b, r, cor, sombra, linha):
    """Barra de pano enrolada: cilindro com espiral nas duas bocas."""
    a, b = V(*a), V(*b); m.tubo(osso, [(*a, r, r), (*((a + b) / 2), r, r), (*b, r, r)], duas(cor, sombra), 12, (0, 1, 0), True)
    for p, s in ((a, -1), (b, 1)):
        d = uni(b - a) * s; x = uni(np.cross(V(0, 1, 0), d)); y = np.cross(d, x)
        def sp(t, p=p, x=x, y=y): e = np.stack([abs(t.x), t.y, t.z], -1) - p; A, B = e @ x, e @ y; k, g = np.hypot(A, B) / r, np.arctan2(B, A) / (2 * np.pi); t.cor(cor); t.cor(linha, (abs((k * 1.9 - g) % 1 - .5) < .11) & (k < .86) & (k > .10)); return t.img
        m.placa(osso, [p + d * .002 + (x * np.cos(g) + y * np.sin(g)) * r * 1.03 for g in np.arange(12) * np.pi / 6], sp, None, tuple(d), True, 3.)
def pipa(m, osso, R, topo, tras, ponta, frente, cores, x=0., giro=35):
    """Bandeirola em pipa: quatro cantos (X, Y); cores = quatro gomos da beira de tras para a da frente; giro em graus abre a pipa para quem olha de costas."""
    o = R.p(0, *topo); g = np.radians(giro); mei = lambda a, b, f=.5: tuple(np.array(a) * (1 - f) + np.array(b) * f); f = lambda P, dx=0: (lambda w: o + V(dx * np.cos(g) + (w[2] - o[2]) * np.sin(g), w[1] - o[1], (w[2] - o[2]) * np.cos(g) - dx * np.sin(g)))(R.p(0, *P))
    c = mei(tras, frente); a, b = f(topo), f(ponta); P = [f(tras), f(mei(tras, c), x * .7), f(c, x), f(mei(c, frente), x * .7), f(frente)]
    n = V(np.cos(g), 0, -np.sin(g)); q = lambda w: c_ + (w - c_) * (1 + .007 / max(.02, np.linalg.norm(w - c_))); c_ = (a + b + P[0] + P[-1]) / 4; k_ = lambda t: t.cor(c1('120a10')).img
    m.placa(osso, [q(a), q(P[0]), q(b), q(P[-1])], k_, k_, tuple(n), False, .6, livre=True)      # contorno de tinta por baixo
    for i, k in enumerate(cores):
        for s in (1, -1): m.placa(osso, [w + n * .004 * s for w in (P[i], b, P[i + 1], a)], k, None, tuple(n * s), False, 1.2, livre=True)
def nariz(m, R, X, Y, r, cor, sombra): elip(m, 'cabeca', R.p(0, X, Y), r, lambda t: (t.cor(cor), t.cor(sombra, t.n[..., 1] < -.3), t.img)[-1], False, 10)
def leque(m, osso, c, w, h, a, b, dz=0.):
    """Fita presa num no, aberta embaixo em ziguezague, em gomos alternados."""
    c = V(*c); G = [[c + V(.020 * s + .012 * np.cos(k * np.pi), -h * s * (1 - .10 * (k % 2) * (s > .9)), w * (k / 4 - .5) * (.22 + .78 * s) * 2 + dz * s) for k in range(5)] for s in (0, .5, 1)]
    chapa(m, osso, G, .010, lambda t: (t.cor(a), t.cor(b, (t.c > .34) & (t.c < .68)), t.img)[-1], (1, .2, 0), True, 1.6)
def olho_solto(t, OV, k, iris, tinta, branco='fffaf0'):
    """Olho com branco, pintado na propria cabeca: so aparece na textura comum; na textura limpa quem desenha e a expressao. OV = [ponto, normal, lado, alto]."""
    if len(OV) < 4 or rv.LIMPA: return
    d = (np.stack([abs(t.x), t.y, t.z], -1) - OV[0]) / k; u, v = d @ OV[2], d @ OV[3]; s = np.clip((u + .130) / .270, 0, 1); q = np.clip(4 * s * (1 - s), 0, 1); c = -.056 + .066 * s; cima, baixo = c + .086 * q - .05 * (1 - s) * np.minimum(1, q * 4), c - .066 * q
    perto = (abs(d @ OV[1]) < .5) & (u > -.140) & (u < .150); t.cor(c1(tinta), perto & (v < cima + .020) & (v > baixo - .010)); f = perto & (v < cima) & (v > baixo); t.cor(c1(branco), f); t.cor(c1(iris), f & (((u + .026) / .068) ** 2 + (v / .090) ** 2 < 1)); t.cor(c1(tinta), f & (((u + .026) / .034) ** 2 + (v / .054) ** 2 < 1))
def plano(OV, giro): from vivo import eixos; OV[2:] = eixos(OV[1], giro); return [[round(float(x), 5) for x in v] for v in OV]
def sem_espelho(m, osso, outro, L, pinta, dens=1.6, u=(1, 0, 0), v=(0, 0, 1), n=14):
    """Peca de aneis em que cada lado tem a sua propria pintura (o tubo comum espelha a textura). L = (centro x, y, z, raio em u, raio em v); outro = qualquer segundo osso, com peso zero."""
    from vivo import couro
    u, v = V(*u), V(*v); th = np.linspace(0, 2 * np.pi, n + 1); G = np.array([[V(*q[:3]) + u * q[3] * np.sin(g) + v * q[4] * np.cos(g) for g in th] for q in L]); W = np.zeros((*G.shape[:2], 2)); W[..., 0] = 1; couro(m, [osso, outro], G, W, pinta, dens, tuple(G.mean((0, 1)))); m.pecas[-1].update(par=False, livre=True)
