"""Clipes de luta (luta.py) com o tamer vestido e armado, para conferir: python anima_luta.py nome familia saida.glb [so=clipe ...] [so_monta]
Nao muda animados/. A espada fica na mao direita e o escudo no antebraco esquerdo; nos clipes arco_* entram o arco (o fio estica) e a flecha."""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import sys, json, struct, pickle, contextlib, numpy as np, vrm, animar as A
AQ = vrm.AQ; EN = json.load(open(f'{AQ}/armas/saida/encaixe.json')); FMAX = .62
def presas(nome, T, ex): u = 20*np.ones(len(T)); return dict(Left=u, Right=u)     # maos e armas no lugar exato: so o cotovelo se ajusta
def poses(n, fps=60):
    t = f'{AQ}/_dados/T_{n}_luta.vrm'; sai = t.replace('.vrm', '.glb'); vrm.constroi(n, True)[0].grava(t); s = open(f'{AQ}/../leve/animar.py', encoding='utf8').read(); lo = open(f'{AQ}/locomocao.py', encoding='utf8').read(); lo = lo[lo.index('def rumo('):lo.index('def macia(')]
    c = '# ---------- escrita: trilhas'; i, f = s.index('# -- escalar e rolar'), s.index("sen = pele(*resolve(s1)[:2]); print('LEAN'"); assert s.count('FPS = 30') == 1
    cab = f'ENC = {EN[n]!r}; EIXO = np.array({np.asarray(vrm.EIX).tolist()!r}, float); PUXA = {PUXA[n]}; RAPIDO = {bool(os.environ.get("RAPIDO"))}\n'; s = (s[:i]+cab+lo+open(f'{AQ}/luta.py', encoding='utf8').read()+'\n'+s[s.index(c):f]).replace('FPS = 30', f'FPS = {fps}')
    av = sys.argv; sys.argv = ['animar.py', t, sai]
    with open(f'{AQ}/_dados/{n}_luta.txt', 'w', encoding='utf8') as g, contextlib.redirect_stdout(g): exec(compile(s, 'leve/animar.py+luta', 'exec'), dict(__name__='motor', __file__=os.path.abspath(f'{AQ}/../leve/animar.py')))
    sys.argv = av; I = vrm.constroi(n)[1]; d = open(sai, 'rb').read(); L = struct.unpack('<I', d[12:16])[0]; G = json.loads(d[20:20+L]); B = d[28+L:]; nj = len(I['ordem']); o = {}
    def le(i): a = G['accessors'][i]; v = G['bufferViews'][a['bufferView']]; return np.frombuffer(B, '<f4', a['count']*dict(SCALAR=1, VEC3=3, VEC4=4)[a['type']], v['byteOffset']).reshape(a['count'], -1).astype(float)
    for a in G['animations']:
        T = max((le(x['input'])[:, 0] for x in a['samplers']), key=len); R = np.tile([0., 0, 0, 1], (len(T), nj, 1)); H = W = None
        for c in a['channels']:
            x = a['samplers'][c['sampler']]; v = le(x['output']); p = c['target']['path']
            if p == 'rotation': R[:, c['target']['node']] = v if len(v) == len(T) else v[:1]
            elif p == 'translation': H = np.repeat(v, len(T), 0) if len(v) == 1 else v
            else: W = v.reshape(len(T), -1)
        o[a['name']] = (T, R, H, W, a.get('extras', {}))
    pickle.dump(o, open(f'{AQ}/_dados/{n}_luta_poses.pkl', 'wb')); return o
PUXA = dict(masculino=.545, feminino=.52, robusto=.545)
VIZ = dict(guarda_entrar=(None, 'guarda'), guarda_sair=('guarda', None), golpe_1=('guarda', 'guarda'), golpe_2=(('golpe_1', 'encadeia'), 'guarda'), golpe_3=(('golpe_2', 'encadeia'), 'guarda'), defesa_entrar=('guarda', 'defesa'), defesa_impacto=('defesa', 'defesa'), defesa_sair=('defesa', 'guarda'), arco_entrar=(None, 'arco_guarda'), arco_sair=('arco_guarda', None), arco_puxar=('arco_guarda', 'arco_mirar'), arco_soltar=('arco_mirar', 'arco_guarda'))
def costura(o, ordem, espera, m=14):
    """casaco, cabelo, bolsa e cotovelos comecam e acabam exatamente no clipe vizinho; a diferenca some em m quadros"""
    solto = [j for j, b in enumerate(ordem) if not any(p in b for p in ('Leg', 'Foot', 'Toes', 'Hips', 'Root', 'Eye'))]
    for c, (a, b) in VIZ.items():
        if c not in o: continue
        T, Q, H, W, ex = o[c]; Q = Q.copy(); F = len(T); k = min(m, F//2); lad = []
        for ponta, v in ((0, a), (1, b)):
            if v is None: alvo = espera
            elif isinstance(v, tuple):
                if v[0] not in o: continue
                x = o[v[0]]; alvo = x[1][int(round(x[4][v[1]]*(len(x[0])-1)/x[0][-1]))]
            elif v in o: alvo = o[v][1][0]
            else: continue
            lad.append((ponta, alvo))
        for ponta, alvo in lad:
            for j in solto:
                k0 = F-1 if ponta else 0; d = A.q2m(alvo[j])@A.q2m(Q[k0, j]).T
                if abs(d-np.eye(3)).max() < 1e-5: continue
                dq = A.m2q(d); dq = dq if dq[3] >= 0 else -dq
                for i in range(k): u = i/k; w = 1-u*u*(3-2*u); q = k0-i if ponta else i; r = A.m2q(A.q2m(A.slerp(np.array([0, 0, 0, 1.]), dq, w))@A.q2m(Q[q, j])); Q[q, j] = r if r@Q[q, j] >= 0 else -r
        o[c] = (T, Q, H, W, ex)
    return o
def um(a): A.presas = presas; return A.um(a)
def abre(f): d = open(f, 'rb').read(); L = struct.unpack('<I', d[12:16])[0]; return json.loads(d[20:20+L]), bytearray(d[28+L:])
def fio(G, B, g=None):
    """arco com o fio que estica: o cano do fio ganha um anel na altura da flecha e um alvo 'puxar' (peso 1 = fio a FMAX da pega, em metros). Devolve a malha e a folga do fio em repouso"""
    p = G['meshes'][0]['primitives'][0]
    def le(i): a = G['accessors'][i]; v = G['bufferViews'][a['bufferView']]; t = {5126: '<f4', 5123: '<u2', 5125: '<u4'}[a['componentType']]; k = dict(SCALAR=1, VEC2=2, VEC3=3)[a['type']]; return np.frombuffer(bytes(B), t, a['count']*k, v.get('byteOffset', 0)+a.get('byteOffset', 0)).reshape(-1, k)
    V, N, U = (le(p['attributes'][k]).astype(float) for k in ('POSITION', 'NORMAL', 'TEXCOORD_0')); T = le(p['indices']).reshape(-1, 3).astype(int); E = V[T]; k = np.ptp(E[..., 1], axis=1) > .5; F = T[k]; T = T[~k]; q = V[F].reshape(-1, 3); a, b = q[q[:, 1] < 0].mean(0), q[q[:, 1] > .1].mean(0); y0 = .055; c = a+(b-a)*(y0-a[1])/(b[1]-a[1]); br = float(-c[0]); novo = {}; V, N, U = list(V), list(N), list(U); M = {}
    def corta(i, j):
        z = (min(i, j), max(i, j))
        if z not in novo: t = (y0-V[z[0]][1])/(V[z[1]][1]-V[z[0]][1]); novo[z] = len(V); [L.append(L[z[0]]+(L[z[1]]-L[z[0]])*t) for L in (V, N, U)]
        return novo[z]
    X = []
    for t in F:
        s = [V[i][1] > y0 for i in t]; i = next(i for i in range(3) if s[i] != s[(i+1) % 3] and s[i] != s[(i+2) % 3]); x, y, z = t[i], t[(i+1) % 3], t[(i+2) % 3]; m, n = corta(x, y), corta(z, x); X += [[x, m, n], [m, y, z], [m, z, n]]
    V, N, U = np.array(V), np.array(N), np.array(U); D = np.zeros_like(V); D[list(novo.values()), 0] = -(FMAX-br); return V, N, U, np.vstack([T, X]), D, br
def monta(n, fam, o, sai, base=None):
    X = vrm.constroi(n); g, I = X if base is None else (base, X[1]); G = g.G; od = I['ordem']; no = {x['name']: i for i, x in enumerate(G['nodes'])}; G['animations'] = []; en = EN[n]
    def poe(d, tipo, mm=False, alvo=None): return g.dado(d, tipo, mm, alvo) if alvo else g.dado(d, tipo, mm)
    def cola(tipo):
        H, B = abre(f'{AQ}/armas/saida/{fam}/{tipo}.glb'); m = H['materials'][0]; iv = H['bufferViews'][H['images'][0]['bufferView']]
        while len(g.B) % 4: g.B.append(0)
        G['bufferViews'].append(dict(buffer=0, byteOffset=len(g.B), byteLength=iv['byteLength'])); g.B += B[iv['byteOffset']:iv['byteOffset']+iv['byteLength']]; G['images'].append(dict(H['images'][0], bufferView=len(G['bufferViews'])-1)); G['textures'].append(dict(H['textures'][0], source=len(G['images'])-1, sampler=0)); m['pbrMetallicRoughness']['baseColorTexture']['index'] = len(G['textures'])-1; G['materials'].append(m)
        p = H['meshes'][0]['primitives'][0]; br = 0.
        if tipo == 'arco': V, N, U, T, D, br = fio(H, B)
        else:
            def le(i): a = H['accessors'][i]; v = H['bufferViews'][a['bufferView']]; t = {5126: '<f4', 5123: '<u2', 5125: '<u4'}[a['componentType']]; k = dict(SCALAR=1, VEC2=2, VEC3=3)[a['type']]; return np.frombuffer(bytes(B), t, a['count']*k, v.get('byteOffset', 0)+a.get('byteOffset', 0)).reshape(-1, k)
            V, N, U = (le(p['attributes'][k]) for k in ('POSITION', 'NORMAL', 'TEXCOORD_0')); T = le(p['indices']); D = None
        return malha(f'{fam}_{tipo}', V, N, U, T, D, len(G['materials'])-1, en[tipo]), br
    def malha(nome, V, N, U, T, D, mat, e):
        pr = dict(attributes=dict(POSITION=g.dado(V.astype('<f4'), 'VEC3', True, 34962), NORMAL=g.dado(N.astype('<f4'), 'VEC3', False, 34962)), indices=g.dado(np.asarray(T).reshape(-1).astype('<u2'), 'SCALAR', False, 34963), material=mat)
        if U is not None: pr['attributes']['TEXCOORD_0'] = g.dado(U.astype('<f4'), 'VEC2', False, 34962)
        me = dict(name=nome, primitives=[pr])
        if D is not None: pr['targets'] = [dict(POSITION=g.dado(D.astype('<f4'), 'VEC3', True))]; me['weights'] = [0.]; me['extras'] = dict(targetNames=['puxar'])
        G['meshes'].append(me); G['nodes'].append(dict(name=nome, mesh=len(G['meshes'])-1, translation=e['posicao'], rotation=e['rotacao'])); G['nodes'][no[e['osso']]].setdefault('children', []).append(len(G['nodes'])-1); return len(G['nodes'])-1
    es, _ = cola('espada'); eu, _ = cola('escudo'); ar, br = cola('arco'); G['materials'].append(dict(name='flecha', pbrMetallicRoughness=dict(baseColorFactor=[.85, .66, .38, 1], metallicFactor=0, roughnessFactor=1), extensions=dict(KHR_materials_unlit={}))); G['materials'].append(dict(name='flecha_ponta', pbrMetallicRoughness=dict(baseColorFactor=[.75, .04, .08, 1], metallicFactor=0, roughnessFactor=1), extensions=dict(KHR_materials_unlit={})))
    # flecha: na mao direita, do fio para a frente dos dedos
    nk = NOCK(I, od); q = np.array([[0, -1., 0], [1, 0, 0], [0, 0, 1.]]).T; fl = []
    def cone(p, m):
        a = np.arange(8)*np.pi/4; V = np.vstack([[[x, r*np.cos(b), r*np.sin(b)] for b in a] for x, r in p]); T = [t for k in range(len(p)-1) for i in range(8) for j in [(i+1) % 8] for t in ([k*8+i, k*8+j, k*8+8+j], [k*8+i, k*8+8+j, k*8+8+i])]; N = V*[0, 1, 1]; N = N/np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-6); return malha('flecha', V, N, None, T, None, m, dict(osso='RightHand', posicao=[float(x) for x in nk], rotacao=[0., 0, 0, 1]))
    m = len(G['materials']); fl.append(cone([(0, .0001), (0, .0055), (.66, .0055), (.66, .0001)], m-2)); fl.append(cone([(.655, .0001), (.66, .017), (.735, .0002)], m-1)); fl.append(cone([(.025, .0001), (.03, .020), (.12, .016), (.15, .0058)], m-1))
    ro = no['Rosto']
    for nome, (T, Q, H, W, ex) in o.items():
        sa, ca = [], []; tt = g.dado(T.astype('<f4'), 'SCALAR', True)
        def tr(j, cam, v, tipo, ip='LINEAR'): sa.append(dict(input=tt, output=g.dado(np.asarray(v, '<f4').reshape(-1) if tipo == 'SCALAR' else np.asarray(v, '<f4'), tipo), interpolation=ip)); ca.append(dict(sampler=len(sa)-1, target=dict(node=j, path=cam)))
        for j, b in enumerate(od): tr(j, 'rotation', Q[:, j], 'VEC4')
        tr(I['ix']['Hips'], 'translation', H, 'VEC3'); tr(ro, 'weights', W, 'SCALAR'); arc = nome.startswith('arco'); F = len(T); um_ = np.ones((F, 3)); ze = um_*1e-4
        for j, v in ((es, not arc), (eu, not arc), (ar, arc)): vi = np.full(F, v) if 'arma' not in ex else v & ((T >= ex['arma']) if nome.endswith('entrar') else (T <= ex['arma'])); tr(j, 'scale', np.where(vi[:, None], um_, ze), 'VEC3', 'STEP')
        ve = np.zeros(F, bool)
        if nome == 'arco_puxar': ve = T >= ex['pega']
        if nome == 'arco_mirar': ve[:] = True
        if nome == 'arco_soltar': ve = T < ex['solta']
        for j in fl: tr(j, 'scale', np.where(ve[:, None], um_, ze), 'VEC3', 'STEP')
        w = np.zeros(F)
        if 'fio' in ex: w = np.maximum(0, (np.array(ex['fio'])-br)/(FMAX-br))
        if nome == 'arco_soltar': w0 = w[0]; t = T-ex['solta']; w = np.where(t < 0, w0, w0*np.exp(-t*16)*np.cos(t*2*np.pi*13)*(t < .3))
        tr(ar, 'weights', w, 'SCALAR'); G['animations'].append(dict(name=nome, samplers=sa, channels=ca, extras=ex))
    G.get('extensions', {}).pop('VRM', None); G['extensionsUsed'] = [e for e in G.get('extensionsUsed', []) if e != 'VRM']; os.makedirs(os.path.dirname(os.path.abspath(sai)), exist_ok=True); g.grava(sai)
def NOCK(I, od):                                           # mesma conta de luta.py
    T = I['T']; f = lambda b: np.asarray(T[b], float); r = A.rz; h = f('RightHand'); m = lambda s: (f('RightIndex'+s)+f('RightMiddle'+s))/2; a = np.radians(-22); b = np.radians(-84); return m('Proximal')-h+r(a)@(m('Intermediate')-m('Proximal'))+r(b)@((m('Distal')-m('Intermediate'))*.55)+[0, -.002, 0]
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    n, fam, sai = sys.argv[1:4]; so = [a[3:] for a in sys.argv if a.startswith('so=')]; c = f'{AQ}/_dados/{n}_luta_final.pkl'
    if 'so_monta' not in sys.argv:
        o = poses(n); fila = [k for k in o if not so or k in so]; fim = pickle.load(open(c, 'rb')) if so and os.path.exists(c) else {}
        with ProcessPoolExecutor(3) as p:
            for k, v, t in p.map(um, [(n, k, o[k]) for k in fila]): fim[k] = v; print(t)
        pickle.dump(fim, open(c, 'wb'))
    fim = pickle.load(open(c, 'rb')); es = pickle.load(open(f'{AQ}/_dados/{n}_final.pkl', 'rb'))['espera'][1][0]; monta(n, fam, costura(fim, vrm.constroi(n)[1]['ordem'], es), sai); print('ok', sai)
