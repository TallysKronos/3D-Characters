"""Familia Gambalhote (098 a 101): gamba marionete de focinho de fosforo, orelhas de disco, cauda anelada que segura a cruzeta e cordas nas maos."""
from armadura import *
from corpos import inv, garras
GRAF, CINZA, BR, TEAL, ROSA = rampa('1c161b', '2e262c', '42383f', '5c5058'), rampa('3c3a3e', '545256', '6c6a6e', '868488'), rampa('a89c94', 'd4c8ba', 'f8f0de', 'fffaf0'), rampa('07484e', '0c6a70', '14868a', '3ca8a6'), rampa('a03c40', 'c85858', 'ec7872', 'fca49a')
MAD, TINTA, OLHO = rampa('8c5414', 'c08428', 'e8aa3c', 'fcd47c'), rampa('0c080a'), rampa('a86408', 'e8a01c', 'fcc848'); gr, cz, br, te, rs, md = liso(GRAF, .10), liso(CINZA, .10), liso(BR, .08), liso(TEAL, .10), liso(ROSA, .12), liso(MAD, .10)

def fios(m, lista, r=.0042, pinta=None, sobra=.60):
    """Cordas de marionete. lista: [(nome, osso A, ponto A, osso B, ponto B)], em par. Cada corda sao duas metades que se apontam em todo quadro:
    sobrepostas quando a mao chega perto, juntas quando ela se afasta."""
    G = []
    for nome, a, pa, b, pb in lista:
        pa, pb = V(*pa), V(*pb); m.osso(nome + 'a', a, pa, True); m.osso(nome + 'b', b, pb, True); G.append(nome)
        for o, p, q in ((nome + 'a', pa, pb), (nome + 'b', pb, pa)): vareta(m, o, p, p + (q - p) * sobra, r, pinta or md, True, 3)
    pai = {o[0]: o[1] for o in m.ossos}
    def ajusta(s):
        pos = {o[0]: o[2] for o in s.ossos}
        for _, _, poses in s.anims:
            for ps in poses:
                g, x = {}, {}
                for o, p, c in s.ossos:
                    if any(o[:len(n)] == n and o[len(n):len(n) + 2] in ('a_', 'b_') for n in G): g[o] = g[p]; x[o] = matriz(g[p]) @ (c - pos[p]) + x[p]; continue
                    q = quat(ps.get(o, (0, 0, 0))); g[o] = qmul(g[p], q) if p else q; x[o] = matriz(g[p]) @ (c - pos[p]) + x[p] if p else c
                for n in G:
                    for l in ('_E', '_D'):
                        A, B = n + 'a' + l, n + 'b' + l; d = x[B] - x[A]; d0 = pos[B] - pos[A]; ps[A] = qmul(inv(g[pai[A]]), vira(d0, d)); ps[B] = qmul(inv(g[pai[B]]), vira(-d0, -d))
                if 'pos' in ps and hasattr(s, 'saltos'): y = float(s.pose_pontos(ps)[:, 1].min()); ps['pos'] = (ps['pos'][0], ps['pos'][1] - min(0., y), ps['pos'][2])      # corda nao entra no chao
    m.depois = getattr(m, 'depois', []) + [ajusta]
def cara_gamba(t, z0=.045):
    """Mascara branca, olheira escura que sobe para tras, olho dourado meio fechado e sorriso com presa. Regua da 098."""
    a, y, z = abs(t.x), t.y, t.z; f = z > z0; t.cor(GRAF, luz=t.luz * .5 + .32); t.cor(BR, (z > z0 + .30 * np.clip(a - .05, 0, 1)) , luz=t.luz * .35 + .56); t.cor(BR, (a < .030 + .10 * (z - .0)) & (y > .72) & (z > -.03), luz=t.luz * .35 + .56)
    t.cor(TINTA, f & poli(a, y, [(.010, .672), (.030, .706), (.060, .742), (.110, .770), (.115, .700), (.070, .676), (.036, .664)]), luz=0.); t.cor(OLHO, f & poli(a, y, [(.020, .680), (.034, .694), (.072, .716), (.068, .694), (.040, .678)]), luz=.72); t.cor(TINTA, f & (((a - .047) / .0085) ** 2 + ((y - .694) / .012) ** 2 < 1), luz=0.); t.cor(BR, f & ((a - .052) ** 2 + (y - .699) ** 2 < .0036 ** 2), luz=.95)
    ym = .612 + .55 * np.clip(.150 - z, 0, .06); t.cor(TINTA, (z > .080) & (z < .205) & (abs(y - ym) < .0034), luz=0.); t.cor(GRAF, (z > .10) & (y < ym - .030), luz=.5); return t.img
CABECA = ('cabeca', 'bochecha', 'cenho', 'queixo', 'orbita', 'boca')
def cabeca_gamba(m, p, k=1., de=(0, .640, 0), para=(0, .640, 0), miolo=GRAF, aba=GRAF, topete=1.):
    """Cranio, bochecha, cenho, focinho comprido e orelhas de concha, tudo na pele; fosforo, topete e tufos por cima. Devolve a pintura do rosto.
    Desenhada na regua da 098 (olhos em y .694, orelha em .165, .748); k, de, para = tamanho e lugar."""
    de, para = V(*de), V(*para); L = lambda *P: [(*((V(*q[:3]) - de) * k + para), *[r * k for r in q[3:]]) for q in P]; H = (0, 1, 0)
    p.gomo('cabeca', L((0, .706, -.055, .066, .066), (0, .712, .010, .100, .102), (0, .694, .080, .086, .082), (0, .658, .145, .046, .048), (0, .636, .205, .028, .030), (0, .626, .262, .018, .018)), 'cabeca', .03 * k, frente=H, quad=2.4)
    p.gomo('bochecha', L((.062, .668, .035, .040), (.046, .640, .110, .026)), 'cabeca', .03 * k); p.gomo('cenho', L((.014, .716, .128, .013), (.052, .744, .098, .016), (.088, .766, .050, .012)), 'cabeca', .018 * k)
    p.gomo('queixo', L((0, .606, .070, .036, .024), (0, .600, .150, .017, .013)), 'cabeca', .014 * k, frente=H); p.gomo('orbita', L((.030, .690, .146, .013), (.072, .708, .098, .015)), 'cabeca', .012 * k, cava=True); p.gomo('boca', L((.006, .616, .205, .005), (.026, .616, .140, .006), (.052, .640, .095, .005)), 'cabeca', .008 * k, cava=True)
    c, e = L((.168, .762, -.012))[0], uni(V(.34, .06, 1)); p.disco('orelha', c, e, .100 * k, .040 * k, 'orelha', une=.022 * k); p.disco('miolo', V(*c) + e * .034 * k, e, .074 * k, .034 * k, 'orelha', une=.014 * k, cava=True)
    for z0, z1, r0, r1 in ((.240, .345, .0215, .0180), (.330, .410, .0160, .0140)): m.tubo('cabeca', L((0, .626, z0, r0, r0), (0, .626, z1, r1, r1)), md, 8, H)
    for z in (.258, .336, .347): m.tubo('cabeca', L((0, .626, z - .008, .0235, .0235), (0, .626, z + .008, .0235, .0235)), md, 8, H)
    m.tubo('cabeca', L((0, .626, .400, .017, .017), (0, .626, .420, .025, .025), (0, .626, .442, .019, .019), (0, .626, .452, 0, 0)), rs, 8, H)
    for (a, b, c_, r, par) in (((0, .770, .085), (0, .872, .070), (0, .960, -.020), .040, False), ((0, .800, .030), (0, .880, -.020), (0, .925, -.120), .038, False), ((.026, .780, .065), (.052, .860, .040), (.080, .930, -.045), .034, True), ((.048, .775, .015), (.086, .825, -.030), (.120, .865, -.110), .030, True)): A, B, C = (V(*q) for q in L(a, b, c_)); mecha(m, 'cabeca', A, A + (B - A) * topete, A + (C - A) * topete, r * k, br if r > .031 else gr, par, .55, 6, (1, 0, 0) if not par else (0, 0, 1))
    mecha(m, 'cabeca', *[V(*q) for q in L((.080, .670, .030), (.118, .645, .000), (.140, .610, -.050))], .026 * k, br, True, .5, 5); garras(m, 'cabeca', [tuple(L((.019, .618, .196), (.022, .594, .200)))], .0075 * k, br)
    def rosto(t):
        """Pinta os gomos da cabeca; o resto do corpo fica como estava."""
        q = (t.p - para) / k + de; a, y, z = abs(q[..., 0]), q[..., 1], q[..., 2]; cab = t.eh(*CABECA); f = cab & (z > .045); C = lambda r, o, luz: t.cor(r, cab & o, luz)
        C(GRAF, z > -9, t.luz); C(BR, (z > .040 + .30 * np.clip(a - .05, 0, 1)) | ((a < .034 + .10 * z) & (y > .72) & (z > -.03)), t.luz * .55 + .42)
        C(TINTA, f & poli(a, y, [(.010, .672), (.030, .708), (.060, .744), (.112, .774), (.118, .700), (.070, .674), (.036, .662)]), 0.); C(OLHO, f & poli(a, y, [(.018, .679), (.034, .697), (.076, .722), (.071, .694), (.040, .676)]), .60 + 6 * (.70 - y)); C(TINTA, f & (((a - .048) / .0085) ** 2 + ((y - .695) / .013) ** 2 < 1), 0.); C(BR, f & ((a - .053) ** 2 + (y - .701) ** 2 < .0042 ** 2), .95)
        C(TINTA, t.eh('boca') & (t.oc > .15), 0.); C(GRAF, (y < .585) & (z < .10), t.luz); o = t.eh('orelha', 'miolo'); t.cor(aba, o, t.luz); q2 = np.stack([abs(t.p[..., 0]), t.p[..., 1], t.p[..., 2]], -1) - V(*c); q2 = q2 - (q2 @ e)[..., None] * e; t.cor(miolo, o & (np.linalg.norm(q2, axis=-1) < .076 * k) & (np.stack([abs(t.n[..., 0]) * np.sign(t.n[..., 0] * t.p[..., 0]), t.n[..., 1], t.n[..., 2]], -1) @ e > -.3), t.luz + (.10 if miolo is not aba else -.06)); return t
    return rosto, L
def anelada(t):
    t.cor(ROSA, luz=t.luz * .5 + .34); return t.img
def aneis(k):
    def f(t): t.cor(ROSA, luz=t.luz * .5 + .34); t.cor(ROSA, (t.v * k) % 1 < .16, luz=.12); return t.img
    return f
def cruzeta(m, osso, c, L=.115, inclina=.16):
    """Cruz de varetas com o no da cauda por cima."""
    c = V(*c); vareta(m, osso, c + V(-L, -L * inclina, .02), c + V(L, L * inclina, -.02), .0145, md, False, 5); vareta(m, osso, c + V(-L * .82, L * inclina, -.035), c + V(L * .82, -L * inclina, .035), .0145, md, False, 5)
    aro(m, osso, c + V(0, .022, 0), .030, .030, .020, rs, 8, (.3, .4, 1)); [aro(m, osso, c + V(d, 0, 0), .020, .022, .0065, md, 7, (1, 0, 0)) for d in (-.012, .012)]
def mao_aberta(m, p, d, cima=(0, 1, 0), k=1.):
    """Quatro dedos compridos e um polegar, rosados, com no na junta e ponta fina; a palma e da pele. d = direcao dos dedos."""
    p, d = V(*p), uni(V(*d)); l = uni(np.cross(d, V(*cima))); l2 = np.cross(l, d)
    for a, L, s in ((-.52, .078, 0), (-.16, .096, 0), (.20, .094, 0), (.56, .076, 0), (1.25, .056, .012)): e = uni(d * np.cos(a) + l2 * np.sin(a)); b = p + d * (.030 - s) * k + l2 * .034 * k * a * 1.1; m.tubo('mao', [(*(b - e * .012 * k), .0105 * k, .0105 * k), (*(b + e * L * .30 * k + l * .008 * k), .0100 * k, .0100 * k), (*(b + e * L * .58 * k + l * .012 * k), .0125 * k, .0125 * k), (*(b + e * L * k - l * .012 * k), .0045 * k, .0045 * k)], rs, 5, tuple(l), True, tampa=False)
def bandeirolas(m, nome, pai, p, k=1., s=-1):
    """Dois retalhos rasgados (teal e coral) presos num no de ouro."""
    p = V(*p); m.osso(nome, pai, p); bola(m, nome, p, .026 * k, md, n=6)
    for (x, y, z), c in (((.13 * s, -.115, .0), TEAL), ((.045 * s, -.165, .012), ROSA)): e = V(x, y, z) * k; l = uni(np.cross(e, V(0, 0, 1))) * .040 * k; m.placa(nome, [p, p + e * .55 + l, p + e * 1.05 + l * .9, p + e * .82 + l * .1, p + e * .96 - l * .7, p + e * .5 - l * .7], liso(c, .06), liso(c, -.05), (0, 0, 1), livre=True)
