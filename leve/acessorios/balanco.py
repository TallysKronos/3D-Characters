"""Ossos e balanco da capa. A capa ganha 7 fileiras de ossos e, para cada clipe do tamer (leve/animados/<tamer>_leve.glb), um clipe de mesmo nome e duracao.
O pano e simulado contra a malha real do corpo e contra o chao. Os clipes comecam e terminam no mesmo repouso; os trechos 'segura' repetem sem salto; levantar comeca onde dano_critico termina.
uso: python balanco.py tamer [saida.glb]   (refaz a capa do tamer; com saida, junta tamer + capa num arquivo so, para ver)"""
import hashlib, os
import json, struct, sys, os, math, numpy as np
RA = os.path.dirname(os.path.abspath(__file__)); NC, TJ = 7, (.93, .76, .59, .42, .24, .0); NJ = len(TJ)-1; FPS = 30; SUB = 3; un = lambda v: v/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
def abre(f): b = open(f, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; return json.loads(b[20:20+n]), bytearray(b[28+n:28+n+struct.unpack('<I', b[20+n:24+n])[0]])
def fecha(f, G, B):
    while len(B) % 4: B.append(0)
    G['buffers'] = [dict(byteLength=len(B))]; j = json.dumps(G, separators=(',', ':'), ensure_ascii=False).encode(); j += b' '*(-len(j) % 4); open(f, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28+len(j)+len(B))+struct.pack('<II', len(j), 0x4E4F534A)+j+struct.pack('<II', len(B), 0x004E4942)+bytes(B))
TI = {5126: 'f4', 5123: 'u2', 5121: 'u1', 5125: 'u4', 5122: 'i2'}; NN = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4, MAT4=16)
def le(G, B, i): a = G['accessors'][i]; v = G['bufferViews'][a['bufferView']]; t = np.dtype(TI[a['componentType']]); n = NN[a['type']]; o = v.get('byteOffset', 0)+a.get('byteOffset', 0); st = v.get('byteStride') or t.itemsize*n; r = np.ndarray((a['count'], n), t, bytes(B[o:o+st*a['count']]), 0, (st, t.itemsize)).copy(); return np.maximum(r/32767., -1) if a.get('normalized') and t.kind == 'i' else r
def poe(G, B, a, tipo, **k):
    while len(B) % 4: B.append(0)
    G['bufferViews'].append(dict(buffer=0, byteOffset=len(B), byteLength=a.nbytes)); B.extend(a.tobytes()); G['accessors'].append(dict(bufferView=len(G['bufferViews'])-1, componentType={'f': 5126, 'i': 5122, 'u': 5121}[a.dtype.kind], count=len(a), type=tipo, **k)); return len(G['accessors'])-1
def mat(q): x, y, z, w = np.moveaxis(np.asarray(q, float), -1, 0); return np.moveaxis(np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]]), (0, 1), (-2, -1))
def leva(a, b): v = np.cross(a, b); c = a@b; K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3)+K+K@K/max(1e-6, 1+c)       # menor giro que leva a em b
def quat(R): w = np.array([1+R[0, 0]+R[1, 1]+R[2, 2], 1+R[0, 0]-R[1, 1]-R[2, 2], 1-R[0, 0]+R[1, 1]-R[2, 2], 1-R[0, 0]-R[1, 1]+R[2, 2]]); i = int(w.argmax()); a, b, c = R[2, 1]-R[1, 2], R[0, 2]-R[2, 0], R[1, 0]-R[0, 1]; d, e, f = R[0, 1]+R[1, 0], R[0, 2]+R[2, 0], R[1, 2]+R[2, 1]; return un(np.array([(a, b, c, w[0]), (w[1], d, e, a), (d, w[2], f, b), (e, f, w[3], c)][i]))
class Tamer:                    # corpo animado: matrizes dos ossos e pontos da superficie, quadro a quadro
    def __init__(s, arq):
        G, B = s.G, s.B = abre(arq); N = G['nodes']; s.pai = {c: i for i, n in enumerate(N) for c in n.get('children', [])}; s.T = np.array([n.get('translation', (0, 0, 0)) for n in N], float); s.HB = {x['bone']: x['node'] for x in G['extensions']['VRM']['humanoid']['humanBones']}; s.ordem = []
        def anda(i): s.ordem.append(i); [anda(c) for c in N[i].get('children', [])]
        [anda(i) for i in range(len(N)) if i not in s.pai]; s.P0 = s.mundo({}, None)[1]; P, C, Q, D = [], [], [], []
        for n in N:
            if 'mesh' not in n or n.get('name') not in ('Corpo', 'Roupa'): continue
            jt = np.array(G['skins'][n['skin']]['joints'])
            for p in G['meshes'][n['mesh']]['primitives']: a = p['attributes']; V = le(G, B, a['POSITION']).astype(float); J = jt[le(G, B, a['JOINTS_0'])]; w = le(G, B, a['WEIGHTS_0']).astype(float); w /= w.sum(1, keepdims=True); F = le(G, B, p['indices']).reshape(-1, 3); P.append((V, J, w, F+sum(len(x[0]) for x in P)))
        s.V, s.J, s.W, s.F = (np.concatenate([x[i] for x in P]) for i in range(4)); t = s.V[s.F]; ar = np.linalg.norm(np.cross(t[:, 1]-t[:, 0], t[:, 2]-t[:, 0]), axis=1)/2
        for i, k in enumerate(np.clip(np.ceil(np.sqrt(ar)/.030), 1, 7).astype(int)):        # um ponto a cada ~2,4 cm
            for a in range(k):
                for b in range(k-a): C.append(i); Q.append(((a+1/3)/k, (b+1/3)/k))
        s.C, Q = np.array(C), np.array(Q); s.Q = np.c_[1-Q.sum(1), Q]; dono = s.J[np.arange(len(s.J)), s.W.argmax(1)][s.F[s.C, 0]]; NM = {i: k for k, i in s.HB.items()}; nm = [NM.get(i, N[i].get('name', '')) for i in dono]
        s.braco = np.array([any(k in x for k in ('Arm', 'Hand', 'Thumb', 'Index', 'Middle', 'Ring', 'Little')) for x in nm]); s.solta = np.array([x.lower().startswith('roupa_') for x in nm])
    def mundo(s, rot, H):
        R, P = np.zeros((len(s.T), 3, 3)), np.zeros((len(s.T), 3))
        for i in s.ordem: r = rot.get(i, np.eye(3)); t = H if H is not None and i == s.HB['hips'] else s.T[i]; p = s.pai.get(i); R[i], P[i] = (r, t) if p is None else (R[p]@r, P[p]+R[p]@t)
        return R, P
    def clipe(s, a):            # por quadro: (R, posicao) do peito, pontos e normais do corpo
        n = max(s.G['accessors'][q['input']]['count'] for q in a['samplers']); K = {}
        for c in a['channels']: q = a['samplers'][c['sampler']]; K[c['target']['node'], c['target']['path']] = le(s.G, s.B, q['output']) if c['target']['path'] != 'weights' else None
        o = []
        for f in range(n):
            g = lambda v: v[min(f, len(v)-1)]; R, P = s.mundo({i: mat(g(v)) for (i, c), v in K.items() if c == 'rotation'}, g(K[s.HB['hips'], 'translation']).astype(float)); V = np.zeros_like(s.V)
            for k in range(4): j = s.J[:, k]; V += s.W[:, k, None]*(np.einsum('nij,nj->ni', R[j], s.V-s.P0[j])+P[j])
            t = V[s.F]; nn = un(np.cross(t[:, 1]-t[:, 0], t[:, 2]-t[:, 0])); o.append((R[s.HB['chest']], P[s.HB['chest']], (t[s.C]*s.Q[..., None]).sum(1), nn[s.C], R[s.HB['hips']]))
        return o
def pesos(S, T):                # cada ponto segue 2 fileiras x 2 ossos; acima do ombro, so a raiz (osso 0)
    c = np.clip(S, 0, 1)*(NC-1); c0 = np.minimum(c.astype(int), NC-2); u = c-c0; x = np.interp(-T, [-t for t in TJ], np.arange(NJ+1)); k = np.minimum(x.astype(int), NJ-1); v = x-k; viz = np.where(v < .5, k-1, k+1); wv = np.abs(v-.5); wv = np.where((viz >= NJ), 0, wv); viz = np.clip(viz, -1, NJ-1); so = T >= TJ[0]; J, P = [], []
    for col, wc in ((c0, 1-u), (c0+1, u)):
        for lin, wl in ((k, 1-wv), (viz, wv)): J.append(np.where(so | (lin < 0), 0, 1+col*NJ+lin)); P.append(np.where(so, .25, wc*wl))
    return np.stack(J, -1), np.stack(P, -1)
class Pano3:                    # NC x (NJ+1) pontos de controle; tudo em metros, no espaco do modelo
    def __init__(s, X0):        # X0[c, l]: repouso no espaco do peito
        s.X0 = X0; s.L = np.linalg.norm(np.diff(X0, axis=1), axis=-1); s.H = np.linalg.norm(np.diff(X0, axis=0), axis=-1); s.H2 = np.linalg.norm(X0[2:]-X0[:-2], axis=-1); s.L2 = np.linalg.norm(X0[:, 2:]-X0[:, :-2], axis=-1); a, b = np.meshgrid(np.linspace(0, 1, 19), np.linspace(.04, 1, 17)); c = a.ravel()*(NC-1); l = b.ravel()*NJ; i = np.minimum(c.astype(int), NC-2); j = np.minimum(l.astype(int), NJ-1); u, v = c-i, l-j; M = np.zeros((len(c), NC, NJ+1)); r = np.arange(len(c))
        for x, wx in ((i, 1-u), (i+1, u)):
            for y, wy in ((j, 1-v), (j+1, v)): M[r, x, y] += wx*wy
        s.M = M.reshape(len(c), -1)
    def alvo(s, R, P):          # onde o pano ficaria pendurado: gira so com o rumo do peito; o que passa do chao se estende para tras
        fz = R@[0, 0, 1.]; g = math.atan2(fz[0], fz[2]); Y = np.array([[math.cos(g), 0, math.sin(g)], [0, 1, 0], [-math.sin(g), 0, math.cos(g)]]); top = s.X0[:, 0]@R.T+P; A = np.empty_like(s.X0); A[:, 0] = top; D = (s.X0-s.X0[:, :1])@Y.T
        for l in range(1, NJ+1):
            A[:, l] = top+D[:, l]; ant = A[:, l-1]; fora = un((s.X0[:, l]*[.35, 0, 0]+[0, 0, .12])@Y.T); q = A[:, l]; baixo = q[:, 1] < .012; d = q-ant; d[:, 1] = np.maximum(d[:, 1], .012-ant[:, 1]); h = d*[1, 0, 1]; falta = np.sqrt(np.maximum(0, s.L[:, l-1]**2-d[:, 1]**2)); A[:, l] = np.where(baixo[:, None], ant+d*[0, 1, 0]+fora*falta[:, None], q)
        return A
    def passo(s, x, v, q0, dt, ar=0.):
        R, P, BP, BN, Rh, braco = q0; A = s.alvo(R, P); topo = A[:, 0]; ac = (A-x)*[26, 5, 26]; ac[..., 1] -= 12; v = ar+(v+ac*dt-ar)*math.exp(-3.2*dt); y = x+v*dt; y[:, 0] = topo; at = Rh@[0, 0, 1.]; ok = BN@at > (np.where(braco, .25, -.15) if braco.dtype == bool else braco); Bp, Bn = BP[ok], BN[ok]; q = s.M@y.reshape(-1, 3); q4, B4 = q.astype('f4'), Bp.astype('f4'); d2 = (q4*q4).sum(1)[:, None]-2*q4@B4.T+(B4*B4).sum(1); n = d2.argmin(1); pp, pn = Bp[n], Bn[n]; perto = d2[np.arange(len(q)), n] < .15**2
        for it in range(7):
            for l in range(NJ): d = y[:, l+1]-y[:, l]; L = np.linalg.norm(d, axis=1); e = (d/np.maximum(L, 1e-6)[:, None])*(L-s.L[:, l])[:, None]; y[:, l] += e*(.5 if l else 0); y[:, l+1] -= e*(.5 if l else 1)
            d = y[1:]-y[:-1]; L = np.linalg.norm(d, axis=-1); al = np.clip(L, s.H*.86, s.H*1.03); e = d/np.maximum(L, 1e-6)[..., None]*(L-al)[..., None]*.5; e[:, 0] = 0
            for c in (0, 1): y[c:-1:2] += e[c::2]*.9; y[c+1::2] -= e[c::2]*.9
            for a, b, H, k in ((y[:-2], y[2:], s.H2, .90), (y[:, :-2], y[:, 2:], s.L2, .80)):     # nao dobra em sanfona
                d = b-a; L = np.linalg.norm(d, axis=-1); e = d/np.maximum(L, 1e-6)[..., None]*np.maximum(0, H*k-L)[..., None]*.22; a -= e; b += e
            q = s.M@y.reshape(-1, 3); f = np.where(perto, .024-((q-pp)*pn).sum(1), 0); f = np.clip(f, 0, .012); m = f > 0
            if m.any(): W = s.M[m]; g = W.sum(0); y += (W.T@(pn[m]*f[m][:, None])/np.maximum(g, .35)[:, None]).reshape(y.shape)*1.25
            if s.quina is not None:      # quina da borda: sai para cima ou para tras, o que for mais perto
                zb, yb = s.quina; a, b = yb+.022-y[..., 1], zb+.018-y[..., 2]; m = (a > 0) & (b > 0); y[..., 1] += np.where(m & (a <= b), np.minimum(a, .03), 0); y[..., 2] += np.where(m & (a > b), np.minimum(b, .03), 0)
            y[..., 1] = np.maximum(y[..., 1], .028); y[:, 0] = topo
        w = (y-x)/dt; w[..., 1] = np.minimum(w[..., 1], s.lanca); vm = np.linalg.norm(w, axis=-1, keepdims=True); return y, w*np.minimum(1, 4.5/np.maximum(vm, 1e-6))*np.where(y[..., 1:2] < .032, [.92, 1, .92], 1)
    lanca = np.inf; quina = None; degrau = staticmethod(lambda t: None)
    def roda(s, Q, x=None, v=None, espera=2., ar=lambda t: 0.):      # CACHE_PANO=pasta: so refaz o clipe que mudou
        c = os.environ.get('CACHE_PANO')
        if not c: return s.roda_(Q, x, v, espera, ar)
        h = hashlib.md5(open(__file__, encoding='utf8').read().split('def passo')[1].split('def ossos')[0].encode())
        for a in [s.X0, x, v, espera, s.lanca, *[z for q in Q for z in q], *[ar(f/FPS) for f in range(len(Q))], *[s.degrau(f/FPS) for f in range(len(Q))]]: h.update(np.ascontiguousarray(a, 'f8').tobytes() if a is not None else b'-')
        c = os.path.join(c, h.hexdigest()+'.npy')
        if not os.path.exists(c): np.save(c, s.roda_(Q, x, v, espera, ar))
        return np.load(c)
    def roda_(s, Q, x=None, v=None, espera=2., ar=lambda t: 0.):
        def entre(a, b, t): u, _, w = np.linalg.svd(a[0]*(1-t)+b[0]*t); return (u@w, a[1]*(1-t)+b[1]*t, a[2]*(1-t)+b[2]*t, un(a[3]*(1-t)+b[3]*t), b[4], b[5])
        dt = 1/FPS/SUB
        if x is None:
            x = s.X0@Q[0][0].T+Q[0][1]; v = x*0
            for _ in range(int(espera*FPS*SUB)): x, v = s.passo(x, v, Q[0], dt)
            v = v*0
        o = [x]
        for f, (a, b) in enumerate(zip(Q, Q[1:])):
            for k in range(SUB): s.quina = s.degrau((f+(k+1)/SUB)/FPS); x, v = s.passo(x, v, entre(a, b, (k+1)/SUB), dt, ar((f+(k+1)/SUB)/FPS))
            o.append(x)
        s.quina = None; return np.array(o)
    def ossos(s, X, Q):         # pontos -> giro local de cada osso, com o comprimento exato
        o = np.zeros((len(X), NC, NJ, 4)); d0 = un(np.diff(s.X0, axis=1))
        for f, x in enumerate(X):
            z = (x-Q[f][1])@Q[f][0]
            for c in range(NC):
                A = np.eye(3); p = s.X0[c, 0]
                for l in range(NJ): B = leva(A@d0[c, l], un(z[c, l+1]-p))@A; q = quat(A.T@B); o[f, c, l] = q if f == 0 or q@o[f-1, c, l] >= 0 else -q; p = p+B@d0[c, l]*s.L[c, l]; A = B
        return o
    def posa(s, q, R, P):       # matrizes dos ossos (raiz primeiro) para uma pose
        Rs, Ps = [R], [P]
        for c in range(NC):
            A, p = R, P+R@s.X0[c, 0]
            for l in range(NJ): A = A@mat(q[c, l]); Rs.append(A); Ps.append(p); p = p+A@(s.X0[c, l+1]-s.X0[c, l])
        return np.array(Rs), np.array(Ps)
suave = lambda t: t*t*(3-2*t)
def montaria(Q, clipe):     # soma ao corpo a superficie do soulmonster em volta do assento; tudo sobe 5 m, porque ali nao ha chao
    sys.path.insert(0, os.path.join(RA, '..', '..', 'mascotes')); import montaria as mo; m = mo.Monta(); T = m.T[np.isin(m.dono[m.T[:, 0]], ['braco_D', 'antebraco_D', 'tronco', 'dragD1'])]; V = m.visto(clipe, 0)[0][T]; A = np.linalg.norm(np.cross(V[:, 1]-V[:, 0], V[:, 2]-V[:, 0]), axis=1)/2; k = (np.abs(V.mean(1)) < 1.2).all(1); T, A = T[k], A[k]
    n = np.maximum(1, np.ceil(A/.0012)).astype(int); I = np.repeat(np.arange(len(T)), n); w = np.random.default_rng(1).random((len(I), 2)); w = np.where(w.sum(1, keepdims=True) > 1, 1-w, w); w = np.c_[1-w.sum(1), w]; o = []; sobe = np.array([0, 5., 0])
    for f, (R, P, B, N, H, b) in enumerate(Q):
        t = m.visto(clipe, f/FPS)[0][T]; nn = un(np.cross(t[:, 1]-t[:, 0], t[:, 2]-t[:, 0])); o.append((R, P+sobe, np.r_[B, (t[I]*w[..., None]).sum(1)]+sobe, np.r_[N, nn[I]], H, np.r_[np.where(b, .25, -.15), np.full(len(I), -2.)]))
    return o, m.an[clipe]['extras'].get('velocidade', 0)
def balanca(q, malhas, base, arq, fala=True):       # malhas: [(pontos, S, T)] do pano, base: superficie lisa, tudo na unidade do desenho
    t = Tamer(f'{RA}/../animados/{q}_leve.glb'); C0 = t.P0[t.HB['chest']]; conv = lambda p: np.stack([-p[..., 0], p[..., 2], p[..., 1]], -1)*.1; S, T = np.meshgrid(np.linspace(0, 1, NC), TJ, indexing='ij'); pn = Pano3(conv(base(S, T))-C0); an = {a['name']: a for a in t.G['animations']}; Q = {n: [(*f, t.braco) for f in t.clipe(a)] for n, a in an.items()}
    Q = {n: [(R, P, B, np.where(t.solta[:, None], un(R@[0, 0, 1.]*[1, 0, 1])*(1 if P[1] > C0[1]*.80 else -1), N), H, b) for R, P, B, N, H, b in v] for n, v in Q.items()}       # abas e caudas soltas so empurram a capa para tras, e so de pe
    X = {}; par = pn.roda(Q['captura'][:1])[0]
    on = np.linspace(0, 1, NC)[:, None]; al = np.linspace(0, 1, NJ+1)[None]; T4 = 2*math.pi/4; brisa = lambda t: np.stack([.10*np.sin(T4*t+3*on)*al, 0*al*on, (.16+.16*np.sin(2*T4*t-2.2*al+2.5*on))*al], -1)
    def ciclo(q, v, x, voltas):       # repete ate o pano entrar no ritmo e fecha a emenda ao longo da ultima volta
        F = len(q)-1; x = pn.roda((q[:-1]*voltas)+q[-1:], x.copy(), x*0, ar=v)[-F-1:]; k = np.linspace(0, 1, F+1)[:, None, None, None]; return x+(x[0]-x[-1])*(k-.5)
    X['espera'] = ciclo(Q['espera'], brisa, par, 2); X['andar'] = ciclo(Q['andar'], lambda t: np.array([0, 0, an['andar']['extras']['velocidade']*.9]), par, 5); par = X['espera'][0]
    X['escalar'] = ciclo(Q['escalar'], lambda t: 0., par, 3); e = ciclo(Q['escalar_parado'], lambda t: brisa(t*1.6)*.5, X['escalar'][0], 1); X['escalar_parado'] = e+(X['escalar'][0]-e[0]); av = np.gradient(np.array(an['rolar']['extras']['avanco']))*FPS
    X['cair'] = ciclo(Q['cair'], lambda t: np.stack([.5*np.sin(5*math.pi*t+3*on)*al, 0*al*on+3.9, (5.2+.8*np.sin(5*math.pi*t-2.2*al+2*on))*al+0*on], -1), par, 4)      # 5 pi = duas ondas por volta de 0,8 s
    for n, cl in (('montado', 'espera'), ('montado_andar', 'andar'), ('montado_correr', 'correr')):
        if n in Q: Qm, vel_ = montaria(Q[n], cl); X[n] = ciclo(Qm, (lambda t: brisa(t*4/2.4)*.6) if not vel_ else (lambda t, u=min(vel_*.9, 3.2): np.array([0, 0, u])), pn.roda(Qm[:1])[0], 2 if not vel_ else 5)-[0, 5., 0]
    for n in ('captura', 'evolucao', 'dano', 'dano_critico', 'levantar', 'rolar', 'subir_borda', 'pular', 'aterrissar', 'carinho_baixo', 'carinho_joelho', 'carinho_joelho_alto', 'carinho_medio', 'carinho_alto', 'carinho_gigante'):
        vento = lambda t: 0.
        if n == 'rolar': vento = lambda t: np.array([0, 0, .7*np.interp(t*FPS, np.arange(len(av)), av)])
        if n == 'pular': va = np.gradient(np.array(an[n]['extras']['altura']))*FPS; vento = lambda t: np.array([0, -.6*np.interp(t*FPS, np.arange(len(va)), va), 0])
        if n == 'subir_borda':
            eb = an[n]['extras']; pn.lanca = .5; rz = np.array(eb['raiz']); vr = np.gradient(rz, axis=0)*FPS; em = lambda c, t: np.interp(t*FPS, np.arange(len(c)), c); vento = lambda t: np.array([0, -.5*em(vr[:, 1], t), .7*em(vr[:, 0], t)]); pn.degrau = lambda t: (em(rz[:, 0], t)-eb['parede'], eb['borda']-em(rz[:, 1], t))
        ini = X['dano_critico'][-1] if n == 'levantar' else X['escalar_parado'][0] if n == 'subir_borda' else X['cair'][0] if n == 'aterrissar' else par; x = pn.roda(Q[n], ini.copy(), ini*0, ar=vento); pn.degrau = lambda t: None; pn.lanca = np.inf; F = len(x); sg = an[n].get('extras', {}).get('segura')
        if sg:
            a, b = (int(round(k*FPS)) for k in sg); b = min(b, F-1); dif = x[a]-x[b]
            for f in range(a, F): x[f] = x[f]+dif*(suave((f-a)/(b-a)) if f <= b else suave(max(0, 1-(f-b)/9)))
        if n != 'dano_critico':
            m = min(14, F//2)       # termina no repouso
            for f in range(F-m, F): k = suave((f-(F-m)+1)/m); x[f] = x[f]*(1-k)+(X['cair'][0] if n == 'pular' else par)*k
        X[n] = x
    QO = {n: pn.ossos(x, Q[n]) for n, x in X.items()}
    # ---- arquivo: raiz no peito, 7 fileiras de ossos e a malha com peso
    G, B = abre(arq); me = G['nodes'][0]; raiz = dict(name=me['name'], extras=me['extras'], children=[1]); prim = G['meshes'][0]['primitives'][0]; V = le(G, B, prim['attributes']['POSITION']); at = np.concatenate([conv(m[0]).reshape(-1, 3)-C0 for m in malhas]); st = np.concatenate([np.stack(np.broadcast_arrays(m[1], m[2]), -1).reshape(-1, 2) for m in malhas]); d = ((V[:, None]-at[None])**2).sum(-1); n = d.argmin(1); eh = d[np.arange(len(V)), n] < 4e-7; J, W = pesos(np.where(eh, st[n, 0], .5), np.where(eh, st[n, 1], 1.)); J = np.where(eh[:, None], J, 0); assert eh.sum() > 300, eh.sum()
    W = W.astype('f4'); W /= W.sum(1, keepdims=True); prim['attributes'].update(JOINTS_0=poe(G, B, J.astype('u1'), 'VEC4'), WEIGHTS_0=poe(G, B, W, 'VEC4')); no = [raiz, dict(name='Capa_raiz', children=[]), dict(name='Capa_malha', mesh=0, skin=0)]; raiz['children'].append(2); ids = [1]; ib = [np.eye(4)]
    for c in range(NC):
        for l in range(NJ): i = len(no); no.append(dict(name=f'Capa_{c+1}_{l}', translation=[float(k) for k in (pn.X0[c, l]-(pn.X0[c, l-1] if l else 0))])); no[1 if l == 0 else i-1].setdefault('children', []).append(i); ids.append(i); M = np.eye(4); M[3, :3] = -pn.X0[c, l]; ib.append(M)
    G['nodes'] = no; G['skins'] = [dict(joints=ids, skeleton=1, inverseBindMatrices=poe(G, B, np.array(ib, 'f4').reshape(-1, 16), 'MAT4'))]; G['animations'] = []
    for n, r in QO.items():
        x = (np.arange(len(r))/FPS).astype('f4'); e = poe(G, B, x, 'SCALAR', min=[0.], max=[float(x[-1])]); G['animations'].append(dict(name=n, extras=an[n].get('extras', {}), samplers=[dict(input=e, interpolation='LINEAR', output=poe(G, B, np.round(r[:, c, l]*32767).astype('<i2'), 'VEC4', normalized=True)) for c in range(NC) for l in range(NJ)], channels=[dict(sampler=k, target=dict(node=ids[k+1], path='rotation')) for k in range(NC*NJ)]))
    raiz['extras'].update(clipes='mesmos nomes e tempos dos clipes do tamer: toque juntos', molas=dict(correntes=[[f'Capa_{c+1}_{l}' for l in range(NJ)] for c in range(NC)], rigidez=.35, gravidade=.45, arrasto=.4, raio=.024)); fecha(arq, G, B)
    # ---- confere: o corpo aparece do lado de fora do pano?
    P = np.concatenate([conv(m[0])[a:b, c:d].reshape(-1, 3) for m in malhas[1:] for a, b, c, d in ((0, None, 0, None),)])-C0; g = malhas[1][0].shape; Jm, Wm = pesos(*(np.broadcast_to(k, g[:2]).ravel() for k in malhas[1][1:])); ix = np.arange(g[0]*g[1]).reshape(g[:2]); T3 = np.concatenate([np.stack([ix[:-1, :-1], ix[:-1, 1:], ix[1:, 1:]], -1).reshape(-1, 3), np.stack([ix[:-1, :-1], ix[1:, 1:], ix[1:, :-1]], -1).reshape(-1, 3)]); r0 = np.concatenate([[[0, 0, 0]], pn.X0[:, :NJ].reshape(-1, 3)]); res = {}
    def fura(pp, q):            # % dos pontos das costas e pernas que passam do pano, e quanto (cm)
        Bp, Bn, H = q[2], q[3], q[4]; ok = ~q[5] & (q[2][:, 1] < pp[-21:, 1].min()) & (Bn@(H@[0, 0, 1.]) > .3)
        if not ok.any(): return 0., 0.      # de cabeca para baixo nao ha costas abaixo da gola
        o, d = Bp[ok], -Bn[ok]; t = pp[T3]; ct = t.mean(1); raio = np.linalg.norm(t-ct[:, None], axis=-1).max(1)+.07; I, K = np.nonzero((o*o).sum(1)[:, None]-2*o@ct.T+(ct*ct).sum(1) < raio**2); t = t[K]; e1, e2 = t[:, 1]-t[:, 0], t[:, 2]-t[:, 0]; h = np.cross(d[I], e2); a = (e1*h).sum(-1); a = np.where(abs(a) < 1e-12, 1e-12, a); s_ = o[I]-t[:, 0]; u = (s_*h).sum(-1)/a; w = np.cross(s_, e1); v = (w*d[I]).sum(-1)/a; k = (w*e2).sum(-1)/a; m = (u >= 0) & (v >= 0) & (u+v <= 1) & (k > .001) & (k < .07); p = np.zeros(len(o)); np.maximum.at(p, I[m], k[m]); return (p > 0).mean()*100, p.max()*100
    for n, r in QO.items():
        a = []; b = []
        for f in range(0, len(r), 3): R, Pp = pn.posa(r[f], *Q[n][f][:2]); z = sum(Wm[:, k, None]*(np.einsum('nij,nj->ni', R[Jm[:, k]], P-r0[Jm[:, k]])+Pp[Jm[:, k]]) for k in range(4)); a.append((*fura(z, Q[n][f]), z[:, 1].min()*100)); b.append(fura(P@Q[n][f][0].T+Q[n][f][1], Q[n][f]))
        a, b = np.array(a), np.array(b); vel = np.linalg.norm(np.diff(X[n], axis=0), axis=-1).max()*FPS; res[n] = a[:, 0].max(); fala and print(f'{q:6} {n:13} fura: rigida ate {b[:, 0].max():4.1f}% {b[:, 1].max():3.1f} cm | com ossos ate {a[:, 0].max():4.1f}% {a[:, 1].max():3.1f} cm, media {a[:, 0].mean():.2f}% | ponto mais baixo {a[:, 2].min():.1f} cm | mais rapido {vel:.1f} m/s')
    return res
def junta(tam, capa, sai):      # tamer + capa num arquivo so, para ver
    G, B = abre(tam); g, b = abre(capa)
    while len(B) % 4: B.append(0)
    o = len(B); B.extend(b); n = {k: len(G.setdefault(k, [])) for k in ('nodes', 'meshes', 'skins', 'materials', 'textures', 'images', 'samplers', 'accessors', 'bufferViews')}; soma = lambda d, k, t: d.__setitem__(k, d[k]+n[t]) if k in d else None
    for v in g['bufferViews']: v['byteOffset'] = v.get('byteOffset', 0)+o
    for a in g['accessors']: soma(a, 'bufferView', 'bufferViews')
    for x in g['images']: soma(x, 'bufferView', 'bufferViews')
    for x in g['textures']: soma(x, 'source', 'images'); soma(x, 'sampler', 'samplers')
    for m in g['materials']: soma(m['pbrMetallicRoughness']['baseColorTexture'], 'index', 'textures'); m['pbrMetallicRoughness'].setdefault('baseColorFactor', [1, 1, 1, 1])
    for m in g['meshes']:
        for p in m['primitives']: p['attributes'] = {k: v+n['accessors'] for k, v in p['attributes'].items()}; soma(p, 'indices', 'accessors'); soma(p, 'material', 'materials')
    for s in g['skins']: s['joints'] = [j+n['nodes'] for j in s['joints']]; soma(s, 'skeleton', 'nodes'); soma(s, 'inverseBindMatrices', 'accessors')
    for x in g['nodes']: soma(x, 'mesh', 'meshes'); soma(x, 'skin', 'skins'); x.update(children=[c+n['nodes'] for c in x['children']]) if 'children' in x else None
    for a in g['animations']:
        d = next(x for x in G['animations'] if x['name'] == a['name']); k = len(d['samplers'])
        for s in a['samplers']: soma(s, 'input', 'accessors'); soma(s, 'output', 'accessors')
        for c in a['channels']: c['sampler'] += k; soma(c['target'], 'node', 'nodes')
        d['samplers'] += a['samplers']; d['channels'] += a['channels']
    for k in n: G[k] += g[k]
    G['extensionsUsed'] = sorted({*G.get('extensionsUsed', []), *g['extensionsUsed']}); c = next(x['node'] for x in G['extensions']['VRM']['humanoid']['humanBones'] if x['bone'] == 'chest'); G['nodes'][c].setdefault('children', []).append(n['nodes']); fecha(sai, G, B)
if __name__ == '__main__':
    import gerar; gerar.gera(sys.argv[1], 'capa'); len(sys.argv) > 2 and junta(f'{RA}/../animados/{sys.argv[1]}_leve.glb', f'{RA}/{sys.argv[1]}/capa_dobracula.glb', sys.argv[2])
