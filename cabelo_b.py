# Cabelo da personagem B: mechas tracadas sobre refs_b/ e projetadas numa casca 3D. Executado dentro de cabeca_v6.py
# casca: metade de cima = elipsoide; metade de baixo = secoes horizontais lidas da frente (W), franja (F) e costas (B)
CY, TOPO = 430., 445.
WT = [(430,1.20),(550,1.25),(650,1.265),(750,1.245),(870,1.15),(930,1.03),(975,.88),(1030,.72)]
FT = [(430,1.12),(530,1.04),(640,1.0),(800,1.0),(1030,.9)]
BT = [(430,1.05),(550,1.02),(650,.98),(800,.90),(910,.76),(980,.60),(1030,.48)]
def suaviza(pts):                   # tabela lisa no lugar de trechos retos (contorno sem facetas)
    y = np.arange(380, 1101, 5.); v = np.interp(y, [p[0] for p in pts], [p[1] for p in pts])
    for _ in range(3): v = np.convolve(np.pad(v, 9, 'edge'), np.ones(19)/19, 'valid')
    return list(zip(y, v))
WT, FT, BT = map(suaviza, (WT, FT, BT))
def rho(x, f, y):
    if y < CY: return math.sqrt((x/WT[10][1])**2+(f/(FT[10][1] if f > 0 else BT[10][1]))**2+((CY-y)/TOPO)**2)
    return math.sqrt((x/I(y, WT))**2+(f/I(y, FT if f > 0 else BT))**2)
def projeta(x, f, y, l):            # leva o ponto para a casca e o afasta l (fracao do raio)
    r = max(1e-6, rho(x, f, y)); k = (1+l)/r
    return (x*k, f*k, CY+(y-CY)*k) if y < CY else (x*k, f*k, y)
def ponto(vista, px, y, l):         # px na vista -> ponto 3D da casca; vista 'X' = (x, f) direto, sem projetar
    if vista == 'X': return np.array([px[0], px[1], y])
    raio2 = max(0, 1-((CY-y)/TOPO)**2) if y < CY else 1
    W, F, B = (WT[10][1], FT[10][1], BT[10][1]) if y < CY else (I(y, WT), I(y, FT), I(y, BT))
    if vista in 'FB':
        x = (px-626.5)/400*(1 if vista == 'F' else -1); f = math.sqrt(max(0, raio2-(x/W)**2)); f *= F if vista == 'F' else -B
    else:
        f = (645-px)/400; x = W*math.sqrt(max(0, raio2-(f/(F if f > 0 else B))**2))*(1 if vista == 'L' else -1)
    return np.array(projeta(x, f, y, l))
# Cada mecha e tracada pelas DUAS BORDAS (A e B), da raiz para a ponta, direto sobre o desenho da vista.
# (nome, cor, vista, lift, A, B, opcoes). lift: folga sobre a casca (numero ou lista ao longo da mecha)
# opcoes: d = profundidade fixa fora da casca (f na vista F/B, x na vista L/R; numero ou lista); g = giro (a borda A avanca, a B recua); p = curva da casca
RF, RL, RB = (812,50), (612,50), (440,50)      # redemoinho em cada vista
M_ = [
 # franja, tracada em refs_b/cabelo_frente.png
 ('franja_longa','N','F',.03, [RF,(740,12),(560,30),(390,130),(285,270),(243,420),(250,540),(302,614)], [RF,(765,60),(610,85),(500,215),(410,330),(362,430),(330,535),(302,614)], dict(p=1.6)),
 ('franja_larga','N','F',.05, [RF,(720,58),(570,112),(435,220),(352,335),(314,440),(300,548)], [RF,(775,120),(735,210),(680,290),(612,360),(455,452),(300,548)], dict(p=1.6)),
 ('franja_ponta','N','F',.08, [RF,(715,130),(672,230),(618,330),(572,430),(540,488),(498,534)], [RF,(828,150),(816,248),(772,330),(702,408),(612,482),(498,534)], dict(p=1.8)),
 ('franja_bico','N','F',[.05,.10,.13,.17,.20,.24], [RF,(660,20),(470,90),(345,210),(280,290),(262,398)], [RF,(690,50),(530,130),(420,230),(340,310),(262,398)], dict(p=1.8)),
 # laminas do topo, soltas na ponta
 ('topo_tira','N','F',[.05,.09,.10,.10,.10], [RF,(805,-14),(680,-36),(480,-12),(310,72),(205,200),(155,300),(143,372)], [RF,(780,34),(670,8),(520,34),(385,122),(285,208),(205,292),(143,372)], dict(d=[.08,.10,.16,.25,.35,.42,.46,.46], g=.05)),
 ('topo_virada','N','F',.045, [RF,(700,0),(480,40),(320,140),(225,262),(172,372),(105,452),(42,478)], [RF,(720,40),(540,95),(400,205),(300,330),(240,440),(150,514),(42,478)], dict(d=[.08,.12,.20,.30,.38,.44,.48,.48], g=.05)),
 # laterais soltas
 ('solta1_dir','N','F',.0, [RF,(560,70),(330,240),(185,420),(100,590),(66,720),(84,812),(146,886)], [RF,(610,130),(400,290),(265,440),(185,570),(142,690),(134,800),(146,886)], dict(d=.30, g=.14, fixo=1)),
 ('solta2_dir','N','F',.0, [RF,(600,90),(400,260),(255,450),(168,600),(142,720),(172,860),(316,993)], [RF,(640,140),(450,300),(320,440),(250,570),(250,710),(264,870),(316,993)], dict(d=.10, g=.16, fixo=1)),
 ('solta1_esq','N','F',.03, [RF,(880,60),(995,165),(1080,310),(1150,480),(1191,650),(1184,740),(1140,818)], [RF,(860,90),(950,210),(1015,370),(1080,520),(1132,640),(1152,740),(1140,818)], dict(d=-.42, g=-.16, fixo=1)),
 ('lateral_esq','N','F',.0, [RF,(930,58),(1035,150),(1098,290),(1130,450),(1143,640),(1126,800),(1070,920),(976,977)], [RF,(900,90),(960,200),(995,330),(1010,480),(1020,640),(1030,770),(1022,880),(976,977)], dict(d=[-.10,-.22,-.34,-.43,-.47,-.46,-.42,-.36,-.30], g=-.10, fixo=1)),
 ('lateral_dir','N','F',.0, [RF,(323,58),(218,150),(155,290),(123,450),(110,640),(127,800),(183,920),(277,977)], [RF,(353,90),(293,200),(258,330),(243,480),(233,640),(223,770),(231,880),(277,977)], dict(d=[-.10,-.22,-.34,-.43,-.47,-.46,-.42,-.36,-.30], g=-.10, fixo=1)),
 # painel da presilha: linha do cabelo tracada de frente
 ('painel_esq','N','F',.02, [RF,(806,150),(816,225),(852,295),(900,372),(932,450),(949,530),(962,625)], [RF,(880,90),(950,190),(1000,300),(1030,410),(1035,490),(1005,555),(962,625)], dict(p=1.15, d=.10, fixo=1, pele=1)),
 ('painel_dir','N','F',.0, [RF,(447,150),(437,225),(401,295),(353,372),(321,450),(304,530),(291,625)], [RF,(373,90),(303,190),(253,300),(223,410),(218,490),(248,555),(291,625)], dict(p=1.15, d=.10, fixo=1, pele=1)),
 # costas, tracadas em refs_b/cabelo_costas.png
 ('costas_curta_esq','N','B',.0, [RB,(330,140),(228,330),(195,540),(222,690),(290,860),(389,919)], [RB,(370,150),(300,330),(290,520),(328,660),(362,800),(389,919)], {}),
 ('costas_curta_dir','N','B',.0, [RB,(800,170),(960,360),(1015,560),(985,730),(940,868),(847,919)], [RB,(760,190),(880,370),(925,560),(900,700),(872,820),(847,919)], {}),
 ('costas_esq','N','B',.02, [RB,(325,130),(248,270),(228,430),(252,620),(340,790),(440,918),(534,981)], [RB,(385,190),(385,330),(415,480),(470,640),(494,790),(512,900),(534,981)], {}),
 ('costas_dir','N','B',.03, [RB,(520,190),(640,380),(720,560),(738,700),(724,850),(690,988)], [RB,(650,60),(780,170),(885,360),(922,540),(908,690),(690,988)], {}),
 ('costas_meio','N','B',.05, [RB,(365,200),(358,330),(392,480),(452,640),(484,790),(522,920),(622,1024)], [RB,(478,200),(592,370),(700,530),(746,680),(740,800),(700,930),(622,1024)], {}),
 ('costas_solta','N','B',.07, [RB,(650,34),(810,140),(905,320),(935,510),(985,640),(1016,762)], [RB,(660,-6),(860,90),(985,290),(1040,470),(1048,630),(1016,762)], {}),
 ('costas_bico1','N','B',[.03,.12,.15,.19,.27,.36], [RB,(560,60),(700,180),(775,320),(806,460),(806,590)], [RB,(600,20),(790,120),(880,270),(890,430),(806,590)], {}),
 ('costas_bico2','N','B',[.03,.10,.15,.22,.28,.31,.29], [RB,(385,180),(372,330),(385,470),(420,600),(455,720),(500,836)], [RB,(440,190),(470,330),(520,470),(556,600),(556,730),(500,836)], {}),
]
for s_ in ('esq', 'dir'):
    V = 'L' if s_ == 'esq' else 'R'
    M_ += [       # tracadas em refs_b/cabelo_perfil.png, espelhadas do outro lado
     ('lado0_'+s_,'N',V,.03, [RL,(610,180),(618,330),(668,450),(742,560),(748,650),(736,770),(690,872)], [RL,(740,170),(800,320),(816,460),(820,600),(810,700),(768,800),(690,872)], {}),
     ('lado1_'+s_,'N',V,.01, [RL,(720,170),(770,320),(795,440),(810,580),(818,730),(805,865),(745,980)], [RL,(790,150),(890,300),(930,440),(945,590),(932,730),(880,880),(745,980)], {}),
     ('tempora_'+s_,'N',V,.0, [RL,(560,150),(505,260),(478,370),(500,460),(556,530),(632,585)], [RL,(680,180),(705,310),(712,420),(694,480),(664,535),(632,585)], {}),
     # menta: folhas largas que fecham para baixo do queixo
     ('menta1_'+s_,'M',V,.0, [(745,590),(692,735),(664,830),(624,908),(564,977)], [(745,590),(758,740),(728,840),(668,925),(564,977)], dict(d=[.80,.80,.70,.55,.38], g=.10)),
     ('menta2_'+s_,'M',V,.0, [(812,580),(758,735),(736,835),(704,912),(638,979)], [(812,580),(846,740),(820,850),(752,940),(638,979)], dict(d=[.80,.89,.86,.75,.57], g=.11)),
     ('menta3_'+s_,'M',V,.0, [(935,600),(884,750),(868,840),(846,910),(788,972)], [(935,600),(968,750),(945,850),(890,935),(788,972)], dict(d=[.50,.58,.58,.54,.47], g=-.12))]
    m_ = (lambda L: L) if s_ == 'esq' else (lambda L: [(1253-x, y) for x, y in L])
    M_.append(('menta4_'+s_,'M','B',-.24, m_([(350,590),(318,760),(348,860),(402,935),(496,981)]), m_([(350,590),(408,760),(440,860),(470,925),(496,981)]), {}))
RZ = projeta(.47, .10, 50, -.05)      # redemoinho: raiz comum
NL, NU = 40, 7; NC = NU+2; HV, HF, HN, HT, HM, HUV = [], [], [], [], [], []; CADEIAS = []
CW, CH, COLS, ROWS = 256, 640, 8, 4      # ate 31 mechas por cor
assert len([1 for m in M_ if m[1] == 'N']) < 32
CW, CH, COLS, ROWS = 256, 640, 8, 4; ATLAS = {c: np.zeros((CH*ROWS, CW*COLS, 3), 'f4') for c in 'NM'}; CEL = {'N': 0, 'M': 0}
hx = lambda h: np.array([int(h[i:i+2], 16)/255 for i in (0, 2, 4)])
CORES = {'N': ('34314F', '1D1A2C', '45426B', '100C16'), 'M': ('9FDEB6', '74BE97', 'BDEFCF', '3E8A67')}       # base, cunha, brilho, fio
def pinta(cor, n, hw):              # uma celula do atlas por mecha: linhas = comprimento (raiz em cima), colunas = largura
    base_, cun, _, fio = map(hx, CORES[cor]); t = ((np.arange(CH)+.5)/CH)[:, None]; u = ((np.arange(CW)+.5)/CW)[None]*2-1
    hwt = np.interp(t, np.linspace(0, 1, NL), np.maximum(hw, 1.)); aa = 2*hwt/CW*1.2; borda = lambda d: np.clip(d/aa+.5, 0, 1)*np.ones((CH, CW)); mix = lambda im, c, m: im*(1-m[..., None])+c*m[..., None]
    im = np.broadcast_to(base_, (CH, CW, 3)).copy(); sg = 1 if n % 2 else -1
    cunha = np.interp(t, [0, .10, .30, .50], [.45, .22, .06, 0]) if cor == 'N' else np.interp(t, [0, .30, .60, .80], [2.2, 1.0, .30, 0])
    im = mix(im, cun, borda(cunha*hwt-hwt*(1-sg*u))*(cunha > 0))
    lw = np.minimum(LINHA_M, .30*hwt)*np.interp(t, [0, .08, .28, 1], [0, .15, 1, 1]); im = mix(im, fio, borda(lw-hwt*(1-np.abs(u))))       # so as bordas da mecha recebem linha, como no desenho
    r, c = divmod(CEL[cor], COLS); ATLAS[cor][r*CH:(r+1)*CH, c*CW:(c+1)*CW] = im; CEL[cor] += 1
    return lambda uu, tt: ((c+.015+.97*uu)*CW/(CW*COLS), 1-(r+.004+.992*tt)*CH/(CH*ROWS))
LINHA_M = 4.2       # espessura da linha entre mechas, em px do desenho
ESCURO = ((COLS-.5)/COLS, .5/ROWS)       # ultima celula: cor de sombra, usada no lado de dentro
for c_, h_ in (('N', '2A2841'), ('M', CORES['M'][1])): ATLAS[c_][-CH:, -CW:] = hx(h_)
DENTRO = lambda a, t: ((COLS-2+.02+.96*a/(NC-NU+1))/COLS, (1-.004-.992*t)/ROWS)       # celula do lado de dentro da menta: azul escuro em cima, menta embaixo, divisa em pontas
_t = ((np.arange(CH)+.5)/CH)[:, None]; _u = ((np.arange(CW)+.5)/CW)[None]; _m = np.clip((_t-(.50+.26*np.abs(((_u*1.5+.15) % 1)*2-1)**1.4))*CH/2+.5, 0, 1)[..., None]
ATLAS['M'][-CH:, -2*CW:-CW] = hx(CORES['N'][1])*(1-_m)+hx(CORES['M'][1])*_m
def curva(P, n):                    # Catmull-Rom; o parametro segue a linha do meio, igual para as duas bordas
    P = np.array(P, float); meio = (P[:, :2]+P[:, 2:4])/2; d = np.r_[0, np.cumsum(np.sqrt(np.maximum(1, np.linalg.norm(np.diff(meio, axis=0), axis=1))))]; t = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, 200), np.linspace(0, d[-1], 200)); out = np.empty((n, P.shape[1])); m = np.gradient(P, d, axis=0)
    for i, u in enumerate(t):
        k = min(len(d)-2, max(0, np.searchsorted(d, u, 'right')-1)); h = d[k+1]-d[k]; s = (u-d[k])/h
        out[i] = (2*s**3-3*s**2+1)*P[k]+(s**3-2*s**2+s)*h*m[k]+(-2*s**3+3*s**2)*P[k+1]+(s**3-s**2)*h*m[k+1]
    return out
R3 = lambda p: np.array([p[0], -p[1], (600-p[2])/400])           # (x, f, py) -> Blender
UO = np.sin(np.linspace(-1, 1, NU)*math.pi/2)
from mathutils.bvhtree import BVHTree as BT_
from mathutils import Vector as V3_
ROSTO_ = BT_.FromPolygons([tuple(v) for v in verts], [tuple(f) for f in faces])
def testa(x, y):                    # profundidade da pele, para a franja nunca entrar no rosto
    h = ROSTO_.ray_cast(V3_((x, -4, (600-y)/400)), V3_((0, 1, 0)), 4.); return -h[0][1] if h[0] is not None else -9
def raios(y, l):                    # raios da casca na altura y, com folga l
    if y >= CY: return I(y, WT)*(1+l), I(y, FT)*(1+l), I(y, BT)*(1+l)
    k = math.sqrt(max(0, 1-((CY-y)/(TOPO*(1+l)))**2))*(1+l); return WT[10][1]*k, FT[10][1]*k, BT[10][1]*k
def lugar(vista, px, y, l, d, g, u, p, fixo=0, pele=0):       # px do desenho -> (x, f, y): mantem o recorte da vista e tira a profundidade da casca
    W, F, B = raios(y, l); cas = lambda a, r, R: R*max(0, 1-min(1, abs(a)/max(1e-6, r))**p)**(1/p)
    if vista in 'FB':
        x = (px-626.5)/400*(1 if vista == 'F' else -1); f = cas(x, W, F if vista == 'F' else B)*(1 if vista == 'F' else -1)
        if d is not None:
            c_ = max(f, d) if d > 0 else min(-cas(x, W, B), d); f = c_*(1-fixo)+d*fixo-g*u
        if vista == 'F' and (d is None or d > 0) and (pele or not fixo): f = max(f, testa(x, y)+.045+l*.5)
        return np.array([x, f, y])
    f = (645-px)/400; x = cas(f, W, F if f > 0 else B) if d is None else d+g*u
    return np.array([x*(1 if vista == 'L' else -1), f, y])
def normal(q):                      # para fora da casca, em coordenadas do Blender
    W, F, B = WT[10][1], FT[10][1], BT[10][1]; n = np.array([q[0]/W**2, -q[1]/(F if q[1] > 0 else B)**2, max(0, CY-q[2])/400/(TOPO/400)**2]); return n/max(1e-6, np.linalg.norm(n))
def esticar(v, n): return np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(v)), v) if isinstance(v, (list, tuple)) else np.full(n, v if v is not None else 0.)
RZ3 = np.array(RZ)
for num, (nome, cor, vista, l0, A_, B_, op) in enumerate(M_):
    assert len(A_) == len(B_), nome
    np_ = len(A_); C = curva(np.c_[np.array(A_, float), np.array(B_, float), esticar(l0, np_), esticar(op.get('d'), np_)], NL); C[-1, 2:4] = C[-1, :2] = (C[-1, :2]+C[-1, 2:4])/2
    G = np.empty((NL, NU, 3)); tt = np.linspace(0, 1, NL); raiz = cor == 'N'
    lg = np.hypot(C[:, 0]-C[:, 2], C[:, 1]-C[:, 3]); lg = lg/max(1, lg.max()); fx = np.clip((tt-.30)/.30, 0, 1); fx = fx*fx*(3-2*fx) if op.get('fixo') else fx*0
    for i, c in enumerate(C):
        for j, u in enumerate(UO):
            a = (1-u)/2; G[i, j] = lugar(vista, c[0]*a+c[2]*(1-a), c[1]*a+c[3]*(1-a), c[4], c[5] if 'd' in op else None, op.get('g', 0)*lg[i], u, op.get('p', 2.), fx[i], op.get('pele', 0))
    for _ in range(12 if op.get('fixo') else 2):              # alisa so a profundidade: o recorte tracado nao muda
        e_ = 1 if vista in 'FB' else 0; G[1:-1, :, e_] = (G[:-2, :, e_]+2*G[1:-1, :, e_]+G[2:, :, e_])/4
    if raiz:                        # todas nascem no redemoinho
        k = np.clip(tt/.16, 0, 1); k = (k*k*(3-2*k))[:, None, None]; G0 = G.copy(); G = RZ3+(G-RZ3)*k
        for i in range(NL):
            if tt[i] < .16:
                for j in range(NU): G[i, j] = np.array(projeta(*G[i, j], C[i, 4]*k[i, 0, 0]-.05*(1-k[i, 0, 0])))*(1-k[i, 0, 0])+G[i, j]*k[i, 0, 0] if rho(*G[i, j]) > 1e-3 else G[i, j]
    Q = np.array([[R3(q) for q in l_] for l_ in G]); c3 = Q[:, NU//2]; b0 = len(HV); hw = np.linalg.norm(Q[:, -1]-Q[:, 0], axis=1)/2
    # normal da propria fita, com um lado so por mecha; a da casca entra para a sombra ficar em massas grandes.
    # as duas precisam concordar: se a normal apontar para tras da face, o contorno do MToon aparece na frente como mancha
    dl = np.repeat((Q[:, -1]-Q[:, 0])[:, None], NU, 1); dt = np.gradient(Q, axis=0); GE = np.cross(dl, dt); GE /= np.maximum(1e-9, np.linalg.norm(GE, axis=2, keepdims=True)); CA = np.array([[normal(q) for q in l_] for l_ in G])
    if (np.einsum('ijk,ijk->ij', GE, CA)*hw[:, None]).sum() < 0: GE = -GE
    for _ in range(3): GE[1:-1] = GE[:-2]+2*GE[1:-1]+GE[2:]; GE /= np.maximum(1e-9, np.linalg.norm(GE, axis=2, keepdims=True))
    for q in (0, -1): GE[q] = GE[1 if q == 0 else -2]
    pe = np.clip((.75-np.einsum('ijk,ijk->ij', GE, CA))/.5, 0, 1)[..., None]*3+.5; NN = CA+GE*pe; NN /= np.maximum(1e-9, np.linalg.norm(NN, axis=2, keepdims=True))
    for i in range(NL):
        lado_ = Q[max(i, 0), -1]-Q[i, 0]; lado_ = lado_/max(1e-6, np.linalg.norm(lado_)); esp = min(.075, .42*hw[i]); fu = 1.3 if nome[:4] == 'topo' else .25
        for j in range(NC):
            u = UO[j] if j < NU else (.55 if j == NU else -.55); q = Q[i, j] if j < NU else c3[i]*.45+(Q[i, -1] if j == NU else Q[i, 0])*.55; n0 = NN[i, j if j < NU else NU//2]; v = esp*max(0, 1-u*u)**.6 if j < NU else -fu*esp
            HV.append(q+n0*v); n = n0+lado_*.42*u if j < NU else -n0; HN.append(n/np.linalg.norm(n)); HT.append(i/(NL-1)); HM.append(len(CADEIAS))
    uvf = pinta(cor, num, hw*400)
    for i in range(NL-1):
        for j in range(NC):
            j2 = (j+1) % NC; HF.append((cor, (b0+i*NC+j, b0+i*NC+j2, b0+(i+1)*NC+j2, b0+(i+1)*NC+j)))
            HUV.append([uvf((UO[a]+1)/2, b/(NL-1)) for a, b in ((j, i), (j2, i), (j2, i+1), (j, i+1))] if j < NU-1 else [DENTRO(a, b/(NL-1)) for a, b in ((j-NU+1, i), (j-NU+2, i), (j-NU+2, i+1), (j-NU+1, i+1))] if cor == 'M' else [ESCURO]*4)
    # orientacao: algumas mechas foram tracadas da direita para a esquerda
    ini = len(HF)-(NL-1)*NC; F0 = [HF[k][1] for k in range(ini+NC*(NL//3)+NU//2, ini+NC*(NL//3)+NU//2+1)]
    v_ = [HV[k] for k in F0[0]]; nf = np.cross(v_[1]-v_[0], v_[2]-v_[0])
    if np.dot(nf, HN[F0[0][0]]) > 0:
        for k in range(ini, len(HF)): HF[k] = (HF[k][0], HF[k][1][::-1]); HUV[k] = HUV[k][::-1]
    CADEIAS.append(dict(nome=nome, pontos=[c3[int(round(t*(NL-1)))].tolist() for t in (.40, .62, .82, 1.)]))
def tom2(nome, claro, escuro):
    m = PELE.copy(); m.name = nome; r_ = next(x for x in m.node_tree.nodes if x.type == 'VALTORGB').color_ramp; r_.elements[0].color = lin(escuro); r_.elements[1].color = lin(claro); m.diffuse_color = lin(claro); m['claro'] = claro; m['escuro'] = escuro
    next(x for x in m.node_tree.nodes if x.type == 'MIX').inputs[7].default_value = lin(escuro); return m
def pintado(nome, cor, mult):       # textura x (luz ou sombra)
    a = ATLAS[cor]; im = bpy.data.images.new(nome, a.shape[1], a.shape[0]); im.pixels.foreach_set(np.dstack([a[::-1], np.ones(a.shape[:2], 'f4')]).astype('f4').ravel()); im.pack(); m = tom2(nome, 'FFFFFF', mult); n = m.node_tree
    t = n.nodes.new('ShaderNodeTexImage'); t.image = im; x = n.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; e = next(q for q in n.nodes if q.type == 'EMISSION'); ant = e.inputs[0].links[0].from_socket
    n.links.new(ant, x.inputs[6]); n.links.new(t.outputs[0], x.inputs[7]); n.links.new(x.outputs[2], e.inputs[0]); return m
LINHA_C = base('Contorno_Cabelo', '100C16', True)[0]
CAB, MEN = pintado('Cabelo', 'N', 'ACA8B8'), pintado('Mecha', 'M', 'C4DCD0'); cabelo_objs = []
for nome, cor, mat in (('Cabelo_Marinho', 'N', CAB), ('Cabelo_Menta', 'M', MEN)):
    FU = [(f, w) for (c, f), w in zip(HF, HUV) if c == cor]; usa = sorted({i for f, _ in FU for i in f}); ix = {v: k for k, v in enumerate(usa)}
    ob = mkobj(nome, [HV[i] for i in usa], [tuple(ix[i] for i in f)[::-1] for f, _ in FU], [mat, LINHA_C], False); L_ = ob.data.uv_layers.new(); L_.data.foreach_set('uv', np.array([w[::-1] for _, w in FU], 'f4').ravel())
    # confere o lado de fora pela maioria e inverte se preciso
    fora = np.mean([np.dot(p.normal[:], HN[usa[p.vertices[0]]]) > 0 for p in ob.data.polygons if p.area > 1e-7]); print('CABELO', nome, 'faces para fora %.2f' % fora)
    if fora < .5: ob.data.flip_normals()
    ob.data.attributes.new('sombra', 'FLOAT', 'POINT'); ob.data.attributes.new('ao_longo', 'FLOAT', 'POINT').data.foreach_set('value', [HT[i] for i in usa]); ob.data.attributes.new('mecha', 'INT', 'POINT').data.foreach_set('value', [HM[i] for i in usa])
    ob.data.normals_split_custom_set_from_vertices([tuple(HN[i]) for i in usa]); cabelo_objs.append(ob)
TOU = tom2('Touca', '34314F', '26233A')
# touca: copia do cranio ate a linha do cabelo, para nao aparecer pele entre as mechas
LC = [(0,205),(20,208),(28,252),(37,222),(45,235),(62,320),(78,470),(98,548),(112,760),(135,860),(180,890)]
falta_ = [600-400*v[2]-I(math.degrees(math.atan2(abs(v[0]), -v[1])), LC) for v in verts]       # < 0: dentro da linha do cabelo
mant = [f for f in faces if any(falta_[i] < 0 for i in f)]; usa = sorted({i for f in mant for i in f}); ix = {v: k for k, v in enumerate(usa)}; TV = {i: np.array(verts[i])+N0[i]*.03 for i in usa}
viz_ = {i: set() for i in usa}; [viz_[a].add(b) for f in mant for a in f for b in f if a != b]
for i in usa:           # vertices de fora deslizam ate a linha: borda lisa
    if falta_[i] >= 0:
        k = min([q for q in viz_[i] if falta_[q] < 0], key=lambda q: np.linalg.norm(np.array(verts[q])-verts[i])); t = falta_[i]/(falta_[i]-falta_[k]); TV[i] = (np.array(verts[i])+N0[i]*.004)*(1-t)+(np.array(verts[k])+N0[k]*.03)*t
touca = mkobj('Touca', [TV[i] for i in usa], [tuple(ix[i] for i in f) for f in mant], [TOU], False); touca.data.attributes.new('sombra', 'FLOAT', 'POINT'); touca.data.normals_split_custom_set_from_vertices([tuple(N0[i]) for i in usa])
# forro: cortina de dentro, da orelha ate a nuca
fv, ff = [], []; NA_, NB_ = 40, 6
for i in range(NA_+1):
    th = math.radians(112+136*i/NA_)
    for j in range(NB_+1): y = 440+(870-440-60*abs(math.sin(th*6)))*j/NB_; fv.append(R3((.84*I(y, WT)*math.sin(th), .86*I(y, BT)*math.cos(th), y)))
ff = [(a*(NB_+1)+b, a*(NB_+1)+b+1, (a+1)*(NB_+1)+b+1, (a+1)*(NB_+1)+b) for a in range(NA_) for b in range(NB_)]
FOR = tom2('Forro', '1D1A2C', '191626'); forro = mkobj('Forro', fv, ff, [FOR], False); forro.data.attributes.new('sombra', 'FLOAT', 'POINT')
# casco: calota marinho logo abaixo das mechas, fecha frestas no topo
kv, kf = [], []
for i in range(13):
    for j in range(48):
        th = 2*math.pi*j/48; lim = I(math.degrees(abs(math.atan2(math.sin(th), math.cos(th)))), [(0,120),(45,190),(80,330),(110,430),(180,430)])
        c_ = math.sqrt(max(0, 1-((CY-(CY-TOPO+(lim-CY+TOPO)*(i/12)**2))/TOPO)**2)); y = CY-TOPO+(lim-CY+TOPO)*(i/12)**2; x = 1.2*c_*math.sin(th); f = (1.12 if math.cos(th) > 0 else 1.13)*c_*math.cos(th); kv.append(R3(projeta(x, f, y, -.02)))
kf = [(i*48+j, (i+1)*48+j, (i+1)*48+(j+1) % 48, i*48+(j+1) % 48) for i in range(12) for j in range(48)]
casco = mkobj('Casco', kv, kf, [tom2('Casco', '34314F', '26233A')], False); bm = bmesh.new(); bm.from_mesh(casco.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
if sum(f.normal.z for f in bm.faces) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
bm.to_mesh(casco.data); bm.free(); casco.data.attributes.new('sombra', 'FLOAT', 'POINT')
# presilha de gato
GX = np.array(projeta(.87, .50, 262, .07)); gp = R3(GX); n_ = np.array([gp[0]*.62, gp[1]-1.05, .22*(gp[2]-Z(CY))]); n_ /= np.linalg.norm(n_); dx = np.cross([0, 0, 1], n_); dx /= np.linalg.norm(dx); dy = np.cross(n_, dx); GW, GH = .88*164/400, .88*170/400
sv_, sf_ = [tuple(v) for v in HV], [f for c, f in HF if c == 'N']
for o in (touca, casco): b_ = len(sv_); sv_ += [tuple(v.co) for v in o.data.vertices]; sf_ += [tuple(b_+q for q in f.vertices) for f in o.data.polygons]
arv = BT_.FromPolygons(sv_, sf_); gq = [(i/6-.5, j/6-.5) for i in range(7) for j in range(7)]; gh = []
for a, b in gq:                     # assenta a presilha: mede o cabelo embaixo dela e ajusta uma superficie suave
    o_ = gp+dx*GW*a+dy*GH*b+n_*1.; h_ = arv.ray_cast(V3_(o_), V3_(-n_), 2.); gh.append(1.-h_[3] if h_[0] is not None else np.nan)
gh = np.array(gh); A_ = np.array([[1, a, b, a*a, a*b, b*b] for a, b in gq]); bom = ~np.isnan(gh); cf = np.linalg.lstsq(A_[bom], gh[bom], rcond=None)[0]; g2 = A_@cf; g2 = .45*g2+.55*(cf[0]+A_[:, 1]*cf[1]*.6+A_[:, 2]*cf[2]*.6); g2 += max(0, np.max((gh-g2)[bom]))+.03
assert bom.all(), 'presilha fora do cabelo: %d de 49' % bom.sum()
print('PRESILHA CABELO embaixo de', int(bom.sum()), 'de 49 pontos; folga maxima', round(float(np.max((g2-gh)[bom])), 3))
gato = mkobj('Presilha', [gp+dx*GW*a+dy*GH*b+n_*h for (a, b), h in zip(gq, g2)], [(a*7+b, (a+1)*7+b, (a+1)*7+b+1, a*7+b+1) for a in range(6) for b in range(6)], [arte('Gato', 'camadas/gato.png')], False)
L_ = gato.data.uv_layers.new()
for l in gato.data.loops: L_.data[l.index].uv = (l.vertex_index//7/6, l.vertex_index % 7/6)
objs += cabelo_objs; decs += [touca, forro, casco, gato]
print('CABELO', len(M_), 'mechas', sum(2*len(o.data.polygons) for o in cabelo_objs), 'triangulos')
