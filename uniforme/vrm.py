"""Escreve o VRM no mesmo padrao dos tamers de leve/: frente = -z, ossos sem rotacao em pose T, 57 controles, grupos de expressao e contorno MToon.
A malha continua a da pose A: a matriz de ligacao leva cada osso da pose A para a T, entao o braco so e deformado uma vez. assada=True assa a pose T na malha: para o animar.py medir e para o .vrm, que segue o formato dos tamers atuais.
uso: python vrm.py nome  -> saida/nome/nome.vrm"""
import sys, os, json, struct, io, pickle, numpy as np, medidas
from PIL import Image
AQ = os.path.dirname(os.path.abspath(__file__)); K = medidas.K; EIX = np.array([[-1., 0, 0], [0, 0, 1], [0, 1, 0]])
un = lambda v: v/max(1e-9, np.linalg.norm(v))
def menor(a, b):                                       # menor giro que leva a em b
    a, b = un(a), un(b); v = np.cross(a, b); c = a@b; X = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3)+X+X@X/(1+c)
def ossos(m):
    """ordem, pai, posicao na pose A e na T (metros, eixos do VRM) e o giro A -> T de cada osso"""
    J = m['J']; o = []; falta = dict(J)
    while falta:
        for b, (p, _) in list(falta.items()):
            if p is None or p in o: o.append(b); del falta[b]
    A = {b: EIX@np.asarray(J[b][1], float)*K for b in o}; R = {}; T = {}
    for b in o:
        p = J[b][0]; l = 'Left' if b.startswith('Left') else 'Right'; c = b[len(l):] if b.startswith(l) else b; d = np.array([-1. if l == 'Left' else 1., 0, 0])
        if c == 'UpperArm': R[b] = menor(A[l+'LowerArm']-A[b], d)
        elif c == 'LowerArm': R[b] = menor(A[l+'Hand']-A[b], d)
        elif c == 'Hand':                              # palma para baixo, indicador na frente
            e = un(A[l+'MiddleProximal']-A[b]); f = A[l+'IndexProximal']-A[l+'LittleProximal']; f = un(f-e*(f@e)); g = np.array([0, 0, -1.]); R[b] = np.stack([d, g, np.cross(d, g)], 1)@np.stack([e, f, np.cross(e, f)], 1).T
        elif c.startswith(('Index', 'Middle', 'Ring', 'Little')):
            de, ate = (b, b.replace('Proximal', 'Intermediate')) if c.endswith('Proximal') else (b, b.replace('Intermediate', 'Distal')) if c.endswith('Intermediate') else (b.replace('Distal', 'Intermediate'), b); R[b] = menor(R[l+'Hand']@(A[ate]-A[de]), d)@R[l+'Hand']
        else: R[b] = R[p] if p else np.eye(3)
        T[b] = T[p]+R[p]@(A[b]-A[p]) if p else A[b]
    return o, {b: J[b][0] for b in o}, A, T, R
class Glb:
    def __init__(s): s.G = dict(asset=dict(version='2.0', generator='uniforme/vrm.py'), scene=0, accessors=[], bufferViews=[], buffers=[{}]); s.B = bytearray()
    def vista(s, b, alvo=None):
        while len(s.B) % 4: s.B.append(0)
        s.G['bufferViews'].append(dict(buffer=0, byteOffset=len(s.B), byteLength=len(b), **({'target': alvo} if alvo else {}))); s.B += b; return len(s.G['bufferViews'])-1
    def dado(s, a, tipo, limites=False, alvo=None):
        a = np.ascontiguousarray(a); ct = {'f': 5126, 'H': 5123, 'I': 5125, 'B': 5121}[a.dtype.char if a.dtype.char != 'L' else 'I']; d = dict(bufferView=s.vista(a.tobytes(), alvo), componentType=ct, count=len(a), type=tipo)
        if limites: q = a.reshape(len(a), -1); d.update(min=[float(x) for x in q.min(0)], max=[float(x) for x in q.max(0)])
        s.G['accessors'].append(d); return len(s.G['accessors'])-1
    def esparso(s, a):                                 # controle do rosto: guarda so os vertices que mexem
        k = np.nonzero(abs(a).max(1) > 1e-6)[0]; d = dict(componentType=5126, count=len(a), type='VEC3', min=[float(x) for x in np.minimum(a.min(0), 0)], max=[float(x) for x in np.maximum(a.max(0), 0)])
        if len(k): d['sparse'] = dict(count=len(k), indices=dict(bufferView=s.vista(k.astype('<u2').tobytes()), componentType=5123), values=dict(bufferView=s.vista(a[k].astype('<f4').tobytes())))
        s.G['accessors'].append(d); return len(s.G['accessors'])-1
    def grava(s, arq):
        while len(s.B) % 4: s.B.append(0)
        s.G['buffers'][0]['byteLength'] = len(s.B); j = json.dumps(s.G, separators=(',', ':'), ensure_ascii=False).encode(); j += b' '*(-len(j) % 4); open(arq, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28+len(j)+len(s.B))+struct.pack('<II', len(j), 0x4E4F534A)+j+struct.pack('<II', len(s.B), 0x004E4942)+bytes(s.B))
CONT = dict(cabeca=.12, cabelo=.15, uniforme=.13)       # contorno em cm, como nos tamers atuais (.10 a .14)
def constroi(nome, assada=False, denso=False, ajeita=None, dados=None):       # dados: malha ja pronta, com texturas e cadeias proprias (fantasias.py)
    m = dados or pickle.load(open(f'{AQ}/_dados/{nome}.pkl', 'rb')); o, pai, A, T, R = ossos(m); ix = {b: i for i, b in enumerate(o)}; g = Glb(); G = g.G
    G['nodes'] = [dict(name=b, translation=[float(x) for x in (T[b]-T[pai[b]] if pai[b] else T[b])]) for b in o]
    for b in o:
        if pai[b]: G['nodes'][ix[pai[b]]].setdefault('children', []).append(ix[b])
    if ajeita: ajeita(m)                               # cabelo acomodado sob o chapeu (acessorios.py)
    V = m['V']@EIX.T*K; N = m['N']@EIX.T; JO = np.zeros((len(V), 4), '<u2'); WE = np.zeros((len(V), 4), '<f4')
    for i, w in enumerate(m['W']):
        q = sorted(w.items(), key=lambda t: -t[1])[:4]; t = sum(x for _, x in q)
        for k, (b, x) in enumerate(q): JO[i, k] = ix[b]; WE[i, k] = x/t
    if assada:
        Ra = np.array([R[b] for b in o]); Pa = np.array([A[b] for b in o]); Pt = np.array([T[b] for b in o]); U = np.zeros_like(V); M = np.zeros_like(V)
        for k in range(4): U += WE[:, k:k+1]*(np.einsum('nij,nj->ni', Ra[JO[:, k]], V-Pa[JO[:, k]])+Pt[JO[:, k]]); M += WE[:, k:k+1]*np.einsum('nij,nj->ni', Ra[JO[:, k]], N)
        V, N = U, M
    q = np.linalg.norm(N, axis=1, keepdims=True); N = np.where(q > 1e-6, N/np.maximum(q, 1e-6), [0, 1., 0])      # ponto com normal nula (dobra fechada)
    IB = np.zeros((len(o), 4, 4), '<f4')
    for b, i in ix.items(): Q = np.eye(4); Rb = np.eye(3) if assada else R[b]; Q[:3, :3] = Rb; Q[:3, 3] = -Rb@(T[b] if assada else A[b]); IB[i] = Q.T
    vivos = []
    if denso:                                          # a mola precisa de uma ponta: o meio do quarto mais distante das mechas de cada osso
        for b in ('HairFringe', 'HairTop', 'HairSideLeft', 'HairSideRight', 'HairBack'):
            peso = lambda q: (WE*(JO == ix[q])).sum(1) if q in ix else np.zeros(1); f = b+'2' if peso(b+'2').max() > .05 else b; w = peso(f)
            if w.max() < .2: continue                  # cabelo curto: osso quase sem mecha fica fora da fisica
            k = np.nonzero(w > .6*w.max())[0]; e = V[k]-T[f]; r = np.linalg.norm(e, axis=1); d = e[r >= np.quantile(r, .75)].mean(0); G['nodes'][ix[f]].setdefault('children', []).append(len(G['nodes'])); G['nodes'].append(dict(name=f+'_ponta', translation=[float(x) for x in d])); vivos.append(b)
    G['skins'] = [dict(joints=list(range(len(o))), skeleton=0, inverseBindMatrices=g.dado(IB, 'MAT4'))]
    G['images'] = []; G['textures'] = []; G['samplers'] = [dict(magFilter=9729, minFilter=9987, wrapS=33071, wrapT=33071)]
    for i, q in enumerate(('cabeca', 'uniforme')): G['images'].append(dict(name=f'{nome}_{q}', mimeType='image/png', bufferView=g.vista(open(m['png'][q] if 'png' in m else f'{AQ}/saida/{nome}/{nome}_{q}.png', 'rb').read()))); G['textures'].append(dict(source=i, sampler=0))
    cab = {'cabelo', 'escuro', 'cacho', 'lisa', 'trevo'}; tp = [m['tipos'][i] for i in m['TP']]; gr = np.array(['Mascara' if q == 'mascara' else 'Uniforme' if t else 'Cabelo' if q in cab else 'Rosto' for q, t in zip(tp, m['TM'])]); com = (m['C'][m['T']] > 0).all(1); G['meshes'] = []; G['materials'] = []; MP = []; nomes = sorted(m['morfs'])
    def material(n, tx, cont):
        G['materials'].append(dict(name=n, pbrMetallicRoughness=dict(baseColorFactor=[1., 1., 1., 1.], metallicFactor=0., roughnessFactor=.9, baseColorTexture=dict(index=tx)), extensions=dict(KHR_materials_unlit={})))
        MP.append(dict(name=n, shader='VRM/MToon', renderQueue=2000, floatProperties=dict(_Cutoff=.5, _BumpScale=1, _ReceiveShadowRate=0, _ShadingGradeRate=1, _ShadeShift=-1, _ShadeToony=1, _LightColorAttenuation=0, _IndirectLightIntensity=.1, _RimLightingMix=0, _RimFresnelPower=1, _RimLift=0, _OutlineWidth=cont, _OutlineScaledMaxDistance=1, _OutlineLightingMix=0, _DebugMode=0, _BlendMode=0, _OutlineWidthMode=1 if cont else 0, _OutlineColorMode=0, _CullMode=2, _OutlineCullMode=1, _SrcBlend=1, _DstBlend=0, _ZWrite=1, _AlphaToMask=0), vectorProperties=dict(_Color=[1., 1., 1., 1.], _ShadeColor=[1., 1., 1., 1.], _MainTex=[0, 0, 1, 1], _ShadeTexture=[0, 0, 1, 1], _RimColor=[0, 0, 0, 1], _EmissionColor=[0, 0, 0, 1], _OutlineColor=[.10, .09, .13, 1.]), textureProperties=dict(_MainTex=tx, _ShadeTexture=tx), keywordMap={'MTOON_OUTLINE_WIDTH_WORLD': True} if cont else {}, tagMap=dict(RenderType='Opaque'))); return len(MP)-1
    raiz = [0]
    for q, tx in (('Rosto', 0), ('Cabelo', 0), ('Uniforme', 1)):
        pr = []; comum = None                          # denso=True: as partes do rosto dividem os mesmos vertices e os controles vao completos, como nos tamers atuais
        for sub, c in [(q, True), (q, False)]+[('Mascara', True)]*(q == 'Rosto'):      # a mascara da fantasia mexe com o rosto: mesma malha, textura da roupa
            k = np.nonzero((gr == sub) & (com == c))[0]; tx = 1 if sub == 'Mascara' else tx; comum = None if sub == 'Mascara' else comum
            if not len(k): continue
            junto = denso and sub == 'Rosto'; todos = np.nonzero(gr == q)[0] if junto else k; ch = np.c_[m['T'][todos].reshape(-1), np.round(m['TU'][todos].reshape(-1, 2)*[1, 1], 6)]; u, inv = np.unique(ch, axis=0, return_inverse=True); inv = inv.reshape(-1, 3)[np.isin(todos, k)]; vi = u[:, 0].astype(int); uv = np.stack([u[:, 1], 1-u[:, 2]], 1).astype('<f4')
            p = dict(attributes=comum['attributes'] if comum else dict(POSITION=g.dado(V[vi].astype('<f4'), 'VEC3', True, 34962), NORMAL=g.dado(N[vi].astype('<f4'), 'VEC3', alvo=34962), TEXCOORD_0=g.dado(uv, 'VEC2', alvo=34962), JOINTS_0=g.dado(JO[vi], 'VEC4', alvo=34962), WEIGHTS_0=g.dado(WE[vi], 'VEC4', alvo=34962)), indices=g.dado(inv.reshape(-1).astype('<u2' if len(u) < 65535 else '<u4'), 'SCALAR', alvo=34963), material=material(f'{nome}_{sub.lower()}'+('' if c else '_sem_contorno'), tx, CONT['cabelo' if q == 'Cabelo' else 'uniforme' if tx else 'cabeca'] if c else 0))
            if comum: p['targets'] = comum['targets']
            elif q == 'Rosto':
                pos = {v: [] for v in vi}; [pos[v].append(i) for i, v in enumerate(vi)]; p['targets'] = []
                for nm in nomes:
                    D = np.zeros((len(vi), 3), '<f4')
                    for v, d in m['morfs'][nm].items():
                        for i in pos.get(v, ()): D[i] = EIX@np.asarray(d)*K
                    p['targets'].append(dict(POSITION=g.dado(D, 'VEC3', True) if denso else g.esparso(D)))
                if junto: comum = p
            pr.append(p)
        G['meshes'].append(dict(name=q, primitives=pr, **(dict(weights=[0.]*len(nomes), extras=dict(targetNames=nomes)) if q == 'Rosto' else {}))); G['nodes'].append(dict(name=q, mesh=len(G['meshes'])-1, skin=0)); raiz.append(len(G['nodes'])-1)
    G['scenes'] = [dict(nodes=raiz)]; G['extensionsUsed'] = ['VRM', 'KHR_materials_unlit']
    # ---- VRM: grupos de expressao iguais aos do tamer de referencia, pelo nome do controle
    d = open(f'{AQ}/../leve/kael_leve.vrm', 'rb').read(); ref = json.loads(d[20:20+struct.unpack('<I', d[12:16])[0]]); rv = ref['extensions']['VRM']; tn = ref['meshes'][0]['extras']['targetNames']; grp = []
    for x in rv['blendShapeMaster']['blendShapeGroups']: grp.append(dict(name=x['name'], presetName=x['presetName'], isBinary=False, binds=[dict(mesh=0, index=nomes.index(tn[b['index']]), weight=b['weight']) for b in x['binds']], materialValues=[]))
    hum = [dict(bone=x['bone'], node=ix[x['bone'][0].upper()+x['bone'][1:]], useDefaultValues=True) for x in rv['humanoid']['humanBones']]; fp = dict(rv['firstPerson'], firstPersonBone=ix['Head'], meshAnnotations=[dict(mesh=i, firstPersonFlag='Auto') for i in range(3)])
    mola = lambda n, e, bs: dict(comment=n, stiffiness=e, gravityPower=.05, gravityDir=dict(x=0, y=-1, z=0), dragForce=.35, center=-1, hitRadius=.008, bones=[ix[b] for b in bs if b in vivos], colliderGroups=[0, 1])
    altc = (medidas.TODOS[nome]['sola']-medidas.TODOS[nome]['rosto'][8][0])*K-T['Head'][1]
    G['extensions'] = dict(VRM=dict(exporterVersion='uniforme/vrm.py', specVersion='0.0', meta=dict(rv['meta'], title=m.get('titulo', f'Uniforme {nome}')), humanoid=dict(rv['humanoid'], humanBones=hum), firstPerson=fp, blendShapeMaster=dict(blendShapeGroups=grp), secondaryAnimation=dict(boneGroups=[x for x in (mola('franja', 2.6, ['HairFringe', 'HairTop']), mola('cabelo', 1.9, ['HairSideLeft', 'HairSideRight', 'HairBack'])) if x['bones']]+[dict(comment=c.split('_')[1], stiffiness=1.1 if 'cauda' in c else .9, gravityPower=0 if 'cauda' in c else .05, gravityDir=dict(x=0, y=-1, z=0), dragForce=.4, center=-1, hitRadius=.02, bones=[ix[c]], colliderGroups=[]) for c in m.get('cadeias', ())], colliderGroups=[dict(node=ix['Head'], colliders=[dict(offset=dict(x=0, y=float(altc), z=.01), radius=.075)]), dict(node=ix['Neck'], colliders=[dict(offset=dict(x=0, y=.02, z=0), radius=.045)])]), materialProperties=MP))
    return g, dict(ordem=o, ix=ix, pai=pai, T=T, A=A, R=R, V=V, JO=JO, WE=WE, m=m)
if __name__ == '__main__':
    n = sys.argv[1]; g, _ = constroi(n, True, True); g.grava(f'{AQ}/saida/{n}/{n}.vrm'); print(n, os.path.getsize(f'{AQ}/saida/{n}/{n}.vrm')//1024, 'KB')
