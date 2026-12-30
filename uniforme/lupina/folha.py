"""Folha de quadros dos clipes, sem Blender: python folha.py tamer saida.png clipe:q,q,q@giro [clipe:...]   (quadros a 30/s; giro da camera em graus)"""
from clipes import *; import raster; from PIL import Image, ImageDraw
def cena(n):
    K_ = K(n); A = np.c_[K_.V, np.ones(len(K_.V))]; M = np.linalg.lstsq(A, K_.m['V'], rcond=None)[0]; print('ajuste px', abs(A@M-K_.m['V']).max().round(3)); return K_, M
def foto(K_, M, X, i, ang, alt=(-.1, 2.0), lar=1.6, e=190, rosto=None, sobe=0., raiz=(0, 0)):
    R, H, W, S, ex = X; G_, P_ = K_.mundo(R[i:i+1], H[i:i+1]); V0 = K_.V
    m = K_.m; V = V0.copy(); esc = np.linalg.norm(M[0, :3])
    Mi = np.linalg.inv(M[:3])
    for j, n in enumerate(K_.nomes):
        if W[i, j] > .01:
            for k, d in m['morfs'][n].items(): V[k] = V[k]+W[i, j]*(np.asarray(d)@Mi)
    if S:
        for b, s in S.items():
            j = K_.ix[b]; D = [k for k in range(K_.nj) if k == j or any_(K_, k, j)]; P_[0, D] = P_[0, j]+(P_[0, D]-P_[0, j])*s[i]; G_[0, D] = G_[0, D]*s[i]
    o = K_.V; K_.V = V; Q = K_.pele(G_, P_)[0]; K_.V = o; Q = Q+v3(0, raiz[1], -raiz[0]); Vp = np.c_[Q, np.ones(len(Q))]@M; N = K_.g_N if hasattr(K_, 'g_N') else m['N']
    Mr = np.einsum('nk,nkij->nij', K_.WE, (G_[0]@K_.Ra)[K_.JO]); n3 = m['N']@Mi; n3 = np.einsum('nij,nj->ni', Mr, n3)@M[:3]; n3 /= np.maximum(np.linalg.norm(n3, axis=1, keepdims=True), 1e-9)
    c = np.r_[0, (alt[0]+alt[1])/2, 0, 1]@M; return raster.render(dict(m, V=Vp, N=n3), m['tex'], ang, c[0], c[2], e/esc, int(lar*e), int((alt[1]-alt[0])*e), contorno=2.0, fundo=(214, 214, 220))
def any_(K_, k, j):
    while k >= 0:
        if k == j: return True
        k = K_.pi[k]
    return False
if __name__ == '__main__':
    n, sai = sys.argv[1:3]; K_, M = cena(n); L = []; ped = []
    for a in sys.argv[3:]: c, r = a.split(':'); q, g = (r.split('@')+['90'])[:2]; ped.append(('mid_'+c, [float(x) for x in q.split(',')], [float(x) for x in g.split(',')]))
    X, rel = assa(K_, {p[0] for p in ped}); print(*rel, sep='\n')
    for c, qs, gs in ped:
        for g in gs:
            I = [Image.fromarray(foto(K_, M, X[c], min(int(q*FPS/30), len(X[c][0])-1), g)) for q in qs]; o = Image.new('RGB', (sum(i.width for i in I), I[0].height)); x = 0
            for i, q in zip(I, qs): d = ImageDraw.Draw(i); d.line([(0, i.height-19), (i.width, i.height-19)], fill=(150, 150, 160)); d.text((4, 3), f'{c} {q:.0f}', fill=(0, 0, 0)); o.paste(i, (x, 0)); x += i.width
            L.append(o)
    o = Image.new('RGB', (max(i.width for i in L), sum(i.height for i in L)), (255, 255, 255)); y = 0
    for i in L: o.paste(i, (0, y)); y += i.height
    o.save(sai); print(o.size)
