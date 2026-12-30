"""1058 Vitarraia, montaria de agua: raia-manta de cara de texugo que nada ondulando as nadadeiras, com cavidade marfim no dorso. Numero provisorio.
O volume mora em vitarraia_corpo.py. Osso 'assento' = joelhos de quem monta, no fundo da cavidade (o piloto vai ajoelhado, maos na beira da frente: cabine.py vitarraia)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
from batuque_vivo import *
from nectar_vivo import Flor
from pao_vivo import olho_v
import vitarraia_corpo as mc
A = mc.A; K = A.U; p = lambda *q: tuple(A.p(*q)); m = Mascote('Vitarraia', (2048, 2048), 32000, min_tri=300)
RX, RXE, RXL, TE_, TEE, MT, CR, CRE, CO, COE, COL, BO1, BO2, LI_, LIE = map(c1, ('4c4478', '332d57', '6d64a0', '35b38e', '1f8c72', '86e2b2', 'fcedcb', 'd9bd92', 'fb6c7b', 'cf4358', 'ffb3b2', '8d1f37', '541226', 'f7747d', 'd14e60'))
for n_, pai, c, d in (('quadril', None, (0, 302, 0), 0), ('cabeca', 'quadril', (0, 308, 140), 0), ('queixo', 'cabeca', (0, 326, 214), 0), ('bigode1', 'cabeca', (54, 300, 200), 1), ('bigode2', 'bigode1', (112, 320, 144), 1), ('nada1', 'quadril', (84, 312, 0), 1), ('nada2', 'nada1', (172, 334, -20), 1), ('nada3', 'nada2', (268, 356, -50), 1), ('gancho', 'nada3', (338, 356, -204), 1),
                      ('cauda1', 'quadril', (0, 300, -110), 0), ('cauda2', 'cauda1', (0, 284, -190), 0), ('leque', 'cauda2', (0, 252, -258), 0), ('lobo', 'leque', (30, 215, -300), 1), ('assento', 'quadril', (0, 322, -20), 0)): m.osso(n_, pai, p(*c), *([True] if d else []))
m.encaixes = ('assento',)
def lado_a(m, base, L, eixo=0):
    """Peso pela distancia ao meio do corpo (ou por outro eixo): superficie, beira, garra e fita no mesmo lugar andam juntas. L = [(pontos, osso)]."""
    nm = [o[0] for o in m.ossos]; k = lambda s: np.array([nm.index(o if o in nm else o + s) for _, o in L])
    for q in m.pecas:
        if q.get('osso') == base and 'carta' in q: a = q['carta'][..., 0] / K; x = np.interp(abs(a), [v for v, _ in L], np.arange(len(L))); i = np.clip(x.astype(int), 0, len(L) - 2); f = suave_(x - i); s = a.mean(-1, keepdims=True) < 0; kk = np.where(s[..., None], np.stack([k('_D')[i], k('_D')[i + 1]], -1), np.stack([k('_E')[i], k('_E')[i + 1]], -1)); q['J'] = np.concatenate([kk, kk[..., :1] * 0], -1); q['W'] = np.stack([1 - f, f, f * 0], -1).round(3)
def cava_(a, Y, z, k=1.06): return (np.hypot(a / (66 * k), (z + 6) / (82 * k)) < 1) & (Y > 256) & (Y < 332)
def corpo_(t):
    a, Y, z = P_(A, t); b = abs(a); t.cor(RX); t.cor(RXE, t.n[..., 1] < -.30); ba = (z > -222) & (Y > 326 + .10 * np.clip(-z - 60, 0, 200) - .55 * np.clip(-z - 130, 0, 200)) & (t.n[..., 1] < .1); t.cor(CR, ba); t.cor(CRE, ba & (t.n[..., 1] < -.70))
    q = (z < -120) & (t.n[..., 1] > .10) & (b < np.clip(-z - 128, 0, 200) * .16); t.cor(MT, q); q = (z < -78) & (z > -160) & (b > 36) & (Y > 292 - .10 * (z + 78)) & (Y < 322); t.cor(TE_, q); t.cor(TEE, q & (t.n[..., 1] < -.2))
    c = cava_(a, Y, z) & ((t.n[..., 1] > .5) | (a * t.n[..., 0] + (z + 6) * t.n[..., 2] < 0)); t.cor(CR, c); t.cor(CRE, c & (t.n[..., 1] < .55)); return t.img
SOBE_, DESCE_ = [(130, 262), (176, 268), (190, 279), (220, 274), (250, 276), (270, 286), (290, 299), (310, 306)], [(130, 330), (178, 318), (196, 311), (222, 306), (250, 309), (276, 316), (296, 322), (312, 322)]
def dentro_c(a, Y, z, d=1.8):
    """Parede da boca: o que encosta no volume que foi cortado da cabeca."""
    q = np.zeros(a.shape, bool)
    for L, z0, z1 in ((mc.CORTE, 247, 292), (mc.GOELA, 218, 288)): L = L[::-1]; c, w, h = [I(z, [k[2] for k in L], [k[i] for k in L]) for i in (1, 3, 4)]; q |= ((a / (w + d)) ** 2 + ((Y - c) / (h + d)) ** 2 < 1) & (z > z0) & (z < z1)
    return q
def cabeca_(t):
    """Mascara roxa em V pelos olhos, testa creme que desce em cunha ate o nariz, focinho e queixo creme."""
    a, Y, z = P_(A, t); b = abs(a); c = lambda L: I(z, [q[0] for q in L], [q[1] for q in L]); t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.55) & (Y > 348)); cunha = I(z, [186, 226, 246, 268, 290, 297], [60, 44, 27, 15, 6, 0]); lim = c(DESCE_) + .10 * (b - 30) * (b > 30)
    ma = (Y < lim) & ~((z > 180) & ((b < cunha) | (Y < c(SOBE_)))); ma |= (z < 172) & (Y < 330); t.cor(RX, ma); t.cor(RXE, ma & (t.n[..., 1] < -.35))
    te = (z < 160) & (b > 30) & (Y > 300) & (Y < 328); t.cor(TE_, te & False); g_ = dentro_c(a, Y, z); t.cor(BO1, g_); t.cor(BO2, g_ & (z < 236)); return t.img
def orelha_(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.25); return t.img
def bigode_(t): t.cor(RX); t.cor(RXE, t.n[..., 1] < -.42); f = np.hypot((t.v - .575) / .15, (((t.u - .97 + .5) % 1) - .5) / .30) < 1; t.cor(CO, f); t.cor(COL, np.hypot((t.v - .56) / .045, (((t.u - .97 + .5) % 1) - .5) / .07) < 1); t.cor(CO, t.v > .955); return t.img
VEIAS = ((.10, .34, .02, .90), (.09, .42, .27, .93), (.08, .50, .60, .96), (.08, .58, .82, .99))
def nada_(t):
    """Nadadeira: t.v da raiz para fora, t.u em volta (metade de cima, metade de baixo)."""
    c = np.where(t.u < .5, t.u * 2, 2 - t.u * 2); cima = t.u < .5; s = t.v; t.cor(np.where(cima[..., None], TE_, TEE) if False else TE_); t.cor(TEE, ~cima); t.cor(TEE, cima & (s < .085 + .05 * np.sin(np.pi * c)))
    for s0, c0, ce, s1 in VEIAS: x = np.clip((s - s0) / (s1 - s0), 0, 1); y = c0 + (ce - c0) * x ** 1.7; t.cor(CR, cima & (s > s0) & (s < s1) & (abs(c - y) < .004 + .022 * x))
    return t.img
def coral_(t): t.cor(CO); t.cor(COE, t.n[..., 1] < -.12); t.cor(COL, (t.n @ uni(V(.1, .93, .25)) > .965) & (t.v > .30) & (t.v < .86)); return t.img
creme_ = liso(CR, CRE, -.12)
def garra_c(t): t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.30) | (t.n[..., 2] < -.55)); t.cor(BCO, (t.n @ uni(V(-.15, .75, .62)) > .965) & (t.v > .10) & (t.v < .62)); return t.img
def leque_(t):
    a, Y, z = P_(A, t); x = I(mc.B0[2] - z, mc.ZB, mc.XB); f = np.degrees(np.arctan2(abs(a), x + 10)); r = np.hypot(a, x); t.cor(RX); L = r > 0
    for f0, r1 in ((13, 118), (38, 142), (64, 140)): t.cor(MT, L & (abs(np.radians(f - f0 * np.clip(r / 60, .35, 1))) * np.maximum(r, 1) < 4.6 * np.clip(1 - r / r1, 0, 1) ** .6 + .0) & (r < r1))
    t.cor(MT, L & (r < 26)); return t.img
FO = dict(beira=u1('quadril', liso(CR, CRE, -.10), 1.), nariz=u1('cabeca', liso(RX, RXE, -.3), 1.), lingua=u1('queixo', liso(LI_, LIE, -.1), 1.), dente=u1('cabeca', liso(BCO, CRE, -.7), 1.), orelha=u1('cabeca', orelha_, 1.), bigode=(('bigode1', 'bigode2'), (.42,), bigode_, 1.1), ponta=u1('bigode2', coral_, .8), nada=u1('nada1', nada_, 1.05), braco=u1('nada1', creme_, .8), coral=u1('nada1', coral_, .9), garra=u1('nada1', garra_c, 1.), leque=u1('leque', leque_, 1.1), beiral=u1('leque', coral_, .9))
def osso(parte, nome, q):
    a, Y, z = q
    if parte == 'cabeca': return 'queixo' if nome == 'queixo' and z > 210 else 'cabeca'
    return 'quadril' if z > -112 else 'cauda1' if z > -196 else 'cauda2'
PL = A.monta(m, mc.TRI, osso, dict(corpo=(corpo_, 1.), cabeca=(cabeca_, 1.9)), FO); pesap(m, A, PL, 'cabeca', ('cabeca', 'queixo'), lambda a, Y, z: [suave_((Y - 326) / 20) * suave_((z - 206) / 24)])
lado_a(m, 'nada1', [(76, 'quadril'), (124, 'nada1'), (222, 'nada2'), (318, 'nada3')]); lado_a(m, 'leque', [(12, 'leque'), (92, 'lobo')])
for q in m.pecas:                                                          # a voltinha da ponta tem osso proprio, para chicotear
    if q.get('osso') == 'nada1' and 'carta' in q:
        P = q['carta']; w = suave_((-P[..., 2] / K - 196) / 34) * (abs(P[..., 0]) / K > 236); nm = [o[0] for o in m.ossos]; i = np.where(P[..., 0].mean(-1, keepdims=True) < 0, nm.index('gancho_D'), nm.index('gancho_E')); q['J'] = q['J'].copy(); q['W'] = q['W'].copy(); q['J'][..., 2] = i; q['W'] = np.concatenate([q['W'][..., :2] * (1 - w[..., None]), w[..., None]], -1).round(3)
# ---- movimento: a onda nasce no ombro da nadadeira, corre ate a ponta e o resto do corpo responde atrasado
M = Flor(m, .55, {}); Q = lambda x=0, y=0, z=0: {'quadril': (x, y, z)}; CB = lambda x=0, y=0, z=0: {'cabeca': (x, y, z)}; CA = lambda x=0, y=0, z=0, k=1.3: {'cauda1': (x, y, z), 'cauda2': (x * k, y * k, z), 'leque': (x * k, y * k * k, z)}; LO = lambda x=0, z=0: lados('lobo', (x, 0, z)); BI = lambda x=0, y=0, z=0: {**lados('bigode1', (x, y, z)), **lados('bigode2', (x * 1.4, y * 1.4, z * 1.4))}
NA = lambda z=0, x=0, k=1.25: {**lados('nada1', (x, 0, z)), **lados('nada2', (x * k, 0, z * k)), **lados('nada3', (x * k, 0, z * k * k)), **lados('gancho', (x * 1.5, 0, z))}
def vivo_(t, f):
    """z > 0 levanta a ponta. Cada osso chega .11 de volta depois do anterior; a torcao em x faz a beira de tras seguir a da frente."""
    f = min(f, 2.4) * (.62 if f > 1 else 1.); R = {}
    for i, (o, g, h) in enumerate((('nada1', 9.5, 2.2), ('nada2', 12., 3.4), ('nada3', 13.5, 4.6), ('gancho', 9., 9.))): R.update(lados(o, (h * f * S(t, 1, -.30 - .11 * i), 0, g * f * S(t, 1, -.11 * i))))
    for i, g in enumerate((2.4, 3.6, 5.)): R[('cauda1', 'cauda2', 'leque')[i]] = (g * f * S(t, 1, -.22 - .12 * i), 0, 1.4 * f * S(t, 1, .3 - .1 * i))
    return {**R, **LO(4 * f * S(t, 1, -.62), 5 * f * S(t, 1, -.60)), **lados('bigode1', (3.2 * f * S(t, 1, -.18), 2.4 * f * S(t, 1, -.25), 1.5 * f * S(t, 1, -.2))), **lados('bigode2', (6 * f * S(t, 1, -.34), 3.5 * f * S(t, 1, -.4), 2 * f * S(t, 1, -.36))), 'queixo': (1.2 * f * S(t, 1, .2), 0, 0)}
def golpe(Z):                                                              # sobe com as nadadeiras abertas em V, mergulha batendo as quatro garras e a onda passa pela cauda
    arma = {**M.no, 'salto': 1.05, 'pos': (0, 0, -.35), **Q(-14), **CB(-4), **CA(-6), **LO(-6), **NA(20, -5), **BI(-8, 0, 5)}; bate = {**M.no, 'salto': .50, 'pos': (0, 0, .75), **Q(11), **CB(-10), **CA(7), **LO(9), **NA(-15, 7), **BI(12, 0, -4)}
    return cena((0, Z), (.28, arma), (.36, {**arma, 'salto': 1.12, **Q(-16), **NA(22, -6), **CA(-7)}), (.55, bate), (.64, {**bate, 'pos': (0, 0, .70), **Q(8), **NA(-6, -3), **CA(-5), **LO(-8), **BI(-8)}), (.74, {**bate, 'salto': .54, 'pos': (0, 0, .42), **Q(4), **CB(-4), **NA(5, 2), **CA(3), **LO(4), **BI(4)}), (.87, {**M.no, 'salto': .58, 'pos': (0, 0, .10), **NA(-2), **CA(-1.5), **BI(-1)}), (1, Z))
Z = M.clipes(dict(espera=3.6, andar=1.8, ataque=2.0, dano=1.3, vitoria=2.6, queda=2.8), golpe, vivo_, voa={**NA(3, 2), **BI(14, 6), **CA(3)}, dor={**NA(9, -5), **CA(-6, 6), **BI(-12, 0, 6), **LO(-6)}, festa=lambda t, h: {**NA(17 * h * S(t, 2), -4 * h), **CA(-9 * h, 7 * h * S(t, 2, -.1)), **LO(-8 * h, 7 * h * S(t, 2, -.2)), **BI(-9 * h, 0, 7 * h * S(t, 2, -.15)), **CB(-8 * h)}, murcha={**CB(6, 5, 4), **Q(0, 0, 0), **NA(3.5, 0), **CA(3, 5), **LO(12, -12), **BI(9, 0, -5)}, gira=0, inclina=5)
M.gesto('natural', 144, (18, {**Q(-5), **CB(-7), **NA(10, -3), **CA(-3)}), (32, {'salto': .10, **Q(-3, 0, 16), **CB(-3, 10, -8), **NA(6), **CA(2, 8)}), (50, {'salto': .16, **Q(2, 0, 20), **CB(-2, 13, -10), **NA(4, 2), **CA(4, 10), **LO(5, 5)}), (70, {'salto': .10, **Q(3, 0, -14), **CB(0, -10, 7), **NA(7), **CA(3, -8), **LO(-4, -3)}), (86, {'salto': .04, **Q(3, 0, -17), **CB(1, -12, 9), **NA(4, 2), **CA(2, -9)}), (104, {**Q(-2), **CB(-8), **BI(-10, 0, 8), **NA(3)}), (113, {**CB(2, 0, 6), **BI(12, 0, -5), **CA(-3)}), (122, {**CB(-1, 0, -5), **BI(-6, 0, 3)}), (134, {**Q(1), **CB(-1), **BI(2)}))
of = {'salto': -.30, 'pos': (.03, 0, .06), **Q(7, -4, -3), **CB(5, 12, 9), **NA(9, -2), **CA(-7, 9), **LO(-5, 5), **BI(-8, 0, 7)}
M.gesto('reacao', 84, (10, {'salto': .06, **CB(-6, 5), **NA(-4), **CA(3)}), (28, of), (40, {**of, **CB(2, 14, 13), **NA(13, -3), **CA(-5, -10), **BI(9, 0, -4)}), (52, {**of, **CB(6, 11, 8), **NA(8, -1), **CA(-7, 10), **BI(-7, 0, 6)}), (63, {**of, **CB(3, 13, 11), **NA(11, -2), **CA(-4, -6), **BI(4)}), (74, {'salto': .02, **CB(-3, 3), **NA(-2), **CA(2)}))
def flutua(m):
    """A altura do nado e do corpo, nao da garra mais baixa: sem isto o corpo da um tranco cada vez que outra garra passa a ser a mais baixa. Na queda, volta aos poucos a assentar no chao."""
    if not hasattr(m, 'saltos'): return
    if not hasattr(m, 'alt'): m.alt = dict(m.saltos)
    baixo = lambda ps: ps['pos'][1] - float(m.pose_pontos(ps)[:, 1].min())           # quanto a garra desce abaixo do corpo
    sobe = {n: max(map(baixo, P)) for n, _, P in m.anims if n in ('espera', 'andar')}
    for n, _, P in m.anims:
        for t, ps in zip(np.linspace(0, 1, len(P)), P):
            x, y, z = ps['pos']; w = 1. if n != 'queda' else 1 - suave_(t / .34); ps['pos'] = (x, y * (1 - w) + w * (m.alt[id(ps)] + sobe.get(n, sobe['espera'])), z)
m.depois = [*getattr(m, 'depois', []), flutua]
rv.separa_forro(m); rv.margem(m); pinta, MED = olho_v(m, A, PL, 'vitarraia', 29, 299, 17.5, 12, 38, iris=((24, 182, 190), (90, 226, 220), (10, 96, 120)), volta='4c4478', solta=(.62, .5, 1.15), z1=320, fecha=22, w=.50)
if __name__ == '__main__': sys.exit(grava(m, __file__, pinta, MED, caras_n(1.15, 1.12, .9, .55, -.4), folga=2))
