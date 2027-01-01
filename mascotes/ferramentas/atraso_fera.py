"""Mede se a virada corre em cadeia: python ferramentas/atraso_fera.py 1099_veuprumo vira90_E olha90_E   (de dentro de mascotes/)
Para cada parte: instante em que chega a metade do giro, no mundo (s). arco = maior diferenca peito-quadril (graus). peso = quanto o corpo passeia de lado (cm). parado = maior trecho com tudo quase parado antes do fim (s)."""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fluidez import le, clipe
def mede(n, nome):
    g, A = le(n); J = g['skins'][0]['joints']; N = {g['nodes'][i]['name']: i for i in J}; t, Q, R, X = clipe(g, A, nome); av = np.array(json.load(open(f'dex/{n}_golpes.json', encoding='utf8'))['clipes'][nome]['avanco'])[:, 2]; r = np.interp(t * 30, np.arange(len(av)), av)
    rumo = lambda o: np.degrees(np.unwrap(np.arctan2(R[N[o]][:, 0, 2], R[N[o]][:, 2, 2]))) + r; F = {k: rumo(k) for k in ('cabeca', 'peito', 'quadril')}; s = np.sign(av[-1]); G = abs(av[-1]); m = {k: float(t[np.argmax((v - v[0]) * s >= G / 2)]) for k, v in F.items()}
    q = np.stack([Q[i] for i in J], 1); w = np.degrees(2 * np.arccos(np.clip(np.abs((q[1:] * q[:-1]).sum(-1)), 0, 1))).max(1); c = lim = 0
    for v in w[:int(len(w) * .8)]: c = c + 1 if v < .5 else 0; lim = max(lim, c)
    a = F['peito'] - F['quadril']; b = F['cabeca'] - F['quadril']; print(f"{n:15s} {nome:10s} {t[-1]:.2f} s | metade do giro: cabeca {m['cabeca']:.2f}  peito {m['peito']:.2f}  quadril {m['quadril']:.2f} | arco peito-quadril {abs(a - a[0]).max():.0f}, cabeca-quadril {abs(b - b[0]).max():.0f} | parado {lim / 30:.2f} s")
if __name__ == '__main__':
    for x in sys.argv[2:]: mede(sys.argv[1], x)
