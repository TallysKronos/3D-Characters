"""Pintura, olho e movimento da familia do Trovocal (1029 a 1032): sapo roxo com uma sombra, rosa de goma, creme e ouro, sempre de olho fechado.
olho_s: arco grosso pintado na folha do olho, no lugar exato em que o jogo fecha a palpebra; aberto, o olho o cobre. infla: bochecha, papo e fole que enchem. zigue: perna em sanfona que abre e fecha com o corpo."""
from truque_vivo import *
RX, RXE, RXC, NT, NTE, RS_, RSE, RSL, RSC, PT, PTE, CM, CME, CML, OU, OUE, OUC, BO, BOE, LI_, LIN, CO_, COE, COF, COB = map(c1, ('b970c6', '7b4889', 'd59ade', '5f427c', '4a3264', 'ffa9be', 'da7896', '9c4a6c', 'ffd0da', 'fbc0d2', 'd893ae', 'ffe2c6', 'e2ba9c', '8a6460', 'fcca2c', 'cf911c', 'fff0a0', '5a1420', '38101c', 'f2646c', '1c0f22', 'f97f9e', 'c4526f', '8c3552', 'ffc9d4'))
RO2, RO2E, RO2C = map(c1, ('aa79ca', '7d549c', 'cba4e0'))
ouro_s, pata_r = liso(OU, OUE, -.28, OUC, .965), None
SONO = ((255, 222, 90), (236, 150, 24), (110, 40, 20))
def brilho_(t, a, Y, c, r, giro, onde):
    """Mancha oval de brilho em medidas do desenho: c = (lado, Y), r = raios, giro em graus."""
    q = np.radians(giro); u, v = a - c[0], Y - c[1]; t.cor(BRA, onde & (((u * np.cos(q) - v * np.sin(q)) / r[0]) ** 2 + ((v * np.cos(q) + u * np.sin(q)) / r[1]) ** 2 < 1))
def melao_(gomos=9):
    def f(t):
        q = abs((t.u * gomos) % 1 - .5); w = .5 - q; k = np.sin(np.pi * np.clip(t.v, 0, 1)); t.cor(RS_); t.cor(RSE, t.n[..., 1] < -.36); t.cor(RSE, w * k < .036); t.cor(RSL, w * k < .012); t.cor(RSL, (t.v < .015) | (t.v > .985)); x, y, z = t.n[..., 0], t.n[..., 1], t.n[..., 2]; t.cor(RSC, (((x + .10) / .17) ** 2 + ((y - .84) / .07) ** 2 < 1) & (z > .1)); return t.img
    return f
def sanfona_(L, funda=.0):
    """Fole: vale escuro entre as cristas; L = lugares dos vales em t.v."""
    def f(t):
        t.cor(RS_); t.cor(RSE, t.n[..., 1] < -.40); d = np.min([abs(t.v - x) for x in L], 0); t.cor(RSE, d < .022); t.cor(RSL, d < .008); t.cor(RSE, t.v > L[-1] + .12); return t.img
    return f
def flor_(petalas=10, dentro=False):
    """Corneta: riscos entre as petalas; por dentro, dois tons mais fundos em direcao a garganta."""
    def f(t):
        w = abs((t.u * petalas + .5) % 1 - .5)
        if dentro: r = 1 - t.v; t.cor(CO_); t.cor(COE, r < .54 + .03 * np.cos(2 * np.pi * petalas * t.u)); t.cor(COF, r < .30); t.cor(BOE, r < .10); t.cor(COF, (w * np.maximum(r, .05) < .012) & (r > .12)); t.cor(BRA, ((r - .80) / .085) ** 2 + (((t.u - .80) * r) / .018) ** 2 < 1); t.cor(BRA, ((r - .82) / .05) ** 2 + (((t.u - .62) * r) / .012) ** 2 < 1)
        else: t.cor(CO_); t.cor(COE, (t.n[..., 1] < -.45) | (t.v < .34)); t.cor(COF, w * np.maximum(t.v, .2) < .010)
        return t.img
    return f
labio_ = liso(COB, c1('eea0b2'), -.6)
def aro_t(t): q = abs((t.v * 4) % 1 - .5); t.cor(OU); t.cor(OUE, (t.n[..., 1] < -.45) | (q > .44)); t.cor(OUC, t.n @ LUZ > .965); return t.img
def borla_t(t): q = abs((t.u * 7) % 1 - .5); t.cor(OU); t.cor(OUE, (q > .42) & (t.v > .25) | (t.v > .94) | (t.n[..., 0] > .75)); return t.img
def pata_t(c, e, l, corte=.60):
    """Mao e pe: uma cor, sombra embaixo e risco no vao dos dedos."""
    def f(t): t.cor(c); t.cor(e, (t.n[..., 1] < -.22) | (t.oc > corte)); t.cor(l, t.oc > corte + .22); return t.img
    return f
def pesap(m, A, PL, parte, ossos, f):
    """Pesos por lugar numa pele so: f(a, Y, z) = pesos dos ossos depois do primeiro, que leva a sobra."""
    from argila import Carta
    nm = [o[0] for o in m.ossos]; k = np.array([nm.index(o if o in nm else o + '_E') for o in ossos] + [0, 0])
    def pesos(P):
        W = [np.clip(np.asarray(w, float) * np.ones(P.shape[:-1]), 0, 1) for w in f(P[..., 0] / A.U, A.chao - P[..., 1] / A.U, P[..., 2] / A.U)]; W = np.stack([np.clip(1 - sum(W), 0, 1), *W, W[0] * 0, W[0] * 0], -1); i = np.argsort(-W, -1)[..., :3]; w = np.take_along_axis(W, i, -1); return k[i], (w / w.sum(-1, keepdims=True)).round(3)
    m.pesa_pele = {**getattr(m, 'pesa_pele', {}), parte: pesos}      # as folhas do olho usam os mesmos, para nao ficarem para tras quando a pele enche
    for q in m.pecas:
        if 'carta' not in q or not isinstance(q['pele'], Carta) or q['pele'].q['pele'] is not PL[parte]: continue
        q['J'], q['W'] = pesos(q['carta'])
mancha = lambda a, Y, z, c, r: np.exp(-(((a - c[0]) / r[0]) ** 2 + ((Y - c[1]) / r[1]) ** 2 + ((z - c[2]) / r[2]) ** 2))
def pele_em(PL, parte, c, no, h, K, n=420):
    """Leva cada ponto de c ate a pele, andando na direcao no; h = quanto procura para fora e para dentro."""
    s = np.linspace(h[0], -h[1], n); X = c[..., None, :] + no * s[:, None]; d = PL[parte].campo(X.reshape(-1, 3)).reshape(*c.shape[:-1], n); i = np.where((d < 0).any(-1), np.argmax(d < 0, -1), int(n * h[0] / sum(h))); return np.take_along_axis(X, i[..., None, None], -2)[..., 0, :]
def folha_p(m, PL, parte, osso, O, no, la, al, K, pinta, sobe=1.4, par=True, n=(9, 7), dens=4., h=(60, 90)):
    """Folha oval que acompanha a pele, sem espelho de cima para baixo: O = centro, la e al = meias medidas em metros. Na pintura t.u vai de -la a +la e t.v de +al a -al."""
    from argila import Folha
    u, v = np.meshgrid(np.linspace(-1, 1, n[0]), np.linspace(1, -1, n[1])); x, y = u * np.sqrt(1 - v * v / 2), v * np.sqrt(1 - u * u / 2); G = pele_em(PL, parte, O + x[..., None] * la + y[..., None] * al, no, (h[0] * K, h[1] * K), K); b = np.maximum(abs(u), abs(v))[..., None]; G = G + no * K * np.where(b > .99, sobe * -.5, sobe); N = np.broadcast_to(no, G.shape).copy(); T = [t for i in range(n[1] - 1) for j in range(n[0] - 1) for t in ([(i, j), (i + 1, j), (i + 1, j + 1)], [(i, j), (i + 1, j + 1), (i, j + 1)])]; T = np.array(T); r, q = T[..., 0], T[..., 1]; A = G[r, q]; f = np.cross(A[:, 1] - A[:, 0], A[:, 2] - A[:, 0]) @ no
    if f.mean() < 0: r, q = r[:, ::-1], q[:, ::-1]; A = A[:, ::-1]
    Q = np.stack([(u + 1) * np.linalg.norm(la), (v - 1) * np.linalg.norm(al)], -1); nm = [o[0] for o in m.ossos]; k = nm.index(osso if osso in nm else osso + '_E'); m.pecas.append(dict(osso=osso, carta=A, q=Q[r, q], J=np.broadcast_to(np.array([k, 0, 0]), r.shape + (3,)).copy(), W=np.broadcast_to(np.array([1., 0, 0]), r.shape + (3,)).copy(), pinta=pinta, par=par, dens=dens, livre=not par, pele=Folha(G, N, np.linspace(0, 1, n[1]), False)))
    if par and parte in getattr(m, 'pesa_pele', {}): m.pecas[-1]['J'], m.pecas[-1]['W'] = m.pesa_pele[parte](A)
def brilho_p(m, A, PL, L, parte='corpo', osso='cabeca', volta='b970c6'):
    """Manchas de brilho de um lado so: L = [((a, Y) do centro, (raio comprido, raio curto), giro, 1 frente ou -1 costas)]."""
    K = A.U
    for (a, Y), (rx, ry), g, z in L:
        no0 = V(0, 0, z); O = pele_em(PL, parte, A.p(a, Y, 0)[None], no0, (420 * K, 0), K, 1600)[0]; q = [pele_em(PL, parte, A.p(a + x, Y + y, 0)[None], no0, (420 * K, 0), K, 1600)[0] for x, y in ((9, 0), (-9, 0), (0, 9), (0, -9))]; no = uni(np.cross(q[0] - q[1], q[2] - q[3])); no = no if no[2] * z > 0 else -no; e = np.radians(g); x = V(np.cos(e), np.sin(e), 0); x = uni(x - no * (x @ no)); y = uni(np.cross(no, x))
        def pinta(t, x=x, y=y, O=O, rx=rx, ry=ry): d = np.stack([t.x, t.y, t.z], -1) - O; t.cor(c1(volta)); t.cor(BRA, ((d @ x) / (rx * K)) ** 2 + ((d @ y) / (ry * K)) ** 2 < 1); return t.img
        folha_p(m, PL, parte, osso, O, no, x * rx * 1.12 * K, y * ry * 1.16 * K, K, pinta, 1.0, False, (9, 7), 2.5)
def junta(t, a, Y, z, c, r, w=.05):
    """Contorno desenhado na pele onde outra massa (elipsoide c, r) encosta nela: a anca nas costas."""
    e = np.sqrt(((abs(a) - c[0]) / r[0]) ** 2 + ((Y - c[1]) / r[1]) ** 2 + ((z - c[2]) / r[2]) ** 2); t.cor(LIN, (e < 1 + w) & (z < c[2] + 40))
def olho_s(m, A, PL, nome, a, Y, L, H, giro=0, volta='b970c6', grosso=.036, parte='corpo', osso='cabeca', iris=SONO, malha=(9, 7), **k):
    """Olho que vive fechado: L, H = meias medidas do olho aberto. O arco pintado segue a curva da palpebra fechada (arco = 1) e engrossa para fora."""
    _, MED = olho_b(m, A, PL, nome, a, Y, L, H, giro, volta=volta, parte=parte, osso=osso, iris=iris, **k); m.pecas.pop(); O, NO, LA, AL = map(np.array, MED['olho']); kk = MED['k']      # da folha herdada so ficam as medidas: ela espelha o desenho de cima para baixo
    def pinta(t):
        d = (np.stack([abs(t.x), t.y, t.z], -1) - O) / kk; u, v = d @ LA, d @ AL; s = np.clip((u + .130) / .270, 0, 1); q = 4 * s * (1 - s); c = -.056 + .066 * s + .0668 * 1.04 * q ** 1.02; t.cor(c1(volta)); t.cor(LIN, (abs(v - c) < grosso * q ** .55 * (.42 + .75 * s)) & (s > 0) & (s < 1)); return t.img
    folha_p(m, PL, parte, osso, O, NO, LA / (LA @ LA) * .205 * kk, AL * .125 * kk, A.U, pinta, k.get('sobe', 1.4), n=malha); return pinta, MED
def caras_s(abre=1.05, pup=1.1, **k):
    """Fechado e o normal; abre no susto, na raiva e na animacao, e um olho so na piscadinha."""
    F = dict(abre=0, arco=1, bravo=0, baixo=0); N = lambda **q: {**dict(arco=1, bravo=0, baixo=0), **q}
    C = rv.caras(dict(abre=0, arco=1, bravo=0, pupila=pup, boca=0, sorriso=0), feliz=dict(F, corado=.6), animado=N(abre=abre * 1.12), bravo=N(abre=abre, bravo=.30), assustado=N(abre=abre * 1.3), triste=dict(F, lagrima=1), desconfiado=N(abre=abre, baixo=.55, olharX=.6), dormindo=dict(F), piscadinha=N(abre=abre, pisca=1.), ferido=dict(F))
    for n, c in C.items(): c.update(boca=0, sorriso=0, pupila=pup * {'assustado': .55, 'bravo': .85}.get(n, 1)); c.update(k.get(n, {}))
    return C
def infla(m, lista, base=None, **clipes):
    """Partes que enchem: lista = [(osso, (x, y, z) em metros quando cheio, atraso)], x do lado +a. clipes[nome](t) = (lado E, lado D), ou um numero so; quem nao tem par usa o primeiro."""
    pai = {o[0]: o[1] for o in m.ossos}
    def f(m):
        for n, _, P in m.anims:
            g = clipes.get(n, base)
            for i, p in enumerate(P):
                t = i / max(1, len(P) - 1)
                for o, v, at in lista:
                    x = t - at; x = x % 1 if n in ('espera', 'andar', 'vitoria') else max(0., x); q = g(x) if g else 0.; q = q if isinstance(q, tuple) else (q, q)
                    if o in pai: p['~' + o] = I_(V(*v) * q[0])
                    else: p[f'~{o}_E'], p[f'~{o}_D'] = I_(V(*v) * q[0]), I_(V(-v[0], v[1], v[2]) * q[1])
    m.depois = [*getattr(m, 'depois', []), f]
def chaves(*q):
    """(tempo, E, D) com chegada suave: valor dos dois lados."""
    f = keys(*[(c[0], (c[1], c[2] if len(c) > 2 else c[1], 0)) for c in q]); return lambda t: (float(f(t)[0]), float(f(t)[1]))
def zigue(m, ossos, pe='pe', raiz='quadril'):
    """Perna em sanfona. A base bipede leva o tornozelo ao lugar com dois ossos; aqui cada gomo do zigue-zague acha o seu lugar entre quadril e tornozelo: esticada, as dobras fecham; agachada, abrem. ossos = um por gomo."""
    p = {o[0]: V(*o[2]) for o in m.ossos}; pai = {o[0]: o[1] for o in m.ossos}
    def f(m):
        if getattr(m, 'molas', None) or getattr(m, 'zigue_ok', False): return
        m.zigue_ok = True
        for _, _, P in m.anims:
            for ps in P:
                for e in ('_E', '_D'):
                    ch = [o + e for o in ossos]; G, T = {}, {}
                    def mundo(o):
                        if o not in G:
                            q = quat(ps.get(o, (0, 0, 0)))
                            if pai[o] is None: G[o], T[o] = q, p[o] + V(*ps.get('pos', (0, 0, 0)))
                            else: a = pai[o]; mundo(a); T[o] = T[a] + gira_v(G[a], p[o] - p[a] + V(*ps.get('~' + o, (0, 0, 0)))); G[o] = qmul(G[a], q)
                        return G[o], T[o]
                    g0, _ = mundo(raiz); H = mundo(ch[0])[1]; gp, t = mundo(pe + e); R = [p[o] for o in ch] + [p[pe + e]]; r = R[-1] - R[0]; L0 = np.linalg.norm(r); r = r / L0; n = t - H; L = np.linalg.norm(n); s = [(x - R[0]) @ r for x in R]; l = [x - R[0] - r * q for x, q in zip(R, s)]; tot = sum(np.linalg.norm(b - a) for a, b in zip(R, R[1:])); Q = qmul(vira(gira_v(g0, r), n / L), g0); lo, hi = 0., 2.2
                    ponto = lambda u: [H + gira_v(Q, r * q * L / L0 + w * u) for q, w in zip(s, l)]
                    for _ in range(22): u = (lo + hi) / 2; X = ponto(u); lo, hi = (u, hi) if sum(np.linalg.norm(b - a) for a, b in zip(X, X[1:])) < tot else (lo, u)
                    ant, og = pai[ch[0]], None
                    for i, o in enumerate(ch):
                        a = pai[o]; ga, ta = (G[a], T[a]) if i == 0 else og; d = gira_v(Q, uni(R[i + 1] - R[i])); g = qmul(vira(d, uni(X[i + 1] - X[i])), Q); ps[o] = I_(qmul(inv(ga), g)); ps['~' + o] = I_(gira_v(inv(ga), X[i] - ta) - (p[o] - p[a])) if i else (0., 0., 0.); og = (g, X[i])
                        if o == pai[pe + e]: gk, tk = g, X[i]
                    ps[pe + e] = I_(qmul(inv(gk), gp)); ps[f'~{pe}{e}'] = I_(gira_v(inv(gk), t - tk) - (p[pe + e] - p[pai[pe + e]]))
    m.depois = [*getattr(m, 'depois', []), f]
def fk_(m, ps, p, pai):
    """Giro e lugar de cada osso numa pose, contando os que deslizam."""
    G, T = {}, {}
    def mundo(o):
        if o not in G:
            q = quat(ps.get(o, (0, 0, 0)))
            if pai[o] is None: G[o], T[o] = q, p[o] + V(*ps.get('pos', (0, 0, 0)))
            else: a = pai[o]; mundo(a); T[o] = T[a] + gira_v(G[a], p[o] - p[a] + V(*ps.get('~' + o, (0, 0, 0)))); G[o] = qmul(G[a], q)
        return G[o], T[o]
    return mundo
def assoalho(m, osso='base', gira=.25):
    """Barriga que encosta no chao: o fundo do corpo tem um osso so dele, que nunca desce do lugar. O corpo abaixa e a barriga amassa, em vez de empurrar as patas para cima."""
    p = {o[0]: V(*o[2]) for o in m.ossos}; pai = {o[0]: o[1] for o in m.ossos}
    def f(m):
        for _, _, P in m.anims:
            for ps in P: ps['~' + osso] = (0., 0., 0.); g, t = fk_(m, ps, p, pai)(pai[osso]); x = t + gira_v(g, p[osso] - p[pai[osso]]); y = V(x[0], max(x[1], p[osso][1]), x[2]); ps['~' + osso] = I_(gira_v(inv(g), y - t) - (p[osso] - p[pai[osso]])); ps[osso] = I_(qmul(inv(g), mistura(quat((0, 0, 0)), g, gira)))
    m.depois = [*getattr(m, 'depois', []), f]
def erguidas(m, osso='corn', livre=1.5, forca=1.15):
    """Corneta que nao mergulha no ombro: quando a cabeca baixa, ela gira para cima o tanto que passaria."""
    p = {o[0]: V(*o[2]) for o in m.ossos}; pai = {o[0]: o[1] for o in m.ossos}
    def f(m):
        if getattr(m, 'erguidas_ok', False): return
        m.erguidas_ok = True
        for _, _, P in m.anims:
            for ps in P:
                mundo = fk_(m, ps, p, pai)
                for e in ('_E', '_D'):
                    g, _ = mundo(osso + e); a = float(np.degrees(np.arcsin(np.clip(-gira_v(g, V(0, 0, 1.))[1], -1, 1)))) - livre
                    if a > 0: ps[osso + e] = I_(qmul(quat(ps.get(osso + e, (0, 0, 0))), quat((-a * forca, 0, 0))))
    m.depois = [*getattr(m, 'depois', []), f]
def murcha(Z, P, L, abre=.30, fundo=.85, cab=16, tr=7, **solta):
    """Queda de sapo sentado: recua, cambaleia, as maos escorregam para a frente e o corpo murcha no lugar. solta = pose das pecas presas no fim."""
    S_ = {k: v for k, v in solta.items()}; rec = {**P((.05, .30, -.10, 10), (.05, 0, .05, 0), (.04, 0, .06, 0)), 'pos': (0, 0, -.35 * L), 'baixa': .05, 'quadril': (-5, 4, 2), 'tronco': (-6, 5, 3), 'cabeca': (-12, -9, 7)}
    ton = {**P((.10, 0, .10, 0), None, (.08, 0, .04, 0)), 'pos': (.10 * L, 0, -.10 * L), 'baixa': .20, 'quadril': (1, 0, -4), 'tronco': (3, 0, -4), 'cabeca': (8, 0, -9)}
    fim = {**P((abre, 0, .75, 0), (abre * 1.2, 0, .60, 0), (.22, 0, -.10, 0)), 'pos': (0, 0, .10 * L), 'baixa': fundo, 'quadril': (2, 0, 2), 'tronco': (tr, 0, 3), 'cabeca': (cab, 5, 6), **S_}
    return cena((0, Z), (.09, rec, 'bate'), (.25, ton), (.40, {**fim, 'baixa': fundo * .55, 'tronco': (tr * .5, 0, -2), 'cabeca': (-6, 0, -3)}, 'cai'), (.52, {**fim, 'baixa': fundo * 1.08, 'cabeca': (cab * 1.15, 6, 7)}, 'cai'), (.60, {**fim, 'baixa': fundo * .86, 'cabeca': (cab * .7, 4, 5)}, 'bate'), (.72, fim), (1, fim))
