"""O que os mons compartilham: tintas, olho, garras, cauda e animacoes por tipo de corpo."""
import numpy as np
from lowpoly import V, chaves, matriz, qmul, quat, rampa, uni, vira
from anima import Pernas, cena, passada, pes, pisa, roda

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

def proporcao(m, k, puxa={}):
    """Muda a proporcao sem remodelar: k = {osso: (x, y, z) ou numero} em volta da junta, e os ossos filhos acompanham.
    puxa = {osso: deslocamento da junta}: a perna ou o braco do pai se inclina ate la. O tronco afina ate a largura do quadril.
    Chame depois de modelar e antes de animar. A pintura nao muda e a altura total fica a mesma."""
    base = lambda o: o[:-2] if o[-2:] in ('_E', '_D') else o; de = lambda d, o, v: d.get(o, d.get(base(o), v)); lado = lambda o: V(-1, 1, 1) if o.endswith('_D') else V(1, 1, 1)
    K = {o: V(1, 1, 1) * np.array(de(k, o, 1.), float) for o, _, _ in m.ossos}; velho = {o: V(*p) for o, _, p in m.ossos}; novo = {}; puxao = {o: V(*de(puxa, o, (0, 0, 0))) * lado(o) for o in velho}; filhos = {}
    y0, y1 = velho['tronco'][1], velho['braco_E'][1] if 'braco_E' in velho else velho['cabeca'][1]
    def leva(o, P):
        kk = np.broadcast_to(K[o], P.shape).copy()
        if o == 'tronco': f = np.clip((P[..., 1] - y0) / (y1 - y0 + 1e-9), 0, 1); kk[..., 0] = K['quadril'][0] * (1 - f) + K[o][0] * f
        R = novo[o] + kk * (P - velho[o])
        if base(o) not in ('quadril', 'tronco', 'cabeca'):
            for c in filhos.get(o, []): d = velho[c] - velho[o]; R = R + puxao[c] * np.clip(((P - velho[o]) @ d) / (d @ d + 1e-9), 0, 1)[..., None]
        return R
    for o, pai, p in m.ossos: filhos.setdefault(pai, []).append(o)
    for o, pai, p in m.ossos: novo[o] = V(*p) if pai is None else novo[pai] + (K[pai] * (velho[o] - velho[pai]) if pai != 'tronco' else leva(pai, velho[o][None])[0] - novo[pai]) + puxao[o]
    pts = lambda q: np.array(q['placa'] if 'placa' in q else q['carta'] if 'carta' in q else q['P'], float).reshape(-1, 3); topo = max(pts(q)[:, 1].max() for q in m.pecas)
    for q in m.pecas:
        if 'carta' in q:                                                    # pele: cada ponto segue seus ossos, com os mesmos pesos
            A = q['carta0'] = q['carta']; q['carta'] = sum(q['W'][..., i, None] * np.stack([leva(m.ossos[j][0], p) for j, p in zip(q['J'][..., i].ravel(), A.reshape(-1, 3))]).reshape(A.shape) for i in range(3)); continue
        o = q['osso'] if q['osso'] in velho else q['osso'] + '_E'; c = 'placa' if 'placa' in q else 'P'
        if c == 'P': q.setdefault('P0', q['P'])
        q[c] = leva(o, np.array(q[c], float))
    chao = min(pts(q)[:, 1].min() for q in m.pecas if 'carta' in q or base(q['osso']) == 'pe'); g = topo / (max(pts(q)[:, 1].max() for q in m.pecas) - chao)
    for q in m.pecas: c = 'placa' if 'placa' in q else 'carta' if 'carta' in q else 'P'; q[c] = (q[c] - V(0, chao, 0)) * g
    m.ossos = [(o, pai, (novo[o] - V(0, chao, 0)) * g) for o, pai, _ in m.ossos]; return lambda p, o='tronco': (leva(o, V(*p)[None])[0] - V(0, chao, 0)) * g

def aponta(m, lado, cima, frente, mao=None):
    """Direcoes de braco, antebraco e mao em relacao ao tronco; x positivo = para fora."""
    p = {o[0]: o[2] for o in m.ossos}; e = 1 if lado == 'E' else -1; k = lambda v: (v[0] * e, v[1], v[2]); s = '_' + lado
    a = vira(p['antebraco' + s] - p['braco' + s], k(cima)); r2 = p['mao' + s] - p['antebraco' + s]; b = vira(r2, k(frente)); c = vira(r2, k(mao)) if mao else b
    return {'braco' + s: a, 'antebraco' + s: qmul(inv(a), b), 'mao' + s: qmul(inv(b), c)}
def rola(m, pose, lado, graus):
    """Torce o antebraco em volta dele mesmo (lamina, escudo): positivo leva o lado de fora para tras com o braco erguido e para cima com ele a frente."""
    p = {o[0]: o[2] for o in m.ossos}; s = '_' + lado; e = uni(p['mao' + s] - p['antebraco' + s]); a = np.radians(graus) * (1 if lado == 'E' else -1) / 2
    return {**pose, 'antebraco' + s: qmul(pose['antebraco' + s], (*(e * np.sin(a)), np.cos(a)))}
def mira(m, pose, lado, cima, frente, arma=None, D=None, rumo=None, gira=0):
    """Como aponta, mas com direcoes do mundo (x positivo = para fora): desconta o giro de quadril e tronco que a pose ja tem.
    arma = osso na mao, D = para onde ela aponta em repouso, rumo = para onde deve apontar, gira = graus em volta dela mesma."""
    q = inv(qmul(quat(pose.get('quadril', (0, 0, 0))), quat(pose.get('tronco', (0, 0, 0))))); e = 1 if lado == 'E' else -1; s = '_' + lado
    k = lambda v: (lambda r: (r[0] * e, r[1], r[2]))(roda(q, uni(V(v[0] * e, v[1], v[2])))); b = aponta(m, lado, k(cima), k(frente)); R = {**pose, **b}
    if arma: d = uni(V(*D)); a = np.radians(gira) / 2; w = qmul(qmul(b['braco' + s], b['antebraco' + s]), b['mao' + s]); R[arma] = qmul(qmul(inv(w), vira(d, roda(q, uni(V(*rumo))))), (*(d * np.sin(a)), np.cos(a)))
    return R
def nivela(m, osso, base=(0, 0, 0)):
    """O giro deste osso nas poses passa a valer no MUNDO, nao na mao: escudo e estandarte ficam em pe seja qual for o braco. base = giro de quem nao disser nada."""
    feito = []; pai = {o[0]: o[1] for o in m.ossos}
    def ajusta(s):
        if feito: return
        feito.append(1)
        for _, _, poses in s.anims:
            for ps in poses:
                g, o = (0, 0, 0, 1), pai[osso]
                while o: g = qmul(quat(ps.get(o, (0, 0, 0))), g); o = pai[o]
                ps[osso] = qmul(inv(g), quat(ps.get(osso, base)))
    m.depois = getattr(m, 'depois', []) + [ajusta]
def onde(m, pn, pose, osso):
    """(lugar, giro) de um osso no mundo, com os pes ja resolvidos."""
    ps = pn.resolve(pose); cam = [osso]; pai = {o[0]: o[1] for o in m.ossos}; p = {o[0]: o[2] for o in m.ossos}
    while pai[cam[-1]]: cam.append(pai[cam[-1]])
    T, G = None, None
    for o in cam[::-1]:
        q = quat(ps.get(o, (0, 0, 0)))
        if G is None: T, G = p[o] + V(*ps.get('pos', (0, 0, 0))), q
        else: T = T + roda(G, p[o] - p[pai[o]]); G = qmul(G, q)
    return T, G
def dois(m, cima, frente, mao=None): return {**aponta(m, 'E', cima, frente, mao), **aponta(m, 'D', cima, frente, mao)}

# ------------------------------------------------------------ animacoes
# Cada animacao e uma cena com ritmo (anima.py): antecipa, acelera, bate, assenta. Os pes ficam plantados com '@'.
MOLA = {'cauda': (2.6, .32, 34), 'orelha': (4.2, .30, 24), 'capa': (2.2, .40, 26), 'fita': (2.4, .28, 40), 'lenco': (2.4, .28, 40), 'crista': (4.5, .30, 20), 'broto': (4., .25, 24), 'casaco': (2.6, .4, 20), 'saia': (2.8, .4, 18), 'manga': (3., .35, 20), 'pipa': (3.4, .30, 12), 'vela': (4., .3, 14)}
def fecha(m, A, mexe, extra, t, tempos, pernas=None):
    """Junta as cenas: + extra (somado), + balanco das pecas soltas, + pes no chao, e liga as molas."""
    nomes = [o[0] for o in m.ossos]; cs = [n for n in nomes if n.startswith('cauda') and n[5:].isdigit()]; J = {}
    for o, v in {**{c: (2, 6 + 3 * i, 0) for i, c in enumerate(cs)}, **mexe}.items():
        if o in nomes: J[o] = v
        else: J[o + '_E'] = v; J[o + '_D'] = (v[0], -v[1], -v[2])
    ordem = {o: i for i, o in enumerate(J)}
    def com(n, k, forca):
        def f(t):
            ps = dict(A[n](t)); g = extra.get(n, {})
            for o, v in (g(t) if callable(g) else g).items():
                if o.split('_')[0] in ('coxa', 'canela', 'pe') and pernas and '@b' not in pernas.c: ps.pop('@' + o[-1], None)      # o extra manda nessa perna
                ps[o] = qmul(quat(ps.get(o, (0, 0, 0))), quat(v))
            for o, v in J.items():
                at = -.10 - .07 * (int(o[5:]) if o in cs else 1 + ordem[o] % 3); w = forca(t) * S(t, k, at); ps[o] = qmul(quat(ps.get(o, (0, 0, 0))), quat(tuple(x * w for x in v)))
            if pernas: ps = pernas.resolve(ps)
            return {o: v for o, v in ps.items() if o in nomes or o in ('pos', 'salto')}
        return f
    um = lambda t: 1.; fim = lambda t: float(np.sin(np.pi * min(1, t)))
    for n, k, w in (('espera', 1, um), ('andar', 2, um), ('ataque', 1, fim), ('dano', 1, fim), ('vitoria', 2, um), ('queda', 1, fim)): m.anim(n, {**t, **tempos}[n], com(n, k, w))
    m.molas = {o: v for o in nomes for p, v in MOLA.items() if o.startswith(p) and o not in m.pendura}; return A

def pula(f, k=2):
    """Pulinhos em laco: (altura 0..1, agacho 0..1). Agacha, salta, amortece."""
    x = (f * k) % 1; ar = np.clip((x - .30) / .52, 0, 1); return float(4 * ar * (1 - ar)), float(np.exp(-((x - .20) / .10) ** 2) + .8 * np.exp(-((x - .90) / .07) ** 2) + np.exp(-((x + .10) / .10) ** 2) * .0)

def anima_bipede(m, repouso=((.30, -.95, .10), (.15, -.90, .40)), golpe='garra', queda='frente', passo=26, pesado=0., mexe={}, extra={}, tempos={}, troca={}, chute=88, cenas={}):
    """golpe: garra, soco, chute, pesado. queda: frente, costas, joelho. extra: {animacao: pose somada por cima}."""
    B = dois(m, *repouso); q = pesado; cs = [o[0] for o in m.ossos if o[0].startswith('cauda') and o[0][5:].isdigit()]; pn = Pernas(m); no = pes()
    sob = lambda x, y: {c: (x if i == 0 else y, 0, 0) for i, c in enumerate(cs)}; c0, f0 = repouso
    def espera(f):
        a, b = S(f), S(f, 1, -.12); R = {}
        for l in 'ED': R |= aponta(m, l, (c0[0] + .04 * b, c0[1], c0[2]), (f0[0] + .05 * b, f0[1] + .05 * S(f, 1, -.2), f0[2]))
        return {**R, **no, 'baixa': .05 - .035 * a, 'tronco': (2.2 * a + 4 * q, 0, 0), 'cabeca': (-2 * b - 4 * q, 3 * S(f, 1, .3), 0)}
    comp = np.sin(np.radians(passo)) * 1.9
    def andar(f):
        a = S(f, 1, .25); R = {}                                            # a > 0: perna E na frente
        for l, s in (('E', a), ('D', -a)): R |= aponta(m, l, (c0[0], c0[1], c0[2] - .75 * s), (f0[0], f0[1], f0[2] - .55 * s + .15))
        return {**R, **pes(passada(f, comp, .24 - .06 * q), passada(f + .5, comp, .24 - .06 * q)), 'baixa': .13 + .05 * S(f, 2, .15), 'quadril': (0, -7 * a, (3 + 3 * q) * S(f)), 'tronco': (6 + 6 * q, 14 * a, -(3 + 2 * q) * S(f)), 'cabeca': (-5 - 5 * q + 2 * S(f, 2, .1), -6 * a, 0)}
    Z = espera(0)
    if golpe in ('garra', 'soco', 'pesado'):
        fim = (-.35, -.10, 1.) if golpe != 'pesado' else (-.25, -.75, .9); av = .13 - .05 * q
        arma = {**pes((.1, 0, .12, 0), (.15, 0, -.45, 12)), **aponta(m, 'D', (.75, .55, -.35), (.25, .95, -.15)), **aponta(m, 'E', (.4, -.5, .7), (-.3, .1, .95)), 'baixa': .26, 'leva': -.04, 'quadril': (0, -16, 0), 'tronco': (-8, -30, 0), 'cabeca': (4, 40, 0)}
        meio = {**arma, **pes((.1, .16, .45, -14), (.15, 0, -.40, 20)), 'baixa': .10, 'leva': av * .5}
        bate = {**pes((.1, 0, .50, 0), (.15, 0, -.60, 34)), **aponta(m, 'D', (-.05, -.15, 1.), fim), **aponta(m, 'E', (.55, -.6, -.6), (.2, -.8, .3)), 'baixa': .30 + .1 * q, 'leva': av, 'quadril': (4, 16, 0), 'tronco': (20 + 14 * q, 30, 0), 'cabeca': (-18 - 8 * q, -38, 0)}
        segue = {**bate, **aponta(m, 'D', (-.25, -.45, .9), (-.7, -.45, .6)), 'baixa': .34 + .1 * q, 'tronco': (24 + 14 * q, 38, 0)}
        ataque = cena((0, Z), (.24, arma), (.34, {**arma, 'baixa': .30, 'tronco': (-11, -35, 0)}), (.40, meio, 'cai'), (.46, bate, 'bate'), (.62, segue, 'bate'), (.84, {**Z, 'baixa': .12, 'leva': av * .3, **pes((0, .05, .2, 0), (0, 0, -.1, 6))}), (1, Z))
    else:
        apoia = lambda dz=0., alto=0., p=0: {'@E': (0, alto, dz, p, 1)}
        arma = {**dois(m, (.7, -.3, .5), (-.1, .6, .8)), **apoia(), 'baixa': .16, 'leva': -.02, 'quadril': (0, -28, 0), 'tronco': (8, -20, 0), 'cabeca': (-4, 40, 0), 'coxa_D': (-62, 0, 0), 'canela_D': (98, 0, 0), 'pe_D': (10, 0, 0)}
        bate = {**aponta(m, 'E', (.9, -.1, .1), (.8, .3, .3)), **aponta(m, 'D', (.8, -.4, -.4), (.7, -.3, .4)), **apoia(0, 0, 10), 'quadril': (-22, 24, 0), 'tronco': (-16, 6, 0), 'cabeca': (30, -24, 0), 'coxa_D': (-chute, 0, 0), 'canela_D': (3, 0, 0), 'pe_D': (-20, 0, 0), 'leva': .06, 'baixa': .02}
        ataque = cena((0, Z), (.12, {**Z, 'baixa': .24, 'tronco': (10, 0, 0)}), (.30, arma), (.37, {**arma, 'coxa_D': (-72, 0, 0), 'canela_D': (108, 0, 0), 'tronco': (12, -26, 0)}), (.46, bate, 'bate'), (.60, {**bate, 'coxa_D': (-chute + 6, 0, 0)}), (.76, {**arma, 'quadril': (0, 0, 0), 'tronco': (4, 0, 0), 'cabeca': (0, 0, 0), 'coxa_D': (-44, 0, 0), 'canela_D': (60, 0, 0), 'leva': .03}), (.88, {**Z, 'baixa': .20}), (1, Z))
    leva = {**dois(m, (.8, -.3, .5), (.5, .1, .8)), **pes((0, 0, 0, 0), (0, .10, -.30, 14)), 'baixa': .10, 'leva': -.07, 'quadril': (-6, 8, 0), 'tronco': (-22, 10, 5), 'cabeca': (-22, -10, 8)}
    dobra = {**dois(m, (.5, -.75, .4), (-.2, -.5, .85)), **pes((0, 0, .05, 0), (0, 0, -.40, 16)), 'baixa': .32, 'leva': -.09, 'tronco': (24, 0, -3), 'cabeca': (16, 4, -5)}
    dano = cena((0, Z), (.13, leva, 'bate'), (.22, {**leva, 'tronco': (-25, 12, 6), 'cabeca': (-26, -12, 9)}), (.44, dobra), (.60, {**dobra, 'baixa': .28, 'tronco': (20, 0, -2), 'cabeca': (10, 0, -3)}), (1, Z))
    def vitoria(f):
        h, g = pula(f); a = S(f, 2, -.1); w = 1 - h * .5
        return {**dois(m, (.85, .45 + .22 * h - .75 * g, .2), (.35, .95 - .3 * g, .15 + .12 * a)), 'salto': (.13 - .09 * q) * h * pn.H, 'baixa': .05 + (.30 + .06 * q) * g, **pes((.06, 0, 0, 24 * h), (.06, 0, 0, 24 * h)), 'tronco': (-7 * h + 9 * g, 0, 0), 'cabeca': (-14 * h - 4, 0, 6 * S(f))}
    rec = {**dois(m, (.75, -.35, .5), (.5, .1, .8)), **pes((0, 0, .05, 0), (0, .06, -.25, 12)), 'baixa': .08, 'leva': -.04, 'tronco': (-20, 10, 4), 'cabeca': (-22, -8, 6)}
    tonto = {**dois(m, (.35, -.92, .1), (.1, -.95, .25)), **pes((0, 0, .05, 0), (0, 0, -.35, 10)), 'baixa': .26, 'leva': -.04, 'tronco': (14, -4, -7), 'cabeca': (22, 0, -10)}
    if queda == 'frente':                                                   # joga a cabeca, cai de joelhos, tomba de cara
        joe = {**dois(m, (.30, -.95, .05), (.10, -.97, .15)), 'leva': -.02, 'quadril': (0, 0, 0), 'tronco': (12, 0, 4), 'cabeca': (28, 0, 6), **par('coxa', 4, 0, 5), **par('canela', 88), **par('pe', 48), **sob(20, 5)}
        C = {**aponta(m, 'E', (.95, .10, .25), (.10, .97, .15)), **aponta(m, 'D', (.45, -.88, .12), (.25, -.95, .10)), 'leva': .06, 'quadril': (84, 0, 0), 'tronco': (3, 0, 5), 'cabeca': (-8, 46, 8), 'coxa_E': (-9, 0, 14), 'canela_E': (16, 0, 0), 'coxa_D': (-3, 0, -9), 'canela_D': (3, 0, 0), **par('pe', 62), **sob(-50, -14)}
        quica = {**C, 'quadril': (80, 0, 0), 'cabeca': (-16, 40, 8), 'canela_E': (44, 0, 0), 'canela_D': (30, 0, 0), 'salto': .02 * pn.H}
        cai = cena((0, Z), (.08, rec, 'bate'), (.20, tonto), (.33, joe, 'cai'), (.41, {**joe, 'tronco': (4, 0, 2), 'cabeca': (14, 0, 4), 'quadril': (6, 0, 0)}), (.56, C, 'cai'), (.63, quica, 'bate'), (.71, C, 'cai'), (1, C))
    elif queda == 'costas':                                                 # tropeca para tras, senta, deita
        senta = {**dois(m, (.65, -.55, -.45), (.35, -.90, -.10)), 'leva': -.10, 'quadril': (-24, 0, 0), 'tronco': (16, 0, 0), 'cabeca': (22, 0, 0), **par('coxa', -66, 0, 12), **par('canela', 22), **par('pe', -10), **sob(30, 10)}
        C = {**aponta(m, 'E', (.92, .15, -.30), (.75, .60, -.10)), **aponta(m, 'D', (.95, -.30, -.25), (.85, -.35, .25)), 'leva': -.16, 'quadril': (-84, 0, 0), 'tronco': (-3, 0, 3), 'cabeca': (4, 32, 6), 'coxa_E': (-34, 0, 18), 'canela_E': (62, 0, 0), 'coxa_D': (-6, 0, -16), 'canela_D': (12, 0, 0), **par('pe', 10), **sob(62, 14)}
        quica = {**C, 'quadril': (-78, 0, 0), 'cabeca': (16, 24, 6), 'coxa_E': (-60, 0, 18), 'coxa_D': (-44, 0, -16), 'canela_D': (30, 0, 0), 'salto': .02 * pn.H}
        cai = cena((0, Z), (.08, rec, 'bate'), (.18, {**rec, **pes((0, .08, -.35, 8), (0, 0, -.25, 0)), 'leva': -.08, 'baixa': .2}), (.32, senta, 'cai'), (.40, {**senta, 'tronco': (6, 0, 0), 'cabeca': (6, 0, 0)}), (.54, C, 'cai'), (.61, quica, 'bate'), (.71, C, 'cai'), (1, C))
    else:                                                                   # cede um joelho, apoia a mao e baixa a cabeca
        C = {**aponta(m, 'E', (.35, -.75, .55), (-.2, -.75, .6)), **aponta(m, 'D', (.35, -.90, .30), (.05, -.98, .25)), 'tronco': (26, 0, 0), 'cabeca': (26, 0, 0), 'coxa_E': (-98, 0, 6), 'canela_E': (122, 0, 0), 'pe_E': (-24, 0, 0), 'coxa_D': (2, 0, -5), 'canela_D': (86, 0, 0), 'pe_D': (36, 0, 0), **sob(24, 8)}
        fundo = {**C, 'tronco': (36, 0, -3), 'cabeca': (36, 0, -4)}
        cai = cena((0, Z), (.09, rec, 'bate'), (.26, tonto), (.42, {**C, 'tronco': (30, 0, 0), 'cabeca': (6, 0, 0)}, 'cai'), (.50, fundo, 'bate'), (.64, C), (.82, {**C, 'tronco': (29, 0, 0), 'cabeca': (30, 0, 0)}), (1, C))
    A = {**dict(espera=espera, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=cai), **{n: g(Z, pn) for n, g in cenas.items()}}      # cenas: {animacao: funcao(pose inicial, pernas) -> cena} substitui a cena pronta
    for n, g in troca.items(): A[n] = (lambda f, g: lambda x: {**f(x), **g(x)})(A[n], g)
    return fecha(m, A, mexe, extra, dict(espera=2.4, andar=.9 + .35 * q, ataque=1.2, dano=.9, vitoria=1.6, queda=2.1), tempos, pn)

def anima_quadrupede(m, passo=24, mexe={}, extra={}, tempos={}, bote='garra', queda='lado', marcha='trote', deitado={}, nuca=1., rabo=0., cenas={}):
    """braco/antebraco/mao sao as patas da frente; coxa/canela/pe as de tras. bote: garra, mordida. queda: lado, barriga. marcha: trote, passo.
    nuca: quanto a cabeca abaixa (menos em quem ja a leva baixa). rabo: graus que a cauda sobe quando o corpo recua ou empina (rabiola que pende)."""
    m.quadrupede = True
    cs = [o[0] for o in m.ossos if o[0].startswith('cauda') and o[0][5:].isdigit()]; pn = Pernas(m, True); P = lambda bE=(0, 0, 0, 0), bD=None, E=(0, 0, 0, 0), D=None: {**pes(bE, bD, False), **pes(E, D)}; no = P(); rab = lambda *v: {c: v for c in cs}
    def espera(f): a = S(f); return {**no, 'pos': (.012 * pn.H * S(f, 1, .1), 0, 0), 'baixa': .05 - .035 * a, 'quadril': (-.8 * a, 0, 0), 'tronco': (1.8 * a, 0, 0), 'cabeca': (-3 * S(f, 1, -.1), 5 * S(f, 1, .3), 0)}
    comp = np.sin(np.radians(passo)) * 1.9; fase, apoio, salta = ((0, .5, .5, 0), .52, .05) if marcha == 'trote' else ((.25, .75, 0, .5), .64, 0.)      # bE bD E D
    def andar(f):
        p = [passada(f + d, comp, .26, apoio, 40) for d in fase]
        return {**P(*p), 'baixa': .13 + (.05 * S(f, 2, .1) if salta else .03 * S(f, 2)), 'quadril': (1.8 * S(f, 2, .3), 4 * S(f, 1, .25), 3 * S(f)), 'tronco': (-2 * S(f, 2, .3), -7 * S(f, 1, .25), -3 * S(f)), 'cabeca': (4 + 4 * S(f, 2, .12), 3 * S(f, 1, .25), 0)}
    Z = espera(0)
    arma = {**P((.06, 0, .10, 0), None, (.06, 0, .06, 0)), 'pos': (0, 0, -.22 * pn.L), 'baixa': .26, 'quadril': (9, 0, 0), 'tronco': (5, 0, 0), 'cabeca': (-14, 0, 0), **rab(10, 0, 0)}
    fundo = {**arma, 'pos': (0, 0, -.30 * pn.L), 'baixa': .34, 'quadril': (11, 0, 0), 'cabeca': (-18, 0, 0)}
    if bote == 'mordida':                                                   # avanca com as patas, morde e sacode
        voa = {**P((0, .26, .55, 10), (0, .18, .40, 10), (0, 0, -.35, 34)), 'baixa': .04, 'leva': .07, 'quadril': (-7, 0, 0), 'tronco': (-5, 0, 0), 'cabeca': (-28, 0, 0), **rab(-8, 0, 0)}
        bate = {**P((.08, 0, .45, 0), (.08, 0, .30, 0), (0, 0, -.35, 26)), 'pos': (0, 0, .18 * pn.L), 'baixa': .24, 'leva': .13, 'quadril': (4, 0, 0), 'tronco': (6, 0, 0), 'cabeca': (20, 0, 0)}
        sac = lambda s: {**bate, 'tronco': (6, 5 * s, 0), 'cabeca': (15, 15 * s, 13 * s)}
        ataque = cena((0, Z), (.22, arma), (.33, fundo), (.41, voa, 'cai'), (.47, bate, 'bate'), (.54, sac(1)), (.61, sac(-1)), (.68, sac(.6)), (.84, {**P((0, .10, .15, 6), (0, 0, 0, 0), (0, 0, -.1, 0)), 'baixa': .12, 'leva': .04}), (1, Z))
    else:                                                                   # bote: salta, abre as patas e crava
        ar = {'leva': .10, 'salto': .12 * pn.H, 'quadril': (-24, 0, 0), 'tronco': (-8, 0, 0), 'cabeca': (18, 0, 0), 'braco_D': (-66, 0, -6), 'antebraco_D': (-8, 0, 0), 'mao_D': (-16, 0, 0), 'braco_E': (-40, 0, 6), 'antebraco_E': (-24, 0, 0), **par('coxa', 44), **par('canela', -6), **par('pe', 34), **rab(-10, 0, 0)}
        bate = {**P((.08, 0, .20, 0), (-.05, 0, .60, 0), (.05, 0, -.10, 0)), 'baixa': .36, 'leva': .16, 'quadril': (10, 0, 0), 'tronco': (8, 12, 0), 'cabeca': (-8, -8, 0), **rab(12, 0, 0)}
        ataque = cena((0, Z), (.22, arma), (.33, fundo), (.44, ar, 'bate'), (.52, bate, 'cai'), (.62, {**bate, 'baixa': .30}), (.82, {**P((0, 0, .05, 0), (0, .10, .2, 6)), 'baixa': .12, 'leva': .06}), (1, Z))
    leva = {**P((0, .16, -.05, 10), (0, .05, .05, 6), (0, 0, .10, 0), (.1, 0, -.05, 0)), 'pos': (0, 0, -.12 * pn.L), 'baixa': .16, 'leva': -.05, 'quadril': (-9, 7, 0), 'tronco': (-7, 8, 4), 'cabeca': (-24, -14, 12), **rab(-14 * (rabo == 0), 0, 0), **({'cauda1': (rabo, 0, 0)} if rabo else {})}
    dobra = {**P((.1, 0, .05, 0), None, (.1, 0, 0, 0)), 'pos': (0, 0, -.15 * pn.L), 'baixa': .30, 'leva': -.06, 'quadril': (5, 0, 0), 'tronco': (3, 0, -3), 'cabeca': (18 * nuca, 5, -7), **rab(12, 0, 0)}
    dano = cena((0, Z), (.13, leva, 'bate'), (.22, {**leva, 'cabeca': (-28, -16, 14)}), (.42, dobra), (.54, {**dobra, 'cabeca': (12, -9, 5)}), (.64, {**dobra, 'baixa': .24, 'cabeca': (12, 6, -4)}), (1, Z))
    def vitoria(f):                                                         # empina de alegria, cai e agacha para o proximo pulo
        h, g = pula(f); k = np.sin(np.pi * min(1, h) / 2)
        return {**P((0, .34 * h, .30 * h, 30 * h), (0, .24 * h, .22 * h, 30 * h), (0, 0, -.08 * h, 22 * h)), 'salto': .10 * pn.H * h, 'baixa': .05 + .26 * g, 'quadril': (-15 * k + 5 * g, 0, 0), 'tronco': (-7 * k + 3 * g, 0, 4 * S(f)), 'cabeca': (-13 * k - 6 * g, 0, 8 * S(f)), **({'cauda1': (rabo * k, 0, 0)} if rabo else {})}
    rec = {**leva, 'leva': -.03}
    tonto = {**P((.16, 0, .10, 0), (.16, 0, -.05, 0), (.12, 0, .06, 0)), 'pos': (.05 * pn.H, 0, 0), 'baixa': .24, 'leva': -.03, 'quadril': (3, 0, -6), 'tronco': (3, 0, -5), 'cabeca': (24 * nuca, 0, -12), **rab(14, 0, 0)}
    cede = {**P((.10, 0, .30, 0), (.10, 0, .12, 0), (.08, 0, .10, 0)), 'pos': (-.03 * pn.H, 0, 0), 'baixa': .50, 'leva': -.02, 'quadril': (6 + 9 * nuca, 0, 7), 'tronco': (5 * nuca, 0, 5), 'cabeca': (24 * nuca - 12, 0, 9), **rab(18, 0, 0)}
    if queda == 'lado':                                                     # cambaleia, as patas da frente cedem, tomba de lado, a cabeca bate por ultimo
        C = {'quadril': (0, 0, 86), 'tronco': (0, 0, 4), 'cabeca': (14, 0, 18), 'braco_E': (4, 0, -36), 'antebraco_E': (-46, 0, 0), 'mao_E': (34, 0, 0), 'braco_D': (-30, 0, 2), 'antebraco_D': (-14, 0, 0), 'mao_D': (30, 0, 0),
             'coxa_E': (-14, 0, -30), 'canela_E': (30, 0, 0), 'pe_E': (30, 0, 0), 'coxa_D': (18, 0, 2), 'canela_D': (4, 0, 0), 'pe_D': (34, 0, 0), **rab(8, 0, 6), **deitado}
        toca = {**C, 'cabeca': (6, 0, -14), 'braco_E': (-24, 0, 14), 'coxa_E': (-20, 0, 16)}
        quica = {**C, 'quadril': (0, 0, 80), 'cabeca': (12, 0, 24), 'braco_E': (-16, 0, 8), 'coxa_E': (-12, 0, 8), 'salto': .018 * pn.H}
        cai = cena((0, Z), (.07, rec, 'bate'), (.20, tonto), (.34, cede, 'cai'), (.40, {**cede, 'baixa': .52, 'quadril': (5 + 9 * nuca, 0, 13)}), (.54, toca, 'cai'), (.60, quica, 'bate'), (.68, C, 'cai'), (1, C))
    else:                                                                   # as quatro patas abrem e a barriga bate no chao
        C = {'quadril': (0, 0, 0), 'tronco': (2, 0, 0), 'cabeca': (8, 16, 8), **par('braco', -34, 0, 62), **par('antebraco', -20), **par('mao', 10), **par('coxa', 30, 0, 58), **par('canela', 16), **par('pe', 10), **rab(12, 0, 0), **deitado}
        cai = cena((0, Z), (.07, rec, 'bate'), (.20, tonto), (.36, {**cede, 'cabeca': (-10, 0, 6)}, 'cai'), (.50, {**C, 'cabeca': (-14, 0, 0)}, 'cai'), (.57, {**C, 'cabeca': (12, 10, 4), 'salto': .02 * pn.H}, 'bate'), (.66, C, 'cai'), (1, C))
    return fecha(m, {**dict(espera=espera, andar=andar, ataque=ataque, dano=dano, vitoria=vitoria, queda=cai), **{n: g(Z, pn, P) for n, g in cenas.items()}}, mexe, extra, dict(espera=2.4, andar=.8, ataque=1.2, dano=.9, vitoria=1.4, queda=2.0), tempos, pn)
