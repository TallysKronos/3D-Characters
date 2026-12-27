"""Volume do Fundofalso (1018), medido em dex/pranchas/1018_3d.png ampliada para 1600: a = X - 425, Y da frente, chao 528; z = 400 - X do perfil (Y - 615). A franja cobre o olho do lado -a; so o braco -a aparece (o outro fica sob a capa, como na arte)."""
from truque import *
A = Argila(.00195, 528); g = A.g; UP = dict(frente=(0, 1, 0))
bolha(g, 'cabeca', 'cranio', (0, 142, 34), 93, 84, 88, 10); bolha(g, 'cabeca', 'nuca', (0, 158, -6), 88, 68, 62, 16); bolha(g, 'cabeca', 'focinho', (0, 180, 74), 70, 47, 58, 16)
g('cabeca', 'boca', [(0, 173, 190, 29, 13), (0, 173, 94, 28, 12)], 2.5, cava=True, ponta=.6, frente=(0, 1, 0)); g('cabeca', 'boca', [(0, 187, 190, 20, 16), (0, 187, 96, 18, 15)], 2.5, cava=True, ponta=.6, frente=(0, 1, 0))
lingua(A, 'lingua', [(0, 202, 90, 15, 6), (0, 196, 110, 18, 8), (0, 198, 122, 15, 7), (0, 201, 128, .5, .5)], 10, 2)
# franja: duas mechas largas varrem para -a; topete em folha
tronco(A, 'franja', [(34, 66, 40, 30, 14), (-10, 84, 100, 34, 15), (-56, 116, 118, 28, 13), (-92, 136, 104, 15, 8), (-112, 140, 90, .6, .6)], 10, False, 2, (0, -.25, 1)); tronco(A, 'franja', [(30, 60, 26, 30, 14), (-14, 74, 84, 30, 15), (-60, 92, 98, 21, 11), (-84, 92, 92, 11, 6), (-98, 84, 86, .6, .6)], 10, False, 2, (0, -.6, 1))
tronco(A, 'topete', [(24, 78, 20, 30, 26), (10, 54, 44, 32, 27), (-26, 33, 66, 26, 21), (-56, 20, 82, 12, 9), (-72, 13, 90, .6, .6)], 10, False, 2, (.2, -1, .3))
orelha(A, 'orelha', (46, 66, 30), (84, 124, -8), (146, 62, -52), .42, .20, (.35, .1, 1), 6, .16)
# corpo de cabrito, barriga e bolsa de baixo
g('corpo', 'peito', [(0, 246, 34, 38, 34), (0, 290, 26, 66, 52), (0, 335, 10, 84, 66)], 14); g('corpo', 'lombo', [(0, 352, 8, 92, 62), (0, 352, -60, 98, 62), (0, 362, -112, 88, 58)], 14, **UP); bolha(g, 'corpo', 'barriga', (0, 334, 48), 73, 62, 58, 4); bolha(g, 'corpo', 'fundo', (0, 414, 32), 60, 37, 50, 4)
g('corpo', 'pernaf', [(86, 352, 26, 36, 38), (100, 392, 26, 31, 34), (106, 434, 28, 23, 26), (112, 478, 32, 27, 29), (116, 498, 34, 28, 29)], 11); g('corpo', 'pernat', [(70, 372, -108, 38, 44), (74, 410, -114, 30, 36), (72, 444, -124, 21, 25), (72, 482, -116, 25, 28), (74, 498, -114, 26, 27)], 11)
for a, z, k in ((117, 36, ''), (74, -112, 't')): tronco(A, 'casco' + k, [(a, 494, z, 31, 32), (a, 500, z + 1, 34, 36), (a, 522, z + 4, 37, 40), (a, 528, z + 4, 35, 38), (a, 528, z + 4, .4, .4)], 12, True, 1, (0, 0, 1))
g('braco', 'manga', [(52, 262, 40, 20, 22), (82, 284, 66, 24, 25), (112, 276, 98, 24, 24), (126, 252, 122, 20, 20)], 8); g('braco', 'mao', [(130, 238, 130, 23, 21), (134, 226, 138, 22, 20)], 7); g('braco', 'polegar', [(118, 226, 144, 9, 9), (112, 214, 152, 8, 8)], 5); A.um['braco'] = -1
rabanete(A, (-156, 206, 158), 37, [(-214, 176, 172), (-196, 132, 156), (-126, 134, 150)], w=.46)
# capa: gola estreita, abre atras e dos lados e mostra a barriga
def capa_(par=True):
    F = []
    for s in np.linspace(0, 1, 11):
        L = []; b = .5 * s + .5 * np.sin(s * 1.45) / np.sin(1.45); d = .45 * s + .55 * (1 - np.cos(s * 1.45)) / (1 - np.cos(1.45))      # cai em sino, macia
        for x in np.linspace(0, 1, 23):
            g_ = 180 - (180 - (24 + 36 * s ** .8)) * x; q = np.clip((x - .72) / .28, 0, 1) ** 2; o = np.cos(np.radians((180 - g_) * 4.5)); R = (32 + 132 * b) * (1 + .05 * s * o - .03 * s * q); Z = 34 + 138 * b; Yb = I(g_, (58, 84, 112, 150, 180), (346, 350, 352, 340, 328)) - 8 * q; f = (1 - COS(g_)) / 2; L.append((SEN(g_) * R, 226 + (Yb - 226) * d + 5 * s * s * o, 28 - 36 * s * f + COS(g_) * (Z if g_ > 90 else 34 + 52 * s)))
        F.append(L)
    return F
CAPA = casca_(A, 'capa', capa_(), (0, 300, 0), 7, 13, True)
for x in (1, -1): cordao(A, 'cordao', [(x * 14, 232, 74), (x * 28, 262, 92), (x * 36, 304, 108)], 5.5, False); bola_(A, 'conta', (x * 38, 314, 110), 13, False)
cordao(A, 'cordao', [(60, 372, 40), (72, 386, 38)], 5, True); bola_(A, 'conta', (74, 396, 40), 12, True)
tronco(A, 'cauda', [(24, 352, -140, 15, 15), (56, 332, -168, 14, 14), (92, 298, -184, 11, 11), (118, 262, -186, 9, 9), (124, 248, -186, 8, 8)], 9, False, 2, (0, 0, 1))
T = (128, 240, -184); O = (.62, 0, .78); X = uni(V(.78, 0, -.62)); q = lambda x, y: tuple(V(*T) + X * x + V(0, y, 0)); [petala(A, 'laco', q(*[v * .12 for v in d]), q(*d), 25, 5, O, cai=5) for d in ((14, -56), (-60, -8), (60, 24))]; bola_(A, 'lacon', V(*T) + V(*O) * 6, 11, False)
A.k.update(cabeca=.0072, corpo=.0085, braco=.0068); TRI = dict(cabeca=2100, corpo=2600, braco=460)
if __name__ == '__main__': foto(A, TRI, 1018, 1.12)
