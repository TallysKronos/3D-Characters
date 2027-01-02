"""Transforma um Soulmonster em escultura: le o modelo, poe na pose, tira triangulos demais e troca as cores por tons de pedra. Quem usa: a estatua, em marco.py."""
import glob, heapq, os, numpy as np
from PIL import Image
from criatura import Criatura, MASCOTES, un
def quem(nome):
    """aceita o nome sem o numero: 'najarcal_bebe' acha '146_najarcal_bebe'"""
    L = [os.path.basename(a)[:-4].replace('_vivo', '') for p in ('dex', '') for a in glob.glob(os.path.join(MASCOTES, p, '*.glb'))]; q = [x for x in L if x == nome] or [x for x in L if x.split('_', 1)[-1] == nome and x[0].isdigit()]
    if not q: raise FileNotFoundError(f'{nome}: nao ha modelo. Disponiveis: {" ".join(sorted(set(L)))}')
    return q[0]
def enxuga(V, T, U, alvo):
    """junta pontos vizinhos onde a forma menos muda, sem mexer nas emendas da textura. U = (triangulo, canto, 2)"""
    P, ix = np.unique(np.round(V, 5), axis=0, return_inverse=True); ix = ix.reshape(-1); F = ix[T]; ok = (F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2]); F, U = F[ok], U[ok]
    if len(F) <= alvo: return P, F, U
    n = np.cross(P[F[:, 1]]-P[F[:, 0]], P[F[:, 2]]-P[F[:, 0]]); ar = np.linalg.norm(n, axis=1); n = n/np.maximum(ar, 1e-12)[:, None]; pl = np.c_[n, -(n*P[F[:, 0]]).sum(1)]; K = pl[:, :, None]*pl[:, None, :]*ar[:, None, None]; Q = np.zeros((len(P), 4, 4)); [np.add.at(Q, F[:, k], K) for k in range(3)]
    E = np.sort(np.stack([F, np.roll(F, -1, 1)], 2), 2).reshape(-1, 2); dono = np.repeat(np.arange(len(F)), 3); o = np.lexsort((E[:, 1], E[:, 0])); E, dono = E[o], dono[o]; j = np.flatnonzero((E[1:] == E[:-1]).all(1)); viva = j[(n[dono[j]]*n[dono[j+1]]).sum(1) < .35]      # quina viva (beira de folha, orelha, vela) ganha dois planos que a seguram
    for w in (0, 1): a, b = E[viva].T; d = P[b]-P[a]; l = np.linalg.norm(d, axis=1); m = np.cross(d, n[dono[viva+w]]); m = m/np.maximum(np.linalg.norm(m, axis=1), 1e-12)[:, None]; g = np.c_[m, -(m*P[a]).sum(1)]; K = g[:, :, None]*g[:, None, :]*(l*l*4)[:, None, None]; np.add.at(Q, a, K); np.add.at(Q, b, K)
    fio = [set() for _ in P]; [(fio[a].add(b), fio[b].add(a)) for a, b in E[viva].tolist()]; anda = lambda a, b: not fio[a] or (len(fio[a]) == 2 and b in fio[a])                        # ponto de quina so anda pela propria quina
    F = F.tolist(); uv = [[tuple(np.round(c, 5)) for c in t] for t in U]; viz = [set() for _ in P]; [viz[a].add(i) for i, t in enumerate(F) for a in t]; vivo = len(F); H = []; ver = [0]*len(P); H4 = np.c_[P, np.ones(len(P))]
    def solto(a): return len({uv[i][F[i].index(a)] for i in viz[a]}) == 1
    def custo(a, b): return float(H4[b]@(Q[a]+Q[b])@H4[b])+1e-7*float(((P[a]-P[b])**2).sum())
    def poe(a): [heapq.heappush(H, (custo(a, b), a, b, ver[a], ver[b])) for b in {b for i in viz[a] for b in F[i]}-{a} if anda(a, b)]
    livre = [bool(viz[a]) and solto(a) for a in range(len(P))]; [poe(a) for a in range(len(P)) if livre[a]]
    g = np.arange(len(P)); FA = np.array(F)                                                         # pedaco solto, comprido e chato (fita, pena, pano) ja tem poucos pontos: fica inteiro
    while True:
        m = g[FA].min(1); h = g.copy(); [np.minimum.at(h, FA[:, k], m) for k in range(3)]; h = h[h]
        if (h == g).all(): break
        g = h
    for r in np.unique(g[FA[:, 0]]):
        i = np.flatnonzero(g == r); q = P[i]-P[i].mean(0); q = np.ptp(q@np.linalg.svd(q, full_matrices=False)[2].T, axis=0) if len(i) > 3 else np.ones(3)
        if (g[FA[:, 0]] == r).sum() <= 240 and q[2] < .8*q[1] and q[1] > .06: [livre.__setitem__(x, False) for x in i]
    while vivo > alvo and H:
        _, a, b, va, vb = heapq.heappop(H)
        if ver[a] != va or ver[b] != vb or not livre[a] or not anda(a, b): continue
        ta = viz[a]; com = [i for i in ta if b in F[i]]; na = {x for i in ta for x in F[i]}-{a}
        if len(com) != 2 or len(na) != len(ta) or len(na & ({x for i in viz[b] for x in F[i]}-{b})) != 2: continue      # beira ou no: fica
        ub = {uv[i][F[i].index(b)] for i in com}
        if len(ub) != 1: continue
        ruim = False
        for i in ta:
            if i in com: continue
            t = F[i]; p = [P[x] for x in t]; q = [P[b] if x == a else P[x] for x in t]; n0 = np.cross(p[1]-p[0], p[2]-p[0]); n1 = np.cross(q[1]-q[0], q[2]-q[0])
            if n0@n1 < .35*np.sqrt((n0@n0)*(n1@n1)): ruim = True; break
        if ruim: continue
        ub = ub.pop()
        for i in com: [viz[x].discard(i) for x in F[i]]; F[i] = None; vivo -= 1
        for i in list(viz[a]): k = F[i].index(a); F[i][k] = b; uv[i][k] = ub; viz[b].add(i)
        for x in fio[a]: fio[x].discard(a); x != b and (fio[x].add(b), fio[b].add(x))
        fio[a].clear(); viz[a].clear(); Q[b] += Q[a]; livre[a] = False; ver[a] += 1; ver[b] += 1; livre[b] = bool(viz[b]) and livre[b]; livre[b] and poe(b)
        for x in {x for i in viz[b] for x in F[i]}-{b}:
            if livre[x] and anda(x, b): heapq.heappush(H, (custo(x, b), x, b, ver[x], ver[b]))
    k = [i for i, t in enumerate(F) if t]; F = np.array([F[i] for i in k]); U = np.array([uv[i] for i in k], float); u, j = np.unique(F, return_inverse=True); return P[u], j.reshape(-1, 3), U
def escultura(nome, pose=None, alvo=6000):
    """devolve (V, T, U, imagem), com o pe em z = 0 e o meio do apoio na origem. pose = (clipe, tempo de 0 a 1)"""
    c = Criatura(quem(nome)); V = c.dobra(c.pose(*pose)) if pose else c.V; U = np.array(c.m['TU'], float); U[:, :, 1] = 1-U[:, :, 1]; V, T, U = enxuga(V, c.T, U, alvo); z = V[:, 2]; pe = V[z < z.min()+.16*np.ptp(z)]; m = (pe.max(0)+pe.min(0))/2; return V-[m[0], m[1], z.min()], T, U, c.tex[0]
def tons(im, U):
    """onde cortar claro, medio e escuro: meio fixo, meio pelo que este bicho tem de fato"""
    h, w = im.shape[:2]; p = np.vstack([U.mean(1), *[U[:, k]*.6+U.mean(1)*.4 for k in range(3)]]).clip(0, .999); a = im[(p[:, 1]*h).astype(int), (p[:, 0]*w).astype(int)]@[.30, .59, .11]/255; return np.maximum.accumulate((np.percentile(a, (12, 36, 62))+np.array((.20, .42, .68)))/2)
def pedra(im, tam, cor, corte=(.20, .42, .68)):
    """a pintura da criatura em quatro tons da mesma pedra: as marcas ficam, a cor nao"""
    a = np.asarray(Image.fromarray(im).resize(tam, Image.LANCZOS), float)@[.30, .59, .11]/255; c = np.array([int(cor[i:i+2], 16) for i in (1, 3, 5)], float); t = np.stack([c*[.60, .56, .68], c*[.76, .72, .82], c*[.90, .87, .92], c+(255-c)*.25]); return Image.fromarray(t[np.digitize(a, corte)].clip(0, 255).astype(np.uint8))
