"""Passe de fluidez em lote: leva para os modelos prontos o que o Veuprumo ensinou, sem remodelar nem repintar. Rode de dentro de mascotes/:
    python ferramentas/passe.py <pasta de saida> <modelo> ...        (nome do glb sem extensao)
Le so o glb. Por clipe: 1) tira a freada em cada pose; 2) espalha o movimento em cadeia (atraso por osso); 3) no andar, quadril e tronco reagem as patas;
4) pes seguem o caminho original, presos no apoio, com dois ossos; o corpo cede em vez de a perna esticar; 5) nada entra mais no chao do que ja entrava.
Duracoes, nomes e quadro do golpe nao mudam. O clipe que sair pior nas medidas fica como era. Os modelos de dex/ nao sao tocados."""
import json, os, re, struct, sys, glob
from concurrent.futures import ProcessPoolExecutor
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np
M = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); FPS = 30
LACO = ('espera', 'andar', 'vitoria', 'trote', 'correr', 'captura'); FORA = ('carinho',)
def acha(n): return next(p for p in (os.path.join(M, 'dex', n + '.glb'), os.path.join(M, n + '.glb'), os.path.join(M, 'dex', n + '_vivo.glb')) if os.path.exists(p))
def le(p):
    b = open(p, 'rb').read(); k = struct.unpack('<I', b[12:16])[0]; g = json.loads(b[20:20 + k]); B = b[28 + k:]; T = {5126: '<f4', 5123: '<u2', 5125: '<u4', 5121: 'u1'}; C = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4, MAT4=16)
    def A(i):
        a = g['accessors'][i]; v = g['bufferViews'][a['bufferView']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); d = np.dtype(T[a['componentType']]); c = C[a['type']]; s = v.get('byteStride') or d.itemsize * c
        return np.lib.stride_tricks.as_strided(np.frombuffer(B, 'u1', offset=o)[:s * (a['count'] - 1) + d.itemsize * c], (a['count'], d.itemsize * c), (s if a['count'] > 1 else d.itemsize * c, 1)).copy().view(d).reshape(a['count'], c)
    return g, B, A
qm = lambda a, b: np.stack([a[..., 3] * b[..., 0] + a[..., 0] * b[..., 3] + a[..., 1] * b[..., 2] - a[..., 2] * b[..., 1], a[..., 3] * b[..., 1] - a[..., 0] * b[..., 2] + a[..., 1] * b[..., 3] + a[..., 2] * b[..., 0], a[..., 3] * b[..., 2] + a[..., 0] * b[..., 1] - a[..., 1] * b[..., 0] + a[..., 2] * b[..., 3], a[..., 3] * b[..., 3] - (a[..., :3] * b[..., :3]).sum(-1)], -1)
qi = lambda a: a * np.array([-1, -1, -1, 1.]); un = lambda v: v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-12)
def gv(q, v): u = q[..., :3]; t = 2 * np.cross(u, v); return v + q[..., 3:] * t + np.cross(u, t)
def eixo(e, a): a = np.asarray(a, float)[..., None] / 2; return np.concatenate([np.broadcast_to(e, a.shape[:-1] + (3,)) * np.sin(a), np.cos(a)], -1)
def entre(a, b): a, b = un(a), un(b); return un(np.concatenate([np.cross(a, b), 1 + (a * b).sum(-1, keepdims=True)], -1))
def liga(q): return q * np.where(np.r_[1, np.cumprod(np.where((q[1:] * q[:-1]).sum(-1) < 0, -1., 1.))][:, None] < 0, -1, 1)
def amostra(T, V, t): i = np.clip(np.searchsorted(T, t, 'right') - 1, 0, max(len(T) - 2, 0)); j = np.minimum(i + 1, len(T) - 1); u = np.clip((t - T[i]) / np.maximum(T[j] - T[i], 1e-9), 0, 1)[:, None]; return V[i] * (1 - u) + V[j] * u
def macia(K, V, t):
    """Curva que atravessa as poses de passagem e so para onde inverte (Fritsch-Carlson)."""
    if len(K) < 3: return amostra(K, V, t)
    h = np.diff(K)[:, None]; d = np.diff(V, axis=0) / h; m = np.zeros_like(V); a, b = d[:-1], d[1:]; w1, w2 = 2 * h[1:] + h[:-1], h[1:] + 2 * h[:-1]
    with np.errstate(all='ignore'): m[1:-1] = np.where(a * b > 0, (w1 + w2) / (w1 / a + w2 / b), 0)
    i = np.clip(np.searchsorted(K, t, 'right') - 1, 0, len(K) - 2); H = h[i]; u = ((t - K[i])[:, None]) / H; return V[i] * (1 + 2 * u) * (1 - u) ** 2 + m[i] * H * u * (1 - u) ** 2 + V[i + 1] * u * u * (3 - 2 * u) + m[i + 1] * H * u * u * (u - 1)
def semfreio(q, t):
    """Poses = onde o osso para; refaz o caminho entre elas sem parar no meio."""
    v = np.r_[0, np.linalg.norm(np.diff(q, axis=0), axis=1)]; pico = v.max()
    if pico < 1e-4: return q
    v[0] = v[1]; k = [0] + [i for i in range(2, len(v) - 2) if v[i] <= v[i - 1] and v[i] <= v[i + 1] and v[i] < .30 * max(v[max(0, i - 7):i + 8].max(), 1e-9)] + [len(v) - 1]
    d = np.diff(q, axis=0); vira = [i for i in range(1, len(q) - 1) if (d[i - 1] * d[i]).sum() < 0 and max(v[i], v[i + 1]) > .12 * pico]; k = sorted({*k, *vira}); lim = min(.10, .22 * np.linalg.norm(q - q[0], axis=1).max())
    for _ in range(20):                         # nenhuma pose some: onde fugir demais do original, entra mais uma chave
        n = macia(t[k], q[k], t); e = np.linalg.norm(n - q, axis=1); i = int(e.argmax())
        if e[i] <= lim or i in k: break
        k = sorted({*k, i})
    return n
def atraso(n, prof, golpe):
    """Quadros a 30/s. Raiz sai antes; pontas chegam depois. Braco nao atrasa: o quadro do golpe e dele."""
    b = re.sub(r'_[ED]$', '', n); i = int((re.findall(r'\d+$', b) or ['1'])[0])
    if b in ('quadril', 'raiz'): return -1.1
    if re.match(r'(cintura|lombo|barriga)', b): return -.6
    if re.match(r'(tronco|peito)', b): return -.3
    if b.startswith('pesc'): return .5 + .3 * i
    if b == 'cabeca': return 1.2
    if b.startswith('queixo') or re.match(r'(braco|antebraco|mao|coxa|canela|pe|pata|dedo|pa)$', b): return 0.
    if b.startswith('asa'): return .5 * (i - 1)
    return min(1.4 + .8 * i, 4.2)
class Corpo:
    mao_max = .07                               # acima disso a mao nao e pata
    def __init__(s, p):
        s.g, s.B, s.A = le(p); g, A = s.g, s.A; s.J = g['skins'][0]['joints']; s.nome = {i: x.get('name', '') for i, x in enumerate(g['nodes'])}; s.id = {n: i for i, n in s.nome.items()}; s.pai = {f: i for i, x in enumerate(g['nodes']) for f in x.get('children', [])}
        s.ordem = []; [s._desce(i) for i in s.J if s.pai.get(i) not in s.J]
        a = g['meshes'][0]['primitives'][0]['attributes']; P = A(a['POSITION']).astype(float); D = A(a['JOINTS_0'])[np.arange(len(P)), A(a['WEIGHTS_0']).argmax(1)]; ib = A(g['skins'][0]['inverseBindMatrices']).reshape(-1, 4, 4); s.H = float(np.ptp(P[:, 1])); s.nuvem = {}
        for j, i in enumerate(s.J):
            k = np.flatnonzero(D == j)
            if len(k): L = (np.c_[P[k], np.ones(len(k))] @ ib[j])[:, :3]; d = np.random.default_rng(1).normal(size=(40, 3)); s.nuvem[i] = L[np.unique((L @ d.T).argmax(0))]
    def _desce(s, i): s.ordem.append(i); [s._desce(f) for f in s.g['nodes'][i].get('children', []) if f in s.J]
    def clipe(s, a, t):
        Q, X = {}, {}
        for i in s.J: x = s.g['nodes'][i]; Q[i] = np.repeat(np.array(x.get('rotation', (0, 0, 0, 1)), float)[None], len(t), 0); X[i] = np.repeat(np.array(x.get('translation', (0, 0, 0)), float)[None], len(t), 0)
        for c in a['channels']:
            m = a['samplers'][c['sampler']]; i, w = c['target']['node'], c['target']['path']
            if i not in Q or w == 'scale': continue
            T, V = s.A(m['input'])[:, 0].astype(float), s.A(m['output']).astype(float)
            if w == 'rotation': Q[i] = un(amostra(T, liga(V), t))
            else: X[i] = amostra(T, V, t)
        return Q, X
    def mundo(s, Q, X):
        R, P = {}, {}
        for i in s.ordem:
            p = s.pai.get(i)
            if p in R: R[i] = qm(R[p], Q[i]); P[i] = P[p] + gv(R[p], X[i])
            else: R[i], P[i] = Q[i], X[i]
        return R, P
    def fundo(s, R, P): return np.min([(gv(R[i][:, None], L[None]) + P[i][:, None])[..., 1].min(1) for i, L in s.nuvem.items()], 0)
    def pernas(s):
        r = []
        for n, i in s.id.items():
            if i in s.J and re.match(r'(pe|mao)_[ED]$', n):
                b = s.pai.get(i); a = s.pai.get(b)
                if a in s.J and b in s.J: r.append((a, b, i))
        return r
def move(q, t, d, laco):
    """Atrasa d quadros; fora dos lacos o atraso some nas pontas, para emendar igual."""
    T = t[-1]
    if abs(d) < .01: return q
    if laco: q = np.r_[q[:-1] * np.sign((q[0] * q[-1]).sum() or 1), q[:-1], q[:1]] if (q[0] * q[-1]).sum() > 0 else np.r_[-q[:-1], q[:-1], q[-1:]]; return un(amostra(np.r_[t[:-1] - T, t], q, t - d / FPS)) if d > 0 else un(amostra(t, q[len(t) - 1:], np.mod(t - d / FPS, T)))
    r = np.clip(np.minimum(t, T - t) / (.18 * T + 1e-9), 0, 1); return un(amostra(t, q, np.clip(t - d / FPS * r * r * (3 - 2 * r), 0, T)))
def apoio(y, t): return y < y.min() + .012
def medidas(s, Q, X, t, solos, a_solo=True):
    R, P = s.mundo(Q, X); v = sum(np.linalg.norm(np.diff(Q[i], axis=0), axis=1) for i in s.J); pq = v.max() + 1e-9; m = v[3:-3]; par = float((m < .12 * pq).mean()) if len(m) else 0
    tr = max(np.degrees(2 * np.linalg.norm(np.diff(Q[i], 2, axis=0), axis=1)).max() for i in s.J); de = 0.
    for i in solos:
        for a, b in blocos(apoio(P[i][:, 1] / s.H, t)) if a_solo else (): z = P[i][a:b][:, [0, 2]]; de = max(de, float(np.ptp(z, 0).max()))
    qual = max(s.J, key=lambda i: np.linalg.norm(np.diff(Q[i], 2, axis=0), axis=1).max()); return dict(qual=s.nome[qual], quadro=int(np.linalg.norm(np.diff(Q[qual], 2, axis=0), axis=1).argmax()), parado=par, tranco=float(tr), deriva=100 * de / s.H, fundo=float(s.fundo(R, P).min()))
def blocos(ok): e = np.flatnonzero(np.diff(np.r_[0, ok.astype(int), 0])); return [(a, b) for a, b in zip(e[::2], e[1::2]) if b - a > 3]
def passo(p, u, w, H, lado):
    """Pe que patinava pelo chao: vira passo. Fica plantado, levanta, cruza o trecho rapido e planta."""
    q = p[u:w][:, [0, 2]].copy(); y = p[u:w, 1].copy(); v = np.r_[0, np.linalg.norm(np.diff(q, axis=0), axis=1)]; i = 0; N = len(q); L = []
    anda = v > max(.18 * v.max(), .0015 * H); e = np.flatnonzero(np.diff(np.r_[0, anda.astype(int), 0])); L = [[a, b] for a, b in zip(e[::2], e[1::2])]; J = []
    for a, b in L:
        if J and a - J[-1][1] < 4: J[-1][1] = b
        else: J.append([a, b])
    ant = q[0]; fim = 0; novo = np.empty_like(q); alto = np.zeros(N)
    for k, (a, b) in enumerate(J):
        prox = J[k + 1][0] if k + 1 < len(J) else N; alvo = q[min(b, N - 1):prox].mean(0) if prox < N and b < N - 1 else q[-1]
        if np.linalg.norm(alvo - ant) < .015 * H: continue
        a = max(fim, a - 1 + 2 * lado); b = min(max(a + 7, b + 2 * lado), N - 1 if w < len(p) or True else N)
        if b - a < 4: continue
        novo[fim:a] = ant; z = np.linspace(0, 1, b - a + 1)[:-1]; m = z * z * (3 - 2 * z); novo[a:b] = ant + (alvo - ant) * m[:, None]; alto[a:b] = np.sin(np.pi * z) ** 2 * min(.055 * H, .35 * np.linalg.norm(alvo - ant)); ant = alvo; fim = b
    novo[fim:] = ant; p[u:w, 0], p[u:w, 2] = novo[:, 0], novo[:, 1]; p[u:w, 1] = y + alto
def trata(s, a):
    """Tres tentativas: completa; com o pe mais macio; e so a cadeia, sem mexer nas poses."""
    for nv in range(3):
        z = _trata(s, a, nv)
        if not z[-1]: break
    return z
def _trata(s, a, nv):
    n = a['name']; T = max(float(s.A(m['input'])[-1, 0]) for m in a['samplers']); N = max(2, round(T * FPS)); t = np.linspace(0, T, N + 1); laco = n in LACO; Q0, X0 = s.clipe(a, t); R0, P0 = s.mundo(Q0, X0); Q, X = {}, {i: v.copy() for i, v in X0.items()}; prof = {}
    raiz = s.ordem[0]; L = [l for l in s.pernas()]; esp = next((x for x in s.g['animations'] if x['name'] == 'espera'), a); Re, Pe = s.mundo(*s.clipe(esp, np.zeros(1))); L = [l for l in L if Pe[l[2]][0, 1] < (.40 if s.nome[l[2]].startswith('pe_') else s.mao_max) * s.H and np.linalg.norm(X0[l[1]][0]) > .02 * s.H]
    for i in s.J:
        q = Q0[i] = liga(Q0[i]); q = q if laco or nv == 2 else un(semfreio(q, t)); Q[i] = liga(move(q, t, -1.1 if i == raiz else atraso(s.nome[i], 0, n), laco))
    if not laco: X[raiz] = semfreio(X0[raiz] / s.H, t) * s.H
    pes = [l[2] for l in L]; tras = [l for l in L if s.nome[l[2]].startswith('pe_')]; c = s.id.get('tronco') or s.id.get('peito')
    if n == 'andar' and len(tras) == 2:       # o corpo nasce das patas: quadril vai com a perna da frente, tronco responde ao contrario
        e, d = sorted((l[2] for l in tras), key=lambda i: -Pe[i][0, 0]); dz = P0[e][:, 2] - P0[d][:, 2]; dz = dz / (np.abs(dz).max() + 1e-9); dy = P0[e][:, 1] - P0[d][:, 1]; dy = dy / (np.abs(dy).max() + 1e-9); f = min(1., np.abs(P0[e][:, 2] - P0[d][:, 2]).max() / (.18 * s.H))
        gira = qm(eixo((0, 1, 0), np.radians(-5 * f) * dz), eixo((0, 0, 1), np.radians(-2.6 * f) * dy)); Q[raiz] = qm(gira, Q[raiz])
        if c in Q: Q[c] = qm(eixo((0, 1, 0), np.radians(9 * f) * dz), qm(eixo((0, 0, 1), np.radians(3.6 * f) * dy), Q[c])); Q[c] = move(Q[c], t, .8, True)
        if 'cabeca' in s.id: h = s.id['cabeca']; Q[h] = qm(eixo((0, 1, 0), np.radians(-4 * f) * move(np.c_[dz, dz * 0, dz * 0, dz * 0 + 1], t, 1.2, True)[:, 0]), Q[h])
    solos = {}; alvo = {}
    for a_, b_, i in L:
        p = P0[i].copy(); ok = apoio(p[:, 1] / s.H, t); solos[i] = ok if n != 'andar' else ok & False
        if n != 'andar':
            for u, w in blocos(ok):
                if np.ptp(p[u:w][:, [0, 2]], 0).max() < .06 * s.H:              # apoio que escorregava: vira um ponto so
                    m = p[u:w].mean(0) if u and w < len(p) else p[0] if not u else p[-1]; p[u:w, 0] = m[0]; p[u:w, 2] = m[2]
                elif n != 'queda': passo(p, u, w, s.H, lado=s.nome[i].endswith('_D'))
        if nv:
            k = np.hanning(9)[1:-1]; k /= k.sum(); g_ = np.apply_along_axis(lambda c: np.convolve(np.pad(c, 3, 'wrap' if laco else 'edge'), k, 'valid'), 0, p); y = np.clip((g_[:, 1:2] - p[:, 1].min()) / (.03 * s.H), 0, 1) if n != 'andar' else 0; p = p * (1 - y) + g_ * y
        alvo[i] = p
    for volta in range(3):
        R, P = s.mundo(Q, X); falta = np.zeros(len(t))
        for a_, b_, i in L:
            la, lb = np.linalg.norm(X[b_][0]), np.linalg.norm(X[i][0]); v = alvo[i] - P[a_]; d = np.linalg.norm(v, axis=1); mx = np.maximum(.995 * (la + lb), 0); passa = np.maximum(0, d - np.maximum(mx, np.linalg.norm(P0[i] - P0[a_], axis=1))); falta = np.maximum(falta, passa)
        if falta.max() < 1e-4: break
        X[raiz][:, 1] -= falta * 1.02
    R, P = s.mundo(Q, X); erro = 0.
    for a_, b_, i in L:
        qa, qb = R[a_], R[b_]; h, j, f = P[a_], P[b_], P[i]; la, lb = np.linalg.norm(X[b_][0]), np.linalg.norm(X[i][0]); d = np.clip(np.linalg.norm(alvo[i] - h, axis=1), abs(la - lb) * 1.01, (la + lb) * .9995)
        u, w = un(j - h), un(f - j); cr = np.cross(gv(qa, X[b_]), gv(qb, X[i])); loc = gv(qi(qa), cr); g_ = loc[np.linalg.norm(loc, axis=1).argmax()]; loc = un((loc * np.sign((loc * g_).sum(1, keepdims=True))).sum(0)); ref = gv(qa, np.broadcast_to(loc, qa[:, :3].shape)); ref = un(ref - u * (ref * u).sum(1, keepdims=True)); ex = np.cross(u, w); ex = un(ex * np.sign((ex * ref).sum(1, keepdims=True)) + .06 * ref); at = np.arctan2((np.cross(u, w) * ex).sum(1), (u * w).sum(1)); quer = np.arccos(np.clip((d * d - la * la - lb * lb) / (2 * la * lb), -1, 1)); quer = np.where(at < 0, -quer, quer)
        qb = qm(eixo(ex, quer - at), qb); f = j + gv(qb, X[i]); r = entre(f - h, alvo[i] - h); qa = qm(r, qa); qb = qm(r, qb); pp = R[s.pai[a_]]; Q[a_] = un(qm(qi(pp), qa)); Q[b_] = un(qm(qi(qa), qb)); Q[i] = un(qm(qi(qb), R0[i] if nv < 1 else un(np.apply_along_axis(lambda c: np.convolve(np.pad(c, 2, 'edge'), [.1, .2, .4, .2, .1], 'valid'), 0, liga(R0[i])))))
    R, P = s.mundo(Q, X); f0, f1 = s.fundo(R0, P0), s.fundo(R, P); sobe = np.maximum(0, np.minimum(f0, 0.) - .004 * s.H - f1); 
    if sobe.max() > 0: k = np.hanning(7); k /= k.sum(); w = np.array([sobe[max(0, i - 3):i + 4].max() for i in range(len(sobe))]); X[raiz][:, 1] += np.convolve(np.pad(w, 3, 'edge'), k, 'valid')
    s.bruto = Q, X; m0, m1 = medidas(s, Q0, X0, t, solos, n != 'andar'), medidas(s, Q, X, t, solos, n != 'andar'); ruim = m1['tranco'] > max(1.6 * m0['tranco'], m0['tranco'] + 12) or m1['deriva'] > m0['deriva'] + 1.5 or m1['fundo'] < min(m0['fundo'], 0) - .02 * s.H
    return n, t, ((Q0, X0) if ruim else (Q, X)), m0, m1, ruim
def grava(s, C, p):
    g = json.loads(json.dumps(s.g)); B = bytearray(s.B[:g['buffers'][0]['byteLength']])
    def novo(v, tipo, lim=False):
        while len(B) % 4: B.append(0)
        v = np.asarray(v, '<f4'); g['bufferViews'].append(dict(buffer=0, byteOffset=len(B), byteLength=v.nbytes)); B.extend(v.tobytes()); a = dict(bufferView=len(g['bufferViews']) - 1, componentType=5126, count=len(v), type=tipo)
        if lim: a['min'], a['max'] = [float(v.min())], [float(v.max())]
        g['accessors'].append(a); return len(g['accessors']) - 1
    for a in g['animations']:
        if a['name'] not in C: continue
        t, Q, X = C[a['name']]; ti = novo(t, 'SCALAR', True); a['samplers'], a['channels'] = [], []; r = s.ordem[0]
        for i, w, v, k in [*((i, 'rotation', liga(Q[i]), 'VEC4') for i in s.J), *((i, 'translation', X[i], 'VEC3') for i in s.J if i == r or np.ptp(X[i], 0).max() > 1e-5)]: a['samplers'].append(dict(input=ti, output=novo(v, k), interpolation='LINEAR')); a['channels'].append(dict(sampler=len(a['samplers']) - 1, target=dict(node=i, path=w)))
    while len(B) % 4: B.append(0)
    g['buffers'][0]['byteLength'] = len(B); j = json.dumps(g, separators=(',', ':'), ensure_ascii=False).encode(); j += b' ' * (-len(j) % 4); open(p, 'wb').write(struct.pack('<4sII', b'glTF', 2, 28 + len(j) + len(B)) + struct.pack('<I4s', len(j), b'JSON') + j + struct.pack('<I4s', len(B), b'BIN\0') + B)
def um(z):
    n, saida = z
    try:
        s = Corpo(acha(n)); C, L = {}, []
        for a in s.g['animations']:
            if a['name'] in FORA: continue
            k, t, (Q, X), m0, m1, ruim = trata(s, a); C[k] = (t, Q, X); L.append((k, m0, m1, ruim))
        grava(s, C, os.path.join(saida, n.removesuffix('_vivo') + '_passe.glb')); return n, L, len(s.pernas())
    except Exception as e: return n, repr(e), 0
def elenco():
    import csv; L = [l.split(';')[0] for l in open(os.path.join(M, 'tecnicas', 'relatorio.csv'), encoding='utf-8-sig')]; r = []
    for n in L:
        try: r.append(os.path.basename(acha(n if os.path.exists(os.path.join(M, 'dex', n + '.glb')) and not os.path.exists(os.path.join(M, 'dex', n + '_vivo.glb')) else n + '_vivo' if os.path.exists(os.path.join(M, 'dex', n + '_vivo.glb')) else n))[:-4])
        except StopIteration: pass
    return r
if __name__ == '__main__':
    saida = sys.argv[1]; os.makedirs(saida, exist_ok=True); L_ = elenco() if sys.argv[2:] == ['tudo'] else sys.argv[2:]; R = []
    with ProcessPoolExecutor(4) as ex:
        for z in ex.map(um, [(n, saida) for n in L_], chunksize=4): R.append(z)
    json.dump(R, open(os.path.join(saida, 'relatorio.json'), 'w'), default=float); bons = [z for z in R if not isinstance(z[1], str)]
    if len(L_) < 13:
        for n, L, p in bons: print(f'== {n} ({p} pernas)'); [print(f"  {k:9} parado {a['parado']:.2f}>{b['parado']:.2f}  tranco {a['tranco']:5.1f}>{b['tranco']:5.1f}  deriva {a['deriva']:4.1f}>{b['deriva']:4.1f}  fundo {a['fundo']:+.3f}>{b['fundo']:+.3f}{'  FICOU O ANTIGO ' + b['qual'] + '@' + str(b['quadro']) if r else ''}") for k, a, b, r in L]
    print(len(R), 'modelos;', 'falharam', [(z[0], z[1][:60]) for z in R if isinstance(z[1], str)][:8])
    for k in ('espera', 'andar', 'ataque', 'dano', 'vitoria', 'queda', 'natural', 'reacao'):
        X = [c for z in bons for c in z[1] if c[0] == k]
        if X: f = lambda i, m: np.mean([c[1 if c[3] and i == 2 else i][m] for c in X]); print(f"{k:8} {len(X):4} clipes | melhorados {sum(not c[3] for c in X):4} | parado {100 * f(1, 'parado'):4.0f}% > {100 * f(2, 'parado'):3.0f}% | tranco {f(1, 'tranco'):5.1f} > {f(2, 'tranco'):5.1f} | pe patina {f(1, 'deriva'):5.1f}% > {f(2, 'deriva'):4.1f}%")
    ruins = [(z[0], c[0], c[2]['qual']) for z in bons for c in z[1] if c[3]]; print('ficaram como eram:', len(ruins), 'clipes em', len({x[0] for x in ruins}), 'modelos', ruins[:10])
