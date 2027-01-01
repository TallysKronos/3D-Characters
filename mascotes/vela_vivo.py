"""Pintura e olho da familia do Caravelume (1063 a 1066): casco branco-lilas com uma sombra, azul de manto, vela vermelha com nuvem creme, ouro e remo amarelo. O movimento mora em nado.py."""
from pao_vivo import *
from nado import Nado, S, cena, rd
BR_, BRE, BRC, AZ, AZE, VE_, VEE, VEC, OR, ORE, ORC, RM, RME, RMC, CR_, LI_, LIE, BCF_, TI = map(c1, ('e4e2ee', 'a4a9c0', 'ffffff', '3a6cb8', '2f5596', 'e03a3e', 'b0282f', 'ff7a74', 'ffc94c', 'c0873a', 'fff0b4', 'ffc95e', 'c4883c', 'ffe49c', 'fdf0d6', 'fa8a86', 'd9625f', '7a2a30', '14121e'))
AZUL = ((52, 170, 240), (16, 104, 206), (10, 34, 84))
ouro_v, borla_v = liso(OR, ORE, -.30, ORC, .955), liso(VE_, VEE, -.18, VEC, .975)
def lingua_v(t): t.cor(LI_); t.cor(LIE, t.n[..., 1] < -.35); return t.img
def remo_v(fio=False):
    """Pa: face clara, sombra no lado de baixo e nervura."""
    def f(t):
        t.cor(RM); t.cor(RME, t.n[..., 1] < -.22); t.cor(RMC, (t.n @ LUZ > .955)); q = abs(np.cos(2 * np.pi * t.u)) > .5
        if fio: t.cor(RME, q & (abs(np.sin(2 * np.pi * t.u)) < .045) & (t.v > .30) & (t.v < .90))
        return t.img
    return f
def nuvem(x, y, s=1.):
    """Mascara da nuvem de tres gomos; x, y no pano (y para cima), s = tamanho."""
    x, y = x / s, y / s; c = lambda a, b, r: np.hypot(x - a, y - b) < r; return (c(0, 16, 25) | c(-34, -2, 20) | c(34, -2, 20) | (abs(x) < 34) & (y > -14) & (y < 12)) & ~c(-13, -29, 18) & ~c(13, -29, 18) & (y > -21)
def pano_v(A, k, nuvens, sombra=0.):
    """Pano da vela k: vermelho, sombra perto do pe, faixa clara no alto. nuvens = [(x, altura, tamanho)]."""
    def f(t):
        q = np.stack(P_(A, t), -1) - A.VE[k]['O']; v = A.VE[k]; x, h = q @ v['d'], q @ v['u']; t.cor(VE_); ar = v['hc'] - (v['hc'] - v['ht']) * (x / np.where(x < 0, *v['w'])) ** 2; t.cor(c1('ec5450'), h > ar); t.cor(VEE, (h < ar) & (h > ar - 7)); t.cor(VEE, h < sombra)
        for a, b, s in nuvens: t.cor(CR_, nuvem(x - a, h - b, s))
        return t.img
    return f
def pedra_v(cor): return lambda t: (t.cor(cor), t.img)[-1]
def linha(x, y, pts, w, n=6):
    """Mascara de um traco liso por pts; w = meia largura (numero ou lista ao longo do traco)."""
    C = curva([(*q, 0.) for q in pts], n)[:, :2]; W = np.interp(np.linspace(0, 1, len(C)), np.linspace(0, 1, len(w)), w) if hasattr(w, '__len__') else np.full(len(C), float(w)); D = np.full(x.shape, 1e9)
    for a, b, r0, r1 in zip(C, C[1:], W, W[1:]): d = b - a; h = np.clip(((x - a[0]) * d[0] + (y - a[1]) * d[1]) / (d @ d + 1e-9), 0, 1); D = np.minimum(D, np.hypot(x - a[0] - d[0] * h, y - a[1] - d[1] * h) - (r0 + (r1 - r0) * h))
    return D < 0
def poli_l(x, y, pts, n=5): return poli(x, y, [tuple(q) for q in curva([(*q, 0.) for q in [*pts, pts[0]]], n)[:-1, :2]])      # poligono de cantos macios
def olho_z(m, A, PL, nome, a, Y, L, H, giro=0, w=.50, longe=5., cilio=0., **k):
    """Olho branco de iris azul em pe, contorno grosso em cima e cilio no canto de fora (cilio = quanto ele sai)."""
    base, MED = olho_b(m, A, PL, nome, a, Y, L, H, giro, iris=AZUL, longe=longe, **k); q = m.pecas[-1]; NO = V(*MED['olho'][1]); LA, AL = eixos(NO, giro); K = A.U; kk = H * K / .084; fe = k.get('fecha'); la, _ = eixos(NO, giro if fe is None else fe); OC = V(*MED['olho'][0]) + la * (.005 + k.get('dx', 0.)) * L * K / .135 - AL * .0075 * kk; volta = k.get('volta', 'e4e2ee')
    def pinta(t):
        d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ LA / (L * K), d @ AL / (H * K); t.cor(c1(volta))
        if not rv.LIMPA:
            r = np.hypot(u, v); t.cor(TI, np.hypot(u, v - .06) < 1.10); t.cor(BRC, r < .92); x = u + .22; g = np.hypot(x / w, v / .92); t.cor(TI, (g < 1) & (r < .98)); t.cor(c1('0f57b0'), (g < .86) & (r < .96)); t.cor(c1('2f9fe8'), (g < .86) & (v < -.22) & (r < .96)); t.cor(TI, np.hypot(x / (w * .46), (v - .02) / .48) < 1); t.cor(BRC, np.hypot((x + .04) / (w * .40), (v - .48) / .25) < 1)
        return t.img
    q['pinta'] = pinta; return pinta, MED
