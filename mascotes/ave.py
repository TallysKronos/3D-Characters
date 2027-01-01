"""Motor de ave: pes, pescoco e fio. Metas e fontes em tecnicas/AVE.md.

1. Pernas (`anima.Pernas`): coxa, canela e pe resolvidos ate o apoio; o calcanhar dobra para tras e o pe rola pelos dedos. Mon sem canela usa os pes de `Maquina`.
2. Pescoco: a pose diz onde a cabeca fica no espaco; dois ossos ('pesc1', 'pesc2') sao resolvidos para chegar la. O corpo balanca e a cabeca nao.
3. Fio, pena solta e borla: molas proprias, com o chao empurrando so a peca que encosta nele. O fio nunca levanta o corpo.

Chaves de pose: '@E' '@D' = (lado, alto, frente, ponta, peso) do pe, em pernas (em metros quando nao ha canela); '@cab' = (x, y, z, 0, 1) desloca a cabeca, em metros;
'@est' = (d, 0, 0, 0, 1) soma ao quanto a cabeca ignora o giro do corpo; 'pos' = desloca o corpo com os pes no lugar (y negativo agacha); 'salto' tira tudo do chao.
"""
import numpy as np
from lowpoly import V, uni, quat, qmul, vira, matriz
from anima import S, cena, mistura, inv, un, Pernas, pisa
from campanula_vivo import Maquina
from nado import Nado, gira
from manta_vivo import _emenda
class _Sim(dict):
    def __bool__(s): return True
def dois(gp, h, alvo, a0, b0):
    """Dois ossos ate o alvo, dobrando para o lado em que nascem dobrados. Devolve os giros no mundo."""
    la, lb = np.linalg.norm(a0), np.linalg.norm(b0); t = alvo - h; d = float(np.clip(np.linalg.norm(t), abs(la - lb) * 1.05 + 1e-4, (la + lb) * .998)); u = uni(t); r = uni(a0 + b0); k = gira(gp, a0 - r * (a0 @ r)); k = uni(k - u * (k @ u) + 1e-9)
    c = (la * la + d * d - lb * lb) / (2 * d); j = u * c + k * np.sqrt(max(0., la * la - c * c)); g1 = qmul(vira(gira(gp, a0), j), gp); return g1, qmul(vira(gira(g1, b0), u * d - j), g1), float(np.linalg.norm(t) - d)

class Ave(Nado):
    """est = quanto a cabeca ignora o giro do corpo (0..1); pernas = as de `Maquina`, para quem nao tem canela; fios = comeco do nome dos ossos de fio (deitam no chao); leve = os que nao empurram o corpo para cima (de fabrica, os mesmos); molas = {osso: (hertz, freio, graus)}."""
    def __init__(s, m, est=.75, pernas={}, molas={}, fios=('fio',), leve=None):
        super().__init__(m, 0., molas=molas); s.est, s.fios, s.estica = est, tuple(fios), 0.; s.leve = tuple(leve or fios); s.pe = Pernas(m) if 'canela_E' in s.nomes else None
        if s.pe: s.L = s.pe.L; s.no = {'@E': (0, 0, 0, 0, 1), '@D': (0, 0, 0, 0, 1)}
        else: s.pn = pernas; s.L = 1.; s.no = {'@' + k: (0, 0, 0, 0, 1) for k in pernas}
        s.no.update({'@cab': (0, 0, 0, 0, 1), '@est': (0, 0, 0, 0, 1)}); m._assenta = s._chao; m.depois = [f for f in m.depois if f is not _emenda] + [s._emenda]
    def resolve(s, ps, dep=None, dt=0):
        ps = dict(ps); x, y, z = ps.get('pos', (0, 0, 0)); cab, est = ps.pop('@cab', (0,) * 5), ps.pop('@est', (0,))[0]; alto = float(ps.pop('salto', 0)) + y
        if s.pe: R = s.pe.resolve(s.pe.rola({**ps, 'pos': (x, 0, z), 'baixa': -y / s.L})); R['pos'] = (x, 0, z)
        else: R = Maquina.resolve(s, ps)
        R['salto'] = alto
        if 'pesc2' in s.nomes:
            q0, e = s.nomes[0], float(np.clip(s.est + est, 0, 1)); g = quat(R.get(q0, (0, 0, 0))); r = s.p[q0] + V(x, y, z); a, b, c = (s.p[o] for o in ('pesc1', 'pesc2', 'cabeca')); leva = lambda P: r + gira(g, P - s.p[q0])
            alvo = leva(c) * (1 - e) + (c + V(x, y, z)) * e + V(*cab[:3]); g1, g2, falta = dois(g, leva(a), alvo, b - a, c - b); s.estica = max(s.estica, falta); mundo = qmul(mistura(g, (0, 0, 0), e), quat(ps.get('cabeca', (0, 0, 0))))
            R['pesc1'], R['pesc2'], R['cabeca'] = qmul(inv(g), g1), qmul(inv(g1), g2), qmul(inv(g2), mundo)
        return R
    def faz(s, dur, **c): super().faz(dur, **c); s.m.molas = _Sim()
    def _emenda(s, m):
        """A emenda de `manta_vivo` so entende giros: os ossos que deslizam sao misturados aqui."""
        if getattr(m, 'molas', None): return
        D = [[{o: p.pop(o) for o in [k for k in p if k[0] == '~']} for p in C] for _, _, C in m.anims]; _emenda(m); i0 = next(i for i, a in enumerate(m.anims) if a[0] == 'espera'); n = len(D[i0]) - 1; e = lambda x: float(np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1)))
        for (nome, _, C), Q in zip(m.anims, D):
            u = len(C) - 1
            for i, (p, q) in enumerate(zip(C, Q)):
                w = max(e(1 - i / 4), e(1 - (u - i) / 12)) if nome in m.gestos else 0; x = (i / u * m.gestos.get(nome, 1) * n) % n; j = int(x); f = x - j; p.update({o: tuple(V(*v) * (1 - w) + (V(*D[i0][j][o]) * (1 - f) + V(*D[i0][(j + 1) % n][o]) * f) * w) for o, v in q.items()})
    # ---------- passos
    def passo(s, t, comp=.75, alto=.22, apoio=.62, calc=4, bico=40, pende=30, lado=0.): return {'@E': (*pisa(t, comp, alto, apoio, calc, bico, pende, lado), 1), '@D': (*pisa(t + .5, comp, alto, apoio, calc, bico, pende, lado), 1)}
    def cabeceia(s, t, comp=.75, apoio=.62, para=.42, antes=.04, k=1.):
        """Cabeca parada no espaco e depois lancada, uma vez por passo. O lance comeca um pouco antes de o pe tocar. k = quanto do avanco do corpo a cabeca compensa."""
        v = k * comp * s.L / apoio / 2; T = 1 - para; A = v * para; f = ((t + antes) * 2) % 1
        if f >= T: z = A / 2 - v * (f - T)
        else: u = f / T; z = -A / 2 * (2 * u ** 3 - 3 * u * u + 1) + A / 2 * (3 * u * u - 2 * u ** 3) - v * T * ((u ** 3 - 2 * u * u + u) + (u ** 3 - u * u))
        return {'@cab': (0, 0, z, 0, 1)}
    def corpo(s, t, sobe=.02, lado=.015, rola=3., vira_=3., apoio=.62):
        """Pendulo invertido: o corpo passa mais alto no meio do apoio e pende para o pe que segura."""
        c = np.cos(2 * np.pi * (t - apoio / 2)); d = np.cos(4 * np.pi * (t - apoio / 2)); return {'pos': (lado * c, sobe * (d - 1) / 2, 0), s.nomes[0]: (0, vira_ * np.sin(2 * np.pi * (t - apoio / 2)), -rola * c)}
    def asas(s, t, amp=30., dobra=22., desce=.55, meio=0., frente=8.):
        """Batida em cadeia: ombro, depois cotovelo, depois punho. Descer toma mais tempo que subir, e na subida a asa vem dobrada."""
        def fase(t): t = t % 1; return t / desce * .5 if t < desce else .5 + (t - desce) / (1 - desce) * .5
        a = lambda d: np.cos(2 * np.pi * fase(t - d)); sobe = lambda d: max(0., -np.sin(2 * np.pi * fase(t - d))) ** 1.3; R = {}
        for o, x, z in (('asa', -frente * np.sin(2 * np.pi * fase(t)), meio + amp * a(0)), ('asa2', 0, .34 * amp * a(.07) - dobra * .5 * sobe(.04)), ('asa3', 0, .30 * amp * a(.14) - dobra * sobe(.08))):
            if o + '_E' in s.nomes: R[o + '_E'], R[o + '_D'] = (x, 0, z), (x, 0, -z)
        return R
    # ---------- chao e molas
    def _chao(s):
        m = s.m; m.saltos = {}; P, J = m.dados['P'], m.dados['J']; corpo = ~np.isin(J, [i for i, o in enumerate(s.nomes) if o.startswith(s.leve)]); k = .003 * float(np.ptp(P[:, 1]))
        for _, _, C in m.anims:
            for ps in C: m._prumo(ps); x, _, z = ps.get('pos', (0, 0, 0)); y = float(np.max(ps.pop('salto', 0))); ps['pos'] = (x, 0., z); c = -float(m.pose_pontos(ps)[corpo, 1].min()); ps['pos'] = (x, c + k * np.logaddexp(0, (y - c) / k), z)
        s._molas(P, J)
    def _molas(s, P, J, repete=('espera', 'andar', 'vitoria')):
        m = s.m; pos = {o[0]: o[2] for o in m.ossos}; B = {}; H = float(np.ptp(P[:, 1]))
        for o, v in s.molas.items(): x = P[J == s.nomes.index(o)] - pos[o]; n = np.linalg.norm(x, axis=1); B[o] = (x[n > .6 * n.max()].mean(0), *v)
        for nome, t, C in m.anims:
            dt = float(t[1] - t[0]); n = len(C); laco = nome in repete; est, giro, sub = {}, [dict() for _ in C], 4; seq = list(range(n - 1)) * 3 + [n - 1] if laco else [0] * 12 + list(range(n))
            for i in seq:
                ps = C[i]; G, T = {}, {}
                for o in s.nomes:
                    a = s.pai[o]; q = quat(ps.get(o, (0, 0, 0)))
                    if a: T[o] = gira(G[a], pos[o] - pos[a] + V(*ps.get('~' + o, (0, 0, 0)))) + T[a]; g = qmul(G[a], q)
                    else: T[o] = pos[o] + V(*ps.get('pos', (0, 0, 0))); g = q
                    if o in B:
                        c, hz, freio, lim = B[o]; alvo = T[o] + gira(g, c); L = np.linalg.norm(c); x, v, ant = est.setdefault(o, [alvo.copy(), V(0, 0, 0), alvo.copy()]); w = 2 * np.pi * hz; h = dt / sub
                        for k in range(1, sub + 1): y = ant + (alvo - ant) * k / sub; v = (v + h * w * w * (y - x)) / (1 + 2 * h * freio * w + h * h * w * w); x = x + h * v
                        d = x - alvo; dm = np.linalg.norm(d); mx = L * np.sin(np.radians(min(lim, 89))); x = alvo + d * (mx * np.tanh(dm / mx) / (dm + 1e-9)); f = .030 * H; d = x - T[o]
                        f = f if o.startswith(s.fios) else min(.06 * H, alvo[1])                      # pena solta: nunca abaixo de onde a pose a deixou
                        if T[o][1] + L * d[1] / np.linalg.norm(d) < f: u = np.clip((f - T[o][1]) / L, -.98, .98); e = V(d[0], 0, d[2]); x = T[o] + (uni(e + 1e-6) * np.sqrt(1 - u * u) + V(0, u, 0)) * L      # o fio deita no chao
                        est[o] = [x, v, alvo]
                        r = vira(gira(g, c), x - T[o]); giro[i][o] = un(qmul(qmul(inv(g), r), g)); g = qmul(r, g)
                    G[o] = g
            if laco: giro[-1] = giro[0]
            for ps, r in zip(C, giro): ps.update({o: qmul(quat(ps.get(o, (0, 0, 0))), q) for o, q in r.items()})
