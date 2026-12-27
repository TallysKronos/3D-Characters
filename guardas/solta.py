"""Tecido e cabelo soltos dos guardas: todas as colunas de ossos da capa simuladas juntas (vizinhas se seguram), rabo de cavalo e brincos. Pontos com massa, comprimento fixo, forma de repouso, vento, chao, parede e o corpo como capsulas medidas na malha."""
import numpy as np, vrm
from animar import q2m, m2q, liso, un
from anima_fantasias import raiz_de, amacia, VENTO
NOMES_CAP = [(l+'UpperArm', l+'LowerArm') for l in ('Left', 'Right')]+[(l+'LowerArm', l+'Hand') for l in ('Left', 'Right')]+[(l+'UpperLeg', l+'LowerLeg') for l in ('Left', 'Right')]+[(l+'LowerLeg', l+'Foot') for l in ('Left', 'Right')]+[('Hips', 'Chest'), ('Chest', 'Neck')]+[(l+'Coat'+q+'1', l+'Coat'+q+'2') for l in ('Left', 'Right') for q in ('Back', 'Side')]
FORCA = dict(capa=(.085, .55, .030), rabo=(.060, .35, .035), brinco=(.02, 1., .06))      # volta para a forma, gravidade, arrasto
RAPIDO = ('rolar', 'dano_critico', 'levantar', 'subir_borda')      # o corpo inteiro vira depressa: alisar demais atrasaria o pano para dentro do chao
def base2(d, l):
    d = d/np.linalg.norm(d, axis=1, keepdims=True); l = l-d*(d*l).sum(1, keepdims=True); l = l/np.maximum(np.linalg.norm(l, axis=1, keepdims=True), 1e-6); return np.stack([d, l, np.cross(d, l)], 2)
class Solta:
    def __init__(s, C):
        s.C = C; cad = C.m['cad']; s.N = []; pai = []; s.elo = []; s.tipo = []; s.linha = []
        for c in cad:
            for k, b in enumerate(c['ossos']+[None]): s.N.append(C.A[b] if b else vrm.EIX@np.asarray(c['fim'])*vrm.K); pai.append(len(s.N)-2 if k else -1); s.elo.append(b); s.tipo.append(c['tipo']); s.linha.append(k)
        s.X0 = np.array(s.N); s.pai = np.array(pai); s.tipo = np.array(s.tipo); s.k = np.array(s.linha); s.anc = [('Head' if t != 'capa' else 'Chest') for t in s.tipo]; s.ja = np.array([C.ix[a] for a in s.anc]); s.Pa = np.array([C.A[a] for a in s.anc]); s.L = np.where(s.pai >= 0, np.linalg.norm(s.X0-s.X0[s.pai], axis=1), 0); s.kmax = s.k.max(); s.f = np.array([FORCA[t] for t in s.tipo]); s.fun = np.array([min(1, k/3) for k in s.k])
        # vizinhas da capa: mesma altura, colunas lado a lado
        o = sorted([(c['ang'], i) for i, c in enumerate(cad) if c['tipo'] == 'capa']); ini = {}; q = 0
        for i, c in enumerate(cad): ini[i] = q; q += len(c['ossos'])+1
        s.viz = []
        for (_, a), (_, b) in zip(o, o[1:]+o[:1]):
            for k in range(1, min(len(cad[a]['ossos']), len(cad[b]['ossos']))+1): s.viz.append((ini[a]+k, ini[b]+k))
        rb = [i for i, c in enumerate(cad) if c['tipo'] == 'rabo']
        for a, b in zip(rb, rb[1:]):
            for k in range(1, len(cad[a]['ossos'])+1): s.viz.append((ini[a]+k, ini[b]+k))
        s.lat = {}
        for (_, h), (_, a), (_, b) in zip(o[-1:]+o[:-1], o, o[1:]+o[:1]):
            n = len(cad[a]['ossos'])
            for k in range(1, n+1): p = [ini[z]+k for z in (h, a, b) if k <= len(cad[z]['ossos'])]; s.lat[ini[a]+k] = (p[0], p[-1]) if len(p) > 1 else None
        s.viz = np.array(s.viz).reshape(-1, 2); s.vd = np.linalg.norm(s.X0[s.viz[:, 0]]-s.X0[s.viz[:, 1]], axis=1)
        # capsulas do corpo; quem ja encosta em repouso so nao pode entrar mais
        V, d = C.V, C.dono; s.cap = []; R = []
        for a, b in NOMES_CAP: k = np.nonzero(np.isin(d, [C.ix[a]]+([C.ix['Spine']] if a == 'Hips' else [])))[0]; A, D = C.A[a], C.A[b]-C.A[a]; t = np.clip((V[k]-A)@D/(D@D), 0, 1); r = float(np.quantile(np.linalg.norm(V[k]-A-t[:, None]*D, axis=1), .90 if 'Arm' in a or 'Coat' in a else .70 if a != 'Chest' else .5)); s.cap.append((C.ix[a], C.ix[b])); R.append(r)
        s.cap = np.array(s.cap); R = np.array(R); s.R = np.zeros((len(s.X0), len(R)))
        for j, (a, b) in enumerate(NOMES_CAP): A, D = C.A[a], C.A[b]-C.A[a]; t = np.clip((s.X0-A)@D/(D@D), 0, 1); q = np.linalg.norm(s.X0-A-t[:, None]*D, axis=1); m = np.where(s.tipo == 'rabo', .045, .016); s.R[:, j] = np.minimum(R[j]+m, np.maximum(q*.98, R[j]*.9 if 'Arm' in a else 0)*1.)
        s.R[s.tipo == 'brinco'] = 0; s.R[s.k == 0] = 0; s.solto = s.k > 0
        s.Rb = {}
    def forma(s, W, P):
        """alvo de repouso: preso ao peito em cima, cada vez mais so no rumo (sem a inclinacao) embaixo"""
        Rj = W[s.ja]; f = Rj[:, :, 2].copy(); f[:, 1] = 0; n = np.linalg.norm(f, axis=1, keepdims=True); f = np.where(n > .25, f/np.maximum(n, 1e-6), [0, 0, 1.]); Y = np.stack([np.stack([f[:, 2], 0*f[:, 0], -f[:, 0]], 1), np.tile([0, 1., 0], (len(f), 1)), f], 2); O = np.zeros_like(s.X0); O[:] = 0; ra = P[s.ja]+np.einsum('nij,nj->ni', Rj, s.X0-s.Pa)
        # raiz de cada cadeia acompanha o osso; os outros penduram a partir dela
        X = ra.copy(); a = (s.fun*.75)[:, None, None]; M = Rj*(1-a)+Y*a
        for k in range(1, s.kmax+1):
            i = np.nonzero(s.k == k)[0]; X[i] = X[s.pai[i]]+np.einsum('nij,nj->ni', M[i], s.X0[i]-s.X0[s.pai[i]])
        return X
    def passo(s, x, v, W, P, vento, h, chao, par, bo):
        al = s.forma(W, P); a = np.zeros_like(x); a[:, 1] = -9.8*s.f[:, 1]*.35; y = x+(x-v)*(1-s.f[:, 2:3])+(a+vento*s.fun[:, None])*h*h; y += (al-y)*s.f[:, 0:1]*(1.35-.6*s.fun[:, None]); fx = ~s.solto; y[fx] = al[fx]
        A = P[s.cap[:, 0]]; D = P[s.cap[:, 1]]-A; DD = (D*D).sum(1)
        for _ in range(3):
            if len(s.viz): i, j = s.viz.T; d = y[j]-y[i]; n = np.linalg.norm(d, axis=1); e = np.where(n > s.vd*1.18, n-s.vd*1.18, np.where(n < s.vd*.55, n-s.vd*.55, 0)); q = d/np.maximum(n, 1e-6)[:, None]*e[:, None]*.4; np.add.at(y, i, q); np.add.at(y, j, -q)
            t = np.clip(((y[:, None]-A)*D).sum(-1)/DD, 0, 1); q = y[:, None]-A-t[..., None]*D; n = np.linalg.norm(q, axis=-1); e = np.maximum(s.R-n, 0); y += (q/np.maximum(n, 1e-5)[..., None]*e[..., None]).sum(1)*.8
            if chao: y[:, 1] = np.maximum(y[:, 1], .012)
            if par is not None: m = y[:, 1] < bo-.01; y[m, 2] = np.maximum(y[m, 2], -par+.012)
            y[fx] = al[fx]
            for k in range(1, s.kmax+1):
                i = np.nonzero(s.k == k)[0]; b = y[s.pai[i]]; d = y[i]-b; u = d/np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); r = al[i]-al[s.pai[i]]; r /= np.maximum(np.linalg.norm(r, axis=1, keepdims=True), 1e-6); c = (u*r).sum(1, keepdims=True); u = np.where(c < .1, u+r*(.1-c)*1.2, u); u /= np.maximum(np.linalg.norm(u, axis=1, keepdims=True), 1e-6)
                if chao:                                 # elo que furaria o chao deita nele, no rumo em que ja ia
                    L = s.L[i]; m = np.clip((.016-b[:, 1])/np.maximum(L, 1e-6), -1, .98); f = (u[:, 1] < m) & (L > 1e-6)
                    if f.any(): z = u[f].copy(); z[:, 1] = 0; w = r[f].copy(); w[:, 1] = 0; w += [0, 0, .02]; n = np.linalg.norm(z, axis=1, keepdims=True); z = z+w*np.maximum(.35-n, 0); z /= np.maximum(np.linalg.norm(z, axis=1, keepdims=True), 1e-6); z *= np.sqrt(1-m[f]**2)[:, None]; z[:, 1] = m[f]; u[f] = z
                y[i] = b+u*s.L[i][:, None]
        return y, x
    def clipe(s, nome, T, Q, H, ex):
        C = s.C; F = len(T); dt = T[1]-T[0]; rep = bool(ex.get('repete')); W, P = C.mundo(q2m(Q), H); rz = raiz_de(ex, F); P = P+rz[:, None]; vz = dict(VENTO, walk=.9).get(nome, 0.); vento = np.array([0, 0, vz*(4.2 if nome == 'correr' else 2.4)]); vento = np.array([0, 14., 0]) if nome == 'cair' else vento; chao = not ex.get('assento') and 'parede' not in ex; par, bo = ex.get('parede'), ex.get('borda', 9.); sub = 4; N = F-1 if rep else F; pulo = rz[-1]-rz[0]; out = np.zeros((F, len(s.X0), 3)); x = s.forma(W[0], P[0]); v = x.copy()
        for _ in range(160): x, v = s.passo(x, v, W[0], P[0], vento*0 if not rep else vento, dt/sub, chao, par, bo)
        if not rep: v = x.copy()
        for volta in range(4 if rep else 1):
            if volta: x = x-pulo; v = v-pulo
            for f in range(N):
                out[f] = x; g = min(f+1, F-1)
                for q in range(sub): u = (q+1)/sub; x, v = s.passo(x, v, W[f]*(1-u)+W[g]*u, P[f]*(1-u)+P[g]*u, vento, dt/sub, chao, par, bo)
        if rep: out[-1] = out[0]+pulo
        # volta para o osso de ancoragem, alisa no tempo e vira giro local
        Rj = W[:, s.ja]; loc = np.einsum('fnji,fnj->fni', Rj, out-P[:, s.ja]); k = np.arange(-4, 5); w = np.exp(-.5*(k/1.1)**2); w /= w.sum()
        if rep: y = sum(a*loc[(np.arange(F)+i) % (F-1)] for i, a in zip(k, w))
        else: e = np.concatenate([np.repeat(loc[:1], 4, 0), loc, np.repeat(loc[-1:], 4, 0)]); y = sum(a*e[4+i:4+i+F] for i, a in zip(k, w))
        pai = {}; mud = {}
        for i, b in enumerate(s.elo):
            if b is None: continue
            f = i+1; sg = s.X0[f]-s.X0[i]; Rp = pai.get(s.pai[i], np.tile(np.eye(3), (F, 1, 1))) if s.pai[i] >= 0 else np.tile(np.eye(3), (F, 1, 1)); d = np.einsum('fji,fj->fi', Rp, y[:, f]-y[:, i]); R = np.array([vrm.menor(sg, a) for a in d])
            if s.lat.get(f):                             # torcao: o pano olha para as colunas vizinhas, senao vira de fio e fura o chao e o corpo
                a, b_ = s.lat[f]; l0 = s.X0[b_]-s.X0[a]; l1 = np.einsum('fji,fj->fi', Rp, y[:, b_]-y[:, a]); m = np.linalg.norm(l1, axis=1, keepdims=True); l1 = l1/np.maximum(m, 1e-6)+.30*np.einsum('fij,j->fi', R, l0/np.linalg.norm(l0)); R = base2(d, l1)@base2(sg[None], l0[None])[0].T
            pai[i] = Rp@R; q = amacia(np.array([m2q(a) for a in R]), rep, 32. if nome == 'rolar' else 24. if nome in RAPIDO else 9.); mud[C.ix[b]] = q
        return mud
