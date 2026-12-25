"""Etapa 7 do fluxo: .blend -> .vrm (VRM 0.x, MToon, nomes ARKit).
uso: blender -b cabeca_v4.blend --python vtuber/exportar_vrm.py -- saida.vrm "Nome" """
import bpy, sys, json, struct, io, os, tempfile, numpy as np
SAIDA, NOME = sys.argv[sys.argv.index('--')+1:][:2]
ESC = .100                      # 1 unidade do desenho -> metros (corpo de ~1,62 m)
ctl = bpy.data.objects['Controles']; MAPA = json.loads(ctl.get('MAPA', 'null')); PRE = json.loads(ctl['PRESETS'])
NOMES_CH = sorted({k.name for o in bpy.data.objects if o.type == 'MESH' and o.data.shape_keys for k in o.data.shape_keys.key_blocks[1:]})
ARKIT = {n: None for n in NOMES_CH}; cem = lambda *k: [(n, 100) for n in k]; lista = lambda d: [(n, round(100*v)) for n, v in d.items()]
# --- expressoes padrao do VRM 0.x: preset -> [(shape key, peso 0-100)]
CLIPES = {'neutral': [], **{v: cem('fala_'+v.upper()) for v in 'aiueo'}, 'blink': cem('eyeBlinkLeft', 'eyeBlinkRight'), 'blink_l': cem('eyeBlinkLeft'), 'blink_r': cem('eyeBlinkRight'),
 'joy': lista(PRE['alegria']), 'angry': lista(PRE['raiva']), 'sorrow': lista(PRE['tristeza']), 'fun': lista(PRE['diversao']),
 'lookup': cem('eyeLookUpLeft', 'eyeLookUpRight'), 'lookdown': cem('eyeLookDownLeft', 'eyeLookDownRight'), 'lookleft': cem('eyeLookOutLeft', 'eyeLookInRight'), 'lookright': cem('eyeLookInLeft', 'eyeLookOutRight')}
NOMES = {k: '_'.join(p.capitalize() for p in k.split('_')) for k in CLIPES}; NOMES.update(lookup='LookUp', lookdown='LookDown', lookleft='LookLeft', lookright='LookRight')
# --- esqueleto em T, em metros, personagem olhando para -Z e esquerda em -X (convencao do VRM 0.x)
ESQ = json.loads(ctl['ESQUELETO']); HIER = [('hips', None), ('spine', 'hips'), ('chest', 'spine'), ('neck', 'chest'), ('head', 'neck')]
for l in ('left', 'right'):
    HIER += [(l+a, b if b == 'chest' or b == 'hips' else l+b) for a, b in (('Shoulder', 'chest'), ('UpperArm', 'Shoulder'), ('LowerArm', 'UpperArm'), ('Hand', 'LowerArm'), ('UpperLeg', 'hips'), ('LowerLeg', 'UpperLeg'), ('Foot', 'LowerLeg'), ('Toes', 'Foot'))]
    HIER += [(l+d+j, l+('Hand' if k == 0 else d+('Proximal', 'Intermediate')[k-1])) for d in ('Thumb', 'Index', 'Middle', 'Ring', 'Little') for k, j in enumerate(('Proximal', 'Intermediate', 'Distal'))]
assert {h[0] for h in HIER} == set(ESQ), {h[0] for h in HIER} ^ set(ESQ)
BALANCO = .5                   # parte do balanco que chega a malha do cabelo; o resto fica preso na cabeca e mantem o corte unido
CAD = json.loads(ctl['CADEIAS']) if 'CADEIAS' in ctl.keys() else []       # uma cadeia de ossos por mecha de cabelo

CORPO = bpy.data.objects['Corpo']; ROUPA = bpy.data.objects.get('Roupa'); CADR = json.loads(ctl['CADEIAS_ROUPA']) if ROUPA else []; cab = bpy.data.objects['Cabeca']; co = np.array([v.co[:] for v in cab.data.vertices])
z_queixo = (600-1015)/400; NS = 88   # NS e MAND: aneis da malha em cabeca_v5.py
s_ = np.zeros(len(co)); cab.data.attributes['sombra'].data.foreach_get('value', s_); q_ = s_[1:].reshape(-1, NS); MAND = int(np.argmax(q_.max(1) > .5))+1     # a sombra comeca logo abaixo da mandibula
ALTURA_QUEIXO = (z_queixo-min(v.co.z for v in (ROUPA or CORPO).data.vertices))*ESC      # sola do pe no chao
def conv(p): p = np.asarray(p, float); return np.c_[-p[:, 0], p[:, 2]-z_queixo, p[:, 1]]*ESC+[0, ALTURA_QUEIXO, 0]   # (x,y,z) -> (-x, z, y)
def convn(n): return np.c_[-n[:, 0], n[:, 2], n[:, 1]]

OSSOS = [(n, p, tuple(conv(np.array([ESQ[n]]))[0])) for n, p in HIER]; HUM = len(OSSOS); IDX = {o[0]: i for i, o in enumerate(OSSOS)}
for c in CAD:
    q = conv(np.array(c['pontos'])); nm = 'cabelo_'+c['nome']; ks = (0, 1, 3) if len(q) == 4 else (0, 1, 2)
    for k, n_ in enumerate(ks): IDX[f'{nm}_{k}'] = len(OSSOS); OSSOS.append((f'{nm}_{k}', 'head' if k == 0 else f'{nm}_{k-1}', tuple(q[n_])))
for c in CADR:
    for k, q in enumerate(conv(np.array(c['pontos']))): IDX[f"roupa_{c['nome']}_{k}"] = len(OSSOS); OSSOS.append((f"roupa_{c['nome']}_{k}", c['pai'] if k == 0 else f"roupa_{c['nome']}_{k-1}", tuple(q)))
P, N, UV, J, W = [], [], [], [], []; MORF = {k: [] for k in ARKIT}; TRI = {}; base = 0; RECORTE = {}; FAIXA = []
GRUPO = lambda o: o.name if o.name in ('Corpo', 'Roupa') else 'Cabelo' if o.name.startswith(('Cabelo_', 'Touca', 'Forro', 'Casco', 'Presilha')) else 'Face'     # so o rosto carrega expressoes
ORDEM = ['Face', 'Cabelo', 'Corpo', 'Roupa']; LIM = {}
for ob in sorted([o for o in bpy.data.objects if o.type == 'MESH'], key=lambda o: ORDEM.index(GRUPO(o))):
    gm = GRUPO(ob); LIM.setdefault(gm, [base, base])
    me = ob.data; me.calc_loop_triangles(); mats = [m.name for m in me.materials]
    lv = np.array([l.vertex_index for l in me.loops]); ln = np.array([c.vector[:] for c in me.corner_normals])
    kb = me.shape_keys.key_blocks if me.shape_keys else None
    pos = np.array([k.co[:] for k in kb[0].data]) if kb else np.array([v.co[:] for v in me.vertices])
    if mats[0] == 'Pele' and ob.name != 'x':       # u = mapa de sombra pintada, v = onde NAO ha contorno
        s = np.zeros(len(pos)); w = np.zeros(len(pos))
        if ob is cab:
            me.attributes['sombra'].data.foreach_get('value', s); g = ob.vertex_groups['Contorno'].index
            w = np.array([1-next((q.weight for q in v.groups if q.group == g), 0) for v in me.vertices])
        uv = np.c_[.02+.96*np.clip(s[lv], 0, 1), .25+.5*w[lv]]
    else:
        uv = np.array([d.uv[:] for d in me.uv_layers[0].data]) if me.uv_layers else np.zeros((len(lv), 2)); uv[:, 1] = 1-uv[:, 1]
        if any(q.type == 'TEX_IMAGE' for q in me.materials[0].node_tree.nodes) and mats[0] != 'boca_dentro':       # cada textura guarda so o pedaco usado
            R_ = RECORTE.setdefault(mats[0], [1, 1, 0, 0]); R_[:2] = np.minimum(R_[:2], uv.min(0)).tolist(); R_[2:] = np.maximum(R_[2:], uv.max(0)).tolist()
    chave = np.c_[lv, np.round(uv*8192), np.round(ln*512)]; _, prim, inv = np.unique(chave, axis=0, return_index=True, return_inverse=True); inv = inv.ravel()
    vi = lv[prim]; n = len(vi); P.append(conv(pos[vi])); N.append(convn(ln[prim])); UV.append(uv[prim])
    t = np.ones(n)
    if ob is cab:               # aneis acima da mandibula = cabeca; dali ate a base passa suave para o pescoco
        an = (vi-1)//NS+1; u = np.clip((an-MAND)/(.8*(an.max()-MAND)), 0, 1); t = 1-u*u*(3-2*u)
    if ob in (CORPO, ROUPA):         # ate 4 ossos por ponto
        nomes_g = [IDX[g.name] for g in ob.vertex_groups]; pj, pw = np.zeros((len(pos), 4), int), np.zeros((len(pos), 4))
        for v in me.vertices:
            for k, q in enumerate(sorted(v.groups, key=lambda q: -q.weight)[:4]): pj[v.index, k] = nomes_g[q.group]; pw[v.index, k] = q.weight
        pw /= pw.sum(1, keepdims=True); J.append(pj[vi]); W.append(pw[vi])
    elif 'mecha' in me.attributes:            # raiz presa na cabeca, meio no 1o osso, ponta no 2o
        mi, al = np.zeros(len(pos), 'i4'), np.zeros(len(pos), 'f4'); me.attributes['mecha'].data.foreach_get('value', mi); me.attributes['ao_longo'].data.foreach_get('value', al); a = al[vi]
        sua = lambda x: np.clip(x, 0, 1)**2*(3-2*np.clip(x, 0, 1)); w0 = BALANCO*sua((a-.30)/.22); w1 = sua((a-.56)/.24); b0 = np.array([IDX['cabelo_'+c['nome']+'_0'] for c in CAD])[mi[vi]]
        J.append(np.c_[np.full(n, IDX['head']), b0, b0+1, 0*b0]); W.append(np.c_[1-w0, w0-w1*w0, w1*w0, 0*w0])
    else: J.append(np.tile([IDX['head'], IDX['neck'], 0, 0], (n, 1))); W.append(np.c_[t, 1-t, 0*t, 0*t])
    for a in ARKIT if gm == 'Face' else ():
        MORF[a].append((conv(np.array([c.co[:] for c in kb[a].data]))-conv(pos))[vi] if kb and a in kb else np.zeros((n, 3)))
    for tr in me.loop_triangles: TRI.setdefault((gm, mats[tr.material_index]), []).append([base-LIM[gm][0]+inv[i] for i in tr.loops])
    FAIXA.append((mats[0], base, base+n)); base += n; LIM[gm][1] = base
P, N, UV, J, W = (np.concatenate(a) for a in (P, N, UV, J, W)); N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
def caixa(m):           # recorte em pixels da imagem, com folga
    im = next(q.image for q in bpy.data.materials[m].node_tree.nodes if q.type == 'TEX_IMAGE'); w, h = im.size
    if m not in RECORTE: return im, 0, 0, w, h
    a, b, c, d = RECORTE[m]; return im, max(0, int(a*w)-4), max(0, int(b*h)-4), min(w, int(c*w)+5), min(h, int(d*h)+5)
for m, i0, i1 in FAIXA:
    if m in RECORTE: im, a, b, c, d = caixa(m); w, h = im.size; UV[i0:i1] = (UV[i0:i1]*[w, h]-[a, b])/[c-a, d-b]

# --- binario glTF
buf = bytearray(); views = []; acc = []
def view(b, alvo=None):
    while len(buf) % 4: buf.append(0)
    views.append(dict(buffer=0, byteOffset=len(buf), byteLength=len(b), **({'target': alvo} if alvo else {}))); buf.extend(b); return len(views)-1
def acessor(a, comp, tipo, alvo=None, lim=False):
    dt = {5126: '<f4', 5125: '<u4', 5123: '<u2'}[comp]; a = np.asarray(a).astype(dt); d = dict(bufferView=view(a.tobytes(), alvo), componentType=comp, count=len(a), type=tipo)
    if lim: d.update(min=[float(x) for x in a.min(0)], max=[float(x) for x in a.max(0)])
    acc.append(d); return len(acc)-1
attr = {g_: dict(POSITION=acessor(P[a:b], 5126, 'VEC3', 34962, True), NORMAL=acessor(N[a:b], 5126, 'VEC3', 34962), TEXCOORD_0=acessor(UV[a:b], 5126, 'VEC2', 34962), JOINTS_0=acessor(J[a:b], 5123, 'VEC4', 34962), WEIGHTS_0=acessor(W[a:b], 5126, 'VEC4', 34962)) for g_, (a, b) in LIM.items()}
nomes = list(ARKIT); alvos = [dict(POSITION=acessor(np.concatenate(MORF[k]), 5126, 'VEC3', None, True)) for k in nomes]
imgs, texs = [], []
def textura(nome, png): imgs.append(dict(name=nome, mimeType='image/png', bufferView=view(png))); texs.append(dict(source=len(imgs)-1, sampler=0)); return len(texs)-1
def png(arr):
    h, w = arr.shape[:2]; im = bpy.data.images.new('t', w, h, alpha=True); im.pixels.foreach_set(np.asarray(arr, 'f4').ravel()); p = os.path.join(tempfile.mkdtemp(), 't.png'); im.filepath_raw = p; im.file_format = 'PNG'; im.save(); b = open(p, 'rb').read(); os.remove(p); os.rmdir(os.path.dirname(p)); return b
hexa = lambda h: [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
PELE_ = json.loads(ctl['PELE']) if 'PELE' in ctl.keys() else ['FFD1B8', 'F0967A']; LINHA_ = ctl.get('LINHA', '4F2816')
faixa = np.ones((8, 256, 4)); faixa[:, :, :3] = hexa(PELE_[0]); faixa[:, 128:, :3] = hexa(PELE_[1]); contorno = np.ones((8, 256, 4)); contorno[:4, :, :3] = 0
T_PELE = textura('pele', png(faixa)); T_CONT = textura('contorno', png(contorno))
def pedaco(m): im, a, b, c, d = caixa(m); w, h = im.size; x = np.empty(w*h*4, 'f4'); im.pixels.foreach_get(x); return png(x.reshape(h, w, 4)[h-d:h-b, a:c])
branca = np.ones((4, 4, 4)); T_BRANCA = textura('branca', png(branca)); PELE_C, SOMBRA_C = hexa(PELE_[0])+[1.], hexa(PELE_[1])+[1.]
FLAT = {n: next(q for q in bpy.data.materials[n].node_tree.nodes if q.type == 'EMISSION').inputs[0].default_value[:3] for n in {m for _, m in TRI} if n not in ('Pele', 'Palpebra') and 'claro' not in bpy.data.materials[n]}
srgb = lambda c: [12.92*v if v <= .0031308 else 1.055*v**(1/2.4)-.055 for v in c]
mats, props, prims = [], [], {g_: [] for g_ in LIM}
for i, nome in enumerate(dict.fromkeys(m for _, m in TRI)):
    m = bpy.data.materials[nome]; img = next((x.image for x in m.node_tree.nodes if x.type == 'TEX_IMAGE'), None)
    cor = [1., 1., 1., 1.]; pele = nome == 'Pele'; cab = 'claro' in m; corte = img is not None and nome != 'boca_dentro' and not cab; tom = cab or nome in ('Pele', 'Palpebra'); tracado = pele or nome in ('Cabelo', 'Mecha') or nome.startswith(('Malha', 'Roupa')); C1 = hexa(m['claro'])+[1.] if cab else PELE_C; C2 = hexa(m['escuro'])+[1.] if cab else SOMBRA_C
    if pele: t = T_PELE
    elif img: t = textura(nome, pedaco(nome))
    else: t = T_BRANCA; cor = C1 if tom else srgb(FLAT[nome])+[1.]
    pbr = dict(baseColorFactor=[((c+.055)/1.055)**2.4 if c > .04045 else c/12.92 for c in cor[:3]]+[1.], metallicFactor=0., roughnessFactor=.9)
    if t is not None: pbr['baseColorTexture'] = dict(index=t)
    mats.append(dict(name=nome, pbrMetallicRoughness=pbr, doubleSided=not tom or nome == 'Forro', alphaMode='MASK' if corte else 'OPAQUE', extensions=dict(KHR_materials_unlit={}), **({'alphaCutoff': .5} if corte else {})))
    tx = dict(_MainTex=t, _ShadeTexture=T_BRANCA if tom and not (cab and img) else t)
    if pele: tx['_OutlineWidthTexture'] = T_CONT
    props.append(dict(name=nome, shader='VRM/MToon', renderQueue=2450 if corte else 2000,
        floatProperties=dict(_Cutoff=.5, _BumpScale=1, _ReceiveShadowRate=0, _ShadingGradeRate=1, _ShadeShift=.035 if tom else -1, _ShadeToony=1, _LightColorAttenuation=0, _IndirectLightIntensity=.1, _RimLightingMix=0, _RimFresnelPower=1, _RimLift=0,
            _OutlineWidth=(.14 if nome in ('Cabelo', 'Mecha') else .1) if tracado else 0, _OutlineScaledMaxDistance=1, _OutlineLightingMix=0, _DebugMode=0, _BlendMode=1 if corte else 0, _OutlineWidthMode=1 if tracado else 0, _OutlineColorMode=0, _CullMode=2 if tom and nome != 'Forro' else 0, _OutlineCullMode=1, _SrcBlend=1, _DstBlend=0, _ZWrite=1, _AlphaToMask=1 if corte else 0),
        vectorProperties=dict(_Color=cor, _ShadeColor=C2 if tom else cor, _MainTex=[0, 0, 1, 1], _ShadeTexture=[0, 0, 1, 1], _RimColor=[0, 0, 0, 1], _EmissionColor=[0, 0, 0, 1], _OutlineColor=hexa('100C16' if nome in ('Cabelo', 'Mecha') else LINHA_)+[1.]),
        textureProperties=tx, keywordMap={**({'_ALPHATEST_ON': True} if corte else {}), **({'MTOON_OUTLINE_WIDTH_WORLD': True, 'MTOON_OUTLINE_COLOR_FIXED': True} if tracado else {})}, tagMap=dict(RenderType='TransparentCutout' if corte else 'Opaque')))
    for (g_, m_), tri in TRI.items():
        if m_ == nome: prims[g_].append(dict(attributes=attr[g_], indices=acessor(np.array(tri).ravel(), 5125, 'SCALAR', 34963), material=i, mode=4, **(dict(targets=alvos, extras=dict(targetNames=nomes)) if g_ == 'Face' else {})))
nos = []
for n, pai, p in OSSOS:
    q = OSSOS[IDX[pai]][2] if pai else (0, 0, 0); nos.append(dict(name=n[0].upper()+n[1:], translation=[a-b for a, b in zip(p, q)], children=[i for i, o in enumerate(OSSOS) if o[1] == n]))
for n in nos:
    if not n['children']: del n['children']
N_OSSOS = len(nos); nos += [dict(name=g_, mesh=i, skin=0) for i, g_ in enumerate(LIM)]
ibm = np.tile(np.eye(4), (len(OSSOS), 1, 1)); ibm[:, 3, :3] = [[-c for c in o[2]] for o in OSSOS]     # ja em ordem de coluna
skin = dict(joints=list(range(len(OSSOS))), skeleton=0, inverseBindMatrices=acessor(ibm.reshape(-1, 16), 5126, 'MAT4'))
xyz = lambda v: dict(x=float(v[0]), y=float(v[1]), z=float(-v[2]))       # UniVRM 0.x guarda estes vetores com z invertido
def esfera(osso, centro, raio): return dict(offset=xyz(np.array(centro)-OSSOS[IDX[osso]][2]), radius=raio)
cc = conv(np.array([[0, .02, (600-430)/400], [0, -.25, (600-760)/400], [0, .25, (600-1100)/400]]))
colisores = [dict(node=IDX['head'], colliders=[esfera('head', cc[0], .084), esfera('head', cc[1], .057)]), dict(node=IDX['neck'], colliders=[esfera('neck', cc[2], .043)])]       # sempre, mesmo sem mechas soltas: os colisores da roupa contam a partir do 2
# as mechas sob a presilha ficam fora da fisica: senao o cabelo atravessa a presilha
# todas as mechas com a mesma rigidez: as curtas (menta) giram tanto quanto as longas e as camadas nao se separam. Confira com vtuber/fisica.py
FIXAS = ('painel_esq', 'tempora_esq', 'lado0_esq', 'costeleta_esq', 'costeleta_dir'); molas = []
def mola(nome, ossos, rigidez, gravidade, arrasto, raio, col): molas.append(dict(comment=nome, stiffiness=rigidez, gravityPower=gravidade, gravityDir=dict(x=0, y=-1, z=0), dragForce=arrasto, center=-1, hitRadius=raio, bones=ossos, colliderGroups=col))
for nome, frente, rig, arr in (('franja', True, 1.1, .35), ('cabelo', False, .8, .30)):
    l = [IDX[f"cabelo_{c['nome']}_0"] for c in CAD if c['nome'] not in FIXAS and c['nome'].startswith(('franja', 'topo')) == frente]
    if l: mola(nome, l, rig*ctl.get('RIGIDEZ', 1.), .05, arr, .008, [0, 1])
if any(c['nome'].startswith('cordao') for c in CADR):
    # frente do moletom: esferas grandes cuja superficie coincide com o tecido sob os cordoes (y, frente em px do corpo)
    RB = 164; fr = conv(np.array([[0, -(f+2.7-RB)*.011, -1.05-(y-254)*.011] for y, f in ((352, 92.5), (385, 96.5), (420, 101), (455, 104), (490, 105.5))])); colisores.append(dict(node=IDX['chest'], colliders=[esfera('chest', q, RB*.0011) for q in fr]))
    raiz = lambda p: [IDX[f"roupa_{c['nome']}_0"] for c in CADR if c['nome'].startswith(p)]
    mola('cordoes', raiz('cordao'), .19, .19, .30, .0055, [2]); mola('capuz', raiz('capuz'), 2.5, 0, .5, .01, [])
if any(c['nome'].startswith('fita') for c in CADR):
    # fitas da jaqueta: esferas ao longo de cada coxa, para o tecido nao entrar na perna
    for l in ('left', 'right'):
        a, b = (np.array(OSSOS[IDX[l+n]][2]) for n in ('UpperLeg', 'LowerLeg')); colisores.append(dict(node=IDX[l+'UpperLeg'], colliders=[esfera(l+'UpperLeg', a+(b-a)*t, r) for t, r in ((.12, .066), (.32, .064), (.52, .059), (.72, .054), (.92, .050))]))
    mola('fitas', [IDX[f"roupa_{c['nome']}_0"] for c in CADR if c['nome'].startswith('fita')], .35, .12, .35, .008, [len(colisores)-2, len(colisores)-1])
bind = lambda l: [dict(mesh=0, index=nomes.index(k), weight=w) for k, w in l]
grupos = [dict(name=NOMES[p], presetName=p, isBinary=False, binds=bind(l), materialValues=[]) for p, l in CLIPES.items()]
grupos += [dict(name=k, presetName='unknown', isBinary=False, binds=bind([(k, 100)]), materialValues=[]) for k in nomes]
g90 = lambda: dict(curve=[0, 0, 0, 1, 1, 1, 1, 0], xRange=30, yRange=1)
vrm = dict(exporterVersion='fluxo-vtuber-1', specVersion='0.0',
    meta=dict(title=NOME, version='teste', author='', contactInformation='', reference='', texture=-1, allowedUserName='OnlyAuthor', violentUssageName='Disallow', sexualUssageName='Disallow', commercialUssageName='Disallow', otherPermissionUrl='', licenseName='Redistribution_Prohibited', otherLicenseUrl=''),
    humanoid=dict(humanBones=[dict(bone=o[0], node=i, useDefaultValues=True) for i, o in enumerate(OSSOS[:HUM])], armStretch=.05, legStretch=.05, upperArmTwist=.5, lowerArmTwist=.5, upperLegTwist=.5, lowerLegTwist=.5, feetSpacing=0, hasTranslationDoF=False),
    firstPerson=dict(firstPersonBone=IDX['head'], firstPersonBoneOffset=dict(x=0, y=.12, z=0), meshAnnotations=[dict(mesh=i, firstPersonFlag='Auto') for i in range(len(LIM))], lookAtTypeName='BlendShape', lookAtHorizontalInner=g90(), lookAtHorizontalOuter=g90(), lookAtVerticalDown=g90(), lookAtVerticalUp=g90()),
    blendShapeMaster=dict(blendShapeGroups=grupos), secondaryAnimation=dict(boneGroups=molas, colliderGroups=colisores), materialProperties=props)
g = dict(asset=dict(version='2.0', generator='fluxo-vtuber-1', extras=dict(queixo=float(ALTURA_QUEIXO), **({'mapa': MAPA} if MAPA else {}))), extensionsUsed=['VRM', 'KHR_materials_unlit'], extensions=dict(VRM=vrm), scene=0, scenes=[dict(nodes=[0]+list(range(N_OSSOS, len(nos))))], nodes=nos,
    meshes=[dict(name=g_, primitives=prims[g_], **(dict(extras=dict(targetNames=nomes)) if g_ == 'Face' else {})) for g_ in LIM], skins=[skin], materials=mats, textures=texs, images=imgs, samplers=[dict(magFilter=9729, minFilter=9987, wrapS=33071, wrapT=33071)], accessors=acc, bufferViews=views)
while len(buf) % 4: buf.append(0)
g['buffers'] = [dict(byteLength=len(buf))]; js = json.dumps(g, separators=(',', ':')).encode(); js += b' '*(-len(js) % 4)
with open(SAIDA, 'wb') as f: f.write(struct.pack('<III', 0x46546C67, 2, 28+len(js)+len(buf))+struct.pack('<II', len(js), 0x4E4F534A)+js+struct.pack('<II', len(buf), 0x004E4942)+buf)
print('VRM', 'mandibula no anel', MAND, 'de', len(q_), SAIDA, f'{os.path.getsize(SAIDA)/1e6:.1f} MB', len(P), 'vertices', sum(map(len, TRI.values())), 'triangulos')
