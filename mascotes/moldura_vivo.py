"""Pintura e pesos do trio Azurak, Nivara e Ignidra: placa com moldura de dex/moldura.py, faceta por normal, labareda de duas cores e barras de casca."""
from batuque_vivo import *
from truque_vivo import pesos
LUZ_ = uni(V(-.40, .72, .56))
def par3(b, s, l, y=.92, k=-.20): return lambda t: (t.cor(b), t.cor(s, t.n[..., 1] < k), t.cor(l, t.n @ LUZ_ > y), t.img)[-1]
def faceta(b, s, l, k0=-.02, k1=.74):
    def f(t): q = t.n @ LUZ_; t.cor(b); t.cor(s, q < k0); t.cor(l, q > k1); return t.img
    return f
def placa_(A, tag, C, B, F, b=6., so=None, extra=None):
    """Placa de lam(): C, B, F = (cor, sombra) do campo, da beira e do verso. so = 'fora' pinta a beira so do lado de fora; extra(t, x em pontos a partir do meio, d = pontos desde a raiz, dentro) desenha por cima."""
    L = A.LM[tag]
    def f(t):
        x = 12 - t.u * 12 if L['r'] else t.u * 12; w = np.interp(t.v, L['v'], L['w']); d = np.interp(t.v, L['v'], L['L']); ff = x < 8; e = np.where(x < 2.5, 0, np.where(x > 5.5, 1, .5)); t.cor(C[0]); t.cor(C[1], t.n[..., 1] < -.30)
        be = (e != .5) | (w < 2.3 * b)
        if so: be = (e == so - 1) | (w < 2.3 * b)
        t.cor(B[0], be); t.cor(B[1], be & ((t.n[..., 1] < -.30) | (abs(x - 2.5) < .10) | (abs(x - 5.5) < .10)))
        if extra: extra(t, (np.clip(x, 2, 6) - 4) / 4 * w, d, ff & ~be)
        t.cor(F[0], ~ff); t.cor(F[1], ~ff & (abs(x - 10) < .12)); return t.img
    return f
def fogo_(A, claro, escuro, fundo, onda=2.2, y0=.10, clarao=None):
    """Labareda: claro por cima, escuro por baixo, limite em onda que sobe para a ponta."""
    def f(t): q = t.n[..., 1] - y0 - .34 * np.sin(2 * np.pi * onda * t.v + 1.) + .55 * (t.v < .10); t.cor(escuro); t.cor(claro, q > 0); t.cor(fundo, q < -.95); clarao is not None and t.cor(clarao, (q > .72) & (t.v > .2)); return t.img
    return f
def casca_p(C, B, F, barra=.40, E=None, nf=5, corte=None):
    """Casca de casca_(): v < .5 por fora, > .5 por dentro; B na barra."""
    def f(t): fora = t.v < .5; t.cor(C[0]); t.cor(C[1], t.n[..., 1] < -.25); b = fora & (t.v > barra); t.cor(B[0], b); t.cor(B[1], b & (t.n[..., 1] < -.25)); t.cor(F[0], ~fora); return t.img
    return f
def joia_(A, tag, b, s, l, k0=.18, k1=.74):
    """Faceta de losa(): a normal e virada para fora do centro da pedra mais proxima, que a grade solta nao garante."""
    C = np.array(A.LC[tag], float) * [A.U, -A.U, A.U] + [0, A.chao * A.U, 0]
    def f(t):
        P = np.stack([t.x, t.y, t.z], -1); c = C[np.argmin(((P.reshape(-1, 3).mean(0) - C) ** 2).sum(1))]; e = np.sign((t.n * (P - c)).sum(-1).mean()) or 1.; q = t.n * e @ LUZ_; t.cor(b); t.cor(s, q < k0); t.cor(l, q > k1); return t.img
    return f
