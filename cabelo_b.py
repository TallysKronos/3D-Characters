# Cabelo da personagem B: mechas tracadas sobre refs_b/ e projetadas numa casca 3D. Executado dentro de cabeca_v6.py
# casca: metade de cima = elipsoide; metade de baixo = secoes horizontais lidas da frente (W), franja (F) e costas (B)
CY, TOPO = 430., 445.
WT = [(430,1.20),(550,1.25),(650,1.265),(750,1.245),(870,1.15),(930,1.03),(975,.88),(1030,.72)]
FT = [(430,1.12),(530,1.04),(640,1.0),(800,1.0),(1030,.9)]
BT = [(430,1.13),(550,1.10),(650,1.06),(800,1.0),(910,.83),(980,.62),(1030,.48)]
def suaviza(pts):                   # tabela lisa no lugar de trechos retos (contorno sem facetas)
    y = np.arange(380, 1101, 5.); v = np.interp(y, [p[0] for p in pts], [p[1] for p in pts])
    for _ in range(3): v = np.convolve(np.pad(v, 9, 'edge'), np.ones(19)/19, 'valid')
    return list(zip(y, v))
WT, FT, BT = map(suaviza, (WT, FT, BT))
def rho(x, f, y):
    if y < CY: return math.sqrt((x/WT[10][1])**2+(f/(FT[10][1] if f > 0 else BT[10][1]))**2+((CY-y)/TOPO)**2)
    return math.sqrt((x/I(y, WT))**2+(f/I(y, FT if f > 0 else BT))**2)
def projeta(x, f, y, l):            # leva o ponto para a casca e o afasta l (fracao do raio)
    r = max(1e-6, rho(x, f, y)); k = (1+l)/r
    return (x*k, f*k, CY+(y-CY)*k) if y < CY else (x*k, f*k, y)
def ponto(vista, px, y, l):         # px na vista -> ponto 3D da casca; vista 'X' = (x, f) direto, sem projetar
    if vista == 'X': return np.array([px[0], px[1], y])
    raio2 = max(0, 1-((CY-y)/TOPO)**2) if y < CY else 1
    W, F, B = (WT[10][1], FT[10][1], BT[10][1]) if y < CY else (I(y, WT), I(y, FT), I(y, BT))
    if vista in 'FB':
        x = (px-626.5)/400*(1 if vista == 'F' else -1); f = math.sqrt(max(0, raio2-(x/W)**2)); f *= F if vista == 'F' else -B
    else:
        f = (645-px)/400; x = W*math.sqrt(max(0, raio2-(f/(F if f > 0 else B))**2))*(1 if vista == 'L' else -1)
    return np.array(projeta(x, f, y, l))
# (nome, cor, lift, [(vista, px, py, meia largura[, lift]), ...]) da raiz para a ponta. vista 'X' = ((x, f), y) direto no espaco
M_ = [
 # franja: laminas largas saindo do redemoinho
 ('franja_fundo','N',.0,[('F',700,170,60),('F',570,320,98),('F',470,412,60),('F',385,472,0)]),
 ('franja_longa','N',.035,[('F',700,105,50),('F',530,200,112),('F',392,332,116),('F',308,462,72),('F',274,545,38),('F',302,614,0)]),
 ('franja_ponta','N',.06,[('F',800,150,34),('F',748,240,72),('F',672,350,84),('F',596,447,52),('F',500,537,0)]),
 # duas laminas por cima do topo
 ('topo_virada','N',.055,[('F',650,85,62),('F',440,180,92),('F',298,320,90),('X',(-1.06,.42),415,60),('X',(-1.24,.34),470,34),('X',(-1.47,.26),474,0)]),
 ('topo_tira','N',.08,[('F',705,18,50),('F',510,45,72,.10),('F',335,135,74,.10),('X',(-1.03,.46),255,48),('X',(-1.17,.44),330,26),('X',(-1.22,.45),386,0)]),
]
for s_, q in (('esq', 1), ('dir', -1)):
    V = 'L' if q > 0 else 'R'; X = lambda x, f: (q*x, f)
    M_ += [
     ('painel_'+s_,'N',.0,[('X',X(.60,.64),200,66),('X',X(.86,.48),325,80),('X',X(.985,.22),440,78),('X',X(1.005,.0),520,50),('X',X(1.0,-.2),578,26),('X',X(.98,-.34),632,0)]),
     ('painel2_'+s_,'N',.018,[('X',X(.80,.40),190,84),('X',X(1.0,.20),330,96),('X',X(1.07,-.04),455,78),('X',X(1.07,-.24),565,42),('X',X(1.01,-.40),672,0)]),
     ('costeleta_'+s_,'N',.0,[('X',X(.94,.36),345,46),('X',X(.955,.30),455,56),('X',X(.935,.225),555,37),('X',X(.875,.115),664,0)]),
     ('lado0_'+s_,'N',.012,[(V,672,190,92),(V,722,350,96),(V,752,480,72),(V,772,590,40),(V,782,700,0)]),
     ('lado1_'+s_,'N',.03,[(V,785,300,84),(V,818,510,84),(V,812,680,66),(V,772,800,42),(V,688,872,0)]),
     ('lado2_'+s_,'N',.005,[(V,850,300,88),(V,912,520,98),(V,914,700,90),(V,866,862,62),(V,742,984,0)]),
     ('lado3_'+s_,'N',.02,[(V,930,300,90),(V,1012,520,106),(V,1020,700,106),(V,985,862,76),(V,868,986,0)])]
M_ += [
 ('solta1_esq','N',.0,[('X',(.98,-.24),225,72),('X',(1.15,-.42),420,78),('X',(1.29,-.50),590,68),('X',(1.34,-.50),710,44),('X',(1.24,-.36),820,0)]),
 ('solta2_esq','N',.07,[('L',980,220,66),('L',1078,430,72,.08),('L',1110,610,58,.10),('L',1105,735,34,.12),('L',1055,838,0,.12)]),
 ('solta3_esq','N',.05,[('L',900,120,56),('L',1050,290,62,.075),('L',1118,440,40,.11),('L',1150,574,0,.17)]),
 ('solta1_dir','N',.0,[('X',(-1.04,.20),290,74),('X',(-1.21,.16),500,82),('X',(-1.335,.12),680,68),('X',(-1.315,.12),795,43),('X',(-1.175,.18),892,0)]),
 # costas
 ('costas_esq','N',.0,[('B',415,260,92),('B',415,480,118),('B',448,700,124),('B',478,865,88),('B',528,984,0)]),
 ('costas_dir','N',.015,[('B',690,200,112),('B',830,420,126),('B',858,640,124),('B',812,835,96),('B',688,988,0)]),
 ('costas_meio','N',.035,[('B',530,250,100),('B',605,480,122),('B',636,700,116),('B',640,880,78),('B',622,1026,0)]),
 ('costas_solta','N',.065,[('B',790,90,60),('B',950,270,76),('B',1026,470,68),('B',1042,640,44),('B',1010,768,0)]),
]
# camada de dentro, verde-menta: laminas largas e sobrepostas que fecham para baixo do queixo
for s_, q in (('esq', 1), ('dir', -1)):
    for n_, l in enumerate(([(.90,-.32,655,6),(.92,-.29,775,52),(.88,-.14,880,60),(.55,.14,984,0)], [(.92,-.44,655,8),(.97,-.43,780,74),(.86,-.30,900,64),(.72,-.06,990,0)], [(.86,-.62,665,8),(.92,-.64,795,78),(.80,-.56,912,62),(.64,-.38,986,0)],
                             [(.68,-.80,680,8),(.72,-.86,805,76),(.62,-.76,915,58),(.50,-.60,988,0)], [(.46,-.93,690,8),(.48,-.98,815,66),(.41,-.85,925,48),(.32,-.66,984,0)])):
        M_.append((f'menta{n_+1}_{s_}', 'M', .0, [('X', (q*x*k_, f*(k_ if f < 0 else 1)), y, w) for k_ in ((.95, .93, .84, .82, .80)[n_],) for x, f, y, w in l]))
RZ = projeta(.47, .20, 50, 0)      # redemoinho: raiz comum
NL, NU = 40, 7; NC = NU+2; HV, HF, HN, HT, HM, HUV = [], [], [], [], [], []; CADEIAS = []
CW, CH, COLS, ROWS = 256, 640, 8, 4      # ate 31 mechas por cor
assert len([1 for m in M_ if m[1] == 'N']) < 32
CW, CH, COLS, ROWS = 256, 640, 8, 4; ATLAS = {c: np.zeros((CH*ROWS, CW*COLS, 3), 'f4') for c in 'NM'}; CEL = {'N': 0, 'M': 0}
hx = lambda h: np.array([int(h[i:i+2], 16)/255 for i in (0, 2, 4)])
CORES = {'N': ('34314F', '1D1A2C', '45426B', '100C16'), 'M': ('9FDEB6', '74BE97', 'BDEFCF', '3E8A67')}       # base, cunha, brilho, fio
BRILHO = False      # o conceito nao tem faixa de brilho; ligada, parece uma fita
def pinta(cor, n, hw, yy):          # uma celula do atlas por mecha: linhas = comprimento (raiz em cima), colunas = largura
    rg = np.random.default_rng(n*7+(3 if cor == 'M' else 0)); base_, cun, bri, fio = map(hx, CORES[cor]); t = ((np.arange(CH)+.5)/CH)[:, None]; u = ((np.arange(CW)+.5)/CW)[None]
    hwt = np.interp(t, np.linspace(0, 1, NL), np.maximum(hw, 1.)); ti = t[:, 0]*(NL-1); i0 = np.minimum(NL-2, ti.astype(int)); w0 = (ti-i0)[:, None]; yl = yy[i0]*(1-w0)+yy[i0+1]*w0; uv_ = (UO+1)/2; y = np.stack([np.interp(u[0], uv_, l) for l in yl]); px = (u-.5)*2*hwt; aa = 2*hwt/CW*1.2          # px = distancia ao centro, em px do desenho
    im = np.broadcast_to(base_, (CH, CW, 3)).copy(); mix = lambda im, c, m: im*(1-m[..., None])+c*m[..., None]; borda = lambda d: np.clip(d/aa+.5, 0, 1)*np.ones((CH, CW))
    if cor == 'N':
        gr = np.gradient(y, axis=0)*CH/np.maximum(1, 2*hwt*0+900); e_ = np.clip(1-((u-.5)/.40)**2, 0, 1)**.5; yc = 222+(n*37 % 17)+34*(u-.5)**2*4*.6; k = (e_*(13+3*np.cos(u*13+n))-np.abs(y-yc)); lat = (.40-np.abs(u-.5))*2*hwt      # brilho serrilhado, na mesma altura em volta da cabeca
        if BRILHO: im = mix(im, bri, borda(np.minimum(k, lat)))
    sg = 1 if n % 2 else -1
    w_ = np.interp(t, [0, .10, .30, .52], [.95, .42, .16, 0])*hwt; im = mix(im, cun, borda(w_-(hwt-sg*px))*(t < .53)) if cor == 'N' else mix(im, cun, borda(np.interp(t, [0, .30, .62, .85], [2.2, .95, .30, 0])*hwt-(hwt-sg*px)))
    for q in range(3 if cor == 'N' else 1):          # fios que afinam nas duas pontas
        a, b = [(.34, .76), (.54, .93), (.16, .44)][q]; a += rg.uniform(-.05, .05); b += rg.uniform(-.04, .04); s0 = np.clip((t-a)/(b-a), 0, 1); c0 = [.34, -.30, -.12][q]*sg; c1 = [.12, .02, -.40][q]*sg
        lw = 2.6*np.sin(np.pi*s0)**.8; im = mix(im, fio if q != 1 else cun, borda(lw-np.abs(px-hwt*(c0+(c1-c0)*s0+.10*sg*np.sin(np.pi*s0))))*((t > a) & (t < b)))
    r, c = divmod(CEL[cor], COLS); ATLAS[cor][r*CH:(r+1)*CH, c*CW:(c+1)*CW] = im; CEL[cor] += 1
    return lambda uu, tt: ((c+.015+.97*uu)*CW/(CW*COLS), 1-(r+.004+.992*tt)*CH/(CH*ROWS))
ESCURO = ((COLS-.5)/COLS, .5/ROWS)       # ultima celula: cor de sombra, usada no lado de dentro
for c_ in 'NM': ATLAS[c_][-CH:, -CW:] = hx(CORES[c_][1])
DENTRO = lambda a, t: ((COLS-2+.02+.96*a/(NC-NU+1))/COLS, (1-.004-.992*t)/ROWS)       # celula do lado de dentro da menta: azul escuro em cima, menta embaixo, divisa em pontas
_t = ((np.arange(CH)+.5)/CH)[:, None]; _u = ((np.arange(CW)+.5)/CW)[None]; _m = np.clip((_t-(.50+.26*np.abs(((_u*1.5+.15) % 1)*2-1)**1.4))*CH/2+.5, 0, 1)[..., None]
ATLAS['M'][-CH:, -2*CW:-CW] = hx(CORES['N'][1])*(1-_m)+hx(CORES['M'][1])*_m
def curva(P, n):                    # Catmull-Rom com parametro por comprimento de corda
    P = np.array(P, float); d = np.r_[0, np.cumsum(np.sqrt(np.linalg.norm(np.diff(P[:, :3]/[1, 1, 400], axis=0), axis=1)))]; t = np.linspace(0, d[-1], n); out = np.empty((n, P.shape[1]))
    m = np.gradient(P, d, axis=0)
    for i, u in enumerate(t):
        k = min(len(d)-2, max(0, np.searchsorted(d, u, 'right')-1)); h = d[k+1]-d[k]; s = (u-d[k])/h
        out[i] = (2*s**3-3*s**2+1)*P[k]+(s**3-2*s**2+s)*h*m[k]+(-2*s**3+3*s**2)*P[k+1]+(s**3-s**2)*h*m[k+1]
    return out
R3 = lambda p: np.array([p[0], -p[1], (600-p[2])/400])           # (x, f, py) -> Blender
UO = np.sin(np.linspace(-1, 1, NU)*math.pi/2)
for num, (nome, cor, l0, pts) in enumerate(M_):
    P = [np.r_[ponto(q[0], q[1], q[2], 0), q[3], q[4] if len(q) > 4 else rho(*ponto(q[0], q[1], q[2], 0))-1+l0 if q[0] == 'X' else l0] for q in pts]
    if cor == 'N' and nome[:9] != 'costeleta': P.insert(0, np.r_[RZ, 18, -.03])
    C = curva(P, NL); C[:, 3] = np.maximum(0, C[:, 3]); C[-1, 3] = 0
    for _ in range(3): C[1:-1] = (C[:-2]+2*C[1:-1]+C[2:])/4          # tira quinas da curva
    c3 = np.array([R3(projeta(*c[:3], c[4])) for c in C]); b0 = len(HV);
    T = np.gradient(c3, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True)
    for i, c in enumerate(C):
        rad = np.array([c3[i][0], c3[i][1], max(0, c3[i][2]-Z(CY))]); rad /= np.linalg.norm(rad); lado_ = np.cross(T[i], rad); lado_ /= max(1e-6, np.linalg.norm(lado_)); hw = c[3]/400; esp = min(.075, .42*hw); fu = 1.3 if nome[:4] == 'topo' else .25
        for j in range(NC):
            u, v = (UO[j], esp*max(0, 1-UO[j]**2)**.6) if j < NU else ((.55, -fu*esp) if j == NU else (-.55, -fu*esp))
            q = c3[i]+lado_*hw*u; HV.append(R3(projeta(q[0], -q[1], 600-400*q[2], c[4]+v)))
            n = rad+lado_*.42*u if j < NU else -rad; HN.append(n/np.linalg.norm(n)); HT.append(i/(NL-1)); HM.append(len(CADEIAS))
    uvf = pinta(cor, num, C[:, 3], np.array([[600-400*HV[b0+i*NC+j][2] for j in range(NU)] for i in range(NL)]))
    for i in range(NL-1):
        for j in range(NC):
            j2 = (j+1) % NC; HF.append((cor, (b0+i*NC+j, b0+i*NC+j2, b0+(i+1)*NC+j2, b0+(i+1)*NC+j)))
            HUV.append([uvf((UO[a]+1)/2, b/(NL-1)) for a, b in ((j, i), (j2, i), (j2, i+1), (j, i+1))] if j < NU-1 else [DENTRO(a, b/(NL-1)) for a, b in ((j-NU+1, i), (j-NU+2, i), (j-NU+2, i+1), (j-NU+1, i+1))] if cor == 'M' else [ESCURO]*4)
    CADEIAS.append(dict(nome=nome, pontos=[c3[int(round(t*(NL-1)))].tolist() for t in (.40, .62, .82, 1.)]))
def tom2(nome, claro, escuro):
    m = PELE.copy(); m.name = nome; r_ = next(x for x in m.node_tree.nodes if x.type == 'VALTORGB').color_ramp; r_.elements[0].color = lin(escuro); r_.elements[1].color = lin(claro); m.diffuse_color = lin(claro); m['claro'] = claro; m['escuro'] = escuro
    next(x for x in m.node_tree.nodes if x.type == 'MIX').inputs[7].default_value = lin(escuro); return m
def pintado(nome, cor, mult):       # textura x (luz ou sombra)
    a = ATLAS[cor]; im = bpy.data.images.new(nome, a.shape[1], a.shape[0]); im.pixels.foreach_set(np.dstack([a[::-1], np.ones(a.shape[:2], 'f4')]).astype('f4').ravel()); im.pack(); m = tom2(nome, 'FFFFFF', mult); n = m.node_tree
    t = n.nodes.new('ShaderNodeTexImage'); t.image = im; x = n.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; e = next(q for q in n.nodes if q.type == 'EMISSION'); ant = e.inputs[0].links[0].from_socket
    n.links.new(ant, x.inputs[6]); n.links.new(t.outputs[0], x.inputs[7]); n.links.new(x.outputs[2], e.inputs[0]); return m
LINHA_C = base('Contorno_Cabelo', '100C16', True)[0]
CAB, MEN = pintado('Cabelo', 'N', 'ACA8B8'), pintado('Mecha', 'M', 'C4DCD0'); cabelo_objs = []
for nome, cor, mat in (('Cabelo_Marinho', 'N', CAB), ('Cabelo_Menta', 'M', MEN)):
    FU = [(f, w) for (c, f), w in zip(HF, HUV) if c == cor]; usa = sorted({i for f, _ in FU for i in f}); ix = {v: k for k, v in enumerate(usa)}
    ob = mkobj(nome, [HV[i] for i in usa], [tuple(ix[i] for i in f)[::-1] for f, _ in FU], [mat, LINHA_C], False); L_ = ob.data.uv_layers.new(); L_.data.foreach_set('uv', np.array([w[::-1] for _, w in FU], 'f4').ravel())
    # confere o lado de fora pela maioria e inverte se preciso
    fora = np.mean([np.dot(p.normal[:], HN[usa[p.vertices[0]]]) > 0 for p in ob.data.polygons if p.area > 1e-7]); print('CABELO', nome, 'faces para fora %.2f' % fora)
    if fora < .5: ob.data.flip_normals()
    ob.data.attributes.new('sombra', 'FLOAT', 'POINT'); ob.data.attributes.new('ao_longo', 'FLOAT', 'POINT').data.foreach_set('value', [HT[i] for i in usa]); ob.data.attributes.new('mecha', 'INT', 'POINT').data.foreach_set('value', [HM[i] for i in usa])
    ob.data.normals_split_custom_set_from_vertices([tuple(HN[i]) for i in usa]); cabelo_objs.append(ob)
TOU = tom2('Touca', '34314F', '26233A')
# touca: copia do cranio ate a linha do cabelo, para nao aparecer pele entre as mechas
LC = [(0,205),(25,212),(45,235),(62,320),(78,470),(98,548),(112,760),(135,860),(180,890)]
falta_ = [600-400*v[2]-I(math.degrees(math.atan2(abs(v[0]), -v[1])), LC) for v in verts]       # < 0: dentro da linha do cabelo
mant = [f for f in faces if any(falta_[i] < 0 for i in f)]; usa = sorted({i for f in mant for i in f}); ix = {v: k for k, v in enumerate(usa)}; TV = {i: np.array(verts[i])+N0[i]*.03 for i in usa}
viz_ = {i: set() for i in usa}; [viz_[a].add(b) for f in mant for a in f for b in f if a != b]
for i in usa:           # vertices de fora deslizam ate a linha: borda lisa
    if falta_[i] >= 0:
        k = min([q for q in viz_[i] if falta_[q] < 0], key=lambda q: np.linalg.norm(np.array(verts[q])-verts[i])); t = falta_[i]/(falta_[i]-falta_[k]); TV[i] = (np.array(verts[i])+N0[i]*.004)*(1-t)+(np.array(verts[k])+N0[k]*.03)*t
touca = mkobj('Touca', [TV[i] for i in usa], [tuple(ix[i] for i in f) for f in mant], [TOU], False); touca.data.attributes.new('sombra', 'FLOAT', 'POINT'); touca.data.normals_split_custom_set_from_vertices([tuple(N0[i]) for i in usa])
# forro: cortina de dentro, da orelha ate a nuca
fv, ff = [], []; NA_, NB_ = 40, 6
for i in range(NA_+1):
    th = math.radians(112+136*i/NA_)
    for j in range(NB_+1): y = 440+(870-440-60*abs(math.sin(th*6)))*j/NB_; fv.append(R3((.84*I(y, WT)*math.sin(th), .86*I(y, BT)*math.cos(th), y)))
ff = [(a*(NB_+1)+b, a*(NB_+1)+b+1, (a+1)*(NB_+1)+b+1, (a+1)*(NB_+1)+b) for a in range(NA_) for b in range(NB_)]
FOR = tom2('Forro', '1D1A2C', '191626'); forro = mkobj('Forro', fv, ff, [FOR], False); forro.data.attributes.new('sombra', 'FLOAT', 'POINT')
# casco: calota marinho logo abaixo das mechas, fecha frestas no topo
kv, kf = [], []
for i in range(13):
    for j in range(48):
        th = 2*math.pi*j/48; lim = I(math.degrees(abs(math.atan2(math.sin(th), math.cos(th)))), [(0,120),(45,190),(80,330),(110,430),(180,430)])
        c_ = math.sqrt(max(0, 1-((CY-(CY-TOPO+(lim-CY+TOPO)*(i/12)**2))/TOPO)**2)); y = CY-TOPO+(lim-CY+TOPO)*(i/12)**2; x = 1.2*c_*math.sin(th); f = (1.12 if math.cos(th) > 0 else 1.13)*c_*math.cos(th); kv.append(R3(projeta(x, f, y, -.02)))
kf = [(i*48+j, (i+1)*48+j, (i+1)*48+(j+1) % 48, i*48+(j+1) % 48) for i in range(12) for j in range(48)]
casco = mkobj('Casco', kv, kf, [tom2('Casco', '24213A', '1D1A2C')], False); bm = bmesh.new(); bm.from_mesh(casco.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
if sum(f.normal.z for f in bm.faces) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
bm.to_mesh(casco.data); bm.free(); casco.data.attributes.new('sombra', 'FLOAT', 'POINT')
# presilha de gato
GX = np.array(projeta(.87, .50, 262, .07)); gp = R3(GX); n_ = np.array([gp[0]*.80, gp[1]-1.05, .22*(gp[2]-Z(CY))]); n_ /= np.linalg.norm(n_); dx = np.cross([0, 0, 1], n_); dx /= np.linalg.norm(dx); dy = np.cross(n_, dx); GW, GH = .88*164/400, .88*170/400
from mathutils.bvhtree import BVHTree as BT_
from mathutils import Vector as V3_
sv_, sf_ = [tuple(v) for v in HV], [f for c, f in HF if c == 'N']
for o in (touca, casco): b_ = len(sv_); sv_ += [tuple(v.co) for v in o.data.vertices]; sf_ += [tuple(b_+q for q in f.vertices) for f in o.data.polygons]
arv = BT_.FromPolygons(sv_, sf_); gq = [(i/6-.5, j/6-.5) for i in range(7) for j in range(7)]; gh = []
for a, b in gq:                     # assenta a presilha: mede o cabelo embaixo dela e ajusta uma superficie suave
    o_ = gp+dx*GW*a+dy*GH*b+n_*1.; h_ = arv.ray_cast(V3_(o_), V3_(-n_), 2.); gh.append(1.-h_[3] if h_[0] is not None else np.nan)
gh = np.array(gh); A_ = np.array([[1, a, b, a*a, a*b, b*b] for a, b in gq]); bom = ~np.isnan(gh); cf = np.linalg.lstsq(A_[bom], gh[bom], rcond=None)[0]; g2 = A_@cf; g2 = .45*g2+.55*(cf[0]+A_[:, 1]*cf[1]*.6+A_[:, 2]*cf[2]*.6); g2 += max(0, np.max((gh-g2)[bom]))+.012
assert bom.all(), 'presilha fora do cabelo: %d de 49' % bom.sum()
print('PRESILHA CABELO embaixo de', int(bom.sum()), 'de 49 pontos; folga maxima', round(float(np.max((g2-gh)[bom])), 3))
gato = mkobj('Presilha', [gp+dx*GW*a+dy*GH*b+n_*h for (a, b), h in zip(gq, g2)], [(a*7+b, (a+1)*7+b, (a+1)*7+b+1, a*7+b+1) for a in range(6) for b in range(6)], [arte('Gato', 'camadas/gato.png')], False)
L_ = gato.data.uv_layers.new()
for l in gato.data.loops: L_.data[l.index].uv = (l.vertex_index//7/6, l.vertex_index % 7/6)
objs += cabelo_objs; decs += [touca, forro, casco, gato]
print('CABELO', len(M_), 'mechas', sum(2*len(o.data.polygons) for o in cabelo_objs), 'triangulos')
