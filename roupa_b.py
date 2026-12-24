# roupa da personagem B: moletom, capuz, cordoes, short e botas num objeto so ("Roupa"). Usa medidas e pesos de corpo_b.py; textura de pintar_roupa.py.
RV, RF, RUV, RP, RX = [], [], [], [], {}     # pontos (px), faces, uv por canto (px da textura), peca, ponto do corpo que dita os pesos
PECA = ['']
def rv(x, y, f): RV.append((x, y, f)); return len(RV)-1
def rf(q, uv): RF.append(tuple(q)); RUV.append(list(uv)); RP.append(PECA[0])
uF = lambda x, y: ((x+160)*2, (y-280)*2); uC = lambda x, y: (640+(x+160)*2, (y-280)*2); uM = lambda x, a: (1290+(x-100)*1.7, a*400); uK = lambda a, t: (1290+a*720, 420+t*300)
cor_ = lambda i: (i*90+45, 960); uS = lambda k, y: (1300+k*28, 740+(min(812, max(690, y))-690)*2)      # short: metade espelhada, k = volta (0 frente, 8 lado, 16 costas, 16..24 entrepernas)
uB = lambda k, r, pe: (562+368*pe+min(k, 24-k)*27.5, 862+(r-7*pe)*22)      # bota: metade espelhada; canos a esquerda, pe a direita
def aneis(L, uv, tampa_=False):           # L = lista de aneis; uv(r, k) aceita k = n na emenda
    n = len(L[0])
    for r in range(len(L)-1):
        for k in range(n): rf((L[r][k], L[r][(k+1) % n], L[r+1][(k+1) % n], L[r+1][k]), (uv(r, k), uv(r, k+1), uv(r+1, k+1), uv(r+1, k)))
    if tampa_:
        c = rv(*np.mean([RV[i] for i in L[-1]], 0)); [rf((L[-1][k], L[-1][(k+1) % n], c), [uv(len(L)-1, k)]*3) for k in range(n)]
# ---------- moletom: frente y, costas y, lado y, meia largura, frente, costas
MT_ = [(334,306,304,56,60,-52),(340,312,302,80,66,-62),(347,322,297,102,74,-70),(355,334,292,119,82,-76),(367,352,319,122,90,-78),(382,372,346,122,96,-78),(398,393,372,121,100,-76),(415,415,399,118,103,-74),
       (440,440,436,113,105,-71),(470,470,470,109,106,-68),(500,500,500,107,107,-68),(530,530,530,109,109,-71),(560,560,560,117,112,-78),(590,590,590,129,116,-88),(618,618,618,146,123,-100),(642,642,642,157,127,-108),
       (658,658,658,161,126,-109),(667,667,667,153,117,-100),(670,670,670,150,113,-97),(675,675,675,152,115,-98),(690,690,690,153,116,-99),(703,703,703,152,114,-98),(706,706,706,147,108,-93),(694,694,694,145,104,-91)]
PECA[0] = 'moletom'; mt = {}; A0, A1 = 3, 7
for r, (yf, yb, ys, w, f, b) in enumerate(MT_):
    for c in range(NC):
        ph = 2*math.pi*c/NC; s, k = math.sin(ph), math.cos(ph)
        if A0 < r < A1 and (C0 < c < C0+6 or C0+16 < c < C0+22): continue
        mt[r, c] = rv(w*pot(s, .84), ys+((yf if k > 0 else yb)-ys)*abs(k)**1.2, (f if k > 0 else -b)*pot(k, .84))
for r in range(len(MT_)-1):
    for c in range(NC):
        if A0 <= r < A1 and (C0 <= c < C0+6 or C0+16 <= c < C0+22): continue
        q = (mt[r, c], mt[r, (c+1) % NC], mt[r+1, (c+1) % NC], mt[r+1, c]); u_ = uF if c < 8 or c >= 24 else uC; rf(q, [u_(RV[i][0], min(705, RV[i][1])) for i in q])
MANGA = [(136,51,0),(156,50,0),(182,48.5,0),(210,47,0),(240,45,0),(268,43.5,0),(292,43,1),(312,43.5,2),(332,45,4),(352,48,7),(372,52,10),(392,55.5,13),(412,57.5,14),(430,56.5,13),(445,51,10),(456,43,6),(463,33,2),(466,25,0),(470,26.5,0),(490,26.5,0),(511,26,0),(516,23.5,0),(506,20,0)]
for sd in (1, -1):
    PECA[0] = 'moletom'; col = lambda c: c if sd > 0 else (NC-c) % NC
    lac = [(r-1, c) for r, c in [(6,5),(5,5),(4,5),(4,6),(4,7),(4,8),(4,9),(4,10),(4,11),(5,11),(6,11),(7,11),(8,11),(8,10),(8,9),(8,8),(8,7),(8,6),(8,5),(7,5)]]; an = [mt[r, col(c)] for r, c in lac]
    for k, i in enumerate(an): t = 2*math.pi*k/20; RV[i] = (sd*(119+3*math.sin(t)-8*abs(math.cos(t))), 345-52*math.sin(t), 47*math.cos(t)-1)
    L = [an]; xs = [118]
    for x, m, cai in MANGA: L.append([rv(sd*x, 344-m*math.sin(2*math.pi*k/20)+cai*(1-math.sin(2*math.pi*k/20))/2, m*.97*math.cos(2*math.pi*k/20)-2) for k in range(20)]); xs.append(x)
    aneis(L, lambda r, k: uM(min(xs[r], 515), k/20))
# ---------- capuz abaixado, com decote em V na frente: gola por dentro (menta) > borda > volume > barra presa
PECA[0] = 'capuz'
CAPUZ = [   # por angulo (frente, 45, lado, 135, costas): x, y, f em 6 alturas do perfil
 [(0,342,50),(0,338,56),(0,330,72),(0,340,87),(0,352,92),(0,357,78)],
 [(36,318,36),(42,310,42),(62,296,46),(80,318,62),(84,340,70),(76,348,60)],
 [(50,306,-4),(62,296,-8),(98,271,-16),(121,287,-16),(124,305,-16),(110,314,-14)],
 [(36,303,-38),(50,294,-54),(82,270,-86),(100,298,-112),(88,358,-110),(66,380,-74)],
 [(0,303,-44),(0,296,-62),(0,281,-118),(0,318,-134),(0,398,-122),(0,430,-70)]]
_cz = np.array(CAPUZ+[[(-x, y, f) for x, y, f in l] for l in CAPUZ[3:0:-1]], float); NK, NT = 40, 14; TK = [0, 1.6, 5, 8, 11, 13]
BICO = [.75, .75, .75, .5, .15, 0]       # inclinacao do V em cada altura do perfil (0 = curva lisa)
def cat(P, i, t, per, v=0):
    n = len(P); g = (lambda j: P[j % n]) if per else (lambda j: P[min(n-1, max(0, j))]); a, b, c, d_ = g(i-1), g(i), g(i+1), g(i+2)
    if per and v and i == 0: a = a+[0, 2*v*abs(c[0]), 0]          # quebra a tangente no meio da frente
    if per and v and i == n-1: d_ = d_+[0, 2*v*abs(b[0]), 0]
    return .5*(2*b+(c-a)*t+(2*a-5*b+4*c-d_)*t*t+(3*b-3*c+d_-a)*t**3)
cz = []
for r in range(NT):
    i = max(j for j in range(5) if TK[j] <= r); t = (r-TK[i])/(TK[i+1]-TK[i]); cz.append([])
    for k in range(NK):
        a = k*8/NK; perfil = [cat(_cz[:, q], int(a), a % 1, True, BICO[q]) for q in range(6)]; cz[-1].append(rv(*cat(perfil, i, t, False)))
aneis(cz, lambda r, k: uK(k/NK, r/(NT-1)))
# ---------- cordoes com ponteira
CORD = [(334,93),(350,98),(372,103),(396,108),(420,111),(438,112.5),(440,113),(443,113),(458,113.5),(462,113.5)]; RC = [3.4,3,3,3,3,3,4.8,5.2,5.2,3.5]; CAD_R = []
for sd, n_ in ((1, 'esq'), (-1, 'dir')):
    PECA[0] = 'cordao_'+n_; L = [[rv(sd*30+m*math.sin(math.pi*k/3), y, f+m*math.cos(math.pi*k/3)) for k in range(6)] for (y, f), m in zip(CORD, RC)]; aneis(L, lambda r, k: cor_(5 if r >= 6 else 0), True)
    PECA[0] = 'ilhos_'+n_; aneis([[rv(sd*30+m*math.sin(math.pi*k/4), 335-m*math.cos(math.pi*k/4), g) for k in range(8)] for m, g in ((7.5,86),(7,93),(4,95))], lambda r, k: cor_(5), True)
    CAD_R.append(dict(nome='cordao_'+n_, pai='chest', pontos=[(sd*30, y, f) for y, f in ((336,94),(378,104),(420,111),(463,113.5))]))
CAD_R.append(dict(nome='capuz', pai='chest', pontos=[(0,322,-78),(0,372,-104),(0,425,-96)]))
# ---------- short: mesma costura de pernas do corpo, um pouco maior
PECA[0] = 'short'; SH = [(650,122,86,-80),(672,134,88,-86),(696,142,90,-90),(722,148,92,-90),(750,152,92,-84)]; sh = []
for y, w, f, b in SH: sh.append([rv(w*pot(math.sin(2*math.pi*c/NC), .84), y, (f if math.cos(2*math.pi*c/NC) > 0 else -b)*pot(math.cos(2*math.pi*c/NC), .84)) for c in range(NC)])
aneis(sh, lambda r, k: uS(min(k, 32-k), SH[r][0])); vi_ = [rv(0, 762+15*math.sin(math.pi*j/8), -82+170*j/8) for j in range(1, 8)]
for sd in (1, -1):
    ant = [sh[-1][c if sd > 0 else (NC-c) % NC] for c in range(17)]+vi_; ang = [math.radians(90+(k-8)*15) for k in range(24)]; L = [ant]
    for y, xi, xo, f, b in ((772,4,153,93,-79),(774,1.5,159,99,-85),(778,1,160.5,100,-86),(803,2,161.5,100,-85),(806,5,158,97,-82),(796,10,150,88,-72)):
        L.append([rv(sd*((xi+xo)/2+(xo-xi)/2*math.sin(t)), y+5*-math.sin(t), (f+b)/2+(f-b)/2*math.cos(t)) for t in ang])
    for r, an in enumerate(L[2:]): RX.update({i: j for i, j in zip(an, ANEL_COXA[sd])})      # barra com os mesmos pesos da coxa
    ys_ = (0, 772, 774, 778, 803, 806); aneis(L[:6], lambda r, k: uS(k, min(768, RV[ant[k % 24]][1]) if r == 0 else ys_[r]))
    forro = [rv(*BV[j]) for j in ANEL_COXA[sd]]; RX.update(zip(forro, ANEL_COXA[sd])); aneis([L[5], L[6], forro], lambda r, k: cor_(1))      # fecha o vao entre a barra e a coxa
# ---------- botas
BOTA = [((20,1330),(-32,1330),23),((33,1316),(-42,1318),33),((39,1325),(-47,1328),38),((38,1341),(-46,1344),38),((32.5,1348),(-41.5,1351),34),((38,1355),(-46,1359),37.5),((38,1367),(-46,1373),37.5),((32,1376),(-42,1383),33.5),
        ((35,1394),(-46,1412),35),((45,1412),(-50,1440),38),((63,1427),(-53,1468),42),((86,1439),(-50,1490),45),((104,1451),(10,1494),48),((117,1465),(64,1494),46),((122,1479),(104,1494),36)]
for sd, n_ in ((1, 'esq'), (-1, 'dir')):
    PECA[0] = 'bota_'+n_; L = []
    for (f1, y1), (f0, y0), w in BOTA:
        L.append([rv(sd*(116+w*pot(math.sin(t), .92)), (y1+y0)/2+(y1-y0)/2*pot(math.cos(t), .92), (f1+f0)/2+(f1-f0)/2*pot(math.cos(t), .92)) for t in [2*math.pi*k/24 for k in range(24)]])
    for an in L:            # em baixo, o cano fica dentro do contorno da sola
        for i in an:
            x, y, f = RV[i]; g = sm((y-1440)/25); a, b = (abs(x)-116)/(45+6*(f-34)/91), (f-34)/91; n = (abs(a)**2.4+abs(b)**2.4)**(1/2.4)
            if n > .95 and g > 0: z = 1+(.95/n-1)*g; RV[i] = (math.copysign(116+(abs(x)-116)*z, x), min(y, 1490), 34+(f-34)*z)
    aneis(L[:8], lambda r, k: uB(k, r, 0)); aneis(L[7:], lambda r, k: uB(k, r+7, 1), True); PECA[0] = 'sola_'+n_; L = []
    for y, e in ((1476,-4),(1477,1),(1480,2),(1498,2),(1502,-1)): L.append([rv(sd*(116+(45+6*math.cos(t)+e)*pot(math.sin(t), .8)), y, 34+(91+e)*pot(math.cos(t), .8)) for t in [2*math.pi*k/28 for k in range(28)]])
    c1 = rv(sd*116, 1476, 34); [rf((L[0][(k+1) % 28], L[0][k], c1), [cor_(4)]*3) for k in range(28)]; aneis(L, lambda r, k: cor_(4), True)
    PECA[0] = 'alca_'+n_; aneis([[rv(sd*116+x, y, f) for x, f in ((-8,-40+q),(8,-40+q),(8,-44+q),(-8,-44+q))] for y, q in ((1330,0),(1310,-2),(1300,-3),(1297,-2.5))], lambda r, k: cor_(0), True)
# ---------- objeto, normais por peca, pesos copiados do ponto mais proximo do corpo
RV = np.array(RV, float); RP = np.array(RP); ATLAS['roupa'] = ler(os.path.join(OUT, 'camadas/roupa.png'))[::-1, :, :3].astype('f4')
ROUPA = pintado('Roupa', 'roupa', 'E2D3C6'); roupa = mkobj('Roupa', [CP(*p) for p in RV], RF, [ROUPA, LINHA], False)
bm = bmesh.new(); bm.from_mesh(roupa.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.faces.ensure_lookup_table(); COV = np.array([v.co[:] for v in bm.verts]); vira = []
for p_ in dict.fromkeys(RP):
    fs = [bm.faces[i] for i in np.where(RP == p_)[0]]; ce = np.mean([f.calc_center_median()[:] for f in fs], 0); vol = 0
    for f in fs:
        a = [np.array(v.co[:])-ce for v in f.verts]
        for i in range(1, len(a)-1): vol += a[0]@np.cross(a[i], a[i+1])
    if vol < 0: vira.append(p_); bmesh.ops.reverse_faces(bm, faces=fs)
bm.to_mesh(roupa.data); bm.free(); uvl = roupa.data.uv_layers.new(); print('ROUPA pecas viradas:', vira)
for p, q, u in zip(roupa.data.polygons, RF, RUV):
    mp = {}; [mp.setdefault(v, c) for v, c in zip(q, u)]
    for li in p.loop_indices: a, b = mp[roupa.data.loops[li].vertex_index]; uvl.data[li].uv = (a/2048, 1-b/1024)
roupa.data.attributes.new('sombra', 'FLOAT', 'POINT')
pk = KDTree(len(BV)); [pk.insert(Vector(p), i) for i, p in enumerate(BV)]; pk.balance(); ONOME = NOSSO+[f"roupa_{c['nome']}_{k}" for c in CAD_R for k in range(len(c['pontos'])-1)]; OI = {n: i for i, n in enumerate(ONOME)}; QW = np.zeros((len(RV), len(ONOME)))
pv_ = {}
for f, p_ in zip(RF, RP):
    for i in f: pv_[i] = p_
lado_ = lambda s: 'left' if s > 0 else 'right'
def passa(i, de, para, q=1.): v = QW[i, OI[de]]*q; QW[i, OI[de]] -= v; QW[i, OI[para]] += v
for i, p in enumerate(RV):
    p_ = pv_.get(i, 'moletom'); x, y, f = p; L_ = lado_(x)
    if p_.startswith(('cordao', 'ilhos')):
        c = 'roupa_'+p_+'_'
        if p_[0] == 'i': QW[i, OI['chest']] = 1; continue
        s = np.interp(y, [334, 346, 378, 420], [0, 1, 1.999, 2.999])
        if s < 1: QW[i, OI['chest']], QW[i, OI[c+'0']] = 1-s, s
        else: k = min(2, int(s)-0-1+(1 if s % 1 > .5 else 0)); QW[i, OI[c+str(max(0, k))]] = 1
        continue
    if p_.startswith(('bota', 'sola', 'alca')): t = sm((y-1360)/50); g = sm((f-60)/45) if y > 1400 else 0; QW[i, OI[L_+'LowerLeg']] = 1-t; QW[i, OI[L_+'Foot']] = t*(1-g); QW[i, OI[L_+'Toes']] = t*g; continue
    alvo = [p]
    if p_ == 'moletom' and abs(x) > 128: alvo = [(x, 344+(y-344)*.75, f*.75)]
    for a in alvo:
        for _, j, dd in pk.find_n(Vector(a), 4): QW[i, :len(NOSSO)] += PW[j]/(dd+1)
    QW[i] /= QW[i].sum()
    if p_ == 'moletom' and abs(x) < 170 and y > 420:
        for l in ('left', 'right'): passa(i, l+'UpperLeg', 'hips', .6)
    if p_ == 'short': passa(i, 'hips', L_+'UpperLeg', .85*sm((y-752)/34)*min(1, abs(x)/12))
    if p_ == 'capuz':
        for l in ('left', 'right'): passa(i, l+'UpperArm', l+'Shoulder')
        QW[i] *= .5; QW[i, OI['chest']] += .5; passa(i, 'neck', 'chest'); b = sm((-f-55)/45)*sm((y-285)/45); b2 = b*sm((y-345)/50); QW[i] *= 1-b; QW[i, OI['roupa_capuz_0']] += b-b2; QW[i, OI['roupa_capuz_1']] += b2
vz = [set() for _ in RV]
for f in RF:
    for i in range(len(f)): a, b = f[i], f[(i+1) % len(f)]; vz[a].add(b); vz[b].add(a)
for _ in range(4):
    N_ = QW.copy()
    for i, v in enumerate(vz):
        if v and pv_.get(i) in ('moletom', 'short', 'capuz'): N_[i] = .5*QW[i]+.5*QW[list(v)].mean(0)
    QW = N_
QW /= QW.sum(1, keepdims=True)
for i, j in RX.items(): QW[i] = 0; QW[i, :len(NOSSO)] = PW[j]/PW[j].sum()
for j, n_ in enumerate(ONOME):
    q = np.where(QW[:, j] > .004)[0]
    if len(q): g_v = roupa.vertex_groups.new(name=n_); [g_v.add([int(i)], float(QW[i, j]), 'REPLACE') for i in q]
objs.append(roupa)
# ---------- corpo sob a roupa: pele no decote, meia-calca nas pernas, o resto escondido e apagado
if MODO != 'corpo':
    MEIA_M = tom2('Malha_Meia', '4F464C', '3D363C'); corpo.data.materials[4] = MEIA_M; bm = bmesh.new(); bm.from_mesh(corpo.data); fora = []; bm.faces.ensure_lookup_table()
    def px_(co): return co[0]/KC, 254-(co[2]+1.05)/KC
    for f in bm.faces:
        P_ = [px_(v.co) for v in f.verts]; ys = [q[1] for q in P_]; xs = [abs(q[0]) for q in P_]
        if (min(ys) > 338 and max(ys) < 801 and max(xs) < 160) or (min(xs) > 100 and max(xs) < 497 and min(ys) < 460) or min(ys) > 1338: fora.append(f)
        else: f.material_index = 4 if min(ys) > 600 else 0
    bmesh.ops.delete(bm, geom=fora, context='FACES'); bm.to_mesh(corpo.data); bm.free(); print('CORPO faces apagadas sob a roupa', len(fora), 'restam', len(corpo.data.polygons))
print('ROUPA', len(RV), 'pontos', sum(len(f)-2 for f in RF), 'triangulos')
