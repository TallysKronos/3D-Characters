"""Volume do Brocal (991), medido em dex/pranchas/991_3d.png: a = X - 394, Y da frente, chao 487; z = 396 - X do perfil (Y - 512)."""
from campanula import *
A = Argila(.00400, 487)
torno(A, 'cupula', (0, 0, 0), [(130, 38), (134, 48), (146, 58), (164, 67), (186, 74), (214, 78)], n=24)
aro_(A, 'aro', (0, 232, 0), 40, 87, n=26, dentro=.86, q=.12, r1=90, reb=12, rr=5.5, fase=0.); torno(A, 'fundo', (0, 0, 0), [(248, 86), (253, 78), (260, 50), (262, .4)], n=20)
torno(A, 'gola', (0, 0, 0), [(92, .4), (93, 19), (98, 22), (100, 30), (112, 33), (116, 32), (119, 41), (124, 45), (134, 45), (138, 38)], n=18)
# bico da sonda, embaixo
torno(A, 'bico', (0, 0, 0), [(256, 15), (286, 15)], n=12); aro_(A, 'bicoa', (0, 293, 0), 20, 20, n=14)
# pescoco com cotovelo e o olho na ponta
mangueira(A, 'haste', [(0, 100, 0), (0, 80, 0), (0, 58, 0), (6, 42, 5), (24, 36, 21), (56, 35, 50), (88, 37, 78)], [14.5, 14.5], 9, liso=3); CO = V(114, 42, 100)
A.em('globo'); w = np.linspace(0, 2 * np.pi, 21); A.grade(np.array([np.stack([CO[0] + 35 * np.sin(p) * np.sin(w), CO[1] - 35 * np.cos(p) * np.ones(21), CO[2] + 35 * np.sin(p) * np.cos(w)], 1) for p in np.linspace(.02, np.pi - .02, 13)]), False)
corda(A, 'palpebra', [(CO[0] + 30 * np.sin(x), CO[1] + 2 - 21 * np.cos(x), CO[2] + np.sqrt(max(36 ** 2 - (30 * np.sin(x)) ** 2 - (2 - 21 * np.cos(x)) ** 2, 9))) for x in np.linspace(0, 2 * np.pi, 17)[:-1]], 4.6, False, 6, 1, True)
pinga(A, 'gota', [(CO[0] - 2, 74, 104, 46), (CO[0] + 14, 70, 104, 20), (CO[0] - 15, 71, 98, 13)], 6.5)
# alavanca, mangueira e tanque pendurado, no lado -a
mangueira(A, 'pino', [(-46, 146, -22), (-52, 128, -28), (-62, 96, -42)], [4.5, 4.5], 6); torno(A, 'gola', (-50, 136, -26), [(-14, 7), (-12, 9), (10, 10), (14, 8)], (.25, .93, .30), 10); A.em('bola'); w = np.linspace(0, 2 * np.pi, 13); A.grade(np.array([np.stack([-64 + 19 * np.sin(p) * np.sin(w), 86 - 19 * np.cos(p) * np.ones(13), -46 + 19 * np.sin(p) * np.cos(w)], 1) for p in np.linspace(.02, np.pi - .02, 8)]), False)
mangueira(A, 'laco', [(-52, 152, -14), (-84, 146, -20), (-122, 152, -24), (-148, 180, -22), (-146, 212, -14), (-122, 234, -6), (-92, 236, -2)], [13.5, 13.5], 9); mangueira(A, 'cano', [(-68, 198, -4), (-92, 200, -4), (-108, 214, -4), (-111, 246, -4)], [10, 10], 8)
torno(A, 'tanque', (-110, 0, -4), [(240, .4), (241, 20), (246, 26), (254, 27), (256, 25.5), (286, 25.5), (293, 22), (294, 16), (308, 16), (313, 11), (313, .4)], n=16)
# tripe de pistoes: par da frente e um atras
S = [('coxa', 'tubo', -.04, .34, 14, 14, 0), ('coxa', 'colar', .21, .34, 20, 21, 6), ('canela', 'tubo', .20, .66, 14.5, 14.5, 0), ('canela', 'colar', .51, .64, 21, 23, 0), ('pe', 'tubo', .50, 1.06, 13, 26, 0)]
PF, PT = ((34, 250, 28), (134, 458, 92)), ((0, 250, -38), (0, 458, -134)); pistao(A, '', *PF, S, n=12); pistao(A, 't', *PT, S, False, n=12); base_(A, 'sapata', (137, 94), 452, 487, 32, 45, n=16, rr=4.5); base_(A, 'sapatat', (0, -137), 452, 487, 32, 45, False, n=16, rr=4.5)
TRI = {}
if __name__ == '__main__': foto(A, TRI, 991, 1.95)
