"""Pintura, olho e movimento da linha do Tiquim (1046 a 1050): creme com uma sombra, azul-marinho lustroso, concha vermelha com caracol creme e tres pontos pretos, corda dourada e olho amarelo aceso.
marca_: caracol, pontos e brilho lidos no plano da concha (batuque.plano). Os caranguejos andam pela Caranguejo de cofre_vivo."""
import os, sys
from fumaca_vivo import *
from nectar_vivo import *
from fole_vivo import *
from pao_vivo import olho_v, caras_p4, labio, boca_p, gesto_b
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dex'))
CJ, CJE, CJF, AZ, AZE, AZL, MR_, MRE_, VM, VME, VMF, VML, PT_, OR1, ORE, ORL_, LNG, LNGE, BOC, BOCF = map(c1, ('fdeace', 'dcb692', 'b98a68', '235a90', '163a68', '7fb4de', '1c2f5a', '121f40', 'dc3a22', 'a32018', '6d1518', 'fdeace', '17120f', 'f8bf1c', 'c98408', 'ffe272', 'f27c7e', 'd4585f', '7c1f28', '4a1218'))
TINTAO = c1('14131f'); creme_ = liso(CJ, CJE, -.30)
def azul_(t): t.cor(AZ); t.cor(AZE, (t.n[..., 1] < -.12) | (t.n @ uni(V(-.55, .2, .35)) < -.15)); t.cor(AZL, (t.n @ uni(V(-.30, .62, .72)) > .955) & (t.v > .22) & (t.v < .80)); return t.img
def corda_(n=16):
    def f(t): t.cor(OR1); t.cor(ORL_, t.n[..., 1] > .82); t.cor(ORE, (t.n[..., 1] < -.35) | ((t.v * n + t.u) % 1 < .15)); return t.img
    return f
def franja__(t): t.cor(OR1); t.cor(ORE, (abs((t.u * 6) % 1 - .5) > .43) & (t.v > .22) | (t.v < .06) | (t.n[..., 1] < -.75)); t.cor(ORL_, (abs((t.u * 6) % 1 - .30) < .07) & (t.v > .35) & (t.v < .75)); return t.img
def mecha_(t): t.cor(CJ); t.cor(CJE, (t.n[..., 1] < -.12) | (t.v > .95)); return t.img
def no_plano(A, tag, t):
    """Pintura -> (x, y) no plano da concha, em pontos do desenho; y para baixo; e o lado (+1 = frente)."""
    c, ex, ey, n = A.PN[tag]; d = np.stack(P_(A, t), -1) - c; return d @ ex, d @ ey, np.sign(d @ n)
def caracol(t, x, y, R, g0, voltas=1.62, gordo=.21, lado=1, cor=CJ, onde=True):
    """Caracol de virgula: nasce em ponta no angulo g0 (0 = direita, 90 = cima), engorda e gira para dentro. lado = 1 gira como o relogio."""
    s = np.linspace(0, 1, 90); g = np.radians(g0 - lado * 360 * voltas * s); r = R * (1 - s) ** .86 + R * .06; w = R * gordo * np.interp(s, [0, .16, .42, .8, 1], [.05, .72, 1., .72, .55]); X, Y = r * np.cos(g), -r * np.sin(g); d = np.full(x.shape, 9e9); p = onde & (np.hypot(x, y) < R * 1.4)
    if p.any(): d[p] = (np.hypot(x[p][:, None] - X, y[p][:, None] - Y) - w).min(1)
    t.cor(cor, d < 0)
def oval(x, y, c, rx, ry, g=0.): g = np.radians(g); u, v = (x - c[0]) * np.cos(g) - (y - c[1]) * np.sin(g), (x - c[0]) * np.sin(g) + (y - c[1]) * np.cos(g); return np.hypot(u / rx, v / ry) < 1
AMR_ = ((255, 214, 44), (250, 190, 20), (70, 34, 8))
def plano_l(A, pele, c, n, L, H):
    """Plano do olho de normal escolhida, encostado na pele por fora: procura a pele ao longo da normal."""
    K = A.U; n = uni(V(*n)); C = A.p(*c); la, al = eixos(n, 0); r = np.linspace(40, -40, 1200); alto = []
    for x, y in ((0, 0), (.8, 0), (-.8, 0), (0, .8), (0, -.8)):
        d = pele.campo(np.array([C + (la * x * L + al * y * H + n * e) * K for e in r])) < 0
        if d.any(): alto.append(r[np.argmax(d)])
    return C + n * max(alto) * K, n
def olho_n(m, A, PL, nome, parte, a, Y, L, H, giro=0, foco=(0, 0), pup=(.45, .6), volta='1c2f5a', cor='ffcc1e', iris=AMR_, solta=(.9, .6, 1), sobe=.0016, longe=5., zoom=1.06, osso='cabeca', brilho=(.0, .42, .26, .24), de=None):
    """Olho amarelo sem branco sobre a pele: L, H em pontos do desenho. de = (z, normal): olho no lado de um focinho estreito, onde o plano visto de frente falha."""
    K = A.U; OC, NO = plano_o(A, PL[parte], a, Y, L * .7, H * .7) if de is None else plano_l(A, PL[parte], (a, Y, de[0]), de[1], L * .7, H * .7); NO = uni(NO * V(*solta)) if de is None else NO; print('olho', (OC / K).round(1), NO.round(2)); _, MED = olho_p(m, nome, osso, OC, NO, L * K, H * K, giro, cor=cor, volta=volta, iris=iris, foco=foco, pup=pup, zoom=zoom, sobe=sobe, longe=longe, brilho=False); la, al = eixos(NO, giro); q = m.pecas[-1]; base = q['pinta']
    def pinta(t):
        base(t); d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ la / (L * K), d @ al / (H * K)
        if not rv.LIMPA: t.cor(BCO, np.hypot((u - foco[0] - brilho[0]) / brilho[2], (v - foco[1] - brilho[1]) / brilho[3]) < 1)
        return t.img
    q['pinta'] = pinta; return pinta, MED, OC, NO
BOCA_ = dict(feliz=.10, animado=.25, bravo=.08, triste=-.72, assustado=.15, desconfiado=-.76, piscadinha=0, dormindo=-.84, ferido=-.45)
def caras_n(brabo=0., abre=2.3, pup=1., f=1., triste=-.5):
    """Olho aceso com boca de verdade; f = quanto do queixo fecha a boca de todo."""
    C = caras_p(brabo, abre, pup, triste); C['dormindo'].update(abre=0., arco=.3, baixo=0); C['piscadinha'].update(pisca=1., arco=.6)
    for n, v in BOCA_.items(): C[n]['boca'] = round(v * f, 3)
    return C
def gira_n(n, g): return (float(n[0]) * g, float(-n[1]) * g, float(n[2]) * g)      # giro pequeno em volta da normal de um plano (a, Y, z)
# ---- jovem e adulto: bipedes de pose torta, cada braco com seus ossos
MASC_ = [(-1, 243), (24, 224), (58, 200), (94, 182), (124, 168), (120, 206), (104, 240), (76, 258), (44, 266), (20, 262), (8, 252), (-1, 256)]
def cara_c(t, a, Y, z, s, Y0, dz, BO, mascara=MASC_):
    """Pinta o rosto do Casquim em outra escala (batuque.rosto_c)."""
    b, y, w = abs(a) / s, (Y - Y0) / s + 233, (z - dz) / s + 30; t.cor(CJ); t.cor(CJE, (t.n[..., 1] < -.50) | (y > 300)); t.cor(MR_, (w > -10) & poli(b, y, mascara)); boca_p(t, b, y, (w > 40) & (y > 262), BO, 6., w < 114, (3., .8)); t.cor(CJ, (w > 98) & (y > 274) & (y < 283 - abs(b - 25) * 1.6)); return t.img
def musculo_(t, a, Y, z, L, W, linhas, w=1.5):
    """Peito creme com os gomos riscados: L = Ys, W = meias larguras; linhas = Ys dos riscos."""
    b = abs(a); f = (z > 6) & (Y > L[0]) & (Y < L[-1]) & (b < I(Y, L, W)); t.cor(CJ, f); t.cor(CJE, f & ((t.n[..., 1] < -.42) | (b > I(Y, L, W) - 3.5))); t.cor(CJF, f & (b < w * .6) & (Y > linhas[0] - 12)); [t.cor(CJF, f & (abs(Y - y - b * b * k) < w * .6) & (b < I(Y, L, W) - 5)) for y, k in zip(linhas, (-.010, .003, .003, .003, .003))]
def perneira_(v0=.06, v1=.46, meio=.13, w=.062, corte=.545):
    """Creme com um losango vermelho entre cada duas pontas; por dentro, sombra."""
    def f(t):
        u = ((t.u - meio + .125) % .25) - .125; s = np.clip((t.v - v0) / (v1 - v0), 0, 1); L = w * np.sin(np.pi * s ** .75) ** .8; t.cor(CJ); t.cor(CJE, (abs(((t.u + .125) % .25) - .125) < .018) & (t.v > .10) | (t.n[..., 1] < -.55)); t.cor(CJF, (abs(u) < L + .010) & (s > 0) & (s < 1)); t.cor(VM, (abs(u) < L) & (s > 0) & (s < 1)); t.cor(VME, (u > L * .35) & (u < L) & (s > 0) & (s < 1)); t.cor(CJE, t.v > corte); t.cor(CJF, t.v > corte + .12); return t.img
    return f
MAD = liso(c1('f6d7a4'), c1('cf9f66'), -.25)
def pele_a(t): t.cor(AZ); t.cor(AZE, (t.n[..., 1] < -.30) | (t.oc > .62)); return t.img
def junta_b(m, A, tronco, E, D):
    """Ossos dos dois bracos, cada um no seu lugar da ficha."""
    p = lambda q: tuple(A.p(*q))
    for s, J in (('_E', E), ('_D', D)):
        for n, pai, c in zip(('braco', 'antebraco', 'mao'), (tronco, 'braco' + s, 'antebraco' + s), J): m.osso(n + s, pai, p(c))
def rumo_b(A, J, s): d = lambda a, b: uni(V(*A.p(*b)) - V(*A.p(*a))) * V(1 if s == 'E' else -1, 1, 1); return tuple(d(J[0], J[1])), tuple(d(J[1], J[2]))
def mistura_d(a, b, w): return tuple(uni(V(*a) * (1 - w) + V(*b) * w))
class Torto:
    """anima_bipede para quem tem os dois bracos diferentes. RE, RD = (cima, frente) em repouso; r(E=, D=) aponta um ou os dois."""
    def __init__(s, m, A, E, D): s.m = m; s.A = A; s.R = {'E': rumo_b(A, E, 'E'), 'D': rumo_b(A, D, 'D')}
    def r(s, E=None, D=None, wE=1., wD=1.):
        o = {}
        for l, q, w in (('E', E, wE), ('D', D, wD)): c, f = s.R[l]; c, f = (c, f) if q is None else (mistura_d(c, q[0], w), mistura_d(f, q[1], w)); o |= aponta(s.m, l, c, f, q[2] if q and len(q) > 2 else None)
        return o
    def anima(s, golpe, mexe, tempos, dor, fim, festa, passo=20, pesado=0., cab=(0, 0, 0)):
        """dor = (E, D) no susto; fim = (E, D) no chao; festa(f, h, g) = pose dos bracos na vitoria."""
        from corpos import pula
        soma = lambda q, d: tuple(uni(V(*q) + V(*d)))
        def par_(f, k):                                                    # balanco macio em volta do repouso
            a, b = S(f, k), S(f, k, -.13); (cE, fE), (cD, fD) = s.R['E'], s.R['D']; q = .05 if k == 1 else .10; return s.r((soma(cE, (0, q * a, q * .6 * b)), soma(fE, (0, q * 1.3 * b, q * a))), (soma(cD, (0, q * b, -q * .6 * a)), soma(fD, (q * 1.2 * S(f, k, -.25), 0, q * 1.6 * b))))
        def dano(f): w = suave_(f / .14) * (1 - suave_((f - .5) / .5)); return s.r(dor[0], dor[1], w, w)
        def queda(f): w = suave_((f - .04) / .40); return s.r(fim[0], fim[1], w, w)
        def ataque(Z, pn): Z = {**Z, **par_(0, 1)}; return golpe(Z, pn)
        s.base = par_(0, 1); anima_bipede(s.m, ((.6, -.6, .3), (.3, -.3, .9)), queda='joelho', passo=passo, pesado=pesado, mexe=mexe, tempos=tempos, cenas=dict(ataque=ataque), troca=dict(espera=lambda f: par_(f, 1), andar=lambda f: par_(f, 1), dano=dano, queda=queda, vitoria=lambda f: (lambda hg: festa(f, *hg))(pula(f))))
def giro_g(*G):
    """Junta giros (x, y, z em graus, no mundo), o primeiro primeiro."""
    from corpos import quat, qmul
    q = (0., 0., 0., 1.)
    for g in G: q = qmul(quat(g), q)
    return q
def _leva(s, l, ponto, alvo, G=(0., 0., 0., 1.), polo=(.6, -1., -.2)):
    """Braco de tras para a frente: poe `ponto` (a, Y, z da ficha, preso na mao) em `alvo`, com a mao girada G em relacao ao tronco. polo = para onde o cotovelo aponta (x para fora)."""
    from corpos import qmul, inv, roda, vira
    e = 1 if l == 'E' else -1; o = {n[0]: n[2] for n in s.m.ossos}; S_, C, H0 = (V(*o[n + '_' + l]) for n in ('braco', 'antebraco', 'mao')); P = V(*s.A.p(*ponto)); Q = V(*s.A.p(*alvo)); H = Q - roda(G, P - H0); la, lb = np.linalg.norm(C - S_), np.linalg.norm(H0 - C); t = H - S_; D = np.linalg.norm(t); d = float(np.clip(D, abs(la - lb) * 1.03, (la + lb) * .995)); u = t / D
    s.falta = (t / D) * (d - D) / s.A.U * V(1, -1, 1)                      # quanto o alvo teve de ceder, em pontos da ficha
    c = (la * la + d * d - lb * lb) / (2 * d); h = np.sqrt(max(0, la * la - c * c)); k = V(polo[0] * e, polo[1], polo[2]); k = uni(k - u * (k @ u)); E = S_ + u * c + k * h; x = V(e, 1, 1); r = aponta(s.m, l, tuple((E - S_) * x), tuple((S_ + u * d - E) * x)); r['mao_' + l] = qmul(inv(qmul(r['braco_' + l], r['antebraco_' + l])), G); return r
Torto.leva = _leva
def _real(s, l, ponto, alvo, G, polo=(.6, -1., -.2)): s.leva(l, ponto, alvo, G, polo); return tuple(V(*alvo) + s.falta)      # onde o ponto chega de verdade
Torto.real = _real
def vira_g(de, para):
    """Giro que leva a direcao `de` (a, Y, z) ate `para`."""
    from corpos import vira
    f = lambda v: uni(V(v[0], -v[1], v[2])); return vira(f(de), f(para))
