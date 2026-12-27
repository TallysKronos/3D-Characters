"""Volume da Trincola (990), medido em dex/pranchas/990_3d.png: a = X - 384, Y da frente, chao 481; z = 385 - X do perfil (Y - 512)."""
from campanula import *
A = Argila(.00250, 481)
torno(A, 'cupula', (0, 0, 0), [(98, 62), (106, 76), (118, 93), (138, 113), (164, 131), (192, 144), (228, 151), (258, 149)], n=26)
aro_(A, 'gola', (0, 94, 0), 28, 64, n=20, r1=75, reb=8, rr=5.5, fase=0.); torno(A, 'gola', (0, 0, 0), [(79, .4), (80, 60), (84, 63)], n=18)
argola(A, 'argola', (0, 53, 0), 30, 11.5, n=14, m=8)
aro_(A, 'aro', (0, 246, 0), 62, 172, n=28, dentro=.88, q=.10, r1=176); cabecas(A, 'rebite', [(176 * np.sin(x), 242, 176 * np.cos(x)) for x in np.radians((42, 90, 138, 180, 222, 270, 318))], (0, 242, 0), 11)
torno(A, 'miolo', (0, 0, 0), [(262, .4), (263, 140), (268, 156)], n=20); torno(A, 'tampa', (0, 0, 0), [(256, 148), (257, .4)], n=22)      # interior escuro, para quando a cupula abre
torno(A, 'fundo', (0, 0, 0), [(272, 168), (278, 158), (296, 140), (308, 100), (310, .4)], n=22)
NC = chapa(A, 'trinco', (0, 186, 163), 128, 124, 28, 13, w1=136)
# pernas: colar inclinado, tubo que entra nele e sapata larga
pistao(A, '', (88, 262, 0), (134, 404, 0), [('canela', 'tubo', -.12, 1.06, 39, 41, 0)], n=14); aro_(A, 'joelho', (99, 306, 0), 52, 50, V(.34, .94, 0), 16, True, r1=52, dentro=.7)
aro_(A, 'pe', (137, 413, 0), 22, 53, n=18, par=True); base_(A, 'pe', (138, 0), 424, 481, 72, 93, n=20, reb=1, rr=.1); cabecas(A, 'rebitep', [(138 + 84 * np.sin(x), 452, 84 * np.cos(x)) for x in np.radians(np.arange(0, 360, 45))], (138, 452, 0), 9.5, True)
TRI = {}
if __name__ == '__main__': foto(A, TRI, 990, 1.18)
