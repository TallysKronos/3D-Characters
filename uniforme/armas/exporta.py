"""Exporta as armas: python exporta.py [modulo ...] [so=nome]   -> saida/<familia>/<tipo>.glb, uma malha parada, sem ossos; serve nos tres tamers
 python exporta.py encaixe                -> saida/encaixe.json: em que osso prender e onde, para cada tamer
 python exporta.py prova tamer nome ...   -> _prova/<tamer>_<nome>.glb: o tamer com a arma, em pose de teste (nome = voltriz_espada; voltriz = espada e escudo juntos)"""
import sys, os, json, importlib; from oficina import *
import importlib.util as iu
AR = os.path.join(AQ, '..', 'armaduras'); MODS = ('colinas', 'mata', 'brasas'); E_ = np.asarray(vrm.EIX, float); ROT = np.array([[-1., 0, 0], [0, 0, -1], [0, -1, 0]])       # colunas: eixos da arma na pose T do tamer
sp = iu.spec_from_file_location('exp_arm', f'{AR}/exporta.py'); X = iu.module_from_spec(sp); sp.loader.exec_module(X)
PEGA = dict(masculino=(.022, .030), feminino=(.022, .028), robusto=(.024, .034)); ESC = dict(masculino=.060, feminino=.055, robusto=.072)      # metros: centro do cabo em relacao aos nos dos dedos; escudo para fora do antebraco
def fabrica(mod, nome):
    s = getattr(importlib.import_module(mod), nome)(); m = s.monta(); g = vrm.Glb(); G = g.G; ex = dict(arma=s.nome, tipo=s.tipo, familia=mod); V = m['V']@E_.T*vrm.K; T = m['T']; F = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]); N = np.zeros_like(V); [np.add.at(N, T[:, k], F) for k in range(3)]; N = norma(N)
    u, inv = np.unique(np.c_[T.reshape(-1), np.round(m['TU'].reshape(-1, 2), 6)], axis=0, return_inverse=True); vi = u[:, 0].astype(int); uv = np.stack([u[:, 1], 1-u[:, 2]], 1).astype('<f4')
    G.update(images=[], textures=[], materials=[], samplers=[dict(magFilter=9729, minFilter=9987, wrapS=33071, wrapT=33071)], extensionsUsed=['KHR_materials_unlit'], extras=ex); t = X.material(g, f'{s.nome}_{s.tipo}', X.png(m['tex'])); k = X.mat(g, f'{s.nome}_{s.tipo}', t)
    G['meshes'] = [dict(name=f'{s.nome}_{s.tipo}', primitives=[dict(attributes=dict(POSITION=g.dado(V[vi].astype('<f4'), 'VEC3', True, 34962), NORMAL=g.dado(N[vi].astype('<f4'), 'VEC3', False, 34962), TEXCOORD_0=g.dado(uv, 'VEC2', False, 34962)), indices=g.dado(inv.reshape(-1).astype('<u2'), 'SCALAR', False, 34963), material=k)])]
    G['nodes'] = [dict(name=f'{s.nome}_{s.tipo}', mesh=0)]; G['scenes'] = [dict(nodes=[0], extras=ex)]; G.pop('skins', None); f = f'{AQ}/saida/{s.nome}/{s.tipo}.glb'; os.makedirs(os.path.dirname(f), exist_ok=True); g.grava(f); return nome, len(T), len(vi), os.path.getsize(f)//1024, [round(float(x)*100) for x in np.ptp(V, axis=0)]
def quat(R):
    w = np.sqrt(max(0, 1+R[0, 0]+R[1, 1]+R[2, 2]))/2; q = np.array([np.copysign(np.sqrt(max(0, 1+a*R[0, 0]+b*R[1, 1]+c*R[2, 2]))/2, d) for a, b, c, d in ((1, -1, -1, R[2, 1]-R[1, 2]), (-1, 1, -1, R[0, 2]-R[2, 0]), (-1, -1, 1, R[1, 0]-R[0, 1]))]); return [float(x) for x in (*q, w)]
def quat180(R):                                           # meia-volta exata: o sinal nao sai da parte de cima
    q = quat(R);
    if q[3] > 1e-4: return q
    v, w = np.linalg.eigh((R+R.T)/2); return [float(x) for x in (*w[:, np.argmax(v)], 0.)]
def noseixos(R): return E_@R@E_.T                         # rotacao daqui para os eixos do arquivo
def rot(v, g): v = norma(np.asarray(v, float)); a = np.radians(g); K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
def encaixes(n):
    """onde prender, medido nos ossos do tamer em pose T"""
    G = X.abre(f'{AR}/saida/base/{n}.glb').G; nm = {q['name']: i for i, q in enumerate(G['nodes'])}; pai = {c: i for i, q in enumerate(G['nodes']) for c in q.get('children', [])}
    def P(b):
        i = nm[b]; p = np.zeros(3)
        while i is not None: p = p+np.array(G['nodes'][i].get('translation', [0, 0, 0])); i = pai.get(i)
        return p@E_
    o = {}
    for tipo, L, sx in (('espada', 'Right', -1.), ('arco', 'Left', 1.)):
        h = P(L+'Hand'); a = np.array([sx, 0, 0]); d = np.mean([P(L+f+'Proximal') for f in ('Index', 'Middle', 'Ring', 'Little')], 0); c = d-a*PEGA[n][0]-LZ*PEGA[n][1]; o[tipo] = dict(osso=L+'Hand', posicao=((c-h)@E_.T).tolist())
    e, h = P('LeftLowerArm'), P('LeftHand'); c = (h-e)*.60+LZ*ESC[n]; o['escudo'] = dict(osso='LeftLowerArm', posicao=(c@E_.T).tolist())
    for v in o.values(): v['posicao'] = [round(x, 4) for x in v['posicao']]; v['rotacao'] = [round(x, 5) for x in quat180(noseixos(ROT))]
    return o
# ---- prova: tamer com a arma, parado numa pose de teste
def quadro_(a, g, s):                                     # leva braco e punho da pose T para a direcao a, com o polegar para g
    def f(a, g): a = norma(np.asarray(a, float)); g = np.asarray(g, float); g = norma(g-a*(a@g)); return np.stack([a, g, np.cross(a, g)], 1)
    return f(a, g)@f([s, 0, 0], [0, -1., 0]).T
POSES = dict(espada=('Right', (-.42, .10, -.90), (-.30, -.80, .30), (-.25, -.28, .95)), arco=('Left', (.80, -.55, -.12), (.72, -.69, .02), (.05, .05, 1.)), escudo=('Left', (.34, -.30, -.88), (-.55, -.80, .16), (.04, .06, 1.)))
def fecha(L, T):
    s = 1. if L == 'Left' else -1.; o = {}
    for d in ('Index', 'Middle', 'Ring', 'Little'):
        for j, g in zip(('Proximal', 'Intermediate', 'Distal'), T): o[L+d+j] = rot([0, 1, 0], s*g)
    for j, R in zip(('Proximal', 'Intermediate', 'Distal'), (rot([1, 0, 0], 38)@rot([0, 0, 1], s*8), rot([0, 0, 1], s*34), rot([0, 0, 1], s*34))): o[L+'Thumb'+j] = R
    return o
def prova(n, nome):
    fam, _, tp = nome.partition('_'); tps = [tp] if tp else ['espada', 'escudo']; g = X.abre(f'{AR}/saida/base/{n}.glb'); G = g.G; nm = {q['name']: i for i, q in enumerate(G['nodes'])}; en = json.load(open(f'{AQ}/saida/encaixe.json'))[n]; R = {}; val = {}
    an = next(a for a in G['animations'] if a['name'] == 'espera')
    for c in an['channels']:
        if 'node' in c['target'] and c['target']['path'] in ('rotation', 'translation', 'scale'): val[(c['target']['node'], c['target']['path'])] = X.dado(g, an['samplers'][c['sampler']]['output'])[0]
    def Rq(i): x, y, z, w = val.get((i, 'rotation'), (0, 0, 0, 1)); return np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])
    pai = {c: i for i, q in enumerate(G['nodes']) for c in q.get('children', [])}
    def mundo(i): return (mundo(pai[i]) if i in pai else np.eye(3))@Rq(i)
    for t in tps:
        L, u, a, p = POSES[t]; s = 1. if L == 'Left' else -1.; W = mundo(nm[L+'Shoulder']); A = noseixos(quadro_(u, a if abs(norma(np.array(u))@norma(np.array(p))) > .8 else p, s)); B = noseixos(quadro_(a, p, s)); R[L+'UpperArm'] = W.T@A; R[L+'LowerArm'] = A.T@B; R[L+'Hand'] = np.eye(3); R.update({k: noseixos(v) for k, v in fecha(L, (72, 84, 50) if t != 'escudo' else (60, 70, 40)).items()})
        h = X.abre(f'{AQ}/saida/{fam}/{t}.glb'); H = h.G
        while len(g.B) % 4: g.B.append(0)
        o, bv, ac, im, tx, mt = len(g.B), *[len(G[k]) for k in ('bufferViews', 'accessors', 'images', 'textures', 'materials')]; g.B += h.B; G['bufferViews'] += [dict(v, byteOffset=v['byteOffset']+o) for v in H['bufferViews']]; G['accessors'] += [dict(q, bufferView=q['bufferView']+bv) for q in H['accessors']]; G['images'] += [dict(q, bufferView=q['bufferView']+bv) for q in H['images']]; G['textures'] += [dict(q, source=q['source']+im) for q in H['textures']]
        for q in H['materials']: q['pbrMetallicRoughness']['baseColorTexture']['index'] += tx; G['materials'].append(q)
        for p_ in H['meshes'][0]['primitives']: p_['attributes'] = {k: v+ac for k, v in p_['attributes'].items()}; p_['indices'] += ac; p_['material'] += mt
        G['meshes'].append(H['meshes'][0]); G['nodes'].append(dict(name=f'{fam}_{t}', mesh=len(G['meshes'])-1, translation=en[t]['posicao'], rotation=en[t]['rotacao'])); G['nodes'][nm[en[t]['osso']]].setdefault('children', []).append(len(G['nodes'])-1)
    for b, M in R.items(): val[(nm[b], 'rotation')] = np.array(quat(M), '<f4')
    tt = g.dado(np.array([0, 1.], '<f4'), 'SCALAR', True); S, C = [], []
    for (i, pa), v in val.items(): v = np.asarray(v, '<f4'); S.append(dict(input=tt, output=g.dado(np.stack([v, v]), 'VEC4' if len(v) == 4 else 'VEC3'), interpolation='LINEAR')); C.append(dict(sampler=len(S)-1, target=dict(node=i, path=pa)))
    G['animations'] = [dict(name='arma', samplers=S, channels=C)]; G.get('extensions', {}).pop('VRM', None); G['extensionsUsed'] = [e for e in G.get('extensionsUsed', []) if e != 'VRM']; f = f'{AQ}/_prova/{n}_{nome}.glb'; os.makedirs(os.path.dirname(f), exist_ok=True); g.grava(f); return f
def faz(a): return fabrica(*a)
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    A = sys.argv[1:]; so = [a[3:] for a in A if a.startswith('so=')]; A = [a for a in A if not a.startswith('so=')]
    if A[:1] == ['prova']: [prova(A[1], q) for q in A[2:]]; sys.exit()
    if A[:1] == ['encaixe']: os.makedirs(f'{AQ}/saida', exist_ok=True); json.dump({n: encaixes(n) for n in PEGA}, open(f'{AQ}/saida/encaixe.json', 'w'), indent=1); sys.exit()
    with ProcessPoolExecutor(5) as ex:
        for r in ex.map(faz, [(m, f.__name__) for m in (A or MODS) for f in importlib.import_module(m).ARMAS if not so or f.__name__ in so]): print(r[0], r[1], 'triangulos', r[2], 'vertices', r[3], 'KB', r[4], 'cm')
