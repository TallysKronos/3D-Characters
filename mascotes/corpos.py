"""O que os mons compartilham: tintas, olho, garras, cauda e animacoes por tipo de corpo."""
import numpy as np
from lowpoly import V, chaves, matriz, qmul, quat, rampa, uni, vira

CREME = rampa('86685a', 'b3927a', 'd6b996', 'efdcba', 'fbf0d8'); PRETO, BRANCO = rampa('0e0b1a'), rampa('ffffff')
S = lambda f, k=1, d=0: float(np.sin(2 * np.pi * (f * k + d)))
par = lambda o, x, y=0, z=0: {o + '_E': (x, y, z), o + '_D': (x, -y, -z)}
inv = lambda q: (-q[0], -q[1], -q[2], q[3])

# ------------------------------------------------------------ tinta
def liso(r, claro=0): return lambda t: t.cor(r, luz=t.luz + claro).img
def creme(t): return t.cor(CREME, luz=.42 + .52 * t.luz).img
def listras(a, b, k, larg=.5, claro=0):
    """Aneis de duas cores ao longo da peca."""
    def f(t): t.cor(a, luz=t.luz + claro); t.cor(b, (t.v * k) % 1 < larg, luz=t.luz + claro); return t.img
    return f
def olho(t, c, normal, rx, ry, iris, giro=0., bravo=.35, branco=True):
    """iris = (escuro, claro). bravo = inclinacao e peso da palpebra de cima."""
    a, b, f = t.plano(c, normal); k, s = np.cos(giro), np.sin(giro); a, b = a * k + b * s, -a * s + b * k
    e = lambda x, y, p, q: f & (((a - x) / p) ** 2 + ((b - y) / q) ** 2 < 1); pal = b < ry * .62 + bravo * a
    t.cor(PRETO, e(0, 0, rx * 1.18, ry * 1.18) & (b < ry * .80 + bravo * a)); d = e(0, 0, rx, ry) & pal; t.cor(BRANCO if branco else iris[1], d)
    ix = -rx * .30; t.cor(iris[0], d & e(ix, -ry * .05, rx * .52, ry * .80)); t.cor(iris[1], d & e(ix, -ry * .15, rx * .38, ry * .60)); t.cor(PRETO, d & e(ix, 0, rx * .20, ry * .50)); t.cor(BRANCO, d & e(ix + rx * .30, ry * .18, rx * .16, ry * .18))
def borda(t, r, larg, quais=None):
    for i, d in enumerate(t.borda):
        if quais is None or i in quais: t.cor(r, d < larg, luz=.66)

def marca_v(t, y0, h, w, r=CREME, luz=.72, grosso=.52):
    """V de pontas finas, com o bico em y0 e pontas em y0 + h, a w do centro."""
    a = abs(t.x) / w; t.cor(r, (t.u < .5) & (a < 1) & (t.y > y0 + h * a) & (t.y < y0 + h * grosso + h * (1 - grosso) * a), luz=luz)

# ------------------------------------------------------------ pecas
def garras(m, osso, itens, r, pinta=None, frente=(0, 1, 0), par=True, n=4):
    """itens: [(base, ponta)]"""
    for a, b in itens: a, b = V(*a), V(*b); m.tubo(osso, [(*a, r * .85, r * .85), (*(a * .55 + b * .45), r, r), (*b, 0, 0)], pinta or creme, n, frente, par, tampa=False)
def boia(m, osso, c, R, r, pinta, inclina=0., n=10, k=6, achata=1., vao=None):
    """Anel (boia, gola): toro feito de gomos; c = centro, inclina em graus para a frente."""
    a = np.radians(inclina); th = np.linspace(0, 2 * np.pi, n + 1) - np.pi / n if vao is None else np.linspace(np.radians(vao), 2 * np.pi - np.radians(vao), n + 1)
    for i in range(n):
        q = [V(c[0] + R * np.sin(x), c[1] - R * achata * np.cos(x) * np.sin(a), c[2] + R * achata * np.cos(x) * np.cos(a)) for x in th[i:i + 2]]
        m.tubo(osso, [(*q[0], r, r), (*q[1], r, r)], pinta[i % len(pinta)], k, (0, 1, 0), tampa=vao is not None, dens=.8, livre=True, corte=[(np.sin(x), -np.cos(x) * np.sin(a), np.cos(x) * np.cos(a)) for x in th[i:i + 2]])
def laco(m, osso, c, R, r, pinta, lado=(.7, 0, .7), alto=1.35, n=7):
    """Alca de corda: argola em pe no plano de lado."""
    c, l = V(*c), uni(V(*lado)); th = np.linspace(0, 2 * np.pi, n + 1); q = [c + l * R * np.sin(a) + V(0, R * alto * np.cos(a), 0) for a in th]
    m.tubo(osso, [(*p, r, r) for p in q], pinta, 4, tuple(np.cross(l, V(0, 1, 0))), tampa=False, livre=True)
def dedos(m, osso, itens, r, cor, garra=.6, par=True, unha=None):
    """Dedo da cor da pele com garra creme na ponta. itens: [(base, ponta)]"""
    for a, b in itens:
        a, b = V(*a), V(*b); k = a + (b - a) * garra
        m.tubo(osso, [(*a, r, r), (*k, r * .9, r * .9)], cor, 4, (0, 0, 1), par, tampa=False); m.tubo(osso, [(*(a + (b - a) * (garra - .12)), r, r), (*b, 0, 0)], unha or creme, 4, (0, 0, 1), par, tampa=False)
def fita(m, o1, o2, a, b, c, larg, pinta, cruza=.0):
    """Ponta de lenco em dois ossos: a = no, b = meio, c = ponta."""
    a, b, c = V(*a), V(*b), V(*c); u = V(0, larg, 0); k = (b + c) / 2 + V(0, larg * .35, 0)
    m.placa(o1, [a, b + u, b - u], pinta, pinta, livre=True); m.placa(o2, [b - u, b + u, k + u * .75, c, k - u * .75], pinta, pinta, livre=True)
def pe(m, x, tras, frente, larg, alt, pinta, dedos=(-1, 0, 1), garra=.028, comp=.07, cor=None, abre=.0, osso='pe', n=6):
    z = lambda k: tras + (frente - tras) * k
    m.tubo(osso, [(x, alt * .55, tras, larg * .65, alt * .45), (x + abre * .3, alt * .58, z(.35), larg * .92, alt * .58), (x + abre * .8, alt * .42, z(.85), larg, alt * .42), (x + abre, alt * .34, frente, larg * .8, alt * .28)], pinta, n, (0, 1, 0), par=True)
    esp = larg * 1.25 / max(1, len(dedos) - 1); garras(m, osso, [((x + abre + d * esp, alt * .36, z(.86)), (x + abre * 1.2 + d * esp * 1.1, .004, frente + comp - abs(d) * comp * .3)) for d in dedos], garra, liso(cor, .1) if cor is not None else None)
def gira_y(pts, graus, z0=0.):
    """Vira uma curva do plano do perfil para o lado (cauda que aparece de frente)."""
    a = np.radians(graus); return [(p[0] + (p[2] - z0) * np.sin(a), p[1], z0 + (p[2] - z0) * np.cos(a), *p[3:]) for p in pts]
def cauda(m, pts, pinta, cortes, n=6, pai='quadril', dens=1., achata=1., livre=True):
    """pts: [(x,y,z,raio)]; cortes = indices onde comeca cada osso (cauda1, cauda2...). Cada trecho sobrepoe um anel."""
    P = [V(*p) for p in pts]; T = np.gradient(np.array([p[:3] for p in P]), axis=0); cortes = list(cortes) + [len(P) - 1]
    for i, (a, b) in enumerate(zip(cortes, cortes[1:])):
        m.osso(f'cauda{i + 1}', pai if i == 0 else f'cauda{i}', P[a][:3]); g = [(*p[:3], p[3], p[3] * achata) for p in P[a:b + 1]]; tg = list(T[a:b + 1])
        if i: k = P[a] + (P[a - 1] - P[a]) * .35; g.insert(0, (*k[:3], P[a][3] * .9, P[a][3] * .9 * achata)); tg.insert(0, T[a])   # sobra por dentro: a junta nao abre ao dobrar
        m.tubo(f'cauda{i + 1}', g, pinta, n, (1, 0, 0), tampa=i == 0, dens=dens, livre=livre, tang=tg)

# ------------------------------------------------------------ esqueletos
def bipede(m, quadril, tronco, cabeca, braco, antebraco, mao, coxa, canela, pe):
    m.osso('quadril', None, quadril); m.osso('tronco', 'quadril', tronco); m.osso('cabeca', 'tronco', cabeca)
    m.osso('braco', 'tronco', braco, True); m.osso('antebraco', 'braco', antebraco, True); m.osso('mao', 'antebraco', mao, True)
    m.osso('coxa', 'quadril', coxa, True); m.osso('canela', 'coxa', canela, True); m.osso('pe', 'canela', pe, True)
def quadrupede(m, quadril, tronco, cabeca, ombro, cotovelo, mao, coxa, canela, pe):
    bipede(m, quadril, tronco, cabeca, ombro, cotovelo, mao, coxa, canela, pe)

def aponta(m, lado, cima, frente, mao=None):
    """Direcoes de braco, antebraco e mao em relacao ao tronco; x positivo = para fora."""
    p = {o[0]: o[2] for o in m.ossos}; e = 1 if lado == 'E' else -1; k = lambda v: (v[0] * e, v[1], v[2]); s = '_' + lado
    a = vira(p['antebraco' + s] - p['braco' + s], k(cima)); r2 = p['mao' + s] - p['antebraco' + s]; b = vira(r2, k(frente)); c = vira(r2, k(mao)) if mao else b
    return {'braco' + s: a, 'antebraco' + s: qmul(inv(a), b), 'mao' + s: qmul(inv(b), c)}
def dois(m, cima, frente, mao=None): return {**aponta(m, 'E', cima, frente, mao), **aponta(m, 'D', cima, frente, mao)}

# ------------------------------------------------------------ animacoes
def grava(m, A, mexe, tempos):
    """mexe: {osso: (x,y,z) graus}; balanco com atraso, somado a qualquer pose. Caudas entram sozinhas."""
    nomes = [o[0] for o in m.ossos]; cs = [n for n in nomes if n.startswith('cauda') and n[5:].isdigit()]
    mexe = {**{c: (2, 6 + 3 * i, 0) for i, c in enumerate(cs)}, **mexe}; J = {}
    for o, v in mexe.items():
        if o in nomes: J[o] = v
        else: J[o + '_E'] = v; J[o + '_D'] = (v[0], -v[1], -v[2])
    ordem = {o: i for i, o in enumerate(J)}
    def com(f0, k, forca):
        def f(t):
            ps = dict(f0(t)); ps = {o: v for o, v in ps.items() if o in nomes or o in ('pos', 'salto')}
            for o, v in J.items():
                at = -.10 - .07 * (int(o[5:]) if o in cs else 1 + ordem[o] % 3); w = forca(t) * S(t, k, at); ps[o] = qmul(quat(ps.get(o, (0, 0, 0))), quat(tuple(x * w for x in v)))
            return ps
        return f
    um = lambda t: 1.; pico = lambda t: float(np.sin(np.pi * min(1, t)) ** 2 * 2.4)
    for n, k, w in (('espera', 1, um), ('andar', 2, lambda t: 1.3), ('ataque', 2, pico), ('dano', 2, pico), ('vitoria', 2, lambda t: 1.5), ('queda', 1, lambda t: 1.5 * float(np.sin(np.pi * min(1, t))))): m.anim(n, tempos[n], com(A[n], k, w))

def anima_bipede(m, repouso=((.30, -.95, .10), (.15, -.90, .40)), golpe='garra', queda='frente', passo=26, pesado=0., mexe={}, extra={}, tempos={}, troca={}, chute=88):
    """golpe: garra, soco, chute, pesado. queda: frente, costas, joelho. extra: {animacao: pose somada por cima}."""
    B = dois(m, *repouso); q = pesado; cs = [o[0] for o in m.ossos if o[0].startswith('cauda') and o[0][5:].isdigit()]
    def espera(f): a, b = S(f), S(f, 1, -.12); return {**B, 'tronco': (2 * a + 4 * q, 0, 0), 'cabeca': (-2 * b - 4 * q, 3 * S(f, 1, .3), 0)}
    def andar(f):
        a, e, d = S(f), S(f, 1, .25), S(f, 1, .75); j = lambda x: passo * 1.4 * max(0, x); R = {}
        for l, s in (('E', a), ('D', -a)): c, fr = repouso; R |= aponta(m, l, (c[0], c[1], c[2] - .75 * s), (fr[0], fr[1], fr[2] - .55 * s + .15))
        return {**R, 'quadril': (0, 7 * a, 3 * q * S(f, 1, .25)), 'tronco': (5 + 6 * q, -12 * a, 0), 'cabeca': (-4 - 5 * q, 5 * a, 0), 'coxa_E': (-passo * a, 0, 0), 'coxa_D': (passo * a, 0, 0), 'canela_E': (j(e), 0, 0), 'canela_D': (j(d), 0, 0), 'pe_E': (.3 * passo * a, 0, 0), 'pe_D': (-.3 * passo * a, 0, 0)}
    Z = espera(0); base = {'coxa_E': (-18, 0, 4), 'canela_E': (18, 0, 0), 'coxa_D': (16, 0, -4), 'canela_D': (6, 0, 0)}
    if golpe in ('garra', 'soco', 'pesado'):
        fim = (-.35, -.10, 1.) if golpe != 'pesado' else (-.25, -.75, .9)
        arma = {**base, **aponta(m, 'D', (.75, .55, -.35), (.25, .95, -.15)), **aponta(m, 'E', (.4, -.5, .7), (-.3, .1, .95)), 'pos': (0, 0, -.05), 'tronco': (-10, -34, 0), 'cabeca': (4, 28, 0)}
        bate = {**base, 'coxa_E': (-34, 0, 4), 'canela_E': (32, 0, 0), **aponta(m, 'D', (-.05, -.15, 1.), fim), **aponta(m, 'E', (.55, -.6, -.6), (.2, -.8, .3)), 'pos': (0, 0, .16), 'tronco': (20 + 12 * q, 34, 0), 'cabeca': (-16 - 8 * q, -28, 0)}
    elif golpe == 'chute':
        arma = {**dois(m, (.7, -.3, .5), (-.1, .6, .8)), 'quadril': (0, -28, 0), 'tronco': (8, -20, 0), 'cabeca': (-4, 36, 0), 'coxa_D': (-60, 0, 0), 'canela_D': (95, 0, 0), 'pe_D': (10, 0, 0), 'coxa_E': (6, 0, 0)}
        bate = {**aponta(m, 'E', (.9, -.1, .1), (.8, .3, .3)), **aponta(m, 'D', (.8, -.4, -.4), (.7, -.3, .4)), 'quadril': (-24, 24, 0), 'tronco': (-16, 6, 0), 'cabeca': (30, -22, 0), 'coxa_D': (-chute, 0, 0), 'canela_D': (4, 0, 0), 'pe_D': (-20, 0, 0), 'coxa_E': (24, 0, 0), 'canela_E': (2, 0, 0), 'pos': (0, 0, .08)}
    ataque = chaves((0, Z), (.32, arma), (.46, bate), (.62, bate), (1, Z))
    dano = chaves((0, Z), (.2, {**dois(m, (.8, -.3, .5), (.5, .1, .8)), 'pos': (0, 0, -.10), 'tronco': (-20, 10, 4), 'cabeca': (-20, -8, 7), 'coxa_E': (-22, 0, 0), 'canela_E': (20, 0, 0), 'coxa_D': (8, 0, 0)}), (.48, {**B, 'pos': (0, 0, -.07), 'tronco': (16, 0, 0), 'cabeca': (12, 0, -4), 'coxa_E': (-16, 0, 0), 'canela_E': (24, 0, 0), 'coxa_D': (-8, 0, 0), 'canela_D': (18, 0, 0)}), (1, Z))
    def vitoria(f):
        h = max(0, S(f, 2)); a = S(f, 2, -.1); alt = m.dados['P'][:, 1].max() if getattr(m, 'dados', None) else 1.
        return {**dois(m, (.85, .45 + .1 * a, .2), (.35, .95, .15 + .1 * a)), 'salto': (.10 - .07 * q) * h, 'tronco': (-6, 0, 0), 'cabeca': (-10, 0, 6 * S(f)), 'coxa_E': (-20 * h, 0, 7), 'coxa_D': (-20 * h, 0, -7), 'canela_E': (36 * h, 0, 0), 'canela_D': (36 * h, 0, 0)}
    sob = lambda x, y: {c: (x if i == 0 else y, 0, 0) for i, c in enumerate(cs)}
    if queda == 'frente': C = {**dois(m, (.75, .65, .15), (.35, .9, .1)), 'pos': (0, 0, .05), 'quadril': (80, 0, 0), 'tronco': (4, 0, 0), 'cabeca': (-24, 20, 0), **par('coxa', 6, 0, 6), **par('pe', 55), **sob(-55, -12)}
    elif queda == 'costas': C = {**dois(m, (.9, .1, .5), (.6, .3, .7)), 'pos': (0, 0, -.12), 'quadril': (-80, 0, 0), 'tronco': (-4, 0, 0), 'cabeca': (10, 14, 0), **par('coxa', -52, 0, 14), **par('canela', 50), **sob(62, 14)}
    else: C = {**aponta(m, 'E', (.35, -.75, .55), (-.2, -.75, .6)), **aponta(m, 'D', (.35, -.90, .30), (.05, -.98, .25)), 'tronco': (26, 0, 0), 'cabeca': (24, 0, 0), 'coxa_E': (-98, 0, 6), 'canela_E': (122, 0, 0), 'pe_E': (-24, 0, 0), 'coxa_D': (2, 0, -5), 'canela_D': (86, 0, 0), 'pe_D': (36, 0, 0), **sob(24, 8)}
    cai = chaves((0, Z), (.22, {**B, 'tronco': (-14 if queda != 'costas' else 12, 0, 0), 'cabeca': (-12, 0, 0)}), (.6, C), (1, C))
    A = dict(espera=espera, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=cai)
    for n, g in troca.items(): A[n] = (lambda f, g: lambda x: {**f(x), **g(x)})(A[n], g)
    return fecha(m, A, mexe, extra, dict(espera=2.4, andar=.9 + .35 * q, ataque=1.2, dano=.9, vitoria=1.6, queda=1.8), tempos)

def fecha(m, A, mexe, extra, t, tempos):
    def soma(f, g):
        def h(x):
            r = dict(f(x))
            for o, v in (g(x) if callable(g) else g).items(): r[o] = qmul(quat(r.get(o, (0, 0, 0))), quat(v))
            return r
        return h
    for n in extra: A[n] = soma(A[n], extra[n])
    grava(m, A, mexe, {**t, **tempos}); return A

def anima_quadrupede(m, passo=24, mexe={}, extra={}, tempos={}, bote='garra'):
    """braco/antebraco/mao sao as patas da frente; coxa/canela/pe as de tras."""
    cs = [o[0] for o in m.ossos if o[0].startswith('cauda') and o[0][5:].isdigit()]
    def espera(f): a = S(f); return {'tronco': (1.2 * a, 0, 0), 'cabeca': (-3 * S(f, 1, -.1), 4 * S(f, 1, .3), 0)}
    def andar(f):
        r = {'quadril': (2 * S(f, 2), 3 * S(f), 0), 'tronco': (-2 * S(f, 2), -6 * S(f), 0), 'cabeca': (4 * S(f, 2, .1), 3 * S(f), 0)}
        for o, d in (('braco_E', 0), ('coxa_D', .06), ('braco_D', .5), ('coxa_E', .56)):
            a, j = S(f, 1, d), max(0, S(f, 1, d + .25)); lado = o[-2:]; r[o] = (-passo * a, 0, 0)
            r[('antebraco' if o[0] == 'b' else 'canela') + lado] = ((-1 if o[0] == 'b' else 1) * passo * 1.1 * j, 0, 0); r[('mao' if o[0] == 'b' else 'pe') + lado] = (.7 * passo * j, 0, 0)
        return r
    Z = espera(0)
    arma = {'pos': (0, 0, -.12), 'quadril': (8, 0, 0), 'tronco': (10, 0, 0), 'cabeca': (-16, 0, 0), **par('braco', -34), **par('antebraco', -18), **par('coxa', -26), **par('canela', 40), **par('pe', -20)}
    bate = {'pos': (0, 0, .22), 'quadril': (-30, 0, 0), 'tronco': (-10, -10, 0), 'cabeca': (22, 0, 0), 'braco_D': (-70, 0, 0), 'braco_E': (-26, 0, 0), 'antebraco_D': (-10, 0, 0), 'mao_D': (-14, 0, 0), **par('coxa', 34), **par('canela', -6), **par('pe', 2)}
    if bote == 'mordida': bate = {**bate, 'quadril': (-14, 0, 0), 'cabeca': (6, 0, 14), **par('braco', -30), **par('coxa', 26)}
    ataque = chaves((0, Z), (.32, arma), (.48, bate), (.62, bate), (1, Z))
    dano = chaves((0, Z), (.2, {'pos': (0, 0, -.12), 'quadril': (-6, 8, 0), 'tronco': (-8, 8, 0), 'cabeca': (-24, -10, 10), **par('braco', -24), **par('coxa', -14), **par('canela', 14)}), (.48, {'pos': (0, 0, -.08), 'tronco': (5, 0, 0), 'cabeca': (16, 0, -6), **par('braco', -10)}), (1, Z))
    def vitoria(f): h = max(0, S(f, 2)); return {'salto': .10 * h, 'quadril': (-12 * h, 0, 0), 'tronco': (-6 * h, 0, 0), 'cabeca': (-14, 0, 9 * S(f)), **par('braco', -30 * h), **par('antebraco', -20 * h), **par('coxa', 16 * h), **par('canela', 14 * h)}
    C = {'tronco': (0, 0, 4), 'cabeca': (14, 22, 6), **par('braco', -70, 0, 24), **par('antebraco', -8), **par('mao', -8), **par('coxa', 62, 0, 16), **par('canela', 14), **par('pe', 20), **{c: (-14, 0, 0) for c in cs}}
    cai = chaves((0, Z), (.22, {'cabeca': (-12, 0, 0), 'tronco': (-4, 0, 0)}), (.58, C), (1, C))
    return fecha(m, dict(espera=espera, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=cai), mexe, extra, dict(espera=2.4, andar=.8, ataque=1.1, dano=.9, vitoria=1.4, queda=1.6), tempos)
