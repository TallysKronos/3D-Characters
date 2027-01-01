"""Base da roupa do treinador: cabeca, rosto, costas, camisa, parte de baixo e pes, lisos nos tres corpos, com uma folha so para o conjunto.
 roupa('nome', '#a #b #c #d', chapeu='bone', rosto='oculos', costas='mochila', camisa='camiseta', baixo='bermuda', pes='tenis', pinta=f, enfeita=f)(M)   toda peca e opcional
 regra: parte de baixo que nao seja 'calca' pede uma camisa junto, porque o casaco do uniforme tem aba
 medidas do chapeu em decimetros de cabeca: z = 0 no olho, .55 na testa, 2,1 no alto. Por dentro dele o cabelo ja e recolhido, qualquer que seja o penteado
 python vestuario.py [nome ...] [corpo=feminino] [rapido]   -> saida/roupa/<nome>/<corpo>/<peca>.glb e _prova/roupas_<corpo>.jpg
 python vestuario.py neutras [chapeu rosto costas camisa baixo pes] [corpo=feminino]   -> _prova/roupa_<peca>_neutras.jpg"""
from armadura import *
from kit import _esp
import ast, copy, contextlib, medidas
def _so(arq, nomes):
    """so as contas pedidas de um arquivo: importar acessorios.py inteiro briga com os modulos das armaduras"""
    t = ast.parse(open(arq, encoding='utf8').read()); t.body = [x for x in t.body if getattr(x, 'name', None) in nomes or isinstance(x, ast.Assign) and getattr(x.targets[0], 'id', None) in nomes]; e = dict(np=np, medidas=medidas, K=vrm.K, v3=lambda *a: np.array(a, float)); exec(compile(t, arq, 'exec'), e); return types.SimpleNamespace(**{n: e[n] for n in nomes})
AC = _so(f'{UN}/acessorios.py', ('cabeca', 'norma', 'LIM', 'acomoda'))
CAB = {'Head': 1.}; ROUPAS = ('chapeu', 'rosto', 'costas', 'camisa', 'baixo', 'pes'); LIM = lambda z: float(np.interp(z, *zip(*AC.LIM)))
class Roupa(Armadura):
    AREAS = dict(copa=(20, 20, 480, 200, 'COPA DO CHAPÉU', 'dá a volta: testa no meio'), aba=(515, 20, 235, 200, 'ABA', 'vista de cima|frente embaixo'), rosto=(765, 20, 239, 200, 'MÁSCARA', 'vista de frente'),
                 tronco=(20, 235, 480, 250, 'CAMISA OU CASACO', 'dá a volta: frente no meio,|costas nas pontas'), manga=(515, 235, 235, 250, 'MANGA', 'em cima: ombro|meio: lado de fora'), capa=(765, 235, 239, 250, 'CAPA OU ASA', 'vista de trás'),
                 saia=(20, 500, 480, 190, 'SAIA OU BARRA', 'dá a volta: frente no meio'), faixa=(20, 705, 480, 190, 'CACHECOL, GOLA OU CINTO', 'dá a volta'), perna=(515, 500, 235, 395, 'PERNA', 'em cima: coxa|meio: frente'), pe=(765, 500, 239, 190, 'CALÇADO', 'meio: frente'), bolsa=(765, 705, 239, 190, 'MOCHILA', 'vista de trás'))
    ESTICA = dict(copa=.8, aba=1., rosto=1., tronco=.74, manga=1.1, capa=1.6, saia=.6, faixa=.3, perna=1.1, pe=.8, bolsa=1.)
    def __init__(s, M, nome, cores): super().__init__(M, nome, cores); s.tipo = 'roupa'; s.cabelo = None; s.usa = []
    # ---- cabeca: medidas normalizadas, iguais para os tres
    def cab(s, f):
        """desenha na medida da cabeca e leva para o corpo"""
        k, dy, z0 = s.M.cab_; n0 = len(s.P); f(s)
        for p in s.P[n0:]: p['V'] = (p['V']*k+[0, dy, z0])/(K*10); p['W'] = [CAB]*len(p['V'])
        return s
    def copa(s, perf, n=24, area='copa', cor=None, centro=lambda z: (0, 0), onda=None, fundo=True, liso=False, chato=1.05):
        """volta inteira de (z, raio). onda(a, z) = quanto o raio muda; centro(z) = para onde o miolo escapa"""
        a = np.arange(n)*360/n-180; P = np.array(perf, float); c = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; g = G_(a); A = []
        for z, r in P: dx, dy = centro(z); o = np.array([onda(x, z) for x in a]) if onda else 0.; A.append(np.stack([np.sin(g)*(r+o*(r > .05))+dx, .06-np.cos(g)*(r+o*(r > .05))*chato+dy, np.full(n, z)-.07*(-np.cos(g)*r)*-1*.0], 1))
        A = np.array(A)[::-1]; s.grade(A, area, cor, u=np.r_[(a+180)/360, 1.], v=1-c[::-1]/c[-1], fecha=True, liso=liso, volta=False); p = s.P[-1]; m = A.mean((0, 1)); V, T = p['V'], p['T']; ln = V[T].mean(1)-m
        if np.einsum('ij,ij->i', np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]), ln).sum() < 0: p['T'], p['U'] = T[:, ::-1], p['U'][:, ::-1]
        if fundo: b = A[-1]; i = (b-[0, .06, 0])*[.64, .64, 1]+[0, .06, .05]; s.grade(np.array([b, i]), None, 'noite', fecha=True, volta=False); p = s.P[-1]; V, T = p['V'], p['T']; p['T'] = np.where((np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]])[:, 2] > 0)[:, None], T[:, ::-1], T)
        return s
    def aba_(s, f, n=32, esp=.05, a0=-180, a1=180, m=4, cor=None, area='aba', baixo='d', raio=2.7):
        """aba do chapeu: f(angulo, t) -> ponto, t de 0 (copa) a 1 (beira). Duas faces e a beira"""
        fe = a1-a0 == 360; a = np.linspace(a0, a1, n, endpoint=not fe); A = np.array([[f(x, t) for x in a] for t in np.linspace(0, 1, m)]); U = lambda V: np.stack([.5+V[..., 0]/raio/2, .5-(V[..., 1]-.06)/raio/2], -1)
        for dz, ar, co in ((esp/2, area, cor), (-esp/2, None, baixo)):
            s.grade(A+[0, 0, dz], ar, co, fecha=fe, volta=False); p = s.P[-1]; V, T = p['V'], p['T']; nz = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]])[:, 2].sum(); 
            if ar: q = U(V)[T]; q[..., 1] = 1-q[..., 1]; p['U'] = q
            if (nz > 0) != (dz > 0): p['T'], p['U'] = T[:, ::-1], p['U'][:, ::-1]
        b = A[-1]; s.tubo(np.vstack([b, b[:1]]) if fe else np.vstack([A[:, 0][::1], b[1:-1], A[:, -1][::-1]]), esp*.75, 5, cor=baixo, volta=False, lado=(0, 0, 1)); return s
    def fita_(s, z0, z1, r, cor='c', e=.04, n=24): return s.copa([(z0, r), (z0+.02, r+e), (z1-.02, r+e), (z1, r)], n, None, cor, fundo=False, liso=False)
    # ---- rosto
    def face(s, x, z, e):
        """ponto do rosto a x do meio e z do olho, afastado e"""
        M = s.M; y = M.D['olho']['c'][1]-z; c = s.__dict__.setdefault('_lin', {}); k = round(y, 1)
        if k not in c: t = np.linspace(-95, 95, 39); l = M.linha(y); c[k] = (l, t, np.array([M.cabeca(q, l, 0.)[0] for q in t]))
        l, t, X = c[k]; X = np.maximum.accumulate(X); return M.cabeca(float(np.interp(x, X, t)), l, e)
    def mascara(s, meio, furo=(15.5, 14.5), e=6., nariz=8., cor=None):
        """meia mascara = lado esquerdo do contorno, do alto do meio ate embaixo do meio. furo = tamanho do buraco do olho"""
        D = s.M.D; ox = D['olho']['c'][0]; C = np.array(meio, float); q = np.vstack([C, [0, C[0, 1]]]); zn = D['olho']['c'][1]-np.mean(D['narizz']); a = np.linspace(0, 2*np.pi, 29)[:-1]
        def raio_(d):
            b = 1e9
            for p0, p1 in zip(q, np.roll(q, -1, 0)):
                m = np.array([d, p0-p1]).T; de_ = np.linalg.det(m)
                if abs(de_) > 1e-9: t, u = np.linalg.solve(m, p0-[ox, 0]); b = min(b, t) if t > 0 and -1e-6 <= u <= 1+1e-6 else b
            return b
        ds = np.stack([np.cos(a), np.sin(a)], 1); ro = np.array([raio_(d) for d in ds]); ri = np.array([1/np.hypot(d[0]/furo[0], d[1]/furo[1]) for d in ds]); ri = np.minimum(ri, ro*.8)
        for g in (1, -1):
            A, U = [], []
            for t, h in ((0, 1.5), (.02, e), (.35, e+1.5), (.7, e+1), (.97, e), (1, 1.)):
                r = ri+(ro-ri)*t; X, Z = ox+ds[:, 0]*r, ds[:, 1]*r; A.append([s.face(g*x, z, h+nariz*np.exp(-(x/9)**2-((z-zn)/13)**2)) for x, z in zip(X, Z)]); U.append(np.stack([.5+g*X/132, .47-Z/126], 1))
            A, U = np.array(A), np.array(U); n = len(a); V = A.reshape(-1, 3); W_ = U.reshape(-1, 2); F = [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(len(A)-1) for j in range(n)]; s._(V, F, [[W_[i] for i in f] for f in F], None if cor else 'rosto', cor, True); p = s.P[-1]; T = p['T']
            if np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]])[:, 1].sum() > 0: p['T'], p['U'] = T[:, ::-1], p['U'][:, ::-1]
            p['W'] = [CAB]*len(V)
        return s
    def tira(s, x0=52, x1=66, z=2, cor='d', r=3.):           # tirantes ate atras da orelha
        D = s.M.D; oz = D['olho']['c'][1]-D['orelha'][1][1]; oy = s.M.yy(D['orelha'][5][0]); p0 = s.face(x0, z, 5.); 
        for g in (1, -1): q = [p0*[g, 1, 1], np.array([g*(D['orelhax'][0]+13), (p0[1]+oy)/2, p0[2]*.5+(p0[2]+oz)*.5]), np.array([g*(D['orelhax'][0]+12), oy+4, p0[2]+oz*.6])]; t = s.tubo(q, r, 5, cor=cor, m=7); t['W'] = [CAB]*len(t['V'])
    def focinho(s, z, f):
        """desenha em metros a partir do meio do rosto, na altura z do olho"""
        p = s.face(0, z, 3.); n0 = len(s.P); f(s)
        for q in s.P[n0:]: q['V'] = q['V']/K+p; q['W'] = [CAB]*len(q['V'])
DOMO = [(.50, 1.41), (.75, 1.45), (1.05, 1.45), (1.38, 1.38), (1.70, 1.16), (1.96, .78), (2.11, .38), (2.15, .001)]
def _chapeu(s, forma):
    s.cabelo = 'sob'; g = lambda a: np.radians(a); P3 = lambda a, r, z, c=1.05: np.array([np.sin(g(a))*r, .06-np.cos(g(a))*r*c, z]); L = s.cab
    def faz(o):
        if forma == 'bone': o.copa(DOMO, onda=lambda a, z: 0); o.aba_(lambda a, t: P3(a, 1.42+t*1.05*np.cos(g(a*1.25))**.6 if abs(a) < 72 else 1.42, .60-.10*t+.16*(abs(a)/60)**2*-1*t), 15, .06, -66, 66, raio=2.7); o.ovo_(.10, (0, .06, 2.15), 'c', (1, 1, .6))
        if forma == 'aba': o.copa([(.50, 1.42), (1.2, 1.40), (1.75, 1.30), (1.98, 1.05), (2.06, .55), (2.07, .001)]); o.fita_(.52, .82, 1.43); o.aba_(lambda a, t: P3(a, 1.40+1.25*t, .56-.22*t**1.5+.04*np.sin(g(a*5))*t))
        if forma == 'explorador': o.copa([(.50, 1.42), (1.2, 1.38), (1.8, 1.24), (2.10, 1.0), (2.02, .5), (1.92, .001)], onda=lambda a, z: -.20*np.exp(-((abs(a)-28)/18)**2)*(z > 1.6)); o.fita_(.52, .80, 1.43); o.aba_(lambda a, t: P3(a, 1.40+.92*t, .56-.16*t*np.cos(g(a))**2+.52*t**1.6*np.sin(g(a))**4))
        if forma == 'cartola': o.copa([(.50, 1.41), (1.2, 1.37), (2.2, 1.42), (2.85, 1.58), (2.90, 1.50), (2.90, .001)]); o.fita_(.52, .95, 1.41); o.aba_(lambda a, t: P3(a, 1.38+.72*t, .55-.05*t+.20*t**2*abs(np.sin(g(a)))**2))
        if forma == 'bruxo': o.copa([(.50, 1.44), (.95, 1.44), (1.4, 1.35), (2.05, 1.00), (2.6, .70), (3.1, .45), (3.5, .24), (3.75, .001)], centro=lambda z: (.11*max(z-1.7, 0)**2, .17*max(z-1.3, 0)**1.6), onda=lambda a, z: .05*np.sin(z*9)); o.fita_(.52, .84, 1.45); o.aba_(lambda a, t: P3(a, 1.40+1.30*t, .56-.12*t+.10*t*np.sin(g(a*3+40))))
        if forma == 'gorro': o.copa([(.60, 1.44), (1.05, 1.50), (1.45, 1.45), (1.85, 1.20), (2.15, .78), (2.30, .38), (2.34, .001)]); o.copa([(.42, 1.46), (.46, 1.57), (.86, 1.58), (.92, 1.47)], 24, 'faixa', fundo=False); o.ovo_(.36, (0, .06, 2.52), 'c')
        if forma == 'boina': o.copa([(.50, 1.41), (.72, 1.46), (.98, 1.78), (1.30, 1.95), (1.60, 1.84), (1.86, 1.40), (1.98, .80), (2.02, .001)], centro=lambda z: (.20*min(max(z-.6, 0), 1), .10*min(max(z-.6, 0), 1))); o.fita_(.48, .68, 1.42); o.cano([(.20, .16, 2.0), (.24, .16, 2.2)], .05, 5, None, 3, 'c')
        if forma == 'tricornio': w = lambda a: (1-np.cos(g(3*a)))/2; o.copa([(.50, 1.41), (1.1, 1.38), (1.65, 1.20), (1.95, .85), (2.05, .001)]); o.aba_(lambda a, t: P3(a, 1.40+t*(1.15-.82*w(a)), .55+.95*t*w(a)**.8+.12*t), 48, .06)
        if forma == 'coroa': o.copa([(.62, 1.44), (.66, 1.50), (1.00, 1.52)], fundo=True); o.fita_(.60, .74, 1.50, 'ouro'); [(o.placa([(-.20, 0), (.20, 0), (.0, h)], .05, .02, .01, (), cor='ouro', onde=P3(a, 1.50, .98), R=roda((0, 0, 1), a), passo=.3), o.ovo_(.085, P3(a, 1.50, 1.02+h), 'c')) for i, a in enumerate(np.arange(0, 360, 45)) for h in ((.62, .42)[i % 2],)]
        if forma == 'tiara': a = np.linspace(-100, 100, 21); o.tubo([P3(x, LIM(.95)+.06, .78+.30*np.cos(g(x*.9))) for x in a], .055, 6, cor='ouro'); [o.gema(P3(x, LIM(1.1)+.12, 1.12+h*.6-.10*abs(x)/30), r, 'c', P3(x, 1, 0)-[0, .06, 0], .7) for x, r, h in ((0, .17, .05), (-24, .11, .03), (24, .11, .03))]
        if forma == 'orelhas':
            z = np.r_[np.linspace(.15, 1.95, 9), 2.10]; x = np.array([LIM(q)+.07 for q in z]); x[-1] = 0; o.tubo([(-a, .06, b) for a, b in zip(x, z)]+[(a, .06, b) for a, b in zip(x[:-1][::-1], z[:-1][::-1])], .075, 6, cor='b'); n0 = len(o.P)
            for e, c in ((1, 'a'), (.62, 'c')): o.placa(np.array([(-.30, 0), (.30, 0), (.26, .45), (.05, .92), (-.22, .50)])*e, .10*(1.5-e*.5), .05, .02, (), cor=c, onde=(.86, -.03 if e < 1 else .06, 1.72), R=roda((0, 1, 0), 24), passo=.3)
            for p in o.P[n0:]: o.P.append(dict(p, V=p['V']*[-1, 1, 1], T=p['T'][:, ::-1], U=p['U'][:, ::-1]))
        if forma == 'lenco': o.copa([(.46, 1.41), (.75, 1.43), (1.05, 1.42), (1.38, 1.35), (1.70, 1.12), (1.96, .74), (2.10, .36), (2.13, .001)]); o.ovo_(.22, (0, 1.74, .60), 'a'); [o.placa([(0, 0), (k*.34, -.22), (k*.44, -.85), (k*.12, -.62)], .03, .02, .01, (), cor='b', onde=(0, 1.86, .60), passo=.3) for k in (-1, 1)]
        if forma == 'capacete': o.copa([(.42, 1.44), (.75, 1.52), (1.05, 1.53), (1.40, 1.45), (1.74, 1.22), (2.02, .82), (2.18, .40), (2.22, .001)]); o.fita_(.40, .56, 1.47, 'd', .07); o.aba_(lambda a, t: P3(a, 1.48+.42*t*np.cos(g(a*1.3)), .62-.06*t), 13, .06, -60, 60, baixo='d'); [o.corpo_ if 0 else o.torno([(-.03, .20), (.05, .20), (.09, .12)], 8, P3(x, 1.5, .85), P3(x, 1, 0)-[0, .06, 0], cor='c') for x in (-88, 88)]
    if forma != 'capuz': return L(faz)
    s.cabelo = 'casca'; M = s.M; _, fe, th = casca(M, 'x'); vs = np.r_[.015, np.linspace(.12, 1, 11)]; pico = lambda a, v: 17+5*np.exp(-((abs(a)-88)/24)**2)*(v > .4)+14*np.exp(-((abs(a)-180)/34)**2-((v-.30)/.30)**2)
    A = np.array([[fe(a, v, pico(a, v)) for a in th] for v in vs]+[[fe(a, 1., 3.) for a in th], [fe(a, .85, 1.) for a in th]]); A[-5:, :, 2] -= (np.array([.25, .6, 1, 1, .7])[:, None]*30*np.clip((abs(th)-88)/40, 0, 1)); q = s.grade(A, 'copa', u=np.r_[.5+th/360, 1.], v=np.r_[vs, 1, 1], fecha=True, liso=False, volta=True); q['W'] = [CAB]*len(q['V']); t = s.tubo(A[-3]*.5+A[-2]*.5, 5.5, 6, cor='b', volta=True, lado=(0, 0, 1)); t['W'] = [CAB]*len(t['V'])
    gola = lambda a, v, e: M.tronco(M.yt+2+30*v, a, e+5+9*(1-v)) if v > .3 else M.tronco(M.yt+2+30*.3, a, e+5+9*.7)*[1-.25*(1-v/.3), 1-.25*(1-v/.3), 1]+[0, 0, 26*(1-v/.3)]
    s.volta_(gola, np.arange(-180, 180, 18.), np.linspace(0, 1, 6), 'faixa', lambda V: [{'Chest': .9, 'Neck': .1}]*len(V), 2., 0., beiras=(None, 3.))
Roupa.ovo_ = lambda s, r, p, cor, achata=(1, 1, 1): (s.bola((0, 0, 0), r, cor, 9), s.P[-1].update(V=s.P[-1]['V']*achata+np.asarray(p, float)))[0]
from itens import Item; Roupa.cano = Item.cano
MEIA = [(0, 17), (16, 24), (38, 30), (58, 24), (62, 6), (52, -12), (32, -19), (14, -14), (6, -7), (0, -5)]; CARA = [(0, 50), (26, 48), (50, 34), (62, 8), (56, -20), (36, -44), (14, -55), (0, -57)]
def _rosto(s, forma):
    M = s.M; D = M.D; ox = D['olho']['c'][0]; hb = D['olho']['c'][1]-D['boca'][1]
    if forma == 'meia': s.mascara(MEIA); s.tira(56)
    if forma in ('inteira', 'raposa'): s.mascara(CARA, e=8., nariz=9.); s.tira(57)
    if forma == 'raposa': [s.focinho(44, lambda o, k=k: o.placa(np.array([(-.018, 0), (.022, 0), (.014, .055)]), .010, .006, .003, (), cor='a', onde=(k*.058, .012, -.008), R=roda((0, 1, 0), k*16), passo=.05)) for k in (-1, 1)]; s.focinho(hb+4, lambda o: (o.ovo_(.026, (0, -.018, .004), 'creme', (1, 1.5, .8)), o.ovo_(.009, (0, -.058, .012), 'noite')))
    if forma in ('boca', 'bico', 'focinho', 'filtro'):
        xs = np.linspace(-1, 1, 15); zs = np.linspace(0, 1, 7); top, bot = -13, -56; lw = lambda v: np.interp(v, [0, .5, 1], [57, 48, 26]); f = lambda x, v, e: s.face(x*lw(v), top+(bot-top)*v+6*np.exp(-(x/.25)**2)*(1-v)-3*x*x*(1-v), e+5+7*np.exp(-(x/.28)**2)*(1-v*.8))
        for e, c in ((1.5, None), (-1.5, 'noite')):
            s.grade(np.array([[f(x, v, e) for x in xs] for v in zs]), None if c else 'rosto', c, u=.5+xs/2, v=zs, volta=False); p = s.P[-1]; V, T = p['V'], p['T']; p['W'] = [CAB]*len(V)
            if (np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]])[:, 1].sum() > 0) != (e < 0): p['T'], p['U'] = T[:, ::-1], p['U'][:, ::-1]
        s.tira(52, z=-16)
        if forma == 'bico': s.focinho(-30, lambda o: o.tubo([(0, .012, .010), (0, -.030, .008), (0, -.066, -.010), (0, -.082, -.034)], [.034, .027, .015, .001], 8, cor='c', m=9, chato=.8))
        if forma == 'focinho': s.focinho(-26, lambda o: (o.ovo_(.034, (0, -.012, 0), 'b', (1, 1.15, .8)), o.ovo_(.012, (0, -.052, .014), 'noite', (1.3, .8, 1))))
        if forma == 'filtro': s.focinho(-27, lambda o: [o.torno([(-.006, .020), (.016, .022), (.022, .016), (.023, .001)], 10, (k*.028, -.004, 0), (k*.6, -1, -.1), cor='d') for k in (-1, 1)])
    if forma in ('oculos', 'voo', 'quadrado', 'sol'):
        R, r, e = dict(oculos=(17.5, 1.8, 9), voo=(21, 4.2, 9), quadrado=(17.5, 2.2, 9), sol=(18.5, 2., 9))[forma]; a = np.linspace(0, 2*np.pi, 17); w = (abs(np.cos(a))**5+abs(np.sin(a))**5)**-.2 if forma == 'quadrado' else 1.; lim = 1 if forma != 'sol' else np.where(np.sin(a) > .35, .35/np.maximum(np.sin(a), .35), 1.)
        for g in (1, -1):
            C = np.stack([g*(ox+np.cos(a)*R*w*(1.05)), np.sin(a)*R*.92*w*lim], 1); c0 = s.face(g*ox, 0, 0); y = min(s.face(x, z, e)[1] for x, z in C[::2])*.5+s.face(g*ox, 0, e+4)[1]*.5; P = np.array([[x, y+abs(x)*.16*(abs(x) > ox), c0[2]+z+5*(forma == 'sol')] for x, z in C]); t = s.tubo(P, r, 6, cor='d', volta=True); t['W'] = [CAB]*len(t['V'])
            if forma in ('voo', 'sol'): V = np.vstack([P[:-1].mean(0)-[0, 2.5, 0], P[:-1]]); n = len(P)-1; s._(V, [(0, 1+i, 1+(i+1) % n) for i in range(n)], None, None, 'c'); p = s.P[-1]; T = p['T']; p['T'] = np.where((np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]])[:, 1] > 0)[:, None], T[:, ::-1], T); p['W'] = [CAB]*len(V)
            oy = M.yy(D['orelha'][5][0]); q = P[0 if 1 else 8]; t = s.tubo([q, [g*(D['orelhax'][0]+10), (q[1]+oy)/2-4, q[2]+1], [g*(D['orelhax'][0]+9), oy+2, q[2]]], r*.9 if forma != 'voo' else 3.5, 5, cor='d' if forma != 'voo' else 'b', m=6); t['W'] = [CAB]*len(t['V'])
        q = s.face(0, 2, e+7); x = ox-R*1.02; t = s.tubo([[-x, y+2, q[2]], [0, y-2, q[2]+2], [x, y+2, q[2]]], r, 5, cor='d', m=5); t['W'] = [CAB]*len(t['V'])
    if forma == 'tapa-olho':
        a = np.linspace(0, 2*np.pi, 17)[:-1]; P = np.array([s.face(ox+np.cos(x)*16, np.sin(x)*(14+2*(np.sin(x) < 0)), 3) for x in a]); V = np.vstack([s.face(ox, 0, 11), P]); s._(V, [(0, 1+i, 1+(i+1) % 16) for i in range(16)], None, None, 'a'); p = s.P[-1]; T = p['T']; p['T'] = np.where((np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]])[:, 1] > 0)[:, None], T[:, ::-1], T); p['W'] = [CAB]*len(V)
        for L in ([(ox-10, 12), (0, 24), (-26, 34), (-44, 38)], [(ox+13, 8), (52, 16), (60, 20)]): t = s.tubo([s.face(x, z, 4) for x, z in L], 1.8, 5, cor='a', m=8); t['W'] = [CAB]*len(t['V'])
# ---- tronco, pernas e pes
def _liga(s):
    """consultas do corpo: a superficie do casaco e o peso copiado do ponto mais perto, para nada furar em movimento"""
    M = s.M; U = np.array([0, 0, 1.]); y1 = M.yb1
    def T(y, a, e=0., abre=0.): return M.tronco(y, a, e) if y < y1-5 else M.tronco(y1-5, a, e+abre*(y-y1+5))-U*(y-y1+5)
    def perto(pp):
        B = np.vstack([p.V for p in pp]); W = [w for p in pp for w in p.W]
        def f(V):
            V = np.asarray(V, float); d = (V**2).sum(1)[:, None]+(B**2).sum(1)-2*V@B.T; I = np.argpartition(d, 3, 1)[:, :3]; r = []
            for x, i in zip(d, I):
                q = 1/(np.maximum(x[i], 0)+4); q /= q.sum(); w = {}
                for j, y in zip(i, q):
                    for k, b in W[j].items(): w[k] = w.get(k, 0)+y*b
                r.append(w)
            return r
        return f
    s.T_ = T; s.MT = malha_tronco(M); s.w_cima = perto(s.MT); s.w_perna_ = perto([M.org[k] for k in ('bacia', 'perna', 'perna_e')])
    def w(V):
        a, b = s.w_cima(V), w_saia(M, V); r = []
        for v, p, q in zip(V, a, b): k = float(np.clip((s.sola-v[2]-y1+4)/34, 0, 1)); r.append({o: p.get(o, 0)*(1-k)+q.get(o, 0)*k for o in {*p, *q}})
        return r
    s.w_casaco = w; return s
def _folha(s, f, us, vs, area, W, e=1.4, forro='noite', u=None, beira=None, cor=None, liso=True, ar_volta=False):
    """pano aberto de duas faces: f(u, v, afastamento)"""
    k = int(np.argmin(abs(us-180))) if ar_volta else 0; partes = [(us[k:], (us[k:]-180)/360), (us[:k+1], .5+us[:k+1]/360)] if ar_volta else [(us, u)]   # aberta na frente: duas metades, para o desenho seguir o mapa
    for uu, uv in partes:
      for d, ar, co in ((e, area, cor), (-e, None, forro)):
        A = np.array([[f(x, v, d) for x in uu] for v in vs]); s.grade(A, ar, co, u=uv, v=vs if ar else None, liso=liso, volta=False); p = s.P[-1]; V, T = p['V'], p['T']; nf = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]); fora = V[T].mean(1)-[0, s.M.yy(s.M.D['ym']), 0]; fora[:, 2] = 0
        if (np.einsum('ij,ij->i', nf, fora).sum() > 0) != (d > 0): p['T'], p['U'] = T[:, ::-1], p['U'][:, ::-1]
        p['W'] = W(V)
    if beira:
        B = [f(us[0], v, 0) for v in vs]+[f(x, vs[-1], 0) for x in us[1:]]+[f(us[-1], v, 0) for v in vs[::-1][1:]]; t = s.tubo(B, beira, 5, cor='d'); t['W'] = W(t['V'])
def _manga(s, t0, t1, e, area='manga', beira=2.6, cor=None):
    M = s.M; n0 = len(s.P); s.volta_(lambda a, v, q: M.braco(t0+(t1-t0)*v, a, q), np.arange(-180, 180, 30.), np.linspace(0, 1, 7), area, s.w_cima, e, 1., beiras=(None, beira), cor=cor); s.par(n0)
VOLTA = np.arange(-180, 180, 12.)
def _correia(s, P, larg, m=30, esp=1.6, cor='d', area=None, W=None):
    """fita chata sempre deitada no corpo. larg = meia largura, numero ou lista"""
    P = curva(np.array(P, float), m); D = np.gradient(P, axis=0); D /= np.linalg.norm(D, axis=1)[:, None]; zt = s.M.zy(s.M.yt); N = np.stack([P[:, 0]*.55, P[:, 1]-s.M.yy(s.M.D['ym']), 0*P[:, 0]], 1); N /= np.linalg.norm(N, axis=1)[:, None]+1e-6; N[:, 2] = 1.6*np.clip((P[:, 2]-zt+22)/22, 0, 1)
    X = N-D*(D*N).sum(1)[:, None]; X /= np.linalg.norm(X, axis=1)[:, None]; Y = np.cross(D, X); g = np.interp(np.linspace(0, 1, m), np.linspace(0, 1, np.size(larg)), np.atleast_1d(larg))[:, None]; A = np.stack([P+Y*g+X*esp*.4, P+Y*g*.86+X*esp, P-Y*g*.86+X*esp, P-Y*g+X*esp*.4, P-Y*g-X*esp, P+Y*g-X*esp], 1)
    t = s.grade(A, area, cor, v=np.linspace(0, 1, m), fecha=True, tampas=True, liso=False); t['W'] = (W or s.w_cima)(t['V']); return t
def _gola(s, tipo):
    M = s.M; g = M.g; nk = M.p('Neck'); gt = np.array([M.tronco(M.yt+3, a, 2) for a in VOLTA]); W = lambda V: [{'Chest': .85, 'Neck': .15}]*len(V)
    if tipo == 'careca': t = s.tubo(gt*[.93, .93, 1]+[0, nk[1]*.07, 2], 4*g, 6, cor='d', volta=True, lado=(0, 0, 1)); t['W'] = W(t['V'])
    if tipo == 'alta':
        tp = gt*[.84, .84, 1]+[0, nk[1]*.16, 15*g]; A = np.array([gt, gt*.5+tp*.5+[0, 0, 1], tp, tp*[.9, .9, 1]-[0, 0, 4]]); s.grade(A, 'faixa', fecha=True, volta=False, liso=True); p = s.P[-1]; V, T = p['V'], p['T']; nf = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]); k = len(VOLTA)*4
        if np.einsum('ij,ij->i', nf[:k], V[T[:k]].mean(1)*[1, 1, 0]).sum() < 0: p['T'], p['U'] = T[:, ::-1], p['U'][:, ::-1]
        p['W'] = W(V); t = s.tubo(tp, 3*g, 6, cor='d', volta=True, lado=(0, 0, 1)); t['W'] = W(t['V'])
    if tipo == 'capuz':
        r = np.array([(7+13*np.clip((abs(a)-60)/90, 0, 1))*g for a in VOLTA]); C = gt*[.98, .98, 1]+np.array([[0, 0, 4+.5*x] for x in r]); C = np.vstack([C, C[:1]]); t = s.tubo(C, np.r_[r, r[0]], 8, 'faixa', m=31, volta=True, lado=(0, 0, 1)); t['W'] = W(t['V'])
    if tipo == 'cruz':                                   # as duas golas do quimono, uma sobre a outra
        for g_, e in ((1, 8), (-1, 11)): P = [s.T_(M.yt+4, g_*150, 3)+[0, 0, 4], s.T_(M.yt+4, g_*80, 4)+[0, 0, 4], s.T_(M.yt+14, g_*38, e), s.T_(M.yt+(M.yb-M.yt)*.45, g_*8, e), s.T_(M.yb-4, -g_*24, e)]; _correia(s, P, 9*g, 20, 2.)
def _camisa(s, forma):
    #            mangas ate, folga, barra alem do cinto, abre na frente, gola, folga da manga
    mg, e, barra, abre, gola, fm = dict(camiseta=(.46, 4.5, 16, 0, 'careca', 7), regata=(0, 4.5, 14, 0, None, 0), longa=(.95, 4, 12, 0, 'alta', 4.5), moletom=(.95, 9, 22, 0, 'capuz', 10), jaqueta=(.95, 9, 12, 13, 'alta', 8), colete=(0, 7, 12, 16, 'alta', 0), sobretudo=(.93, 9, 215, 13, 'alta', 9), vestido=(.30, 4.5, 190, 0, 'careca', 12), quimono=(.90, 6, 205, 0, 'cruz', 10))[forma]
    M = s.M; g = M.g; T = s.T_; yt, y1 = M.yt, M.yb1; h = y1-yt; cava = lambda a: float(np.interp(abs(a), [0, 30, 52, 72, 108, 128, 150, 180], [.10, .05, .05, .34, .34, .05, .03, .03])) if not mg else .006; longo = barra > 60
    so, sw = M.p('RightUpperArm')[2], M.p('RightHand')[2]; meio = lambda V: np.stack([0*V[:, 0]+.58, 0*V[:, 0]+.08], 1)
    def coberta(p, f):                                    # o que a roupa cobre ganha a cor dela: no ombro dobrado a malha de baixo pode apontar
        c = p.V[list(f)].mean(0)
        if 'manga' in p.nome: return mg > 0 and (so-c[2])/(so-sw) < mg-.08
        return not abre or abs(np.degrees(np.arctan2(c[0], -(c[1]-M.yy(M.D['ym']))))) > 38
    for p in s.MT:
        if p.nome == 'forro': s.veste(p, cor='noite'); continue
        for k in (1, 0):
            q = copy.deepcopy(p); q.F = [f for f in q.F if coberta(p, f) == bool(k)]; q.uvde = None
            if q.F: s.veste(q, *(('manga' if mg else 'tronco', meio) if k else (None, None, 'b')))
    n0 = len(s.P); s.veste(M.org['punho'], cor='b'); s.par(n0)
    fim = y1+(barra if not longo else 6); f = lambda a, v, q: T(yt+(fim-yt)*(cava(a)*(1-v)+v), a, q, .10); ef = lambda a, v: e+(3.5*np.sin(np.pi*min(v*1.0, 1))**2 if forma == 'moletom' else 0)
    lin = lambda V: np.clip((s.sola-V[:, 2]-yt)/(fim-yt), 0, 1)
    if not abre: s.volta_(f, VOLTA, np.linspace(0, 1, 9), 'tronco', s.w_casaco, ef, 1., beiras=(None if mg else 2.4, 2.6*g), vf=lin)
    else: us = np.linspace(abre, 360-abre, 29); _folha(s, lambda a, v, q: f((a+180) % 360-180, v, e+q), us, np.linspace(0, 1, 9), 'tronco', s.w_casaco, 1.6, 'c', beira=2.4*g, ar_volta=True)
    if longo:
        pr = dict(vestido=14, sobretudo=0, quimono=0)[forma]; fl = dict(vestido=.40, sobretudo=.24, quimono=.18)[forma]; sf = lambda a, v, q: T(y1-6+barra*v, a, e+q+(4*np.cos(G_(a*pr))*v if pr else 0), fl); a0 = abre or (6 if forma == 'quimono' else 0)
        if a0: us = np.linspace(a0, 360-a0, 31); _folha(s, lambda a, v, q: sf((a+180) % 360-180, v, q), us, np.linspace(0, 1, 7), 'saia', s.w_casaco, 1.6, 'c', beira=2.4*g, ar_volta=True)
        else: us = np.linspace(-180, 180, 57); _folha(s, sf, us, np.linspace(0, 1, 7), 'saia', s.w_casaco, 1.6, 'noite'); t = s.tubo([sf(a, 1, 0) for a in us], 2.4, 5, cor='d'); t['W'] = s.w_casaco(t['V'])
        q = s.volta_(lambda a, v, q: T(y1-26+(30 if forma == 'quimono' else 18)*v, a, q), VOLTA, [0., .5, 1.], 'faixa', s.w_casaco, e+5, e, beiras=(1.8, 1.8))
    if mg: bufa = forma == 'vestido'; larga = forma == 'quimono'; _manga(s, .0, mg, lambda a, v: fm*(1.1*np.sin(np.pi*np.clip(v*.85+.12, 0, 1)) if bufa else 1+1.9*v**2 if larga else 1-.25*v))
    if gola: _gola(s, gola)
    if forma == 'moletom':
        larg = lambda v: np.interp(v, [0, .45, 1], [26, 38, 38]); _folha(s, lambda x, v, q: T(yt+h*(.52+.34*v), x*larg(v), e+7+q), np.linspace(-1, 1, 9), np.linspace(0, 1, 6), None, s.w_cima, 1.2, 'd', cor='d')
        for k in (-1, 1): t = s.tubo([T(yt+8, k*16, e+9), T(yt+h*.18, k*13, e+7), T(yt+h*.32, k*12, e+6)], 1.8*g, 5, cor='creme', m=6); t['W'] = s.w_cima(t['V'])
def _perna_(s, v0, v1, e, area='perna', beira=2.6, cor=None, n=7):
    """tubo largo nas duas pernas; v = 0 na virilha e 1 na boca da bota"""
    M = s.M; z = M.org['perna'].V[:, 2]; ya, yd = s.sola-z.max()+14, s.sola-z.min(); n0 = len(s.P); s.volta_(lambda a, v, q: M.perna(ya+(yd-ya)*(v0+(v1-v0)*v), a, q), np.arange(-180, 180, 24.), np.linspace(0, 1, n), area, s.w_perna_, e, 1., beiras=(None, beira), cor=cor); s.par(n0)
QUADRIL = lambda V: np.stack([.5+0*V[:, 0], 0*V[:, 0]+.015], 1)   # o quadril usa a cor do alto da perna
def _bacia(s, e): s.veste(infla(s.M.org['bacia'], e, 'x'), 'perna', QUADRIL)
def _baixo(s, forma):
    M = s.M; g = M.g; T = s.T_; y1 = M.yb1; pv = M.org['perna'].V; zt, zb = pv[:, 2].max(), pv[:, 2].min(); az = lambda x, y: np.degrees(np.arctan2(x, -y))
    def pp(V): V = V if V[:, 0].mean() < 0 else V*[-1, 1, 1]; y = s.sola-V[:, 2]; o, i, f, t = [np.array([float(k(x)) for x in y]) for k in M.fp]; return np.stack([.5+az(V[:, 0]+(o+i)/2, V[:, 1]-np.array([M.yy(x) for x in (f+t)/2]))/360, (zt-V[:, 2])/(zt-zb)], 1)
    justa = forma in ('calca', 'jardineira')
    s.veste(M.org['bacia'], *(('perna', QUADRIL) if justa else (None, None, 'b')))
    ate = dict(larga=1., bermuda=.42, short=.18).get(forma, 0.)   # por baixo do pano largo, a perna tem a cor dele: nada claro aparece na virilha
    for k in ('perna', 'perna_e'):
        if justa or forma in ('saia', 'pregas', 'longa'): s.veste(M.org[k], 'perna', pp); continue
        for cima in (1, 0):
            q = copy.deepcopy(M.org[k]); q.F = [f for f in q.F if (q.V[list(f)][:, 2].mean() > zt-(zt-zb)*ate) == bool(cima)]; q.uvde = None
            if q.F: s.veste(q, *(('perna', QUADRIL) if cima else (None, None, 'b')))
    if justa: n0 = len(s.P); z0 = s.sola-zb; s.volta_(lambda a, v, q: M.perna(z0-22+18*v, a, q), np.arange(-180, 180, 24.), [0., .5, 1.], None, s.w_perna_, 4., 1., cor='d'); s.par(n0)
    if forma == 'larga': _bacia(s, 5); _perna_(s, 0, .93, lambda a, v: 7+11*np.sin(np.pi*min(v*1.05, 1))**.8-3*v, beira=5)
    if forma == 'bermuda': _bacia(s, 5); _perna_(s, 0, .50, lambda a, v: 6+8*v)
    if forma == 'short': _bacia(s, 5); _perna_(s, 0, .24, lambda a, v: 6+6*v, n=4)
    if forma in ('saia', 'pregas', 'longa'):
        L, fl, n, am = dict(saia=(150, .40, 9, 5), pregas=(135, .42, 24, 6), longa=(285, .26, 11, 8))[forma]; L *= g**.5; us = np.linspace(-180, 180, 97 if forma == 'pregas' else 61); sf = lambda a, v, q: T(y1-8+L*v, a, 5+q+am*v*(abs(((a*n/360) % 1)*2-1)*2-1 if forma == 'pregas' else np.cos(G_(a*n))), fl); _folha(s, sf, us, np.linspace(0, 1, 7), 'saia', lambda V: w_saia(M, V), 1.5, 'noite', liso=forma != 'pregas'); t = s.tubo([sf(a, 1, 0) for a in us], 2.4, 5, cor='d'); t['W'] = w_saia(M, t['V'])
    if forma == 'jardineira':
        us = np.linspace(-40, 40, 9); yb_ = M.yt+(y1-M.yt)*.36; bf = lambda a, v, q: T(yb_+(y1-yb_)*v, a*(.72+.28*v), 9+q); _folha(s, bf, us, np.linspace(0, 1, 6), None, s.w_casaco, 1.6, 'noite', beira=2.2, cor='b'); s.volta_(lambda a, v, q: T(y1-16+18*v, a, q), VOLTA, [0., .5, 1.], None, s.w_casaco, 8., 3., cor='b')
        n0 = len(s.P); P = [bf(-34, .03, 3), T(M.yt+(y1-M.yt)*.16, -38, 10), T(M.yt+5, -62, 9)+[0, 0, 3], T(M.yt+5, -125, 9)+[0, 0, 2], T(M.yt+(y1-M.yt)*.4, -160, 9), T(y1-12, -168, 9)]; _correia(s, P, 7*g, 24, 1.8, 'b'); q = bf(-34, .06, 6); t = s.torno([(-2, 5*g), (1, 5*g), (3, 3*g)], 8, q, (0, -1, 0), cor='d'); t['W'] = s.w_cima(t['V']); s.par(n0)
    if forma in ('saia', 'pregas', 'longa') or 'camisa' not in s.usa_ and forma != 'jardineira': s.volta_(lambda a, v, q: T(y1-9+12*v, a, q), VOLTA, [0., .5, 1.], None, lambda V: w_saia(M, V), 7.5, 2., cor='d')
def _pes(s, forma):
    M = s.M; bo = M.org['bota']; bt, bb = bo.V[:, 2].max(), bo.V[:, 2].min(); so = bo.V[bo.V[:, 2] > bt-30].mean(0); az = lambda x, y: np.degrees(np.arctan2(x, -y)); n0 = len(s.P); baixa = forma in ('tenis', 'sapato'); pf, pd = M.p('RightFoot'), M.p('RightToes')
    zc = bb+(bt-bb)*.44; pj = lambda V: np.stack([.5+az(V[:, 0]-so[0], V[:, 1]-so[1])/360, (bt-V[:, 2])/(bt-bb)], 1); W = lambda V: [{'RightFoot': 1.}]*len(V); WP = lambda V: M.w_perna(V)
    for alto in (0, 1) if baixa else (None,):             # calcado baixo: acima do tornozelo e meia
        q = copy.deepcopy(bo)
        if alto is not None: q.F = [f for f in q.F if (q.V[f][:, 2].mean() > zc) == bool(alto)]; q.uvde = None
        s.veste(q, *((None, None, 'b') if alto else ('pe', pj)))
    sl = M.org['sola']
    if forma in ('tenis', 'cano-alto', 'galocha', 'felpuda'): q = infla(sl, 3.2, 'x'); q.V = q.V*[1, 1, 1]; q.V[:, 2] = np.where(q.V[:, 2] > 8, q.V[:, 2]+6, np.maximum(q.V[:, 2], 0)); s.veste(q, cor='creme' if forma != 'galocha' else 'd')
    else: s.veste(sl, cor='noite')
    anel = lambda z, r, e, cor: (lambda t: t.update(W=WP(t['V'])))(s.tubo([M.perna(s.sola-z, a, e) for a in np.arange(-180, 180, 24.)], r, 6, cor=cor, volta=True, lado=(0, 0, 1)))
    topo = bt-4
    if baixa:
        anel(zc, 4.2*M.g, 2.5, 'd')
    if forma == 'tenis' or forma == 'cano-alto':
        d = un(pd-pf); d = un(d*[1, 1, 0]); l = np.cross([0, 0, 1.], d); F = bo.V
        def dorso(k):                                     # alto do pe, mais perto da ponta conforme k
            c = pf*(1-k)+pd*k; r = F[(abs((F-c)@d) < 9) & (abs((F-c)@l) < 9) & (F[:, 2] < zc)]; return np.array([c[0], c[1], r[:, 2].max()+1.2 if len(r) else c[2]+20])
        for k in (.38, .58, .78): c = dorso(k); t = s.tubo([c-l*11*M.g-[0, 0, 3.5], c+[0, 0, .8], c+l*11*M.g-[0, 0, 3.5]], 1.9, 5, cor='creme', m=5); t['W'] = W(t['V'])
    if forma == 'cano-alto': anel(topo, 4*M.g, 1.5, 'd'); q = M.perna(s.sola-(bb+(bt-bb)*.60), 270, 1.5); t = s.torno([(-2, 11), (1.5, 11), (3, 8)], 10, q, (-1, 0, 0), cor='creme'); t['W'] = WP(t['V'])
    if forma == 'bota': anel(topo, 4.5*M.g, 2, 'd'); q = M.perna(s.sola-(bb+(bt-bb)*.50), 0, 3); anel(bb+(bt-bb)*.52, 3., 1.5, 'c')
    if forma == 'galocha': s.volta_(lambda a, v, q: M.perna(s.sola-bt-4+26*v, a, q), np.arange(-180, 180, 24.), [0., .5, 1.], None, WP, lambda a, v: 7-3*v, 2., cor='d')
    if forma == 'felpuda': a = np.arange(0, 360, 20.); [anel(topo-4+i*13-10, 9*M.g, 2+2*(i == 0), 'creme') for i in (0, 1)]
    if forma == 'alta': yj = s.sola-M.org['joelheira'].V[:, 2].min(); s.volta_(lambda a, v, q: M.perna(yj-8+(s.sola-bt+12-yj+8)*v, a, q), np.arange(-180, 180, 24.), np.linspace(0, 1, 5), 'pe', WP, lambda a, v: 6+4*(1-v), 2., beiras=(3.6, None))
    if forma == 'sapato': d = un((pd-pf)*[1, 1, 0]); c = pf*.45+pd*.55; z = bo.V[(abs((bo.V-c)@d) < 9) & (bo.V[:, 2] < zc)][:, 2].max(); t = s.torno([(-2, 7), (1, 7), (2.5, 4)], 8, [c[0], c[1], z], (0, -.4, 1), cor='ouro'); t['W'] = W(t['V'])
    s.par(n0)
# ---- costas e pescoco
def _costas(s, forma):
    M = s.M; g = M.g; T = s.T_; yt, yb, y1 = M.yt, M.yb, M.yb1; h = yb-yt; ym = M.yy(M.D['ym']); PE = lambda V: [{'Chest': 1.}]*len(V); fora = 9*('camisa' in s.usa_)
    s.E['dorso'] = (T(yt+h*.42, 180, 5+fora), {'Chest': 1.}, 'costas', 0); s.E['asa'] = (T(yt+h*.26, 180, 4+fora)+[-13*g, 0, 0], {'Chest': 1.}, 'costas', 1)
    if forma in ('capa', 'capa-curta'):
        ss = np.linspace(-1, 1, 15); vs = np.linspace(0, 1, 11 if forma == 'capa' else 7); yf = s.sola-120 if forma == 'capa' else y1+30; wx = lambda y: np.interp(y, [yt, yt+40, yb, y1+120, s.sola-120], [48, 68, 86, 118, 150])*(g*.75+.25); base = lambda y: ym+float(M.tronco(min(y, yb), 180, 0)[1]-ym)+fora
        def cp(a, v, e): y = yt+4+(yf-yt-4)*v; w = max(float(wx(y)), abs(float(M.tronco(min(y, yb), 90, 0)[0]))*(.82+.25*v)); return np.array([a*w, max(base(y), base(yt+h*.5))+10+(72 if forma == 'capa' else 26)*v**1.05-20*abs(a)**2.4*(1-v*.3)+5*v*np.sin(a*np.pi*3.5)+e, M.zy(y-10*v*np.cos(a*np.pi*3.5)*v)])
        def wc(V): return [w_ for v, a, b in zip(V, M.w_tronco(V*[.4, 1, 1]), w_saia(M, V*[.22, 1, 1])) for k in [float(np.clip((s.sola-v[2]-yb)/60, 0, 1))] for w_ in [{o: a.get(o, 0)*(1-k)+b.get(o, 0)*k*.75+(o == 'Hips')*k*.25 for o in {*a, *b, 'Hips'}}]]
        for e, cor in ((1.6, None), (-1.6, 'c')): A = np.array([[cp(a, v, e) for a in ss] for v in vs]); q = s.grade(A, None if cor else 'capa', cor, liso=True, volta=False); nf = np.cross(q['V'][q['T'][:, 1]]-q['V'][q['T'][:, 0]], q['V'][q['T'][:, 2]]-q['V'][q['T'][:, 0]])[:, 1].sum(); q['T'], q['U'] = (q['T'][:, ::-1], q['U'][:, ::-1]) if (nf > 0) != (e > 0) else (q['T'], q['U']); q['W'] = wc(q['V'])
        C = [cp(-1, 0, 0), T(yt+5, -95, 6+fora)+[0, 0, 4], T(yt+9, -48, 6+fora)+[0, 0, 2], T(yt+h*.14, 0, 7+fora), T(yt+9, 48, 6+fora)+[0, 0, 2], T(yt+5, 95, 6+fora)+[0, 0, 4], cp(1, 0, 0)]; t = s.tubo(C, 5*g, 6, cor='d', m=26, lado=(0, 0, 1)); t['W'] = PE(t['V']); t = s.torno([(-5, 7), (0, 11), (5, 7), (7, 3)], 8, C[3], (0, -1, 0), cor='c'); t['W'] = PE(t['V'])
    if forma == 'cachecol':
        R = [M.tronco(yt+3, a, 2)*[1., 1., 1] for a in np.arange(-180, 181, 20)]
        for dz, k, r in ((8, .96, 12), (20, .84, 10)): t = s.tubo([p*[k, k, 1]+[0, 0, dz*g] for p in R], r*g, 8, 'faixa', m=37, lado=(0, 0, 1), volta=True); t['W'] = [{'Chest': .7, 'Neck': .3}]*len(t['V'])
        for a, L, q in ((16, .78, 14), (30, .56, 17)): _correia(s, [T(yt+4, a-6, 8+fora)+[0, 0, 8], T(yt+h*L*.35, a, q+fora), T(yt+h*L*.7, a+3, q+1+fora), T(yt+h*L, a+2, q+3+fora)], [12*g, 12*g, 13*g, 15*g], 12, 3.5, None, 'faixa')
    alca = lambda P, r=6, cor='d', m=30: _correia(s, P, r*g, m, 1.8, cor)
    if forma == 'mochila':
        f = .93+.07*g; R = roda((0, 0, 1), 180); s.em('dorso', lambda o: (o.placa(_esp(np.array([(-.115, -.15), (.115, -.15), (.135, -.02), (.110, .13), (0, .165), (-.110, .13), (-.135, -.02)])*f, 30), .062, .030, .030, (), 'bolsa', onde=(0, .055, 0), R=R, quad=(0, 0, .168*f), passo=.07), o.placa(_esp(np.array([(-.085, -.055), (.085, -.055), (.09, .03), (0, .055), (-.09, .03)])*f, 22), .030, .014, .012, (), cor='b', onde=(0, .112, -.075), R=R, passo=.06), [o.placa(np.array([(-.012, -.03), (.012, -.03), (.012, .03), (-.012, .03)]), .008, .004, .002, (), cor='ouro', onde=(x, .137, -.055), R=R, passo=.05) for x in (-.045, .045)], o.tubo([(-.13*f, .05, .185), (0, .055, .19), (.13*f, .05, .185)], .042, 9, cor='c', m=5)))
        n0 = len(s.P); alca([T(yt+h*.16, -152, 6+fora), T(yt+6, -105, 7+fora)+[0, 0, 3], T(yt+8, -58, 8+fora)+[0, 0, 1], T(yt+h*.26, -40, 8+fora), T(yt+h*.52, -48, 8+fora), T(yt+h*.74, -84, 7+fora), T(yt+h*.80, -140, 6+fora)]); s.par(n0)
    if forma == 'bolsa':
        alca([T(y1-8, 84, 9+fora), T(yt+h*.72, 40, 8+fora), T(yt+h*.34, -6, 8+fora), T(yt+10, -46, 8+fora), T(yt+5, -95, 8+fora)+[0, 0, 3], T(yt+h*.20, -148, 7+fora), T(yt+h*.62, 165, 7+fora), T(y1-10, 110, 8+fora)], 4.5, m=44); s.E['bolsa_'] = (T(y1+14, 96, 15+fora), {'Hips': .8, 'LeftUpperLeg': .2}, 'costas', 0); R = roda((0, 0, 1), 96)
        s.em('bolsa_', lambda o: (o.placa(_esp([(-.085, -.065), (.085, -.065), (.095, .02), (.085, .055), (-.085, .055), (-.095, .02)], 26), .034, .014, .014, (), 'bolsa', R=R, quad=(0, 0, .096), passo=.05), o.placa(_esp([(-.09, .058), (.09, .058), (.085, -.005), (0, -.028), (-.085, -.005)], 24), .010, .006, .003, (), cor='b', onde=R@np.array([0, -.036, 0]), R=R, passo=.05), o.torno([(-.004, .012), (.006, .012), (.010, .007)], 8, R@np.array([0, -.048, -.014]), R@np.array([0, -1., 0]), cor='ouro')))
    if forma == 'asas': s.em('asa', lambda o: (o.tubo([(0, 0, 0), (-.10, .05, .09), (-.24, .09, .13), (-.38, .10, .07)], [.020, .022, .018, .006], 7, cor='d', m=10), [o.lamina_((-.03-.050*i, .040+.008*i, .03+.085*np.sin(i*.42)), (-.22-.055*i, .10, -1+.085*i), .30+.016*i-.0035*i*i, .085, 'ab'[i % 2], (0, 1, 0), .008, 'pena') for i in range(8)], [o.lamina_((-.05-.065*i, .060+.006*i, .05+.07*np.sin(i*.55)), (-.25-.08*i, .10, -1+.10*i), .15, .07, 'c', (0, 1, 0), .008, 'pena') for i in range(5)]))
    if forma == 'aljava':
        d = un([.42, 0, 1]); s.em('dorso', lambda o: (o.tubo([np.array([0, .055, 0])-d*.20, np.array([0, .055, 0]), np.array([0, .055, 0])+d*.19], [.040, .050, .058], 10, 'bolsa', m=5), [o.anel(np.array([0, .055, 0])+d*z, r, .012, 'd', d, 12) for z, r in ((-.16, .046), (.17, .062))], [(o.cano([p, p+d*.15], .005, 5, None, 2, 'madeira'), [o.lamina_(p+d*.09, d, .07, .030, 'c', lado, .003, 'folha') for lado in ((0, 1, 0), (1, 0, -.42))]) for x, y in ((-.025, .04), (.022, .05), (0, .08)) for p in [np.array([x, y, 0])+d*.17]]))
        alca([T(yt+h*.75, -165, 7+fora), T(y1-16, -95, 8+fora), T(yt+h*.72, -40, 8+fora), T(yt+h*.34, 6, 8+fora), T(yt+10, 46, 8+fora), T(yt+5, 95, 8+fora)+[0, 0, 3], T(yt+h*.2, 155, 7+fora)], 5, m=40)
    if forma == 'laco':
        s.E['dorso'] = (T(y1-14, 180, 8+fora), {'Hips': 1.}, 'costas', 0)
        def no(o):
            n0 = len(o.P); o.laco((0, 0, 0), .12, 'a')
            for p in o.P[n0:]: p.update(V=p['V']*[1, -1, 1], T=p['T'][:, ::-1], U=p['U'][:, ::-1])
        s.em('dorso', no)
FORMAS = dict(chapeu=(_chapeu, 'bone aba explorador cartola bruxo gorro boina tricornio coroa tiara orelhas lenco capacete capuz'), rosto=(_rosto, 'meia inteira raposa boca bico focinho filtro oculos quadrado sol voo tapa-olho'), costas=(_costas, 'capa capa-curta cachecol mochila bolsa asas aljava laco'),
    camisa=(_camisa, 'camiseta regata longa moletom jaqueta colete sobretudo vestido quimono'), baixo=(_baixo, 'calca larga bermuda short saia pregas longa jardineira'), pes=(_pes, 'bota tenis cano-alto galocha felpuda alta sapato'))
COR = dict(copa='a', aba='a', rosto='a', tronco='a', manga='a', capa='a', saia='c', faixa='b', perna='b', pe='d', bolsa='a')
def roupa(nome, cores, pinta=None, enfeita=None, **pecas):
    ruim = [k for k, v in pecas.items() if k not in FORMAS or v not in FORMAS[k][1].split()]; assert not ruim, (nome, 'forma que nao existe', ruim); assert pecas.get('baixo', 'calca') == 'calca' or 'camisa' in pecas, (nome, 'esta parte de baixo pede camisa')
    def faz(M):
        s = Roupa(M, nome, cores); [s.pinta(k, lambda q, c=c: q.fundo(c)) for k, c in COR.items()]
        s.usa_ = [q for q in ROUPAS if pecas.get(q)]; {*s.usa_} & {'costas', 'camisa', 'baixo', 'pes'} and _liga(s)
        k, dy, z0 = M.cab_; c = lambda *p: (np.array(p)*k+[0, dy, z0])/(K*10); g = M.g; ch = {'Chest': 1.}; hh = (M.yb1-M.yt); tr = lambda y, a: M.tronco(M.yt+hh*y, a, 11.)
        s.E = dict(testa=(c(0, -1.50, 1.05), CAB, 'chapeu', 0), topo=(c(0, .06, 2.12), CAB, 'chapeu', 0), lado=(c(-1.48, .06, 1.0), CAB, 'chapeu', 1), peito=(tr(.38, 0), ch, 'camisa', 0), broche=(tr(.30, -32), ch, 'camisa', 0), cinto=(tr(.95, 0), {'Hips': .6, 'Spine': .4}, 'camisa', 0), quadril=(tr(.98, -88), {'Hips': 1.}, 'camisa', 1))
        for q in ROUPAS:
            if pecas.get(q): s.qual = q; s.usa.append(q); FORMAS[q][0](s, pecas[q])
        pinta and pinta(s); enfeita and enfeita(s); return s
    faz.nome = nome; return faz
SOME = dict(chapeu=(), rosto=(), costas=(), camisa=('casaco', 'forro', 'manga', 'punho', 'cinto', 'pelo', 'faixa', 'dragona', 'insignia', 'puxador', 'bolsa', 'aba', 'botaob', 'aro', 'lente', 'tira'), baixo=('bacia', 'perna', 'joelheira', 'bolsa', 'aba', 'botaob'), pes=('bota', 'sola'))
def corpo_de(n): M = Molde(n); m = pickle.load(open(f'{UN}/_dados/{n}.pkl', 'rb')); M.m_ = m; tp = np.array([m['tipos'][i] for i in m['TP']]); d = np.full(len(m['V']), '', dtype='<U12'); [d.__setitem__(np.unique(m['T'][(tp == q) & (m['TM'] == 0)]), q) for q in set(tp)]; M.cab_ = AC.norma(n, m['V']*K*10, d); return M
def cabelo_(s, m):
    if s.cabelo == 'sob': AC.acomoda(s.M.n)(m)
    if s.cabelo == 'casca': m['V'], m['W'] = cab(s.M, m)
    return m
def prova_(s, ang=(25, 155), W=330, H=640, zoom=None):
    sp = iu.spec_from_file_location('previa_arm', f'{UN}/armaduras/previa.py'); pv = iu.module_from_spec(sp); sp.loader.exec_module(pv); m = cabelo_(s, pickle.load(open(f'{UN}/_dados/{s.M.n}.pkl', 'rb'))); r, tex = pv.junta(m, [dict(s.parte(q), tex=s.m['tex']) for q in s.usa], {y for x in s.usa for y in SOME[x]})
    cy, e = zoom or (s.sola/2+15, H/(s.sola+150)); return np.concatenate([raster.render(r, tex, a, 0, cy, e, W, H, contorno=1.2, fundo=(232, 236, 242)) for a in ang], 1)
ESC = dict(chapeu=['Cabelo'], rosto=[], costas=[], camisa=['Casaco', 'Punhos', 'Bolsa'], baixo=['Calca', 'Bolsa'], pes=['Botas'])
def grava_(s):
    sp = iu.spec_from_file_location('exp_arm_r', f'{UN}/armaduras/exporta.py'); X = iu.module_from_spec(sp); sp.loader.exec_module(X); n = s.M.n; X.MOLDES[n] = s.M; X.AQ = AQ; im = io.BytesIO(); Image.fromarray(s.m['tex']).quantize(255, dither=0).save(im, 'PNG', optimize=True); png0 = X.png; X.png = lambda a: im.getvalue() if a is s.m['tex'] else png0(a)
    de = lambda q: 'capacete' if q == 'chapeu' else q     # o exportador so grava o cabelo arrumado junto do 'capacete'
    def cabelo(M, m): cabelo_(s, m); return m['V'], m['W']
    X.ESCONDE = {de(q): ESC[q] for q in s.usa}; X.forja = lambda q, *a, **k: s.parte(q); S = types.SimpleNamespace(PECAS={de(q): (lambda M, P, q=q: q) for q in s.usa}, ESCONDE=X.ESCONDE, Pinta=lambda M: None, cabelo=cabelo); sys.modules['materiais'] = types.SimpleNamespace(set_=lambda *a: S); r = 0
    for q in s.usa:
        with contextlib.redirect_stdout(io.StringIO()): X.peca('roupa/'+s.nome, n, de(q))
        f = f'{AQ}/saida/roupa/{s.nome}/{n}/{q}.glb'
        if q == 'chapeu':
            a = f.replace('chapeu.glb', 'capacete.glb'); g = X.abre(a); g.G['extras']['peca'] = g.G['scenes'][0]['extras']['peca'] = q
            for o in (*g.G['meshes'], *g.G['nodes'], *g.G['materials'], *g.G['images']): o['name'] = o['name'].replace('_capacete', '_chapeu')
            g.grava(f); os.remove(a)
        r += os.path.getsize(f)
    return r//1024
def corpo_(a):
    n, nomes, grava, neutra, i, N, de = a; M = corpo_de(n); r = []
    if neutra: import functools; L = [(x, roupa(x, '#f0ece4 #b9b0c9 #e58a5a #8d83a6', **{**(dict(camisa='camiseta') if q in ('baixo', 'costas') else {}), q: x}), q) for q in neutra for x in FORMAS[q][1].split()]
    else: R = __import__('receitas_'+de); L = [(f.nome, f, None) for f in R.todas() if not nomes or f.nome in nomes]
    for x, f, q in L[i::N]:
        try: s = f(M); s.monta(); z = q and dict(rosto=(810, 1.35), chapeu=(850, .8), costas=(560, .34), camisa=(560, .36), baixo=(380, .36), pes=(130, .8))[q]; r.append((x, prova_(s, dict(chapeu=(25, 120), rosto=(0, 50)).get(q, (20, 150)), *((230, 230) if q else (300, 560)), z), int(len(s.m['T'])), grava_(s) if grava else 0, q))
        except Exception as e: import traceback; print('QUEBROU', n, x, repr(e), traceback.format_exc().splitlines()[-3].strip()[-70:])
    return n, i, r
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    A = sys.argv[1:]; cs = [a[6:] for a in A if a.startswith('corpo=')]; neu = 'neutras' in A and ([q for q in ROUPAS if q in A] or list(ROUPAS)); cs = cs or (['feminino'] if neu else ['masculino', 'feminino', 'robusto']); no = [a for a in A if '=' not in a and a not in ('rapido', 'neutras', *ROUPAS)]; t0 = time.time(); N = max(1, 8//len(cs)) if not no else 1
    de = next((a[3:] for a in A if a.startswith('de=')), 'vestuario'); guia(Roupa, f'{AQ}/mapas/roupa.png', 'Roupa do treinador')
    with ProcessPoolExecutor(8) as ex: R_ = list(ex.map(corpo_, [(c, no, 'rapido' not in A and not neu, neu, i, N, de) for c in cs for i in range(N)]))
    for c in cs:
        rr = [r for n, i, r in R_ if n == c]; L = [r[i] for i in range(max(map(len, rr))) for r in rr if i < len(r)]
        for q in neu or [None]:
            l = [x for x in L if x[4] == q]; w, h = l[0][1].shape[1], l[0][1].shape[0]; co = min(4 if q else 6, len(l)); im = Image.new('RGB', (w*co, (h+24)*-(-len(l)//co)), '#e8ecf2'); d = ImageDraw.Draw(im)
            for i, x in enumerate(l): im.paste(Image.fromarray(x[1]), (i % co*w, i//co*(h+24))); d.text((i % co*w+w/2, i//co*(h+24)+h+12), x[0], font=fonte(18), fill='#3b2140', anchor='mm')
            im.save(f'{AQ}/_prova/' + (f'roupa_{q}_neutras.jpg' if q else f'{"roupas" if de == "vestuario" else de}_{c}.jpg'), quality=90)
        print(c, len(L), 'prontas,', min(x[2] for x in L), 'a', max(x[2] for x in L), 'triangulos,', max(x[3] for x in L), 'KB no maximo,', round(time.time()-t0), 's')
