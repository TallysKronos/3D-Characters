"""Previa com textura, sem Blender: python mascotes/foto.py saida.png nome[,nome] [L=300] [poses=1]   -> frente, 3/4, perfil, costas (e um quadro de cada animacao)"""
import importlib, os, sys
import numpy as np
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQUI, AQUI + '/dex']
def desenha(m, X, giro, L, esc, meio, inclina=.10):
    """Projecao ortografica com profundidade e textura sem filtro."""
    T, U, F = m.tex, m.dados['U'], m.dados['F']; a = np.radians(giro); x = X[:, 0] * np.cos(a) - X[:, 2] * np.sin(a); z = X[:, 0] * np.sin(a) + X[:, 2] * np.cos(a); y = X[:, 1] - z * inclina; z = z + X[:, 1] * inclina
    P = np.c_[L / 2 + x * esc, L / 2 - (y - meio) * esc]; im = np.full((L, L, 3), (92, 98, 112), np.uint8); Z = np.full((L, L), -1e9)
    for f in F:
        p = P[f]; e1, e2 = p[1] - p[0], p[2] - p[0]; ar = e1[0] * e2[1] - e1[1] * e2[0]
        if ar >= -1e-9: continue
        x0, y0 = np.maximum(0, np.floor(p.min(0))).astype(int); x1, y1 = np.minimum(L, np.ceil(p.max(0)) + 1).astype(int)
        if x0 >= x1 or y0 >= y1: continue
        gx, gy = np.meshgrid(np.arange(x0, x1) + .5 - p[0, 0], np.arange(y0, y1) + .5 - p[0, 1]); b = (gx * e2[1] - gy * e2[0]) / ar; c = (e1[0] * gy - e1[1] * gx) / ar; d = (b >= 0) & (c >= 0) & (b + c <= 1)
        zz = z[f[0]] * (1 - b - c) + z[f[1]] * b + z[f[2]] * c; d &= zz > Z[y0:y1, x0:x1]
        if not d.any(): continue
        uv = (U[f[0]] * (1 - b - c)[..., None] + U[f[1]] * b[..., None] + U[f[2]] * c[..., None]) * m.atlas; i = np.clip(uv.astype(int), 0, m.atlas - 1); im[y0:y1, x0:x1][d] = T[i[..., 1], i[..., 0]][d]; Z[y0:y1, x0:x1][d] = zz[d]
    return im
def folha(nome, L=300, poses=False, pose=None):
    m = importlib.import_module(nome).m; m.prepara(); P = m.dados['P']; P0 = m.pose_pontos({} if not pose else next(a[2] for a in m.anims if a[0] == pose)[0]); lo, hi = P0.min(0), P0.max(0); R = max(hi[1] - lo[1], 2 * abs(P0[:, [0, 2]]).max()) * 1.08; mm = (lo[1] + hi[1]) / 2
    q = [desenha(m, P0, g, L, L / R, mm) for g in (0, -35, -90, 180)]
    if poses:
        for n, t, ps in m.anims:
            for k in {'espera': (0,), 'andar': (.25,), 'ataque': (.3, .5), 'dano': (.2,), 'vitoria': (.25,), 'queda': (.4, 1)}[n]: X = m.pose_pontos(ps[round(k * (len(ps) - 1))]); q.append(desenha(m, X, -35, L, L / R / 1.25, R * .5))
    return np.concatenate(q, 1)
if __name__ == '__main__':
    s, ns, *o = sys.argv[1:]; op = dict(x.split('=') for x in o); f = [folha(n, int(op.get('L', 300)), op.get('poses') == '1', op.get('pose')) for n in ns.split(',')]; Image.fromarray(np.concatenate(f, 0)).save(s)
