"""Pintura, olho e movimento da familia do Fuligato (1005 a 1008): fumaca roxa com uma sombra, franja e listras creme, vermelho de cordao e olho amarelo. So o adulto abre a boca na arte.
copa: abre, fecha e inclina a sombrinha pelas varetas. desliza_em: leva um osso para dentro ou para fora num gesto."""
from cofre_vivo import *
from argila import curva
from lowpoly import vira
FU, FUE, FUF, FUD, CC, CCE, CV_, CVE, CVL, OU, OUE, LIN, BOC, NAR = map(c1, ('76507f', '452f52', '33203f', '8e659a', 'f9e4cb', 'cfb1a0', 'e5304a', '9c1c3c', 'ff9aa2', 'dc962c', '9a5c18', 'e2606c', '5a1230', '1c1022'))
fumo_, face_, creme_, cordao_, fio_, ouro_f = duo(FU, FUE, -.05, .27), liso(FUF, FUF), duo(CC, CCE, -.30, 9), liso(CV_, CVE, -.25, CVL, .955), liso(CV_, CVE, -.2), liso(OU, OUE, -.2)
def rolo_(t): """Rolo de fumaca: a sombra e uma lua larga embaixo."""; t.cor(FU); t.cor(FUE, t.n[..., 1] + .30 * t.n[..., 0] < .06); return t.img
def franja_(t): t.cor(CC); t.cor(CCE, t.v > .93); t.cor(CCE, (t.n[..., 1] < -.12) & (t.v > .84)); return t.img
def orelha_(t): t.cor(FU); t.cor(FUE, (t.u > .60) & (t.u < .93)); t.cor(FUE, (t.u > .02) & (t.u < .16)); return t.img
def pano_(fase=0., corte=.70):
    """Pano roxo com rasgos creme em pontas a partir da beira."""
    def f(t):
        q = abs((t.u * 2.5 + fase) % 1 - .5) * 2; r = abs((t.u * 5 + fase * 1.7 + .3) % 1 - .5) * 2; t.cor(FU); t.cor(FUE, t.v < .22 + .10 * q); t.cor(CC, t.v > corte + .34 * q - .10 * r); t.cor(CCE, (t.v > corte + .34 * q - .10 * r) & (t.v > .955)); return t.img
    return f
def trecho(a, Y, z, P):
    """Quanto se andou, em pixels do desenho, ao longo do caminho P ate o ponto mais perto de cada pixel: listras que dao a volta na perna."""
    X = np.stack([a, Y, z], -1); m_, s, L = np.full(a.shape, 1e9), np.zeros(a.shape), 0.
    for p, q in zip(P, P[1:]):
        p, q = np.array(p, float), np.array(q, float); d = q - p; l = np.linalg.norm(d); k = np.clip((X - p) @ d / (l * l), 0, 1); e = np.linalg.norm(X - p - k[..., None] * d, axis=-1); b = e < m_; m_ = np.where(b, e, m_); s = np.where(b, L + k * l, s); L += l
    return s
def voltas_(A, parte='fumo', k=.18):
    """Sombra que segue cada volta da massa de fumaca: escurece a metade de baixo do rolo mais perto do pixel, entao a divisa entre dois rolos fica nitida."""
    S_ = [(np.array(p[:3], float), np.array(q[:3], float), (p[3] + p[4]) / 2, (q[3] + q[4]) / 2) for nome, pts, *_ in A.G[parte] for p, q in zip(pts, pts[1:])]
    def f(t):
        X = np.stack([abs(t.x), t.y, t.z], -1); m_, v = np.full(t.x.shape, 1e9), np.zeros(t.x.shape)
        for p, q, a, b in S_:
            d = q - p; w = np.clip((X - p) @ d / max(d @ d, 1e-9), 0, 1); c = p + w[..., None] * d; r = a + (b - a) * w; e = np.linalg.norm(X - c, axis=-1) / r; o = e < m_; m_ = np.where(o, e, m_); v = np.where(o, (c[..., 1] - X[..., 1]) / r + .22 * (X[..., 0] - c[..., 0]) / r, v)
        t.cor(FU); t.cor(FUE, (v > k) | (t.n[..., 1] < -.35)); return t.img
    return f
def corte(A, tag, *P):
    """Onde (0 a 1) um rolo passa mais perto de cada ponto P: serve de divisa entre os ossos."""
    G = next(g for t, g, *_ in A.F if t == tag); v = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=2).max(1))]; v = v / v[-1]; C = G[:, :-1].mean(1); return tuple(round(float(v[np.argmin(np.linalg.norm(C - A.p(*p), axis=1))]), 3) for p in P)
def copa_ossos(m, A, H, N, pai='vara'):
    """Ossos da sombrinha: copa no miolo, uma vareta por ponta e um pingo pendurado em cada uma. Devolve os graus de cada vareta em volta do miolo (0 = frente)."""
    m.osso('copa', pai, tuple(A.p(*H)))
    for i, (P, _) in enumerate(N): e = [True] if P[0] > 1 else []; m.osso(f'raio{i}', 'copa', tuple(A.p(*H)), *e); m.osso(f'gota{i}', f'raio{i}', tuple(A.p(*P)), *e)
    return [float(np.degrees(np.arctan2(P[0], P[2] - H[2]))) for P, _ in N]
def copa_folhas(n, pano=.9): return {**{f'pano{i}': u1('raio1', pano_(.31 * i), pano) for i in range(n - 1)}, **{f'vara{i}': u1(f'raio{i}', cordao_, .6) for i in range(n)}, **{f'no{i}': u1(f'raio{i}', cordao_, .6) for i in range(n)}, **{f'fio{i}': u1(f'gota{i}', fio_, .5) for i in range(n)}, **{f'pingo{i}': u1(f'gota{i}', cordao_, .7) for i in range(n)}, 'no': u1('copa', cordao_, .7), 'cabo': u1('vara', liso(CVE, CVE), .5)}
class Copa:
    """fecha(g): desce as varetas g graus (negativo abre mais); peso = quanto cada uma acompanha, da frente para tras."""
    def __init__(s, m, A, H, graus, peso=(1., 1, 1, 1, 1)):
        s.g, s.w = graus, peso; s.reparte(m, A.p(*H))
    def reparte(s, m, c):
        """Cada ponto do pano segue as duas varetas vizinhas; |x| porque o meio de tras pode cair em -0 e virar frente."""
        nm = [o[0] for o in m.ossos]; k = np.array([nm.index(f'raio{i}' if f'raio{i}' in nm else f'raio{i}_E') for i in range(len(s.g))])
        for q in m.pecas:
            if q.get('osso') != 'raio1' or 'carta' not in q: continue
            P = q['carta'] - c; w = np.degrees(np.arctan2(abs(P[..., 0]), P[..., 2])); x = np.interp(w, s.g, np.arange(len(s.g))); i = np.clip(x.astype(int), 0, len(s.g) - 2); f = x - i; q['J'] = np.stack([k[i], k[i + 1], k[i] * 0], -1); q['W'] = np.stack([1 - f, f, f * 0], -1).round(3)
    def __call__(s, g=0., x=0., y=0., z=0.):
        R = {'vara': (x, y, z)}
        for i, (t, w) in enumerate(zip(s.g, s.w)):
            h, c, n = np.radians(g * w) / 2, np.cos(np.radians(t)), np.sin(np.radians(t)); q = (float(c * np.sin(h)), 0., float(-n * np.sin(h)), float(np.cos(h))); R.update({f'raio{i}': q} if i in (0, len(s.g) - 1) else espelha(f'raio{i}', q))
        return R
    def gotas(s): return [f'gota{i}' for i in range(len(s.g))]
class Fiapo(Maquina):
    """Quem flutua: a altura de `pos` vira salto, porque o ponto mais baixo e sempre levado ao chao."""
    def resolve(s, ps): r = super().resolve(ps); x, y, z = r['pos']; r['pos'] = (x, 0., z); r['salto'] += max(0., y); return r
def desliza_em(m, osso, **clipes):
    """clipes[nome](t) = (x, y, z) em metros: o osso (em par) sai do lugar nesse gesto e fica parado nos outros."""
    def f(m):
        for n, _, P in m.anims:
            for i, p in enumerate(P):
                v = clipes[n](i / max(1, len(P) - 1)) if n in clipes else (0, 0, 0)
                for e, l in (('_E', 1), ('_D', -1)): p['~' + osso + e] = (float(v[0] * l), float(v[1]), float(v[2]))
    m.depois = [*getattr(m, 'depois', []), f]      # por ultimo: a emenda dos gestos so entende giros
def olho_l(*a, aperta=(.88, .74), **k):
    """Amendoa amarela lisa e em pe, sem pupila."""
    pinta, MED = olho_f(*a, volta='33203f', cor='ffd81c', iris=((255, 224, 40), (255, 214, 24), (250, 196, 14)), **k); O = MED['olho']; O[2], O[3] = [round(x * aperta[0], 5) for x in O[2]], [round(x * aperta[1], 5) for x in O[3]]; return pinta, MED
def bigodes(m, A, L, w=1.):
    """Fios sem espessura (nao ganham contorno grosso), um de frente e um de lado; L = [pontos (a, Y, z)]."""
    for P in L:
        C = curva([(*q, 0) for q in P], 2)[:, :3]; k = np.linspace(1, .15, len(C)) * w
        for olha in ((0, .3, 1), (1, .3, 0)): m.placa('cabeca', [A.p(a, Y - e, z) for (a, Y, z), e in zip(C, k)] + [A.p(a, Y + e, z) for (a, Y, z), e in zip(C[::-1], k[::-1])], lambda t: (t.cor(NAR), t.img)[-1], olha=olha, par=True, dens=.5)
OLHO_G = ((255, 238, 84), (250, 208, 16), (206, 148, 6))
def olho_g(m, A, PL, nome, a, Y, L, H, giro=0, fecha=None, volta='76507f', solta=(.8, .5, 1.2), sobe=.005, longe=5.6, aperta=(.86, .70), parte='cabeca', z1=320):
    """Olho amarelo de gato, com pupila em fenda, rente a pele do rosto."""
    K = A.U
    def pt(a, Y): Z = np.linspace(z1, -30, 900); q = np.array([A.p(a, Y, z) for z in Z]); return q[np.argmax(PL[parte].campo(q) < 0)]
    OC = V(*pt(a, Y)); q = [V(*pt(a + x * L, Y + y * H)) for x, y in ((.7, 0), (-.7, 0), (0, -.7), (0, .7))]; NO = uni(np.cross(q[0] - q[1], q[2] - q[3])); NO = uni((NO if NO[2] > 0 else -NO) * V(*solta)); OC = OC + NO * max(0, max((x - OC) @ NO for x in q)); print('olho', OC.round(3), NO.round(2)); fecha = giro if fecha is None else fecha
    base, KO, _ = amendoa(m, 'cabeca', OC + NO * .001, NO, L * K, H * K, giro, 'ffd81c', volta, '1c0f20', (-.02, .0012, .0022, .0032, .0040), False); MED = rv.medidas(nome, OC, NO, KO, iris=[list(x) for x in OLHO_G], longe=longe); MED['olho'] = O = rente(m, OC, NO, L * K, H * K, giro, KO, fecha, sobe, False); la, al = eixos(NO, giro); q = m.pecas[-1]
    def pinta(t):
        base(t)
        if not rv.LIMPA: d = np.stack([abs(t.x), t.y, t.z], -1) - OC; u, v = d @ la / (L * K), d @ al / (H * K); t.cor(c1('ffd81c'), np.maximum(abs(v) / np.maximum(1 - abs(u) ** 1.75, 1e-3), abs(u)) < .86); t.cor(NAR, np.hypot(u / .12, v / .70) < 1)
        return t.img
    q['pinta'] = pinta; O[2], O[3] = [round(x * aperta[0], 5) for x in O[2]], [round(x * aperta[1], 5) for x in O[3]]; return pinta, MED
