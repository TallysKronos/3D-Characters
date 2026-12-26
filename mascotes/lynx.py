"""O que a linha Leaflynx, Leapardx, Nagarynx e Elyntros compartilha: tintas, manchas de leopardo com contorno, ponto na pele do cranio, serpente da cauda e fita rasgada."""
import numpy as np
from lowpoly import V, rampa, uni
from armadura import *
c1 = lambda h: rampa(h); cor = lambda c: lambda t: t.cor(c).img
VD, VDE, VDC, ROSA, ROSAE, ROSAC, LILAS, MANCHA, TINTA, NARIZ, NARIZC, BR, BRE, BOCA, GOELA, LING = map(c1, ('80cbae', '58a387', 'a9e0c8', 'f6bcde', 'd996c4', 'fcd6ec', 'b48fd0', '70405e', '1a1420', '47474c', '6e6e76', 'ffffff', 'd6d9e4', '8c3048', '541828', 'f08aa4'))

def manchas(t, L, W, H, linha=.0022, base=MANCHA):
    """Manchas de leopardo com contorno. L: (u, v, raio na largura, raio na altura) em metros; W e H: tamanho da peca de frente a costas e de ponta a ponta."""
    for k, (u, v, a, b) in enumerate(L):
        x, y = (t.u - u) * W, (t.v - v) * H; g = np.arctan2(y / b, x / a); f = 1 + .16 * np.sin(2 * g + k * 1.7) + .08 * np.sin(3 * g + k); d = np.hypot(x / a, y / b) / f; e = 1 + linha * 2 / (a + b)
        t.cor(TINTA, d < e); t.cor(base, d < 1)
    return t

def na_pele(K, x, y, folga=0.):
    """Ponto da frente do cranio K em (x, y)."""
    Z = np.linspace(K.eixo * 0 + min(q['c'][2] for q in K.M), K.ponta() - 1e-4, 400); r, a = np.hypot(x, y - K.eixo), np.arctan2(abs(x), y - K.eixo); d = np.array([K.raio(z, np.array([a]))[0] for z in Z]) >= r
    return V(x, y, Z[np.flatnonzero(d)[-1]] + folga)

def traco(a, y, pts, w):
    """Mascara de um traco (sequencia de pontos) de meia largura w, para arabesco pintado."""
    d = np.full(np.shape(a), 9e9); q = np.array(pts, float)
    for p0, p1 in zip(q, q[1:]): e = p1 - p0; k = np.clip(((a - p0[0]) * e[0] + (y - p0[1]) * e[1]) / (e @ e), 0, 1); d = np.minimum(d, np.hypot(a - p0[0] - e[0] * k, y - p0[1] - e[1] * k))
    return d < w

def gema(m, osso, c, alto, h, w, fundo, tons, olha=(0, 0, 1), par=False):
    """Pedra em losango facetado; tons = (clara, media, escura)."""
    c, u = V(*c), uni(V(*alto))
    def f(t): t.cor(tons[1]); t.cor(tons[0], (t.u < .27) & (t.v < .5)); t.cor(tons[2], (t.v > .5) & (t.u > .24)); t.cor(tons[2], t.u > .55); t.cor(tons[0], (abs(t.u - .25) < .02) | (abs(t.v - .5) < .025)); return t.img
    m.tubo(osso, [(*(c - u * h), 0, 0), (*c, w, fundo), (*(c + u * h), 0, 0)], f, 4, olha, par, tampa=False, livre=not par, dens=2.)

def saia_segue(m, frente=(), lado=(), tras=(), folga=6., teto=80.):
    """Depois das animacoes: os panos abrem junto com a coxa que sobe, para a perna nao furar a saia. lado = nomes sem _E/_D."""
    ang = lambda q: np.degrees(2 * np.arcsin(np.clip(-q[0], -1, 1))) if len(q) == 4 else -q[0]; eixo = lambda i, g: V(*[np.sin(np.radians(g) / 2) * (k == i) for k in range(3)], np.cos(np.radians(g) / 2))
    def vezes(a, b): return V(*(a[3] * b[:3] + b[3] * a[:3] + np.cross(a[:3], b[:3])), a[3] * b[3] - a[:3] @ b[:3])
    for _, _, poses in m.anims:
        for p in poses:
            f = {l: ang(p.get('coxa_' + l, (0, 0, 0))) for l in 'ED'}; sobe = lambda x: min(teto, max(0., x - folga)); alvo = {o: sobe(max(f.values())) for o in frente} | {o: -.7 * sobe(-min(f.values())) for o in tras} | {f'{o}_{l}': .85 * sobe(f[l]) for o in lado for l in 'ED'}
            for o, g in alvo.items(): v = p.get(o, (0, 0, 0)); v = V(*v) if len(v) == 4 else vezes(vezes(eixo(2, v[2]), eixo(1, v[1])), eixo(0, v[0])); p[o] = tuple(vezes(eixo(0, -g), v))

def veste_inteira(m, p, osso, linhas, folga, esp, pinta, olha=(0, 0, 1)):
    """Chapa numa peca so, sem emenda no meio: recebe as linhas do meio para a esquerda e espelha; coluna 0 = meio, 1 = beirada."""
    from couraca import veste
    return veste(m, p, osso, [[(-x, y, z) for x, y, z in l[:0:-1]] + list(l) for l in linhas], (lambda r, c: folga(r, abs(2 * c - 1))) if callable(folga) else folga, esp, pinta, olha, False)

def curva(pts, n=5):
    """Suaviza uma sequencia de pontos (Catmull-Rom), para traco e fita sem quina."""
    A = np.array(pts, float); A = np.vstack([2 * A[0] - A[1], A, 2 * A[-1] - A[-2]]); q = []
    for i in range(1, len(A) - 2):
        a, b, c, d = A[i - 1:i + 3]; q += [.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3) for t in np.arange(n) / n]
    return q + [A[-2]]

def olho_livre(MED, giro=0., largo=1., alto=1.):
    """Gira o eixo do olho (graus, canto de fora para cima) e estica: largo e alto maiores que 1 aumentam."""
    _, _, LA, AL = map(np.array, MED['olho']); g = np.radians(giro); MED['olho'][2:] = [[round(float(x), 5) for x in v] for v in ((LA * np.cos(g) + AL * np.sin(g)) / largo, (AL * np.cos(g) - LA * np.sin(g)) / alto)]; return MED

def vibora(m, osso, c, d, cima, k, pele, som, claro, iris, abre=38, dente=1., boca=BOCA, osso_=None, lingua=True, pupila=TINTA, gomos=12, sobra=TINTA):
    """Cabeca de serpente de boca aberta, com presas, olho bravo e quina de sobrancelha. k = tamanho (comprimento 1.3 k). Devolve p(x, y, z), do mundo local."""
    c, d = V(*c), uni(V(*d)); u = V(*cima); u = uni(u - d * (u @ d)); l = np.cross(u, d); p = lambda x, y, z: tuple(c + (l * x + u * y + d * z) * k); g = np.radians(abre); e, w = d * np.cos(g) - u * np.sin(g), u * np.cos(g) + d * np.sin(g); h = c + (d * -.06 - u * .05) * k; j = lambda x, y, z: tuple(h + (l * x + w * y + e * z) * k)
    IR = c1(iris) if isinstance(iris, str) else iris
    def f(t):
        q = (t.p - c) / k; x, y, z = q @ l, q @ u, q @ d; n = t.n @ u; t.cor(pele); t.cor(som, (y < -.02 - .06 * z) | (n < -.15)); t.cor(claro, (n > .80) & (z > .05) & (abs(x) < .16)); b = (n < -.45) & (z > .0); t.cor(boca, b)
        s = abs(x) > .05; O = poli(z, y, [(.20, .165), (.33, .145), (.53, .045), (.42, .015), (.27, .045)]); t.cor(sobra, s & poli(z, y, [(.10, .215), (.34, .185), (.60, .045), (.44, -.012), (.25, .015)])); t.cor(IR, s & O); t.cor(pupila, s & O & (abs(z - .37 + .2 * (y - .08)) < .022)); t.cor(sobra, (np.hypot(z - .84, y - .045) < .022) & s); return t.img
    m.tubo(osso, [(*p(0, y, z), a, b) for y, z, a, b in ((0, -.36, .20 * k, .20 * k), (.03, -.12, .30 * k, .21 * k), (.055, .14, .335 * k, .185 * k), (.055, .36, .28 * k, .155 * k), (.03, .60, .20 * k, .115 * k), (.005, .82, .145 * k, .085 * k), (-.01, .93, .09 * k, .055 * k), (-.02, .96, 0, 0))], f, gomos, tuple(u), livre=True, dens=1.7)
    def f2(t): q = (t.p - h) / k; n = t.n @ w; t.cor(pele); t.cor(som, n < -.2); b = (n > .45) & (q @ e < .78); t.cor(boca, b); t.cor(LING, b & (abs(q @ l) < .07) & (q @ e < .66)); return t.img
    m.tubo(osso, [(*j(0, y, z), a * k, b * k) for y, z, a, b in ((-.05, -.10, .24, .11), (-.03, .10, .25, .10), (-.02, .36, .20, .075), (-.01, .60, .135, .06), (.0, .78, .075, .045), (.01, .84, 0, 0))], f2, 10, tuple(w), livre=True, dens=1.3)
    m.tubo(osso, [(*(V(*p(0, -.05, z)) - (u * .10 * k * (z + .1))), a * k, b * k) for z, a, b in ((-.12, .20, .12), (.10, .19, .12), (.26, .12, .05))], lambda t: t.cor(GOELA).img, 8, tuple(u), livre=True)
    pr = lambda t: (t.cor(c1('fbf4dc')), t.cor(c1('d2c29a'), t.u > .55), t.img)[-1]
    for s in (1, -1):
        m.tubo(osso, [(*p(.105 * s, -.02, .74), .034 * k, .042 * k), (*p(.11 * s, -.16 * dente, .77), .027 * k, .034 * k), (*p(.105 * s, -.30 * dente, .73), .013 * k, .017 * k), (*p(.10 * s, -.38 * dente, .69), 0, 0)], pr, 6, tuple(d), livre=True, tampa=False)
        m.tubo(osso, [(*j(.07 * s, .02, .68), .022 * k, .022 * k), (*j(.075 * s, .15 * dente, .70), 0, 0)], pr, 5, tuple(d), livre=True, tampa=False)
        if lingua: friso(m, osso, [j(0, .05, .40), j(0, .08, .72), j(.02 * s, -.02, 1.0), j(.10 * s, -.05, 1.18), j(.08 * s, -.16, 1.30)], .020 * k, cor(c1('e0506e')), False, 4, ponta=True)
    return p, j

def rasgo(m, osso, a, d, larg, olha, pinta, bicos=((-.8, .75), (0, 1.), (.8, .62)), esp=.006, par=False):
    """Ponta de pano rasgada: sai de a na direcao d; bicos = (lado -1..1, comprimento)."""
    a, d, o = V(*a), V(*d), uni(V(*olha)); l = uni(np.cross(d, o)) * larg; k = np.linspace(-1, 1, 2 * len(bicos) + 1); f = [.30] + sum([[c, .42] for _, c in bicos], []); f[-1] = .30
    s = [-1.] + sum([[x, (x + (bicos[i + 1][0] if i + 1 < len(bicos) else 1.) ) / 2] for i, (x, _) in enumerate(bicos)], []); s[-1] = 1.
    return chapa(m, osso, [[a + l * q for q in np.linspace(-1, 1, len(s))], [a + l * q + d * .28 for q in s], [a + l * q + d * h for q, h in zip(s, f)]], esp, pinta, tuple(o), par)

def serpente(m, osso, c, d, cima, k, pele=ROSA, som=LILAS, iris='f4d84a', boca=False, lingua=True):
    """Cabeca de cobra em c, olhando para d; k = tamanho (1 = meia largura .030). boca=True: queixo solto, para a cobra que abre a boca."""
    c, d = V(*c), uni(V(*d)); u = V(*cima); u = uni(u - d * (u @ d)); l = np.cross(u, d); p = lambda x, y, z: tuple(c + (l * x + u * y + d * z) * k); IR = c1(iris)
    def f(t): t.cor(pele); q = (t.p - c) / k; y, z = q @ u, q @ d; t.cor(som, y < -.006 - .10 * (z - .02)); t.cor(TINTA, (abs(y + .006 - .10 * (z - .06)) < .0016) & (z > .030)); return t.img
    m.tubo(osso, [(*p(0, 0, z), a * k, b * k) for z, a, b in ((-.040, .0185, .0185), (-.016, .024, .021), (.012, .031, .024), (.040, .029, .022), (.066, .020, .016), (.084, .010, .009), (.089, 0, 0))], f, 10, tuple(u), livre=True, dens=1.6)
    for s in (1, -1):                                                       # olho redondo de cobra, saltado
        e = uni(l * s * .86 + u * .42 + d * .18); o = c + (l * s * .0265 + u * .008 + d * .030) * k
        def olho(t, o=o, e=e): r = np.linalg.norm(np.cross(t.p - o, e), axis=-1) / k; t.cor(TINTA); t.cor(IR, r < .0098); t.cor(TINTA, r < .0050); g = t.p - o - (u * .0040 + d * .0020) * k; t.cor(BR, np.linalg.norm(np.cross(g, e), axis=-1) / k < .0021); return t.img
        m.tubo(osso, [(*(o - e * .010 * k), .0125 * k, .0125 * k), (*(o + e * .0005 * k), .0125 * k, .0125 * k), (*(o + e * .0035 * k), .0085 * k, .0085 * k), (*(o + e * .0045 * k), 0, 0)], olho, 10, tuple(u), livre=True, dens=2.2, tampa=False)
    if lingua:
        for s in (1, -1): friso(m, osso, [p(0, -.006, .080), p(0, -.010, .100), p(.007 * s, -.018, .118), p(.004 * s, -.020, .130)], .0024 * k, cor(LING), False, 4, ponta=True)
