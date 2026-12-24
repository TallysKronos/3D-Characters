# cabelo do Kael: topete azul varrido para tras e para a esquerda dele, sobre laterais e nuca escuras e curtas. Executado dentro de cabeca_v6.py
# O topete e um volume fechado (massa); as mechas nascem dentro dele, correm coladas na superficie e se soltam em pontas.
# medidas: x = esquerda dele, f = frente (unidades de 400 px), y = px do desenho para baixo
from mathutils.bvhtree import BVHTree as BT_
R3 = lambda p: np.array([p[0], -p[1], (600-p[2])/400]); hx = lambda h: np.array([int(h[i:i+2], 16)/255 for i in (0, 2, 4)])
CX_, CF_, CY_ = .02, .05, 150.; RX_, RF_, RB_, RY_ = 1.07, 1.12, 1.12, 300.; EX = 2.5
def reto(p):                        # desfaz a inclinacao do topete
    s = max(0, (CY_-p[2])/RY_); return np.array([(p[0]-CX_-.16*s)/RX_, (p[1]-CF_+.16*s)/(RF_ if p[1] > CF_-.16*s else RB_), (p[2]-CY_)/RY_])
def torto(q): s = max(0, -q[2]); return np.array([q[0]*RX_+CX_+.16*s, q[1]*(RF_ if q[1] > 0 else RB_)+CF_-.16*s, q[2]*RY_+CY_])
rho = lambda q: float((np.abs(q)**EX).sum()**(1/EX))
def fora_(p, l):                    # empurra o ponto para no minimo l acima da massa
    q = reto(p); r = rho(q); return p if r >= 1+l else torto(q*(1+l)/max(1e-6, r))
def nmassa(p): q = reto(p); g = np.sign(q)*np.abs(q)**(EX-1)/np.array([RX_, RF_ if q[1] > 0 else RB_, RY_/400]); n = np.array([g[0], -g[1], -g[2]]); return n/max(1e-9, np.linalg.norm(n))
# (nome, cor, pontos da linha do meio da raiz a ponta, meia largura em cada ponto, folga sobre a massa)
A_ = [
 # pontas grandes do alto, da ficha: sobem para tras e curvam para cima
 ('topo_1','N',[(-.45,.95,150),(-.20,.72,-60),(.14,.18,-180),(.52,-.34,-232),(.92,-.76,-342)],[.20,.36,.42,.24,0],.03),
 ('topo_2','N',[(-.10,1.02,170),(.28,.80,0),(.68,.24,-80),(1.06,-.28,-112),(1.42,-.62,-232)],[.20,.34,.37,.20,0],.04),
 ('topo_3','N',[(.05,1.08,230),(.52,.84,110),(.96,.32,50),(1.28,-.16,22),(1.60,-.50,-78)],[.16,.27,.30,.16,0],.05),
 ('topo_4','N',[(-.62,.86,180),(-.62,.62,10),(-.54,.20,-100),(-.42,-.12,-172),(-.26,-.48,-280)],[.16,.27,.29,.17,0],.03),
 ('topo_5','N',[(-.82,.62,230),(-.95,.42,100),(-1.00,.14,0),(-1.00,-.10,-76),(-.94,-.36,-196)],[.12,.21,.24,.15,0],.03),
 # varridas laterais
 ('lado_e1','N',[(.10,1.10,285),(.56,.95,225),(.98,.50,186),(1.26,.06,164),(1.50,-.28,84)],[.13,.21,.23,.13,0],.06),
 ('lado_e2','N',[(.05,1.12,325),(.52,1.01,296),(.92,.68,278),(1.18,.30,272),(1.36,-.04,222)],[.10,.17,.18,.11,0],.07),
 ('lado_d1','N',[(-.55,.98,300),(-.90,.70,250),(-1.09,.28,190),(-1.18,-.16,140),(-1.24,-.56,40)],[.12,.20,.24,.15,0],.04),
 ('lado_d2','N',[(-.70,.88,335),(-.97,.56,308),(-1.09,.14,282),(-1.15,-.28,262),(-1.18,-.64,196)],[.08,.16,.18,.11,0],.05),
 # franja: tres pontas soltas de tamanhos diferentes, voltadas para a esquerda dele
 ('franja_1','N',[(-.92,.62,190),(-.80,.92,262),(-.56,1.12,322),(-.28,1.19,378),(.06,1.16,440)],[.10,.20,.21,.13,0],.07),
 ('franja_2','N',[(-.50,1.05,210),(-.20,1.13,276),(.08,1.18,330),(.32,1.15,372),(.62,1.03,420)],[.10,.18,.17,.10,0],.08),
 ('franja_3','N',[(-.10,1.10,215),(.30,1.08,268),(.62,1.04,318),(.84,.90,362),(1.04,.72,412)],[.10,.17,.16,.10,0],.075),
 # costas: folhas varridas da direita para a esquerda dele, cada uma com a ponta curvada para cima
 ('costas_1','N',[(-.60,-.02,-100),(-.24,-.60,-130),(.22,-.98,-96),(.68,-1.20,-84),(1.14,-1.26,-148)],[.16,.32,.33,.19,0],.03),
 ('costas_2','N',[(-.84,-.26,10),(-.52,-.86,20),(.06,-1.14,48),(.66,-1.20,62),(1.20,-1.14,-26)],[.14,.29,.29,.16,0],.05),
 ('costas_3','N',[(-1.00,-.30,120),(-.72,-.86,144),(-.14,-1.18,184),(.48,-1.24,212),(1.10,-1.06,150)],[.12,.25,.25,.14,0],.065),
 ('costas_4','N',[(-1.04,-.16,215),(-.90,-.70,254),(-.44,-1.10,300),(.10,-1.24,334),(.66,-1.20,318)],[.10,.19,.19,.11,0],.075),
 ('costas_5','N',[(-1.04,-.06,268),(-.98,-.52,306),(-.76,-.92,344),(-.42,-1.12,378),(-.02,-1.18,408)],[.08,.14,.15,.10,0],.08),
]
for s_, k_ in (('esq', 1), ('dir', -1)):
    A_ += [ # pontas escuras atras das orelhas, voltadas para cima
     ('raspado1_'+s_,'M',[(k_*.86,-.05,470),(k_*.95,-.32,395),(k_*1.01,-.60,290),(k_*1.06,-.86,190),(k_*1.12,-1.10,98)],[.12,.24,.24,.16,0],None),
     ('raspado2_'+s_,'M',[(k_*.80,-.30,610),(k_*.86,-.52,540),(k_*.90,-.76,450),(k_*.95,-.98,360),(k_*1.02,-1.18,282)],[.12,.23,.23,.15,0],None),
     ('raspado3_'+s_,'M',[(k_*.90,.18,430),(k_*.98,.10,390),(k_*1.02,.00,350),(k_*1.06,-.10,310),(k_*1.12,-.22,262)],[.08,.15,.15,.10,0],None),
     # nuca
     ('nuca1_'+s_,'M',[(k_*.14,-.72,640),(k_*.15,-.70,720),(k_*.14,-.62,790),(k_*.12,-.45,850),(k_*.09,-.36,912)],[.10,.16,.15,.10,0],None),
     ('nuca2_'+s_,'M',[(k_*.40,-.62,620),(k_*.40,-.62,700),(k_*.37,-.57,775),(k_*.33,-.42,836),(k_*.27,-.33,896)],[.10,.17,.16,.10,0],None),
     ('costeleta_'+s_,'M',[(k_*.80,.33,400),(k_*.835,.30,460),(k_*.83,.275,530),(k_*.805,.26,595),(k_*.775,.27,668)],[.10,.13,.115,.075,0],None)]
RIGIDEZ_CABELO = 2.4       # cabelo curto e armado: balanca pouco
NL, NU = 28, 7; NC = NU+2; UO = np.sin(np.linspace(-1, 1, NU)*math.pi/2); HV, HF, HN, HT, HM, HUV, CADEIAS = [], [], [], [], [], [], []
CORES = {'N': ('45609B', '324678', '151A33'), 'M': ('343644', '262833', '0F1017')}       # base, lado de dentro, linha
CW, CH, COLS, ROWS = 256, 512, 8, 4; ATLAS = {c: np.zeros((CH*ROWS, CW*COLS, 3), 'f4') for c in 'NM'}; CEL = {'N': 0, 'M': 0}
for c_ in 'NM': ATLAS[c_][:] = hx(CORES[c_][0]); ATLAS[c_][-CH:, -CW:] = hx(CORES[c_][1])
BASE_UV, ESCURO = ((COLS-1.5)/COLS, .5/ROWS), ((COLS-.5)/COLS, .5/ROWS)
def pinta(cor, hw, baixo=0):        # linha fina em cada borda, que some perto da raiz, e uma cunha de sombra na borda de baixo (baixo = +1 ou -1)
    t = ((np.arange(CH)+.5)/CH)[:, None]; u = ((np.arange(CW)+.5)/CW)[None]*2-1; h = np.interp(t, np.linspace(0, 1, NL), np.maximum(hw, 1.)); aa = 2*h/CW*1.2
    lw = np.minimum(4.4, .3*h)*np.interp(t, [0, .36, .62, 1], [0, 0, 1, 1]); m = np.clip((lw-h*(1-np.abs(u)))/aa+.5, 0, 1)*(lw > 0)
    r, c = divmod(CEL[cor], COLS); cu = np.interp(t, [0, .42, .74, .93, 1], [0, 0, .62, .50, 0]) if baixo else t*0; z = np.clip((cu-(1-u*baixo))*h/2+.5, 0, 1)*(cu > 0)*bool(baixo); cb = hx(CORES[cor][0])*(1-z[..., None])+hx(CORES[cor][1])*z[..., None]; im = cb*(1-m[..., None])+hx(CORES[cor][2])*m[..., None]; ATLAS[cor][r*CH:(r+1)*CH, c*CW:(c+1)*CW] = im; CEL[cor] += 1
    return lambda uu, tt: ((c+.015+.97*uu)/COLS, 1-(r+.004+.992*tt)/ROWS)
def curva(P, n):
    P = np.array(P, float); E_ = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for v in np.linspace(0, len(P)-1-1e-9, n): i = int(v); t = v-i; a, b, c, d_ = E_[i:i+4]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d_)*t*t+(3*b-3*c+d_-a)*t**3))
    return np.array(o)
_t2 = BT_.FromPolygons([tuple(v) for v in verts], [tuple(f) for f in faces])
for nome, cor, P_, W_, folga in A_:
    C = curva(P_, NL); tt = np.linspace(0, 1, NL); w = np.maximum(0, curva(np.c_[W_, W_], NL)[:, 0]); w[-1] = 0
    if folga is not None: C = np.array([fora_(p, -.17+(folga+.17)*sm(t/.30)) if t < .8 else p for p, t in zip(C, tt)])
    for _ in range(3): C[1:-1] = (C[:-2]+2*C[1:-1]+C[2:])/4
    Q0 = np.array([R3(p) for p in C]); T_ = np.gradient(Q0, axis=0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True)
    if folga is not None: No = np.array([nmassa(p) for p in C])
    else: No = np.array([(lambda n: n/np.linalg.norm(n))(q-np.array([0, .10, q[2]*.8+.05])) for q in Q0])
    No -= T_*(No*T_).sum(1, keepdims=True); No /= np.linalg.norm(No, axis=1, keepdims=True)
    for _ in range(4): No[1:-1] = No[:-2]+2*No[1:-1]+No[2:]; No /= np.linalg.norm(No, axis=1, keepdims=True)
    L_ = np.cross(T_, No); b0 = len(HV); esp = .34*w+.012*(w > 0); hw = w*400
    for i in range(NL):
        for j in range(NC):
            u = UO[j] if j < NU else (.5 if j == NU else -.5); q = Q0[i]+L_[i]*w[i]*u
            if j < NU and folga is not None and tt[i] < .60:        # a borda tambem acompanha a massa
                p = fora_(np.array([q[0], -q[1], 600-400*q[2]]), -.17+.182*sm(tt[i]/.30)); q = R3(p)
            q = q+No[i]*(esp[i]*max(0, 1-u*u)**.6 if j < NU else -.30*esp[i]); n = No[i]+L_[i]*.45*u if j < NU else -No[i]
            HV.append(q); HN.append(n/np.linalg.norm(n)); HT.append(tt[i]); HM.append(len(CADEIAS))
    uvf = pinta(cor, hw, (1 if L_[int(NL*.7)][2] < 0 else -1) if cor == 'N' else 0); ini = len(HF)
    for i in range(NL-1):
        for j in range(NC):
            j2 = (j+1) % NC; HF.append((cor, (b0+i*NC+j, b0+i*NC+j2, b0+(i+1)*NC+j2, b0+(i+1)*NC+j))); HUV.append([uvf((UO[a]+1)/2, b/(NL-1)) for a, b in ((j, i), (j2, i), (j2, i+1), (j, i+1))] if j < NU-1 else [ESCURO]*4)
    k = HF[ini+NC*(NL//3)+NU//2][1]; nf = np.cross(HV[k[1]]-HV[k[0]], HV[k[2]]-HV[k[0]])
    if np.dot(nf, HN[k[0]]) < 0:
        for q in range(ini, len(HF)): HF[q] = (cor, HF[q][1][::-1]); HUV[q] = HUV[q][::-1]
    CADEIAS.append(dict(nome=nome, pontos=[Q0[int(round(t*(NL-1)))].tolist() for t in (.40, .62, .82, 1.)]))
def solto(cor, V, F, Nn, uv=None):           # peca presa na cabeca (massa e raspado): entra na malha do cabelo com ao_longo = 0
    b = len(HV); HV.extend(np.array(p) for p in V); HN.extend(np.array(n) for n in Nn); HT.extend([0.]*len(V)); HM.extend([0]*len(V))
    for f in F:
        p = [np.array(V[i]) for i in f]; nf = np.cross(p[1]-p[0], p[2]-p[0]); s = sum(np.dot(nf, Nn[i]) for i in f); f = f if s >= 0 else f[::-1]; HF.append((cor, tuple(b+i for i in f))); HUV.append([uv(f) if uv else BASE_UV]*len(f))
# massa do topete, recolhida e escura dos lados e atras: aparece como vao entre as mechas
MA, MB = 18, 56; V, Nn, F = [], [], []
BORDA = [(0,352),(40,350),(75,345),(110,335),(150,345),(180,350)]
for i in range(MA+2):
    for j in range(MB):
        a = 2*math.pi*j/MB; yb = I(math.degrees(abs(math.atan2(math.sin(a), math.cos(a)))), BORDA); ph = min(1, i/MA); c = -math.cos(ph*math.pi*.5); y0 = (yb-CY_)/RY_
        z = -1+(1+y0)*(1-math.cos(ph*math.pi/2))**.9 if i <= MA else y0-.02; k = max(0, 1-abs(z)**EX)**(1/EX); k = k if i <= MA else k*.80; s, co_ = math.sin(a), math.cos(a); r = (abs(s)**EX+abs(co_)**EX)**(-1/EX)
        rec = 1-.13*sm((math.degrees(abs(math.atan2(s, co_)))-(48 if s > 0 else 85))/34); p = torto(np.array([s*r*k*rec, co_*r*k*rec, z*(1-.35*(1-rec))])); V.append(R3(p)); Nn.append(nmassa(p) if i <= MA else np.array([0, 0, -1.]))
F = [(i*MB+j, i*MB+(j+1) % MB, (i+1)*MB+(j+1) % MB, (i+1)*MB+j) for i in range(MA+1) for j in range(MB)]; solto('N', V, F, Nn, lambda f: ESCURO if (f[0] % MB)/MB > .17 and (f[0] % MB)/MB < .70 else BASE_UV)
# o cabelo foi desenhado sobre a cabeca da B: alarga junto com a dele, sem mudar o desenho das mechas
HV = list(estica(np.array(HV))); CADEIAS = [dict(c, pontos=estica(np.array(c['pontos'])).tolist()) for c in CADEIAS]
# raspado: copia do cranio ate a linha do cabelo
LC = [(0,300),(38,310),(50,360),(57,440),(62,520),(67,600),(73,615),(80,560),(88,535),(100,540),(108,620),(116,730),(130,812),(150,850),(180,862)]
falta_ = [600-400*v[2]-I(math.degrees(math.atan2(abs(v[0]), -v[1])), LC) for v in VB]; mant = [f for f in faces if any(falta_[i] < 0 for i in f)]; usa = sorted({i for f in mant for i in f}); ix = {v: k for k, v in enumerate(usa)}
GR = lambda i: .050 if 600-400*verts[i][2] < 480 else .038; TV = {i: np.array(verts[i])+N0[i]*GR(i) for i in usa}; viz_ = {i: set() for i in usa}; [viz_[a].add(b) for f in mant for a in f for b in f if a != b]
for i in usa:
    if falta_[i] >= 0: k = min([q for q in viz_[i] if falta_[q] < 0], key=lambda q: np.linalg.norm(np.array(verts[q])-verts[i])); t = falta_[i]/(falta_[i]-falta_[k]); TV[i] = (np.array(verts[i])+N0[i]*.012)*(1-t)+(np.array(verts[k])+N0[k]*.036)*t
solto('M', [TV[i] for i in usa], [tuple(ix[i] for i in f) for f in mant], [N0[i] for i in usa])
def tom2(nome, claro, escuro):
    m = PELE.copy(); m.name = nome; r_ = next(x for x in m.node_tree.nodes if x.type == 'VALTORGB').color_ramp; r_.elements[0].color = lin(escuro); r_.elements[1].color = lin(claro); m.diffuse_color = lin(claro); m['claro'] = claro; m['escuro'] = escuro
    next(x for x in m.node_tree.nodes if x.type == 'MIX').inputs[7].default_value = lin(escuro); return m
def pintado(nome, cor, mult):       # textura x (luz ou sombra)
    a = ATLAS[cor]; im = bpy.data.images.new(nome, a.shape[1], a.shape[0]); im.pixels.foreach_set(np.dstack([a[::-1], np.ones(a.shape[:2], 'f4')]).astype('f4').ravel()); im.pack(); m = tom2(nome, 'FFFFFF', mult); n = m.node_tree
    t = n.nodes.new('ShaderNodeTexImage'); t.image = im; x = n.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; e = next(q for q in n.nodes if q.type == 'EMISSION'); ant = e.inputs[0].links[0].from_socket
    n.links.new(ant, x.inputs[6]); n.links.new(t.outputs[0], x.inputs[7]); n.links.new(x.outputs[2], e.inputs[0]); return m
LINHA_C = base('Contorno_Cabelo', '100C16', True)[0]; cabelo_objs = []
for nome, cor, mat in (('Cabelo_Azul', 'N', pintado('Cabelo', 'N', 'B4B9CC')), ('Cabelo_Raspado', 'M', pintado('Mecha', 'M', 'B4B4C2'))):
    FU = [(f, w) for (c, f), w in zip(HF, HUV) if c == cor]; usa = sorted({i for f, _ in FU for i in f}); ix = {v: k for k, v in enumerate(usa)}
    ob = mkobj(nome, [HV[i] for i in usa], [tuple(ix[i] for i in f) for f, _ in FU], [mat, LINHA_C], False); L_ = ob.data.uv_layers.new(); L_.data.foreach_set('uv', np.array([q for _, w in FU for q in w], 'f4').ravel())
    print('CABELO', nome, 'faces para fora %.2f' % np.mean([np.dot(p.normal[:], HN[usa[p.vertices[0]]]) > 0 for p in ob.data.polygons if p.area > 1e-7]))
    ob.data.attributes.new('sombra', 'FLOAT', 'POINT'); ob.data.attributes.new('ao_longo', 'FLOAT', 'POINT').data.foreach_set('value', [HT[i] for i in usa]); ob.data.attributes.new('mecha', 'INT', 'POINT').data.foreach_set('value', [HM[i] for i in usa])
    ob.data.normals_split_custom_set_from_vertices([tuple(HN[i]) for i in usa]); cabelo_objs.append(ob)
objs += cabelo_objs; print('CABELO', len(A_), 'mechas', sum(len(p.vertices)-2 for o in cabelo_objs for p in o.data.polygons), 'triangulos')
