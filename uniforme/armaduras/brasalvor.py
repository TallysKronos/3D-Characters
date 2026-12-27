"""Set Brasalvor (967), pelo concept refs/brasalvor_*.png: elmo aberto em cima com chifres e juba; couraca de costelas; calca com faixa, joia e abas; luvas de aneis; botas de casco.
Medidas tomadas da argila (1 px da argila = 1,115 px da prancha do masculino) e guardadas em relacao ao olho, ao pescoco e ao cinto, para servir nos tres corpos.
Regra das folgas: o que passa da cintura para baixo fica POR FORA da saia do casaco, entao a calca serve com o uniforme e com o peitoral."""
from forja import *
COR = dict(teal=('0E4A66', '08304A', '1F6D8C'), roxo=('653075', '451E57', '84479A'), ouro=('FBC72E', 'C8861C', 'FFE680'), creme=('FFEBC6', 'DDB28A', 'FFF8E6'), verm=('CB3240', '8C1E35', 'E8606A'), juba=('F1E5F2', 'B497C6', 'FFFFFF'), chif=('149BF5', '0C68C4', '5CCBFF'), noite=('10263A', '0A1826', '1C3C56'), brasa=('FF7A14', 'E04A0C', 'FFB650'), cris=('2AA6F0', '0F6CC8', '9BE6FF'))
class Pinta(Tinteiro):
    def __init__(s, M): super().__init__(COR); s.M = M
    def __call__(s, t, T): getattr(s, 'p_'+t)(T)
    def p_teal(s, T): s.mat(T, 'teal', -.22)
    def p_noite(s, T): s.mat(T, 'noite', 2.)
    def p_elmo(s, T): s.mat(T, 'teal', -.12, .95); T.tinta(COR['noite'][0], (.5-T.t)*T.ext[1])
    def p_gola(s, T): s.mat(T, 'teal', -.30); T.tinta(COR['noite'][0], (s.fg-T.t)*T.ext[1])
    def p_roxa(s, T): s.mat(T, 'roxo', -.05, .93)
    def p_ouro(s, T): s.mat(T, 'ouro', -.16, .95)
    def p_joelho(s, T): s.p_ouro(T); T.tinta(TINTA, abs(T.t-.485)*T.ext[1]-.9)
    def p_creme(s, T): s.mat(T, 'creme', -.18, .96)
    def p_verm(s, T): s.mat(T, 'verm', -.16, .95)
    def p_juba(s, T): s.mat(T, 'juba', .02)
    def p_chifre(s, T): s.mat(T, 'chif', -.18, .86); q = T.t*10; T.tinta('0A4E9C', abs(q-np.round(q))*T.ext[1]/10-.55, (T.t > .04)*(T.t < .93)*1.)
    def joia(s, T, c, cl):                               # quatro facetas: luz em cima, sombra embaixo
        b, so, br = COR[c]; k = np.floor(np.mod(T.s*4, 4)).astype(int); T.tinta(b, T.t*0-9); T.tinta(so, np.where(k == 1, -9., 9.)); T.tinta(cl, np.where(k == 3, -9., 9.)); T.tinta(br, np.where(k == 0, -9., 9.))
    def p_brasa(s, T): s.joia(T, 'brasa', 'FF9A35')
    def p_cristal(s, T): s.joia(T, 'cris', '55C4FB')
    def p_casco(s, T):
        s.mat(T, 'roxo', -.05, .93); tz, gi, cx, mi, me, w0 = s.pe; d = T.P[:, :2]-tz[:2]; x = (tz[0]+d[:, 0]*np.cos(gi)+d[:, 1]*np.sin(gi)-cx)/w0; y = (tz[1]-d[:, 0]*np.sin(gi)+d[:, 1]*np.cos(gi)-s.M.yy(mi))/me; e = 1/.86; f = lambda v: np.sign(v)*abs(v)**e; a = np.degrees(np.arctan2(f(x), -f(y)))
        for g in GOMO: T.tinta(TINTA, abs(a-g)*.75-1.1, (T.n[:, 2] > -.6)*1.)
VP = ((.035, 66), (.06, 52), (.095, 38), (.14, 25), (.19, 12), (.222, 5))
VC = ((0, .50), (.05, .66), (.2, .85), (.4, .95), (.62, 1.), (.84, 1.01), (.96, .985), (1., .93))
GOMO = (-125, -72, -25, 25, 72, 125)
fora_de = lambda C: norma(C-C.mean(0))
aro = lambda nome, tipo, C, ra, rb, lado, W, n=8, dens=1.6: cano(nome, tipo, C, ra, rb, lado, n, W, dens, volta=True)
def torno(nome, tipo, c, eixo, up, perf, W, n=14, rx=1., dens=2., tampa=True):
    """peca de revolucao: perf = [(altura no eixo, raio)]"""
    eixo = norma(eixo); up = norma(np.asarray(up, float)-eixo*(np.asarray(up, float)@eixo)); la = np.cross(up, eixo); a = G(np.arange(n)*360/n); A = np.array([[c+eixo*z+(la*np.sin(x)*rx+up*np.cos(x))*r for x in a] for z, r in perf]); V, F, U = anel(A, tampa1=tampa, fora=None); F, U = orienta(V, F, U, lambda K: K-c+eixo*max(p[1] for p in perf)*.5); return cola(Peca(nome, tipo, 'uniforme', V, F, U, dens), W)
def losango(nome, tipo, c, fr, up, hu, hd, w, W, m=.66):
    """joia em losango com moldura dourada: devolve moldura e pedra"""
    fr = norma(fr); up = norma(np.asarray(up, float)-fr*(np.asarray(up, float)@fr)); la = np.cross(up, fr); q = lambda k, z: [c+fr*z+up*hu*k, c+fr*z+la*w*k, c+fr*z-up*hd*k, c+fr*z-la*w*k]; o = []
    A = np.array([q(.9, -4), q(1, -1), q(1, 2.5), q(m+.10, 4.5), q(m, 4), q(m, 1)]); V, F, U = anel(A, fora=None); F, U = orienta(V, F, U, lambda K: K-c+fr*3); o.append(cola(Peca(nome+'_m', 'ouro', 'uniforme', V, F, U, 2.2), W))
    A = np.array([q(m, 1.5), q(m*.5, 6), q(.03, 8.5)]); V, F, U = anel(A, fora=fr); o.append(cola(Peca(nome, tipo, 'uniforme', V, F, U, 2.6), W)); return o
# ---------------------------------------------------------------- capacete
def bordas(M):
    """beira de cima e de baixo do elmo, em linhas da prancha, por angulo em volta da cabeca"""
    e = M.D['olho']['c'][1]; c = curva([0, 30, 60, 90, 125, 180], [e-56, e-60, e-62, e-60, e-52, e-33]); b = curva([0, 9, 20, 34, 50, 62, 70, 77, 84, 110, 180], [e-25, e-33, e-42, e-45, e-38, e-18, e+8, e+42, e+42, e+33, e+20]); return c, b
def concha(M, B=None, fechado=False, folga=1.):
    """casco do elmo entre as beiras B = (de cima, de baixo); as 9 primeiras linhas sao o lado de fora. fechado: sem o lado de dentro, para o elmo que cobre o topo"""
    c, b = B or bordas(M); th = np.array([0, 5, 12, 20, 29, 39, 49, 57, 63, 69, 74, 79, 86, 98, 114, 132, 150, 166, 180.]); th = np.r_[-th[:0:-1], th][:-1]; e0 = M.D['olho']['c'][1]; oy = np.mean([q[1] for q in M.D['orelha']])
    def f(a, y, e): s_, q = np.sign(a) or 1, abs(a); q = q-9*np.exp(-((q-75)/11)**2)*float(suave(e0+10, e0+38, y)); return M.cabeca(s_*q, M.linha(y), e+(folga*(17 if M.n == 'masculino' else 14)*np.exp(-((q-106)/27)**2-((y-oy-4)/25)**2) if e > 5 else 0))      # a face avanca na bochecha; folga para a orelha
    R = []
    for e, vs in ((ELMO, np.linspace(0, 1, 9)), (3., [1., .8] if fechado else np.linspace(1, 0, 6))): R += [[f(a, float(c(abs(a)))*(1-v)+float(b(abs(a)))*v, e) for a in th] for v in vs]
    return np.array(R if fechado else R+R[:1]), th, f
JUBA = ((180, 122, 27, .30, 1.), (151, 112, 25, .36, 1.), (-151, 112, 25, .36, 1.), (124, 92, 22, .44, .95), (-124, 92, 22, .44, .95), (99, 60, 16, .62, .80), (-99, 60, 16, .62, .80), (166, 88, 23, .62, .95), (-166, 88, 23, .62, .95), (138, 78, 21, .78, .80), (-138, 78, 21, .78, .80), (113, 62, 17, .95, .66), (-113, 62, 17, .95, .66))
def juba(M, f, b, J, tipo='juba'):
    """sai de baixo da beira de tras, abre para os lados e para tras. J: (angulo, comprimento, largura, abertura, caimento)"""
    o = []; cen = centro(M); up = np.array([0, 0, 1.]); e0 = M.D['olho']['c'][1]
    WJ = lambda V: [mistura((1-.55*float(suave(0, 60, abs(v[2]-M.zy(e0+22)))), {'Head': 1.}), (.55*float(suave(0, 60, abs(v[2]-M.zy(e0+22)))), {'HairBack' if 'HairBack' in M.J else 'Head': 1.})) for v in V]
    for k, (a, cp, lg, ab, cai) in enumerate(J):
        y = float(b(abs(a)))+4; p = f(a, y, .5+2.5*(k > 6)); d = norma((p-cen)*[1, 1, 0]); q = norma(d*(ab+.22*(M.n == 'robusto'))-up*cai); o.append(mecha(f'juba{k}', tipo, [p-d*2+up*4, p+d*1+q*cp*.14, p+d*4+q*cp*.45, p+d*5+q*cp*.76, p+d*21+q*cp+up*7], lg, 9, np.cross(d, up), WJ, 8, 8, forma=(.8, 1, .86, .42, .02)))
    return o
def capacete(M, P):
    D = M.D; W = {'Head': 1.}; L = []; e0 = D['olho']['c'][1]; cen = centro(M); up = np.array([0, 0, 1.]); tr = np.array([0, 1., 0]); c, b = bordas(M); A, th, f = concha(M); V, F, U = anel(A, fora=None); L.append(cola(Peca('elmo', 'elmo', 'uniforme', V, F, U, 1.5), W))
    for n, g, r in (('beira_c', c, 4.6), ('beira_b', b, 5.2)): C = np.array([f(a, float(g(abs(a))), ELMO-.6) for a in th]); L.append(aro(n, 'ouro', C, r*.85, r, fora_de(C), W, 7))
    g0 = f(0, e0-52, ELMO+4.5); L += losango('gema', 'brasa', g0, [0, -1, .16], up, 46, 30, 19, W)
    for s in (1, -1): C = np.array([g0*0+f(s*a, y, ELMO+1.2) for a, y in ((3, e0-27), (13, e0-40), (25, e0-53), (36, e0-60))]); L.append(cano(f'asa{s}', 'ouro', linha(C, 7), 4.2, 3.6, [0, 0, 1], 6, W))
    # chifre: espiral de carneiro num plano virado 35 graus para a frente, grosso na raiz e fino no miolo
    o = np.mean([q[0] for q in D['orelha']])+13; R = float(max(r[3] for r in D['rosto'])); ce = np.array([-(R+ELMO+17), M.yy(o), M.zy(e0-42)]); g = G(33); u = np.array([-np.sin(g), np.cos(g), 0]); fo = np.array([-np.cos(g), -np.sin(g), 0]); t = np.linspace(0, 1, 30); an = G(200-t*560); rr = np.interp(t, [0, .2, .5, .8, 1], [30, 31, 25, 11, 3]); C = ce+np.outer(np.cos(an)*rr*-1, -u)+np.outer(np.sin(an)*rr, up)+np.outer(np.interp(t, [0, .3, 1], [-13, 0, 9]), fo); ra = np.interp(t, [0, .3, .7, 1], [15.5, 15.5, 9.5, 3.2]); par(L, cano('chifre', 'chifre', C, ra, ra, fo, 10, W, 1.5))
    return L+juba(M, f, b, JUBA)
def cabelo_do_elmo(M, m, K=None, frente=2.4, vols=None):
    """cabelo do tamer vestido no elmo: dentro da casca ele encolhe e fica preso a cabeca; por cima ele sai solto, como no concept. Devolve V e W novos (pose da prancha)"""
    A, th, _ = K or concha(M); n = A.shape[1]; c0 = centro(M); tp = np.array([m['tipos'][i] for i in m['TP']]); esc = np.zeros(len(m['V']), bool); esc[np.unique(m['T'][tp == 'escuro'])] = True; vol = (vols or dict(masculino=1., feminino=1.24, robusto=1.13))[M.n]; h = np.zeros(len(m['V']), bool); h[np.unique(m['T'][np.isin(tp, CABELO)])] = True; k = np.nonzero(h)[0]; a = m['V'][k]-c0; d = np.linalg.norm(a, axis=1); r = a/d[:, None]; az = np.degrees(np.arctan2(r[:, 0], -r[:, 1])); el = np.arcsin(np.clip(r[:, 2], -1, 1))
    def beira(i): q = A[i]-c0; l = np.linalg.norm(q, axis=1); z = np.degrees(np.arctan2(q[:, 0], -q[:, 1])); o = np.argsort(z); return np.interp(az, z[o], np.arcsin(q[o, 2]/l[o]), period=360), np.interp(az, z[o], l[o], period=360)
    E = [beira(i) for i in range(9)]; es, rs = np.array([x[0] for x in E]), np.array([x[1] for x in E]); et, eb = es[0], es[8]; ro = np.array([np.interp(-el[i], -es[:, i], rs[:, i]) for i in range(len(k))]); pele = raio(m['V'][m['T'][tp == 'pele']], c0, r); pe = np.where(np.isfinite(pele), pele, ro-ELMO)
    q = suave(.04, .62 if M.n == 'masculino' else .34, el-et)*~esc[k]; d = d*(1+(vol-1)*(.55*suave(.08, .4, el-et)+.75*suave(.45, 1.25, el-et))); L = np.maximum(ro-5.5, 0)+q*240; baixo = el < eb; fr = abs(az) < 62; L = np.where(baixo & fr, pe+frente, np.where(baixo, np.minimum(ro-5, pe+3.), L)); V = m['V'].copy(); V[k] = c0+r*np.minimum(d, L)[:, None]; W = list(m['W']); w = suave(.25, .8, el-et)
    for i, j in enumerate(k): W[j] = mistura((1-float(w[i]), {'Head': 1.}), (float(w[i]), m['W'][j]))
    return V, W
# ---------------------------------------------------------------- peitoral
def malha_tronco(M):
    """tecido de baixo do peitoral: tronco e mangas do casaco, sem saia, terminando logo abaixo do cinto"""
    D = copy.deepcopy(M.D); y1 = M.yb1; s0 = D['saia'][0]; D['saia'] = [s0]+[(y1+q, s0[1]-e, s0[2]+e, s0[3]-e) for q, e in ((9, 1.), (18, 3.))]; D['fenda'] = (9999, 0, 0); D['barra'] = (y1+18, y1+18); D['fita'] = (None, None); D['manga'] = [(o-1.2, a, i+1.2, b, d-1.2) for o, a, i, b, d in D['manga']]
    c = object.__new__(corpo.Corpo); c.D = D; c.pecas = []; c.zy, c.yy = M.zy, M.yy; c.J, c.p = M.J, M.p; c.casaco(); o = []
    for p in c.pecas:
        if p.nome.startswith('punho'): continue
        if p.nome in ('casaco', 'forro'): p.W = M.w_tronco(p.V)
        p.tipo = 'noite' if p.nome == 'forro' else 'teal'; p.dens = .7 if p.nome == 'forro' else 1.3; p.nome = {'casaco': 'tronco'}.get(p.nome, p.nome); o.append(p)
    return o
def gola(M, P, alto=9, corte=26, abre=15., beira=True):
    D = M.D; g = M.g; L = []
    # gola em pe, aberta em V na frente, com beira dourada; V dourado do ombro ao peito
    tb = D['gola']['alto']; cs = [curva([t[0] for t in tb], [t[k] for t in tb]) for k in (1, 2)]; w = D['gola']['w']; WG = {'Chest': .82, 'Neck': .18}; nk = np.array([0, M.yy(float(cs[0](90))+2), 0]); an = np.r_[0, 7, 16, 28, np.arange(42, 319, 23), 332, 344, 353.]; t1 = D['tronco'][1]
    def cen(a, k=1., dz=0.): q = min(a % 360, 360-a % 360); p = np.array([w*.93*np.sign(np.sin(G(a)))*abs(np.sin(G(a)))**.9, M.yy(cs[0](q)), M.zy(cs[1](q))]); p[:2] = nk[:2]+(p[:2]-nk[:2])*k; p[2] += dz; return p
    hz = lambda a: alto*g-(corte*g)*np.exp(-(min(a, 360-a)/abre)**2); T_ = np.array([cen(a, .98, hz(a)) for a in an]); T_[0, 1] -= 1; bs = np.array([M.tronco(t1[0]+3, a, -.4) for a in an]); A = np.array([bs, bs*.35+T_*.65, T_, np.array([cen(a, .86, hz(a)-1) for a in an]), np.array([cen(a, .60, min(hz(a)-4, -8)) for a in an])]); V, F, U = anel(A, fora=None); F, U = orienta(V, F, U, lambda K: (K-nk)*[1, 1, 0]*np.where(np.linalg.norm((K-nk)[:, :2], axis=1) > w*.9, 1, -1)[:, None]); q = Peca('gola', 'gola', 'uniforme', V, F, U, 1.4); L.append(cola(q, WG)); dv = np.linalg.norm(np.diff(A, axis=0), axis=2).max(1); P.fg = float(dv[:2].sum()/dv.sum())
    if beira: L.append(aro('beira_gola', 'ouro', T_, 4.6*g, 3.6*g, fora_de(T_), WG))
    return L
def punho(M, tipo='teal', anel_='ouro'):
    D = M.D; L = []
    # punho simples no fim da manga: fecha o pulso quando a luva nao esta vestida e cabe dentro dela
    (o1, p1, i1, r1), (o2, p2, i2, r2) = D['punho']; my = D['mangay'][1]; a16 = np.arange(16)*22.5; f = lambda k, e: np.array(M.c.anelmanga(o1+(o2-o1)*k+e, p1+(p2-p1)*k, i1+(i2-i1)*k-e, r1+(r2-r1)*k, D['punhod']+e, my, a16)); WL = {'RightLowerArm': 1.}; V, F, U = anel(np.array([f(-.1, -4), f(-.05, -1.), f(.9, -1.), f(.98, -2), f(.8, -5)])); par(L, cola(Peca('punho', tipo, 'uniforme', V, F, U, 1.2), WL)); C = f(.82, -.6)
    if anel_: par(L, aro('aro_punho', anel_, C, 5.2, 3., M.p('RightHand')-M.p('RightLowerArm'), WL))
    return L
def peitoral(M, P):
    D = M.D; g = M.g; L = malha_tronco(M); yt, yb, y1 = M.yt, M.yb, M.yb1; h = yb-yt; wt = M.w_tronco; up = np.array([0, 0, 1.]); tr = {'robusto': 1.25}.get(M.n, 1.)
    # barriga: dois paineis vermelhos entre tres faixas douradas, na frente e nas costas
    y = [yt+h*k for k in (.645, .815, .985)]
    for f_, a0, ab in (('f', 0, 30), ('t', 180, 30)):
        L.append(placa(f'barriga_{f_}', 'verm', lambda u, v, e, a0=a0, ab=ab: M.tronco(y[0]+(y[2]-y[0])*v, a0+(u-.5)*2*ab, e), 9, 6, 1.8, wt, dens=1.8))
        for i in range(2): C = np.array([M.tronco(y[i], a0+a, 2.4) for a in np.linspace(-46, 46, 11)]); L.append(cano(f'banda_{f_}{i}', 'ouro', C, 4.*g, 3.2, up, 6, wt, 1.6))
    # costelas: nascem no lado do corpo, engrossam e descem em gancho na frente e nas costas
    for i, k in enumerate((.36, .59, .82)):
        a = np.linspace(19, 161, 23); q = np.clip((abs(a-90)-30)/41, 0, 1); de = np.clip((73-abs(a-90))/34, 0, 1); r = (9.8*de**.75+.5)*(1-.24*np.exp(-((a-90)/24)**2))*tr; C = np.array([M.tronco(yt+h*k-9+34*x**1.7, z, .42*w) for z, x, w in zip(a, q, r)]); c = cano(f'costela{i}', 'creme', C, r*1.12, r, up, 8, wt, 1.6); L += [c, c.espelho(c.nome+'_e')]
    L += punho(M)
    C = np.array([M.tronco(yb+(y1-yb)*.72, a, 1.6) for a in np.arange(24)*15.]); L.append(aro('aro_cintura', 'ouro', C, 6.2, 4.4, up, wt))
    L += gola(M, P)
    C = np.array([M.tronco(yy_, a, 1.8) for yy_, a in [(yt+h*k, -a) for k, a in VP]+[(yt+h*.24, 0)]+[(yt+h*k, a) for k, a in VP[::-1]]]); L.append(cano('vpeito', 'ouro', C, 5.*g, 3.4, up, 6, wt))
    # ombreiras: um casco roxo redondo e um aro dourado grosso
    om = M.p('RightUpperArm'); WO = {'RightShoulder': .45, 'RightUpperArm': .55}; d = float(M.fm[4](0.)); n = norma(np.array([-.60, 0, .80])); de = np.array([-.80, 0, -.60]); fr = np.array([0, -1., 0]); c = om+de*{'robusto': 19}.get(M.n, 10)+n*{'robusto': 24, 'feminino': 1}.get(M.n, 3); Ra, Rf, H = (47, d+22, 29) if M.n != 'robusto' else (66, d+25, 34); Ra -= 3*(M.n == 'feminino'); a = np.arange(20)*18.; cx = lambda k, z, q=.0: np.array([c+(de*np.cos(G(x))*Ra*(1+.10*np.cos(G(x)))+fr*np.sin(G(x))*Rf)*k+n*(z-q*(np.sin(G(x))**2)) for x in a])
    R = [cx(np.sin(G(v)), H*np.cos(G(v)), 9*np.sin(G(v))**2) for v in (8, 26, 44, 61, 77, 90)]; A = np.array(R+[cx(.93, -2, 9), cx(.70, H*.35, 5), cx(.04, H*.55)]); V, F, U = anel(A, tampa0=True, fora=None); F, U = orienta(V, F, U, lambda K: K-c+n*8); par(L, cola(Peca('ombreira', 'roxa', 'uniforme', V, F, U, 1.8), WO)); B = cx(1.0, 0, 9); par(L, aro('aro_ombro', 'ouro', B, 8.6*(1+.15*(g > 1)), 7.4, fora_de(B), WO, 8)); return L
# ---------------------------------------------------------------- calca
def w_saia(M, V):
    """o que fica por fora da saia do casaco mexe com as mesmas cadeias dela"""
    D = M.D; ye = max(t[0] for t in D['saia']); ys = np.clip(D['sola']-V[:, 2], None, ye); th = np.degrees(np.arctan2(V[:, 0], -(V[:, 1]-M.yy(D['ym']))))%360; return M.c.peso_tronco(V, np.maximum(ys, D['cinto']['y'][0]+2), th)
def calca(M, P):
    D = M.D; g = M.g; W = M.w_perna; up = np.array([0, 0, 1.]); L = [infla(M.org['bacia'], 0, 'teal', grupo='calca'), infla(M.org['perna'], 0, 'teal', grupo='calca')]; L[0].dens = L[1].dens = 1.2; L.append(L[-1].espelho('perna_e')); yb, y1 = M.yb, M.yb1; ye = max(t[0] for t in D['saia']); ws = lambda V: w_saia(M, V); hs = (ye-y1)/110
    T = lambda y, a, e: M.tronco(min(y, ye), a, e)-up*max(y-ye, 0)
    # abas: azul curta por cima, roxa comprida por baixo, cada uma com o seu aro
    y0 = yb+18; ba = lambda a: y0+4+66*hs*np.clip(np.sin(np.pi*np.clip((a-13)/152, 0, 1)), 0, 1)**.62; br = lambda a: y1+(62+74*np.clip(1-abs(a-88)/50, 0, 1)**.85)*hs
    par_ = lambda q: (L.append(q), L.append(q.espelho(q.nome+'_e')))
    sr = lambda u, v, e: (lambda a: T((y1+18*hs)*(1-v)+br(a)*v, a, e))(38+100*u); par_(placa('aba_roxa', 'roxa', sr, 13, 8, 5., ws, fundo=2., dens=1.5)); par_(verso('verso_roxa', 'noite', sr, 13, 8, ws, 2.)); yi = float(ba(38))-2; C = [T(yi+q*(br(38)-yi), 38, 6.) for q in (0, .5)]+[T(br(a), a, 6.) for a in np.r_[38.5, 48, 60, 74, 88, 102, 116, 128, 137.5]]+[T(yi+q*(br(38)-yi), 138, 6.) for q in (.5, 0)]; par_(cano('beira_roxa', 'ouro', C, 4.6*g, 3.8, norma((np.array(C)-[0, M.yy(D['ym']), 0])*[1, 1, 0]), 6, ws, 1.6))
    sa = lambda u, v, e: (lambda a: T(y0*(1-v)+ba(a)*v, a, e))(13+152*u); par_(verso('verso_azul', 'noite', sa, 15, 6, ws, 6.)); par_(placa('aba_azul', 'teal', sa, 15, 6, lambda u, v: 9.+3*v, ws, fundo=6., dens=1.3)); C = np.array([T(ba(a), a, 12.4) for a in np.linspace(13, 165, 17)]); par_(cano('beira_azul', 'ouro', C, 4.6*g, 4., norma((C-[0, M.yy(D['ym']), 0])*[1, 1, 0]), 6, ws, 1.6))
    # faixa: dois rolos de pano, no e duas pontas com a joia por cima
    for i, (y, s) in enumerate(((yb+8, 3.), (yb+25, -3.))):
        a = np.arange(26)*360/26; k = 1-.28*np.exp(-(np.minimum(a, 360-a)/20)**2); C = np.array([T(y+s*np.cos(G(z))*1.2, z, 5.5) for z in a]); L.append(aro(f'faixa{i}', 'verm', C, 11*k, 8.*k, up, ws))
    no = T(yb+17, 0, 15.); L.append(torno('no', 'verm', no-[0, -5, 0], [0, -1, .05], up, [(-6, 11), (0, 15), (6, 14.4), (11, 10), (14, 4)], ws, 12, .92))
    def pano(nome, w, y_, bico, e0):
        def sup(u, v, e): x = (u-.5)*2; q = bico(x); y = yb+22+(y_-yb-22)*q*v; b = T(y, 0, e0+e); return np.array([x*w*(.62+.38*float(suave(0, .5, v))), b[1]+abs(x)*3, b[2]])
        def W_(V): r = []; z0 = M.zy(yb+26); return [mistura((1-k, {'Hips': 1.}), (k*x, {'LeftCoatFront1': .55, 'LeftCoatFront2': .45}), (k*(1-x), {'RightCoatFront1': .55, 'RightCoatFront2': .45})) for v in V for k, x in [(float(suave(0, 60, z0-v[2])), float(suave(-w, w, v[0])))]]
        L.append(verso(nome+'_v', 'verm', sup, 9, 8, W_)); return placa(nome, 'verm', sup, 9, 8, 2.6, W_, fundo=0., dens=1.5), W_
    p, _ = pano('ponta_l', 33*g, y1+104*hs, lambda x: .80+.20*(1-abs(abs(x)-.55)/.55), 4.); L.append(p); p, wf = pano('ponta', 23*g, y1+138*hs, lambda x: 1-.20*abs(x), 8.); L.append(p); L += losango('pingente', 'cristal', T(y1+58*hs, 0, 16.), [0, -1, .0], up, 40*g, 40*g, 20*g, wf, .62)
    # joelheira redonda com correia
    ko = (D['perna'][7][1]-D['perna'][7][2])/2; yk = D['juntas']['joelho'][1]-2; an = np.arange(18)*20.; W2 = {'RightUpperLeg': .5, 'RightLowerLeg': .5}; par(L, aro('correia', 'ouro', np.array([M.perna(yk, a, 1.) for a in an]), 9.5, 4., up, W)); c = M.perna(yk, 352, 1.); n = norma(np.array([-.22, -1, .04])); r = min(27., ko*1.13); par(L, torno('joelheira', 'joelho', c, n, up, [(-7, r*.93), (2, r), (6, r*.98), (8.5, r*.88), (8., r*.74), (11.5, r*.70), (15.5, r*.52), (18, r*.26)], W2, 18, dens=2.)); return L
# ---------------------------------------------------------------- luvas
def luvas(M, P):
    D = M.D; g = M.g; L = []; m = infla(M.org['mao'], .9, 'roxa'); m.dens = 1.8; par(L, m); W = M.w_braco; J = [M.p(f'Right{x}') for x in ('UpperArm', 'LowerArm', 'Hand')]; q = np.linspace(0, 1, 60); m_ = np.array([(M.braco(t, 0)+M.braco(t, 180))/2 for t in q]); s = (m_-J[1])@norma(J[2]-J[1])/np.linalg.norm(J[2]-J[1]); s = np.maximum.accumulate(s); tt = lambda k: float(np.interp(k, s, q)); dw = norma(J[2]-J[1]); an = np.arange(16)*22.5; a2 = lambda k, e: np.array([M.braco(tt(k), a, e) for a in an])
    fim = float(s[-1]); A = np.array([a2(.14, -3), a2(.15, 2.4), a2(.45, 2.2), a2(.7, 2.2), a2(fim, 2.4), a2(fim, -3)]); V, F, U = anel(A); par(L, cola(Peca('tubo', 'teal', 'uniforme', V, F, U, 1.4), W))
    for i, k in enumerate((.15, .39, .63)): C = a2(k, 3.6); par(L, aro(f'anel{i}', 'creme', C, 7.6*g**.5, 6.6*g**.5, dw, W))
    (o1, p1, i1, r1), (o2, p2, i2, r2) = D['punho']; O, I = np.array([(o1+o2)/2, (p1+p2)/2]), np.array([(i1+i2)/2, (r1+r2)/2]); h = (O-I)/2; h = h*(1+2/np.linalg.norm(h)); c = (O+I)/2; my = D['mangay'][1]; f = lambda k, z: np.array(M.c.anelmanga(*(c+h*k), *(c-h*k), (D['punhod']+2)*k, my, an))+dw*z; WL = {'RightLowerArm': 1.}; C = f(1., 1.); par(L, aro('punho', 'ouro', C, 14.5*g**.5, 8.*g**.5, dw, WL, 10)); A = np.array([f(.96, -9), f(.92, 10), f(.55, 11)]); V, F, U = anel(A); par(L, cola(Peca('boca', 'roxa', 'uniforme', V, F, U, 1.2), WL)); return L
# ---------------------------------------------------------------- botas
def botas(M, P):
    D = M.D; g = M.g; L = []; W = M.c.peso_pe; up = np.array([0, 0, 1.]); B = D['bota']; ys = [b[0] for b in B]; fb = [curva(ys, [b[i] for b in B]) for i in range(1, 5)]; an = np.arange(18)*20.; yt, yf = ys[0], ys[-1]
    def cn(y, a, e): o, i, f, t = [float(z(y)) for z in fb]; return np.array([-(o+i)/2+((o-i)/2+e)*np.sin(G(a)), M.yy((f+t)/2)-((t-f)/2+e)*np.cos(G(a)), M.zy(y)])
    A = np.array([[cn(y, a, e) for a in an] for y, e in ((yt+14, -4), (yt-8, -2), (yt-9, 2.), (yt+6, 3.), (yt+34, 2.6), (yf-24, 3.), (yf, 3.))]); V, F, U = anel(A); par(L, cola(Peca('cano', 'roxa', 'uniforme', V, F, U, 1.5), W)); par(L, aro('aro_cano', 'ouro', np.array([cn(yt-1, a, 4.) for a in an]), 13., 7.5, up, W, 10)); yk = yf-14
    par(L, aro('aro_pe', 'ouro', np.array([cn(yk-4*np.cos(G(a)), a, 6.) for a in an]), 12.5, 8.5, up, W, 10))
    # casco: seis gomos, mais largo que o pe; gira para fora como a bota original
    pe = D['pe'][-1]; so = D['sola']; tz = M.p('RightFoot'); w0 = pe[1]*1.56; f0, t0 = pe[2]-9, pe[3]+9; mi, me = (f0+t0)/2, (t0-f0)/2; gi = -G(D['vira']); P.pe = (tz, gi, -ox if False else -D['pex'], mi, me, w0); top = yf-10; ph = np.sort(np.r_[0, 180, -98, 98, -48, 48, -150, 150, [x+d for x in GOMO for d in (-9, 0, 9)]]); fu = np.array([(1-.085*max(np.exp(-((x-k)/5)**2) for k in GOMO)) for x in ph]); tm = (float(fb[2](yf))+float(fb[3](yf)))/2; R = []; ox = D['pex']
    for v, k in VC:
        y = top+(so-top)*v; cy = tm+(mi-tm)*suave(0, .7, v); lf = me*k*(1 if v > .3 else .92+.08*v/.3); R.append([[-ox+w0*k*q*np.sign(np.sin(G(x)))*abs(np.sin(G(x)))**.86, M.yy(cy)-lf*q*np.sign(np.cos(G(x)))*abs(np.cos(G(x)))**.86, M.zy(y)] for x, q in zip(ph, fu)])
    R = np.array(R); d = R[..., :2]-tz[:2]; R[..., 0], R[..., 1] = tz[0]+d[..., 0]*np.cos(gi)-d[..., 1]*np.sin(gi), tz[1]+d[..., 0]*np.sin(gi)+d[..., 1]*np.cos(gi); V, F, U = anel(R, tampa1=True); q = Peca('casco', 'casco', 'uniforme', V, F, U, 1.5); par(L, cola(q, W))
    vv = np.array([v for v, _ in VC]); ce = R[3].mean(0); C = []
    for x in np.arange(-168, 180, 24.): j = int(np.argmin(abs(ph-x))); v = .10+.34*(1-np.cos(G(x)))/2; p = np.array([np.interp(v, vv, R[:, j, q]) for q in range(3)]); C.append(p+norma((p-ce)*[1, 1, 0])*3.6)
    par(L, aro('aro_casco', 'ouro', np.array(C), 6., 5., up, W, 7)); return L
PECAS = dict(capacete=capacete, peitoral=peitoral, calca=calca, luvas=luvas, botas=botas)
