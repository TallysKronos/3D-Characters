"""Movimento dos mons: pes plantados por cinematica inversa, ritmo com peso e molas nas pecas soltas.

Chaves especiais de uma pose, alem dos ossos:
  '@E' '@D' (pes; patas de tras) e '@bE' '@bD' (patas da frente): (lado, alto, frente, ponta, peso)
        lado/alto/frente em pernas (1 = altura do quadril ate o tornozelo), a partir do lugar de repouso; alto = folga ate o chao;
        ponta = graus com o bico para baixo; peso 1 = plantado, 0 = segue os ossos
  'baixa': quanto o quadril desce, em pernas        'leva': deslocamento para a frente do corpo COM os pes, em alturas
"""
import numpy as np
from lowpoly import V, matriz, qmul, quat, vira
inv = lambda q: (-q[0], -q[1], -q[2], q[3])
S = lambda f, k=1, d=0: float(np.sin(2 * np.pi * (f * k + d)))
RITMO = {'suave': lambda w: w * w * (3 - 2 * w), 'cai': lambda w: w ** 2.2, 'bate': lambda w: 1 - (1 - w) ** 3, 'reto': lambda w: w}
def roda(q, v): return matriz(q) @ v
def un(q): q = np.array(q, float); return tuple(q / np.linalg.norm(q))
def mistura(a, b, w):
    a, b = np.array(quat(a)), np.array(quat(b)); b = -b if a @ b < 0 else b; m = a * (1 - w) + b * w; return tuple(m / np.linalg.norm(m))

def cena(*q):
    """Quadros-chave (tempo 0..1, pose, ritmo de chegada): suave, cai (acelera), bate (chega seco e freia), reto."""
    q = [(*k, 'suave')[:3] for k in q]
    def f(t):
        i = max(0, min(len(q) - 2, sum(t >= k[0] for k in q) - 1)); (a, A, _), (b, B, r) = q[i], q[i + 1]; w = RITMO[r](min(1, max(0, (t - a) / (b - a)))); R = {}
        for o in A.keys() | B.keys():
            if o in ('baixa', 'leva', 'salto'): R[o] = float(A.get(o, 0)) * (1 - w) + float(B.get(o, 0)) * w
            elif o == 'pos': R[o] = tuple(V(*A.get(o, (0, 0, 0))) * (1 - w) + V(*B.get(o, (0, 0, 0))) * w)
            elif o[0] == '@':                                               # so um lado planta: o alvo e o mesmo, muda o peso
                x, y = A.get(o), B.get(o); x, y = V(*(x or (*y[:4], 0))), V(*(y or (*x[:4], 0))); R[o] = tuple(x * (1 - w) + y * w)
            else: R[o] = mistura(A.get(o, (0, 0, 0)), B.get(o, (0, 0, 0)), w)
        return R
    return f

def pes(E=(0, 0, 0, 0), D=None, tras=True, peso=1.):
    D = E if D is None else D; k = '@' if tras else '@b'; return {k + 'E': (*E, peso), k + 'D': (*D, peso)}
def solta(p): return {k: v for k, v in p.items() if k[0] != '@'}

class Pernas:
    def __init__(s, m, frente=False):
        s.p = {o[0]: o[2] for o in m.ossos}; s.pai = {o[0]: o[1] for o in m.ossos}; s.raiz = m.ossos[0][0]; s.L = float(s.p['coxa_E'][1] - s.p['pe_E'][1]); s.sola = {}
        nomes = [o[0] for o in m.ossos]; so = lambda q, o: q['carta'][np.take_along_axis(q['J'], q['W'].argmax(2)[..., None], 2)[..., 0] == nomes.index(o + '_E' if o + '_E' in nomes else o)]      # pele: os pontos que esse osso manda
        pts = lambda o: [np.array(q['placa'][0] if 'placa' in q else q['P']).reshape(-1, 3) for q in m.pecas if 'carta' not in q and q['osso'] in (o, o + '_E')] + [so(q, o) for q in m.pecas if 'carta' in q]
        s.H = max(float(np.array(q['placa'][0] if 'placa' in q else q['carta'] if 'carta' in q else q['P']).reshape(-1, 3)[:, 1].max()) for q in m.pecas)
        s.c = {'@': ('coxa', 'canela', 'pe', -1. if frente else 1.), **({'@b': ('braco', 'antebraco', 'mao', -1.)} if frente else {}), **({'@m': ('meia', 'meia2', 'meia3', -1.)} if 'meia_E' in s.p else {})}      # insetos: par do meio
        for k, (_, _, o, _) in s.c.items(): s.sola[k] = np.concatenate(pts(o)) - s.p[o + '_E']
        s.dedos = {k: [(np.concatenate(pts(d)) - s.p[d + '_E'], s.p[d + '_E'] - s.p[s.c[k][2] + '_E']) for d in ds] for k, ds in (('@', ('dedota', 'dedotb')), ('@b', ('dedoa', 'dedob'))) if ds[0] + '_E' in s.p and k in s.c}      # pata com dedos: eles tambem tocam o chao
    def rola(s, ps):
        """Andar: o pe gira em volta do ponto que toca o chao (calcanhar ou dedo), nao do tornozelo; sem isto ele desliza."""
        ps = dict(ps)
        for k in [k for k in ps if k[0] == '@']:
            dx, dy, dz, p, peso = ps[k]; X = s.sola[k[:-1]]; chao = X[:, 1].min(); dev = 0.; n = max(1, int(abs(p) / 2)); ant = X
            for i in range(1, n + 1):                                           # rola de 2 em 2 graus, trocando de ponto de apoio
                q = X @ matriz(quat((p * i / n, 0, 0))).T; j = ant[:, 1].argmin() if i > 1 else (X[:, 1] < chao + .02 * s.L).nonzero()[0][(X[X[:, 1] < chao + .02 * s.L][:, 2] * np.sign(p)).argmax()]
                dev += ant[j, 2] - q[j, 2]; ant = q
            ps[k] = (dx, dy, dz + dev / s.L, p, peso)
        return ps
    def resolve(s, ps):
        ps = {**({'@m' + a: ps['@' + b] for a, b in ('ED', 'DE') if '@' + b in ps} if '@m' in s.c else {}), **ps}      # sem ordem propria, o par do meio anda com a pata de tras do outro lado
        baixa, leva = ps.pop('baixa', 0.), ps.pop('leva', 0.); x, _, z = ps.get('pos', (0, 0, 0)); alvo = {k: ps.pop(k) for k in list(ps) if k[0] == '@'}
        G, T = {}, {}; q0 = quat(ps.get(s.raiz, (0, 0, 0))); G[s.raiz], T[s.raiz] = q0, s.p[s.raiz] + V(x, -baixa * s.L, z)
        def mundo(o):
            if o not in G: a = s.pai[o]; mundo(a); T[o] = roda(G[a], s.p[o] - s.p[a]) + T[a]; G[o] = qmul(G[a], quat(ps.get(o, (0, 0, 0))))
            return G[o], T[o]
        for k, (dx, dy, dz, ponta, peso) in alvo.items():
            lado, tipo = k[-1], k[:-1]
            if tipo not in s.c or peso <= 0: continue
            o1, o2, o3, sinal = s.c[tipo]; o1, o2, o3 = (o + '_' + lado for o in (o1, o2, o3)); e = 1 if lado == 'E' else -1; gp, _ = mundo(s.pai[o1]); _, h = mundo(o1)
            qp = quat((ponta, 0, 0)); sola = (getattr(s, 'sola_viva', {}).get(k, s.sola[tipo]) * V(e, 1, 1)) @ matriz(qp).T; a0, b0 = s.p[o2] - s.p[o1], s.p[o3] - s.p[o2]
            t = V(s.p[o3][0] + e * dx * s.L, dy * s.L - sola[:, 1].min(), s.p[o3][2] + dz * s.L) - h
            la, lb = np.linalg.norm(a0), np.linalg.norm(b0); d = float(np.clip(np.linalg.norm(t), abs(la - lb) * 1.02 + 1e-4, (la + lb) * .9995)); u = t / np.linalg.norm(t)
            c = (la * la + d * d - lb * lb) / (2 * d); y = np.sqrt(max(0, la * la - c * c)); r = a0 + b0; r = r / np.linalg.norm(r); dob = a0 - r * (a0 @ r); y0 = np.linalg.norm(dob)
            if abs(dob[2]) > .012 * s.L and abs(dob[2]) > .5 * abs(dob[0]): sinal = np.sign(dob[2])
            w = min(1, (y0 / (y + 1e-9)) ** 2); polo = roda(gp, dob / (y0 + 1e-9) * w + V(0, 0, sinal) * (1 - w)); polo = polo - u * (polo @ u); polo /= np.linalg.norm(polo) + 1e-9
            j = u * c + polo * y; g1 = qmul(vira(roda(gp, a0), j), gp); g2 = qmul(vira(roda(g1, b0), u * d - j), g1)
            for o, q in ((o1, qmul(inv(gp), g1)), (o2, qmul(inv(g1), g2)), (o3, qmul(inv(g2), qp))): ps[o] = mistura(ps.get(o, (0, 0, 0)), q, peso)
        ps['pos'] = (x, 0, z + leva * s.H); return ps

def passada(f, comp, alto, apoio=.6, bico=26):
    """Um pe andando: no apoio anda para tras em velocidade constante (nao escorrega); depois levanta e volta."""
    f %= 1
    if f < apoio: w = f / apoio; return (0, 0, comp * (.5 - w), -10 * max(0, 1 - w * 6) + bico * .8 * max(0, (w - .75) / .25))
    w = (f - apoio) / (1 - apoio); v = w * w * (3 - 2 * w); return (0, alto * np.sin(np.pi * w ** .85), comp * (v - .5), bico * .8 * (1 - w) ** 2 + bico * .5 * np.sin(np.pi * w) - 10 * w ** 3)

def pisa(f, comp, alto, apoio=.6, calc=16, bico=34, pende=20, lado=0.):
    """Passada inteira: bate o calcanhar, assenta, sai pela ponta e passa com o joelho alto. comp e alto em pernas; pende = ponta do pe caida no ar."""
    f %= 1; sv = lambda x: (lambda c: c * c * (3 - 2 * c))(float(np.clip(x, 0, 1)))
    if f < apoio: w = f / apoio; return (lado, 0, comp * (.5 - w), -calc * (1 - sv(w / .22)) + bico * sv((w - .68) / .32))
    w = (f - apoio) / (1 - apoio); return (lado, alto * np.sin(np.pi * w ** .9) ** 1.2, comp * (sv(w) - .5), bico * (1 - sv(w / .45)) + pende * np.sin(np.pi * w) ** 2 - calc * sv((w - .6) / .4))

# ------------------------------------------------------------ molas
def molas(m, repete=('espera', 'andar', 'correr', 'vitoria')):
    """Cauda, orelha, pano: a ponta tem inercia. Corre depois de assentar no chao; m.molas = {osso: (hertz, freio, graus)}."""
    P, J = m.dados['P'], m.dados['J']; nomes = [o[0] for o in m.ossos]; pos = {o[0]: o[2] for o in m.ossos}; pai = {o[0]: o[1] for o in m.ossos}; B = {}
    for o, v in m.molas.items():
        x = P[J == nomes.index(o)] - pos[o]; n = np.linalg.norm(x, axis=1); c = x[n > .6 * n.max()].mean(0); B[o] = (c, *v)
    for nome, t, poses in m.anims:
        dt = float(t[1] - t[0]); n = len(poses); laco = nome in repete; est = {}; giro = [dict() for _ in poses]; sub = 4; seq = list(range(n - 1)) * 3 + [n - 1] if laco else list(range(n))
        for i in seq:
            ps = poses[i]; G, T = {}, {}
            for o in nomes:
                a = pai[o]; q = quat(ps.get(o, (0, 0, 0)))
                if a: T[o] = roda(G[a], pos[o] - pos[a]) + T[a]; g = qmul(G[a], q)
                else: T[o] = pos[o] + V(*ps.get('pos', (0, 0, 0))); g = q
                if o in B:
                    c, hz, freio, lim = B[o]; alvo = T[o] + roda(g, c); L = np.linalg.norm(c)
                    if o not in est: est[o] = [alvo.copy(), V(0, 0, 0), alvo.copy()]
                    x, v, ant = est[o]; w = 2 * np.pi * hz; h = dt / sub
                    for k in range(1, sub + 1):
                        y = ant + (alvo - ant) * k / sub; v = (v + h * w * w * (y - x)) / (1 + 2 * h * freio * w + h * h * w * w); x = x + h * v
                    d = x - alvo; dm = np.linalg.norm(d); mx = L * np.sin(np.radians(lim)); x = alvo + d * (mx * np.tanh(dm / mx) / (dm + 1e-9)); est[o] = [x, v, alvo]
                    r = vira(roda(g, c), x - T[o]); g2 = qmul(r, g); giro[i][o] = un(qmul(qmul(inv(g), r), g)); g = g2
                G[o] = g
        if laco: giro[-1] = giro[0]
        for i, ps in enumerate(poses):
            for k in (1., .5, .2, 0.):                                      # a mola nunca afunda no chao nem levanta o corpo
                q = {**ps, **{o: qmul(quat(ps.get(o, (0, 0, 0))), mistura((0, 0, 0), r, k)) for o, r in giro[i].items()}}
                if k == 0 or m.pose_pontos(q)[:, 1].min() > -.004: break
            poses[i] = q

# ------------------------------------------------------------ acessorio que encosta antes do corpo
CORPO = ('quadril', 'tronco', 'coxa', 'canela', 'pe')
def desencosta(m, quais=('dano', 'queda'), folga=.006):
    """Orelha, garra, arma ou cabeca que toca o chao antes do corpo dobra para cima, e o corpo assenta."""
    P, J = m.dados['P'], m.dados['J']; nomes = [o[0] for o in m.ossos]; pai = {o[0]: o[1] for o in m.ossos}; pos = {o[0]: o[2] for o in m.ossos}; H = float(P[:, 1].max())
    fixo = lambda o: o.split('_')[0] in CORPO or (getattr(m, 'quadrupede', False) and o.split('_')[0] in ('braco', 'antebraco', 'mao')); moveis = [o for o in nomes if not fixo(o) and (J == nomes.index(o)).any()]
    corpo = np.isin(J, [i for i, o in enumerate(nomes) if fixo(o)])
    if not corpo.any() or getattr(m, 'voa', False): return                      # quem voa pousa pela rabiola
    for nome, t, poses in m.anims:
        if nome not in quais: continue
        giros = []
        for ps in poses:
            ps, soma = dict(ps), {}
            for _ in range(60):
                X = m.pose_pontos(ps); base = X[corpo, 1].min() - folga * H; ruins = [(X[J == nomes.index(o), 1].min(), o) for o in moveis]; y, o = min(ruins)
                if y >= base: break
                G, T = {}, {}
                for k in nomes:
                    a = pai[k]; q = quat(ps.get(k, (0, 0, 0)))
                    if a: T[k] = roda(G[a], pos[k] - pos[a]) + T[a]; G[k] = qmul(G[a], q)
                    else: T[k] = pos[k] + V(*ps.get('pos', (0, 0, 0))); G[k] = q
                Y = X[J == nomes.index(o)]; ponta = Y[Y[:, 1].argmin()]
                while T[o][1] < base + .02 * H and pai[o] and not fixo(pai[o]): o = pai[o]      # a propria junta esta baixa: levanta quem a segura
                d = ponta - T[o]; eixo = np.cross(d, V(0, 1, 0)); n = np.linalg.norm(eixo)
                if n < 1e-4: eixo, n = V(1, 0, 0), 1.
                a = np.radians(3.5) / 2; r = (*(eixo / n * np.sin(a)), np.cos(a)); g = G[o]; loc = qmul(qmul(inv(g), r), g); loc = un(loc); ps[o] = un(qmul(quat(ps.get(o, (0, 0, 0))), loc)); soma[o] = un(qmul(soma.get(o, (0, 0, 0, 1)), loc))
            giros.append(soma)
        for o in {k for g in giros for k in g}:                                 # suaviza no tempo, para nao tremer
            q = np.array([g.get(o, (0, 0, 0, 1)) for g in giros])
            q *= np.where(q[:, 3:] < 0, -1, 1)
            for _ in range(3): q = np.r_[q[:1], (q[:-2] + 2 * q[1:-1] + q[2:]) / 4, q[-1:]]
            q /= np.linalg.norm(q, axis=1, keepdims=True)
            for ps, r in zip(poses, q): ps[o] = qmul(quat(ps.get(o, (0, 0, 0))), tuple(r))
        for ps in poses:
            x, y, z = ps['pos']; salto = getattr(m, 'saltos', {}).get(id(ps), 0.); ps['pos'] = (x, 0, z); ps['pos'] = (x, salto - float(m.pose_pontos(ps)[:, 1].min()), z)
