# cabelo da mulher nova pela ficha: a franja vem do cabelo da Kaela; a massa de tras, o coral de dentro, as mechas soltas dos lados e as duas trancas sao feitos aqui
cores(**{k: v for k, v in dict(cabelo='7C2540', cabelo2='601B31', mecha='FF9678').items() if k not in PAL}); D.remove(D['Cabelo_Menta'])
pr_ = pos(D['Presilha']).mean(0)*[1.07, 1.05, 1.03]+([.02, -.07, -.30] if CHAPEU else [0, 0, 0]); D.remove(D['Presilha']); abre('Touca_Fantasia')
if not CAPUZ: pino(pr_+[.02, -.03, 0], .15, .05, (.75, -.62, .25), 'mecha', None, 8, .04)
else:                           # sob o capuz so aparece o coral ao lado do rosto
    for sg in (1, -1):
        L_ = [livre_([(sg*x, y, z) for x, y in ((xm+.10, ym+.10), (xm-.02, ym-.05), (xm-.20, ym+.12))], None) for z, xm, ym in ((.55, .93, -.28), (-.05, 1.00, -.30), (-.55, .96, -.36), (-.98, .78, -.42))]
        malha(L_, 'mecha', volta=False, dentro_=np.array([0, 3., 0]), tom=lambda b, k: k)
if not CAPUZ:
    # ---------- massa: aneis da coroa ate a base, abertos na frente (graus: 0 = nuca, +-108 = beira do rosto)
    abre('Touca_Fantasia'); GM = [-108, -92, -72, -50, -39, -18, 0, 18, 39, 50, 72, 92, 108]
    AM = [(1.46, .64, .80, 0, 1), (1.12, 1.05, 1.16, 0, 1), (.62, 1.27, 1.36, .04, .95), (.06, 1.40, 1.38, .32, .85), (-.42, 1.52, 1.28, .34, .68), (-.84, 1.44, 1.12, .12, .46), (-1.24, 1.02, .90, .02, .30)]       # (z, meia largura, fundo, recuo da beira atras da orelha, quanto as mechas da nuca se juntam)
    def beira(a, z, w, b, rc, jt, k=0): a = a*(jt+(1-jt)*sm((abs(a)-36)/50)); s, c = math.sin(math.radians(a)), math.cos(math.radians(a)); r = 1+(.035 if k % 2 else -.02)*min(1, (1.5-z)*1.5); return np.array([w*pot_(s, .85)*r, .12+(b-.12)*pot_(c, .85 if c > 0 else 1)*r+rc*sm((abs(a)-70)/30), z-.10*max(0, c)*(z < -.6)])
    def sob(p, zm=.70):            # sob o chapeu a massa cabe na copa
        c, r = np.array([0, .05, .35]), np.array([1.28, 1.28, 1.02]); n = np.linalg.norm((p-c)/r); return c+(p-c)/n*.99 if CHAPEU and p[2] > zm and n > 1 else p
    an = [livre_([sob(beira(a, *q, k)) for k, a in enumerate(GM)], None) for q in AM]; do = np.array([0, .1, .2])
    malha([livre_([(.10, .22, 1.62)], None)]+an, 'cabelo', volta=False, dentro_=do, tom=lambda b, k: 1 if k in (3, 8) and b > 0 else 0)
    # ---------- coral: pano entre a beira da massa e a nuca, visto de frente ao lado do rosto
    for sg in (1, -1):
        k0 = -1 if sg == 1 else 0; L_ = []
        for i, (z, xm, ym, xi, yi) in enumerate(((.62, .90, .10, .80, .22), (.06, .98, .16, .80, .24), (-.42, 1.02, .06, .66, .22), (-.84, .84, -.10, .42, .14), (-1.24, .74, -.10, .30, .10))):
            L_.append([ponto(A_['V'][an[i+2][k0]])]+livre_([(sg*(xm+.27), ym+.02, z), (sg*xm, ym, z), (sg*xi, yi, z)], None))
        malha(L_, lambda b, k: 'cabelo2' if k == 0 else 'mecha', volta=False, dentro_=np.array([0, 3., 0]), tom=lambda b, k: 0 if k == 1 else 1)
    # ---------- mechas soltas dos lados: ossos proprios no lugar das mechas que sairam
    CH = json.loads(D['Controles']['CADEIAS']); LV = [i for i in sorted(SOMEM['Cabelo_Marinho']) if not CH[i]['nome'].startswith(('franja', 'topo')) and CH[i]['nome'] not in ('painel_esq', 'tempora_esq', 'lado0_esq', 'costeleta_esq', 'costeleta_dir')]; MV = []
    abre('Cabelo_Rubi')
    for n_, (pt, lg) in enumerate((
            ([(.96, .06, 1.00), (1.26, .10, .60), (1.50, .14, .16), (1.62, .12, -.22), (1.50, .06, -.52)], (.15, .20, .18, .11, 0)),
            ([(1.18, .16, .40), (1.46, .16, -.04), (1.60, .08, -.48), (1.46, -.06, -.92), (1.10, -.20, -1.26)], (.15, .21, .22, .17, 0)),
            ([(1.06, .55, .80), (1.36, .62, .30), (1.56, .60, -.20), (1.62, .55, -.66), (1.76, .48, -.92)], (.16, .22, .21, .14, 0)))[:3 if LOOK == 'jardineira' else 2]):          # fantasia: dois pares de mechas, para caber no limite
        for sg in (1, -1):
            m_ = LV.pop(0); q = np.array(pt)*[sg, 1, 1]; T = np.gradient(q, axis=0); L_ = []
            for p, t, w in zip(q, T, lg):
                t = t/np.linalg.norm(t); f_ = np.array([0, -1., 0]) if n_ < 2 else np.array([sg*.5, .85, 0]); s_ = np.cross(t, f_); s_ /= np.linalg.norm(s_); o_ = np.cross(s_, t)
                L_.append(livre_([p-s_*w, p+o_*w*.45, p+s_*w, p-o_*w*.45] if w else [p], None))
            malha(L_, 'cabelo', tom=lambda b, k: 1 if k in (2, 3) else 0); MV += [(A_['V'][i], m_, j/(len(L_)-1)) for j, a in enumerate(L_) for i in a]
            CH[m_]['pontos'] = [[float(np.interp(u, np.linspace(0, 1, len(q)), q[:, c])) for c in range(3)] for u in (.40, .62, .82, 1.)]
    D['Controles']['CADEIAS'] = json.dumps(CH)
    def fecha_cabelo():             # depois de fecha(): cada ponto recebe a mecha e a distancia ate a raiz
        m = D['Cabelo_Rubi'].data; r = [min(MV, key=lambda q: np.sum((q[0]-np.array(v.co[:]))**2)) for v in m.vertices]
        m.attributes.new('ao_longo', 'FLOAT', 'POINT').data.foreach_set('value', [q[2] for q in r]); m.attributes.new('mecha', 'INT', 'POINT').data.foreach_set('value', [q[1] for q in r])
# ---------- trancas: gomos cruzados que alternam o lado, elastico e pincel, deitados sobre o peito
abre('Roupa'); TQ = BVn[np.isin(REG, ('tronco',))]
def peito(x, y): m = (np.abs(np.abs(TQ[:, 0])-x) < 26) & (np.abs(TQ[:, 1]-y) < 20); return TQ[m, 2].max() if m.any() else 0
YT = [232, 262, 292, 322, 352, 382, 412, 470, 540]; XT = [70, 80, 92, 102, 108, 111, 112, 114, 108] if CAPUZ else [92, 97, 102, 106, 109, 111, 112, 114, 108]; FT = [62, 78, 92]+[0]*6 if CAPUZ else [6, 30, 56]+[0]*6; SOBRE = globals().get('SOBRE', [])       # SOBRE: (y, f) da gola que a tranca precisa contornar
for i in range(3, 9): FT[i] = max(peito(XT[i], YT[i])+40, FT[i-1]-6 if i > 3 else 72)
if SOBRE: FT = [max(f, float(np.interp(y, [q[0] for q in SOBRE], [q[1] for q in SOBRE]))) for y, f in zip(YT, FT)]; FT = [max(f, FT[i-1]-8) if i > 3 else f for i, f in enumerate(FT)]
for l, sg in ((0, 1), (1, -1)):
    nome = 'cauda_tranca_'+'ed'[l]; cam = np.array([(sg*x*K_, -f*K_, pz(y)) for x, y, f in zip(XT, YT, FT)]); em = lambda y: np.array([np.interp(y, YT, cam[:, c]) for c in range(3)]); u_ = lambda y: (y-YT[0])/(YT[-1]-YT[0])
    CADEIA.append(dict(nome=nome, pai='head', pontos=[em(y).tolist() for y in np.linspace(YT[0], YT[-1], 4)])); NB.extend(f'roupa_{nome}_{k}' for k in range(4)); alarga()
    for i in range(6):
        y = 243+29*i; s = sg*(1 if i % 2 == 0 else -1); r = 32-1.6*i; t = em(y+12)-em(y-12); t /= np.linalg.norm(t); fr = np.cross([1., 0, 0], t); fr *= -np.sign(fr[1]); fr /= np.linalg.norm(fr); lado = np.array([1., 0, 0]); ce = em(y)+lado*s*12*K_; ei = t*.80-lado*s*.60; ei /= np.linalg.norm(ei); tr = np.cross(ei, fr); w = elo(nome, 'head', u_(y))
        an_ = [livre_([ce+ei*h*K_+tr*math.cos(a)*q*K_+fr*math.sin(a)*q*.74*K_+lado*s*cv*K_ for a in [math.pi/3*j for j in range(6)]] if q else [ce+ei*h*K_+lado*s*cv*K_], w) for h, q, cv in ((-31, 0, -5), (-14, r*.84, 0), (8, r*.92, 3), (44, 0, -8))]
        malha(an_, 'cabelo', tom=lambda b, k: 1 if b == 2 and k in (2, 3) else 0)
    malha([livre_([em(y)+np.array([math.sin(a)*24, math.cos(a)*10, 0])*K_ for a in (0, 2.1, 4.2)], elo(nome, 'head', u_(y))) for y in (250, 330, 404)], 'cabelo2', tom=0)       # miolo escuro entre os gomos
    an_ = []
    for y, r in ((410, 16), (426, 16), (430, 18), (462, 33), (502, 26), (540, 0)):
        p = em(y); an_.append(livre_([p+np.array([math.cos(a)*r, -math.sin(a)*r*.8, 0])*K_ for a in [2*math.pi*(k+.25)/5 for k in range(5)]] if r else [p+[-sg*8*K_, 0, 0]], elo(nome, 'head', min(1, u_(y)))))
    malha(an_, lambda b, k: 'mecha' if b == 0 else 'cabelo2' if b == 1 else 'cabelo', tom=lambda b, k: 1 if b and k in (3,) else 0)
D['Controles']['ESQUELETO'] = json.dumps({k: [float(x) for x in g['CP'](*v)] for k, v in g['JUNTAS'].items()})
