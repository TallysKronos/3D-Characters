"""Motor da familia da Sinetriz: braco por IK, voo com sustentacao e pote que anda sobre a beira. Metas e fontes em tecnicas/CORUJA.md.

1. Braco: '@g_E' '@g_D' = (para fora, para cima, para a frente, firme 0..1, 1), em metros, leva a mao para longe de onde ela descansa; ombro e cotovelo sao resolvidos ('braco', 'antebraco', 'mao'). '@h_E' '@h_D' = (x, y, z, 0, 1), em graus, gira a mao. firme = quanto a mao ignora a inclinacao do tronco: a arma aponta para onde foi mandada mesmo com o corpo dobrado.
   Cabeca sem pescoco (`firme` = 0..1): gira direto sobre o corpo e ignora essa parte da inclinacao dele.
2. Voo: `voo` atrasa o corpo em relacao a asa. A descida da asa empurra para cima, entao o corpo esta mais baixo no meio dela e mais alto no meio da subida.
3. Pote: `barril` anda sem pes: inclina para uma beira e gira em cima dela, depois troca. O ponto que toca o chao recua na mesma velocidade o tempo todo, e o pote nao desliza.
"""
import numpy as np
from lowpoly import V, quat, qmul
from anima import S, inv, mistura
from nado import gira
from ave import dois
from abraco import Lacos
from sombra import Regente
from carga import Carga
class Correio(Lacos, Regente):
    def __init__(s, m, firme=0., **k):
        super().__init__(m, **k); s.firme = firme; s.curto = 0.; s.bra = 'antebraco_E' in s.nomes
        if s.bra: s.no.update({f'@{c}_{l}': (0, 0, 0, 0, 1) for c in 'gh' for l in 'ED'})
    def resolve(s, ps, dep=None, dt=1 / 24):
        meu = lambda k: k[:3] in ('@g_', '@h_'); M = {k: v for k, v in ps.items() if meu(k)}; limpa = lambda q: None if q is None else {k: v for k, v in q.items() if not meu(k)}; R = super().resolve(limpa(ps), limpa(dep), dt)
        if s.firme: g = quat(R.get(s.nomes[0], (0, 0, 0))); e = float(np.clip(s.firme + ps.get('@est', (0,))[0], 0, 1)); R['cabeca'] = qmul(qmul(inv(g), mistura(g, (0, 0, 0), e)), quat(R.get('cabeca', (0, 0, 0))))
        if not s.bra: return R
        for l, e in (('E', 1), ('D', -1)):
            x, y, z, f, w = M.get('@g_' + l, (0, 0, 0, 0, 0)); h = M.get('@h_' + l, (0, 0, 0, 0, 0)); a, b, c = (o + '_' + l for o in ('braco', 'antebraco', 'mao')); G, T = s.mundo(R); gp = G[s.pai[a]]; f = float(np.clip(f, 0, 1)); d = s.p[c] - s.p[a] + V(e * x, y, z)
            alvo = T[a] + gira(gp, d) * (1 - f) + d * f; g1, g2, falta = dois(gp, T[a], alvo, s.p[b] - s.p[a], s.p[c] - s.p[b]); s.curto = max(s.curto, falta); R[a], R[b] = qmul(inv(gp), g1), qmul(inv(g1), g2); R[c] = qmul(inv(g2), qmul(mistura(gp, (0, 0, 0), f), quat(tuple(h[:3]))))
        return R
    def voo(s, t, sobe=.03, desce=.55, atras=.0):
        """Altura do corpo para a mesma batida de `asas`."""
        u = (t - atras) % 1; f = u / desce * .5 if u < desce else .5 + (u - desce) / (1 - desce) * .5; return {'salto': -sobe * float(np.sin(2 * np.pi * f))}
class Pote(Carga):
    def barril(s, t, vira_=15., tomba=7.):
        """Meia volta em cada beira."""
        c = np.cos(2 * np.pi * t); y = vira_ * np.arcsin(.97 * c) / np.arcsin(.97); r = np.sin(2 * np.pi * t); return {s.nomes[0]: (0, y, tomba * np.sign(r) * abs(r) ** .75)}, y
