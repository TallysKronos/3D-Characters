"""Familia Lumicerno (127 e 132) com rosto vivo: cores, elmo de janelas, peitoral e cauda de ouro, na regua da ficha."""
from potro import *
from lowpoly import rampa
NT, NTE, MV, MVE, OS, OSE, SL, SLE, OU, OUE, TINTA = map(c1, ('27243f', '191629', '9a5a7c', '6f3d5a', 'f0cfb0', 'c9a084', 'fdd64e', 'e8ab2c', 'f2b63c', 'c98420', '08060e'))
noite, malva, ossea, ouro = duas(NT, NTE), duas(MV, MVE), duas(OS, OSE), duas(OU, OUE)
def janela(c, r, dc, dr):
    """Placa malva com losango dourado de contorno fino: c, r = meio (coluna, linha); dc, dr = meias medidas."""
    def f(t): t.cor(MV); t.cor(MVE, t.beira < .0045); d = abs(t.c - c) / dc + abs(t.r - r) / dr; t.cor(TINTA, d < 1.16); t.cor(SL, d < 1); t.cor(SLE, (d < 1) & (t.c > c + dc * .12)); return t.img
    return f
def crista(m, R, L, ouro_):
    """Losango da testa: L = (meia largura, X, Y) de baixo para cima; as beiras recuam para abracar a testa."""
    chapa(m, 'cabeca', [[R.p(w * c + .0008 * c, X + w * c * c * .55 / R.k, Y) for c in (0, .34, .67, 1)] for w, X, Y in L], .014, janela(0, *ouro_), (0, .5, 1), True, 2.6)
def aba(m, R, F, T, gold):
    """Aba do lado do olho: F = beira da frente, T = beira de tras, de cima para baixo, cada uma (x, X, Y)."""
    G = []
    for a, b in zip(F, T): a, b = R.p(*a), R.p(*b); G.append([a + (b - a) * f + V(.012 * np.sin(np.pi * f), 0, 0) for f in np.linspace(0, 1, 5)])
    chapa(m, 'cabeca', G, .014, janela(*gold), (.8, .1, .5), True, 2.6)
def peitoral(m, R, a, b, c, d, r, bolas, meio=False):
    """Pipa do peito: a = alto, b = no do lado, c = no de baixo, d = barriga da pipa, cada um (x, X, Y); meio = vareta que divide em duas janelas."""
    a, b, c, d = (R.p(*q) for q in (a, b, c, d)); mix = lambda p, q, f: p + (q - p) * f; o = lambda t: (t.cor(SL), t.cor(SLE, (t.r > .56) if meio else (abs(t.c * 2 - 1) * .8 + t.r > 1.0)), t.img)[-1]; G = []
    for f in (0, .25, .5): p, q = mix(a, d, f * 2), mix(a, b, f * 2); G.append([mix(p, q, k) for k in (0, .5, 1)])
    for f in (.5, 1): p, q = mix(d, c, f), mix(b, c, f); G.append([mix(p, q, k) for k in (0, .5, 1)])
    for l in (G[0], G[-1]): l[1], l[2] = l[0] + V(.001, 0, 0), l[0] + V(.002, 0, 0)
    G = [[q * V(-1, 1, 1) for q in l[:0:-1]] + l for l in G]      # placa inteira, sem espelho: nao fica risco no meio
    chapa(m, 'tronco', G, .012, o, (0, 0, 1), False, 1.6); z = V(0, 0, .004)
    for l in ([a, mix(a, b, .5) - V(.010, 0, 0), b], [b, mix(b, c, .5), c]) + (([b, d + z],) if meio else ()): friso(m, 'tronco', [p + z for p in l], r, ossea, True, 7)
    elip(m, 'tronco', b + z, (bolas,) * 3, ossea, n=10); elip(m, 'tronco', c + z, (bolas * .95,) * 3, ossea, False, 10)
def losango(m, osso, R, X, Y, l, h, borda):
    def f(t): t.cor(SL); t.cor(SLE, t.n[..., 0] < 0); t.cor(MV, (abs(t.v - .5) > .34) & borda); return t.img
    c = R.p(0, X, Y); m.tubo(osso, [(*(c + V(0, h * s, 0)), l * w, l * w) for s, w in ((1, 0), (.5, .5), (0, 1), (-.5, .5), (-1, 0))], f, 4, (0, 0, 1), livre=True, tampa=False, dens=2.)
