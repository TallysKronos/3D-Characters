"""Mons que voam ou flutuam (pipas, passaros, morcegos): pecas de pano e as 6 animacoes, com `anima_voa`."""
from pipa import *
from corpos import S as onda
from lowpoly import matriz
NOITE = rampa('0e0b1a', '241c30')

def pipa(m, osso, aneis, pinta, n=8, dens=1.4, x=0.):
    """Corpo de pipa em pe. aneis: [(y, meia largura, z da frente, z das costas)] de cima para baixo; largura 0 fecha em ponta."""
    m.tubo(osso, [(x, y, (f + c) / 2, w, abs(f - c) / 2 if w else 0) for y, w, f, c in aneis], pinta, n, dens=dens, livre=bool(x))
def folha(m, osso, a, b, larg, pinta, verso=None, olha=(0, 0, 1), meio=.45, par=True, livre=False, dens=1., curva=0.):
    """Pena, petala ou folha chata de a (raiz) ate b (ponta)."""
    a, b, o = V(*a), V(*b), V(*olha); l = uni(np.cross(b - a, o)); c = a + (b - a) * meio + o * curva
    m.placa(osso, [a - l * larg * .18, a + l * larg * .18, c + l * larg / 2, b, c - l * larg / 2], pinta, verso or pinta, olha, par, dens, livre or not par)
def pena(m, osso, a, b, larg, pinta, verso=None, olha=(0, 0, 1), par=True, dens=1.):
    """Pena larga de ponta arredondada."""
    a, b, o = V(*a), V(*b), V(*olha); l = uni(np.cross(b - a, o)); p = lambda k, w: a + (b - a) * k + l * larg * w
    m.placa(osso, [p(0, -.16), p(0, .16), p(.50, .46), p(.86, .40), p(1, .06), p(.90, -.32), p(.50, -.46)], pinta, verso or pinta, olha, par, dens, not par)
def espiral(m, osso, c, R, r, pinta, sentido=1, comeca=0., voltas=1.35, n=9, par=True, normal=(0, 0, 1), haste=None):
    """Cacho enrolado num plano; haste = ponto de onde a mecha sai."""
    c, o = V(*c), uni(V(*normal)); u = uni(np.cross(V(0, 1, 0), o)); v = np.cross(o, u); q = []
    for i in range(n): k = i / (n - 1); a = np.radians(comeca) + sentido * 2 * np.pi * voltas * k; x = R * (1 - .80 * k); q.append((c + (u * np.cos(a) + v * np.sin(a)) * x, r * (1 - .50 * k)))
    if haste is not None: q = [(V(*haste), r * 1.1)] + q
    T = uni(np.gradient(np.array([p for p, _ in q]), axis=0)); m.tubo(osso, [(*p, w, w * .8) for p, w in q], pinta, 5, tuple(o), par, livre=not par, tang=T, corte=[np.cross(t, o) for t in T])
def pano(m, osso, pts, pinta, verso=None, olha=(0, 0, 1), par=True, dens=1.): m.placa(osso, pts, pinta, verso or pinta, olha, par, dens, not par)
def varal(m, osso, pts, r, pinta, par=True, nos=0., n=4, nopinta=None):
    """Varetas em sequencia; nos > 0 poe uma amarra em cada ponta."""
    for a, b in zip(pts, pts[1:]): vareta(m, osso, a, b, r, pinta, par, n)
    if nos: [bola(m, osso, p, nos, nopinta or pinta, par, 5) for p in pts]
def rabiola(m, nome, pai, pts, pinta, cortes, n=5, achata=.45, frente=(0, 0, 1)):
    """Fita solta: pts [(x,y,z,raio)]; cria nome1, nome2... em cortes. Use nome comecando por 'fita' ou 'cauda' para ganhar mola."""
    P = [V(*p) for p in pts]; T = uni(np.gradient(np.array([p[:3] for p in P]), axis=0)); cs = list(cortes) + [len(P) - 1]; f = V(*frente); C = [uni(np.cross(x, f - x * (f @ x))) for x in T]
    for i in range(1, len(C)): C[i] = -C[i] if C[i] @ C[i - 1] < 0 else C[i]                     # o lado nao vira no meio da fita
    for i, (a, b) in enumerate(zip(cs, cs[1:])):
        m.osso(f'{nome}{i + 1}', pai if i == 0 else f'{nome}{i}', P[a][:3]); g = [(*p[:3], p[3], p[3] * achata) for p in P[a:b + 1]]; tg, ct = list(T[a:b + 1]), C[a:b + 1]
        if i: k = P[a] + (P[a - 1] - P[a]) * .35; g.insert(0, (*k[:3], P[a][3] * .9, P[a][3] * .9 * achata)); tg.insert(0, T[a]); ct = [C[a]] + ct
        m.tubo(f'{nome}{i + 1}', g, pinta, n, frente, tampa=i == 0, livre=True, tang=tg, corte=ct)
    return f'{nome}{len(cs) - 1}'
def facetas(r, claro=0., passo=7., forca=.16):
    """Pano dobrado em triangulos: tons que mudam em diagonais duras, como na arte das pipas."""
    def f(t): a = np.floor((t.x + t.y * .8) * passo) + np.floor((t.y - t.x * .6 + t.z) * passo * .8); t.cor(r, luz=t.luz * .6 + .28 + claro + forca * ((a % 3) - 1)); return t.img
    return f
def quadro(t, c, normal, rx, ry, giro=0.):
    """Mascara de losango: pedra, remendo, marca."""
    x, y, f = t.plano(c, normal); k, s = np.cos(giro), np.sin(giro); return f & (abs(x * k + y * s) / rx + abs(-x * s + y * k) / ry < 1)

def anima_voa(m, alto=.18, bate=22., ritmo=3, pousa=0., golpe='mergulho', queda='costas', mexe={}, extra={}, tempos={}, giro=1., deita=None, cenas={}):
    """Raiz = m.ossos[0]. Ossos com nome 'asa' (par) batem; 'ponta' (par) atrasa. alto: folga ate o chao. bate: graus da batida. ritmo: batidas por espera.
    golpe: mergulho, giro. queda: costas, frente."""
    m.voa = True; nomes = [o[0] for o in m.ossos]; r = nomes[0]; tem = lambda o: o + '_E' in nomes; cab = 'cabeca' in nomes and r != 'cabeca'
    fitas = [o for o in nomes if o[:4] == 'fita' or (o[:5] == 'cauda' and o[5:].isdigit())]
    def asas(z, y=0., x=0., p=None): return {**(par('asa', x, y, z) if tem('asa') else {}), **(par('ponta', 0, 0, z * .6 if p is None else p) if tem('ponta') else {})}
    def H(x, y=0., z=0.): return {'cabeca': (x, y, z)} if cab else {}
    def F(x, z=0.): return {o: (x * (1. if o[-1] == '1' else .6), 0, z) for o in fitas}
    def ab(f, k, a=1.): return asas(bate * a * onda(f, k), 0, 0, bate * a * .8 * onda(f, k, -.16))
    esp = lambda f: {r: (3 * onda(f, 1, .2), 5 * onda(f, 1, .3), 2 * onda(f)), **H(-3 * onda(f, 1, .1), 4 * onda(f, 1, .2)), **ab(f, ritmo), 'salto': alto * (1 + .22 * onda(f)), **F(4 * onda(f, 1, -.1), 4 * onda(f, 1, -.2))}
    anda = lambda f: {r: (20 + 4 * onda(f, 2), 0, 5 * onda(f)), **H(-14 + 3 * onda(f, 2, .1)), **ab(f, 2, 1.45), 'salto': alto * (1.15 + .25 * onda(f, 2, -.2)), **F(16 + 6 * onda(f, 2, -.2), 6 * onda(f, 1, -.2))}
    Z = esp(0)
    if golpe == 'mergulho':
        at = cena((0, Z), (.26, {r: (-28, 0, 0), 'pos': (0, 0, -.18), 'salto': alto * 1.9, **H(14), **asas(48, 18), **F(-14)}), (.34, {r: (-34, 0, 0), 'pos': (0, 0, -.22), 'salto': alto * 2.1, **H(18), **asas(58, 24), **F(-18)}),
                  (.45, {r: (42, 0, 0), 'pos': (0, 0, .36), 'salto': alto * .55, **H(-30), **asas(-34, -34), **F(34)}, 'cai'), (.56, {r: (34, 0, 6), 'pos': (0, 0, .40), 'salto': alto * .5, **H(-24), **asas(-44, -40), **F(26)}, 'bate'), (.78, {r: (-10, 0, 0), 'pos': (0, 0, .12), 'salto': alto * 1.2, **asas(26), **F(-6)}), (1, Z))
    else:                                                                    # rodopio: abre, gira e acerta com as pontas
        g = lambda y, z, s, k=0.: {r: (8, y, k), 'salto': alto * s, 'pos': (0, 0, z), **asas(12, 0, 0, 4), **F(30)}
        at = cena((0, Z), (.24, {**g(-50, -.12, 1.5), r: (-10, -50, -6)}), (.36, g(60, .10, 1.2, 10), 'cai'), (.46, g(170, .30, .8, -8), 'reto'), (.56, g(280, .30, .8, 8), 'reto'), (.68, g(360, .16, 1.), 'bate'), (1, {**Z, r: (3 * onda(0, 1, .2), 360 + 5 * onda(0, 1, .3), 0)}))
    da = cena((0, Z), (.13, {r: (-30, 16, 14), 'pos': (0, 0, -.20), 'salto': alto * 1.5, **H(-14, -10, 8), **asas(40, -20), **F(28)}, 'bate'), (.24, {r: (-24, 12, 18), 'pos': (0, 0, -.22), 'salto': alto * 1.4, **H(-10, -8, 6), **asas(20, -14), **F(14)}), (.48, {r: (14, -8, -10), 'pos': (0, 0, -.14), 'salto': alto * .7, **H(12), **asas(-22), **F(-12)}), (1, Z))
    def vit(f):                                                              # sobe rodopiando e desce de asas abertas
        w = f * f * (3 - 2 * f); k = np.sin(np.pi * f); return {r: (-10 * k, 360 * giro * w, 8 * onda(f, 2)), **H(-10 * k), **ab(f, 3, .9), 'salto': alto * (1 + 1.1 * k), **F(12 * k)}
    fim = deita or ({r: (-82, 26, 0), **H(6, 24, 6), **asas(-6, 0, 0, -4)} if queda == 'costas' else {r: (80, -20, 0), **H(-24, 40, 0), **asas(8, 0, 0, 4)}); s = -1 if queda == 'costas' else 1
    qu = cena((0, Z), (.08, {r: (-22, 10, 12), 'pos': (0, 0, -.06), 'salto': alto * 1.5, **H(-16), **asas(44), **F(20)}, 'bate'), (.22, {r: (16, -14, -22), 'pos': (-.06, 0, -.04), 'salto': alto * 1.0, **H(18), **asas(-26, -10), **F(-12)}), (.36, {r: (-10, 20, 24), 'pos': (.07, 0, 0), 'salto': alto * .8, **H(12), **asas(34, 8), **F(12)}),
              (.52, {**fim, r: (fim[r][0] * .55, fim[r][1] * .7, -10), 'pos': (0, 0, .02), 'salto': alto * .25, **asas(48, 10)}, 'cai'), (.62, {**fim, 'salto': 0, 'pos': (0, 0, .04 * s)}, 'cai'), (.68, {**fim, r: (fim[r][0] * .90, fim[r][1], 3), 'salto': .02, 'pos': (0, 0, .05 * s), **asas(16)}, 'bate'), (.77, {**fim, 'pos': (0, 0, .05 * s)}, 'cai'), (1, {**fim, 'pos': (0, 0, .05 * s)}))
    A = {**dict(espera=esp, andar=anda, ataque=at, dano=da, vitoria=vit, queda=qu), **{k: f(Z) for k, f in cenas.items()}}; J = {o: (2, 0, 4 + 2 * (o[-1] != '1')) for o in fitas if o[:4] == 'fita'}
    return fecha(m, A, {**J, **mexe}, extra, dict(espera=2.4, andar=.9, ataque=1.1, dano=.9, vitoria=1.6, queda=2.0), tempos)
def salva(m, arq):
    import os, sys; sys.exit(0 if m.salva(os.path.splitext(os.path.abspath(arq))[0] + '.glb') else 1)

# ------------------------------------------------------------ cabeca esculpida
def molde(m, osso, aneis, pinta, dens=1., tampa=False):
    """Peca esculpida ponto a ponto: cada anel e a metade +X, do alto do meio (x=0) ate embaixo do meio (x=0); a outra metade e espelhada."""
    A = np.array(aneis, float); P = np.concatenate([A, A[:, -2::-1] * V(-1, 1, 1)], axis=1)
    m.pecas.append(dict(osso=osso, P=P, n=P.shape[1] - 1, pinta=pinta, par=False, dens=dens, tampa=tampa, livre=False))
def poli(a, b, pts):
    """Mascara do poligono pts no plano (a, b): para copiar da arte o contorno de olhos e manchas."""
    d = np.zeros(a.shape, bool)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        if y0 != y1: d ^= ((b < y0) != (b < y1)) & (a < x0 + (b - y0) * (x1 - x0) / (y1 - y0))
    return d
def aumenta(m, osso, k, centro, para=None, plano=False):
    """Aumenta as pecas de um osso ja modelado (e leva o centro para outro lugar); a pintura continua nas medidas originais.
    plano=True leva tambem o ponto usado por olhar/plano/quadro; use nos modelos novos (os antigos foram ajustados sem isso)."""
    c = V(*centro); d = c if para is None else V(*para)
    for q in m.pecas:
        if q['osso'] != osso or 'placa' in q: continue
        q['P'] = (q['P'] - c) * k + d; f = q['pinta']
        def nova(t, f=f): t.x, t.y, t.z = ((g - e) / k + o for g, o, e in zip((t.x, t.y, t.z), c, d)); t.p = np.stack([t.x, t.y, t.z], -1) if plano else t.p; return f(t)
        q['pinta'] = nova
def inclina(m, osso, graus, centro):
    """Gira em x (positivo = para baixo) as pecas de um osso, menos placas; a pintura continua nas medidas de antes. Para modelar a cabeca reta e abaixar depois."""
    c, R = V(*centro), matriz((graus, 0, 0))
    for q in m.pecas:
        if q['osso'] != osso or 'placa' in q: continue
        q['P'] = (q['P'] - c) @ R.T + c; f = q['pinta']
        def nova(t, f=f): t.p, t.n = (t.p - c) @ R + c, t.n @ R; t.x, t.y, t.z = t.p[..., 0], t.p[..., 1], t.p[..., 2]; return f(t)
        q['pinta'] = nova
def desloca(m, ossos, d):
    """Muda de lugar ossos inteiros ja modelados (pecas e pivo); a pintura continua nas medidas de antes."""
    d = V(*d); eh = lambda o: o in ossos or o[:-2] in ossos; m.ossos = [(a, b, p + d) if eh(a) else (a, b, p) for a, b, p in m.ossos]
    for q in m.pecas:
        if not eh(q['osso']): continue
        if 'placa' in q: q['placa'] = q['placa'] + d; continue
        q['P'] = q['P'] + d; f = q['pinta']
        def nova(t, f=f): t.p = t.p - d; t.x, t.y, t.z = t.p[..., 0], t.p[..., 1], t.p[..., 2]; return f(t)
        q['pinta'] = nova
def olhar(t, c, normal, rx, ry, iris, bravo=.15, cilio=.5, tam=.66, pupila=.34, branco=True, dx=-.12, fino=.0025, palpebra=1., alta=1.35):
    """Olho das artes do SoulMonsters: palpebra de cima grossa com cilio, iris grande de dois tons (escuro, claro), pupila redonda e brilho.
    bravo inclina o olho (canto de dentro desce); branco=False: a iris ocupa o olho todo; palpebra < 1 corta o olho por cima (olhar confiante ou bravo)."""
    x, y, f = t.plano(c, normal); y = y - bravo * x; E = lambda x0, y0, p, q: f & (((x - x0) / p) ** 2 + ((y - y0) / q) ** 2 < 1); d = E(0, 0, rx, ry) & (y < ry * palpebra)
    t.cor(PRETO, (E(0, 0, rx + fino, ry + fino) & (y < ry * (palpebra + .26))) | (E(0, ry * .10, rx * 1.16, ry * 1.14) & (y > ry * .05) & (y < ry * (palpebra + .26))) | (f & poli(x, y, [(rx * .55, ry * min(1., palpebra + .24)), (rx * (1.15 + cilio * .6), ry * (min(.80, palpebra + .1) + cilio * .5)), (rx * 1.14, ry * .10), (rx * .85, ry * .10)])), luz=0.)
    t.cor(BRANCO if branco else iris[1], d, luz=.99); i = rx * dx if branco else 0; p, q = (rx * tam, ry * .96) if branco else (rx, ry)
    t.cor(iris[0], d & E(i, 0, p, q), luz=0.); t.cor(iris[1], d & E(i, -ry * .26, p * .82, q * .66), luz=0.); t.cor(PRETO, d & E(i, ry * .06, rx * pupila, ry * pupila * alta), luz=0.)
    t.cor(BRANCO, d & E(i + rx * .24, ry * min(.40, palpebra - .22), rx * .17, ry * .20), luz=.99)

# ------------------------------------------------------------ serpente, nos e losangos
def cobra(m, trechos, pts, dentro, pinta, n=8, dens=1.):
    """Corpo comprido em varios ossos. pts [(x,y,z,raio)]; dentro = direcao da barriga em cada ponto (vira t.u=0; costas = 1); trechos [(osso, i, j)].
    A pintura recebe t.s: 0 no primeiro ponto, 1 no ultimo."""
    P = np.array(pts, float); C = P[:, :3]; T = uni(np.gradient(C, axis=0)); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; L = L / L[-1]; th = np.linspace(0, 2 * np.pi, n + 1); An = []
    for c, tg, r, d in zip(C, T, P[:, 3], dentro): f = V(*d); f = uni(f - tg * (f @ tg)); l = np.cross(tg, f); An.append(c + r * (np.cos(th)[:, None] * f + np.sin(th)[:, None] * l))
    for k, (o, a, b) in enumerate(trechos):
        A, s = An[a:b + 1], list(L[a:b + 1])
        if k: q = An[a] + (An[a - 1] - An[a]) * .30; q = q.mean(0) + (q - q.mean(0)) * .93; A, s = [q] + A, [s[0] - (L[a] - L[a - 1]) * .3] + s
        def f(t, s0=s[0], s1=s[-1]): t.s = s0 + t.v * (s1 - s0); return pinta(t)
        m.pecas.append(dict(osso=o, P=np.array(A), n=n, pinta=f, par=False, dens=dens, tampa=False, livre=True))
def no_flor(m, osso, c, R, r, pinta, normal=(0, 0, 1), par=False, k=5):
    """No de corda em flor: gomos em volta de um miolo."""
    c, w = V(*c), uni(V(*normal)); u = uni(np.cross(V(0, 1, 0), w)); v = np.cross(w, u)
    for i in range(k): a = 2 * np.pi * i / k; bola(m, osso, c + (u * np.sin(a) + v * np.cos(a)) * R, r, pinta, par, 5)
    bola(m, osso, c + w * r * .5, r * .8, pinta, par, 5)
def losango(m, osso, c, larg, alt, fora, dentro=None, olha=(0, 0, 1), par=False, borda=.018, verso=None):
    """Pipa ou pingente de losango: larg e alt sao meias medidas; borda na cor de fora."""
    c, o = V(*c), uni(V(*olha)); u = uni(np.cross(V(0, 1, 0), o)); v = np.cross(o, u)
    def f(t): t.cor(fora, luz=.60); (t.cor(dentro, np.minimum.reduce(t.borda) > borda, luz=.62 + .2 * (t.u > .5)) if dentro is not None else None); return t.img
    m.placa(osso, [c + v * alt, c + u * larg, c - v * alt, c - u * larg], f, verso or f, tuple(o), par, livre=not par)

def anima_rasteja(m, mexe={}, extra={}, tempos={}, lado=1., cenas={}):
    """Serpente enrolada: ossos tronco (rolo, no chao), pescoco1, pescoco2, cabeca. Arma o bote para tras e estica."""
    P = lambda a, b, c, **k: {'pescoco1': a, 'pescoco2': b, 'cabeca': c, **k}
    esp = lambda f: P((3 * onda(f), 0, 3 * onda(f, 1, .2)), (-4 * onda(f, 1, -.1), 3 * onda(f, 1, .1), -4 * onda(f, 1, .1)), (3 * onda(f, 1, -.2), 5 * onda(f, 1, .3), 0))
    anda = lambda f: P((8 + 3 * onda(f, 2), 0, 11 * onda(f)), (-2, 0, -14 * onda(f, 1, -.12)), (-5, 6 * onda(f, 1, -.2), 6 * onda(f, 1, -.25)), tronco=(0, 9 * onda(f, 1, .25), 0), pos=(.03 * onda(f), 0, 0))
    Z = esp(0); arma = P((-24, 0, 0), (-20, 0, 0), (34, 0, 0), pos=(0, 0, -.05)); bote = P((44, 0, 0), (30, 0, 0), (-66, 0, 0), pos=(0, 0, .16))
    at = cena((0, Z), (.26, arma), (.36, P((-30, 0, 0), (-24, 0, 0), (44, 0, 0), pos=(0, 0, -.08))), (.44, bote, 'bate'), (.54, {**bote, 'cabeca': (-54, 0, 0), 'pescoco2': (26, 0, 0)}), (.78, P((-8, 0, 0), (-4, 0, 0), (8, 0, 0))), (1, Z))
    leva = P((-22, 8, 10 * lado), (-18, 6, 6 * lado), (-14, -10, 8 * lado), pos=(0, 0, -.06)); dobra = P((16, 0, -5), (14, 0, -4), (18, 6, -6))
    da = cena((0, Z), (.13, leva, 'bate'), (.24, {**leva, 'cabeca': (-20, -12, 10)}), (.48, dobra), (1, Z))
    def vit(f): h, g = pula(f); return P((-8 * h + 9 * g, 0, 7 * onda(f)), (-6 * h + 6 * g, 0, -9 * onda(f, 1, -.1)), (-8 * h, 0, 8 * onda(f, 1, -.2)), salto=.10 * h)
    C = P((10, 0, 66 * lado), (12, 0, 22 * lado), (0, 14 * lado, 4 * lado))
    qu = cena((0, Z), (.08, leva, 'bate'), (.24, P((12, 0, -16 * lado), (10, 0, -10 * lado), (22, 0, -10 * lado))), (.38, P((4, 0, 14 * lado), (8, 0, 8 * lado), (24, 0, 12 * lado))), (.56, C, 'cai'), (.63, {**C, 'pescoco1': (10, 0, 59 * lado)}, 'bate'), (.72, C, 'cai'), (1, C))
    return fecha(m, {**dict(espera=esp, andar=anda, ataque=at, dano=da, vitoria=vit, queda=qu), **{k: f(Z) for k, f in cenas.items()}}, mexe, extra, dict(espera=2.4, andar=1.0, ataque=1.1, dano=.9, vitoria=1.6, queda=2.0), tempos)
def lua(m, osso, dentro, fora, pinta, verso=None, olha=(0, 0, 1), par=True, dens=1.):
    """Lamina ou vela em arco: faixa entre a curva de dentro e a de fora (mesma quantidade de pontos)."""
    for a, b, c, d in zip(dentro, fora, fora[1:], dentro[1:]):
        q = [p for i, p in enumerate((a, b, c, d)) if not any(np.allclose(p, r) for r in (a, b, c, d)[:i])]; m.placa(osso, q, pinta, verso or pinta, olha, par, dens, not par)
