"""Transformacao com crescimento: o corpo lupino brota do tamer de uniforme, parte por parte. python cresce.py [masculino feminino robusto]
animados/<tamer>_vinculo.glb leva os dois corpos no mesmo esqueleto e os clipes mid_entrar, mid_sair e mid_cancelar. Cada parte tem um controle na malha: 0 = crescida, 1 = recolhida (dentro do corpo, invisivel).
Malhas do corpo lupino: Rosto, Cabelo, Uniforme. Do corpo humano: RostoHumano, Humano."""
from gera import *; from monta import cresce as cresce_mao, MAO
MID = ['luz', 'fio', 'cordao', 'roupa_t', 'roupa_b', 'roupa_c', 'braco1', 'braco2', 'braco3', 'mao', 'garra', 'mecha', 'pe1', 'pe2', 'unha', 'juba1', 'juba2', 'juba3']; HUM = ['h_tronco', 'h_braco1', 'h_braco2', 'h_braco3', 'h_mao', 'h_perna', 'h_pe']
def eixo(m, vs, so=None):
    """ponto mais perto no osso de cada vertice (o osso que manda nele)"""
    J = m['J']; pt = {b: np.asarray(p, float) for b, (_, p) in J.items()}; fi = {}
    for l in ('Left', 'Right'):
        for a, b in (('Shoulder', 'UpperArm'), ('UpperArm', 'LowerArm'), ('LowerArm', 'Hand'), ('Hand', 'MiddleProximal'), ('UpperLeg', 'LowerLeg'), ('LowerLeg', 'Foot'), ('Foot', 'Toes')): fi[l+a] = l+b
        for d in ('Thumb', 'Index', 'Middle', 'Ring', 'Little'): fi[l+d+'Proximal'] = l+d+'Intermediate'; fi[l+d+'Intermediate'] = l+d+'Distal'
    o = np.zeros((len(vs), 3))
    for i, v in enumerate(vs):
        for b, w in m['W'][v].items():
            if b in fi: a, c = pt[b], pt[fi[b]]
            elif b.endswith('Distal') or b.endswith('Toes'): c = pt[b]; a = pt[J[b][0]]
            else: a, c = pt['Hips'], pt['Neck']
            d = c-a; t = float(np.clip((m['V'][v]-a)@d/max(d@d, 1e-9), 0, 1)); o[i] += w*(a+d*t)
        o[i] /= max(sum(m['W'][v].values()), 1e-9)
    return o
def grupos(m):
    g = {}
    for i, n in enumerate(m['nomes']):
        s = m['TP'] == i
        if s.any(): g.setdefault(n, []).append(np.unique(m['T'][s]))
    return {n: np.unique(np.concatenate(v)) for n, v in g.items()}
def recolhe_mid(m):
    V = m['V']; D = {k: np.zeros_like(V) for k in MID}; g = grupos(m); pt = {b: np.asarray(p, float) for b, (_, p) in m['J'].items()}; torso = lambda v: np.array([0, V[v][1]*0+pt['Chest'][1], 0])
    lo = V[g['fan_losango']].mean(0); den = lo+(pt['Chest']-lo)*.45; cin = V[g['faixa']][:, 2].mean() if 'faixa' in g else pt['Hips'][2]
    def radial(k, vs, f): D[k][vs] += (eixo(m, vs)-V[vs])*(1-f)
    def raiz(k, vs, f=0.):
        """tufo: some na raiz (o primeiro anel), puxada para dentro do corpo"""
        r = V[vs[:6]].mean(0); e = eixo(m, vs[:6]).mean(0); D[k][vs] += r+(e-r)*.92-V[vs]
    def ao_longo(vs, D0, nm, a, b):
        """reparte o recolher em tres controles, da junta a ate a junta b"""
        d = pt[b]-pt[a]; t = np.clip((V[vs]-pt[a])@d/(d@d), 0, 1)*2
        for i, k in enumerate(nm): D[k][vs] += D0*np.clip(1-abs(t-i), 0, 1)[:, None]
    for n, vs in g.items():
        b = n[:-2] if n.endswith('_e') else n; l = 'Left' if len(vs) and V[vs][:, 0].mean()*pt['LeftHand'][0] > 0 else 'Right'
        if b == 'fan_losango' or b.startswith('no'): D['luz'][vs] = den-V[vs]
        elif b == 'fan_fio': D['fio'][vs] = den-V[vs]
        elif b.startswith(('cordao', 'pno', 'pfita')): e = pt[l+'LowerArm']+(pt[l+'Hand']-pt[l+'LowerArm'])*.93; D['cordao'][vs] = e-V[vs]
        elif b.startswith(('tronco', 'forro', 'casaco', 'gravata', 'faixa', 'fivela')): radial('roupa_t', vs, .30)
        elif b.startswith(('aba', 'fita')): q = V[vs]*[.30, .30, 1]; q[:, 2] = cin+(V[vs][:, 2]-cin)*.12; D['roupa_t'][vs] = q-V[vs]
        elif b.startswith(('manga', 'cuff', 'antebraco')): radial('roupa_b', vs, .35)
        elif b.startswith(('bacia', 'perna', 'barra')): radial('roupa_c', vs, .35)
        elif b == 'pelo_b': ao_longo(vs, (eixo(m, vs)-V[vs])*.66, ('braco1', 'braco2', 'braco3'), l+'LowerArm', l+'Hand')
        elif b.startswith('cot'): D['braco1'][vs] = pt[l+'LowerArm']-V[vs]      # na junta, para nao esticar com o cotovelo dobrado
        elif b == 'mao': radial('mao', vs, .45)
        elif b.startswith(('garra', 'unha')): o = pt[l+('Hand' if b[0] == 'g' else 'Foot')]; r = V[vs[np.argsort(np.linalg.norm(V[vs]-o, axis=1))[:8]]].mean(0); r = r+(eixo(m, vs).mean(0)-r)*.8; D[b[:5].rstrip('0123456789_')][vs] = r-V[vs]
        elif b.startswith('mec'): raiz('mecha', vs, .8)
        elif b == 'pelo_p': radial('pe1', vs, .5)
        elif b.startswith('can'): raiz('pe1', vs, .5)
        elif b.startswith(('pata', 'dedo')): radial('pe2', vs, .45)
        elif b.startswith('manto'): radial('juba1', vs, .30)
        elif b.startswith(('gl', 'pg')): raiz('juba1', vs, .75)
        elif b.startswith(('pi', 'raio')): raiz('juba2', vs, .72)
        elif b.startswith('pj'): raiz('juba3', vs, .72)
        elif m['TM'][np.nonzero(m['TP'] == m['nomes'].index(n))[0][0]] == 1 and not b.startswith(('orelha', 'cauda', 'rab', 'fan')): print('  sem controle:', n)
    return D
def recolhe_hum(h):
    V = h['V']; D = {k: np.zeros_like(V) for k in HUM}; pt = {b: np.asarray(p, float) for b, (_, p) in h['J'].items()}
    for n, vs in grupos(h).items():
        if h['TM'][np.nonzero(h['TP'] == h['nomes'].index(n))[0][0]] == 0: continue
        b = n[:-2] if n.endswith('_e') else n; l = 'Left' if V[vs][:, 0].mean()*pt['LeftHand'][0] > 0 else 'Right'; k = 'h_mao' if b == 'mao' else 'h_pe' if b in ('bota', 'sola') else 'h_perna' if b in ('bacia', 'perna', 'joelheira') else 'h_tronco'; e = eixo(h, vs)
        if b in ('manga', 'punho'):                    # a manga recua do cotovelo ao punho, na frente do pelo
            p, q = pt[l+'LowerArm'], pt[l+'Hand']; d = q-p; t = np.clip((V[vs]-p)@d/(d@d), 0, 1)*2
            for i in range(3): D[f'h_braco{i+1}'][vs] = (e-V[vs])*np.clip(1-abs(t-i), 0, 1)[:, None]
            continue
        if k == 'h_tronco' or b == 'bacia': e = np.array([sum(w*(pt['Chest'] if o in ('Neck', 'Head') or o.endswith('Shoulder') else pt[o]) for o, w in h['W'][v].items())/sum(h['W'][v].values()) for v in vs])      # nas juntas: acompanha a coluna dobrada
        D[k][vs] = e-V[vs]
    return D
def ordem_vs(m, q, c):
    """os vertices de cada parte do GLB, na ordem em que vrm.py os grava"""
    cab = {'cabelo', 'escuro', 'cacho', 'lisa', 'trevo'}; tp = [m['tipos'][i] for i in m['TP']]; gr = np.array(['Uniforme' if t else 'Cabelo' if z in cab else 'Rosto' for z, t in zip(tp, m['TM'])]); com = (m['C'][m['T']] > 0).all(1); k = np.nonzero((gr == q) & (com == c))[0]; ch = np.c_[m['T'][k].reshape(-1), np.round(m['TU'][k].reshape(-1, 2), 6)]; return np.unique(ch, axis=0)[:, 0].astype(int)
def poe_controles(g, m, malha, q, D):
    me = next(x for x in g.G['meshes'] if x['name'] == malha); nm = list(D)
    for p in me['primitives']:
        c = not g.G['materials'][p['material']]['name'].endswith('sem_contorno'); vi = ordem_vs(m, q, c); assert len(vi) == g.G['accessors'][p['attributes']['POSITION']]['count'], (malha, len(vi)); p.setdefault('targets', []).extend(dict(POSITION=g.esparso((D[k][vi]@vrm.EIX.T*vrm.K).astype('<f4'))) for k in nm)
    me['weights'] = me.get('weights', [])+[0.]*len(nm); me['extras'] = dict(targetNames=me.get('extras', {}).get('targetNames', [])+nm)
def junta(g, h):
    """soma ao GLB g as malhas do rosto e da roupa de h, no mesmo esqueleto"""
    G, H = g.G, h.G
    while len(g.B) % 4: g.B.append(0)
    b0, v0, a0, i0, t0, m0 = len(g.B), len(G['bufferViews']), len(G['accessors']), len(G['images']), len(G['textures']), len(G['materials']); g.B += h.B
    for v in H['bufferViews']: G['bufferViews'].append(dict(v, byteOffset=v['byteOffset']+b0))
    for a in H['accessors']:
        a = json.loads(json.dumps(a))
        if 'bufferView' in a: a['bufferView'] += v0
        if 'sparse' in a: a['sparse']['indices']['bufferView'] += v0; a['sparse']['values']['bufferView'] += v0
        G['accessors'].append(a)
    G['images'] += [dict(x, name=x['name']+'_humano', bufferView=x['bufferView']+v0) for x in H['images']]; G['textures'] += [dict(x, source=x['source']+i0) for x in H['textures']]
    for x in H['materials']: x = json.loads(json.dumps(x)); x['name'] = x['name'].replace('_rosto', '_rosto_humano').replace('_uniforme', '_humano'); x['pbrMetallicRoughness']['baseColorTexture']['index'] += t0; G['materials'].append(x)
    for x in H['meshes']:
        if x['name'] == 'Cabelo': continue
        x = json.loads(json.dumps(x)); x['name'] = dict(Rosto='RostoHumano', Uniforme='Humano')[x['name']]
        for p in x['primitives']: p['attributes'] = {k: i+a0 for k, i in p['attributes'].items()}; p['indices'] += a0; p['material'] += m0; p['targets'] = [dict(POSITION=t['POSITION']+a0) for t in p.get('targets', [])]
        G['meshes'].append(x); G['nodes'].append(dict(name=x['name'], mesh=len(G['meshes'])-1, skin=0)); G['scenes'][0]['nodes'].append(len(G['nodes'])-1)
    G['extensions'].pop('VRM', None); G['extensionsUsed'] = [e for e in G['extensionsUsed'] if e != 'VRM']
# quando cada parte cresce: (de, ate) em quadros a 30/s. No fim passa um pouco do tamanho e assenta
ENTRA = dict(luz=(17, 21), fio=(19, 25), cordao=(22, 26), roupa_t=(18, 23), roupa_b=(20, 25), roupa_c=(22, 27), braco1=(26, 30), braco2=(28, 32), braco3=(30, 34), mao=(29, 34), garra=(31, 36), mecha=(26, 31), pe1=(35, 40), pe2=(36, 41), unha=(39, 44), juba1=(44, 49), juba2=(46, 51), juba3=(48, 54)); ENTRA_H = dict(h_tronco=(21, 24), h_braco1=(24, 28), h_braco2=(27, 30), h_braco3=(29, 33), h_perna=(25, 28), h_mao=(32, 35), h_pe=(39, 42)); OLHO = 44
SAI = dict(fio=(0, 7), luz=(4, 9), cordao=(6, 10), garra=(8, 13), unha=(9, 14), juba3=(9, 14), juba2=(11, 16), juba1=(13, 18), mecha=(13, 18), mao=(13, 17), braco3=(13, 17), braco2=(15, 19), braco1=(17, 21), pe2=(14, 19), pe1=(15, 20), roupa_b=(20, 24), roupa_t=(20, 25), roupa_c=(19, 24)); SAI_H = dict(h_mao=(11, 14), h_pe=(12, 16), h_perna=(16, 20), h_braco3=(13, 17), h_braco2=(15, 19), h_braco1=(17, 21), h_tronco=(17, 21)); OLHO_S = 12
def curvas(nome, F):
    x = np.arange(F)*30/FPS; s = lambda a, b: np.clip((x-a)/(b-a), 0, 1); mola_ = lambda u: 1-np.exp(-5.2*u)*np.cos(5.6*u)*(u < 1) if True else u
    if nome == 'mid_entrar': c = {k: 1-mola_(s(*v)) for k, v in ENTRA.items()}; c.update({k: liso(s(*v)) for k, v in ENTRA_H.items()}); c['rosto'] = (x < OLHO)*1.; mao = 1-(1-1/K_MAO)*(1-mola_(s(28, 35)))
    elif nome == 'mid_sair': c = {k: liso(s(*v)) for k, v in SAI.items()}; c.update({k: 1-liso(s(*v)) for k, v in SAI_H.items()}); c['rosto'] = (x >= OLHO_S)*1.; mao = 1-(1-1/K_MAO)*liso(s(10, 17))
    else: c = {k: np.maximum(0. if k in ('luz', 'fio', 'cordao', 'roupa_t', 'roupa_b', 'roupa_c', 'braco1', 'mecha') else .4 if k == 'braco2' else 1., liso(s(2, 7))) for k in ENTRA}; c.update({k: 1-liso(s(0, 4)) if k not in ('h_mao', 'h_pe') else 0*x for k in ENTRA_H}); c['rosto'] = 0*x+1.; mao = 0*x+1/K_MAO
    c['rosto_h'] = 1-c['rosto']; return c, mao
def liso(u): return u*u*(3-2*u)
def gera_v(n):
    global K_MAO
    K_MAO = MAO[n]; K_ = K(n); so = ('mid_entrar', 'mid_sair', 'mid_cancelar'); X, _ = assa(K_, set(so)); m = K_.m; g = K_.g; h = pickle.load(open(f'{UN}/_dados/{n}.pkl', 'rb')); hv, _ = cresce_mao(np.asarray(h['V'], float), h['W'], dict(h['J']), n); h = dict(h, V=hv, J=m['J']); gh, Ih = vrm.constroi(n, dados=h); assert Ih['ordem'] == K_.ordem
    poe_controles(g, m, 'Uniforme', 'Uniforme', recolhe_mid(m)); poe_controles(gh, h, 'Uniforme', 'Uniforme', recolhe_hum(h)); p0 = np.asarray(m['J']['Head'][1], float); den = p0+(np.asarray(m['J']['LeftEye'][1], float)*.5+np.asarray(m['J']['RightEye'][1], float)*.5-p0)*[1, 0, 1]+[0, 45, -45]
    for a, b in ((g, m), (gh, h)): poe_controles(a, b, 'Rosto', 'Rosto', dict(recolhe=den-np.asarray(b['V'], float)))
    junta(g, gh); G = g.G; no = {x['name']: i for i, x in enumerate(G['nodes'])}; mal = {x['name']: x for x in G['meshes']}; G['animations'] = []
    for me in ('Uniforme',):
        for p in mal[me]['primitives']:
            q = G['materials'][p['material']]
            if q['name'].endswith('sem_contorno'): q['extras'] = dict(fantasma=dict(FANTASMA, conta=G['accessors'][p['indices']]['count']))
    for nome in so:
        R, H, W, S_, ex = X[nome]; Q = quat(R); F = len(Q); c, mao = curvas(nome, F); sa, ca = [], []; tt = g.dado((np.arange(F)/FPS).astype('<f4'), 'SCALAR', True)
        def tr(j, cam, v, tipo, ip='LINEAR'): sa.append(dict(input=tt, output=g.dado(np.asarray(v, '<f4').reshape(-1) if tipo == 'SCALAR' else np.asarray(v, '<f4'), tipo), interpolation=ip)); ca.append(dict(sampler=len(sa)-1, target=dict(node=j, path=cam)))
        for j, b in enumerate(K_.ordem): tr(no[b], 'rotation', Q[:, j], 'VEC4')
        tr(no['Hips'], 'translation', H, 'VEC3'); tr(no['Rosto'], 'weights', np.c_[W, c['rosto']], 'SCALAR', 'STEP'); tr(no['RostoHumano'], 'weights', np.c_[W, c['rosto_h']], 'SCALAR', 'STEP'); tr(no['Uniforme'], 'weights', np.stack([c[k] for k in MID], 1), 'SCALAR'); tr(no['Humano'], 'weights', np.stack([c[k] for k in HUM], 1), 'SCALAR')
        for bs in CRESCE.values():
            for b in bs: tr(no[b], 'scale', np.repeat(S_.get(b, np.ones(F))[:, None], 3, 1), 'VEC3')
        for l in ('LeftHand', 'RightHand'): tr(no[l], 'scale', np.repeat(np.asarray(mao)[:, None], 3, 1), 'VEC3')
        G['animations'].append(dict(name=nome, samplers=sa, channels=ca, extras=dict({k: v for k, v in ex.items() if k != 'eventos'}, eventos=dict({k: v for k, v in ex.get('eventos', {}).items() if k != 'troca_corpo'}, troca_modelo=round((F-1)/FPS, 3)))))
    a = f'{AQL}/animados/{n}_vinculo.glb'; g.grava(a); print(n, round(os.path.getsize(a)/1e6, 1), 'MB', sum(G['accessors'][p['indices']]['count']//3 for x in G['meshes'] for p in x['primitives']), 'triangulos com os dois corpos')
import json
if __name__ == '__main__':
    for n in sys.argv[1:] or ('masculino', 'feminino', 'robusto'): gera_v(n)
