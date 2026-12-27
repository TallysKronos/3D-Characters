"""Volume do Carrelim (986), medido em dex/pranchas/986_3d.png: a = X - 450, Y da frente, chao 478; z = 436 - X do perfil (Y - 510)."""
from novelo import *
A = Argila(.0025, 478); C0, R0 = (0, 300, 0), 141
A.em('bola'); w = np.linspace(0, 2 * np.pi, 33); A.grade(np.array([np.stack([R0 * np.sin(p) * np.sin(w), 300 - R0 * np.cos(p) * np.ones(33), R0 * np.sin(p) * np.cos(w)], 1) for p in np.linspace(.02, np.pi - .02, 19)]), False)
v = lambda t, P, m, al, **k: tres(A, t, C0, R0, P, m, al, **k)
# voltas de la: as de baixo primeiro; as que fecham o X na frente por cima
v('faixab', [(-60, 172), (20, 178), (86, 206)], 24, 3); v('faixab', [(-136, 262), (-92, 336), (-12, 396)], 24, 4); v('faixab', [(20, 420, -40), (110, 372, -30), (130, 280, -40)], 24, 4)
v('faixab', [(-120, 250, -70), (0, 240, -128), (110, 330, -80)], 24, 5, arco=14); v('faixa', [(116, 230, -50), (20, 330, -138), (-60, 408, -60)], 26, 7, arco=12); v('faixac', [(-52, 292), (18, 257), (80, 226)], 20, 6); v('faixa', [(92, 242), (62, 332), (-2, 398)], 26, 8); v('faixa', [(-64, 178), (-86, 250), (-34, 350)], 26, 11)
v('creme', [(-14, 262), (96, 206, 30), (112, 286, -84)], 27, 15, arco=6, ponta=True)
def estrela(c, r):
    c = V(*c); d = uni(c - V(*C0)); u = uni(np.cross((0, 1., 0), d)); w_ = np.cross(d, u); g = np.linspace(0, 2 * np.pi, 31); k = np.tile([1.02, .90, .72, .60, .72, .90], 6)[:31]; A.em('estrela'); A.grade(np.array([V(*C0) + UN(c - V(*C0) + (np.cos(g)[:, None] * u + np.sin(g)[:, None] * w_) * (r * k * s)[:, None]) * (R0 + h) for s, h in ((1, 2), (1, 16), (.86, 20), (.01, 21))])[:, ::-1], False)
estrela((126, 352, 12), 44)
# patas: munhequeira fofa e pe largo de tres garras
nuvem(A, 'pata', (98, 434, 58), [(98, 438, 62, 50), (76, 446, 78, 36), (120, 446, 78, 36), (98, 448, 100, 32), (98, 446, 24, 38)], 22, 14, True, piso=478)
nuvem(A, 'punho', (90, 398, 42), [(74, 398, 48, 22), (106, 398, 46, 22), (90, 396, 60, 24), (90, 396, 26, 26)], 18, 9, True)
for a, z in ((64, 106), (98, 122), (132, 106)): garra(A, [(a, 448, z - 8, 8), (a + (a - 98) * .05, 456, z + 10, 11), (a + (a - 96) * .10, 477, z + 17, .6)])
# fios soltos e os dois carreteis que flutuam
fita(A, 'fioa', [(50, 212, 58), (40, 168, 60), (20, 136, 54), (-20, 128, 50), (-50, 114, 48), (-44, 90, 48)], [9, 10, 10, 9, 7, .4], False, chato=.7)
fita(A, 'fiob', [(-30, 204, 54), (-90, 160, 72), (-140, 162, 70), (-176, 194, 66), (-190, 246, 62)], [11, 14, 14, 11, .4], False)
fita(A, 'fioc', [(-86, 242, 48), (-150, 262, 66), (-196, 306, 70), (-204, 346, 72), (-182, 384, 74), (-196, 420, 76), (-240, 436, 80)], [9, 14, 16, 16, 15, 11, .4], False)
carretel(A, 'a', (-138, 82, 36), (.70, .08, .70), 65, 50, False, face=.60, pino=1.5); carretel(A, 'b', (102, 84, -50), (-.70, .08, .70), 65, 50, False, face=.60, pino=1.5)
TRI = {}
if __name__ == '__main__': foto(A, TRI, 986, 1.2)
