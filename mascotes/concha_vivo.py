"""Pintura da familia do Baritonte (1079 a 1082): azul de elefante, carmim, creme em losangos e bicos, bolinha vermelha e ouro. O movimento mora em tromba.py."""
from louca_vivo import *
from fole_vivo import olho_s, caras_s
from fita import veste, pisada
from tromba import Elefante, Arauto, orelhas
AZ, AZE, VM_, VME, VMF, CM, CME, BO1, BOE, BOC, OR_, ORE_, IN, INE, INC, MF, MFE = map(c1, ('8397c6', '596a9e', 'df4356', 'ae2d44', '86233c', 'ffe7bf', 'd8b88f', 'e0313f', 'a31d30', 'ff8d8d', 'f7c22e', 'c78a18', '3f467e', '272b56', '6069a6', 'f6ead0', 'cdb48f'))
AMB = ((255, 238, 110), (250, 200, 40), (120, 66, 8))
azul_e, verm_, creme_, bola_, ouro2_, indigo_, marfim_ = liso(AZ, AZE, -.34), liso(VM_, VME, -.30), liso(CM, CME, -.35), liso(BO1, BOE, -.30, BOC, .93), liso(OR_, ORE_, -.30), liso(IN, INE, -.12, INC, .90), liso(MF, MFE, -.35)
def duo(t, m, c, b): t.cor(c[0], m); t.cor(c[1], m & b)
AZ2, VM2, CM2, IN2 = (AZ, AZE), (VM_, VME), (CM, CME), (IN, INE)
los = lambda x, y, c, w, h: abs(x - c[0]) / w + abs(y - c[1]) / h
zig = lambda x, p: abs(((x / p) % 1) - .5) * 2
def dedos_(t, a, Y, z, c, Y0, Y1, n=3, abre=80., b=None):
    """Unhas creme em arco na frente do pe. c = (lado, z) do meio do pe; Y0 = topo da unha, Y1 = chao."""
    g = np.degrees(np.arctan2(abs(a) - c[0], z - c[1])); f = (g / (2 * abre) + .5) * n; x = f - np.floor(f) - .5; m = (abs(g) < abre) & (Y > Y1 - (Y1 - Y0) * np.sqrt(np.clip(1 - (x / .5) ** 4, 0, 1))); duo(t, m, CM2, b if b is not None else t.n[..., 1] < -.4); t.cor(TT, m & (abs(x) > .475) & (abs(g) < abre - 3))
def orelha_t(A, tag, dentro, borda=.80, fundo=None, avesso=creme_):
    """Orelha: borda creme, miolo por dentro(t, r, u); o avesso usa a pintura `avesso`."""
    v0 = A.rim[tag]
    def f(t):
        fr = t.v < v0; r = np.where(fr, t.v / v0, (1 - t.v) / (1 - v0)); avesso(t); b = t.n @ SD > .55; duo(t, fr, CM2, b); m = fr & (r < borda); dentro(t, m, r, t.u); return t.img
    return f
def folha_xy(r, u): g = 2 * np.pi * u; return r * np.cos(g), r * np.sin(g)      # no disco: +x = lado da cabeca
def sombra_o(t, m_, r, u, x0=.62, R=.46): x, y = folha_xy(r, u); t.cor(VMF, m_ & (np.hypot((x - x0) / 1.05, y / .95) < R))
def petalas(t, m_, r, u, n=9, abre=172.):
    """Gomos do fole: petalas que nascem na borda junto da cabeca, uma clara e uma escura, com creme entre as pontas."""
    x, y = folha_xy(r, u); dx = 1.02 - x; g = np.degrees(np.arctan2(y, dx)); q = np.hypot(dx, y) / (2.04 * np.maximum(np.cos(np.radians(g)), .12)); f = (g / abre + .5) * n; i = np.floor(f); w = abs(f - i - .5) * 2; L = np.clip(np.interp(q, [0, .45, .70, .84, .92, .95], [1.05, 1.05, .92, .66, .34, 0]), 0, 1.1); d = m_ & (w < L) & (q < .95) & (abs(g) < abre / 2); t.cor(CM, m_); t.cor(VM_, d); t.cor(VMF, d & (i % 2 == 0))
def seta_v(t): q = np.sin(2 * np.pi * t.u); b = t.n @ SD > .45; t.cor(CM); t.cor(CME, b); m = (t.v < .20 + .16 * (1 - abs(q))) | (abs(q) > .93) & (t.v < .6); duo(t, m, VM2, b); return t.img
def bocal_v(t): t.cor(VM_); t.cor(VME, t.n[..., 1] < -.35); t.cor(VMF, t.v > .80); return t.img
C2 = lambda *a: orelhas(*a)
RB = lambda x=0, y=0: {'rabo': (x, y, 0), 'rabo2': (1.2 * x, 1.3 * y, 0)}
BC = lambda x=0: {'queixo': (x, 0, 0)}
def quatro_patas(M, TR, OL):
    """Dano e queda das duas formas de quatro patas; TR = curva da tromba, OL = pose do olhar."""
    no, L = M.no, M.L; bate = {**no, **PO(-.03 * L, -.05 * L, -.14 * L), **Q(-6, 5, 7), **CB(-13, 11, 8), **PE('bE', .05, .22, -.05, -8), **TR(-14, -6, 10), **orelhas(26, 20), **RB(-20, 10)}
    dano = lambda Z: cena((0, Z), (.16, bate, 'bate'), (.38, {**no, **PO(.04 * L, -.10 * L, -.10 * L), **Q(4, -3, -5), **CB(10, -8, -5), **PE('bE', .12, 0, -.20), **PE('D', .10, 0, -.10), **TR(10, 12, -6), **orelhas(-14, -18), **RB(12, -8)}), (.62, {**no, **PO(-.01 * L, -.04 * L, -.04 * L), **Q(-1, 0, 2), **CB(-3, 3, 0), **PE('bE', .05, .12, -.10), **PE('D', .05, 0, -.05), **TR(-3, -3, 2), **orelhas(4)}), (.82, {**no, **PO(0, -.02 * L, 0), **PE('D', .03, .10, -.02)}), (1, Z))
    deita = {**no, **PO(0, -.50 * L, -.02 * L), **Q(2, 0, 3), '@E': (.36, 0, -.22, 0, 1), '@D': (.36, 0, -.22, 0, 1), '@bE': (.38, 0, .36, 0, 1), '@bD': (.38, 0, .36, 0, 1), **CB(17, 9, 10), **TR(9, 14, 5), **orelhas(-20, -14, tomba=-6), **RB(16, 6)}
    queda = lambda Z: cena((0, Z), (.12, bate, 'bate'), (.30, {**no, **PO(.03 * L, -.10 * L, -.09 * L), **Q(4, 0, -6), **CB(10, 0, -6), **PE('bE', .14, 0, -.10), **PE('D', .14, 0, -.05), **TR(8, 10, -5), **orelhas(-10)}), (.46, {**deita, **PO(-.02 * L, -.30 * L, -.03 * L), **Q(6, 0, 5), **CB(4, 0, 6), **TR(-6, -4, 3), **orelhas(12)}), (.60, {**deita, **PO(0, -.54 * L, -.02 * L), **CB(22, 6, 5), **orelhas(-26, -20)}, 'cai'), (.69, {**deita, **PO(0, -.45 * L, -.02 * L), **CB(10, 8, 7), **orelhas(-8, -4)}, 'bate'), (.80, deita, 'cai'), (1, deita))
    return dano, queda
