"""Animacoes dos tamers de uniforme: roda o motor de leve/animar.py (sem altera-lo) nas medidas de cada corpo e poe por cima corrida, movimento de casaco, bolsa e cabelo, e o alisamento dos trancos.
uso: python animar.py nome [so_pano]   -> animados/nome.glb e saida/nome/nome.vrm.  so_poses = so roda o motor (uns 3 min) e guarda em _dados/; so_pano = parte dessas poses (rapido); foto = so os clipes de tirar foto, sem tocar nos outros (rode camera.py nome mede antes)"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import sys, json, struct, math, pickle, contextlib, numpy as np, vrm, colide
AQ = vrm.AQ; EIX = vrm.EIX; rad = math.radians; un = vrm.un
def rx(g): c, s = math.cos(g), math.sin(g); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def rz(g): c, s = math.cos(g), math.sin(g); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
def q2m(q): x, y, z, w = np.moveaxis(q, -1, 0); return np.stack([np.stack([1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], -1), np.stack([2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], -1), np.stack([2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)], -1)], -2)
def m2q(R):
    t = np.trace(R)
    if t > 0: s = math.sqrt(t+1)*2; q = [(R[2, 1]-R[1, 2])/s, (R[0, 2]-R[2, 0])/s, (R[1, 0]-R[0, 1])/s, s/4]
    else:
        i = int(np.argmax(np.diag(R))); j, k = (i+1) % 3, (i+2) % 3; s = math.sqrt(max(1e-12, 1+R[i, i]-R[j, j]-R[k, k]))*2; q = [0]*4; q[i] = s/4; q[j] = (R[j, i]+R[i, j])/s; q[k] = (R[k, i]+R[i, k])/s; q[3] = (R[k, j]-R[j, k])/s
    return un(np.array(q))
def de_m(R, Q):
    """matrizes -> quaternios, so onde mudou, sem trocar de sinal no caminho"""
    O = Q.copy()
    for j in np.nonzero(abs(R-q2m(Q)).max((0, 2, 3)) > 1e-6)[0]:
        O[:, j] = [m2q(m) for m in R[:, j]]
        for i in range(1, len(O)): O[i, j] *= 1 if O[i, j]@O[i-1, j] >= 0 else -1
    return O
def slerp(a, b, t):
    c = a@b; b = b if c >= 0 else -b; c = min(1, abs(c)); g = math.acos(c); return a if g < 1e-5 else (math.sin((1-t)*g)*a+math.sin(t*g)*b)/math.sin(g)
def poses(n, foto=False, loco=False):
    """loco=True: so andar, correr, pular, cair e aterrissar (locomocao.py), do mesmo jeito que foto. Senao, roda o motor do jogo e devolve {clipe: (tempo, rot por osso, quadril, controles, extras)}. foto=True: so os clipes de tirar foto, somados as poses ja guardadas (rapido)"""
    g, I = vrm.constroi(n, True); t = f'{AQ}/_dados/T_{n}{"_foto" if foto else ""}.vrm'; g.grava(t); s = open(f'{AQ}/../leve/animar.py', encoding='utf8').read(); c = '# ---------- escrita: trilhas'; assert s.count(c) == 1; cj = f'{AQ}/_dados/{n}_camera.json'; ft = f'CAMJ = {cj!r}\n'+open(f'{AQ}/foto.py', encoding='utf8').read()+'\n' if os.path.exists(cj) else ''; sai = f'{AQ}/_dados/T_{n}{"_foto" if foto else ""}.glb'
    if loco: ft = open(f'{AQ}/locomocao.py', encoding='utf8').read()+'\n'; sai = sai.replace('.glb', '_loco.glb')
    if foto or loco: i, f = s.index('# -- escalar e rolar'), s.index("sen = pele(*resolve(s1)[:2]); print('LEAN'"); s = s[:i]+'CLIPES = {}\n'+ft+s[s.index(c):f]
    else: s = s.replace(c, open(f'{AQ}/{"locomocao" if os.path.exists(f"{AQ}/locomocao.py") else "correr"}.py', encoding='utf8').read()+'\n'+ft+c)
    av = sys.argv; sys.argv = ['animar.py', t, sai]
    with open(f'{AQ}/_dados/{n}_{"foto" if foto else "loco" if loco else "motor"}.txt', 'w', encoding='utf8') as f, contextlib.redirect_stdout(f): exec(compile(s, 'leve/animar.py', 'exec'), dict(__name__='motor', __file__=os.path.abspath(f'{AQ}/../leve/animar.py')))
    sys.argv = av; d = open(sai, 'rb').read(); o = {}; L = struct.unpack('<I', d[12:16])[0]; G = json.loads(d[20:20+L]); B = d[28+L:]; nj = len(I['ordem']); o = pickle.load(open(f'{AQ}/_dados/{n}_poses.pkl', 'rb')) if foto or loco else {}
    def le(i): a = G['accessors'][i]; v = G['bufferViews'][a['bufferView']]; return np.frombuffer(B, '<f4', a['count']*dict(SCALAR=1, VEC3=3, VEC4=4)[a['type']], v['byteOffset']).reshape(a['count'], -1).astype(float)
    for a in G['animations']:
        T = max((le(s['input'])[:, 0] for s in a['samplers']), key=len); R = np.tile([0., 0, 0, 1], (len(T), nj, 1)); H = None; W = None
        for c in a['channels']:
            s = a['samplers'][c['sampler']]; v = le(s['output']); p = c['target']['path']
            if p == 'rotation': R[:, c['target']['node']] = v if len(v) == len(T) else v[:1]
            elif p == 'translation': H = np.repeat(v, len(T), 0) if len(v) == 1 else v
            else: W = v.reshape(len(T), -1)
        o[a['name']] = (T, R, H, W, a.get('extras', {}))
    pickle.dump(o, open(f'{AQ}/_dados/{n}_poses.pkl', 'wb')); return o
def alisa(R, I, repete):
    """tranco: um osso que gira mais de 38 graus num quadro passa a girar aos poucos, nos quadros vizinhos. Devolve quantos trechos mudou"""
    n = 0; F = len(R)
    for j in range(R.shape[1]):
        if any(p in I.ordem[j] for p in ('Leg', 'Foot', 'Toes', 'Hips')): continue      # perna nao: o pe sairia do lugar
        for _ in range(4):
            d = np.degrees(2*np.arccos(np.clip(abs((R[1:, j]*R[:-1, j]).sum(1)), 0, 1))); i = int(d.argmax())
            if d[i] < 38: break
            m = min(5, 2+int(d[i]//35)); a, b = max(0, i-m+1), min(F-1, i+m); q0, q1 = R[a, j].copy(), R[b, j].copy(); n += 1
            for k in range(a+1, b): u = (k-a)/(b-a); u = u*u*(3-2*u); R[k, j] = slerp(q0, q1, u)
    return n
VIZ = dict(parado_andar=('espera', 'andar'), andar_parado=('andar', 'espera'), andar_correr=('andar', 'correr'), correr_andar=('correr', 'andar'), parado_correr=('espera', 'correr'), frear=('correr', 'espera'), pular=('espera', 'cair'), aterrissar=('cair', 'espera'))
def costura(fim, ordem, n=8):
    """casaco, cabelo, bolsa e bracos comecam e acabam exatamente onde esta o clipe vizinho: a diferenca some aos poucos em n quadros. Pernas e quadril ja casam"""
    solto = [j for j, b in enumerate(ordem) if not any(p in b for p in ('Leg', 'Foot', 'Toes', 'Hips', 'Root', 'Eye'))]
    for c, (a, b) in VIZ.items():
        if c not in fim or a not in fim or b not in fim: continue
        T, Q, H, W, ex = fim[c]; Q = Q.copy(); F = len(T); m = min(n, F//2)
        for ponta, alvo in ((0, fim[a][1][-1]), (1, fim[b][1][0])):
            for j in solto:
                k0 = F-1 if ponta else 0; q0 = q2m(Q[k0, j]); D = alvo[j]; d = q2m(D)@q0.T
                if abs(d-np.eye(3)).max() < 1e-5: continue
                dq = m2q(d); dq = dq if dq[3] >= 0 else -dq
                for i in range(m): u = i/m; w = 1-u*u*(3-2*u); k = k0-i if ponta else i; r = m2q(q2m(slerp(np.array([0, 0, 0, 1.]), dq, w))@q2m(Q[k, j])); Q[k, j] = r if r@Q[k, j] >= 0 else -r
        fim[c] = (T, Q, H, W, ex)
    return fim
class Corpo:
    """esqueleto e malha exata, para medir chao e pano"""
    def __init__(s, n): s.g, I = vrm.constroi(n); s.__dict__.update(I); s.n = n; s.Ra = np.array([I['R'][b] for b in s.ordem]); s.Pa = np.array([I['A'][b] for b in s.ordem]); s.T0 = np.array([I['T'][b]-(I['T'][I['pai'][b]] if I['pai'][b] else 0) for b in s.ordem]); s.pi = [s.ix[I['pai'][b]] if I['pai'][b] else -1 for b in s.ordem]; s.dono = s.JO[np.arange(len(s.JO)), s.WE.argmax(1)]
    def mundo(s, R, H):
        """R[f, osso, 3, 3] locais, H quadril -> rotacao e posicao de mundo"""
        W = np.zeros_like(R); P = np.zeros(R.shape[:2]+(3,))
        for j, p in enumerate(s.pi):
            t = H if j == s.ix['Hips'] else np.broadcast_to(s.T0[j], (len(R), 3))
            if p < 0: W[:, j] = R[:, j]; P[:, j] = t
            else: W[:, j] = W[:, p]@R[:, j]; P[:, j] = P[:, p]+np.einsum('fij,fj->fi', W[:, p], t)
        return W, P
    def pele(s, W, P, sel=None):
        k = np.arange(len(s.V)) if sel is None else sel; M = W@s.Ra; o = np.zeros((len(W), len(k), 3))
        for c in range(4): j = s.JO[k, c]; w = s.WE[k, c]; o += w[None, :, None]*(np.einsum('fnij,nj->fni', M[:, j], s.V[k]-s.Pa[j])+P[:, j])
        return o
SEG = ('Front', 'Side', 'Back')
LADO = dict(masculino=(.45, .06, .78), feminino=(.45, .06, .78), robusto=(.70, .14, .92))
VENTO = dict(andar=.02, correr=.13, montado_andar=.04, montado_correr=.14)
def subida(nome, T, ex):
    """quanto o ar levanta casaco e cabelo na queda (0 a 1), por quadro"""
    l = lambda x: np.clip(x, 0, 1)**2*(3-2*np.clip(x, 0, 1))
    if nome == 'cair': return 1+.16*np.sin(4*np.pi*T/T[-1])
    if nome == 'pular': return l((T-ex['topo']+.20)/.20)
    return 1-l((T-ex['pisa'])/.16) if nome == 'aterrissar' else np.zeros(len(T))
def denso(T, Q, H, W, ex):
    """30 -> 60 quadros por segundo, com curva suave entre os quadros: andar, correr e pulo giram muito de um quadro para o outro"""
    def m(v):
        v = np.asarray(v, float); a = np.concatenate([v[-2:-1], v, v[1:2]]) if ex.get('repete') else np.concatenate([2*v[:1]-v[1:2], v, 2*v[-1:]-v[-2:-1]]); o = np.zeros((2*len(v)-1,)+v.shape[1:]); o[::2] = v; o[1::2] = (-a[:-3]+9*a[1:-2]+9*a[2:-1]-a[3:])/16; return o
    Q = np.array(Q, float)
    for i in range(1, len(Q)): Q[i] *= np.where((Q[i]*Q[i-1]).sum(-1) < 0, -1, 1)[:, None]
    if ex.get('repete'):                               # a volta pode trocar o sinal: usa o vizinho certo na emenda
        z = np.where((Q[0]*Q[-1]).sum(-1) < 0, -1, 1)[:, None]; a = np.concatenate([Q[-2:-1]*z, Q, Q[1:2]*z])
    else: a = np.concatenate([2*Q[:1]-Q[1:2], Q, 2*Q[-1:]-Q[-2:-1]])
    q = np.zeros((2*len(Q)-1,)+Q.shape[1:]); q[::2] = Q; q[1::2] = (-a[:-3]+9*a[1:-2]+9*a[2:-1]-a[3:])/16; q /= np.linalg.norm(q, axis=-1, keepdims=True); t = np.linspace(T[0], T[-1], 2*len(T)-1); return t, q, m(H), np.clip(m(W), 0, 1)
def giro(x, y): return EIX@(np.array([[math.cos(rad(y)), 0, math.sin(rad(y))], [0, 1, 0], [-math.sin(rad(y)), 0, math.cos(rad(y))]])@rx(rad(x)))@EIX.T       # graus em volta dos eixos da prancha, como em poses.py
def oscila(ac, eq, dt, w, z, rep, fora=None, lim=.35):
    """massa e mola em dois eixos: ac = empurrao por quadro, eq = repouso. Repete o ciclo ate a emenda fechar"""
    F = len(ac); x = eq[0].copy(); v = np.zeros(2); o = np.zeros((F, 2)); sub = 6; h = dt/sub
    for volta in range(6 if rep else 1):
        for i in range(F-1 if rep else F):
            o[i] = x
            if i == F-1: break
            for k in range(sub):
                u = k/sub; a = ac[i]*(1-u)+ac[i+1]*u; e = eq[i]*(1-u)+eq[i+1]*u; v += h*(-w*w*(x-e)-2*z*w*v+a); x = x+h*v
        if rep: o[-1] = x
    if rep: d = o[-1]-o[0]; o = o-np.linspace(0, 1, F)[:, None]*d
    if fora is not None: c = o@fora; o = o+np.maximum(0, -.03-c)[:, None]*fora       # para dentro do corpo quase nao vai
    n = np.linalg.norm(o, axis=1, keepdims=True); return o*np.where(n > 1e-6, lim*np.tanh(n/lim)/np.maximum(n, 1e-6), 1)
def liso(x, k):
    w = np.hanning(k+2)[1:-1]; w /= w.sum(); return np.stack([np.convolve(np.pad(c, k//2, 'edge'), w, 'valid') for c in np.asarray(x, float).reshape(len(x), -1).T], 1).reshape(np.shape(x))
SENTA = ('dano_critico', 'levantar', 'rolar')     # sentado no chao ou encolhido: a frente do casaco deita na coxa em vez de virar para cima do peito
def pano(s_, C, nome, T, Q, H, ex):
    """rotacoes de casaco, bolsa, cabelo e puxador, quadro a quadro"""
    ix = C.ix; F = len(T); dt = T[1]-T[0]; rep = bool(ex.get('repete')); R = q2m(Q); W, P = C.mundo(R, H); Rh = W[:, ix['Hips']]; raiz = np.zeros((F, 3)); chao = not ex.get('assento')
    if 'avanco' in ex: raiz[:, 2] = -np.array(ex['avanco'])
    if 'altura' in ex: raiz[:, 1] = ex['altura']
    if 'raiz' in ex: r = np.array(ex['raiz']); raiz[:, 2] = -r[:, 0]; raiz[:, 1] = r[:, 1]
    def ac(p):
        p = p+raiz
        if rep: q = np.concatenate([p[-6:-1]-(p[-1]-p[0]), p, p[1:6]+(p[-1]-p[0])]); a = np.gradient(np.gradient(liso(q, 3), dt, axis=0), dt, axis=0)[5:-5]
        else: a = np.gradient(np.gradient(liso(p, 5), dt, axis=0), dt, axis=0)
        return np.clip(a, -28, 28)
    ar = subida(nome, T, ex); ang = {}; L0, L1, L2 = LADO[C.n]; vento = VENTO.get(nome, 0.); G9 = np.array([0, -9.8, 0])
    fl = {}; ab = {}
    for l, s in (('Left', -1), ('Right', 1)):
        d = np.einsum('fji,fj->fi', Rh, P[:, ix[l+'LowerLeg']]-P[:, ix[l+'UpperLeg']]); d0 = C.T0[ix[l+'LowerLeg']]; f = (np.degrees(np.arctan2(-d[:, 2], -d[:, 1])-math.atan2(-d0[2], -d0[1]))+75) % 360-75; f = np.clip(f, -45, 150); fl[l] = liso(f, 5) if not rep else f; ab[l] = np.clip(np.degrees(np.arctan2(s*d[:, 0], np.hypot(d[:, 1], d[:, 2]))-math.atan2(s*d0[0], math.hypot(d0[1], d0[2]))), -10, 75)
    up = Rh[:, 1, :]; pv = np.degrees(np.arctan2(-up[:, 2], np.maximum(up[:, 1], .15)))*np.clip(up[:, 1]*1.6, 0, 1)      # quanto a pelve pende para a frente; some com o corpo deitado
    pv = np.clip(pv, -20, 45); rot = {}
    aq = ac(P[:, ix['Hips']]); loc = np.einsum('fji,fj->fi', Rh, -aq)
    for l, s in (('Left', -1), ('Right', 1)):
        q, a = fl[l], ab[l]; sb = -s; fr = np.maximum(q, 0); tr = np.maximum(-q, 0); g = np.maximum(fr-55, 0); cd = np.maximum(pv-2, 0); aa = np.maximum(a, 0); b5 = np.clip(fr/8, 0, 1)*4
        sen = nome in SENTA; f1, f2 = (np.minimum(fr*L2+b5, 72), np.minimum(fr*.10, 8)-g*.20) if sen else (fr*L2+b5, fr*.10-g*.50)
        base = dict(Front=((-f1, -sb*aa*.45), (-f2, 0*q)), Side=((-fr*.42-g*L0+tr*.35, -sb*(aa*.75+fr*L1)), (g*.2, 0*q)), Back=((tr*.80-cd*.35-g*.05, -sb*aa*.3), (tr*.15-cd*.35-g*.12, 0*q)))
        for sg, o in (('Front', (s*.35, -1)), ('Side', (s*1., 0)), ('Back', (s*.35, 1))):
            fo = un(np.array(o, float)); emp = loc[:, [0, 2]]/1.0; eq = np.zeros((F, 2)); eq[:, 1] += vento*(1. if sg == 'Back' else .35 if sg == 'Side' else -.0); eq += ar[:, None]*fo*dict(Front=.10, Side=.26, Back=.24)[sg]; x1 = oscila(emp*.9, eq, dt, 13., .42, rep, fo, .30); x2 = oscila(emp*.7-np.gradient(np.gradient(x1, dt, axis=0), dt, axis=0)*.35, eq*.8, dt, 10.5, .38, rep, fo, .34)
            for k, x in ((1, x1), (2, x2)): bx, by = base[sg][k-1]; rot[f'{l}Coat{sg}{k}'] = np.array([rz(x[i, 0])@rx(-x[i, 1])@giro(liso(bx, 3)[i] if False else bx[i], by[i]) for i in range(F)])
    # colisao: perna, chao e parede
    for b, r in rot.items(): R[:, ix[b]] = r
    z0 = raiz[:, 2]; piso = np.zeros(F)-(0 if chao else .012); muro = None
    if 'parede' in ex: muro = (-ex['parede']+.004-z0, np.full(F, ex['borda'] if 'borda' in ex else 9.)-raiz[:, 1]); piso = None
    W, P = C.mundo(R, H); colide.casaco(C, s_.B, W, P, R, rot, rep, piso, muro, not chao, fl if nome in SENTA else None)
    # bolsa
    fd, ad = fl['Right'], ab['Right']; x = oscila(loc[:, [0, 2]]*.55, np.zeros((F, 2)), dt, 17., .4, rep, np.array([1., 0]), .14); rot['Bag'] = np.array([rz(x[i, 0])@rx(-x[i, 1])@giro(-max(fd[i], 0)*.34, max(fd[i], 0)*.12+max(ad[i], 0)*.35) for i in range(F)])
    # cabelo e puxador: seguem a cabeca (ou o peito) com atraso
    def solto(b, p, fora, w, z, lim, forca, filho=None, grav=.10):
        Rp = W[:, ix[p]]; a = ac(P[:, ix[b]]); lo = np.einsum('fji,fj->fi', Rp, -a)*forca; gl = np.einsum('fji,j->fi', Rp, np.array([0, -1., 0])); wl = np.einsum('fji,j->fi', Rp, np.array([0, 0, 1.])); eq = gl[:, [0, 2]]*grav+wl[:, [0, 2]]*vento*.7; eq[:, 0] += gl[:, 0]*(1.1 if nome in FOTO and C.n == 'feminino' and p == 'Head' else 0); fo = un(np.array(fora, float)) if fora else None; eq = eq+ar[:, None]*fo*.75*lim if fora and p == 'Head' else eq; lim = lim*(1.7 if nome in FOTO and C.n == 'feminino' and p == 'Head' else 1); fo = None if nome in FOTO and C.n == 'feminino' and p == 'Head' else fo; x = oscila(lo[:, [0, 2]], eq, dt, w, z, rep, fo, lim); rot[b] = np.array([rz(q[0])@rx(-q[1]) for q in x])
        if filho: x2 = oscila(lo[:, [0, 2]]*.8-np.gradient(np.gradient(x, dt, axis=0), dt, axis=0)*.3, eq*.6, dt, w*.8, z, rep, fo, lim*1.15); rot[filho] = np.array([rz(q[0])@rx(-q[1]) for q in x2])
    curto = dict(masculino=.45, feminino=1., robusto=.35)[C.n]
    solto('HairFringe', 'Head', (0, -1), 17., .40, .13*curto, .55*curto); solto('HairSideLeft', 'Head', (-1, 0), 14., .36, .22*curto, .75*curto, 'HairSideLeft2'); solto('HairSideRight', 'Head', (1, 0), 14., .36, .22*curto, .75*curto, 'HairSideRight2'); solto('HairBack', 'Head', (0, 1), 13., .36, .24*curto, .75*curto, 'HairBack2', .08)
    x = oscila(-loc[:, [0, 2]]*-.5, np.zeros((F, 2)), dt, 18., .4, rep, None, .09*curto); rot['HairTop'] = np.array([rz(-q[0])@rx(q[1]) for q in x]); solto('ZipperPull', 'Chest', (0, -1), 20., .25, .35, .8, None, .5)
    for b, r in rot.items():
        q = np.array([m2q(a) for a in r])
        for i in range(1, F): q[i] *= 1 if q[i]@q[i-1] >= 0 else -1
        if rep: q[-1] = q[0] if q[-1]@q[0] > 0 else -q[0]
        Q[:, ix[b]] = q
    return Q
LOCO = ('andar', 'correr', 'pular', 'cair', 'aterrissar', 'parado_andar', 'andar_parado', 'andar_correr', 'correr_andar', 'parado_correr', 'frear')
FOTO = ('foto_levar', 'foto_mirar', 'foto_clicar', 'foto_baixar')
def presas(nome, T, ex):
    """quanto cada mao esta presa a alguma coisa (mon, montaria, parede, borda) em cada quadro"""
    z = np.zeros(len(T)); u = z+1
    if nome.startswith('escalar'): return dict(Left=u, Right=u)
    if nome.startswith('montado'): return dict(Left=u, Right=z)
    if nome.startswith('foto_'): return dict(Left=20*u, Right=20*u)      # as duas maos vao para a camera: so o cotovelo pode mudar
    if nome == 'subir_borda': q = np.clip((1.55-T)/.12, 0, 1); return dict(Left=q, Right=q)
    if nome.startswith('carinho'): a, b = ex['segura']; return dict(Left=z, Right=np.clip(np.minimum(T-a+.22, b+.22-T)/.12, 0, 1))
    return dict(Left=z, Right=z)
def um(a):
    """um clipe inteiro: tranco, joelho, braco, pano"""
    n, nome, (T, Q, H, W, ex) = a; C = um.C = getattr(um, 'C', None) or Corpo(n)
    if not hasattr(C, 'B'): C.B = colide.Corpos(C)
    R = q2m(Q); jo = 0.
    if nome in ('levantar', 'subir_borda', 'rolar'): R, jo = colide.joelhos(C, R, H, nome == 'levantar')
    Q = de_m(R, Q); k = alisa(Q, C, ex.get('repete')); R = q2m(Q)
    R, mex = colide.bracos(C, C.B, R, H, bool(ex.get('repete')), presas(nome, T, ex)); Q = de_m(R, Q); alisa(Q, C, ex.get('repete')); Q = pano(C, C, nome, T, Q, H, ex); return nome, (T, Q, H, W, ex), f"{nome} trancos {k} joelho {jo*100:.0f}cm "+str({a: round(v, 2) for a, v in mex.items() if v > .001})
def anima(n, so_pano=False, so=()):
    """so = refaz so estes clipes; os outros saem do ultimo resultado"""
    from concurrent.futures import ProcessPoolExecutor
    c = f'{AQ}/_dados/{n}_poses.pkl'; o = pickle.load(open(c, 'rb')) if so_pano else poses(n); velho = pickle.load(open(f'{AQ}/_dados/{n}_final.pkl', 'rb')) if so else {}; fila = sorted([k for k in o if not so or k in so], key=lambda k: -len(o[k][0]))
    with ProcessPoolExecutor(2) as p: r = {a: (b, t) for a, b, t in p.map(um, [(n, k, o[k]) for k in fila])}
    for k in r: print(n, r[k][1])
    fim = {k: r[k][0] if k in r else velho[k] for k in o}; fim = costura(fim, vrm.constroi(n)[1]['ordem']) if not so or set(so) & set(LOCO) else fim; pickle.dump(fim, open(f'{AQ}/_dados/{n}_final.pkl', 'wb')); g, I = vrm.constroi(n); G = g.G; G['animations'] = []; od = I['ordem']; no = next(i for i, x in enumerate(G['nodes']) if x['name'] == 'Rosto')
    for nome, (T, Q, H, W, ex) in fim.items():
        if nome in LOCO: T, Q, H, W = denso(T, Q, H, W, ex)
        sa, ca = [], []; tt = g.dado(T.astype('<f4'), 'SCALAR', True); t1 = g.dado(np.zeros(1, '<f4'), 'SCALAR', True)
        def trilha(j, cam, v, tipo):
            p = np.ptp(v, axis=0).max() < 1e-5; v = v[:1] if p else v; sa.append(dict(input=t1 if p else tt, output=g.dado(v.astype('<f4').reshape(-1) if tipo == 'SCALAR' else v.astype('<f4'), tipo), interpolation='LINEAR')); ca.append(dict(sampler=len(sa)-1, target=dict(node=j, path=cam)))
        for j, b in enumerate(od):
            if b in ('Root', 'Goggles', 'LeftEye', 'RightEye') and np.ptp(Q[:, j], axis=0).max() < 1e-6 and abs(Q[0, j, 3]) > 1-1e-9: continue
            trilha(j, 'rotation', Q[:, j], 'VEC4')
        trilha(I['ix']['Hips'], 'translation', H, 'VEC3'); trilha(no, 'weights', W, 'SCALAR'); G['animations'].append(dict(name=nome, samplers=sa, channels=ca, extras=ex))
    C = Corpo(n); d = {'ordem': np.array(od), 'nomes': np.array(sorted(I['m']['morfs']))}
    for nome, (T, Q, H, W, ex) in fim.items(): R, P = C.mundo(q2m(Q), H); d['r_'+nome] = (EIX.T@(R@C.Ra)@EIX).astype('<f4'); d['p_'+nome] = (P@EIX).astype('<f4'); d['m_'+nome] = W.astype('<f4'); d['t_'+nome] = T.astype('<f4'); d['e_'+nome] = json.dumps(ex)
    np.savez_compressed(f'{AQ}/_dados/{n}_clipes.npz', **d)      # para o montar.py: giro (da pose de repouso) e lugar de cada osso no Blender
    os.makedirs(f'{AQ}/animados', exist_ok=True); g.grava(f'{AQ}/animados/{n}.glb'); vrm.constroi(n, True, True)[0].grava(f'{AQ}/saida/{n}/{n}.vrm'); print(n, len(o), 'clipes', os.path.getsize(f'{AQ}/animados/{n}.glb')//1024, 'KB')
if __name__ == '__main__':
    if 'foto' in sys.argv: poses(sys.argv[1], True); anima(sys.argv[1], True, FOTO)
    elif 'loco' in sys.argv: poses(sys.argv[1], loco=True); anima(sys.argv[1], True, [a[3:] for a in sys.argv if a.startswith('so=')] or LOCO)
    else: poses(sys.argv[1]) if 'so_poses' in sys.argv else anima(sys.argv[1], 'so_pano' in sys.argv, [a[3:] for a in sys.argv if a.startswith('so=')])
