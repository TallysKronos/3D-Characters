"""Mede andar, correr, pulo e transicoes (locomocao.py) como o jogo toca: 60 quadros por segundo, com a origem andando. uso: python mede_loco.py nome
escorrega = quanto a sola encostada anda no chao (mm por quadro de 1/30: medio e pior); emenda = salto da malha para o clipe seguinte (mm); ritmo = mudanca de velocidade dos ossos do corpo na emenda (m/s); tranco = maior mudanca de giro entre quadros (graus)"""
import sys, pickle, numpy as np, animar
def mede(n):
    C = animar.Corpo(n); o = pickle.load(open(f'{animar.AQ}/_dados/{n}_final.pkl', 'rb')); ix = C.ix; D = {}
    ped = {l: np.nonzero(np.isin(C.dono, [ix[l+'Foot'], ix[l+'Toes']]))[0] for l in ('Left', 'Right')}; pano = [i for b, i in ix.items() if 'Coat' in b or 'Hair' in b or b in ('Bag', 'ZipperPull')]; cor = [i for b, i in ix.items() if i not in pano]
    for k in animar.LOCO:
        T, Q, H, W, ex = o[k]; T6, Q6, H6, _ = animar.denso(T, Q, H, W, ex); R = animar.q2m(Q6); Wm, P = C.mundo(R, H6); X = np.zeros(len(T6))
        if 'avanco' in ex: X = np.interp(T6, T, ex['avanco'])
        elif 'velocidade' in ex: X = T6*ex['velocidade']
        esc = []
        for v in ped.values():
            V = C.pele(Wm, P, v); V[..., 2] -= X[:, None]
            for f in range(len(V)-1):
                m = (V[f, :, 1] < .006) & (V[f+1, :, 1] < .006)
                if m.sum() > 3: esc.append(2000*np.median(np.linalg.norm((V[f+1]-V[f])[m][:, [0, 2]], axis=1)))
        d = np.degrees(2*np.arccos(np.clip(abs((Q6[1:]*Q6[:-1]).sum(-1)), 0, 1))); ac = abs(np.diff(d, axis=0)); j = int(ac.max(0).argmax()); D[k] = (Wm, P, X, C.pele(Wm, P, np.arange(0, len(C.V), 3)), ex); mn = min(C.pele(Wm, P, v)[..., 1].min() for v in ped.values())
        ar = k in ('pular', 'cair'); print(f"{n[:4]} {k:14s} {T[-1]:.2f}s escorrega {np.mean(esc) if esc and not ar else 0:4.1f} pior {max(esc) if esc and not ar else 0:5.1f}  tranco {ac.max():4.1f} {C.ordem[j]}@{int(ac[:, j].argmax())}  pe mais baixo {mn*1000:.1f}")
    for a, b in (('andar', 'andar'), ('correr', 'correr'), ('cair', 'cair'), ('parado_andar', 'andar'), ('andar', 'andar_parado'), ('andar', 'andar_correr'), ('andar_correr', 'correr'), ('correr', 'correr_andar'), ('correr_andar', 'andar'), ('parado_correr', 'correr'), ('correr', 'frear'), ('pular', 'cair'), ('cair', 'aterrissar')):
        A, B = D[a], D[b]; vel = lambda q, i, j: (q[1][j]-q[1][i])[cor]*60+np.array([0, 0, -(q[2][j]-q[2][i])*60]); e = np.linalg.norm(A[3][-1]-B[3][0], axis=1); print(f"   {a:>13s} -> {b:13s} emenda {e.max()*1000:5.1f} mm (corpo {np.linalg.norm(A[1][-1][cor]-B[1][0][cor], axis=1).max()*1000:.1f})  ritmo {np.linalg.norm(vel(A, -2, -1)-vel(B, 0, 1), axis=1).max():.2f} m/s {C.ordem[cor[int(np.linalg.norm(vel(A, -2, -1)-vel(B, 0, 1), axis=1).argmax())]]}")
if __name__ == '__main__': mede(sys.argv[1])
