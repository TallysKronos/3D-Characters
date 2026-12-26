"""Animacoes dos tamers. uso: python leve/animar.py modelo.vrm saida.glb
Cada clipe e uma lista de poses-chave; bracos e pernas sao resolvidos quadro a quadro (pes plantados, mao presa no pulso) nas medidas do corpo que recebe.
Clipes: espera e andar (repetem sem emenda; andar traz em 'extras' a velocidade em m/s que casa com o passo), escalar e escalar_parado (repetem; extras: parede = distancia da origem ate a parede em m, sobe = m/s), pular (extras: sai, topo em s, altura = m por quadro), cair (repete no ar), aterrissar (comeca no toque), subir_borda (extras: borda = altura, parede, raiz = [frente, cima] em m por quadro para o jogo mover o tamer, fim), carinho_baixo, carinho_joelho, carinho_joelho_alto (de joelhos), carinho_medio, carinho_alto e carinho_gigante (palma na vertical; extras: ponto = onde a mao encosta, em m; o par e o clipe carinho de cada mon, ver mascotes/carinho.py), rolar (extras: avanco = metros por quadro, distancia), captura, evolucao, dano, dano_critico (termina sentado) e levantar. Em 'extras' de cada clipe: segura = [inicio, fim] do trecho que pode repetir; solta = instante em que o efeito nasce.
montado, montado_andar, montado_correr: sentado no braco da montaria (origem = assento; mesma duracao de espera, andar e correr dela; ver mascotes/montaria.py)."""
import json, os, struct, sys, math, numpy as np
ARQ, SAI = sys.argv[1:3]; FPS = 30; b_ = open(ARQ, 'rb').read(); nj = struct.unpack('<I', b_[12:16])[0]; G = json.loads(b_[20:20+nj]); BIN = bytearray(b_[28+nj:28+nj+struct.unpack('<I', b_[20+nj:24+nj])[0]])
NO = G['nodes']; HB = {x['bone']: x['node'] for x in G['extensions']['VRM']['humanoid']['humanBones']}; PAI = {c: i for i, n in enumerate(NO) for c in n.get('children', [])}
v3 = lambda *a: np.array(a, float); un = lambda v: v/max(1e-9, np.linalg.norm(v)); rad = math.radians
T0 = {i: np.array(n.get('translation', (0, 0, 0)), float) for i, n in enumerate(NO)}; assert all(np.allclose(NO[i].get('rotation', (0, 0, 0, 1)), (0, 0, 0, 1)) for i in HB.values())
def repouso(i): p = v3(0, 0, 0); [p := p+T0[k] for k in iter_pais(i)]; return p
def iter_pais(i):
    while i is not None: yield i; i = PAI.get(i)
P0 = {k: repouso(i) for k, i in HB.items()}
# eixos: x = direita da personagem, y = cima, -z = frente
def rx(g): c, s = math.cos(rad(g)), math.sin(rad(g)); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def ry(g): c, s = math.cos(rad(g)), math.sin(rad(g)); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def rz(g): c, s = math.cos(rad(g)), math.sin(rad(g)); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
gira = lambda v: ry(v[0])@rx(-v[1])@rz(-v[2])         # (para a esquerda, para a frente, inclina para a direita), em graus
def base(d, u): d = un(d); u = un(u-d*(u@d)); return np.stack([d, u, np.cross(d, u)], 1)
def eixo(a, g): a = un(a); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return np.eye(3)+math.sin(g)*K+(1-math.cos(g))*K@K
def dois(A, v1, v2, alvo, polo, u0):                   # dois ossos: devolve as rotacoes de mundo e as posicoes; u0 = lado de fora da dobra em repouso
    a, b = np.linalg.norm(v1), np.linalg.norm(v2); d = alvo-A; L = min(max(np.linalg.norm(d), abs(a-b)*1.05+1e-4), (a+b)*.992); d = un(d); c = (a*a+L*L-b*b)/(2*a*L); p = un(polo-d*(polo@d)); J = A+d*a*c+p*a*math.sqrt(max(0, 1-c*c)); F = A+d*L
    d1, d2 = un(J-A), un(F-J); n = np.cross(d, p); return base(d1, np.cross(n, d1))@base(v1, u0).T, base(d2, np.cross(n, d2))@base(v2, u0).T, J, F      # pelo plano da dobra: nao inverte com o joelho muito fechado
LP = P0['hips'][1]; AR = np.linalg.norm(T0[HB['leftLowerArm']])+np.linalg.norm(T0[HB['leftHand']]); OMB = P0['rightUpperArm'][0]; ESC = LP/.889
def acc(i): a = G['accessors'][i]; bv = G['bufferViews'][a['bufferView']]; t = {5126: 'f4', 5123: 'u2', 5121: 'u1', 5125: 'u4'}[a['componentType']]; n = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}[a['type']]; o = bv.get('byteOffset', 0)+a.get('byteOffset', 0); st = bv.get('byteStride') or 0; z = np.dtype(t).itemsize*n; return np.array(np.ndarray((a['count'], n), t, bytes(BIN[o:o+(st or z)*a['count']]), 0, (st or z, np.dtype(t).itemsize)))
MALHA = []                                             # pontos com peso, para medir o chao, o quadril e o pulso
for i, n in enumerate(NO):
    if 'mesh' in n and 'skin' in n:
        sk = G['skins'][n['skin']]['joints']; feito = set()
        for p in G['meshes'][n['mesh']]['primitives']:
            a = p['attributes']; ch = (a['POSITION'], a.get('JOINTS_0'))
            if ch in feito or a.get('JOINTS_0') is None: continue
            feito.add(ch); w = acc(a['WEIGHTS_0']); w = w/w.sum(1, keepdims=True) if w.dtype.kind == 'f' else w/w.sum(1, keepdims=True).astype(float); MALHA.append((acc(a['POSITION']), np.array(sk)[acc(a['JOINTS_0'])], w))
VP = np.vstack([m[0] for m in MALHA]).astype(float); VJ = np.vstack([m[1] for m in MALHA]); VW = np.vstack([m[2] for m in MALHA]); _, un_ = np.unique(np.round(np.c_[VP, VJ], 4), axis=0, return_index=True); VP, VJ, VW = VP[un_], VJ[un_], VW[un_]
NOME = [n.get('name', '') for n in NO]; dono = VJ[np.arange(len(VJ)), VW.argmax(1)]; ehum = np.isin(dono, list(HB.values())); de = lambda *k: np.isin(dono, [HB[q] for q in k])
_f = VP[de('leftLowerArm')]; _pu = P0['leftHand']; _m = np.abs(_f[:, 0]-_pu[0]) < .05*ESC; RPU = float(np.clip(np.abs(_f[_m][:, 1]-_pu[1]).max() if _m.any() else .022, .018, .042))      # raio do pulso (sem deixar o punho da roupa abrir demais a mao)
_q = VP[de('hips', 'leftUpperLeg', 'rightUpperLeg') & (np.abs(VP[:, 1]-P0['hips'][1]) < .10*ESC)]; LQ = np.abs(_q[:, 0]).max() if len(_q) else .19; FQ = -_q[:, 2].min() if len(_q) else .1; BQ = _q[:, 2].max() if len(_q) else .1         # meia largura, frente e costas do quadril
PEITO = v3(0, (P0['leftUpperArm'][1]+P0['rightUpperArm'][1])/2, P0['leftUpperArm'][2])

# ---------- pose -> esqueleto
def braco_solto(l):                                    # bracos caidos, no mesmo angulo das provas de pose
    s = 1 if l == 'left' else -1; Rs = rz(s*8); Rb = Rs@rz(s*(58 if LQ < .22 else 50)); o = P0[l+'UpperArm']; p = P0[l+'Shoulder']+Rs@T0[HB[l+'UpperArm']]; Rl = Rb@ry(s*-14); return (p+Rb@T0[HB[l+'LowerArm']]+Rl@T0[HB[l+'Hand']]-PEITO)/AR, Rl@v3(-s, 0, 0), Rl@v3(0, -1, 0)
SO = {l: braco_solto(l) for l in ('left', 'right')}
BASE = dict(quad=(0, 0, 0), rq=(0, 0, 0), tr=(0, 0, 0), cab=(0, 0, 0), face={}, pl=0., jf=0., dedos_e=14., dedos_d=14., abre_e=0., abre_d=0., pega=0.)
for l, k in (('left', 'e'), ('right', 'd')):
    s = 1 if l == 'left' else -1; BASE.update({'pe_'+k: (0, 0, 0), 'rp_'+k: (s*7, 0, 0), 'jo_'+k: (-s*.12, 0, -1), 'mp_'+k: tuple(SO[l][0]), 'md_'+k: tuple(SO[l][1]), 'mn_'+k: tuple(SO[l][2]), 'co_'+k: (-s*.35, -.25, 1), 'ax_'+k: 0., 'ch_'+k: 0., 'mc_'+k: (0, 0, 0), 'lp_'+k: (0, -.5, -.3), 'lr_'+k: 0., 'jl_'+k: (0, 0, -1)})
# pl 1 = pernas presas ao quadril (corpo rolando): lp = pe a partir da junta, lr = ponta do pe, jl = rumo do joelho; jf 1 = joelho sempre dobra para a frente do quadril, em qualquer giro
    # mp: mao a partir do meio dos ombros (em bracos); ax 0 = gira com o peito, 1 = eixos do mundo; ch 1 = ponto fixo no chao (mc, em pernas); md, mn: rumo dos dedos e da palma; co: para onde aponta o cotovelo
def resolve(q):
    R, L = {}, {}; H = P0['hips']+v3(*q['quad'])*LP; Rh = gira(q['rq']); t = np.array(q['tr'])/2; Rs = Rh@gira(t); Rc = Rs@gira(t); Rk = gira(q['cab']); X = {}
    off = lambda b: T0[HB[b]]; ps = H+Rh@off('spine'); pc = ps+Rs@off('chest'); up = 'upperChest' in HB; pn = pc+Rc@(P0['neck']-P0['chest']); Rn = meio(Rc, Rk, .5); W = {'hips': Rh, 'spine': Rs, 'chest': Rc, 'neck': Rn, 'head': Rk}
    if up: W['upperChest'] = Rc
    J = {'hips': H, 'spine': ps, 'chest': pc, 'neck': pn, 'head': pn+Rn@(P0['head']-P0['neck'])}; C = pc+Rc@(PEITO-P0['chest'])
    def mao(l, alvo, Rm):
        k = l[0].replace('l', 'e').replace('r', 'd'); s = 1 if l == 'left' else -1; psh = pc+Rc@(P0[l+'Shoulder']-P0['chest']); a0 = psh+Rc@off(l+'UpperArm'); dv = Rc.T@(alvo-a0)/AR; Ro = Rc@rz(s*float(np.clip(-dv[1]*8, -22, 8)))@ry(s*-float(np.clip(-dv[2]*14, -8, 14))); a0 = psh+Ro@off(l+'UpperArm')      # o ombro acompanha a mao
        R1, R2, co, pu = dois(a0, off(l+'LowerArm'), off(l+'Hand'), alvo, Rc@v3(*q['co_'+k]), v3(0, 0, 1)); e = v3(-s, 0, 0); D_ = R2.T@Rm; tw = math.atan2((D_@v3(0, 1, 0))[2], (D_@v3(0, 1, 0))[1]); R2 = R2@eixo(v3(1, 0, 0), max(-1.4, min(1.4, tw))*.6)     # parte da torcao da mao passa para o antebraco
        W.update({l+'Shoulder': Ro, l+'UpperArm': R1, l+'LowerArm': R2, l+'Hand': Rm}); J.update({l+'Hand': pu, l+'LowerArm': co, l+'UpperArm': a0}); return pu
    def alvo(k):
        a = q['ax_'+k]; Rx = meio(Rc, np.eye(3), a); p = C+Rx@v3(*q['mp_'+k])*AR; s = 1 if k == 'e' else -1; Rm = base(Rx@v3(*q['md_'+k]), Rx@v3(*q['mn_'+k]))@base(v3(-s, 0, 0), v3(0, -1, 0)).T; c = q['ch_'+k]
        if c: Rm = base(meia(Rx@v3(*q['md_'+k]), v3(*q['md_'+k]), c), meia(Rx@v3(*q['mn_'+k]), v3(*q['mn_'+k]), c))@base(v3(-s, 0, 0), v3(0, -1, 0)).T; p = p*(1-c)+v3(*q['mc_'+k])*LP*v3(1, 0, 1)*c+v3(0, q['mc_'+k][1]*LP, 0)*c
        return p, Rm
    pd, Rd = alvo('d'); pu = mao('right', pd, Rd); pe, Re = alvo('e'); g = q['pega']
    if g:                                              # a esquerda segura o pulso direito por baixo e pelo lado
        f = un(pu-J['rightLowerArm']); lado = un(np.cross(v3(0, 1, 0), f)); lado = lado if lado@(C+Rc@v3(-OMB, 0, 0)-pu) > 0 else -lado; n = un(v3(0, .75, 0)-lado*.66); n = un(n-f*(n@f)); d = un(np.cross(f, n)); d = d if d@lado < 0 else -d; d = un(d+f*.30); n = un(n-d*(n@d)); alv = pu-f*.030*ESC-n*(RPU+.014)-d*.062*ESC; Rg = base(d, n)@base(v3(-1, 0, 0), v3(0, -1, 0)).T; pe = pe*(1-g)+alv*g; Re = meio(Re, Rg, g)
    mao('left', pe, Re)
    for l, k in (('left', 'e'), ('right', 'd')):
        Rp = gira(q['rp_'+k]); at = v3(P0[l+'Foot'][0], P0[l+'Foot'][1], P0[l+'Foot'][2])+v3(*q['pe_'+k])*LP; a0 = H+Rh@off(l+'UpperLeg'); pol = meio(Rh, ry(q['rp_'+k][0]), .5)@v3(*q['jo_'+k]); c = q['pl']
        if c: at = at*(1-c)+(a0+Rh@v3(*q['lp_'+k])*LP)*c; Rp = meio(Rp, Rh@gira((0, q['lr_'+k], 0)), c); pol = meia(pol, Rh@v3(*q['jl_'+k]), c)
        if q['jf']: s = 1 if l == 'right' else -1; pol = meia(un(pol), un(np.cross(Rh@v3(1, 0, 0), un(at-a0))+Rh@v3(s*.22, 0, 0)), q['jf'])
        R1, R2, jo, pt = dois(a0, off(l+'LowerLeg'), off(l+'Foot'), at, pol, v3(0, 0, -1)); W.update({l+'UpperLeg': R1, l+'LowerLeg': R2, l+'Foot': Rp}); J.update({l+'Foot': pt, l+'LowerLeg': jo})
        if l+'Toes' in HB: W[l+'Toes'] = Rp@rx(max(0, q['rp_'+k][1])*.9)
    loc = {}
    for b, Rw in W.items(): p = next((x for x in iter_pais(PAI.get(HB[b])) if x in IH and IH[x] in W), None); loc[HB[b]] = (W[IH[p]].T if p is not None else np.eye(3))@Rw
    for l, k in (('left', 'e'), ('right', 'd')):
        s = 1 if l == 'left' else -1; c = q['dedos_'+k]; ab = q['abre_'+k]
        for n_, (d, le) in enumerate((('Index', 1.), ('Middle', .25), ('Ring', -.45), ('Little', -1.1))):
            for j, m in (('Proximal', 1), ('Intermediate', 1.05), ('Distal', .75)): loc[HB[l+d+j]] = (ry(-s*le*ab) if j == 'Proximal' else np.eye(3))@rz(s*c*m*(1+.04*n_))
        for j, m in (('Proximal', .5), ('Intermediate', .8), ('Distal', .9)): h = max(0, c-14)*.62; loc[HB[l+'Thumb'+j]] = ry(s*h*m-(s*ab*.8 if j == 'Proximal' else 0))@rz(s*h*.5*m)
    return loc, H-(repouso(PAI[HB['hips']]) if HB['hips'] in PAI else 0), J, W
IH = {i: k for k, i in HB.items()}
def quat(R):
    t = np.trace(R)
    if t > 0: s = math.sqrt(t+1)*2; q = [(R[2, 1]-R[1, 2])/s, (R[0, 2]-R[2, 0])/s, (R[1, 0]-R[0, 1])/s, s/4]
    else:
        i = int(np.argmax(np.diag(R))); j, k = (i+1) % 3, (i+2) % 3; s = math.sqrt(max(1e-12, 1+R[i, i]-R[j, j]-R[k, k]))*2; q = [0]*4; q[i] = s/4; q[j] = (R[j, i]+R[i, j])/s; q[k] = (R[k, i]+R[i, k])/s; q[3] = (R[k, j]-R[j, k])/s
    return un(np.array(q))
def meio(A, B, t):                                     # caminho mais curto entre duas rotacoes
    if t <= 0: return A
    if t >= 1: return B
    q = quat(A.T@B); q = q if q[3] >= 0 else -q; g = 2*math.acos(min(1, q[3])); return A if g < 1e-6 else A@eixo(q[:3], g*t)
meia = lambda a, b, t: un(a*(1-t)+b*t)
def pele(loc, H):                                      # malha deformada (so para medir)
    M = {}
    def mundo(i):
        if i in M: return M[i]
        R = loc.get(i, np.eye(3)); t = H if i == HB['hips'] else T0[i]; p = PAI.get(i); M[i] = (R, t) if p is None else (mundo(p)[0]@R, mundo(p)[1]+mundo(p)[0]@t); return M[i]
    o = np.zeros_like(VP)
    for j in np.unique(VJ):
        m = (VJ == j) & (VW > 0); w = (VW*m).sum(1); k = w > 0
        if k.any(): R, t = mundo(int(j)); o[k] += w[k, None]*((VP[k]-repouso(int(j)))@R.T+t)
    return o

# pecas soltas (caudas, abas, trancas): quem atravessaria o chao se levanta so o bastante para pousar nele
CAD = {}
for i, n in enumerate(NOME):
    if n.lower().startswith(('roupa_', 'cabelo_')) and n.endswith('_0'):
        o = [i]
        while NO[o[-1]].get('children'): o.append(NO[o[-1]]['children'][0])
        k = np.isin(dono, o)
        if k.any(): CAD[i] = (o, k)
def mundos(loc, H):
    M = {}
    def m_(i):
        if i not in M: R = loc.get(i, np.eye(3)); t = H if i == HB['hips'] else T0[i]; p = PAI.get(i); M[i] = (R, t) if p is None else (m_(p)[0]@R, m_(p)[1]+m_(p)[0]@t)
        return M[i]
    return m_
def pousa(locs, Hs, V):
    for r_, (o, k) in CAD.items():
        pv = VP[k]-repouso(r_); cen = pv.mean(0); fr = [f for f in range(len(locs)) if V[f][k][:, 1].min() <= -.004]; pai = {f: mundos(locs[f], Hs[f])(PAI[r_]) for f in fr}; eix = []
        if not fr: continue
        for f in fr: Rp = pai[f][0]; ex = np.cross(Rp@cen, v3(0, 1, 0)); eix.append(Rp.T@ex/np.linalg.norm(cen))
        ref = max(eix, key=np.linalg.norm); ex = un(sum(e if e@ref >= 0 else -e for e in eix)); am = np.zeros(len(locs))      # um eixo so por peca, para ela nao torcer no meio do caminho
        def livre(f, g): Rp, tp = pai[f]; return ((tp+Rp@T0[r_])[1]+((pv@eixo(ex, rad(g)).T)@Rp.T)[:, 1]).min()
        for f in fr: am[f] = next((g for g in range(0, 150, 4) if livre(f, g) > -.004), None) or max(range(0, 150, 4), key=lambda g: livre(f, g))
        w = np.array([max(am[max(0, f-2):f+3]) for f in range(len(am))]); w = np.convolve(np.pad(w, 2, 'edge'), np.ones(5)/5, 'valid'); print('   pousa', NOME[r_], 'ate %d graus' % w.max())
        for f in range(len(locs)):
            if w[f]: locs[f][r_] = eixo(ex, rad(w[f]))

# ---------- poses-chave (posicoes de quadril e pes em pernas; de maos em bracos)
def P(ant, **k): q = dict(ant); q.update(k); return q
KS = OMB/AR; XQ = (LQ+.05*ESC)/AR; GORDO = LQ > .22
sol = lambda l: {a+l: BASE[a+l] for a in ('mp_', 'md_', 'mn_', 'co_', 'ax_', 'dedos_', 'abre_')}
N = BASE
# -- captura
c1 = P(N, quad=(.03, -.10, .05), rq=(-22, 10, 0), tr=(-22, 8, 0), cab=(4, 4, 0), pe_e=(-.05, 0, -.10), pe_d=(.10, 0, .16), mp_d=(KS+.18, -.55, .20), md_d=(-.1, .2, -1), mn_d=(-1, 0, 0), co_d=(.5, 0, 1), dedos_d=70, mp_e=(-.30, -.35, -.62), md_e=(.5, .5, -.6), mn_e=(.2, -.5, -.6), dedos_e=20, face=dict(browDownLeft=.7, browDownRight=.7, mouthPressLeft=.4, mouthPressRight=.4))
cp = dict(rq=(16, 26, 0), tr=(14, 10, 0), cab=(0, 3, 0), pe_e=(-.13, 0, .20), pe_d=(.07, 0, -.24), rp_e=(26, 0, 0), rp_d=(-4, 0, 0), jo_e=(-.35, 0, -1), jo_d=(.10, 0, -1))
c2 = P(c1, quad=(0, -.19, .0), **cp, ax_d=1., mp_d=(.10, .10, -1.30), md_d=(0, .92, -.40), mn_d=(0, -.35, -1), co_d=(.7, -.7, .2), dedos_d=0, abre_d=13, face=dict(browDownLeft=1, browDownRight=1, jawOpen=.35, fala_E=.5), mp_e=(-.25, -.25, -.55), co_e=(-1, -.6, .1), pega=0.)
c3 = P(c2, quad=(0, -.165, .012), mp_d=(.10, .06, -1.16), pega=1., dedos_e=50, face=dict(browDownLeft=1, browDownRight=1, mouthStretchLeft=.4, mouthStretchRight=.4, fala_E=.35))
c4 = P(c3, quad=(.006, -.180, .034), rq=(13, 23, 0), tr=(12, 7, 0), mp_d=(.10, .09, -1.12))
c5 = P(c3, quad=(.02, -.21, .09), rq=(0, 10, 0), tr=(-4, 4, 0), mp_d=(.16, -.12, -.72), md_d=(0, .5, -.9), dedos_d=78, abre_d=0, pega=1.)
CAP = [(0, N), (.10, N), (.36, c1), (.44, c1), (.60, c2), (.80, c3), (1.15, c4), (1.50, c3), (1.85, c4), (2.20, c3), (2.42, c5), (2.62, P(c5, pega=0., mp_e=(-.45, -.55, -.50), dedos_e=25)), (3.05, N)]
# -- evolucao: o braco do laco cruza o peito e sobe, punho fechado e pulso a mostra
e1 = P(N, quad=(-.03, -.14, .02), rq=(24, 14, 0), tr=(20, 12, 0), cab=(6, 10, 0), pe_e=(-.10, 0, .06), pe_d=(.10, 0, -.04), mp_d=(-.26, -.10, -.62), md_d=(-.75, .60, -.2), mn_d=(0, -.2, 1), co_d=(.8, -.6, -.3), dedos_d=78, mp_e=(-KS-.05, -.45, -.45), md_e=(.6, .3, -.6), mn_e=(.3, -.3, 1), co_e=(-1, -.4, .3), dedos_e=74, face=dict(eyeBlinkLeft=.85, eyeBlinkRight=.85, browDownLeft=.7, browDownRight=.7))
e2 = P(e1, quad=(.02, -.17, .01), rq=(-20, 4, 0), tr=(-14, -12, 0), cab=(-2, -7, 0), pe_e=(-.20, 0, -.24), pe_d=(.19, 0, .18), rp_e=(4, 0, 0), rp_d=(-34, 0, 0), jo_e=(-.15, 0, -1), jo_d=(.4, 0, -1), ax_d=1., mp_d=(KS+.34, .84, -.66), md_d=(.10, 1, -.22), mn_d=(-.35, -.15, -1), co_d=(1, -.5, .1), mp_e=(-XQ-.02, -1.02, .02), md_e=(.25, -.6, -.6), mn_e=(1, 0, .2), co_e=(-1, 0, .9), face=dict(browDownLeft=.8, browDownRight=.8, jawOpen=.55, fala_A=.5, mouthSmileLeft=.5, mouthSmileRight=.5))
e3 = P(e2, quad=(.015, -.15, .008), tr=(-13, -8, 0), cab=(-2, -4, 0), mp_d=(KS+.30, .78, -.62), face=dict(browDownLeft=.7, browDownRight=.7, mouthSmileLeft=.8, mouthSmileRight=.8, jawOpen=.15))
e4 = P(e3, quad=(.018, -.163, .010), tr=(-12, -10, 0), mp_d=(KS+.31, .80, -.62))
EVO = [(0, N), (.08, N), (.42, e1), (.56, e1), (.74, e2), (.95, e3), (1.35, e4), (1.75, e3), (2.15, e4), (2.55, e3), (2.75, P(e3, mp_d=(KS+.30, .10, -.72), quad=(.01, -.06, 0))), (3.10, N)]
# -- dano
DOR = dict(eyeBlinkLeft=.9, eyeBlinkRight=.9, browInnerUp=.6, mouthStretchLeft=.6, mouthStretchRight=.6, jawOpen=.25)
d1 = P(N, quad=(.01, -.05, .10), rq=(-12, -10, 3), tr=(-10, -20, 4), cab=(-14, -20, 8), pe_d=(.05, .05, .16), rp_d=(-14, 14, 0), mp_e=(-KS-.38, -.40, -.42), mp_d=(KS+.42, -.30, -.30), md_e=(-.4, .2, -.9), md_d=(.5, .3, -.8), co_e=(-1, -.3, .5), co_d=(1, -.3, .5), dedos_e=30, dedos_d=30, abre_e=8, abre_d=8, face=P(DOR, jawOpen=.6))
d2 = P(d1, quad=(0, -.13, .12), rq=(-6, 18, 0), tr=(-6, 26, 0), cab=(-4, 24, 4), pe_d=(.05, 0, .26), rp_d=(-22, 0, 0), mp_e=(-.10, -.62, -(FQ+.075*ESC)/AR), md_e=(.9, -.1, -.1), mn_e=(0, 0, 1), co_e=(-1, -.2, .1), mp_d=(KS+.10, -.75, -.42), md_d=(-.2, -.7, -.6), mn_d=(-1, 0, .2), co_d=(1, 0, .6), dedos_e=26, dedos_d=52, abre_e=0, abre_d=0, face=DOR)
d3 = P(d2, quad=(0, -.10, .10), tr=(-4, 20, 0), cab=(0, 12, 2), face=dict(eyeSquintLeft=.8, eyeSquintRight=.8, browDownLeft=.6, browDownRight=.6, mouthFrownLeft=.6, mouthFrownRight=.6))
DAN = [(0, N), (.10, d1), (.17, d1), (.36, d2), (.55, d3), (.72, d3), (.90, P(N, quad=(0, -.05, .04), rq=(-2, 5, 0), tr=(0, 5, 0), pe_d=(.02, .04, .10), rp_d=(-10, 10, 0))), (1.08, N)]
# -- dano critico: arrancado do chao, cai sentado, quica e fica
def chao(q):                                           # altura do quadril em que o assento encosta no chao, com esta roupa
    m = de('hips', 'spine', 'leftUpperLeg', 'rightUpperLeg'); q = P(q); lo = -1.05
    for _ in range(4): y = pele(*resolve(q)[:2])[m][:, 1].min(); q['quad'] = (q['quad'][0], q['quad'][1]-y/LP, q['quad'][2])
    return q['quad'][1]
AB = .10+(LQ-.17)*.6; TZ = .46
s0 = P(N, quad=(0, -.80, TZ), rq=(0, -20, 0), tr=(0, -6, 0), cab=(0, 6, 0), pe_e=(-AB, .02, -.34), pe_d=(AB, .02, -.28), rp_e=(16, -22, 0), rp_d=(-16, -22, 0), jo_e=(-.35, .8, -.5), jo_d=(.35, .8, -.5), ax_e=1., ax_d=1., ch_e=1., ch_d=1., mc_e=(-(LQ+.09*ESC)/LP, .045, TZ+(BQ+.10*ESC)/LP), mc_d=((LQ+.09*ESC)/LP, .045, TZ+(BQ+.10*ESC)/LP), md_e=(-.75, -.05, .65), md_d=(.75, -.05, .65), mn_e=(0, -1, 0), mn_d=(0, -1, 0), co_e=(-.5, .2, 1), co_d=(.5, .2, 1), dedos_e=4, dedos_d=4, abre_e=9, abre_d=9)
MAOS = [i for k, i in HB.items() if 'Hand' in k or k.endswith('Distal') or k.endswith('Proximal')]; mmao = np.isin(dono, MAOS)
for LEAN in range(20, 47, 3):                          # quem tem o braco curto para a altura do assento reclina mais e apoia os dedos
    g_ = (LEAN-20)/26; s0 = P(s0, rq=(0, -LEAN, 0), tr=(0, -6-10*g_, 0), md_e=(-.75, -.05-1.1*g_, .65), md_d=(.75, -.05-1.1*g_, .65), mn_e=(0, -1, -1.2*g_), mn_d=(0, -1, -1.2*g_), quad=(0, -.80, TZ)); YS = chao(s0)-.05*g_; s0['quad'] = (0, YS, TZ); hy = pele(*resolve(s0)[:2])[mmao][:, 1].min()
    if hy < .02: break
if hy < 0: s0['mc_e'] = tuple(v3(*s0['mc_e'])-v3(0, hy/LP, 0)); s0['mc_d'] = tuple(v3(*s0['mc_d'])-v3(0, hy/LP, 0))
k1 = P(d1, quad=(0, .02, .14), rq=(0, -16, 0), tr=(0, -8, 0), cab=(0, 16, 0), pe_e=(-.03, .03, .02), pe_d=(.03, .02, .04), rp_e=(8, -12, 0), rp_d=(-8, -12, 0), mp_e=(-KS-.45, -.05, -.66), mp_d=(KS+.45, -.05, -.66), co_e=(-1, .1, .4), co_d=(1, .1, .4), face=dict(eyeWideLeft=1, eyeWideRight=1, jawOpen=.8, browInnerUp=.9))
k2 = P(k1, quad=(0, YS*.45, TZ*.72), rq=(0, -26, 0), tr=(0, 4, 0), cab=(0, 8, 0), pe_e=(-AB*.8, .14, -.30), pe_d=(AB*.8, .18, -.26), rp_e=(12, -38, 0), rp_d=(-12, -38, 0), mp_e=(-KS-.60, .15, -.35), mp_d=(KS+.60, .15, -.35), jo_e=(-.3, .8, -.6), jo_d=(.3, .8, -.6))
k3 = P(s0, tr=(0, 8, 0), rq=(0, -LEAN+4, 0), cab=(0, 22, 0), pe_e=(-AB, .20, -.42), pe_d=(AB, .24, -.38), rp_e=(14, -46, 0), rp_d=(-14, -46, 0), face=P(DOR, jawOpen=.7))
k4 = P(s0, quad=(0, YS+.045, TZ+.02), rq=(0, -LEAN-3, 0), cab=(0, 0, 0), pe_e=(-AB, .10, -.40), pe_d=(AB, .12, -.36), rp_e=(16, -34, 0), rp_d=(-16, -34, 0), face=DOR)
k5 = P(s0, tr=(0, s0['tr'][1]+6, 0), cab=(0, 18, 0), face=DOR); TONTO = dict(eyeSquintLeft=.7, eyeSquintRight=.7, browInnerUp=.7, mouthFrownLeft=.5, mouthFrownRight=.5, jawOpen=.12)
bal = lambda y, r: P(s0, tr=(y*.2, s0['tr'][1]+2, r*.3), cab=(y, 12, r), face=TONTO)
s1 = P(s0, cab=(0, 8, 0), face=TONTO); s2 = P(s1, tr=(0, s0['tr'][1]+2, 0), cab=(0, 11, 0))
CRI = [(0, N), (.09, k1), (.17, P(k1, quad=(0, .04, .22))), (.34, k2), (.46, k3), (.58, k4), (.70, k5), (.92, bal(20, 6)), (1.12, bal(-20, -6)), (1.32, bal(12, 4)), (1.55, s1), (1.95, s2), (2.35, s1)]
l1 = P(s1, quad=(0, YS+.02, TZ-.04), rq=(0, 16, 0), tr=(0, 26, 0), cab=(0, 14, 0), pe_e=(-AB, 0, -.02), pe_d=(AB, 0, .06), rp_e=(14, 0, 0), rp_d=(-14, 0, 0), jo_e=(-.4, .4, -1), jo_d=(.4, .4, -1), face=dict(browDownLeft=.6, browDownRight=.6, mouthPressLeft=.6, mouthPressRight=.6))
l2 = P(l1, quad=(0, YS*.52, .10), rq=(0, 34, 0), tr=(0, 26, 0), cab=(0, 16, 0), ch_e=0., ch_d=0., ax_e=0., ax_d=0., mp_e=(-KS-.02, -.78, -.40), mp_d=(KS+.02, -.78, -.40), md_e=(0, -.8, -.5), md_d=(0, -.8, -.5), mn_e=(0, -.4, 1), mn_d=(0, -.4, 1), co_e=(-1, 0, .5), co_d=(1, 0, .5), dedos_e=22, dedos_d=22, abre_e=0, abre_d=0)
LEV = [(0, s1), (.36, l1), (.74, l2), (1.05, P(N, quad=(0, -.07, .02), rq=(0, 10, 0), tr=(0, 12, 0), cab=(0, 8, 0), pe_e=(-AB*.5, 0, 0), pe_d=(AB*.5, 0, .03))), (1.35, N)]
# -- espera e andar: repetem; f = fase do ciclo (0 a 1)
TAU = 2*math.pi; cs_ = lambda f: math.cos(TAU*f); sn_ = lambda f: math.sin(TAU*f)
def braco_gira(q, k, g, curto=0.):                     # leva o braco solto g graus para a frente (negativo = para tras)
    s = -1 if k == 'e' else 1; o = v3(s*KS, 0, 0); R = rx(g); q['mp_'+k] = tuple(o+R@(v3(*BASE['mp_'+k])-o)*(1-curto)); q['md_'+k] = tuple(rx(g*1.25)@v3(*BASE['md_'+k])); q['mn_'+k] = tuple(rx(g*1.25)@v3(*BASE['mn_'+k]))
def pisca(t, *ts): return max(max(0, 1-abs(t-u)/.09) for u in ts)
def espera():                                          # 4 s: duas respiracoes e um balanco de peso; sai da pose neutra e volta a ela
    n = 4*FPS; o = []
    for i in range(n+1):
        t = i/FPS; f = t/4; r = (1-cs_(2*f))/2; p = sn_(f); e = (1-cs_(f))/2; q = P(N, quad=(.016*p, -.0095-.003*e-.004*r, 0), rq=(2.5*p, 0, 1.6*p), tr=(-1.5*p, -2.2*r, -2.2*p), cab=(5*sn_(f-.06)+5*sn_(.06), 1.5*r, 1.5*p), dedos_e=14+5*r, dedos_d=14+5*r, face=dict(eyeBlinkLeft=pisca(t, 1.15, 3.05), eyeBlinkRight=pisca(t, 1.15, 3.05)))
        [braco_gira(q, k, 2.2*r+s*1.8*p) for k, s in (('e', 1), ('d', -1))]; o.append(q)
    return np.arange(n+1)/FPS, o
TA, DU, PA = 28, .62, .60 if not GORDO else .52        # quadros por ciclo, parte do ciclo com o pe no chao, comprimento do passo (em pernas)
_pe = VP[de('leftFoot', 'leftToes')]; HA = P0['leftFoot'][1]-max(0, _pe[:, 1].min()); BOLA = v3(0, -HA, T0[HB['leftToes']][2] if 'leftToes' in HB else -.09); CALC = v3(0, -HA, (_pe[:, 2].max()-P0['leftFoot'][2])*.8)
def pe_andando(p):                                     # tornozelo (metros, a partir do repouso) e inclinacao do pe; o pe rola do calcanhar para a ponta
    def chao(u): g = -17*(1-smooth(u/.16)) if u < .16 else 34*smooth((u-.60)/.40) if u > .60 else 0.; piv = CALC if g < 0 else BOLA; return v3(0, 0, PA*LP*(u-.5))+piv-rx(-g)@piv, g
    if p < DU: return chao(p/DU)
    w = (p-DU)/(1-DU); a, b = chao(1.)[0], chao(0.)[0]; va = v3(0, .05, PA*LP/DU)*(1-DU); h = lambda t: (2*t**3-3*t*t+1, t**3-2*t*t+t, -2*t**3+3*t*t, t**3-t*t); c = h(w); z = c[0]*a+c[1]*va+c[2]*b+c[3]*v3(0, -.03, PA*LP/DU)*(1-DU); z[1] += .050*LP*math.sin(math.pi*w)**2; g = 34+12*math.sin(math.pi*min(1, w/.5)) if w < .25 else (34+12)*(1-smooth((w-.25)/.6))-17*smooth((w-.25)/.6); return z, g
smooth = lambda t: (lambda t: t*t*(3-2*t))(min(1, max(0, t)))
def andar(baixa=0.):
    o = []; L = .020 if not GORDO else .030; J = 1. if not GORDO else 1.5
    for i in range(TA+1):
        f = (i % TA)/TA; ap = cs_(f-.31); q = P(N, quad=(-L*ap, -.030-baixa-.013*cs_(2*(f-.06)), .0), rq=(-6*cs_(f), 2, 2.6*J*ap), tr=(13*cs_(f), 3.5+1.2*cs_(2*(f-.10)), -3.6*J*ap), cab=(1.5*cs_(f), 1+1.2*cs_(2*(f-.16)), .8*ap), dedos_e=24, dedos_d=24)
        for k, d, s in (('e', 0., -1), ('d', .5, 1)): z, g = pe_andando((f+d) % 1); q['pe_'+k] = tuple(z/LP-v3(s*(.012 if not GORDO else 0), 0, 0)); q['rp_'+k] = (-s*4, g, 0); a = -cs_(f+d-.03); braco_gira(q, k, 4+(26 if a > 0 else 19)*a, .02+.045*max(0, a))
        o.append(q)
    return np.arange(TA+1)/FPS, o
def solta_pe(qs): return max(np.linalg.norm(J[l+'Foot']-(P0[l+'Foot']+v3(*q['pe_'+k])*LP)) for q in qs for J in (resolve(q)[2],) for l, k in (('left', 'e'), ('right', 'd')))
def assenta(o):                                        # encosta a sola no chao, sem afundar
    for i, q in enumerate(o[1]):
        V = pele(*resolve(q)[:2])
        for l, k, d in (('left', 'e', 0.), ('right', 'd', .5)):
            y = V[de(l+'Foot', l+'Toes')][:, 1].min(); p = q['pe_'+k]
            if ((i/TA+d) % 1) < DU or y < .004: q['pe_'+k] = (p[0], p[1]-(y if ((i/TA+d) % 1) < DU else y-.004)/LP, p[2])
    return o
BX = next((b for b in np.arange(0, .09, .006) if solta_pe(andar(b)[1]) < .0015), .09); AND = assenta(andar(BX)); VEL = PA*LP/(DU*TA/FPS)
CLIPES = dict(espera=(espera(), dict(repete=True)), andar=(AND, dict(repete=True, velocidade=round(float(VEL), 3), pisa=dict(esquerdo=0., direito=round(TA/FPS/2, 3)))), captura=(CAP, dict(segura=[.80, 2.20], solta=.60, mao='rightHand')), evolucao=(EVO, dict(segura=[.95, 2.55], solta=.74, mao='rightLowerArm')), dano=(DAN, {}), dano_critico=(CRI, dict(segura=[1.55, 2.35], impacto=.46)), levantar=(LEV, {}))

# ---------- tempo: curva suave que nao passa do ponto entre as poses
def curva(t, y, x):
    t, y = np.array(t), np.array(y, float); h = np.diff(t)[:, None]; d = np.diff(y, axis=0)/h; m = np.zeros_like(y)
    for i in range(1, len(t)-1): ok = d[i-1]*d[i] > 0; w1, w2 = 2*h[i]+h[i-1], h[i]+2*h[i-1]; m[i] = np.where(ok, (w1+w2)/(w1/np.where(ok, d[i-1], 1)+w2/np.where(ok, d[i], 1)), 0)
    k = np.clip(np.searchsorted(t, x, 'right')-1, 0, len(t)-2); u = ((x-t[k])/(t[k+1]-t[k]))[:, None]; H = (t[k+1]-t[k])[:, None]; return y[k]*(1+2*u)*(1-u)**2+m[k]*H*u*(1-u)**2+y[k+1]*u*u*(3-2*u)+m[k+1]*H*u*u*(u-1)
def quadros(ks):
    x = np.arange(int(round(ks[-1][0]*FPS))+1)/FPS; t = [k[0] for k in ks]; o = [{} for _ in x]
    for c in BASE:
        if c == 'face': continue
        v = [np.atleast_1d(k[1][c]) for k in ks]; r = curva(t, v, x); [o[i].__setitem__(c, float(r[i][0]) if len(r[i]) == 1 else tuple(r[i])) for i in range(len(x))]
    fs = sorted({n for k in ks for n in k[1]['face']}); r = curva(t, [[k[1]['face'].get(n, 0) for n in fs] or [0] for k in ks], x); [o[i].__setitem__('face', dict(zip(fs, np.clip(r[i], 0, 1)))) for i in range(len(x))]; return x, o

# -- escalar e rolar (poses tiradas de fotos de escalada e de cambalhota)
_t = VP[de('hips', 'spine', 'chest', 'upperChest') if 'upperChest' in HB else de('hips', 'spine', 'chest')]; BICO = -_pe[:, 2].min()+P0['leftFoot'][2]; PAR = max(-_t[:, 2].min()+.045*ESC, .25*ESC)      # distancia da origem ate a parede
TE, DE, SE = 40, .68, .60 if not GORDO else .50                              # quadros por ciclo, parte do ciclo agarrado, subida por ciclo (em pernas)
def trecho(p, topo, puxa):                             # altura (pernas) e afastamento da parede (metros) de uma mao ou pe; agarrado, desce na velocidade da subida
    if p < DE: return topo-SE*p, 0., 0.
    w = (p-DE)/(1-DE); a, b = topo-SE*DE, topo; m = -SE*(1-DE); y = (2*w**3-3*w*w+1)*a+(w**3-2*w*w+w)*m+(3*w*w-2*w**3)*b+(w**3-w*w)*m; return y, puxa*math.sin(math.pi*w)**2, math.sin(math.pi*w)
def pose_escala(f, resp=0.):
    MX = (OMB+.035*ESC)/LP; TM = (PEITO[1]+.76*AR)/LP; TP = .50 if not GORDO else .44; PX = (.10 if not GORDO else .13)
    s = cs_(f-.05)                                     # +1: a mao direita acabou de agarrar no alto, peso no pe esquerdo
    q = P(N, quad=(-(.045 if not GORDO else .025)*cs_(f-.30), .012*cs_(2*(f-.16))+.006*resp, -.012), rq=(5*s, 4, 4*s), tr=(9*s, -4-1.5*resp, -9*s), cab=(-9*s, -20-2*resp, -3*s), face=dict(browDownLeft=.5, browDownRight=.5, mouthPressLeft=.4, mouthPressRight=.4))
    for k, d, sg in (('d', 0., 1), ('e', .5, -1)):     # pe do lado oposto sobe logo depois da mao
        y, z, ar = trecho((f+d) % 1, TM, .030*ESC); q.update({'ch_'+k: 1., 'mc_'+k: (sg*(MX+.10*ar*ar), y, (-PAR+.030*ESC+z)/LP), 'md_'+k: (-sg*.12, 1, -.10-.5*ar), 'mn_'+k: (0, -.15, -1), 'co_'+k: (sg*.80, -1.1, .80), 'dedos_'+k: 20-8*ar, 'abre_'+k: 7.})
        y, z, ar = trecho((f+d+.44) % 1, TP, .055*ESC); a = P0['leftFoot']; q.update({'pe_'+k: (sg*PX, y-a[1]/LP+.10, (-PAR+BICO+.004+z-a[2])/LP), 'rp_'+k: (-sg*24, -6+16*ar, 0), 'jo_'+k: (sg*.95, .25, -.75)})
    return q
def escala(): return np.arange(TE+1)/FPS, [pose_escala((i % TE)/TE) for i in range(TE+1)]
def pendura(): n = 2*FPS+15; return np.arange(n+1)/FPS, [pose_escala(0., (1-cs_(i/n))/2) for i in range(n+1)]
def encosta(o):                                        # afasta maos e pes que entrariam na parede e aproxima os que nao chegam
    for q in o[1]:
        for _ in range(3):
            V = pele(*resolve(q)[:2])
            for l, k in (('left', 'e'), ('right', 'd')):
                d = (-PAR-V[de(l+'Foot', l+'Toes')][:, 2].min()); p = q['pe_'+k]; q['pe_'+k] = (p[0], p[1], p[2]+d/LP+q.get('_p'+k, 0)); mm = np.isin(dono, [i for h, i in HB.items() if h.startswith(l) and ('Hand' in h or h.endswith(('Distal', 'Intermediate', 'Proximal')))]); d = (-PAR-V[mm][:, 2].min()); p = q['mc_'+k]; q['mc_'+k] = (p[0], p[1], p[2]+d/LP+q.get('_m'+k, 0))
    return o
def marca(o, fs):                                      # guarda o afastamento de quem esta no ar, para o encosto nao desfazer
    for q, f in zip(o[1], fs):
        for k, d in (('d', 0.), ('e', .5)): q['_m'+k] = trecho((f+d) % 1, 0, .030*ESC)[1]/LP; q['_p'+k] = trecho((f+d+.44) % 1, 0, .055*ESC)[1]/LP
    return encosta(o)
for _ in range(4):                                     # recua a origem ate o corpo caber entre ela e a parede
    ESCA = marca(escala(), [(i % TE)/TE for i in range(TE+1)]); d_ = max(-PAR-pele(*resolve(q)[:2])[ehum & ~np.isin(dono, [i for h, i in HB.items() if any(z in h for z in ('Hand', 'Distal', 'Intermediate', 'Proximal', 'Foot', 'Toes', 'LowerArm'))])][:, 2].min() for q in ESCA[1])
    if d_ < -.004: break
    PAR += d_+.010
ESCA = marca(escala(), [(i % TE)/TE for i in range(TE+1)]); PEND = marca(pendura(), [0.]*(2*FPS+16))
FE = dict(eyeSquintLeft=.6, eyeSquintRight=.6, browDownLeft=.7, browDownRight=.7, mouthPressLeft=.5, mouthPressRight=.5); G2 = 1. if not GORDO else 0.
lado = lambda **k: {c+l: (tuple((sg*v[0],)+tuple(v[1:])) if isinstance(v, tuple) else v) for c, v in k.items() for l, sg in (('e', -1), ('d', 1))}
r1 = P(N, jf=1., quad=(0, -.40, .02), rq=(0, 46, 0), tr=(0, 26, 0), cab=(0, 24, 0), face=FE, **lado(pe_=(.03, 0, 0), rp_=(-6, 14, 0), jo_=(.25, 0, -1), mp_=(KS*.9, -.42, -.82), md_=(-.1, -.5, -1), mn_=(0, -1, .4), co_=(.9, -.3, .5), dedos_=12))
r2 = P(r1, quad=(0, -.36, -.30), rq=(0, 100, 0), tr=(0, 58, 0), cab=(0, 196, 0), **lado(rp_=(-6, 48, 0), ch_=1., mc_=(OMB*1.25/LP, .05, -.80), md_=(-.35, -.05, -1), mn_=(0, -1, 0), co_=(1, -.1, .3), abre_=8.))
r3 = P(r2, quad=(0, -.42, -.52), rq=(0, 152, 0), tr=(0, 74, 0), cab=(0, 276, 0), pl=1., **lado(lp_=(.02, -.66, -.42), lr_=30., jl_=(.2, .3, -1), ch_=.6, mc_=(OMB*1.4/LP, .05, -.80)))
r4 = P(r3, quad=(0, -.70, -.30), rq=(0, 222, 0), tr=(0, 66, 0), cab=(0, 338, 0), **lado(lp_=(.04, -.24, -.33), lr_=22., jl_=(.25, .4, -1), ch_=0., mp_=(KS*1.05, -.55, -.62), md_=(-.5, -.6, -.6), mn_=(-1, 0, .3), co_=(1, -.2, .4), abre_=0., dedos_=35.))
r5 = P(r4, quad=(0, -.80, -.12), rq=(0, 296, 0), tr=(0, 62, 0), cab=(0, 372, 0), **lado(lp_=(.05, -.38, -.03), lr_=58.))
r5b = P(r5, quad=(0, -.70, .32), rq=(0, 346, 0), tr=(0, 50, 0), cab=(0, 380, 0), pl=0., **lado(pe_=(.04, 0, 0), rp_=(-8, 2, 0), jo_=(.3, .6, -1), mp_=(KS*1.1, -.42, -.80)))      # pes plantados, quadril saindo do chao
r6 = P(r5, quad=(0, -.60, .10), rq=(0, 396, 0), tr=(0, 34, 0), cab=(0, 384, 0), pl=0., **lado(pe_=(.04, 0, 0), rp_=(-8, 16, 0), jo_=(.3, 0, -1), mp_=(KS*1.1, -.50, -.70), md_=(-.1, -.6, -.8), mn_=(-.4, -.9, .2)))
NF = P(N, rq=(0, 360, 0), cab=(0, 360, 0)); r7 = P(NF, quad=(0, -.17, .03), rq=(0, 382, 0), tr=(0, 14, 0), cab=(0, 368, 0))
ROL = [(0, N), (.15, r1), (.29, r2), (.42, r3), (.55, r4), (.67, r5), (.76, r5b), (.89, r6), (1.03, r7), (1.20, NF)]
def rola():                                            # assenta no chao e tira o avanco do que esta encostado nele (rola sem patinar)
    x, qs = quadros(ROL); cor = ehum & ~de('head'); cab = de('head'); V = []; dy = []
    for q in qs: v = pele(*resolve(q)[:2]); V.append(v); dy.append(-min(v[cor][:, 1].min(), v[cab][:, 1].min()+.03*ESC))
    dy = np.array(dy); dy = np.maximum(dy, np.convolve(np.pad(dy, 1, 'edge'), [.25, .5, .25], 'valid')); av = [0.]
    for a, b, da, db in zip(V, V[1:], dy, dy[1:]): w = np.exp(-np.clip(np.maximum(a[:, 1]+da, b[:, 1]+db), 0, 1)/.006)*cor; av.append(float((w*(b[:, 2]-a[:, 2])).sum()/w.sum()))
    cru = np.cumsum(av); k = np.hanning(13)[1:-1]; k /= k.sum(); av = np.convolve(np.pad(cru, 5, 'edge'), k, 'valid'); av = np.maximum.accumulate(np.clip((av-av[0])*cru[-1]/(av[-1]-av[0]), 0, cru[-1]))      # o jogo recebe a curva lisa; a diferenca fica no quadril
    for q, d, c, a in zip(qs, dy, cru, av): q['dh'] = v3(0, d, a-c)
    return (x, qs), av, V, dy, cru
ROLA, AVA, _V, _dy, _cru = rola(); CLIPES.update(escalar=(ESCA, dict(repete=True, sobe=round(float(SE*LP/(TE/FPS)), 3), parede=round(float(PAR), 3))), escalar_parado=(PEND, dict(repete=True, parede=round(float(PAR), 3))), rolar=(ROLA, dict(avanco=[round(float(a), 4) for a in AVA], distancia=round(float(AVA[-1]), 3))))

# -- subir na borda: comeca em escalar_parado e termina de pe la em cima. As poses estao no mundo (origem = onde o tamer estava na parede); o caminho sai em 'raiz'
def meio_q(a, b, t): return {c: (a[c] if c == 'face' else tuple(np.array(a[c])*(1-t)+np.array(b[c])*t) if isinstance(a[c], tuple) else a[c]*(1-t)+b[c]*t) for c in BASE}
HT = PEITO[1]+.74*AR; h_, p_ = HT/LP, PAR/LP; DZ = (PAR+.30*ESC)/LP; MXB = (OMB+.045*ESC)/LP; CQ = (FQ+.03*ESC)/LP      # altura da borda, parede, onde termina, maos, folga do quadril
_nb = dict(md_=(-.10, -.05, -1), mn_=(0, -1, 0), mc_=(MXB, h_+.04, -(PAR+.015*ESC)/LP), ch_=1., abre_=8., dedos_=16.); um = lambda k, **d: {c+k: (tuple(((-1 if k == 'e' else 1)*v[0],)+tuple(v[1:])) if isinstance(v, tuple) else v) for c, v in d.items()}
FB = dict(browDownLeft=.8, browDownRight=.8, mouthPressLeft=.6, mouthPressRight=.6, eyeSquintLeft=.4, eyeSquintRight=.4); b0 = {c: v for c, v in PEND[1][0].items() if c in BASE}; ya = P0['leftFoot'][1]/LP; zp = b0['pe_d'][2]
b1 = P(b0, quad=(-.02, .07, -.004), tr=(5, -4, -5), cab=(-6, -28, 0), face=FB, **um('d', **_nb))
b1m = P(meio_q(b0, b1, .5), mc_d=(MXB, h_+.09, -(PAR-.05*ESC)/LP))
b2 = P(b1, quad=(0, .15, .004), rq=(0, 2, 0), tr=(0, -2, 0), cab=(0, -24, 0), pe_e=(-.11, .42, zp), pe_d=(.11, .34, zp), rp_e=(20, -4, 0), rp_d=(-20, -4, 0), **um('e', **_nb))
b2m = P(meio_q(b1, b2, .5), mc_e=(-MXB, h_+.05, -(PAR-.05*ESC)/LP))
b3 = P(b2, quad=(0, h_-1-.26, CQ-p_+.01), rq=(0, 16, 0), tr=(0, 22, 0), cab=(0, 4, 0), pe_e=(-.10, h_-.86, zp+.02), pe_d=(.12, h_-.80, zp+.02), rp_e=(16, 10, 0), rp_d=(-16, 10, 0), **lado(co_=(.75, -.45, .9)))
b4 = P(b3, quad=(0, h_-1+.03, CQ-p_+.05), rq=(0, 38, 0), tr=(0, 24, 0), cab=(0, 14, 0), pe_e=(-.08, h_-.72, zp+.10), pe_d=(.16, h_-.44, zp+.07), rp_e=(8, 34, 0), rp_d=(-22, 14, 0), jo_d=(.9, .3, -.6), jo_e=(-.3, 0, -1), **lado(co_=(.8, -.8, .4)))
b5 = P(b4, quad=(-.02, h_-1+.25, -p_+.27), rq=(0, 54, 0), tr=(0, 20, 0), cab=(0, 24, 0), pe_e=(-.06, h_-.50, zp+.20), rp_e=(4, 46, 0), pe_d=(.13, h_+.03, -p_-.06), rp_d=(-18, 6, 0), jo_d=(.8, .5, -.7), **lado(co_=(.8, -1., .1) if not GORDO else (1.4, -.5, .5)))
b5b = P(b5, quad=(.03, h_-1+.42, -p_-.04), rq=(0, 52, 0), pe_d=(.12, h_, -p_-.10), rp_d=(-12, 0, 0), pe_e=(-.08, h_-.30, zp+.24), rp_e=(4, 50, 0), **lado(ch_=0., mp_=(KS+.10, -.70, -.45), md_=(.1, -.6, -.8), mn_=(0, -.8, .5), co_=(.9, -.8, .3) if not GORDO else (1.4, -.5, .5)))
b6 = P(b5b, quad=(.03, h_-1+.52, -DZ+.10), rq=(0, 46, 0), tr=(0, 24, 0), cab=(0, 14, 0), pe_d=(.09, h_, -DZ+.03), pe_e=(-.07, h_+.10, -p_+.02), rp_e=(4, 34, 0), jo_e=(-.4, .2, -1))
NB = P(N, quad=(0, h_-.0095, -DZ), pe_e=(0, h_, -DZ), pe_d=(0, h_, -DZ))
b7 = P(NB, quad=(.01, h_-1+.70, -DZ+.03), rq=(0, 28, 0), tr=(0, 18, 0), cab=(0, 8, 0), pe_e=(-.03, h_, -DZ+.02), pe_d=(.05, h_, -DZ+.02), rp_e=(4, 4, 0), rp_d=(-8, 0, 0), face=P(FB), **lado(mp_=(KS+.02, -.74, -.42), md_=(0, -.8, -.5), mn_=(0, -.4, 1), co_=(1, 0, .5), dedos_=22.))
BOR = [(0, b0), (.12, b1m), (.24, b1), (.35, b2m), (.46, b2), (.60, P(b2, quad=(0, .125, .006))), (.86, b3), (1.04, b4), (1.24, b5), (1.30, P(b5, quad=(-.01, h_-1+.29, -p_+.22), pe_d=(.12, h_, -p_-.10))), (1.44, b5b), (1.58, b6), (1.78, b7), (2.10, NB)]
PLANTA = dict(d=1.30, e=1.78, solta=1.30)
def sobe_borda():
    x, qs = quadros(BOR); V = []; pf = {k: de(l+'Foot', l+'Toes') for l, k in (('left', 'e'), ('right', 'd'))}; mm = {k: np.isin(dono, [i for h, i in HB.items() if h.startswith(l) and ('Hand' in h or h.endswith(('Distal', 'Intermediate', 'Proximal')))]) for l, k in (('left', 'e'), ('right', 'd'))}
    pe_ = de('leftLowerLeg', 'leftFoot', 'leftToes'); ma_ = np.isin(dono, [i for h, i in HB.items() if any(z in h for z in ('Hand', 'Distal', 'Intermediate', 'Proximal', 'LowerArm', 'Foot', 'Toes'))])
    for _ in range(4):                                 # afasta da quina o corpo e a perna que ficou para tras
        d = np.zeros((len(qs), 2))
        for i, q in enumerate(qs):
            v = pele(*resolve(q)[:2]); f = np.minimum(HT-v[:, 1], -PAR-v[:, 2])+.004; d[i] = max(0, f[ehum & ~ma_ & ~pe_].max()), max(0, f[pe_ & ~ma_].max())
        d = np.array([d[max(0, i-3):i+4].max(0) for i in range(len(d))]); d = np.stack([np.convolve(np.pad(c, 2, 'edge'), np.ones(5)/5, 'valid') for c in d.T], 1); d[0] = 0; d[-1] = 0
        for q, (a, b) in zip(qs, d): z = q['quad']; q['quad'] = (z[0], z[1], z[2]+a/LP); z = q['pe_e']; q['pe_e'] = (z[0], z[1], z[2]+1.3*b/LP)
    for t, q in zip(x, qs):
        for _ in range(3):
            v = pele(*resolve(q)[:2])
            for k in 'ed':
                w = v[pf[k]]; p = q['pe_'+k]; dentro = (w[:, 2] < -PAR) & (w[:, 1] < HT); a = HT-w[:, 1].min(); b = -PAR-w[:, 2].min()
                if t >= PLANTA[k]-1e-6: q['pe_'+k] = (p[0], p[1]+a/LP, p[2])
                elif dentro.any(): q['pe_'+k] = (p[0], p[1]+a/LP, p[2]) if a < b else (p[0], p[1], p[2]+b/LP)
                if q['ch_'+k] > .99 and .46 <= t <= PLANTA['solta'] or (k == 'd' and .24 <= t < .46): c = q['mc_'+k]; q['mc_'+k] = (c[0], c[1]+(HT-v[mm[k]][:, 1].min())/LP, c[2])
        V.append(pele(*resolve(q)[:2]))
    hip = np.array([(-q['quad'][2]*LP, q['quad'][1]*LP) for q in qs]); hip = hip-hip[0]; u = np.array([smooth(t/x[-1]) for t in x])[:, None]; k = np.hanning(15)[1:-1]; k /= k.sum(); r = np.stack([np.convolve(np.pad(c, 6, 'edge'), k, 'valid') for c in hip.T], 1); fim = np.array([DZ*LP, HT]); r = r-r[0]; r = np.maximum.accumulate(np.clip(r*fim/r[-1], 0, fim))
    for q, (f, y) in zip(qs, r): q['dh'] = v3(0, -y, f)
    return (x, qs), r, V
BORD, RAIZ, _VB = sobe_borda(); CLIPES.update(subir_borda=(BORD, dict(borda=round(float(HT), 3), parede=round(float(PAR), 3), raiz=[[round(float(a), 4) for a in r] for r in RAIZ], fim=[round(float(DZ*LP), 3), round(float(HT), 3)])))

# -- pular, cair e aterrissar: o jogo move a origem pela altura do pulo; cair comeca onde pular termina e aterrissar comeca onde cair comeca
SAI_, TOPO_, PE_CHAO = 11/30, 23/30, 2/30                  # instante em que sai do chao, em que chega ao alto, e em que os dois pes pisam na volta
def ponta(g): return tuple((BOLA-rx(-g)@BOLA)/LP)      # tornozelo com o calcanhar erguido g graus e a ponta do pe no lugar
def bracos_(q, g, curto=0.): q = P(q); [braco_gira(q, k, g, curto) for k in 'ed']; return q
FO = dict(browDownLeft=.7, browDownRight=.7, mouthPressLeft=.6, mouthPressRight=.6); FA_ = dict(eyeWideLeft=.5, eyeWideRight=.5, browInnerUp=.4, jawOpen=.25, mouthSmileLeft=.4, mouthSmileRight=.4); g_ = .85 if GORDO else 1.
JF = dict(jo_e=(-.30, 0, -1), jo_d=(.30, 0, -1))
j1 = bracos_(P(N, quad=(0, -.27*g_, .07), rq=(0, 30, 0), tr=(0, 18, 0), cab=(0, -4, 0), face=FO, dedos_e=40, dedos_d=40, **JF), -52, .06)
j2 = P(N, quad=(0, .085, -.03), rq=(0, 4, 0), tr=(0, -8, 0), cab=(0, -12, 0), pe_e=ponta(38), pe_d=ponta(38), rp_e=(7, 38, 0), rp_d=(-7, 38, 0), face=FA_, **lado(mp_=(KS+.16, .50, -.70), md_=(.15, .9, -.45), mn_=(-.4, -.3, -1), co_=(1, -.6, .2), dedos_=20.))
j3 = P(j2, quad=(0, .10, -.02), rq=(0, 8, 0), tr=(0, 2, 0), cab=(0, -4, 0), pe_d=(.05, .40*g_, -.20), rp_d=(-9, 22, 0), pe_e=(-.03, .17, .17), rp_e=(9, 46, 0), jo_d=(.25, .1, -1), **lado(mp_=(KS+.48, .42, -.40), md_=(.7, .75, -.2), mn_=(0, -.4, -1), co_=(.9, -.8, .3), dedos_=12., abre_=6.))
jm = bracos_(P(meio_q(j1, j2, .55), pe_e=ponta(8), pe_d=ponta(8), rp_e=(7, 8, 0), rp_d=(-7, 8, 0), quad=(0, -.13*g_, .025)), 22, .10)
def queda(f):                                          # f = fase: bracos e pernas procuram equilibrio
    s, c = sn_(f), 1-cs_(f); q = P(j3, quad=(0, .05, 0), rq=(2.5*s, 7, 0), tr=(-4*s, 5+1.5*c, 0), cab=(1.5*s, 15, 0), pe_e=tuple(v3(*ponta(24))+v3(-.02, .02*c, 0)), rp_e=(8, 24, 0), pe_d=(.05, .27*g_-.03*c, -.17-.03*s), rp_d=(-9, 14+3*s, 0), jo_e=(-.2, 0, -1), face=dict(eyeWideLeft=.7, eyeWideRight=.7, browInnerUp=.5, jawOpen=.3))
    for k, sg, d in (('e', -1, 0.), ('d', 1, .5)): w = sn_(f+d)-sn_(d); q.update({'mp_'+k: (sg*(KS+.62), .30+.10*w, -.16-.05*w), 'md_'+k: (sg*.95, .45+.25*w, -.15), 'mn_'+k: (0, -1, -.35), 'co_'+k: (sg*.3, -.7, .9), 'dedos_'+k: 8., 'abre_'+k: 9.})
    return q
def pes_y(q): v = pele(*resolve(q)[:2]); return [v[de(l+'Foot', l+'Toes')][:, 1].min() for l in ('left', 'right')]
def move_y(q, d): return P(q, quad=(q['quad'][0], q['quad'][1]+d/LP, q['quad'][2]), **{c: (q[c][0], q[c][1]+d/LP, q[c][2]) for c in ('pe_e', 'pe_d')})
def estica(qs, livre):                                 # perna sem alcance: baixa o quadril (alem da folga da pose neutra)
    e = lambda q: max(np.linalg.norm(J[l+'Foot']-(P0[l+'Foot']+v3(*q['pe_'+k])*LP)) for J in (resolve(q)[2],) for l, k in (('left', 'e'), ('right', 'd'))); fo = e(N); d = np.zeros(len(qs))
    for i, q in enumerate(qs):
        if i == livre: continue
        for _ in range(8):
            h = e(q)-fo
            if h < .001: break
            z = q['quad']; q['quad'] = (z[0], z[1]-1.05*h/LP, z[2])
TQ = 24; _f = [queda(i/TQ if i < TQ else 0.) for i in range(TQ+1)]; estica(_f, -1); QUE = (np.arange(TQ+1)/FPS, [move_y(q, -min(pes_y(q))) for q in _f]); q0 = QUE[1][0]
a1 = P(q0, quad=(0, -.05, .02), rq=(0, 16, 0), tr=(0, 12, 0), cab=(0, 14, 0), pe_e=(0, 0, 0), pe_d=(0, 0, 0), rp_e=(7, 0, 0), rp_d=(-7, 0, 0), face=FO, **JF)
a2 = P(a1, quad=(0, -.34*g_, .10), rq=(0, 36, 0), tr=(0, 26, 0), cab=(0, 12, 0), face=dict(eyeSquintLeft=.8, eyeSquintRight=.8, browDownLeft=.8, browDownRight=.8, mouthPressLeft=.8, mouthPressRight=.8), **lado(mp_=(KS+.34, -.52, -.52), md_=(.5, -.5, -.8), mn_=(0, -.9, .2), co_=(1, .1, .4), dedos_=18., abre_=5.))
a3 = P(a2, quad=(0, -.37*g_, .11), rq=(0, 38, 0), tr=(0, 28, 0), cab=(0, 14, 0), **lado(mp_=(KS+.24, -.66, -.42), md_=(.3, -.7, -.6), mn_=(-.3, -.8, .3)))
a4 = P(N, quad=(0, -.10, .03), rq=(0, 14, 0), tr=(0, 12, 0), cab=(0, 6, 0), face=dict(mouthSmileLeft=.4, mouthSmileRight=.4), jo_e=(-.22, 0, -1), jo_d=(.22, 0, -1), **lado(mp_=tuple(v3(*BASE['mp_d'])*v3(1.1, .96, 1)-v3(0, 0, .14))))
PUL = quadros([(0, N), (.17, j1), (.20, j1), (.29, jm), (SAI_, j2), (.43, P(j2, quad=(0, .10, -.03))), (.57, j3), (TOPO_, q0)]); ATE = quadros([(0, q0), (PE_CHAO, a1), (.17, a2), (.25, a3), (.50, a4), (.80, N)])
def pisa_(q, ks):
    for _ in range(2):
        y = pes_y(q)
        for k, h in zip('ed', y):
            if k in ks or h < 0: p = q['pe_'+k]; q['pe_'+k] = (p[0], p[1]-h/LP, p[2])
for _ in range(3):
    estica(PUL[1], 0); estica(ATE[1], len(ATE[1])-1)
    for t, q in zip(*PUL):
        if t: pisa_(q, 'ed' if t <= SAI_+1e-6 else '')
    for i, (t, q) in enumerate(zip(*ATE)):
        if 0 < i < len(ATE[1])-1: pisa_(q, 'ed' if t >= PE_CHAO-.001 else 'e')
ALTU = 1.15*LP; CLIPES.update(pular=(PUL, dict(sai=SAI_, topo=TOPO_, altura=[round(float(ALTU*(1-((min(max(t, SAI_), TOPO_)-TOPO_)/(TOPO_-SAI_))**2)), 4) for t in PUL[0]])), cair=(QUE, dict(repete=True)), aterrissar=(ATE, dict(pisa=0.)))

# -- carinho: ajoelhado (soulmonster baixo) e em pe (alto); o topo da cabeca do soulmonster fica em 'ponto' e a mao desliza sobre ela
FE_ = dict(mouthSmileLeft=.8, mouthSmileRight=.8, browInnerUp=.3); FF = dict(mouthSmileLeft=1., mouthSmileRight=1., eyeBlinkLeft=.85, eyeBlinkRight=.85, browInnerUp=.4, jawOpen=.12)
RC = .20; mdir = np.isin(dono, [i for h, i in HB.items() if h.startswith('right') and ('Hand' in h or h.endswith(('Distal', 'Intermediate', 'Proximal')))])      # raio da cabeca usado no afago
CI, CF, CV = .80, 2.40, .80                            # comeco e fim do trecho que repete, e tempo de cada afago
def carinho(base_, topo, vira, mao_e=None, frente=False):      # frente: soulmonster gigante, a palma corre na vertical sobre o peito ou a perna dele
    a0 = resolve(base_)[2]['rightUpperArm']; px = a0[0]*.45; dy = topo+.05-a0[1]; pz = float(a0[2]-math.sqrt(max(.04, (.90*AR)**2-dy*dy-(px-a0[0])**2))+.045-.075*ESC); PT = v3(px, topo, pz); x = np.arange(int(round(3.2*FPS))+1)/FPS; o = []; LV = []
    if frente: topo = 1.2; px = a0[0]*.8; pz = float(a0[2]-.86*AR); PT = v3(px, topo, pz)
    if mao_e is not None: base_ = P(base_, **mao_e(resolve(base_)[2]))
    for t in x:
        e = smooth(t/.62)*(1-smooth((t-2.62)/.55)); f = (t-CI)/CV; g = min(1, max(0, (t-.55)/.25))*min(1, max(0, (2.62-t)/.2)); s = -cs_(f)*g; al_ = .034*s; h = .10*(1-smooth((t-.50)/.24))+.10*smooth((t-2.44)/.2)
        q = {c: (base_[c] if c == 'face' else tuple(np.array(N[c])*(1-e)+np.array(base_[c])*e) if isinstance(N[c], tuple) else N[c]*(1-e)+base_[c]*e) for c in BASE}; LV.append({}); r = q['tr'];
        for k, ek in (('d', smooth(t/.32)*(1-smooth((t-2.86)/.30))), ('e', smooth((t-.24)/.34)*(1-smooth((t-2.60)/.32)))):      # um pe de cada vez, com passo
            for c in ('pe_', 'rp_'): q[c+k] = tuple(np.array(N[c+k])*(1-ek)+np.array(base_[c+k])*ek)
            LV[-1][k] = 4*ek*(1-ek)*.045*LP
        r = q['tr']; q['tr'] = (r[0]+1.5*s*e, r[1]-1.2*s*e, r[2]); c = q['cab']; bo_ = (1-cs_(f/2))/2*g; q['cab'] = (c[0]+vira*e, c[1]+2*s*e, c[2]+(7+3*sn_(f/2))*e)
        fe = min(1, max(0, (t-.75)/.2))*min(1, max(0, (2.55-t)/.2)); q['face'] = {n: FE_.get(n, 0)*e*(1-fe)+FF.get(n, 0)*fe for n in {*FE_, *FF}}
        m = smooth((t-.10)/.50)*(1-smooth((t-2.55)/.55)); q['ch_d'] = m; q['mc_d'] = tuple((PT+v3(.012*sn_(f)*g, .05+h-al_*al_/(2*RC), .075*ESC-al_))/LP); q['md_d'] = tuple(meia(v3(*N['md_d']), v3(-.12, -.18-1.6*al_/RC, -1), m)); q['mn_d'] = tuple(meia(v3(*N['mn_d']), v3(-.15, -1, .1), m)); q['co_d'] = tuple(v3(*N['co_d'])*(1-m)+v3(.9, -.5, .3)*m); q['dedos_d'] = 14+4*m+4*s; q['abre_d'] = 5*m
        if frente: q['mc_d'] = tuple((PT+v3(.012*sn_(f)*g, .055*s-.075*ESC, .05+h))/LP); q['md_d'] = tuple(meia(v3(*N['md_d']), v3(-.18, 1, -.12), m)); q['mn_d'] = tuple(meia(v3(*N['mn_d']), v3(-.1, -.12, -1), m)); q['co_d'] = tuple(v3(*N['co_d'])*(1-m)+v3(.8, -1, .2)*m)
        o.append(q)
    CN = PT-v3(0, RC, 0)
    for _ in range(3):                                 # encosta a mao na cabeca, sem entrar
        d = []
        for t, q in zip(x, o): v = pele(*resolve(q)[:2])[mdir]; w = v[:, 2].min()-pz; v = v-CN; v = v[v[:, 1] > .3*RC]; d.append(0. if not .74 <= t <= 2.44 else w if frente else (np.linalg.norm(v, axis=1).min()-RC) if len(v) else 0.)
        eixo_ = 2 if frente else 1; desce = lambda c, k: tuple(z-k/LP*(i == eixo_) for i, z in enumerate(c))
        for t, q, k in zip(x, o, d): q['mc_d'] = desce(q['mc_d'], k)
        k0, k1 = (next(d[i] for i, t in enumerate(x) if t >= u) for u in (.74, 2.44))
        for t, q in zip(x, o):
            if t < .74 or t > 2.44: q['mc_d'] = desce(q['mc_d'], k0 if t < .74 else k1)
    for i, q in enumerate(o):                          # sola no chao; o joelho encosta
        for _ in range(2):
            v = pele(*resolve(q)[:2])
            for l, k in (('left', 'e'), ('right', 'd')):
                y = v[de(l+'Foot', l+'Toes')][:, 1].min(); p = q['pe_'+k]
                if 0 < i < len(o)-1: q['pe_'+k] = (p[0], p[1]-(y-LV[i][k])/LP, p[2])
            y = v[de('leftLowerLeg', 'rightLowerLeg')][:, 1].min()
            if y < 0: z = q['quad']; q['quad'] = (z[0], z[1]-y/LP, z[2])
    i0, i1 = int(round(CI*FPS)), int(round(CF*FPS)); return (x, o), dict(segura=[CI, CF], repete=False, mao='rightHand', ponto=[round(float(k), 3) for k in PT], raio=RC)
no_joelho = lambda J: dict(ch_e=1., mc_e=tuple((J['leftLowerLeg']+v3(.01, .060*ESC, .055*ESC))/LP), md_e=(.25, -.25, -1), mn_e=(0, -1, .1), co_e=(-1, -.1, .4), dedos_e=26.)
cb0 = P(N, quad=(.01, -.52, .03), rq=(4, 10, 0), tr=(12, 22, 0), cab=(0, 14, 0), pe_e=(-.04, 0, -.27), rp_e=(6, 0, 0), jo_e=(-.25, .2, -1), pe_d=(.03, .06, .44), rp_d=(-4, 58, 0), jo_d=(.12, -.4, -1))
for _ in range(8): z = cb0['quad']; cb0['quad'] = (z[0], z[1]-(pele(*resolve(cb0)[:2])[de('rightLowerLeg')][:, 1].min()-.002)/LP, z[2])      # joelho no chao
ca0 = P(N, quad=(.015, -.055, .04), rq=(10, 13, 0), tr=(10, 20, 0), cab=(0, 16, 0), pe_e=(-.03, 0, .20), rp_e=(16, 0, 0), pe_d=(.02, 0, .03), rp_d=(-4, 0, 0))
cm0 = P(N, quad=(.015, -.20*(.85 if GORDO else 1), .10), rq=(8, 26, 0), tr=(10, 30, 0), cab=(0, 18, 0), pe_e=(-.03, 0, .16), rp_e=(16, 0, 0), pe_d=(.02, 0, .04), rp_d=(-6, 0, 0), jo_e=(-.25, 0, -1), jo_d=(.2, 0, -1))
cg0 = P(N, quad=(.015, -.02, -.02), rq=(8, 3, 0), tr=(10, 3, 0), cab=(0, -20, 0), pe_e=(-.03, 0, .16), rp_e=(16, 0, 0), pe_d=(.02, 0, -.06))
cb0['tr'] = (12, 30, 0)
CARB = carinho(cb0, .40, -2, no_joelho); CARJ = carinho(P(cb0, tr=(11, 21, 0)), .57, -2, no_joelho); CARK = carinho(P(cb0, tr=(10, 12, 0), cab=(0, 15, 0)), .74, -2, no_joelho); CARM = carinho(cm0, .74, -2); CARA = carinho(ca0, 1.0, -2); CARG = carinho(cg0, 0, -2, frente=True); CARG[1]['frente'] = True
CLIPES.update(carinho_baixo=CARB, carinho_joelho=CARJ, carinho_joelho_alto=CARK, carinho_medio=CARM, carinho_alto=CARA, carinho_gigante=CARG)

# ---------- montado: sentado no braco do soulmonster. Origem = assento; a mao esquerda segura a ombreira, com o ponto medido na montaria quadro a quadro (mascotes/montaria.py)
def montado(tb, corre=0., anda=0.):
    x = np.array(tb['t']); D = x[-1]; sb = np.array(tb['sobe']); COX, CAN = np.linalg.norm(T0[HB['leftLowerLeg']]), np.linalg.norm(T0[HB['leftFoot']]); o = []; ZQ = -.095+max(0, .43-AR)*.8; CUR = AR < .41; QX = -.05 if CUR else .045 if LQ > .22 else 0.; PEN = 6. if CUR else 0.      # coxa curta senta mais na beirada, para a canela descer livre
    ac = np.gradient(np.gradient(np.r_[sb[-4:-1], sb, sb[1:4]], D/(len(x)-1)), D/(len(x)-1))[3:-3]; ac = np.clip(ac/9.8, -1., 1.)*(.022 if corre else .010 if anda else 0)      # o corpo afunda quando o braco sobe
    af = .06+(LQ-.17)*.5; so = {'e': -1, 'd': 1}
    def corpo(i):
        f = i/(len(x)-1); s1 = lambda k, d=0.: math.sin(2*math.pi*(f*k+d)); k = 2 if corre or anda else 1; w = 1.3 if corre else 1. if anda else .55; q = P(N, pl=1., quad=(QX/LP, 0, ZQ/LP))
        q.update(rq=(0, -4+7*corre, 0), tr=(4*anda*s1(1), 3+13*corre+1.8*w*s1(k, .1), 2.2*anda*s1(1, .25)+PEN), cab=(16-10*corre+(9*s1(1, .2) if k == 1 else 0), 1-3*corre+1.6*w*s1(k, .3), -PEN*.8), face=dict(mouthSmileLeft=.55, mouthSmileRight=.55, jawOpen=.10+.22*corre, browInnerUp=.25) )
        for n, d, abre in (('e', 0., .02), ('d', .5, .05)):      # pernas soltas, uma um pouco a frente da outra; na corrida o vento leva os pes para tras
            b = (.030+.040*(corre+anda))*s1(k if corre else 1, d); q['lp_'+n] = (so[n]*(af+abre-.06)/LP, -(CAN*(.93-.10*corre)+.012)/LP, (-(COX*.97)+CAN*(-(.24+.16*corre+.16*CUR)*(n == 'd')+.14*corre)-b)/LP); q['lr_'+n] = 16+4*corre+10*b/.07; q['jl_'+n] = (so[n]*(.16+.4*max(0, LQ-.2)), .32, -1)
        return q, ac[i]
    def senta(q):                                      # coxa e quadril encostam no assento
        v = pele(*resolve(q)[:2]); g = de('hips', 'leftUpperLeg', 'rightUpperLeg') & (np.abs(v[:, 2]) < .13); return v[g][:, 1].min()
    q0 = corpo(0)[0]; y = 0.
    for _ in range(4): z = q0['quad']; y -= senta(q0)+.012; q0['quad'] = (z[0], y/LP, z[2])
    J = resolve(q0)[2]; om = J['leftUpperArm']; no, NOR = next(((np.array(p), np.array(n)) for p, n in zip(tb['mao'], tb['normal']) if np.linalg.norm(np.array(p)-om, axis=1).max() < AR*1.02), (np.array(tb['mao'][-1]), np.array(tb['normal'][-1])))
    for i in range(len(x)):
        q, a = corpo(i); q['quad'] = (QX/LP, (y-a)/LP, ZQ/LP); n = un(NOR[i]); d = un(v3(-.6, 0, .5) if CUR else v3(-.55, 0, -.35)); d = un(d-n*(d@n)); q.update(ch_e=1., mc_e=tuple((no[i]+n*(.030*ESC)-d*.070*ESC)/LP), md_e=tuple(d), mn_e=tuple(-n), co_e=(-1, -.3, -.6) if CUR else (-.25, -1, -.45), dedos_e=26.+16*corre, abre_e=6.)
        _, _, J, W = resolve(q); k, h = J['rightLowerLeg'], J['hips']+W['hips']@T0[HB['rightUpperLeg']]; e = un(k-h); up = un(v3(.10, 1, .05)-e*(v3(.10, 1, .05)@e)); q.update(ch_d=1., mc_d=tuple((h+(k-h)*.66+up*(.072+.05*max(0, LQ-.18)+(.05 if LQ > .22 and not CUR else 0))*ESC*1.05)/LP), md_d=tuple(un(e+v3(-.45, -.1, 0))), mn_d=tuple(-up), co_d=(1, -.3, .5), dedos_d=22.); o.append(q)
    o[-1] = o[0]; return (x, o), dict(repete=True, assento=True)
_mt = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'montaria.json')
if os.path.exists(_mt): MT = json.load(open(_mt)); CLIPES.update(montado=montado(MT['montado']), montado_andar=montado(MT['montado_andar'], anda=1.), montado_correr=montado(MT['montado_correr'], corre=1.))

# ---------- escrita: trilhas de rotacao, quadril e rosto
def poe(a, tipo):
    while len(BIN) % 4: BIN.append(0)
    a = np.asarray(a, '<f4'); G['bufferViews'].append(dict(buffer=0, byteOffset=len(BIN), byteLength=a.nbytes)); BIN.extend(a.tobytes()); d = dict(bufferView=len(G['bufferViews'])-1, componentType=5126, count=len(a) if tipo != 'PESO' else a.size, type='SCALAR' if tipo == 'PESO' else tipo)
    if tipo == 'SCALAR': d.update(min=[float(a.min())], max=[float(a.max())])
    G['accessors'].append(d); return len(G['accessors'])-1
GR = {g['name']: g['binds'] for g in G['extensions']['VRM']['blendShapeMaster']['blendShapeGroups']}; G['animations'] = []; ALVOS = {i: len(G['meshes'][n['mesh']]['primitives'][0].get('targets', [])) for i, n in enumerate(NO) if 'mesh' in n and G['meshes'][n['mesh']]['primitives'][0].get('targets')}
todos = sorted(set(resolve(BASE)[0]) | set(CAD))
for nome, (ks, ex) in CLIPES.items():
    x, qs = ks if isinstance(ks, tuple) else quadros(ks); sa, ca = [], []; tt = poe(x, 'SCALAR'); t1 = poe(np.array([0.]), 'SCALAR'); RO = {i: [] for i in todos}; HQ, FA = [], []; med = []; LO, VS, JS = [], [], []
    for q in qs:
        if ex.get('segura') and nome == 'captura': i = len(HQ); f = np.clip((x[i]-.80)*8, 0, 1)*np.clip((2.20-x[i])*8, 0, 1); p = q['mp_d']; q['mp_d'] = (p[0]+.006*f*math.sin(x[i]*2*math.pi*5/.7), p[1]+.008*f*math.sin(x[i]*2*math.pi*6/.7), p[2])      # tremor da forca
        loc, H, J, W = resolve(q); H = H+q.get('dh', 0); LO.append(loc); HQ.append(H); V = pele(loc, H); VS.append(V); JS.append(J); FA.append(q['face'])
    if not ex.get('assento'): pousa(LO, HQ, VS)       # montado: a origem e o assento, nao ha chao
    for loc, H, J in zip(LO, HQ, JS): [RO[i].append(quat(loc.get(i, np.eye(3)))) for i in todos]; V = pele(loc, H); med.append((V[ehum][:, 1].min(), V[:, 1].min(), np.linalg.norm(J['leftHand']-J['rightHand']), J['leftFoot'][1], J['rightFoot'][1]))
    def trilha(no, cam, v, tipo): c = np.ptp(v, axis=0).max() < 1e-5 if tipo != 'PESO' else False; sa.append(dict(input=t1 if c else tt, output=poe(v[:1] if c else v, tipo), interpolation='LINEAR')); ca.append(dict(sampler=len(sa)-1, target=dict(node=no, path=cam)))
    for i, r in RO.items():
        r = np.array(r)
        for k in range(1, len(r)): r[k] *= 1 if r[k]@r[k-1] >= 0 else -1
        g_ = np.degrees(2*np.arccos(np.clip(np.abs((r[1:]*r[:-1]).sum(1)), 0, 1))); sal = (sal if i != todos[0] else [])+[(NOME[i], int(g_.argmax())+1, int(g_.max()))]*bool(g_.max() > 70)
        trilha(i, 'rotation', r, 'VEC4')
    trilha(HB['hips'], 'translation', np.array(HQ), 'VEC3')
    for no, n in ALVOS.items():
        w = np.zeros((len(x), n)); me = NO[no]['mesh']
        for k, f in enumerate(FA):
            for g, v in f.items():
                for bd in GR.get(g, ()):
                    if bd['mesh'] == me: w[k, bd['index']] = min(1, w[k, bd['index']]+v*bd['weight']/100)
        trilha(no, 'weights', w, 'PESO')
    if sal: print('SALTO', nome, sal)
    G['animations'].append(dict(name=nome, samplers=sa, channels=ca, extras=ex)); m = np.array(med); print('%-13s %.2fs  chao corpo %.3f a %.3f  tudo %.3f  mao-pulso min %.3f' % (nome, x[-1], m[:, 0].min(), m[:, 0].max(), m[:, 1].min(), m[:, 2].min()))
faltam = {g for ks, _ in CLIPES.values() for q in (ks[1] if isinstance(ks, tuple) else [k[1] for k in ks]) for g in q['face']}-set(GR); assert not faltam, faltam
while len(BIN) % 4: BIN.append(0)
G['buffers'][0]['byteLength'] = len(BIN); j = json.dumps(G, separators=(',', ':'), ensure_ascii=False).encode(); j += b' '*(-len(j) % 4); open(SAI, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28+len(j)+len(BIN))+struct.pack('<II', len(j), 0x4E4F534A)+j+struct.pack('<II', len(BIN), 0x004E4942)+bytes(BIN))
sen = pele(*resolve(s1)[:2]); print('LEAN', LEAN, 'sentado: maos %.3f %.3f  assento %.3f  pes %.3f' % tuple(sen[m][:, 1].min() for m in (np.isin(dono, [i for k, i in HB.items() if k.startswith('left') and ('Hand' in k or 'Distal' in k)]), np.isin(dono, [i for k, i in HB.items() if k.startswith('right') and ('Hand' in k or 'Distal' in k)]), de('hips', 'leftUpperLeg', 'rightUpperLeg'), de('leftFoot', 'rightFoot', 'leftToes', 'rightToes'))))
for n_, (x_, qs_) in (('espera', espera()), ('andar', AND)):
    R_ = [resolve(q) for q in qs_]; V_ = [pele(*r[:2]) for r in R_]; mp = [de(l+'Foot', l+'Toes') for l in ('left', 'right')]; pf = [[P0[l+'Foot']+v3(*q['pe_'+k])*LP for q in qs_] for l, k in (('left', 'e'), ('right', 'd'))]; er = max(np.linalg.norm(R_[i][2][l+'Foot']-pf[j][i]) for i in range(len(qs_)) for j, l in enumerate(('left', 'right'))); ap = [(V_[i][mp[j]][:, 1].min()) for i in range(len(qs_)) for j in (0, 1) if n_ == 'espera' or ((i/TA+.5*j) % 1) < DU]; ar_ = [(V_[i][mp[j]][:, 1].min()) for i in range(len(qs_)) for j in (0, 1) if n_ == 'andar' and ((i/TA+.5*j) % 1) >= DU]; print('%-7s pe fora do lugar %.1f mm  sola apoiada %.1f a %.1f mm  no ar min %.1f max %.1f mm  baixa %.3f  velocidade %.2f m/s  emenda %.2f mm' % (n_, er*1000, min(ap)*1000, max(ap)*1000, min(ar_ or [0])*1000, max(ar_ or [0])*1000, BX, VEL, np.abs(V_[0]-V_[-1]).max()*1000))
_o = lambda *k: np.isin(dono, [i for h, i in HB.items() if any(z in h for z in k)])
for n_, (x_, qs_) in (('escalar', ESCA), ('escalar_parado', PEND)):
    R_ = [resolve(q) for q in qs_]; V_ = [pele(*r[:2]) for r in R_]; mb = ~_o('Hand', 'Distal', 'Intermediate', 'Proximal', 'Foot', 'Toes'); e_ = [np.linalg.norm(r[2][l+'Hand']-v3(*q['mc_'+k])*LP) for r, q in zip(R_, qs_) for l, k in (('left', 'e'), ('right', 'd'))]; p_ = [np.linalg.norm(r[2][l+'Foot']-(P0[l+'Foot']+v3(*q['pe_'+k])*LP)) for r, q in zip(R_, qs_) for l, k in (('left', 'e'), ('right', 'd'))]; print('%-14s mao nao alcanca ate %.1f mm  pe %.1f mm  corpo dentro da parede %.1f mm  pe mais baixo %.0f mm  emenda %.2f mm  parede %.2f m  sobe %.2f m/s' % (n_, max(e_)*1000, max(p_)*1000, max(0, max(-PAR-v[mb & ehum][:, 2].min() for v in V_))*1000, min(v[ehum][:, 1].min() for v in V_)*1000, np.abs(V_[0]-V_[-1]).max()*1000, PAR, SE*LP/(TE/FPS)))
_s = [abs((np.exp(-np.clip(np.maximum(a[:, 1]+da, b[:, 1]+db), 0, 1)/.006)*(ehum & ~de('head'))*np.abs(b[:, 2]-a[:, 2]-(q1-q0))).sum()/(np.exp(-np.clip(np.maximum(a[:, 1]+da, b[:, 1]+db), 0, 1)/.006)*(ehum & ~de('head'))).sum()) for a, b, da, db, q0, q1 in zip(_V, _V[1:], _dy, _dy[1:], _cru, _cru[1:])]
print('patina mm', *['%d' % (s*1000) for s in _s]); print('rolar          avanco %.2f m  patina: medio %.1f mm/quadro, pior %.1f  ajuste de altura %.0f a %.0f mm  cabeca no chao ate %.0f mm  corpo fora do centro %.0f a %.0f mm' % (AVA[-1], np.mean(_s)*1000, max(_s)*1000, min(_dy)*1000, max(_dy)*1000, -1000*min(v[de('head')][:, 1].min()+d for v, d in zip(_V, _dy)), *(1000*f(q['quad'][2]*LP+q['dh'][2] for q in ROLA[1]) for f in (min, max))))
_m = ehum & ~_o('Hand', 'Distal', 'Intermediate', 'Proximal'); _d = [float(np.minimum(HT-v[_m][:, 1], -PAR-v[_m][:, 2]).max()) for v in _VB]; _R = [resolve(q) for q in BORD[1]]
_a = max(np.linalg.norm(r[2][l+'Hand']-v3(*q['mc_'+k])*LP) for t, r, q in zip(BORD[0], _R, BORD[1]) for l, k in (('left', 'e'), ('right', 'd')) if .46 <= t <= 1.3); _p = [round(1000*max(np.linalg.norm(r[2][l+'Foot']-(P0[l+'Foot']+v3(*q['pe_'+k])*LP)) for l, k in (('left', 'e'), ('right', 'd')))) for r, q in zip(_R, BORD[1])]
_h = [(i, int(1000*e)) for i, (t, r, q) in enumerate(zip(BORD[0], _R, BORD[1])) for e in [max(np.linalg.norm(r[2][l+'Hand']-v3(*q['mc_'+k])*LP) for l, k in (('left', 'e'), ('right', 'd')))] if .46 <= t <= 1.3 and e > .01]; print('   maos', _h)
print('subir_borda    borda %.2f m  fim %.2f m a frente  mao nao alcanca %.0f mm  pe nao alcanca %d mm (quadro %d)  corpo dentro da borda %.0f mm (quadro %d) %s %s' % (HT, DZ*LP, _a*1000, max(_p), int(np.argmax(_p)), max(0, max(_d))*1000, int(np.argmax(_d)), [int(1000*max(0, d)) for d in _d[::4]], sorted({(IH[int(j)], i) for i, v in enumerate(_VB) if i % 5 == 0 for j in np.unique(dono[_m & (np.minimum(HT-v[:, 1], -PAR-v[:, 2]) > .015)])})))
for n_, (x_, qs_) in (('pular', PUL), ('cair', QUE), ('aterrissar', ATE)):
    R_ = [resolve(q) for q in qs_]; V_ = [pele(*r[:2]) for r in R_]; e_ = [1000*max(np.linalg.norm(r[2][l+'Foot']-(P0[l+'Foot']+v3(*q['pe_'+k])*LP)) for l, k in (('left', 'e'), ('right', 'd'))) for r, q in zip(R_, qs_)]; y_ = [[1000*v[de(l+'Foot', l+'Toes')][:, 1].min() for l in ('left', 'right')] for v in V_]
    ch_ = [i for i, t in enumerate(x_) if (n_ == 'pular' and t <= SAI_+1e-6) or (n_ == 'aterrissar' and t >= PE_CHAO-.001)]; mb = de('leftToes', 'rightToes') if 'leftToes' in HB else de('leftFoot', 'rightFoot'); pt_ = [max(np.linalg.norm((V_[i]-V_[i-1])[mb][:, [0, 2]], axis=1).mean() for _ in (0,))*1000 for i in ch_ if i-1 in ch_]
    print('%-11s pe nao alcanca %.0f mm (quadro %d)  sola no chao %s  mais baixo %.0f mm  escorrega %.1f mm/quadro' % (n_, max(e_), int(np.argmax(e_)), '%.1f a %.1f mm' % (min(min(y_[i]) for i in ch_), max(max(y_[i]) for i in ch_)) if ch_ else '-', min(map(min, y_)), max(pt_, default=0)))
_z = [np.abs(pele(*resolve(a)[:2])-pele(*resolve(b)[:2])).max()*1000 for a, b in ((PUL[1][-1], QUE[1][0]), (QUE[1][-1], QUE[1][0]), (QUE[1][0], ATE[1][0]), (PUL[1][0], N), (ATE[1][-1], N))]; print('emendas do pulo mm', ['%.2f' % z for z in _z])
for n_, ((x_, qs_), ex_) in (('carinho_baixo', CARB), ('carinho_joelho', CARJ), ('carinho_joelho_alto', CARK), ('carinho_medio', CARM), ('carinho_alto', CARA), ('carinho_gigante', CARG)):
    R_ = [resolve(q) for q in qs_]; V_ = [pele(*r[:2]) for r in R_]; C_ = np.array(ex_['ponto'])-v3(0, RC, 0); i0, i1 = (int(round(t*FPS)) for t in ex_['segura']); g_ = [1000*((v[mdir][:, 2].min()-ex_['ponto'][2]) if 'frente' in ex_ else np.linalg.norm(v[mdir]-C_, axis=1).min()-RC) for v in V_[i0:i1+1]]; m_ = ehum & ~mdir
    print('%-14s ponto %s  mao-cabeca %.1f a %.1f mm  mao nao alcanca %.0f mm  pe nao alcanca %.0f mm  mais baixo %.0f mm  joelho %.0f mm  sola %.0f a %.0f mm  escorrega %.1f mm/quadro  emenda da repeticao %.2f mm  corpo-mon %.0f mm' % (n_, ex_['ponto'], min(g_), max(g_), 1000*max(np.linalg.norm(r[2]['rightHand']-v3(*q['mc_d'])*LP) for r, q in zip(R_[i0:i1], qs_[i0:i1])), 1000*max(np.linalg.norm(r[2][l+'Foot']-(P0[l+'Foot']+v3(*q['pe_'+k])*LP)) for r, q in zip(R_, qs_) for l, k in (('left', 'e'), ('right', 'd'))), 1000*min(v[:, 1].min() for v in V_), 1000*min(v[de('rightLowerLeg')][:, 1].min() for v in V_[i0:i1]), 1000*min(v[de(l+'Foot', l+'Toes')][:, 1].min() for v in V_ for l in ('left', 'right')), 1000*max(v[de(l+'Foot', l+'Toes')][:, 1].min() for v in V_[i0:i1] for l in ('left', 'right')), 1000*max(np.linalg.norm((b-a)[de('leftToes', 'rightToes')], axis=1).max() for a, b in zip(V_[i0:i1], V_[i0+1:i1+1])), 1000*np.abs(V_[i0]-V_[i1]).max(), 1000*min((v[m_][:, 2].min()-ex_['ponto'][2]) if 'frente' in ex_ else np.linalg.norm(v[m_]-C_, axis=1).min()-RC for v in V_[i0:i1])))
print('medidas', dict(LP=round(float(LP), 3), AR=round(float(AR), 3), LQ=round(float(LQ), 3), FQ=round(float(FQ), 3), RPU=round(RPU, 3), YS=round(float(YS), 3)), 'KB', (28+len(j)+len(BIN))//1024)
