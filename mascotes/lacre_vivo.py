"""Pintura da familia da Sinetriz (1095 a 1098): papel creme, lacre vermelho com rosa, roxo de coruja e ouro de bico de pena. O movimento mora em correio.py."""
from fitas_vivo import *
from correio import Correio, Pote
PP_, PPE, LC, LCE, LCF, LCB, RX, RXS, OV, OVE, OVC, CM, CME, CMF, PR, CIZ = map(c1, ('fce8ca', 'b8989a', 'e0425e', '8e2542', '561430', 'ffb3bb', '6a4a66', '463049', 'f9b91c', 'b56f12', 'ffe37a', 'c41e4e', '7a1236', '4c0a26', '2a1a2c', '4a3450'))
PP2, LC2, RX2, OV2, CM2, PR2 = (PP_, PPE), (LC, LCE), (RX, RXS), (OV, OVE), (CM, CME), (PR, c1('170e19'))
CIA = ((92, 226, 226), (22, 150, 164), (6, 66, 84))
QU = lambda t: np.sin(2 * np.pi * t.u)
def papel(C=PP2, k=.55, dobra=True, ponta=None, v1=.80, raiz=None, v0=.2):
    """Pena de papel: sombra por baixo, vinco no meio, ponta e raiz de outra cor."""
    def f(t):
        q, b = QU(t), t.n @ SD > k; duo(t, t.v > -1, C, b)
        if ponta: duo(t, t.v > v1 + .10 * abs(q), ponta, b)
        if raiz: duo(t, t.v < v0 - .10 * abs(q), raiz, b)
        if dobra: t.cor(C[1], (abs(q) < .035) & (t.v > .25) & (t.v < .93))
        return t.img
    return f
def pena_ouro(t):
    """Pena de papel que termina em bico de caneta de ouro com losango preto."""
    q, b = QU(t), t.n @ SD > .55; duo(t, t.v > -1, PP2, b); w = np.interp(t.v, (.50, .74, .985), (0, .74, 1.4)); o = (t.v > .56) & (abs(q) < np.interp(t.v, (.56, .72, .80), (.02, .80, 2))); duo(t, o, OV2, b); t.cor(TT, (t.v > .66) & (abs(q) < np.interp(t.v, (.66, .77, .88), (0, .42, 0)))); return t.img
def rosa_p(t, tag, C=LC2, so=None, esc=(1., 1.)):
    """Rosa em relevo sobre o lacre: quatro voltas de petala e a espiral no miolo."""
    A = A_[0]; c, _, x, y, r = A.RO[tag]; d = np.stack(P_(A, t), -1) - c; u, v = d @ x / r / esc[0], d @ y / r / esc[1]; q, g = np.hypot(u, v), np.arctan2(v, u); so = (q < 5) if so is None else so
    for i, (R, n, am) in enumerate(((.76, 5, .055), (.57, 5, .06), (.40, 3, .07))): R = R * (1 + am * np.cos(n * g + 1.7 * i)); t.cor(C[1], so & (q < R) & (q > R - .10) & (np.cos(g + .9 + 1.9 * i) > .1)); t.cor(LCF, so & (abs(q - R) < .021))
    t.cor(LCF, so & (q < .25) & (((q / .085 - g / (2 * np.pi)) % 1) < .30)); return q
def lacre(tag, C=LC2):
    def f(t): A = A_[0]; c, n, _, _, _ = A.RO[tag]; alto = (np.stack(P_(A, t), -1) - c) @ n > .45 * A.RE[tag]; duo(t, t.v > -1, C, ~alto & (t.n[..., 1] < .2)); q = rosa_p(t, tag, C, alto); t.cor(LCB, alto & (q > .84) & (q < .93) & (t.n[..., 1] > .55) & (t.n[..., 0] < .1)); return t.img
    return f
def bico_t(tag, furo=.40, raio=.13):
    """Bico de caneta: furo escuro e fenda ate a ponta."""
    def f(t):
        A = A_[0]; R, d, x, L, w = A.BI[tag]; a, Y, z = P_(A, t); p = np.stack([a if tag == 'lanca' else abs(a), Y, z], -1) - R; s, u = p @ d / L, p @ x; b = t.n @ SD > .42; duo(t, t.v > -1, OV2, b | (u > w * .02) & (t.n @ SD > -.30)); t.cor(OVC, (u < -w * .30) & (u > -w * .52) & (s > .3) & (s < .75) & ~b); t.cor(PR, (abs(u) < w * .028) & (s > furo) | (np.hypot((s - furo) * L, u) < w * raio * 1.6)); return t.img
    return f
def fita_t(C=LC2, av=None, k=.5):
    def f(t): b = t.n @ SD > k; duo(t, t.v > -1, C, b); return t.img
    return f
def dentro_(t, a, z, k=0.): return (t.n[..., 0] * a + t.n[..., 2] * z) < k * np.hypot(a, z)
ou_, papel_, lacre_, roxo_, carmim_, garra_ = tom(OV2, .35), tom(PP2, .50), tom(LC2, .45), tom(RX2, .45), tom(CM2, .42), tom(PR2, .3)
