"""Pecas comuns dos generais de armadura pesada (105, 117): malha, punhos, caras em relevo, capa dupla e escudos em pe."""
from armadura import *
from corpos import bipede
def debrum(cor, ouro, lin=.006):
    """Chapa com a beirada pintada de metal."""
    def f(t): t.cor(cor, luz=t.luz * .55 + .32); t.cor(ouro, (t.beira < lin) & (t.u < .62), luz=t.luz * .4 + .42); return t.img
    return f
def forro(fora, dentro, gomos=3):
    """Pano de dois lados: fora na frente da chapa, forro no verso."""
    def f(t): t.cor(fora, luz=.34 + .20 * (((t.c * gomos) % 1) < .5)); t.cor(dentro, t.u > .62, luz=.34 + .22 * (((t.c * gomos) % 1) < .5)); return t.img
    return f
def relevo(m, osso, C, n, linhas, esp, pinta, par=False, dens=1.):
    """Chapa desenhada num plano: linhas de (lado, cima, saliencia) em volta de C, virada para n. Na pintura, t.a e t.b sao lado e cima."""
    C, n = V(*C), uni(V(*n)); u = uni(np.cross(V(0, 1, 0), n)); v = np.cross(n, u)
    def f(t): t.a, t.b = (t.p - C) @ u, (t.p - C) @ v; return pinta(t)
    chapa(m, osso, [[C + u * x + v * y + n * d for x, y, d in l] for l in linhas], esp, f, tuple(n), par, dens); return lambda x, y, d=0.: C + u * x + v * y + n * d
def cara(m, osso, C, n, k, cor, iris, tinta, tipo='dragao', par=False, dens=1.2):
    """Cara de criatura em relevo (peito, ombro, joelho, escudo); k = tamanho, 1 = peito."""
    M = dict(dragao=[[(.140, .082, -.060), (.062, .034, -.006), (0, .050, .012)], [(.112, .010, -.040), (.060, -.002, .006), (0, .008, .030)], [(.066, -.034, -.010), (.036, -.036, .016), (0, -.032, .042)], [(.044, -.078, -.006), (.022, -.082, .016), (0, -.086, .038)], [(.014, -.112, -.004), (.007, -.119, .0), (0, -.126, .006)]],
             ave=[[(.150, .066, -.060), (.070, .050, -.004), (0, .030, .014)], [(.142, .018, -.050), (.066, .010, .010), (0, .004, .034)], [(.088, -.026, -.020), (.040, -.030, .016), (0, -.030, .052)], [(.030, -.062, .0), (.018, -.066, .018), (0, -.068, .056)], [(.010, -.108, .0), (.005, -.116, .004), (0, -.124, .012)]])[tipo]
    L = [[(-x * k, y * k, d * k) for x, y, d in l] + [(x * k, y * k, d * k) for x, y, d in l[-2::-1]] for l in M]
    def f(t):
        a, b = abs(t.a) / k, t.b / k; t.cor(cor, luz=t.luz * .5 + .36); t.cor(cor, (abs(a - .5 * (.03 - b) - .012) < .0030) & (b > -.02), luz=.10)
        o = poli(a, b, [(.016, -.018), (.030, .000), (.078, .020), (.068, -.004), (.040, -.020)]); t.cor(tinta, (t.u < .62) & o, luz=0.); t.cor(iris, (t.u < .62) & poli(a, b, [(.026, -.012), (.036, -.001), (.062, .009), (.056, -.003), (.040, -.013)]), luz=.7)
        if tipo == 'dragao': t.cor(tinta, (t.u < .62) & poli(a, b, [(.006, -.088), (.016, -.078), (.018, -.088)]), luz=0.); t.cor(tinta, (abs(b + .104 - .4 * a) < .0030) & (a < .040), luz=0.)
        else: t.cor(tinta, (t.u < .62) & poli(a, b, [(.004, -.040), (.012, -.034), (.010, -.050)]), luz=0.); t.cor(cor, (a < .024) & (abs(b + .060 + .5 * a) < .0030), luz=.05)
        return t.img
    return relevo(m, osso, C, n, L, .010 * max(k, .6), f, par, dens)
# ------------------------------------------------------------ corpo de general: pele continua por baixo, armadura de pecas grandes por cima
def corpo(m, tri=2200, garra=False):
    """Esqueleto e corpo de general numa pele so: ombro largo, cintura marcada, coxa e canela grossas. garra=True: pes de fera com tres dedos."""
    from pele import Pele
    bipede(m, (0, .480, -.005), (0, .570, 0), (0, .860, .030), (.185, .775, -.010), (.268, .620, -.010), (.302, .475, .024), (.084, .465, 0), (.138, .285, .012), (.154, .085, -.018)); p = Pele(m, tri, .0115, .03); H = (0, 1, 0)
    p.gomo('tronco', [(0, .455, 0, .100, .086), (0, .535, 0, .114, .088), (0, .610, 0, .098, .080), (0, .690, .006, .142, .106), (0, .780, .004, .182, .116), (0, .840, -.008, .128, .084), (0, .885, .014, .056, .054), (0, .930, .026, .044, .046)], [('quadril', 0), ('tronco', 2), ('cabeca', 6)])
    p.gomo('peito', [(.060, .775, .070, .070, .056), (.100, .790, .050, .060, .050)], 'tronco', .03); p.gomo('braco', [(.160, .805, -.010, .068, .072), (.212, .735, -.010, .080, .084), (.246, .672, -.010, .062, .066), (.268, .620, -.010, .050, .054)], 'braco', .03)
    p.gomo('antebraco', [(.268, .620, -.010, .050, .054), (.280, .572, -.002, .074, .076), (.294, .508, .014, .058, .060), (.302, .472, .024, .042, .044)], 'antebraco', .015); p.gomo('mao', [(.304, .468, .024, .044, .046), (.310, .428, .034, .058, .062), (.308, .394, .038, .046, .052)], 'mao', .012)
    p.gomo('coxa', [(.080, .505, 0, .086, .098), (.108, .425, .010, .100, .110), (.128, .340, .014, .074, .082), (.138, .285, .012, .058, .064)], 'coxa', .03); p.gomo('canela', [(.138, .285, .012, .058, .064), (.147, .215, -.008, .078, .088), (.152, .130, -.016, .056, .062), (.154, .085, -.018, .058, .064)], 'canela', .015)
    if garra:
        p.gomo('pe', [(.154, .052, -.085, .058, .052), (.158, .072, -.010, .088, .072), (.164, .058, .070, .092, .054)], 'pe', .02, frente=H)
        for d in (-1, 0, 1): p.gomo('dedo', [(.166 + d * .060, .046, .070 - abs(d) * .014, .036, .046), (.170 + d * .072, .046, .128 - abs(d) * .022, .037, .044), (.172 + d * .078, .026, .160 - abs(d) * .026, .022, .024)], 'pe', .006, frente=H)
    else: p.gomo('pe', [(.156, .050, -.090, .052, .048), (.158, .070, -.020, .076, .068), (.163, .056, .060, .080, .052), (.164, .034, .130, .050, .030)], 'pe', .02, frente=H)
    return p
def dedos_punho(m, pinta):
    for k in range(4): x, y, z = .292, .460 - .024 * k, .108 - .005 * abs(k - 1.5); m.tubo('mao', [(x + .020, y, z - .020, .0155, .0145), (x, y, z + .004, .0165, .0155), (x - .024, y - .002, z - .004, .0125, .0125)], pinta, 6, (0, 1, 0), True)
def veste(m, p, osso, linhas, folga, esp, pinta, olha=(0, 0, 1), par=True, dens=1.):
    """Chapa que acompanha o corpo: a grade encosta na pele e sobe 'folga' (numero, ou funcao (linha 0..1, coluna 0..1))."""
    n = [len(l) for l in linhas]; P = p.pousa([q for l in linhas for q in l]); N = p.normal(np.array(P)); G, i = [], 0
    for r, l in enumerate(linhas):
        o = []
        for c, q in enumerate(l): f = folga(r / max(1, len(linhas) - 1), c / max(1, len(l) - 1)) if callable(folga) else folga; v = P[i] + N[i] * f; v[0] = 0 if abs(q[0]) < 1e-6 else v[0]; o.append(v); i += 1
        G.append(o)
    chapa(m, osso, G, esp, pinta, olha, par, dens); return G
def cupula(C, r, a, b, nr, nc, aba=0., bico=0.):
    """Grade de meia casca (ombreira, joelheira): a = angulos do alto (0) para fora (90), b = de tras (-90) para a frente (90); aba abre a ultima linha em sino, bico puxa o meio dela."""
    C, r = V(*C), V(*r); G = []
    for i, x in enumerate(np.radians(np.linspace(*a, nr))):
        k = 1 + aba * (i / (nr - 1)) ** 4; l = []
        for j, y in enumerate(np.radians(np.linspace(*b, nc))): m_ = 1 - abs(2 * j / (nc - 1) - 1); d = V(np.sin(x) * np.cos(y), np.cos(x) * np.cos(y), np.sin(y)); t = V(np.cos(x), -np.sin(x), 0); l.append(C + d * r * k + t * bico * m_ * (i / (nr - 1)) ** 2)
        G.append(l)
    return G
def beira(G, fim=True): """Contorno de uma grade, para o friso."""; return [*G[0], *[l[-1] for l in G[1:]], *G[-1][-2::-1], *[l[0] for l in G[-2:0:-1]]]
def sino(m, osso, L, esp, pinta, ang=(-175, 185), n=9, par=True, olha=(1, 0, 0), dens=1.):
    """Greva, manopla ou punho de armadura: aneis (x, y, z, rx, rz[, bico]) em volta do membro, abrindo onde o raio cresce."""
    return chapa(m, osso, [arco((q[0], q[2]), q[3], q[4], q[1], *ang, n, q[5] if len(q) > 5 else 0) for q in L], esp, pinta, olha, par, dens)
PUAS = []                                                                       # pontas da ultima capa_longa com pua > 0
def capa_longa(m, pinta, ouro, barra=(.24, .15), larg=(.20, .44), fundo=.34, y0=.825, dobras=2.5, rasgo=.075, pua=0.):
    """Capa em duas metades com dobras fundas, que abre para baixo e arrasta para tras; barra = bainha no meio e na ponta de fora."""
    m.osso('capa', 'tronco', (.060, y0 - .02, -.085), True); m.osso('capa_b', 'capa', (.180, .560, -.200), True); n = 9
    def pt(c, t, dy=0.): y1 = barra[0] + (barra[1] - barra[0]) * c; x = .004 + c * (larg[0] + (larg[1] - larg[0]) * t ** .8) * (1 + pua * c ** 3 * np.interp(t, [0, .16, .32, .47, .64, .83, 1], [0, .1, 1, .0, .0, 1, .4])); return V(x, y0 - .060 * c * c * (1 - t) + (y1 - y0) * t + dy, -.112 - (fundo - .112) * t ** 1.25 + .030 * c * c - .034 * t ** .7 * np.cos(c * np.pi * 2 * dobras))
    A = [[pt(c, t) for c in np.linspace(0, 1, n)] for t in (0, .16, .32, .47)]; B = [[pt(c, t) + V(0, 0, .003) for c in np.linspace(0, 1, n)] for t in (.45, .64, .83)] + [[pt(c, 1, rasgo * (i % 2) + .02 * (i % 4 == 0)) for i, c in enumerate(np.linspace(0, 1, n))]]
    chapa(m, 'capa', A, .010, pinta, (0, 0, -1)); chapa(m, 'capa_b', B, .010, pinta, (0, 0, -1)); friso(m, 'capa_b', B[-1], .0095, ouro, True, 4); friso(m, 'capa', [l[-1] for l in A], .0110, ouro, True, 5); friso(m, 'capa_b', [l[-1] for l in B], .0110, ouro, True, 5); PUAS[:] = [('capa', A[2][-1]), ('capa_b', B[2][-1]), ('capa_b', B[3][-1])] if pua else []
def forro(fora, dentro, gomos=2.5):
    """Pano de dois lados: fora na frente da chapa, forro no verso, com sombra no fundo das dobras."""
    def f(t): k = .14 * np.cos(t.c * np.pi * 2 * gomos); t.cor(fora, luz=.40 + k + .10 * (1 - t.r)); t.cor(dentro, t.u > .55, luz=.44 - k); return t.img
    return f
