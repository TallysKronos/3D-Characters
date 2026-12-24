# corpo base da personagem B: malha unica (tronco > bracos > maos de 5 dedos; tronco > pernas > pes), com ossos e pesos.
# executado por cabeca_v6.py. Medidas em px dos desenhos refs_b/corpo_*.png: x = para a esquerda dela, y = para baixo, f = para a frente.
KC = .011; CP = lambda x, y, f: (x*KC, -f*KC, -1.05-(y-254)*KC)
BV, BF, BM, BB, BG = [], [], [], [], []      # pontos (px), faces, material da face, osso de partida, regiao
def pv(x, y, f, osso, reg): BV.append((x, y, f)); BB.append(osso); BG.append(reg); return len(BV)-1
def fc(q, mat=0): BF.append(tuple(q)); BM.append(mat)
pot = lambda v, e: math.copysign(abs(v)**e, v)
NC = 32
# frente y, costas y, lado y, meia largura, frente, costas
TR_ = [(286,286,286,34,36,-28),(299,297,297,42.5,45,-37),(309,304,301.5,58,49,-45),(321,312,304,86,54,-55),(336,328,303,110,59,-60),(352,346,325,112,68,-62),(368,364,346,110,78,-62),(384,382,368,108,86,-60),
       (400,400,388,107,91,-57),(418,418,412,107,92,-53),(438,438,436,104,88,-48),(458,458,458,97,80,-43),(482,482,482,91,74,-39),(508,508,508,85,71,-36),(534,534,534,81,69,-36),(560,560,560,83,69,-40),
       (586,586,586,92,71,-51),(612,612,612,105,75,-63),(640,640,640,118,78,-73),(668,668,668,128,80,-80),(696,696,694,136,81,-84),(724,724,718,142,82,-83),(754,758,744,145.5,80,-75)]
AH0, AH1, C0 = 4, 8, 5                     # abertura do braco: linhas 4..8, colunas 5..11 (e 21..27)
def osso_tronco(x, y): return 'neck' if y < 300 else 'chest' if y < 500 else 'spine' if y < 600 else 'hips'
tr = {}
for r, (yf, yb, ys, w, f, b) in enumerate(TR_):
    for c in range(NC):
        ph = 2*math.pi*c/NC; s, k = math.sin(ph), math.cos(ph)
        if AH0 < r < AH1 and (C0 < c < C0+6 or C0+16 < c < C0+22): continue
        y = ys+((yf if k > 0 else yb)-ys)*abs(k)**1.2; e_ = .82 if r > 2 else 1. if r < 2 else .92; x = w*pot(s, e_); fw = (f if k > 0 else -b)*pot(k, e_)+(4*abs(s) if r < 2 else 0)      # em cima, a mesma elipse do pescoco
        o = osso_tronco(x, y)
        if 2 <= r <= 7 and abs(x) > 55 and y < 352: o = ('left' if x > 0 else 'right')+'Shoulder'
        tr[r, c] = pv(x, y, fw, o, 'pescoco' if r < 2 else 'tronco')
def tampa(anel, p, osso, reg):
    c = pv(*p, osso, reg); [fc((anel[i], anel[(i+1) % len(anel)], c)) for i in range(len(anel))]
def liga(a, b, mat=0, pula=()):
    n = len(a); [fc((a[i], a[(i+1) % n], b[(i+1) % n], b[i]), mat) for i in range(n) if i not in pula]
for r in range(len(TR_)-1):
    for c in range(NC):
        if AH0 <= r < AH1 and (C0 <= c < C0+6 or C0+16 <= c < C0+22): continue
        fc((tr[r, c], tr[r, (c+1) % NC], tr[r+1, (c+1) % NC], tr[r+1, c]), 2 if 3 <= r < 17 else 4 if r >= 17 else 0)
# ---------- braco e mao
MEIA = [(118,40),(133,36),(153,34),(173,31.5),(213,29),(253,28),(293,25.5),(320,25),(345,26.5),(373,27),(400,25.5),(433,22),(473,19),(505,17.5),(525,17)]
MU = [1,.95,.72,.47,.24,0,-.24,-.47,-.72,-.95]; MW = [0,.62,.93,1,1,1,1,1,.93,.62]           # secao da mao: 2 divisoes por dedo
MU += [-u for u in MU]; MW += [-v for v in MW]; MU[10] = -1
JUNTAS = {}
DEDOS = [('Index',64,8.2,5.,3.),('Middle',71,8.4,5.2,0.),('Ring',65,8.,5.,-3.),('Little',50,7.2,4.4,-7.)]      # comprimento, raios, abertura em graus
def braco(sd):
    L = 'left' if sd > 0 else 'right'; X = lambda x: sd*x; col = lambda c: c if sd > 0 else (NC-c) % NC
    laco = [(6,5),(5,5),(4,5),(4,6),(4,7),(4,8),(4,9),(4,10),(4,11),(5,11),(6,11),(7,11),(8,11),(8,10),(8,9),(8,8),(8,7),(8,6),(8,5),(7,5)]
    ant = [tr[r, col(c)] for r, c in laco]
    for k, i in enumerate(ant):
        t = 2*math.pi*k/20; BV[i] = (X(109+8*math.sin(t)-9*abs(math.cos(t))), 344-42*math.sin(t), 36*math.cos(t)-2); BB[i] = L+('Shoulder' if math.sin(t) > .3 else 'UpperArm')
    pri = True
    for x in (128,142,158,178,205,235,265,290,308,322,335,348,362,382,408,438,470,500,525):
        q = min(1, max(0, (x-430)/95)); m = I(x, MEIA); an = []
        for k in range(20):
            t = 2*math.pi*k/20; c_, s_ = math.cos(t), math.sin(t); f = m*c_*(1-q)+q*19.5*MU[k]; h = m*s_*(1-q)+q*15.5*MW[k]
            an.append(pv(X(x), 344-h, f-2, L+('UpperArm' if x < 335 else 'LowerArm' if x < 525 else 'Hand'), 'braco'))
        liga(ant, an, 2 if False else 0); ant = an
    pal = [ant]
    for x, hf, ht in ((539,23.5,14.5),(555,29,13.5),(571,32.5,12.5),(586,34,11.5),(600,34,10.5)):
        an = []
        for k in range(20):
            borda = 5*max(0, -MU[k])**2+2*max(0, MU[k])**2 if x > 580 else 0
            an.append(pv(X(x-borda), 344-ht*MW[k]*(1-.10*MU[k]**2), hf*MU[k]-1, L+'Hand', 'mao'))
        pula = (19, 0) if len(pal) in (2, 3) else (); liga(pal[-1], an, 0, pula); pal.append(an)
    fim = pal[-1]; T_ = [fim[1+c] for c in range(9)]; B_ = [fim[(19-c) % 20] for c in range(9)]
    M_ = {0: fim[0], 8: fim[10]}
    for c in (2, 4, 6): a, b = BV[T_[c]], BV[B_[c]]; M_[c] = pv((a[0]+b[0])/2-X(2), (a[1]+b[1])/2, (a[2]+b[2])/2, L+'Hand', 'mao')
    def dedo(nome, laco, base, d, a, comp, r0, r1, achata):
        b = np.cross(d, a); b = b if b[1] < 0 else -b; ant = laco; js = (0., .46, .75); base = np.array(base, float)
        for j, n_ in zip(js, ('Proximal', 'Intermediate', 'Distal')): JUNTAS[L+nome+n_] = tuple(base+d*comp*j)
        for t in (.10,.26,.39,.46,.53,.67,.75,.82,.93,.985):
            r = (r0+(r1-r0)*t)*(1.05 if .4 < t < .52 or .7 < t < .8 else 1)*(1 if t < .9 else .84 if t < .95 else .5); an = []
            for k in range(8):
                an_ = math.pi*k/4; p = base+d*comp*t+a*r*math.cos(an_)+b*r*achata*math.sin(an_)
                an.append(pv(*p, L+nome+('Proximal' if t < .46 else 'Intermediate' if t < .75 else 'Distal'), 'dedo'))
            liga(ant, an); ant = an
        tampa(ant, base+d*comp, L+nome+'Distal', 'dedo')
    for i, (nome, comp, r0, r1, gr) in enumerate(DEDOS):
        c = 2*i; lc = [M_[c], T_[c], T_[c+1], T_[c+2], M_[c+2], B_[c+2], B_[c+1], B_[c]]; ct = np.mean([BV[q] for q in lc], 0); g = math.radians(gr)
        d = np.array([X(math.cos(g)), .035, math.sin(g)]); d /= np.linalg.norm(d); a = np.array([-X(math.sin(g)), 0, math.cos(g)]); dedo(nome, lc, ct, d, a, comp, r0, r1, .94)
    p1, p2, p3 = pal[2-1], pal[2], pal[3]; lc = [p3[0], p3[1], p2[1], p1[1], p1[0], p1[19], p2[19], p3[19]]; ct = np.mean([BV[q] for q in lc], 0)
    d = np.array([X(.66), .20, .72]); d /= np.linalg.norm(d); a = np.array([X(1.), 0, 0]); a -= d*(a@d); a /= np.linalg.norm(a); dedo('Thumb', lc, ct-d*4, d, a, 63, 10.5, 6., .92)
    JUNTAS.update({L+'Shoulder': (X(28), 326, -6), L+'UpperArm': (X(128), 344, -2), L+'LowerArm': (X(335), 344, -2), L+'Hand': (X(525), 344, -2)})
# ---------- perna e pe
PE_ = [(792,9,146,82,-66),(822,14,145.5,79,-61),(858,21,141,74,-56),(895,28,135,68,-51),(930,35,130,61,-46),(962,41,126,55,-42),(988,45,125,51,-40),(1010,47,126,48,-40),(1032,50,129,45,-43),(1056,55,133,41,-48),
       (1085,61,140,37,-54),(1118,64,148,35,-59),(1155,66,151,33,-59),(1195,72,150,30,-54),(1235,80,146,26,-47),(1275,86,141,23,-42),(1315,92,138,20,-37),(1350,94,136,19,-34),(1385,92,139,20,-34)]
PONTA = [((24,1412),(-35,1418),25),((32,1432),(-43,1446),28),((44,1447),(-47,1474),30),((60,1459),(-40,1497),32),((78,1469),(8,1502),35),((95,1477),(60,1503),39),((110,1484),(95,1503),39),((123,1490),(119,1502),31),((129,1495),(128,1500),17)]
gancho = []
def virilha():
    return [pv(0, 758+15*math.sin(math.pi*j/8), -74+152*j/8, 'hips', 'tronco') for j in range(1, 8)]
VIR = virilha(); ult = len(TR_)-1
ANEL_COXA = {}          # primeiro anel da coxa: a barra do short se prende nele
def perna(sd):
    L = 'left' if sd > 0 else 'right'; ant = [tr[ult, c if sd > 0 else (NC-c) % NC] for c in range(17)]+VIR; ang = [math.radians(90+(k-8)*15) for k in range(24)]
    for y, xi, xo, f, b in PE_:
        an = []; cx, w = (xi+xo)/2, (xo-xi)/2; cf, h = (f+b)/2, (f-b)/2
        for t in ang: yy = y+(8*-math.sin(t) if y < 800 else 0); an.append(pv(sd*(cx+w*math.sin(t)), yy, cf+h*math.cos(t), L+('UpperLeg' if y < 1010 else 'LowerLeg'), 'perna'))
        liga(ant, an, 4 if y < 1060 else 0); ant = an; ANEL_COXA.setdefault(sd, an)
    for (f1, y1), (f0, y0), w in PONTA:
        an = []
        for t in ang:
            c_ = pot(math.cos(t), .9); f = (f1+f0)/2+(f1-f0)/2*c_; an.append(pv(sd*(117+w*pot(math.sin(t), .9)), min(1502, (y1+y0)/2+(y1-y0)/2*c_), f, L+('Toes' if f1 > 90 else 'Foot'), 'pe'))
        liga(ant, an); ant = an
    tampa(ant, (sd*117, 1498, 131), L+'Toes', 'pe')
    JUNTAS.update({L+'UpperLeg': (sd*76, 748, 0), L+'LowerLeg': (sd*87, 1010, 3), L+'Foot': (sd*116, 1412, -8), L+'Toes': (sd*117, 1488, 88)})
for sd in (1, -1): braco(sd); perna(sd)
JUNTAS.update(hips=(0, 690, 0), spine=(0, 596, 8), chest=(0, 505, 14), neck=(0, 302, -6), head=(0, 244, -8))
# ---------- alisa a malha onde as partes se encontram e difunde os pesos
us_ = sorted({i for f in BF for i in f}); nx_ = {i: n for n, i in enumerate(us_)}; BF = [tuple(nx_[i] for i in f) for f in BF]; BV, BB, BG = ([l[i] for i in us_] for l in (BV, BB, BG)); ANEL_COXA = {s: [nx_[i] for i in a] for s, a in ANEL_COXA.items()}      # tira pontos sem face (miolo do furo do polegar)
BV = np.array([molda(p) for p in BV], float); nv = len(BV); JUNTAS = {k: tuple(molda(p)) for k, p in JUNTAS.items()}; viz = [set() for _ in range(nv)]
for f in BF:
    for i in range(len(f)): a, b = f[i], f[(i+1) % len(f)]; viz[a].add(b); viz[b].add(a)
ia = np.concatenate([[i]*len(v) for i, v in enumerate(viz)]); ib = np.concatenate([sorted(v) for v in viz]).astype(int); gr_ = np.bincount(ia, minlength=nv)
def media(v): o = np.zeros_like(v); np.add.at(o, ia, v[ib]); return o/gr_[:, None]
reg = np.array(BG); junta_ = ((reg == 'tronco') & ((BV[:, 1] < 420) | (BV[:, 1] > 730))) | ((reg == 'braco') & (np.abs(BV[:, 0]) < 150)) | ((reg == 'perna') & (BV[:, 1] < 830)) | (reg == 'mao')
forca = np.where(reg == 'mao', .25, .5)*junta_*np.where(BV[:, 1] > 700, np.clip((95-np.abs(BV[:, 0]))/50, 0, 1), 1)
for _ in range(3): BV += (media(BV)-BV)*forca[:, None]
NOSSO = sorted(set(BB)|set(JUNTAS)); PW = np.zeros((nv, len(NOSSO))); PW[np.arange(nv), [NOSSO.index(b) for b in BB]] = 1
for it in range(7):
    fr = np.where(reg == 'pescoco', 0, np.where(reg == 'dedo', .45 if it < 2 else 0, np.where(reg == 'mao', .5 if it < 3 else 0, .6)))
    PW += (media(PW)-PW)*fr[:, None]
for i in np.where((reg == 'perna') & (BV[:, 1] < 860))[0]:        # a coxa ja gira quase inteira na boca do short, senao o tecido se solta dela ao sentar
    j = NOSSO.index(('left' if BV[i, 0] > 0 else 'right')+'UpperLeg'); q = .85*min(1, max(0, (860-BV[i, 1])/50))*min(1, abs(BV[i, 0])/25); PW[i] *= 1-q; PW[i, j] += q
MALHA, BAIXO = tom2('Malha', '85878F', '666870'), tom2('Malha_Baixo', '6C6E77', '52545C')
corpo = mkobj('Corpo', [CP(*p) for p in BV], BF, [PELE, LINHA, MALHA, LINHA, BAIXO, LINHA], False)
for p, m in zip(corpo.data.polygons, BM): p.material_index = m
bm = bmesh.new(); bm.from_mesh(corpo.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
if bm.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
abertas = sum(e.is_boundary for e in bm.edges); ruins = sum(not e.is_manifold and not e.is_boundary for e in bm.edges); bm.to_mesh(corpo.data); bm.free()
assert abertas == NC and not ruins, ('malha do corpo', abertas, ruins)        # so a boca do pescoco fica aberta
for j, n_ in enumerate(NOSSO):
    q = np.where(PW[:, j] > .004)[0]
    if len(q):
        g_v = corpo.vertex_groups.new(name=n_); [g_v.add([int(i)], float(PW[i, j]), 'REPLACE') for i in q]
assert set(BB) <= set(JUNTAS), set(BB)-set(JUNTAS)
ESQUELETO = {k: CP(*v) for k, v in JUNTAS.items()}; objs.append(corpo)
print('CORPO', nv, 'pontos', sum(len(f)-2 for f in BF), 'triangulos', len(ESQUELETO), 'ossos')
