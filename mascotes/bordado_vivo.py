"""Pintura da familia do Bordalume (1067 a 1070): creme de linho, vermelho de linha, vinho, ouro e agulha. O movimento mora em ave.py."""
from pao_vivo import *
from ave import Ave, S, cena, qmul, quat
LN, LNE, LNC, VM, VME, VMC, VI, VIE, FI, FIE, FIC, AM, AME, AMC, AG, AGE, AGC, OU, OUE, OUC, LX, LXE = map(c1, ('fde8c8', 'cfae92', 'fff6e4', 'd93546', 'a32438', 'ee6470', '74203a', '521528', 'e0262c', 'a5141d', 'ff6a62', 'f6c24c', 'c08a34', 'ffe08a', '66666c', '3c3b42', 'a9a9b0', 'f3c04a', 'b9822c', 'fff0a8', 'f08a84', 'd4605e'))
ouro_, fio_v, ama_, agulha_ = liso(OU, OUE, -.30, OUC, .955), liso(FI, FIE, -.35, FIC, .965), liso(AM, AME, -.28, AMC, .965), liso(AG, AGE, -.25, AGC, .94)
SD = np.array((0., -.75, -.66))
def pena_v(c=LN, e=LNE, raiz=None, ate=0., ponta=None, de=1., losango=None, cheio=False, cl=VM, sombra=.42):
    """Pena: metade de baixo na sombra; raiz e ponta de outra cor; losango = (v do centro, meia largura, meio comprimento) bordado."""
    def f(t):
        b = t.n @ SD > sombra; q = np.sin(2 * np.pi * t.u); t.cor(c); t.cor(e, b)
        if raiz is not None: z = t.v < ate + .05 * abs(q); t.cor(raiz[0], z); t.cor(raiz[1], z & b)
        if ponta is not None: z = t.v > de - .10 * abs(q); t.cor(ponta[0], z); t.cor(ponta[1], z & b)
        if losango: k = abs(q) / losango[1] + abs(t.v - losango[0]) / losango[2]; t.cor(cl, (k < 1) & ((k > .58) | cheio) | (k < .20))
        return t.img
    return f
crista_v, vinho_v = pena_v(VM, VME), pena_v(VI, VIE)
def disco_v(A, c, r, F, eixo=2):
    """Aneis pintados num disco: F = [(raio, cor)] de fora para dentro."""
    def f(t):
        P = np.stack(P_(A, t), -1); P[..., 0] = abs(P[..., 0]) if c[0] else P[..., 0]; d = P - np.array(c, float); d[..., eixo] = 0; d = np.linalg.norm(d, axis=-1) / r; t.cor(F[0][1])
        for q, k in F[1:]: t.cor(k, d < q)
        return t.img
    return f
def fios(m, A, O, pai, par=False):
    """Ossos do fio; o primeiro pende do pai e fica sempre a prumo."""
    for n, q, c in O: m.osso(n, q or pai, tuple(A.p(*c)), *([True] if par else []))
    m.pendura = {*getattr(m, 'pendura', ()), *([O[0][0] + '_E', O[0][0] + '_D'] if par else [O[0][0]])}
CARM = ((244, 96, 92), (206, 34, 48), (84, 8, 22))
def olho_u(m, A, PL, nome, C, NO, L, H, giro=0, iris=CARM, longe=5., volta='fde8c8', parte='corpo', osso='cabeca', sobe=1.4, folga=(1.3, 1.22), fecha=None, dx=0., w=.5, olhar=(-.22, 0.)):
    """Olho de cabeca estreita: C = (a, Y, z) por perto e NO = para onde o olho aponta (lado, alto, frente), ditos por quem modela. A folha e apoiada na pele por essa direcao."""
    K = A.U; campo = PL[parte].campo; NO = uni(V(*NO)); X = V(*A.p(*C)) + NO * (np.linspace(70, -70, 1200) * K)[:, None]; OC = X[np.argmax(campo(X) < 0)]; LA, AL = eixos(NO, giro); g = np.linspace(0, 2 * np.pi, 25); g[-1] = 0; P = []; h = np.linspace(1., -1.4, 700) * max(L, H) * K
    for r in (1., .8, .55, .3, 0.):
        c = OC + (np.cos(g)[:, None] * LA * L * K * folga[0] + np.sin(g)[:, None] * AL * H * K * folga[1]) * r; X = c[:, None] + NO * h[None, :, None]; d = campo(X.reshape(-1, 3)).reshape(len(g), -1); i = np.where((d < 0).any(1), np.argmax(d < 0, axis=1), 699); P.append(X[np.arange(len(g)), i] + NO * K * (sobe if r < 1 else sobe * .35))
    kk = H * K / .084; O2 = OC + LA * (.005 + dx) * L * K / .135 - AL * .0075 * kk
    def pinta(t):
        d = np.stack([abs(t.x), t.y, t.z], -1) - O2; u, v = d @ LA / (L * K), d @ AL / (H * K); t.cor(c1(volta))
        if not rv.LIMPA: r = np.hypot(u, v); x, y = u - olhar[0], v - olhar[1]; t.cor(TT, np.hypot(u, v - .05) < 1.10); t.cor(BR, r < .93); q = np.hypot(x / w, y / .90); t.cor(c1('45090e'), (q < 1) & (r < .97)); t.cor(c1('%02x%02x%02x' % iris[1]), (q < .88) & (y < .1) & (r < .95)); t.cor(TT, np.hypot(x / (w * .44), (y + .02) / .46) < 1); t.cor(BR, np.hypot((x + .04) / (w * .42), (y - .50) / .26) < 1)
        return t.img
    m.pecas.append(dict(osso=osso, P=np.array(P), n=24, pinta=pinta, par=True, dens=4., tampa=False, livre=False, solido=True)); la, al = eixos(NO, giro if fecha is None else fecha); f = lambda v: [round(float(x), 5) for x in v]
    MED = rv.medidas(nome, OC, NO, kk, iris=[list(x) for x in iris], longe=longe); MED['olho'] = [f(OC - la * (.005 + dx) * L * K / .135 + al * .0075 * kk), f(NO), f(la * .135 * kk / (L * K)), f(al)]; return pinta, MED
