"""Pecas comuns da familia Trinca-brasas (203 Tricordio e 204 Trincaguarda): paleta, cabeca de cao em volume, coracao de debrum, chave, losango de rabiola e no vermelho.
p(a, X, Y) = ponto da ficha em pontos da regua (a = distancia do meio) e K = metros por ponto."""
from cavaleiro_vivo import *
_LA, _VI, _OU, _AM, _CR, _VM = ('f96a10', 'c44a0c'), ('a01c28', '6c1020'), ('f6b02c', 'bc7418'), ('523748', '362230'), ('fadeb2', 'd8b080'), ('e02c1c', '9c1614')
laranja, vinho, ouro, ameixa, creme, verm = (dupla(*c) for c in (_LA, _VI, _OU, _AM, _CR, _VM))
LA, LAE, VI, VIE, OU, OUE, AM, AME, CR, CRE, VM, VME, TU, TUE, TINTA, GOELA, LING, BRANCO = map(c1, (*_LA, *_VI, *_OU, *_AM, *_CR, *_VM, '30d8cc', '18a09c', '160c14', '5c1220', 'e0606c', 'fff6e6'))
def base_(frente, cima=(0, 1, 0)):
    """Matriz que leva a cabeca modelada olhando para +z ate `frente`."""
    d = uni(V(*frente)); v = V(*cima); v = uni(v - d * (v @ d)); return np.stack([np.cross(v, d), v, d], 1)
def coloca(m, i0, O, M, k, par=False):
    """Pecas de i0 em diante, feitas em pontos em volta da origem e olhando para +z, vao para o lugar; a pintura continua na regua em que foi feita."""
    O = V(*O)
    for q in m.pecas[i0:]:
        q['P'] = q['P'] @ M.T * k + O; q['par'] = par; q['livre'] = not par; f = q['pinta']
        def nova(t, f=f):
            g = t.x, t.y, t.z, t.p, t.n; t.p = ((t.p - O) / k) @ M; t.n = t.n @ M; t.x, t.y, t.z = (t.p[..., i] for i in range(3)); r = f(t); t.x, t.y, t.z, t.p, t.n = g; return r
        q['pinta'] = nova
def meio_anel(s, ht, hb, w, e=.80, n=11, gordo=.5):
    """Metade +X de uma fatia da cabeca: do alto do meio ate embaixo; gordo = altura (0 embaixo, 1 em cima) da parte mais larga."""
    c = hb + (ht - hb) * gordo; return [(w * np.sin(g) ** e if 0 < g < 3.14 else 0, c + (ht - c if g < np.pi / 2 else c - hb) * np.sign(np.cos(g)) * abs(np.cos(g)) ** e, s) for g in np.linspace(0, np.pi, n)]
PERFIL = [(-62, 24, -36, 26), (-50, 36, -48, 38), (-28, 43, -55, 45), (-6, 41, -57, 44), (12, 30, -57, 38), (26, 16, -57, 30), (38, 5, -59, 24), (50, 0, -58, 19), (59, -5, -50, 13), (63, -12, -36, 7)]
LABIO = lambda s: np.interp(s, [-30, -13, 6, 21, 40, 63], [-57, -50, -34, -29, -33, -36])
def cao(m, osso, pele, aberta=False, orelha=(ameixa, laranja, creme), tufos=(), dens=1.5, alto=88):
    """Cabeca de cao em pontos (olho perto da origem, focinho em z = 63, orelha em y = 88): devolve o indice da primeira peca. pele(t) pinta com t.x, t.y, t.z nessa regua."""
    i0 = len(m.pecas); Q = np.array(PERFIL, float)
    if aberta: Q = np.array([[s, *(np.interp(s, Q[:, 0], Q[:, i]) for i in (1, 2, 3))] for s in (-62, -50, -30, -12, 0, 14, 28, 40, 50, 59, 63)]); Q[:, 2] = np.where(Q[:, 0] > -28, np.maximum(Q[:, 2], LABIO(Q[:, 0])), Q[:, 2])
    molde(m, osso, [[(0, -6, -66)] * 11] + [meio_anel(*q) for q in Q] + [[(0, -22, 65)] * 11], pele, dens); m.pecas[-1]['solido'] = True
    elip(m, osso, (0, -9, 60), (9.5, 7.5, 8), lambda t: (t.cor(TINTA), t.cor(AM, t.n[..., 1] > .55), t.img)[-1], False, 9)
    if aberta:
        def jaw(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.5); d = (t.n[..., 1] > .35) & (t.z < 36); t.cor(GOELA, d); t.cor(LING, d & (abs(t.x) < 9) & (t.z > -4)); return t.img
        molde(m, osso, [meio_anel(s, a, b, w, .7, 9) for s, a, b, w in ((-30, -42, -60, 26), (-12, -50, -66, 24), (6, -57, -73, 19), (22, -62, -80, 15), (34, -63, -81, 11), (40, -66, -76, 5))], jaw, dens, True); m.pecas[-1]['solido'] = True
        for x in (1, -1):
            for a, b, r in (((11, -28, 48), (12, -54, 49), 5.5), ((17, -28, 32), (18, -42, 32), 4.5), ((21, -30, 18), (22, -42, 17), 4), ((9, -62, 33), (10, -42, 36), 5), ((13, -58, 20), (14, -46, 21), 4)): m.tubo(osso, [(a[0] * x, a[1], a[2], r, r), (b[0] * x, b[1], b[2], 0, 0)], lambda t: t.cor(BRANCO).img, 5, (0, 0, 1), livre=True, tampa=False)
    fora, lado, dentro = orelha
    for x in (1, -1):
        A, B, F = V(27 * x, 28, -30), V(37 * x, alto, -44), uni(V(.42 * x, -.05, 1)); ax = uni(B - A); C = np.linalg.norm(B - A); L = uni(np.cross(ax, F)) * x; W = lambda s: 23 * np.interp(s, [0, .3, .6, .85, 1], [.92, 1, .66, .27, 0])
        def ore(t, A=A, ax=ax, C=C, L=L, F=F, W=W, x=x):
            d = t.p - A; s, q = d @ ax / C, d @ L / W(np.clip(d @ ax / C, 0, .97)); f = t.n @ F > .12; fora(t); a = f & (s > .10) & (s < .93); t.cor(LA, a & (abs(q) < .74)); t.cor(CR, a & (s < .72) & (abs(q) < .50 - .25 * s)); return t.img
        m.tubo(osso, [(*(A + (B - A) * s), W(s), W(s) * .40) for s in (-.12, 0, .2, .4, .6, .8, .9, 1)], ore, 8, tuple(F), livre=True, dens=1.5, tampa=False)
        for c, P in tufos: m.tubo(osso, [(q[0] * x, q[1], q[2], q[3], q[3] * .42) for q in P], c, 6, (.3 * x, 1, 0), livre=True, tampa=False, dens=1.)
    return i0
# ---- coracao, em lado (0..1) e altura (0 = ponta, 1 = alto dos gomos)
PEITO = [0, .25, .5, .76, .93, 1], [.86, .97, 1., .95, .84, .70], [0, .13, .28, .45, .58, .70]
PIPA = [0, .2, .45, .75, .93, 1], [.90, .985, 1., .95, .86, .76], [0, .152, .342, .57, .707, .76]
def coracao(m, osso, f, W, H, esp, pinta, olha=(0, 0, 1), par=False, n=9, nr=7, dens=2., forma=PEITO):
    """Placa em coracao: f(x, y) leva lado e altura (em pontos) para o espaco. pinta(t, x, y) recebe x em -1..1 e y em 0..1. Devolve o contorno para o friso."""
    CU, CT, CB = forma; c = np.sin(np.linspace(0, 1, n) * np.pi / 2); U = c if par else np.r_[-c[:0:-1], c]; T, B = (np.interp(abs(U), CU, q) for q in (CT, CB)); rs = np.linspace(0, 1, nr)
    def pt(t): x = np.interp(t.c, np.linspace(0, 1, len(U)), U); y = np.interp(abs(x), abs(c), np.interp(c, CU, CT)) * (1 - t.r) + np.interp(abs(x), abs(c), np.interp(c, CU, CB)) * t.r; return pinta(t, x, y)
    chapa(m, osso, [[f(u * W, (a * (1 - r) + b * r) * H) for u, a, b in zip(U, T, B)] for r in rs], esp, pt, olha, par, dens)
    U = np.r_[-c[:0:-1], c]; T, B = (np.interp(abs(U), CU, q) for q in (CT, CB)); return [V(*f(u * W, a * H)) for u, a in zip(U, T)] + [V(*f(u * W, b * H)) for u, b in list(zip(U, B))[-2:0:-1]]
def joia(m, osso, f, W, H, esp, r, olha=(0, 0, 1)):
    """Coracao pequeno de turquesa em aro de ouro."""
    P = coracao(m, osso, f, W, H, esp, lambda t, x, y: (t.cor(TU), t.cor(TUE, (x > .1) & (y < .62)), t.cor(OU, (abs(x) > .80) | (y < .16)), t.img)[-1], olha, n=5, nr=5); friso(m, osso, P, r, ouro, False, 5, True)
def no_(m, osso, c, r, olha=(0, 0, 1), par=False, eixo=None):
    """No de corda vermelha: tres voltas em relevo."""
    c, w = V(*c), uni(V(*olha)); e = uni(V(*(eixo or (0, 1, 0)))); e = uni(e - w * (e @ w)); l = np.cross(e, w)
    for h, g in ((-.52, .22), (.52, -.22), (0, .75)):
        d = uni(l * np.cos(g) + e * np.sin(g)); o = c + e * r * h + w * r * (.12 if h == 0 else 0); m.tubo(osso, [(*(o + d * r * s - w * r * .35 * abs(s) ** 2), r * q, r * q) for s, q in ((-1.12, 0), (-.72, .42), (.72, .42), (1.12, 0))], verm, 4, tuple(w), par, 1., tampa=False, livre=not par)
def chave(m, osso, c, h, olha=(0, 0, 1), par=False):
    """Chave de ouro: cabo de tres argolas, haste e dentes; c = alto, h = comprimento."""
    c, w = V(*c), uni(V(*olha)); l = uni(np.cross(V(0, 1, 0), w)); q = lambda x, y, z=0.: tuple(c + (l * x + V(0, y, 0) + w * z) * h)
    for x, y in ((-.17, -.27), (.17, -.27), (0, -.07)):
        ce = V(*q(x, y))
        def bo(t, ce=ce): d = np.stack([abs(t.x) if par else t.x, t.y, t.z], -1) - ce; t.cor(OU); t.cor(OUE, t.n[..., 1] < -.4); t.cor(TINTA, (abs(d @ w) > .03 * h) & (np.hypot(d @ l, d[..., 1]) < .075 * h)); return t.img
        m.tubo(osso, [(*(ce + w * h * z), h * r, h * r) for z, r in ((-.07, 0), (-.07, .15), (.07, .15), (.07, 0))], bo, 7, (0, 1, 0), par, 3., livre=not par, tang=[tuple(w)] * 4, tampa=False)
    m.tubo(osso, [(*q(0, -.30), h * .075, h * .06), (*q(0, -1), h * .075, h * .06)], ouro, 6, tuple(w), par, livre=not par)
    for y in (-.70, -.92): m.tubo(osso, [(*q(0, y), h * .055, h * .055), (*q(.24, y), h * .055, h * .055)], ouro, 4, tuple(w), par, livre=not par)
def losango_(m, osso, a, b, w, esp, olha=(0, 0, 1), par=False):
    """Folha da rabiola em losango: laranja, com losango creme e gema turquesa nas duas faces; a = no, b = ponta."""
    a, b, o = V(*a), V(*b), uni(V(*olha)); d = b - a; L = np.linalg.norm(d); t_ = uni(d); o = uni(o - t_ * (o @ t_)); l = np.cross(t_, o); PF = ((0, .10), (.36, 1.), (.56, .84), (1, .02))
    def f(t):
        q = np.stack([abs(t.x) if par else t.x, t.y, t.z], -1) - a; y, x = q @ t_ / L, q @ l / w; t.cor(LA); t.cor(LAE, y > .46); k = lambda c, u, v: abs(x) / u + abs(y - c) / v < 1; t.cor(OU, k(.46, .66, .36)); t.cor(CR, k(.46, .54, .30)); t.cor(TU, k(.46, .30, .19)); t.cor(TUE, k(.46, .30, .19) & (y > .46)); return t.img
    m.tubo(osso, [(*(a + d * s), w * r, esp * (r ** .5)) for s, r in PF], f, 4, tuple(o), par, 2.4, livre=not par, tampa=False)
def pata3(m, p, K, osso, a, X0, X1, topo, chao, w, pele, unha, abre=.10):
    """Pata de cao: calcanhar em X0, ponta das garras em X1, tres dedos grossos e tres garras grandes."""
    z0, z1 = p(0, X0, 0)[2], p(0, X1, 0)[2]; L = z1 - z0; h = p(0, 0, topo)[1] - p(0, 0, chao)[1]; y0 = p(0, 0, chao)[1]; x = a * K; w = w * K; H = (0, 1, 0)
    m.tubo(osso, [(x, y0 + h * .44, z0, w * .50, h * .42), (x, y0 + h * .54, z0 + L * .18, w * .70, h * .54), (x, y0 + h * .52, z0 + L * .42, w * .88, h * .51), (x, y0 + h * .36, z0 + L * .62, w * .84, h * .34)], pele, 12, H, True)
    for d in (-1, 1, 0):
        b = abs(d); dx = d * w * .62; zz = z0 + L * (.74 - .07 * b); g = V(d * abre, 0, 1)
        m.tubo(osso, [(x + dx * .80, y0 + h * .46, zz - L * .30, w * .32, h * .40), (x + dx * .95, y0 + h * .46, zz - L * .10, w * .37, h * .45), (x + dx, y0 + h * .36, zz + L * .04, w * .34, h * .35), (x + dx, y0 + h * .27, zz + L * .10, w * .20, h * .22)], pele, 8, H, True)
        c = V(x + dx, y0 + h * .40, zz + L * .02); m.tubo(osso, [(*c, w * .20, h * .30), (*(c + g * L * .09 - V(0, h * .05, 0)), w * .19, h * .27), (*(c + g * L * .17 - V(0, h * .18, 0)), w * .11, h * .16), (*(c + g * L * .24 - V(0, h * .38, 0)), 0, 0)], unha, 7, H, True, tampa=False)
def gola_(m, p, K, X0, s, L, pinta, osso='tronco', esp=5, n=17, dens=1.5):
    """Gola inteira, sem emenda na frente: L = [(Y, raio de lado, raio de frente, bico)]; s = lado para onde o perfil olha (+1 direita). pinta recebe t.r de cima para baixo."""
    chapa(m, osso, [[V(*p(rx * np.sin(g), X0 + s * rz * np.cos(g), Y + b * max(0, np.cos(g)) ** 3)) for g in np.radians(np.linspace(-180, 180, n))] for Y, rx, rz, b in L], esp * K, pinta, (0, .1, 1), False, dens); q = m.pecas[-1]; c = V(*p(0, X0, L[0][0]))
    G = q['P'][1:-1, :n]; N = np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)); r = G - G.mean(1, keepdims=True); f = 1 if (N * r).sum() > 0 else -1; N = uni(N * f); I = G - N * esp * K
    q['P'] = np.array([np.concatenate([a, b[::-1], a[:1]]) for a, b in [(I[0], I[0])] + list(zip(G, I)) + [(I[-1], I[-1])]])
def cao_boca(m, pele, jaw, labio, fundo=-14, fim=57, dens=1.6, n=9):
    """Cabeca de cao com mandibula, para o rosto vivo: a mesma forma de `cao`, cortada na linha labio(s). Pecas nos ossos cabeca e queixo, em pontos; na pintura, t.u > .76 e o ceu da boca (na mandibula, t.u < .24 e o fundo)."""
    i0 = len(m.pecas); L = np.array(PERFIL, float); A = np.linspace(0, np.pi, 240); passo = rv.Cranio.passo
    def corta(s):
        ht, hb, w = (np.interp(s, L[:, 0], L[:, i]) for i in (1, 2, 3)); P = np.array(meio_anel(s, ht, hb, w, n=240))[:, :2]; j = np.argmax((P[:, 1] <= labio(s)) & (np.arange(240) > 60)); return P, j
    def cima(s):
        P, j = corta(s)
        if s <= fundo or s >= fim: return [(*q, s) for q in passo(P, n + 3)]
        P = P[:j + 1]; w, l = P[-1, 0], labio(s); c = 9 * min(1, (fim - s) / 12); return [(*q, s) for q in passo(P, n)] + [(w * .86, l + c * .6, s), (w * .5, l + c, s), (0, l + c, s)]
    def baixo(s): P, j = corta(s); P = P[j:]; w, l = P[0, 0], labio(s) - .4; f = max(l - 8 * min(1, (fim - s) / 12), P[-1, 1] + 3); return [(0, f, s), (w * .5, f, s), (w * .86, f + (l - f) * .4, s)] + [(x * .985, y - .4, s) for x, y in passo(P, n)]
    molde(m, 'cabeca', [[(0, -6, -66)] * (n + 3)] + [cima(s) for s in (-62, -50, -30, -14.5, -8, 6, 16, 26, 38, 50, 56.5, 59, 63)] + [[(0, -22, 65)] * (n + 3)], pele, dens); m.pecas[-1]['solido'] = True
    molde(m, 'queixo', [baixo(s) for s in (-13, 0, 16, 32, 46, 53)] + [[(0, labio(56) - 5, 56.5)] * (n + 3)], jaw, dens, True); m.pecas[-1]['solido'] = True
    return i0
