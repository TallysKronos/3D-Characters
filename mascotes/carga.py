"""Motor de carga: quatro patas que levam louca sem deixar cair. Metas e fontes em tecnicas/CARGA.md.

1. Patas: as quatro por IK ate o apoio (`anima.Pernas`), em sequencia lateral: tras, frente do mesmo lado, tras do outro lado, frente do outro lado. Nunca ha momento sem pe no chao.
2. Louca nivelada: `nivela` = {osso: 0..1}, quanto o prato ignora a inclinacao de quem o segura.
3. Prato girando: `gira` = {osso: (voltas por segundo, graus de bamboleio)}. O bamboleio corre em volta do eixo, como em piao.
4. Ervilha: `rola` = (osso, osso do prato, raio, limite, hertz, freio). Rola de verdade: o prato acelera ou inclina, ela fica para tras, sobe a beira e volta. O giro dela e o caminho dividido pelo raio.

Chaves de pose novas: '@erv' = (x, 0, z, 0, 1) para onde a pose leva a ervilha, em metros; '@bE' '@bD' = patas da frente.
"""
import numpy as np
from lowpoly import V, uni, quat, qmul, vira
from anima import S, cena, mistura, inv, un, Pernas, pisa
from nado import gira, eixo_q
from ave import Ave

class Carga(Ave):
    def __init__(s, m, nivela={}, gira={}, rola=None, **k):
        super().__init__(m, **k); s.nivela, s.giram, s.bola = nivela, gira, rola
        if s.pe: s.pe = Pernas(m, True); s.L = s.pe.L; s.no.update({'@bE': (0, 0, 0, 0, 1), '@bD': (0, 0, 0, 0, 1)})
        if rola: s.no['@erv'] = (0, 0, 0, 0, 1)
    def resolve(s, ps, dep=None, dt=0):
        ps = dict(ps); e = ps.pop('@erv', None); D = {k[1:]: tuple(ps.pop(k)[:3]) for k in [k for k in ps if k[:2] == '@~']} if s.pe else {}; R = super().resolve(ps, dep, dt); R.update(D)
        if s.bola: R['~' + s.bola[0]] = tuple(e[:3]) if e else (0, 0, 0)
        return R
    # ---------- passos
    def marcha(s, t, comp=.6, alto=.14, apoio=.72, calc=2, bico=14, pende=12, lado=0.):
        f = lambda d: (*pisa(t - d, comp, alto, apoio, calc, bico, pende, lado), 1); return {'@E': f(0), '@bE': f(.25), '@D': f(.5), '@bD': f(.75)}
    def peso(s, t, sobe=.010, lado=.012, rola=1.5, bica=1., apoio=.72):
        """O corpo vai para cima do lado que segura e sobe duas vezes por volta, pouco: a louca manda."""
        c = np.cos(2 * np.pi * (t - apoio / 2 - .125)); return {'pos': (lado * c, sobe * (S(t, 2, .10) - 1) / 2, 0), s.nomes[0]: (bica * S(t, 2, -.05), 1.5 * S(t, 1, .05), -rola * c)}
    # ---------- pratos girando
    def giro(s, t, dur):
        R = {}
        for o, (v, b) in s.giram.items():
            n = max(1, round(v * dur)); k = max(1, round(1.1 * dur)); q = qmul(eixo_q((np.cos(2 * np.pi * k * t), 0, np.sin(2 * np.pi * k * t)), b), eixo_q((0, 1, 0), 360. * n * t % 360)) if b else eixo_q((0, 1, 0), 360. * n * t % 360)
            if o in s.nomes: R[o] = q
            else: R[o + '_E'] = q; R[o + '_D'] = (q[0], -q[1], -q[2], q[3])
        return R
    def faz(s, dur, **c): super().faz(dur, **{n: (lambda t, f=f, d=dur[n]: s.soma(s.giro(t, d), f(t))) for n, f in c.items()})
    # ---------- depois do chao: nivela a louca e solta a ervilha
    def _mundo(s, ps, pos):
        G, T = {}, {}
        for o in s.nomes:
            a = s.pai[o]; q = quat(ps.get(o, (0, 0, 0)))
            if a: T[o] = gira(G[a], pos[o] - pos[a] + V(*ps.get('~' + o, (0, 0, 0)))) + T[a]; G[o] = qmul(G[a], q)
            else: T[o] = pos[o] + V(*ps.get('pos', (0, 0, 0))); G[o] = q
        return G, T
    def _molas(s, P, J, repete=('espera', 'andar', 'vitoria')):
        super()._molas(P, J, repete); m = s.m; pos = {o[0]: o[2] for o in m.ossos}
        for nome, t, C in m.anims:
            for ps in C:
                for o, k in s.nivela.items():
                    for n in ([o] if o in s.nomes else [o + '_E', o + '_D']):
                        G, _ = s._mundo(ps, pos); g = G[s.pai[n]]; h = np.hypot(g[1], g[3]); rumo = (0., g[1] / h, 0., g[3] / h) if h > 1e-3 else (0., 0., 0., 1.); ps[n] = un(qmul(qmul(inv(g), mistura(g, rumo, k)), quat(ps.get(n, (0, 0, 0)))))
            if s.bola: s._ervilha(nome, t, C, pos, nome in repete)
    def _ervilha(s, nome, t, C, pos, laco):
        o, pr, r, lim, hz, freio = s.bola; F = [s._mundo(ps, pos) for ps in C]; dt = float(t[1] - t[0]); n = len(C); X = np.array([f[1][pr] for f in F]); u = n - 1
        v = np.array([(X[(i + 1) % u if laco else min(i + 1, u)] - X[(i - 1) % u if laco else max(i - 1, 0)]) / (2 * dt) for i in range(n)]); a = np.array([(v[(i + 1) % u if laco else min(i + 1, u)] - v[(i - 1) % u if laco else max(i - 1, 0)]) / (2 * dt) for i in range(n)])
        x, vx, w, sub = V(0, 0, 0), V(0, 0, 0), 2 * np.pi * hz, 6; seq = list(range(u)) * 4 + [u] if laco else [0] * 12 + list(range(n)); D = [None] * n
        for i in seq:
            g = inv(F[i][0][pr]); f = gira(g, V(0, -9.8, 0) - a[i]) * (5 / 7) * [1, 0, 1]; alvo = V(*C[i].get('~' + o, (0, 0, 0))) * [1, 0, 1]
            for _ in range(sub): h = dt / sub; vx = (vx + h * (f + w * w * (alvo - x))) / (1 + 2 * h * freio * w + h * h * w * w); x = x + h * vx
            d = np.linalg.norm(x); y = x * (lim * np.tanh(d / lim) / (d + 1e-9)); D[i] = y
        if laco: D[u] = D[0]
        for ps, d in zip(C, D):
            k = np.linalg.norm(d); ps['~' + o] = (d[0], k * k / (2 * lim) * .35, d[2]); ps[o] = un(eixo_q((d[2], 0, -d[0]), np.degrees(k / r))) if k > 1e-6 else (0., 0., 0., 1.)
        s.log[nome] = 100 * max(np.linalg.norm(d) for d in D)
