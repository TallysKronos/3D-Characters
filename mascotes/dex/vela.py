"""Kit da familia do Caravelume (1063 a 1066): vela de quatro pontas com mastro e verga, borla de dois panos, remo em pa e pedra facetada. a = lado, Y para baixo, z para a frente."""
from pao import *
def vela(A, k, O, H, hc, w, u=(0, -1, 0), d=(1, 0, 0), arco=22., h0=10., w0=9., cavo=0., copa=0., gordo=0., esp=3., rm=5., rv=4., bolas=(13, 12, 12, 7), nx=5, nh=(4, 3), lados=(1, 1)):
    """Vela: O = pe do mastro, u = para cima, d = para o lado; H = altura do mastro, hc = altura da verga no meio, w = meia largura (um numero ou (esquerda, direita)), arco = quanto a ponta da verga cai.
    cavo = beira de baixo recolhida; copa = barriga do pano; gordo = meia grossura no mastro (vela de dois lados cheios); bolas = raio no alto, na ponta -d, na ponta +d e no cruzamento (0 = sem).
    Guarda em A.VE[k] o que a pintura e as borlas precisam."""
    O, u = V(*O), uni(V(*u)); d = V(*d); d = uni(d - u * (d @ u)); n = np.cross(d, u); n = n if n @ V(.5, 0, 1) > 0 else -n; wl, wr = w if hasattr(w, '__len__') else (w, w); ht = hc - arco; f = lambda x, h, e=0.: O + d * x + u * h + n * e
    L = [(h0 + (ht - h0) * t, w0 + (1 - w0) * 0 + ((1 - 0) * t ** (1 + cavo)), 0) for t in np.linspace(0, 1, nh[0] + 1)] + [(ht + (H - ht) * t, 1 - t, 1) for t in np.linspace(0, 1, nh[1] + 1)[1:]]
    def meia(h, lado): W = wl if lado < 0 else wr; t = np.clip((h - h0) / (ht - h0), 0, 1); return max(.4, W * (1 - (h - ht) / (H - ht)) if h > ht else w0 + (W - w0) * t ** (1 + cavo))
    g = lambda h: gordo * np.interp(h, (h0, ht, hc, H), (.62, .97, 1., .12)); c = lambda x, h: copa * (1 - x * x) * np.sin(np.pi * np.clip((h - h0) / (H - h0), 0, 1)); X = np.linspace(-1, 1, 2 * nx + 1); F, B = [], []
    for h, _, _ in L:
        q = [(x * meia(h, x), c(x, h), esp + g(h) * (1 - abs(x))) for x in X]; F.append([f(x, h, e + t) for x, e, t in q]); B.append([f(x, h, e - t) for x, e, t in q])
    G = np.concatenate([np.array(F), np.array(B)[:, ::-1], np.array(F)[:, :1]], 1); m0, m1 = G[0].mean(0), G[-1].mean(0); G = np.concatenate([(m0 + (G[0] - m0) * .02)[None], G, (m1 + (G[-1] - m1) * .02)[None]]); A.em('pano' + k); A.grade(G, False)
    for s in ((1, -1) if gordo else (0,)):
        e = lambda x, h: float(np.interp(h, [q[0] for q in L], [c(x, q[0]) + s * (esp + g(q[0]) * (1 - abs(x))) for q in L])); A.em('mastro' + k); A.tubo([f(0, h, e(0, h)) for h in [-2, *[q[0] for q in L[:-1]], hc, H]], [rm] * 2, 8, False, 0); A.em('verga' + k); A.tubo([f(x * (wl if x < 0 else wr), hc - arco * x * x, e(x, hc - arco * x * x) + (rv * .5 if copa and not gordo else 0)) for x in np.linspace(-1, 1, 2 * nx + 1)], [rv] * 2, 7, False, 0)
        if bolas[3]: bola_(A, 'bola' + k, f(0, hc, e(0, hc)), bolas[3], False, 8)
    P = [f(0, H + bolas[0] * .5), f(-wl, ht), f(wr, ht)]
    for q, r in zip(P, bolas[:3]):
        if r: bola_(A, 'bola' + k, q, r, False, 12)
    A.VE = getattr(A, 'VE', {}); A.VE[k] = dict(O=O, u=u, d=d, n=n, P=P, w=(wl, wr), hc=hc, H=H, ht=ht, f=f)
def borlinha(A, tag, P, fim, r, corda=.24, par=False, n=9):
    """Borla que sai da bola P e termina em `fim`: cordao, no e pano que abre."""
    P, F = V(*P), V(*fim); L = np.linalg.norm(F - P); e = (F - P) / L; torno(A, tag, P, [(L * h, max(r * q, .3)) for h, q in ((0, .14), (corda, .14), (corda + .01, .36), (corda + .09, .40), (corda + .12, .30), (corda + .22, .56), (.86, .98), (.98, 1.), (1., .86), (1., .02))], e, n, par)
def remo(A, tag, R, P, w, esp, olha, cabo=.0, rc=5., par=True, n=10, ponta=.62):
    """Pa de remo de R (raiz) a P (ponta), larga perto do fim; olha = para onde a face larga aponta; cabo = parte fina do comeco."""
    R, P, o = V(*R), V(*P), V(*olha); d = P - R; o = uni(o - d * (o @ d) / (d @ d)); f = lambda t: cabo + (1 - cabo) * t; Q = [(0, rc, rc)] + ([(cabo * .9, rc, rc)] if cabo else []) + [(f(t), max(w * k, rc if t < .1 else .3), max(esp * h, .3)) for t, k, h in ((.06, .20, .55), (.25, .56, .85), (.50, .86, 1.), (.72, 1., .95), (.88, .84, .75), (.97, ponta * .72, .45), (1., .06, .05))]
    tronco(A, tag, [(*(R + d * t), a, b) for t, a, b in Q], n, par, 2, tuple(o)); return o
def pedra_(A, tag, O, topo, meio, baixo, w, wb, e=0.):
    """Losango facetado de quatro lados: alturas Y do alto, da cintura e da base; w = meia largura na cintura, wb na base. As quinas ficam vivas (cada face e uma peca)."""
    a, z = O; C = [(w, 0), (0, w), (-w, 0), (0, -w)]; p = lambda i, k, Y: V(a + C[i % 4][0] * k, Y, z + C[i % 4][1] * k)
    for i in range(4):
        for nome, (Y0, k0), (Y1, k1) in (('alto', (topo, .003), (meio, 1.)), ('baixo', (meio, 1.), (baixo, wb / w))):
            y = lambda Y, j: Y + (e if Y == meio and (i + j) % 2 else 0); G = np.array([[p(i, k0, y(Y0, 0)), p(i + 1, k0, y(Y0, 1))], [p(i, k1, y(Y1, 0)), p(i + 1, k1, y(Y1, 1))]]); q = G * [1, -1, 1]; x = np.cross(q[1, 0] - q[0, 0], q[1, 1] - q[1, 0]); A.em(tag + nome + 'abcd'[i]); A.grade(G if x @ V(C[i][0] + C[(i + 1) % 4][0], 0, C[i][1] + C[(i + 1) % 4][1]) < 0 else G[:, ::-1], False)
