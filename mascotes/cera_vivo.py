"""Pintura, olho e movimento da familia da Ceralume (993 a 996): cera creme com uma sombra rosada, lanterna dourada acesa, membrana ambar e olho vermelho. Nenhum abre a boca na arte.
Quatro: bicho de quatro patas cujos gestos natural e reacao tambem mantem os cascos plantados. prumo: a lanterna pendurada fica em pe, seja qual for o giro da asa."""
from campanula_vivo import *
from manta_vivo import _emenda
CE, CEE, SO, CA, CAE, ME, MEE, NE, VI, VIL, VIE, PV, PVE, FO_, FOE, FOL, TR, RO = map(c1, ('ffeedc', 'd3a5a4', '9c6a80', '6e4c66', '4a3048', 'ffc646', 'e98f3c', 'ffe08c', 'ffe88a', 'fffbdc', 'ffcf52', 'b9774e', '8a5236', 'ffd42a', 'ff8a1c', 'fffbc4', '4a1c28', 'f5b0a4'))
mecha_c, ouro_m, casca_, nerv_, goteja = mecha_(CE, CEE), mecha_(ME, MEE), duo(CA, CAE, -.3), duo(NE, MEE, -.2), duo(ME, MEE, -.6)
cera_ = lambda y=-.45, o=.62: duo(CE, CEE, y, o)
def vidro_(n=6, giro=0.):
    """Vidro aceso: claro no meio de cada face, ambar na beira e barras douradas."""
    def f(t): q = abs((t.u * n + giro) % 1 - .5); t.cor(VI); t.cor(VIL, (q < .26) & (t.v > .14) & (t.v < .84)); t.cor(VIE, (t.v < .07) | (t.v > .93)); t.cor(OR, q > .40); t.cor(ORE, q > .455); return t.img
    return f
def metal_(t): u = (t.u + .5) % 1 - .5; t.cor(OR); t.cor(ORE, (t.n[..., 1] < -.35) | canto(t, 1, .86)); t.cor(ORL, (abs(u + .09) < .035) & (t.n[..., 1] > -.1)); return t.img
def membrana_(t): w = abs(2 * t.u - 1); t.cor(ME); t.cor(MEE, t.v < .34 + .22 * w + .06 * np.cos(4 * np.pi * t.u)); return t.img
def chama_(t): q = abs((t.u * 4) % 1 - .5); t.cor(FO_); t.cor(FOE, (t.v > .74 + .10 * np.cos(8 * np.pi * t.u)) | (t.v < .07) | (q > .455)); t.cor(FOL, (q / .30) ** 2 + ((t.v - .30) / .17) ** 2 < 1); return t.img
def fitao_(t): t.cor(ME); t.cor(MEE, t.n[..., 1] < -.35); return t.img
def cauda_(t): q = abs((t.u * 5 + .06 * np.sin(5 * t.v)) % 1 - .5); t.cor(CE); t.cor(CEE, (t.n[..., 1] < -.45) | (q > .40 + .05 * t.v)); return t.img
def folha_c(t): t.cor(CE); t.cor(CEE, (t.n[..., 1] < -.30) | (t.n[..., 0] < -.55)); return t.img
def beira(M, n=2):
    """Risco no limite de uma regiao pintada: os pixels dela que encostam no resto."""
    e = M.copy()
    for _ in range(n): f = e.copy(); f[1:] &= e[:-1]; f[:-1] &= e[1:]; f[:, 1:] &= e[:, :-1]; f[:, :-1] &= e[:, 1:]; e = f
    return M & ~e
def arco_(t, a, Y, y, r, w, onde, meia=.75): d = np.hypot(a, Y - y); t.cor(TR, (abs(d - r) < w) & (Y < y - r * (1 - meia)) & onde)      # boquinha em arco, triste
BRASA = ((255, 150, 78), (222, 36, 52), (120, 8, 36))
def olho_c(m, A, PL, parte, nome, a, Y, L, H, giro=0, fecha=None, oval=False, solta=(.8, .6, 1.2), sobe=.005, longe=5.4, volta='ffeedc', z1=320, osso='cabeca'):
    """Olho vermelho de brasa, rente a pele; L, H = meias medidas do olho no desenho."""
    K = A.U
    def pt(a, Y): Z = np.linspace(z1, -30, 900); q = np.array([A.p(a, Y, z) for z in Z]); return q[np.argmax(PL[parte].campo(q) < 0)]
    OC = V(*pt(a, Y)); q = [V(*pt(a + x * L, Y + y * H)) for x, y in ((.7, 0), (-.7, 0), (0, -.7), (0, .7))]; NO = uni(np.cross(q[0] - q[1], q[2] - q[3])); NO = uni((NO if NO[2] > 0 else -NO) * V(*solta)); OC = OC + NO * max(0, max((x - OC) @ NO for x in q)); print('olho', OC.round(3), NO.round(2)); fecha = giro if fecha is None else fecha
    pinta, KO, _ = amendoa(m, osso, OC + NO * .001, NO, L * K, H * K, giro, 'de2434', volta, '2a0a18', (-.02, .0012, .0022, .0032, .0040), oval); MED = rv.medidas(nome, OC, NO, KO, iris=[list(x) for x in BRASA], longe=longe); MED['olho'] = rente(m, OC, NO, L * K, H * K, giro, KO, fecha, sobe, oval); return pinta, MED
def caras_c(brabo=.3, abre=1.7, triste=0., pup=.7, dorme=.42):
    C = rv.caras(dict(abre=abre, bravo=brabo, pupila=pup, boca=0, sorriso=0), feliz=dict(abre=abre * .62, arco=0, bravo=min(brabo, 0) - .1, baixo=.45), bravo=dict(bravo=1.1, abre=abre * .92), assustado=dict(bravo=triste, abre=abre + .3), triste=dict(bravo=-.8, abre=abre * .8), animado=dict(bravo=brabo * .4, abre=abre + .1), dormindo=dict(abre=.0, arco=dorme, bravo=0), piscadinha=dict(pisca=1., arco=dorme))
    for n, c in C.items(): c.update(boca=0, pupila=pup * {'assustado': .6, 'animado': 1.2}.get(n, 1))
    return C
def patas_(m, **o):
    """Esqueleto de quatro patas com pescoco (opcional) entre o tronco e a cabeca."""
    m.osso('quadril', None, o['quadril']); m.osso('tronco', 'quadril', o['tronco'])
    if 'pescoco' in o: m.osso('pescoco', 'tronco', o['pescoco'])
    m.osso('cabeca', 'pescoco' if 'pescoco' in o else 'tronco', o['cabeca'])
    for n, pai in (('braco', 'tronco'), ('antebraco', 'braco'), ('mao', 'antebraco'), ('coxa', 'quadril'), ('canela', 'coxa'), ('pe', 'canela')): m.osso(n, pai, o[n], True)
def perna_(nome, Y, F, T):
    """Osso de um ponto da perna: F, T = alturas do cotovelo e do pulso, na frente e atras."""
    N, H = (('braco', 'antebraco', 'mao'), F) if nome == 'pernaf' else (('coxa', 'canela', 'pe'), T); return N[int(Y > H[0]) + int(Y > H[1])]
class Quatro:
    """Anima as quatro patas e guarda o que falta para os gestos: espera, balanco e pernas."""
    def __init__(s, m, passo, mexe, tempos, espera={}, **k):
        s.m, s.mexe, s.d = m, {}, tempos.get('espera', 2.4); cenas = dict(k.pop('cenas', {})); s.extra = espera
        for o, v in mexe.items(): s.mexe.update({o: v} if o in [q[0] for q in m.ossos] else lados(o, v))
        def esp(Z, pn, P): s.pn, s.no = pn, P(); s.esp = lambda f: s.soma({**s.no, 'pos': (.010 * pn.H * S(f, 1, .1), 0, 0), 'baixa': .012 - .010 * S(f), 'quadril': (-.8 * S(f), 0, 0), 'tronco': (1.8 * S(f), 0, 0), 'cabeca': (-3 * S(f, 1, -.1), 5 * S(f, 1, .3), 0)}, s.extra); return s.esp
        anima_quadrupede(m, passo, mexe=mexe, tempos=tempos, cenas={'espera': esp, **cenas}, **k)
    def soma(s, a, b):
        R = dict(a)
        for o, v in b.items():
            if o in ('baixa', 'leva', 'salto'): R[o] = R.get(o, 0) + v
            elif o == 'pos': R[o] = tuple(V(*R.get(o, (0, 0, 0))) + V(*v))
            elif o[0] == '@': w = R.get(o, (0, 0, 0, 0, 1)); R[o] = (*[p + q for p, q in zip(w[:4], v[:4])], w[4])
            else: R[o] = qmul(quat(R.get(o, (0, 0, 0))), quat(v))
        return R
    def gesto(s, nome, quadros, *cenas):
        k = max(1, round(quadros / 24 / s.d)); D = cena((0, s.no), *[(q[0] / quadros, {**s.no, **q[1]}, *q[2:]) for q in cenas], (1, s.no)); nm = [o[0] for o in s.m.ossos]
        def f(t):
            p = s.soma(s.esp((t * k) % 1), D(t))
            for i, (o, v) in enumerate(s.mexe.items()): p[o] = qmul(quat(p.get(o, (0, 0, 0))), quat(tuple(x * S((t * k) % 1, 1, -.17 - .07 * (i % 3)) for x in v)))
            return {o: v for o, v in s.pn.resolve(p).items() if o in nm or o in ('pos', 'salto')}
        s.m.anim(nome, quadros / 24, f); s.m.gestos = {**getattr(s.m, 'gestos', {}), nome: k}
        if len(s.m.gestos) == 1: s.m.depois = [*getattr(s.m, 'depois', []), _emenda]
def prumo(m, *ossos):
    """O osso pendurado nao herda o giro dos pais: o giro dele nas poses vale a partir do prumo."""
    pai = {o[0]: o[1] for o in m.ossos}; nomes = [n for o in ossos for n in ((o,) if o in pai else (o + '_E', o + '_D'))]
    def f(m):
        if getattr(m, 'no_prumo', False): return
        m.no_prumo = True
        for _, _, P in m.anims:
            for p in P:
                for o in nomes:
                    g, a = quat((0, 0, 0)), pai[o]
                    while a: g = qmul(quat(p.get(a, (0, 0, 0))), g); a = pai[a]
                    p[o] = tuple(float(x) for x in qmul(inv(g), quat(p.get(o, (0, 0, 0)))))
    m.depois = [*getattr(m, 'depois', []), f]
