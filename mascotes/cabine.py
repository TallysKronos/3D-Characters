"""Tamer sentado na cabine: Bastiatu (banco com escotilha) e Abissonda (banco na bolha), e ajoelhado no dorso da Vitarraia, para os tres corpos.

    python mascotes/cabine.py bastiatu [masculino ...]             grava mascotes/cabine/bastiatu/tamer_*.glb (so ossos e clipes, sem malha)
    python mascotes/cabine.py bastiatu --confere                   mede mao, pe, corpo dentro da montaria e a volta do clipe

Clipes 'cabine_<clipe>': mesmo tempo do clipe de mesmo nome da montaria. O tamer vira filho do osso 'assento', escala 1/ESCALA. As contas de braco e perna sao as de viagem.py."""
import json, os, struct, sys
import numpy as np
import viagem as v
from viagem import R_, S, VIRA, un
AQUI = v.AQUI; ESCALA = 1.0; QUAL = next((x for x in sys.argv[1:] if x in ('bastiatu', 'abissonda', 'vitarraia')), 'bastiatu'); SAI = os.path.join(AQUI, 'cabine', QUAL)
# quadril no banco, mao na barra e pe no chao, em pontos da ficha (lado, Y, frente); desce = quanto o banco baixa para fechar
DADO = dict(bastiatu=dict(mon='1051_bastiatu', U=.0065, chao=462, banco='banco', hip=(0, 209, -44), mao=(25, 167, 5), pe=(15, 262, 14), piso=316, baixo=(20, 316, 30), desce=84, clipes=('espera', 'andar', 'ataque', 'natural')),
            abissonda=dict(mon='1052_abissonda', U=.0082, chao=540, banco='quadril', hip=(0, 267, -24), mao=(18, 227, 29), pe=(14, 321, 24), clipes=('espera', 'andar', 'ataque', 'natural')),
            vitarraia=dict(mon='1058_vitarraia', U=.0072, chao=446, banco='quadril', joelho=(17, 318, 4), canela=-58, mao=(31, 244, 80), clipes=('espera', 'andar', 'ataque', 'natural', 'reacao')))[QUAL]
MON = os.path.join(AQUI, 'dex', DADO['mon'] + '_vivo.glb'); U, CHAO = DADO['U'], DADO['chao']
P_ = lambda a, Y, z: np.array((a, CHAO - Y, z)) * U
class Montaria(v.Nave):
    def __init__(s):
        v.c.Mon.__init__(s, MON); s.I = {n: i for i, n in enumerate(s.nome)}; s.ex = {k: dict(repete=True) for k in s.an}; s.K = ESCALA; s.rep = s.mundo({i: [np.array((0, 0, 0, 1.)), np.array(x.get('translation', (0, 0, 0.)), float)] for i, x in enumerate(s.no)}); s.guarda = {}
SOBE = dict(masculino=(.085, 0), feminino=(.08, 0), robusto=(.105, .02)); FRENTE = dict(masculino=9, feminino=8, robusto=12)
def senta(t_, k, t, f, tras, curva, olha, mola):
    """Sentado no banco, maos na barra: quando o banco desce, os pes ficam no piso e as pernas esticam para a frente."""
    d = DADO; M = v.N.em(k, t); o = d['banco']; Rt = M[o][0]; alto, z = SOBE[t_.q]; H = v.N.ponto(M, o, P_(*d['hip'])) + Rt @ np.array((0, alto + mola, z)); RH = Rt @ R_(tras, 0, 0) @ VIRA; pe, mao = {}, {}; b = 0.
    if d.get('desce'): b = float(np.clip((v.N.ponto(M, 'quadril', P_(*d['hip'])) - v.N.ponto(M, o, P_(*d['hip']))) @ M['quadril'][0][:, 1] / (d['desce'] * U), 0, 1))
    for l, x in (('left', 1), ('right', -1)):
        a0, a1 = v.N.ponto(M, o, P_(d['pe'][0] * x, *d['pe'][1:])), v.N.ponto(M, 'quadril', P_(d['baixo'][0] * x, *d['baixo'][1:])) if d.get('desce') else 0; s = b * b * (3 - 2 * b); q = a0 * (1 - s) + a1 * s
        pe[l] = (q + Rt @ np.array((0, t_.sola, 0)), Rt @ R_(-6 * s, 0, 0) @ VIRA @ R_(0, -8 * x)); mao[l] = (v.N.ponto(M, o, P_(d['mao'][0] * x, *d['mao'][1:])), Rt @ np.array((1., 0, 0)), 1.)
    return dict(hip=(H, RH), curva=curva, olha=R_(*olha) @ VIRA, pe=pe, mao=mao, dentro=.0, joelho={'left': (-.12, 1., -.8), 'right': (.12, 1., -.8)})
ALTO = dict(masculino=.0, feminino=.0, robusto=.0)
def ajoelha(t_, k, t, f, x, curva, olha, mola):
    """De joelhos no fundo da cavidade, canelas para tras, tronco inclinado e as duas maos na beira da frente. x = quanto as coxas inclinam para a frente."""
    d = DADO; M = v.N.em(k, t); o = d['banco']; Rt = M[o][0]; of = lambda a, b: t_.p0[b] - t_.p0[a]; LC, LK = np.linalg.norm(of('leftUpperLeg', 'leftLowerLeg')), np.linalg.norm(of('leftLowerLeg', 'leftFoot')); r = np.radians(x); q = d['joelho']; J = {s: v.N.ponto(M, o, P_(q[0] * e, q[1], q[2])) + Rt @ np.array((0, .055 * (1.15 if t_.q == 'robusto' else 1.), 0)) for s, e in (('left', 1), ('right', -1))}
    TR = COXA[t_.q]; RH = Rt @ R_(TR, 0, 0) @ VIRA; qx = abs(of('hips', 'leftUpperLeg')[0]); lado = np.arcsin(np.clip((q[0] * U - qx) / LC, -1, 1)); co = Rt @ np.array((0, np.cos(r), np.sin(r))) * LC * np.cos(lado) * .995; meio = (J['left'] + J['right']) / 2; H = meio + co + Rt @ np.array((0, mola, 0)) - RH @ ((of('hips', 'leftUpperLeg') + of('hips', 'rightUpperLeg')) / 2)
    pe = {s: (J[s] + Rt @ np.array((-.04 * e, .02, -1.)) * LK * .985, Rt @ R_(PEV[t_.q], 0, 0) @ VIRA) for s, e in (('left', 1), ('right', -1))}; mao = {s: (v.N.ponto(M, o, P_(d['mao'][0] * e, *d['mao'][1:])), Rt @ v.un(np.array((-1. * e, 0, .25))), 1.) for s, e in (('left', 1), ('right', -1))}
    return dict(hip=(H, RH), curva=curva, olha=R_(*olha) @ VIRA, pe=pe, mao=mao, dentro=.0, joelho={'left': (0, -1., -.55), 'right': (0, -1., -.55)})
COXA = dict(masculino=34, feminino=34, robusto=34); PEV = dict(masculino=88, feminino=88, robusto=88)
def clipes(t_):
    q = FRENTE[t_.q]; D = {k: v.N.dur(k) for k in DADO['clipes']}; C = {}
    for k in D:
        n = 2 if k == 'andar' else 1; g = 1.6 if k == 'andar' else 1.; lado = 8 if k == 'espera' else 0
        if 'joelho' in DADO: C[k] = ((lambda t, f, k=k, n=n, g=g, lado=lado: ajoelha(t_, k, t, f, INC[t_.q] + 1.2 * g * S(f, n, -.1), CUR[t_.q] + 1.6 * g * S(f, n, -.16), (-2 + 1.5 * g * S(f, n, -.22), lado * S(f, 1, -.05), 0), .004 * g * S(f, n, -.14))), .06 if k == 'espera' else .12); continue
        C[k] = ((lambda t, f, k=k, n=n, g=g, lado=lado: senta(t_, k, t, f, 2 + .8 * g * S(f, n, -.1), q + 1.4 * g * S(f, n, -.16), (1.5 * g * S(f, n, -.22), lado * S(f, 1, -.05), 0), .004 * g * S(f, n, -.14))), .06 if k == 'espera' else .12)
    return C, D
INC = dict(masculino=4, feminino=4, robusto=4); CUR = dict(masculino=6, feminino=6, robusto=6)
v.clipes = clipes; v.SAI = SAI; v.SEGUE = []
def nomes(q):
    """viagem.grava chama os clipes de viagem_*: aqui viram cabine_*."""
    f = os.path.join(SAI, f'tamer_{q}.glb'); b = open(f, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; g = json.loads(b[20:20 + n]); g['asset']['generator'] = 'mascotes/cabine.py'
    for a in g['animations']: a['name'] = a['name'].replace('viagem_', 'cabine_'); a['extras'] = dict(assento=True, repete=True, montaria=DADO['mon'], escala=ESCALA)
    j = json.dumps(g, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); r = b[20 + n:]; open(f, 'wb').write(struct.pack('<4sIIII', b'glTF', 2, 20 + len(j) + len(r), len(j), 0x4E4F534A) + j + r)
if __name__ == '__main__':
    v.N = Montaria(); a = [x for x in sys.argv[1:] if x in v.QUEM] or v.QUEM
    if '--confere' in sys.argv: sys.exit(sum(v.confere(q) for q in a))
    for q in a: v.grava(q); nomes(q)
