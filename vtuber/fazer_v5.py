s = open('cabeca_v4.py', encoding='utf8').read()
def r(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
def corta(ini, fim, novo):
    global s
    i = s.index(ini); j = s.index(fim, i); s = s[:i]+novo+s[j:]
r("# Cabeca anime v4 (animavel), medida sobre refs/. Uso: blender -b --python cabeca_v4.py -- <pasta> [comparar|folha|malha|video]", "# Cabeca anime v5 (52 expressoes ARKit + vogais, sombra por normal map). Uso: blender -b --python cabeca_v5.py -- <pasta> [comparar|folha|arkit|luz|video]")
r("import bpy, bmesh, sys, os, math", "import bpy, bmesh, sys, os, math, json")
r("NR, NS = len(rows), 112", "NR, NS = len(rows), 88")
r("9 < min(j, NS-j) < 34", "7 < min(j, NS-j) < 27")
# --- pele em dois tons + normal map nas normais dos vertices
r("r.color_ramp.elements[0].color = lin('FFD1B8')  # troque por 'F0967A' para a luz tambem sombrear o rosto", "r.color_ramp.elements[0].color = lin('F0967A')")
r("head.data.normals_split_custom_set_from_vertices([tuple(x) for x in N])", """def ler_px(p, tam):
    im = bpy.data.images.load(os.path.join(OUT, p)); im.colorspace_settings.name = 'Non-Color'; im.scale(tam, tam); a = np.empty(tam*tam*4, 'f4'); im.pixels.foreach_get(a); bpy.data.images.remove(im); return a.reshape(tam, tam, 4)[::-1]
MN = ler_px('refs/normal_rosto.png', 627)[..., :3]*2-1; MN = (MN+MN[:, ::-1]*[-1, 1, 1])/2      # simetrico
for _ in range(NMSUAVE): MN[1:-1, 1:-1] = (MN[1:-1, 1:-1]*2+MN[:-2, 1:-1]+MN[2:, 1:-1]+MN[1:-1, :-2]+MN[1:-1, 2:])/6
def nmapa(px, py):
    q = MN[int(min(626, max(0, py/2))), int(min(626, max(0, px/2)))]; v = np.array([q[0], -q[2], q[1]]); return v/max(1e-6, np.linalg.norm(v))
NG = N.copy()
for i in range(1, (jaw-1)*NS+1):
    x, y, z = verts[i]; frente = max(0, min(1, (-N0[i][1]-.15)/.35)); py = 600-400*z
    if y < 0 and frente > 0:
        w = frente*max(0, min(1, (1010-py)/60)); N[i] = N[i]*(1-w)+nmapa(626+400*x, py)*w
N /= np.linalg.norm(N, axis=1, keepdims=True)
_g = N[1:].reshape(NR-1, NS, 3); _s = suave(_g[:jaw-1], 3); _q = suave(_g[:jaw-1], 40); _w = np.clip((600-400*np.array([v[2] for v in verts[1:]]).reshape(NR-1, NS)[:jaw-1]-860)/90, 0, 1)[..., None]
_w = _w*np.clip((np.abs(np.array([v[0] for v in verts[1:]]).reshape(NR-1, NS)[:jaw-1])-.12)/.15, 0, 1)[..., None]; _g[:jaw-1] = _s*(1-_w)+_q*_w; N[1:] = _g.reshape(-1, 3); N /= np.linalg.norm(N, axis=1, keepdims=True)
head.data.normals_split_custom_set_from_vertices([tuple(x) for x in N])
from mathutils.kdtree import KDTree
kdt = KDTree(len(verts)); [kdt.insert(Vector(v), i) for i, v in enumerate(verts)]; kdt.balance()
def normal_da_cabeca(ob): ob.data.normals_split_custom_set_from_vertices([tuple(N[kdt.find(v.co)[1]]) for v in ob.data.vertices])""")
r("N = np.array([v.normal[:] for v in head.data.vertices]); G =", "N = np.array([v.normal[:] for v in head.data.vertices]); N0 = N.copy(); NMSUAVE = 6; G =")
# --- pecas: nomes ARKit, '@' vira Left/Right; celulas transparentes sao descartadas
corta("def peca(", "camada = lambda", '''TR = 0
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
''')
corta("peca('Esclera'", "# ---------- orelhas", '''sm = lambda t: (lambda u: u*u*(3-2*u))(min(1, max(0, t)))
sobe = lambda d: lambda x, y, s: (x, y-d)
peca('Esclera', camada('esclera'), 355, 537, 538, 668, 18, 14, D2, lambda x, y: olho(x, y, .002), {'Basis': igual, 'eyeWide@': lambda x, y, s: (x, y-8*sm((600-y)/50))})
def olhar(dx, dy):
    def f(x, y, s): x2 = x+dx; return x2, max(I(x2, CIMA)-7, min(I(x2, BAIXO)+2, y+dy))
    return f
peca('Iris', camada('iris'), 400, 517, 533, 663, 14, 16, D2, lambda x, y: olho(x, y, .005), {'Basis': igual, 'eyeLookIn@': olhar(17, 0), 'eyeLookOut@': olhar(-17, 0), 'eyeLookUp@': olhar(0, -13), 'eyeLookDown@': olhar(0, 13)})
PALP = PELE.copy(); PALP.name = 'Palpebra'
def tira(topo, fundo): return lambda x, y, s: (x, topo(x)+(fundo(x)-topo(x))*y)       # y = 0..1
c_ = lambda d: lambda x: I(x, CIMA)-d
b_ = lambda d: lambda x: I(x, BAIXO)+d
arco = lambda x: math.sqrt(max(0, 1-((x-446)/90)**2))
peca('Palpebra_Sup', PALP, 357, 535, 0, 1, 26, 6, D2, lambda x, y: olho(x, y, .010), {'Basis': tira(c_(17), c_(2)), 'eyeBlink@': tira(c_(17), lambda x: max(I(x, CIMA), I(x, FECHO)+3)), 'eyeWide@': tira(c_(23), c_(9))})
peca('Palpebra_Inf', PALP, 357, 535, 0, 1, 26, 5, D2, lambda x, y: olho(x, y, .009), {'Basis': tira(b_(3), b_(10)), 'eyeBlink@': tira(lambda x: min(I(x, BAIXO)+3, I(x, FECHO)-3), b_(10)),
     'eyeSquint@': tira(lambda x: I(x, BAIXO)+3-15*arco(x), b_(10)), 'cheekSquint@': tira(lambda x: I(x, BAIXO)+3-8*arco(x), b_(10))})
def fecha_sup(x, y, s):
    d = y-(I(x, CIMA)-10); x2 = 540-(551-x)*.72; return x2, I(x2, FECHO)-(.22 if d < 0 else .08)*d
peca('Cilio_Sup', camada('cilio_sup'), 286, 556, 496, 636, 54, 28, D2, lambda x, y: olho(x, y, .017, .45), {'Basis': igual, 'eyeBlink@': fecha_sup, 'eyeWide@': sobe(7)})
peca('Cilio_Inf', camada('cilio_inf'), 360, 508, 630, 682, 26, 8, D2, lambda x, y: olho(x, y, .013), {'Basis': igual, 'eyeBlink@': lambda x, y, s: (x, I(x, FECHO)+4+.02*(y-I(x, BAIXO))),
     'eyeSquint@': lambda x, y, s: (x, y-15*arco(x)), 'cheekSquint@': lambda x, y, s: (x, y-8*arco(x))})
peca('Dobra', camada('dobra'), 410, 562, 496, 562, 26, 12, D2, lambda x, y: prosto(x-.7, y), {'Basis': igual, 'eyeBlink@': lambda x, y, s: (x, I(x, VINCO)), 'eyeWide@': sobe(4)})
peca('Dobra_Fechada', camada('dobra_fechada'), 355, 550, 518, 562, 32, 10, D2, lambda x, y: (lambda p: (p[0], p[1]-.014, p[2]))(prosto(x-.7, y)), {'Basis': lambda x, y, s: (430+(x-355)*.55, 512), 'eyeBlink@': igual})
peca('Cilio_Fechado', camada('cilio_fechado'), 305, 556, 574, 656, 50, 22, D2, lambda x, y: olho(x, y, .015), {'Basis': lambda x, y, s: (366+(x-305)*.62, I(366+(x-305)*.62, CIMA)-10+.10*(y-I(x, FECHO))), 'eyeBlink@': igual})
wi = lambda x: min(1, max(0, (x-315)/240))          # 0 na ponta de fora da sobrancelha, 1 na de dentro
peca('Sobrancelha', camada('sobrancelha'), 300, 566, 427, 486, 34, 8, D2, lambda x, y: prosto(x-.7, y), {'Basis': igual, 'browInnerUp': lambda x, y, s: (x-4*wi(x), y-70*wi(x)+12*(1-wi(x))),
     'browDown@': lambda x, y, s: (x+14*wi(x), y-6+82*wi(x)), 'browOuterUp@': lambda x, y, s: (x, y-16*(1-wi(x))-5*wi(x)), 'noseSneer@': lambda x, y, s: (x+2*wi(x), y+6*wi(x))})
peca('Nariz', camada('nariz'), 608, 647, 716, 766, 6, 8, (-1,), prosto, {'Basis': igual, 'noseSneerLeft': lambda x, y, s: (x+1, y-2), 'noseSneerRight': lambda x, y, s: (x-1, y-2), 'mouthUpperUpLeft': sobe(1), 'mouthUpperUpRight': sobe(1)})

# ---------- boca: contorno de cima (U) e de baixo (L) que se deformam; o interior e desenhado em coordenadas do proprio contorno
BOCAS = {k: [np.array(c) for c in v] for k, v in json.load(open(os.path.join(OUT, 'camadas/bocas.json'))).items()}
_m = (BOCAS['i'][0]+BOCAS['i'][1])/2; BOCAS['i'] = [_m+(c-_m)*[1.06, 2.] for c in BOCAS['i']]        # I um pouco mais aberto, para ler na live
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
def cavb(px, py): return .075*max(0, 1-((px-626.5)/66)**2-((py-862)/62)**2)      # cavidade da boca aberta
abertura = lambda c: min(1.2, max(0, (c[1][:, 1]-c[0][:, 1]).max()/(A_[1][:, 1]-A_[0][:, 1]).max()))
CAVA = {k: (1. if k == 'jawOpen' else -1. if k == 'mouthClose' else abertura(FORMAS[k]) if k[:5] == 'fala_' else 0) for k in FORMAS}
def boca_peca(nome, mat, F, pontos, uv, lift, fundo):
    """pontos(U, L) -> lista de px; fundo = acompanha a cavidade"""
    def monta(c, cv):
        o = []
        for px, py in pontos(*c): x, y, z = prosto(px, py); o.append((x, y+.012-lift+(cv*max(0, 1 if cv < 0 else 1)*cavb(px, py) if fundo else 0), z))
        return np.array(o)
    ob = mkobj(nome, monta(R0, 0), F, [mat], False); L = ob.data.uv_layers.new()
    for l in ob.data.loops: L.data[l.index].uv = uv[l.vertex_index]
    ob.visible_shadow = False; ob.shape_key_add(name='Basis'); feito = {}
    for k, c in FORMAS.items():
        if k == 'mouthClose': co_ = 2*monta(R0, 0)-feito['jawOpen']; b0 = monta(R0, 0); co_ = co_+(monta(mais(R0, [0, 12]), 0)-b0)       # anula jawOpen, com os labios fechados 12 px abaixo
        else: DENTE[0] = {'fala_I': .97, 'fala_U': .0, 'fala_O': .0, 'mouthFunnel': .0, 'fala_E': .2}.get(k); co_ = monta(c, CAVA[k]); DENTE[0] = None
        if k == 'jawForward': co_ = co_-[0, .02, 0]
        feito[k] = co_; ob.shape_key_add(name=k).data.foreach_set('co', co_.ravel())
    decs.append(ob); return ob
NSB = 8; g_ = lambda i, k: i*(NSB+1)+k
DENTE = [None]          # fracao da abertura ocupada pelos dentes (o desenho original usa 1/8)
def sk(k): s = k/NSB; T = DENTE[0]; return s if T is None else (s*8*T if s <= .125 else T+(s-.125)/.875*(1-T))
def dentro_pts(U, L): return [tuple(U[i]*(1-sk(k))+L[i]*sk(k)) for i in range(MT+1) for k in range(NSB+1)]
m_int = camada('boca_dentro')
boca_peca('Boca_Interior', m_int, [(g_(i, k), g_(i, k+1), g_(i+1, k+1), g_(i+1, k)) for i in range(MT) for k in range(NSB)], dentro_pts, [(.01+.98*i/MT, 1-(.01+.98*k/NSB)) for i in range(MT+1) for k in range(NSB+1)], .014, True)
TRACO = base('Traco', '4A1E12')[0]
def traco(sel):
    def f(U, L):
        c = (U, L)[sel]; d = np.gradient(c, axis=0); d /= np.maximum(1e-6, np.linalg.norm(d, axis=1, keepdims=True)); n = np.c_[-d[:, 1], d[:, 0]]; vao = min(1, (L[:, 1]-U[:, 1]).max()/25)
        t = np.linspace(-1, 1, MT+1); h = (1.9*(1-vao)*np.sqrt(np.maximum(0, 1-t**2))+1.9*vao+.35)[:, None]; return [tuple(p) for a, b in zip(c-n*h, c+n*h) for p in (a, b)]
    return f
for sel, nm in ((0, 'Boca_Traco_Cima'), (1, 'Boca_Traco_Baixo')): boca_peca(nm, TRACO, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(MT)], traco(sel), [(0, 0)]*(2*MT+2), .017, False)
# risco sob o labio: acompanha o labio de baixo e some quando a boca abre
def risco(k):
    c = FORMAS[k]; d = c[1][MT//2]-R0[1][MT//2]
    return (lambda x, y, s: (CX+.001*(x-CX), R0[1][MT//2, 1]+d[1]+.001*(y-868))) if abertura(c) > .15 else (lambda x, y, s: (x+d[0], y+d[1]))
rk = {k: risco(k) for k in FORMAS if k != 'mouthClose'}; rk['mouthClose'] = lambda x, y, s: (lambda q: (2*x-q[0], 2*y-q[1]+12))(rk['jawOpen'](x, y, s))
peca('Labio', camada('boca_fechada'), 598, 656, 856, 884, 8, 4, (-1,), lambda x, y: (lambda p: (p[0], p[1]-.004, p[2]))(prosto(x, y)), {'Basis': igual, **rk})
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
    if a > 0: chave_cabeca(k, lambda x, y, z, w, a=a: (0, .02*w*a+a*cv_(x, y, z), -26/400*w*a))
chave_cabeca('mouthClose', lambda x, y, z, w: (0, -cv_(x, y, z), 0))
chave_cabeca('jawLeft', lambda x, y, z, w: (.035*w, 0, 0)); chave_cabeca('jawRight', lambda x, y, z, w: (-.035*w, 0, 0)); chave_cabeca('jawForward', lambda x, y, z, w: (0, -.035*w, 0))
def bufa(x, y, z, w): e = math.exp(-((600-400*z-835)/75)**2-((abs(x)-.42)/.22)**2)*(1 if y < .1 else 0); return (math.copysign(.055*e, x), -.03*e, 0)
chave_cabeca('cheekPuff', bufa)
for ob in decs:
    if ob.name.startswith('Palpebra'): normal_da_cabeca(ob)

''')
r("NA = 72;", "NA = 44;"); r("nr = 14", "nr = 8")
r("O_, 608, 736, 566, 750, 24, 34, lado", "O_, 608, 736, 566, 750, 14, 20, lado")
r("for ob in objs:\n    m = ob.modifiers.new", """for ob, sd in ((objs[1], 1), (objs[2], -1)):       # a orelha inteira muda de tom de uma vez
    n_ = Vector((sd*.62, -.62, .48)).normalized(); ob.data.normals_split_custom_set_from_vertices([tuple(n_)]*len(ob.data.vertices))
for ob in objs:
    m = ob.modifiers.new""")
# --- controles
corta("for p, lo in dict(piscar_E=0", "RES = dict(", '''ARKIT = [a+s for a in 'eyeBlink eyeLookDown eyeLookIn eyeLookOut eyeLookUp eyeSquint eyeWide mouthSmile mouthFrown mouthDimple mouthStretch mouthPress mouthLowerDown mouthUpperUp browDown browOuterUp cheekSquint noseSneer'.split() for s in ('Left', 'Right')]+'jawForward jawLeft jawRight jawOpen mouthClose mouthFunnel mouthPucker mouthLeft mouthRight mouthRollLower mouthRollUpper mouthShrugLower mouthShrugUpper browInnerUp cheekPuff tongueOut'.split()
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
''')
r("def shot(yaw, pitch=0):\n    mira(yaw, pitch);", "def shot(yaw, pitch=0, sol=None):\n    mira(yaw, pitch)\n    if sol: sun.rotation_euler = (math.radians(sol[1]), 0, math.radians(sol[0]))\n   ")
corta("if MODO == 'comparar':", "print('FACES'", '''S.eevee.taa_render_samples = 24 if MODO in ('arkit', 'luz') else 64
REF = lambda *n: [ler(os.path.join(OUT, 'refs', q+'.png'), RES) for q in n]
if MODO == 'comparar':
    fr = []
    for k in ({}, dois(eyeBlink=1), dict(jawOpen=1)): pose(k); fr.append(shot(0))
    for q in zip(('frente', 'olhos_fechados', 'boca_a'), fr): erro(*q)
    pose(); shot(45); erro('tres_quartos', shot(-45 if ESPELHA45 else 45)); mira(25); anima(); S.frame_set(1); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'cabeca_v5.blend'))
elif MODO == 'folha':
    q = [('boca_i', dict(fala_I=1)), ('boca_u', dict(fala_U=1)), ('boca_e', dict(fala_E=1)), ('boca_o', dict(fala_O=1)), ('sorriso', PRE['alegria']), ('raiva', PRE['raiva']), ('tristeza', PRE['tristeza'])]; L = []
    for n, k in q: pose(k); L.append(shot(0))
    c = lambda a: a[int(RES*.12):int(RES*.72), int(RES*.15):int(RES*.85)]; folha([[c(a) for a in REF(*[n for n, _ in q])], [c(a) for a in L]], 'v5_comparacao')
elif MODO == 'arkit':
    L = []; c = lambda a: a[int(RES*.12):int(RES*.72), int(RES*.15):int(RES*.85)]
    combos = [dict(jawOpen=.7, **dois(mouthSmile=1)), dict(jawOpen=1, mouthClose=1), dois(eyeBlink=1, eyeSquint=1, mouthSmile=1), dict(jawOpen=.5, mouthPucker=1)]
    for k in [{p: 1} for p in ARKIT]+combos: pose(k); L.append(c(shot(0 if len(L) % 2 or 1 else 30)))
    folha([L[i:i+8] for i in range(0, 56, 8)], 'v5_arkit')
elif MODO == 'luz':
    L = []; lz = [(0, 42), (55, 50), (-55, 50), (0, 5), (100, 60)]
    for y in (0, 40, 90):
        for a, e in lz: L.append(shot(y, 0, (y*0+a, e)))
    for y, k in ((40, PRE['alegria']), (40, PRE['diversao']), (-40, PRE['raiva']), (40, PRE['tristeza']), (20, PRE['surpresa'])): pose(k); L.append(shot(y, 0, (55, 50)))
    folha([L[:5], L[5:10], L[10:15], L[15:]], 'v5_luz')
elif MODO == 'video':
    anima(); S.eevee.taa_render_samples = 16; S.render.film_transparent = False; bg.inputs[0].default_value = tuple(FUNDO**2.2)+(1,); os.makedirs(os.path.join(OUT, '_q'), exist_ok=True); ini, fim = int(A[2]), int(A[3])
    for f in range(ini, fim+1):
        S.frame_set(f); mira(20*math.sin(f/192*2*math.pi)); sun.rotation_euler = (math.radians(50), 0, math.radians(40)); S.render.filepath = os.path.join(OUT, '_q', f'{f:03d}.png'); bpy.ops.render.render(write_still=True)
print('TRIS', {o.name: sum(len(p.vertices)-2 for p in o.data.polygons) for o in objs+decs if o.data}, 'TOTAL', sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in objs+decs))
''')
r("RES = dict(comparar=800, video=560).get(MODO, 640)", "ESPELHA45 = False; RES = dict(comparar=800, video=560, arkit=360, folha=560, luz=440).get(MODO, 640)")
open('cabeca_v5.py', 'w', encoding='utf8').write(s)
