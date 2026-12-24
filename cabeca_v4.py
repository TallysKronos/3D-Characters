# Cabeca anime v4 (animavel), medida sobre refs/. Uso: blender -b --python cabeca_v4.py -- <pasta> [comparar|folha|malha|video]
# Unidades: 400 px = 1. x=(px-625)/400 | z=(600-py)/400 | f (para frente, = -y)=(645-px_perfil)/400
import bpy, bmesh, sys, os, math
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
A = sys.argv[sys.argv.index("--")+1:]; OUT = A[0]; MODO = A[1] if len(A) > 1 else 'folha'
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
Z = lambda y: (600-y)/400
I = lambda x, pts: float(np.interp(x, [p[0] for p in pts], [p[1] for p in pts]))

# ---------- medidas das referencias
LARG = [(45,.27),(64,.385),(94,.5175),(124,.614),(154,.6875),(184,.749),(214,.80),(244,.839),(274,.87),(304,.895),(334,.915),(364,.925),(394,.9325),(424,.9325),(454,.929),(484,.919),(514,.904),(544,.884),(570,.86),(600,.83),(660,.775),(720,.725),(780,.675),(800,.655)]
FRENTE = [(45,.29),(59,.395),(89,.535),(119,.635),(149,.715),(179,.782),(209,.835),(239,.88),(269,.9175),(299,.945),(329,.97),(359,.985),(389,.9975),(419,1.0),(449,1.0),(479,.985),(509,.948),(539,.90),(569,.86),(610,.825),(700,.80),(780,.80),(850,.785),(920,.76),(970,.72),(1020,.68)]
NUCA = [(45,-.32),(59,-.435),(89,-.5675),(119,-.665),(149,-.74),(179,-.80),(209,-.85),(239,-.89),(269,-.9225),(299,-.95),(329,-.97),(359,-.9825),(389,-.99),(419,-.9925),(449,-.99),(479,-.98),(509,-.965),(539,-.945),(569,-.92),(599,-.8875),(629,-.8475),(659,-.8025),(689,-.7475),(719,-.6825),(749,-.605),(779,-.51),(800,-.43)]
# linha media do perfil (com nariz, labios, queixo); abaixo do nariz esticada para o queixo da frente (980->1020)
est = lambda y: y if y < 732 else 732+(y-732)*(1020-732)/(980-732)
_p = [(528,263),(552,272),(576,280),(600,286),(618,288),(636,287),(660,282),(672,277),(684,270),(696,260),(708,247),(720,233),(732,226),(744,228),(756,235),(768,244),(780,253),(792,257),(804,256),(816,256),(828,262),(840,270),(852,270),(864,274),(876,284),(888,289),(900,291),(924,295),(948,300),(960,305),(972,315),(980,329)]
RECUO = [(560,.05),(610,.065),(735,.06),(800,.105),(960,.115),(1020,.12)]      # meio-termo entre perfil e 45 graus (as referencias divergem)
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
T += [[.625,1026,.0,816,.615,-.375,816,1],[.55,1015,.02,842,.53,-.315,838,.85],[.49,1004,.06,880,.43,-.26,872,.5],[.445,1024,.10,945,.380,-.222,935,.15],
      [.412,1070,.09,1035,.357,-.226,1030,0],[.405,1130,.07,1112,.368,-.283,1112,0],[.435,1172,.05,1170,.41,-.342,1170,0],[.48,1210,.05,1210,.45,-.39,1210,0]]
T = np.array(T, float); T[:, [1, 3, 6]] = (600-T[:, [1, 3, 6]])/400

def spline(P, sub, first=None):
    ext = np.vstack([first if first is not None else 2*P[0]-P[1], P, 2*P[-1]-P[-2]]); out = []
    for i in range(len(P)-1):
        a, b, c, d = ext[i:i+4]
        for t in np.arange(sub)/sub: out.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-3*c+d-a)*t**3))
    return np.array(out+[P[-1]])
SUB = 4; esp = T[1].copy(); esp[[0, 5]] = T[1][[5, 0]]; esp[4] *= -1
rows = spline(T, SUB, esp); jaw = JAW*SUB; NR, NS = len(rows), 112
def espelho(b): b = b.copy(); b[:, [0, 5]] = b[:, [5, 0]]; b[:, [1, 6]] = b[:, [6, 1]]; b[:, 4] *= -1; return b
_c = np.vstack([espelho(rows[1:21][::-1]), rows[:jaw+1]])          # suaviza cranio e rosto, coroa continua
for _ in range(8): _c[1:-3] = (_c[:-4]+2*_c[1:-3]+_c[2:-2])/4
rows[:jaw+1] = _c[20:]

def meio(x, z, base):
    y = 600-400*z
    if y < 580 or y > 1020: return 0
    sg = I(y, [(528,.30),(600,.13),(660,.085),(720,.080),(750,.085),(785,.13),(850,.15),(900,.20),(1020,.26)])
    return (I(y, MEIO)-base)*math.exp(-(x/sg)**2)*min(1, (y-580)/60)
OLHO = [(.10,.765),(.24,.748),(.42,.692),(.55,.625),(.66,.545),(.80,.42)]     # plano do olho: curvo na horizontal, reto na vertical
def cav(x, y):
    d = max(0, math.hypot((abs(x)-.41)/.27, (y-592)/118)-.74); return math.exp(-(d/.27)**2)
verts = [(0, .02, rows[0][1])]; sombra = [0.]
for ri in range(1, NR):
    Ff, Fz, Sf, Sz, W, Bf, Bz, k = rows[ri]; k = min(1, max(0, k))
    for j in range(NS):
        a = 2*math.pi*j/NS; s, c = abs(math.sin(a)), math.cos(a); x = W*math.sin(a)
        if c >= 0:
            n_ = I(600-400*Fz, [(470,2.),(600,2.25),(720,2.35),(850,2.85),(950,2.9),(1020,2.4)])       # planta: oval no cranio, frente reta no rosto
            v = 1-(math.sqrt(s*s+.03)-.1732)/(math.sqrt(1.03)-.1732)*(.82+.18*s**4)   # planta em V
            f = Sf+(Ff-Sf)*((1-k)*(1-min(1, s)**n_)**(1/n_)+k*(.35*c+.65*max(0, v)))
            zv = .6*(math.sqrt(s*s+.01)-.1)/.905+.4*s**6
            z = Fz+(Sz-Fz)*((1-k)*s**1.6+k*zv)
            if ri <= jaw:
                f += meio(x, z, I(600-400*z, FRENTE))
                m = cav(x, 600-400*z); f += (I(abs(x), OLHO)-f)*m*min(1, max(0, (c-.15)/.2))
        else: f = Sf+(Bf-Sf)*(-c)**(.97+.36*min(1, max(0, (600-400*Fz-690)/280))*max(0, 1-max(0, ri-jaw)/22)); z = Bz+(Sz-Bz)*s**1.6
        verts.append((x, -f, z)); y = 600-400*z
        borda = I(c, [(-.12,700),(0,850),(.25,915),(.5,985),(.75,1058),(1,1106)])     # sombra do queixo, lida da referencia
        sombra.append(min(1, max(0, .5+(borda-y)/120)) if ri > jaw else 0.)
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
PELE, n, e, o = base('Pele', 'FFD1B8')
d = n.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value = (1, 1, 1, 1)
s = n.nodes.new('ShaderNodeShaderToRGB'); r = n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'
r.color_ramp.elements[0].color = lin('FFD1B8')  # troque por 'F0967A' para a luz tambem sombrear o rosto
r.color_ramp.elements[0].position = 0; r.color_ramp.elements[1].position = .035; r.color_ramp.elements[1].color = lin('FFD1B8')
n.links.new(d.outputs[0], s.inputs[0]); n.links.new(s.outputs[0], r.inputs[0]); at = n.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'sombra'; gt = n.nodes.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = .5
mi = n.nodes.new('ShaderNodeMix'); mi.data_type = 'RGBA'; mi.inputs[7].default_value = lin('F0967A')
n.links.new(at.outputs['Fac'], gt.inputs[0]); n.links.new(gt.outputs[0], mi.inputs[0]); n.links.new(r.outputs[0], mi.inputs[6]); n.links.new(mi.outputs[2], e.inputs[0])
LINHA = base('Contorno', '4F2816', True)[0]
def arte(name, arq):
    m, n, e, o = base(name, 'FFFFFF'); t = n.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(OUT, arq)); t.image.pack(); t.extension = 'CLIP'
    tr = n.nodes.new('ShaderNodeBsdfTransparent'); mx = n.nodes.new('ShaderNodeMixShader')
    n.links.new(t.outputs[0], e.inputs[0]); gt = n.nodes.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = .5; n.links.new(t.outputs[1], gt.inputs[0]); n.links.new(gt.outputs[0], mx.inputs[0]); n.links.new(tr.outputs[0], mx.inputs[1]); n.links.new(e.outputs[0], mx.inputs[2]); n.links.new(mx.outputs[0], o.inputs[0])
    m.surface_render_method = 'DITHERED'; return m

head = mkobj('Cabeca', verts, faces, [PELE, LINHA], False)
head.data.attributes.new('sombra', 'FLOAT', 'POINT').data.foreach_set('value', sombra)
# normais de sombreamento suavizadas por regiao (rosto | pescoco), mantendo a quina da mandibula
bm = bmesh.new(); bm.from_mesh(head.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(head.data); bm.free()
N = np.array([v.normal[:] for v in head.data.vertices]); G = N[1:].reshape(NR-1, NS, 3)
def suave(g, it):
    for _ in range(it):
        up = np.vstack([g[:1], g[:-1]]); dn = np.vstack([g[1:], g[-1:]])
        g = (g*2+up+dn+np.roll(g, 1, 1)+np.roll(g, -1, 1))/6; g /= np.linalg.norm(g, axis=2, keepdims=True)
    return g
G = np.vstack([suave(G[:jaw-1], 60), suave(G[jaw-1:], 12)])
G[:jaw-1, :, 2] += .30; G /= np.linalg.norm(G, axis=2, keepdims=True)      # rosto sempre claro, sombra so sob a mandibula
N[1:] = G.reshape(-1, 3)
head.data.normals_split_custom_set_from_vertices([tuple(x) for x in N])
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
    x = (px-626)/400; z = Z(py); ax = abs(x); lim = I(py, [(470,.80),(505,.64)])
    viz = lambda q: max(fsurf(q+a, z+b) for a in (-.014, 0, .014) for b in (-.014, 0, .014))
    f = viz(ax)
    if ax > lim: f = max(f if ax < .74 else -9, fsurf(lim, z)-(ax-lim)*(.55+.6*(ax-lim)))
    if 500 < py < 690: f = max(f, I(min(ax, .80), OLHO)+.004)
    return (x, -(f+.012), z)
decs = []
# ---------- pecas animaveis. px,py sempre no desenho da metade esquerda; sd=-1 e o olho direito da personagem (D), sd=1 o esquerdo (E)
CIMA = [(361,573),(375,560),(395,552),(418,546),(440,545),(465,548),(490,557),(510,569),(531,590)]
BAIXO = [(361,573),(363,592),(370,612),(381,631),(400,650),(420,659),(445,662),(470,661),(503,658),(520,635),(529,612),(531,590)]
FECHO = [(330,578),(345,586),(360,598),(375,608),(396,621),(420,630),(444,634),(468,634),(492,630),(516,622),(540,610),(551,602)]   # lido de olhos_fechados.png
VINCO = [(364,552),(400,535),(450,528),(500,536),(541,556)]
def olho(px, py, lift, sai=0.):
    x, y, z = prosto(px-.7, min(655, max(548, py))); return (x, y+.006-lift-sai*max(0, 548-py)/400, Z(py))
def peca(nome, mat, x0, x1, y0, y1, nx, ny, lados, pos, chaves):
    """malha em grade com uma shape key por alvo; pos(px,py) -> ponto; chaves: nome -> funcao(px,py,sd) -> novo (px,py)"""
    for sd in lados:
        P = [(x0+(x1-x0)*i/nx, y0+(y1-y0)*k/ny) for i in range(nx+1) for k in range(ny+1)]
        def monta(f):
            o = []
            for p in P: x, y, z = pos(*f(*p, sd)); o.append((x if sd < 0 else -x, y, z))
            return o
        ob = mkobj(nome+('' if len(lados) == 1 else '_D' if sd < 0 else '_E'), monta(chaves['Basis']), [(q, q+1, q+ny+2, q+ny+1) for i in range(nx) for k in range(ny) for q in [i*(ny+1)+k]], [mat], False)
        L = ob.data.uv_layers.new()
        for l in ob.data.loops: L.data[l.index].uv = (P[l.vertex_index][0]/1254, 1-P[l.vertex_index][1]/1254)
        ob.visible_shadow = False; ob.shape_key_add(name='Basis')
        for k, f in chaves.items():
            if k != 'Basis':
                kb = ob.shape_key_add(name=k); kb.data.foreach_set('co', np.array(monta(f)).ravel())
        decs.append(ob)
camada = lambda n: arte(n, f'camadas/{n}.png')
igual = lambda x, y, s: (x, y); D2 = (-1, 1)
peca('Esclera', camada('esclera'), 355, 537, 538, 668, 30, 24, D2, lambda x, y: olho(x, y, .002), {'Basis': igual})
def olhar(dx, dy):
    def f(x, y, s):
        x2 = x+(-dx*s if s > 0 else dx); return x2, max(I(x2, CIMA)-7, min(I(x2, BAIXO)+2, y+dy))
    return f
peca('Iris', camada('iris'), 400, 517, 533, 663, 26, 30, D2, lambda x, y: olho(x, y, .005), {'Basis': igual, 'olhar_dir': olhar(17, 0), 'olhar_esq': olhar(-17, 0), 'olhar_cima': olhar(0, -13), 'olhar_baixo': olhar(0, 13)})
PALP = base('Palpebra', 'FFD1B8')[0]
def tira(topo, fundo): return lambda x, y, s: (x, topo(x)+(fundo(x)-topo(x))*y)       # y = 0..1
peca('Palpebra_Sup', PALP, 357, 535, 0, 1, 44, 12, D2, lambda x, y: olho(x, y, .010), {'Basis': tira(lambda x: I(x, CIMA)-17, lambda x: I(x, CIMA)-2), 'piscar': tira(lambda x: I(x, CIMA)-17, lambda x: max(I(x, CIMA), I(x, FECHO)+3))})
peca('Palpebra_Inf', PALP, 357, 535, 0, 1, 44, 12, D2, lambda x, y: olho(x, y, .009), {'Basis': tira(lambda x: I(x, BAIXO)+3, lambda x: I(x, BAIXO)+10), 'piscar': tira(lambda x: min(I(x, BAIXO)+3, I(x, FECHO)-3), lambda x: I(x, BAIXO)+10)})
def fecha_sup(x, y, s):
    d = y-(I(x, CIMA)-10); x2 = 540-(551-x)*.72; return x2, I(x2, FECHO)-(.22 if d < 0 else .08)*d
peca('Cilio_Sup', camada('cilio_sup'), 286, 556, 496, 636, 90, 48, D2, lambda x, y: olho(x, y, .017, .45), {'Basis': igual, 'piscar': fecha_sup})
peca('Cilio_Inf', camada('cilio_inf'), 360, 508, 630, 682, 40, 14, D2, lambda x, y: olho(x, y, .013), {'Basis': igual, 'piscar': lambda x, y, s: (x, I(x, FECHO)+.25*(y-I(x, BAIXO)))})
peca('Dobra', camada('dobra'), 410, 562, 496, 562, 40, 20, D2, lambda x, y: prosto(x-.7, y), {'Basis': igual, 'piscar': lambda x, y, s: (x, I(x, VINCO))})
peca('Dobra_Fechada', camada('dobra_fechada'), 355, 550, 518, 562, 44, 16, D2, lambda x, y: (lambda p: (p[0], p[1]-.014, p[2]))(prosto(x-.7, y)), {'Basis': lambda x, y, s: (430+(x-355)*.55, 512), 'piscar': igual})
peca('Cilio_Fechado', camada('cilio_fechado'), 305, 556, 574, 656, 80, 36, D2, lambda x, y: olho(x, y, .015), {'Basis': lambda x, y, s: (366+(x-305)*.62, I(366+(x-305)*.62, CIMA)-10+.10*(y-I(x, FECHO))), 'piscar': igual})
peca('Sobrancelha', camada('sobrancelha'), 300, 566, 427, 486, 60, 16, D2, lambda x, y: prosto(x-.7, y), {'Basis': igual, 'sobrancelha': lambda x, y, s: (x, y-16)})
peca('Nariz', camada('nariz'), 608, 647, 716, 766, 10, 14, (-1,), prosto, {'Basis': igual})
ABRE = False
def aberta(x, y):
    global ABRE; ABRE = True; return x, y
def cavb(px, py): return .075*max(0, 1-((px-626.5)/66)**2-((py-862)/62)**2)      # cavidade da boca aberta
def boca(l): return lambda x, y: (lambda p: (p[0], p[1]-l, p[2]))(prosto(x, y))
peca('Boca_Fechada', camada('boca_fechada'), 570, 684, 824, 884, 40, 24, (-1,), boca(.004), {'Basis': igual, 'boca_A': lambda x, y, s: (x, 806+.15*(y-845)) if y < 856 else (627+(x-627)*.3, 900)})
peca('Boca_A', camada('boca_a'), 555, 698, 798, 929, 44, 44, (-1,), lambda x, y: (lambda p: (p[0], p[1]-.001+(cavb(x, y) if ABRE else 0), p[2]))(prosto(x, y)), {'Basis': lambda x, y, s: (627+(x-627)*.62, 845), 'boca_A': lambda x, y, s: aberta(x, y)})
# mandibula desce junto com a boca (queixo 22 px mais baixo em boca_a.png)
sm = lambda t: (lambda u: u*u*(3-2*u))(min(1, max(0, t)))
head.shape_key_add(name='Basis'); kb = head.shape_key_add(name='boca_A')
for ri in range(1, NR):
    for j in range(NS):
        i = vid(ri, j); x, y, z = verts[i]; w = sm((-y-.02)/.5)
        w *= sm((600-400*z-840)/150) if ri <= jaw else max(0, 1-(ri-jaw)/16)**1.5
        kb.data[i].co = (x, y+.02*w+(1.2*cavb(626+400*x, 600-400*z) if y < -.3 else 0), z-22/400*w)

# ---------- orelhas: contorno do perfil, abertura da vista frontal
EC = np.array([(615,625),(625,595),(645,565),(670,549),(688,545),(710,551),(732,575),(746,610),(750,640),(744,675),(722,712),(690,752),(665,782),(640,793),(620,792),(603,784),(604,740),(608,680)], float)
C = np.array([676., 662.]); q = EC-C; th = np.arctan2(q[:, 1], q[:, 0]); od = np.argsort(th); th, rr = th[od], np.hypot(*q.T)[od]
NA = 72; ang = np.linspace(-math.pi, math.pi, NA, endpoint=False); rad = np.interp(ang, th, rr, period=2*math.pi)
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
    v, f = [], []; nr = 14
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
    decs.append(decal('Arte_Orelha_'+'ED'[sd < 0], O_, 608, 736, 566, 750, 24, 34, lado)); return ob
O_ = arte('ArteOrelha', 'refs/arte_orelha.png'); objs = [head, ear(1), ear(-1)]
for ob in objs:
    m = ob.modifiers.new('Contorno', 'SOLIDIFY'); m.thickness = .010; m.offset = 1; m.use_flip_normals = True; m.material_offset = 1; m.use_rim = False
    if ob is head:      # sem linha interna na dobra sob o queixo
        vg = ob.vertex_groups.new(name='Contorno'); vg.add(list(range(len(verts))), 1, 'REPLACE'); vg.add([vid(q, j) for q in range(jaw+6, jaw+13) for j in range(NS) if 9 < min(j, NS-j) < 34], 0, 'REPLACE'); m.vertex_group = 'Contorno'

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
for p, lo in dict(piscar_E=0, piscar_D=0, boca_A=0, olhar_x=-1, olhar_y=-1, sobrancelha=-1).items():
    ctl[p] = 0.; ctl.id_properties_ui(p).update(min=lo, max=1, soft_min=lo, soft_max=1)
def liga(kb, prop, expr='v'):
    kb.slider_min = -1; d = kb.driver_add('value').driver; v = d.variables.new(); v.name = 'v'; v.targets[0].id = ctl; v.targets[0].data_path = f'["{prop}"]'; d.type = 'SCRIPTED'; d.expression = expr
EXPR = dict(olhar_dir=('olhar_x', 'max(-v, 0)'), olhar_esq=('olhar_x', 'max(v, 0)'), olhar_cima=('olhar_y', 'max(v, 0)'), olhar_baixo=('olhar_y', 'max(-v, 0)'))
for ob in [head]+decs:
    if ob.data.shape_keys:
        for kb in ob.data.shape_keys.key_blocks[1:]:
            if kb.name == 'piscar': liga(kb, 'piscar'+ob.name[-2:])
            else: liga(kb, *EXPR.get(kb.name, (kb.name,)))
def pose(**k):
    for p in ('piscar_E', 'piscar_D', 'boca_A', 'olhar_x', 'olhar_y', 'sobrancelha'): ctl[p] = float(k.get(p, k.get('piscar', 0) if p[:6] == 'piscar' else 0))
    ctl.update_tag(); bpy.context.view_layer.update()
def anima():        # demonstracao de 4 s, 24 qps
    S.render.fps = 24; S.frame_start, S.frame_end = 1, 96
    K = dict(piscar=[(1,0),(10,0),(13,1),(14,1),(18,0),(60,0),(63,1),(64,1),(68,0),(96,0)], olhar_x=[(1,0),(20,0),(25,-1),(36,-1),(42,1),(52,1),(58,0)], olhar_y=[(1,0),(36,0),(42,.5),(52,.5),(58,0)],
             boca_A=[(1,0),(66,0),(69,1),(72,.35),(75,.9),(79,.15),(82,.8),(88,.8),(93,0)], sobrancelha=[(1,0),(64,0),(69,.8),(88,.8),(93,0)])
    for p, ks in K.items():
        for q in (('piscar_E', 'piscar_D') if p == 'piscar' else (p,)):
            for f, v in ks: ctl[q] = float(v); ctl.keyframe_insert(f'["{q}"]', frame=f)
RES = dict(comparar=800, video=560).get(MODO, 640); S.render.resolution_x = S.render.resolution_y = RES
FUNDO = np.array([.985, .98, .975])
def mira(yaw, pitch=0):
    piv.rotation_euler = (math.radians(-pitch), 0, math.radians(yaw)); sun.rotation_euler = (math.radians(42), 0, math.radians(yaw))
def shot(yaw, pitch=0):
    mira(yaw, pitch); p = os.path.join(OUT, f'_{MODO}.png'); S.render.filepath = p; bpy.ops.render.render(write_still=True); a = ler(p); os.remove(p)
    al = a[..., 3:4]; a[..., :3] = a[..., :3]*al+(1-al)*FUNDO; a[..., 3] = 1; return a
def ler(p, tam=None):
    im = bpy.data.images.load(p)
    if tam: im.scale(tam, tam)
    a = np.array(im.pixels[:]).reshape(im.size[1], im.size[0], 4); bpy.data.images.remove(im); return a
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
    a = np.concatenate([np.concatenate(r, 1) for r in rows[::-1]], 0).astype(np.float32); im = bpy.data.images.new(name, a.shape[1], a.shape[0])
    im.pixels.foreach_set(a.ravel()); im.filepath_raw = os.path.join(OUT, name+'.png'); im.file_format = 'PNG'; im.save()
    bpy.data.images.remove(im)
if MODO == 'comparar':
    fr = [shot(0)]; pose(piscar=1); fr.append(shot(0)); pose(boca_A=1); fr.append(shot(0)); pose()
    nomes = ('frente', 'olhos_fechados', 'boca_a'); folha([[ler(os.path.join(OUT, 'refs', n+'.png'), RES) for n in nomes], fr], 'v4_comparacao')
    for q in zip(nomes, fr): erro(*q)
    mira(25); anima(); S.frame_set(1); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'cabeca_v4.blend'))
elif MODO == 'folha':
    L = []
    for v, k in [((30,0),{}),((30,0),dict(piscar=.5)),((30,0),dict(piscar=1)),((30,0),dict(boca_A=1, sobrancelha=.8)),((0,0),dict(olhar_x=1)),((0,0),dict(olhar_x=-1, olhar_y=1)),((45,0),dict(piscar_E=1, boca_A=.5)),((90,0),dict(boca_A=1)),
                 ((0,0),dict(piscar=.5)),((0,0),dict(olhar_y=-1)),((90,0),dict(piscar=1)),((90,0),{})]: pose(**k); L.append(shot(*v))
    folha([L[:4], L[4:8], L[8:]], 'v4_expressoes')
elif MODO == 'video':
    anima(); S.eevee.taa_render_samples = 16; S.render.film_transparent = False; bg.inputs[0].default_value = tuple(FUNDO**2.2)+(1,)
    os.makedirs(os.path.join(OUT, '_q'), exist_ok=True)
    for f in range(1, 97):
        S.frame_set(f); mira(22+14*math.sin(f/96*2*math.pi)); S.render.filepath = os.path.join(OUT, '_q', f'{f:03d}.png'); bpy.ops.render.render(write_still=True)
else:
    cl = bpy.data.materials.new('Argila'); cl.use_nodes = True; b = next(x for x in cl.node_tree.nodes if x.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = (.42, .38, .36, 1); b.inputs['Roughness'].default_value = .6; bg.inputs[0].default_value = (.25, .26, .3, 1)
    for x in objs: x.modifiers['Contorno'].show_render = False; x.data.materials[0] = cl
    head.data.attributes.remove(head.data.attributes['custom_normal'])
    for x in decs: x.hide_render = True
    V = (0, 45, 90, 150); c1 = [shot(y) for y in V]; fio = base('Fio', '241C2C')[0]
    for x in objs:
        w = x.copy(); w.data = x.data.copy(); w.modifiers.clear(); w.data.materials.clear(); w.data.materials.append(fio); S.collection.objects.link(w); m = w.modifiers.new('w', 'WIREFRAME'); m.thickness = .004
    folha([c1, [shot(y) for y in V]], 'v4_malha')
print('FACES', len(head.data.polygons), 'OK')
