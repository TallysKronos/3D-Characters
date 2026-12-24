# Cabelo da personagem B: mechas tracadas sobre refs_b/ e projetadas numa casca 3D. Executado dentro de cabeca_v6.py
# casca: metade de cima = elipsoide; metade de baixo = secoes horizontais lidas da frente (W), franja (F) e costas (B)
CY, TOPO = 430., 445.
WT = [(430,1.20),(550,1.25),(650,1.265),(750,1.245),(870,1.15),(930,1.03),(975,.88),(1030,.72)]
FT = [(430,1.12),(530,1.04),(640,1.0),(800,1.0),(1030,.9)]
BT = [(430,1.13),(550,1.10),(650,1.06),(800,1.0),(910,.83),(980,.62),(1030,.48)]
def rho(x, f, y):
    if y < CY: return math.sqrt((x/1.20)**2+(f/(1.12 if f > 0 else 1.13))**2+((CY-y)/TOPO)**2)
    return math.sqrt((x/I(y, WT))**2+(f/I(y, FT if f > 0 else BT))**2)
def projeta(x, f, y, l):            # leva o ponto para a casca e o afasta l (fracao do raio)
    r = max(1e-6, rho(x, f, y)); k = (1+l)/r
    return (x*k, f*k, CY+(y-CY)*k) if y < CY else (x*k, f*k, y)
def ponto(vista, px, y, l):         # px na vista -> ponto 3D da casca; vista 'X' = (x, f) direto, sem projetar
    if vista == 'X': return np.array([px[0], px[1], y])
    raio2 = max(0, 1-((CY-y)/TOPO)**2) if y < CY else 1
    W, F, B = (1.20, 1.12, 1.13) if y < CY else (I(y, WT), I(y, FT), I(y, BT))
    if vista in 'FB':
        x = (px-626.5)/400*(1 if vista == 'F' else -1); f = math.sqrt(max(0, raio2-(x/W)**2)); f *= F if vista == 'F' else -B
    else:
        f = (645-px)/400; x = W*math.sqrt(max(0, raio2-(f/(F if f > 0 else B))**2))*(1 if vista == 'L' else -1)
    return np.array(projeta(x, f, y, l))
# (nome, cor, lift, [(vista, px, py, meia largura), ...]) da raiz para a ponta; quinto valor opcional = lift naquele ponto
M_ = [
 # franja
 ('franja_fundo','N',.00,[('F',800,105,14),('F',650,190,75),('F',520,320,85),('F',410,430,52),('F',318,528,0)]),
 ('franja_longa','N',.03,[('F',805,95,14),('F',640,130,75),('F',450,235,100),('F',335,380,78),('F',280,500,42),('F',297,612,0)]),
 ('franja_ponta','N',.055,[('F',815,110,14),('F',775,215,52),('F',705,345,66),('F',615,455,42),('F',508,538,0)]),
 # topo e pontas soltas
 ('topo_tira','N',.10,[('F',850,45,12),('F',700,15,42),('F',480,60,62),('F',310,165,56),('X',(-1.06,.50),285,36),('X',(-1.21,.46),376,0)]),
 ('topo_virada','N',.05,[('F',835,70,12),('F',620,60,55),('F',400,170,80),('F',285,300,68),('X',(-1.08,.44),400,52),('X',(-1.25,.36),470,36),('X',(-1.46,.28),477,0)]),
 # lado esquerdo dela (risca e presilha)
 ('painel_esq','N',.0,[('X',(0,0),0,0),('X',(.59,.65),205,60),('X',(.87,.50),330,62),('X',(.99,.24),440,58),('X',(.99,.02),508,40),('X',(1.0,-.20),548,24),('X',(1.0,-.36),600,0)]),
 ('costeleta_esq','N',.0,[('X',(.95,.34),370,42),('X',(.955,.25),465,46),('X',(.91,.18),560,29),('X',(.82,.115),656,0)]),
 ('lado1_esq','N',.03,[('L',780,160,14),('L',785,330,66),('L',784,500,58),('L',780,660,40),('L',752,780,28),('L',692,868,0)]),
 ('lado2_esq','N',.00,[('L',800,150,14),('L',870,330,58),('L',892,520,68),('L',890,690,66),('L',850,850,50),('L',747,980,0)]),
 ('lado3_esq','N',.02,[('L',830,130,14),('L',940,330,52),('L',1000,520,54),('L',1010,690,48),('L',980,850,42),('L',884,980,0)]),
 ('solta1_esq','N',.0,[('F',860,75,14),('X',(1.0,-.10),215,54),('X',(1.17,-.20),420,50),('X',(1.29,-.28),590,42),('X',(1.32,-.33),700,30),('X',(1.27,-.37),816,0)]),
 ('solta2_esq','N',.09,[('L',850,65,12),('L',1000,250,44),('L',1075,450,40),('L',1095,620,34),('L',1085,740,24),('L',1055,834,0)]),
 # lado direito dela
 ('costeleta_dir','N',.0,[('X',(-.95,.34),370,42),('X',(-.955,.25),465,46),('X',(-.91,.18),560,29),('X',(-.82,.115),656,0)]),
 ('painel_dir','N',.0,[('X',(0,0),0,0),('X',(-.59,.65),205,60),('X',(-.87,.50),330,62),('X',(-.99,.24),440,58),('X',(-.99,.02),508,40),('X',(-1.0,-.20),548,24),('X',(-1.0,-.36),600,0)]),
 ('lado1_dir','N',.03,[('R',760,100,40),('R',785,330,68),('R',784,500,58),('R',780,660,42),('R',752,780,28),('R',692,868,0)]),
 ('lado2_dir','N',.00,[('R',800,100,40),('R',870,330,58),('R',892,520,68),('R',890,690,66),('R',850,850,50),('R',747,985,0)]),
 ('lado3_dir','N',.02,[('R',830,100,40),('R',940,330,52),('R',1000,520,54),('R',1010,690,48),('R',980,850,42),('R',884,985,0)]),
 ('solta1_dir','N',.0,[('F',400,130,40),('X',(-1.05,-.10),300,56),('X',(-1.22,-.20),510,50),('X',(-1.31,-.28),680,42),('X',(-1.28,-.33),800,24),('X',(-1.19,-.36),886,0)]),
 # costas
 ('costas_meio','N',.03,[('B',430,100,14),('B',520,320,90),('B',600,540,108),('B',630,740,104),('B',638,900,74),('B',622,1024,0)]),
 ('costas_dir','N',.015,[('B',440,95,14),('B',640,200,86),('B',780,380,102),('B',832,580,104),('B',808,760,88),('B',758,890,54),('B',692,988,0)]),
 ('costas_esq','N',.00,[('B',420,105,14),('B',400,330,66),('B',430,520,82),('B',470,700,78),('B',495,850,54),('B',533,982,0)]),
 ('costas_esq2','N',.01,[('B',410,105,12),('B',300,300,62),('B',270,500,62),('B',290,680,52),('B',320,810,36),('B',388,920,0)]),
 ('costas_solta','N',.075,[('B',450,85,14),('B',720,120,60),('B',900,300,62),('B',975,490,46),('B',1005,640,30),('B',1014,764,0)]),
 ('costas_dir2','N',.00,[('B',700,150,40),('B',880,400,58),('B',940,600,54),('B',925,760,42),('B',850,920,0)]),
]
for s_, v_ in (('esq','L'),('dir','R')):      # camada de dentro, verde-menta
    M_ += [('menta1_'+s_,'M',-.10,[(v_,815,540,6),(v_,793,660,34),(v_,752,790,42),(v_,685,895,34),(v_,565,978,0)]), ('menta2_'+s_,'M',-.08,[(v_,840,540,6),(v_,815,660,40),(v_,785,800,48),(v_,735,910,34),(v_,638,980,0)]), ('menta3_'+s_,'M',-.08,[(v_,945,560,6),(v_,935,690,42),(v_,918,830,42),(v_,872,920,27),(v_,783,976,0)])]
for q_ in (0, 1):
    e_ = (lambda p: 1253-p) if q_ else (lambda p: p)
    M_ += [('menta4_%d'%q_,'M',-.08,[('B',e_(420),540,6),('B',e_(415),680,48),('B',e_(430),880,36),('B',e_(497),981,0)]), ('menta5_%d'%q_,'M',-.08,[('B',e_(300),540,6),('B',e_(290),680,48),('B',e_(328),880,42),('B',e_(423),990,0)])]
RZ = projeta(.36, -.06, 30, 0)      # redemoinho: raiz comum de todas as mechas
NL, NC = 34, 10; HV, HF, HN, HT, HM = [], [], [], [], []; CADEIAS = []
def curva(P, n):                    # Catmull-Rom com parametro por comprimento de corda
    P = np.array(P, float); d = np.r_[0, np.cumsum(np.sqrt(np.linalg.norm(np.diff(P[:, :3]/[1, 1, 400], axis=0), axis=1)))]; t = np.linspace(0, d[-1], n); out = np.empty((n, P.shape[1]))
    m = np.gradient(P, d, axis=0)
    for i, u in enumerate(t):
        k = min(len(d)-2, max(0, np.searchsorted(d, u, 'right')-1)); h = d[k+1]-d[k]; s = (u-d[k])/h
        out[i] = (2*s**3-3*s**2+1)*P[k]+(s**3-2*s**2+s)*h*m[k]+(-2*s**3+3*s**2)*P[k+1]+(s**3-s**2)*h*m[k+1]
    return out
R3 = lambda p: np.array([p[0], -p[1], (600-p[2])/400])           # (x, f, py) -> Blender
for nome, cor, l0, pts in M_:
    P = [np.r_[ponto(q[0], q[1], q[2], 0), q[3], q[4] if len(q) > 4 else rho(*ponto(q[0], q[1], q[2], 0))-1+l0 if q[0] == 'X' else l0] for q in pts]
    if cor == 'N' and nome[:9] != 'costeleta': P[0] = np.r_[RZ, 16, max(l0, .0)]
    C = curva(P, NL); C[:, 3] = np.maximum(0, C[:, 3]); C[-1, 3] = 0
    c3 = np.array([R3(projeta(*c[:3], c[4])) for c in C]); b0 = len(HV)
    T = np.gradient(c3, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); anel = []
    for i, c in enumerate(C):
        rad = np.array([c3[i][0], c3[i][1], max(0, c3[i][2]-Z(CY))]); rad /= np.linalg.norm(rad); lado_ = np.cross(T[i], rad); lado_ /= max(1e-6, np.linalg.norm(lado_)); hw = c[3]/400; esp = min(.085, .55*hw)
        for j in range(NC):
            a = 2*math.pi*j/NC; u, v = math.cos(a), math.sin(a); q = c3[i]+lado_*hw*u; k = projeta(q[0], -q[1], 600-400*q[2], c[4]+esp*(max(0, v)**.8 if v > 0 else .30*v))
            HV.append(R3(k)); n = rad*(.75+.25*v)+lado_*.45*u; HN.append(n/np.linalg.norm(n)); HT.append(i/(NL-1)); HM.append(len(CADEIAS))
    HF += [(cor, (b0+i*NC+j, b0+i*NC+(j+1) % NC, b0+(i+1)*NC+(j+1) % NC, b0+(i+1)*NC+j)) for i in range(NL-1) for j in range(NC)]; HF.append((cor, tuple(b0+j for j in range(NC))[::-1]))
    CADEIAS.append(dict(nome=nome, pontos=[c3[int(round(t*(NL-1)))].tolist() for t in (.40, .62, .82, 1.)]))
def tom2(nome, claro, escuro):
    m = PELE.copy(); m.name = nome; r_ = next(x for x in m.node_tree.nodes if x.type == 'VALTORGB').color_ramp; r_.elements[0].color = lin(escuro); r_.elements[1].color = lin(claro); m.diffuse_color = lin(claro); m['claro'] = claro; m['escuro'] = escuro; return m
CAB, MEN = tom2('Cabelo', '322F4C', '26233A'), tom2('Mecha', '9CDBAF', '7FC598'); cabelo_objs = []
for nome, cor, mat in (('Cabelo_Marinho', 'N', CAB), ('Cabelo_Menta', 'M', MEN)):
    F = [f for c, f in HF if c == cor]; usa = sorted({i for f in F for i in f}); ix = {v: k for k, v in enumerate(usa)}
    ob = mkobj(nome, [HV[i] for i in usa], [tuple(ix[i] for i in f) for f in F], [mat, LINHA], False)
    bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(ob.data); bm.free()
    ob.data.attributes.new('sombra', 'FLOAT', 'POINT'); ob.data.attributes.new('ao_longo', 'FLOAT', 'POINT').data.foreach_set('value', [HT[i] for i in usa]); ob.data.attributes.new('mecha', 'INT', 'POINT').data.foreach_set('value', [HM[i] for i in usa])
    ob.data.normals_split_custom_set_from_vertices([tuple(HN[i]) for i in usa]); cabelo_objs.append(ob)
# touca: copia do cranio ate a linha do cabelo, para nao aparecer pele entre as mechas
LC = [(0,205),(25,212),(45,235),(62,320),(78,470),(98,548),(112,760),(135,860),(180,890)]
falta_ = [600-400*v[2]-I(math.degrees(math.atan2(abs(v[0]), -v[1])), LC) for v in verts]       # < 0: dentro da linha do cabelo
mant = [f for f in faces if any(falta_[i] < 0 for i in f)]; usa = sorted({i for f in mant for i in f}); ix = {v: k for k, v in enumerate(usa)}; TV = {i: np.array(verts[i])+N0[i]*.03 for i in usa}
viz_ = {i: set() for i in usa}; [viz_[a].add(b) for f in mant for a in f for b in f if a != b]
for i in usa:           # vertices de fora deslizam ate a linha: borda lisa
    if falta_[i] >= 0:
        k = min([q for q in viz_[i] if falta_[q] < 0], key=lambda q: np.linalg.norm(np.array(verts[q])-verts[i])); t = falta_[i]/(falta_[i]-falta_[k]); TV[i] = (np.array(verts[i])+N0[i]*.004)*(1-t)+(np.array(verts[k])+N0[k]*.03)*t
touca = mkobj('Touca', [TV[i] for i in usa], [tuple(ix[i] for i in f) for f in mant], [CAB], False); touca.data.attributes.new('sombra', 'FLOAT', 'POINT'); touca.data.normals_split_custom_set_from_vertices([tuple(N0[i]) for i in usa])
# forro: cortina de dentro, da orelha ate a nuca
fv, ff = [], []; NA_, NB_ = 40, 6
for i in range(NA_+1):
    th = math.radians(100+160*i/NA_)
    for j in range(NB_+1): y = 440+(870-440-60*abs(math.sin(th*6)))*j/NB_; fv.append(R3((.84*I(y, WT)*math.sin(th), .86*I(y, BT)*math.cos(th), y)))
ff = [(a*(NB_+1)+b, a*(NB_+1)+b+1, (a+1)*(NB_+1)+b+1, (a+1)*(NB_+1)+b) for a in range(NA_) for b in range(NB_)]
FOR = tom2('Forro', '201E30', '191727'); forro = mkobj('Forro', fv, ff, [FOR], False); forro.data.attributes.new('sombra', 'FLOAT', 'POINT')
# casco: calota marinho logo abaixo das mechas, fecha frestas no topo
kv, kf = [], []
for i in range(13):
    for j in range(48):
        th = 2*math.pi*j/48; lim = I(math.degrees(abs(math.atan2(math.sin(th), math.cos(th)))), [(0,120),(45,190),(80,330),(110,430),(180,430)])
        c_ = math.sqrt(max(0, 1-((CY-(CY-TOPO+(lim-CY+TOPO)*(i/12)**2))/TOPO)**2)); y = CY-TOPO+(lim-CY+TOPO)*(i/12)**2; x = 1.2*c_*math.sin(th); f = (1.12 if math.cos(th) > 0 else 1.13)*c_*math.cos(th); kv.append(R3(projeta(x, f, y, .02)))
kf = [(i*48+j, (i+1)*48+j, (i+1)*48+(j+1) % 48, i*48+(j+1) % 48) for i in range(12) for j in range(48)]
casco = mkobj('Casco', kv, kf, [CAB], False); bm = bmesh.new(); bm.from_mesh(casco.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
if sum(f.normal.z for f in bm.faces) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
bm.to_mesh(casco.data); bm.free(); casco.data.attributes.new('sombra', 'FLOAT', 'POINT')
# presilha de gato
GX = np.array(projeta(.87, .50, 262, .07)); gp = R3(GX); n_ = np.array([gp[0]*.80, gp[1]-.38, .22*(gp[2]-Z(CY))]); n_ /= np.linalg.norm(n_); dx = np.cross([0, 0, 1], n_); dx /= np.linalg.norm(dx); dy = np.cross(n_, dx); GW, GH = .88*164/400, .88*170/400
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
