"""Motor da familia do Portaleza (1091 a 1094): cao que e portal. Metas e fontes em tecnicas/PORTAO.md.

1. Patas: as quatro por IK, em sequencia lateral (`Carga.marcha`); a frente carrega mais que o fundo.
2. Arco: 'peito' e 'bacia' sao os dois pilares, filhos do 'quadril' (o alto do arco). `arco` fecha ou abre os pilares e sobe o vao; `dobra` leva a onda lateral do passo do ombro para a bacia.
3. Portas: folhas em dobradica ('folhaf' no pilar da frente, 'folhat' no de tras). `folhas(f, t)` em graus, positivo abre para fora. Tem mola propria, entao chegam depois do corpo.
4. Soleira: quando o corpo desce, a folha sobe na dobradica em vez de entrar no chao. `roca` = outros ossos que fazem o mesmo (a orelha comprida do filhote).
"""
import numpy as np
from lowpoly import V
from anima import S
from nado import gira
from anima import inv
from carga import Carga

def folhas(f=0., t=0., fD=None, tD=None):
    """Graus de cada folha: f = da frente, t = de tras; D = as do outro lado, se forem diferentes. Positivo abre para fora."""
    fD, tD = f if fD is None else fD, t if tD is None else tD; return {'folhaf_E': (0, -f, 0), 'folhaf_D': (0, fD, 0), 'folhat_E': (0, t, 0), 'folhat_D': (0, -tD, 0)}
class Portal(Carga):
    def __init__(s, m, piso=.012, roca=(), **k):
        super().__init__(m, **k); s.piso = piso; s.subiu = 0.; s.fl = [o for o in s.nomes if o.startswith(('folha', *roca))]
        if s.fl: m.depois = m.depois + [s._soleira]
    def arco(s, k=1., sobe=0.):
        """k > 0 junta os pilares (graus) e o dorso fica mais alto; sobe em pernas."""
        return {'peito': (k, 0, 0), 'bacia': (-k, 0, 0), 'pos': (0, sobe * s.L, 0)}
    def dobra(s, t, amp=4., atraso=.14):
        """Onda lateral do passo: o ombro vira antes e a bacia responde depois."""
        return {'peito': (0, amp * S(t, 1, .05), .4 * amp * S(t, 1, .30)), 'bacia': (0, -amp * S(t, 1, .05 - atraso), -.4 * amp * S(t, 1, .30 - atraso))}
    def _soleira(s, m):
        if getattr(m, 'molas', None): return
        P, J = m.dados['P'], m.dados['J']; pos = {o[0]: V(*o[2]) for o in m.ossos}; Q = {o: P[J == s.nomes.index(o)] - pos[o] for o in s.fl}
        for _, _, C in m.anims:
            for R in C:
                G, T = s._mundo(R, pos)
                for o in s.fl:
                    y = T[o][1] + min(gira(G[o], q)[1] for q in Q[o][np.argsort(Q[o][:, 1])[:12]]) if len(Q[o]) else 1.
                    if y < s.piso: d = s.piso - y; s.subiu = max(s.subiu, d); R['~' + o] = tuple(V(*R.get('~' + o, (0, 0, 0))) + gira(inv(G[s.pai[o]]), V(0, d, 0)))
