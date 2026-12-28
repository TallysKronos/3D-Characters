"""Volume do Marasqui (1050), medido em refs/opus-15/Marasqui/prancha3d.png: a = X - 392, chao 410; perfil Y = Yp - 512 e z = 495 - Xp. A frente foi vista de cima: Y da frente = Y + .12 z (as costas, Y - .12 z)."""
from batuque import *
from truque import casca_
A = Argila(.0033, 410); g = A.g
g('corpo', 'casco', [(0, 168, -30, 70, 100), (0, 182, -28, 104, 138), (0, 200, -24, 118, 148), (0, 222, -16, 118, 142), (0, 256, -8, 92, 114), (0, 280, -4, 50, 72)], 14, 2, ponta=.10)
g('cabeca', 'cabeca', [(0, 166, 122, 40, 40), (0, 184, 142, 58, 58), (0, 208, 156, 66, 72), (0, 232, 164, 58, 68), (0, 254, 168, 34, 52)], 14, 2, ponta=.10); g('cabeca', 'bico', [(0, 238, 212, 26, 24), (0, 247, 238, 11, 12), (0, 256, 244, 4, 5)], 18, **UPF); bolha(g, 'cabeca', 'gola', (0, 208, 92), 72, 50, 40, 14)
J = brota(A, 'cabeca', (0, 215, 150))
J('coroa', [(0, 240, 262, 5, 4), (0, 206, 240, 19, 10), (0, 176, 212, 17, 9), (0, 138, 186, .5, .5)], False, 1)
for L in ([(6, 232, 248, 4, 3), (24, 200, 226, 15, 8), (52, 170, 180, 16, 8), (86, 136, 124, .5, .5)], [(58, 242, 186, 4, 3), (70, 222, 160, 13, 7), (86, 204, 140, 11, 6), (112, 182, 96, .5, .5)]): J('mecha', L)
# carapaca: casca de barra em ondas, com bico para tras
HM = [(0, 176, 150), (44, 178, 142), (92, 180, 116), (128, 172, 66), (144, 164, 10), (150, 166, -44), (152, 172, -92), (164, 164, -128), (136, 194, -146), (108, 212, -162), (82, 198, -178), (54, 193, -190), (28, 206, -200), (0, 226, -208)]
cinge = lambda a, z: a * (1 - .21 * np.exp(-((z - 24) / 46.) ** 2))      # cintura onde passam as correias: a perna de quem monta desce por ali
def linha(s):
    r, d = np.sin(s * np.pi / 2), 1 - np.cos(s * np.pi / 2); return [(a * r, 117 + (Y - 117) * (d * .55 + s ** 2.2 * .45), (-12 + .30 * (z + 12)) * (1 - r) + z * r) for a, Y, z in ((cinge(a, z), Y, z) for a, Y, z in HM)]
F = np.array([linha(s) for s in (.07, .17, .34, .52, .68, .84, 1.)]); casca_(A, 'carapaca', F, (0, 260, -10), 6., 12., True)       # a primeira fileira nao pode ter todos os pontos em a = 0: casca_ fecha essas colunas no meio
# patas: coxa curta, joelho com punho claro e canela em lamina
PT = {'f': [(70, 250, 62), (92, 262, 84), (108, 296, 98), (104, 408, 92)], 'm': [(100, 226, -14), (162, 214, -32), (222, 270, -64), (292, 409, -112)], 't': [(96, 212, -84), (198, 172, -138), (262, 226, -196), (326, 409, -266)]}
for k, (h, j, c, q) in PT.items():
    h, j, c, q = map(lambda x: V(*x), (h, j, c, q)); gota(A, 'coxa' + k, [(*h, 20), (*(h + (j - h) * .55), 25), (*(j + (h - j) * .06), 23), (*(j + (c - j) * .45), 20), (*(j + (c - j) * .96), 17)], True, 9, (0, -1, 0)); d = q - c
    b = V(0, -1, 0) * (0 if k == 'f' else 1); gota(A, 'pe' + k, [(*(c - d * .04), 13), (*(c + d * .12), 20), (*(c + d * .40 + b * 8), 18), (*(c + d * .74 + b * 5), 10), (*q, .5)], True, 9, (0, -1, 0)); torno(A, 'punho' + k, c - d / np.linalg.norm(d) * 9, [(-7, 15), (-6, 21), (8, 24), (15, 22), (16, 15)], d, 10, True); ovo(A, 'junta' + k, h, 27, 26, 27, 10, 7, True)
# pincas: lamina curva que nasce num chifre, com o dedo por cima
gota(A, 'bracop', [(96, 224, 92, 26), (124, 238, 112, 27), (152, 254, 124, 27), (168, 268, 128, 24)], True, 10, (0, -1, 0))
LP = [(152, 204, 118, .5, .5), (172, 228, 110, 17, 20), (190, 256, 120, 28, 44), (194, 288, 170, 33, 64), (172, 318, 236, 31, 62), (138, 346, 312, 24, 43), (98, 371, 392, 14, 22), (50, 393, 473, .5, .5)]; tronco(A, 'lamina', LP, 16, True, 3, (0, 0, 1))      # comeca descendo: o lado de cima da lamina nasce virado para a frente
LD = [(168, 280, 178, 12, 14), (158, 272, 212, 17, 20), (142, 268, 250, 12, 13), (124, 270, 296, .5, .5)]; gota(A, 'dedo', LD, True, 9, (0, -1, 0))
# sela rigida no meio da carapaca: quatro bicos, assento fundo, correias e estribos
def sela(s, e):                                                            # s = de lado a lado, e = de tras (-1) para a frente (+1)
    b = abs(e) ** 2.2; lo = np.exp(-((abs(s) - .60) / .30) ** 2); sai = np.clip((abs(s) - .72) / .28, 0, 1) ** 1.5; return (s * (100 - 6 * (1 - b)), 116 - b * (10 + 26 * lo) + sai * (20 - 6 * b), 4 + e * (72 + 14 * lo * b))
e_ = np.linspace(-1, 1, 13); s_ = np.linspace(-1, 1, 21); T = np.array([[sela(s, e) for s in s_] for e in e_]); T = T.transpose(1, 0, 2)
def placa(A, tag, T, esp, nc=(0, -1, 0)):
    """Chapa grossa fechada em volta: cima, beira redonda e baixo, numa grade so."""
    n = np.cross(np.gradient(T, axis=0), np.gradient(T, axis=1)); n /= np.linalg.norm(n, axis=2)[..., None] + 1e-9; n = n if (n @ V(*nc)).mean() > 0 else -n; H = T + n * esp / 2; B = T - n * esp / 2; out = lambda X, k: X[k] + uni(X[k].mean(0) - X[(1 if k == 0 else -2)].mean(0)) * esp * .45
    G = np.concatenate([out((H + B) / 2, 0)[None], H, out((H + B) / 2, -1)[None], B[::-1], out((H + B) / 2, 0)[None]]); A.em(tag); A.grade(fora_(G), False)
placa(A, 'sela', T, 13)
for k in (0, -1):                                                          # beirada roliça na frente e atras
    corda(A, 'beira', [tuple(q) for q in T[:, k]], [7, 7], False, 7, 2)
def fita(tag, L, w, h): tronco(A, tag, [(*q, w, h) for q in L], 8, True, 2, (1, 0, 0))
A.em('correia'); 
def tira(tag, L, w, lado, esp=4.):
    """Correia chata: L = meio da fita, w = meia largura ao longo de z."""
    L = curva(np.array(L, float), 3); t = np.gradient(L, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; z = V(*lado) - t * (t @ V(*lado))[:, None]; z /= np.linalg.norm(z, axis=1)[:, None]; n = np.cross(t, z); A.em(tag); A.grade(np.stack([L + z * a * w + n * b * esp / 2 for a, b in ((-1, -1), (-1, 1), (1, 1), (1, -1), (-1, -1))], 1), True)
tira('correia', [(76, 118, 34), (96, 126, 34), (112, 142, 34), (120, 164, 34), (119, 190, 35), (120, 214, 34), (124, 240, 33)], 10, (0, 0, 1)); tira('cinta', [(86, 121, -44), (114, 126, -45), (142, 139, -47), (159, 162, -48), (157, 186, -48), (138, 208, -48), (112, 222, -46)], 8, (0, 0, 1))
ES = (124, 262, 33); corda(A, 'estribo', [(114, 243, 33), (134, 243, 33), (147, 285, 33), (124, 288, 33), (101, 285, 33)], [5.2], True, 7, 2, True); ovo(A, 'rebite', (122, 190, 35), 5, 5, 5, 8, 5, True)
TRI = dict(corpo=2600, cabeca=3400); A.k.update(corpo=.0230, cabeca=.0150)
if __name__ == '__main__': foto(A, TRI, 1050, 2.1)
