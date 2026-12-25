"""Etapa 8 do fluxo: confere um .vrm antes de levar ao Warudo.  uso: python validar_vrm.py arquivo.vrm"""
import sys, json, struct, numpy as np
b = open(sys.argv[1], 'rb').read(); mg, v, tot = struct.unpack('<III', b[:12]); nj = struct.unpack('<I', b[12:16])[0]
g = json.loads(b[20:20+nj]); bi = b[28+nj:]; V = g['extensions']['VRM']; erros, avisos = [], []
def ok(c, t, grave=True):
    print(('ok     ' if c else 'ERRO   ' if grave else 'FALTA  ')+t); (erros if grave else avisos).append(t) if not c else None
def le(i):
    a = g['accessors'][i]; w = g['bufferViews'][a['bufferView']]; dt = {5126: '<f4', 5125: '<u4', 5123: '<u2'}[a['componentType']]; n = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4, MAT4=16)[a['type']]
    return np.frombuffer(bi, dt, a['count']*n, w['byteOffset']).reshape(-1, n)
ok(mg == 0x46546C67 and v == 2 and tot == len(b), 'arquivo GLB integro')
ok(all(w['byteOffset']+w['byteLength'] <= g['buffers'][0]['byteLength'] for w in g['bufferViews']), 'dados dentro do arquivo')
OBR = ['hips', 'spine', 'chest', 'neck', 'head']+[l+p for l in ('left', 'right') for p in ('UpperArm', 'LowerArm', 'Hand', 'UpperLeg', 'LowerLeg', 'Foot')]
bo = {h['bone']: h['node'] for h in V['humanoid']['humanBones']}; ok(not set(OBR)-set(bo), '17 ossos humanoides obrigatorios')
ok(not any('rotation' in n or 'scale' in n for n in g['nodes']), 'ossos normalizados (sem rotacao ou escala)')
DED = [l+d+j for l in ('left', 'right') for d in ('Thumb', 'Index', 'Middle', 'Ring', 'Little') for j in ('Proximal', 'Intermediate', 'Distal')]
ok(not set(DED)-set(bo), f'30 ossos dos dedos ({len(set(DED)&set(bo))})', False)
mundo = {}
def anda(i, p):
    q = p+np.array(g['nodes'][i].get('translation', [0, 0, 0])); mundo[i] = q; [anda(c, q) for c in g['nodes'][i].get('children', [])]
[anda(i, np.zeros(3)) for i in g['scenes'][0]['nodes']]; ok(mundo[bo['leftHand']][0] < 0 < mundo[bo['rightHand']][0], 'esquerda e direita corretas')
sk = g['skins'][0]; ib = le(sk['inverseBindMatrices']); ok(np.allclose(ib[:, 12:15], [-mundo[j] for j in sk['joints']], atol=1e-5), 'malha presa aos ossos na pose de repouso')
def volumes(P, ix):       # volume com sinal de cada peca solta: negativo = faces viradas para dentro
    u, inv = np.unique(np.round(P*2e5), axis=0, return_inverse=True); T = inv.ravel()[ix.reshape(-1, 3)]; lab = np.arange(len(u))
    while True:
        m = lab[T].min(1); n = lab.copy(); [np.minimum.at(n, T[:, k], m) for k in range(3)]; n = n[n]
        if (n == lab).all(): break
        lab = n
    X = P[ix.reshape(-1, 3)]; L = lab[T[:, 0]]; r = []
    for l in np.unique(L): x = X[L == l]; x = x-x.mean((0, 1)); r.append(np.einsum('ij,ij->i', x[:, 0], np.cross(x[:, 1], x[:, 2])).sum()/6)
    return r
tris = 0
for m in g['meshes']:
    for p in m['primitives']:
        a = {k: le(i) for k, i in p['attributes'].items()}; ix = le(p['indices']); tris += len(ix)//3
        if p is m['primitives'][0]:
            ok(all(np.isfinite(x).all() for x in a.values()), 'sem valores invalidos'); ok(np.allclose(a['WEIGHTS_0'].sum(1), 1, atol=1e-4), 'pesos somam 1'); ok(np.allclose(np.linalg.norm(a['NORMAL'], axis=1), 1, atol=1e-3), 'normais unitarias')
        ok(ix.max() < len(a['POSITION']), 'indices: '+g['materials'][p['material']]['name'])
        if g['materials'][p['material']]['name'] == 'Pele': vols = volumes(a['POSITION'], ix); ok(min(vols) > 0, f'{len(vols)} pecas de pele com as faces para fora'); ok(min(volumes(a['POSITION'], ix[::-1])) < 0, '  (contraprova: peca invertida e detectada)')
for p in g['meshes'][0]['primitives']:       # pecas do rosto tem de olhar para a frente dos DOIS lados (espelhar inverte as faces)
    if g['materials'][p['material']]['name'] == 'Palpebra':
        X = le(p['attributes']['POSITION'])[le(p['indices']).reshape(-1, 3)]; fz = np.cross(X[:, 1]-X[:, 0], X[:, 2]-X[:, 0])[:, 2]
        for l, q in (('esquerda', X[:, :, 0].mean(1) < 0), ('direita', X[:, :, 0].mean(1) > 0)): ok(np.median(fz[q]) < 0, 'palpebra '+l+' visivel de frente')
m0 = g['meshes'][0]; nm = m0['extras']['targetNames']; P = le(m0['primitives'][0]['attributes']['POSITION']); D = {n: le(t['POSITION']) for n, t in zip(nm, m0['primitives'][0]['targets'])}
ok(all(np.abs(d).max() > 1e-5 for d in D.values()), 'toda expressao move alguma coisa')
for l, s in (('Left', -1), ('Right', 1)):
    d = D['eyeBlink'+l]; mv = np.abs(d).max(1) > 1e-5; ok((np.sign(P[mv, 0]) == s).all(), f'eyeBlink{l} no olho certo')
    d = D['eyeLookOut'+l]; ok(d[np.abs(d).max(1) > 1e-5, 0].mean()*s > 0, f'eyeLookOut{l} olha para fora')
a0 = {k: le(m0['primitives'][0]['attributes'][k]) for k in ('JOINTS_0', 'WEIGHTS_0')}; bx = P[:, 1] < P[:, 1].min()+.004
ok((a0['WEIGHTS_0']*(a0['JOINTS_0'] == bo['head']))[bx].sum(1).max() < .01, 'base do pescoco nao gira com a cabeca')
mb = next(p for p in m0['primitives'] if g['materials'][p['material']]['name'] == 'boca_dentro'); vb = np.unique(le(mb['indices']))
meio_ = vb[np.abs(P[vb, 0]) < .004]; vao = lambda k: np.ptp((P+D[k])[meio_, 1])*1000; lb = np.ptp(P[vb, 0])*1000; eb = min(1, lb/(52 if g['extensions']['VRM']['meta'].get('title') in ('Kael', 'Bento') else 22))        # boca menor abre menos: o minimo acompanha a largura, medida contra a boca de repouso de cada personagem (mm)
ok(vao('jawOpen') > 22*eb and vao('fala_A') > 22*eb and vao('fala_E') > 14*eb and vao('fala_O') > 12*eb, f'boca abre no centro (mm, largura {lb:.0f}): '+', '.join(f'{k} {vao(k):.0f}' for k in ('jawOpen', 'fala_A', 'fala_I', 'fala_U', 'fala_E', 'fala_O')))
ok(D['jawOpen'][:, 1].min() < -.003, 'jawOpen desce o queixo'); ok(P[:, 2].min() < -.05, 'rosto olhando para -Z (VRM 0.x)')
AR = [a+s for a in 'eyeBlink eyeLookDown eyeLookIn eyeLookOut eyeLookUp eyeSquint eyeWide mouthSmile mouthFrown mouthDimple mouthStretch mouthPress mouthLowerDown mouthUpperUp browDown browOuterUp cheekSquint noseSneer'.split() for s in ('Left', 'Right')]+'jawForward jawLeft jawRight jawOpen mouthClose mouthFunnel mouthPucker mouthLeft mouthRight mouthRollLower mouthRollUpper mouthShrugLower mouthShrugUpper browInnerUp cheekPuff tongueOut'.split()
assert len(AR) == 52; f = [a for a in AR if a not in nm]; ok(not f, f'expressoes ARKit {52-len(f)}/52; faltam: {", ".join(f)}', False)
ok(all(0 <= x['weight'] <= 100 for c in V['blendShapeMaster']['blendShapeGroups'] for x in c['binds']), 'pesos das expressoes entre 0 e 100')
pr = {c['presetName'] for c in V['blendShapeMaster']['blendShapeGroups']}; f = [x for x in 'a i u e o blink blink_l blink_r joy angry sorrow fun lookup lookdown lookleft lookright neutral'.split() if x not in pr]; ok(not f, 'expressoes padrao VRM; faltam: '+', '.join(f), False)
mol = V['secondaryAnimation']['boneGroups']; ok(bool(mol), f"fisica: {sum(len(x['bones']) for x in mol)} cadeias em {len(mol)} grupos", False)
if mol:
    R = [x for m in mol for x in m['bones']]; ok(len(R) == len(set(R)) and all(g['nodes'][x].get('children') for x in R), 'cada cadeia aparece uma vez e tem ponta'); ok(a0['JOINTS_0'].max() < len(sk['joints']), 'pesos apontam para ossos existentes')
    col = [[(mundo[c['node']]+np.array([q['offset']['x'], q['offset']['y'], -q['offset']['z']]), q['radius']) for q in c['colliders']] for c in V['secondaryAnimation']['colliderGroups']]
    dent = [g['nodes'][k]['name'] for m in mol for x in m['bones'] for k in g['nodes'][x]['children'] for i in m['colliderGroups'] for c, r in col[i] if np.linalg.norm(mundo[k]-c) < r+m['hitRadius']]; ok(not dent, 'nenhuma mecha comeca dentro de um colisor '+str(dent[:4]))
print(f"\n{tris} triangulos | {len(g['materials'])} materiais | {len(g['textures'])} texturas | {len(b)/1e6:.1f} MB\n{'REPROVADO' if erros else 'ESTRUTURA APROVADA'}: {len(erros)} erros, {len(avisos)} itens ainda faltando"); sys.exit(bool(erros))
