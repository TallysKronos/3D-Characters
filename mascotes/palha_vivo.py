"""Pintura, rosto e golpes da familia dos bois-celeiro (977 a 980): palha creme com uma sombra, ziguezague vermelho, vime dourado, celeiro escuro com graos, chifre e casco marrons, olho branco de iris vermelha."""
from chorume_vivo import *
from vivo import eixos
CR, CRE, VE, VEE, OR, ORE, CH, CHE, CHL, CA, CAE, CE, CEE, GR, GRE, BO, LG, BR = map(c1, ('f9dea8', 'dcb283', 'e23b36', 'a92428', 'f0ac36', 'b5711f', '785e53', '54403b', '9b7f70', '64504a', '382b2a', '4d3c3a', '332727', 'f7d15e', 'c18c2c', '8c3036', 'f08f90', 'fffaf2'))
VERM = dict(cores=('fffaf2', 'dcb283', '2a1a1c'), iris=((255, 92, 84), (224, 40, 48), (150, 18, 34)))
serra = lambda x: abs((x % 1) - .5) * 2
def palha_(n=0, raiz=.16, ponta=2., bicos=7, bico=.20):
    """Palha: sombra em bicos onde a camada de cima cobre, e no avesso; riscos finos entre as pontas."""
    def f(t):
        t.cor(CR); t.cor(CRE, (t.v < raiz + bico * serra(t.u * bicos)) | (t.n[..., 1] < -.62) | (t.v > ponta))
        if n: t.cor(CRE, (serra(t.u * n) < .045) & (t.v > .45))
        return t.img
    return f
def mecha_(t): x, c = np.sin(2 * np.pi * t.u), np.cos(2 * np.pi * t.u); t.cor(CR); t.cor(CRE, (c < -.1) | (x < -.72) | (t.n[..., 1] < -.55)); return t.img
def telha_(z=None, n=16, beira=.90):
    """Telhado: riscos da palha, beira em sombra e ziguezague z = (altura, abertura, grossura, bicos)."""
    def f(t):
        t.cor(CR); t.cor(CRE, (serra(t.u * n + .5) < .05) & (t.v > .55))
        if z: t.cor(VE, abs(t.v - z[0] - z[1] * (.5 - serra(t.u * z[3] + .5))) < z[2])
        t.cor(CRE, t.v > beira); return t.img
    return f
def forro_(t): t.cor(CRE); t.cor(c1('b08659'), t.v > .4); return t.img
our_, verm_ = duo(OR, ORE, -.3), duo(VE, VEE, -.3)
def borla_(t): verm_(t); t.cor(VEE, (serra(t.u * 6) < .14) & (t.v > .25)); return t.img
def lamina_(t):
    t.cor(c1('775953')); t.cor(c1('553d3c'), (t.u > .5) | (t.u < .26)); t.cor(c1('ad8078'), (abs(t.u - .26) < .022) | (abs(t.u - .74) < .022)); return t.img
def chifre_(t): t.cor(CH); t.cor(CHE, t.n[..., 1] < -.25); t.cor(CHL, (t.n[..., 1] > .62) & (t.v > .12) & (t.v < .9)); return t.img
def casco_(t): d = abs(t.u - .5); t.cor(CA); t.cor(CAE, (d < .012 + .05 * t.v) | (d > .30) | (t.n[..., 1] < -.5)); t.cor(CHL, (abs(d - .13) < .010) & (t.v > .1) & (t.v < .6)); return t.img
def grao(t, onde, k, w):
    """Monte de graos: folhinhas em fileiras desencontradas."""
    v = t.v * k; i = np.floor(v); x = (t.u * w + .5 * (i % 2)) % 1 - .5; y = v % 1; m = abs(x) / np.clip(.46 * np.sin(np.pi * np.clip(y * .9 + .08, 0, 1)), .01, 1); t.cor(GRE, onde); t.cor(GR, onde & (m < .86)); return t.img
def monte_(t): t.cor(CE); t.cor(CEE, t.v < .34); return grao(t, t.v > .50 + .035 * np.cos(2 * np.pi * 9 * t.u) + .03 * np.cos(2 * np.pi * 4 * t.u), 11, 30)
def feixe_(t, n=11):
    """Feixes de espiga pendurados: tufo, no e cacho."""
    t.cor(CE); t.cor(CEE, t.v < .26); x = ((t.u * n) % 1 - .5) * 2; y = t.v; c = np.interp(y, [.35, .42, .54, .66, .72], [.14, .40, .56, .34, .0]); q = abs(x) < c; t.cor(GR, q); t.cor(GRE, q & ((abs(x) > c - .09) | (((y * 26 + abs(x) * 1.6) % 1) < .20))); t.cor(GR, (y > .26) & (y < .34) & (abs(abs(x) - (.34 - y) * 2.6) < .06) | (y > .25) & (y < .34) & (abs(x) < .06)); t.cor(c1('d8662a'), (abs(y - .347) < .014) & (abs(x) < .17)); return grao(t, y > .82, 11, 30)
def pele_(t): t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.5) | (t.oc > .6)); return t.img
def miolo_(t): t.cor(CRE); return t.img
u1 = lambda o, f, d=1.: (o, (), f, d)
def patas(d=.8): return {**{f'pf{i + 1}': u1(o, palha_(), d) for i, o in enumerate(('braco', 'antebraco', 'mao'))}, **{f'pt{i + 1}': u1(o, palha_(), d) for i, o in enumerate(('coxa', 'canela', 'pe'))}, 'casco': u1('mao', casco_, d), 'cascot': u1('pe', casco_, d)}
def osso_perna(nome, Y, z, H):
    if nome == 'pernaf': return 'braco' if Y < H[1] else 'antebraco' if Y < H[2] else 'mao'
    if nome == 'pernat': return 'coxa' if Y < H[1] else 'canela' if Y < H[2] else 'pe'
def olhar(m, A, PL, nome, a, Y, L, H, cai=.6, longe=4.8, um=False, z1=300, sobe=.0030, iris=((255, 92, 84), (224, 40, 48), (150, 18, 34)), ergue=.3):
    """Olho branco de iris vermelha: a, Y = centro; L, H = meia largura e meia altura do olho inteiro; cai = quanto o canto de fora desce; um = so o olho esquerdo (o outro fica sob a franja)."""
    K = A.U; p = lambda *q: tuple(A.p(*q)); P = PL['cabeca']
    def frente(a, Y): Z = np.linspace(z1, -30, 700); q = np.array([p(a, Y, z) for z in Z]); return q[np.argmax(P.campo(q) < 0)]
    OC = V(*frente(a, Y)); q = [V(*frente(a + x * L, Y + y * L)) for x, y in ((.7, -.3), (-.7, .3), (0, -.45), (0, .45))]; NO = uni(np.cross(q[0] - q[1], q[2] - q[3])); NO = uni((NO if NO[2] > 0 else -NO) * V(.8, ergue, 1.2)); OC = OC + NO * max(0, max((x - OC) @ NO for x in q))
    L, H = L * K, H * K; LA, AL = eixos(NO, 0); k = H / .084; s = .135 * k / L; c = cai * .066 * k / (2 * L); f = lambda v: [round(float(x), 5) for x in v]
    def pinta(t):
        d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ LA / L, d @ AL / H; l = np.sqrt(np.clip(1 - u * u, 0, 1)); t.cor(CR)
        if not rv.LIMPA: w = (abs(v) < .86 * l) & (abs(u) < .94); t.cor(c1('2a1a1c'), abs(v) < l); t.cor(BR, w); r = np.hypot((u + .2) / .52, v); t.cor(c1('%02x%02x%02x' % tuple(iris[1])), w & (r < 1)); t.cor(c1('2a1a1c'), w & (r < .45))
        return t.img
    m.placa('cabeca', [OC + NO * sobe + LA * L * 1.34 * np.cos(g) + AL * H * 1.42 * np.sin(g) for g in np.linspace(0, 2 * np.pi, 25)[:-1]], pinta, olha=tuple(NO), par=not um, dens=5.); m.pecas[-1]['livre'] = um or m.pecas[-1].get('livre', False)
    MED = rv.medidas(nome, OC, NO, k, iris=[list(q) for q in iris], longe=longe); MED['olho'] = [f(OC - LA * .005 * k / s + AL * .010 * k), f(NO), f(LA * s), f(AL + LA * c)]; return pinta, MED
def caras(bravo=.4, abre=1.5, **mais):
    C = rv.caras(dict(abre=abre, bravo=bravo, pupila=.6, boca=0, sorriso=0), bravo=dict(bravo=1.4, abre=abre), assustado=dict(bravo=0, abre=1.9), triste=dict(bravo=.0), animado=dict(bravo=bravo * .5), **mais)
    for c in C.values(): c.update(boca=0)
    return C
def chifrada(f=1.):
    """Investida: recua e baixa os chifres, corre e joga a cabeca para cima."""
    def g(Z, pn, Pt):
        arma = {**Pt((.06, 0, .12, 0), None, (.06, 0, .08, 0)), 'pos': (0, 0, -.22 * pn.L), 'baixa': .20, 'quadril': (4, 0, 0), 'tronco': (3, 0, 0), 'cabeca': (12 * f, 0, 0)}
        corre = {**Pt((0, .16, .40, 8), (0, .06, -.10, 0), (0, 0, -.32, 22), (0, .10, .16, 6)), 'pos': (0, 0, .12 * pn.L), 'baixa': .14, 'leva': .10, 'quadril': (2, 0, 0), 'tronco': (3, 0, 0), 'cabeca': (15 * f, 0, 0)}
        bate = {**Pt((.08, 0, .34, 0), (.08, 0, .26, 0), (0, 0, -.30, 20)), 'pos': (0, 0, .26 * pn.L), 'baixa': .18, 'leva': .12, 'quadril': (-3, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (-22 * f, 0, 0)}
        return cena((0, Z), (.22, arma), (.34, {**arma, 'pos': (0, 0, -.28 * pn.L)}), (.44, corre), (.52, bate, 'bate'), (.62, {**bate, 'cabeca': (-15 * f, 8, 6)}), (.84, {**Z, 'baixa': .10}), (1, Z))
    return g
def pisao(Z, pn, Pt):
    """Empina e crava os dois cascos no chao."""
    arma = {**Pt((.06, 0, .10, 0), None, (.06, 0, .06, 0)), 'pos': (0, 0, -.12 * pn.L), 'baixa': .18, 'quadril': (4, 0, 0), 'cabeca': (10, 0, 0)}
    sobe = {'leva': .02, 'quadril': (-25, 0, 0), 'tronco': (-6, 0, 0), 'cabeca': (14, 0, 0), **par('braco', -34), **par('antebraco', 46), **par('mao', 14), **par('coxa', 22), **par('canela', 6), **par('pe', 0)}
    bate = {**Pt((.08, 0, .28, 0), (.08, 0, .28, 0), (0, 0, -.20, 12)), 'pos': (0, 0, .10 * pn.L), 'baixa': .24, 'leva': .06, 'quadril': (6, 0, 0), 'tronco': (4, 0, 0), 'cabeca': (-12, 0, 0)}
    return cena((0, Z), (.20, arma), (.38, sobe), (.46, {**sobe, 'quadril': (-28, 0, 0)}), (.55, bate, 'bate'), (.61, {**bate, 'baixa': .19}), (.68, bate), (.86, {**Z, 'baixa': .12}), (1, Z))
