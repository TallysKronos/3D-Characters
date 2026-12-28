"""Tamer montado na sela do Marasqui, para os tres corpos.

    python mascotes/sela.py             grava mascotes/sela/tamer_masculino.glb, _feminino e _robusto (so ossos e clipes, sem malha)
    python mascotes/sela.py --confere   mede mao, pe, corpo dentro da montaria e a volta do clipe

Clipes 'sela_espera' e 'sela_andar': mesmo tempo dos clipes 'espera' e 'andar' da montaria. O tamer vira filho do osso 'assento', escala 1/ESCALA. As contas de braco e perna sao as de viagem.py."""
import json, os, struct, sys
import numpy as np
import viagem as v
from viagem import R_, S, VIRA, un
AQUI = v.AQUI; MON = os.path.join(AQUI, 'dex', '1050_marasqui_vivo.glb'); SAI = os.path.join(AQUI, 'sela'); ESCALA = .92; U = .0033; CHAO = 410
P_ = lambda a, Y, z: np.array((a, CHAO - Y, z)) * U
class Siri(v.Nave):
    def __init__(s):
        v.c.Mon.__init__(s, MON); s.I = {n: i for i, n in enumerate(s.nome)}; s.ex = {k: dict(repete=True) for k in s.an}; s.K = ESCALA; s.rep = s.mundo({i: [np.array((0, 0, 0, 1.)), np.array(x.get('translation', (0, 0, 0.)), float)] for i, x in enumerate(s.no)}); s.guarda = {}
SOBE = dict(masculino=(.105, .035), feminino=(.100, .03), robusto=(.130, .108)); FRENTE = dict(masculino=13, feminino=12, robusto=27)
ARCO = lambda x: P_(x * 52, 82, 86)                                     # bico da frente da sela, onde a mao agarra
ESTRIBO = lambda x: P_(x * 124, 281, 33)                                # chao do estribo
def senta(t_, k, t, f, tras, curva, olha, mola):
    """Montado: quadril no fundo da sela, maos nos dois bicos da frente, pes nos estribos; o corpo acompanha o tronco do bicho e absorve o passo com atraso."""
    M = v.N.em(k, t); Rt = M['quadril'][0]; alto, z = SOBE[t_.q]; H = v.N.ponto(M, 'quadril', P_(0, 110, 0)) + Rt @ np.array((0, alto + mola, z)); RH = Rt @ R_(tras, 0, 0) @ VIRA; pe, mao = {}, {}
    for l, x in (('left', 1), ('right', -1)):
        e = 'estribo_E' if x > 0 else 'estribo_D'; Re = M[e][0]; pe[l] = (v.N.ponto(M, e, ESTRIBO(x)) + Re @ np.array((0, t_.sola + .012, -.115)), Re @ R_(4, 0, 0) @ VIRA @ R_(0, -24 * x)); mao[l] = (v.N.ponto(M, 'quadril', ARCO(x)), Rt @ np.array((1., 0, 0)), 1.)
    return dict(hip=(H, RH), curva=curva, olha=R_(*olha) @ VIRA, pe=pe, mao=mao, dentro=.0, joelho={'left': (-1.5, .5, -.8), 'right': (1.5, .5, -.8)})
def clipes(t_):
    q = FRENTE[t_.q]
    for i, r in t_.solto.items(): r = np.array(r, float) * (.45, .45, .45, 1); t_.solto[i] = r / np.linalg.norm(r)      # a coxa desce mais que na montaria comum: a barra do casaco levanta menos
    return {'espera': (lambda t, f: senta(t_, 'espera', t, f, 5 + .6 * S(f, 1, -.1), q + 1.2 * S(f, 1, -.15), (0 + 1.5 * S(f, 1, -.2), 5 * S(f, 1, -.05), 0), .004 * S(f, 1, -.12)), .06), 'andar': (lambda t, f: senta(t_, 'andar', t, f, 7 + 1.4 * S(f, 2, -.1), q + 2 + 1.8 * S(f, 2, -.2), (2 + 1.2 * S(f, 2, -.25), 2 * S(f, 1, -.1), 0), .012 * S(f, 2, -.18)), .16)}, {k: v.N.dur(k) for k in ('espera', 'andar')}
v.clipes = clipes; v.SAI = SAI; v.SEGUE = []
def nomes(q):
    """viagem.grava chama os clipes de viagem_*: aqui viram sela_*."""
    f = os.path.join(SAI, f'tamer_{q}.glb'); b = open(f, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; g = json.loads(b[20:20 + n]); g['asset']['generator'] = 'mascotes/sela.py'
    for a in g['animations']: a['name'] = a['name'].replace('viagem_', 'sela_'); a['extras'] = dict(assento=True, repete=True, montaria='1050_marasqui', escala=ESCALA)
    j = json.dumps(g, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); r = b[20 + n:]; open(f, 'wb').write(struct.pack('<4sIIII', b'glTF', 2, 20 + len(j) + len(r), len(j), 0x4E4F534A) + j + r)
if __name__ == '__main__':
    v.N = Siri(); a = [x for x in sys.argv[1:] if x[0] != '-'] or v.QUEM
    if '--confere' in sys.argv: sys.exit(sum(v.confere(q) for q in a))
    for q in a: v.grava(q); nomes(q)
