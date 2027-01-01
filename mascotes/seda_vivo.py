"""Pintura da familia da Equinoxia (1075 a 1078): fita carmim por fora, vinho por dentro, creme e losangos; laco laranja ou de ouro. O movimento mora em fita.py."""
from louca_vivo import *
from fole_vivo import olho_s, caras_s, folha_p, LIN
from fita import Fita, veste, pisada, suave
FT, FTE, FV, FVE, FC, FCE, LJ, LJE, AM, AME, COB = map(c1, ('dc3b55', 'a51f43', '80203f', '5e1735', 'fdebc8', 'e3c39a', 'f1643b', 'c9432a', 'fbc22e', 'd2931b', 'f4a08e'))
BRASA = ((255, 116, 84), (206, 36, 48), (74, 8, 22))
fita_, vinho_, creme_, laranja_, amarela_ = liso(FT, FTE, -.30), liso(FV, FVE, -.30), liso(FC, FCE, -.35), liso(LJ, LJE, -.25), liso(AM, AME, -.30)
def lacos_s(o, tag, pinta=laranja_, solto=None): r = u1(solto or o, pinta, .9); return {tag + 'o': u1(o, ouro_, .9), tag + 'va': u1(o, pinta, .9), tag + 'vb': u1(o, pinta, .9), tag + 'fa': r, tag + 'fb': r}
def mecha_v(c=(FT, FTE), raia=None, de=0., ate=1., larg=.34, x0=0., sombra=.45):
    """Mecha com raia de outra cor correndo por dentro: raia = (cor, sombra)."""
    def f(t):
        b = t.n @ SD > sombra; q = np.sin(2 * np.pi * t.u); t.cor(c[0]); t.cor(c[1], b)
        if raia: z = (abs(q - x0) < larg * np.clip((t.v - de) * 6, 0, 1) * np.clip((ate - t.v) * 3, 0, 1)); t.cor(raia[0], z); t.cor(raia[1], z & b)
        return t.img
    return f
def banda_t(A, tag, creme, losangos=(), vermelho=None, beira=.0, avesso=(FV, FVE), sombra=.45):
    """Fita: creme(s, x) = mascara clara na face de fora; losangos = [(s, x, meio comprimento, meia largura, raios)]; s = 0..1 ao longo, x = -1..1 atravessado."""
    C, k, v, _ = A.bandas[tag]; vira_ = 1 if A.gira[tag] else -1; comp = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]
    def f(t):
        s = np.interp(t.v, v, k); x = np.cos(2 * np.pi * t.u); fora = vira_ * np.sin(2 * np.pi * t.u) > -.10; b = t.n @ SD > sombra; t.cor(avesso[0]); t.cor(avesso[1], b); t.cor(FT, fora); t.cor(FTE, fora & b); m = fora & creme(s, x); t.cor(FC, m); t.cor(FCE, m & b)
        if vermelho: m = fora & vermelho(s, x); t.cor(FT, m); t.cor(FTE, m & b)
        for s0, x0, h, w, raios in losangos:
            y = (np.interp(s, k, comp) - np.interp(s0, k, comp)) / h; u = (x - x0) / w; d = abs(y) + abs(u); m = fora & (d < 1) & (d > .56)
            if raios: g = np.arctan2(u, y); r = np.hypot(u, y); m |= fora & (r > 1.22) & (r < 1.62) & (abs(((g / (np.pi / 4)) % 1) - .5) < .17 * (1.7 - r) / .4) & (abs(np.sin(g)) < .97)
            t.cor(FT, m); t.cor(FTE, m & b)
        return t.img
    return f
def dorme(t, a, Y, z, O, NO, L, sobe=.26, grosso=.085, giro=0.):
    """Olho fechado pintado: arco que cai no meio e engrossa para fora. O = (a, Y, z) do centro, NO = para onde a palpebra olha, L = meia largura."""
    n = uni(V(*NO)); la = uni(np.cross((0, 1, 0), n)); la = la if la[0] * n[0] >= 0 else -la; al = np.cross(n, la); al = al if al[1] > 0 else -al; c, s = np.cos(np.radians(giro)), np.sin(np.radians(giro)); d = np.stack([a - O[0], O[1] - Y, z - O[2]], -1); u, v = d @ la, d @ al; u, v = (u * c + v * s) / L, (v * c - u * s) / L
    q = 1 - u * u; t.cor(TT, (abs(v + sobe * 2 * q - sobe) < grosso * (1.5 + .8 * u) * np.sqrt(np.clip(q, 0, 1))) & (abs(u) < 1) & (t.n @ n > .1))
def sorriso(t, a, Y, z, O, NO, L):
    n = uni(V(*NO)); la = uni(np.cross((0, 1, 0), n)); d = np.stack([a - O[0], O[1] - Y, z - O[2]], -1); u, v = d @ la / L, (d @ np.cross(n, la)) / L; t.cor(TT, (abs(v + .5 * (1 - u * u)) < .13) & (abs(u) < 1) & (t.n @ n > .1))
J = lambda k, i, x=0., y=0., z=0.: {f'@{k}{i}': (x, y, z, 0, 1)}
C2 = lambda x=0, y=0, z=0: {'cabeca2': (x, y, z)}
def topo(M, x=0., y=0., z=0., abre=0., alto=()):
    """Leva o no de cima (e tudo que sai dele) para (x, y, z) e abre o aro para os lados; a curva acompanha aos poucos. alto = cadeias que nascem no no."""
    R = {}; n = len(M.cad['E'][0])
    for l, e in (('E', 1), ('D', -1)):
        for i in range(2, n + 1): u = suave((i - 1) / (n - 1)); w = np.sin(np.pi * (i - 1) / (n - 1)); R.update(J(l, i, x * u + e * abre * w, y * u, z * u))
    for c in alto: R.update({k: v for i in range(1, len(M.cad[c][0]) + 1) for k, v in J(c, i, x, y, z).items()})
    return R
def leva(M, c, x=0., y=0., z=0.): n = len(M.cad[c][0]); return {k: v for i in range(1, n + 1) for k, v in J(c, i, x * i / n, y * i / n, z * i / n).items()}      # so a ponta da cadeia c
def reveza(M, t, comp, alto, apoio=.62, sobe=.5):
    """Andar de aro: os dois lados da curva de baixo pisam um de cada vez, e o meio, com a cabeca que dorme, vai na media."""
    y1, z1 = pisada(t, comp, alto, apoio); y2, z2 = pisada(t + .5, comp, alto, apoio); return {**J('E', 1, 0, y1, z1), **J('D', 1, 0, y2, z2), **PO(0, alto * sobe, (z1 + z2) / 2)}, (y1 - y2) / alto, (z1 - z2) / comp
def olho_d(m, A, PL, nome, a, Y, L, H, giro=0, volta='fdebc8', grosso=.036, **k):
    """Olho de quem dorme: como o olho_s, mas com a palpebra caida (arco para baixo, arco = 0 nas caras)."""
    _, MED = olho_s(m, A, PL, nome, a, Y, L, H, giro, volta=volta, grosso=grosso, **k); m.pecas.pop(); O, NO, LA, AL = map(np.array, MED['olho']); q_ = MED['k']; parte, osso, malha = k.get('parte', 'corpo'), k.get('osso', 'cabeca'), k.get('malha', (9, 7))
    def pinta(t):
        d = (np.stack([abs(t.x), t.y, t.z], -1) - O) / q_; u, v = d @ LA, d @ AL; t.cor(c1(volta)); return t.img      # o traco vem do motor: pintado aqui, apareceria duas vezes no feliz
    folha_p(m, PL, parte, osso, O, NO, LA / (LA @ LA) * .205 * q_, AL * .125 * q_, A.U, pinta, k.get('sobe', 1.4), n=malha); return pinta, MED
def caras_d(abre=1.05, pup=1.1):
    """Palpebra caida e o normal; so o feliz e a piscadinha viram o arco para cima."""
    C = caras_s(abre, pup)
    for n, c in C.items():
        if n not in ('feliz', 'piscadinha'): c['arco'] = 0
    return C
def estica(M, c, x, y, z, volta=(0, 0, 0)):
    """Bote: leva a ponta da cadeia c em (x, y, z) e deita as juntas quase em linha reta, com um resto de curva (volta) no meio."""
    O, fim, _ = M.cad[c]; P = [M.p[o] for o in O] + [M.p[fim]]; L = np.r_[0, np.cumsum([np.linalg.norm(b - a) for a, b in zip(P, P[1:])])]; u = L / L[-1]; f = P[-1] + V(x, y, z); R = {}
    for i in range(1, len(P)): R.update(J(c, i, *(P[0] + (f - P[0]) * u[i] + V(*volta) * np.sin(np.pi * u[i]) - P[i])))
    return R
