"""Versao leve (ate 4.000 triangulos): refaz cada peca com poucos aneis e colunas, apoiados na forma ja aprovada.
uso: blender -b cabeca_v6.blend --python leve/montar.py -- <pasta do projeto> saida.blend [kaela|kael|bento]
Nada e dizimado: cada peca tem a propria grade. Ossos, pesos, pintura e expressoes vem dos pontos de apoio."""
import bpy, math, os, sys, json, numpy as np
from mathutils import Vector
from mathutils.kdtree import KDTree
_a = sys.argv[sys.argv.index('--')+1:]; RAIZ, SAIDA = _a[:2]; PERS = _a[2] if len(_a) > 2 else 'kaela'; LOOK, VAR = (_a[3:]+['', ''])[:2]; LOOK, VAR = ('', VAR or LOOK) if LOOK == 'chapeu' else (LOOK, VAR); MENINO = PERS in ('kael', 'bento'); D = bpy.data.objects; CONTA = {}
sm = lambda t: (lambda u: u*u*(3-2*u))(min(1, max(0, t)))
pos = lambda ob: np.array([v.co[:] for v in ob.data.vertices])

# ---------- troca a malha de um objeto por outra, apoiada nos pontos dele
def troca(ob, faces, uvs=None, mat=None, mexe=None, livre=None, pronto=False, manter=()):
    """faces: listas de indices da malha original; uvs: uv de cada canto; mat: material de cada face; mexe: indice -> nova posicao.
    livre = (pontos, chaves): malha nova sem pontos de apoio (faces ja indexam 'pontos')"""
    me = ob.data; nome = ob.name; ln = np.array([c.vector[:] for c in me.corner_normals]); lv = np.array([l.vertex_index for l in me.loops], int); NV = np.zeros((len(me.vertices), 3)); len(lv) and np.add.at(NV, lv, ln)
    kb = {k.name: np.array([c.co[:] for c in k.data]) for k in me.shape_keys.key_blocks} if me.shape_keys else {}
    if livre: P, K = livre
    else:
        usa = sorted({i for f in faces for i in f}|set(manter)); ix = {i: n for n, i in enumerate(usa)}; base = kb['Basis'] if kb else pos(ob); Q = base.copy()
        for i, p in (mexe or {}).items(): Q[i] = p
        P = Q[usa]; K = {k: (v+Q-base)[usa] for k, v in kb.items() if k != 'Basis'}; nm = NV[usa]; nm /= np.maximum(1e-9, np.linalg.norm(nm, axis=1, keepdims=True)); novas, nu = [], []
        for n, f in enumerate(faces):                # a face olha para o mesmo lado das normais de apoio
            q = [ix[i] for i in f]; a = P[q]; nf = sum(np.cross(a[k]-a[0], a[k+1]-a[0]) for k in range(1, len(q)-1)); vira = pronto is not True and not (pronto and n in pronto) and nf@nm[q].sum(0) < 0
            novas.append(q[::-1] if vira else q)
            if uvs is not None: nu.append(uvs[n][::-1] if vira else uvs[n])
        for q in novas:              # ponto cujas normais se anulam (costura): vale a face
            for i in q:
                if abs(nm[i]).sum() < .5: a = P[q]; v = sum(np.cross(a[k]-a[0], a[k+1]-a[0]) for k in range(1, len(q)-1)); nm[i] = v/max(1e-12, np.linalg.norm(v))
        faces, uvs = novas, nu if uvs is not None else None
    m = bpy.data.meshes.new(nome+'_leve'); m.from_pydata([tuple(map(float, p)) for p in P], [], [tuple(f) for f in faces])
    for x in me.materials: m.materials.append(x)
    for n, p in enumerate(m.polygons): p.use_smooth = True; p.material_index = 0 if mat is None else mat[n]
    assert len(m.polygons) == len(faces), nome
    if uvs is not None: m.uv_layers.new().data.foreach_set('uv', np.array([c for f in uvs for c in f], 'f4').ravel())
    if not livre:
        for a in me.attributes:
            if a.name in ('sombra', 'ao_longo', 'mecha'): v = [a.data[i].value for i in usa]; m.attributes.new(a.name, a.data_type, 'POINT').data.foreach_set('value', v)
        m.normals_split_custom_set_from_vertices([tuple(n) for n in nm])
    gr = [(g.name, g.index) for g in ob.vertex_groups]; pesos = [[(q.group, q.weight) for q in me.vertices[i].groups] for i in usa] if gr and not livre else []
    if kb: ob.shape_key_clear()
    ob.vertex_groups.clear(); ob.data = m
    if pesos:
        G = {i: ob.vertex_groups.new(name=n) for n, i in gr}
        for i, l in enumerate(pesos): [G[g].add([i], w, 'REPLACE') for g, w in l]
    if kb:
        ob.shape_key_add(name='Basis')
        for k, v in K.items(): ob.shape_key_add(name=k).data.foreach_set('co', np.asarray(v, 'f4').ravel())
    for t_ in range(1, 4):       # normal nula (pontas espremidas): um empurraozinho no ponto resolve
        z_ = {l.vertex_index for l, c in zip(m.loops, m.corner_normals) if c.vector.length < .5}
        if not z_ or kb: break
        for i in z_: m.vertices[i].co += Vector((.006, .009, -.007))*t_
        m.update()
    CONTA[nome] = sum(len(f)-2 for f in faces)

# ---------- escolha dos aneis: entra sempre o que mais corrige a forma
def erro(X, a, b):              # X[anel, coluna, xyz]: maior desvio entre os aneis a e b se eles forem ligados em linha reta
    if b-a < 2: return 0, a
    c = np.linalg.norm(np.diff(X[a:b+1], axis=0), axis=2).mean(1); t = np.r_[0, np.cumsum(c)]/max(1e-9, c.sum()); e = np.linalg.norm(X[a:b+1]-(X[a]*(1-t)[:, None, None]+X[b]*t[:, None, None]), axis=2).max(1); k = int(np.argmax(e)); return e[k], a+k
def escolhe(Xs, total, fixos=None, peso=None):    # varias pecas dividem o mesmo total de aneis
    S = [sorted(set(fixos[i] if fixos else [])|{0, len(X)-1}) for i, X in enumerate(Xs)]
    while sum(map(len, S)) < total:
        m = max((erro(X, a, b)[0]*(peso[i] if peso else 1), i, erro(X, a, b)[1]) for i, X in enumerate(Xs) for a, b in zip(S[i], S[i][1:]))
        if m[0] <= 0: break
        S[m[1]] = sorted(S[m[1]]+[m[2]])
    return S
def grade(idx, R, C, volta=True, cel=None, pula=None):     # idx(r, c) -> ponto; faces e cantos (celula original de cada canto, para a uv)
    F, U = [], []; pares = list(zip(C, C[1:]+([C[0]] if volta else []))); n = cel[1] if cel else 0
    for a, b in zip(R, R[1:]):
        for c, d in pares:
            if pula and pula(a, c): continue
            F.append([idx(a, c), idx(a, d), idx(b, d), idx(b, c)])
            if cel: e = (d-1) % n; U.append([cel[0](a, c)[0], cel[0](a, e)[1], cel[0](b-1, e)[2], cel[0](b-1, c)[3]])
    return F, U
def limpa(F, U, P):             # tira cantos repetidos (raiz e ponta das mechas)
    f2, u2 = [], []
    for n, f in enumerate(F):
        k = [i for i in range(len(f)) if np.linalg.norm(P[f[i]]-P[f[i-1]]) > 1e-4]
        if len(k) > 2: f2.append([f[i] for i in k]); u2.append([U[n][i] for i in k])
    return f2, u2
def engorda(P, aneis, f):       # um tubo de poucos lados fica magro: afasta do eixo
    m = {}
    for a in aneis: c = P[a].mean(0); m.update({i: c+(P[i]-c)*f for i in a})
    return m

# ---------- cabeca
if PERS == 'rubi': exec(open(os.path.join(RAIZ, 'leve/rubi_rosto.py'), encoding='utf8').read())
cab = D['Cabeca']; NS = 88; P = pos(cab); CAB0 = P.copy(); DCAB = {k.name: np.array([c.co[:] for c in k.data])-P for k in cab.data.shape_keys.key_blocks[1:]}; NR = (len(P)-1)//NS; vid = lambda r, j: 1+r*NS+j % NS
MEIA = [2, 6, 10, 15, 20, 26, 34]; COL = [0]+MEIA+[44]+[NS-c for c in MEIA[::-1]]; X = np.array([[P[vid(r, c)] for c in COL] for r in range(NR)])
so = np.array([a.value for a in cab.data.attributes['sombra'].data])[1:].reshape(NR, NS); MAND = int(np.argmax(so.max(1) > .5)); XF = X.copy(); XF[:, 5:12] *= .35; XF[:, 0] *= 2       # a nuca fica sob o cabelo
LIN = [r+2 for r in escolhe([XF[2:]], 20, [[67, 77, MAND-3, MAND-2, MAND+2]])[0]]; F, _ = grade(vid, LIN, COL); F += [[0, vid(LIN[0], a), vid(LIN[0], b)] for a, b in zip(COL, COL[1:]+COL[:1])]
LC = [(0,300),(38,310),(50,360),(57,440),(62,520),(67,600),(73,615),(80,560),(88,535),(100,540),(108,620),(116,730),(130,812),(150,850),(180,862)] if PERS == 'kael' else [(0,230),(44,230),(52,300),(56,420),(62,500),(68,590),(73,640),(78,600),(86,560),(98,560),(108,640),(118,760),(130,850),(150,905),(180,915)] if PERS == 'bento' else [(0,205),(20,208),(28,252),(37,222),(45,235),(62,320),(78,470),(98,548),(112,760),(135,860),(180,890)]       # linha do cabelo
fora = lambda p: 600-400*p[2]-np.interp(math.degrees(math.atan2(abs(p[0]), -p[1])), *zip(*LC))
OX, OZ, OL = (.505, -.075, 1.12) if MENINO else (.45, -.01, 1.)         # centro e tamanho da orbita: a pele recua atras do olho
recua = lambda F: {i: P[i]+[0, (.055 if MENINO else .035)*sm((2. if MENINO else 1.6)-1.3*math.hypot((abs(P[i][0])-OX)/(.25*OL), (P[i][2]-OZ)/(.17*OL))), 0] for i in {i for f in F for i in f} if P[i][1] < -.3}
def atras(F, m, folga=.014):    # onde a pele de poucos pontos passaria na frente do olho, os cantos da face recuam ate caber
    Q = P.copy(); [Q.__setitem__(i, v) for i, v in m.items()]; E = np.vstack([pos(o) for o in D if o.name.startswith(('Esclera_', 'Cilio_Sup_', 'Iris_', 'Cilio_Inf_'))])[::3]; tr = [(f[a], f[b], f[c]) for f in F if min(Q[i][1] for i in f) < -.35 for a, b, c in (((0, 1, 2), (0, 2, 3), (0, 1, 3), (1, 2, 3)) if len(f) == 4 else ((0, 1, 2),))]; T = np.array(tr)
    A, B, C = (Q[T[:, k]][:, [0, 2]] for k in range(3)); det = (B[:, 1]-C[:, 1])*(A[:, 0]-C[:, 0])+(C[:, 0]-B[:, 0])*(A[:, 1]-C[:, 1]); mv = {}
    for e in E:
        with np.errstate(all='ignore'): u = ((B[:, 1]-C[:, 1])*(e[0]-C[:, 0])+(C[:, 0]-B[:, 0])*(e[2]-C[:, 1]))/det; v = ((C[:, 1]-A[:, 1])*(e[0]-C[:, 0])+(A[:, 0]-C[:, 0])*(e[2]-C[:, 1]))/det
        for k in np.where((u > -.001) & (v > -.001) & (u+v < 1.001))[0]: mv.setdefault(int(k), []).append((e[1], u[k], v[k], 1-u[k]-v[k]))
    for _ in range(40):
        for k, l in mv.items():
            for y, *w in l:
                w = np.array(w); d = y+folga-w@Q[T[k], 1]
                if d > 0: Q[T[k], 1] += w*d/(w@w)
    return {**m, **{int(i): Q[i] for i in set(T.ravel())}}
if MENINO:                      # laterais raspadas: uma casca propria, com a borda na linha do cabelo; o cranio some debaixo dela
    AZ = lambda p: math.degrees(math.atan2(abs(p[0]), -p[1])); A15 = AZ(P[vid(MAND-30, 15)])-1; F = [f for f in F if max(fora(P[i]) for i in f) > (-4 if min(AZ(P[i]) for i in f) >= A15-22 and max(AZ(P[i]) for i in f) > A15+2 else -110)]; NM = np.zeros((len(P), 3)); lv_ = np.array([l.vertex_index for l in cab.data.loops]); np.add.at(NM, lv_, np.array([c.vector[:] for c in cab.data.corner_normals])); NM /= np.maximum(1e-9, np.linalg.norm(NM, axis=1, keepdims=True)); CRANIO = P.copy(); some = {i: P[i]-NM[i]*.07 for f in F for i in f if fora(P[i]) < -4 and AZ(P[i]) > A15+9}; troca(cab, F, mexe={**atras(F, recua(F)), **some}, manter=[0]+[vid(r, c) for r in LIN for c in COL])       # o exportador conta os aneis: os pontos ficam mesmo sem face
else:
    cab.data.materials.append(D['Casco'].data.materials[0]); troca(cab, F, mat=[2 if (max(fora(P[i]) for i in f) < 25 if min(P[i][1] for i in f) < -.45 else np.mean([fora(P[i]) for i in f]) < 0) else 0 for f in F], mexe=recua(F))
cab['NS'] = len(COL)
print('CABECA linhas', LIN, 'mandibula', MAND)

# ---------- orelhas
for s in 'ED':
    borda = [1+7*44+i for i in range(0, 44, 5)]; ob = D['Orelha_'+s]; Q = pos(ob); Q = Q-Q.mean(0); F = [f for a, b in zip(borda, borda[1:]+borda[:1]) for f in ([0, a, b], [353, b, a]) if np.linalg.norm(np.cross(Q[f[1]]-Q[f[0]], Q[f[2]]-Q[f[0]])) > 1e-4]
    if sum(Q[a]@np.cross(Q[b], Q[c]) for a, b, c in F) < 0: F = [f[::-1] for f in F]        # a luz da orelha e uma so: o lado de fora sai do volume, nao das normais
    B = pos(ob); troca(ob, F, pronto=True, mexe={b: B[b]+[0, -.012, 0] for b in borda[::2]})        # borda em ziguezague minimo: sem isso as normais dos dois lados se anulam

# ---------- pecas do rosto: superficie de poucos pontos ajustada (minimos quadrados) em repouso e em cada expressao
def encaixa(ob, nx, ny, sai=0.):
    me = ob.data; uv = np.zeros((len(me.vertices), 2))
    for l in me.loops: uv[l.vertex_index] = me.uv_layers[0].data[l.index].uv[:]
    a, b = uv.min(0), uv.max(0); q = (uv-a)/(b-a)*[nx, ny]; g = lambda i, j: i*(ny+1)+j; n = (nx+1)*(ny+1); A = np.zeros((len(q), n)); k = np.arange(len(q))
    ci, cj = np.clip(q[:, 0].astype(int), 0, nx-1), np.clip(q[:, 1].astype(int), 0, ny-1); s, t = q[:, 0]-ci, q[:, 1]-cj
    for i, j, w in ((0, 0, (1-s)*(1-t)), (1, 0, s*(1-t)), (0, 1, (1-s)*t), (1, 1, s*t)): A[k, g(ci+i, cj+j)] += w
    R = []                      # continua reto onde nao ha desenho
    def linha(*p):
        r_ = np.zeros(n)
        for i, v in p: r_[i] += v
        R.append(r_)
    for i in range(nx+1):
        for j in range(ny+1):
            if 0 < i < nx: linha((g(i-1, j), 1), (g(i+1, j), 1), (g(i, j), -2))
            if 0 < j < ny: linha((g(i, j-1), 1), (g(i, j+1), 1), (g(i, j), -2))
            if i < nx and j < ny: linha((g(i, j), 1), (g(i+1, j+1), 1), (g(i+1, j), -1), (g(i, j+1), -1))
    M = np.linalg.pinv(np.vstack([A, .05*np.array(R)]))[:, :len(q)]
    kb = {k_.name: np.array([c.co[:] for c in k_.data]) for k_ in me.shape_keys.key_blocks} if me.shape_keys else {'Basis': pos(ob)}
    cheia = sorted({tuple(np.minimum(np.mean([q[i] for i in p.vertices], 0).astype(int), [nx-1, ny-1])) for p in me.polygons})
    G = {k_: M@v-np.array([0, sai, 0]) for k_, v in kb.items()}; can = lambda i, j: ((i, j), (i+1, j), (i+1, j+1), (i, j+1))
    F = [[g(*c) for c in can(i, j)] for i, j in cheia]; UV = [[tuple(a+(b-a)*np.array(c)/[nx, ny]) for c in can(i, j)] for i, j in cheia]
    usa = sorted({i for f in F for i in f}); ix = {i: k_ for k_, i in enumerate(usa)}; F = [[ix[i] for i in f] for f in F]; B = G.pop('Basis')[usa]
    if np.sum([np.cross(B[f[1]]-B[f[0]], B[f[2]]-B[f[0]]) for f in F], 0)@np.mean([p.normal[:] for p in me.polygons], 0) < 0: F = [f[::-1] for f in F]; UV = [u[::-1] for u in UV]
    d = 400*np.abs(A@(M@kb['Basis'])-kb['Basis']).max(); troca(ob, F, UV, livre=(B, {k_: v[usa] for k_, v in G.items()})); print('  %-16s desvio %.1f px' % (ob.name, d))
def por_indice(ob, ni, nk, I, K, sai=0.):     # grade completa: ponto i*nk+k
    me = ob.data; assert len(me.vertices) == ni*nk, (ob.name, len(me.vertices)); uv = {l.vertex_index: tuple(me.uv_layers[0].data[l.index].uv) for l in me.loops} if me.uv_layers else {}
    F = [[i*nk+k, i*nk+l, j*nk+l, j*nk+k] for i, j in zip(I, I[1:]) for k, l in zip(K, K[1:])]; B = pos(ob); troca(ob, F, [[uv.get(i, (0, 0)) for i in f] for f in F], mexe={i: B[i]-[0, sai, 0] for f in F for i in f})
for s in 'DE':
    encaixa(D['Arte_Orelha_'+s], 2, 3, .016 if MENINO else .004); encaixa(D['Esclera_'+s], 4, 2); es = D['Esclera_'+s]; es.data.shape_keys or es.shape_key_add(name='Basis'); kp = es.shape_key_add(name='eyeBlink'+dict(D='Right', E='Left')[s]); [setattr(k, 'co', k.co+Vector((0, .03, 0))) for k in kp.data]; encaixa(D['Iris_'+s], 3, 2, .003)
    por_indice(D['Palpebra_Sup_'+s], 27, 7, [0, 4, 8, 13, 18, 22, 26], [0, 6], .006); por_indice(D['Palpebra_Inf_'+s], 27, 6, [0, 4, 8, 13, 18, 22, 26], [0, 5], .006)
    for n, i, j, d in (('Cilio_Inf_', 5, 1, .008), ('Dobra_', 4, 1, .008), ('Dobra_Fechada_', 4, 1, .008), ('Cilio_Sup_', 8, 2, .010), ('Cilio_Fechado_', 8, 2, .010), ('Sobrancelha_', 5, 1, .008)):
        if n+s in D: encaixa(D[n+s], i, j, d)
BI = [0, 1, 3, 7, 12, 18, 24, 29, 33, 35, 36]
encaixa(D['Nariz'], 1, 1, .006); [encaixa(D[n], 2, 1, .004) for n in ('Labio', 'Papada') if n in D]; por_indice(D['Boca_Interior'], 37, 9, BI, [0, 1, 8], .004)
for n in ('Boca_Traco_Cima', 'Boca_Traco_Baixo'): por_indice(D[n], 37, 2, BI, [0, 1], .006)
for n, d in (('Lingua', .006), ('Lingua_Traco', .005)): por_indice(D[n], 11, 11, [0, 3, 7, 10], [0, 5, 8, 10], d)

# ---------- cabelo: cada mecha vira uma lamina de tres faces (borda, crista, borda); as dobras escolhem onde ficam os aneis
NC = 9; SOMEM, APERTO, CACHOS = {}, None, lambda p: True     # preenchidos pela fantasia: mechas que somem, elipsoide onde o cabelo cabe, cachos que ficam
if LOOK or VAR: exec(open(os.path.join(RAIZ, 'leve/cabelo_look.py'), encoding='utf8').read())
def aperta(ob):
    if not APERTO or ob is None: return
    c, r, zm = APERTO; c, r = np.array(c), np.array(r); Q = pos(ob); n = np.linalg.norm((Q-c)/r, axis=1); m = (n > 1) & (Q[:, 2] > zm); Q[m] = c+(Q[m]-c)/n[m, None]*(1-.03*np.sin(np.arange(m.sum())*.7)[:, None]**2); ob.data.vertices.foreach_set('co', Q.astype('f4').ravel()); ob.data.update()
[aperta(D.get(n)) for n in ('Cabelo_Marinho', 'Cabelo_Menta', 'Casco', 'Touca', 'Cabelo_Azul', 'Cabelo_Raspado')]
def mechas(ob, total, peso=None, NL=40, n=None, extra=None):          # extra(P, uv da celula) -> faces, cantos e pontos mexidos das pecas soltas que vem depois das mechas
    P = pos(ob); n = n or len(P)//(NL*NC); id_ = lambda m, i, j: (m*NL+i)*NC+j; S = escolhe([np.array([[P[id_(m, i, j)] for j in (0, 3, 6)] for i in range(NL)]) for m in range(n)], total, None, peso); me = ob.data
    cel = {tuple(sorted(p.vertices)): {me.loops[l].vertex_index: tuple(me.uv_layers[0].data[l].uv) for l in p.loop_indices} for p in me.polygons}; F, U = [], []
    ordem = {tuple(sorted(p.vertices)): list(p.vertices) for p in me.polygons}
    for m in range(n):
        if m in SOMEM.get(ob.name, ()): continue
        ini = len(F); c_uv = lambda r, c, dr, dc: cel[tuple(sorted(id_(m, r+q, c+w) for q in (0, 1) for w in (0, 1)))][id_(m, r+dr, c+dc)]
        for a, b in zip(S[m], S[m][1:]):
            for j, k in ((0, 3), (3, 6), (6, 0)):
                F.append([id_(m, a, j), id_(m, a, k), id_(m, b, k), id_(m, b, j)])
                U.append([c_uv(a, j, 0, 0), c_uv(a, k-1, 0, 1), c_uv(b-1, k-1, 1, 1), c_uv(b-1, j, 1, 0)] if j < 6 else [c_uv(a, 7, 0, 0), c_uv(a, 7, 0, 1), c_uv(b-1, 7, 1, 1), c_uv(b-1, 7, 1, 0)])
        q = ordem[tuple(sorted(id_(m, NL//4+a, 3+b) for a in (0, 1) for b in (0, 1)))]
        if q[(q.index(id_(m, NL//4, 3))+1) % 4] != id_(m, NL//4, 4): F[ini:] = [f[::-1] for f in F[ini:]]; U[ini:] = [u[::-1] for u in U[ini:]]       # mesmo lado de fora da mecha original
    MX = {}; viradas = 0        # a crista fica sempre para fora da linha entre as bordas: senao o contorno aparece na frente como mancha
    for m in range(n):
        A, C, E = (np.array([P[id_(m, i, k)] for i in range(NL)]) for k in (0, 6, 3)); T = np.gradient((A+C)/2, axis=0); W = np.cross(C-A, T); L = np.linalg.norm(C-A, axis=1); W /= np.maximum(1e-9, np.linalg.norm(W, axis=1, keepdims=True)); H = np.einsum('ij,ij->i', E-(A+C)/2, W); sg = np.sign((H*L)[5:-3].sum())
        for i in S[m][1:-1]:
            if H[i]*sg < .16*L[i]: MX[id_(m, i, 3)] = E[i]+W[i]*(sg*.16*L[i]-H[i]); viradas += H[i]*sg < 0
    print('CABELO cristas viradas', viradas)
    if extra: f_, u_, x_ = extra(P, cel, ordem); F += f_; U += u_; MX.update(x_)
    F, U = limpa(F, U, P); troca(ob, F, U, mexe=MX, pronto=True); print('CABELO', ob.name, n, 'mechas, aneis', [len(s) for s in S])
def cabelo_kaela():
    mechas(D['Cabelo_Marinho'], 27*6+(24 if LOOK else 54), [2.5 if m < 6 or m == 11 else 1 for m in range(27)]); mechas(D['Cabelo_Menta'], 8*4+8)
    troca(D['Forro'], grade(lambda a, b: a+b*7, [0, 6], [0, 8, 16, 24, 32, 40], False)[0]); encaixa(D['Presilha'], 1, 1, .02)
    ca = D['Casco']; cv_ = lambda r, j: 1+(r-1)*48+j % 48; CC = list(range(0, 48, 4)); assert len(ca.data.vertices) == 577       # calota sob as mechas: fecha as frestas do topo
    troca(ca, [[0, cv_(4, a), cv_(4, a+4)] for a in CC]+grade(cv_, [4, 8, 12], CC)[0], mexe={i: q+(q-[0, 0, .3])*(.045*sm((q[2]-1.12)/.25)) for i, q in enumerate(pos(ca))}); D.remove(D['Touca'])
def solta(P, cel, ordem, idx, R, C, n):          # grade solta (massa, miolo dos cachos) com a uv e o lado das celulas originais
    F, U = [], []
    for a, b in zip(R, R[1:]):
        for c, d in zip(C, C[1:]+C[:1]):
            k = tuple(sorted({idx(b-1, c), idx(b-1, (c+1) % n), idx(b, (c+1) % n), idx(b, c)})); u = cel[k]; f = [idx(a, c), idx(a, d), idx(b, d), idx(b, c)]; o = ordem[k]; certo = o[(o.index(idx(b, (c+1) % n))+1) % len(o)] == idx(b, c)
            F.append(f if certo else f[::-1]); U.append([list(u.values())[0]]*4)
    return F, U
def raspado(ob, cols, folga, meio, topo, uv):      # casca das laterais: borda na linha do cabelo, um anel no meio e o topo escondido sob o cabelo
    vd = lambda r, j: 1+r*NS+j % NS; L = [[], [], []]; cols = cols+[NS-c for c in cols[::-1] if c != 44]
    for c in cols:
        col = [(fora(CRANIO[vd(r, c)]), r) for r in range(3, MAND+16)]; r = next(k for f, k in col if f > 0); a, b = fora(CRANIO[vd(r-1, c)]), fora(CRANIO[vd(r, c)]); t = -a/(b-a); p = lambda r_, d: CRANIO[vd(r_, c)]+NM[vd(r_, c)]*(0. if c in (cols[0], cols[-1]) else d)
        y_ = lambda alvo: min(range(3, r), key=lambda k: abs(600-400*CRANIO[vd(k, c)][2]-alvo)); base = 600-400*(CRANIO[vd(r, c)][2]); topo_ = topo; topo = min(topo, base-60)
        L[0].append(p(r-1, folga)*(1-t)+p(r, folga)*t); L[1].append(p(y_(max(topo+20, base-(base-topo)*meio)), folga*1.25)); L[2].append(p(y_(topo), folga*1.1)); topo = topo_
    n = len(cols); P2 = [q for l in L for q in l]; F = [[i*n+k, i*n+k+1, (i+1)*n+k+1, (i+1)*n+k] for i in range(2) for k in range(n-1)]; ce = np.array([0, .1, .3])
    if sum(np.cross(P2[f[1]]-P2[f[0]], P2[f[2]]-P2[f[0]])@(P2[f[0]]-ce) for f in F) < 0: F = [f[::-1] for f in F]
    o2 = bpy.data.objects.new('Touca_Raspado', bpy.data.meshes.new('raspado')); bpy.context.scene.collection.objects.link(o2); o2.data.materials.append(ob.data.materials[0]); troca(o2, F, [[uv(P2[i]) for i in f] for f in F], livre=(P2, {}))
def cabelo_kael():
    az = D['Cabelo_Azul']; A = 17*28*NC; idm = lambda i, j: A+i*56+j % 56; C = list(range(0, 56, 4))
    def massa(P, cel, ordem): f, u = solta(P, cel, ordem, idm, [0, 5, 9, 13, 18], C, 56); m = P[A:].mean(0); return f, u, {i: m+(P[i]-m)*[.95, .95, .97] for g_ in f for i in g_}
    mechas(az, 17*5+44, [1.4 if m < 5 or 9 <= m < 12 else 1 for m in range(17)], 28, 17, massa); mechas(D['Cabelo_Raspado'], 12*4+12, None, 28, 12)
    bu = tuple(MASSA_UV); raspado(D['Cabelo_Raspado'], [11, 13, 15, 17, 18, 20, 23, 26, 30, 34, 39, 44], .045, .5, 300, lambda p: bu)
def cabelo_bento():             # cada cacho e um gomo: topo, anel e borda de oito lados com uma ponta curva; a espiral e a linha da borda sao pintadas
    h = dict(math=math, np=np); exec(open(os.path.join(RAIZ, 'bento/cabelo.py'), encoding='utf8').read().split('A_ = C_;')[0], h); ob = D['Cabelo_Cachos']; massa = h['massa']
    im = next(n.image for n in ob.data.materials[0].node_tree.nodes if n.type == 'TEX_IMAGE'); w, hh = im.size; a = np.array(im.pixels[:], 'f4').reshape(hh, w, 4)[::-1]; q = 256; y, x = np.mgrid[0:q, 0:q]; u, v = (x+.5)/q*2-1, 1-(y+.5)/q*2; r = np.hypot(u, v); g = np.arctan2(v, u)
    cel = np.empty((q, q, 3)); cel[:] = a[4*q+10, 6*q+10, :3]; esc, lin_ = a[4*q+10, 7*q+10, :3], np.array([0x1E, 0x0E, 0x10])/255; vt = (g+math.pi)/(2*math.pi); esp = .22+.40*vt      # espiral que abre ate a borda
    cel[(np.hypot(u+.10, v-.16) > .80) & (v < .35)] = esc; cel[(np.abs(r-esp) < .032*np.clip(np.sin(vt*math.pi)*2.4, 0, 1)) & (vt > .12)] = lin_; cel[r > .905] = lin_; a[4*q:5*q, 5*q:6*q, :3] = cel; im.pixels.foreach_set(a[::-1].ravel()); im.update(); im.pack()
    V, F, U, AL, ME = [], [], [], [], []; N = 8
    for m, (nome, az, el, R, a0, volta, folga) in enumerate(h['C_']):
        p0, n0 = massa(az, el)
        if not CACHOS(p0): continue
        e1 = np.array([-n0[1], n0[0], 0.]); e1 /= np.linalg.norm(e1); e2 = np.cross(n0, e1); e2 *= np.sign(e2[2]) if abs(e2[2]) > .05 else 1; b = len(V); fim = math.radians(a0+volta); sg = 1 if volta > 0 else -1; inc = h['INCL'](nome, el); calmo = h['CALMO'](nome)
        def poe(k, rr, alt, al): g_ = fim+sg*2*math.pi*k/N; V.append(p0+(e1*math.cos(g_)+e2*math.sin(g_))*rr*R+n0*(folga+alt*R-rr*R*math.sin(g_)*inc)); AL.append(al); ME.append(m)
        poe(0, 0, .56, .5)
        for k in range(N): poe(k, .62, .46, .5)
        for k in range(N): poe(k, (1.12 if calmo else 1.26) if k == 0 else .90 if k == 7 else .98, -.06 if k else .06, .62 if k == 0 else .5)
        uvm = lambda k, rr: ((5.5+.49*rr*math.cos(math.pi+2*math.pi*k/N))/8, 1-(4.5-.49*rr*math.sin(math.pi+2*math.pi*k/N))/5)
        for k in range(N):
            l = (k+1) % N
            for f, w_ in (([b, b+1+k, b+1+l], [uvm(0, 0), uvm(k, .62), uvm(l, .62)]), ([b+1+k, b+1+N+k, b+1+N+l, b+1+l], [uvm(k, .62), uvm(k, 1), uvm(l, 1), uvm(l, .62)])):
                nf = np.cross(V[f[1]]-V[f[0]], V[f[2]]-V[f[0]]); ok = nf@n0 > 0; F.append(f if ok else f[::-1]); U.append(w_ if ok else w_[::-1])
    b = len(V); ESC = [(7.5/8, 1-4.03/5)]; cols = range(0, 360, 30)
    for i, k in enumerate((1., .62, .3, 0.)):
        for az in cols: ab = abs((az+180) % 360-180); lo = float(np.interp(ab, [0, 45, 60, 90, 130, 180], [-8, -10, -14, -20, -28, -31])); V.append(massa(az, lo+(90-lo)*(1-k))[0]*[.97, .97, 1]); AL.append(0.); ME.append(0)
    for i in range(3):
        for k in range(12): l = (k+1) % 12; f = [b+i*12+k, b+i*12+l, b+i*12+12+l, b+i*12+12+k]; nf = np.cross(V[f[1]]-V[f[0]], V[f[3]]-V[f[0]]); f = f if nf@(V[f[0]]-np.array([0, 0, .5])) > 0 else f[::-1]; F.append(f); U.append(ESC*4)
    F, U = limpa(F, U, V); troca(ob, F, U, livre=(V, {})); at = ob.data.attributes; at.new('ao_longo', 'FLOAT', 'POINT').data.foreach_set('value', AL); at.new('mecha', 'INT', 'POINT').data.foreach_set('value', ME)
    raspado(D['Cabelo_Raspado'], [11, 13, 15, 17, 18, 20, 23, 26, 30, 34, 39, 44], .030, .5, 330, lambda p: (7.5/8, 1-(4+.02+.96*min(1, max(0, (600-400*p[2]-430)/420)))/5)); bpy.data.objects.remove(D['Cabelo_Raspado'])
MASSA_UV = (6.5/8, .5/4); cabelo_rubi = cabelo_kaela
globals()['cabelo_'+PERS]()

# ---------- corpo e roupa: a receita original diz qual ponto e de qual anel
PESC = (1.68, 1.45, 1.80)
g = dict(math=math, np=np, sm=sm, molda=lambda p: p, PESCOCO=PESC, objs=[None], decs=[], pot=lambda v, e: math.copysign(abs(v)**e, v), I=lambda x, p: float(np.interp(x, [q[0] for q in p], [q[1] for q in p])), LIGA=[], ANEIS=[]); ler = lambda n: open(os.path.join(RAIZ, n), encoding='utf8').read()
if MENINO: exec(ler(PERS+'/rosto.py'), g)
elif PERS == 'rubi': exec(ler('leve/rubi_corpo.py'), g)
c = ler('corpo_b.py').split('MALHA, BAIXO')[0]; assert 'n = len(a); [fc(' in c; exec(c.replace('n = len(a); [fc(', 'LIGA.append((list(a), list(b))); n = len(a); [fc('), g)
if MENINO: h_ = ler(PERS+'/cabelo.py'); exec(h_[h_.index('def curva('):].split('    return np.array(o)\n')[0]+'    return np.array(o)\n', g)
if not LOOK: r = ler(PERS+'/roupa.py' if MENINO else 'roupa_b.py').split('# ---------- objeto')[0]; assert 'n = len(L[0])\n' in r; exec(r.replace('n = len(L[0])\n', 'n = len(L[0]); ANEIS.append((PECA[0], [list(q) for q in L]))\n', 1), g)
corpo = D['Corpo']; PERNAS, LUVA = [], None
if LOOK:                        # corpo inteiro de volta (a roupa antiga escondia partes): cada fantasia escolhe o que fica a mostra
    import bmesh
    m_ = bpy.data.meshes.new('corpo_'); m_.from_pydata([g['CP'](*p) for p in g['BV']], [], g['BF']); [m_.materials.append(x) for x in corpo.data.materials]; b_ = bmesh.new(); b_.from_mesh(m_); bmesh.ops.recalc_face_normals(b_, faces=b_.faces); b_.calc_volume(signed=True) < 0 and bmesh.ops.reverse_faces(b_, faces=b_.faces); b_.to_mesh(m_); b_.free(); [setattr(p, 'use_smooth', True) for p in m_.polygons]
    corpo.vertex_groups.clear(); corpo.data = m_
    for j_, n_ in enumerate(g['NOSSO']): G_ = corpo.vertex_groups.new(name=n_); [G_.add([int(i)], float(g['PW'][i, j_]), 'REPLACE') for i in np.where(g['PW'][:, j_] > .004)[0]]
    exec(ler('leve/look_%s.py' % LOOK).split('# ---------- roupa')[1].split('# ---------- pecas')[0])
P = pos(corpo); kd = KDTree(len(P)); [kd.insert(Vector(p), i) for i, p in enumerate(P)]; kd.balance(); nx_ = g['nx_']
def no_corpo(i): c, j, d = kd.find(Vector(g['CP'](*g['BV'][nx_[i]]))); return j if d < 1e-4 else None
LG = g['LIGA']; F, M, MX = [], [], {}
def tubo(R, m=0, f=None):
    R = [[no_corpo(i) for i in a] for a in R]; assert all(i is not None for a in R for i in a), R
    if f: MX.update(engorda(P, R, f))
    for a, b in zip(R, R[1:]):
        for k in range(len(a)): F.append([a[k], a[(k+1) % len(a)], b[(k+1) % len(a)], b[k]]); M.append(m)
    return R
for l in range(2):
    B = LG[l*102:l*102+74]; pal = [B[18+i][1] for i in range(6)]; tubo([[a[k] for k in range(0, 20, 2)] for a in ([B[13][1], B[15][1]] if PERS == 'bento' else [])+[B[17][1], pal[3], pal[5]]], LUVA[0] if LUVA else 0); base = []; g0 = len(F)
    for n in range(5):            # quatro dedos e o polegar: losango na base, articulacoes, ponta
        d = B[24+10*n:34+10*n]; q = tubo([[a[k] for k in (0, 2, 4, 6)] for a in [d[0][0]]+[d[i][1] for i in (3, 6, 8)]]); MX.update(engorda(P, q[1:], 1.1))
        if LUVA:                 # luva ate a primeira junta; dali em diante, garra
            M[-12:] = [LUVA[0]]*4+[LUVA[1]]*8; dz = P[q[3]].mean(0)-P[q[2]].mean(0); MX.update(engorda(P, [q[2]], 1.25)); MX.update({i: P[q[3]].mean(0)+dz*.5+(P[i]-P[q[3]].mean(0))*.2 for i in q[3]})
        F.append(q[-1]); M.append(LUVA[1] if LUVA else 0); base += [q[0]]*(n < 4)
    for a, b in zip(base, base[1:]): F += [[a[1], b[1], a[2]], [a[3], a[2], b[3]]]; M += [LUVA[0] if LUVA else 0]*2       # entre os dedos
    pe = [C[1] for C in LG[l*102+74:l*102+102]]; oito = list(range(0, 24, 3)); vis = [i for i in range(19) if all(no_corpo(k) is not None for k in pe[i])]
    if LOOK: [tubo([[pe[i][k] for k in oito] for i in R_], m_, e_) for R_, m_, e_ in PERNAS]; continue
    if len(vis) < 2: continue
    S = escolhe([np.array([[P[no_corpo(pe[i][k])] for k in oito] for i in vis])], 7 if PERS == 'kaela' else 2)[0]; tubo([[pe[vis[i]][k] for k in oito] for i in S], 4 if PERS == 'kaela' else 0, 1.035 if PERS == 'kaela' else .97)
VC = [0, 3, 6, 10, 13, 16, 19, 22, 26, 29]
for f in grade(lambda a, b: g['tr'][a, b], [0, 1, 2] if LOOK else [0, 2, 3, 4], VC)[0]:
    q = [no_corpo(i) for i in f]
    if None not in q: F.append(q); M.append(0)
MX.update(engorda(P, [[i for i in (no_corpo(g['tr'][r_, c_]) for c_ in VC) if i is not None] for r_ in ((2,) if LOOK else (3, 4))], .93)); MENINO or LOOK or MX.update({i: q*[.88, 1, 1] for i, q in MX.items() if .15 < q[2]+1.9 < .9 and abs(q[0]) < 1.4 and .5 < abs(q[0])}); troca(corpo, F, mat=M, mexe=MX)       # o peito fica por dentro do moletom

if LOOK: exec(ler('leve/fantasias.py')); exec(ler('leve/look_%s.py' % LOOK).split('# ---------- pecas')[1])
else: exec(ler('leve/roupa_atual.py'))

print('TRIANGULOS', json.dumps(CONTA)); print('TOTAL', sum(CONTA.values())); bpy.ops.wm.save_as_mainfile(filepath=SAIDA, copy=True)
