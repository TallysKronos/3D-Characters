"""Motor de elefante: tromba de varios ossos, orelha que abana e guerreiro com as duas maos na mesma arma. Metas e fontes em tecnicas/TROMBA.md.

1. Tromba: corrente 'tr0'..'trN'. `curva` reparte a dobra da base a ponta; `sopro` faz a dobra correr por ela com atraso. Mola nas ultimas juntas.
2. Orelha: gira na dobradica junto da cabeca; a metade de fora chega depois.
3. `Arauto`: a arma e um osso do tronco, com giro e lugar proprios ('arma' e '@arma'). Os dois bracos sao resolvidos ate as pegadas dela em todo quadro: a mao nunca solta.
"""
import numpy as np
from lowpoly import V, uni, quat, qmul, vira, matriz
from anima import S, cena, mistura, inv, un
from nado import gira
from carga import Carga
from ave import Ave, dois
class Elefante(Carga):
    def __init__(s, m, **k): super().__init__(m, **k); s.tr = [o for o in s.nomes if o[:2] == 'tr' and o[2:].isdigit()]
    def curva(s, base=0., ponta=0., lado=0., lado2=None):
        """Dobra em graus por junta, da base a ponta: positivo abaixa, negativo ergue; lado > 0 leva para o lado E."""
        n = len(s.tr) - 1; l2 = lado if lado2 is None else lado2; return {o: (base + (ponta - base) * i / n, lado + (l2 - lado) * i / n, 0) for i, o in enumerate(s.tr)}
    def sopro(s, t, amp=2., k=1, lado=0., atraso=.09): return {o: (amp * (.5 + .5 * i / len(s.tr)) * S(t, k, -atraso * i), lado * S(t, k, -atraso * i + .2), 0) for i, o in enumerate(s.tr)}
def orelhas(E=0., D=None, fora=None, tomba=0.):
    """Graus: positivo abre para a frente. fora = quanto a metade de fora dobra a mais."""
    D = E if D is None else D; f = (.35 * E, .35 * D) if fora is None else (fora, fora); return {'orelha_E': (0, -E, tomba), 'orelha_D': (0, D, -tomba), 'orelhb_E': (0, -f[0], 0), 'orelhb_D': (0, f[1], 0)}
class Arauto(Ave):
    """pega = {'E': ponto, 'D': ponto} em metros, na arma em repouso. 'arma' e filha do tronco: gira (graus) e desliza ('@arma', metros). Os bracos sao resolvidos por ultimo, depois do chao e da emenda."""
    def __init__(s, m, pega, **k): super().__init__(m, **k); s.pega, s.solta, s.ergue = pega, 0., 0.; s.no['@arma'] = (0, 0, 0, 0, 1); s.tr = [o for o in s.nomes if o[:2] == 'tr' and o[2:].isdigit()]; m.depois = m.depois + [s._maos]
    curva, sopro = Elefante.curva, Elefante.sopro
    def resolve(s, ps, dep=None, dt=0): ps = dict(ps); d = ps.pop('@arma', (0, 0, 0))[:3]; R = super().resolve(ps, dep, dt); R['~arma'] = tuple(float(x) for x in d); return R
    def _maos(s, m):
        """Arma no chao: se a pose a enterra, ela sobe ate encostar. Depois cada braco vai ate a sua pegada, em todo quadro."""
        if getattr(m, 'molas', None): return
        P, J = m.dados['P'], m.dados['J']; X = P[J == s.nomes.index('arma')] - s.p['arma']; H = float(np.ptp(P[:, 1])); q0, p = s.nomes[0], s.p; k = .003 * H
        for nome, _, C in m.anims:
            for R in C:
                g0 = quat(R.get(q0, (0, 0, 0))); t0 = p[q0] + V(*R.get('pos', (0, 0, 0))); gt = qmul(g0, quat(R.get('tronco', (0, 0, 0)))); tt = t0 + gira(g0, p['tronco'] - p[q0]); ga = qmul(gt, quat(R.get('arma', (0, 0, 0)))); d = V(*R.get('~arma', (0, 0, 0))); ta = tt + gira(gt, p['arma'] - p['tronco'] + d)
                y = float((X @ matriz(ga).T)[:, 1].min() + ta[1]); u = float(k * np.logaddexp(0, -y / k)); s.ergue = max(s.ergue, u); ta = ta + V(0, u, 0); R['~arma'] = tuple(float(x) for x in d + gira(inv(gt), V(0, u, 0)))
                for l in 'ED':
                    b, a, h = (p[o + '_' + l] for o in ('braco', 'antebraco', 'mao')); g1, g2, f = dois(gt, tt + gira(gt, b - p['tronco']), ta + gira(ga, s.pega[l] - p['arma']), a - b, h - a)
                    if abs(f) > s.solta: s.solta, s.onde = abs(f), nome + l
                    R['braco_' + l], R['antebraco_' + l], R['mao_' + l] = qmul(inv(gt), g1), qmul(inv(g1), g2), qmul(inv(g2), ga)
