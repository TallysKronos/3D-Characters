"""Linha do Cais: cores, chapeu, boia, vela e onda que os quatro jacares compartilham."""
from corpos import *
AZUL, ANIL = rampa('1f4478', '2c5c9a', '3f7cbd', '559acb', '7bb6dc'), rampa('1d2a66', '293a84', '3a50a4', '4a62b8', '6a82cf')
CEU, LILAS = rampa('5478b4', '7c9fd2', 'a4c2e8', 'c0d8f2'), rampa('5f62a0', '8587c2', 'a8addc', 'c4caec')
MARINHO, CORAL = rampa('141a3a', '1c2650', '28335f', '36437a'), rampa('8e2f3c', 'c04a4e', 'ea6862', 'f58d80')
AREIA, MENTA, CORDA = rampa('a08a90', 'cdb8b2', 'f0e2d2', 'fbf3e6'), rampa('7fa894', 'a6c8b0', 'cde3cd', 'e2f1de'), rampa('1f3f86', '2f5cb0', '4a80d2', '6fa4e6')
VERDE, BOCA = (rampa('1c5a44'), rampa('5cc08c')), rampa('8c3a50', 'd4707c', 'ee9a9c'); GOMOS = [liso(CORAL, .08), liso(AREIA, .1)]

def onda(t, c, normal, s, cor=MARINHO, lado=1):
    a, b, f = t.plano(c, normal); a, b = a * lado / s, b / s; r = lambda x, y, q: (a - x) ** 2 + (b - y) ** 2 < q * q
    t.cor(cor, f & (((r(.10, -.02, .60) & (b > -.42)) & ~r(.40, -.08, .33) & ~((a > .40) & (b < .12))) | ((a > -1.15) & (a < .1) & (b > -.44) & (b < -.40 + .80 * np.clip((a + 1.15) / 1.2, 0, 1) ** 1.7)) | ((a > -1) & (a < .55) & (b > -.46) & (b < -.33))), luz=.6)
def ventre(t, larg, topo, passo, base=0., bico=0.):
    """Barriga clara em placas."""
    k = t.y + bico * abs(t.x); m = (abs(t.x) < larg) & (t.u < .5) & (t.y < topo) & (t.y - bico * abs(t.x) > base); t.cor(MENTA, m, luz=t.luz + .12); t.cor(MENTA, m & (((topo - k) / passo) % 1 < .11), luz=.1)
def emblema(m, osso, c, s, cor=AZUL):
    x, y, z = c; m.placa(osso, [(-s * 1.05, y - s * .45, z), (s * .75, y - s * .45, z), (s * .75, y + s * .6, z), (-s * 1.05, y + s * .6, z)], lambda t: (t.cor(MENTA, luz=.8), onda(t, c, (0, 0, 1), s, cor), t.img)[2], livre=True, dens=1.3)
def gorro(t, y, z, nuca):
    """Pinta de marinho o cocuruto que fica dentro do chapeu: acima de y ate z, descendo dai para a nuca."""
    t.cor(MARINHO, t.y > np.interp(t.z, [nuca[1], z], [nuca[0], y]))
def chapeu(m, brow, pico, chifre, nuca, faixa=.034):
    """brow, pico, nuca = (y, z); chifre = (x, y, z). Saco fechado: aba da frente e de tras dividem a beirada."""
    (by, bz), (py, pz), (hx, hy, hz), (ny, nz) = brow, pico, chifre, nuca; larg = (py - by) * .15
    lado = (hx * .82, by + .1 * (hy - by), .55 * bz + .45 * hz); beira = [(hx, hy, hz), (hx * .68, hy - (py - by) * .13, hz * .7 + pz * .3), (hx * .28, hy * .42 + py * .58, hz * .2 + pz * .8), (0, py, pz)]
    def aba(t):                                                             # distancia aos segmentos da beirada, nao a reta infinita
        d = np.full(t.x.shape, 9.)
        for a, b in zip(map(np.array, beira), map(np.array, beira[1:])): k = np.clip(((t.p - a) @ (b - a)) / ((b - a) @ (b - a)), 0, 1); d = np.minimum(d, np.linalg.norm(t.p - a - k[..., None] * (b - a), axis=-1))
        t.cor(AREIA, d < larg, luz=.62)
    def f(t): t.cor(MARINHO); aba(t); t.cor(CORAL, abs(t.x) < faixa * (.6 + .6 * (t.y - by) / (py - by)), luz=.6 + .2 * (t.luz > .6)); return t.img
    def tras(t): t.cor(MARINHO, luz=t.luz + .1); aba(t); t.cor(CORAL, (abs(t.x) < faixa) & (t.y > py - larg * 2), luz=.6); return t.img
    m.placa('cabeca', [(0, by, bz), lado, *beira], f, olha=(0, 0, 1), par=True); m.placa('cabeca', [(0, ny, nz), lado, *beira], tras, olha=(0, .3, -1), par=True)
def rabo(lomb=ANIL, tras=.8):
    """Dorso escuro, ventre lilas em placas."""
    def f(t): t.cor(lomb); b = -t.n[..., 1] - tras * t.n[..., 2] * (abs(t.n[..., 1]) < .8) > .45; t.cor(LILAS, b, luz=t.luz + .22); t.cor(LILAS, b & ((t.v * 4) % 1 < .10), luz=.1); return t.img
    return f
def espinhos(m, itens, r=.03, achata=1.6, par=False):
    for o, a, b in itens: m.cone(o, a, b, r, liso(CORAL, .08), 4, par, frente=(0, 0, 1), achata=achata, tampa=False, livre=not par)
def vela(m, osso, pts, coral, c, s, normal=(1, 0, 0), lado=1, larg=.028):
    def f(n, k): return lambda t: (t.cor(AREIA, luz=.62 + .2 * (t.luz > .5)), onda(t, c, n, s, MARINHO, k), borda(t, CORAL, larg, coral), t.img)[3]
    m.placa(osso, pts, f(normal, lado), f(tuple(-x for x in normal), -lado), olha=normal, livre=True)
