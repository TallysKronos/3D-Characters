"""Pintura, olho e movimento da familia da Cotobola (985 a 988): la creme e roxa com uma sombra, fita vermelha, eixo dourado e olho ciano de pupila em pe. So a adulta tem boca aberta na arte."""
from manta_vivo import *
from chorume_vivo import dois, par, pes
from corpos import aponta
CR, CRE, RX, RXE, ML, MLE, VM, VME, OU, OUE, GA, GAE, ES = map(c1, ('fcebd2', 'c09c9e', '5d4470', '3d2c50', 'a07aa6', '785888', 'ea2c42', 'a0162e', 'f6b844', 'b9782c', '564268', '35263f', '2e2240'))
la_, roxa_, malva_, rubro_, ouro_, garra_, escuro_ = duo(CR, CRE, -.42), duo(RX, RXE), duo(ML, MLE), duo(VM, VME, -.30), duo(OU, OUE, -.30), duo(GA, GAE, -.25), duo(ES, ES)
def nuvem_(A, tag, c=CR, e=CRE, risco=.0):
    """Algodao: cada gomo tem a propria sombra embaixo; o gomo de cada ponto e o que esta mais perto da casca."""
    B = np.array(A.gomos[tag]); C = np.stack([B[:, 0], A.chao - B[:, 1], B[:, 2]], 1) * A.U; R = B[:, 3] * A.U; k = .34
    def f(t):
        P = np.stack([t.x, t.y, t.z], -1); d = P[..., None, :] - C; h = np.linalg.norm(d, axis=-1) - R; i = h.argmin(-1); n = np.take_along_axis(d, i[..., None, None], -2)[..., 0, :]; n = n / (np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9); t.cor(c); t.cor(e, (n[..., 1] < -k + .18 * n[..., 0]) | (t.n[..., 1] < -.72)); return t.img
    return f
def mecha_(c, e): return lambda t: (t.cor(c), t.cor(e, (np.cos(2 * np.pi * t.u) < -.1) | (np.sin(2 * np.pi * t.u) < -.74) | (t.n[..., 1] < -.55)), t.img)[-1]
def pelo_(n, cores, fase=0., risco=.045, raiz=.38):
    """Andar de pelo: cada mecha com a sua cor; cores(graus, 0 = em cima) devolve (cor, sombra). Sombra na raiz, onde o andar de cima cobre, e do lado de baixo."""
    def f(t):
        q = t.u * n + fase / (2 * np.pi); i = np.round(q); g = (np.abs(((i - fase / (2 * np.pi)) / n * 360 + 180) % 360 - 180)).round(); x = q - i
        for v in np.unique(g):
            c, e = cores(v); w = g == v; t.cor(c, w); t.cor(e, w & ((t.v < raiz + .22 * abs(x)) | (abs(x) > .5 - risco * 2.2) | (t.v > .93)))
        return t.img
    return f
def faixa_(c, e, n=3): return lambda t: (t.cor(c), t.cor(e, (np.abs((t.u * n) % 1 - .5) > .455) | (t.u < .05) | (t.u > .95)), t.cor(e, t.n[..., 1] < -.55), t.img)[-1]
def raios_(c, e, n=12): return lambda t: (t.cor(c), t.cor(e, (np.abs((t.u * n) % 1 - .5) > .43) | (t.v > .97)), t.img)[-1]
def roda(o, k, fundo=False): return {'la' + k: u1(o, roda_, .8), 'disco' + k: u1(o, rubro_, .8), 'eixo' + k: u1(o, ouro_, .8), **({'raio' + k: u1(o, raios_(CR, CRE), .8)} if fundo else {})}
def roda_(t): t.cor(CR); t.cor(CRE, (t.n[..., 1] < -.45) | (t.v < .12) | (t.v > .88)); return t.img
IRIS = ((120, 246, 240), (40, 206, 218), (22, 140, 176))
def fenda(m, A, tag, nome, a, Y, L, H, giro=0, fecha=None, um=False, volta='2e2240', solta=(.8, .6, 1.2), sobe=.005, longe=5.4, oval=True, PL=None, z1=320):
    """Olho ciano rente ao rosto escuro; L, H = meias medidas da iris. PL = pele (campo) no lugar da peca em grade; um = um olho so."""
    K = A.U
    if PL is None: pt = lambda a, Y: bate(A, tag, a, Y)[0]
    else:
        def pt(a, Y): Z = np.linspace(z1, -30, 900); q = np.array([A.p(a, Y, z) for z in Z]); return q[np.argmax(PL[tag].campo(q) < 0)]
    OC = V(*pt(a, Y)); q = [V(*pt(a + x * L, Y + y * H)) for x, y in ((.7, 0), (-.7, 0), (0, -.7), (0, .7))]; NO = uni(np.cross(q[0] - q[1], q[2] - q[3])); NO = uni((NO if NO[2] > 0 else -NO) * V(*solta)); OC = OC + NO * max(0, max((x - OC) @ NO for x in q)); print('olho', OC.round(3), NO.round(2)); fecha = giro if fecha is None else fecha
    pinta, KO, _ = amendoa(m, 'cabeca', OC + NO * .001, NO, L * K, H * K, giro, '28ceda', volta, '150e20', (-.02, .0012, .0022, .0032, .0040), oval); MED = rv.medidas(nome, OC, NO, KO, iris=[list(x) for x in IRIS], longe=longe); MED['olho'] = rente(m, OC, NO, L * K, H * K, giro, KO, fecha, sobe, oval)
    if um: m.pecas[-1].update(par=False, livre=True)
    return pinta, MED
def caras_n(brabo=.5, abre=1.7, boca={}):
    C = rv.caras(dict(abre=abre, bravo=brabo, pupila=.8, boca=0, sorriso=0), feliz=dict(abre=abre * .62, arco=0, bravo=-.1, baixo=.45), bravo=dict(bravo=1.15, abre=abre), assustado=dict(bravo=0, abre=2.), triste=dict(bravo=.0), animado=dict(bravo=brabo * .5), dormindo=dict(abre=.10, arco=0, bravo=0), piscadinha=dict(pisca=.9, arco=0))
    for n, c in C.items(): c.update(boca=boca.get(n, 0), pupila=.5 if n == 'assustado' else .8)
    return C
def eixo_(e, g): """Giro de g graus em volta do eixo e = (a, Y, z) do desenho."""; e = uni(V(e[0], -e[1], e[2])); s = np.sin(np.radians(g) / 2); return (*(float(x) for x in e * s), float(np.cos(np.radians(g) / 2)))
def roda_no_eixo(e, voltas, f0=0., f1=1.): return lambda t: eixo_(e, 360 * voltas * float(np.clip((t - f0) / (f1 - f0), 0, 1) ** 2 * (3 - 2 * np.clip((t - f0) / (f1 - f0), 0, 1))))
def firma(m, osso, pai):
    """O osso fica de pe: desfaz o giro do pai em todos os clipes."""
    for _, _, P in m.anims:
        for p in P: q = _q(p.get(pai, (0, 0, 0))); p[osso] = tuple(q * [-1, -1, -1, 1])
def _q(v): return np.array(quat(v), float)
def junta(m, nome, f):
    """Soma um giro a mais num clipe pronto: f(t) = {osso: giro}."""
    for n, _, P in m.anims:
        if n == nome:
            for i, p in enumerate(P):
                for o, v in f(i / (len(P) - 1)).items(): p[o] = qmul(_q(p.get(o, (0, 0, 0))), quat(v))
