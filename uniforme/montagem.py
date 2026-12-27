"""Junta as pecas: costura vertices iguais do mesmo grupo, normais suaves, triangulos e encaixe das UVs nos dois atlas."""
import numpy as np
from base import *
TAM = dict(cabeca=2048, uniforme=1024); MATS = ['cabeca', 'uniforme']
CORM = {0: (1., .93, .88), 1: (.80, .95, .84)}
def encaixa(ps, tam, dens=1.):
    """prateleiras: cada area de textura inteira, com folga; devolve posicoes ou None"""
    folga = 5; R = []
    for p in ps: a = np.vstack(p.U); mn = a.min(0); R.append((p, mn, np.ceil((a.max(0)-mn)*p.dens*dens).astype(int)+2*folga))
    R.sort(key=lambda t: -t[2][1]); x = y = h = 0; pos = {}
    for p, mn, (w, a) in R:
        gira = False
        if w > tam: return None
        if x+w > tam: x = 0; y += h; h = 0
        if y+a > tam: return None
        pos[id(p)] = (mn, x+folga, y+folga); x += w; h = max(h, a)
    return pos
def monta(pecas):
    m = dict(pecas=pecas); pos = {}; esc = {}
    for mt in MATS:
        ps = [p for p in pecas if p.mat == mt and p.uvde is None]
        for p in ps:                                    # deita as areas mais altas que largas
            a = np.vstack(p.U); d = a.max(0)-a.min(0); p.gir = bool(d[1] > d[0]*1.02)
            if p.gir: p.U = [u[:, ::-1] for u in p.U]
        lo, hi = .2, 4.
        for _ in range(22):
            k = (lo+hi)/2; r = encaixa(ps, TAM[mt], k)
            if r: lo = k; pos[mt] = r; esc[mt] = k
            else: hi = k
    m['dens'] = esc; V, W, chave = [], [], {}; T, TU, TM, TP, FO = [], [], [], [], []; mor = {}; dup = []
    for ip, p in enumerate(pecas):
        mp = []; q = p.uvde or p; mn, x, y = pos[p.mat][id(q)]; k = q.dens*esc[p.mat]; t = TAM[p.mat]
        if p.uvde is not None and q.gir: p.U = [u[:, ::-1] for u in p.U]
        for i, v in enumerate(p.V):
            c = (p.grupo,)+tuple(np.round(v, 2)); j = chave.get(c)
            if j is None: j = chave[c] = len(V); V.append(v); W.append([p.W[i]])
            else: W[j].append(p.W[i])
            mp.append(j)
            for n, d in p.D.items():
                if abs(d[i]).max() > 1e-4: mor.setdefault(n, {})[j] = d[i]
        faces = list(zip(p.F, p.U)); faces += [(f[::-1], u[::-1]) for f, u in faces] if p.dupla else []
        if p.dupla:                                      # verso com vertices proprios, para as normais nao se anularem
            vs = {}; nv = np.zeros_like(p.V)
            for f, q in zip(p.F, normais_faces(p.V, p.F)): nv[f] += q
            nv = norma(nv)*.12                           # folga: com as duas faces no mesmo lugar, o contorno aparece por cima
            for i, v in enumerate(p.V): vs[mp[i]] = len(V); V.append(v-nv[i]); W.append([p.W[i]])
            nf = len(p.F); inv = {mp[i]: vs[mp[i]] for i in range(len(p.V))}
        for kf, (f, u) in enumerate(faces):
            uv = (u-mn)*k+[x, y]; uv = np.stack([uv[:, 0]/t, 1-uv[:, 1]/t], 1); f = [mp[i] for i in f]; f = [inv[i] for i in f] if p.dupla and kf >= nf else f
            for a, b in zip(range(1, len(f)-1), range(2, len(f))):
                tr = [f[0], f[a], f[b]]
                if len(set(tr)) == 3 and np.linalg.norm(np.cross(V[tr[1]]-V[tr[0]], V[tr[2]]-V[tr[0]])) > 1e-4: T.append(tr); TU.append(uv[[0, a, b]]); TM.append(MATS.index(p.mat)); TP.append(ip)
    V = np.array(V); T = np.array(T); N = np.zeros_like(V); fn = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]); 
    for k in range(3):                                   # peso pelo angulo do canto: normal nao depende de como o quad foi cortado
        a, b = V[T[:, (k+1) % 3]]-V[T[:, k]], V[T[:, (k+2) % 3]]-V[T[:, k]]; an = np.arccos(np.clip((norma(a)*norma(b)).sum(1), -1, 1)); np.add.at(N, T[:, k], norma(fn)*an[:, None])
    C = np.ones(len(V)); sem = ('branco', 'iris', 'boca', 'dentes', 'lingua', 'tinta', 'sobr', 'forro', 'lente', 'mancha')
    for t, ip in zip(T, TP):
        if pecas[ip].tipo in sem: C[t] = 0
    for ip, p in enumerate(pecas):
        for i in getattr(p, 'semC', []): C[chave[(p.grupo,)+tuple(np.round(p.V[i], 2))]] = 0
    m.update(V=V, T=T, TU=np.array(TU), TM=np.array(TM), TP=np.array(TP), N=norma(N), C=C, W=[mistura(*[(1/len(w), x) for x in w]) for w in W], morfs=mor, CORM=CORM); return m
