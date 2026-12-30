"""Pardália (503 Leapardx), técnica 3: Juramento das duas presas. Piloto do estudo soulmonsters-skills-animation-study.

    python tecnicas/pardalia_t3.py            gera tecnicas/pardalia_t3.glb e tecnicas/pardalia_t3.json (medidas)
Quadros a 60 fps: 0 mirar, 10 disparar, 23 cruzar (cambalhota), 43 virar, 50 desviar (giro lateral), 63 caçar, 72 cravar, 79 sair, 96 fim.
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solo import *
N, IMPACTO, ALTURA, RAIO = 97, 72, 1.8, 7.          # altura da forma 2 no jogo, em metros
c = Corpo(os.path.join(AQUI, '..', 'dex', '503_leapardx.glb'), ALTURA); K = c.k; R = RAIO / K      # daqui em diante, unidades do modelo
CAP_R, CAP_H = .45 / K, 1.5 / K                       # alvo do ensaio: cápsula de 1,5 m
# ---- planta (x do jogo é a esquerda; a planta do estudo usa a direita)
pl = lambda d, f: (-d * R, f * R)
S, A, B, C = pl(0, -.78), pl(-.84, -.18), pl(.62, .61), pl(.78, -.36); FIM = -298.                  # rumo da investida
dfim = V(np.sin(np.radians(FIM)), np.cos(np.radians(FIM))); PARA = -dfim * .74
via = Percurso([(S, 78, A, 14, .36), (A, -22, B, -98, .40), (B, -140, C, -205, .36), (C, -272, PARA, FIM, .34)])
anda = curva([(0, 0), (9, 0), (12, .085), (14, .44), (17, .53), (20, .93), (24, 1.03), (41, 1.955), (45, 2.0), (50, 2.075), (60.5, 2.93), (64, 2.985), (68.6, 3.045), (72, 3.955), (76, 4.), (96, 4.)])
CH = {
 'rumo':   [(0, 0), (7, 0), (12, 66), (18, 42), (21, 8), (25, -34), (41, -84), (45, -112), (50, -150), (60, -200), (64, -236), (69, -290), (72, FIM), (96, FIM)],
 'alto':   [(0, 0), (3, -.05), (7, -.18), (9, -.19), (13, -.02), (15.5, -.15), (18.5, -.01), (22, -.19), (24, -.10), (28, .55), (32.5, .98), (37, .62), (41.5, -.02), (45, -.20), (49, -.17), (51, -.06), (55.5, .52), (60.5, -.02), (64, -.22), (67, -.21), (69.4, .16), (70.8, .50), (72, .52), (73.4, .48), (77.5, -.14), (79, -.17), (84, -.12), (92, -.03), (96, 0)],
 'volta':  [(0, 0), (7, 17), (9, 15), (12.5, -13), (15, 9), (18, -10), (21, 8), (24, -26), (26.5, 8), (29.5, 80), (32.5, 176), (35.5, 268), (38.5, 326), (42, 372), (46, 364), (49, 352), (52, 350), (60.5, 372), (64, 370), (67, 358), (69, 324), (71, 332), (72, 342), (73.5, 348), (78, 371), (84, 364), (96, 360)],
 'tomba':  [(0, 0), (9, 0), (13, -12), (17, -5), (21, 16), (25, 6), (41, 4), (45, 20), (50, 16), (52.5, 70), (55, 180), (57.5, 292), (60.5, 362), (64, 374), (69, 366), (72, 360), (96, 360)],
 'recua':  [(0, 0), (8, -.11), (11, 0), (72, 0), (74, 0), (78, -.05), (82, -.12), (90, -.26), (96, -.26)],
 'lado':   [(0, 0), (78, 0), (90, .20), (96, .20)],
 'q_p':    [(0, 0), (8, -6), (12, 12), (15, -14), (18, 12), (22, -16), (24.5, 14), (29, -34), (34, -34), (39, 8), (44, -14), (50, 12), (55, -30), (60, 0), (65, -18), (69, 14), (72, 6), (76, -8), (84, -4), (96, 0)],
 't_p':    [(0, 0), (8, 10), (12, -10), (15, 16), (18, -10), (22, 14), (24.5, -12), (29, 44), (34, 42), (39, -6), (44, 14), (50, -8), (55, 30), (60, 2), (65, 16), (68, -14), (71, -20), (72, -4), (74, 12), (78, 16), (86, 4), (96, 0)],
 't_y':    [(0, 0), (9, 6), (13, 0), (21, -12), (25, 0), (42, -10), (46, -20), (51, 0), (61, -14), (66, -12), (70, -16), (72, 16), (78, 10), (88, 0), (96, 0)],
 't_r':    [(0, 0), (63, 0), (69, -14), (72, 10), (78, 5), (88, 0), (96, 0)],
 'cab':    [(0, 0), (8, -10), (13, 8), (21, 0), (25, 6), (29, 36), (34, 34), (38, -4), (42, -8), (50, 0), (54, 24), (57, 8), (60, 0), (72, 4), (75, 12), (84, 0), (96, 0)],
 'mira':   [(0, 0), (6, .2), (9, 1), (12, .8), (22, .8), (26, 0), (36, 0), (40, .8), (51, .9), (53, 0), (57, .3), (60, 1), (88, 1), (96, 0)],
 'queixo': [(0, 0), (8, 0), (12, 6), (22, 2), (62, 2), (69, 20), (73, 24), (78, 6), (86, 0), (96, 0)],
 'orelha': [(0, 0), (7, 0), (11, -30), (70, -30), (74, -18), (86, 0), (96, 0)],
 'cobra':  [(0, 0), (4, 1), (9, .9), (12, 0), (70, 0), (73, .4), (80, 1), (88, .3), (96, 0)],
 'vento':  [(0, 0), (9, 0), (12.5, 1), (15.5, .35), (18.5, 1), (22, .2), (26, .9), (30, .2), (37, .4), (40, 1), (45, .1), (51, .7), (54, 0), (59, .8), (64, .1), (68, .3), (70.5, 1), (72.5, .6), (76, -1.0), (79, -.8), (86, 0), (96, 0)],
 'enrola': [(0, 0), (24, 0), (29, 1), (35, 1), (40, 0), (51, 0), (54, .8), (58, .8), (61, 0), (96, 0)],
}
CH = {k: curva(v) for k, v in CH.items()}
# ---- apoios: pata, toca, solta, quadro de referência do rastro, ajuste (esquerda, frente)
APOIOS = [('FE', -9, 9, 0, 0, 0), ('FD', -9, 10, 0, 0, 0), ('TE', -9, 12, 0, 0, 0), ('TD', -9, 11, 0, 0, 0),
          ('FD', 14, 16, 14.6, 0, .02), ('FE', 15, 16, 15.4, 0, .04), ('TD', 16, 17, 16.4, 0, 0), ('TE', 16, 17, 16.6, 0, 0),
          ('FE', 21, 23, 21.5, .05, .04), ('FD', 21, 22, 21.3, .02, 0), ('TE', 21, 24, 22.6, .03, .02), ('TD', 22, 24, 22.6, .03, .02),
          ('FD', 42, 47, 43.9, -.02, .04), ('FE', 43, 48, 45, .05, .04), ('TD', 45, 50, 47.5, 0, .03), ('TE', 45, 50, 48, .05, .03),
          ('FE', 61, 66, 63, .05, .04), ('FD', 62, 65, 63.6, 0, .04), ('TD', 63, 68, 65.6, 0, .02), ('TE', 63, 68, 65.8, .04, 0),
          ('FE', 77, 85, 78, .05, .02), ('TE', 77, 89, 79, .03, .06), ('TD', 78, 83, 79, 0, .04),
          ('FD', 85, 110, 96, 0, 0), ('TD', 87, 110, 96, 0, 0), ('FE', 89, 110, 96, 0, 0), ('TE', 92, 110, 96, 0, 0)]
# ---- patas no ar: balanço (graus, + à frente), abertura (graus), alcance (fração da perna), dobra da pata
AR = {
 'F': {'bal': [(9, 10), (12, 66), (14, 42), (17, -30), (18.5, 60), (20, 48), (24, -10), (26, 40), (29, 38), (34, 36), (38, 60), (41, 40), (48, -20), (51, 30), (55, 30), (58, 50), (60, 40), (66, 20), (69, 50), (72, 56), (74, 30), (90, 6)],
       'abre': [(0, 0), (24, 4), (30, 10), (38, 6), (55, 4), (62, 4), (66, 6), (70, 34), (74, 10), (80, 0)],
       'alc': [(9, .8), (12, .96), (14, .95), (17, .62), (18.5, .95), (20, .95), (24, .7), (29, .50), (34, .50), (38, .92), (41, .96), (48, .7), (52, .55), (56, .5), (59, .92), (61, .95), (66, .66), (70, .9), (74, .95), (82, .8), (90, .84)],
       'pata': [(0, 0), (12, -20), (17, 60), (20, -20), (24, 40), (30, 70), (35, 60), (40, -20), (48, 50), (55, 70), (59, -15), (66, 50), (70, 10), (74, -20), (84, 30), (90, 0)]},
 'T': {'bal': [(9, 0), (12, -58), (15, 40), (18, -58), (20, 30), (25, -62), (29, 46), (35, 46), (39, 10), (43, -14), (51, -58), (55, 42), (58, 30), (62, 10), (70, -62), (73, -20), (75, 10), (86, 14), (90, 0)],
       'abre': [(0, 0), (29, 10), (35, 10), (43, 3), (55, 8), (62, 3), (75, 6), (90, 0)],
       'alc': [(9, .9), (12, .98), (15, .74), (18, .98), (20, .72), (25, .98), (29, .52), (35, .52), (39, .8), (43, .9), (51, .98), (55, .52), (59, .78), (62, .9), (70, .98), (73, .8), (75, .88), (86, .7), (90, .84)],
       'pata': [(0, 0), (12, 60), (15, 0), (18, 60), (21, 0), (25, 66), (30, 40), (38, 10), (43, 0), (51, 60), (56, 40), (60, 5), (70, 66), (74, 10), (86, 40), (91, 0)]}}
AR = {k: {j: curva(q) for j, q in v.items()} for k, v in AR.items()}
# a direita arma acima do focinho antes do golpe
ARMA = {'bal': curva([(63, 20), (66, 60), (69, 140), (70.6, 146), (72, 92), (79, 60), (82, 50), (86, 10)]), 'alc': curva([(63, .8), (67, .7), (69.5, .82), (72, .98), (79, .9), (82, .6), (86, .8)]), 'peso': curva([(64, 0), (67, 1), (80, 1), (84, 0)])}

afunda = curva([(0, 0), (IMPACTO + 1.6, 0), (77.5, .50), (80, .48), (89, 0), (96, 0)])               # quanto a cápsula cede sob a pata (fração da altura)
MARCA = V(-dfim[0], 0, -dfim[1]) * CAP_R * .75 + V(0, CAP_H - CAP_R * .34, 0)
INCHA = .22; marca = lambda f: MARCA * V(1 + INCHA * afunda(f), 1 - afunda(f), 1 + INCHA * afunda(f))

def chao(f):                                          # referencial do corpo no chão
    g = CH['rumo'](f); G = ry(g); p = via(anda(f)); return G, V(p[0], 0, p[1]) + G @ V(CH['lado'](f), 0, CH['recua'](f)), g
_W = c.m.mundo(c.m.base); ESPERA = {k: (lambda m: m[1] + m[0] @ c.bola[k])(_W[c.no[v[2]]]) for k, v in PATAS.items()}      # onde as almofadas ficam na espera
def rastro(k, f, dx, dz):
    G, p, g = chao(f); e = 1 if k[1] == 'E' else -1; q = ESPERA[k] if f in (0, 96) else c.ref[PATAS[k][2]] + c.bola[k]; return p + G @ V(q[0] + e * dx, max(0, q[1]) if f in (0, 96) else 0, q[2] + dz), g
PLANTA = [(k, a, b, *rastro(k, r, x, z)) for k, a, b, r, x, z in APOIOS]
def contato(k, f):                                    # apoio que vale agora: peso 1 plantado; 2 quadros para entrar e 2 para sair
    m = None
    for (q, a, b, p, g) in PLANTA:
        if q != k: continue
        w = 1. if a <= f <= b else suave((f - a + 2.2) / 2.2) if f < a else suave(1 - (f - b) / 2.2)
        if w > 0 and (m is None or w > m[0]): m = (w, p, g, a, b)
    return m
def giro_solto(f): G, p, g = chao(f); return ry(g) @ rx(CH['volta'](f)) @ rz(CH['tomba'](f))
def limita(M, g):                                     # corta um giro que passe de g graus
    q = quat(M); q = -q if q[3] < 0 else q; a = 2 * np.degrees(np.arccos(min(1, q[3]))); return M if a <= g else meio(np.eye(3), M, 1.) if a < 1e-3 else mat(np.r_[un(q[:3]) * np.sin(np.radians(g / 2)), np.cos(np.radians(g / 2))])

class Cauda:                                          # mola: a ponta responde depois da base
    def __init__(s): s.x, s.v = np.zeros((4, 3)), np.zeros((4, 3)); s.alvos = []
    def passo(s, w):                                  # w: velocidade angular do corpo no referencial dele, graus por quadro
        s.alvos.append(np.clip(w, -30, 30))
        for i in range(4):
            a = s.alvos[max(0, len(s.alvos) - 1 - 2 * i)]; alvo = np.clip(-a * (.7 + .40 * i), -34, 34); k = .22 - .022 * i
            s.v[i] += (alvo - s.x[i]) * k - s.v[i] * .52; s.x[i] += s.v[i]
        return s.x

def resolve(quadros=range(N), mola=None):
    """Pose de cada quadro (aceita meios quadros). A mola da cauda só anda em quadro inteiro: a segunda passada lê a primeira."""
    Q, mundo, hist, cauda, ant = [], [], [], Cauda(), None
    for f in quadros:
        ch = {k: v(f) for k, v in CH.items()}; G, p, g = chao(f); L = {o: np.eye(3) for o in c.ossos}; W, X = {}, {}
        Rb = giro_solto(f); W['quadril'] = Rb @ eul(ch['q_p']); X['quadril'] = p + V(0, c.HQ + ch['alto'], 0) + Rb @ V(0, 0, c.ref['quadril'][2])
        def poe(o, M=None):
            a = c.pai[o]; M = np.eye(3) if M is None else M; X[o] = X[a] + W[a] @ c.loc[o]; W[o] = W[a] @ M; L[o] = M
        poe('tronco', eul(ch['t_p'], ch['t_y'], ch['t_r']))
        # patas
        for k, (o1, o2, o3) in PATAS.items():
            e = 1 if k[1] == 'E' else -1; a = c.pai[o1]; X[o1] = X[a] + W[a] @ c.loc[o1]; ar = AR[k[0]]; bal, abre, alc, pata = (ar[j](f) for j in ('bal', 'abre', 'alc', 'pata')); at = 1.4 if e < 0 else 0
            bal = ar['bal'](f - at) if f > 24 and f < 60 else bal                                  # as duas patas do par nunca andam coladas
            wa = ARMA['peso'](f) if k == 'FD' else 0
            if wa: bal, alc = bal * (1 - wa) + ARMA['bal'](f) * wa, alc * (1 - wa) + ARMA['alc'](f) * wa; abre *= 1 - wa
            d = rz(e * abre) @ rx(-bal) @ V(0, -1, 0); T = X[o1] + W[a] @ d * alc * c.perna[k]; O = W[a] @ rx(-bal * .55 + pata); m = contato(k, f)
            if k == 'FD' and IMPACTO - 1 <= f <= 82:                                               # a pata que crava
                w = 1. if IMPACTO <= f <= 79 else suave(f - IMPACTO + 2) if f < IMPACTO else suave((82 - f) / 3); Om = ry(FIM) @ rx(-28 + 20 * suave((f - 73) / 5)); O = meio(O, Om, w); T = T * (1 - w) + (marca(f) - Om @ c.bola[k]) * w; m = None; prende = marca(f) if w == 1 else None
            else: prende = None
            if m:
                w, P, gp, t0, t1 = m; sai = suave((f - (t1 - 2.2)) / 3.2) * 46 if t1 < 100 else 0; ent = -12 * suave((t0 + .5 - f) / 2) if t0 > 0 else 0; Oc = ry(gp) @ rx(sai + ent)
                Tc = P - Oc @ c.bola[k]; T = T * (1 - w) + Tc * w; O = meio(O, Oc, w); prende = P if w == 1 else None
            if prende is None: T = T + V(0, max(0, .004 - (T[1] + float((c.sola[k] @ O.T)[:, 1].min()))), 0)      # no ar, a pata não atravessa o chão
            guia = W[a] @ V(e * .10, 0, -1); r1, r2, _ = dois_ossos(X[o1], T, *c.seg[k], guia, V(0, 0, -1)); W[o1], W[o2] = r1, r2; X[o2] = X[o1] + r1 @ c.loc[o2]; X[o3] = X[o2] + r2 @ c.loc[o3]; W[o3] = O
            L[o1], L[o2], L[o3] = W[a].T @ r1, r1.T @ r2, r2.T @ O
        # cabeça: primeiro a pose, depois a mira no alvo, com limite do pescoço
        X['cabeca'] = X['tronco'] + W['tronco'] @ c.loc['cabeca']; M = eul(ch['cab']); v = W['tronco'].T @ un(V(0, .62 * CAP_H, 0) - X['cabeca'] - V(0, .1, 0)); az, el = np.degrees(np.arctan2(v[0], v[2])), -np.degrees(np.arcsin(np.clip(v[1], -1, 1)))
        poe('cabeca', meio(M, eul(np.clip(el, -42, 38), np.clip(az, -58, 58)), ch['mira']))
        for o in ('queixo', 'broto', 'juba', 'orelha_E', 'orelha_D', 'laco', 'babado'): poe(o)
        L['queixo'] = rx(ch['queixo']); L['orelha_E'], L['orelha_D'] = rx(ch['orelha']), rx(ch['orelha'])
        w = np.zeros(3)
        if ant is not None: q = quat(ant.T @ W['quadril']); q = -q if q[3] < 0 else q; w = np.degrees(2 * q[:3])
        ant = W['quadril']; x = cauda.passo(w).copy() if mola is None else mola[int(f)] * (1 - f % 1) + mola[min(N - 1, int(f) + 1)] * (f % 1); hist.append(x); y = np.clip(x, -11, 11)
        L['juba'], L['broto'], L['laco'], L['babado'] = eul(*(y[1] * (.8, .5, .6))), eul(*(y[2] * (.9, .5, .7))), eul(*y[2]), eul(np.clip(y[1][0], -3, 8))
        # víbora: segue a bacia, mira antes da cabeça e se fecha contra o dorso nas voltas
        cb, en = ch['cobra'], ch['enrola']; ve = ch['vento']; base = [(-6 * cb - 20 * en - 34 * ve, 0, 0), (16 * cb - 16 * en - 20 * ve, 0, 0), (20 * cb + 14 * en + 26 * ve, 0, 0), (-16 * cb + 10 * en + 30 * ve, 6 * cb, 0)]
        for i in range(4): L[f'vibora{i + 1}'] = eul(*(x[i] * (.75, .8, .9) + V(*base[i])))
        Lq, Xq = G.T @ W['quadril'], G.T @ (X['quadril'] - p); L['quadril'] = Lq
        # começa e termina na espera, para emendar sem salto
        we = max(suave(1 - f / 2.5), suave((f - 90) / 6))
        if we: L = {o: meio(L[o], c.espera[o], we) for o in L}; Xq = Xq * (1 - we) + c.esp_pos * we
        Q.append({o: (L[o], Xq if o == 'quadril' else None) for o in c.ossos}); mundo.append((p, g))
    return Q, mundo, np.array(hist)

def mede(arq):
    """Mede no arquivo gravado, amostrado a 30, 60 e 120 fps (o que o jogo mostraria, já com a interpolação)."""
    from carinho import Mon
    m = Mon(arq); ex = m.an['tecnica3']['extras']; r_ = np.array(ex['raiz']); R_ = {}
    J = {k: m.nome.index(v[2]) for k, v in PATAS.items()}; cot = {k: [m.nome.index(o) for o in v] for k, v in PATAS.items()}
    for fps in (30, 60, 120):
        pior = {k: [0., 0.] for k in (*PATAS, 'golpe')}; baixo = [9, 0, '']; longe = 0; dobra = {k: [180., 0] for k in PATAS}; salto = [0., 0.]; ant = None
        for f in np.arange(0, 96.01, 60 / fps):
            t = f / 60; P = m.pose('tecnica3', t); M = m.mundo(P); q = [np.interp(t, r_[:, 0], r_[:, i]) for i in range(1, 5)]; G = ry(np.degrees(q[3])); p = V(*q[:3])
            em = lambda k: p + G @ (M[J[k]][1] + M[J[k]][0] @ c.bola[k])
            for k, a, b, *A_ in ex['apoios']:
                if a - 1e-6 <= t <= b + 1e-6: d = float(np.linalg.norm(em(k) - V(*A_))) / c.perna[k] * 100; pior[k] = max(pior[k], [d, float(f)])
            if IMPACTO <= f <= 79: d = float(np.linalg.norm(em('FD') - marca(f))) / c.perna['FD'] * 100; pior['golpe'] = max(pior['golpe'], [d, float(f)])
            for k, (a, b, d_) in cot.items():                 # ângulo interno da dobra
                u, v = un(M[a][1] - M[b][1]), un(M[d_][1] - M[b][1]); dobra[k] = min(dobra[k], [float(np.degrees(np.arccos(np.clip(u @ v, -1, 1)))), float(f)])
            if fps == 60:
                X = m.pele(P) @ G.T + p; i = X[:, 1].argmin(); baixo = min(baixo, [float(X[i, 1]) * K * 100, float(f), str(c.dom[i])]); longe = max(longe, float(np.hypot(X[:, 0], X[:, 2]).max()) * K)
        R_[fps] = dict(deslize_pct={k: [round(float(v[0]), 1), float(v[1])] for k, v in pior.items()}, menor_dobra={k: [round(v[0]), float(v[1])] for k, v in dobra.items()})
        if fps == 60: R_[fps].update(mais_baixo_cm=[round(baixo[0], 1), *baixo[1:]], alcance_m=round(longe, 2))
    return R_
if __name__ == '__main__':
    _, _, mola = resolve(); FS = np.arange(0, N - .5, .5); Q, mundo, _ = resolve(FS, mola)      # 97 poses e os meios quadros entre elas
    ex = dict(fps=FPS, escala=K, raio=RAIO, impacto=IMPACTO / FPS, raiz=[[float(f) / FPS, *map(float, p), float(np.radians(g))] for f, (p, g) in zip(FS, mundo)], apoios=[[k, a / FPS, min(b, N - 1) / FPS, *map(float, P)] for k, a, b, P, _ in PLANTA], alvo=dict(raio=CAP_R, altura=CAP_H, incha=INCHA, afunda=[afunda(f) for f in FS]),
              fases=[['Mirar', 0], ['Disparar', 10], ['Cruzar', 23], ['Virar', 43], ['Desviar', 50], ['Caçar', 63], ['Cravar', 72], ['Sair', 79]], planta=[[*map(float, via(x))] for x in np.linspace(0, 4, 121)], pontos=dict(S=S, A=A, B=B, C=C))
    arq = os.path.join(AQUI, 'pardalia_t3.glb'); grava_glb(c, arq, 'tecnica3', Q, ex); r = mede(arq); json.dump(r, open(os.path.join(AQUI, 'pardalia_t3.json'), 'w'), indent=1)
    for k, v in r.items(): print(k, 'fps', v)
