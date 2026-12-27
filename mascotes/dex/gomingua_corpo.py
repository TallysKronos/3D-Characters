"""Volume da Gomingua (1014), medido em dex/pranchas/1014_3d.png ampliada para 1600: a = X - 405, Y da frente, chao 475; z = 400 - X do perfil (Y - 545)."""
from goma import *
A = Argila(.00232, 475); g = A.g
bolha(g, 'cabeca', 'cranio', (0, 296, 108), 124, 116, 124, 10); bolha(g, 'cabeca', 'bochechas', (0, 346, 116), 138, 74, 118, 30)
g('cabeca', 'boca', [(0, 374, 320, 56, 25), (0, 374, 150, 54, 23)], 4, cava=True, ponta=.6, frente=(0, 1, 0)); g('cabeca', 'boca', [(44, 383, 310, 27, 11), (44, 383, 170, 26, 10)], 4, cava=True, ponta=.6, frente=(0, 1, 0))
lingua(A, 'lingua', [(0, 376, 150, 34, 15), (0, 376, 186, 38, 18), (0, 388, 224, 40, 19), (0, 410, 258, 42, 20), (0, 425, 292, 47, 21), (0, 429, 324, 45, 20), (0, 431, 338, 28, 12), (0, 431, 343, .5, .5)], 14)
PX, PZ = 256, 2; TOPO = (282, 44, -20)
def borda(t):
    q = np.radians(t); r = 1 + .055 * np.cos(4 * q + .5) - .20 * np.exp(-((t - 62) / 9.) ** 2) - .13 * np.exp(-((t - 122) / 10.) ** 2); s, c = np.sin(q), np.cos(q); return 372 * np.sign(s) * abs(s) ** .84 * r, -14 + (296 if c > 0 else 300) * np.sign(c) * abs(c) ** .84 * r
def alto(a, z):
    a = abs(a); d = np.hypot((a - PX) / (150 if a > PX else 250), (z - PZ) / (185 if z > PZ else 270)); pico = 368 * max(0., 1 - d) ** 2.1
    crista = I(a, (0, 90, 150, 205, 256), (150, 180, 226, 268, 340)) * max(0., 1 - abs(z - 0) / (90 if z > 0 else 230)) ** 1.7 * (a <= PX); saia = 218 * max(0., 1 - max(0., -z) / 300) ** 1.5 * max(0., 1 - (a / 330) ** 2) * (z < 40)
    e = 1 - (a / 131) ** 2 - ((z - 56) / 140) ** 2; bola = 172 + 133 * np.sqrt(e) if e > 0 and z < 92 else 0.
    return (15 ** 5 + pico ** 5 + crista ** 5 + bola ** 5 + saia ** 5) ** .2
tenda(A, 'tenda', (475, -8), borda, alto, [(PX, PZ)], 30, labio=20., S=(.10, .22, .34, .45, .56, .65, .73, .80, .87, .93, .97, 1.))
A.em('haste'); A.tubo([(118, 292, 92), (180, 206, 48), (246, 104, 2), (262, 78, -8), (276, 54, -17), (288, 34, -24), (294, 24, -28), (295, 23, -28)], [11, 11, 12, 16, 25, 27, 16, .5], 8, True, 0); A.em('toco'); A.tubo([(252, 104, 8), (252, 160, 14), (251, 214, 22)], [8, 9, 7], 6, True, 0)
laco_g(A, 'laco', (252, 98, 16), 64, (.35, 0, 1), ((68, 1.1, .27), (-62, .62, .22), (150, 1.12, .24), (-80, .4, .18))); A.k.update(cabeca=.014); TRI = dict(cabeca=2000)
if __name__ == '__main__': foto(A, TRI, 1014, 1.5)
