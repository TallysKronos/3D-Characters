"""Pintura, olho e movimento da familia do Tramburgo (1017 a 1020): roxo de ameixa com uma sombra, creme, xadrez vermelho, ouro e olho branco de iris vermelha.
pesos: pano preso em quantos ossos for preciso. Braco: leva o punho a um lugar do desenho. solta_ e fruta: pecas que saem do lugar num gesto e voltam sem tranco."""
from goma_vivo import *
RO, ROE, ROC, CD, CDE, BG, BGE, VM, VME, VMC, FR, FRE, OUR, OUE, FO1, FOE, CS, CSE, PR, BCA, BCB, LG, LGE, GOT, BRA = map(c1, ('8c3862', '4f1f3f', 'c04f87', 'fbdcb0', 'd8a585', 'fad088', 'c98f5a', 'e04156', '9c2340', 'f4748a', '5a1f40', '3c142c', 'f0c040', 'c08826', '8ac43c', '4c8a2c', '6a5358', '33242c', '1c0c16', '6e1c34', '3e0e20', 'f27880', 'c04a5e', 'f2646e', 'fffdf6'))
RUBI = ((240, 52, 76), (190, 28, 54), (24, 8, 14))
roxo_, creme_, verm_, ouro_, folha_, linguat_, forro_ = liso(RO, ROE, -.34), liso(CD, CDE, -.36), liso(VM, VME, -.30, VMC, .972), liso(OUR, OUE, -.25, c1('fff0a8'), .95), liso(FO1, FOE, -.1), liso(LG, LGE, -.4), liso(FR, FRE, -.3)
def pele_t(t, escuro=.60): t.cor(RO); t.cor(ROE, (t.n[..., 1] < -.38) | (t.oc > escuro))
def cor2(t, c, e, onde, y=-.38): t.cor(c, onde); t.cor(e, onde & (t.n[..., 1] < y))
def mecha_r(t): t.cor(RO); t.cor(ROE, t.n[..., 1] < -.20); return t.img
def orelha_c(fora=None):
    """Orelha creme por dentro; fora = roxo (bebe) ou creme com losango vermelho nas costas."""
    def f(t):
        d = t.u > .56; t.cor(CD if fora is None else fora); t.cor(ROE if fora is not None else CDE, ~d & (t.n[..., 1] < -.35)); t.cor(CD, d); t.cor(CDE, d & (t.u < .76))
        if fora is None: t.cor(VM, ~d & (abs(t.u - .22) / .15 + abs(t.v - .40) / .26 < 1))
        return t.img
    return f
def xadrez(nu, nv, diag=False, forro=None, fase=(0., 0.), barra=0.):
    """Pano da casca_: xadrez na face de fora e forro liso por dentro; forro = funcao que pinta o avesso."""
    def f(t):
        fora = t.v < .497; v = np.where(fora, t.v * 2, 2 - 2 * t.v); x, y = t.u * nu + fase[0], v * nv + fase[1]; p, q = (x + y, x - y) if diag else (x, y); k = (np.floor(p) + np.floor(q)) % 2 < 1; s = t.n[..., 1] < -.45
        t.cor(CD); t.cor(CDE, s); t.cor(VM, k); t.cor(VME, k & s)
        if barra: t.cor(CD, v > 1 - barra)
        if forro: forro(t, ~fora, k)
        else: t.cor(FR, ~fora); t.cor(FRE, ~fora & (np.sin(t.u * 17.) > .35))
        return t.img
    return f
def riso_(n=9):
    """Boca da barriga: duas fileiras de dentes entre beicos escuros; a faixa do meio e o fundo da boca, que so aparece quando o labio desce."""
    def f(t): e = np.minimum(t.v, 1 - t.v); b = np.minimum(t.u, 1 - t.u); t.cor(BRA); t.cor(PR, (abs((t.u * n) % 1 - .5) > .46) | (e < .055) | (b < .025)); t.cor(BCB, abs(t.v - .5) < .036); return t.img
    return f
def pesos(m, A, base, ossos, f):
    """Como `pesa`, com quantos ossos quiser: cada ponto guarda os tres mais fortes. f(a, Y, z) = pesos dos ossos depois do primeiro, que leva a sobra. Osso com _E no nome serve aos dois lados do que e espelhado."""
    from argila import Carta
    nm = [o[0] for o in m.ossos]; k = np.array([nm.index(o if o in nm else o + '_E') for o in ossos] + [0, 0])
    for q in m.pecas:
        if q.get('osso') not in (base, base + '_E') or 'carta' not in q or isinstance(q['pele'], Carta): continue
        P = q['carta']; W = [np.clip(np.asarray(w, float) * np.ones(P.shape[:-1]), 0, 1) for w in f(P[..., 0] / A.U, A.chao - P[..., 1] / A.U, P[..., 2] / A.U)]; W = np.stack([np.clip(1 - sum(W), 0, 1), *W, W[0] * 0, W[0] * 0], -1); i = np.argsort(-W, -1)[..., :3]; w = np.take_along_axis(W, i, -1); q['W'] = (w / w.sum(-1, keepdims=True)).round(3); q['J'] = k[i]
def I_(q): return tuple(float(x) for x in q)
class Braco:
    """Braco de duas juntas de um lado so. B((a, Y, z) do punho, mao=giro, dobra=para onde o cotovelo aponta) = giros dos tres ossos, em relacao ao tronco."""
    def __init__(s, m, A, nomes): s.A, s.n = A, nomes; p = {o[0]: V(*o[2]) for o in m.ossos}; s.p = [p[o] for o in nomes]
    def __call__(s, alvo, mao=(0, 0, 0), dobra=None, segue=.4):
        o, c, h = s.p; t = V(*s.A.p(*alvo)) - o; a0, b0 = c - o, h - c; la, lb = np.linalg.norm(a0), np.linalg.norm(b0); d = float(np.clip(np.linalg.norm(t), abs(la - lb) * 1.05 + 1e-4, (la + lb) * .998)); u = uni(t); r = uni(h - o); g0 = vira(r, u); k = gira_v(g0, a0 - r * (a0 @ r)) if dobra is None else V(dobra[0], -dobra[1], dobra[2]); k = uni(k - u * (k @ u)); x = (la * la + d * d - lb * lb) / (2 * d); j = u * x + k * np.sqrt(max(0, la * la - x * x))
        g1 = qmul(vira(gira_v(g0, a0), j), g0); g2 = qmul(vira(gira_v(g1, b0), u * d - j), g1); g3 = qmul(quat(mao), mistura(quat((0, 0, 0)), g2, segue)); return dict(zip(s.n, (I_(g1), I_(qmul(inv(g1), g2)), I_(qmul(inv(g2), g3)))))
def keys(*q):
    """Valor por quadros-chave (tempo, (x, y, z)) com chegada suave."""
    q = [(t, V(*v)) for t, v in q]
    def f(t):
        i = max(0, min(len(q) - 2, sum(t >= k[0] for k in q) - 1)); (a, A), (b, B) = q[i], q[i + 1]; w = float(np.clip((t - a) / (b - a), 0, 1)); w = w * w * (3 - 2 * w); return A * (1 - w) + B * w
    return f
def solta_(m, osso, **clipes):
    """clipes[nome](t) = (x, y, z) em metros: um osso sem par sai do lugar nesse clipe e fica parado nos outros."""
    def f(m):
        for n, _, P in m.anims:
            for i, p in enumerate(P): p['~' + osso] = I_(clipes[n](i / max(1, len(P) - 1)) if n in clipes else (0, 0, 0))
    m.depois = [*getattr(m, 'depois', []), f]
def fruta(m, A, osso, base, mao, **clipes):
    """A fruta larga a mao: clipes[nome](t) = (peso 0..1, (a, Y, z) no corpo em repouso). Com peso 0 ela segue a mao; com 1 fica no lugar dado, em pe."""
    p = {o[0]: V(*o[2]) for o in m.ossos}; pai = {o[0]: o[1] for o in m.ossos}; cam = [mao]
    while pai[cam[-1]] != base: cam.append(pai[cam[-1]])
    def f(m):
        for n, _, P in m.anims:
            for i, ps in enumerate(P):
                w, q = clipes[n](i / max(1, len(P) - 1)) if n in clipes else (0., None)
                if w <= 0: ps['~' + osso] = (0., 0., 0.); ps[osso] = (0., 0., 0., 1.); continue
                G, T = quat((0, 0, 0)), p[base]
                for o in cam[::-1]: T = T + gira_v(G, p[o] - p[pai[o]] + V(*ps.get('~' + o, (0, 0, 0)))); G = qmul(G, quat(ps.get(o, (0, 0, 0))))
                c = p[osso] - p[mao]; c2 = (T + gira_v(G, c)) * (1 - w) + V(*A.p(*q)) * w; ps['~' + osso] = I_(gira_v(inv(G), c2 - T) - c); ps[osso] = I_(qmul(inv(G), mistura(G, quat((0, 0, 0)), w)))
    m.depois = [*getattr(m, 'depois', []), f]
def ergue(m, ossos, folga=.012, pes=('pe', 'canela', 'coxa', 'quadril')):
    """Pontas de pano nunca descem abaixo dos pes: a que passaria do chao dobra para cima, so o que falta."""
    p = {o[0]: V(*o[2]) for o in m.ossos}; pai = {o[0]: o[1] for o in m.ossos}; nm = [o[0] for o in m.ossos]
    def f(m):
        D = m.J4[np.arange(len(m.J4)), m.W4.argmax(1)]; pe = np.isin(D, [i for i, n in enumerate(nm) if n.split('_')[0] in pes]); H = np.ptp(m.dados['P'][:, 1])
        for _, _, P in m.anims:
            for ps in P:
                for _ in range(4):
                    X = m.pose_pontos(ps); chao = X[pe, 1].min() + folga * H; ok = True
                    for o in ossos:
                        k = D == nm.index(o); i = X[k, 1].argmin(); falta = chao - X[k, 1][i]
                        if falta <= 1e-4: continue
                        ok = False; G = quat((0, 0, 0)); a = pai[o]
                        while a: G = qmul(quat(ps.get(a, (0, 0, 0))), G); a = pai[a]
                        d = gira_v(qmul(G, quat(ps.get(o, (0, 0, 0)))), m.dados['P'][k][i] - p[o]); h = float(np.hypot(d[0], d[2])) + 1e-6; e = uni(np.cross(d, (0, 1., 0))); g = min(falta / h, .5) / 2; R = (*(e * np.sin(g)), np.cos(g)); ps[o] = I_(qmul(qmul(qmul(inv(G), R), G), quat(ps.get(o, (0, 0, 0)))))
                    if ok: break
    m.depois = [*getattr(m, 'depois', []), f]
def cai_(*q):
    """Caminho da fruta: (tempo, peso, (a, Y, z))."""
    w, c = keys(*[(t, (k, 0, 0)) for t, k, _ in q]), keys(*[(t, v) for t, _, v in q]); return lambda t: (float(w(t)[0]), c(t))
def olho_u(m, *a, **k):
    """Olho branco de iris vermelha so no lado +a: a franja cobre o outro."""
    r = olho_b(m, *a, volta=k.pop('volta', '8c3862'), iris=RUBI, **k); m.pecas[-1].update(par=False, livre=True); return r
def olho_c(m, A, PL, nome, Y, L, H, z1=300, sobe=1.4, folga=(1.10, 1.12), DX=1.2, parte='cabeca'):
    """Olho unico no meio do rosto, sem espelho: os pontos ficam gravados DX metros ao lado e o osso `olho` os traz de volta (grava_c)."""
    K = A.U; campo = PL[parte].campo; pt = lambda a, Y: (lambda q: q[np.argmax(campo(q) < 0)])(np.array([A.p(a, Y, z) for z in np.linspace(z1, -30, 900)])); OC = V(*pt(0, Y)); d = V(*pt(0, Y - .6 * H)) - V(*pt(0, Y + .6 * H)); NO = uni(np.cross((1., 0, 0), d)); LA, AL = V(1, 0, 0), uni(np.cross(NO, (1., 0, 0))); g = np.linspace(0, 2 * np.pi, 29); g[-1] = 0; P = []
    for r in (1., .8, .55, .3, 0.):
        c = OC + (np.cos(g)[:, None] * LA * L * K * folga[0] + np.sin(g)[:, None] * AL * H * K * folga[1]) * r; h = np.linspace(.35, -.6, 500) * L * K * 2; X = c[:, None] + NO * h[None, :, None]; q = campo(X.reshape(-1, 3)).reshape(len(g), -1); i = np.where((q < 0).any(1), np.argmax(q < 0, axis=1), 218); P.append(X[np.arange(len(g)), i] + NO * K * (sobe if r < 1 else sobe * .35))
    def pinta(t):
        d = np.stack([t.x, t.y, t.z], -1) - OC; u, v = d @ LA / (L * K), d @ AL / (H * K); t.cor(RO)
        if not rv.LIMPA: r = np.hypot(u, v); t.cor(PR, r < 1.06); t.cor(BRA, r < .95); w = np.hypot(u / .42, v / .84); t.cor(PR, w < 1); t.cor(VM, w < .84); t.cor(PR, np.hypot(u / .13, v / .50) < 1)
        return t.img
    m.pecas.append(dict(osso='olho', P=np.array(P), n=28, pinta=pinta, par=False, dens=4., tampa=False, livre=True, solido=True)); k = H * K / .084; f = lambda v: [round(float(x), 5) for x in v]; MED = rv.medidas(nome, OC, NO, k, iris=[list(x) for x in RUBI], longe=4.4); MED['olho'] = [f(OC - LA * .005 * L * K / .135 + AL * .0075 * k + V(DX, 0, 0)), f(NO), f(LA * .135 * k / (L * K)), f(AL)]; m.olho_dx = DX; return pinta, MED
def caras_t(*a, olha=0., **k):
    C = caras_g(*a, **k)
    for n, c in C.items(): c['olharX'] = c.get('olharX', 0) + olha
    return C
