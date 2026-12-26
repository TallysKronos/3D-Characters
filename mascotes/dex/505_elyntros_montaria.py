"""505 Elyntros, versao montaria: o tamer vai sentado no antebraco direito. Mesma malha de 505_elyntros.py, sem a espada (que e de luz: some para liberar a mao) e com uma sela de pano sobre o braco.
Clipes: espera, andar e correr, todos em laco. O osso 'assento' e onde o tamer se prende: ponha o tamer como filho dele, sem giro nem deslocamento, e desconte a escala da montaria.
No extras de cada clipe: escala (o arquivo tem 2,42 m; no jogo a montaria usa esta escala), tamer (clipe dele que casa com este, no mesmo relogio) e velocidade em m/s ja na escala da montaria."""
import importlib, json, os, struct, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(AQUI), AQUI]
import rosto_vivo as rv
from lowpoly import V, qmul, quat, matriz, uni
from cenas import *
from corpos import S, inv, nivela, MOLA
from anima import Pernas, passada, pes
from armadura import chapa
from lynx import saia_segue
b = importlib.import_module('505_elyntros'); m, P, U = b.m, b.P, b.U
ESCALA = 2.0; VIRA = 17.                                                    # VIRA: quanto o tamer olha para fora, em graus
m.nome = 'Elyntros_montaria'; m.anims = []; m.depois = []; m.molas = None
# ---- sem espada; o losango do antebraco direito sai para dar lugar a sela
m.pecas = [q for q in m.pecas if q['osso'] != 'espada']; m.ossos = [o for o in m.ossos if o[0] != 'espada']
for q in m.pecas:
    if q['osso'] == 'antebraco' and q.get('n') == 4: q['par'] = False; q['livre'] = True; q['osso'] = 'antebraco_E'
# ---- o braco que carrega: parado em relacao ao tronco em todos os clipes
BR = aponta(m, 'D', (.36, -.78, .52), (.95, .06, .30), (.95, .26, -.12))
pos = {o[0]: o[2] for o in m.ossos}; G = qmul(quat(BR['braco_D']), quat(BR['antebraco_D'])); loc = lambda v: matriz(inv(G)) @ V(*v)      # direcao do mundo -> repouso
A0, A1 = pos['antebraco_D'], pos['mao_D']; e_ = uni(A1 - A0); cima = loc((0, 1, 0)); cima = uni(cima - e_ * (cima @ e_)); lado = np.cross(e_, cima); L_ = np.linalg.norm(A1 - A0); RS = 38 * U
def sela(t):
    t.cor(b.MT); t.cor(b.MTE, np.sin(t.r * 9 + 1.5 * np.sin(t.c * 6)) < -.55); t.cor(b.MTC, abs(t.c - .5) < .10); g = t.beira < 8 * U; t.cor(b.OU, g); t.cor(b.OUE, g & (t.beira > 5.6 * U)); return t.img
ang = np.radians(np.linspace(-114, 114, 11)); ab = lambda k, a: A0 + e_ * L_ * k + (cima * np.cos(a) + lado * np.sin(a)) * RS * (1 + .07 * (abs(a) > 1.2)) + (-cima * .5 * RS * max(0, abs(a) - 1.75))
chapa(m, 'antebraco_D', [[ab(k + .05 * np.sin(3 * a) * (abs(k - .5) > .3), a) for a in ang] for k in (.02, .20, .42, .64, .86, 1.02)], 5 * U, sela, tuple(cima), False, 1.4)
PONTO = A0 + e_ * L_ * .48 + cima * (RS + 5 * U); m.osso('assento', 'antebraco_D', PONTO); m.encaixes = ('assento',)
# ---- movimento
pn = Pernas(m); f0 = ((.32, -.94, .04), (.36, -.86, .34)); H_ = {}
MEXE = {'saiaf': (3, 0, 0), 'saia_E': (2, 0, 3), 'saia_D': (2, 0, -3), 'saiat': (3, 0, 0), **{f'drag{l}{i}': (2, 1.5 * i, 2) for l in 'ED' for i in (1, 2, 3)}}
def clipe(nome, dur, f, k, forca=1.):
    def g(t):
        ps = {**f(t), **BR}
        for i, (o, v) in enumerate(MEXE.items()): w = forca * S(t, k, -.10 - .07 * (i % 3)); ps[o] = qmul(quat(ps.get(o, (0, 0, 0))), quat(tuple(x * w for x in v)))
        ps['dragD1'] = qmul(quat((-9, 0, 0)), quat(ps['dragD1']))                 # o dragao da direita recua: a cabeca do tamer fica embaixo dele
        return pn.resolve(ps)
    m.anim(nome, dur, g)
def espera(f):
    a = S(f); return {**pes(), **aponta(m, 'E', (f0[0][0] + .03 * S(f, 1, -.12), *f0[0][1:]), f0[1]), 'baixa': .05 - .025 * a, 'tronco': (1.5 + 1.4 * a, 0, 0), 'cabeca': (-1.5 * S(f, 1, -.12), -7 + 5 * S(f, 1, .3), 0)}
CA, AA = 1.9 * np.sin(np.radians(20)), .62; CC, AC_ = 1.25, .40; DA, DC = 1.15, .74      # passada (em pernas), parte do passo com o pe no chao, duracao
def andar(f):
    a = S(f, 1, .25); return {**aponta(m, 'E', (f0[0][0], f0[0][1], .04 - .50 * a), (f0[1][0], f0[1][1], .44 - .35 * a)), **pes(passada(f, CA, .21, AA), passada(f + .5, CA, .21, AA)), 'baixa': .12 + .035 * S(f, 2, .15), 'quadril': (0, -6 * a, 2.5 * S(f)), 'tronco': (5, 8 * a, -3 * S(f)), 'cabeca': (-4 + 1.5 * S(f, 2, .1), -2 * a, 0)}
def correr(f):
    a = S(f, 1, .25); x = (2 * f) % 1; ar = max(0., (x - 2 * AC_) / (1 - 2 * AC_)); v = 4 * ar * (1 - ar)
    return {**aponta(m, 'E', (.34, -.80, .10 - .75 * a), (.10, -.35, .95 - .30 * a)), **pes(passada(f, CC, .44, AC_, 40), passada(f + .5, CC, .44, AC_, 40)), 'salto': .030 * pn.H * v, 'baixa': .20 + .05 * np.cos(2 * np.pi * (x - AC_)), 'quadril': (5, -8 * a, 2 * S(f)), 'tronco': (11, 11 * a, -2 * S(f)), 'cabeca': (-14 + 2 * S(f, 2, .1), -3 * a, 0), 'saiat': (20, 0, 0), 'saia_E': (12, 0, 5), 'saia_D': (12, 0, -5), **{f'drag{l}{i}': (-4, 0, 0) for l in 'ED' for i in (1, 2)}}
clipe('espera', 2.4, espera, 1); clipe('andar', DA, andar, 2); clipe('correr', DC, correr, 2, 1.3)
g_ = np.radians(180 - VIRA) / 2; nivela(m, 'assento', (0, float(np.sin(g_)), 0, float(np.cos(g_)))); saia_segue(m, ['saiaf'], ['saia'], ['saiat'], teto=42.)
VEL = dict(andar=CA * pn.L / (AA * DA), correr=CC * pn.L / (AC_ * DC))
def extras(f):
    B = open(f, 'rb').read(); n = struct.unpack('<I', B[12:16])[0]; g = json.loads(B[20:20 + n])
    for a in g['animations']: a['extras'] = dict(repete=True, escala=ESCALA, assento='assento', tamer={'espera': 'montado', 'andar': 'montado_andar', 'correr': 'montado_correr'}[a['name']], **({'velocidade': round(float(VEL[a['name']] * ESCALA), 3)} if a['name'] in VEL else {}))
    j = json.dumps(g, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); open(f, 'wb').write(struct.pack('<4sIIII', b'glTF', 2, 28 + len(j) + len(B) - 28 - n, len(j), 0x4E4F534A) + j + B[20 + n:])
if __name__ == '__main__':
    f = os.path.splitext(os.path.abspath(__file__))[0] + '.glb'; ok = rv.grava(m, f, b.elmo, b.MED, b.CARAS, tudo=True); extras(f); print('velocidade', VEL); sys.exit(0 if ok else 1)
