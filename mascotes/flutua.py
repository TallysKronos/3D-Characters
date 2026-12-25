"""Mede se um acessorio levanta o corpo do chao e se o movimento da tranco: python mascotes/flutua.py rai,dober   (altura do corpo em % da altura do mon)"""
import importlib, os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQUI, AQUI + '/dex']
CORPO = ('quadril', 'tronco', 'coxa', 'canela', 'pe'); FRENTE = ('braco', 'antebraco', 'mao')
def mede(nome):
    m = importlib.import_module(nome).m; m.prepara(); J = m.dados['J']; H = float(m.dados['P'][:, 1].max()); ps = [o[0] for o in m.ossos]; quad = getattr(m, 'quadrupede', False)
    corpo = np.isin(J, [i for i, o in enumerate(ps) if o.split('_')[0] in CORPO + (FRENTE if quad else ())]); r = []
    for n, t, poses in m.anims:
        if not all(np.isfinite(m.pose_pontos(p)).all() and abs(m.pose_pontos(p)).max() < 4 * H for p in poses): r.append(f'{n}: QUADRO INVALIDO')
        if n == 'vitoria' or not corpo.any() or getattr(m, 'voa', False): continue
        X = [m.pose_pontos(p) for p in poses]; y = np.array([x[corpo, 1].min() for x in X]) / H
        if n == 'ataque': y = y[[0, -1]]                                      # o golpe pode saltar
        i = int(y.argmax()); q = J[X[i][:, 1].argmin()] if len(X) > i else 0
        if y[i] > .035: r.append(f'{n} quadro {i}/{len(poses) - 1}: {100 * y[i]:.0f}% ({ps[q]} encosta antes)')
    v = max((float(abs(m.pose_pontos(poses[-1]) - m.pose_pontos(poses[0])).max()) / H, n) for n, _, poses in m.anims if n in ('espera', 'andar', 'vitoria'))
    print(f'{nome:10}', 'OK' if not r else ' | '.join(r), f'  emenda do laco {100 * v[0]:.0f}% ({v[1]})')
for n in sys.argv[1].split(','): mede(n)
