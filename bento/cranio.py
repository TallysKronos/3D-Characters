# cabeca do Bento (13 anos, gordo): deforma a cabeca da personagem B ate o contorno e o perfil da prancha em bento/refs. Mesma conta de kael/cranio.py, com outras medidas.
# Cranio e olhos no lugar dos do Kael; da orelha para baixo o rosto nao afina: a bochecha estufa na altura da boca e fecha num queixo largo com papada.
_ip = lambda x, t: np.interp(x, *zip(*t)); _d = lambda t: (lambda u: u*u*(3-2*u))(np.clip(t, 0, 1))
DESCE = [(0,0),(450,450),(605,628),(742,764),(845,858),(1022,1092),(1060,1112),(1120,1142),(1161,1161),(1300,1300)]        # altura na B -> altura nele
LARGK = [(40,122),(60,178),(80,220),(100,252),(120,279),(160,323),(200,357),(240,383),(280,403),(320,418),(360,428),(400,434),(440,434),(480,430),(520,421),(560,409),(600,398),(640,389),(680,384),(720,383),(760,387),(800,393),(840,395),(880,388),(920,370),(950,350),(980,321),(1000,297),(1020,268),(1040,230),(1060,182),(1075,132),(1086,80),(1092,40)]       # meia largura, de frente.png (o vinco atras da orelha foi alisado)
PERFK = [(23,.0),(40,.285),(80,.522),(120,.67),(160,.775),(200,.858),(240,.917),(280,.965),(320,1.),(360,1.022),(400,1.035),(440,1.038),(480,1.03),(516,1.012),(552,.988),(588,.958),(624,.93),(648,.916),(672,.915),(684,.92),(696,.932),(708,.953),(720,.98),(732,1.025),(744,1.058),(756,1.055),(768,1.042),(780,1.028),(792,1.010),(804,1.),(816,1.002),(828,1.004),(840,.996),(852,.988),(864,.98),(888,.98),(912,.978),(936,.968),(960,.95),(984,.92),(1010,.875),(1035,.815),(1060,.735),(1080,.65),(1092,.56)]       # linha da frente, de perfil.png; boca e queixo 0,04 atras do desenho
NUCAK = [(40,.325),(80,.547),(160,.782),(240,.917),(320,.995),(400,1.032),(480,1.032),(540,1.01),(600,.968),(660,.905),(720,.84),(780,.75),(830,.68),(880,.64),(940,.625),(1000,.60),(1070,.575),(1130,.555),(1161,.55)]       # linha de tras: nuca grossa
def _macia(t, larg):        # curva densa e arredondada
    x, y = np.array(t, float).T; g = np.arange(x[0], x[-1]+1, 2.); v = np.interp(g, x, y); n = max(1, int(larg/4)); k = np.hanning(2*n+3)[1:-1]; k /= k.sum(); p = np.pad(v, n, 'reflect', reflect_type='odd'); return list(zip(g.tolist(), np.convolve(p, k, 'valid').tolist()))
PERFK, LARGK, NUCAK = _macia(PERFK, 10), _macia(LARGK, 24), _macia(NUCAK, 70)
_v = np.array(verts); _an = np.r_[0, np.repeat(np.arange(1, NR), NS)]; _y = 600-400*_v[:, 2]
_lx = [(float(_y[1+(r-1)*NS+NS//4]), float(abs(_v[1+(r-1)*NS+NS//4, 0]))) for r in range(1, jaw+1)]+[(float(_y[1+(jaw-1)*NS+j]), float(abs(_v[1+(jaw-1)*NS+j, 0]))) for j in range(NS//4-1, 1, -1)]       # contorno da B: lados e depois a borda da mandibula
_lx = [p for i, p in enumerate(_lx) if i == 0 or p[0] > max(q[0] for q in _lx[:i])]
_fb = sorted((float(_y[1+(r-1)*NS]), float(-_v[1+(r-1)*NS, 1])) for r in range(1, jaw+1)); _nb = sorted((float(_y[1+(r-1)*NS+NS//2]), float(_v[1+(r-1)*NS+NS//2, 1])) for r in range(1, NR))
_yy = np.arange(45, 1012, 6.); _k = (_ip(_ip(_yy, DESCE), LARGK)/400)/_ip(_yy, _lx); _k[_yy < 90] = _k[_yy >= 90][0]
for _ in range(6): _k = np.convolve(np.pad(_k, 2, 'edge'), [.1, .2, .4, .2, .1], 'valid')
LARGURA = list(zip(_ip(_yy, DESCE).tolist(), _k.tolist()))
FUNDO = [(0,1.035),(560,1.04),(640,1.03),(760,1.03),(860,1.04),(960,1.05),(1092,1.05)]
PESCOCO = (1.68, 1.45, 1.80)        # largura, frente e costas da base do pescoco; as mesmas em molda()
_AN = np.array([[1, 1, 1]]+[[max(.05, np.abs(q[:, 0]).max()), max(.05, (-q[:, 1]).max()), max(.05, q[:, 1].max())] for q in _v[1:].reshape(-1, NS, 3)]); _BASE = _AN[-1]*PESCOCO         # meia largura, frente e costas de cada anel
def estica(P, anel=None):          # P = (x, -f, z). anel: numero do anel na malha da cabeca; None = peca solta (orelha)
    P = np.asarray(P, float); x, f, y = P[:, 0], -P[:, 1], 600-400*P[:, 2]; y2 = np.where((y > 0) & (y < 1300), _ip(y, DESCE), y); kx = _ip(y2, LARGURA)
    if anel is None: return np.c_[x*np.minimum(kx, 1.17), -f*np.where(f > 0, _ip(y2, FUNDO), 1.03), (600-y2)/400]
    pes = _d((anel-jaw)/9); kx = kx*(1-pes)+_BASE[0]/_AN[anel, 0]*pes; x2 = x*kx; meio = np.interp(y2, [850, 940], [.15, .30])
    ff = f*_ip(y2, FUNDO); ff = ff+(_ip(y2, PERFK)-_ip(y, _fb)*_ip(y2, FUNDO))*np.exp(-(x2/meio)**2)*_d((f-.25)/.3)*(1-pes)*(y > 45)
    ff = ff+.085*np.exp(-((np.abs(x2)-.60)/.24)**2-((y2-880)/100)**2)*_d((f-.1)/.3)*(1-pes)         # bochecha cheia dos dois lados da boca
    nk = np.clip(_ip(y2, NUCAK)/np.maximum(.05, _ip(y, _nb)), 1, 2.6); u_ = _d((y-150)/170); nk = 1.035*(1-u_)+nk*u_; f2 = np.where(f > 0, ff, f*nk)
    f2 = f2*(1-pes)+f*np.where(f > 0, _BASE[1]/_AN[anel, 1], _BASE[2]/_AN[anel, 2])*pes        # pescoco: grossura constante ate a base
    f2 = f2-.17*np.exp(-((y2-1108)/38)**2)*pes*_d((f-.02)/.2)           # garganta: recua logo abaixo da papada
    return np.c_[x2, -f2, (600-y2)/400]
verts = [tuple(map(float, p)) for p in estica(_v, _an)]
OLHO = [(x*1.17, f*1.03) for x, f in OLHO]; AJ.update(lim=[(485,.936),(525,.75)], solto=.87, olho=(515,712,.936), reto=(560,705), nariz=764)
MAPA = dict(y=DESCE, x=LARGURA)      # os sliders desfazem a deformacao para achar olhos, nariz, boca e queixo
