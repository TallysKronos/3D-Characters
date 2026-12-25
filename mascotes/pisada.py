"""Mede o andar: python pisada.py nome[,nome]   -> escorregao de cada pe no apoio, passo e velocidade que o jogo deve usar"""
import importlib, os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQUI, AQUI + '/dex']
def mede(nome):
    m = importlib.import_module(nome).m; m.prepara(); J, P = m.dados['J'], m.dados['P']; H = float(P[:, 1].max()); o = [x[0] for x in m.ossos]; _, t, ps = next(a for a in m.anims if a[0] == 'andar'); X = [m.pose_pontos(p) for p in ps]; D = {}
    for n in [n for n in o if n.split('_')[0] in ('pe',) + (('mao',) if getattr(m, 'quadrupede', False) else ())]:
        I = np.flatnonzero(J == o.index(n)); D[n] = []
        for a, b in zip(X, X[1:]):
            k = I[a[I, 1].argmin()]                                            # o ponto que toca o chao
            if max(a[k, 1], b[k, 1]) < .008 * H: D[n].append(b[k, 2] - a[k, 2])
    v = float(np.median(np.concatenate([d for d in D.values() if d]))); T = float(t[-1] - t[0])
    print(f'{nome}: velocidade {-v / (t[1] - t[0]) / H:.2f} alturas/s, ciclo {T:.2f} s |', ', '.join(f'{n} {100 * np.abs(np.array(d) - v).mean() / abs(v):.0f}% em {len(d)}/{len(ps) - 1} quadros' if d else f'{n} NAO TOCA' for n, d in D.items()))
for n in sys.argv[1].split(','): mede(n)
