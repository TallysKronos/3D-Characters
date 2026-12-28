"""Viagem do Canhastro: os clipes do tamer que tocam junto com os de dex/1028_canhastro_viagem.glb.

    python mascotes/dex/1028_canhastro_viagem.py      gera o Canhastro com os clipes de viagem
    python mascotes/viagem.py                         gera mascotes/viagem/tamer_masculino.glb, _feminino e _robusto (so ossos e clipes, sem malha)
    python mascotes/viagem.py --confere               mede mao, pe, corpo dentro do Canhastro e a emenda entre os clipes

Le uniforme/animados/*.glb e nao grava nada la. Os clipes casam com o tamer pelo NOME do osso. No jogo o tamer vira filho do osso 'assento', escala 1/escala.
Contas em metros do jogo, no mundo do Canhastro: x = esquerda dele, y = alto, z = frente. O tamer em repouso olha para -z; o assento ja o vira de frente."""
import glob, json, os, struct, sys
import numpy as np
import carinho as c
AQUI = os.path.dirname(os.path.abspath(__file__)); MON = os.path.join(AQUI, 'dex', '1028_canhastro_viagem.glb'); SAI = os.path.join(AQUI, 'viagem'); QUEM = ('masculino', 'feminino', 'robusto'); FPS = 30
un = c.un; sv = lambda t, a=0., b=1.: (lambda x: x * x * (3 - 2 * x))(float(np.clip((t - a) / (b - a), 0, 1))); S = lambda f, k=1, d=0.: float(np.sin(2 * np.pi * (f * k + d)))
R_ = lambda p=0, y=0, r=0: c.mat(c.eul(p, y, r)); VIRA = R_(0, 180)
def quat(R):
    t = np.trace(R); q = np.zeros(4)
    if t > 0: s = np.sqrt(t + 1) * 2; q[:] = ((R[2, 1] - R[1, 2]) / s, (R[0, 2] - R[2, 0]) / s, (R[1, 0] - R[0, 1]) / s, s / 4)
    else: i = int(np.argmax(np.diag(R))); j, k = (i + 1) % 3, (i + 2) % 3; s = np.sqrt(1 + R[i, i] - R[j, j] - R[k, k]) * 2; q[i] = s / 4; q[j] = (R[j, i] + R[i, j]) / s; q[k] = (R[k, i] + R[i, k]) / s; q[3] = (R[k, j] - R[j, k]) / s
    return q / np.linalg.norm(q)
def mist(A, B, w):                                                           # mistura de dois giros
    a, b = quat(A), quat(B); b = -b if a @ b < 0 else b; q = a * (1 - w) + b * w; return c.mat(q / np.linalg.norm(q))
def base(d, n): z = un(np.cross(d, n)); return np.stack([d, np.cross(z, d), z], 1)
def trilho(*k):
    """Curva que passa pelas chaves (t, valor) sem parar nem passar do ponto."""
    T = np.array([q[0] for q in k], float); V = np.array([q[1] for q in k], float); V = V.reshape(len(T), -1); h = np.diff(T)[:, None]; d = np.diff(V, axis=0) / h; m = np.zeros_like(V)
    for i in range(1, len(T) - 1): a, b = d[i - 1], d[i]; m[i] = np.where(a * b > 0, 2 * a * b / np.where(a + b == 0, 1, a + b), 0)
    def f(t):
        t = float(np.clip(t, T[0], T[-1])); i = min(len(T) - 2, max(0, np.searchsorted(T, t, 'right') - 1)); H = T[i + 1] - T[i]; s = (t - T[i]) / H
        r = (2 * s ** 3 - 3 * s * s + 1) * V[i] + (s ** 3 - 2 * s * s + s) * H * m[i] + (3 * s * s - 2 * s ** 3) * V[i + 1] + (s ** 3 - s * s) * H * m[i + 1]; return r if len(r) > 1 else float(r[0])
    return f
class Nave(c.Mon):
    def __init__(s):
        super().__init__(MON); s.I = {n: i for i, n in enumerate(s.nome)}; s.ex = {k: a['extras'] for k, a in s.an.items()}; s.K = s.ex['espera']['escala']; s.rep = s.mundo({i: [np.array((0, 0, 0, 1.)), np.array(x.get('translation', (0, 0, 0.)), float)] for i, x in enumerate(s.no)}); s.guarda = {}
    def dur(s, k): return max(float(s.le(q['input']).max()) for q in s.an[k]['samplers'])
    def em(s, k, t):
        """Ossos no mundo, em metros do jogo."""
        q = (k, round(t, 4))
        if q not in s.guarda: s.guarda[q] = {n: (R, p * s.K) for n, (R, p) in ((s.nome[i], v) for i, v in s.mundo(s.pose(k, t)).items())}
        return s.guarda[q]
    def ponto(s, M, osso, x): R, p = M[osso]; return R @ (np.asarray(x, float) - s.rep[s.I[osso]][1]) * s.K + p      # x = ponto no modelo em repouso
def raio(X, T, o, d):
    a, b, q = (X[T[:, k]] for k in range(3)); e1, e2 = b - a, q - a; h = np.cross(d, e2); det = (e1 * h).sum(1); ok = abs(det) > 1e-12; f = 1 / np.where(ok, det, 1); s = o - a; u = f * (s * h).sum(1); r = np.cross(s, e1); v = f * (r @ d); t = f * (e2 * r).sum(1); return np.sort(t[ok & (u >= -1e-6) & (v >= -1e-6) & (u + v <= 1 + 1e-6)])
CHIFRE = np.array([(.07, 1.925, .25), (.105, 2.025, .14), (.155, 2.135, -.01), (.205, 2.255, -.23)])      # eixo do chifre no modelo, da raiz a ponta
def chifre(u): x = np.clip(u, 0, 1) * 3; i = min(2, int(x)); return CHIFRE[i] * (1 - x + i) + CHIFRE[i + 1] * (x - i), un(CHIFRE[i + 1] - CHIFRE[i])
MAOS = ('IndexProximal', 'IndexIntermediate', 'IndexDistal', 'MiddleProximal', 'MiddleIntermediate', 'MiddleDistal', 'RingProximal', 'RingIntermediate', 'RingDistal', 'LittleProximal', 'LittleIntermediate', 'LittleDistal')
class Tamer(c.Arq):
    def __init__(s, q):
        super().__init__(os.path.join(AQUI, '..', 'uniforme', 'animados', q + '.glb')); s.q = q; s.hb = {b['bone']: b['node'] for b in s.G['extensions']['VRM']['humanoid']['humanBones']}; s.I = {n: i for i, n in enumerate(s.nome)}
        s.b0 = {i: [np.array(x.get('rotation', (0, 0, 0, 1.)), float), np.array(x.get('translation', (0, 0, 0.)), float)] for i, x in enumerate(s.no)}; assert max(abs(v[0][:3]).max() for v in s.b0.values()) < 1e-6, 'o repouso do tamer tem giro'
        s.p0 = {k: s.mundo(s.b0)[i][1] for k, i in s.hb.items()}; s.sola = float(s.p0['leftFoot'][1]); s.gordo = 1.35 if q == 'robusto' else 1.; s.solto = {i: s.pose('montado', 0)[i][0] for i in range(len(s.no)) if any(w in s.nome[i] for w in ('Coat', 'Bag', 'Zipper', 'Goggles'))}
        s.braco = float(np.linalg.norm(s.p0['leftLowerArm'] - s.p0['leftUpperArm']) + np.linalg.norm(s.p0['leftHand'] - s.p0['leftLowerArm'])); s.perna = float(np.linalg.norm(s.p0['leftLowerLeg'] - s.p0['leftUpperLeg']) + np.linalg.norm(s.p0['leftFoot'] - s.p0['leftLowerLeg']))
    def membro(s, A, B, C, h, alvo, polo, flex):
        """Dois ossos ate o alvo. Devolve os giros do mundo e quanto faltou."""
        a0, b0 = s.p0[B] - s.p0[A], s.p0[C] - s.p0[B]; la, lb = np.linalg.norm(a0), np.linalg.norm(b0); v = alvo - h; D = np.linalg.norm(v); d = min(max(D, abs(la - lb) + .02), (la + lb) * .997); u = v / D; p = un(polo - u * (polo @ u)); k = (la * la + d * d - lb * lb) / (2 * d); y = np.sqrt(max(0, la * la - k * k)); j = h + u * k + p * y; f = h + u * d; n = np.cross(p, u)
        n0 = lambda q: un(np.cross(un(q), flex)); return base(un(j - h), n) @ base(un(a0), n0(a0)).T, base(un(f - j), n) @ base(un(b0), n0(b0)).T, f, D - d
    def resolve(s, e):
        """e = estado no mundo: hip (lugar, giro), curva (graus das costas), torce, olha (giro da cabeca no mundo), pe = {l: (tornozelo, giro)}, mao = {l: (ponto, eixo, aperto)}, joelho (para onde aponta, no referencial do quadril), anda (1 = joelho dobra para a frente da perna)."""
        W, G = {}, {}; H, RH = e['hip']; W['hips'], G['hips'] = H, RH; cu, to, tb = e.get('curva', 0), e.get('torce', 0), e.get('tomba', 0); off = lambda a, b: s.p0[b] - s.p0[a]
        for a, b, w in (('hips', 'spine', .5), ('spine', 'chest', .5)): W[b] = W[a] + G[a] @ off(a, b); G[b] = G[a] @ R_(-cu * w, to * w, tb * w)
        W['neck'] = W['chest'] + G['chest'] @ off('chest', 'neck'); G['neck'] = mist(G['chest'], e['olha'], .45); W['head'] = W['neck'] + G['neck'] @ off('neck', 'head'); G['head'] = mist(G['chest'], e['olha'], 1.); falta = {}; dedos = {}
        for l, x in (('left', 1), ('right', -1)):                            # x = +1: lado +x do mundo quando o tamer olha para +z
            W[l + 'Shoulder'] = W['chest'] + G['chest'] @ off('chest', l + 'Shoulder'); G[l + 'Shoulder'] = G['chest']; h = W[l + 'UpperArm'] = W[l + 'Shoulder'] + G['chest'] @ off(l + 'Shoulder', l + 'UpperArm'); pt, ax, ap = e['mao'][l]; F = un(pt - h); polo = np.cross(F, RH[:, 0]) + RH @ np.array((-.6 * x, 0, 0.)); al = np.array(pt, float); dentro = RH @ np.array((e.get('dentro', 1.3) * x, 0, 0))      # a mao abraca por fora, com a palma para dentro e para baixo
            for _ in range(1):                                               # o punho fica atras do que a mao segura
                if ap > 0: ax_ = un(np.asarray(ax, float)); f = un((.5 * F + dentro) - ax_ * ((.5 * F + dentro) @ ax_)); pn = -x * np.cross(ax_, f); al = pt - (f * .075 + pn * .045) * ap
                v = al - h; m = np.linalg.norm(v); al = h + v * min(1., (.94 + .06 * ap) * s.braco / m) if ap < 1 else al      # mao solta: braco sempre um pouco dobrado
                a, b, w, fa = s.membro(l + 'UpperArm', l + 'LowerArm', l + 'Hand', h, al, polo, np.array((0, 0, -1.)))
            G[l + 'UpperArm'], G[l + 'LowerArm'] = a, b; W[l + 'LowerArm'] = h + a @ off(l + 'UpperArm', l + 'LowerArm'); W[l + 'Hand'] = w; g = b
            if ap > 0: f0 = un(off(l + 'LowerArm', l + 'Hand')); f = un((.5 * F + dentro) - ax_ * ((.5 * F + dentro) @ ax_)); pn = -x * np.cross(ax_, f); g = mist(b, np.stack([f, pn, np.cross(f, pn)], 1) @ np.stack([f0, (0, -1., 0), np.cross(f0, (0, -1., 0))], 1).T, ap)
            G[l + 'Hand'] = g; falta['mao_' + l] = fa; dedos[l] = 18 + 58 * ap
            h = W[l + 'UpperLeg'] = H + RH @ off('hips', l + 'UpperLeg'); pp, Rp = e['pe'][l]; a, b, w, fa = s.membro(l + 'UpperLeg', l + 'LowerLeg', l + 'Foot', h, pp, np.cross(RH[:, 0], un(pp - h)) * e.get('anda', 0) + RH @ np.array(e['joelho'][l], float), np.array((0, 0, 1.))); G[l + 'UpperLeg'], G[l + 'LowerLeg'], G[l + 'Foot'] = a, b, Rp; W[l + 'LowerLeg'] = h + a @ off(l + 'UpperLeg', l + 'LowerLeg'); W[l + 'Foot'] = w; falta['pe_' + l] = fa
        return W, G, dedos, falta
    def locais(s, W, G, dedos, As, vento, f):
        """Do mundo para os ossos. As = (giro, lugar) do assento."""
        o = {i: q for i, (q, _) in s.b0.items()}; pai = {}
        for k, i in s.hb.items():
            if k in G:
                a = s.pai.get(i)
                while a is not None and a not in [s.hb[x] for x in G]: a = s.pai.get(a)
                o[i] = quat((As[0] if a is None else G[next(x for x in G if s.hb[x] == a)]).T @ G[k])
        for l, x in (('left', 1), ('right', -1)):
            for n in MAOS:
                i = s.hb.get(l + n)
                if i is not None: o[i] = c.eul(0, 0, x * dedos[l] * (1. if 'Prox' in n else .9 if 'Inter' in n else .6))
        o.update(s.solto); fl = lambda d, k=2: S(f, k, d)
        for i, n in enumerate(s.nome):
            if 'Coat' in n: o[i] = c.qm(o[i], c.eul(-(26 if n[-1] == '1' else 14) * vento * (1 + .10 * fl(i * .07)), 0, 0))
            elif n[:4] == 'Hair': o[i] = c.eul(-(5 if 'Fringe' in n else 13) * vento * (1 + .16 * fl(i * .13)), 0, 0)
        return o, As[0].T @ (W['hips'] - As[1])
# ---------------------------------------------------------------- estados
N = None
def ombros(t_, e):
    H, RH = e['hip']; p, G, a = H, RH, 'hips'
    for b in ('spine', 'chest'): p = p + G @ (t_.p0[b] - t_.p0[a]); G = G @ R_(-e['curva'] * .5); a = b
    return [p + G @ (t_.p0[l + 'UpperArm'] - t_.p0['chest']) for l in ('left', 'right')]
def preso(t_, k, t, th=0., curva=8., g=0., olha=(0, 0, 0), pula=0.):
    """Senta e inclina o corpo o necessario para a mao mais longe alcancar o que segura, sem o ombro encostar nela."""
    def mede(a, b): e = senta(t_, k, t, a, b, g, olha, pula); D = [float(np.linalg.norm(e['mao'][l][0] - o)) for l, o in zip(('left', 'right'), ombros(t_, e))]; return e, max(D), min(D)
    a, b = th, curva
    for _ in range(9):
        e, D, d = mede(a, b); fora = max(0, D - (.93 - .09 * g) * t_.braco) - max(0, .21 - d)
        if abs(fora) < .002: break
        j = 1 if fora < 0 else 0; g1, g2 = (mede(a + 1, b)[1 + j] - (D, d)[j]), (mede(a, b + 1)[1 + j] - (D, d)[j]); q = -fora / max(g1 * g1 + g2 * g2, 2e-5); a += float(np.clip(q * g1, -14, 14)); b += float(np.clip(q * g2, -14, 14)); b = float(np.clip(b, -6, 60))
    return senta(t_, k, t, a, b, g, olha, pula)
def senta(t_, k, t, th=0., curva=8., g=0., olha=(0, 0, 0), pula=0.):
    """Sentado no pescoco. th = quanto o tamer se levanta em relacao as costas do Canhastro (negativo = para tras); g = 0 segura o pescoco, 1 os chifres; olha = giro da cabeca no mundo."""
    M = N.em(k, t); Rt = M['tronco'][0]; A = M['assento'][1]; r = np.radians(th); alto = .14 * (1.12 if t_.q == 'robusto' else 1.); H = A + Rt @ (np.array((0, np.cos(r), np.sin(r))) * (alto + pula)); RH = Rt @ R_(th) @ VIRA; roll = np.degrees(np.arctan2(Rt[1, 0], Rt[1, 1])) if abs(Rt[1, 1]) > .3 else 0
    pe, mao = {}, {}; us = np.linspace(.12, .72, 13); om = ombros(t_, dict(hip=(H, RH), curva=curva)); zs = np.mean([[(RH.T @ (N.ponto(M, 'cabeca', chifre(u)[0] * np.array((x, 1, 1))) - o))[2] for u in us] for x, o in zip((1, -1), om)], 0); u = float(np.interp(-.17, np.maximum.accumulate(zs), us))      # segura o chifre a 17 cm na frente do ombro: a mao corre por ele
    for l, x in (('left', 1), ('right', -1)):
        pe[l] = (N.ponto(M, 'tronco', (x * PE[t_.q][0], PE[t_.q][1], PE[t_.q][2])), Rt @ R_(th * .55 + 24) @ VIRA @ R_(0, -14 * x)); e = np.array((x, 1, 1)); a, ea = N.ponto(M, 'cabeca', NUCA[t_.q] * e), M['cabeca'][0] @ un(np.array((-.25 * x, 1., .1))); q, eq = chifre(u); b, eb = N.ponto(M, 'cabeca', q * e), M['cabeca'][0] @ (eq * e)
        mao[l] = (a * (1 - g) + b * g + RH @ np.array((0, .10, .05)) * 4 * g * (1 - g), un(ea * (1 - g) + eb * g), 1. - 1.6 * g * (1 - g))
    return dict(hip=(H, RH), curva=curva, olha=R_(*olha) @ VIRA, pe=pe, mao=mao, joelho={'left': (-.9, .55, -.6), 'right': (.9, .55, -.6)})
PE = {'masculino': (.20, 1.73, .12), 'feminino': (.20, 1.73, .12), 'robusto': (.22, 1.735, .09)}; NUCA = dict(masculino=np.array((.105, 1.785, .035)), feminino=np.array((.105, 1.785, .035)), robusto=np.array((.135, 1.715, -.03))); CHAO = dict(masculino=(12, 14), feminino=(11, 13), robusto=(8, 16)); G0 = dict(masculino=0., feminino=0., robusto=1.)      # CHAO: inclinacao e costas de quem espera sentado
def une(A, B, w):
    m = lambda a, b: a * (1 - w) + b * w; mm = lambda a, b: (m(a[0], b[0]), mist(a[1], b[1], w)); pol = lambda k: {l: m(np.array(A[k][l], float), np.array(B[k][l], float)) for l in ('left', 'right')}
    return dict(hip=mm(A['hip'], B['hip']), curva=m(A['curva'], B['curva']), torce=m(A.get('torce', 0), B.get('torce', 0)), olha=mist(A['olha'], B['olha'], w), pe={l: mm(A['pe'][l], B['pe'][l]) for l in A['pe']}, mao={l: (m(A['mao'][l][0], B['mao'][l][0]), un(m(np.asarray(A['mao'][l][1], float), np.asarray(B['mao'][l][1], float))), m(A['mao'][l][2], B['mao'][l][2])) for l in A['mao']}, joelho=pol('joelho'), anda=m(A.get('anda', 0), B.get('anda', 0)))
def topo(k, t, x, z):
    q = ('X', k, round(t, 3))
    if q not in N.guarda: N.guarda[q] = N.pele(N.pose(k, t)) * N.K
    r = raio(N.guarda[q], N.T, np.array([x, 6., z]), np.array([0, -1., 0])); return 6 - r[0] if len(r) else 0.
def rampa(t_, k, tag, passos, hips, vira, curva, livre):
    """Sobe ou desce pela cauda. passos = {lado: [(t0, t1, x, z, y ou None = superficie, ponta)]}: chega em t0 e fica ate t1."""
    P = {l: [(a, b, np.array((x, (topo(k, tag, x, z) if y is None else y) + t_.sola + .012 * (y is None), z)), pt, gi) for a, b, x, z, y, pt, gi in L] for l, L in passos.items()}; hx, vi, cu = trilho(*hips), trilho(*vira), trilho(*curva)
    liso = []
    def f(t, cru=False):
        H = hx(t) * np.array((1, 1, 1.)); H[1] += t_.p0['hips'][1] - .889; pe = {}
        for l, L in P.items():
            i = max(j for j, q in enumerate(L) if q[0] <= t + 1e-6); a = L[i]; no_chao = t <= a[1] or i == len(L) - 1; firme = {**(firme if l != next(iter(P)) else {}), l: no_chao}
            if t <= a[1] or i == len(L) - 1: pe[l] = (a[2], R_(a[3], a[4]) @ VIRA)
            else:
                b = L[i + 1]; w = (t - a[1]) / (b[0] - a[1]); s = w * w * (3 - 2 * w); p = a[2] * (1 - s) + b[2] * s; p[1] = a[2][1] * (1 - sv(w, 0, .8)) + b[2][1] * sv(w, 0, .8) + (.15 if abs(a[2][1] - b[2][1]) < .4 else .03) * np.sin(np.pi * w); pe[l] = (p, R_(a[3] * (1 - s) + b[3] * s + 30 * np.sin(np.pi * w) * (1 - w), a[4] * (1 - s) + b[4] * s) @ VIRA)
        RH = R_(6, vi(t)) @ VIRA; al = t_.perna * (.94 if cru else .985)
        if not cru: H = np.array([np.interp(t, liso[0], liso[1][:, j]) for j in range(3)])
        for so in (True, False):                                             # o pe que pisa manda na altura do quadril; o que voa e que se encolhe
            for l in pe:
                if firme[l] != so or (so and not cru): continue
                q = RH @ (t_.p0[l + 'UpperLeg'] - t_.p0['hips']); d = pe[l][0] - H - q; dh = float(np.hypot(d[0], d[2]))
                if np.linalg.norm(d) <= al: continue
                if so: k = min(1., al * .96 / max(dh, 1e-9)); H = H + np.array((d[0], 0, d[2])) * (1 - k); dh *= k; H[1] = pe[l][0][1] + np.sqrt(max(0, al * al - dh * dh)) - q[1]
                else: pe[l] = (H + q + d * al / np.linalg.norm(d), pe[l][1])
        if cru: return H
        ba = livre(t); mao = {l: (H + RH @ np.array(((-x) * (.25 + .05 * t_.gordo), .10 + .10 * abs(ba), -.10 - .26 * ba * x)), RH @ np.array((0, 0, 1.)), 0.) for l, x in (('left', 1), ('right', -1))}
        return dict(hip=(H, RH), curva=cu(t), torce=10 * ba, olha=R_(4, vi(t) * .6) @ VIRA, pe=pe, mao=mao, anda=1., joelho={'left': (-.2, 0, 0), 'right': (.2, 0, 0)})
    # o caminho do quadril passa uma vez pelo limite das pernas e depois e alisado: sem tranco quando troca o pe de apoio
    T = np.arange(-.3, N.dur(k) + .3, 1 / 60); H = np.array([f(max(0, x), True) for x in T]); g = np.exp(-.5 * (np.arange(-12, 13) / 4.2) ** 2); g /= g.sum(); B = np.pad(H, ((12, 12), (0, 0)), 'edge'); liso += [T, np.stack([np.convolve(B[:, j], g, 'valid') for j in range(3)], 1)]
    return f
def clipes(t_):
    """{clipe do Canhastro: (funcao(t, f) -> estado, vento)}"""
    D = {k: N.dur(k) for k in N.an}; P = lambda k, th, cu, g=1., olha=(6, 0, 0), am=1.: (lambda t, f: preso(t_, k, t, th + am * 1.5 * S(f, 1, -.12), cu + am * 2 * S(f, 1, -.2), g, (olha[0], olha[1], olha[2])))
    C = {'espera': (P('espera', *CHAO[t_.q], G0[t_.q], (2, 0, 0)), 0), 'andar': (lambda t, f: preso(t_, 'andar', t, CHAO[t_.q][0] + 2 * S(f, 2, .1), CHAO[t_.q][1] + 3 * S(f, 2, 0), G0[t_.q], (4, 0, 0)), .12)}
    L = dict(voo=(-36, 18, 6, 0, .55), voo_rapido=(-36, 12, 8, 0, 1.), voo_esquerda=(-36, 18, 4, 16, .6), voo_direita=(-36, 18, 4, -16, .6), voo_sobe=(-22, 20, -16, 0, .6), voo_desce=(-46, 22, 22, 0, .7), mergulho=(-46, 24, 26, 0, 1.2))
    for k, (th, cu, ol, yaw, ve) in L.items(): C[k] = (P(k, th, cu, 1., (ol, yaw, -.7 * np.sign(yaw) * 18), .5 if ve >= 1 else 1.), ve)
    C['voo_parado'] = (P('voo_parado', -16, 10, 1., (4, 0, 0)), .1); K = lambda k, *q: trilho(*[(a, b) for a, b in q])
    def solto(k, th, cu, g, ol, ve): a, b, d, o, v = (trilho(*q) for q in (th, cu, g, ol, ve)); return (lambda t, f: preso(t_, k, t, a(t), b(t), max(d(t), G0[t_.q]), (o(t), 0, 0)), v)
    th0 = lambda k: L[k][0] + 1.5 * S(0, 1, -.12) * (.5 if L[k][4] >= 1 else 1.); cu0 = lambda k: L[k][1] + 2 * S(0, 1, -.2) * (.5 if L[k][4] >= 1 else 1.); pth, pcu = -16 + 1.5 * S(0, 1, -.12), 10 + 2 * S(0, 1, -.2); eth, ecu = CHAO[t_.q][0] + 1.5 * S(0, 1, -.12), CHAO[t_.q][1] + 2 * S(0, 1, -.2)
    d = D['voo_freia']; C['voo_freia'] = solto('voo_freia', [(0, th0('voo')), (.46 * d, 16), (.64 * d, 14), (d, pth)], [(0, cu0('voo')), (.46 * d, 26), (d, pcu)], [(0, 1), (d, 1)], [(0, 6), (.46 * d, 10), (d, 4)], [(0, .55), (.48 * d, -.35), (d, .1)])
    d = D['voo_arranca']; C['voo_arranca'] = solto('voo_arranca', [(0, pth), (.32 * d, -10), (.55 * d, -38), (d, th0('voo'))], [(0, pcu), (.32 * d, 10), (.55 * d, 4), (d, cu0('voo'))], [(0, 1), (d, 1)], [(0, 4), (.32 * d, 8), (d, 6)], [(0, .1), (.35 * d, 0), (.65 * d, 1.2), (d, .55)])
    d = D['decolar']; C['decolar'] = solto('decolar', [(0, eth), (.10 * d, 14), (.31 * d, -8), (.40 * d, -6), (.45 * d, -4), (.60 * d, -8), (d, -8)], [(0, ecu), (.10 * d, 12), (.31 * d, 30), (.42 * d, 24), (.60 * d, 14), (d, 14)], [(0, 0), (.03 * d, 0), (.11 * d, 1), (d, 1)], [(0, 2), (.12 * d, 14), (.31 * d, 0), (.45 * d, -20), (d, -24)], [(0, 0), (.36 * d, .05), (.44 * d, .8), (d, 1.1)])
    d = D['chegar_espaco']; C['chegar_espaco'] = solto('chegar_espaco', [(0, th0('voo_rapido')), (.55 * d, th0('voo_rapido')), (.72 * d, -16), (d, th0('voo'))], [(0, cu0('voo_rapido')), (.55 * d, cu0('voo_rapido')), (.74 * d, 26), (d, cu0('voo'))], [(0, 1), (d, 1)], [(0, 8), (.7 * d, 0), (d, 6)], [(0, 1.), (.55 * d, 1.), (.76 * d, 0), (d, .55)])
    d = D['entrar_planeta']; C['entrar_planeta'] = solto('entrar_planeta', [(0, th0('voo')), (.30 * d, -32), (d, th0('mergulho'))], [(0, cu0('voo')), (.30 * d, 12), (d, cu0('mergulho'))], [(0, 1), (d, 1)], [(0, 6), (.3 * d, 4), (d, 26)], [(0, .55), (.3 * d, .4), (d, 1.2)])
    d = D['pousar']; C['pousar'] = solto('pousar', [(0, th0('mergulho')), (.24 * d, 6), (.56 * d, 6), (.67 * d, -14), (.78 * d, -8), (d, eth)], [(0, cu0('mergulho')), (.24 * d, 12), (.56 * d, 10), (.68 * d, 34), (d, ecu)], [(0, 1), (.80 * d, 1), (.93 * d, 0), (d, 0)], [(0, 26), (.24 * d, 24), (.6 * d, 14), (.7 * d, 20), (d, 2)], [(0, 1.2), (.24 * d, -.5), (.6 * d, -.2), (.68 * d, 0), (d, 0)])
    # subir: corre pela cauda, cinco apoios, monta e segura o pescoco
    tg = .36 * D['montar']; pos = N.em('montar', tg); As = pos['assento'][1]; z0 = -1.75; y0 = lambda z, x=0.: topo('montar', tg, x, z) + .80
    ps = dict(right=[(0, .90, .62, z0 + .05, 0., 0, -8), (1.30, 1.56, .02, -1.42, None, -14, -10), (1.96, 2.24, -.07, -.52, None, -12, 0), (2.52, 9, -.16, .42, None, -10, 0)], left=[(0, .93, .90, z0 - .02, 0., 0, -8), (1.62, 1.94, .06, -.95, None, -16, -6), (2.24, 2.54, .10, .06, None, -12, 0), (2.80, 9, .16, .60, None, -8, 0)])
    hp = [(0, (.76, .885, z0)), (.55, (.76, .87, z0)), (.86, (.72, .72, z0 + .01)), (1.02, (.60, 1.02, z0 + .07)), (1.14, (.44, 1.32, z0 + .14)), (1.30, (.22, 1.42, z0 + .26)), (1.62, (.05, y0(-1.2), -1.24)), (1.95, (.0, y0(-.75), -.72)), (2.25, (.0, y0(-.3) + .02, -.18)), (2.54, (0., y0(.25, .1) - .10, .36)), (2.85, (0., As[1] + .45, As[2] - .28)), (3.2, (0., As[1] + .2, As[2]))]
    ra = rampa(t_, 'montar', tg, ps, hp, [(0, -6), (.6, -6), (1.0, -34), (1.4, -22), (1.9, -4), (2.4, 0), (4, 0)], [(0, 4), (.98, 34), (1.3, 14), (1.9, 20), (2.5, 24), (3, 20)], trilho((0, 0), (.6, .05), (.98, -.9), (1.30, 1.), (1.62, -.9), (1.95, 1.), (2.25, -.9), (2.54, .7), (2.9, 0)))
    d = D['montar']; st = [trilho(*q) for q in ([(0, -26), (.60 * d, -30), (.72 * d, -24), (.80 * d, -4), (.90 * d, eth), (d, eth)], [(0, 14), (.66 * d, 22), (.74 * d, 14), (d, ecu)], [(0, 10), (.7 * d, 8), (d, 2)], [(0, 0), (d, 0)])]
    def monta(t, f):
        B = preso(t_, 'montar', t, st[0](t), st[1](t), max(st[3](t), G0[t_.q]), (st[2](t), 0, 0), pula=.10 * np.sin(np.pi * sv(t, 2.6, 3.2)))
        if t >= 3.15: return B
        A = ra(t); w = sv(t, 2.62, 3.15); E = une(A, B, w); b_ = 0 if w in (0, 1) else np.sin(np.pi * w)
        for l, x in (('left', 1), ('right', -1)): p, R = E['pe'][l]; E['pe'][l] = (p + np.array((.16 * x * b_, .10 * b_, 0)), R)
        return E
    C['montar'] = (monta, trilho((0, 0), (1, 0), (1.6, .3), (2.6, .2), (3.2, 0), (4.4, 0)))
    # descer: levanta, da meia-volta e desce a cauda de frente
    d = D['desmontar']; tg2 = .5 * d; A2 = N.em('desmontar', tg2)['assento'][1]; y2 = lambda z, x=0.: topo('desmontar', tg2, x, z) + .80
    pd = dict(left=[(0, 1.62, -.14, .50, None, 0, 150), (1.94, 2.20, -.05, -.42, None, 12, 176), (2.50, 2.74, .10, -1.35, None, 14, 172), (3.10, 9, .78, -2.05, 0., 0, 158)], right=[(0, 1.42, .16, .34, None, 0, 160), (1.66, 1.92, .08, .02, None, 10, 176), (2.22, 2.46, .02, -.92, None, 14, 180), (2.93, 9, 1.00, -1.92, 0., 0, 158)])
    hd = [(0, (0, A2[1] + .3, A2[2] - .2)), (1.25, (0, y2(.45, .1) - .16, .50)), (1.62, (0, y2(.1), .16)), (1.93, (0, y2(-.35) - .02, -.32)), (2.21, (0, y2(-.8) - .03, -.80)), (2.48, (.06, y2(-1.25) - .06, -1.24)), (2.76, (.55, .98, -1.68)), (2.98, (.86, .70, -1.94)), (3.35, (.90, .87, -1.98)), (d, (.90, .885, -1.98))]
    rd = rampa(t_, 'desmontar', tg2, pd, hd, [(0, 0), (.95, 0), (1.62, 172), (2.2, 180), (2.5, 176), (3.0, 158), (d, 158)], [(0, 14), (1.2, 26), (1.7, 10), (2.7, 8), (2.98, 34), (3.4, 6), (d, 4)], trilho((0, 0), (1.3, 0), (1.66, 1), (1.94, -1), (2.22, 1), (2.5, -.8), (2.8, .3), (3.3, 0), (d, 0)))
    sd = [trilho(*q) for q in ([(0, eth), (.22 * d, -30), (d, -30)], [(0, ecu), (.24 * d, 20), (d, 20)], [(0, 2), (.22 * d, 10), (d, 10)], [(0, 0), (.04 * d, 0), (.17 * d, 1), (d, 1)])]
    def desmonta(t, f):
        B = preso(t_, 'desmontar', t, sd[0](t), sd[1](t), max(sd[3](t), G0[t_.q]), (sd[2](t), 0, 0), pula=.075 * sv(t, .75, 1.05)); w = sv(t, .92, 1.36)
        if w == 0: return B
        A = rd(t); E = une(B, A, w); b_ = np.sin(np.pi * w) if w < 1 else 0
        for l, x in (('left', 1), ('right', -1)): p, R = E['pe'][l]; E['pe'][l] = (p + np.array((.10 * x * b_, .12 * b_, 0)), R)
        return E
    C['desmontar'] = (desmonta, trilho((0, 0), (1.5, 0), (2.4, .2), (3, -.1), (d, 0)))
    return C, D
def faz(q):
    global N; N = N or Nave(); t_ = Tamer(q); C, D = clipes(t_); R = {}
    for k, (fn, ve) in C.items():
        n = max(2, round(D[k] * FPS) + 1); ts = np.linspace(0, D[k], n); Q, H, F, E = [], [], [], []
        for t in ts:
            f = t / D[k]; W, G, de, fa = t_.resolve(fn(t, f)); o, h = t_.locais(W, G, de, N.em(k, t)['assento'], ve(t) if callable(ve) else ve, f); Q.append(o); H.append(h); F.append(fa); E.append(W)
        R['viagem_' + k] = dict(ts=ts, Q=Q, H=H, falta=F, W=E, mon=k)
    return t_, R
def grava(q):
    t_, R = faz(q); os.makedirs(SAI, exist_ok=True); B = bytearray(); bv, ac, an = [], [], []
    def acc(a, tipo, lim=False): a = np.asarray(a, '<f4'); bv.append(dict(buffer=0, byteOffset=len(B), byteLength=a.nbytes)); B.extend(a.tobytes()); ac.append(dict(bufferView=len(bv) - 1, componentType=5126, count=len(a), type=tipo, **(dict(min=[float(a.min())], max=[float(a.max())]) if lim else {}))); return len(ac) - 1
    nos = [i for i, x in enumerate(t_.no) if 'mesh' not in x]; novo = {i: j for j, i in enumerate(nos)}; NO = [{'name': t_.nome[i], **{k: t_.no[i][k] for k in ('translation', 'rotation') if k in t_.no[i]}, **({'children': [novo[f] for f in t_.no[i]['children'] if f in novo]} if [f for f in t_.no[i].get('children', []) if f in novo] else {})} for i in nos]
    for k, r in R.items():
        tt = acc(r['ts'], 'SCALAR', True); sm, ch = [], []
        for i in nos:
            a = np.array([o[i] for o in r['Q']])
            if abs(a[:, :3]).max() < 1e-5 and i not in t_.hb.values(): continue
            for j in range(1, len(a)): a[j] *= -1 if a[j] @ a[j - 1] < 0 else 1
            sm.append(dict(input=tt, output=acc(a, 'VEC4'))); ch.append(dict(sampler=len(sm) - 1, target=dict(node=novo[i], path='rotation')))
        sm.append(dict(input=tt, output=acc(r['H'], 'VEC3'))); ch.append(dict(sampler=len(sm) - 1, target=dict(node=novo[t_.hb['hips']], path='translation'))); an.append(dict(name=k, samplers=sm, channels=ch, extras=dict(assento=True, repete=N.ex[r['mon']]['repete'], canhastro=r['mon'])))
    j = json.dumps(dict(asset=dict(version='2.0', generator='mascotes/viagem.py'), scene=0, scenes=[dict(nodes=[novo[i] for i in nos if i not in t_.pai])], nodes=NO, animations=an, accessors=ac, bufferViews=bv, buffers=[dict(byteLength=len(B))]), separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); f = os.path.join(SAI, f'tamer_{q}.glb'); open(f, 'wb').write(struct.pack('<4sIIII', b'glTF', 2, 28 + len(j) + len(B), len(j), 0x4E4F534A) + j + struct.pack('<II', len(B), 0x004E4942) + B); print(q, len(an), 'clipes', os.path.getsize(f) // 1024, 'KB')
    for k, r in R.items(): m = {x: max(z[x] for z in r['falta']) for x in r['falta'][0]}; m = {x: round(1000 * v) for x, v in m.items() if v > .02}; m and print('  falta alcance (mm)', k, m)
SEGUE = [('montar', 'espera'), ('espera', 'desmontar'), ('espera', 'decolar'), ('voo_rapido', 'chegar_espaco'), ('chegar_espaco', 'voo'), ('voo', 'voo_freia'), ('voo_freia', 'voo_parado'), ('voo_parado', 'voo_arranca'), ('voo_arranca', 'voo'), ('voo', 'entrar_planeta'), ('entrar_planeta', 'mergulho'), ('mergulho', 'pousar'), ('pousar', 'espera')]
def confere(q):
    t_, R = faz(q); ruim = 0; r = np.array([x * (t_.gordo if i in (0, 1, 4, 5) else 1) for i, (_, _, x) in enumerate(c.CAPS)]); out = []
    for k, v in R.items():
        mon = v['mon']; pen = {}; ts = v['ts']; ex = max(max(z.values()) for z in v['falta'])
        for i in range(0, len(ts), max(1, len(ts) // 14)):
            X = N.pele(N.pose(mon, ts[i])) * N.K; W = v['W'][i]; X = X[np.linalg.norm(X - W['chest'], axis=1) < 1.1]; J = dict(W); J['topo'] = W['head'] + np.array((0, .13, 0))
            for l in ('left', 'right'): J[l + 'Toes'] = W[l + 'Foot']
            for (a, b, _), ra in zip(c.CAPS, r):
                if b.endswith('Hand') or b.endswith('Toes') or not len(X): continue
                a0, d = J[a], J[b] - J[a]; u = np.clip((X - a0) @ d / max(d @ d, 1e-9), 0, 1); w = float((ra - np.linalg.norm(X - a0 - u[:, None] * d, axis=1)).max()); pen[b] = max(pen.get(b, (-9, 0)), (w, round(float(ts[i]), 2)))
        g = sorted(((np.degrees(2 * np.arccos(min(1, abs(float(a[i] @ b[i]))))), t_.nome[i], round(float(ts[j]), 2)) for j, (a, b) in enumerate(zip(v['Q'], v['Q'][1:])) for i in t_.hb.values()), reverse=True); fx = max((z[o], o, round(float(ts[j]), 2)) for j, z in enumerate(v['falta']) for o in z); p = {b: f'{w * 1000:.0f}@{t}' for b, (w, t) in pen.items() if w > .035}
        volta = max(np.linalg.norm(v['W'][0][o] - v['W'][-1][o]) for o in v['W'][0]) * 1000 if N.ex[mon]['repete'] else 0; ruim += ex > .02 or volta > 1; out.append(f"{q[:4]} {mon:15s} falta {ex * 1000:3.0f} mm  volta {volta:.1f} mm  maior giro por quadro {g[0][0]:.0f} {g[0][1]}@{g[0][2]}  {fx[1] + '@' + str(fx[2]) if ex > .02 else ''} entra mm {p}")
    for a, b in SEGUE:
        A, B = R['viagem_' + a], R['viagem_' + b]; d = max(np.linalg.norm(A['W'][-1][o] - B['W'][0][o]) for o in A['W'][0]) * 1000; Ma, Mb = N.em(a, N.dur(a)), N.em(b, 0); e = max(np.linalg.norm(Ma[o][1] - Mb[o][1]) for o in Ma) * 1000; ruim += d > 5 or e > 5
        if d > 1 or e > 1: out.append(f'{q[:4]} emenda {a} -> {b}: tamer {d:.0f} mm, Canhastro {e:.0f} mm')
    print('\n'.join(out)); print(q, 'ERROS' if ruim else 'APROVADO', ruim); return ruim
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if x[0] != '-'] or QUEM
    sys.exit(sum(confere(q) for q in a) if '--confere' in sys.argv else sum(grava(q) or 0 for q in a))
