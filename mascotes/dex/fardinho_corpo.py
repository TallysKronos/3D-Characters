"""Volume do Fardinho (977), medido em dex/pranchas/977_argila.png: a = X - 377, Y da frente, chao 445; z = 390 - X do perfil."""
from palha import *
A = Argila(.0020, 445); g = A.g; C = (0, 260, 0)
g('cabeca', 'miolo', [(0, 270, -70, 150, 120), (0, 262, 30, 168, 140)], 20, frente=(0, 1, 0), ponta=.7); g('cabeca', 'cara', [(0, 306, 96, 122, 104)], 24)
# fardo: tres voltas de palha; a de cima e uma cuia de pontas grandes que tapa o olho direito e abre no esquerdo
abre = lambda t: -58 * np.exp(-((t - 15) / 13) ** 2) + 30 * np.exp(-((t + 20) / 14) ** 2)
saiote(A, 'cuia', [(0, 67, 6, .5, .5), (0, 72, 6, 62, 66), (0, 92, 4, 118, 124), (0, 128, 2, 162, 170), (0, 180, 2, 194, 208), (0, 236, 2, 212, 226)], 10, lambda t: 88 - 56 * np.exp(-((t - 15) / 14) ** 2), False, 4, abre, forma=5, vira=.12)
saiote(A, 'meio', [(0, 236, -4, 184, 192), (0, 300, -4, 206, 214), (0, 348, -4, 208, 216)], 12, 62, True, 4, ini=30, vira=.13)
saiote(A, 'baixo', [(0, 320, -2, 166, 176), (0, 372, -2, 182, 192), (0, 396, -2, 172, 182)], 13, 38, False, 2, vira=.12)
saiote(A, 'barba', [(0, 316, 104, 100, 92), (0, 356, 104, 118, 104)], 9, 48, False, 2, solto=.22)
casco(A, 'casco', 92, 104, 384, 445, 41); casco(A, 'cascot', 92, -84, 384, 445, 41)
# rabo de palha e laco, so do lado esquerdo
CL = (60, 130, -60); conta(A, (130, 110, -66), 20, False, 'lacon')
for L in ([(134, 112, -72, 14, 10), (168, 120, -106, 27, 18), (204, 140, -146, 36, 16), (212, 145, -154, 32, 5)], [(136, 118, -64, 12, 9), (166, 160, -62, 20, 9), (188, 206, -60, 25, 7), (190, 212, -60, 22, 2)], [(126, 104, -58, 11, 8), (124, 94, -30, 17, 9), (118, 98, -14, 15, 3)]): lam(A, 'laco', L, CL, False, liso=1)
for L in ([(124, 104, -66, 13, 12), (122, 72, -66, 20, 16), (134, 42, -70, 20, 12), (172, 22, -84, .5, .5)], [(126, 100, -64, 11, 10), (136, 74, -60, 16, 13), (162, 56, -56, 15, 10), (204, 50, -52, .5, .5)], [(124, 98, -70, 10, 9), (118, 62, -74, 15, 12), (124, 34, -78, 13, 9), (146, 14, -86, .5, .5)], [(128, 98, -66, 9, 8), (146, 84, -72, 11, 9), (166, 80, -84, 9, 6), (190, 80, -96, .5, .5)]): lam(A, 'tufo', L, (128, 60, -160), False)
# a cuia sai em dois panos: a volta inteira nao caberia na textura com o desenho nitido
F = []
for f in A.F:
    if f[0] in ('cuia', 'baixo'): k = f[1].shape[1] // 2; F += [(f[0], f[1][:, :k + 1], *f[2:]), (f[0], f[1][:, k:], *f[2:])]
    else: F.append(f)
A.F = F
A.k.update(cabeca=.0075); TRI = dict(cabeca=900)
if __name__ == '__main__': foto(A, TRI, 977, .90)
