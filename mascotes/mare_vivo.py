"""Pintura, olho e movimento da familia da Salicraca (1009 a 1012): casco azul de treliça dourada, sal creme com sombra lilas, tubos de bocal amarelo e olho ciano. Nenhum abre a boca na arte.
Mare: tartaruga de patas presas no chao; cada tubo tem o proprio osso e sobe pelo proprio eixo quando a agua faz pressao (pulso)."""
from fumaca_vivo import *
SA, SAE, SAF, OA, OAE, OAL, OAF, FU_, MR, MRE, AZ_, AZS, CAS, CASE, CRI, CRL, CRS, CIA, LAR, LI, LIE, NO_ = map(c1, ('fdf0e2', 'b3a1b4', '7d718f', 'ffdc34', 'd8962a', 'fff6b4', '9a5c18', '1c2540', '203156', '16203e', '4387ec', '2a57ae', '2f55c0', '223a8c', 'a9c8fa', 'dbe9fd', '6c9bea', '12e6f8', 'e98a24', '8a80a2', '5f5a86', '0e1428'))
ESP = LIE
espuma_, sal_, ouro_t, azul_, fundo_, manga_ = liso(SA, SAE, -.22), liso(SA, SAE, -.30), liso(OA, OAE, -.25, OAL, .96), liso(AZ_, AZS, -.30), liso(FU_, FU_), liso(SA, SAE, -.12)
def tubo_t(n=7, w=.17):
    """Coluna canelada: sulcos lilas que alargam embaixo do bocal e na saia."""
    def f(t): q = .5 - abs((t.u * n + .5) % 1 - .5); t.cor(SA); t.cor(SAE, (q < w * (.75 + 1.1 * abs(t.v - .5))) | (t.v > .95)); return t.img
    return f
def bocal_t(t): t.cor(OA); t.cor(OAE, (t.n[..., 1] < -.70) | (t.v < .30)); t.cor(OAL, (t.n @ LUZ > .95) & (t.v > .34)); return t.img
def tubinho_(t): t.cor(AZ_); t.cor(AZS, (t.v > .86) | (abs((t.u * 5) % 1 - .5) > .38)); return t.img
def bocalz_(t): t.cor(CRI); t.cor(CRS, t.n[..., 1] < -.2); return t.img
def casco_(t): t.cor(CAS); t.cor(CASE, t.v > .86); return t.img
def cristal_(t):
    """Cada face do cristal tem um tom so; a ponta e mais clara."""
    k = np.floor(t.u * 6) % 6; t.cor(CRI); t.cor(CRL, (k == 1) | (k == 5)); t.cor(CRS, (k == 2) | (k == 3)); a = t.v > .60; t.cor(CRL, a); t.cor(CRI, a & ((k == 2) | (k == 3))); return t.img
def nada_(corte_=None, dente=.07, n=4, manchas=0):
    """Nadadeira: azul na raiz e creme na ponta, com divisa em pontas; corte_ = None deixa tudo creme."""
    def f(t):
        s = t.n[..., 1] < -.28; t.cor(SA); t.cor(SAE, s)
        if corte_ is not None:
            z = abs((t.u * n) % 1 - .5) * 2; q = corte_ + dente * (2 * z - 1) + dente * .5 * np.cos(4 * np.pi * t.u); A_ = t.v < q; t.cor(AZ_, A_); t.cor(AZS, A_ & s)
            if manchas: c = A_ & (t.v > .20) & (t.v < q - .06) & (abs((t.u * n + .5) % 1 - .5) < .10); t.cor(SA, c)
        return t.img
    return f
def fita_c(A, cz, R, passo=36., w=6.5, rr=6.):
    """Barra creme do casco com tiras douradas e rebites."""
    def f(t):
        g = np.degrees(np.arctan2(t.x / A.U, t.z / A.U - cz)) % passo; d = lambda k: (g - k) * np.pi / 180 * R; h = np.sin(2 * np.pi * t.u) * 24; fora = np.cos(2 * np.pi * t.u) > -.2; t.cor(SA); t.cor(SAE, t.n[..., 1] < -.25); t.cor(OA, abs(d(passo / 2)) < w); t.cor(OAE, (abs(d(passo / 2)) < w) & (t.n[..., 1] < -.25))
        for k in (passo * .16, passo * .84): e = np.hypot(d(k), h - 3); t.cor(OAE, fora & (e < rr)); t.cor(OA, fora & (e < rr * .66))
        return t.img
    return f
def tubos_f(*K, z=(), **k): return {**{p + q: u1('tub' + q, f, d) for q in K for p, f, d in (('tubo', tubo_t(**k), 1.), ('bocal', bocal_t, .9), ('fundo', fundo_, .3))}, **{p + q: u1('tub' + q, f, d) for q in z for p, f, d in (('ztubo', tubinho_, .8), ('zbocal', bocalz_, .7), ('fundo', fundo_, .3))}}
MAR = ((150, 255, 255), (22, 226, 246), (10, 150, 196))
def olho_m(m, A, PL, nome, a, Y, L, H, giro=0, fecha=None, volta='4387ec', cor='1ae2f6', iris=MAR, pup=(.16, .62), solta=(.8, .5, 1.2), sobe=.005, longe=5.4, aperta=(.86, .78), parte='cabeca', oval=False, z1=340, pinta_=None):
    """Olho ciano com pupila em fenda, rente a pele. pinta_(t, u, v) troca o desenho do olho parado (olho apertado do bebe)."""
    K = A.U
    if parte in PL: pt = lambda a, Y: (lambda q: q[np.argmax(PL[parte].campo(q) < 0)])(np.array([A.p(a, Y, z) for z in np.linspace(z1, -30, 900)]))
    else: pt = lambda a, Y: bate(A, parte, a, Y, z1)[0]
    OC = V(*pt(a, Y)); q = [V(*pt(a + x * L, Y + y * H)) for x, y in ((.7, 0), (-.7, 0), (0, -.7), (0, .7))]; NO = uni(np.cross(q[0] - q[1], q[2] - q[3])); NO = uni((NO if NO[2] > 0 else -NO) * V(*solta)); OC = OC + NO * max(0, max((x - OC) @ NO for x in q)); print('olho', OC.round(3), NO.round(2)); fecha = giro if fecha is None else fecha
    base, KO, _ = amendoa(m, 'cabeca', OC + NO * .001, NO, L * K, H * K, giro, cor, volta, '0e1428', (-.02, .0012, .0022, .0032, .0040), oval); MED = rv.medidas(nome, OC, NO, KO, iris=[list(x) for x in iris], longe=longe); MED['olho'] = O = rente(m, OC, NO, L * K, H * K, giro, KO, fecha, sobe, oval); la, al = eixos(NO, giro); q = m.pecas[-1]
    def pinta(t):
        d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ la / (L * K), d @ al / (H * K)
        if pinta_: t.cor(c1(volta)); pinta_(t, u, v); return t.img
        base(t)
        if not rv.LIMPA: t.cor(c1(cor), np.maximum(abs(v) / np.maximum(1 - abs(u) ** 1.75, 1e-3), abs(u)) < .88); t.cor(NO_, np.hypot(u / pup[0], v / pup[1]) < 1)
        return t.img
    q['pinta'] = pinta; O[2], O[3] = [round(x * aperta[0], 5) for x in O[2]], [round(x * aperta[1], 5) for x in O[3]]; return pinta, MED
def linha_(a, Y, L):
    """Distancia, em pixels do desenho, ate a linha quebrada L = [(a, Y)]."""
    d = np.full(a.shape, 1e9)
    for p, q in zip(L, L[1:]): p, q = np.array(p, float), np.array(q, float); e = q - p; h = np.clip(((a - p[0]) * e[0] + (Y - p[1]) * e[1]) / (e @ e), 0, 1); d = np.minimum(d, np.hypot(a - p[0] - h * e[0], Y - p[1] - h * e[1]))
    return d
class Mare(Caranguejo):
    """tubos = {nome: (pe do tubo, bocal)} no desenho. pulso(c=.6, ...) = quanto cada tubo sobe pelo eixo; tomba(x, z) inclina todos."""
    def __init__(s, m, A, pernas, fase, H, tubos, mexe=lambda t, f: {}): s.T = {k: uni(A.p(*b) - A.p(*a)) for k, (a, b) in tubos.items()}; s.tk = list(tubos); super().__init__(m, pernas, fase, H, lambda t, f: {**{'tub' + k: (.7 * f * S(t, 1, -.06 * i), 0, .7 * f * S(t, 1, .2 - .06 * i)) for i, k in enumerate(tubos)}, **mexe(t, f)})
    def pulso(s, **v): return {'@~tub' + k: (*(s.T[k] * x), 0, 1) for k, x in v.items()}
    def todos(s, x): return s.pulso(**{k: x for k in s.tk})
    def tomba(s, x=0, z=0, so=None): return {'tub' + k: (x, 0, z) for k in (so or s.tk)}
SO = dict(abre=0, arco=6., bravo=0, baixo=0)                             # olho parado pintado na pele: o arco 6 leva a palpebra do jogo para fora do desenho
def caras_m(brabo=.3, abre=1.7, pup=.55, dorme=.2): return caras_c(brabo, abre, -.4, pup, dorme)
