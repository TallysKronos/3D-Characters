"""Volume do Tinim (1037), medido em dex/pranchas/1037_3d.png: a = X - 416, Y da frente, chao 446; perfil: escala .963, z = (416 - Xp) * .963. O corpo e torto na ficha: aqui ele nasce endireitado (22 graus) e todo clipe devolve a inclinacao, porque o olho do jogo e espelhado."""
from rocha import *
A = Argila(.00134, 446); T0 = 0. if os.environ.get('TORTO') else 22.2; C0 = V(0, 268, 0); _c, _s = np.cos(np.radians(T0)), np.sin(np.radians(T0))
def deita(p): x, y, z = V(*p) - C0; return V(x * _c - y * _s, x * _s + y * _c, z) + C0            # do desenho para o repouso
FN = V(-.235 * _s, -.235 * _c, .972); FP = V(-8, 262, 74); fz = lambda a, Y: FP[2] - ((a - FP[0]) * FN[0] + (Y - FP[1]) * FN[1]) / FN[2]
BEIRA = [(x - 416, y) for x, y in ((400, 129), (470, 134), (538, 168), (569, 235), (546, 318), (482, 374), (410, 396), (322, 384), (270, 352), (249, 298), (281, 214), (332, 156))]; mq = lambda k, zz, r: [((-6 + (a + 6) * k, 263 + (Y - 263) * k, zz(a, Y)), r) for a, Y in BEIRA]
OVO = pedra(A, 'ovo', mq(.945, lambda a, Y: -14, 3) + mq(.885, lambda a, Y: fz(-6 + (a + 6) * .885, 263 + (Y - 263) * .885), 2) + mq(.60, lambda a, Y: -96, 3), 30, 8, False, [(FN, FP)], False, 1., .2, pula=(0,), gira=deita)
FEIJAO = [(287, 300), (290, 268), (318, 241), (350, 220), (377, 209), (398, 191), (425, 173), (455, 165), (490, 171), (520, 189), (536, 216), (537, 250), (520, 285), (494, 316), (455, 344), (410, 361), (360, 366), (320, 350), (297, 328)]
OLHA = .364; fundo = lambda x: 19 - OLHA * np.maximum(abs(x) - 22, 0)                                        # o fundo da face e abaulado: cada olho vira 20 graus para o lado e aparece de perfil
def rosto_():
    """Moldura da face da frente: da beira do poliedro ate o feijao, que afunda."""
    B = next(Q for i, Q in OVO.F if i == 0); c = np.array([412., 270.]) - [416, 0]; n = 40; W = np.linspace(0, 2 * np.pi, n + 1)
    def raio(P, w):
        d = np.array([np.sin(w), -np.cos(w)]); m = 0
        for p, q in zip(P, np.roll(P, -1, 0)):
            M = np.array([d, p - q]).T
            if abs(np.linalg.det(M)) > 1e-9: r, s = np.linalg.solve(M, p - c); m = max(m, r) if -1e-6 <= s <= 1 + 1e-6 else m
        return c + d * m
    ang = np.unwrap([np.arctan2(p[0] - c[0], -(p[1] - c[1])) for p in B[:, :2]]) % (2 * np.pi); W = np.sort(np.r_[W[:-1], ang]); W = np.r_[W, W[0] + 2 * np.pi]; F = [np.array([raio(P, w) for w in W]) for P in (B[:, :2], np.array(FEIJAO, float) - [416, 0])]; k = F[1]; pz = lambda Q, h: np.array([deita(V(a, Y, fz(a, Y) + h)) for a, Y in Q]); po = lambda Q: np.array([q + (0, 0, fundo(q[0]) - 2.5) for q in pz(Q, 0)]); G = [pz(F[0], 0), pz(F[0] * .06 + k * .94, 1.5), pz(k, 0), *[po(c + (k - c) * e) for e in (.975, .74, .50, .25, .01)]]; aberta(A, 'cara', G, lambda q: V(0, 0, 1), False)
rosto_()
diapasao(A, 'fork', lambda a, Y: V(a, Y, -15), (45, 87), 43, [(0, 18.5), (.5, 17), (1, 15.5)], 41, [(118, 18, 17), (152, 18, 17)], 19, 16, deita)
ovo(A, 'pe', (62, 412, 18), 34.5, 34, 34.5, 14, 9, True); TRI = {}
if __name__ == '__main__': foto(A, TRI, 1037, .57)
