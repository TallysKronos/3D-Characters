# Personagem B: cabeca v5 + cabelo_b.py. Uso: blender -b --python cabeca_v6.py -- <pasta> [cabelo|angulos|video]
# Unidades: 400 px = 1. x=(px-625)/400 | z=(600-py)/400 | f (para frente, = -y)=(645-px_perfil)/400
import bpy, bmesh, sys, os, math, json
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
A = sys.argv[sys.argv.index("--")+1:]; OUT = A[0]; MODO = A[1] if len(A) > 1 else 'folha'
PERS = os.environ.get('PERSONAGEM', 'b'); PASTA = '' if PERS == 'b' else PERS+'/'       # PERSONAGEM=kael ou bento: tudo o que e so dele fica na pasta com o nome dele
def script(n): return exec(compile(open(os.path.join(OUT, PASTA+n+('_b' if not PASTA else '')+'.py'), encoding='utf8').read(), n, 'exec'), globals())
def achar(arq): return PASTA+arq if PASTA and os.path.exists(os.path.join(OUT, PASTA+arq)) else arq       # arte propria, se houver; senao a da personagem B
PELE_CORES = dict(b=('FFD1B8', 'F0967A'), bento=('FEC9A4', 'D8926E')).get(PERS, ('FDD0B0', 'DCA184')); LINHA_COR = '4F2816' if PERS == 'b' else '2A1F26'; molda = lambda p: p
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
Z = lambda y: (600-y)/400
I = lambda x, pts: float(np.interp(x, [p[0] for p in pts], [p[1] for p in pts]))

# ---------- medidas das referencias
LARG = [(45,.27),(64,.385),(94,.5175),(124,.614),(154,.6875),(184,.749),(214,.80),(244,.839),(274,.87),(304,.895),(334,.915),(364,.925),(394,.9325),(424,.9325),(454,.929),(484,.919),(514,.904),(544,.884),(570,.86),(600,.83),(660,.775),(720,.725),(780,.665),(800,.642)]
FRENTE = [(45,.29),(59,.395),(89,.535),(119,.635),(149,.715),(179,.782),(209,.835),(239,.88),(269,.9175),(299,.945),(329,.97),(359,.985),(389,.9975),(419,1.0),(449,1.0),(479,.985),(509,.948),(539,.922),(569,.895),(610,.872),(700,.862),(780,.868),(850,.858),(920,.82),(970,.772),(1020,.72)]
NUCA = [(45,-.32),(59,-.435),(89,-.5675),(119,-.665),(149,-.74),(179,-.80),(209,-.85),(239,-.89),(269,-.9225),(299,-.95),(329,-.97),(359,-.9825),(389,-.99),(419,-.9925),(449,-.99),(479,-.98),(509,-.965),(539,-.945),(569,-.92),(599,-.8875),(629,-.8475),(659,-.8025),(689,-.7475),(719,-.6825),(749,-.605),(779,-.51),(800,-.43)]
# linha media do perfil (com nariz, labios, queixo); abaixo do nariz esticada para o queixo da frente (980->1020)
est = lambda y: y if y < 732 else 732+(y-732)*(1020-732)/(980-732)
_p = [(528,263),(552,272),(576,280),(600,286),(618,288),(636,287),(660,282),(672,277),(684,270),(696,260),(708,247),(720,233),(732,226),(744,228),(756,235),(768,244),(780,253),(792,254),(806,253),(820,251),(834,253),(844,260),(854,267),(866,266),(878,275),(889,286),(900,291),(924,295),(948,300),(960,305),(972,315),(980,329)]
RECUO = [(560,.0),(610,.0),(735,.015),(780,.03),(830,.045),(868,.052),(910,.062),(960,.07),(1020,.09)]      # labios e queixo atras da ponta do nariz: a linha desce recuando, sem bico
MEIO = [(est(y), (645-px)/400-I(est(y), RECUO)) for y, px in _p]

fy = [33,44,59,100,160,230,310,390,460,520,570,610,650,690,730,770,810,850,890,930,970,1000,1020]
sy = [33,44,59,100,160,230,310,390,455,505,543,570,593,615,637,658,680,700,720,740,760,780,800]
by = [33,44,59,100,160,230,310,390,455,505,545,575,600,622,645,667,690,710,730,748,765,782,800]
T = [[-.02,29,-.02,29,0,-.02,29,0]]
for a, s, b in zip(fy, sy, by):
    q = math.sqrt(a-29) if a < 60 else None
    k = min(1, max(0, (a-855)/165))
    T.append([-.02+.0705*q, a, -.02, s, .0665*q, -.02-.0730*q, b, 0] if q else [I(a, FRENTE), a, -.01, s, I(s, LARG), I(b, NUCA), b, k])
JAW = len(T)-1
# base do queixo plana e comprida: a garganta comeca bem atras do queixo (coluna 0)
T += [[.655,1028,.0,816,.615,-.375,816,1],[.55,1023,.02,842,.53,-.315,838,.85],[.43,1016,.04,880,.43,-.27,872,.5],[.335,1028,.05,945,.380,-.245,935,.15],
      [.295,1070,.04,1035,.357,-.25,1030,0],[.325,1130,.05,1112,.368,-.295,1112,0],[.41,1172,.05,1170,.41,-.342,1170,0],[.48,1210,.05,1210,.45,-.39,1210,0]]
T = np.array(T, float); T[:, [1, 3, 6]] = (600-T[:, [1, 3, 6]])/400

def spline(P, sub, first=None):
    ext = np.vstack([first if first is not None else 2*P[0]-P[1], P, 2*P[-1]-P[-2]]); out = []
    for i in range(len(P)-1):
        a, b, c, d = ext[i:i+4]
        for t in np.arange(sub)/sub: out.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-3*c+d-a)*t**3))
    return np.array(out+[P[-1]])
SUB = 4; esp = T[1].copy(); esp[[0, 5]] = T[1][[5, 0]]; esp[4] *= -1
rows = spline(T, SUB, esp); jaw = JAW*SUB; NR, NS = len(rows), 88
def espelho(b): b = b.copy(); b[:, [0, 5]] = b[:, [5, 0]]; b[:, [1, 6]] = b[:, [6, 1]]; b[:, 4] *= -1; return b
_c = np.vstack([espelho(rows[1:21][::-1]), rows[:jaw+1]])          # suaviza cranio e rosto, coroa continua
for _ in range(8): _c[1:-3] = (_c[:-4]+2*_c[1:-3]+_c[2:-2])/4
rows[:jaw+1] = _c[20:]

def meio(x, z, base):
    y = 600-400*z
    if y < 580 or y > 1020: return 0
    sg = I(y, [(528,.30),(600,.13),(660,.085),(720,.080),(750,.085),(785,.105),(850,.088),(885,.10),(915,.17),(1020,.26)])
    return (I(y, MEIO)-base)*math.exp(-(x/sg)**2)*min(1, (y-580)/60)
OLHO = [(.10,.800),(.24,.758),(.42,.694),(.55,.634),(.66,.565),(.80,.450)]     # plano do olho: curvo na horizontal, reto na vertical
def cav(x, y):
    d = max(0, math.hypot((abs(x)-.43)/(.36 if abs(x) < .43 and y > 592 else .33), (y-592)/(118 if y < 592 else 178))-.74); return math.exp(-(d/.27)**2)
verts = [(0, .02, rows[0][1])]; sombra = [0.]
for ri in range(1, NR):
    Ff, Fz, Sf, Sz, W, Bf, Bz, k = rows[ri]; k = min(1, max(0, k))
    for j in range(NS):
        a = 2*math.pi*j/NS; s, c = abs(math.sin(a)), math.cos(a); x = W*math.sin(a)
        if c >= 0:
            n_ = I(600-400*Fz, [(470,2.),(600,2.25),(720,2.35),(850,2.85),(950,2.9),(1020,2.4)])       # planta: oval no cranio, frente reta no rosto
            v = 1-(math.sqrt(s*s+.03)-.1732)/(math.sqrt(1.03)-.1732)*(.82+.18*s**4)   # planta em V
            f = Sf+(Ff-Sf)*((1-k)*(1-min(1, s)**n_)**(1/n_)+k*(.35*c+.65*max(0, v)))
            zv = .72*(math.sqrt(s*s+.007)-.0837)/.9198+.28*s**6
            z = Fz+(Sz-Fz)*((1-k)*s**1.6+k*zv)
            if ri <= jaw:
                f += meio(x, z, I(600-400*z, FRENTE))
                m = cav(x, 600-400*z); f += (I(abs(x), OLHO)-f)*m*min(1, max(0, (c-.15)/.2))
        else: f = Sf+(Bf-Sf)*(-c)**(.97+.36*min(1, max(0, (600-400*Fz-690)/280))*max(0, 1-max(0, ri-jaw)/22)); z = Bz+(Sz-Bz)*s**1.6
        verts.append((x, -f, z)); y = 600-400*z
        borda = I(c, [(-.12,700),(0,850),(.25,915),(.5,985),(.75,1058),(1,1106)])     # sombra do queixo, lida da referencia
        sombra.append(min(1, max(0, .5+(borda-y)/120)) if ri > jaw else 0.)
def bochecha(forca=.085, maca=.025):
    """volume da bochecha, so na profundidade: x e z nao mudam, entao o contorno de frente fica igual. Primeiro preenche o que e concavo (so acrescenta), depois tira a quina que ia do lado do rosto ao canto da boca.
    forca = bochecha baixa, entre a boca e a mandibula; maca = logo abaixo dos olhos. Olhos, nariz, boca, linha do perfil e borda da mandibula ficam fora"""
    g = np.array(verts[1:1+(jaw+1)*NS]).reshape(jaw+1, NS, 3); x = np.abs(g[..., 0]); y = 600-400*g[..., 2]; f = -g[..., 1]
    d = lambda t: (lambda u: u*u*(3-2*u))(np.clip(t, 0, 1)); onde = d((y-675)/70)*d((x-.13)/.14)*d((f-.02)/.22)*d((jaw-np.arange(jaw+1)[:, None])/6)
    viz = lambda f: (np.vstack([f[:1], f[:-1]])+np.vstack([f[1:], f[-1:]])+np.roll(f, 1, 1)+np.roll(f, -1, 1))/4
    piso = f = f+onde*(forca*np.exp(-((x-.36)/.24)**2-((y-885)/70)**2)+maca*np.exp(-((x-.40)/.17)**2-((y-770)/65)**2))
    for _ in range(150): f = np.maximum(piso, f+onde*(viz(f)-f)*.8)
    for _ in range(40): f = f+onde*(viz(f)-f)*.8
    g[..., 1] = -f; verts[1:1+(jaw+1)*NS] = [tuple(map(float, q)) for q in g.reshape(-1, 3)]
bochecha(); VB = verts          # VB: cabeca antes da deformacao propria de cada personagem
AJ = dict(lim=[(470,.80),(505,.64)], solto=.74, olho=(500,690,.80), reto=(548,655), nariz=742); MAPA = None        # onde a arte se apoia no rosto
if PASTA and os.path.exists(os.path.join(OUT, PASTA+'cranio.py')):
    script('cranio')
    def orbita(v):          # cavidade na forma do olho dele (maior que o da B): a pele fica atras do plano do olho e nao corta nem entorta a iris
        x, f, y = abs(v[0]), -v[1], 600-400*v[2]
        if f < .2: return v
        d = max(0, math.hypot((x-.505)/.31, (y-630)/94)-1); return (v[0], -(f+min(0, I(x, OLHO)-f)*math.exp(-(d/.22)**2)), v[2])
    verts = [orbita(v) for v in verts]
vid = lambda r, j: 1+(r-1)*NS+j % NS
faces = [(0, vid(1, j), vid(1, j+1)) for j in range(NS)]
faces += [(vid(r, j), vid(r+1, j), vid(r+1, j+1), vid(r, j+1)) for r in range(1, NR-1) for j in range(NS)]
faces.append(tuple(vid(NR-1, j) for j in range(NS)))

def mkobj(name, v, f, mats, fix=True):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, p)) for p in v], [], f)
    if fix:
        bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); S.collection.objects.link(ob)
    for m in mats: me.materials.append(m)
    for p in me.polygons: p.use_smooth = True
    return ob

# ---------- materiais
def lin(h):
    c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in c)+(1,)
def base(name, h, cull=False):
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree; n.nodes.clear()
    e = n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = lin(h)
    o = n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0], o.inputs[0])
    m.use_backface_culling = cull; m.use_backface_culling_shadow = cull; m.diffuse_color = lin(h); return m, n, e, o
PELE, n, e, o = base('Pele', PELE_CORES[0])
d = n.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value = (1, 1, 1, 1)
s = n.nodes.new('ShaderNodeShaderToRGB'); r = n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'
r.color_ramp.elements[0].color = lin(PELE_CORES[1])
r.color_ramp.elements[0].position = 0; r.color_ramp.elements[1].position = .035; r.color_ramp.elements[1].color = lin(PELE_CORES[0])
n.links.new(d.outputs[0], s.inputs[0]); n.links.new(s.outputs[0], r.inputs[0]); at = n.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'sombra'; gt = n.nodes.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = .5
mi = n.nodes.new('ShaderNodeMix'); mi.data_type = 'RGBA'; mi.inputs[7].default_value = lin(PELE_CORES[1])
n.links.new(at.outputs['Fac'], gt.inputs[0]); n.links.new(gt.outputs[0], mi.inputs[0]); n.links.new(r.outputs[0], mi.inputs[6]); n.links.new(mi.outputs[2], e.inputs[0])
LINHA = base('Contorno', LINHA_COR, True)[0]
def arte(name, arq):
    m, n, e, o = base(name, 'FFFFFF'); t = n.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(OUT, achar(arq))); t.image.pack(); t.extension = 'CLIP'
    tr = n.nodes.new('ShaderNodeBsdfTransparent'); mx = n.nodes.new('ShaderNodeMixShader')
    n.links.new(t.outputs[0], e.inputs[0]); gt = n.nodes.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = .5; n.links.new(t.outputs[1], gt.inputs[0]); n.links.new(gt.outputs[0], mx.inputs[0]); n.links.new(tr.outputs[0], mx.inputs[1]); n.links.new(e.outputs[0], mx.inputs[2]); n.links.new(mx.outputs[0], o.inputs[0])
    m.surface_render_method = 'DITHERED'; return m

head = mkobj('Cabeca', verts, faces, [PELE, LINHA], False)
head.data.attributes.new('sombra', 'FLOAT', 'POINT').data.foreach_set('value', sombra)
# normais de sombreamento suavizadas por regiao (rosto | pescoco), mantendo a quina da mandibula
bm = bmesh.new(); bm.from_mesh(head.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(head.data); bm.free()
N = np.array([v.normal[:] for v in head.data.vertices]); N0 = N.copy(); NMSUAVE = 6; G = N[1:].reshape(NR-1, NS, 3)
def suave(g, it):
    for _ in range(it):
        up = np.vstack([g[:1], g[:-1]]); dn = np.vstack([g[1:], g[-1:]])
        g = (g*2+up+dn+np.roll(g, 1, 1)+np.roll(g, -1, 1))/6; g /= np.linalg.norm(g, axis=2, keepdims=True)
    return g
G = np.vstack([suave(G[:jaw-1], 60), suave(G[jaw-1:], 12)])
G[:jaw-1, :, 2] += .30; G /= np.linalg.norm(G, axis=2, keepdims=True)      # rosto sempre claro, sombra so sob a mandibula
N[1:] = G.reshape(-1, 3)
def ler_px(p, tam):
    im = bpy.data.images.load(os.path.join(OUT, p)); im.colorspace_settings.name = 'Non-Color'; im.scale(tam, tam); a = np.empty(tam*tam*4, 'f4'); im.pixels.foreach_get(a); bpy.data.images.remove(im); return a.reshape(tam, tam, 4)[::-1]
MN = ler_px('refs/normal_rosto.png', 627)[..., :3]*2-1; MN = (MN+MN[:, ::-1]*[-1, 1, 1])/2      # simetrico
for _ in range(NMSUAVE): MN[1:-1, 1:-1] = (MN[1:-1, 1:-1]*2+MN[:-2, 1:-1]+MN[2:, 1:-1]+MN[1:-1, :-2]+MN[1:-1, 2:])/6
def nmapa(px, py):
    q = MN[int(min(626, max(0, py/2))), int(min(626, max(0, px/2)))]; v = np.array([q[0], -q[2], q[1]]); return v/max(1e-6, np.linalg.norm(v))
NG = N.copy()
for i in range(1, (jaw-1)*NS+1):
    x, y, z = VB[i]; frente = max(0, min(1, (-N0[i][1]-.15)/.35)); py = 600-400*z
    if y < 0 and frente > 0:
        w = frente*max(0, min(1, (1010-py)/60)); N[i] = N[i]*(1-w)+nmapa(626+400*x, py)*w
N /= np.linalg.norm(N, axis=1, keepdims=True)
_g = N[1:].reshape(NR-1, NS, 3); _s = suave(_g[:jaw-1], 3); _q = suave(_g[:jaw-1], 40); _w = np.clip((600-400*np.array([v[2] for v in verts[1:]]).reshape(NR-1, NS)[:jaw-1]-860)/90, 0, 1)[..., None]
_w = _w*np.clip((np.abs(np.array([v[0] for v in verts[1:]]).reshape(NR-1, NS)[:jaw-1])-.12)/.15, 0, 1)[..., None]; _g[:jaw-1] = _s*(1-_w)+_q*_w; N[1:] = _g.reshape(-1, 3); N /= np.linalg.norm(N, axis=1, keepdims=True)
for ri in range(jaw-24, jaw):          # ultimos aneis do rosto herdam a luz de cima: a sombra comeca na linha da mandibula
    t = min(1, (ri-(jaw-25))/8); q = slice(1+(ri-1)*NS, 1+ri*NS); N[q] = N[q]*(1-t)+N[1+(jaw-27)*NS:1+(jaw-26)*NS]*t+[0, 0, .15*t]; N[q] /= np.linalg.norm(N[q], axis=1, keepdims=True)
head.data.normals_split_custom_set_from_vertices([tuple(x) for x in N])
from mathutils.kdtree import KDTree
kdt = KDTree(len(verts)); [kdt.insert(Vector(v), i) for i, v in enumerate(verts)]; kdt.balance()
def normal_da_cabeca(ob): ob.data.normals_split_custom_set_from_vertices([tuple(N[kdt.find(v.co)[1]]) for v in ob.data.vertices])
bvh = BVHTree.FromPolygons([Vector(v) for v in verts], faces)
def fsurf(x, z):
    h = bvh.ray_cast(Vector((x, -3, z)), Vector((0, 1, 0)))[0]; return -h.y if h else 0
def wsurf(f, z):
    h = bvh.ray_cast(Vector((3, -f, z)), Vector((-1, 0, 0)))[0]; return h.x if h else .6

# ---------- arte do rosto, projetada da vista frontal (cilios externos soltos do rosto)
def decal(name, mat, x0, x1, y0, y1, nx, ny, pos):
    v = []; f = []; uv = []
    for i in range(nx+1):
        for j in range(ny+1):
            px = x0+(x1-x0)*i/nx; py = y0+(y1-y0)*j/ny; v.append(pos(px, py)); uv.append((px/1254, 1-py/1254))
    for i in range(nx):
        for j in range(ny): q = i*(ny+1)+j; f.append((q, q+1, q+ny+2, q+ny+1))
    ob = mkobj(name, v, f, [mat], False); L = ob.data.uv_layers.new()
    for l in ob.data.loops: L.data[l.index].uv = uv[l.vertex_index]
    ob.visible_shadow = False; return ob
def prosto(px, py):
    x = (px-626)/400; z = Z(py); ax = abs(x); lim = I(py, AJ['lim'])
    viz = lambda q: max(fsurf(q+a, z+b) for a in (-.014, 0, .014) for b in (-.014, 0, .014))
    f = viz(ax)
    if ax > lim: f = max(f if ax < AJ['solto'] else -9, fsurf(lim, z)-(ax-lim)*(.55+.6*(ax-lim)))
    if AJ['olho'][0] < py < AJ['olho'][1]: f = max(f, I(min(ax, AJ['olho'][2]), OLHO)+.004)
    return (x, -(f+.012), z)
decs = []
# ---------- pecas animaveis. px,py sempre no desenho da metade esquerda; sd=-1 e o olho direito da personagem (D), sd=1 o esquerdo (E)
CIMA = [(361,573),(375,560),(395,552),(418,546),(440,545),(465,548),(490,557),(510,569),(531,590)]
BAIXO = [(361,573),(363,592),(370,612),(381,631),(400,650),(420,659),(445,662),(470,661),(503,658),(520,635),(529,612),(531,590)]
FECHO = [(330,578),(345,586),(360,598),(375,608),(396,621),(420,630),(444,634),(468,634),(492,630),(516,622),(540,610),(551,602)]   # lido de olhos_fechados.png
VINCO = [(364,552),(400,535),(450,528),(500,536),(541,556)]
_med = os.path.join(OUT, PASTA, 'camadas/medidas.json') if PASTA else ''; MED = json.load(open(_med)) if _med and os.path.exists(_med) else {}       # curvas do olho lidas dos desenhos dele (kael/medir_rosto.py)
CIMA, BAIXO, FECHO, VINCO = [MED.get(n, v) for n, v in (('CIMA', CIMA), ('BAIXO', BAIXO), ('FECHO', FECHO), ('VINCO', VINCO))]
# quadro de cada peca no desenho (x0, x1, y0, y1); so muda onde a arte dele ocupa outro lugar
QUADRO = {'Esclera': (355, 537, 538, 668), 'Iris': (400, 517, 533, 663), 'Palpebra': (357, 535), 'Cilio_Sup': (286, 556, 496, 636), 'Dobra': (410, 562, 496, 562), 'Dobra_Fechada': (355, 550, 518, 562), 'Cilio_Fechado': (305, 556, 574, 656), 'Sobrancelha': (300, 566, 427, 486), 'Nariz': (608, 647, 716, 766)}
if MED: QUADRO.update(MED['QUADRO'])
def densa(pts):
    x = np.arange(pts[0][0], pts[-1][0]+1.); y = np.interp(x, *zip(*pts))
    for _ in range(2): y = np.convolve(np.pad(y, 5, 'reflect', reflect_type='odd'), np.ones(11)/11, 'valid')
    return list(zip(x, y))
CIMA, BAIXO = densa(CIMA), densa(BAIXO)
ARCO = MED.get('ARCO', (446, 90)); arco = lambda x: math.sqrt(max(0, 1-((x-ARCO[0])/ARCO[1])**2))
CALMA = (lambda x: 0) if MED else (lambda x: 4+10*arco(x))          # quanto a palpebra de cima desce em repouso (olhar calmo; o do Kael fica como desenhado)
def olho(px, py, lift, sai=0.):
    x, y, z = prosto(px-.7, min(AJ['reto'][1], max(AJ['reto'][0], py))); return (x, y+.006-lift-sai*max(0, AJ['reto'][0]-py)/400, Z(py))
TR = 0
def peca(nome, mat, x0, x1, y0, y1, nx, ny, lados, pos, chaves):
    """malha em grade com uma shape key por alvo; pos(px,py) -> ponto; chaves: nome -> funcao(px,py,sd) -> novo (px,py). '@' no nome vira Left/Right"""
    img = next((n.image for n in mat.node_tree.nodes if n.type == 'TEX_IMAGE'), None)
    cel = [(i, k) for i in range(nx) for k in range(ny)]
    if img:
        w, h = img.size; al = np.empty(w*h*4, 'f4'); img.pixels.foreach_get(al); al = al.reshape(h, w, 4)[::-1, :, 3]; e = w/1254
        def cheia(i, k):
            a, b, c, d = x0+(x1-x0)*i/nx, x0+(x1-x0)*(i+1)/nx, y0+(y1-y0)*k/ny, y0+(y1-y0)*(k+1)/ny
            return al[int((c-1)*e):int((d+1)*e)+1, int((a-1)*e):int((b+1)*e)+1].max() > .3
        cel = [c for c in cel if cheia(*c)]
    Q = [[(i, k), (i, k+1), (i+1, k+1), (i+1, k)] for i, k in cel]; usa = sorted({p for q in Q for p in q}); ix = {p: n for n, p in enumerate(usa)}
    if not cel: return          # camada vazia: a personagem nao tem essa peca
    P = [(x0+(x1-x0)*i/nx, y0+(y1-y0)*k/ny) for i, k in usa]; F = [tuple(ix[p] for p in q) for q in Q]
    for sd in lados:
        def monta(f):
            o = []
            for p in P: x, y, z = pos(*f(*p, sd)); o.append((x if sd < 0 else -x, y, z))
            return o
        ob = mkobj(nome+('' if len(lados) == 1 else '_D' if sd < 0 else '_E'), monta(chaves['Basis']), F if sd < 0 else [q[::-1] for q in F], [mat], False)
        L = ob.data.uv_layers.new()
        for l in ob.data.loops: L.data[l.index].uv = (P[l.vertex_index][0]/1254, 1-P[l.vertex_index][1]/1254)
        ob.visible_shadow = False; ob.shape_key_add(name='Basis')
        for k, f in chaves.items():
            if k != 'Basis':
                kb = ob.shape_key_add(name=k.replace('@', 'Right' if sd < 0 else 'Left')); kb.data.foreach_set('co', np.array(monta(f)).ravel())
        decs.append(ob)
camada = lambda n: arte(n, f'camadas/{n}.png')
igual = lambda x, y, s: (x, y); D2 = (-1, 1)
sm = lambda t: (lambda u: u*u*(3-2*u))(min(1, max(0, t)))
sobe = lambda d: lambda x, y, s: (x, y-d)
peca('Esclera', camada('esclera'), *QUADRO['Esclera'], 18, 14, D2, lambda x, y: olho(x, y, .002), {'Basis': igual, 'eyeWide@': lambda x, y, s: (x, y-8*sm((600-y)/50))})
def olhar(dx, dy):
    def f(x, y, s): x2 = x+dx; return x2, max(I(x2, CIMA)-7, min(I(x2, BAIXO)+2, y+dy))
    return f
peca('Iris', camada('iris'), *QUADRO['Iris'], 14, 16, D2, lambda x, y: olho(x, y, .005), {'Basis': igual, 'eyeLookIn@': olhar(17, 0), 'eyeLookOut@': olhar(-17, 0), 'eyeLookUp@': olhar(0, -13), 'eyeLookDown@': olhar(0, 13)})
PALP = PELE.copy(); PALP.name = 'Palpebra'
def tira(topo, fundo): return lambda x, y, s: (x, topo(x)+(fundo(x)-topo(x))*y)       # y = 0..1
c_ = lambda d: lambda x: I(x, CIMA)-d
b_ = lambda d: lambda x: I(x, BAIXO)+d
peca('Palpebra_Sup', PALP, *QUADRO['Palpebra'], 0, 1, 26, 6, D2, lambda x, y: olho(x, y, .010), {'Basis': tira(c_(17), lambda x: I(x, CIMA)-2+CALMA(x)), 'eyeBlink@': tira(c_(17), lambda x: max(I(x, CIMA), I(x, FECHO)+3)), 'eyeWide@': tira(c_(23), c_(9))})
peca('Palpebra_Inf', PALP, *QUADRO['Palpebra'], 0, 1, 26, 5, D2, lambda x, y: olho(x, y, .009), {'Basis': tira(b_(3), b_(10)), 'eyeBlink@': tira(lambda x: min(I(x, BAIXO)+3, I(x, FECHO)-3), b_(10)),
     'eyeSquint@': tira(lambda x: I(x, BAIXO)+3-15*arco(x), b_(10)), 'cheekSquint@': tira(lambda x: I(x, BAIXO)+3-8*arco(x), b_(10))})
def fecha_sup(x, y, s):
    d = y-(I(x, CIMA)-10); x2 = MED['PISCA']-(MED['PISCA']-x)*.97 if MED else 540-(551-x)*.72; return x2, I(x2, FECHO)-(.22 if d < 0 else .08)*d
peca('Cilio_Sup', camada('cilio_sup'), *QUADRO['Cilio_Sup'], 54, 28, D2, lambda x, y: olho(x, y, .017, .45), {'Basis': lambda x, y, s: (x, y+CALMA(x)), 'eyeBlink@': fecha_sup, 'eyeWide@': sobe(7)})
peca('Cilio_Inf', camada('cilio_inf'), 360, 508, 630, 682, 26, 8, D2, lambda x, y: olho(x, y, .013), {'Basis': igual, 'eyeBlink@': lambda x, y, s: (x, I(x, FECHO)+4+.02*(y-I(x, BAIXO))),
     'eyeSquint@': lambda x, y, s: (x, y-15*arco(x)), 'cheekSquint@': lambda x, y, s: (x, y-8*arco(x))})
peca('Dobra', camada('dobra'), *QUADRO['Dobra'], 26, 12, D2, lambda x, y: prosto(x-.7, y), {'Basis': lambda x, y, s: (x, y+.6*CALMA(x)), 'eyeBlink@': lambda x, y, s: (x, I(x, VINCO)), 'eyeWide@': sobe(4)})
peca('Dobra_Fechada', camada('dobra_fechada'), *QUADRO['Dobra_Fechada'], 32, 10, D2, lambda x, y: (lambda p: (p[0], p[1]-.014, p[2]))(prosto(x-.7, y)), {'Basis': lambda x, y, s: (430+(x-355)*.55, 512), 'eyeBlink@': igual})
peca('Cilio_Fechado', camada('cilio_fechado'), *QUADRO['Cilio_Fechado'], 50, 22, D2, lambda x, y: olho(x, y, .015), {'Basis': lambda x, y, s: (lambda u: (u, I(u, CIMA)-6+CALMA(u)+.06*(y-I(x, FECHO))))((MED['PISCA_X'][0]+(x-QUADRO['Cilio_Fechado'][0])*MED['PISCA_X'][1]) if MED else 366+(x-305)*.62), 'eyeBlink@': igual})
SW = MED.get('SOBR', (315, 240)); wi = lambda x: min(1, max(0, (x-SW[0])/SW[1]))          # 0 na ponta de fora da sobrancelha, 1 na de dentro
_i = bpy.data.images.load(os.path.join(OUT, achar('camadas/sobrancelha.png'))); _w, _h = _i.size; _a = np.empty(_w*_h*4, 'f4'); _i.pixels.foreach_get(_a); _a = _a.reshape(_h, _w, 4)[::-1, :, 3]; bpy.data.images.remove(_i)
_e = _w/1254; _sx, _s1, _sy, _s2 = QUADRO['Sobrancelha']; _q = _a[int(_sy*_e):int(_s2*_e), int(_sx*_e):int(_s1*_e)]; _ok = _q.sum(0) > .5; _yc = _sy+(np.arange(len(_q))[:, None]*_q).sum(0)[_ok]/_q.sum(0)[_ok]/_e; _xc = _sx+np.where(_ok)[0]/_e; _md = float(_yc.mean())
def sob(f):         # aplica a forma de repouso antes da expressao; a do Kael ja e desenhada em repouso
    if MED: return f
    def g(x, y, s): c = float(np.interp(x, _xc, _yc)); return f(x, c+(_md-c)*.30+(y-c)*1.75+9, s)
    return g
meio_ = lambda x: 4*wi(x)*(1-wi(x))
SOBR = {'browInnerUp': lambda x, y, s: (x-4*wi(x), y-74*wi(x)+30*(1-wi(x))+34*meio_(x)), 'browDown@': lambda x, y, s: (x+16*wi(x), y+8+48*wi(x)+8*meio_(x))} if MED else {}       # lidas de raiva.png e tristeza.png dele: o arco se endireita
peca('Sobrancelha', camada('sobrancelha'), *QUADRO['Sobrancelha'], 34, 8, D2, lambda x, y: prosto(x-.7, y), {k: sob(f) for k, f in {'Basis': igual, 'browInnerUp': lambda x, y, s: (x-4*wi(x), y-70*wi(x)+12*(1-wi(x))),
     'browDown@': lambda x, y, s: (x+14*wi(x), y-6+82*wi(x)), 'browOuterUp@': lambda x, y, s: (x, y-16*(1-wi(x))-5*wi(x)), 'noseSneer@': lambda x, y, s: (x+2*wi(x), y+6*wi(x)), **SOBR}.items()})
peca('Nariz', camada('nariz'), *QUADRO['Nariz'], 6, 8, (-1,), lambda x, y: (lambda p: (p[0], p[1]+.005, p[2]))(prosto(x, AJ['nariz']+(y-AJ['nariz'])*.85)), {'Basis': igual, 'noseSneerLeft': lambda x, y, s: (x+1, y-2), 'noseSneerRight': lambda x, y, s: (x-1, y-2), 'mouthUpperUpLeft': sobe(1), 'mouthUpperUpRight': sobe(1)})

# ---------- boca: contorno de cima (U) e de baixo (L) que se deformam; o interior e desenhado em coordenadas do proprio contorno
BOCAS = {k: [np.array(c) for c in v] for k, v in json.load(open(os.path.join(OUT, achar('camadas/bocas.json')))).items()}
_m = (BOCAS['i'][0]+BOCAS['i'][1])/2; BOCAS['i'] = [_m+(c-_m)*[1.06, 1.15 if MED else 2.] for c in BOCAS['i']]        # I um pouco mais aberto, para ler na live
R0 = BOCAS['fechada']; MT = len(R0[0])-1; CX = 626.5; HW = (R0[0][-1, 0]-R0[0][0, 0])/2; uu = (R0[0][:, 0]-CX)/HW
lado = lambda sg: np.maximum(0, sg*uu)**1.4                                                    # peso no canto daquele lado (+1 = esquerdo da personagem)
meia = lambda sg: np.array([sm(.5+.7*sg*u) for u in uu])*np.sqrt(np.maximum(0, 1-uu**2)); cen = 1-uu**2
def desl(dxU=0, dyU=0, dxL=None, dyL=None):
    dxL = dxU if dxL is None else dxL; dyL = dyU if dyL is None else dyL; f = lambda c, dx, dy: c+np.c_[np.zeros(MT+1)+dx, np.zeros(MT+1)+dy]
    return f(R0[0], dxU, dyU), f(R0[1], dxL, dyL)
def escala(c, kx, ky, cy=None): cy = R0[0][:, 1].mean() if cy is None else cy; return tuple(np.c_[CX+(q[:, 0]-CX)*kx, cy+(q[:, 1]-cy)*ky] for q in c)
def parte(n, sg): return tuple(R0[i]+(BOCAS[n][i]-R0[i])*np.array([sm(.5+.5*sg*u) for u in uu])[:, None] for i in (0, 1))      # metade esquerda ou direita da forma desenhada
A_ = BOCAS['a']; mais = lambda c, d: tuple(q+d for q in c)
FORMAS = {'jawOpen': A_, 'mouthClose': tuple(R0[i]+(R0[i]-A_[i])+[0, 12] for i in (0, 1)), 'mouthFunnel': escala(BOCAS.get('o', A_), .85, .62), 'mouthPucker': desl(-.5*HW*uu, -3.5*cen, None, 3.5*cen),
  'mouthLeft': desl(17), 'mouthRight': desl(-17), 'mouthRollLower': desl(0, 0, 0, -2*cen), 'mouthRollUpper': desl(0, 2*cen, 0, 0), 'mouthShrugLower': desl(0, -6*cen+2), 'mouthShrugUpper': desl(0, -4*cen),
  'jawLeft': desl(5, 0, 11, 0), 'jawRight': desl(-5, 0, -11, 0), 'cheekPuff': desl(-.12*HW*uu, 0), 'jawForward': desl(0, 0, 0, 1)}
for n_, sg in (('Left', 1), ('Right', -1)):
    k_ = lado(sg); m_ = meia(sg)
    FORMAS.update({'mouthSmile'+n_: parte('sorriso', sg), 'mouthFrown'+n_: parte('raiva', sg), 'mouthDimple'+n_: desl(sg*7*k_, -4*k_), 'mouthStretch'+n_: desl(sg*15*k_, 4*k_),
        'mouthPress'+n_: desl(sg*4*k_, 1.*m_, None, -1.*m_), 'mouthLowerDown'+n_: desl(0, 0, sg*2*k_, 17*m_), 'mouthUpperUp'+n_: desl(sg*2*k_, -11*m_, 0, 0)})
for v in 'aiueo':
    if v in BOCAS: FORMAS['fala_'+v.upper()] = BOCAS[v]
CAVB = MED.get('CAVB', (66, 862, 62))
def cavb(px, py): return .030*max(0, 1-((px-626.5)/CAVB[0])**2-((py-CAVB[1])/CAVB[2])**2)      # cavidade da boca aberta
abertura = lambda c: min(1.2, max(0, (c[1][:, 1]-c[0][:, 1]).max()/(A_[1][:, 1]-A_[0][:, 1]).max()))
CAVA = {k: (1. if k == 'jawOpen' else -1. if k == 'mouthClose' else abertura(FORMAS[k]) if k[:5] == 'fala_' else 0) for k in FORMAS}
CV = {k: CAVA[k] if k in ('jawOpen', 'mouthClose', 'fala_A') else 0 for k in FORMAS}
def boca_peca(nome, mat, F, pontos, uv, lift, fundo):
    """pontos(U, L) -> lista de px; fundo = acompanha a cavidade"""
    def monta(c, cv):
        o = []
        for px, py in pontos(*c): x, y, z = prosto(px, py); o.append((x, y+.012-lift+(cv*max(0, 1 if cv < 0 else 1)*.35*cavb(px, py) if fundo else 0), z))
        return np.array(o)
    ob = mkobj(nome, monta(R0, 0), F, [mat], False); L = ob.data.uv_layers.new()
    for l in ob.data.loops: L.data[l.index].uv = uv[l.vertex_index]
    ob.visible_shadow = False; ob.shape_key_add(name='Basis'); feito = {}
    for k, c in FORMAS.items():
        if k == 'mouthClose': co_ = 2*monta(R0, 0)-feito['jawOpen']; b0 = monta(R0, 0); co_ = co_+(monta(mais(R0, [0, 12]), 0)-b0)       # anula jawOpen, com os labios fechados 12 px abaixo
        else: DENTE[0] = {'fala_I': .97, 'fala_U': .0, 'fala_O': .0, 'mouthFunnel': .0, 'fala_E': .2}.get(k); co_ = monta(c, CV[k]); DENTE[0] = None
        if k == 'jawForward': co_ = co_-[0, .02, 0]
        feito[k] = co_; ob.shape_key_add(name=k).data.foreach_set('co', co_.ravel())
    decs.append(ob); return ob
NSB = 8; g_ = lambda i, k: i*(NSB+1)+k
DENTE = [None]          # fracao da abertura ocupada pelos dentes (o desenho original usa 1/8)
def sk(k): s = k/NSB; T = DENTE[0]; return s if T is None else (s*8*T if s <= .125 else T+(s-.125)/.875*(1-T))
def dentro_pts(U, L): return [tuple(U[i]*(1-sk(k))+L[i]*sk(k)) for i in range(MT+1) for k in range(NSB+1)]
m_int = camada('boca_dentro')
boca_peca('Boca_Interior', m_int, [(g_(i, k), g_(i, k+1), g_(i+1, k+1), g_(i+1, k)) for i in range(MT) for k in range(NSB)], dentro_pts, [(.01+.98*i/MT, 1-(.01+.98*k/NSB)) for i in range(MT+1) for k in range(NSB+1)], .007, True)
TRACO = base('Traco', '4A1E12')[0]
def traco(sel):
    def f(U, L):
        c = (U, L)[sel]; d = np.gradient(c, axis=0); d /= np.maximum(1e-6, np.linalg.norm(d, axis=1, keepdims=True)); n = np.c_[-d[:, 1], d[:, 0]]; vao = min(1, (L[:, 1]-U[:, 1]).max()/25)
        t = np.linspace(-1, 1, MT+1); h = (1.9*(1-vao)*np.sqrt(np.maximum(0, 1-t**2))+1.9*vao+.35)[:, None]; return [tuple(p) for a, b in zip(c-n*h, c+n*h) for p in (a, b)]
    return f
for sel, nm in ((0, 'Boca_Traco_Cima'), (1, 'Boca_Traco_Baixo')): boca_peca(nm, TRACO, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(MT)], traco(sel), [(0, 0)]*(2*MT+2), .010, False)
# risco sob o labio: acompanha o labio de baixo e some quando a boca abre
def risco(k):
    c = FORMAS[k]; d = c[1][MT//2]-R0[1][MT//2]
    return (lambda x, y, s: (CX+.001*(x-CX), R0[1][MT//2, 1]+d[1]+.001*(y-868))) if abertura(c) > .15 else (lambda x, y, s: (x+d[0], y+d[1]))
rk = {k: risco(k) for k in FORMAS if k != 'mouthClose'}; rk['mouthClose'] = lambda x, y, s: (lambda q: (2*x-q[0], 2*y-q[1]+12))(rk['jawOpen'](x, y, s))
peca('Labio', camada('boca_fechada'), 598, 656, 856, 884, 8, 4, (-1,), lambda x, y: (lambda p: (p[0], p[1]+.006, p[2]))(prosto(x, y)), {'Basis': igual, **rk})
if os.path.exists(os.path.join(OUT, PASTA, 'camadas/papada.png')): peca('Papada', camada('papada'), 540, 713, 1000, 1056, 16, 5, (-1,), lambda x, y: (lambda p: (p[0], p[1]+.004, p[2]))(prosto(x, y)), {'Basis': igual, **{k: (lambda x, y, s, d=24*a: (x, y+d)) for k, a in CAVA.items() if a > 0}})       # risco do queixo sobre a papada (Bento)
LING = base('Lingua', 'F08585')[0]; T0 = R0[1][MT//2, 1]
def lingua(x, y, s): u, v = (x-600)/54*2-1, (y-800)/50; w = 21*math.sqrt(max(0, 1-max(0, (v-.4)/.6)**2)); return CX+u*w, T0+v*46
FORA_ = [False]     # posicao de repouso: escondida dentro da cabeca
def ling_pos(x, y): p = prosto(x, y); return (p[0], p[1]-(.012+.02*sm((y-T0)/30) if FORA_[0] else -.06), p[2])
def ling_sai(x, y, s): FORA_[0] = True; return lingua(x, y, s)
peca('Lingua', LING, 600, 654, 800, 850, 10, 10, (-1,), ling_pos, {'Basis': lambda x, y, s: (CX+(x-627)*.001, T0+(y-825)*.001), 'tongueOut': ling_sai}); FORA_[0] = False
peca('Lingua_Traco', TRACO, 600, 654, 800, 850, 10, 10, (-1,), lambda x, y: (lambda p: (p[0], p[1]+.004, p[2]))(ling_pos(x, y)), {'Basis': lambda x, y, s: (CX+(x-627)*.001, T0+(y-825)*.001), 'tongueOut': lambda x, y, s: (lambda q: (CX+(q[0]-CX)*1.13, T0+(q[1]-T0)*1.05))(ling_sai(x, y, s))})
# mandibula e bochechas
def peso_queixo(ri, y, z): w = sm((-y-.02)/.5); return w*(sm((600-400*z-840)/150) if ri <= jaw else max(0, 1-(ri-jaw)/16)**1.5)
def chave_cabeca(nome, f):
    kb = head.shape_key_add(name=nome)
    for ri in range(1, NR):
        for j in range(NS):
            i = vid(ri, j); x, y, z = verts[i]; dx, dy, dz = f(x, y, z, peso_queixo(ri, y, z)); kb.data[i].co = (x+dx, y+dy, z+dz)
head.shape_key_add(name='Basis'); cv_ = lambda x, y, z: 1.2*cavb(626+400*x, 600-400*z) if y < -.3 else 0
for k, a in CAVA.items():
    if a > 0: chave_cabeca(k, lambda x, y, z, w, a=a, b=CV[k]: (0, .02*w*a+b*cv_(x, y, z), -26/400*w*a))
chave_cabeca('mouthClose', lambda x, y, z, w: (0, -cv_(x, y, z), 0))
chave_cabeca('jawLeft', lambda x, y, z, w: (.035*w, 0, 0)); chave_cabeca('jawRight', lambda x, y, z, w: (-.035*w, 0, 0)); chave_cabeca('jawForward', lambda x, y, z, w: (0, -.035*w, 0))
def bufa(x, y, z, w): e = math.exp(-((600-400*z-835)/75)**2-((abs(x)-.42)/.22)**2)*(1 if y < .1 else 0); return (math.copysign(.055*e, x), -.03*e, 0)
chave_cabeca('cheekPuff', bufa)
for ob in decs:
    if ob.name.startswith('Palpebra'): normal_da_cabeca(ob)

# ---------- orelhas: contorno do perfil, abertura da vista frontal
EC = np.array([(615,625),(625,595),(645,565),(670,549),(688,545),(710,551),(732,575),(746,610),(750,640),(744,675),(722,712),(690,752),(665,782),(640,793),(620,792),(603,784),(604,740),(608,680)], float)
C = np.array([676., 662.]); q = EC-C; th = np.arctan2(q[:, 1], q[:, 0]); od = np.argsort(th); th, rr = th[od], np.hypot(*q.T)[od]
NA = 44; ang = np.linspace(-math.pi, math.pi, NA, endpoint=False); rad = np.interp(ang, th, rr, period=2*math.pi)
for _ in range(7): rad = (np.roll(rad, 1)+2*rad+np.roll(rad, -1))/4
FORA = [(545,.93),(574,.955),(604,.965),(640,.965),(664,.955),(694,.93),(724,.905),(754,.843),(793,.735)]
def liso(pts):
    t = np.array([I(y, pts) for y in range(480, 860)])
    for _ in range(3): t = np.convolve(np.pad(t, 12, 'edge'), np.ones(25)/25, 'valid')
    return lambda y: float(np.interp(y, range(480, 860), t))
W0 = liso([(545,.862),(600,.822),(660,.768),(720,.715),(793,.655)]); FO = liso(FORA)
BK = liso([(545,715),(575,735),(610,747),(640,750),(675,744),(712,722),(752,690),(793,655)])
def abre(px, py):
    u = min(1.15, max(0, (px-602)/(BK(py)-602))); return W0(py)-.028+(FO(py)-W0(py)+.028)*u**.95
def ear(sd):
    v, f = [], []; nr = 8
    def pt(t, i, back):
        px, py = C+t*rad[i]*np.array([math.cos(ang[i]), math.sin(ang[i])]); w = abre(px, py)
        rel = .012*math.exp(-((t-.86)/.10)**2)-.040*math.exp(-(((px-668)/32)**2+((py-680)/45)**2))
        w += -.060*math.sqrt(max(0, 1-t**4)) if back else rel*(1 if t < 1 else 0)
        return (sd*w, -(645-px)/400-.03, Z(py))
    for back in (0, 1):
        b = len(v); v.append(pt(0, 0, back))
        for r in range(1, nr+1): v += [pt(r/nr, i, back) for i in range(NA)]
        g = lambda r, i: b+1+(r-1)*NA+i % NA
        f += [(b, g(1, i), g(1, i+1)) for i in range(NA)]+[(g(r, i), g(r+1, i), g(r+1, i+1), g(r, i+1)) for r in range(1, nr) for i in range(NA)]
    ob = mkobj('Orelha_'+'ED'[sd < 0], v, f, [PELE, LINHA])
    def lado(px, py):
        t = math.hypot(px-C[0], py-C[1])/max(1, np.interp(math.atan2(py-C[1], px-C[0]), ang, rad, period=2*math.pi))
        w = abre(px, py)+.012*math.exp(-((t-.86)/.10)**2)-.040*math.exp(-(((px-668)/32)**2+((py-680)/45)**2))
        return (sd*(w+.007), -(645-px)/400-.03, Z(py))
    decs.append(decal('Arte_Orelha_'+'ED'[sd < 0], O_, 608, 736, 566, 750, 14, 20, lado)); return ob
O_ = arte('ArteOrelha', 'refs/arte_orelha.png'); objs = [head, ear(1), ear(-1)]
if PASTA: script('rosto')
script('cabelo')
exec(open(os.path.join(OUT, 'corpo_b.py'), encoding='utf8').read())       # corpo comum; molda() ajusta as proporcoes
def ler(p, tam=None):
    im = bpy.data.images.load(p)
    if tam: im.scale(tam, tam)
    a = np.array(im.pixels[:]).reshape(im.size[1], im.size[0], 4); bpy.data.images.remove(im); return a
script('roupa')
CABELO = os.environ.get('CABELO', '')         # cabelo comum no lugar do proprio: um nome de cabelos/estilos.py
if CABELO or MODO in ('cabelos', 'cabelos_vrm'):
    for q in ('motor', 'estilos', 'estilosos'): exec(compile(open(os.path.join(OUT, 'cabelos', q+'.py'), encoding='utf8').read(), q, 'exec'), globals())
    def monta_cabelo(nome):
        global RIGIDEZ_CABELO
        c = Cabelo(); ESTILOS[nome](c); RIGIDEZ_CABELO = RIGIDEZ_ESTILO[nome]; o = c.pronto()
        if 'ctl' in globals(): ctl['CADEIAS'] = json.dumps(CADEIAS); ctl['RIGIDEZ'] = RIGIDEZ_CABELO
        return o
if CABELO: assert CABELO in ESTILOS, 'cabelos: '+' '.join(ESTILOS); monta_cabelo(CABELO)
for ob, sd in ((objs[1], 1), (objs[2], -1)):       # a orelha inteira muda de tom de uma vez
    n_ = Vector((sd*.62, -.62, .48)).normalized(); ob.data.normals_split_custom_set_from_vertices([tuple(n_)]*len(ob.data.vertices))
for ob in objs:
    m = ob.modifiers.new('Contorno', 'SOLIDIFY'); m.thickness = .014 if ob.name.startswith('Cabelo') else .010; m.offset = 1; m.use_flip_normals = True; m.material_offset = 1; m.use_rim = False
    if ob is head:      # sem linha interna na dobra sob o queixo
        vg = ob.vertex_groups.new(name='Contorno'); vg.add(list(range(len(verts))), 1, 'REPLACE'); vg.add([vid(q, j) for q in range(jaw+5, jaw+14) for j in range(NS) if 7 < min(j, NS-j) < 27], 0, 'REPLACE'); m.vertex_group = 'Contorno'

# ---------- cena: mesmo enquadramento das referencias
piv = bpy.data.objects.new('Pivo', None); S.collection.objects.link(piv); piv.location = (0, 0, Z(627))
cam = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')); S.collection.objects.link(cam)
cam.data.type = 'ORTHO'; cam.data.ortho_scale = 1254/400; cam.parent = piv; cam.location = (.005, -8, 0); cam.rotation_euler = (math.pi/2, 0, 0); S.camera = cam
sun = bpy.data.objects.new('Sol', bpy.data.lights.new('Sol', 'SUN')); S.collection.objects.link(sun); sun.data.energy = 3.2; sun.data.angle = 0; sun.data.use_shadow = MODO == 'malha'
for k, v in dict(shadow_filter_radius=.5, shadow_maximum_resolution=.001).items():
    if hasattr(sun.data, k): setattr(sun.data, k, v)
W = bpy.data.worlds.new('Mundo'); S.world = W; W.use_nodes = True
bg = next(x for x in W.node_tree.nodes if x.type == 'BACKGROUND'); bg.inputs[0].default_value = (0, 0, 0, 1)
S.render.engine = 'BLENDER_EEVEE'; S.eevee.taa_render_samples = 64; S.view_settings.view_transform = 'Standard'; S.render.film_transparent = True
# ---------- controles: propriedades do objeto "Controles" (aba Object > Custom Properties)
ctl = bpy.data.objects.new('Controles', None); S.collection.objects.link(ctl); ctl.empty_display_type = 'CIRCLE'; ctl.empty_display_size = .3; ctl.location = (1.6, 0, 1.2); ctl.rotation_euler = (math.pi/2, 0, 0)
ARKIT = [a+s for a in 'eyeBlink eyeLookDown eyeLookIn eyeLookOut eyeLookUp eyeSquint eyeWide mouthSmile mouthFrown mouthDimple mouthStretch mouthPress mouthLowerDown mouthUpperUp browDown browOuterUp cheekSquint noseSneer'.split() for s in ('Left', 'Right')]+'jawForward jawLeft jawRight jawOpen mouthClose mouthFunnel mouthPucker mouthLeft mouthRight mouthRollLower mouthRollUpper mouthShrugLower mouthShrugUpper browInnerUp cheekPuff tongueOut'.split()
CHAVES = ARKIT+['fala_'+v for v in 'AIUEO']; tem = {kb.name for ob in [head]+decs if ob.data.shape_keys for kb in ob.data.shape_keys.key_blocks[1:]}
assert tem == set(CHAVES), (set(CHAVES)-tem, tem-set(CHAVES))
for p in CHAVES: ctl[p] = 0.; ctl.id_properties_ui(p).update(min=0, max=1, soft_min=0, soft_max=1)
for ob in [head]+decs:
    if ob.data.shape_keys:
        for kb in ob.data.shape_keys.key_blocks[1:]:
            d = kb.driver_add('value').driver; v = d.variables.new(); v.name = 'v'; v.targets[0].id = ctl; v.targets[0].data_path = f'["{kb.name}"]'; d.type = 'SCRIPTED'; d.expression = 'v'
def dois(**k): return {a+l: v for a, v in k.items() for l in ('Left', 'Right')}
PRE = dict(alegria={**dois(mouthSmile=1, cheekSquint=.7), 'browInnerUp': .25}, raiva=dois(browDown=1, mouthFrown=1, eyeSquint=.35, noseSneer=.4), tristeza={**dois(mouthFrown=.9, eyeBlink=.18), 'browInnerUp': 1.},
    diversao={**dois(mouthSmile=1, eyeBlink=1, browOuterUp=.4), 'jawOpen': .55}, surpresa={**dois(eyeWide=1, browOuterUp=1), 'browInnerUp': .8, 'fala_O': 1.})
if PASTA: PRE['alegria']['jawOpen'] = .5; PRE['alegria'].pop('cheekSquintLeft'); PRE['alegria'].pop('cheekSquintRight')       # alegria de boca aberta, como na ficha
ctl['PRESETS'] = json.dumps(PRE)
def pose(k={}):
    for p in CHAVES: ctl[p] = float(k.get(p, 0))
    ctl.update_tag(); bpy.context.view_layer.update()
def anima():        # 8 s, 24 qps: piscar, olhar, falar as vogais, emocoes
    S.render.fps = 24; S.frame_start, S.frame_end = 1, 192; ch = {p: {1: 0., 192: 0.} for p in CHAVES}
    def toca(k, a, b, e=4):
        for p, v in k.items(): ch[p].update({a: 0., a+e: v, b-e: v, b: 0.})
    for f in (12, 66, 140): toca(dois(eyeBlink=1), f, f+8, 3)
    toca(dict(eyeLookOutLeft=1, eyeLookInRight=1), 22, 38); toca(dict(eyeLookInLeft=1, eyeLookOutRight=1), 36, 52)
    for i, v in enumerate('AIUEO'): toca({'fala_'+v: 1}, 54+i*9, 66+i*9, 4)
    toca(PRE['alegria'], 102, 126, 5); toca({'jawOpen': .5}, 108, 122); toca(PRE['raiva'], 126, 148, 5); toca(PRE['tristeza'], 148, 168, 5); toca(PRE['surpresa'], 168, 190, 5)
    for p, d in ch.items():
        if any(d.values()):
            for f, v in d.items(): ctl[p] = float(v); ctl.keyframe_insert(f'["{p}"]', frame=f)
ESPELHA45 = False; RES = dict(comparar=800, video=560, arkit=360, cabelo=800, corpo=800, roupa=800, angulos=640, rosto=700, expressoes=400, folha=560, luz=440).get(MODO, 640); S.render.resolution_x = S.render.resolution_y = RES
FUNDO = np.array([.985, .98, .975])
def mira(yaw, pitch=0):
    piv.rotation_euler = (math.radians(-pitch), 0, math.radians(yaw)); sun.rotation_euler = (math.radians(42), 0, math.radians(yaw))
def shot(yaw, pitch=0, sol=None):
    mira(yaw, pitch)
    if sol: sun.rotation_euler = (math.radians(sol[1]), 0, math.radians(sol[0]))
    p = os.path.join(OUT, f'_{PERS}_{MODO}.png'); S.render.filepath = p; bpy.ops.render.render(write_still=True); a = ler(p); os.remove(p)
    al = a[..., 3:4]; a[..., :3] = a[..., :3]*al+(1-al)*FUNDO; a[..., 3] = 1; return a
def erro(nome, a):       # distancia media/maxima entre os contornos, em px da referencia
    ref = ler(os.path.join(OUT, 'refs', nome+'.png'), RES); lado = [[], []]; k = 1254/RES; tab = []
    m1, m2 = (x[..., :3].min(2) < .84 for x in (ref, a))
    for y in range(int(40/k), int(1200/k), 3):
        p, q = np.where(m1[RES-1-y])[0], np.where(m2[RES-1-y])[0]
        if len(p) and len(q):
            e, d = (q[0]-p[0])*k, (q[-1]-p[-1])*k; lado[0].append(abs(e)); lado[1].append(abs(d))
            if len(lado[0]) % 9 == 0: tab.append((round(y*k), round(e), round(d)))
    off = np.median([t[1]+t[2] for t in tab if t[0] < 480])/2; print('enquadramento', nome, off)
    lado = [[abs(t[i]-off) for t in tab] for i in (1, 2)]; tab = [(a, round(b-off), round(c-off)) for a, b, c in tab if a > 480]
    print('ERRO', nome, 'esq %.1f/%.0f dir %.1f/%.0f' % (np.mean(lado[0]), max(lado[0]), np.mean(lado[1]), max(lado[1])), tab)
def folha(rows, name):
    rows = [r for r in rows if r]; name = PASTA+name.removeprefix('v6_') if PASTA and not CABELO else name
    a = np.concatenate([np.concatenate(r, 1) for r in rows[::-1]], 0).astype(np.float32); im = bpy.data.images.new(name, a.shape[1], a.shape[0])
    im.pixels.foreach_set(a.ravel()); im.filepath_raw = os.path.join(OUT, name+'.png'); im.file_format = 'PNG'; im.save()
    bpy.data.images.remove(im)
if PASTA: piv.location[2] += .42; cam.data.ortho_scale = 4.1       # o topete passa do quadro dos desenhos da B
S.eevee.taa_render_samples = 24 if MODO in ('arkit', 'luz') else 64
REF = lambda *n: [] if PASTA else [ler(os.path.join(OUT, 'refs', q+'.png'), RES) for q in n]
RB = lambda n: ler(os.path.join(OUT, 'refs_b', n+'.png'), RES)
ctl['MAPA'] = json.dumps(MAPA); ctl['RIGIDEZ'] = globals().get('RIGIDEZ_CABELO', 1.); ctl['PELE'] = json.dumps(PELE_CORES); ctl['LINHA'] = LINHA_COR; ctl['CADEIAS'] = json.dumps(CADEIAS); ctl['ESQUELETO'] = json.dumps(ESQUELETO); ctl['CADEIAS_ROUPA'] = json.dumps([dict(c, pontos=[CP(*p) for p in c['pontos']]) for c in CAD_R])
if MODO == 'cabelos':        # catalogo: monta e fotografa cada cabelo nesta cabeca (CABELOS=nome,nome limita)
    S.eevee.taa_render_samples = 16; S.render.resolution_x = S.render.resolution_y = int(os.environ.get('LADO', 420)); cam.data.ortho_scale = 4.5; piv.location[2] = Z(640)
    for q in (os.environ.get('CABELOS') or ','.join(ESTILOS)).split(','):
        try: [contorno(o) for o in monta_cabelo(q)]
        except Exception as e_: import traceback; print('FALHOU', q, repr(e_), traceback.extract_tb(e_.__traceback__)[-1][1:3], flush=True); continue
        f_ = [shot(y, 0, (y+15, 50)) for y in (0, 40, 90, 180)]; g_ = np.concatenate(f_, 1); im = bpy.data.images.new('q', g_.shape[1], g_.shape[0]); im.pixels.foreach_set(g_.astype('f4').ravel()); im.filepath_raw = os.path.join(OUT, 'cabelos/prontos', f'_cat_{PERS}_{q}.png'); im.file_format = 'PNG'; im.save(); print('OK', q, flush=True)
elif MODO == 'cabelos_vrm':  # um .blend por cabelo, na pasta de A[2], para cabelos/gerar.sh exportar
    mira(25); anima(); S.frame_set(1)
    for q in (os.environ.get('CABELOS') or ','.join(ESTILOS)).split(','): [contorno(o) for o in monta_cabelo(q)]; bpy.ops.wm.save_as_mainfile(filepath=os.path.join(A[2], f'{PERS}_{q}.blend'), copy=True); print('OK', q, flush=True)
elif MODO == 'cabelo' and CABELO:
    folha([[shot(y, 0, (y+15, 50)) for y in (0, 45, 90, 180)]], f'cabelos/prontos/{PERS}_{CABELO}'); mira(25); anima(); S.frame_set(1); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, f'cabelos/prontos/{PERS}_{CABELO}.blend'))
elif MODO == 'cabelo':
    folha([[] if PASTA else [RB(n) for n in ('cabelo_frente', 'cabelo_45', 'cabelo_perfil', 'cabelo_costas')], [shot(y, 0, (y+15, 50)) for y in (0, 45, 90, 180)]], 'v6_cabelo')
    mira(25); anima(); S.frame_set(1); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, PASTA+PERS+'.blend' if PASTA else 'cabeca_v6.blend'))
elif MODO == 'rosto':       # perfil e 45 graus sem cabelo contra os desenhos, depois com cabelo
    careca = [o for o in S.objects if o.name.startswith(('Cabelo_', 'Touca', 'Forro', 'Casco', 'Presilha'))]; corpo.hide_render = roupa.hide_render = True; com = [shot(y, 0, (y-15, 50)) for y in (90, 45, 0)]
    for o in careca: o.hide_render = True
    sem = [shot(y, 0, (y-15, 50)) for y in (90, 45, 0)]
    for n, a in zip(('perfil', 'tres_quartos', 'frente'), sem): PASTA or erro(n, a)
    folha([REF('perfil', 'tres_quartos', 'frente'), sem, com], 'v6_rosto')
elif MODO == 'expressoes':
    L = []
    for k in ({'jawOpen': 1}, {'fala_I': 1}, {'fala_U': 1}, {'fala_O': 1}, dois(eyeBlink=1), PRE['alegria'], PRE['raiva'], {'tongueOut': 1, 'jawOpen': .4}):
        pose(k); L.append([shot(y, 0, (y-15, 50)) for y in (90, 45, 0)])
    folha([sum(L[i:i+2], []) for i in range(0, 8, 2)], 'v6_expressoes')
elif MODO == 'angulos':
    L = [shot(y, 0, (y*0+30, 50)) for y in (0, 45, 90, 150, 210, 315)]+[shot(30, 55, (60, 50)), shot(180, 50, (210, 50))]; folha([L[:4], L[4:]], 'v6_angulos')
elif MODO == 'roupa':
    piv.location = (0, 0, CP(0, 730 if PASTA else 768, 0)[2]); cam.location = (0, -30, 0); cam.data.ortho_scale = (1760 if PASTA else 1536)*KC; cam.data.clip_end = 100; q = [shot(y, 0, (y-20, 50)) for y in (0, 90, 180, 40)]; per = []
    for (x, y, f), yaw, pit, esc in (((0, 400, 0), 0, 0, 4.2), ((0, 400, 0), 90, 5, 4.2), ((0, 400, 0), 200, 15, 4.2), ((60, 1420 if PASTA else 1300, 0), 35, 12, 5.)):
        piv.location = CP(x, y, f); cam.data.ortho_scale = esc; per.append(shot(yaw, pit, (yaw-20, 50)))
    vaz = np.ones_like(q[0]); vaz[..., :3] = FUNDO; folha([[] if PASTA else [RB('pad_aconchego'), RB('pad_lado'), RB('pad_costas'), vaz], q, per], 'v6_roupa')
elif MODO == 'corpo':         # corpo inteiro contra os desenhos, sem cabelo; depois mao e pe de perto
    roupa.hide_render = True
    for o in S.objects:
        if o.name.startswith(('Cabelo_', 'Touca', 'Forro', 'Casco', 'Presilha')): o.hide_render = True
    piv.location = (0, 0, CP(0, 768, 0)[2]); cam.location = (0, -30, 0); cam.data.ortho_scale = 1536*KC; cam.data.clip_end = 100; q = [shot(y, 0, (y-20, 50)) for y in (0, 90, 45, 180)]; per = []
    for (x, y, f), yaw, pit, esc in (((590, 344, 0), 0, 75, 2.2), ((590, 344, 0), 0, -70, 2.2), ((600, 344, 0), 50, 25, 2.2), ((117, 1450, 40), 40, 20, 3.)):
        piv.location = CP(x, y, f); cam.data.ortho_scale = esc; per.append(shot(yaw, pit, (yaw-20, 50)))
    vaz = np.ones_like(q[0]); vaz[..., :3] = FUNDO; folha([[] if PASTA else [RB('corpo_frente'), RB('corpo_lado'), vaz, vaz], q, per], 'v6_corpo')
elif MODO == 'video':
    anima(); S.eevee.taa_render_samples = 16; S.render.film_transparent = False; bg.inputs[0].default_value = tuple(FUNDO**2.2)+(1,); os.makedirs(os.path.join(OUT, '_q'), exist_ok=True); ini, fim = int(A[2]), int(A[3])
    for f in range(ini, fim+1):
        S.frame_set(f); mira(20*math.sin(f/192*2*math.pi)); sun.rotation_euler = (math.radians(50), 0, math.radians(40)); S.render.filepath = os.path.join(OUT, '_q', f'{f:03d}.png'); bpy.ops.render.render(write_still=True)
print('TRIS', {o.name: sum(len(p.vertices)-2 for p in o.data.polygons) for o in objs+decs if o.data}, 'TOTAL', sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in objs+decs))
print('FACES', len(head.data.polygons), 'OK')
