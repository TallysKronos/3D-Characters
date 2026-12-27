"""Pintura e ossos da familia do Mofofo (973 a 976): copa creme com manchas verdes que derrete, forro lima, gota lima, mechas creme rasgadas sobre verde, chapeu azul e olho amarelo aceso no rosto escuro. Nenhum deles abre a boca."""
from chorume_vivo import *
CR, CRE, MA, LI, LIE, LIB, VD, VDE, VDC, ME, MEE, RX, RXE, RXC, NV, NVE, AZ, AZE, TR, TRE, PAL, PALE = map(c1, ('f9f0da', 'd8c4ae', '64a33c', 'a6e222', '62b026', 'eaff9a', '2f7b5c', '1d5149', '4d9c68', 'a4dc9c', '6fb088', '8c5ec4', '5a3d94', 'b48ae0', '2d2b52', '1c1b38', '3b5ab4', '283d88', 'ba7230', '7e4622', 'd9efcc', '9dc9ab'))
AMAR = dict(cores=('eef27a', '1c1b38', 'a4b02c'), iris=((252, 255, 196), (238, 244, 120), (204, 216, 70)))
def serra(u, k, s=0.): return abs(((u * k + s) % 1) - .5) * 2
def manchas(t, L):
    """Manchas verdes na copa: (volta 0..1, altura 0..1, raio na volta, raio na altura)."""
    for i, (u0, v0, ru, rv) in enumerate(L):
        x = ((t.u - u0 + .5) % 1 - .5) / ru; y = (t.v - v0) / rv; g = np.arctan2(y, x); t.cor(MA, np.hypot(x + .35 * y * (-1) ** i, y) < 1 + .16 * np.sin(3 * g + i) + .10 * np.sin(5 * g + 2 * i))
def copa_(L, borda=.90): return lambda t: (t.cor(CR), manchas(t, L), t.cor(CRE, t.v > borda + .02 * np.cos(2 * np.pi * 7 * t.u)), t.img)[-1]
MC = [(.02, .52, .050, .11), (.14, .30, .060, .07), (.20, .66, .030, .07), (.31, .48, .055, .10), (.44, .62, .040, .09), (.55, .36, .070, .08), (.63, .66, .028, .06), (.73, .50, .055, .11), (.85, .34, .055, .07), (.91, .66, .035, .08)]
def forro_(t): t.cor(LI); t.cor(LIE, serra(t.u, 9) < .36); t.cor(MA, t.v > .60 + .10 * serra(t.u, 9)); return t.img
def gota_(t): t.cor(LI); t.cor(LIE, np.sin(2 * np.pi * t.u) < -.45); t.cor(LIB, (np.hypot((((t.u - .18 + .5) % 1) - .5) / .09, (t.v - .72) / .09) < 1)); return t.img
def tronco_(t): t.cor(TR); t.cor(TRE, np.sin(2 * np.pi * t.u) < -.25); return t.img
def rasgo(corte, k=2.5, s=0., cor=CR, dobra=CRE, fio=ME, base=VD, fundo=VDE):
    """Mecha: creme por fora ate um rasgo em dentes, com veio verde-claro; a ponta e o avesso sao verdes."""
    def f(t):
        c, x = np.cos(2 * np.pi * t.u), np.sin(2 * np.pi * t.u); q = corte + .17 * serra(x, k * .5, s) + .05 * serra(x, k * 1.3, s) - .10 * abs(x); fora = c > -.12
        t.cor(base); t.cor(fundo, ~fora | (t.n[..., 1] < -.55) | (x < -.86)); t.cor(cor, fora & (t.v < q)); t.cor(fio, fora & (t.v < q) & (abs(x - .52 + .5 * t.v) < .15 * np.sin(np.pi * np.clip(t.v / q, 0, 1)))); t.cor(dobra, fora & (t.v < q) & (x < -.70)); return t.img
    return f
def folha_(base, fundo, luz=None):
    def f(t):
        c, x = np.cos(2 * np.pi * t.u), np.sin(2 * np.pi * t.u); t.cor(base); t.cor(fundo, (c < -.1) | (x < -.55) | (t.n[..., 1] < -.55))
        if luz is not None: t.cor(luz, (c > 0) & (abs(x - .30) < .20 * np.sin(np.pi * np.clip(t.v / .92, 0, 1))))
        return t.img
    return f
def chapeu_(t):
    q = .50 + .10 * np.cos(2 * np.pi * 5 * t.u + .6) + .05 * np.cos(2 * np.pi * 9 * t.u); t.cor(AZ); t.cor(AZE, abs(t.u - .55) < .17); t.cor(CR, t.v > q)
    for u0, v0, r in ((.03, .24, .030), (.95, .33, .022), (.12, .40, .020), (.40, .30, .026), (.62, .38, .022)): t.cor(CR, np.hypot(((t.u - u0 + .5) % 1 - .5) / r, (t.v - v0) / .035) < 1)
    t.cor(CRE, t.v > .94); return t.img
def aba_(t): t.cor(VD); t.cor(VDE, (serra(t.u, 10) < .34) | (t.v > .62)); return t.img
def rosto_(A, linha, boca):
    """Mascara escura em cima, queixo claro embaixo, boca de um ponto so."""
    def f(t):
        a, Y, z = abs(t.x) / A.U, A.chao - t.y / A.U, t.z / A.U; t.cor(NV); t.cor(NVE, t.oc > .7); q = t.eh('cranio') & (Y > linha - .22 * a + .012 * a * a) & (z > 2); t.cor(PAL, q); t.cor(PALE, q & (t.n[..., 1] < -.55)); t.cor(NV, q & (np.hypot(a / 1.7, (Y - boca) / 1.1) < 1) & (z > 10)); t.cor(RX, t.eh('pescoco')); t.cor(RXE, t.eh('pescoco') & (t.n[..., 0] < -.2)); return t.img
    return f
def pele_(c, e, y=-.40): return duo(c, e, y, .72)
u1 = lambda o, f, d=1.: (o, (), f, d)
def cogu_fo(k, osso, d=.7, L=MC, pe=None): return {'copa' + k: u1(osso, copa_(L), d), 'forro' + k: u1(osso, forro_, d * .7), 'gota' + k: u1(osso, gota_, d * .7), 'galho' + k: u1(osso, tronco_, d * .7), 'tronco' + k: ([osso, pe], (.6,), tronco_, d * .7) if pe else u1(osso, tronco_, d * .7)}
