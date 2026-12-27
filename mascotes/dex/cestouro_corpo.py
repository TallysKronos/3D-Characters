"""Volume do Cestouro (978), medido em dex/pranchas/978_argila.png: a = X - 386, Y da frente, chao 458; z = 380 - X do perfil (Y - 537)."""
from palha import *
A = Argila(.0026, 458); g = A.g; UP = dict(frente=(0, 1, 0)); C = (0, 180, 120)
# corpo em duas metades, peito e garupa: o meio e um cesto vazio
g('corpo', 'peito', [(0, 170, 70, 88, 74), (0, 230, 92, 88, 76), (0, 290, 96, 58, 52)], 18, ponta=.6); g('corpo', 'garupa', [(0, 190, -150, 86, 46), (0, 240, -168, 88, 50), (0, 290, -180, 58, 40)], 18, ponta=.6)
g('corpo', 'lombo', [(0, 116, 40, 70, 54), (0, 112, -50, 76, 48), (0, 150, -128, 72, 36)], 14, **UP, ponta=.4)
perna(A, 'f', 101, 96, 236, 412, 40, (240, 330, 372), 7, 22, 1.22, -18, -8); perna(A, 't', 100, -198, 236, 412, 40, (240, 330, 372), 7, 22, 1.22, -14, 14)
casco(A, 'casco', 101, 98, 404, 458, 45); casco(A, 'cascot', 100, -198, 404, 458, 45)
for z, k in ((96, 'f'), (-198, 't')): laco(A, 'laco' + k, (101, 316, z + 58), 27, (.1, 0, 1))
# manta em cuia, que cai atras; por baixo, os arcos de vime
n = 28; w = np.linspace(0, 2 * np.pi, n + 1); w2 = np.linspace(0, 2 * np.pi - .003, n + 1); cc = lambda w: np.cos(w)
def manta(s, w, dy=0., k=1.):
    z = -46 + (-16 * s) + k * (150 * s ** .62 * np.clip(cc(w), 0, 1) + 176 * s ** .95 * np.clip(cc(w), -1, 0)); Y = 8 + (196 + 0 * w) * s ** 1.9 - 34 * s ** 2 * np.clip(cc(w), 0, 1) - 14 * s ** 2 * np.sin(w) ** 2 + dy + 5 * s ** 6 * tri(9 * w); return np.stack([k * 152 * s ** .74 * np.sin(w), Y, z], 1)
A.em('manta'); A.grade(np.array([manta(s, w) for s in (.0004, .06, .17, .34, .54, .76, 1)] + [manta(1, w, 7, .98)]), False); aberta(A, 'forro', [manta(1, w2, 7, .98), manta(.8, w2, 14, .92), manta(.4, w2, 16, .9), manta(.05, w2, 14, .9)], lambda q: V(0, 1, 0))
for z, dz, r in ((10, 26, 1.), (-72, 34, 1.03), (-146, 40, .98)): corda(A, 'vime', [(158 * r * np.sin(q), 250 - 90 * np.cos(q), z + dz * ((1 - np.cos(q)) / 2) ** 2) for q in np.linspace(0, 2 * np.pi, 21)[:-1]], 9.5, False, 6, 1, True)
A.em('vime'); A.tubo([(96, 182, 60), (142, 186, 20), (152, 188, -70), (136, 190, -160)], [8, 8], 6, True, 3); A.tubo([(76, 300, 70), (92, 328, 20), (92, 336, -60), (80, 322, -160)], [8.5, 8.5], 6, True, 3)
# cabeca
g('cabeca', 'cranio', [(0, 128, 92, 80, 66), (0, 142, 150, 88, 76), (0, 180, 184, 84, 78), (0, 216, 196, 72, 72)], 14); g('cabeca', 'boca', [(0, 200, 310, 36, 40), (0, 203, 224, 33, 37)], 3, cava=True, ponta=.3)
chifre(A, [(64, 128, 126, 22), (104, 138, 106, 28), (144, 112, 80, 26), (150, 66, 74, 17), (122, 32, 86, 8), (86, 14, 94, .6)])
for x, y, z, k in ((-112, 184, 204, 34), (-82, 206, 246, 40), (-40, 184, 280, 38), (10, 162, 284, 38), (50, 138, 272, 30)): lam(A, 'franja', [(18 + x * .10, 62, 96, 26, 14), (12 + x * .40, 64, 160, k + 6, 18), (x * .84, 98, (z + 214) / 2, k, 14), (x, y, z, .5, .5)], (0, 170, 110), False)
lam(A, 'franja', [(26, 64, 96, 26, 14), (56, 74, 140, 28, 14), (84, 104, 168, 17, 9), (96, 130, 176, .5, .5)], (0, 170, 90), False)
saiote(A, 'barba', [(0, 247, 160, 72, 62), (0, 262, 174, 98, 82), (0, 270, 178, 94, 80)], 11, 44, False, 2, lambda t: 40 * np.cos(np.radians(t)) ** 5 if abs(t) < 90 else 0, solto=.22)
saiote(A, 'juba', [(0, 130, 92, 82, 62), (0, 210, 104, 112, 84), (0, 262, 108, 112, 82)], 13, 46, False, 2, lambda t: 78 * np.cos(np.radians(t)) ** 6 if abs(t) < 90 else 0, solto=.22)
# rabo de palha e laco
for L, s in (([(0, 176, -204, 18, 12), (0, 240, -246, 34, 16), (0, 296, -272, 26, 11), (0, 332, -290, .5, .5)], False), ([(20, 182, -206, 14, 9), (40, 236, -238, 26, 12), (48, 294, -262, .5, .5)], True)): lam(A, 'rabo', L, (0, 220, -150), s)
laco(A, 'lacor', (0, 166, -222), 45, (0, 0, -1), False)
A.k.update(cabeca=.0085, corpo=.0125); TRI = dict(cabeca=1300, corpo=1000)
if __name__ == '__main__': foto(A, TRI, 978, 1.24)
