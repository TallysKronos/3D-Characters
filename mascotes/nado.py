"""Motor de nado: todo clipe nasce de tres mecanicas, e nao de giros soltos. Metas e fontes em tecnicas/NADO.md.

1. Espinha: a curva do corpo e uma onda que nasce perto do peito e corre ate a cauda (`Nado.onda`). Cada osso recebe o giro que o poe em cima da curva.
2. Remo: a pose diz para onde a ponta da pa vai; dois ossos sao resolvidos para chegar la (`Nado.resolve`). A pa verga contra a agua, puxa de frente e volta de fio (`Nado.rema`).
3. Mastro, vela e borla: molas da propria biblioteca (`anima.molas`), entao chegam depois do corpo.

Chaves de pose: '@k_E' '@k_D' = (x, y, z, torce, 1): quanto a ponta do remo k sai do lugar, em metros; '@segue' = (0..1, 0, 0, 0, 1): quanto o remo acompanha a inclinacao do corpo (o resto fica preso na agua);
'salto' = altura do voo em metros, sem encostar no ponto mais baixo (a cauda e os remos nao fazem o corpo pular). O chao so empurra quem chega nele.
"""
import numpy as np
from lowpoly import V, uni, quat, qmul, vira, matriz
from anima import S, cena, mistura, inv
from campanula_vivo import Maquina
from manta_vivo import _emenda
rd = np.radians
ENV = lambda s: .020 - .070 * s + .150 * s * s                            # meia amplitude da onda, em comprimentos do corpo: .02 no bico, .012 no peito, .10 na cauda (20% de ponta a ponta)
LAMBDA, STROUHAL, ATAQUE = 1.25, .30, 18.                                 # comprimento da onda (corpos), Strouhal do cruzeiro, angulo de ataque da cauda (graus)
def curva_nado(s, t, amp=1.): return amp * ENV(s) * np.sin(2 * np.pi * (t - s / LAMBDA))
def eixo_q(e, g): e = uni(V(*e)); g = rd(g) / 2; return (*(e * np.sin(g)), np.cos(g))
def gira(q, v): return matriz(q) @ v

class Nado(Maquina):
    """alto = altura do voo; espinha = [(osso, s0, s1)] do bico (0) a cauda (1), pai antes do filho; leme = osso da cauda; L = comprimento do corpo em metros.
    remos = {letra: (osso do ombro, osso da pa, ponta (x, y, z) em metros)}, sempre em par; molas = {osso: (hertz, freio, graus)}."""
    def __init__(s, m, alto, espinha=(), leme=None, L=1., remos={}, molas={}, segue=.45):
        super().__init__(m, {}); s.alto, s.esp_, s.leme, s.L, s.remos = alto, espinha, leme, L, {}; s.molas = {n: v for o, v in molas.items() for n in ([o] if o in s.nomes else [o + '_E', o + '_D'])}
        for k, (o1, o2, P) in remos.items():
            for l, e in (('_E', 1), ('_D', -1)): s.remos[k + l] = (o1 + l, o2 + l, V(*P) * [e, 1, 1], e)
        s.no = {**{'@' + k: (0, 0, 0, 0, 1) for k in s.remos}, '@segue': (segue, 0, 0, 0, 1)}; m.voa = True; m._assenta = s._voa; m.gestos = {}; m.depois = [*getattr(m, 'depois', []), _emenda]; s.log = {}
    # ---------- corpo
    def onda(s, t, amp=1., de=0.):
        """Espinha em cima da curva da onda. A cauda aponta quase para o caminho dela na agua: sobra o angulo de ataque, que e o que empurra. de = cauda parada erguida (graus por osso)."""
        W, R = {}, {}
        for o, a, b in s.esp_:
            W[o] = np.degrees(np.arctan2(curva_nado(b, t, amp) - curva_nado(a, t, amp), b - a)); R[o] = (W[o] - W.get(s.pai[o], 0.) + (de if s.pai[o] else 0), 0, 0)
        if s.leme:
            c = np.cos(2 * np.pi * (t - 1 / LAMBDA)); W[s.leme] = -amp * (np.degrees(np.arctan(np.pi * STROUHAL)) - ATAQUE) * c; R[s.leme] = (W[s.leme] - W.get(s.pai[s.leme], 0.), 0, 0)
        if s.esp_: R['pos'] = (0, s.L * curva_nado(.38, t, amp), 0)
        return R
    # ---------- remo
    def vai(s, k, varre=0., ergue=0., torce=0.):
        """Alvo da ponta do remo k ('r_E'): varre = graus para a frente, ergue = graus para cima, torce = graus da pa em volta do cabo (90 = de fio)."""
        o1, _, P, e = s.remos[k]; v = P - s.p[o1]; q = qmul(eixo_q((0, 1, 0), -varre * e), eixo_q((0, 0, 1), ergue * e)); return {'@' + k: (*(gira(q, v) - v), torce, 1)}
    def par(s, k, varre=0., ergue=0., torce=0.): return {**s.vai(k + '_E', varre, ergue, torce), **s.vai(k + '_D', varre, ergue, torce)}
    def rema(s, k, t, varre=30., fundo=14., torce=78., meio=0., sobe=0., puxa=.20):
        """Uma remada por volta: puxa devagar com a pa de frente (56% do tempo) e volta depressa, mais alta e de fio."""
        f = 2 * np.pi * (t % 1); a = f + puxa * (np.cos(f) - 1); y = np.sin(a); return s.vai(k, meio + varre * np.cos(a), sobe - fundo * y, torce / (1 + np.exp(5. * y + 1.)))
    def boia(s, k, t, varre=5., ergue=5., torce=10.): return s.vai(k, varre * S(t, 1, .05), ergue * S(t, 1, -.18), torce * S(t, 1, .1))      # remo solto na agua: chega depois do corpo
    def resolve(s, ps, dep=None, dt=1 / 24):
        S_ = super().resolve({o: v for o, v in ps.items() if o[0] != '@' or o[1] == '~'}); G, T = {}, {}; r = s.nomes[0]; seg = ps.get('@segue', (.45,))[0]
        def mundo(o):
            if o not in G:
                a = s.pai[o]; q = quat(S_.get(o, (0, 0, 0)))
                if a: mundo(a); T[o] = gira(G[a], s.p[o] - s.p[a] + V(*S_.get('~' + o, (0, 0, 0)))) + T[a]; G[o] = qmul(G[a], q)
                else: G[o], T[o] = q, s.p[o]
            return G[o], T[o]
        g0, _ = mundo(r); n = np.hypot(g0[1], g0[3]); rumo = (0., g0[1] / n, 0., g0[3] / n) if n > 1e-3 else (0., 0., 0., 1.); f = mistura(rumo, g0, float(np.clip(seg, 0, 1)))
        for k, (o1, o2, P, e) in s.remos.items():
            x, y, z, torce, _ = ps.get('@' + k, (0, 0, 0, 0, 1)); gp, _ = mundo(s.pai[o1]); G.pop(o1, None); _, h = mundo(o1); a0, b0 = s.p[o2] - s.p[o1], P - s.p[o2]; la, lb = np.linalg.norm(a0), np.linalg.norm(b0)
            alvo = s.p[r] + gira(f, P + V(x, y, z) - s.p[r]); u = uni(alvo - h); v = V(0, 0, 0)
            if dep is not None: v = gira(f, V(*dep.get('@' + k, (0,) * 5)[:3]) - V(x, y, z)) / dt
            v = v - u * (v @ u); w = np.linalg.norm(v); b = rd(15) * np.tanh(w / (la + lb) / 5.); d = np.sqrt(la * la + lb * lb + 2 * la * lb * np.cos(b)); c = (la * la + d * d - lb * lb) / (2 * d); j = u * c + v / (w + 1e-9) * np.sqrt(max(0., la * la - c * c))      # o meio vai na frente e a ponta fica para tras: a pa verga contra a agua
            g1 = qmul(qmul(vira(gira(gp, a0), j), gp), eixo_q(a0, torce * e)); g2 = qmul(vira(gira(g1, b0), u * d - j), g1); S_[o1] = qmul(inv(gp), g1); S_[o2] = qmul(inv(g1), g2); s.erro = max(getattr(s, 'erro', 0.), float(np.linalg.norm(np.cross(uni(h + u * d - h), uni(alvo - h)))))
        return S_
    # ---------- clipes
    def soma(s, a, *D):
        for d in D: a = super().soma(a, d)
        return a
    def faz(s, dur, **c):
        for n in ('espera', 'andar', 'ataque', 'dano', 'vitoria', 'queda'):
            f, D = c[n], dur[n]; laco = n in ('espera', 'andar', 'vitoria'); e = 1 / 24 / D; s.m.anim(n, D, lambda t: s.resolve(f(t), f((t + e) % 1 if laco else min(1, t + e))))
        s.esp, s.d = c['espera'], dur['espera']; s.tudo(); s.m.molas = s.molas or None
    def gesto(s, nome, quadros, *cenas, mais=lambda t: {}):
        k = max(1, round(quadros / 24 / s.d)); f = cena((0, s.no), *[(q[0] / quadros, {**s.no, **q[1]}, *q[2:]) for q in cenas], (1, s.no)); g = lambda t: s.soma(s.esp((t * k) % 1), {o: ((v[0] - s.no[o][0], *v[1:]) if o == '@segue' else v) for o, v in f(t).items()}, mais(t))
        s.m.anim(nome, quadros / 24, lambda t: s.resolve(g(t), g(min(1, t + 1 / quadros)))); s.m.gestos[nome] = k; s.tudo()
    def _voa(s):
        """No lugar de encostar o ponto mais baixo no chao: 'salto' e a altura do corpo, e o chao empurra macio."""
        m = s.m; m.saltos = {}; H = float(np.ptp(m.dados['P'][:, 1])); k = .012 * H
        for _, _, P in m.anims:
            for ps in P:
                m._prumo(ps); x, y, z = ps.get('pos', (0, 0, 0)); y = float(y) + float(np.max(ps.pop('salto', 0))); ps['pos'] = (x, 0., z); c = -float(m.pose_pontos(ps)[:, 1].min()); ps['pos'] = (x, c + k * np.logaddexp(0, (y - c) / k), z)
