"""Motor de fita que abraca: cada fita e uma corrente de ossos com onda que viaja, ponta que obedece por IK e chao que segura. Metas e fontes em tecnicas/ABRACO.md.

1. Fita: `ossos_fita` cria os ossos pelo caminho e guarda, em cada um, o eixo que dobra a fita de frente para tras (a fita dobra na face larga e quase nada de lado).
2. Onda: `ondula` atrasa cada osso em relacao ao anterior e cresce ate a ponta. `curva` dobra por igual; `varre` leva para o lado.
3. Ponta: '@p_nome' = (x, y, z, 0, 1) leva a ponta tantos metros para fora de onde a pose a deixou; '@une_par' = (0..1, x, y, z, 1) junta as pontas dos dois lados no meio do caminho (x, y, z = desvio do encontro, em metros). Resolvido por ultimo, depois das molas e do chao: o tamanho dos pedacos nunca muda.
4. Chao: nenhuma junta de fita passa para baixo do piso.
Corpos: `Fiteiro` (quatro patas em trote, tronco que dobra como o do lagarto), `Dragao` (flutua e serpenteia), `Guardiao` (dois pes), `Rolinho` (enrolado, anda esticando e juntando).
"""
import numpy as np
from lowpoly import V, uni, quat, qmul, vira
from anima import S, inv, un, pisa
from nado import Nado, gira, eixo_q
from carga import Carga
from ave import Ave, _emenda
from sombra import Regente
from fita import pisada
def ossos_fita(m, A, tag, nome, onde, pai, par=True, lado=1):
    """onde = [0..1] em que comeca cada osso. Devolve ({fita: dados}, {tag: dados para `veste`})."""
    C, k, _, _ = A.bandas[tag]; at = lambda M, s: np.array([np.interp(s, k, M[:, i]) for i in range(3)]); suf = ('_E',) if par else ('',); D = {}; O = [f'{nome}{i}' for i in range(len(onde))]; mu = lambda v: V(v[0], -v[1], v[2])
    for i, (o, s) in enumerate(zip(O, onde)): m.osso(o, O[i - 1] if i else pai, tuple(float(x) for x in A.p(*at(C, s))), *([True] if par else []))
    F = [uni(np.cross(uni(mu(at(C, min(1, s + .06)) - at(C, max(0, s - .02)))), uni(mu(at(A.faces[tag], s))))) for s in onde]; N = [uni(mu(at(A.faces[tag], s))) for s in onde]; pt = V(*A.p(*C[-1])); fim = suf if not par else ('_E', '_D')
    for l in fim: e = (-1 if l == '_D' else 1) if par else lado; k_ = e if par else 1; D[nome + l] = dict(ossos=[o + l for o in O], ponta=pt * [k_, 1, 1], eixo=[f * [1, k_, k_] for f in F], face=[f * [k_, 1, 1] for f in N], lado=e)
    return D, {tag: ([o + suf[0] for o in O], [0.] + [float(s) for s in onde[1:]])}
class Lacos:
    def __init__(s, m, fitas={}, piso=.012, **k):
        super().__init__(m, **k); s.fit, s.piso, s.sobra, s.junto = fitas, piso, 0., {}; s.pares = sorted({f[:-2] for f in fitas if f.endswith('_E')}); s.no.update({'@p_' + f: (0, 0, 0, 0, 1) for f in fitas}); s.no.update({'@une_' + f: (0, 0, 0, 0, 1) for f in s.pares}); m.depois = m.depois + [s._pontas]
    def resolve(s, ps, dep=None, dt=1 / 24):
        meu = lambda k: k[:3] == '@p_' or k[:5] == '@une_'; limpa = lambda q: None if q is None else {k: v for k, v in q.items() if not meu(k)}; R = super().resolve(limpa(ps), limpa(dep), dt)
        for f in s.fit: v = ps.get('@p_' + f, (0, 0, 0, 0, 0)); R['~@p_' + f] = tuple(float(x) * v[4] for x in v[:3])
        for f in s.pares: v = ps.get('@une_' + f, (0, 0, 0, 0, 0)); R['~@une_' + f] = (float(v[0]) * v[4], 0., 0.); R['~@des_' + f] = tuple(float(x) * v[4] for x in v[1:4])
        return R
    def une(s, f, w, x=0, y=0, z=0): return {'@une_' + f: (w, x, y, z, 1)}
    def puxa(s, f, x=0, y=0, z=0): return {'@p_' + f: (x, y, z, 0, 1)}
    # ---------- formas
    def _lados(s, f): return [f] if f in s.fit else [f + '_E', f + '_D']
    def curva(s, f, base=0., ponta=None, varre=0., torce=0.):
        """Graus por osso, da base a ponta: positivo dobra para a face de fora; varre > 0 leva para o lado (igual nos dois, em espelho); torce gira a fita em volta dela."""
        ponta = base if ponta is None else ponta; R = {}
        for g in s._lados(f):
            q = s.fit[g]; n = max(1, len(q['ossos']) - 1); e = q['lado']
            for i, o in enumerate(q['ossos']): w = eixo_q(q['eixo'][i], base + (ponta - base) * i / n); w = qmul(eixo_q(q['face'][i], varre * e), w) if varre else w; R[o] = qmul(eixo_q(np.cross(q['eixo'][i], q['face'][i]), torce * e), w) if torce else w
        return R
    def ondula(s, f, t, amp=6., k=.8, voltas=1, fase=0., vira=0.):
        """Onda que nasce na raiz e chega atrasada na ponta, crescendo. k = ondas ao longo da fita; vira = atraso do lado D."""
        R = {}
        for j, g in enumerate(s._lados(f)):
            q = s.fit[g]; n = max(1, len(q['ossos']) - 1)
            for i, o in enumerate(q['ossos']): R[o] = eixo_q(q['eixo'][i], amp * (.35 + .65 * i / n) * S(t, voltas, -k * i / n + fase + vira * j))
        return R
    # ---------- ponta
    def _mundo_f(s, R):
        G, T = {}, {}
        for o in s.nomes:
            a = s.pai[o]; q = quat(R.get(o, (0, 0, 0)))
            if a: T[o] = gira(G[a], s.p[o] - s.p[a] + V(*R.get('~' + o, (0, 0, 0)))) + T[a]; G[o] = qmul(G[a], q)
            else: T[o] = s.p[o] + V(*R.get('pos', (0, 0, 0))); G[o] = q
        return G, T
    def _pontas(s, m):
        if getattr(m, 'molas', None): return
        for nome, _, C in m.anims:
            for R in C:
                P = {f: V(*R.pop('~@p_' + f, (0, 0, 0))) for f in s.fit}; U = {f: (R.pop('~@une_' + f, (0, 0, 0))[0], V(*R.pop('~@des_' + f, (0, 0, 0)))) for f in s.pares}; G, T = s._mundo_f(R); g0 = G[s.nomes[0]]; h = np.hypot(g0[1], g0[3]); rumo = (0., g0[1] / h, 0., g0[3] / h) if h > 1e-3 else (0., 0., 0., 1.); X, A = {}, {}
                for f, q in s.fit.items(): o = q['ossos']; X[f] = [T[b] for b in o] + [T[o[-1]] + gira(G[o[-1]], q['ponta'] - s.p[o[-1]])]; A[f] = X[f][-1] + gira(rumo, P[f])
                for f in s.pares:
                    w, d = U[f]
                    if w > 1e-4: a, b = A[f + '_E'], A[f + '_D']; c = (a + b) / 2 + gira(rumo, d); A[f + '_E'], A[f + '_D'] = a + (c - a) * w, b + (c - b) * w
                fim = {}
                for f, q in s.fit.items():
                    x = [v.copy() for v in X[f]]; al = A[f].copy(); al[1] = max(al[1], s.piso); baixo = min(v[1] for v in x[1:]) < s.piso
                    if np.linalg.norm(al - x[-1]) < 1e-5 and not baixo: fim[f] = x[-1]; continue
                    P0 = [s.p[b] for b in q['ossos']] + [q['ponta']]; L = [np.linalg.norm(b - a) for a, b in zip(P0, P0[1:])]; r = x[0].copy(); alc = sum(L) * .985; d = al - r; al = r + d * min(1, alc / max(np.linalg.norm(d), 1e-9))
                    for _ in range(36):
                        x[-1] = al.copy()
                        for i in range(len(L) - 1, 0, -1): x[i] = x[i + 1] + uni(x[i] - x[i + 1]) * L[i]; x[i][1] = max(x[i][1], s.piso)
                        x[0] = r
                        for i in range(len(L)): x[i + 1] = x[i] + uni(x[i + 1] - x[i]) * L[i]
                    s.sobra = max(s.sobra, float(np.linalg.norm(x[-1] - al))); fim[f] = x[-1]; gp = G[s.pai[q['ossos'][0]]]; acc = (0., 0., 0., 1.)
                    for i, o in enumerate(q['ossos']):
                        ge = G[o]; g = un(qmul(vira(uni(X[f][i + 1] - X[f][i]), uni(x[i + 1] - x[i])), ge)); R[o] = qmul(inv(gp), g); gp = g
                for f in s.pares:
                    if U[f][0] > .97: s.junto[f] = max(s.junto.get(f, 0.), float(np.linalg.norm(fim[f + '_E'] - fim[f + '_D'])))
class Fiteiro(Lacos, Carga):
    def trote(s, t, comp=.6, alto=.16, apoio=.58, calc=4, bico=16, pende=14, lado=0., atraso=.04):
        """Pares cruzados quase juntos: a pata da frente toca um instante depois da de tras do outro lado."""
        f = lambda d: (*pisa(t - d, comp, alto, apoio, calc, bico, pende, lado), 1); return {'@E': f(0), '@bD': f(atraso), '@D': f(.5), '@bE': f(.5 + atraso)}
    def dobra(s, t, amp=7.):
        """Tronco de lagarto: ombros e quadril viram para lados opostos, com os nos em cima das patas."""
        c = np.cos(2 * np.pi * (t - .02)); return {'bacia': (0, -amp * c, 0), 'peito': (0, amp * c, 0)}
class Dragao(Lacos, Nado):
    def __init__(s, m, **k):
        """A emenda de `Nado` so entende giros; a de `Ave` tambem mistura o que desliza."""
        super().__init__(m, **k); m.depois = [lambda m: Ave._emenda(s, m)] + [f for f in m.depois if f is not _emenda]
    def serpeia(s, t, ossos, amp=5., k=.9, lado=0., voltas=1, cresce=.6):
        """Onda que desce do pescoco a cauda e cresce no caminho."""
        n = len(ossos) - 1; R = {}
        for i, o in enumerate(ossos): w = (1 - cresce) + cresce * i / n; R[o] = (amp * w * S(t, voltas, -k * i / n), 0, lado * w * S(t, voltas, -k * i / n + .25))
        return R
class Guardiao(Lacos, Regente): pass
class Rolinho(Lacos, Regente):
    def arrasta(s, t, comp=.06, alto=.012, apoio=.56):
        """Dois apoios que se revezam: a frente segura enquanto o fundo se junta, e o fundo segura enquanto a frente avanca."""
        (y, z), (Y, Z) = pisada(t, comp, alto, apoio), pisada(t + .5, comp, alto, apoio); return {'@~frente': (0, y, z, 0, 1), '@~tras': (0, Y, Z, 0, 1)}
