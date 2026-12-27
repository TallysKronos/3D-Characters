"""Pintura, olho e movimento da familia do Canhastro (1025 a 1028): pele branca com sombra lilas, armadura azul de reflexo claro, verde-limao nas mangueiras e lentes, boca de canhao com aros acesos e olho verde.
O disparo aponta os canhoes e leva o coice; a luz e a fumaca do tiro sao efeito do jogo."""
from truque_vivo import *
import goma_vivo as gv
from orvalho_vivo import cheia
AL, ALE, AZ, AZC, AZS, AZB, LM, LME, LMC, PT_, NG, BCO, RO1, RO2 = map(c1, ('f7f7fe', 'b0b8da', '2066e4', '43a4ff', '173fae', 'dcf1ff', 'a4ea10', '6aa80c', 'f4ffd8', '0a1230', '0b1a2c', 'ffffff', '5a1830', 'f08a92'))
VERDE = ((190, 255, 40), (128, 214, 12), (8, 18, 30))
L_AZ = uni(V(-.25, .80, .52))
def azul_(t):
    """Chapa azul: sombra embaixo, plano claro no alto e um reflexo estreito que corre pela peca."""
    q = t.n @ L_AZ; t.cor(AZ); t.cor(AZS, t.n[..., 1] < -.32); t.cor(AZC, q > .70); t.cor(AZB, (q > .86) & (q < .945)); return t.img
def azul_l(t): t.cor(AZ); t.cor(AZS, t.n[..., 1] < -.30); t.cor(AZC, t.n @ L_AZ > .86); return t.img
def branca_(t): t.cor(AL); t.cor(ALE, t.n[..., 1] < -.32); return t.img
def pele_a(t, e=.62): t.cor(AL); t.cor(ALE, (t.n[..., 1] < -.42) | (t.oc > e))
limao_ = liso(LM, LME, -.30, LMC, .955)
def eixo_a(A, c0, c1):
    """Distancia ao eixo e avanco (0 na raiz, 1 na boca) de cada ponto de um canhao."""
    a, b = V(*A.p(*c0)), V(*A.p(*c1)); T = np.linalg.norm(b - a); d = (b - a) / T
    def f(t): q = np.stack([t.x, t.y, t.z], -1) - a; s = q @ d; return np.linalg.norm(q - s[..., None] * d, axis=-1) / A.U, s / T
    return f
def cano_a(A, c0, c1, riscos=(.80,), w=.008, base=azul_):
    e = eixo_a(A, c0, c1)
    def f(t):
        base(t); _, s = e(t)
        for r in riscos: t.cor(AZS, abs(s - r) < w)
        return t.img
    return f
def boca_a(A, c0, c1, r, aros=((.60, .055), (.40, .045))):
    """Disco escuro da boca com aros acesos: aros = (raio, meia grossura) em partes do raio do canhao."""
    e = eixo_a(A, c0, c1)
    def f(t):
        d, _ = e(t); t.cor(PT_)
        for q, w in aros: t.cor(LM, abs(d / r - q) < w); t.cor(LMC, abs(d / r - q) < w * .38)
        return t.img
    return f
def lente_(A, c, r, brilhos=((-.30, -.42, .24, .30),), marca=None, um=False):
    """Meia bola verde de vidro: brilhos = (lado, alto, rx, ry) em partes do raio; marca = desenho escuro."""
    def f(t):
        x, y = ((t.x if um else abs(t.x)) / A.U - c[0]) / r, (A.chao - t.y / A.U - c[1]) / r; t.cor(LM); t.cor(LME, (y > .30 + .35 * (1 - np.clip(abs(x), 0, 1) ** 2)) | (t.n[..., 2] < -.1))
        if marca: marca(t, x, y)
        for a, b, p, q in brilhos: t.cor(BCO, (np.hypot((x - a) / p, (y - b) / q) < 1) & (t.n[..., 2] > 0))
        return t.img
    return f
def traco(t, b, Y, L, w, onde=True, cor=LM):
    """Risco de grossura w por pontos (b, Y)."""
    d = np.full(np.shape(b), 1e9)
    for p, q in zip(L, L[1:]): p, q = V(*p), V(*q); v = q - p; s = np.clip(((b - p[0]) * v[0] + (Y - p[1]) * v[1]) / (v @ v), 0, 1); d = np.minimum(d, np.hypot(b - p[0] - v[0] * s, Y - p[1] - v[1] * s))
    t.cor(cor, onde & (d < w))
_RT = {}
def risco_p(t, A, pele, L, w, cor=LM, z1=170, n=6):
    """Risco pousado na pele: L = [(a, Y)]; a grossura e medida no espaco, entao nao borra na lateral do rosto."""
    k = (id(pele), tuple(L))
    if k not in _RT:
        Q = [V(*p) + (V(*q) - V(*p)) * i / n for p, q in zip(L, L[1:]) for i in range(n)] + [V(*L[-1])]; Z = np.linspace(z1, -30, 700); _RT[k] = np.array([(lambda X: X[np.argmax(pele.campo(X) < 0)])(np.array([A.p(a, Y, z) for z in Z])) for a, Y in Q])
    X = np.stack([abs(t.x), t.y, t.z], -1); d = np.full(X.shape[:-1], 1e9)
    for p, q in zip(_RT[k], _RT[k][1:]): v = q - p; s = np.clip(((X - p) @ v) / (v @ v + 1e-12), 0, 1); d = np.minimum(d, np.linalg.norm(X - p - s[..., None] * v, axis=-1))
    t.cor(cor, d < w * A.U)
def cinta_a(t, a, Y, z, Y0, a0, k, kz, z0, w):
    """Faixa verde da coxa: plano inclinado para dentro (k) e para tras (kz)."""
    d = Y - (Y0 - k * (abs(a) - a0) - kz * (z - z0)); c = t.eh('perna') & (abs(d) < w); t.cor(LM, c); t.cor(LME, c & (t.n[..., 1] < -.30))
def olho_v(m, A, PL, nome, a, Y, L, H, giro, **k):
    """Amendoa verde de borda escura; a pupila e uma fenda gorda."""
    return olho_m(m, A, PL, nome, a, Y, L, H, giro, giro * .6, volta='0a1230', cor='a4ea10', iris=VERDE, **{**dict(pup=(.24, .74), aperta=(.84, .88)), **k})
def olho_w(m, A, PL, nome, *a, **k): gv.AMR = LM; r = olho_b(m, A, PL, nome, *a, volta='f7f7fe', iris=VERDE, **k); return r
def caras_v(brabo, abre=1.7, boca=0., pup=.6):
    C = caras_c(brabo, abre, -.45, pup, .25)
    C['dormindo'].update(abre=.22, arco=0, bravo=0); C['piscadinha'].update(pisca=.82, arco=0)      # a palpebra e preta como a moldura: olho fechado vira fresta acesa
    for n, c in C.items(): c['boca'] = 0
    return C
def dobra(c, k=None, p=None): k = c * 1.75 if k is None else k; return {**par('coxa', -c), **par('canela', k), **par('pe', c - k if p is None else p)}      # agacha com as solas no chao: o jogo assenta o corpo
def rabo(m, x=0, z=0, y=0): return {o[0]: (x * (1 + .35 * i), y, z * (1 + .5 * i)) for i, o in enumerate(o for o in m.ossos if o[0].startswith('cauda'))}
def rabo_vivo(m, **k): return {o[0]: (1.4, 0, 2.2 + 1.2 * i) for i, o in enumerate(o for o in m.ossos if o[0].startswith('cauda'))}
