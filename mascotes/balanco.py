"""Tamer sentado na rede da Balancorda, para os tres corpos.

    python mascotes/balanco.py             grava mascotes/balanco/tamer_masculino.glb, _feminino e _robusto (so ossos e clipes, sem malha)
    python mascotes/balanco.py --confere   mede mao, pe, corpo dentro da montaria e a volta do clipe

Clipes 'rede_espera' e 'rede_andar': mesmo tempo dos clipes 'espera' e 'andar' da montaria. O tamer vira filho do osso 'assento', escala 1/ESCALA. As contas de braco e perna sao as de viagem.py."""
import json, os, struct, sys
import numpy as np
import viagem as v
from viagem import R_, S, VIRA, un
AQUI = v.AQUI; MON = os.path.join(AQUI, 'dex', '1045_balancorda_vivo.glb'); SAI = os.path.join(AQUI, 'balanco'); ESCALA = 1.10; U = .0060; CHAO = 492
P_ = lambda a, Y, z: np.array((a, CHAO - Y, z)) * U
OMBRO, CANTO = P_(67, 235, 58), P_(134, 358, 118)              # no da corda no ombro e canto da rede
class Rede(v.Nave):
    def __init__(s):
        v.c.Mon.__init__(s, MON); s.I = {n: i for i, n in enumerate(s.nome)}; s.ex = {k: dict(repete=True) for k in s.an}; s.K = ESCALA; s.rep = s.mundo({i: [np.array((0, 0, 0, 1.)), np.array(x.get('translation', (0, 0, 0.)), float)] for i, x in enumerate(s.no)}); s.guarda = {}
SOBE = dict(masculino=(.125, -.10), feminino=(.120, -.09), robusto=(.150, -.10)); LADO = dict(masculino=48, feminino=50, robusto=42); PEGA = dict(masculino=.44, feminino=.43, robusto=.46); COXA = dict(masculino=(-.10, .172, .19), feminino=(-.095, .165, .18), robusto=(-.13, .215, .20))      # onde a mao solta descansa
beira = lambda a: P_(a, 415 - 57 * (a / 134) ** 2, 118)                                # a corda da beira faz barriga
def senta(t_, k, t, f, tras, curva, olha, chuta, abre=.10):
    """Sentado na beira da frente, perto de uma corda e com as pernas para fora: a mao de ca segura a corda, a outra descansa na coxa. As duas cordas ficam a mais de um braco uma da outra."""
    M = v.N.em(k, t); Rt = M['rede'][0]; c0 = LADO[t_.q]; b = v.N.ponto(M, 'rede', beira(c0)); alto, z = SOBE[t_.q]; H = b + Rt @ np.array((0, alto, z)); RH = Rt @ R_(tras, -7, -3) @ VIRA; pe = {}
    a, q = v.N.ponto(M, 'quadril', OMBRO), v.N.ponto(M, 'rede', CANTO); mao = {'left': (q + (a - q) * PEGA[t_.q], un(a - q), 1.), 'right': (b + Rt @ np.array(COXA[t_.q]), Rt @ np.array((.3, 0, 1.)), 0.)}
    for l, x in (('left', 1), ('right', -1)):
        g = chuta * S(f, 1, -.10 if x > 0 else -.36); gr = t_.q == 'robusto'; pe[l] = (b + Rt @ np.array((x * (abre + .02 * gr), -.36 + .05 * gr + .004 * abs(g), .30 + .012 * g)), Rt @ R_(12 - 1.2 * g) @ VIRA @ R_(0, -9 * x))
    return dict(hip=(H, RH), curva=curva, olha=R_(*olha) @ VIRA, pe=pe, mao=mao, dentro=-1.3, joelho={'left': (-.25, .9, -.6), 'right': (.25, .9, -.6)})
def clipes(t_):
    return {'espera': (lambda t, f: senta(t_, 'espera', t, f, -3 + 1.2 * S(f, 1, -.2), 3 + 1.5 * S(f, 1, -.1), (-2 + 2 * S(f, 1, .1), 12 * S(f, 1, -.05), 0), 5.), .08), 'andar': (lambda t, f: senta(t_, 'andar', t, f, 4 + 1.5 * S(f, 1, -.2), 5 + 2 * S(f, 1, -.1), (2, 0, 1.5 * S(f, 1, 0)), 4.), .55)}, {k: v.N.dur(k) for k in ('espera', 'andar')}
v.clipes = clipes; v.SAI = SAI; v.SEGUE = []
def nomes(q):
    """viagem.grava chama os clipes de viagem_*: aqui viram rede_*."""
    f = os.path.join(SAI, f'tamer_{q}.glb'); b = open(f, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; g = json.loads(b[20:20 + n]); g['asset']['generator'] = 'mascotes/balanco.py'
    for a in g['animations']: a['name'] = a['name'].replace('viagem_', 'rede_'); a['extras'] = dict(assento=True, repete=True, montaria='1045_balancorda', escala=ESCALA)
    j = json.dumps(g, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); r = b[20 + n:]; open(f, 'wb').write(struct.pack('<4sIIII', b'glTF', 2, 20 + len(j) + len(r), len(j), 0x4E4F534A) + j + r)
if __name__ == '__main__':
    v.N = Rede(); a = [x for x in sys.argv[1:] if x[0] != '-'] or v.QUEM
    if '--confere' in sys.argv: sys.exit(sum(v.confere(q) for q in a))
    for q in a: v.grava(q); nomes(q)
