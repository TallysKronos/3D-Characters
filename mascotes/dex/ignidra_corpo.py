"""Volume da Ignidra (1061), medido na argila de refs/ignidra: a = X - 272, chao 460; perfil z = 1262 - X.
A boca do peito e modelada ABERTA, como na argila; os clipes a fecham com os ossos maxila e mandibula. A crista vai para tras, como na pintura e nos dois 3/4 (o perfil da argila a vira para a frente)."""
from lua import *
A = Argila(.0050, 460); g = A.g
# ---- a boca vai montada fechada (repouso): ABRE_ = eixo e giro (graus) que a devolvem a posicao aberta da argila. ABERTA=1 no ambiente mostra aberta
import os
ABRE_ = {'maxila': (V(0, 172, 2), 9.), 'mandibula': (V(0, 184, 2), -20.)}; BOCA_T = {'maxila': 'maxila', 'presac': 'maxila', 'chifre': 'maxila', 'sobre': 'maxila', 'mandibula': 'mandibula', 'presab': 'mandibula'}
_grade = A.grade
def grade_(G, par=True, faces=1):
    if A.tag in BOCA_T and not os.environ.get('ABERTA'): c, g_ = ABRE_[BOCA_T[A.tag]]; g_ = np.radians(g_); d = np.array(G, float) - c; H = d.copy(); H[..., 1] = d[..., 1] * np.cos(g_) + d[..., 2] * np.sin(g_); H[..., 2] = d[..., 2] * np.cos(g_) - d[..., 1] * np.sin(g_); G = H + c
    _grade(G, par, faces)
A.grade = grade_
# ---- cabeca de ave-dragao: bico curto em gancho
g('cabeca', 'pescoco', [(0, 140, -2, 20, 20), (0, 122, 0, 15, 17), (0, 104, 0, 12, 15)], 6, 2)
g('cabeca', 'cranio', [(0, 90, -8, 14, 12), (0, 90, 8, 17, 13), (0, 93, 22, 15, 11)], 6, 2, **UPF)
g('cabeca', 'bico', [(0, 95, 24, 13.5, 9.5), (0, 98, 38, 9.5, 8), (0, 101, 48, 6.5, 7), (0, 106, 54, 3.6, 5)], 5, 2, **UPF, ponta=.6)
mec(A, 'gancho', [(0, 101, 52, 4.4, 4), (0, 108, 55, 3.2, 3.2), (0, 116, 51, .4, .4)], (0, 104, 30), False, 7, 2)
mec(A, 'face', [(13, 97, 26, 4, 3), (20, 95, 12, 4.4, 3), (28, 88, -2, .4, .4)], (0, 95, 10), True, 6, 2)
def crina(tag, L, w, par=True, chato=.5, liso=3): fogo(A, tag, L, w, par, chato, 8, liso, forma=(.55, .95, 1., .62, .01))
crina('crista', [(5, 91, 36), (10, 80, 18), (20, 66, -4), (34, 50, -26), (48, 35, -48)], 9.5, True, .55); crina('crista', [(13, 90, 24), (24, 82, 6), (36, 72, -14), (52, 55, -40)], 7.5, True, .5)
for L, w in (([(12, 92, 4), (22, 90, -14), (32, 82, -46)], 7), ([(13, 97, 4), (27, 100, -16), (44, 103, -46)], 7.5), ([(12, 104, 2), (25, 112, -18), (37, 121, -48)], 7.5), ([(0, 88, -6), (0, 84, -26), (0, 74, -52)], 8), ([(4, 100, -8), (8, 106, -30), (10, 114, -54)], 8)): crina('pena', L, w, abs(L[0][0]) > 1)
# ---- aro das costas: pano em gomos, raios, cubo e onze nos
CA_, RA = V(0, 113, -72), 92; [torno(A, 'pano', tuple(CA_), [(2.4 * q, 1), (1.6 * q, RA)][::q], (0, 0, 1), 44, False) for q in (1, -1)]
corda(A, 'aro', [tuple(CA_ + V(np.sin(q) * RA, -np.cos(q) * RA, 0)) for q in np.linspace(0, 2 * np.pi, 34)[:-1]], 5.8, False, 7, 1, True); torno(A, 'cubo', tuple(CA_ + V(0, 0, -1)), [(-11, .5), (-10, 8), (-5, 14), (4, 15), (6, 12), (7, .5)], (0, 0, 1), 12, False)
for k in range(11):
    q = 2 * np.pi * k / 11; d = V(np.sin(q), -np.cos(q), 0); t_ = V(np.cos(q), np.sin(q), 0); corda(A, 'raio', [tuple(CA_ + d * 10), tuple(CA_ + d * (RA - 3))], 3.6, False, 6, 1)
    for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1)): ovo(A, 'no', tuple(CA_ + d * (RA + x * 5) + t_ * y * 5), 6.2, 6.2, 8.6, 7, 5, False)
# ---- corpo robusto
g('corpo', 'tronco', [(0, 122, -8, 34, 24), (0, 138, -8, 48, 32), (0, 158, -10, 51, 35), (0, 182, -8, 45, 31), (0, 204, -2, 37, 27), (0, 224, 0, 36, 27), (0, 250, 0, 41, 30), (0, 274, 0, 28, 24)], 9, 2)
g('corpo', 'coxa', [(34, 252, 0, 24, 28), (42, 284, 4, 25, 28), (48, 318, 4, 23, 25), (51, 340, -4, 24, 27), (50, 368, -9, 18.5, 20), (52, 396, -10, 18, 19), (55, 420, -8, 23, 25)], 8, 2, par=True)
bolha(g, 'corpo', 'pe', (60, 440, 4), 31, 21, 42, 9)
for a, z in ((38, 32), (64, 40), (84, 26)): g('corpo', 'dedo', [(a - (a - 62) * .2, 440, z - 16, 14, 16), (a, 443, z, 13.5, 14.5)], 5, **UPF, par=True)
dedo_g(A, 'unha', [((38, 438, 32), (35, 460, 76), 14.5), ((65, 437, 40), (66, 460, 86), 15.5), ((87, 440, 24), (98, 460, 56), 14)])
anel_z(A, 'torno', (51, 404, -8), 25, 27, 21, lambda q: -12 * np.cos(np.radians(2 * q)), 8.5, dentro=-11); anel_z(A, 'ligax', (49, 331, 0), 23, 27, 18, lambda q: 17 * (1 - 2 * np.abs((q + 180) % 360 - 180) / 180), 7, dentro=-11)
losa(A, 'quadro', (48, 317, 33), (.12, 0, 1), (.10, -1, 0), 27, 31, 9, True, False); losa(A, 'joelho', (48.6, 317, 38), (.12, 0, 1), (.10, -1, 0), 19, 22, 13, True, False)
# ---- cabeca de dragao no peito: capuz de cima (maxila), concha de baixo (mandibula), canhao dentro
def concha(tag, S, sinal, esp=4., k=13, exp=.75):
    """Meia casca de queixada: S = [(z, meia largura, Y do labio, Y do dorso)] do fundo para o focinho."""
    S = np.array(S, float); u = np.linspace(0, len(S) - 1, (len(S) - 1) * 2 + 1); S = np.stack([np.interp(u, range(len(S)), S[:, i]) for i in range(4)], 1); f = np.linspace(-1, 1, k) * np.pi / 2; G = []
    for z, w, lb, ds in S: c = np.stack([w * np.sin(f), lb + (ds - lb) * abs(np.cos(f)) ** exp, 0 * f + z], 1); w2 = max(w - esp, .5); i = np.stack([w2 * np.sin(f), lb + (ds - lb) * abs(np.cos(f)) ** exp * max(1 - esp / abs(ds - lb), .2), 0 * f + z - esp * .5], 1); G.append(np.r_[c, i[::-1], c[:1]])
    G = np.array(G); e = G[-1].copy(); e[:] = e.mean(0) + V(0, 0, 1.5); G = np.r_[G, e[None]]; N = np.stack([np.sin(f), sinal * np.cos(f), 0 * f], 1)[None].repeat(len(G), 0); G, r = vira(G, N[:, 1:-1]); A.em(tag); A.grade(G, False); A.CO = getattr(A, 'CO', {}); A.CO[tag] = (r, k)
concha('maxila', [(8, 47, 171, 130), (30, 45, 169, 134), (54, 34, 167, 142), (76, 23, 170, 149), (92, 17, 173, 152), (103, 9, 171, 157)], -1)
concha('mandibula', [(10, 47, 178, 208), (34, 41, 187, 219), (56, 30, 199, 227), (74, 21, 209, 228), (90, 11, 210, 222)], 1)
for a, z, Y0, Y1, r in ((6.5, 85, 168, 183, 4.4), (12.5, 76, 166, 181, 3.8), (20, 60, 164, 176, 3.4)): torno(A, 'presac', (a, Y0, z), [(-3, .5), (-3, r), (3, r), (Y1 - Y0, .3)], (0, 1, .10), 7, True)
for a, z, Y0, Y1, r in ((5.5, 80, 213, 195, 4.2), (13, 67, 211, 192, 4.4), (22, 50, 205, 190, 3.4)): torno(A, 'presab', (a, Y0, z), [(-3, .5), (-3, r), (3, r), (Y0 - Y1, .3)], (0, -1, .12), 7, True)
aro_t(A, 'canhao', (0, 183, 6), [(0, 11), (30, 11), (31, 14), (38, 15), (39, 12.4), (43, 12.4), (44, 15.4), (54, 15.4), (56, 13), (55, 11), (44, 9.6), (42, .4)], (0, 0, 1), 16, False)
for L, w in (([(3, 149, 80), (5, 137, 58), (8, 124, 32)], 5), ([(8, 145, 68), (17, 134, 44), (27, 121, 14)], 5.8), ([(24, 146, 48), (35, 137, 28), (47, 123, 4)], 5.8)): crina('chifre', L, w, True, .5)
crina('sobre', [(8, 153, 88), (15, 148.5, 72), (22, 145.5, 56), (31, 143, 36)], 3.6, True, .8, 2)
mec(A, 'colar', [(16, 134, 30, 7, 5), (32, 128, 22, 9, 6), (46, 128, 6, 8, 5), (56, 120, -12, .5, .5)], (0, 150, -10), True, 6, 3); mec(A, 'costela', [(30, 206, 22, 4.4, 4), (44, 197, 8, 5, 4), (50, 188, -14, .5, .5)], (0, 200, -10), True, 6, 3); mec(A, 'costela', [(47, 174, 14, 4, 4), (52, 166, 2, 4.6, 4), (50, 160, -16, .5, .5)], (0, 170, -10), True, 6, 3)
# ---- ombreiras, bracos e punhos
OE, CE, ME = (62, 158, -4), (84, 208, -4), (105, 262, 14); OD, CD, MD = [(-q[0], *q[1:]) for q in (OE, CE, ME)]
aro_t(A, 'argola', (50, 160, -5), [(-5, 20), (-5, 32), (0, 34.5), (5, 32), (6, 20)], (1, .12, 0), 16, True)
tronco(A, 'braco', [(44, 156, -4, 22, 22), (64, 162, -4, 21, 21), (74, 184, -5, 18, 18), (84, 208, -4, 17, 17), (93, 232, 4, 16, 16), (106, 266, 15, 13, 13)], 12, True, 3)
lam(A, 'ombroa', [((42, 142, 28), (42, 138, -36)), ((60, 133, 36), (60, 128, -42)), ((82, 142, 36), (82, 138, -42)), ((99, 160, 33), (99, 156, -41)), ((108, 179, 20), (108, 177, -30)), (110, 198, -8)], 6, 3, .20, nml=(.4, -1, 0), liso=2)
lam(A, 'ombrob', [((58, 113, -26), (60, 146, -34)), ((92, 118, -32), (88, 158, -36)), ((122, 148, -36), (112, 172, -38)), (139, 202, -40)], 6, 3, .12, nml=(.1, 0, 1), liso=2); lam(A, 'ombroc', [((56, 128, -30), (76, 126, -34)), ((62, 110, -32), (74, 108, -36)), (66, 92, -38)], 4, 2.6, .12, nml=(0, 0, 1), liso=2)
db = uni(V(*CE) - V(74, 184, -5)); dc = uni(V(*ME) - V(*CE)); aro_t(A, 'pulseira', (81, 201, -4), [(-8, 12), (-8, 23), (0, 25.4), (8, 24), (8, 12)], db, 14, True); aro_t(A, 'pulseira', tuple(V(*ME) - dc * 9), [(-9, 9), (-9, 24), (0, 28), (8, 27), (9, 9)], dc, 14, True)
lam(A, 'cotovelo', [((97, 196, -8), (92, 216, 6)), ((120, 212, -14), (104, 230, 2)), ((133, 236, -16), (120, 242, -6)), (137, 260, -16)], 5, 3, .16, nml=(.8, 0, .6), liso=2); lam(A, 'cotovelo', [((96, 222, -14), (90, 232, 4)), ((112, 234, -20), (102, 244, -6)), (118, 256, -20)], 4, 2.6, .16, nml=(.8, 0, .6), liso=2); lam(A, 'cotovelo', [((92, 214, -2), (96, 214, -14)), ((103, 202, -4), (108, 204, -14)), (104, 188, -10)], 3.4, 2.4, .16, nml=(.8, 0, .6), liso=2)
ovo(A, 'mao', (111, 280, 18), 15, 18, 21, 12, 8, True); lam(A, 'dorso', [((112, 262, 34), (112, 262, -2)), ((127, 276, 36), (127, 276, -2)), ((130, 292, 34), (130, 292, 0)), (130, 298, 17)], 4, 2.4, .10, nml=(1, -.3, 0))
for z in (34, 19, 4): fogo(A, 'garra', [(121, 290, z), (123, 304, z + 1), (115, 317, z + 3), (96, 316, z + 5)], 8.6, True, .92, 8, 3, forma=(.9, 1.05, .92, .55, .01))
fogo(A, 'garra', [(102, 274, 32), (90, 277, 40), (82, 288, 43), (87, 305, 42)], 7.6, True, .92, 8, 3, forma=(.9, 1.05, .92, .55, .01))
# ---- cinto, no de ouro e penas
aro_t(A, 'cinto', (0, 226, 0), [(-10, 33), (-10, 38), (-4, 42), (4, 47), (8, 47), (9, 26)], (0, 1, 0), 22, False)
corda(A, 'nodo', [(np.sin(q) * 16, 234 - np.cos(q) * 14, 49 + 0 * q) for q in np.linspace(0, 2 * np.pi, 13)[:-1]], 4.4, False, 7, 2, True); florno(A, 'nodo', (0, 234, 51), 14, (0, 0, 1), 4, .27, False, 45., 6, .16)
lam(A, 'penac', [((-5, 240, 44), (5, 240, 44)), ((-13, 274, 50), (13, 274, 50)), (0, 325, 50)], 3.4, 2.6, .16, False)
P_L = [('penaA', [((5, 240, 45), (14, 234, 44)), ((13, 272, 50), (34, 258, 45)), (32, 296, 46)]), ('penaB', [((12, 238, 42), (20, 228, 38)), ((34, 278, 41), (55, 244, 24)), (76, 296, 24)]), ('penaC', [((24, 232, 36), (34, 226, 28)), ((46, 266, 32), (64, 238, 8)), (84, 274, 2)]), ('penaD', [((38, 230, 20), (42, 230, -8)), ((57, 268, 20), (62, 250, -26)), (80, 302, -22)]), ('penaE', [((34, 230, -14), (22, 230, -30)), ((56, 262, -34), (36, 262, -46)), (66, 298, -58)]), ('penaF', [((22, 230, -28), (6, 230, -34)), ((38, 280, -44), (16, 276, -50)), (42, 330, -54)])]
for t_, S in P_L: lam(A, t_, S, 3.4, 2.4, .14, nml=(1, -.5, 0) if t_ == 'penaD' else (.4, -.2, -1) if t_ in ('penaE', 'penaF') else (.3, -.2, 1))
lam(A, 'penag', [((-7, 230, -32), (7, 230, -32)), ((-13, 274, -48), (13, 274, -48)), (0, 322, -56)], 3.4, 2.6, .14, False, (0, 0, -1))
for i, (S, par, n) in enumerate(([[((-10, 246, 30), (10, 246, 30)), ((-17, 320, 24), (17, 320, 24)), (0, 386, 20)], False, (0, 0, 1)], [[((-16, 246, -28), (16, 246, -28)), ((-26, 320, -38), (26, 320, -38)), (0, 390, -44)], False, (0, 0, -1)], [[((30, 244, -10), (30, 244, -26)), ((50, 290, -16), (48, 290, -36)), (56, 338, -36)], True, (1, 0, -.4)])): lam(A, f'forro{i}', S, 2, 2, .06, par, n)
lam(A, 'faixa', [((40, 262, -34), (48, 268, -30)), ((66, 306, -52), (62, 318, -46)), ((94, 338, -74), (78, 358, -62)), ((128, 358, -96), (100, 382, -82)), ((147, 392, -106), (130, 396, -100)), (146, 428, -106)], 3, 1.8, .06, nml=(.5, 0, 1), liso=3)
TRI = dict(cabeca=1500, corpo=3000); A.k.update(cabeca=.009, corpo=.017)
def conta(A):
    from collections import Counter
    q = Counter(); [q.update({t: (G.shape[0] - 1) * (G.shape[1] - 1) * 2 * (2 if p_ else 1) * f}) for t, G, p_, f in A.F]; print(q.most_common(40), sum(q.values()))
if __name__ == '__main__': conta(A); foto(A, TRI, 1061, 2.4)
