"""Pintura, olho e movimento da familia do Viscoleque (1013 a 1016): gelatina verde-limao com uma sombra e brilho branco, lingua rosa, laco amarelo, vara de madeira e olho branco de iris ambar.
olho_b: olho com o branco do jogo, numa folha que segue a curva da pele. pesa e cadeia repartem os ossos pelo lugar: pano que estica, corpo que serpenteia."""
from mare_vivo import *
from ferro_vivo import reparte
VL, VLE, VLF, VLC, BR, LR, LRE, LRC, BC, BCE, AMR, AME, AMC, MA, MAE, CO, TT = map(c1, ('abe64c', '57b044', '2f7f3c', 'dcf88c', 'fbfff2', 'fa8f96', 'd8607a', 'ffc9c6', '6e2236', '4a1426', 'ffd420', 'dc9410', 'fff0a0', '74543f', '47302a', 'f6c23c', '1a1420'))
lingua_, laco_, vara_, bola_ = liso(LR, LRE, -.30, LRC, .975), liso(AMR, AME, -.30, AMC, .97), liso(MA, MAE, -.25), liso(AMR, AME, -.3, AMC, .94)
goma_ = lambda y=-.34, br=.968: liso(VL, VLE, y, BR, br)
def brilho(t, c, r, olha=1, giro=0.):
    """Mancha branca oval pela direcao da pele: c, r = centro e raios em (lado, alto) da normal; olha = 1 na frente, -1 atras."""
    x, y = abs(t.n[..., 0]) - c[0], t.n[..., 1] - c[1]; g = np.radians(giro); u, v = x * np.cos(g) + y * np.sin(g), y * np.cos(g) - x * np.sin(g); t.cor(BR, ((u / r[0]) ** 2 + (v / r[1]) ** 2 < 1) & (t.n[..., 2] * olha > .05))
def estrela(t, a, Y, c, r, onde): t.cor(BR, onde & ((abs(a - c[0]) / (r * .72)) ** .55 + (abs(Y - c[1]) / r) ** .55 < 1))
suave_ = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1))
def pesa(m, A, base, ossos, f, pele=False):
    """Pesos por lugar: f(a, Y, z) devolve um peso por osso (o primeiro leva a sobra). pele = so a pele inteirica; senao, so laminas e tubos."""
    from argila import Carta
    nm = [o[0] for o in m.ossos]; k = [nm.index(o + '_E' if o + '_E' in nm else o) for o in ossos]
    for q in m.pecas:
        if q.get('osso') != base or 'carta' not in q or isinstance(q['pele'], Carta) != pele: continue
        P = q['carta']; W = [np.asarray(w, float) for w in f(P[..., 0] / A.U, A.chao - P[..., 1] / A.U, P[..., 2] / A.U)]; W = [np.clip(1 - sum(W), 0, 1), *W]; W += [W[0] * 0] * (3 - len(W)); W = np.stack(W, -1); q['W'] = (W / W.sum(-1, keepdims=True)).round(3); q['J'] = np.broadcast_to(np.array(k + [0] * (3 - len(k))), P.shape).copy()
def cadeia(m, base, L):
    """Tira longa com qualquer numero de ossos: L = [(onde 0..1, osso)] da raiz a ponta; cada anel segue os dois vizinhos."""
    nm = [o[0] for o in m.ossos]; k = np.array([nm.index(o) for _, o in L]); T = max(-q['q'][..., 1].min() for q in m.pecas if q.get('osso') == base and 'carta' in q)
    for q in m.pecas:
        if q.get('osso') == base and 'carta' in q: x = np.interp(-q['q'][..., 1] / T, [v for v, _ in L], np.arange(len(L))); i = np.clip(x.astype(int), 0, len(L) - 2); f = suave_(x - i); q['J'] = np.stack([k[i], k[i + 1], k[i] * 0], -1); q['W'] = np.stack([1 - f, f, f * 0], -1).round(3)
AMBAR = ((255, 208, 26), (218, 142, 10), (22, 13, 8))
def olho_b(m, A, PL, nome, a, Y, L, H, giro=0, volta='abe64c', parte='cabeca', osso='cabeca', solta=(.8, .5, 1.2), sobe=1.4, longe=4.4, iris=AMBAR, folga=(1.34, 1.24), z1=340, fecha=None, dx=0.):
    """Olho branco com iris: L, H = meias medidas do branco no desenho; giro = canto de fora sobe; dx leva a abertura para dentro. A folha acompanha a pele, entao nao fica solta na beira."""
    K = A.U; campo = PL[parte].campo; pt = lambda a, Y: (lambda q: q[np.argmax(campo(q) < 0)])(np.array([A.p(a, Y, z) for z in np.linspace(z1, -30, 900)]))
    OC = V(*pt(a, Y)); q = [V(*pt(a + x * L, Y + y * H)) for x, y in ((.7, 0), (-.7, 0), (0, -.7), (0, .7))]; NO = uni(np.cross(q[0] - q[1], q[2] - q[3])); NO = uni((NO if NO[2] > 0 else -NO) * V(*solta)); LA, AL = eixos(NO, giro); print('olho', OC.round(3), NO.round(2))
    g = np.linspace(0, 2 * np.pi, 25); g[-1] = 0; R = (1., .8, .55, .3, 0.); P = []
    for r in R:
        c = OC + (np.cos(g)[:, None] * LA * L * K * folga[0] + np.sin(g)[:, None] * AL * H * K * folga[1]) * r; h = np.linspace(.35, -.45, 500) * max(L, H) * K * 2; X = c[:, None] + NO * h[None, :, None]; d = campo(X.reshape(-1, 3)).reshape(len(g), -1); i = np.argmax(d < 0, axis=1); i = np.where((d < 0).any(1), i, 218); P.append(X[np.arange(len(g)), i] + NO * K * (sobe if r < 1 else sobe * .35))
    def pinta(t):
        d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ LA / (L * K), d @ AL / (H * K); t.cor(c1(volta))
        if not rv.LIMPA: r = np.hypot(u, v); t.cor(TT, r < 1.08); t.cor(BR, r < .94); w = np.hypot((u + .23) / .50, v / .92); t.cor(TT, (w < 1) & (r < 1)); t.cor(AMR, (w < .82) & (v < -.05) & (r < .94)); t.cor(TT, np.hypot((u + .23) / .24, (v + .05) / .55) < 1); t.cor(BR, np.hypot((u + .30) / .13, (v - .42) / .20) < 1)
        return t.img
    m.pecas.append(dict(osso=osso, P=np.array(P), n=24, pinta=pinta, par=True, dens=4., tampa=False, livre=False, solido=True)); k = H * K / .084; f = lambda v: [round(float(x), 5) for x in v]; la, al = eixos(NO, giro if fecha is None else fecha)
    MED = rv.medidas(nome, OC, NO, k, iris=[list(x) for x in iris], longe=longe); MED['olho'] = [f(OC - la * (.005 + dx) * L * K / .135 + al * .0075 * k), f(NO), f(la * .135 * k / (L * K)), f(al)]; return pinta, MED
def caras_g(brabo=0., abre=1., pup=1.25, dorme=.3, triste=-.6, boca={}):
    C = rv.caras(dict(abre=abre, bravo=brabo, pupila=pup, boca=0, sorriso=0), feliz=dict(abre=abre * .8, arco=0, bravo=min(brabo, 0) - .1, baixo=.55), bravo=dict(bravo=max(brabo + .35, .8), abre=abre), assustado=dict(bravo=triste * .5, abre=abre + .35), triste=dict(bravo=triste, abre=abre * .85), animado=dict(bravo=brabo * .3, abre=abre + .18), dormindo=dict(abre=0., arco=dorme, bravo=0), piscadinha=dict(abre=abre, bravo=brabo * .5, pisca=1., arco=.8), desconfiado=dict(abre=abre * .55, bravo=.35))
    for n, c in C.items(): c.update(boca=boca.get(n, 0), pupila=pup * {'assustado': .6, 'animado': 1.15}.get(n, 1))
    return C
D_ = lambda o, x=0, y=0, z=0: {'@~' + o: (x, y, z, 0, 1)}
def par_(o, x=0, y=0, z=0): return lados(o, (x, y, z))
def dpar(o, x=0, y=0, z=0): return {'@~' + o + '_E': (x, y, z, 0, 1), '@~' + o + '_D': (-x, y, z, 0, 1)}
