# roupa do Bento num objeto so ("Roupa"): camiseta, jaqueta aberta com capuz caido, bermuda cargo com bolsos, meias, tenis e bolsa atravessada.
# medidas em px do corpo, ja nas proporcoes dele (sem molda). Textura de bento/pintar_roupa.py.
RV, RF, RUV, RP = [], [], [], []; PECA = ['']
def rv(x, y, f): RV.append((x, y, f)); return len(RV)-1
def rf(q, uv): RF.append(tuple(q)); RUV.append(list(uv)); RP.append(PECA[0])
uF = lambda x, y: (4+(x+235)*1.35, (y-285)*1.35); uC = lambda x, y: (648+(x+235)*1.35, (y-285)*1.35); uM = lambda x, a: (1300+(x-118)*1.9, a*400); uT = lambda x, y: (1300+(x+205)*1.25, 420+(y-285)*1.2)
uP = lambda s, k, y: ((60 if s > 0 else 600)+k*20, 680+(y-735)*1.2); uZ = lambda k, y: (30+k*20, 1180+(y-735)*1.2); uB = lambda k, r: (760+k*26, 1180+r*24); cor_ = lambda i: (1836+(i % 2)*84+41, 430+(i//2)*84+41)
def aneis(L, uv, tampa_=False, fecha=True):       # L = lista de aneis; uv(r, k) aceita k = n na emenda
    n = len(L[0])
    for r in range(len(L)-1):
        for k in range(n if fecha else n-1): rf((L[r][k], L[r][(k+1) % n], L[r+1][(k+1) % n], L[r+1][k]), (uv(r, k), uv(r, k+1), uv(r+1, k+1), uv(r+1, k)))
    if tampa_: c = rv(*np.mean([RV[i] for i in L[-1]], 0)); [rf((L[-1][k], L[-1][(k+1) % n], c), [uv(len(L)-1, k)]*3) for k in range(n)]
def aneis_cor(L, cores, tampa_=False, fecha=True):      # cor chapada por faixa entre dois aneis
    for r in range(len(L)-1): aneis(L[r:r+2], lambda q, k, c=cores[r]: cor_(c), tampa_ and r == len(L)-2, fecha)
def volta(l, ph, m=0):              # ponto de uma linha (frente y, costas y, lado y, meia largura, frente, costas) no angulo ph
    yf, yb, ys, w, f, b = l; s, k = math.sin(ph), math.cos(ph); return ((w-m)*pot(s, .84), ys+((yf if k > 0 else yb)-ys)*abs(k)**1.2, ((f-m) if k > 0 else -(b+m))*pot(k, .84))
# medidas do tronco dele por altura final: largura, frente, costas
_T = [(I(l[2], AY), l[3]*I(l[2], LX_), l[4]*I(l[0], FX_), l[5]*I(l[1], BX_)) for l in TR_]; Lb, Fb, Bb = (lambda y, k=k: I(y, [(q[0], q[k]) for q in _T]) for k in (1, 2, 3))
# ---------- camiseta
PECA[0] = 'camiseta'; TS = [(332,300,308,72,72,-62),(320,292,299,77,78,-68),(328,297,303,87,87,-73),(346,314,312,108,97,-78),(368,342,330,122,108,-86)]+[(y, y, y, Lb(y)+(-20 if y < 470 else -8 if y < 500 else 3), Fb(y)+5+e, Bb(y)-4) for y, e in ((400,2),(440,4),(480,3),(520,4),(560,5),(600,6),(640,8),(675,10),(705,9),(728,2))]+[(744,744,744,208,158,-130),(770,768,768,208,154,-130),(774,772,772,204,150,-126),(766,766,766,194,140,-118)]
L = [[rv(*volta(l, 2*math.pi*c/NC)) for c in range(NC)] for l in TS]; aneis(L, lambda r, k: uT(RV[L[r][k % NC]][0], min(774, RV[L[r][k % NC]][1])))
# ---------- jaqueta: por fora e por dentro num laco so, aberta na frente
JQ = [(334,300,304,78,82,-72),(340,306,303,106,94,-82),(350,318,302,130,104,-92),(362,334,304,146,112,-100),(376,352,332,150,120,-106),(394,376,362,152,128,-110),(416,402,392,152,134,-113),(438,428,422,154,142,-116)]
JQ += [(y, y, y, max(154, Lb(y)+e), Fb(y)+14+g, Bb(y)-16) for y, e, g in ((466,10,0),(500,16,0),(535,20,0),(570,24,0),(605,26,0),(640,28,2),(675,28,4),(705,28,4),(730,28,8))]+[(750,750,750,232,184,-146),(766,766,766,232,180,-146),(780,780,780,230,176,-144)]
EDGE = [(326,58),(336,64),(400,74),(464,86),(560,112),(642,134),(710,141),(780,143)]; NJ = 29; A0, A1 = 3, 7; PECA[0] = 'jaqueta'; mt, dn = {}, {}
def angulo(l, c):                   # c = 2..30; as colunas 2 e 30 sao a borda da abertura
    pe = math.asin(min(1, (I(l[0], EDGE)/l[3])**(1/.84))); g = 2*math.pi*c/NC
    return pe+(2*math.pi*5/NC-pe)*(c-2)/3 if c < 5 else 2*math.pi-(pe+(2*math.pi*5/NC-pe)*(30-c)/3) if c > 27 else g
furo = lambda r, c: A0 < r < A1 and (C0 < c < C0+6 or C0+16 < c < C0+22)
for r, l in enumerate(JQ):
    for c in range(2, 31):
        ph = angulo(l, c); cava = 2 <= r <= 8 and (C0-2 <= c <= C0+8 or C0+14 <= c <= C0+24); q_ = volta(l, ph, 17 if cava else 6); dn[r, c] = rv(q_[0], q_[1]+(9 if cava and r < 6 else 0), q_[2])
        if not furo(r, c): mt[r, c] = rv(*volta(l, ph))
def uj(i, c): x, y, _ = RV[i]; return (uF if c < 8 or c >= 24 else uC)(x, min(779, y))
for r in range(len(JQ)-1):
    for c in range(2, 30):
        q = (dn[r, c], dn[r, c+1], dn[r+1, c+1], dn[r+1, c]); rf(q[::-1], [cor_(2)]*4)
        if A0 <= r < A1 and (C0 <= c < C0+6 or C0+16 <= c < C0+22): continue
        q = (mt[r, c], mt[r, c+1], mt[r+1, c+1], mt[r+1, c]); rf(q, [uj(i, c) for i in q])
    for c, o in ((2, 1), (30, -1)): q = (mt[r, c], mt[r+1, c], dn[r+1, c], dn[r, c]); rf(q[::o], [cor_(1)]*4)
for c in range(2, 30):
    u = len(JQ)-1; rf((mt[u, c], mt[u, c+1], dn[u, c+1], dn[u, c]), [cor_(1)]*4); rf((mt[0, c+1], mt[0, c], dn[0, c], dn[0, c+1]), [cor_(0)]*4)
MANGA = [(162,63),(182,62),(207,61),(235,59.5),(262,58.5),(286,60),(306,64),(322,65),(335,60),(346,62),(356,63),(364,58),(367,56),(367.5,60),(372,61),(388,60.5),(400,59),(404,57),(402,51),(384,46)]
for sd in (1, -1):
    PECA[0] = 'jaqueta'; col = lambda c: c if sd > 0 else (NC-c) % NC
    lac = [(r-1, c) for r, c in [(6,5),(5,5),(4,5),(4,6),(4,7),(4,8),(4,9),(4,10),(4,11),(5,11),(6,11),(7,11),(8,11),(8,10),(8,9),(8,8),(8,7),(8,6),(8,5),(7,5)]]; an = [mt[r, col(c)] for r, c in lac]
    for k, i in enumerate(an): t = 2*math.pi*k/20; RV[i] = (sd*(146+4*math.sin(t)-9*abs(math.cos(t))), 363-65*math.sin(t), 60*math.cos(t)-1)
    L = [an]; xs = [146]
    for x, m in MANGA: L.append([rv(sd*x, 362-m*math.sin(2*math.pi*k/20), m*.97*math.cos(2*math.pi*k/20)-2) for k in range(20)]); xs.append(x)
    aneis(L, lambda r, k: uM(min(xs[r], 403), k/20))
# ---------- capuz caido: rolo grosso em volta do pescoco, que atras desce em bico sobre as costas
PECA[0] = 'capuz'; NH, NS_ = 33, 14; HC = curva([(66,366,118),(80,336,104),(106,304,58),(112,290,0),(92,284,-62),(48,284,-98),(0,284,-106),(-48,284,-98),(-92,284,-62),(-112,290,0),(-106,304,58),(-80,336,104),(-66,366,118)], NH); L = []
for i, p in enumerate(HC):
    t = abs(i/(NH-1)*2-1); fora = np.array([p[0], 0, p[2]*1.05]); fora /= np.linalg.norm(fora); lg = I(t, [(0,46),(.35,47),(.6,44),(.8,28),(.93,17),(1,9)]); ac = I(t, [(0,26),(.5,30),(.75,26),(.93,20),(1,12)]); ab = I(t, [(0,116),(.12,104),(.3,62),(.5,34),(.75,30),(.93,24),(1,14)]); an = []
    for k in range(NS_):
        g = 2*math.pi*k/NS_; c_, s_ = math.cos(g), math.sin(g); o = c_*lg; y = p[1]-(ac if s_ > 0 else ab)*s_
        if s_ < 0: o += (-s_)**1.5*I(t, [(0,14),(.35,8),(.6,0),(1,0)])
        an.append(rv(p[0]+fora[0]*o, y, p[2]+fora[2]*o))
    L.append(an)
aneis(L, lambda r, k: cor_(0))
for r in range(NH-1):       # pontas creme na frente; dobra de dentro mais escura
    for k in range(NS_):
        ix_ = len(RF)-(NH-1)*NS_+r*NS_+k; RUV[ix_] = [cor_(1 if r < 3 or r > NH-5 else 11 if 3 <= k <= 7 else 0)]*4
for an in (L[0], L[-1]): c = rv(*np.mean([RV[i] for i in an], 0)); [rf((an[k], an[(k+1) % NS_], c), [cor_(1)]*3) for k in range(NS_)]
# ---------- bermuda
PECA[0] = 'calca'; SH = [(738,198,158,-124),(765,212,164,-134),(795,218,160,-140),(825,220,152,-141),(852,220,144,-138)]
sh = [[rv(w*pot(math.sin(2*math.pi*c/NC), .84), y, (f if math.cos(2*math.pi*c/NC) > 0 else -b)*pot(math.cos(2*math.pi*c/NC), .84)) for c in range(NC)] for y, w, f, b in SH]; aneis(sh, lambda r, k: uZ(k, SH[r][0])); vi_ = [rv(0, 866+18*math.sin(math.pi*j/8), -138+282*j/8) for j in range(1, 8)]
CL = [(886,6,222,138,-132),(915,9,225,130,-126),(945,12,227,123,-120),(975,14,229,117,-115),(1005,16,231,112,-111),(1035,17,233,109,-108),(1065,18,235,107,-106),(1095,19,236,106,-105),(1114,20,236,105,-104),(1118,23,233,102,-101),(1110,29,227,96,-95),(1060,42,214,86,-86)]
_leg = lambda sd, t, y, e=0: (lambda q: (sd*((q[0]+q[1])/2+((q[1]-q[0])/2+e)*math.sin(t)), y, (q[2]+q[3])/2+((q[2]-q[3])/2+e)*math.cos(t)))([I(y, [(r[0], r[k]) for r in CL[:9]]) for k in (1, 2, 3, 4)])
for sd in (1, -1):
    PECA[0] = 'calca'; ant = [sh[-1][c if sd > 0 else (NC-c) % NC] for c in range(17)]+vi_; ang = [math.radians(90+(k-8)*15) for k in range(24)]; L = [ant]; ys_ = [862]
    for y, xi, xo, f, b in CL: L.append([rv(sd*((xi+xo)/2+(xo-xi)/2*math.sin(t)), y+(8*-math.sin(t) if y < 890 else 0), (f+b)/2+(f-b)/2*math.cos(t)) for t in ang]); ys_.append(y)
    aneis(L, lambda r, k: uP(sd, k-2., RV[ant[k % 24]][1] if r == 0 else ys_[r]))
    def placa(t0, t1, y0, y1, e, cor, nt=7, ny=4, r_=8):          # caixa baixa assentada na perna
        g = [[None]*(nt+1) for _ in range(ny+1)]; b_ = [[None]*(nt+1) for _ in range(ny+1)]
        for i in range(ny+1):
            for j in range(nt+1): t = math.radians(t0+(t1-t0)*j/nt); y = y0+(y1-y0)*i/ny; bo_ = i in (0, ny) or j in (0, nt); g[i][j] = rv(*_leg(sd, t, y+(2 if i == 0 else -2 if i == ny else 0), e-(2 if bo_ else 0))); b_[i][j] = rv(*_leg(sd, t, y, -3))
        for i in range(ny):
            for j in range(nt): rf((g[i][j], g[i][j+1], g[i+1][j+1], g[i+1][j]), [cor_(cor)]*4); rf((b_[i][j], b_[i+1][j], b_[i+1][j+1], b_[i][j+1]), [cor_(7)]*4)
        bd = [(0, j) for j in range(nt)]+[(i, nt) for i in range(ny)]+[(ny, j) for j in range(nt, 0, -1)]+[(i, 0) for i in range(ny, 0, -1)]
        for (a, b), (c, d_) in zip(bd, bd[1:]+bd[:1]): rf((g[a][b], b_[a][b], b_[c][d_], g[c][d_]), [cor_(7)]*4)
    n_ = 'esq' if sd > 0 else 'dir'; PECA[0] = 'calca_bolso_'+n_; placa(26, 108, 906, 1024, 11, 6); PECA[0] = 'calca_aba_'+n_; placa(23, 111, 850, 912, 18, 6, ny=3); PECA[0] = 'calca_prega_'+n_; placa(62, 72, 914, 1020, 14, 6, nt=2)
# ---------- meias
for sd, n_ in ((1, 'esq'), (-1, 'dir')):
    PECA[0] = 'meia_'+n_; L = []
    for y, e in ((1156,-3),(1152,3),(1158,5),(1175,4),(1195,4),(1215,4),(1235,3),(1262,2)): q = [I(y, [(I(r[0], AY), r[k]) for r in PN_]) for k in (1, 2, 3, 4)]; L.append([rv(sd*((q[0]+q[1])/2+((q[1]-q[0])/2+e)*math.sin(t)), y, (q[2]+q[3])/2+((q[2]-q[3])/2+e)*math.cos(t)) for t in [2*math.pi*k/24 for k in range(24)]])
    aneis(L, lambda r, k: cor_(8))
# ---------- tenis de cano alto
BT_A = [((44,1256),(-54,1258),45,139),((52,1230),(-62,1238),50,139),((56,1236),(-66,1246),54,140),((58,1256),(-67,1268),55,141),((62,1274),(-67,1294),56,143),((74,1290),(-68,1320),59,147),((94,1302),(-68,1346),64,152),((116,1313),(-66,1366),69,156),((134,1323),(-20,1370),71,158),((148,1336),(60,1370),66,159),((154,1352),(118,1370),50,159)]
for sd, n_ in ((1, 'esq'), (-1, 'dir')):
    PECA[0] = 'bota_'+n_; L = []
    for (f1, y1), (f0, y0), w, cx in BT_A: L.append([rv(sd*(cx+w*pot(math.sin(t), .88)), (y1+y0)/2+(y1-y0)/2*pot(math.cos(t), .92), (f1+f0)/2+(f1-f0)/2*pot(math.cos(t), .92)) for t in [2*math.pi*k/24 for k in range(24)]])
    aneis(L, lambda r, k: uB(k, r), True); PECA[0] = 'sola_'+n_; L = []
    for y, e in ((1350,-6),(1350,2),(1354,4),(1381,4),(1386,0)): L.append([rv(sd*(159+(74+e)*pot(math.sin(t), .74)), y, 44+(114+e)*pot(math.cos(t), .80)) for t in [2*math.pi*k/28 for k in range(28)]])
    c1 = rv(sd*159, 1350, 44); [rf((L[0][(k+1) % 28], L[0][k], c1), [cor_(9)]*3) for k in range(28)]; aneis(L, lambda r, k: cor_(9), True)
# ---------- bolsa no quadril esquerdo dele, com aba e debrum creme
def fsup(x, y, tras=False, sobre=False):      # f da superficie da camiseta (ou da jaqueta) naquele ponto
    T_ = JQ if sobre or tras or abs(x) > I(y, EDGE)-4 else TS; k = 5 if tras else 4; w, f = I(y, [(l[1 if tras else 0], l[3]) for l in T_ if l is not TS[0]]), I(y, [(l[1 if tras else 0], l[k]) for l in T_ if l is not TS[0]]); return f*max(0, 1-min(1, abs(x)/w)**(2/.84))**.42
gb = math.radians(-34); BO = np.array([240., 750., 92.]); ex = np.array([math.cos(gb), 0, -math.sin(gb)]); ez = np.array([math.sin(gb), 0, math.cos(gb)])      # ex = para fora do corpo, ez = comprimento
bp = lambda a, y, c: tuple(BO+ex*a+np.array([0, y, 0])+ez*c); PECA[0] = 'bolsa'; L = []
for y, e in ((-88,-14),(-90,-7),(-84,-1),(-60,0),(0,2),(50,3),(76,1),(86,-6),(88,-14)): L.append([rv(*bp((33+e)*pot(math.sin(t), .42), y, (64+e)*pot(math.cos(t), .42))) for t in [2*math.pi*k/28 for k in range(28)]])
aneis(L, lambda r, k: cor_(3), True); c = rv(*bp(0, -88, 0)); [rf((L[0][(k+1) % 28], L[0][k], c), [cor_(3)]*3) for k in range(28)]
PECA[0] = 'bolsa_aba'; G_ = []; nc_ = 14
for i, (a, y) in enumerate([(-28,-92),(-10,-98),(18,-98),(34,-94),(41,-82),(42,-56),(43,-28),(43,-6),(43,4)]):
    fi = []
    for j in range(nc_+1): u = j/nc_*2-1; q = sm((i-3)/5); fi.append((a, y+(-26*abs(u)**5+6)*q, 68*u*(1-.03*q)))
    G_.append(fi)
ga = [[rv(*bp(*p)) for p in fi] for fi in G_]; gd = [[rv(*bp(p[0]-(6 if i > 3 else 0), p[1]+(5 if i <= 3 else 0), p[2])) for p in fi] for i, fi in enumerate(G_)]
for i in range(len(G_)-1):
    for j in range(nc_):
        k_ = 1 if i == len(G_)-2 or (i > 2 and j in (0, nc_-1)) else 3; rf((ga[i][j], ga[i][j+1], ga[i+1][j+1], ga[i+1][j]), [cor_(k_)]*4); rf((gd[i][j], gd[i+1][j], gd[i+1][j+1], gd[i][j+1]), [cor_(4)]*4)
bd = [(0, j) for j in range(nc_)]+[(i, nc_) for i in range(len(G_)-1)]+[(len(G_)-1, j) for j in range(nc_, 0, -1)]+[(i, 0) for i in range(len(G_)-1, 0, -1)]
for (a, b), (c, d_) in zip(bd, bd[1:]+bd[:1]): rf((ga[a][b], gd[a][b], gd[c][d_], ga[c][d_]), [cor_(1)]*4)
# ---------- alca: do ombro direito dele, por cima da camiseta e da jaqueta, ate a bolsa; atras, do mesmo ombro ate a bolsa
def fita_sup(P, n, meia, e, nome):         # P = (x, y, f): segue os pontos, larga na tangente da superficie
    PECA[0] = nome; C_ = curva(P, n); 
    for _ in range(3): C_[1:-1] = (C_[:-2]+2*C_[1:-1]+C_[2:])/4
    T_ = np.gradient(C_, axis=0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True); L = []
    for p, t in zip(C_, T_):
        n_ = np.array([p[0]*.55, 0, p[2]]); n_ -= t*(n_@t); n_ /= np.linalg.norm(n_); la = np.cross(t, n_); L.append([rv(*(p+la*a*meia+n_*b)) for a, b in ((-1,e),(0,e+1),(1,e),(1,-2),(0,-2),(-1,-2))])
    aneis(L, lambda r, k: cor_(5), True); c = rv(*C_[0]); [rf((L[0][(k+1) % 6], L[0][k], c), [cor_(5)]*3) for k in range(6)]; return C_, T_
FR = [(-62,322),(-40,356),(-5,398),(32,442),(72,500),(111,560),(146,610),(180,652)]; AF, AT = fita_sup([(x, y, fsup(x, y)+(5 if x < 90 else 7)) for x, y in FR]+[(208,672,150),(214,694,132)], 40, 15, 4, 'alca_frente')
TRAS = [(-96,316),(-60,384),(-10,452),(45,525),(100,596),(150,655)]; fita_sup([(x, y, fsup(x, y, True)-6) for x, y in TRAS]+[(208,674,-86),(258,674,-14),(268,694,30)], 34, 15, 4, 'alca_costas')
i_ = int(np.argmin(np.abs(AF[:, 0]-32))); p, t = AF[i_], AT[i_]; n_ = np.array([p[0]*.55, -.10*p[2], p[2]]); n_ -= t*(n_@t); n_ /= np.linalg.norm(n_); la = np.cross(t, n_); PECA[0] = 'alca_fivela'
Q_ = [[rv(*(p+la*a*w+t*b*h+n_*z)) for a, b in ((-1,-1),(1,-1),(1,1),(-1,1))] for w, h, z in ((22,20,2),(22,20,9),(14,12,9),(14,12,2))]; aneis(Q_+[Q_[0]], lambda r, k: cor_(1))
CAD_R = []
# ---------- objeto, normais por peca, pesos copiados do ponto mais proximo do corpo
RW = np.array(RV, float); RV = np.array(RV, float); RP = np.array(RP); ATLAS['roupa'] = ler(os.path.join(OUT, 'bento/camadas/roupa.png'))[::-1, :, :3].astype('f4')
ROUPA = pintado('Roupa', 'roupa', 'C9A99A'); roupa = mkobj('Roupa', [CP(*p) for p in RV], RF, [ROUPA, LINHA], False)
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
    if p_ == 'capuz': QW[i, OI['chest']] = 1; continue
    if p_.startswith('bolsa'): QW[i, OI['hips']] = 1; continue
    if p_.startswith(('bota', 'sola')): t = sm((y-1250)/45); g = sm((f-78)/50) if y > 1290 else 0; QW[i, OI[L_+'LowerLeg']] = 1-t; QW[i, OI[L_+'Foot']] = t*(1-g); QW[i, OI[L_+'Toes']] = t*g; continue
    a = (p[0], 362+(p[1]-362)*.78, p[2]*.78) if p_ == 'jaqueta' and abs(x) > 156 and y < 440 else p
    for _, j, dd in pk.find_n(Vector(a), 4): QW[i, :len(NOSSO)] += PW[j]/(dd+1)
    QW[i] /= QW[i].sum()
    if (p_ in ('camiseta', 'jaqueta') or p_.startswith('alca')) and y > 440:
        for l in ('left', 'right'):
            passa(i, l+'UpperLeg', 'hips', .75)
    if p_.startswith('alca'):
        for l in ('left', 'right'): passa(i, l+'Shoulder', 'chest'); passa(i, l+'UpperArm', 'chest')
        t = sm((x-170)/60); QW[i] *= 1-t; QW[i, OI['hips']] += t
    if p_.startswith('meia'): passa(i, L_+'Toes', L_+'Foot')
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
# ---------- corpo sob a roupa: ficam o pescoco, os antebracos com as maos e as canelas
if MODO != 'corpo':
    bm = bmesh.new(); bm.from_mesh(corpo.data); fora = []; px_ = lambda co: (abs(co[0])/KC, 254-(co[2]+1.05)/KC)
    for f in bm.faces:
        P_ = [px_(v.co) for v in f.verts]; xm, xM, ym, yM = min(q[0] for q in P_), max(q[0] for q in P_), min(q[1] for q in P_), max(q[1] for q in P_)
        fica = ym < 345 and xM < 128 or xM > 372 and yM < 600 or yM > 1075 and ym < 1185
        if not fica: fora.append(f)
        else: f.material_index = 0
    bmesh.ops.delete(bm, geom=fora, context='FACES'); bm.to_mesh(corpo.data); bm.free(); print('CORPO faces apagadas sob a roupa', len(fora), 'restam', len(corpo.data.polygons))
print('ROUPA', len(RV), 'pontos', sum(len(f)-2 for f in RF), 'triangulos')
