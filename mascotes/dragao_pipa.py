"""Pecas comuns da familia do Traminho, Tramino e Tramassauro: cores, etiqueta de papel, fita com etiqueta e linha rente ao corpo."""
from general_vivo import *
_RX, _CO, _CR, _OU = ('403070', '2a1e4e'), ('f66e5e', 'c84c46'), ('fdedd0', 'dfc49c'), ('f2ac22', 'b87a12')
roxo, coral, creme, ouro = (dupla(*c) for c in (_RX, _CO, _CR, _OU)); RX, RXE, CO, COE, CR, CRE, OU, OUE, TINTA = map(c1, (*_RX, *_CO, *_CR, *_OU, '140e1e'))
def etiqueta(m, osso, a, b, w, esp, olha=(0, 0, 1), ponta='v', cor=None):
    """Etiqueta de papel de a ate b, meia largura w: ponta 'v' = recorte em rabo de andorinha; 'bico' = fecha em bico, com a divisa no meio."""
    a, b = V(*a), V(*b); d = b - a; o = V(*olha); t = uni(d); o = uni(o - t * (o @ t)); l = np.cross(t, o); c = RX if cor is None else cor
    linhas = ((0, .30, 0), (.22, 1, 0), (.55, 1.04, -.06), (.80, 1.06, -.13), (1, 1.06, -.20)) if ponta == 'v' else ((0, .42, 0), (.20, 1, 0), (.50, 1.05, .10), (.78, 1.08, .22), (.80, 1.08, .225))
    def pinta(t): x = abs(t.c - .5) * 2; r = t.r; t.cor(CR); t.cor(c, r > .70 + .0 * x) if ponta == 'v' else t.cor(c, (r > .42) & (r < .72)); return t.img
    chapa(m, osso, [[a + d * f - l * w * k, a + d * (f + v), a + d * f + l * w * k] for f, k, v in linhas], esp, pinta, tuple(o), False, 2.)
def fita_(m, osso, pts, r, w, L, esp, olha, d=None):
    """Cordao de ouro com etiqueta na ponta."""
    P = [V(*q) for q in pts]; friso(m, osso, P, r, ouro, False, 6); t = uni(V(*d)) if d is not None else uni(P[-1] - P[-2]); etiqueta(m, osso, P[-1] - t * r, P[-1] + t * L, w, esp, olha)
def rente_(linhas, lado):
    """Devolve f(a, Y, folga) = X da frente do corpo feito por tronco_ (lado = +1 se o perfil olha para a direita)."""
    Q = np.array(sorted([q for q in linhas]), float)
    def f(a, Y, folga=3): b, x, l = (np.interp(Y, Q[:, 0], Q[:, i]) for i in (1, 2, 3)); s = min(.99, abs(a) / max(l, 1e-3)) ** (1 / .92); return (b + x) / 2 + (x - b) / 2 * np.sqrt(1 - s * s) + lado * folga
    return f
def crista_(m, p, K, L, pinta=creme):
    """Bico da testa que nasce dentro do cranio e sai para tras: L = [(X, Y, largura, altura)]."""
    Q = suave(np.array([(*p(0, X, Y), u * K, v * K) for X, Y, u, v in L]), 2).clip(-9); Q[:, 3:] = np.maximum(Q[:, 3:], 0); T = uni(np.gradient(Q[:, :3], axis=0)); m.tubo('cabeca', [tuple(q) for q in Q], pinta, 10, (0, 1, 0), livre=True, tampa=False, tang=list(T), dens=2.)
def cauda_cor(R, Pc, corte=.18):
    """Cauda roxa em cima e creme embaixo, medida pelo eixo da cauda."""
    o = np.argsort(Pc[:, 2]); z, y, r = Pc[o, 2], Pc[o, 1], Pc[o, 4]
    def f(t): h = (t.y - np.interp(t.z, z, y)) / np.interp(t.z, z, r); t.cor(RX); t.cor(CR, h < corte); t.cor(CRE, h < -.72); return t.img
    return f
