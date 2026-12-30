"""Tamer montado no Aurivento, para os tres corpos.

    python mascotes/dex/1056_aurivento_voo.py   gera a montaria com os clipes de voo
    python mascotes/voo_tamer.py                grava mascotes/voo/tamer_masculino.glb, _feminino e _robusto (so ossos e clipes, sem malha)
    python mascotes/voo_tamer.py --confere      mede mao, pe, corpo dentro da montaria e a emenda entre os clipes

Clipes 'voo_<clipe>': mesmo tempo do clipe de mesmo nome da montaria. O tamer vira filho do osso 'assento', escala 1/2.4. As contas de braco e perna sao as de viagem.py."""
import json, os, struct, sys
import numpy as np
import viagem as v
from viagem import R_, S, VIRA, sv, trilho, un, une
AQUI = v.AQUI; v.MON = os.path.join(AQUI, 'dex', '1056_aurivento_voo.glb'); v.SAI = os.path.join(AQUI, 'voo'); U, CHAO = .0050, 468
P_ = lambda a, Y, z: np.array((a, CHAO - Y, z)) * U
ALCA = dict(masculino=(21, 176, 7.5), feminino=(21, 176, 7.5), robusto=(21, 173, 5.5)); SELA = dict(masculino=P_(0, 203, -13), feminino=P_(0, 203, -13), robusto=P_(0, 203, -19)); PE = dict(masculino=(33, 247, 2), feminino=(32, 245, 2), robusto=(35, 238, -3)); PALMA = P_(84, 293, 58) + un(np.array((29, -44, 34.))) * 21 * U
ALTO = dict(masculino=.105, feminino=.10, robusto=.135)
def senta(t_, k, t, th=0., curva=8., g=0., olha=(0, 0, 0), pula=0.):
    """Montado na base do pescoco, uma perna de cada lado, maos nas alcas douradas. th = quanto se inclina em relacao as costas da montaria (negativo = para tras)."""
    M = v.N.em(k, t); Rt = M['tronco'][0]; A = v.N.ponto(M, 'tronco', SELA[t_.q]); r = np.radians(th); H = A + Rt @ (np.array((0, np.cos(r), np.sin(r))) * (ALTO[t_.q] + pula)); RH = Rt @ R_(th) @ VIRA; pe, mao = {}, {}
    for l, x in (('left', 1), ('right', -1)):
        e = np.array((x, 1, 1)); pe[l] = (v.N.ponto(M, 'tronco', P_(*PE[t_.q]) * e), Rt @ R_(th * .55 + 14) @ VIRA @ R_(0, -12 * x)); mao[l] = (v.N.ponto(M, 'tronco', P_(*ALCA[t_.q]) * e), Rt @ un(np.array((.1 * x, 1., -.35))), 1.)
    return dict(hip=(H, RH), curva=curva, olha=R_(*olha) @ VIRA, pe=pe, mao=mao, joelho={'left': (-1., .5, -.75), 'right': (1., .5, -.75)})
v.senta = senta; BASE = dict(masculino=(-9, 9), feminino=(-8, 8), robusto=(-16, 12)); RECUA = dict(masculino=0, feminino=0, robusto=-9)
class Caminho:
    """Passos do tamer: cada pe tem apoios (chega, sai, onde, para onde aponta); 'onde' no chao ou na palma, que se mexe."""
    def __init__(s, t_, k, passos, yaw, curva): s.t, s.k, s.p, s.yaw, s.cu = t_, k, passos, trilho(*yaw), trilho(*curva); T = np.arange(-.3, v.N.dur(k) + .3, 1 / 60); H = np.array([s.quadril(max(0, x)) for x in T]); g = np.exp(-.5 * (np.arange(-14, 15) / 5.) ** 2); g /= g.sum(); B = np.pad(H, ((14, 14), (0, 0)), 'edge'); s.T, s.H = T, np.stack([np.convolve(B[:, j], g, 'valid') for j in range(3)], 1)
    def onde(s, q, t):
        if q[0] == 'chao': return np.array((q[1], s.t.sola, q[2]))
        return v.N.ponto(v.N.em(s.k, min(t, v.N.dur(s.k))), 'mao_E', PALMA) + np.array((q[1], .125 + s.t.sola, q[2]))
    def pe(s, l, t):
        L = s.p[l]; i = max(j for j, q in enumerate(L) if q[0] <= t + 1e-6); a = L[i]
        if t <= a[1] or i == len(L) - 1: return s.onde(a[2], t), a[3], 0.
        n = L[i + 1]; w = (t - a[1]) / (n[0] - a[1]); e = w * w * (3 - 2 * w); A, B = s.onde(a[2], t), s.onde(n[2], t); p = A * (1 - e) + B * e; p[1] = (A[1] * (1 - sv(w, .05, .75)) + B[1] * sv(w, .05, .75) if B[1] >= A[1] else A[1] * (1 - sv(w, .25, .95)) + B[1] * sv(w, .25, .95)) + .11 * np.sin(np.pi * w); return p, a[3] * (1 - e) + n[3] * e, np.sin(np.pi * w) * (1 - w) * 30
    def quadril(s, t):
        q = {l: s.pe(l, t) for l in ('left', 'right')}; a, b = q['left'][0], q['right'][0]; H = (a + b) / 2; H[1] = min(a[1], b[1]) - s.t.sola + s.t.p0['hips'][1] * .955; return s.cabe(t, H, q, R_(5, s.yaw(t)) @ VIRA, .955)[0]
    def cabe(s, t, H, q, RH, folga):
        """O pe que pisa manda na altura do quadril; o que voa e que se encolhe."""
        al = s.t.perna * folga; pe = {l: v_[0] for l, v_ in q.items()}; pisa = {l: v_[2] == 0 for l, v_ in q.items()}
        for so in (True, False):
            for l in pe:
                if pisa[l] != so: continue
                o = RH @ (s.t.p0[l + 'UpperLeg'] - s.t.p0['hips']); d = pe[l] - H - o; dh = float(np.hypot(d[0], d[2]))
                if np.linalg.norm(d) <= al: continue
                if so: H = np.array((H[0], pe[l][1] - o[1] + np.sqrt(max(.04, al * al - dh * dh)), H[2]))
                else: pe[l] = H + o + d * al / np.linalg.norm(d)
        return H, pe
    def __call__(s, t):
        H = np.array([np.interp(t, s.T, s.H[:, j]) for j in range(3)]); y = s.yaw(t); RH = R_(5, y) @ VIRA; q = {l: s.pe(l, t) for l in ('left', 'right')}; H, P = s.cabe(t, H, q, RH, .985); pe = {l: (P[l], R_(q[l][2], q[l][1]) @ VIRA) for l in P}
        mao = {l: (H + RH @ np.array((-x * (.26 + .05 * t_g(s.t)), .12 + .05 * S(t, .5, .2 * x), -.14 - .04 * x * S(t, .8))), RH @ np.array((0, 0, 1.)), 0.) for l, x in (('left', 1), ('right', -1))}
        return dict(hip=(H, RH), curva=s.cu(t), olha=R_(4, y) @ VIRA, pe=pe, mao=mao, anda=1., joelho={'left': (-.2, 0, 0), 'right': (.2, 0, 0)})
t_g = lambda t_: t_.gordo
def clipes(t_):
    D = {k: v.N.dur(k) for k in v.N.an}; b0, c0 = BASE[t_.q]; C = {}
    P = lambda k, th, cu, olha=(4, 0, 0), am=1., n=1: (lambda t, f: v.preso(t_, k, t, th + am * 1.8 * S(f, n, -.12), cu + am * 2.4 * S(f, n, -.2), 1., (olha[0] + am * 1.2 * S(f, n, -.3), *olha[1:]))); e0 = lambda th, am=1.: th + am * 1.8 * S(0, 1, -.12); e1 = lambda cu, am=1.: cu + am * 2.4 * S(0, 1, -.2)
    C['espera'] = (P('espera', b0, c0, (2, 0, 0)), .02); C['andar'] = (P('andar', b0 + 2, c0 + 2, (4, 0, 0), 1., 2), .12)
    L = dict(voo=(-50, 16, 4, 0, .6), voo_rapido=(-42, 22, 4, 0, 1.1), voo_esquerda=(-50, 16, 2, 18, .65), voo_direita=(-50, 16, 2, -18, .65), voo_sobe=(-26, 16, -20, 0, .7), voo_desce=(-58, 24, 16, 0, 1.), voo_parado=(-24, 10, 4, 0, .15))
    for k, (th, cu, ol, yaw, ve) in L.items(): C[k] = (P(k, th + RECUA[t_.q], cu, (ol, yaw, -.6 * yaw), 1., 2), ve)
    x0 = lambda k: (L[k][0] + RECUA[t_.q] + 1.8 * S(0, 2, -.12), L[k][1] + 2.4 * S(0, 2, -.2), L[k][2] + 1.2 * S(0, 2, -.3)); es = (b0 + 1.8 * S(0, 1, -.12), c0 + 2.4 * S(0, 1, -.2), 2 + 1.2 * S(0, 1, -.3))
    def solto(k, *chaves): a, b, o, ve = (trilho(*[(q[0] * D[k], q[i]) for q in chaves]) for i in (1, 2, 3, 4)); return (lambda t, f: v.preso(t_, k, t, a(t), b(t), 1., (o(t), 0, 0)), ve)
    C['voo_freia'] = solto('voo_freia', (0, *x0('voo'), .6), (.30, -14, 16, 10, -.3), (.55, -22, 18, 2, .1), (1, *x0('voo_parado'), .15)); C['voo_arranca'] = solto('voo_arranca', (0, *x0('voo_parado'), .15), (.28, -10, 16, 6, 0), (.55, -34, 26, 6, 1.), (1, *x0('voo'), .6))
    C['decolar'] = solto('decolar', (0, *es, 0), (.20, -8, 8, -6, .1), (.42, -16, 26, 4, 0), (.53, -8, 24, -14, .9), (.72, -20, 14, 0, .5), (1, *x0('voo_parado'), .15)); C['pousar'] = solto('pousar', (0, *x0('voo_parado'), .15), (.20, -10, 12, 16, -.3), (.45, -4, 10, 18, -.3), (.57, -2, 12, 12, -.1), (.67, -14, 30, 8, .1), (.80, -10, 12, 4, 0), (1, *es, 0))
    # subir: dois passos, pisa na palma, a mao sobe, a perna direita passa por cima das costas e ele senta
    m1, m2 = ('mao', .02, .085), ('mao', .0, -.085); c = lambda x, z: ('chao', x, z)
    cm = Caminho(t_, 'montar', dict(right=[(0, .30, c(2.30, 1.18), -96), (.62, .98, c(1.84, 1.18), -94), (1.36, 1.86, c(1.36, 1.20), -92), (2.24, 9, m2, -90)], left=[(0, .64, c(2.30, 1.42), -84), (.98, 1.40, c(1.56, 1.42), -86), (1.84, 9, m1, -88)]), [(0, -90), (2.6, -88), (5, -80)], [(0, 3), (1.2, 10), (1.8, 12), (2.6, 5), (5, 5)])
    st = [trilho(*q) for q in ([(0, 0), (2.9, 0), (3.6, -2), (4.4, es[0]), (D['montar'], es[0])], [(0, 14), (3.3, 14), (4.2, es[1]), (D['montar'], es[1])], [(0, 8), (3.4, 6), (D['montar'], es[2])])]
    def passa(A, B, w, lado=1.):
        """Da palma para o pescoco: sobe um pouco, gira e passa a perna direita por tras."""
        E = une(A, B, w); b_ = np.sin(np.pi * w) if 0 < w < 1 else 0; H, RH = E['hip']; E['hip'] = (H + np.array((0, .20 * b_, 0)), RH); p, R = E['pe']['right']; w2 = sv(w, .08, .92); E['pe']['right'] = (A['pe']['right'][0] * (1 - w2) + B['pe']['right'][0] * w2 + np.array((0, .62 * np.sin(np.pi * w2), -.22 * np.sin(np.pi * w2))), R @ R_(-20 * b_)); p, R = E['pe']['left']; w1 = sv(w, .12, .85); E['pe']['left'] = (A['pe']['left'][0] * (1 - w1) + B['pe']['left'][0] * w1 + np.array((.14, .16, 0)) * np.sin(np.pi * w1), R); H, RH = E['hip']
        for l in ('left', 'right'):                                          # perna no ar nunca estica alem do que alcanca
            p, R = E['pe'][l]; o = H + RH @ (t_.p0[l + 'UpperLeg'] - t_.p0['hips']); d = p - o; D_ = np.linalg.norm(d); E['pe'][l] = (o + d * min(1, t_.perna * .99 / D_), R)
        return E
    def monta(t, f):
        w = sv(t, 2.98, 3.82); B = v.preso(t_, 'montar', t, st[0](t), st[1](t), 1., (st[2](t), 0, 0)) if w > 0 else None
        if w >= 1: return B
        A = cm(t)
        return passa(A, B, w) if w > 0 else A
    C['montar'] = (monta, 0.)
    # descer: o contrario; na palma ele vira para fora e sai andando
    cd = Caminho(t_, 'desmontar', dict(left=[(0, 2.12, m1, -88), (2.42, 3.10, ('mao', .02, -.09), 30), (3.44, 3.80, c(1.70, 1.16), 86), (4.12, 9, c(2.30, 1.16), 88)], right=[(0, 2.44, m2, -90), (2.76, 2.86, ('mao', .02, .09), 60), (3.16, 3.50, c(1.50, 1.40), 88), (3.82, 4.10, c(1.96, 1.40), 92), (4.4, 9, c(2.30, 1.40), 92)]), [(0, -80), (2.02, -84), (2.5, 10), (2.9, 74), (3.3, 88), (5, 90)], [(0, 6), (2.0, 6), (2.9, 8), (3.4, 12), (4.2, 3)])
    sd = [trilho(*q) for q in ([(0, es[0]), (1.0, -6), (5, -6)], [(0, es[1]), (1.0, 14), (5, 14)], [(0, es[2]), (1.0, 10), (5, 10)])]
    def desmonta(t, f):
        w = 1 - sv(t, 1.12, 1.95); B = v.preso(t_, 'desmontar', t, sd[0](t), sd[1](t), 1., (sd[2](t), 0, 0)) if w > 0 else None
        if w >= 1: return B
        A = cd(t)
        return passa(A, B, w) if w > 0 else A
    C['desmontar'] = (desmonta, 0.); return C, D
v.clipes = clipes; v.SEGUE = [('montar', 'espera'), ('espera', 'desmontar'), ('espera', 'decolar'), ('decolar', 'voo_parado'), ('voo', 'voo_freia'), ('voo_freia', 'voo_parado'), ('voo_parado', 'voo_arranca'), ('voo_arranca', 'voo'), ('voo_parado', 'pousar'), ('pousar', 'espera')]
def nomes(q):
    """viagem.grava chama os clipes de viagem_*: aqui viram voo_*."""
    f = os.path.join(v.SAI, f'tamer_{q}.glb'); b = open(f, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; g = json.loads(b[20:20 + n]); g['asset']['generator'] = 'mascotes/voo_tamer.py'
    for a in g['animations']: k = a['name'][7:]; a['name'] = 'voo_' + k; a['extras'] = dict(assento=True, repete=v.N.ex[k]['repete'], montaria='1056_aurivento_voo', escala=v.N.K)
    j = json.dumps(g, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); r = b[20 + n:]; open(f, 'wb').write(struct.pack('<4sIIII', b'glTF', 2, 20 + len(j) + len(r), len(j), 0x4E4F534A) + j + r)
if __name__ == '__main__':
    v.N = v.Nave(); a = [x for x in sys.argv[1:] if x in v.QUEM] or v.QUEM
    if '--confere' in sys.argv: sys.exit(sum(v.confere(q) for q in a))
    for q in a: v.grava(q); nomes(q)
