# oficina das fantasias low poly. Executada por leve/montar.py depois do corpo: cada peca e desenhada em poucos aneis em volta do corpo da personagem
# (medidas em px do corpo da Kaela; 'molda' leva para o corpo de cada um) ou, na cabeca, nas coordenadas do rosto. Pesos vem do corpo sob a peca.
K_ = .011; BVn = np.array(g['BV'], float); C3 = np.array([g['CP'](*p) for p in BVn]); PWn = np.array(g['PW']); NX = g['nx_']; REG = np.array(g['BG']); NB = list(g['NOSSO']); CADEIA = []; pz = lambda y: -1.05-(y-254)*K_
TY = [286,299,309,321,336,352,368,384,400,418,438,458,482,508,534,560,586,612,640,668,696,724,754]; XB = [110,128,142,158,178,205,235,265,290,308,322,335,348,362,382,408,438,470,500,525]
YP = [757]+[q[0] for q in g['PE_']]
ix_ = lambda i: NX.get(i, -1); RT = [[ix_(g['tr'][r, c]) if (r, c) in g['tr'] else -1 for c in range(32)] for r in range(23)]
RB = [[[ix_(i) for i in LG[l*102][0]]]+[[ix_(i) for i in LG[l*102+k][1]] for k in range(19)] for l in range(2)]; RP = [[[ix_(i) for i in LG[l*102+74][0]]]+[[ix_(i) for i in C[1]] for C in LG[l*102+74:l*102+102]] for l in range(2)]
_kds = {}
def perto(p, onde='corpo'):     # peso do ponto do corpo mais proximo; onde: corpo, tronco, perna0, perna1, braco0, braco1
    if onde not in _kds:
        s = BVn[:, 0] > 0; m = {'corpo': np.isin(REG, ('tronco', 'pescoco', 'braco', 'perna', 'pe')), 'tronco': np.isin(REG, ('tronco', 'pescoco'))}.get(onde)
        if m is None: m = np.isin(REG, ('perna', 'pe') if onde[:5] == 'perna' else ('braco', 'mao')) & (s if onde[-1] == '0' else ~s)
        q = np.where(m)[0]; kd_ = KDTree(len(q)); [kd_.insert(Vector(C3[i]), int(i)) for i in q]; kd_.balance(); _kds[onde] = kd_
    r = _kds[onde].find_n(Vector(p), 3); w = np.array([1/(d+1e-3) for _, _, d in r]); return sum(PWn[i]*x for (_, i, _), x in zip(r, w))/w.sum()
def osso(**k): w = np.zeros(len(NB)); [w.__setitem__(NB.index(n), v) for n, v in k.items()]; return w

# ---------- acumulador: um conjunto de pontos e faces por objeto
OBJ_ = {}; A_ = None
def abre(nome): global A_; A_ = OBJ_.setdefault(nome, dict(V=[], W=[], F=[], C=[]))
def ponto(p, w=None): A_['V'].append(np.array(p, float)); A_['W'].append(w); return len(A_['V'])-1
def face(f, cor, fora_=None, tom=None, painel=None):        # fora_: ponto de dentro (array de 3) ou ('v', direcao)
    if None in f: return
    P_ = [A_['V'][i] for i in f]; k = [i for i in range(len(f)) if np.linalg.norm(P_[i]-P_[i-1]) > 1e-4]; f = [f[i] for i in k]; P_ = [P_[i] for i in k]
    if len(f) < 3: return
    n = sum(np.cross(P_[i]-P_[0], P_[i+1]-P_[0]) for i in range(1, len(f)-1))
    if fora_ is not None and n@(np.array(fora_[1]) if isinstance(fora_, tuple) else np.mean(P_, 0)-fora_) < 0: f = f[::-1]
    A_['F'].append(f); A_['C'].append((cor, tom, painel))
def anel(parte, t, cols, d=0., desl=(0, 0, 0), esc=1.):      # anel sobre o corpo: parte = 'tronco', 'braco0', 'perna1'...; d px para fora
    R, T, e = (RT, TY, 2) if parte == 'tronco' else (RB[int(parte[-1])], XB, 0) if parte[:5] == 'braco' else (RP[int(parte[-1])], YP, 2)
    u = float(np.interp(t, T, range(len(T)))); a = min(int(u), len(T)-2); u -= a; val = lambda c: R[a][c] >= 0 and (u == 0 or R[a+1][c] >= 0); m = lambda c: C3[R[a][c]]*(1-u)+(C3[R[a+1][c]]*u if u else 0)
    todos = [m(c) for c in range(len(R[a])) if val(c)]; ct = (np.min(todos, 0)+np.max(todos, 0))/2; o = []
    for n, c in enumerate(cols):
        if not val(c): o.append(None); continue
        p = m(c); r = p-ct; r[e] = 0; L_ = np.linalg.norm(r); dd = d(c) if callable(d) else d; o.append(ponto(ct+(p-ct)*esc+r/max(1e-6, L_)*dd*K_+np.array([desl[0], -desl[2], -desl[1]])*K_, PWn[R[a][c]]*(1-u)+(PWn[R[a+1][c]]*u if u else 0)))
    return o
def livre_(ps, w='corpo'): return [ponto(p, w if isinstance(w, np.ndarray) else None if w is None else w(np.array(p)) if callable(w) else perto(p, w)) for p in ps]
def malha(aneis, cor, volta=True, painel=None, vira=False, dentro_=None, tom=None, tri=False):      # tri: corta os quadrados sempre na mesma diagonal (panos de dois lados)
    ini = len(A_['F'])
    try: return malha_(aneis, cor, volta, painel, vira, dentro_, tom, tri)
    finally:                    # o tom vale para a coluna inteira (faixa de cima a baixo), nao face a face: sem isso o tubo fica xadrez
        if tom is None and volta and len(aneis) > 2 and min(map(len, aneis)) > 1 and all(i is not None for a in aneis for i in a):
            n = len(aneis[0]); fs = A_['F'][ini:]; nr = np.array([nor_([A_['V'][i] for i in f]) for f in fs])
            if len(fs) == n*(len(aneis)-1):
                for k in range(n):
                    md = nr[k::n].mean(0); md = md/max(1e-9, np.linalg.norm(md)); b_ = 1 if abs(md[0]) > .80 and md[2] < .5 or md[2] < -.4 else 0
                    for q in range(k, len(fs), n): c = A_['C'][ini+q]; A_['C'][ini+q] = (c[0], min(2, b_+(nr[q][2] < -.58)), c[2])
def nor_(P_): n = sum(np.cross(P_[i]-P_[0], P_[i+1]-P_[0]) for i in range(1, len(P_)-1)); return n/max(1e-12, np.linalg.norm(n))
def malha_(aneis, cor, volta, painel, vira, dentro_, tom, tri):
    for b, (A, B) in enumerate(zip(aneis, aneis[1:])):
        n = max(len(A), len(B)); ref = dentro_ if dentro_ is not None else np.mean([A_['V'][i] for i in A+B if i is not None], 0)
        for k in range(n if volta else n-1):
            l = (k+1) % n; f = [A[0], B[l], B[k]] if len(A) == 1 else [A[k], A[l], B[0]] if len(B) == 1 else [A[k], A[l], B[l], B[k]]; c = cor(b, k) if callable(cor) else cor[b] if isinstance(cor, (list, tuple)) else cor
            if c is None: continue
            for f in ([f[:3], [f[0], f[2], f[3]]] if tri and len(f) == 4 else [f]):
                q = len(A_['F']); face(f, c, ref, tom(b, k) if callable(tom) else tom, painel)
                if vira and len(A_['F']) > q: A_['F'][-1] = A_['F'][-1][::-1]
def copia(ids, desl=(0, 0, 0)): return [None if i is None else ponto(A_['V'][i]+np.array(desl), A_['W'][i]) for i in ids]
def folha(base, ponta, larg, normal, cor, w='corpo', pos=.42, alto=.25, verso=None, raiz=0.):       # folha, petala ou pena: quatro faces com a nervura levantada
    base, ponta, nv = np.array(base, float), np.array(ponta, float), np.array(normal, float); d = ponta-base; s = np.cross(d, nv); s /= np.linalg.norm(s); nv = np.cross(s, d); nv /= np.linalg.norm(nv); m = base+d*pos
    b, l, r, c, p = livre_([base, m-s*larg, m+s*larg, m+nv*larg*alto, ponta], w)
    if raiz:                    # base larga: a petala nasce encostada na vizinha
        e, d_ = livre_([base-s*larg*raiz, base+s*larg*raiz], w); face([e, l, c, b], cor, ('v', nv), 0); face([b, c, r, d_], cor, ('v', nv), 1); face([l, p, c], cor, ('v', nv), 0); face([c, p, r], cor, ('v', nv), 1)
        if verso: q = copia([e, l, p, r, d_], -nv*.02); face(q, verso, ('v', -nv), 1)
        return
    for f, t in (([b, l, c], 0), ([b, c, r], 1), ([l, p, c], 0), ([c, p, r], 1)): face(f, cor, ('v', nv), t)
    if verso: q = copia([b, l, p, r], -nv*.02); face(q, verso, ('v', -nv), 1)
def pino(centro, raio, alt, dir_, cor, w, n=4, baixo=0.):    # dente, espinho, gota: piramide (dupla se baixo > 0)
    ct, dr = np.array(centro, float), np.array(dir_, float); dr /= np.linalg.norm(dr); e = np.cross(dr, [0, 0, 1.] if abs(dr[2]) < .9 else [0, 1., 0]); e /= np.linalg.norm(e); h = np.cross(dr, e); ra = raio if isinstance(raio, tuple) else (raio, raio)
    an = livre_([ct+(e*math.cos(2*math.pi*k/n)*ra[0]+h*math.sin(2*math.pi*k/n)*ra[1]) for k in range(n)], w); malha([an, livre_([ct+dr*alt], w)], cor, dentro_=ct-dr*.01)
    if baixo: malha([an, livre_([ct-dr*baixo], w)], cor, dentro_=ct+dr*.01)
def toro(cy, cf, rx, rfr, rtr, tv, th, seg, lados, cor, incl=0., w=None, tom=None):      # seg: quantidade ou lista de angulos (graus)
    seg = [360*(k+.5)/seg for k in range(seg)] if isinstance(seg, int) else seg
         # cachecol, boia: px do corpo
    an = []
    for a in map(math.radians, seg):
        s, c = math.sin(a), math.cos(a); R_ = rfr if c > 0 else rtr; an.append(livre_([((rx+th*math.cos(b))*s*K_, -(cf+(R_+th*math.cos(b))*c)*K_, pz(cy+incl*c-tv*math.sin(b))) for b in [2*math.pi*(j+.5)/lados for j in range(lados)]], w))
    malha(an+[an[0]], cor, tom=tom)
def bota(l, perfil, cores, sola, painel=None, n=8, larg=1.):   # perfil: (altura px, meia largura, atras, frente) em fracoes do pe; os aneis sobem do chao
    pe_ = C3[[i for r in RP[l][20:] for i in r if i >= 0]]; zg, yf, yb = C3[:, 2].min(), pe_[:, 1].min(), pe_[:, 1].max(); cx = (pe_[:, 0].min()+pe_[:, 0].max())/2; hw = np.ptp(pe_[:, 0])/2*larg; an = []
    tz = C3[[i for i in RP[l][17] if i >= 0]].mean(0); ch = lambda h: min(1, max(0, h-60)/90)
    for h, w_, a, b in perfil:
        ya, yb_ = yb+(yf-yb)*a, yb+(yf-yb)*b
        if GRANDE and h > 100:  # cano: nunca mais apertado que a perna
            c_, l_, f_, t_ = PB(l, 254-(zg+h*K_+1.05)/K_); g_ = ((14 if MENINO else 7)+max(0, w_-1.05)*45)*K_; w_ = max(w_, (l_+g_+abs(c_-cx-(tz[0]-cx)*ch(h)))/hw); ya, yb_ = max(ya, t_+g_), min(yb_, f_-g_)
        an.append(livre_([((cx+(tz[0]-cx)*ch(h))+hw*w_*pot_(math.sin(t), .8), (ya+yb_)/2+(yb_-ya)/2*pot_(math.cos(t), .85), zg+h*K_) for t in [2*math.pi*(k+.5)/n for k in range(n)]], f'perna{l}'))
    malha(an, cores, painel=painel); face(an[0], sola, ('v', (0, 0, -1))); return an
pot_ = lambda v, e: math.copysign(abs(v)**e, v)
def cauda(nome, pts, raios, lados, cor, pai='hips', achata=1., tom=None):   # pts em px (x, y, f); vira uma cadeia de ossos com mola
    q = np.array([(x*K_, -f*K_, pz(y)) for x, y, f in pts]); j = np.linspace(0, len(pts)-1, 4); cp = [[float(np.interp(t, range(len(pts)), q[:, a])) for a in range(3)] for t in j]; CADEIA.append(dict(nome=nome, pai=pai, pontos=cp)); NB.extend(f'roupa_{nome}_{k}' for k in range(4)); alarga(); an = []
    for i, (p, r) in enumerate(zip(q, raios)):
        d = q[min(i+1, len(q)-1)]-q[max(i-1, 0)]; d /= np.linalg.norm(d); e = np.array([1., 0, 0]); h = np.cross(d, e); w = elo(nome, pai, i/(len(pts)-1)); an.append(livre_([p+(e*math.cos(2*math.pi*k/lados)+h*math.sin(2*math.pi*k/lados)*achata)*r*K_ for k in range(lados)] if r else [p], w))
    malha(an, cor, tom=tom); return q, an
def alarga():
    for o in OBJ_.values(): o['W'] = [None if w is None else np.r_[w, np.zeros(len(NB)-len(w))] for w in o['W']]
    global PWn; PWn = np.c_[PWn, np.zeros((len(PWn), len(NB)-PWn.shape[1]))]
def elo(nome, pai, u):          # peso ao longo da cadeia (u de 0 a 1): a base fica presa no pai
    x = u*3; w = np.zeros(len(NB)); b = min(2, int(x)); f = x-b if x < 3 else 1.; pr = lambda k: NB.index(pai if k < 0 else f'roupa_{nome}_{k}'); t = min(1, f*2); w[pr(b-1)] += 1-t if b or u < .02 else 0; w[pr(b)] += t if b or u < .02 else 1; return w/w.sum()

def forra(aneis, cor, dentro_, volta=True, d=.02):      # lado de dentro de uma peca aberta
    c = np.array(dentro_, float); q = []
    for a in aneis: q.append([None if i is None else ponto(A_['V'][i]+(c-A_['V'][i])*[1, 1, 0]/max(1e-6, np.linalg.norm(((c-A_['V'][i])*[1, 1, 0])))*d, A_['W'][i]) for i in a])
    malha(q, cor, volta=volta, dentro_=c, vira=True, tom=1, tri=True)
def medida(t): i = [k for k in RT[int(np.argmin(np.abs(np.array(TY)-t)))] if k >= 0]; q = BVn[i]; return q[:, 1].mean(), np.abs(q[:, 0]).max(), q[:, 2].max(), q[:, 2].min()        # y, meia largura, frente e costas (px) do tronco dela/dele
pc_ = lambda x, y, f: np.array([x*K_, -f*K_, pz(y)])
_md = np.array([medida(t) for t in TY], float); MD = lambda t: tuple(float(np.interp(t, TY, _md[:, k])) for k in range(4))      # o mesmo ponto do tronco (t, na regua da Kaela) em cada corpo: y, meia largura, frente, costas
HREF = {'kaela': [34,42,61,85,110,104,103,101,109,105,104,97,91,85,81,83,92,105,118,128,136,142,146], 'kael': [39,50,71,97,123,116,116,114,123,118,117,108,99,92,88,88,94,103,111,116,121,125,127]}
def XX(x, t, ref='kaela'): y, l, _, _ = MD(t) if t <= TY[-1] else (MD(TY[-1])[0]+t-TY[-1],)+MD(TY[-1])[1:]; y = t if PERS == ref else y+(min(0, t-TY[0])); return (x*K_*(1 if PERS == ref else l/float(np.interp(t, TY, HREF[ref]))), pz(y))      # desenho feito para o corpo ref, levado para este corpo
def vt(a, t, d, desce=0, e=.85): y, l, f, b = MD(t); s, c = math.sin(math.radians(a)), math.cos(math.radians(a)); return pc_((l+d)*pot_(s, e), y+desce, ((f if c > 0 else -b)+d)*pot_(c, e))       # ponto em volta do tronco, d px para fora (0 = frente)
def AB(t): q = [(lambda r: (abs(r[:, 0]).mean(), (r[:, 1].min()+r[:, 1].max())/2, (r[:, 2].min()+r[:, 2].max())/2, np.ptp(r[:, 1])/2))(BVn[[i for i in r_ if i >= 0]]) for r_ in RB[0]]; return tuple(float(np.interp(t, XB, [v[k] for v in q])) for k in range(4))      # braco: x, y do centro, f do centro, raio
def PB(l, y): q = [(lambda r: (-(r[:, 2].mean()+1.05)/K_+254, (r[:, 0].min()+r[:, 0].max())/2, np.ptp(r[:, 0])/2, r[:, 1].min(), r[:, 1].max()))(C3[[i for i in r_ if i >= 0]]) for r_ in RP[l][2:20]]; return tuple(float(np.interp(y, [v[0] for v in q], [v[k] for v in q])) for k in (1, 2, 3, 4))     # perna na altura y: centro, meia largura, frente e costas (medidas de cena)
GRANDE = PERS in ('bento', 'rubi'); DB = dict(bento=.72, rubi=.80).get(PERS, 1.); DP = .6 if GRANDE else 1.     # folga de manga e de calca: em braco e perna largos o mesmo volume pede menos
# ---------- pintura: paleta em tres tons e ate quatro paineis desenhados nas proprias medidas da peca (vista de frente)
PAL, PAINEL = {}, {}; TOM = (1., .87, .73); TX = 1024
rgb_ = lambda h: np.array([int(h[i:i+2], 16)/255 for i in (0, 2, 4)])
def cores(**k): b = 1+max([v[0] for v in PAL.values()]+[-1]); PAL.update({n: (i+b, h) for i, (n, h) in enumerate(k.items())}); assert max(v[0] for v in PAL.values()) < 16, 'a paleta tem 16 cores'
def painel(nome, area, fundo, itens, proj=None, vale=None): PAINEL[nome] = dict(i=len(PAINEL), area=area, fundo=fundo, itens=itens, proj=proj or (lambda p: (p[0], p[2])), vale=vale or (lambda n, p: n[1] < -.30))
def pinta():
    s = 2; im = np.zeros((TX*s, TX*s, 3))
    for i, h in PAL.values():
        for t in range(3): im[t*64*s:(t+1)*64*s, i*64*s:(i+1)*64*s] = rgb_(h)*TOM[t]
    for q in PAINEL.values():
        x0, y0 = (q['i'] % 2)*512, 192+(q['i']//2)*416; a, b, c, d = q['area']; H, W_ = 416*s, 512*s; yy, xx = np.mgrid[0:H, 0:W_]; X_ = a+(xx+.5)/W_*(b-a); Z_ = d-(yy+.5)/H*(d-c); im_ = np.empty((H, W_, 3)); im_[:] = rgb_(PAL[q['fundo']][1])
        for tipo, *a_ in q['itens']:
            if tipo == 'elipse': cx, cz, rx, rz, cor = a_; m = ((X_-cx)/rx)**2+((Z_-cz)/rz)**2 < 1
            elif tipo == 'linha':
                pts, esp, cor = a_; m = np.zeros((H, W_), bool)
                for (x1, z1), (x2, z2) in zip(pts, pts[1:]): L2 = (x2-x1)**2+(z2-z1)**2; u = np.clip(((X_-x1)*(x2-x1)+(Z_-z1)*(z2-z1))/L2, 0, 1); m |= (X_-x1-u*(x2-x1))**2+(Z_-z1-u*(z2-z1))**2 < (esp/2)**2
            else:
                pts, cor = a_; m = np.zeros((H, W_), bool)
                for (x1, z1), (x2, z2) in zip(pts, pts[1:]+pts[:1]):
                    if z1 != z2: m ^= ((z1 > Z_) != (z2 > Z_)) & (X_ < (x2-x1)*(Z_-z1)/(z2-z1)+x1)
            cor, t = cor if isinstance(cor, tuple) else (cor, 0); im_[m] = rgb_(PAL[cor][1])*TOM[t]
        im[y0*s:y0*s+H, x0*s:x0*s+W_] = im_
    im = im.reshape(TX, s, TX, s, 3).mean((1, 3)); a = np.ones((TX, TX, 4), 'f4'); a[:, :, :3] = im[::-1]; i_ = bpy.data.images.new('Fantasia', TX, TX); i_.pixels.foreach_set(a.ravel()); i_.update(); i_.pack(); return i_
def uv_de(P_, c):
    cor, tom, pn = c; n = nor_(P_); q = PAINEL.get(pn)
    if q and q['vale'](n, np.mean(P_, 0)):
        a, b, c_, d = q['area']; x0, y0 = (q['i'] % 2)*512, 192+(q['i']//2)*416; return [((x0+2+508*min(1, max(0, (x-a)/(b-a))))/TX, 1-(y0+2+412*min(1, max(0, (d-z)/(d-c_))))/TX) for x, z in map(q['proj'], P_)]
    t = tom if tom is not None else 2 if n[2] < -.55 else 1 if n[2] < .02 and abs(n[0]) > .62 else 0; return [((PAL[cor][0]*64+32)/TX, 1-(t*64+32)/TX)]*len(P_)
def fecha(escuro='CBC3D4', chaves=None):
    im = pinta(); mt_ = D['Roupa'].data.materials[0]; mt_['escuro'] = escuro
    for n in mt_.node_tree.nodes:
        if n.type == 'TEX_IMAGE': n.image = im
    for nome, o in OBJ_.items():
        so_, mo_ = np.zeros((len(o['V']), 3)), np.zeros(len(o['V']))         # ponto cujas faces apontam para lados opostos: cada face ganha o seu, senao a normal se anula
        for f in o['F']: n = nor_([o['V'][i] for i in f]); so_[f] += n; mo_[f] += 1
        rm = {i for i in range(len(mo_)) if mo_[i] and np.linalg.norm(so_[i]) < .12*mo_[i]}
        for f in o['F']:
            for k, i in enumerate(f):
                if i in rm: o['V'].append(o['V'][i]); o['W'].append(o['W'][i]); f[k] = len(o['V'])-1
        usa = sorted({i for f in o['F'] for i in f}); ix = {i: k for k, i in enumerate(usa)}; V_ = [o['V'][i] for i in usa]; m = bpy.data.meshes.new(nome+'_f'); m.from_pydata([tuple(map(float, p)) for p in V_], [], [tuple(ix[i] for i in f) for f in o['F']]); m.materials.append(mt_)
        assert len(m.polygons) == len(o['F']), (nome, len(m.polygons), len(o['F'])); [setattr(p, 'use_smooth', True) for p in m.polygons]; m.uv_layers.new().data.foreach_set('uv', np.array([c for f, k in zip(o['F'], o['C']) for c in uv_de([o['V'][i] for i in f], k)], 'f4').ravel())
        ob = D.get(nome) or bpy.data.objects.new(nome, m)
        if not ob.users_collection: bpy.context.scene.collection.objects.link(ob)
        ob.vertex_groups.clear(); ob.data = m
        if nome == 'Roupa':
            G = [ob.vertex_groups.new(name=n) for n in NB]
            for k, i in enumerate(usa):
                w = o['W'][i]; w = np.r_[w, np.zeros(len(NB)-len(w))]; [G[j].add([k], float(w[j]), 'REPLACE') for j in np.argsort(-w)[:4] if w[j] > .004]
        elif nome.startswith('Mascara'):
            ob.shape_key_add(name='Basis'); S_ = [solo(p)[2] for p in V_]
            for k, dk in DCAB.items(): ob.shape_key_add(name=k).data.foreach_set('co', np.array([p+sum(dk[i]*x for i, x in s) for p, s in zip(V_, S_)], 'f4').ravel())
        CONTA[nome] = sum(len(f)-2 for f in o['F'])
    ct = D['Controles']; ct['CADEIAS_ROUPA'] = json.dumps(CADEIA)
    if 'fecha_cabelo' in globals(): fecha_cabelo()

# ---------- rosto: pontos da pele original, para as mascaras acompanharem a boca e a mandibula
_kc = KDTree(len(CAB0)); [_kc.insert(Vector((p[0], p[1], p[2])), i) for i, p in enumerate(CAB0)]; _kc.balance()
def solo(p):
    r = _kc.find_n(Vector(p), 4); w = np.array([1/(d+.01)**2 for _, _, d in r]); w /= w.sum(); return sum(np.array(v[:])*x for (v, _, _), x in zip(r, w)), None, [(i, x) for (_, i, _), x in zip(r, w)]
def no_rosto(az, z, d):         # ponto sobre a pele no rumo az (graus, 0 = frente) e altura z, afastado d
    a = math.radians(az); q = CAB0[np.abs(CAB0[:, 2]-z) < .09]; an = np.arctan2(q[:, 0], -q[:, 1]); k = np.argsort(((an-a)*.9)**2+((q[:, 2]-z)*1.2)**2)[:6]; r = np.hypot(q[k, 0], q[k, 1]).max()+d; return np.array([math.sin(a)*r, -math.cos(a)*r, z])

# ---------- capuz: aneis da boca para a nuca; dentro, um forro escuro
def capuz(aneis, cor, forro, polo, painel_=None, cols=12, fundo=(.95, .30), tom=None):      # aneis: (meia largura, alto em cima, em baixo, centro z, y em cima, y no lado, y em baixo)
    abre('Touca_Fantasia'); an = []
    for w, hc, hb, cz, y0, y1, y2 in aneis:
        l = []
        for k in range(cols): a = 2*math.pi*k/cols; s, c = math.sin(a), math.cos(a); l.append((w*pot_(s, .9), y1+(y0-y1)*max(0, c)**1.3+(y2-y1)*max(0, -c)**1.3, cz+(hc if c > 0 else hb)*pot_(c, .9)))
        an.append(livre_(l, None))
    malha(an, cor, painel=painel_, dentro_=np.array([0, .3, .3]), tom=tom); malha([an[-1], livre_([polo], None)], cor[-1] if isinstance(cor, list) else cor, dentro_=np.array([0, .3, .3]))
    b = copia(an[0]); esc, yf = fundo; i_ = livre_([(A_['V'][i][0]*esc, yf, (A_['V'][i][2]-.2)*esc+.2) for i in b], None); malha([b, i_], forro, dentro_=np.array([0, .3, .3]), vira=True, tom=1); face(copia(i_), forro, ('v', (0, -1, 0)), 1); return an        # fundo fechado: sem ele se ve o cenario atraves do capuz
