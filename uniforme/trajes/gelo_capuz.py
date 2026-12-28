"""O traje de gelo com o capuz erguido e os oculos de neve (terceiro quadro da prancha refs/gelo.jpg)."""
import gelo; from gelo import *
def traje(M, P): return gelo.traje(M, P, True)
def cabelo(M, m):
    """cabelo recolhido no capuz; a franja sai pela abertura e passa por baixo dos oculos"""
    k = Capuz(M); md = k.m; h, tp = so_cabelo(m); V = m['V'].copy(); W = list(m['W']); ps = np.arange(32)*360/32; A = np.array([[k.casca(v, a, -7.) for a in ps] for v in (0, .1, .2, .35, .5, .65, .8, .9, .99)]); X, F, _ = anel(A, tampa1=True); T = np.array([[X[f[0]], X[f[i]], X[f[i+1]]] for f in F for i in range(1, len(f)-1)]); c = md.h(0, 186, 626); a = V[h]-c; d = np.linalg.norm(a, axis=1); u = a/d[:, None]; el = raio(T, c, u); pe = raio(m['V'][m['T'][tp == 'pele']], c, u); pe = np.where(np.isfinite(pe), pe, 0)
    bo = np.array([k.beira(x) for x in ps]); q = norma(bo-c); ang = np.array([np.max(q@w) for w in u]); L = np.where(np.isfinite(el), np.maximum(el, pe+6), np.where(ang > .955, 74, pe+16)); y = M.D['sola']-V[h][:, 2]; ol = (abs(y-md.H(196)) < 24) & (u[:, 1] < .1); L = np.where(ol, np.minimum(L, pe+3), L); V[h] = c+u*np.minimum(d, L)[:, None]
    for i in h: W[i] = {'Head': 1.}
    return V, W
