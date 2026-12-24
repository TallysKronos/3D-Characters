# cabeca do Kael (13 anos): deforma a cabeca da personagem B ate o contorno e o perfil da prancha em kael/refs, antes de olhos, boca e cabelo serem assentados. Executado dentro de cabeca_v6.py
# Rosto de menino = largo e curto: a altura da cabeca quase nao muda; a largura cresce 13% no cranio, 17% nos olhos e mais de 27% na mandibula, e a boca fica perto do queixo.
_ip = lambda x, t: np.interp(x, *zip(*t)); _d = lambda t: (lambda u: u*u*(3-2*u))(np.clip(t, 0, 1))
DESCE = [(0,0),(450,450),(605,628),(742,764),(845,858),(1022,1034),(1060,1066),(1120,1120),(1300,1300)]        # altura na B -> altura nele: olhos, nariz e boca um pouco mais baixos
LARGK = [(40,117),(80,218),(120,279),(160,322),(200,357),(240,382),(280,403),(320,418),(360,427),(400,432),(440,432),(480,428),(520,419),(560,407),(580,400),(620,388),(676,370),(740,344),(780,336),(800,330),(820,321),(840,308),(860,292),(880,274),(900,252),(920,227),(940,197),(960,164),(980,128),(1000,87),(1020,42)]       # meia largura do rosto, de frente.png
PERFK = [(23,.0),(40,.285),(80,.522),(120,.67),(160,.775),(200,.858),(240,.917),(280,.965),(320,1.),(360,1.022),(400,1.035),(440,1.038),(480,1.03),(516,1.012),(552,.988),(588,.958),(624,.93),(648,.916),(672,.915),(684,.92),(696,.932),(708,.953),(720,.98),(732,1.025),(744,1.058),(756,1.055),(768,1.042),(780,1.025),(792,1.002),(804,.982),(816,.978),(828,.973),(840,.958),(852,.93),(864,.915),(888,.892),(912,.865),(936,.845),(960,.83),(984,.80)]       # linha da frente, de perfil.png
NUCAK = [(40,.325),(80,.547),(160,.782),(240,.917),(320,.995),(400,1.032),(480,1.032),(540,1.01),(600,.968),(660,.905),(720,.812),(780,.69),(816,.60),(852,.50),(888,.388),(912,.328),(948,.287),(1000,.267),(1070,.273),(1130,.297)]       # linha de tras, de perfil.png
def _macia(t, larg):        # curva densa e arredondada: poucos pontos ligados por retas deixariam a cabeca facetada
    y = np.arange(t[0][0], t[-1][0]+1.); f = _ip(y, t); n = int(larg)//2; g = np.exp(-(np.arange(-2*n, 2*n+1)/n)**2); return list(zip(y.tolist(), np.convolve(np.pad(f, 2*n, 'reflect', reflect_type='odd'), g/g.sum(), 'valid').tolist()))
PERFK = [(y if y < 860 else 860+(y-860)*174/130, f) for y, f in PERFK]       # o queixo do perfil saiu mais alto que o da frente: vale a frente
PERFK = [q for q in PERFK if q[0] < 985]+[(995,.812),(1010,.79),(1022,.76),(1034,.71)]        # queixo redondo e um pouco recuado: meio-termo com a vista de 45 graus
CURTO = .92       # na ficha a boca fica ainda mais perto do queixo que na prancha: encurta so o trecho abaixo da boca (queixo em y = 1020)
_c = lambda t: [(y if y < 858 else 858+(y-858)*CURTO, f) for y, f in t]; PERFK, LARGK = _c(PERFK), _c(LARGK); DESCE = [(a, b if a != 1022 else 858+(b-858)*CURTO) for a, b in DESCE]; DESCE = [(a, b if a != 1060 else 1058) for a, b in DESCE]
PERFK, LARGK, NUCAK = _macia(PERFK[:1]+PERFK[1:], 10), _macia(LARGK, 24), _macia(NUCAK, 70)
_v = np.array(verts); _an = np.r_[0, np.repeat(np.arange(1, NR), NS)]; _y = 600-400*_v[:, 2]; _rosto = _an <= jaw
_lx = [(float(_y[1+(r-1)*NS+NS//4]), float(abs(_v[1+(r-1)*NS+NS//4, 0]))) for r in range(1, jaw+1)]+[(float(_y[1+(jaw-1)*NS+j]), float(abs(_v[1+(jaw-1)*NS+j, 0]))) for j in range(NS//4-1, 1, -1)]       # contorno da B: lados e depois a borda da mandibula
_lx = [p for i, p in enumerate(_lx) if i == 0 or p[0] > max(q[0] for q in _lx[:i])]
_fb = sorted((float(_y[1+(r-1)*NS]), float(-_v[1+(r-1)*NS, 1])) for r in range(1, jaw+1)); _nb = sorted((float(_y[1+(r-1)*NS+NS//2]), float(_v[1+(r-1)*NS+NS//2, 1])) for r in range(1, NR))
_yy = np.arange(45, 1003, 6.); _k = (_ip(_ip(_yy, DESCE), LARGK)/400)/_ip(_yy, _lx); _k[_yy < 90] = _k[_yy >= 90][0]
for _ in range(6): _k = np.convolve(np.pad(_k, 2, 'edge'), [.1, .2, .4, .2, .1], 'valid')
LARGURA = list(zip(_ip(_yy, DESCE).tolist(), _k.tolist()))         # fator de largura por altura (ja na altura dele)
FUNDO = [(0,1.035),(560,1.04),(640,1.03),(760,1.02),(860,1.),(960,.985),(1034,.975)]
NUCA_SOLTA = [(0,1.035),(480,1.04),(600,1.10),(655,1.20),(742,1.17),(809,1.14),(863,1.17),(924,1.06),(1000,1.)]       # mechas da nuca: folga parecida com a que tinham sobre a cabeca da B
def estica(P, anel=None):          # P = (x, -f, z). anel: numero do anel na malha da cabeca; None = peca solta (cabelo, orelha)
    P = np.asarray(P, float); x, f, y = P[:, 0], -P[:, 1], 600-400*P[:, 2]; y2 = np.where((y > 0) & (y < 1300), _ip(y, DESCE), y); kx = _ip(y2, LARGURA)
    pes = np.zeros(len(P)) if anel is None else _d((anel-jaw)/12); base_ = 1.13+.02*(1-_d((y-1060)/130)); kx = np.minimum(kx, 1.17) if anel is None else kx*(1-pes)+base_*pes; x2 = x*kx
    ff = f*_ip(y2, FUNDO)
    if anel is not None: ff = ff+(_ip(y2, PERFK)-_ip(y, _fb)*_ip(y2, FUNDO))*np.exp(-(x2/.15)**2)*_d((f-.25)/.3)*(1-pes)*(y > 45)       # nariz, labios e queixo: so perto do meio
    nk = np.clip(_ip(y2, NUCAK)/np.maximum(.05, _ip(y, _nb)), 1, 1.75); u_ = _d((y-150)/170); nk = 1.035*(1-u_)+nk*u_; tras = f*(nk if anel is not None else _ip(y2, NUCA_SOLTA)); f2 = np.where(f > 0, ff, tras)
    pb = pes*_d((y-1000)/90); f2 = f2*(1-pb)+(f+(f+.06)*.10)*pb           # na base, a medida do pescoco do corpo
    return np.c_[x2, -f2, (600-y2)/400]
verts = [tuple(map(float, p)) for p in estica(_v, _an)]
OLHO = [(x*1.17, f*1.03) for x, f in OLHO]; AJ.update(lim=[(485,.936),(525,.75)], solto=.87, olho=(515,712,.936), reto=(560,705), nariz=764)
MAPA = dict(y=DESCE, x=LARGURA)      # os sliders desfazem a deformacao para achar olhos, nariz, boca e queixo
