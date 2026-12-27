"""Carinho: acha onde a mao do tamer pousa em cada soulmonster, em varios tamanhos, e acrescenta o clipe 'carinho' ao .glb.

    python mascotes/carinho.py                 confere todos (nao grava)
    python mascotes/carinho.py --grava         grava o clipe em cada .glb e a tabela em mascotes/carinho.json
    python mascotes/carinho.py --grava 100 torrim      so os que tem esses nomes

Rode de novo depois de gerar um mon: a geracao apaga o clipe. Rodar duas vezes nao duplica nada.
TAMANHOS="1.2 1.8" antes do comando mede outros tamanhos. TAMERS=pasta e PARA=pasta trocam de onde le os tamers e onde grava.
SEM="orelha|orelhb" proibe a mao nesses ossos (orelha solta foge da mao).

No jogo: 1) ache no extras do clipe 'carinho' a linha do 'tamanho' mais proximo da altura do mon; 2) se modo = 'cima', misture os dois clipes do tamer
vizinhos de 'altura': baixo (0,40 m), joelho (0,57) e joelho_alto (0,74) entre si; medio (0,74) e alto (1,0) entre si; nunca de joelhos com em pe. Se modo =
'frente', use carinho_gigante; 3) gire o mon em 'giro' graus e ponha o 'ponto' dele (medida do arquivo, vezes a escala) no 'ponto' do clipe do tamer; 4) comece os
dois clipes juntos e repita 'segura' (0,8 a 2,4 s) enquanto durar. Tamanho que nao esta na lista = nao ha lugar bom para a mao.
Em mon de pe e com maos, so cabeca, braco ou mao; nunca o tronco.
Medidas em metros do jogo. O tamer olha para -z e o mon, sem giro, olha para +z (um de frente para o outro).
"""
import sys, os, json, struct, glob, math, re
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); LEVE = os.environ.get('TAMERS', os.path.join(AQUI, '..', 'leve', 'animados')); TAM = tuple(os.environ.get('TAM', 'kaela rubi kael bento').split()); TAMANHOS = tuple(float(x) for x in os.environ.get('TAMANHOS', '0.6 1.0 1.5 2.2 3.5').split()); FPS = 30
NC = {5120: 'i1', 5121: 'u1', 5122: 'i2', 5123: 'u2', 5125: 'u4', 5126: 'f4'}; NT = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}
un = lambda v: v/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
def smooth(t): t = min(1, max(0, t)); return t*t*(3-2*t)
def mat(q): x, y, z, w = q; return np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])
def qm(a, b): x, y, z, w = a; X, Y, Z, W = b; return np.array([w*X+x*W+y*Z-z*Y, w*Y-x*Z+y*W+z*X, w*Z+x*Y-y*X+z*W, w*W-x*X-y*Y-z*Z])
def eul(p, y, r):                                      # graus: inclina para a frente, vira, tomba
    o = np.array([0, 0, 0, 1.])
    for e, g in ((1, y), (0, p), (2, r)): a = math.radians(g)/2; q = np.zeros(4); q[e] = math.sin(a); q[3] = math.cos(a); o = qm(o, q)
    return o
class Arq:
    def __init__(s, f):
        s.f = f; b = open(f, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; s.G = json.loads(b[20:20+n]); s.B = bytearray(b[28+n:]); s.no = s.G['nodes']; s.pai = {c: i for i, x in enumerate(s.no) for c in x.get('children', [])}; s.nome = [x.get('name', '') for x in s.no]; s.an = {a['name']: a for a in s.G.get('animations', [])}
    def le(s, i): a = s.G['accessors'][i]; v = s.G['bufferViews'][a['bufferView']]; k = NT[a['type']]; r = np.frombuffer(s.B, NC[a['componentType']], a['count']*k, v.get('byteOffset', 0)+a.get('byteOffset', 0)).reshape(-1, k).copy(); return r.astype('f8')/32767 if a.get('normalized') else r
    def pose(s, clipe, t):                             # {no: (giro, posicao)} locais
        o = {i: [np.array(x.get('rotation', (0, 0, 0, 1.)), float), np.array(x.get('translation', (0, 0, 0.)), float)] for i, x in enumerate(s.no)}
        for c in s.an[clipe]['channels']:
            p = c['target']['path']
            if p not in ('rotation', 'translation'): continue
            m = s.an[clipe]['samplers'][c['sampler']]; x, y = s.le(m['input'])[:, 0], s.le(m['output']).astype(float); k = min(len(x)-1, max(0, np.searchsorted(x, t, 'right')-1)); h = min(len(x)-1, k+1); w = 0 if h == k else (t-x[k])/(x[h]-x[k]); a, b = y[k], y[h]; b = -b if p == 'rotation' and a@b < 0 else b; v = a*(1-w)+b*w; o[c['target']['node']][p != 'rotation'] = v/np.linalg.norm(v) if p == 'rotation' else v
        return o
    def mundo(s, pose):
        M = {}
        def f(i):
            if i not in M: q, p = pose[i]; R = mat(q); a = s.pai.get(i); M[i] = (R, p) if a is None else (f(a)[0]@R, f(a)[0]@p+f(a)[1])
            return M[i]
        for i in range(len(s.no)): f(i)
        return M
class Mon(Arq):
    def __init__(s, f):
        super().__init__(f); k = s.G['skins'][0]; s.J = k['joints']; ib = s.le(k['inverseBindMatrices']).reshape(-1, 4, 4) if 'inverseBindMatrices' in k else None; P, J, W, T, n = [], [], [], [], 0
        for m in s.G['meshes']:
            for p in m['primitives']: a = p['attributes']; P.append(s.le(a['POSITION'])); J.append(s.le(a['JOINTS_0'])); W.append(s.le(a['WEIGHTS_0'])); T.append(s.le(p['indices']).reshape(-1, 3).astype(int)+n); n += len(P[-1])
        s.P, s.Jv, s.W, s.T = np.concatenate(P).astype(float), np.concatenate(J).astype(int), np.concatenate(W).astype(float), np.concatenate(T); s.W /= s.W.sum(1, keepdims=True); s.ib = ib
        s.base = s.pose('espera', 0.); s.n = {s.nome[i]: i for i in s.J}; s.cab = s.n.get('cabeca', s.J[0]); s.V0 = s.pele(s.base)
        de = lambda i: any(x == s.cab for x in s.sobe(i)); s.ecab = np.array([de(i) and not re.match('fita|cauda|rabo|asa|capa|vela|pano|pipa|braco|mao|perna|pata', s.nome[i]) for i in s.J])
        rg = np.random.default_rng(1); t = s.V0[s.T]; ar = np.linalg.norm(np.cross(t[:, 1]-t[:, 0], t[:, 2]-t[:, 0]), axis=1); i = rg.choice(len(t), 6000, p=ar/ar.sum()); u = np.sort(rg.random((6000, 2)), 1); s.bc = np.stack([u[:, 0], u[:, 1]-u[:, 0], 1-u[:, 1]], 1); s.ti = i
        s.A = (t[i]*s.bc[..., None]).sum(1); s.N = un(np.cross(t[i][:, 1]-t[i][:, 0], t[i][:, 2]-t[i][:, 0])); dom = s.Jv[np.arange(len(s.P)), s.W.argmax(1)]; s.cabe = s.ecab[dom][s.T[i, 0]]; s.oss = np.array([s.nome[j] for j in s.J])[dom][s.T[i, 0]]; s.nao = np.array([bool(re.match('cauda|rabo|asa|ponta|quadril|coxa|canela|pe_|perna|pata|fita|saia|vela|pano|pipa|espada|leque|lanca|cajado|martelo|cruz|barra|roda|bastao|escudo|arco$|antena', o)) for o in s.oss]); s.braco = np.array([bool(re.match('braco|antebraco|mao|manto|capa', o)) for o in s.oss]); s.mole = np.array([bool(re.match('orelha|crista|broto|folha|cacho|laco|capa|alca|arco|crina', o)) for o in s.oss]); s.y0 = min(0., s.V0[:, 1].min()); s.H = s.V0[:, 1].max()-s.y0
        s.bip = 'mao_E' in s.n and min(s.mundo(s.base)[s.n[k]][1][1]-s.y0 for k in ('mao_E', 'mao_D') if k in s.n) > .16*s.H
        if s.bip: s.nao |= ~(s.cabe | s.mole | np.array([bool(re.match('braco|antebraco|mao|capuz|ombr|gola|pescoco|manto', o)) for o in s.oss]))      # de pe e com maos: so cabeca, braco ou mao, nunca o tronco
    def sobe(s, i):
        while i is not None: yield i; i = s.pai.get(i)
    def pele(s, pose):
        M = s.mundo(pose); R = np.array([M[i][0] for i in s.J]); p = np.array([M[i][1] for i in s.J])
        if s.ib is not None: B = s.ib.transpose(0, 2, 1); p = np.einsum('nij,nj->ni', R, B[:, :3, 3])+p; R = R@B[:, :3, :3]
        o = np.zeros_like(s.P)
        for k in range(4): j = s.Jv[:, k]; o += s.W[:, k, None]*(np.einsum('nij,nj->ni', R[j], s.P)+p[j])
        return o
# ---------- corpo do tamer: capsulas entre as juntas, medidas nos clipes de carinho
CAPS = [('hips', 'chest', .13), ('chest', 'neck', .12), ('neck', 'head', .07), ('head', 'topo', .13), ('leftUpperLeg', 'leftLowerLeg', .075), ('rightUpperLeg', 'rightLowerLeg', .075), ('leftLowerLeg', 'leftFoot', .055), ('rightLowerLeg', 'rightFoot', .055), ('leftFoot', 'leftToes', .04), ('rightFoot', 'rightToes', .04), ('leftUpperArm', 'leftLowerArm', .045), ('leftLowerArm', 'leftHand', .035), ('rightUpperArm', 'rightLowerArm', .045), ('rightLowerArm', 'rightHand', .032)]
class Tamer(Arq):
    def __init__(s, q):
        super().__init__(os.path.join(LEVE, q+'_leve.glb')); s.q = q; s.hb = {b['bone']: b['node'] for b in s.G['extensions']['VRM']['humanoid']['humanBones']}; s.c = {}; gordo = {'rubi': 1.35, 'bento': 1.35}.get(q, 1.); s.raio = np.array([r*(gordo if i < 6 and i != 2 and i != 3 else 1) for i, (_, _, r) in enumerate(CAPS)])
        for n in ('baixo', 'joelho', 'joelho_alto', 'medio', 'alto', 'gigante'): c = 'carinho_'+n; s.c[n] = (np.array(s.an[c]['extras']['ponto']), np.stack([s.juntas(s.pose(c, t)) for t in (1.2, 1.6)]))
    def juntas(s, pose): M = s.mundo(pose); J = {k: M[i][1] for k, i in s.hb.items()}; J['topo'] = J['head']+M[s.hb['head']][0]@[0, .13, 0]; return np.array([[J.get(a, J['head']), J.get(b, J['head'])] for a, b, _ in CAPS])
    def em(s, y):                                      # mistura dos clipes vizinhos (de joelhos ate 0,74; dai em pe) para uma cabeca na altura y
        k = [('baixo', 'joelho'), ('joelho', 'joelho_alto'), ('medio', 'alto')][int(y > s.c['joelho'][0][1])+int(y > s.c['medio'][0][1])]; a, b = s.c[k[0]], s.c[k[1]]; w = float(np.clip((y-a[0][1])/(b[0][1]-a[0][1]), 0, 1)); return a[0]*(1-w)+b[0]*w, a[1]*(1-w)+b[1]*w
def entra(X, C, r):                                    # quanto os pontos X entram nas capsulas (m)
    a, b = C[:, 0], C[:, 1]; d = b-a; t = np.clip(((X[:, None]-a)*d).sum(-1)/np.maximum((d*d).sum(-1), 1e-9), 0, 1); return float((r-np.linalg.norm(X[:, None]-a-t[..., None]*d, axis=-1)).max())
YMIN, YMAX = .40, 1.0
def acha(m, S, tam, nao=None):                         # sem lugar bom num gigante, vale a perna
    nao = m.nao if nao is None else nao
    k = S/m.H; A = (m.A-[0, m.y0, 0])*k; N = m.N; best = None; sub = np.arange(0, len(A), 9); yg = 1.2
    for g in (0, 35, -35, 70, -70)+((105, -105) if m.bip else ()):
        if best and best['custo'] < .09: break         # de frente ja ficou bom
        c, s_ = math.cos(math.radians(g)), math.sin(math.radians(g)); R = np.array([[c, 0, s_], [0, 1, 0], [-s_, 0, c]]); X = A@R.T; n = N@R.T; cand = []
        i = np.nonzero(~nao & (n[:, 1] > .45) & (X[:, 1] > YMIN-.16) & (X[:, 1] < YMAX+.10))[0]; i = i[np.linspace(0, len(i)-1, min(len(i), 50)).astype(int)] if len(i) else i
        for p in X[i]:                                 # mao por cima: a palma ocupa 9 x 17 cm
            d = (abs(X[:, 0]-p[0]) < .045) & (X[:, 2] > p[2]-.09) & (X[:, 2] < p[2]+.08)&(X[:, 1] > p[1]-.12); e = X[d]; y = e[:, 1].max(); so = (abs(X[:, 0]-p[0]) < .05) & (abs(X[:, 2]-p[2]-.02) < .13) & (X[:, 1] > y+.03) & (X[:, 1] < y+.45)
            if (S > 1.4 and m.cabe[d].mean() < .5) or not YMIN-.02 <= y <= YMAX+.04 or so.sum() > 3 or nao[d].mean() > .4: continue      # tem coisa em cima, ou e quase tudo cauda
            cima = e[n[d][:, 1] > .2][:, 1]; ru = y-np.median(cima) if len(cima) else .1
            if os.environ.get('LIMPO') and ru > .08: continue      # so ponto liso: nada fino pendurado em cima (pingo de sombrinha)
            cand.append(('cima', np.array([p[0], y, p[2]]), ru+max(0, y-YMAX)*3+max(0, YMIN-y)*3, m.cabe[d].mean()-m.mole[d].mean()-m.braco[d].mean()*(1.5 if S < 2 else .3), d))
        j = np.nonzero(~nao & (n[:, 2] > .35) & (abs(X[:, 1]-yg) < .06))[0]; j = j[np.linspace(0, len(j)-1, min(len(j), 30)).astype(int)] if len(j) else j
        for p in X[j]:                                 # soulmonster maior que o tamer: palma na vertical
            d = (abs(X[:, 0]-p[0]) < .055) & (abs(X[:, 1]-yg) < .14) & (X[:, 2] > p[2]-.15); e = X[d]; z = e[:, 2].max()
            if nao[d].mean() > (.15 if m.bip else .4) or ((abs(X[:, 0]-p[0]) < .06) & (abs(X[:, 1]-yg) < .16) & (X[:, 2] > z+.03)).sum() > 3: continue
            fr = e[n[d][:, 2] > .2][:, 2]; ru = z-np.median(fr) if len(fr) else .1
            if os.environ.get('LIMPO') and ru > .08: continue
            cand.append(('frente', np.array([p[0], yg, z]), ru, m.cabe[d].mean()-m.mole[d].mean()*.5-m.braco[d].mean()*(1.5 if S < 2 else .3), d))
        cand.sort(key=lambda q: q[2]-.05*q[3])
        for mo, p, ru, ca, d in cand[:6]:
            pen = 0.
            for t in tam:
                pt, C = t.em(p[1]) if mo == 'cima' else t.c['gigante']; Y = X[sub]-p+(pt if mo == 'frente' else np.array([pt[0], p[1], pt[2]])); pen = max(pen, *(entra(Y, c_, t.raio) for c_ in C))
            if pen > .06: continue                     # o corpo do mon atravessaria o tamer
            cu = 4*max(0, pen-.012)+1.5*ru+.08*(1-ca)+.10*abs(g)/90+.03*abs(p[0])+.03*(mo == 'frente')
            if best is None or cu < best['custo']: q = R.T@p/k+[0, m.y0, 0]; o, cc = np.unique(m.oss[d], return_counts=True); best = dict(custo=cu, tamanho=S, modo=mo, altura=float(p[1]), ponto=[round(float(v), 4) for v in q], giro=g, entra=pen, rugas=float(ru), cabeca=float(ca), osso=str(o[cc.argmax()]))
    if best is None and S > 1.9 and nao is m.nao and not m.bip: best = acha(m, S, tam, np.array([bool(re.match('cauda|rabo|quadril|coxa|fita|vela|pano|pipa|espada|lanca|cajado|martelo|cruz|barra|roda|balista|adaga|cetro|batuta|prato|proa', o)) for o in m.oss]))
    return best
# ---------- reacao: no mesmo relogio do tamer (mao encosta em 0,74 s, afago de 0,8 s, repete de 0,8 a 2,4 s)
DUR, CI, CF = 3.2, .8, 2.4
def movimento(m, t, amp):
    g = smooth((t-.50)/.3)*(1-smooth((t-2.4)/.5)); ol = smooth((t-.05)/.35)*(1-smooth((t-.5)/.3)); sh = smooth((t-2.58)/.14)*(1-smooth((t-2.92)/.24))*math.sin(2*math.pi*(t-2.58)*4.5); f = (t-CI)/.8;      # sh = sacudida contente quando a mao sai
    S = lambda k, d=0.: math.sin(2*math.pi*(f*k+d)); o = {}; so = {j for j in m.J if any(re.match('pe_|pata|mao_|perna', m.nome[x]) and j in m.sobe(x) for x in m.J)}      # ossos que carregam pes ou maos ficam parados
    lado = lambda i: 1 if m.nome[i].endswith('_E') else -1 if m.nome[i].endswith('_D') else 0
    for i in m.J:
        n = m.nome[i]; l = lado(i); r = re.search(r'(\d)', n); c = int(r.group(1)) if r else 1
        if i == m.cab: q = eul(-9*ol+(3+3*S(1, .25))*g*amp, 4*S(.5, .1)*g*amp+5*sh, 9*S(.5)*g*amp+8*sh)
        elif n == 'tronco' and i not in so: q = eul(1.5*g*amp, 0, 2.5*S(.5, -.08)*g*amp+2.5*sh)
        elif re.match('cauda|rabo', n): q = eul(0, (18 if c == 1 else 13)*S(2, -.10*c)*g, 0)
        elif n.startswith('orelha'): q = eul(5*g+2*S(1, .1)*g, 0, -l*(12+4*S(1, .3))*g+l*8*ol+6*sh)
        elif re.match('asa', n): q = eul(0, 0, l*(5+6*S(1, .15))*g+l*5*abs(sh))
        elif re.match('fita|capa|saia|pano|crista|broto|folha|cacho|crina|laco|leque', n) and i not in so: q = eul(1.5*S(1, .2-.1*c)*g, 0, 4*S(.5, -.12*c)*g+5*sh)
        else: continue
        o[i] = q
    return o
def quadro(m, t, amp):
    D = movimento(m, t, amp); o = {i: (qm(D[i], m.base[i][0]), m.base[i][1]) if i in D else tuple(m.base[i]) for i in m.base}
    if m.alvo is not None:                             # a cabeca gira em volta do ponto onde a mao esta: o contato nao sai do lugar
        A, B = m.mundo(m.base), m.mundo(o); R0, p0 = A[m.cab]; R, p = B[m.cab]; dv = m.alvo-(R@(R0.T@(m.alvo-p0))+p); a = m.pai.get(m.cab); w = smooth((t-.45)/.29)*(1-smooth((t-2.44)/.4)); o[m.cab] = (o[m.cab][0], o[m.cab][1]+(dv if a is None else B[a][0].T@dv)*w)
    return o
def folga(m, amp, es):                                 # quanto o ponto do carinho sobe, desce e corre durante o afago (m do jogo)
    o = []; T = np.arange(CI, CF, .2); V = [m.V0]+[m.pele(quadro(m, t, amp)) for t in T]; A = [(v[m.T[m.ti]]*m.bc[..., None]).sum(1) for v in V]
    for e in es:
        k = e['tamanho']/m.H; p = np.array(e['ponto']); g = math.radians(e['giro']); eixo = np.array([0, 1, 0]) if e['modo'] == 'cima' else np.array([-math.sin(g), 0, math.cos(g)]); i = np.argsort(np.linalg.norm(A[0]-p, axis=1)+(m.N@eixo < .2)*9)[:15]; r = [float(((a[i]-A[0][i])@eixo).mean()*k) for a in A[1:]]; o.append((min(r), max(r)))      # segue a propria pele tocada
    return o
def grava(m, amp, es):
    G, B = m.G, m.B; ant = [a for a in G['animations'] if a['name'] == 'carinho']; G['animations'] = [a for a in G['animations'] if a['name'] != 'carinho']
    if ant:                                            # tira os dados do clipe velho, que sempre estao no fim
        lo = min(s[k] for a in ant for s in a['samplers'] for k in ('input', 'output')); vb = G['accessors'][lo]['bufferView']
        if all(max(s[k] for s in a['samplers'] for k in ('input', 'output')) < lo for a in G['animations']): del B[G['bufferViews'][vb]['byteOffset']:]; del G['accessors'][lo:]; del G['bufferViews'][vb:]
    def poe(a, tipo):
        while len(B) % 4: B.append(0)
        a = np.asarray(a, '<f4'); G['bufferViews'].append(dict(buffer=0, byteOffset=len(B), byteLength=a.nbytes)); B.extend(a.tobytes()); d = dict(bufferView=len(G['bufferViews'])-1, componentType=5126, count=len(a), type=tipo)
        if tipo == 'SCALAR': d.update(min=[float(a.min())], max=[float(a.max())])
        G['accessors'].append(d); return len(G['accessors'])-1
    x = np.arange(int(DUR*FPS)+1)/FPS; Q = [quadro(m, t, amp) for t in x]; tt = poe(x, 'SCALAR'); t1 = poe([0.], 'SCALAR'); sa, ca = [], []
    for c in m.an['espera']['channels']:
        i, p = c['target']['node'], c['target']['path']
        if p not in ('rotation', 'translation'): continue
        v = np.array([q[i][p != 'rotation'] for q in Q]); c1 = np.ptp(v, axis=0).max() < 1e-6; sa.append(dict(input=t1 if c1 else tt, output=poe(v[:1] if c1 else v, 'VEC4' if p == 'rotation' else 'VEC3'), interpolation='LINEAR')); ca.append(dict(sampler=len(sa)-1, target=dict(node=i, path=p)))
    G['animations'].append(dict(name='carinho', samplers=sa, channels=ca, extras=dict(segura=[CI, CF], carinho=[{k: e[k] for k in ('tamanho', 'modo', 'altura', 'ponto', 'giro')} for e in es])))
    while len(B) % 4: B.append(0)
    G['buffers'][0]['byteLength'] = len(B); j = json.dumps(G, separators=(',', ':'), ensure_ascii=False).encode(); j += b' '*(-len(j) % 4); alvo = os.path.join(os.environ['PARA'], os.path.basename(m.f)) if os.environ.get('PARA') else m.f; tmp = alvo+'.novo'      # PARA=pasta grava copias e nao mexe nos originais
    open(tmp, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28+len(j)+len(B))+struct.pack('<II', len(j), 0x4E4F534A)+j+struct.pack('<II', len(B), 0x004E4942)+bytes(B)); os.replace(tmp, alvo)
CACHE = {}
def um(a):
    f, gr = a; m = Mon(f); m.nao |= np.array([bool(os.environ.get('SEM') and re.match(os.environ['SEM'], o)) for o in m.oss]); tam = CACHE.setdefault('t', None) or CACHE.update(t=[Tamer(q) for q in TAM]) or CACHE['t']; es = [acha(m, S, tam) for S in TAMANHOS]
    es = [e for e in es if e]; c = [e for e in es if e['cabeca'] > .5 and e['modo'] == 'cima']+[e for e in es if e['cabeca'] > .5]; m.alvo = np.array(min(c, key=lambda e: abs(e['tamanho']-1.))['ponto']) if c else None
    amp = 1.
    for _ in range(4):                                 # se o ponto sai do lugar, a cabeca mexe menos
        fo = folga(m, amp, es); pior = max(max(abs(a), abs(b))/(.014+.010*e['tamanho']) for e, (a, b) in zip(es, fo))
        if pior <= 1 or amp <= .3: break
        amp = max(.3, round(amp*min(.9, 1/pior), 2))
    for e, (a, b) in zip(es, fo): e.update(sobe=float(b), desce=float(a))
    if gr: grava(m, amp, es)
    return os.path.basename(f)[:-4], dict(altura=round(float(m.H), 3), intensidade=amp, bipede=bool(m.bip), tamanhos=es)
if __name__ == '__main__':
    from multiprocessing import Pool
    a = sys.argv[1:]; gr = '--grava' in a; q = [x for x in a if x[0] != '-']; fs = [f for f in sorted(glob.glob(AQUI+'/*.glb')+glob.glob(AQUI+'/dex/*.glb')) if not q or any(x in os.path.basename(f) for x in q)]
    sai = os.path.join(AQUI, 'carinho.json') if gr and not os.environ.get('PARA') else os.environ.get('SAI'); velho = json.load(open(sai, encoding='utf8')) if sai and q and os.path.exists(sai) else {}; R = {}
    with Pool(int(os.environ.get('NUCLEOS', 4))) as p:
        for n, r in p.imap_unordered(um, [(f, gr) for f in fs]):
            R[n] = r
            if sai and (len(R) % 10 == 0 or len(R) == len(fs)): json.dump(dict(sorted({**velho, **R}.items())), open(sai, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    ruim = [(n, e) for n, r in R.items() for e in r['tamanhos'] if e['entra'] > .03 or e['rugas'] > .08 or max(abs(e['sobe']), abs(e['desce'])) > .016+.010*e['tamanho'] or (e['modo'] == 'cima' and not YMIN-.03 <= e['altura'] <= YMAX+.03)]
    for n, r in sorted(R.items()):
        f = [S for S in TAMANHOS if S not in [e['tamanho'] for e in r['tamanhos']]]
        if f: print('%-28s sem lugar para a mao em %s m' % (n, f))
    print(len(R), 'mons x', len(TAMANHOS), 'tamanhos;', len(ruim), 'casos fora da folga')
    for n, e in sorted(ruim, key=lambda x: (x[1]['tamanho'], x[0])): print('%-28s %.1f m  %-6s altura %.2f giro %4d  corpo entra %3.0f mm  rugas %3.0f mm  mexe %3.0f a %3.0f mm  %s' % (n, e['tamanho'], e['modo'], e['altura'], e['giro'], e['entra']*1000, e['rugas']*1000, e['desce']*1000, e['sobe']*1000, e['osso']))
