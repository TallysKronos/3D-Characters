"""Acessorio camera_rastreador: a camera de camera_modelo.py com a alca, pendurada no peito e nas maos do tamer. Leva os proprios ossos e um clipe para cada clipe do tamer, como a capa: toque os dois juntos.
uso: python camera.py nome mede      -> _dados/nome_camera.json: como ela pende neste corpo, onde ficam olho, maos e dedos (antes de animar.py nome foto)
     python camera.py nome           -> acessorios/nome/camera_rastreador.glb (depois de animar.py); a conta dos clipes esta em camera_grava.py
     python camera.py nome previa saida.glb [clipe...] -> so espera e foto, rapido, para ver
nome: masculino, feminino, robusto; ou kael, kaela, bento, rubi, de leve/ (os clipes deles sao de foto_leve.py)"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS', '2')
import sys, json, math, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ); sys.path.append(os.path.join(AQ, '..', 'leve', 'acessorios'))
import camera_modelo as CM, balanco as B; from oficina import v3
un = B.un; FPS = 30; SUB = 6; NS = 8                    # NS: elos de cada lado da alca
L = lambda q: np.stack([-np.asarray(q, float)[..., 0], np.asarray(q, float)[..., 2], np.asarray(q, float)[..., 1]], -1)*.1       # unidade da oficina -> metros nos eixos do jogo
LUG = {'e': L((CM.ILHO[0], CM.ILHO[1], CM.ILHO[2])), 'd': L((-CM.ILHO[0], CM.ILHO[1], CM.ILHO[2]))}; QC = np.array([LUG['e'], LUG['d'], L((0, -1.5, -.02)), L((0, .24, -.42))]); MC = np.array([1., 1, 1.7, 1])
TOCA = np.array([L(q) for q in [(x, .25, z) for x in (-.6, 0, .6) for z in (-.38, 0, .3)]+[(x, -.1, -.42) for x in (-.6, 0, .6)]+[(0, .47, .43), (-.6, -.45, -.38)]+[(.40*math.sin(a), y, -.02+.40*math.cos(a)) for y in (-.6, -1.15, -1.7) for a in np.arange(0, 6.2, math.pi/3)]])
def rx(g): c, s = math.cos(math.radians(g)), math.sin(math.radians(g)); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def ry(g): c, s = math.cos(math.radians(g)), math.sin(math.radians(g)); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def rz(g): c, s = math.cos(math.radians(g)), math.sin(math.radians(g)); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
def encaixa(p, q=QC, m=MC):                              # giro e lugar que melhor levam os pontos q aos pontos p
    a, b = (m[:, None]*q).sum(0)/m.sum(), (m[:, None]*p).sum(0)/m.sum(); u, _, w = np.linalg.svd(((p-b)*m[:, None]).T@(q-a)); d = np.sign(np.linalg.det(u@w)); R = u@np.diag([1, 1, d])@w; return R, b-R@a
def fixa(M): u, _, w = np.linalg.svd(M); return u@np.diag([1, 1, np.sign(np.linalg.det(u@w))])@w
pasta = lambda n: f'{AQ}/acessorios/{n}' if n in ('masculino', 'feminino', 'robusto') else f'{AQ}/../leve/acessorios/{n}'
class Tamer(B.Tamer):
    """corpo animado. quadros(clipe) -> lista de dict(R, P dos ossos; pontos e normais da roupa no mundo)"""
    def __init__(s, n, novo=True):
        s.n = n
        if n in ('masculino', 'feminino', 'robusto'): import acessorios as A; arq = f'{AQ}/_dados/{n}_tpose.glb'; novo and A.tpose(n)      # so o processo principal regrava
        else: arq = f'{AQ}/../leve/animados/{n}_leve.glb'
        super().__init__(arq); s.an = {a['name']: a for a in s.G['animations']}; s.c = s.HB['chest']; s.h = s.HB['head']; s.cache = {}
        # faces de dentro da roupa (fundo de bolso, forro), viradas para o eixo do tronco: dariam contato falso
        q = s.V[s.F]; nn = un(np.cross(q[:, 1]-q[:, 0], q[:, 2]-q[:, 0]))[s.C]; x = (q[s.C]*s.Q[..., None]).sum(1); ei = s.P0[s.c]; r = un((x-ei)*[1, 0, 1]); k = ~s.braco & (x[:, 1] > s.P0[s.HB['hips']][1]-.12) & (x[:, 1] < s.P0[s.HB['neck']][1]-.02) & ((nn*r).sum(1) < -.15)
        s.C, s.Q, s.braco = s.C[~k], s.Q[~k], s.braco[~k]
    def quadros(s, nome):
        a = s.an[nome]; ex = a.get('extras', {}); n = max(s.G['accessors'][q['input']]['count'] for q in a['samplers']); K = {}; rz = np.zeros((n, 3)); o = []
        if 'avanco' in ex: rz[:, 2] = -np.array(ex['avanco'])
        if 'altura' in ex: rz[:, 1] = ex['altura']
        if 'raiz' in ex: q = np.array(ex['raiz']); rz[:, 2] = -q[:, 0]; rz[:, 1] = q[:, 1]
        for c in a['channels']:
            if c['target']['path'] != 'weights': K[c['target']['node'], c['target']['path']] = B.le(s.G, s.B, a['samplers'][c['sampler']]['output'])
        for f in range(n):
            g = lambda v: v[min(f, len(v)-1)]; R, P = s.mundo({i: B.mat(g(v)) for (i, c), v in K.items() if c == 'rotation'}, g(K[s.HB['hips'], 'translation']).astype(float)); V = np.zeros_like(s.V)
            for k in range(4): j = s.J[:, k]; V += s.W[:, k, None]*(np.einsum('nij,nj->ni', R[j], s.V-s.P0[j])+P[j])
            t = V[s.F]; nn = un(np.cross(t[:, 1]-t[:, 0], t[:, 2]-t[:, 0])); o.append(dict(R=R, P=P+rz[f], X=(t[s.C]*s.Q[..., None]).sum(1)+rz[f], N=nn[s.C]))
        return o
class Corpo:                                             # superficie do corpo num quadro, para saber quanto cada ponto esta perto ou dentro
    def __init__(s, X, N): s.X, s.N = X.astype('f4'), N.astype('f4'); s.o = s.X.mean(0) if len(X) else np.zeros(3, 'f4'); s.Y = s.X-s.o; s.q = (s.Y**2).sum(1)
    def falta(s, q, m, alc=.11):
        f = (q.reshape(-1, 3)-s.o).astype('f4')
        if not len(s.X): return np.zeros(q.shape[:-1]), np.zeros(q.shape)
        # ponto de lado para a face mais proxima esta fora, mesmo com a normal ao contrario
        D = s.q-2*f@s.Y.T; i = D.argmin(1); d = D[np.arange(len(f)), i]+(f*f).sum(1); h = ((f-s.Y[i])*s.N[i]).sum(1); r = np.sqrt(np.maximum(d, 0)); h = np.where((h < 0) & (-h < .6*r), r, h); return np.where(d < alc*alc, np.maximum(m-h, 0), 0).reshape(q.shape[:-1]), s.N[i].reshape(q.shape)
class Alca:
    """a alca em volta do pescoco: parte presa (sobre o ombro e atras) e, de cada lado, NS elos soltos ate a argola"""
    def __init__(s, t, q0):
        s.t = t; c = t.c; X, N = q0['X'][~t.braco], q0['N'][~t.braco]; R0, P0 = q0['R'][c], q0['P'][c]; o = lambda b: q0['P'][t.HB[b]]; ombro = o('leftUpperArm'); pesc = o('neck'); s.xo = abs(ombro[0])*.8
        K = Corpo(X, N); zc = pesc[2]+.004; g = (X[:, 1] > pesc[1]+.012) & (X[:, 1] < pesc[1]+.045) & (abs(X[:, 2]-zc) < .03); s.gola = min(abs(X[g][:, 0]).max() if g.any() else .06, abs(ombro[0])*.80); xs = max(s.gola+.020, abs(ombro[0])*.62); xa = min(.098, xs*.93)
        alto = lambda x, z: X[(abs(X[:, 0]+x) < .02) & (abs(X[:, 2]-z) < .02)][:, 1].max(); lim = lambda y, d, x: (lambda k: (X[k][:, 2]*d).max()*d)((abs(X[:, 1]-y) < .02) & (abs(abs(X[:, 0])-x) < .025))
        yb = pesc[1]-.010; ya = ombro[1]+.012; ct = np.array([[0, yb, lim(yb, 1, 0)+.02], [-xs*.55, yb+.004, lim(yb, 1, xs*.55)+.02], [-xs*.92, alto(xs*.92, zc+.055)+.02, zc+.055], [-xs, alto(xs, zc)+.02, zc], [-xs, alto(xs, zc-.045)+.02, zc-.045], [-xa, ya, lim(ya, -1, xa)-.012]]); u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(ct, axis=0), axis=1))]; m = 21; cam = np.stack([np.interp(np.linspace(0, u[-1], m), u, ct[:, k]) for k in range(3)], 1)
        for _ in range(160):                             # corda esticada por cima da roupa
            y = cam.copy(); y[1:-1] += .5*((cam[:-2]+cam[2:])/2-cam[1:-1]); y[0] = [0, max(yb, min(y[1][1]-.001, pesc[1]+.010)), y[1][2]]; f, nn = K.falta(y, .006, .06); y += np.minimum(f, .008)[:, None]*nn; y[-1, :2] = cam[-1, :2]; cam = y
        s.nuca = (cam-P0)@R0; s.anc = {'e': s.nuca[-1], 'd': s.nuca[-1]*[-1, 1, 1]}
    def ponto(s, l, R, P): return P+R@s.anc[l]
def elos(al, Q, cam, Ls, ini=None, voltas=1, bracos=False):
    """os elos soltos entre o ombro e a argola: corda leve, com peso, que se apoia no corpo. cam[f] = (R, P) da camera no espaco do peito. Devolve por quadro {lado: NS+1 pontos} no espaco do peito"""
    t = al.t; c = t.c; F = len(Q); el = Ls/NS; dt = 1/FPS/SUB; M = lambda q: (q['R'][c], q['P'][c]); pts = {l: np.array([T+R@LUG[l] for R, T in cam]) for l in 'ed'}; k = np.linspace(0, 1, NS+1)[:, None]
    x = {l: (ini[l] if ini else al.anc[l]*(1-k)+pts[l][0]*k).copy() for l in 'ed'}; x = {l: x[l]@M(Q[0])[0].T+M(Q[0])[1] for l in 'ed'}; v = {l: x[l]*0 for l in 'ed'}; o = [None]*F; co = {}
    def corpo(f):
        if f not in co: q = Q[f]; Rc, Pc = M(q); ce = Pc+Rc@cam[f][1]*.5; m = ((q['X']-ce)**2).sum(1) < .40**2; m &= True if bracos else ~t.braco; co[f] = Corpo(q['X'][m], q['N'][m])
        return co[f]
    def anda(a, b, u, x, v, folga=1.):
        Ra, Pa = M(Q[a]); Rb, Pb = M(Q[b]); R = fixa(Ra*(1-u)+Rb*u); P = Pa*(1-u)+Pb*u; vb = (Pb-Pa)*FPS*folga; K = corpo(b if u > .5 else a)
        for l in 'ed':
            y0 = x[l]; p0 = P+R@al.anc[l]; p1 = P+R@(pts[l][a]*(1-u)+pts[l][b]*u); w = vb+(v[l]-vb)*math.exp(-6*dt)+np.array([0, -9.8, 0])*dt; y = y0+w*dt
            for it in range(14):
                y[0] = p0; y[-1] = p1
                for par in (0, 1): i = np.arange(par, NS, 2); d = y[i+1]-y[i]; r = np.linalg.norm(d, axis=1, keepdims=True); z = d/np.maximum(r, 1e-6)*(r-el)*.5; y[i] += z; y[i+1] -= z
                d = y[2:]-y[:-2]; r = np.linalg.norm(d, axis=1, keepdims=True); z = d/np.maximum(r, 1e-6)*np.minimum(r-el*1.5, 0)*.25; y[:-2] += z; y[2:] -= z       # nao dobra em sanfona
                if it % 5 == 4: f, nn = K.falta(y, .006, .07); y += np.minimum(f, .012)[:, None]*nn*.8
            y[0] = p0; y[-1] = p1; w = (y-y0)/dt; n = np.linalg.norm(w-vb, axis=1, keepdims=True); v[l] = vb+(w-vb)*np.minimum(1, 4/np.maximum(n, 1e-6)); x[l] = y
        return x, v
    for _ in range(50 if ini is None else 0): x, v = anda(0, 0, 0., x, v, 0)
    g = lambda f: {l: (x[l]-M(Q[f])[1])@M(Q[f])[0] for l in 'ed'}; o[0] = g(0)
    for vv in range(voltas):
        if vv: d = M(Q[0])[1]-M(Q[-1])[1]; x = {l: x[l]+d for l in 'ed'}; o[0] = g(0)
        for f in range(F-1):
            for k in range(SUB): x, v = anda(f, f+1, (k+1)/SUB, x, v)
            o[f+1] = g(f+1)
    return o
# ---------------------------------------------------------------- medidas do corpo: como a camera pende, olho, maos
INCL = 56                                                # graus da lente para baixo, lidos no perfil da prancha

def balanca(al, d, a=0., b=0., f=0., y=0.):              # camera em repouso (d), mais: a = para longe do peito, b = para o lado, f = lente sobe, y = torce (graus). No espaco do peito
    m = (al.anc['e']+al.anc['d'])/2; lug = (LUG['e']+LUG['d'])/2; R0, T0 = d; A = rz(b)@rx(a); lu = T0+R0@lug; R = A@ry(y)@rx(f)@R0; return R, m+A@(lu-m)-R@lug
def pende(t, al, q):
    """argola a 81% da altura do pescoco, lente na inclinacao da prancha, costas da camera encostando no casaco"""
    c = t.c; Rc, Pc = q['R'][c], q['P'][c]; K = Corpo(q['X'][~t.braco], q['N'][~t.braco]); R = rx(-INCL); y = .81*q['P'][t.HB['neck']][1]
    for z in np.arange(-.5, -.02, .002):                 # vem de fora ate encostar
        T1 = np.array([0, y, z])-R@[0, LUG['e'][1], LUG['e'][2]]
        if K.falta(TOCA@R.T+T1, .004)[0].max() > 0: break
        T = T1
    R1, T1 = Rc.T@R, (T-Pc)@Rc; Ls = max(np.linalg.norm(T1+R1@LUG[l]-al.anc[l]) for l in 'ed')*1.004
    e = elos(al, [q, q], [(R1, T1)]*2, Ls)[0]; Ls2 = sum(np.linalg.norm(np.diff(e['e'], axis=0), axis=1)); e = elos(al, [q, q], [(R1, T1)]*2, max(Ls, min(Ls2, Ls*1.06)))[0]; return max(Ls, min(Ls2, Ls*1.06)), R1, T1, e
def simetriza(R, T, e):                                  # em repouso a camera fica no meio, sem torcer
    S = np.diag([-1., 1, 1]); R = fixa(R+S@R@S); T = T*[0, 1, 1]; m = (e['e']+e['d']*[-1, 1, 1])/2; return R, T, {'e': m, 'd': m*[-1, 1, 1]}
def base(d, u): d = un(d); u = un(u-d*(u@d)); return np.stack([d, u, np.cross(d, u)], 1)
def mao_R(l, d, n): s = 1 if l == 'left' else -1; return base(np.array(d, float), np.array(n, float))@base(np.array([-s, 0, 0.]), np.array([0, -1., 0])).T
DEDOS = ('Index', 'Middle', 'Ring', 'Little'); JUN = ('Proximal', 'Intermediate', 'Distal')
def garras(t):
    """encosta cada dedo na camera: procura as dobras que deixam a polpa na superficie sem entrar. Tudo no espaco da camera (metros)"""
    P0 = t.P0; HB = t.HB; fu = lambda x: CM.fundo(np.stack([-x[..., 0], x[..., 2], x[..., 1]], -1)*10)*.1; o = {}
    cfg = dict(right=dict(d=(-.16, .93, -.33), n=(-1, -.10, .10), junta=L((-.86, -.24, .17))), left=dict(d=(.80, .22, -.52), n=(-.16, 1, .10), palma=L((.02, -.88, -.44))))
    for l, g in cfg.items():
        s = 1 if l == 'left' else -1; H = P0[HB[l+'Hand']]; R = mao_R(l, g['d'], g['n']); Jt = lambda n_: P0[HB[l+n_]]-H; me = (Jt('IndexProximal')+Jt('LittleProximal'))/2; esp = .013*np.linalg.norm(me)/.104
        W = g['junta']-R@me if 'junta' in g else g['palma']-R@(me*.66+[0, -1.25*esp, 0]); dd = {}
        def ponta(n_): a, b = Jt(n_+'Intermediate'), Jt(n_+'Distal'); return b+(b-a)*.95
        for i, n_ in enumerate(DEDOS):
            a0, a1, a2 = (Jt(n_+q) for q in JUN); a3 = ponta(n_); r = .0078*np.linalg.norm(me)/.104; mel = None; dsp = L(CM.DISPARO)+[0, r*.9, 0]
            for ab in ((-14, -7, 0, 7) if l == 'right' and i == 0 else (0,)):
                for x in range(-15, 91, 5):
                    A = ry(-s*ab)@rz(s*x)
                    for y in range(0, 106, 5):
                        B1 = A@rz(s*y)
                        for z in (.35, .6, .85):
                            C = B1@rz(s*y*z); p1 = a0+A@(a1-a0); p2 = p1+B1@(a2-a1); p3 = p2+C@(a3-a2); k = np.array([0, .33, .66, 1])[:, None]; pts = np.concatenate([a0+(p1-a0)*k[1:], p1+(p2-p1)*k[1:], p2+(p3-p2)*k[1:]])@R.T+W; f = fu(pts)+r; ent = np.maximum(f-.0012, 0); cu = 4e5*(ent**2).sum()+.00002*(x*x+y*y)*.3
                            if l == 'right' and i == 0: cu += 3e4*((pts[-1]-dsp)**2).sum()
                            else: cu += 2.5e4*(f[-1]**2+f[-3]**2*.8+f[5]**2*.5+f[3]**2*.3)
                            if mel is None or cu < mel[0]: mel = (cu, x, y, y*z, ab, f.max(), f[-1])
            dd[n_] = [float(v) for v in mel[1:5]]; print(f'  {l:5} {n_:6} dobras {mel[1]:.0f} {mel[2]:.0f} {mel[3]:.0f} abre {mel[4]:.0f}  entra {max(0, mel[5])*1000:.1f} mm  ponta a {-mel[6]*1000:.1f} mm')
        a0, a1, a2 = (Jt('Thumb'+q) for q in JUN); a3 = a2+(a2-a1)*1.1; r = .0092*np.linalg.norm(me)/.104; alvo = L((-.46, .25, .12))+[0, 0, r] if l == 'right' else L((.40, -.70, .10))+[-r, 0, 0]; rg = np.random.default_rng(3); mel = None; cen = np.zeros(5); lar = np.array([55, 55, 40, 45, 30.])
        for volta in range(6):
            for x in cen+rg.normal(size=(2500, 5))*lar:
                x = np.clip(x, [-80, -80, -60, -20, -10], [80, 80, 60, 70, 60]); ax = un(np.cross(a2-a1, [0, -1., 0])); A = rx(x[2])@ry(x[0])@rz(x[1]); E = lambda g: (lambda K, h: np.eye(3)+math.sin(h)*K+(1-math.cos(h))*K@K)(np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]), math.radians(g)); B1 = A@E(x[3]); C = B1@E(x[4]); p1 = a0+A@(a1-a0); p2 = p1+B1@(a2-a1); p3 = p2+C@(a3-a2); pts = np.array([p1, (p1+p2)/2, p2, (p2+p3)/2, p3])@R.T+W; f = fu(pts)+r; cu = 4e5*(np.maximum(f-.001, 0)**2).sum()+1.6e4*((p3@R.T+W-alvo)**2).sum()+.0012*(x*x).sum()*.35
                if mel is None or cu < mel[0]: mel = (cu, x, f, A, E(x[3]), E(x[4]), p3@R.T+W)
            cen = mel[1]; lar = lar*.5
        dd['Thumb'] = [B.quat(m).tolist() for m in mel[3:6]]; print(f'  {l:5} polegar {np.round(mel[1])} entra {max(0, mel[2].max())*1000:.1f} mm  a {np.linalg.norm(mel[6]-alvo)*1000:.0f} mm do alvo'); o[l] = dict(punho=W.tolist(), d=list(map(float, g['d'])), n=list(map(float, g['n'])), dedos=dd)
    return o
def mede(n):
    t = Tamer(n); q0 = t.quadros('espera')[0]; al = Alca(t, q0); L0, R, T, e = pende(t, al, q0); R, T, e = simetriza(R, T, e); g = np.degrees(math.asin(-(R@[0, 0, -1.])[1])); print(n, f'alca {L0*100:.1f} cm de cada lado; lente {g:.0f} graus para baixo; argola a {(T+R@LUG["e"])[1]+q0["P"][t.c][1]:.2f} m')
    # olho esquerdo: ponto da superficie, no espaco da cabeca
    G, Bi = t.G, t.B; eo = next((i for i, x in enumerate(G['nodes']) if x.get('name') == 'LeftEye'), None); V = []; nm = lambda p: G['materials'][p['material']].get('name', '').lower(); pos = lambda p: B.le(G, Bi, p['attributes']['POSITION']).astype(float)[np.unique(B.le(G, Bi, p['indices']))]
    for x in G['nodes']:
        if x.get('name') in ('Rosto', 'Face'):
            V = np.concatenate([pos(p) for p in G['meshes'][x['mesh']]['primitives']])
            if eo is None: ey = np.concatenate([pos(p) for p in G['meshes'][x['mesh']]['primitives'] if 'iris' in nm(p)]); ey = ey[ey[:, 0] < 0]; ey = (ey.min(0)+ey.max(0))/2+[0, 0, .012]       # leve/: olho sem osso, vale o centro da iris
            else: ey = t.P0[eo]
    k = (abs(V[:, 0]-ey[0]) < .02) & (abs(V[:, 1]-ey[1]) < .012) & (V[:, 2] < ey[2]); olho = np.array([ey[0], ey[1], V[k][:, 2].min()])-t.P0[t.h]
    d = dict(alca=L0, R=R.tolist(), T=T.tolist(), elos={l: v.tolist() for l, v in e.items()}, olho=olho.tolist(), ocular=L(CM.OLHO).tolist(), maos=garras(t)); json.dump(d, open(f'{AQ}/_dados/{n}_camera.json', 'w')); return d
if __name__ == '__main__':
    n = sys.argv[1]
    if 'mede' in sys.argv: mede(n)
    else: import camera_grava as G; G.gera(n, (['espera', 'foto_levar', 'foto_mirar', 'foto_clicar', 'foto_baixar']+sys.argv[4:]) if 'previa' in sys.argv else None, sys.argv[3] if 'previa' in sys.argv else None)
