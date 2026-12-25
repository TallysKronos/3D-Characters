# cabelo do Bento: nuvem de cachos grandes castanho-avermelhados sobre laterais e nuca raspadas. Executado dentro de cabeca_v6.py
# Cada cacho e uma virgula: uma mecha gorda que da quase uma volta sobre a superficie da massa e termina numa pontinha curva.
# medidas ja na cabeca dele: x = esquerda dele, f = frente (unidades de 400 px), y = px do desenho para baixo
R3 = lambda p: np.array([p[0], -p[1], (600-p[2])/400]); hx = lambda h: np.array([int(h[i:i+2], 16)/255 for i in (0, 2, 4)])
CX_, CF_, CY_ = 0., -.01, 240.; RX_, RF_, RB_, RY_ = 1.13, 1.09, 1.10, 300.
def massa(az, el):          # ponto e normal da massa: az em graus (0 = frente, + = esquerda dele), el em graus acima do meio
    a, e = math.radians(az), math.radians(el); d = np.array([math.sin(a)*math.cos(e), math.cos(a)*math.cos(e), math.sin(e)]); rf_ = RF_ if d[1] > 0 else RB_
    p = np.array([CX_+d[0]*RX_, -(CF_+d[1]*rf_), (600-CY_)/400+d[2]*RY_/400]); n = np.array([d[0]/RX_, -d[1]/rf_, d[2]/(RY_/400)]); return p, n/np.linalg.norm(n)
# (nome, az, el, raio, angulo inicial, volta em graus, folga): angulos no plano do cacho, 0 = para a esquerda dele, 90 = para cima; volta negativa = sentido do relogio
C_ = [
 # franja: o cacho do meio e maior e desce ate perto da sobrancelha
 ('franja_1',-9,-8,.40,80,250,.12),('franja_2',22,2,.36,120,-250,.08),('franja_3',47,-3,.37,150,250,.07),('franja_4',-36,0,.37,40,-250,.08),('franja_5',-62,-11,.36,30,-235,.04),('franja_6',70,-11,.35,150,235,.04),
 ('franja_7',9,11,.36,20,250,.03),
 # lados e costas, embaixo
 ('lado_e1',93,-14,.37,150,240,.03),('lado_d1',-88,-14,.37,30,-240,.03),('lado_e2',117,-20,.38,150,240,.02),('lado_d2',-113,-20,.38,30,-240,.02),
 ('costas_1',143,-25,.39,150,240,.02),('costas_2',-139,-25,.39,30,-240,.02),('costas_3',170,-27,.40,130,240,.03),('costas_4',-166,-22,.36,40,-240,.0),
 # fileira do meio
 ('meio_1',4,26,.44,165,250,.12),('meio_2',36,22,.42,140,250,.09),('meio_3',-32,24,.43,40,-250,.10),('meio_4',68,17,.42,150,245,.07),('meio_5',-66,17,.42,30,-245,.07),
 ('meio_6',101,13,.43,150,245,.06),('meio_7',-98,13,.43,30,-245,.06),('meio_8',133,10,.45,150,245,.06),('meio_9',-130,10,.45,30,-245,.06),('meio_10',164,8,.45,60,-250,.08),('meio_11',-163,12,.43,120,245,.07),
 # alto
 ('topo_1',16,50,.45,150,250,.10),('topo_2',-40,49,.45,35,-250,.10),('topo_3',68,46,.45,150,245,.09),('topo_4',-92,44,.45,30,-245,.08),('topo_5',118,42,.46,150,245,.08),('topo_6',-142,42,.46,30,-245,.09),('topo_7',168,40,.46,140,250,.10),
 ('topo_8',40,74,.44,150,250,.09),('topo_9',-80,72,.44,30,-250,.10),('topo_10',160,70,.44,60,-250,.08)]
C_ = [(n, az+(0 if n[:6] == 'franja' else 4*math.sin(i*1.9)), el+(0 if n[:6] == 'franja' or el < 0 else 6*math.sin(i*2.4)), *q) for i, (n, az, el, *q) in enumerate(C_)]       # tira a regularidade das fileiras
CALMO = lambda n: n[:6] == 'franja' or n in ('meio_1', 'meio_2', 'meio_3')        # pontas que nao saltam para a frente
INCL = lambda nome, el: .22 if CALMO(nome) else .32 if el < 34 else .12 if el < 65 else .08        # cada cacho e uma telha: a borda de baixo fica para fora e cobre o de baixo
A_ = C_; RIGIDEZ_CABELO = 3.2       # cachos armados: balancam pouco
NL, NU = 22, 7; NC = NU+2; UO = np.sin(np.linspace(-1, 1, NU)*math.pi/2); HV, HF, HN, HT, HM, HUV, CADEIAS = [], [], [], [], [], [], []
CORES = {'N': ('793531', '4A221F', '1E0E10'), 'M': ('65483E', '463029', '1E0E10')}       # base, lado de dentro, linha
CW, CH, COLS, ROWS = 256, 256, 8, 5; ATLAS = {c: np.zeros((CH*ROWS, CW*COLS, 3), 'f4') for c in 'NM'}; CEL = {'N': 0, 'M': 0}
for c_ in 'NM': ATLAS[c_][:] = hx(CORES[c_][0]); ATLAS[c_][-CH:, -CW:] = hx(CORES[c_][1])
BASE_UV, ESCURO = ((COLS-1.5)/COLS, .5/ROWS), ((COLS-.5)/COLS, .5/ROWS)
def pinta(cor, hw, baixo=0):        # linha fina em cada borda, que some perto da raiz, e uma cunha de sombra na borda de baixo (baixo = +1 ou -1)
    t = ((np.arange(CH)+.5)/CH)[:, None]; u = ((np.arange(CW)+.5)/CW)[None]*2-1; h = np.interp(t, np.linspace(0, 1, NL), np.maximum(hw, 1.)); aa = 2*h/CW*1.2
    lw = np.minimum(4.4, .3*h)*np.interp(t, [0, .10, .30, 1], [0, .5, 1, 1]); m = np.clip((lw-h*(1-np.abs(u)))/aa+.5, 0, 1)*(lw > 0)
    r, c = divmod(CEL[cor], COLS); cu = np.interp(t, [0, .08, .45, .80, 1], [.55, .85, .62, .42, 0]) if baixo else t*0; z = np.clip((cu-(1-u*baixo))*h/2+.5, 0, 1)*(cu > 0)*bool(baixo); cb = hx(CORES[cor][0])*(1-z[..., None])+hx(CORES[cor][1])*z[..., None]; im = cb*(1-m[..., None])+hx(CORES[cor][2])*m[..., None]; ATLAS[cor][r*CH:(r+1)*CH, c*CW:(c+1)*CW] = im; CEL[cor] += 1
    return lambda uu, tt: ((c+.015+.97*uu)/COLS, 1-(r+.004+.992*tt)/ROWS)
def curva(P, n):
    P = np.array(P, float); E_ = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for v in np.linspace(0, len(P)-1-1e-9, n): i = int(v); t = v-i; a, b, c, d_ = E_[i:i+4]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d_)*t*t+(3*b-3*c+d_-a)*t**3))
    return np.array(o)
for nome, az, el, R_, a0, vt, folga in C_:
    p0, n0 = massa(az, el); e1 = np.array([n0[1], -n0[0], 0.])*-1; e1 /= np.linalg.norm(e1); e2 = np.cross(n0, e1); e2 *= np.sign(e2[2]) if abs(e2[2]) > .05 else 1; tt = np.linspace(0, 1, NL)
    ang = np.radians(a0+vt*tt); ro = R_*np.interp(tt, [0, .25, .75, 1], [.22, .38, .48, 1.05 if CALMO(nome) else 1.38]); w = R_*np.interp(tt, [0, .12, .35, .62, .82, 1], [.40, .58, .64, .54, .33, 0])
    alto = folga+np.interp(tt, [0, .3, .8, 1], [.06, .07, .03, .05 if CALMO(nome) else .17])
    Q0 = []
    for r, g, h in zip(ro, ang, alto):          # assenta o cacho na curva da massa
        q = p0+(e1*math.cos(g)+e2*math.sin(g))*r; c = np.array([CX_, -CF_, (600-CY_)/400]); d = q-c; s_ = np.array([RX_, RF_ if d[1] < 0 else RB_, RY_/400]); k = np.linalg.norm(d/s_); Q0.append(c+d*(.35+.65/k)+n0*(h-r*math.sin(g)*INCL(nome, el)))
    Q0 = np.array(Q0); T_ = np.gradient(Q0, axis=0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True); c = np.array([CX_, -CF_, (600-CY_)/400]); No = (Q0-c)/np.array([RX_, 1.13, RY_/400])**2; No /= np.linalg.norm(No, axis=1, keepdims=True); No = No*.5+n0*.5
    No -= T_*(No*T_).sum(1, keepdims=True); No /= np.linalg.norm(No, axis=1, keepdims=True); L_ = np.cross(T_, No); b0 = len(HV); esp = .60*w; hw = w*400; dentro_ = 1 if vt > 0 else -1
    for i in range(NL):
        for j in range(NC):
            u = UO[j] if j < NU else (.5 if j == NU else -.5); q = Q0[i]+L_[i]*w[i]*u+No[i]*(esp[i]*max(0, 1-u*u)**.5 if j < NU else -1.1*esp[i]); n = No[i]+L_[i]*.55*u if j < NU else -No[i]
            HV.append(q); HN.append(n/np.linalg.norm(n)); HT.append(tt[i]); HM.append(len(CADEIAS))
    centro_ = p0-Q0[NL//2]; uvf = pinta('N', hw, 1 if np.dot(L_[NL//2], centro_) > 0 else -1); ini = len(HF)
    for i in range(NL-1):
        for j in range(NC):
            j2 = (j+1) % NC; HF.append(('N', (b0+i*NC+j, b0+i*NC+j2, b0+(i+1)*NC+j2, b0+(i+1)*NC+j))); HUV.append([uvf((UO[a]+1)/2, b/(NL-1)) for a, b in ((j, i), (j2, i), (j2, i+1), (j, i+1))] if j < NU-1 else [ESCURO]*4)
    HF.append(('N', tuple(b0+j for j in range(NC))[::-1])); HUV.append([ESCURO]*NC)
    k = HF[ini+NC*(NL//3)+NU//2][1]; nf = np.cross(HV[k[1]]-HV[k[0]], HV[k[2]]-HV[k[0]])
    if np.dot(nf, HN[k[0]]) < 0:
        for q in range(ini, len(HF)): HF[q] = ('N', HF[q][1][::-1]); HUV[q] = HUV[q][::-1]
    CADEIAS.append(dict(nome=nome, pontos=[Q0[int(round(t*(NL-1)))].tolist() for t in (.40, .62, .82, 1.)]))
# miolo de cada cacho: uma bola achatada que fecha o centro da virgula, com um risco em arco
_r, _c = divmod(CEL['N'], COLS); _y, _x = np.mgrid[0:CH, 0:CW]; _u, _v = (_x+.5)/CW*2-1, 1-(_y+.5)/CH*2; ATLAS['N'][_r*CH:(_r+1)*CH, _c*CW:(_c+1)*CW] = hx(CORES['N'][0]); _w = np.abs(np.hypot(_u-.10, _v+.05)-.60) < .028*np.clip(np.cos((np.arctan2(_v+.05, _u-.10)-.9)*.62)*2.2, 0, 1); ATLAS['N'][_r*CH:(_r+1)*CH, _c*CW:(_c+1)*CW][_w] = hx(CORES['N'][2]); CEL['N'] += 1
for m_, (nome, az, el, R_, a0, vt, folga) in enumerate(C_):
    p0, n0 = massa(az, el); e1 = np.array([-n0[1], n0[0], 0.]); e1 /= np.linalg.norm(e1); e2 = np.cross(n0, e1); e2 *= np.sign(e2[2]) if abs(e2[2]) > .05 else 1; b0, BN, BR = len(HV), 16, 6; ra, al_ = .62*R_, .56*R_
    for i in range(BR+1):
        for j in range(BN): t, g = math.pi*.62*i/BR, 2*math.pi*j/BN; d = e1*math.cos(g)*math.sin(t)+e2*math.sin(g)*math.sin(t); HV.append(p0+d*ra+n0*(folga+.02+al_*math.cos(t)-ra*math.sin(g)*math.sin(t)*INCL(nome, el))); n = d+n0*math.cos(t); HN.append(n/np.linalg.norm(n)); HT.append(.5); HM.append(m_)
    uvb = lambda i, j: ((_c+.5+.48*math.sin(math.pi*.62*i/BR)*math.cos(2*math.pi*j/BN))/COLS, 1-(_r+.5-.48*math.sin(math.pi*.62*i/BR)*math.sin(2*math.pi*j/BN))/ROWS)
    for i in range(BR):
        for j in range(BN):
            q = [(i, j), (i, (j+1) % BN), (i+1, (j+1) % BN), (i+1, j)]
            if i == 0: q = q[1:]
            P3 = [HV[b0+a*BN+b] for a, b in q]; s = np.dot(np.cross(P3[1]-P3[0], P3[2]-P3[0]), HN[b0+q[0][0]*BN+q[0][1]]); q = q if s >= 0 else q[::-1]; HF.append(('N', tuple(b0+a*BN+b for a, b in q))); HUV.append([uvb(a, b) for a, b in q])
def solto(cor, V, F, Nn, uv=None):           # peca presa na cabeca (massa e raspado): entra na malha do cabelo com ao_longo = 0
    b = len(HV); HV.extend(np.array(p) for p in V); HN.extend(np.array(n) for n in Nn); HT.extend([0.]*len(V)); HM.extend([0]*len(V))
    for f in F:
        p = [np.array(V[i]) for i in f]; nf = np.cross(p[1]-p[0], p[2]-p[0]); s = sum(np.dot(nf, Nn[i]) for i in f); f = f if s >= 0 else f[::-1]; HF.append((cor, tuple(b+i for i in f))); HUV.append([uv(f) if uv else BASE_UV]*len(f))
# massa: aparece escura nos vaos entre os cachos; a borda de baixo sobe na testa e desce na nuca
MA, MB = 12, 48; V, Nn, F = [], [], []
for i in range(MA+2):
    for j in range(MB):
        az = 360*j/MB; ab = abs((az+180) % 360-180); el = 90-min(1, i/MA)*(90-I(ab, [(0,-10),(45,-12),(60,-16),(90,-22),(130,-30),(180,-33)])); p, n = massa(az, el); V.append(p*[1, 1, 1] if i <= MA else np.array([p[0]*.80, p[1]*.80, p[2]])); Nn.append(n if i <= MA else np.array([0, 0, -1.]))
F = [(i*MB+j, i*MB+(j+1) % MB, (i+1)*MB+(j+1) % MB, (i+1)*MB+j) for i in range(MA+1) for j in range(MB)]; solto('N', V, F, Nn, lambda f: ESCURO)
# raspado: copia do cranio ate a linha do cabelo
LC = [(0,230),(44,230),(52,300),(56,420),(62,500),(68,590),(73,640),(78,600),(86,560),(98,560),(108,640),(118,760),(130,850),(150,905),(180,915)]
falta_ = [600-400*v[2]-I(math.degrees(math.atan2(abs(v[0]), -v[1])), LC) for v in VB]; mant = [f for f in faces if any(falta_[i] < 0 for i in f)]; usa = sorted({i for f in mant for i in f}); ix = {v: k for k, v in enumerate(usa)}
GR = lambda i: .026 if 600-400*verts[i][2] < 480 else .020; TV = {i: np.array(verts[i])+N0[i]*GR(i) for i in usa}; viz_ = {i: set() for i in usa}; [viz_[a].add(b) for f in mant for a in f for b in f if a != b]
for i in usa:
    if falta_[i] >= 0: k = min([q for q in viz_[i] if falta_[q] < 0], key=lambda q: np.linalg.norm(np.array(verts[q])-verts[i])); t = falta_[i]/(falta_[i]-falta_[k]); TV[i] = (np.array(verts[i])+N0[i]*.012)*(1-t)+(np.array(verts[k])+N0[k]*.018)*t
def raspa_uv(z):         # degrade do raspado: escuro junto dos cachos, claro embaixo
    return ((COLS-.5)/COLS, 1-(ROWS-1+.02+.96*min(1, max(0, (600-400*z-430)/420)))/ROWS)
_g = np.linspace(0, 1, CH)[:, None, None]; ATLAS['M'][-CH:, -CW:] = hx('3F2A26')*(1-_g)+hx('75523F')*_g
solto('M', [TV[i] for i in usa], [tuple(ix[i] for i in f) for f in mant], [N0[i] for i in usa]); _n = len(mant)
for q in range(len(HF)-_n, len(HF)): HUV[q] = [raspa_uv(HV[i][2]) for i in HF[q][1]]
def tom2(nome, claro, escuro):
    m = PELE.copy(); m.name = nome; r_ = next(x for x in m.node_tree.nodes if x.type == 'VALTORGB').color_ramp; r_.elements[0].color = lin(escuro); r_.elements[1].color = lin(claro); m.diffuse_color = lin(claro); m['claro'] = claro; m['escuro'] = escuro
    next(x for x in m.node_tree.nodes if x.type == 'MIX').inputs[7].default_value = lin(escuro); return m
def pintado(nome, cor, mult):       # textura x (luz ou sombra)
    a = ATLAS[cor]; im = bpy.data.images.new(nome, a.shape[1], a.shape[0]); im.pixels.foreach_set(np.dstack([a[::-1], np.ones(a.shape[:2], 'f4')]).astype('f4').ravel()); im.pack(); m = tom2(nome, 'FFFFFF', mult); n = m.node_tree
    t = n.nodes.new('ShaderNodeTexImage'); t.image = im; x = n.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; e = next(q for q in n.nodes if q.type == 'EMISSION'); ant = e.inputs[0].links[0].from_socket
    n.links.new(ant, x.inputs[6]); n.links.new(t.outputs[0], x.inputs[7]); n.links.new(x.outputs[2], e.inputs[0]); return m
LINHA_C = base('Contorno_Cabelo', '1E0E10', True)[0]; cabelo_objs = []
for nome, cor, mat in (('Cabelo_Cachos', 'N', pintado('Cabelo', 'N', 'A87F7C')), ('Cabelo_Raspado', 'M', pintado('Mecha', 'M', 'BFA9A4'))):
    FU = [(f, w) for (c, f), w in zip(HF, HUV) if c == cor]; usa = sorted({i for f, _ in FU for i in f}); ix = {v: k for k, v in enumerate(usa)}
    ob = mkobj(nome, [HV[i] for i in usa], [tuple(ix[i] for i in f) for f, _ in FU], [mat, LINHA_C], False); L_ = ob.data.uv_layers.new(); L_.data.foreach_set('uv', np.array([q for _, w in FU for q in w], 'f4').ravel())
    print('CABELO', nome, 'faces para fora %.2f' % np.mean([np.dot(p.normal[:], HN[usa[p.vertices[0]]]) > 0 for p in ob.data.polygons if p.area > 1e-7]))
    ob.data.attributes.new('sombra', 'FLOAT', 'POINT'); ob.data.attributes.new('ao_longo', 'FLOAT', 'POINT').data.foreach_set('value', [HT[i] for i in usa]); ob.data.attributes.new('mecha', 'INT', 'POINT').data.foreach_set('value', [HM[i] for i in usa])
    ob.data.normals_split_custom_set_from_vertices([tuple(HN[i]) for i in usa]); cabelo_objs.append(ob)
objs += cabelo_objs; print('CABELO', len(A_), 'mechas', sum(len(p.vertices)-2 for o in cabelo_objs for p in o.data.polygons), 'triangulos')
