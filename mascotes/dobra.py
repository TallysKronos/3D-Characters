"""Linha do Dobrinco: papel dobrado, cordao de ouro com flores e fitas de ponta laranja."""
from corpos import *
from pomar import folha
NEGRO, PAPEL = rampa('1a1820', '29272f', '3b3842', '4d4955'), rampa('a48c84', 'd9c4b2', 'f6e6cf', 'fdf2e0')
LARANJA, OURO = rampa('8e3f12', 'c86016', 'ec8420', 'f6a040'), rampa('7e4410', 'bd6f14', 'e8961e', 'f7b440')
PRATA, AMBAR = rampa('6c6876', '9c98a4', 'c0bbc4'), (rampa('8a4410'), rampa('f6a51e'))
NOITE, SANGUE = rampa('181624', '262438', '34314c', '434060'), rampa('38081a', '5c0f28', '841838', 'a42a48')
papel = lambda t: t.cor(PAPEL, luz=t.luz * .62 + .34).img

def risco(t, segs, larg, r, onde=None, luz=.66, plano=False):
    """Linha pintada: distancia a segmentos 3D; plano=True mede so de frente (x, y), com |x|."""
    p = np.stack([abs(t.x), t.y], -1) if plano else t.p
    for a, b in segs:
        a, b = V(*a), V(*b)
        if plano: a, b = a[:2], b[:2]
        k = np.clip(((p - a) @ (b - a)) / ((b - a) @ (b - a)), 0, 1); d = np.linalg.norm(p - a - k[..., None] * (b - a), axis=-1); t.cor(r, (d < larg) if onde is None else (d < larg) & onde, luz=luz)
def losango(t, c, ry, rz, r, onde=True, claro=.0): t.cor(r, (abs(t.y - c[0]) / ry + abs(t.z - c[1]) / rz < 1) & onde, luz=t.luz * .62 + .34 + claro)
def dentes(t, k=3): return abs((t.u * k) % 1 - .5) * 2
def orelha(m, osso, creme_, dentro, fundo, vinco, larg, ponta=None, quais=(1,)):
    """creme_: contorno da face clara (a dobra laranja corre nas bordas quais); dentro: ponto da face escura junto a cabeca; fundo: aresta de tras; ponta: aba dobrada."""
    H = [*creme_, dentro]; m.placa(osso, H, liso(NEGRO), livre=True)
    def f(t): papel(t); borda(t, LARANJA, larg, quais); risco(t, [[(abs(a), b, 0) for a, b, _ in vinco]], larg * .5, LARANJA, plano=True); return t.img
    m.placa(osso, [(x, y, z + .008) for x, y, z in creme_], f, livre=True, dens=1.2)
    m.placa(osso, [fundo, *H, H[0]], liso(NEGRO), olha=(0, 0, -1), livre=True)
    if ponta: m.placa(osso, ponta, liso(LARANJA, .05), liso(LARANJA, .30), livre=True)
def flor(m, osso, c, r, normal=(0, 0, 1), par=False, petalas=0):
    """No de cordao; petalas=5 modela cada petala (so nas flores grandes, custa uns 90 triangulos)."""
    c, n = V(*c), uni(V(*normal)); f = (0, 1, 0) if abs(n[1]) < .9 else (0, 0, 1)
    if petalas:
        a = uni(V(*f) - n * (n @ V(*f))); b = np.cross(n, a)
        for k in range(petalas): d = c + (a * np.cos(2 * np.pi * k / petalas) + b * np.sin(2 * np.pi * k / petalas)) * r * .70; m.tubo(osso, [(*(d - n * r * .25), r * .44, r * .44), (*(d + n * r * .22), r * .36, r * .36)], liso(OURO, .06 if k % 2 else -.06), 5, f, par, livre=not par)
        m.tubo(osso, [(*(c - n * r * .2), r * .40, r * .40), (*(c + n * r * .42), r * .26, r * .26)], liso(OURO, -.34), 5, f, par, livre=not par); return
    m.tubo(osso, [(*(c - n * r * .3), r * .8, r * .8), (*(c + n * r * .1), r, r), (*(c + n * r * .55), r * .45, r * .45)], lambda t: t.sombra(abs((t.u * 3) % 1 - .5) < .10, .4).cor(OURO, luz=t.luz * .5 + .42).img, 6, f, par, livre=not par)
def cordao(m, osso, pts, r, par=False): m.tubo(osso, [(*p, r, r) for p in pts], liso(OURO, .12), 4, (1, .01, .02), par, tampa=False, livre=not par)
def rede(m, osso, segs, r, passo=.055):
    """Cordao de verdade assentado no peito: cada trecho (x, y) e projetado de frente nas pecas do osso ja criadas."""
    T = []
    for q in m.pecas:
        if q['osso'] != osso or 'placa' in q: continue
        P = q['P']; a, b, c, d = P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]; T += [np.stack([a, b, c], -2).reshape(-1, 3, 3), np.stack([a, c, d], -2).reshape(-1, 3, 3)]
        if q['tampa']: T += [np.stack([np.broadcast_to(R[:-1].mean(0), R[1:].shape), R[:-1], R[1:]], -2) for R in (P[0], P[-1])]
    T = np.concatenate(T)
    def z(x, y):
        a, u, v = T[:, 0], T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]; D = u[:, 0] * v[:, 1] - u[:, 1] * v[:, 0]; ok = abs(D) > 1e-9; D = np.where(ok, D, 1); X, Y = x - a[:, 0], y - a[:, 1]
        i, j = (X * v[:, 1] - Y * v[:, 0]) / D, (u[:, 0] * Y - u[:, 1] * X) / D; k = ok & (i > -.01) & (j > -.01) & (i + j < 1.01)
        if not k.any(): return z(x * .97, y * .995)   # fora do contorno: encosta na beirada
        return (a[:, 2] + i * u[:, 2] + j * v[:, 2])[k].max()
    for a, b in segs:
        n = max(2, round(np.hypot(a[0] - b[0], a[1] - b[1]) / passo)) + 1; pts = [(x, y, z(x, y) + r * .5) for x, y in zip(np.linspace(a[0], b[0], n), np.linspace(a[1], b[1], n))]; cordao(m, osso, pts, r, True)
def tira(m, o1, o2, a, b, c, larg, u=(0, 1, 0), corte=.45):
    """Fita de papel: a = no, b = meio, c = ponta; a ponta e cortada em diagonal e pintada de laranja."""
    a, b, c, u = V(*a), V(*b), V(*c), V(*u) * larg; e = c - b; L = e @ e
    def f(t): papel(t); s = ((t.p - b) @ e) / L - .55 * ((t.p - b) @ u) / (u @ u) * .4; t.cor(LARANJA, s > corte, luz=t.luz * .5 + .38); t.sombra(s < -.4, .2); return t.img
    m.placa(o1, [a, b + u, b - u * .8], f, f, livre=True); m.placa(o2, [b - u * .8, b + u, c + u * .75, c - u * .9 + e * .16], f, f, livre=True)
def bochecha(m, pts, normal=(.62, 0, .78)): folha(m, 'cabeca', pts, .30, normal, papel, True)
def patinha(m, osso, x, tras, frente, larg, alt, base, unha=None, lado=None):
    """Pata de cachorro com dedos riscados; unha = cor da ponta dos dedos."""
    def f(t):
        t.cor(base, luz=t.luz * .62 + .32)
        if unha is not None: t.cor(unha, (t.z > frente - .035) & (t.y < alt * .75))
        c = abs(abs(t.x) - x); t.cor(NEGRO, (abs(c - larg * .36) < larg * .055) & (t.z > frente - (frente - tras) * .32) & (t.y > alt * .30), luz=.1 if unha is None else .5); return t.img
    s = 1 if lado != 'D' else -1; z = lambda k: tras + (frente - tras) * k; q = s * x
    m.tubo(osso if lado is None else f'{osso}_{lado}', [(q, alt * .55, tras, larg * .72, alt * .5), (q, alt * .62, z(.4), larg * .95, alt * .62), (q, alt * .50, z(.85), larg, alt * .50), (q, alt * .36, frente, larg * .78, alt * .30)], f, 8, (0, 1, 0), par=lado is None, livre=lado is not None, dens=1.2)
def segura(m, lado, osso, D, cima, frente, rumo):
    """Braco e arma: rumo = para onde a arma aponta, visto do tronco; D = rumo dela em repouso."""
    b = aponta(m, lado, cima, frente); s = '_' + lado; w = qmul(qmul(b['braco' + s], b['antebraco' + s]), b['mao' + s]); return {**b, osso: qmul(inv(w), vira(uni(V(*D)), uni(V(*rumo))))}
