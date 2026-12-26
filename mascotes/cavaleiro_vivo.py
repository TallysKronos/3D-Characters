"""Pecas de cavaleiro adulto de pipa (195, 198 e 199): ombreira de cabeca de dragao, capa rasgada, cristal de pipa, haste com aneis e direcao dos bracos em repouso.
p(a, X, Y) = ponto da ficha em pontos da regua (a = distancia do meio) e K = metros por ponto."""
from alado_vivo import *
def repouso(m):
    """Direcoes (braco, antebraco) do jeito que foram modeladas, para anima_bipede."""
    q = {o[0]: V(*o[2]) for o in m.ossos}; return tuple(uni(q['antebraco_E'] - q['braco_E'])), tuple(uni(q['mao_E'] - q['antebraco_E']))
def ombro_dragao(m, C, eixo, k, cor, sombra, tinta, luz, osso='braco', dens=2.4, penas=None):
    """Cabeca de dragao de lado, com espinhos para tras (par): C = ponto do olho para dentro; eixo = para onde vai o focinho; k = metros por ponto (118 pontos do focinho a nuca)."""
    C, d = V(*C), uni(V(*eixo)); v = V(.45, 1, 0); v = uni(v - d * (v @ d)); u = np.cross(v, d); u = u if u[2] > 0 else -u; q = lambda s, y, x=0.: tuple(C + (d * s + v * y + u * x) * k); a_, b_, i_, l_ = map(c1, (cor, sombra, tinta, luz)); cl = penas or dupla(cor, sombra)
    def f(t):
        r = (t.p - C) / k; s, x, y = r @ d, abs(r @ u), r @ v; t.cor(a_); t.cor(b_, (y < -7 - .10 * s) | (y > 20) & (x < 9)); t.cor(i_, poli(s, y, [(0, 21), (22, 15), (46, 1), (40, -4), (22, 2), (4, 11)]) & (x > 9)); t.cor(l_, poli(s, y, [(12, 14), (24, 10), (36, 1), (26, 4), (14, 10)]) & (x > 9))
        t.cor(i_, (s > 4) & (abs(y + 15 + 2.2 * abs(((s / 8) % 1) * 2 - 1)) < 1.1)); t.cor(i_, (abs(s - 61) < 3) & (abs(y + 3 + .4 * (s - 61)) < 1.3) & (x > 4)); return t.img
    m.tubo(osso, [(*q(s, y), a * k, b * k) for s, y, a, b in ((-44, 0, 26, 22), (-6, 6, 37, 30), (22, 5, 34, 23), (40, -4, 26, 17), (58, -10, 20, 13), (69, -15, 11, 8), (74, -19, 0, 0))], f, 12, tuple(v), True, dens)
    for P in (((36, 13, 10, 8), (6, 34, 12, 9), (-40, 54, 14, 0)), ((14, 24, 16, 9), (-16, 46, 18, 10), (-60, 72, 24, 0)), ((-10, 22, 24, 11), (-36, 38, 28, 11), (-78, 52, 38, 0)), ((-14, 2, 32, 12), (-40, 8, 42, 11), (-80, 12, 54, 0)), ((-6, -14, 32, 10), (-32, -20, 42, 10), (-68, -34, 56, 0))):
        for x in (1, -1): m.tubo(osso, [(*q(s, y, x * w), a * k, a * .42 * k) for s, y, w, a in P], cl, 5, tuple(u), True, 1.3, tampa=False)
def tres(a, b, c, r):
    """Curva que passa por a (r=0), b (r=.5) e c (r=1)."""
    a, b, c = (np.array(q, float) for q in (a, b, c)); return a * (1 - r) * (1 - 2 * r) + b * 4 * r * (1 - r) + c * r * (2 * r - 1)
def placa3(m, p, K, o, T, M, B, esp, pinta, olha, nc=9, rs=(0, .14, .32, .5, .68, .86, 1), dens=1.5, par=True):
    """Placa curva entre tres linhas (cima, barriga, baixo), cada uma com os mesmos pontos em (a, X, Y)."""
    L = [suave(np.array(l, float), max(1, round((nc - 1) / (len(l) - 1)))) for l in (T, M, B)]; return chapa(m, o, [[p(*tres(a, b, c, r)) for a, b, c in zip(*L)] for r in rs], esp * K, pinta, olha, par, dens)
def capa_rasgada(m, p, K, T, B, fora, dentro, pontas, barra=.16, corte=.46, esp=4, dobra=8, s=1, dens=1.1, arco=0):
    """Capa par nos ossos capa e capa_b: T = beira de cima, B = barra, do meio para fora; pontas = quanto cada coluna desce (0..1), para a barra sair rasgada; barra = faixa da cor de dentro no rasgo."""
    T, B = np.array(T, float), np.array(B, float); n = len(T); f1, f2, d1, d2 = map(c1, (*fora, *dentro)); W = np.array(pontas, float); al = np.where(np.arange(n) % 2, 1, -1); c = np.linspace(0, 1, n)
    def linha(t): h = t * (1 - (1 - W) * t ** 3); q = T + (B - T) * h[:, None]; q[:, 1] += s * dobra * al * h ** .7 * (np.arange(n) > 0); q[:, 0] += arco * np.sin(np.pi * h) * c; return [V(*p(*x)) for x in q]
    def pt(a, b):
        def f(t):
            h = a + (b - a) * t.r; e = ((t.c * (n - 1) / 2 + .2) % 1) < .10 + .40 * h; t.cor(f1); t.cor(f2, e); g = h > 1 - barra * (.6 + .8 * abs(((t.c * (n - 1)) % 1) * 2 - 1)); t.cor(d1, g); t.cor(d2, g & e); v = t.c > .995; t.cor(d1, v); t.cor(d2, v & e); return t.img
        return f
    chapa(m, 'capa', [linha(t) for t in (0, .16, .32, corte)], esp * K, pt(0, corte), (0, 0, -1), True, dens); chapa(m, 'capa_b', [linha(t) for t in (corte - .02, .62, .78, .90, 1)], esp * K, pt(corte, 1), (0, 0, -1), True, dens)
def cristal(m, o, C, n, w, h, alto, cores, aro_, r, par=False):
    """Losango lapidado em quatro faces, com moldura: cores = quatro tons (cima de dentro, cima de fora, baixo de dentro, baixo de fora)."""
    k = [c1(c) for c in cores]
    def f(t): a = t.a > 0; b = t.b > .06 * h; t.cor(k[0]); t.cor(k[1], a & b); t.cor(k[2], ~a & ~b); t.cor(k[3], a & ~b); return t.img
    q = relevo(m, o, C, n, [[(-.002, h, 0), (0, h, 0), (.002, h, 0)], [(-w * .5, h * .53, 0), (0, h * .53, alto * .55), (w * .5, h * .53, 0)], [(-w, .06 * h, 0), (0, .06 * h, alto), (w, .06 * h, 0)], [(-w * .5, -h * .47, 0), (0, -h * .47, alto * .55), (w * .5, -h * .47, 0)], [(-.002, -h, 0), (0, -h, 0), (.002, -h, 0)]], .012, f, par, 2.4)
    friso(m, o, [q(0, h * 1.05), q(w * 1.06, .06 * h), q(0, -h * 1.05), q(-w * 1.06, .06 * h)], r, aro_, par, 6, True); return q
def no_bola(m, o, c, r, cor, sombra, olha=(0, 0, 1), par=True, achata=.62):
    """No redondo de corda: botao achatado com a trama pintada (em tamanho pequeno, no_laco vira borrao)."""
    c, w = V(*c), uni(V(*olha)); u = uni(np.cross(V(0, 1, 0), w)); v = np.cross(w, u); a_, b_ = c1(cor), c1(sombra)
    def f(t):
        q = np.stack([abs(t.x) if par else t.x, t.y, t.z], -1) - c; x, y = (q @ u) / r, (q @ v) / r; t.cor(a_); d = np.minimum(abs(((x + y) * 1.05) % 1 - .5), abs(((x - y) * 1.05) % 1 - .5)); t.cor(b_, d < .10); t.cor(b_, y < -.62); return t.img
    m.tubo(o, [(*(c + w * r * h * achata), r * k, r * k) for h, k in ((-1, .55), (-.4, 1), (.4, 1), (.85, .66), (1, 0))], f, 10, tuple(v), par, 3., livre=not par, tang=[tuple(w)] * 5)
def forro(m, o, G, olha, folga, pinta, par=True, dens=.8):
    """Avesso de cor propria para uma chapa espelhada (nela o avesso repete a pintura da frente): G = grade devolvida por chapa."""
    dr, dc = np.gradient(G, axis=0), np.gradient(G, axis=1); N = uni(np.cross(dr, dc)); N = N if (N @ V(*olha)).sum() > 0 else -N; H = G - N * folga
    if par: H[..., 0] = np.maximum(H[..., 0], 0)
    chapa(m, o, H, .002, pinta, olha, par, dens)
