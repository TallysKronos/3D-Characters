# roupa do Kael num objeto so ("Roupa"): camiseta, jaqueta aberta com forro, gola, botoes, fone de cristal, calca, botas e duas fitas com fisica.
# medidas em px do corpo da personagem B; molda() leva tudo para as proporcoes dele. Textura de kael/pintar_roupa.py.
RV, RF, RUV, RP = [], [], [], []; PECA = ['']
def rv(x, y, f): RV.append((x, y, f)); return len(RV)-1
def rf(q, uv): RF.append(tuple(q)); RUV.append(list(uv)); RP.append(PECA[0])
uF = lambda x, y: ((x+160)*2, (y-280)*2); uC = lambda x, y: (640+(x+160)*2, (y-280)*2); uM = lambda x, a: (1290+(x-100)*1.7, a*400); uT = lambda x, y: (1290+(x+140)*1.3, 420+(y-300)*1.05)
uP = lambda s, k, y: ((60 if s > 0 else 580)+k*20, 900+(y-640)*.85); uZ = lambda k, y: (1060+k*20, 900+(y-640)*.85); uB = lambda k, r: (1060+k*26, 1040+r*24); cor_ = lambda i: (1690+(i % 4)*84+41, 430+(i//4)*84+41)
def aneis(L, uv, tampa_=False, fecha=True):       # L = lista de aneis; uv(r, k) aceita k = n na emenda
    n = len(L[0])
    for r in range(len(L)-1):
        for k in range(n if fecha else n-1): rf((L[r][k], L[r][(k+1) % n], L[r+1][(k+1) % n], L[r+1][k]), (uv(r, k), uv(r, k+1), uv(r+1, k+1), uv(r+1, k)))
    if tampa_: c = rv(*np.mean([RV[i] for i in L[-1]], 0)); [rf((L[-1][k], L[-1][(k+1) % n], c), [uv(len(L)-1, k)]*3) for k in range(n)]
def aneis_cor(L, cores, tampa_=False, fecha=True):      # cor chapada por faixa entre dois aneis
    for r in range(len(L)-1): aneis(L[r:r+2], lambda q, k, c=cores[r]: cor_(c), tampa_ and r == len(L)-2, fecha)
def volta(l, ph, m=0):              # ponto de uma linha (frente y, costas y, lado y, meia largura, frente, costas) no angulo ph
    yf, yb, ys, w, f, b = l; s, k = math.sin(ph), math.cos(ph); return ((w-m)*pot(s, .84), ys+((yf if k > 0 else yb)-ys)*abs(k)**1.2, ((f-m) if k > 0 else -(b+m))*pot(k, .84))
# ---------- camiseta
PECA[0] = 'camiseta'; TS = [(330,309,309,44,42,-36),(314,300,299,51,53,-44),(315,300,298,64,62,-54),(331,314,304,87,65,-61),(346,338,312,108,70,-63),(368,366,344,107,85,-60),(400,400,382,104,97,-54),(438,438,436,107,95,-54),(482,482,482,97,87,-47),(534,534,534,91,81,-45),(586,586,586,99,83,-58),(640,640,640,124,89,-81),(682,682,682,136,93,-88),(700,700,700,138,94,-89),(696,696,696,128,84,-80)]
L = []
for l in TS:
    an = []
    for c in range(NC): x, y, f = volta(l, 2*math.pi*c/NC); y += -x*.10*sm((y-600)/80); an.append(rv(x, y, f))       # barra mais baixa do lado direito dele
    L.append(an)
aneis(L, lambda r, k: uT(RV[L[r][k % NC]][0], min(702, RV[L[r][k % NC]][1])))
# ---------- jaqueta: por fora e por dentro num laco so, aberta na frente
JQ = [(332,304,304,68,63,-58),(338,312,302,91,69,-66),(347,322,297,108,77,-72),(355,334,293,121,86,-76),(367,352,319,124,95,-76),(382,372,346,124,103,-75),(398,393,372,122,107,-72),(415,415,399,118,108,-68),(440,440,436,113,107,-62),(470,470,470,108,103,-57),(500,500,500,103,99,-54),
      (530,530,530,100,96,-53),(560,560,560,104,98,-59),(590,590,590,113,101,-69),(620,620,620,126,106,-83),(650,650,650,139,111,-96),(680,680,680,149,115,-104),(702,702,702,154,117,-107)]
EDGE = [(326,40),(347,46),(367,50),(400,56),(440,60),(500,62),(560,66),(620,78),(710,105)]; NJ = 29; A0, A1 = 3, 7; PECA[0] = 'jaqueta'; mt, dn = {}, {}
def angulo(l, c):                   # c = 2..30; as colunas 2 e 30 sao a borda da abertura
    pe = math.asin(min(1, (I(l[0], EDGE)/l[3])**(1/.84))); g = 2*math.pi*c/NC
    return pe+(2*math.pi*5/NC-pe)*(c-2)/3 if c < 5 else 2*math.pi-(pe+(2*math.pi*5/NC-pe)*(30-c)/3) if c > 27 else g
furo = lambda r, c: A0 < r < A1 and (C0 < c < C0+6 or C0+16 < c < C0+22)
for r, l in enumerate(JQ):
    for c in range(2, 31):
        ph = angulo(l, c); cava = 2 <= r <= 8 and (C0-2 <= c <= C0+8 or C0+14 <= c <= C0+24); q_ = volta(l, ph, 17 if cava else 5); dn[r, c] = rv(q_[0], q_[1]+(9 if cava and r < 6 else 0), q_[2])
        if not furo(r, c): mt[r, c] = rv(*volta(l, ph))
def uj(i, c): x, y, _ = RV[i]; return (uF if c < 8 or c >= 24 else uC)(x, min(706, y))
for r in range(len(JQ)-1):
    for c in range(2, 30):
        q = (dn[r, c], dn[r, c+1], dn[r+1, c+1], dn[r+1, c]); rf(q[::-1], [cor_(2)]*4)
        if A0 <= r < A1 and (C0 <= c < C0+6 or C0+16 <= c < C0+22): continue
        q = (mt[r, c], mt[r, c+1], mt[r+1, c+1], mt[r+1, c]); rf(q, [uj(i, c) for i in q])
    for c, o in ((2, 1), (30, -1)): q = (mt[r, c], mt[r+1, c], dn[r+1, c], dn[r, c]); rf(q[::o], [cor_(1)]*4)
for c in range(2, 30):
    u = len(JQ)-1; rf((mt[u, c], mt[u, c+1], dn[u, c+1], dn[u, c]), [cor_(0)]*4); rf((mt[0, c+1], mt[0, c], dn[0, c], dn[0, c+1]), [cor_(0)]*4)
MANGA = [(136,47),(156,44),(182,41.5),(215,39),(250,37),(285,35.5),(306,35),(320,35),(335,36),(350,35.5),(366,35),(390,34),(420,32),(448,30),(465,29),(466.5,35),(469,35),(480,35),(493,34.5),(505,34),(509,33),(508,27),(484,24)]
for sd in (1, -1):
    PECA[0] = 'jaqueta'; col = lambda c: c if sd > 0 else (NC-c) % NC
    lac = [(r-1, c) for r, c in [(6,5),(5,5),(4,5),(4,6),(4,7),(4,8),(4,9),(4,10),(4,11),(5,11),(6,11),(7,11),(8,11),(8,10),(8,9),(8,8),(8,7),(8,6),(8,5),(7,5)]]; an = [mt[r, col(c)] for r, c in lac]
    for k, i in enumerate(an): t = 2*math.pi*k/20; RV[i] = (sd*(119+3*math.sin(t)-8*abs(math.cos(t))), 345-51*math.sin(t), 46*math.cos(t)-1)
    L = [an]; xs = [118]
    for x, m in MANGA: L.append([rv(sd*x, 344-m*math.sin(2*math.pi*k/20), m*.97*math.cos(2*math.pi*k/20)-2) for k in range(20)]); xs.append(x)
    aneis(L, lambda r, k: uM(min(xs[r], 512), k/20))
# ---------- gola em pe
PECA[0] = 'gola'; G_ = []
for l, m in (((334,307,306,70,64,-60), 0), ((322,292,296,73,66,-65), 0), ((309,277,284,75,68,-67), 0), ((307,274,281,73,66,-65), 0), ((309,277,284,70,63,-62), 0), ((322,292,296,68,61,-60), 0), ((338,310,308,64,58,-54), 0)):
    an = []
    for c in range(NJ):
        pe = math.asin((I(l[0], [(306,54),(338,44)])/l[3])**(1/.84)); ph = pe+(2*math.pi-2*pe)*c/(NJ-1); an.append(rv(*volta(l, ph)))
    G_.append(an)
aneis_cor(G_, [0,0,0,0,2,2], False, False); aneis([G_[-1], G_[0]], lambda r, k: cor_(0), False, False)
for c in (0, NJ-1): p = [G_[r][c] for r in range(len(G_))]; m_ = rv(*np.mean([RV[i] for i in p], 0)); [rf((p[i], p[(i+1) % len(p)], m_)[::1 if c == 0 else -1], [cor_(0)]*3) for i in range(len(p))]
# ---------- botoes dos ombros
def disco(cx, n, perfil):           # aneis (raio, altura, cor) em volta do eixo n
    n = np.array(n, float); n /= np.linalg.norm(n); a = np.cross(n, [0, 0, 1.]); a /= np.linalg.norm(a); b = np.cross(n, a); L = [[rv(*(np.array(cx)+n*h+(a*math.cos(2*math.pi*k/18)+b*math.sin(2*math.pi*k/18))*r)) for k in range(18)] for r, h, _ in perfil]
    aneis_cor(L, [q[2] for q in perfil[1:]], True)
for sd, n_ in ((1, 'esq'), (-1, 'dir')): PECA[0] = 'botao_'+n_; disco((sd*93, 299, 8), (sd*.30, -1, .42), [(15,-4,10),(16,2,4),(14.5,5,4),(10,6,4),(9.9,6,10),(9,7.5,5),(5,9,5)])
# ---------- fone: arco em volta do pescoco e duas conchas com cristal
PECA[0] = 'fone_arco'; AR = curva([(52,352,92),(63,328,66),(64,310,28),(60,299,-14),(40,291,-46),(0,288,-57),(-40,291,-46),(-60,299,-14),(-64,310,28),(-63,328,66),(-52,352,92)], 44); T_ = np.gradient(AR, axis=0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True); L = []
for i, (p, t) in enumerate(zip(AR, T_)):
    a = np.array([p[0], 0, p[2]+4.]); a -= t*(a@t); a /= np.linalg.norm(a); b = np.cross(t, a); L.append([rv(*(p+a*6*math.cos(2*math.pi*k/10)+b*10*math.sin(2*math.pi*k/10))) for k in range(10)])
aneis(L, lambda r, k: cor_(3), True)
for sd, n_ in ((1, 'esq'), (-1, 'dir')):
    HEX = [(-.55,-1),(.55,-1),(1,-.45),(1,.45),(.5,1),(-.5,1),(-1,.45),(-1,-.45)]; g = math.radians(sd*10); ex = np.array([math.cos(g), -math.sin(g)*sd*0+math.sin(g), -.30*sd]); ey = np.array([-math.sin(g), math.cos(g), .10]); ez = np.cross(ex, ey); ez *= np.sign(ez[2]); o_ = np.array([sd*52, 386, 106.])
    camadas_ = lambda P: [[rv(*(o_+ex*w*a+ey*h*b+ez*z)) for a, b in HEX] for w, h, z in P]
    PECA[0] = 'fone_'+n_; aneis_cor(camadas_([(18,31,-13),(23,39,-9),(24,40,3),(20,35,8),(15,29,8)]), [3,3,11,11], True)
    PECA[0] = 'cristal_'+n_; L = camadas_([(16.5,31,7),(16.5,31,13),(8,19,22)]); aneis(L[:2], lambda r, k: cor_(8)); FC = [6,7,8,8,7,7,6,6]
    for k in range(8): rf((L[1][k], L[1][(k+1) % 8], L[2][(k+1) % 8], L[2][k]), [cor_(FC[k])]*4)
    c = rv(*np.mean([RV[i] for i in L[2]], 0)); [rf((L[2][k], L[2][(k+1) % 8], c), [cor_((7,7,8,7,7,6,6,6)[k])]*3) for k in range(8)]
# ---------- calca
PECA[0] = 'calca'; SH = [(632,114,80,-74),(652,126,83,-82),(674,136,85,-88),(698,143,86,-91),(724,148,86,-90),(750,150,84,-82)]
sh = [[rv(w*pot(math.sin(2*math.pi*c/NC), .84), y, (f if math.cos(2*math.pi*c/NC) > 0 else -b)*pot(math.cos(2*math.pi*c/NC), .84)) for c in range(NC)] for y, w, f, b in SH]; aneis(sh, lambda r, k: uZ(k, max(640, SH[r][0]))); vi_ = [rv(0, 762+15*math.sin(math.pi*j/8), -82+168*j/8) for j in range(1, 8)]
CL = [(792,4,152,87,-74),(822,8,151,84,-69),(858,14,147,80,-64),(895,21,141,75,-59),(930,27,137,69,-55),(962,33,134,64,-52),(988,37,133,60,-50),(1010,39,134,57,-50),(1032,42,137,54,-52),(1056,47,140,50,-56),(1085,53,146,46,-61),(1118,57,152,43,-65),(1155,60,154,41,-64),(1195,65,153,38,-60),(1235,72,150,35,-54),(1268,77,147,33,-50),(1290,78,149,35,-51),(1310,83,146,31,-44),(1328,86,143,28,-39),(1346,90,139,24,-34)]
for sd in (1, -1):
    ant = [sh[-1][c if sd > 0 else (NC-c) % NC] for c in range(17)]+vi_; ang = [math.radians(90+(k-8)*15) for k in range(24)]; L = [ant]; ys_ = [760]
    for y, xi, xo, f, b in CL: L.append([rv(sd*((xi+xo)/2+(xo-xi)/2*math.sin(t)), y+(8*-math.sin(t) if y < 800 else 0), (f+b)/2+(f-b)/2*math.cos(t)) for t in ang]); ys_.append(y)
    ku = lambda k: (k-2)*1.                      # k = 2 e a frente da perna (seno 0)
    aneis(L, lambda r, k: uP(sd, ku(k), RV[ant[k % 24]][1] if r == 0 else ys_[r]))
# ---------- botas
BT_A = [((24,1346),(-32,1350),27),((35,1316),(-46,1330),34),((38,1311),(-50,1328),36),((39,1320),(-51,1334),37),((37,1344),(-48,1356),35.5),((36,1368),(-45,1384),35),((40,1392),(-46,1412),36),((50,1411),(-50,1440),39),((66,1427),(-53,1468),42.5),((88,1439),(-52,1490),46),((106,1451),(10,1494),49),((118,1465),(64,1494),47),((123,1479),(104,1494),37)]
for sd, n_ in ((1, 'esq'), (-1, 'dir')):
    PECA[0] = 'bota_'+n_; L = []
    for (f1, y1), (f0, y0), w in BT_A: L.append([rv(sd*(116+w*pot(math.sin(t), .92)), (y1+y0)/2+(y1-y0)/2*pot(math.cos(t), .92), (f1+f0)/2+(f1-f0)/2*pot(math.cos(t), .92)) for t in [2*math.pi*k/24 for k in range(24)]])
    for an in L:
        for i in an:
            x, y, f = RV[i]; g = sm((y-1440)/25); a, b = (abs(x)-116)/(46+6*(f-34)/91), (f-34)/91; n = (abs(a)**2.4+abs(b)**2.4)**(1/2.4)
            if n > .95 and g > 0: z = 1+(.95/n-1)*g; RV[i] = (math.copysign(116+(abs(x)-116)*z, x), min(y, 1490), 34+(f-34)*z)
    aneis(L, lambda r, k: uB(k, r), True); PECA[0] = 'sola_'+n_; L = []
    for y, e in ((1474,-4),(1475,2),(1479,3),(1498,3),(1502,0)): L.append([rv(sd*(116+(46+6*math.cos(t)+e)*pot(math.sin(t), .8)), y, 34+(92+e)*pot(math.cos(t), .8)) for t in [2*math.pi*k/28 for k in range(28)]])
    c1 = rv(sd*116, 1474, 34); [rf((L[0][(k+1) % 28], L[0][k], c1), [cor_(9)]*3) for k in range(28)]; aneis(L, lambda r, k: cor_(9), True)
# ---------- fitas presas atras do quadril
CAD_R = []; FT_ = [(126,682,-44),(142,752,-46),(156,828,-46),(168,900,-44),(178,968,-42)]; NFT = 13
for sd, n_ in ((1, 'esq'), (-1, 'dir')):
    PECA[0] = 'fita_'+n_; C_ = curva([(sd*x, y, f) for x, y, f in FT_], NFT); la = np.array([sd*.90, -.16, .40]); la /= np.linalg.norm(la); es = np.cross(la, [sd*.2, 1, 0]); es /= np.linalg.norm(es); L = []
    for i, p in enumerate(C_): L.append([rv(*(p+la*a*16+es*b*1.6)) for a, b in ((-1,1),(0,1),(1,1),(1,-1),(0,-1),(-1,-1))])
    aneis(L, lambda r, k: ((1858, 1790, 1732, 1732, 1790, 1858, 1858)[k], 890+r/(NFT-1)*608), True); CAD_R.append(dict(nome='fita_'+n_, pai='hips', pontos=[tuple(molda(C_[i])) for i in (0, 4, 8, 12)]))
# ---------- objeto, normais por peca, pesos copiados do ponto mais proximo do corpo
RW = np.array(RV, float); RV = np.array([molda(p) for p in RV], float); RP = np.array(RP); ATLAS['roupa'] = ler(os.path.join(OUT, 'kael/camadas/roupa.png'))[::-1, :, :3].astype('f4')
ROUPA = pintado('Roupa', 'roupa', 'BFC0D0'); roupa = mkobj('Roupa', [CP(*p) for p in RV], RF, [ROUPA, LINHA], False)
bm = bmesh.new(); bm.from_mesh(roupa.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.faces.ensure_lookup_table(); vira = []
for p_ in dict.fromkeys(RP):        # cada peca solta com as faces para fora
    fs = {bm.faces[i] for i in np.where(RP == p_)[0]}
    while fs:
        il = {fs.pop()}; fila = list(il)
        while fila:
            for e in fila.pop().edges:
                for g in e.link_faces:
                    if g in fs: fs.discard(g); il.add(g); fila.append(g)
        ce = np.mean([f.calc_center_median()[:] for f in il], 0); vol = 0
        for f in il:
            a = [np.array(v.co[:])-ce for v in f.verts]
            for i in range(1, len(a)-1): vol += a[0]@np.cross(a[i], a[i+1])
        if vol < 0: vira.append(p_); bmesh.ops.reverse_faces(bm, faces=list(il))
bm.to_mesh(roupa.data); bm.free(); uvl = roupa.data.uv_layers.new(); print('ROUPA pecas viradas:', vira)
for p, q, u in zip(roupa.data.polygons, RF, RUV):
    mp = {}; [mp.setdefault(v, c) for v, c in zip(q, u)]
    for li in p.loop_indices: a, b = mp[roupa.data.loops[li].vertex_index]; uvl.data[li].uv = (a/2048, 1-b/1536)
roupa.data.attributes.new('sombra', 'FLOAT', 'POINT')
pk = KDTree(len(BV)); [pk.insert(Vector(p), i) for i, p in enumerate(BV)]; pk.balance(); ONOME = NOSSO+[f"roupa_{c['nome']}_{k}" for c in CAD_R for k in range(len(c['pontos'])-1)]; OI = {n: i for i, n in enumerate(ONOME)}; QW = np.zeros((len(RV), len(ONOME))); pv_ = {}
for f, p_ in zip(RF, RP):
    for i in f: pv_[i] = p_
lado_ = lambda s: 'left' if s > 0 else 'right'
def passa(i, de, para, q=1.): v = QW[i, OI[de]]*q; QW[i, OI[de]] -= v; QW[i, OI[para]] += v
for i, (p, w) in enumerate(zip(RV, RW)):
    p_ = pv_.get(i, 'jaqueta'); x, y, f = w; L_ = lado_(x)          # w: medidas antes de molda()
    if p_.startswith(('fone', 'cristal', 'gola')): QW[i, OI['chest']] = 1; continue
    if p_.startswith('botao'): QW[i, OI['chest']] = QW[i, OI[L_+'Shoulder']] = .5; continue
    if p_.startswith('fita'):
        c = 'roupa_'+p_+'_'; s = np.interp(y, [682, 712, 752, 828, 900], [0, 1, 1.35, 2.2, 3]); k = min(2, max(0, int(s-1e-6)-0)) if s >= 1 else 0
        if s < 1: QW[i, OI['hips']], QW[i, OI[c+'0']] = 1-s, s
        else: s -= 1; k = min(1, int(s)); t = min(1, s-k); QW[i, OI[c+str(k)]] = 1-t; QW[i, OI[c+str(k+1)]] = t
        continue
    if p_.startswith(('bota', 'sola')): t = sm((y-1360)/50); g = sm((f-60)/45) if y > 1400 else 0; QW[i, OI[L_+'LowerLeg']] = 1-t; QW[i, OI[L_+'Foot']] = t*(1-g); QW[i, OI[L_+'Toes']] = t*g; continue
    a = (p[0], 344+(p[1]-344)*.75, p[2]*.75) if p_ == 'jaqueta' and abs(x) > 128 and y < 420 else p
    for _, j, dd in pk.find_n(Vector(a), 4): QW[i, :len(NOSSO)] += PW[j]/(dd+1)
    QW[i] /= QW[i].sum()
    if p_ in ('camiseta', 'jaqueta') and y > 420:
        for l in ('left', 'right'):
            passa(i, l+'UpperLeg', 'hips', .75)
    if p_ == 'calca' and y > 1290:
        for q_ in ('Foot', 'Toes'): passa(i, L_+q_, L_+'LowerLeg')
vz = [set() for _ in RV]
for f in RF:
    for i in range(len(f)): a, b = f[i], f[(i+1) % len(f)]; vz[a].add(b); vz[b].add(a)
for _ in range(4):
    N_ = QW.copy()
    for i, v in enumerate(vz):
        if v and pv_.get(i) in ('jaqueta', 'camiseta'): N_[i] = .5*QW[i]+.5*QW[list(v)].mean(0)
    QW = N_
QW /= QW.sum(1, keepdims=True)
for j, n_ in enumerate(ONOME):
    q = np.where(QW[:, j] > .004)[0]
    if len(q): g_v = roupa.vertex_groups.new(name=n_); [g_v.add([int(i)], float(QW[i, j]), 'REPLACE') for i in q]
objs.append(roupa)
# ---------- corpo sob a roupa: ficam so o pescoco e as maos
if MODO != 'corpo':
    bm = bmesh.new(); bm.from_mesh(corpo.data); fora = []; px_ = lambda co: (abs(co[0])/KC, 254-(co[2]+1.05)/KC)
    for f in bm.faces:
        P_ = [px_(v.co) for v in f.verts]
        if max(q[0] for q in P_) < 508 and (max(q[0] for q in P_) > 68 or min(q[1] for q in P_) > 311) or max(q[0] for q in P_) < 508 and min(q[0] for q in P_) > 100: fora.append(f)
        else: f.material_index = 0
    bmesh.ops.delete(bm, geom=fora, context='FACES'); bm.to_mesh(corpo.data); bm.free(); print('CORPO faces apagadas sob a roupa', len(fora), 'restam', len(corpo.data.polygons))
print('ROUPA', len(RV), 'pontos', sum(len(f)-2 for f in RF), 'triangulos')
