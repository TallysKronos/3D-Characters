"""Volume da Vitarraia (1058), medido em refs/opus-22/10-Vitarraia/prancha3d.png: a = X - 386; perfil Y = Yp - 440 e z = 330 - Xp. A frente da ficha e vista de uns 17 graus de cima: Yf = 443 + .95 (Y - 444) + .30 (z - 97).
Raia-manta de cara de texugo, com bigodes em caracol, nadadeiras de duas garras, leque de cauda erguido e cavidade marfim no dorso para o piloto ajoelhado."""
from batuque import *
from cofre import ovo
A = Argila(.0072, 446); g = A.g
# ---- corpo e cavidade
CO = [(175, 306, 44, 41), (140, 306, 62, 47), (90, 307, 84, 49), (40, 308, 96, 47), (0, 308, 98, 46), (-50, 306, 90, 45), (-100, 301, 70, 40), (-145, 294, 48, 32), (-190, 286, 34, 24), (-226, 273, 27, 18), (-256, 256, 25, 13), (-276, 243, 24, 9)]
g('corpo', 'corpo', [(0, Y, z, w, h) for z, Y, w, h in CO], 10, **UPF, ponta=.4)
g('corpo', 'colar', [(0, 316, -6, 80, 98), (0, 288, -6, 95, 110), (0, 270, -6, 89, 103), (0, 262, -6, 83, 97)], 12, ponta=.1)
CV = (66, 82, -6)                                                         # cavidade: meia largura, meio comprimento, centro z
g('corpo', 'poco', [(0, 205, -6, 67, 83), (0, 262, -6, 65, 81), (0, 298, -6, 61, 76), (0, 324, -6, 55, 68)], 3, cava=True, ponta=.05)
def beira(q): return (76 * np.sin(q), 259 - 9 * np.clip(np.cos(q), 0, 1) ** 2 - 6 * np.clip(-np.cos(q), 0, 1) ** 2 + 5 * np.exp(-(((q + np.pi) % (2 * np.pi) - np.pi) / .16) ** 2), -6 + 92 * np.cos(q) + 7 * np.exp(-(((q + np.pi) % (2 * np.pi) - np.pi) / .16) ** 2))
w_ = np.linspace(0, 2 * np.pi, 41); A.em('beira'); A.grade(np.array([[V(*beira(q)) + V(np.sin(q), 0, np.cos(q)) * 12.5 * np.cos(k) + V(0, -1, 0) * 9.5 * np.sin(k) for k in np.linspace(0, 2 * np.pi, 9)] for q in w_]), False)
# ---- cabeca
g('cabeca', 'cranio', [(0, 308, 130, 46, 40), (0, 306, 165, 56, 45), (0, 308, 200, 61, 47), (0, 311, 232, 53, 42), (0, 312, 262, 37, 31), (0, 314, 285, 24, 20), (0, 316, 299, 13, 10)], 8, **UPF, ponta=.6)
g('cabeca', 'queixo', [(0, 334, 172, 54, 24), (0, 342, 206, 49, 25), (0, 352, 234, 34, 20), (0, 360, 255, 19, 13), (0, 363, 268, 9, 7)], 8, **UPF, ponta=.6)
CORTE = [(0, 341, 318, 64, 22), (0, 339, 292, 64, 18), (0, 333, 268, 62, 11), (0, 326, 249, 60, 2.5)]; GOELA = [(0, 338, 286, 26, 17), (0, 337, 262, 28, 16), (0, 335, 240, 25, 12), (0, 334, 224, 16, 8)]; g('cabeca', 'corte', CORTE, 3, **UPF, cava=True, ponta=.05); g('cabeca', 'goela', GOELA, 3, **UPF, cava=True, ponta=.2)
ovo(A, 'nariz', (0, 311, 303), 11, 7, 6, 10, 7, False)
lingua(A, 'lingua', [(0, 351, 226, 17, 9), (0, 348, 242, 16, 8), (0, 351, 255, 11, 6), (0, 355, 263, .5, .5)], 10, 2)
garra_(A, 'dente', [(17, 318, 279, 6.5, 5), (17.5, 325, 280, 6, 4.6), (18, 334, 279, 3.4, 2.8), (18, 341, 277, .4, .4)], (0, 0, 1), True, 7, 1)
tronco(A, 'orelha', [(28, 280, 200, 12, 8), (35, 265, 194, 15, 9.5), (42, 249, 186, 14, 8.5), (46, 239, 180, 5, 4)], 11, True, 3, (0, 0, 1))
BG = [(50, 298, 206, 12), (76, 317, 180, 16), (104, 322, 152, 18.5), (130, 308, 124, 19), (141, 286, 111, 17), (132, 265, 117, 12.5), (113, 258, 132, 9), (99, 265, 146, 7), (100, 277, 151, 6)]
corda(A, 'bigode', [q[:3] for q in BG], [q[3] for q in BG], True, 10, 4); ovo(A, 'ponta', (101, 279, 151), 9, 9, 9, 10, 7, True)
# ---- nadadeira: superficie entre quatro beiras (frente, fora, tras e raiz), fechada por cima e por baixo
FR = [(52, 350, 150), (110, 350, 134), (170, 357, 106), (225, 366, 76), (262, 373, 58)]; TR = [(46, 300, -128), (95, 315, -142), (150, 328, -154), (210, 337, -166), (262, 342, -182), (298, 345, -210)]
FO_ = [(262, 373, 58), (288, 389, 36), (304, 390, 8), (318, 378, -22), (336, 378, -54), (358, 385, -86), (369, 381, -124), (366, 371, -162), (350, 361, -198), (326, 351, -224), (298, 345, -210)]; RA = [(52, 350, 150), (78, 318, 108), (88, 299, 50), (86, 295, -20), (70, 297, -84), (46, 300, -128)]
def arco(L, n): C = curva(L, 12)[:, :3]; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; return np.stack([I(np.linspace(0, s[-1], n), s, C[:, i]) for i in range(3)], 1)
NU, NV = 17, 10; f0, f1, r0, r1 = arco(FR, NU), arco(TR, NU), arco(RA, NV), arco(FO_, NV); u = np.linspace(0, 1, NU)[:, None, None]; v = np.linspace(0, 1, NV)[None, :, None]
M_ = f0[:, None] * (1 - v) + f1[:, None] * v + r0[None] * (1 - u) + r1[None] * u - (f0[0] * (1 - u) * (1 - v) + f0[-1] * u * (1 - v) + f1[0] * (1 - u) * v + f1[-1] * u * v); M_[..., 1] -= (15 * np.sin(np.pi * u ** .8) * np.sin(np.pi * v))[..., 0]
e_ = (7.5 * np.sin(np.pi * v) * (1 - .45 * u)); cima, baixo = M_ - e_ * V(0, 1, 0), M_ + e_ * V(0, 1, 0); A.em('nada'); A.grade(np.concatenate([cima, baixo[:, ::-1][:, 1:]], 1), True)
def fita_t(tag, L, n=8, liso=4): tronco(A, tag, L, n, True, liso, (0, -1, 0))
fita_t('braco', [(40, 346, 146, 9, 9), (110, 351, 136, 11, 10), (170, 358, 108, 12, 10), (225, 367, 78, 12, 10), (262, 373, 58, 11, 9)])
fita_t('coral', [(*FO_[0], 7, 6), (*FO_[1], 9, 7), (*FO_[2], 10, 7), (*FO_[3], 9, 7), (*FO_[4], 10, 7), (358, 385, -86, 11, 7), (368, 381, -124, 12, 7.5), (364, 371, -162, 14, 8), (347, 360, -198, 17, 8.5), (320, 349, -224, 18, 8.5), (290, 340, -237, 14, 8), (266, 334, -235, 9.5, 7), (254, 331, -222, 7, 6), (258, 334, -210, 5.5, 5), (266, 337, -209, 3, 3)], 9, 3)
def garra_v(L): tronco(A, 'garra', L, 9, True, 2, (0, -1, 0))
garra_v([(244, 352, 48, 8, 7), (252, 362, 54, 23, 18), (264, 384, 66, 27, 20), (276, 411, 82, 18, 14), (285, 434, 94, 7, 6), (287, 445, 98, .5, .5)]); garra_v([(310, 350, -60, 7, 6), (320, 361, -54, 20, 15), (337, 382, -48, 23, 17), (352, 407, -43, 15, 11), (362, 429, -41, 6, 5), (366, 439, -40, .5, .5)])
# ---- leque da cauda: curvo, com o corte em V
XB = np.linspace(0, 200, 81); AL_ = np.radians(26 + 44 * np.clip(XB / 150, 0, 1)); ZB = np.r_[0, np.cumsum(np.cos(AL_[1:]) * 2.5)]; YB = np.r_[0, np.cumsum(np.sin(AL_[1:]) * 2.5)]; B0 = V(0, 250, -262)
def leq(a, x): x_ = np.maximum(x, 0); return np.stack([a, B0[1] - I(x_, XB, YB) - np.minimum(x, 0) * .35 - .0005 * a * a, B0[2] - I(x_, XB, ZB) - np.minimum(x, 0)], -1)
RF = lambda f: I(abs(f), [0, 12.5, 14.5, 40, 60, 72], [76, 156, 160, 174, 178, 174]); FI_ = [0, 3, 6.5, 10, 12.5, 14.5, 21, 29, 38, 47, 56, 64, 72]; FI_ = np.array([-q for q in FI_[:0:-1]] + FI_, float); W_ = np.array([0, .14, .28, .42, .56, .7, .85, 1.])
def ponto_l(f, w): r = RF(f); q = np.radians(f); return leq(20 * f / 72 * (1 - w) + w ** 1.45 * r * np.sin(q), -16 * (1 - w) + w * r * np.cos(q))
A.em('leque'); A.grade(np.array([[ponto_l(f, w) for f in FI_] for w in W_]), False, 2)
bo = [ponto_l(f, 1.) for f in np.r_[np.linspace(-72, -14.5, 9), -12.5, -6.5, 0, 6.5, 12.5, np.linspace(14.5, 72, 9)]]; rb = [6, 7.5, 8, 8, 8, 8, 8, 8, 7.5, 6.5, 4, 3, 4, 6.5, 7.5, 8, 8, 8, 8, 8, 8, 7.5, 6]; bo = [np.array(q) + (V(0, .8, 1) * 0) for q in bo]; tronco(A, 'beiral', [(*q, r * .72, r) for q, r in zip(bo, rb)], 7, False, 1, (0, -.7, .7))
TRI = dict(corpo=3800, cabeca=5200); A.k.update(corpo=.022, cabeca=.0115)
if __name__ == '__main__': foto(A, TRI, 1058, 3.0)
