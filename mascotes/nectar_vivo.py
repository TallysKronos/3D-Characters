"""Pintura, olho e movimento da familia da Luarosa (1033 a 1036): petala creme com sombra lilas, fita roxa por fora e rosa por dentro, vidro cor-de-rosa com reflexos brancos, viseira preta e olho amarelo aceso. Flutuam: 'salto' e a altura do voo.
olho_p: olho aceso, sem branco, que o jogo abre e fecha; serve tambem para a familia da rocha (rocha_vivo.py)."""
from truque_vivo import *
from vivo import amendoa
CR, CRE, CRF, CRC, RX, RXE, RXC, RS, RSE, RSC, VI, VIE, VIC, BCO, PRE, AM, OU, OUE, OUC, VD, VDE, VDC, LU, LUE, TRN, CTN = map(c1, ('f8e8ea', 'cfaccb', 'a07bb0', 'fffafa', 'a45ae6', '763ab0', 'c58cfa', 'f8699f', 'd94b86', 'ffa2c8', 'f0609d', 'cf4180', 'ffabd0', 'ffffff', '1b1719', 'ffd83a', 'f3c21c', 'b98512', 'fff0a0', '84d3b0', '4f9f84', 'c2f0d8', 'fbe88c', 'd9a85a', '8f5a34', '4b2350'))
AMAR = ((255, 226, 84), (255, 214, 48), (120, 72, 6))
ouro_, folhinha_, verde_ = liso(OU, OUE, -.25, OUC, .93), liso(VD, VDE, -.25, VDC, .93), liso(VD, VDE, -.2)
def petala_(t):
    """Petala: creme, beira de baixo lilas e um risco escuro onde uma encosta na outra."""
    x, f = np.sin(2 * np.pi * t.u), np.cos(2 * np.pi * t.u); t.cor(CR); t.cor(CRE, (t.v > .86) | (abs(x) > .84) | (f < -.05) | (t.n[..., 1] < -.55)); t.cor(CRC, (np.hypot((x + .28) / .30, (t.v - .50) / .13) < 1) & (f > 0)); t.cor(CRF, (abs(x) > .95) | (f < -.35)); return t.img
def vinco(t, L, cor=CRF, oc=.10, w=1):
    """Risco no fundo da dobra entre dois gomos da pele: onde muda o dono do pixel e a pele afunda."""
    q = sum((i + 1) * t.eh(x) for i, x in enumerate(L)); b = np.zeros(q.shape, bool)
    for e in (0, 1):
        for k in range(1, w + 1): r = np.zeros_like(b); d = np.take(q, range(k, q.shape[e]), e) != np.take(q, range(q.shape[e] - k), e); s = [slice(None)] * 2; s[e] = slice(0, q.shape[e] - k); r[tuple(s)] = d; b |= r
    t.cor(CRE, t.oc > oc + .30); t.cor(cor, b & (t.oc > oc))
def nuvem_(t): t.cor(CR); t.cor(CRE, t.n[..., 1] < -.18); t.cor(CRC, t.n @ uni(V(-.35, .80, .48)) > .955); return t.img
def fita_(v0=.60, v1=.86, sombra=0.):
    """Fita de duas faces: roxa por fora, rosa por dentro; perto do caracol (v0 a v1) o rosa afina e some."""
    def f(t):
        u = t.u; fora = u < .5; k = np.clip((t.v - v0) / (v1 - v0), 0, 1); k = k * k * (3 - 2 * k); d = abs(u - .75) / .25; t.cor(RX); t.cor(RXE, fora & ((abs(u - .25) > .200) | (t.n[..., 1] < -.55))); t.cor(RXC, fora & (abs(u - .25) < .075) & (t.n[..., 1] > .45)); t.cor(RXE, ~fora)
        r = ~fora & (d < 1 - k); t.cor(RS, r); t.cor(RSE, r & ((d > (1 - k) * .72) | (t.v < .16))); t.cor(CTN, ~fora & (abs(d - (1 - k)) < .035) & (k < .97)); return t.img
    return f
def antena_(t): t.cor(RX); t.cor(RXE, (t.n[..., 1] < -.25) | (t.u > .56) & (t.u < .94)); t.cor(RXC, t.n @ LUZ > .93); return t.img
def tent_(t): t.cor(c1('ff86b8')); t.cor(RSE, t.n[..., 1] < -.30); t.cor(c1('ffd3e6'), abs(t.u - .86) < .045); return t.img
def _oval(d, e, w, h, g): g = np.radians(g); c, s = np.cos(g), np.sin(g); return ((d * c + e * s) / w) ** 2 + ((e * c - d * s) / h) ** 2
def vidro_(A, perfil, sombra, manchas, bolhas=(), r2=1., luz=(-.93, -.80)):
    """Vidro cheio de nectar. sombra(graus) = ate que altura a saia faz sombra; manchas = [(graus, Y, meia largura, meia altura, giro)] em relacao a cada uma das quatro vistas; bolhas = [(graus, Y, raio)] de verdade."""
    PX, PY = [q[1] for q in perfil], [q[0] for q in perfil]
    def f(t):
        a, Y, z = P_(A, t); g = np.degrees(np.arctan2(a, z / r2)); R = np.interp(Y, PY, PX); dg = lambda x: ((g - x + 180) % 360 - 180) * np.pi / 180 * R; t.cor(VI); t.cor(VIE, Y < sombra(g)); t.cor(VIC, (t.n[..., 1] > luz[0]) & (t.n[..., 1] < luz[1]))
        for x, y, r in bolhas: d = np.hypot(dg(x), Y - y); t.cor(VIC, d < r); t.cor(VI, d < r - 1.7); t.cor(BCO, np.hypot(dg(x) + r * .30, Y - y + r * .32) < r * .27)
        for v in (0, 90, 180, 270):
            for x, y, w, h, k in manchas: t.cor(BCO, _oval(dg(v + x), Y - y, w, h, k) < 1)
        return t.img
    return f
def ponto(A, pele, a, Y, z1=300): q = np.array([A.p(a, Y, z) for z in np.linspace(z1, -80, 1200)]); return V(*q[np.argmax(pele.campo(q) < 0)])
def plano_o(A, pele, a, Y, L, H, z1=300):
    """Ponto e direcao do plano do olho encostado na pele."""
    O = ponto(A, pele, a, Y, z1); q = [ponto(A, pele, a + x * L, Y + y * H, z1) for x, y in ((.8, 0), (-.8, 0), (0, -.8), (0, .8))]; n = uni(np.cross(q[0] - q[1], q[2] - q[3])); n = n if n[2] > 0 else -n; return O + n * max(0, max((x - O) @ n for x in q)), n
def olho_p(m, nome, osso, OC, NO, L, H, giro=0, cor='ffd83a', volta='1b1719', iris=AMAR, foco=(0, 0), zoom=1.06, pup=None, sobe=.0016, longe=5., arco=False, brilho=True):
    """Olho aceso oval, sem branco: a folha tem o tamanho da iris. L, H em metros; foco = para onde a pupila olha, em partes de L e H; zoom > 1 = a iris passa da folha e so a pupila se move; arco = olho sorrindo, pintado no fundo, que aparece quando o jogo fecha o olho."""
    _, k, _ = amendoa(m, osso, OC, NO, L, H, giro, cor, volta, oval=True); la, al = eixos(NO, giro); NO = uni(V(*NO)); k2 = k * zoom; s = .070 * k / L; f = lambda v: [round(float(x), 5) for x in v]
    def pinta(t):
        d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ la / L, d @ al / H; t.cor(c1(volta))
        if arco: r = np.hypot(u / .84, (v - .30) / .72); t.cor(c1(cor), (abs(r - .82) < .20) & (v < .22)); return t.img
        if not rv.LIMPA:
            t.cor(c1(cor), np.hypot(u, v) < .97)
            if pup: t.cor(c1(volta), np.hypot((u - foco[0]) / pup[0], (v - foco[1]) / pup[1]) < 1)
            if brilho: t.cor(BCO, np.hypot((u - .30) / .24, (v - .40) / .22) < 1)
        return t.img
    m.pecas.pop(); m.placa(osso, [OC + NO * sobe + la * L * np.cos(g) + al * H * np.sin(g) for g in np.linspace(0, 2 * np.pi, 25)[:-1]], pinta, olha=tuple(NO), par=True, dens=5.)
    MED = rv.medidas(nome, OC, NO, k2, iris=[list(x) for x in iris], longe=longe); c = OC + la * foco[0] * L + al * foco[1] * H; MED['olho'] = [f(c + la * .026 * k2 / s + al * .002 * k2), f(NO), f(la * s), f(al)]; return pinta, MED
def caras_p(brabo=0., abre=2.3, pup=.05, triste=-.5, fecha=None):
    """Caras do olho aceso. Fechado de todo ele some na viseira: dormindo e feliz deixam uma fresta. fecha = olho que vive em arco: so abre quando o susto manda."""
    C = caras_g(brabo, abre, pup, .3, triste)
    if fecha:
        for n in ('neutro', 'feliz', 'dormindo', 'desconfiado', 'ferido', 'piscadinha'): C[n].update(abre=0., arco=1., bravo=0, baixo=0, pisca=0)
        C['piscadinha'].update(abre=abre * .9, arco=1., pisca=1.); C['animado'].update(abre=abre * .75, baixo=0); C['triste'].update(abre=abre * .42); C['bravo'].update(abre=abre * .55)
    else: C['dormindo'].update(abre=.30, arco=0, bravo=0, baixo=.5); C['feliz'].update(abre=abre * .72, baixo=.72); C['piscadinha'].update(pisca=.86, arco=0); C['ferido'].update(abre=.42, bravo=-.5)
    for n, c in C.items(): c['boca'] = 0
    return C
def elos(A, L, fr, n=60):
    """Pontos (a, Y, z) da fita nas fracoes fr do comprimento, para por ossos."""
    from argila import curva
    C = curva([q[:3] for q in L], 8); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; return [tuple(np.interp(f * s[-1], s, C[:, i]) for i in range(3)) for f in fr]
def corrente(m, A, nome, pai, L, fr, raiz=None, fim=None):
    """Cria os ossos nome1, nome2... em par ao longo da fita e devolve a lista para cadeia()."""
    P = elos(A, L, fr); a = pai; R = [(0, raiz)] if raiz else []
    for i, (f, q) in enumerate(zip(fr, P)): m.osso(f'{nome}{i + 1}', a, tuple(A.p(*q)), True); a = f'{nome}{i + 1}'; R.append((f if raiz or i else 0, a + '_E'))
    return R + ([(1, fim)] if fim else [])
def vezes(P, k):
    """A mesma pose com k da forca (1 = inteira)."""
    return {o: v if not hasattr(v, '__len__') else tuple(k * e for e in v) if len(v) == 3 else (*[k * e for e in v[:3]], *v[3:]) if len(v) == 5 else mistura((0, 0, 0), v, k) for o, v in P.items()}
class Flor(Maquina):
    """Flutuante de fitas. cad = {letra: quantos ossos}; F0 = altura do voo em metros."""
    def __init__(s, m, F0, cad): super().__init__(m, {}); s.F0, s.cad = F0, cad
    def c(s, k, x=0, y=0, z=0, q=0., de=0): return {o: v for i in range(de, s.cad[k]) for o, v in lados(f'{k}{i + 1}', tuple(e * (1 + q * (i - de)) for e in (x, y, z))).items()}
    def onda(s, t, f=1.):
        """Onda que nasce no corpo e chega atrasada a ponta."""
        R = {}
        for j, (k, n) in enumerate(s.cad.items()):
            for i in range(n): e = f * (1.6 + .9 * i) * 4 / (3 + n); R.update(lados(f'{k}{i + 1}', (e * .8 * S(t, 1, -.08 * i + .13 * j), 0, e * S(t, 1, -.10 * i - .05 + .2 * j))))
        return R
    def som(s, *D):
        R = D[0]
        for d in D[1:]: R = s.soma(R, d)
        return R
    def clipes(s, dur, golpe, mexe=lambda t, f: {}, voa={}, dor={}, festa=lambda t, h: {}, murcha={}, gira=360, inclina=12):
        F, no = s.F0, s.no; tudo = lambda t, f=1.: s.som(s.onda(t, f), mexe(t, f))
        esp = lambda t: s.som({**no, 'salto': F * (1 + .20 * S(t)), 'pos': (.10 * F * S(t, 1, .25), 0, 0), 'quadril': (1.6 * S(t, 1, .1), 0, 2.2 * S(t, 1, .2)), 'cabeca': (-2 * S(t, 1, -.08), 3 * S(t, 1, .3), -1.4 * S(t, 1, .12))}, tudo(t)); Z = esp(0)
        andar = lambda t: s.som({**no, 'salto': F * (1.1 + .30 * S(t, 1, .1)), 'quadril': (inclina + 3 * S(t), 0, 4 * S(t, 1, .2)), 'cabeca': (-inclina * .6 - 3 * S(t, 1, -.12), 0, -3 * S(t, 1, .1))}, voa, tudo(t, 2.4))
        bate = s.som({**no, 'salto': F * 1.5, 'pos': (0, 0, -1.1 * F), 'quadril': (-17, 8, 8), 'cabeca': (-8, -8, 4)}, dor); dano = cena((0, Z), (.20, bate, 'reto'), (.40, s.som({**no, 'salto': F * .55, 'pos': (0, 0, -.8 * F), 'quadril': (8, -5, -6), 'cabeca': (7, 4, -3)}, vezes(dor, -.7))), (.66, s.som({**no, 'salto': F * 1.1, 'pos': (0, 0, -.3 * F), 'quadril': (-3, 0, 3)}, vezes(dor, .3))), (1, Z))
        def vitoria(t): w = t * t * (3 - 2 * t); h = np.sin(np.pi * t) ** 2; return s.som({**Z, 'salto': F * (1.2 + 1.7 * h), 'quadril': (-5 * h, gira * w, 5 * S(t, 2) * h), 'cabeca': (-6 * h, 0, 0)}, festa(t, h), s.onda((2 * t) % 1, 1.5 * h))
        fim = s.som({**no, 'salto': 0., 'quadril': (0, 0, 0)}, murcha); queda = cena((0, Z), (.12, s.som({**no, 'salto': F * 1.6, 'quadril': (-11, 0, -8), 'cabeca': (-7, 0, -4)}, dor), 'suave'), (.32, s.som({**no, 'salto': F * 1.3, 'quadril': (3, 0, 7), 'cabeca': (4, 0, 4)}, s.onda(.25, 2.))), (.56, {**fim, 'salto': 0.}, 'cai'), (.66, {**vezes(fim, .72), 'salto': F * .10}, 'bate'), (.77, fim), (1, fim))
        s.faz(dur, espera=esp, andar=andar, ataque=golpe(Z), dano=dano, vitoria=vitoria, queda=queda); return Z
