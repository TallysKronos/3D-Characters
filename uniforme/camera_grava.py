"""Um clipe da camera para cada clipe do tamer, e o arquivo. Chamado por camera.py.
Pendurada, a camera e um pendulo preso nos ombros: a = para longe do peito, b = para o lado, f = lente sobe. O desvio do corpo, do chao e da parede e escolhido no clipe inteiro de uma vez, entao nao treme. Nas maos, ela segue a mao direita."""
import sys, json, math, os, numpy as np
import camera as C, camera_modelo as CM, balanco as B, animar
from camera import L, LUG, rx, ry, rz, fixa, un, FPS, NS; from oficina import v3
AQ = C.AQ; SENTADO = ('montado', 'montado_andar', 'montado_correr'); VENTO = dict(correr=3.1, montado_correr=3.2, andar=.9, montado_andar=1.); W0, AMORT = 6.2, .34
GRA, GRF, GRB = np.arange(0, 85, 7.), np.arange(-30, 76, 15.), np.array([-18, 0, 18.]); EST = np.array([(a, b, f) for a in GRA for b in GRB for f in GRF]); PT = np.r_[C.TOCA[[0, 2, 3, 5, 6, 8, 10, 12, 13]], C.TOCA[14:20:2], C.TOCA[20:]]
EST0 = EST; ESTP = np.array([(a, b, f) for a in (0, 7, 14, 21, 35, 50, 66, 84) for b in (-66, -54, -42, -30, -18, 0, 18, 30, 42, 54, 66) for f in (-40, -25, -10, 0, 20, 40, 65)], float)
QUIETO = ('robusto', 'bento')                            # a barriga ja encosta no muro: de lado tambem nao cabe, e balancar so chamaria atencao
def escolhas(n, ex): global EST; EST = ESTP if 'parede' in ex and n not in QUIETO else EST0        # entre o peito e a parede nao cabe: ai ela pode escorregar para o lado, com a lente para baixo
suave = lambda t: (lambda t: t*t*(3-2*t))(np.clip(t, 0, 1))
def pendulo(al, Q, nome, ex):
    """angulos (a, b, f) por quadro, so da fisica"""
    c = al.t.c; F = len(Q); rep = bool(ex.get('repete')); Rc = np.array([q['R'][c] for q in Q]); m = (al.anc['e']+al.anc['d'])/2; p = np.array([q['P'][c]+q['R'][c]@m for q in Q]); dt = 1/FPS
    if rep: q = np.concatenate([p[-6:-1]-(p[-1]-p[0]), p, p[1:6]+(p[-1]-p[0])]); ac = np.gradient(np.gradient(animar.liso(q, 3), dt, axis=0), dt, axis=0)[5:-5]
    else: ac = np.gradient(np.gradient(animar.liso(p, 5), dt, axis=0), dt, axis=0)
    ac = np.clip(ac, -26, 26); g = np.einsum('fji,j->fi', Rc, [0, -1., 0]); up = np.clip(-g[:, 1]*1.8-.1, 0, 1); lo = np.einsum('fji,fj->fi', Rc, -ac); g0 = g[0]*0+Q0G
    ea = np.clip(np.arctan2(-g[:, 2], np.maximum(-g[:, 1], .25))-math.atan2(-g0[2], -g0[1]), -.1, 1.0)*up; eb = np.clip(np.arctan2(g[:, 0], np.maximum(-g[:, 1], .25)), -.7, .7)*up; vento = VENTO.get(nome, 0.)*.012
    x = animar.oscila(np.stack([lo[:, 0], -lo[:, 2]], 1)/.30*.75, np.stack([eb, ea-vento], 1), dt, W0, AMORT, rep, np.array([0, 1.]), .75); f = animar.oscila(np.stack([lo[:, 0]*0, -lo[:, 2]*.5-lo[:, 1]*.8], 1)/.12*.35, np.stack([eb*0, ea*.25], 1), dt, 9.5, .30, rep, None, .5); return np.degrees(np.stack([x[:, 1], x[:, 0], f[:, 1]], 1))
def desvia(al, d, Q, s, ex):
    """empurra a camera para fora do corpo so o preciso"""
    c = al.t.c; F = len(Q); rep = bool(ex.get('repete')); m = (al.anc['e']+al.anc['d'])/2; lug = (LUG['e']+LUG['d'])/2; R0, T0 = d; piso = not ex.get('assento') and 'parede' not in ex; cu = np.zeros((F, len(EST))); fundo = np.zeros((F, len(EST)))
    for i, q in enumerate(Q):
        S = np.clip(EST+s[i], [-6, -60, -70], [125, 60, 120]); R = []; T = []
        for a, b, f in S: r, t = C.balanca(al, d, a, b, f, b*.4); R.append(r); T.append(t)
        R, T = np.array(R), np.array(T); Rc, Pc = q['R'][c], q['P'][c]; x = (np.einsum('gij,nj->gni', R, PT)+T[:, None])@Rc.T+Pc; ce = Pc+Rc@(m+[0, -.2, -.15]); k = ((q['X']-ce)**2).sum(1) < .36**2; e = C.Corpo(q['X'][k], q['N'][k]).falta(x, .001, .10)[0]
        if piso: e = np.maximum(e, .006-x[..., 1])
        if 'parede' in ex: e = np.maximum(e, np.where(x[..., 1] < ex.get('borda', 9.)-.005, np.minimum(-ex['parede']+.006-x[..., 2], ex.get('borda', 9.)-x[..., 1]), 0))
        e = np.maximum(e, 0); fundo[i] = e.max(1); cu[i] = 9e5*np.minimum(e, .06).__pow__(2).mean(1)+60*(e.max(1)*100)**1.5+(EST**2*[.020, .05, .010]).sum(1)
    dif = ((EST[:, None]-EST[None])*[1, 1, .6]); M = .10*(dif**2).sum(-1); q = np.concatenate([cu[:-1]]*3) if rep else cu; D = q[0].copy(); V = np.zeros(q.shape, int)
    for f in range(1, len(q)): t = D[:, None]+M; V[f] = t.argmin(0); D = t.min(0)+q[f]
    o = np.zeros(len(q), int); o[-1] = D.argmin()
    for f in range(len(q)-1, 0, -1): o[f-1] = V[f, o[f]]
    a = EST[o]; k = np.arange(-6, 7); w = np.exp(-.5*(k/2.)**2); w /= w.sum()
    if rep: n = F-1; a = np.stack([sum(z*a[n+(np.arange(F) % n)+i, j] for i, z in zip(k, w)) for j in range(3)], 1); fo = fundo[np.arange(F) % (F-1), o[(F-1)+np.arange(F) % (F-1)]]
    else: b = np.pad(a, ((6, 6), (0, 0)), 'edge'); a = sum(z*b[6+i:6+i+F] for i, z in zip(k, w)); fo = fundo[np.arange(F), o]
    return s+a, fo
def segura(x, ex, F):
    sg = ex.get('segura')
    if sg:
        a, b = (int(round(k*FPS)) for k in sg); b = min(b, F-1); dif = x[a]-x[b]
        for f in range(a, F): x[f] = x[f]+dif*(suave((f-a)/(b-a)) if f <= b else suave(max(0, 1-(f-b)/9)))
    return x
def nas_maos(t, q, D):                                   # camera a partir do osso da mao direita, no mundo
    g = D['maos']['right']; h = t.HB['rightHand']; R = q['R'][h]@C.mao_R('right', g['d'], g['n']).T; return R, q['P'][h]-R@np.array(g['punho'])
def guardado(n, nome, t, D):                             # so refaz o clipe que mudou: a chave junta o clipe, a malha, a pose da camera e as contas daqui
    escolhas(n, t.an[nome].get('extras', {})); import hashlib, tempfile, inspect; h = hashlib.md5(t.V.tobytes()+json.dumps([D['R'], D['T'], D['alca'], t.an[nome].get('extras', {})]).encode()+''.join(inspect.getsource(f) for f in (pendulo, desvia, C.balanca, C.Corpo)).encode()+EST.tobytes()+PT.tobytes()+repr((W0, AMORT, VENTO)).encode())
    for q in t.an[nome]['samplers']: h.update(B.le(t.G, t.B, q['output']).tobytes())
    p = os.path.join(tempfile.gettempdir(), 'camera_rastreador'); os.makedirs(p, exist_ok=True); return f'{p}/{h.hexdigest()}.npz'
def um(a):
    n, nome = a; t, al, D, d = prepara(n); arq = guardado(n, nome, t, D)
    if os.path.exists(arq): z = np.load(arq); return nome, z['s'], z['fo']
    Q = t.quadros(nome); ex = t.an[nome].get('extras', {}); F = len(Q); s = pendulo(al, Q, nome, ex); s, fo = desvia(al, d, Q, s, ex); np.savez(arq, s=s, fo=fo); return nome, s, fo
def prepara(n, novo=False):
    global Q0G
    if getattr(prepara, 'n', None) != n: t = C.Tamer(n, novo); q0 = t.quadros('espera')[0]; D = json.load(open(f'{AQ}/_dados/{n}_camera.json')); prepara.r = (t, C.Alca(t, q0), D, (np.array(D['R']), np.array(D['T']))); prepara.n = n; Q0G = q0['R'][t.c].T@np.array([0, -1., 0])
    return prepara.r
def alca_de(a):                                          # elos de um clipe; roda em outro processo
    import hashlib, inspect; n, nome, cam, ini, voltas = a; t, al, D, d = prepara(n); h = hashlib.md5(b''.join(np.round(np.asarray(x, float), 7).tobytes() for q in cam for x in q)+b''.join(np.round(ini[l], 7).tobytes() for l in 'ed')+al.nuca.tobytes()+(repr((voltas, NS, C.SUB))+inspect.getsource(C.elos)).encode()); arq = f'{guardado(n, nome, t, D)[:-4]}_{h.hexdigest()[:12]}_alca.npy'
    if os.path.exists(arq): z = np.load(arq); return nome, [dict(e=q[0], d=q[1]) for q in z]
    o = C.elos(al, t.quadros(nome), cam, D['alca'], ini, voltas, bracos=not nome.startswith('foto_')); np.save(arq, np.array([[q['e'], q['d']] for q in o])); return nome, o
VIZ = {k: v for k, v in animar.VIZ.items() if k not in ('pular', 'aterrissar')}      # transicoes: de que clipe saem e em qual entram
def calcula(n, so=None):
    from concurrent.futures import ProcessPoolExecutor
    t, al, D, d = prepara(n, True); an = {k: a.get('extras', {}) for k, a in t.an.items() if not so or k in so}; foto = [k for k in an if k.startswith('foto_')]; res = {}; S = {}; cam = {}
    with ProcessPoolExecutor(3) as p:
        for nome, s, fo in p.map(um, [(n, k) for k in sorted((k for k in an if k not in foto), key=lambda k: -max(t.G['accessors'][q['input']]['count'] for q in t.an[k]['samplers']))]): S[nome] = s; res[nome] = fo
        S['espera'] = S['espera']-S['espera'][0]
        def une(x, y, ini): F = len(x); m = min(12, F//2); k = suave(1-np.arange(F)/m) if ini else suave((np.arange(F)-(F-1-m))/m); return x+(y-(x[0] if ini else x[-1]))*k[:, None]
        ini = {k: 'cair' if k == 'aterrissar' else 'escalar_parado' if k == 'subir_borda' else 'dano_critico' if k == 'levantar' else VIZ[k][0] if k in VIZ and VIZ[k][0] != 'espera' else None for k in S if not an[k].get('repete')}; 
        if 'escalar' in S: S['escalar_parado'] = une(une(S['escalar_parado'], S['escalar'][0], True), S['escalar'][0], False)
        for k in sorted(ini, key=lambda k: k != 'dano_critico'):
            z = np.zeros(3) if ini[k] is None else S[ini[k]][-1 if k == 'levantar' else 0]; S[k] = segura(une(S[k], z, True), an[k], len(S[k]))
            if k != 'dano_critico': S[k] = une(S[k], S['cair'][0] if k == 'pular' else S[VIZ[k][1]][0] if k in VIZ else np.zeros(3), False)
        for k, s in S.items(): cam[k] = [C.balanca(al, d, a, b, f, b*.4) for a, b, f in s]
        for k in foto:
            Q = t.quadros(k); F = len(Q); o = []
            for f, q in enumerate(Q):
                tt = f/FPS; Rc, Pc = q['R'][t.c], q['P'][t.c]; R, P = nas_maos(t, q, D); m = Rc.T@R, (P-Pc)@Rc
                if k == 'foto_levar' and tt < an[k]['pega']-1e-3: m = d
                if k == 'foto_baixar' and tt > an[k]['solta']+1e-3: u = tt-an[k]['solta']; z = suave(u/.13)*suave((F-1-f)/8)*math.exp(-3.6*u); m = C.balanca(al, d, 9*z*abs(math.sin(7*u)), 5*z*math.sin(7*u+.4), 13*z*math.sin(10*u))
                o.append(m)
            cam[k] = o
        i0 = {l: np.array(v) for l, v in D['elos'].items()}; J = lambda ks, i, v=1: dict(p.map(alca_de, [(n, k, cam[k], i[k] if isinstance(i, dict) and k in i else i0, v if isinstance(v, int) else v[k]) for k in ks])); E = {}
        ciclos = [k for k in cam if an[k].get('repete')]; E.update(J(ciclos, {}, {k: 2 if k in ('espera', 'foto_mirar') else 4 for k in ciclos}))
        for k in ciclos:                                 # fecha a emenda
            F = len(E[k]); dif = {l: E[k][0][l]-E[k][-1][l] for l in 'ed'}; E[k] = [{l: e[l]+dif[l]*(f/(F-1)-.5) for l in 'ed'} for f, e in enumerate(E[k])]
        rep = E['espera'][0]; olho = E['foto_mirar'][0]; E_ = lambda k: E[k][0] if k in E else rep; inicio = {**{k: E_(a) for k, (a, b) in VIZ.items() if k in cam}, 'aterrissar': E_('cair'), 'subir_borda': E_('escalar_parado'), 'foto_clicar': olho, 'foto_baixar': olho}; fim = {**{k: E_(b) for k, (a, b) in VIZ.items() if k in cam}, 'pular': E_('cair'), 'foto_levar': olho, 'foto_clicar': olho}
        resto = [k for k in cam if k not in ciclos and k != 'levantar']; E.update(J(resto, {k: inicio.get(k, rep) for k in resto})); E.update(J(['levantar'], dict(levantar=E['dano_critico'][-1])) if 'levantar' in cam else {})
    for k in resto+['levantar']*('levantar' in cam):
        F = len(E[k]); x = {l: segura(np.array([e[l] for e in E[k]]), an[k], F) for l in 'ed'}; m = min(12, F//2)
        if k != 'dano_critico':
            for l in 'ed': u = suave((np.arange(F)-(F-1-m))/m)[:, None, None]; x[l] = x[l]*(1-u)+fim.get(k, rep)[l]*u
        E[k] = [{l: x[l][f] for l in 'ed'} for f in range(F)]
    for k in E:                                          # as pontas ficam exatamente no ombro e na argola
        for f, e in enumerate(E[k]):
            R, T = cam[k][f]
            for l in 'ed': z = T+R@LUG[l]-e[l][-1]; e[l] = e[l]+np.linspace(0, 1, NS+1)[:, None]**2*z; e[l][0] = al.anc[l]
    return t, al, D, d, an, cam, E, res
def quadros_alca(x, w0, w1, ant=None, fixo=None):
    """giro de cada elo (colunas: rumo, largura, normal), sem torcer no caminho; o que falta de torcao ate a argola se reparte"""
    d = un(np.diff(x, axis=0)); W = []; w = un(w0-d[0]*(w0@d[0]))
    for i in range(len(d)): w = w if i == 0 else B.leva(d[i-1], d[i])@w; w = un(w-d[i]*(w@d[i])); W.append(w)
    z = un(w1-d[-1]*(w1@d[-1])); g = math.atan2(np.cross(W[-1], z)@d[-1], W[-1]@z); g = g if ant is None else g+2*math.pi*round((ant-g)/(2*math.pi)); g = g if fixo is None else fixo; o = []
    for i, w in enumerate(W): h = g*(i/(len(d)-1)); w = w*math.cos(h)+np.cross(d[i], w)*math.sin(h); o.append(np.stack([d[i], w, np.cross(d[i], w)], 1))
    return o, g
def malha(al, D, d):
    """camera pendurada e alca, no espaco do peito, na unidade da oficina; devolve a peca e o peso de cada ponto"""
    p = CM.monta(); inv = lambda q: np.stack([-q[..., 0], q[..., 2], q[..., 1]], -1)*10; A = np.array([[-1., 0, 0], [0, 0, 1], [0, 1, 0]]); R, T = d; Ro = A.T@R@A; To = inv(T); p.F = [([Ro@q+To for q in P], *r) for P, *r in p.F]; nc = len(p.F); PE = [(q, 'Camera', None) for P, *_ in p.F for q in P]; peso = []
    e0 = {l: np.array(v) for l, v in D['elos'].items()}; x1 = R@np.array([1., 0, 0]); fr = {l: quadros_alca(e0[l], np.array([1., 0, 0]), x1)[0] for l in 'ed'}; esp = .0022
    nu = al.nuca[::2] if len(al.nuca) % 2 else np.r_[al.nuca[:1], al.nuca[1::2]]; nu = nu*np.r_[0, np.ones(len(nu)-1)][:, None]+np.r_[1, np.zeros(len(nu)-1)][:, None]*(nu*[0, 1, 1]); S = np.array([-1, 1, 1]); eixo = np.r_[nu[::-1]*S, nu[1:]]; m = len(eixo)   # do ombro direito ao esquerdo, pela nuca
    t = un(np.gradient(eixo, axis=0)); cen = np.array([0, eixo[:, 1].min()-.02, eixo[:, 2].mean()]); k_ = [float(suave((abs(q[0])/abs(eixo[0][0])-.25)/.75)) for q in eixo]; fora = [np.array([0, .10, 1.])*(1-k)+un(np.array([0, (q-cen)[1], (q-cen)[2]]))*k for q, k in zip(eixo, k_)]; linhas = []
    for q, tt, f in zip(eixo, t, fora): f = un(f-tt*(f@tt)); w = np.cross(f, tt); linhas.append((q, w, f, .0150, [(0, 1.)]))
    def linha(l, i):                                     # elo i do lado l
        F_ = fr[l]; a, b = F_[max(0, i-1)], F_[min(NS-1, i)]; w = un(a[:, 1]+b[:, 1]); f = un(a[:, 2]+b[:, 2]); f = f if f[2] < 0 else -f; ix = lambda k: 1+(0 if l == 'e' else NS)+k+1; pe = [(0, .5), (ix(0), .5)] if i == 0 else [(1, 1.)] if i == NS else [(ix(i-1), .5), (ix(i), .5)]; return e0[l][i], w, f, .0150 if i < NS-2 else .0075, pe
    esq = [linha('e', i) for i in range(1, NS+1)]; dir_ = [linha('d', i) for i in range(1, NS+1)]; ad = {'e': m-1, 'd': 0}
    for l, k in ad.items(): q, w, f, g, pe = linhas[k]; w2, f2 = fr[l][0][:, 1], fr[l][0][:, 2]; f2 = f2 if f2@f > 0 else -f2; w2 = w2 if w2@w > 0 else -w2; linhas[k] = (q, un(w+w2), un(f+f2), g, pe)
    tudo = dir_[::-1]+linhas+esq; ref = tudo[len(dir_)][1]; cant = []
    for q, w, f, g, pe in tudo: w = w if w@ref > 0 else -w; ref = w; cant.append(([q-w*g+f*esp, q+w*g+f*esp, q+w*g-f*esp*.2, q-w*g-f*esp*.2], pe, f))
    for i in range(len(cant)-1):
        (a, pa, fa), (b, pb, fb) = cant[i], cant[i+1]
        for k in range(4): j = (k+1) % 4; P = [a[k], a[j], b[j], b[k]]; ce = (sum(a)+sum(b))/8; nn = np.mean(P, 0)-ce; p.face([inv(q) for q in P], 'alca' if k == 0 else 'fivela', ('v', inv(nn)), tom=0 if k == 0 and (i//2) % 2 else 1 if k == 0 else 1); PE += [(inv(q), None, w) for q, w in zip(P, (pa, pa, pb, pb))]
    for lad in (0, -1): a, pa, f = cant[lad]; P = [inv(q) for q in a]; p.face(P, 'fivela', ('v', np.array([0, 0, -1.])), tom=1); PE += [(q, None, pa) for q in P]
    for l in 'ed':                                       # fivela onde a alca afina
        i = NS-2; q, w, f, g, pe = linha(l, i); tt = fr[l][i][:, 0]; c = [[inv(q+w*x*.0185+f*y+tt*z) for x, y in ((-1, .0045), (1, .0045), (1, -.002), (-1, -.002))] for z in (-.011, .013)]; j = len(p.F); p.malha(c, 'claro'); [p.face(c[k], 'claro', ('v', c[k][0]-c[1-k][0])) for k in (0, 1)]; PE += [(q_, None, [(pe[1][0], 1.)]) for P, *_ in p.F[j:] for q_ in P]
    CM.tons(p, nc); return p, PE
def gera(n, so=None, sai=None):
    t, al, D, d, an, cam, E, res = calcula(n, so); p, PE = malha(al, D, d); S = C.pasta(n); os.makedirs(S, exist_ok=True); arq = sai or f'{S}/camera_rastreador.glb'; g = D['maos']['right']
    tri = p.grava(arq, v3(0, 0, 0), dict(soulmonster='Rastreador (prancha)', tipo='acessorio', cabelo='solto', clipes='mesmos nomes e tempos dos clipes do tamer: toque juntos', foto=dict(pega=['foto_levar', an['foto_levar']['pega']], clique=['foto_clicar', an['foto_clicar']['clique']], solta=['foto_baixar', an['foto_baixar']['solta']], mao='rightHand', lente=[float(x) for x in L((0, CM.FRENTE, CM.EIXO))]))); G, Bi = B.abre(arq); pr = G['meshes'][0]['primitives'][0]; V = B.le(G, Bi, pr['attributes']['POSITION']).astype(float)
    pts = L(np.array([q for q, *_ in PE])); k = ((V[:, None]-pts[None])**2).sum(-1).argmin(1) if len(V)*len(pts) < 4e7 else None; assert np.abs(V-pts[k]).max() < 1e-4; J = np.zeros((len(V), 4), 'u1'); W = np.zeros((len(V), 4), 'f4')
    for i, j in enumerate(k):
        for c, (b, w) in enumerate([(1, 1.)] if PE[j][1] else PE[j][2]): J[i, c] = b; W[i, c] = w
    pr['attributes'].update(JOINTS_0=B.poe(G, Bi, J, 'VEC4'), WEIGHTS_0=B.poe(G, Bi, W, 'VEC4')); raiz = G['nodes'][0]; raiz.pop('mesh'); raiz['children'] = [1, 2]; qn = lambda R: [float(x) for x in B.quat(R)]; no = [raiz, dict(name='Camera_raiz', children=[]), dict(name='Camera_malha', mesh=0, skin=0)]; ids = [1]; e0 = {l: np.array(v) for l, v in D['elos'].items()}; rs = [(np.eye(3), np.zeros(3)), d]
    fr = {l: quadros_alca(e0[l], np.array([1., 0, 0]), d[0]@[1., 0, 0])[0] for l in 'ed'}; rs += [(fr[l][i], e0[l][i]) for l in 'ed' for i in range(NS)]; ib = []
    for nm, (R, T) in zip(['Camera']+[f'Alca_{l}_{i}' for l in 'ed' for i in range(NS)], rs[1:]): no[1]['children'].append(len(no)); ids.append(len(no)); no.append(dict(name=nm, translation=[float(x) for x in T], rotation=qn(R)))
    for R, T in rs: M = np.eye(4); M[:3, :3] = R.T; M[:3, 3] = -R.T@T; ib.append(M.T)
    G['nodes'] = no; G['skins'] = [dict(joints=ids, skeleton=1, inverseBindMatrices=B.poe(G, Bi, np.array(ib, 'f4').reshape(-1, 16), 'MAT4'))]; G['animations'] = []; med = {}; volta = {}
    for k in sorted(an, key=lambda k: k.startswith('foto_')):
        F = len(cam[k]); x = (np.arange(F)/FPS).astype('f4'); fim = max(t.G['accessors'][q['input']]['max'][0] for q in t.an[k]['samplers']); x *= fim/x[-1]; tr = np.zeros((F, 1+2*NS, 3), 'f4'); ro = np.zeros((F, 1+2*NS, 4)); ant = dict(volta.get(dict(foto_mirar='foto_levar', foto_clicar='foto_levar', foto_baixar='foto_levar').get(k), dict(e=None, d=None)))       # a alca nao pode trocar de volta de um gesto para o outro
        gs = {l: [] for l in 'ed'}
        for l in 'ed':
            for f in range(F): ant[l] = quadros_alca(E[k][f][l], np.array([1., 0, 0]), cam[k][f][0]@[1., 0, 0], ant[l] if ant[l] is not None else 0.)[1]; gs[l].append(ant[l])
            h = np.array(gs[l]); m = round(h[-1]/(2*math.pi)) if k == 'foto_baixar' else 0
            if m: h = h-2*math.pi*m*np.clip((h-h[0])/(h[-1]-h[0]), 0, 1)       # deu uma volta inteira no caminho: desconta junto com ela
            gs[l] = h
        for f in range(F):
            R, T = cam[k][f]; tr[f, 0] = T; ro[f, 0] = B.quat(R)
            for q, l in enumerate('ed'):
                fs = quadros_alca(E[k][f][l], np.array([1., 0, 0]), R@[1., 0, 0], None, gs[l][f])[0]
                for i in range(NS): tr[f, 1+q*NS+i] = E[k][f][l][i]; ro[f, 1+q*NS+i] = B.quat(fs[i])
        volta[k] = ant
        for f in range(1, F): ro[f] *= np.where((ro[f]*ro[f-1]).sum(-1, keepdims=True) < 0, -1, 1)
        e = B.poe(G, Bi, x, 'SCALAR', min=[0.], max=[float(x[-1])]); sa, ca = [], []
        for j in range(1+2*NS):
            for cam_, dado in (('rotation', dict(a=np.round(ro[:, j]*32767).astype('<i2'), tipo='VEC4', normalized=True)), ('translation', dict(a=tr[:, j], tipo='VEC3'))):
                if cam_ == 'translation' and np.ptp(tr[:, j], axis=0).max() < 1e-6: continue
                sa.append(dict(input=e, interpolation='LINEAR', output=B.poe(G, Bi, **dado))); ca.append(dict(sampler=len(sa)-1, target=dict(node=ids[j+1], path=cam_)))
        G['animations'].append(dict(name=k, extras=an[k], samplers=sa, channels=ca)); gi = np.degrees(2*np.arccos(np.clip(abs((ro[1:, 0]*ro[:-1, 0]).sum(-1)), 0, 1))); med[k] = dict(giro=float(gi.max()), anda=float(np.linalg.norm(np.diff(tr[:, 0], axis=0), axis=1).max()*1000), elo=float(np.linalg.norm(np.diff(tr[:, 1:], axis=0), axis=-1).max()*1000), entra=float(res[k].max()*1000) if k in res else 0., vezes=int((res[k] > .008).sum()) if k in res else 0, emenda=float(np.abs(tr[0]-tr[-1]).max()*1000) if an[k].get('repete') else 0.)
    B.fecha(arq, G, Bi); print(n, tri, 'triangulos', os.path.getsize(arq)//1024, 'KB')
    for k, m in med.items(): print(f"  {k:20} gira ate {m['giro']:4.1f} graus/quadro  anda {m['anda']:4.0f} mm  elo {m['elo']:4.0f} mm  entra {m['entra']:4.0f} mm x{m['vezes']}  emenda {m['emenda']:.1f} mm")
