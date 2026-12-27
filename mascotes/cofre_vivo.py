"""Pintura, olho e movimento da familia do Cacareco (1001 a 1004): caranguejo vermelho de unhas creme, roxo de cofre, ouro e olho amarelo em fenda. Nenhum abre a boca na arte.
Caranguejo: patas presas no chao por Maquina, com espera, passo, dano, vitoria e queda comuns; cada um traz o proprio golpe e os gestos."""
from ferro_vivo import *
VR, VRE, VRL, CM, CME, RX_, RXE, RXL, RXF, DO, DOE, DOL, DOR, PT, FC = map(c1, ('e03652', '8f203c', 'fb7680', 'ffe3c6', 'c8988c', '9b5aae', '5f3270', 'd29ae0', '3a1b46', 'ffca34', 'd08a1c', 'fff3a8', '8a4a12', '160a1c', '6b1a38'))
AMA = ((255, 232, 40), (255, 214, 10), (236, 180, 0))
P_ = lambda A, t: (t.x / A.U, A.chao - t.y / A.U, t.z / A.U)
def liso(c, e, y=-.3, l=None, br=.965):
    def f(t): t.cor(c); t.cor(e, t.n[..., 1] < y); l is not None and t.cor(l, t.n @ LUZ > br); return t.img
    return f
verm_, roxo_, ouro__ = liso(VR, VRE, -.28, VRL, .97), liso(RX_, RXE, -.3, RXL, .975), liso(DO, DOE, -.25, DOL, .955)
def pata_(v0=.5, dente=.05, n=3, raia=()):
    """Pata vermelha com a unha creme; dente = altura do zigue-zague na divisa; raia = juntas marcadas."""
    def f(t):
        q = v0 + dente * (abs((t.u * n) % 1 - .5) * 4 - 1); s = t.n[..., 1] < -.22; t.cor(VR); t.cor(VRE, s); t.cor(VRL, (t.n @ LUZ > .965) & (t.v < v0 - .08))
        for r in raia: t.cor(FC, abs(t.v - r) < .008)
        t.cor(CM, t.v > q); t.cor(CME, (t.v > q) & (s | (t.n[..., 2] < -.55))); t.cor(FC, abs(t.v - q) < .009); return t.img
    return f
def boca_(A, base, L, w=1.9):
    """Boca fechada em traco: L = pontos (a, Y) do lado +a."""
    L = np.array(L, float)
    def f(t): base(t); a, Y, z = P_(A, t); a = abs(a); t.cor(FC, (abs(Y - np.interp(a, L[:, 0], L[:, 1])) < w) & (a < L[-1, 0]) & (t.n[..., 2] > .1)); return t.img
    return f
def placa_(A, cx, cy, r, w, h, rr=5.5, meio=None):
    """Chapa de fechadura: miolo claro e beira escura; h = alturas dos rebites; meio = (centro Y, meia altura) da face."""
    meio = meio or (cy, w / 2)
    def f(t):
        a, Y, z = P_(A, t); t.cor(DOE); t.cor(DO, (abs(a - cx) < w * .5 - 9) & (abs(Y - meio[0]) < meio[1] - 8))
        for x in (-1, 1):
            for y in h: d = np.hypot(a - cx - x * w * .37, Y - y); t.cor(DOE, d < rr * 1.5); t.cor(DOL, d < rr * .9)
        return t.img
    return f
def cinta_(A, passo=46., rr=5.): return lambda t: (t.cor(DO), t.cor(DOE, (t.n[..., 1] < -.25) | (t.v < .02)), t.cor(DOL, t.n @ LUZ > .97), t.img)[-1]
PRETO = ((255, 226, 30), (244, 190, 6), (12, 2, 14))
buraco_ = lambda t: (t.cor(PT), t.img)[-1]
def olho_a(m, A, nome, a, Y, L, H, giro, preto=True, volta='e03652', solta=(.8, .6, 1.3), longe=5.4, tag='cara', aperta=(.84, .88)):
    """preto: amendoa preta com a iris amarela pequena embaixo da palpebra; senao, olho todo amarelo com pupila em fenda. aperta: encolhe a medida do jogo (lado, alto), o que alarga a iris e estica a pupila."""
    _, MED = olho_f(m, A, tag, nome, a, Y, L, H, giro, giro * .6, volta=volta, cor='ffd61e', iris=PRETO if preto else AMA, solta=solta, longe=longe); O = MED['olho']; q = m.pecas[-1]; base = q['pinta']; K = A.U; la, al = eixos(V(*O[1]), giro); c = V(*O[0]) - V(*O[2]) * .026 * MED['k'] / (V(*O[2]) @ V(*O[2]))
    def pinta(t):
        base(t)
        if not rv.LIMPA:
            d = np.stack([abs(t.x), t.y, t.z], -1) - c; u, v = d @ la / (L * K), d @ al / (H * K)
            if preto: t.cor(PT); t.cor(DO if 0 else c1('ffd61e'), np.hypot((u + .06) / .40, (v + .05) / .74) < 1); t.cor(PT, np.hypot((u + .06) / .09, (v + .05) / .52) < 1)
            else: t.cor(c1('ffd61e'), np.maximum(abs(v) / np.maximum(1 - abs(u) ** 1.75, 1e-3), abs(u)) < .88); t.cor(PT, np.hypot((u + .06) / .13, v / .62) < 1)
        return t.img
    q['pinta'] = pinta; O[2], O[3] = [round(x * aperta[0], 5) for x in O[2]], [round(x * aperta[1], 5) for x in O[3]]; return pinta, MED
def caras_a(brabo=.45, abre=1.8, pup=.5): return caras_c(brabo, abre, -.4, pup, .3)
class Caranguejo(Maquina):
    """pernas = nomes das patas (chave: coxa + chave, pe + chave); fase = quando cada uma da o passo; H = altura da barriga ao chao, em metros; mexe(t, f) = balanco do que pende."""
    def __init__(s, m, pernas, fase, H, mexe=lambda t, f: {}): super().__init__(m, {k: ('coxa' + k, [], 'pe' + k, []) for k in pernas}); s.fase, s.H, s.mexe = fase, H, mexe; s.lado = {k: (1 if s.p['pe' + k][0] > .02 * s.L else -1 if s.p['pe' + k][0] < -.02 * s.L else 0) for k in pernas}
    def abre(s, x, y=0., z=0., ponta=0.): return {'@' + k: (x * l, y, z, ponta, 1) for k, l in s.lado.items()}
    def clipes(s, dur, ataque, passo=.55, extra={}, vit=lambda t, h, g: {}, fim={}, dor={}):
        H, no = s.H, s.no; esp = lambda t: {**no, 'pos': (.10 * H * S(t, 1, .2), -.12 * H - .12 * H * S(t), 0), 'quadril': (1.5 * S(t, 1, .1), 0, 1.5 * S(t, 1, .2)), 'cabeca': (-2 * S(t, 1, -.1), 6 * S(t, 1, .3), 0), **s.mexe(t, 1.)}; Z = esp(0)
        andar = lambda t: {**{'@' + k: anda(s.L, t + s.fase[k], passo, .30) for k in s.pn}, 'pos': (.22 * H * S(t), -.10 * H + .16 * H * S(t, 2, .1), 0), 'quadril': (2, 5 * S(t, 1, .2), 4 * S(t)), 'cabeca': (2 * S(t, 2), -4 * S(t, 1, .2), -3 * S(t)), **s.mexe(t, 2.2)}
        bate = {**no, 'pos': (0, .30 * H, -1.0 * H), 'quadril': (-13, 8, 7), 'cabeca': (-8, -10, 6), **s.mexe(.25, 5.), **dor}; dano = cena((0, Z), (.15, bate, 'bate'), (.36, {**no, 'pos': (0, -.65 * H, -.8 * H), 'quadril': (6, -4, -5), 'cabeca': (6, 4, -4), **s.mexe(.75, 4.)}), (.60, {**no, 'pos': (0, -.35 * H, -.35 * H), 'quadril': (2, 0, 3), **s.mexe(.25, 2.)}), (1, Z))
        def vitoria(t): h, g = max(0., S(t, 2)), max(0., -S(t, 2)); return {**s.abre(0, .55 * H * h), 'pos': (0, .8 * H * h - .55 * H * g, 0), 'salto': 1.1 * H * h, 'quadril': (-7 * h + 2 * g, 0, 7 * S(t)), 'cabeca': (-4 * h, 0, 4 * S(t, 1, -.08)), **s.mexe(t, 3.), **vit(t, h, g)}
        cai = {**s.abre(.55 * H, 0, 0), 'pos': (0, -.92 * H, 0), 'quadril': (4, 0, 5), 'cabeca': (6, 8, 6), **s.mexe(0, 0.), **fim}; queda = cena((0, Z), (.10, {**no, 'pos': (0, .35 * H, -.3 * H), 'quadril': (-10, 0, -6), 'cabeca': (-6, 0, -4), **s.mexe(.25, 4.)}, 'bate'), (.30, {**no, 'pos': (0, -.25 * H, 0), 'quadril': (3, 0, 9), **s.mexe(.75, 3.)}), (.50, {**cai, 'pos': (0, -.98 * H, 0)}, 'cai'), (.60, {**cai, 'pos': (0, -.80 * H, 0), 'quadril': (2, 0, 3)}, 'bate'), (.70, cai), (1, cai))
        s.faz(dur, espera=esp, andar=andar, ataque=ataque(Z), dano=dano, vitoria=vitoria, queda=queda); return Z
