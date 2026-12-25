# Motor dos cabelos comuns: cada mecha e descrita em relacao ao cranio e se ajusta sozinha a cabeca de quem usa. Executado dentro de cabeca_v6.py, depois da roupa.
# Ponto da cabeca = (az, v, h): az em graus (0 = frente, + = esquerda da personagem, 180 = nuca); v = caminho do alto para baixo (0 = topo, 1 = meio do cranio, y = 400;
# acima de 1 o cabelo cai reto: 1.08 sobrancelha, 1.3 olhos, 1.7 boca, 2 queixo, 2.4 ombro); h = altura acima da pele, em unidades de 400 px.
import numpy as np
_CC = np.array([0., 0., .5]); _hx = lambda h: np.array([int(h[i:i+2], 16)/255 for i in (0, 2, 4)])
_co = {c: (CORES[c][0], CORES[c][1], CORES[c][-1]) for c in 'NM'}      # base, sombra e linha de cada personagem: N = cor principal, M = segunda cor
_dir = lambda az, el: np.array([math.sin(math.radians(az))*math.cos(math.radians(el)), -math.cos(math.radians(az))*math.cos(math.radians(el)), math.sin(math.radians(el))])
def _raio(o, d, arv):           # distancia do centro ate a superficie, vindo de fora
    h = arv.ray_cast(Vector(o+d*3.2), Vector(-d))[0]; return 0. if h is None else float(np.dot(np.array(h)-o, d))
_vr = []; _fr = []
for _o in S.objects:
    if _o.type == 'MESH' and _o.name.startswith(('Roupa', 'Corpo')): _b = len(_vr); _vr += [tuple(v.co) for v in _o.data.vertices]; _fr += [tuple(_b+i for i in p.vertices) for p in _o.data.polygons]
_roupa = BVHTree.FromPolygons([Vector(v) for v in _vr], _fr) if _fr else None
_vp = []; _fp = []
for _o in S.objects:
    if _o.type == 'MESH' and _o.name.startswith('Roupa'): _b = len(_vp); _vp += [tuple(v.co) for v in _o.data.vertices]; _fp += [tuple(_b+i for i in p.vertices) for p in _o.data.polygons]
_pano = BVHTree.FromPolygons([Vector(v) for v in _vp], _fp) if _fp else None
def fora_da_roupa(q, folga):       # empurra o ponto para fora do tecido (capuz, gola, ombro)
    if _pano is None or q[2] > -.75: return q
    for _ in range(3):
        c, n, _i, d = _pano.find_nearest(Vector(q)); e = float((Vector(q)-c).dot(n))
        if d > .45 or e >= folga: break
        q = q+np.array(n)*(folga-e)
    return q
def _orelha(az, y): a = abs((az+180) % 360-180); return .13*math.exp(-((a-94)/20)**4-((y-590)/125)**4)
def pele(az, z, cola=0.):        # raio do cabelo abaixo do meio do cranio; cola = 1 acompanha a nuca, 0 cai reto
    y = 600-400*z; d = _dir(az, 0); r0 = _raio(_CC, d, bvh); r = _raio(np.array([0, 0, z]), d, bvh); a = abs((az+180) % 360-180)
    r = max(r+.0, r0*(1-cola)+r*cola)+_orelha(az, y)
    if y > 960 and _roupa and (a < 42 or a > 128): r = max(r, min(2.2, _raio(np.array([0, 0, z]), d, _roupa)+.02))
    return r
def assenta(q, h, cola=0.):      # leva o ponto para a altura h acima da cabeca, na mesma direcao
    q = np.asarray(q, float)
    if q[2] >= .5: d = q-_CC; d /= max(1e-6, np.linalg.norm(d)); return _CC+d*(_raio(_CC, d, bvh)+h)
    az = math.degrees(math.atan2(q[0], -q[1])); return np.array([0, 0, q[2]])+_dir(az, 0)*(pele(az, q[2], cola)+h)
def P_(az, v, h=0., cola=0.):
    if v <= 1: return assenta(_CC+_dir(az, 90*(1-v)), h)
    return assenta(np.array([0, 0, .5-(v-1)*1.571])+_dir(az, 0), h, cola)
def spline(P, n):
    P = np.array(P, float)
    if len(P) == 2: return P[0]+(P[1]-P[0])*np.linspace(0, 1, n)[:, None]
    E_ = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for v in np.linspace(0, len(P)-1-1e-9, n): i = int(v); t = v-i; a, b, c, d_ = E_[i:i+4]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d_)*t*t+(3*b-3*c+d_-a)*t**3))
    return np.array(o)
def macia(P, n):                 # curva cubica natural: passa pelos pontos sem quinas (ondas redondas)
    P = np.array(P, float); m = len(P); A_ = np.eye(m); B_ = np.zeros_like(P)
    for i in range(1, m-1): A_[i, i-1:i+2] = 1, 4, 1; B_[i] = 6*(P[i-1]-2*P[i]+P[i+1])
    M_ = np.linalg.solve(A_, B_); o = []
    for v in np.linspace(0, m-1-1e-9, n): i = int(v); x = v-i; o.append(P[i]*(1-x)+P[i+1]*x+((1-x)**3-(1-x))*M_[i]/6+(x**3-x)*M_[i+1]/6)
    return np.array(o)
def reparte(Q, n):               # mesma distancia entre os aneis
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; return np.c_[tuple(np.interp(np.linspace(0, s[-1], n), s, Q[:, k]) for k in range(3))]
PONTA = [(0, .45), (.14, .85), (.42, 1), (.72, .72), (.9, .34), (1, 0)]; RETA = [(0, .4), (.2, .85), (.6, 1), (1, .95)]; CORDA = [(0, .7), (.12, 1), (.9, 1), (.97, .8), (1, .35)]; FOLHA = [(0, .3), (.25, .85), (.55, 1), (.82, .62), (1, 0)]
BRILHO = dict(b='6A64CC', kael='7E9FDC', bento='B8624E').get(PERS, 'FFFFFF')       # cor do brilho recortado dos cabelos pintados
ZB = .92          # altura do brilho: a da testa
FITA = [(0, .35), (.12, .85), (.38, 1), (.60, .84), (.78, .60), (.91, .30), (1, 0)]
def reparte_curva(Q, n):         # mais aneis onde a mecha curva, menos nos trechos retos
    d = np.linalg.norm(np.diff(Q, axis=0), axis=1); T = np.diff(Q, axis=0)/d[:, None]; k = np.r_[0, np.linalg.norm(np.diff(T, axis=0), axis=1)]; k = np.convolve(np.r_[k[:2], k, k[-2:]], np.ones(5)/5, 'valid')
    p = np.r_[0, np.cumsum(.35*d/d.sum()+.65*k/max(1e-9, k.sum()))]; return np.c_[tuple(np.interp(np.linspace(0, p[-1], n), p, Q[:, i]) for i in range(3))]
class Cabelo:
    LADO = 176; COLS = 10
    def __init__(s): s.K = []; s.cad = []; s.cel = {'N': [], 'M': []}; s.nomes = {}; s.tinta = None; s.aperta = None; s.tubos = set(); s.rng = np.random.default_rng(11)
    def celula(s, cor, img): s.cel[cor].append(img); return len(s.cel[cor])-1
    def avesso(s, cor):
        k = ('avesso', cor, s.tinta)
        if k not in s.nomes: n = s.LADO; g0, g1 = s.tinta; g = np.clip((np.linspace(0, 1, n)-g0)/(g1-g0), 0, 1)[:, None, None]; s.nomes[k] = s.celula(cor, np.tile(_hx(_co[cor][1])*(1-g)+_hx(_co['M'][1])*g, (1, n, 1)).astype('f4'))
        return s.nomes[k]
    def pinta(s, cor, hw, baixo, fios=0, aneis=0, comp=1., brilho=None):     # linha nas bordas, cunha de sombra e fios internos
        n = s.LADO; b, e, l = (_hx(c) for c in _co[cor]); t = ((np.arange(n)+.5)/n)[:, None]; u = ((np.arange(n)+.5)/n)[None]*2-1; h = np.maximum(np.interp(t, np.linspace(0, 1, len(hw)), hw), 1.); aa = 2.6*h/n
        lw = np.minimum(4., .3*h)*np.interp(t, [0, .12, .34, 1], [0, .4, 1, 1]); m = np.clip((lw-h*(1-np.abs(u)))/aa+.5, 0, 1)*(lw > .2)
        for k in range(fios): c = (-.35, .30, 0.)[k]; f = np.interp(t, [.18+.1*k, .4, .85, .95], [0, 1.5, 1.5, 0]); m = np.maximum(m, np.clip((f-h*np.abs(u-c*(1+.3*np.sin(t*3))))/aa+.5, 0, 1)*(f > .15))
        if aneis: m = np.maximum(m, np.clip((1.1-np.abs((t*aneis+.10*np.sin(u*3)) % 1-.5)*aneis*4)*1.2, 0, 1)*(np.abs(u) < .55)*(t > .12)*(t < .95))
        cu = np.interp(t, [0, .2, .6, .9, 1], [.25, .55, .55, .4, 0]); z = np.clip((cu-(1-u*baixo))*h/2+.5, 0, 1)*bool(baixo); im = b*(1-z[..., None])+e*z[..., None]
        if s.tinta:          # cabelo pintado: degrade para a segunda cor nas pontas, brilho recortado e fios finos que seguem a mecha
            g0, g1 = s.tinta; mb, me, _ = (_hx(c) for c in _co['M']); g = np.clip((t+.05*u*baixo-g0)/(g1-g0), 0, 1); g = (g*g*(3-2*g))[..., None]; im = im*(1-g)+(mb*(1-z[..., None])+me*z[..., None])*g; l = l*(1-.55*g)+me*.55*g if PERS == 'b' else l
            if brilho is not None:       # faixa com dentes, mais larga no meio da mecha
                q = s.rng.uniform(0, 1); d = np.abs((u*1.5+q) % 1-.5)*2; alt = (.040-.022*d**4)/comp*np.clip(3*(1-np.abs(u+.1*baixo)/.86), 0, 1); c = brilho+.06/comp*u*u; k = (np.clip((alt-np.abs(t-c))*comp/.012+.5, 0, 1)*(alt > .004/comp)*(1-z))[..., None]; im = im*(1-k)+_hx(BRILHO)*k
            for c_, a_, b_ in ((-.62, .30, .80), (.05, .45, .97), (.55, .22, .66), (-.25, .62, .92)):
                f = np.interp(t, [a_, (a_+b_)/2, b_], [0, 1.25, 0]); m = np.maximum(m, .75*np.clip((f-h*np.abs(u-c_-.10*np.sin(t*7+c_*9)))/aa+.5, 0, 1)*(f > .1))
        return s.celula(cor, (im*(1-m[..., None])+l*m[..., None]).astype('f4'))
    def malha(s, cor, V, F, N, UV, T=None, mecha=-1): s.K.append((cor, np.array(V), F, np.array(N), UV, T, mecha))
    def junto(s, Q):         # proporcao: aperta = (lados, alto, largura da mecha); encolhe so o que passa do cranio, e solta aos poucos do queixo para baixo
        if not s.aperta: return np.asarray(Q, float)
        a, b, _ = s.aperta; o = []
        for q in np.asarray(Q, float):
            c = np.array([0, 0, min(.5, q[2])]); d = q-c; r = np.linalg.norm(d)
            if r < 1e-6: o.append(q); continue
            d /= r; k = a+(b-a)*max(0, d[2])**1.5; k += (1-k)*min(1, max(0, (-.25-q[2])/.75)); p = _raio(_CC, d, bvh) if q[2] >= .5 else pele(math.degrees(math.atan2(d[0], -d[1])), q[2]); o.append(c+d*(p+(r-p)*k if r > p else r))
        return np.array(o)
    def fio(s, Q, w, nome='mecha', cor='N', perfil=PONTA, gros=.42, mola=True, corda=None, luz=None, curvo=False, NT=7, liso=0., fios=1, n=16, guia=None, redondo=False, aneis=0, lado=0):
        """mecha pelos pontos Q (no espaco): w = meia largura; guia = direcao de fora em cada anel (padrao: para fora da cabeca)"""
        Q = s.junto(Q); w = w*s.aperta[2] if s.aperta else w; Q = reparte_curva(Q, n) if curvo else reparte(Q, n); tt = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; tt = tt/tt[-1] if curvo else np.linspace(0, 1, n); T = np.gradient(Q, axis=0); T /= np.maximum(1e-9, np.linalg.norm(T, axis=1, keepdims=True))
        if guia is None: c = np.c_[0*tt, 0*tt+.02, np.minimum(Q[:, 2], .5)]; No = Q-c
        else: No = np.tile(np.asarray(guia, float), (n, 1))
        No /= np.maximum(1e-9, np.linalg.norm(No, axis=1, keepdims=True)); No = No-T*(No*T).sum(1, keepdims=True)
        for i in range(1, n):
            if np.linalg.norm(No[i]) < .25: No[i] = No[i-1]-T[i]*np.dot(No[i-1], T[i])
        No /= np.maximum(1e-9, np.linalg.norm(No, axis=1, keepdims=True))
        for _ in range(3): No[1:-1] = (No[:-2]+2*No[1:-1]+No[2:])/4; No -= T*(No*T).sum(1, keepdims=True); No /= np.maximum(1e-9, np.linalg.norm(No, axis=1, keepdims=True))
        L = np.cross(T, No); W = w*np.interp(tt, *zip(*perfil)); NT = NT if not redondo else 8; V, N, UV, F = [], [], [], []
        if redondo: ang = np.linspace(0, 2*math.pi, NT, endpoint=False); prof = [(math.sin(a), math.cos(a)) for a in ang]
        else: us = np.sin(np.linspace(-1, 1, NT)*math.pi/2); prof = [(u, gros*max(0, 1-u*u)**.5) for u in us]+[(.5, -.7*gros), (-.5, -.7*gros)]
        NC = len(prof)
        lis = Q-np.c_[0*tt, 0*tt, np.clip(Q[:, 2], -.6, .5)]; lis /= np.maximum(1e-9, np.linalg.norm(lis, axis=1, keepdims=True))      # normal da massa lisa
        for i in range(n):
            for u, k in prof: V.append(Q[i]+L[i]*W[i]*u+No[i]*W[i]*k); m = No[i]*(k+.35 if not redondo else k)+L[i]*(.55 if not redondo else 1)*u; m /= max(1e-9, np.linalg.norm(m)); N.append(m if not liso or k < 0 else (m*(1-liso)+lis[i]*liso)/max(1e-9, np.linalg.norm(m*(1-liso)+lis[i]*liso)))
        tt_ = tt.copy(); comp = float(np.linalg.norm(np.diff(Q, axis=0), axis=1).sum()); br = None
        if s.tinta and w > .2 and Q[0][2] > .9 and Q[-1][2] < 0: br = float(np.interp(-ZB-s.rng.uniform(-.03, .03), -np.minimum.accumulate(np.r_[Q[:, 2].max(), Q[int(np.argmax(Q[:, 2]))+1:, 2]]), tt[int(np.argmax(Q[:, 2])):]))
        if luz is not None: br = luz       # brilho em um ponto escolhido (0 raiz, 1 ponta): mechas que sobem ou sao puxadas
        cel = s.pinta(cor, W*400, lado or (1 if L[n//2][2] < 0 else -1), fios, aneis, comp, br); uv = lambda j, i: (cel, .02+.96*((prof[j % NC][0]+1)/2), .01+.98*tt_[i]); tampa = NT-1 if not redondo else NC
        av = s.avesso(cor) if s.tinta else None
        for i in range(n-1):
            for j in range(NC): j2 = (j+1) % NC; F.append((i*NC+j, i*NC+j2, (i+1)*NC+j2, (i+1)*NC+j)); UV.append([uv(j, i), uv(j2, i), uv(j2, i+1), uv(j, i+1)] if j < tampa else [(av, .5, .01+.98*tt_[k]) for k in (i, i, i+1, i+1)] if s.tinta else None)
        F.append(tuple(range(NC))[::-1]); UV.append(None); F.append(tuple((n-1)*NC+j for j in range(NC))); UV.append([uv(j, n-1) for j in range(NC)])
        m = -1
        if corda: m, tt = corda[0], np.interp(tt, np.linspace(0, 1, np.size(corda[1])), np.atleast_1d(corda[1]))        # peca de uma corrente que ja existe (gomo de tranca)
        elif mola:
            k = s.nomes[nome] = s.nomes.get(nome, 0)+1; m = len(s.cad); s.cad.append(dict(nome=f'{nome}_{k}', pontos=[Q[int(np.argmin(abs(tt-t)))].tolist() for t in (.40, .62, .82, 1.)]))
        if curvo: s.tubos.add(len(s.K)); N = [-No[i//NC] if prof[i % NC][1] < 0 else x for i, x in enumerate(N)]      # fita fina: o avesso olha para dentro
        s.malha(cor, V, F, N, UV, np.repeat(tt, NC), m); return m
    def mecha(s, a, b, w, h=(.05, .13, .06), via=(), cola=0., onda=None, sobe=0., solta=1., **k):
        """mecha apoiada na cabeca, de a = (az, v) ate b = (az, v), passando por via; h = altura na raiz, no meio e na ponta"""
        C = [a, *via, b]; Q = spline([P_(p[0], p[1], .1, cola) for p in C], 26) if len(C) > 2 else None
        if Q is None:           # caminho mais curto sobre a cabeca; se cai abaixo do meio, desce reto a partir dali
            (a0, v0), (a1, v1) = a[:2], b[:2]
            if v1 > 1.05 and v0 < .95: Q = np.vstack([spline([P_(a0, v0, .1), P_(a1, .98, .1)], 12)[:-1], spline([P_(a1, .98, .1), P_(a1, v1, .1, cola)], 14)])
            else: Q = spline([P_(a0, v0, .1, cola), P_(a1, v1, .1, cola)], 26)
        t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; t /= t[-1]; H = np.interp(t, (0, .25, .5, .75, 1), (h[0], .45*h[0]+.65*h[1], h[1], (h[1]+h[2])/2, h[2])); Q = np.array([assenta(q, x, cola) for q, x in zip(Q, H)])
        for _ in range(3): Q[1:-1] = (Q[:-2]+2*Q[1:-1]+Q[2:])/4
        if Q[-1][2] < -.75:
            for _ in range(2): Q = np.array([fora_da_roupa(q, .06+.25*w) for q in Q]); Q[1:-1] = (Q[:-2]+2*Q[1:-1]+Q[2:])/4
        if onda:
            amp, cic, fase = onda; T = np.gradient(Q, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); R = Q-np.c_[0*t, 0*t, np.minimum(Q[:, 2], .5)]; R /= np.linalg.norm(R, axis=1, keepdims=True); L = np.cross(T, R); g = amp*np.minimum(1, 1.8*t)
            Q = Q+L*(g*np.sin(2*math.pi*cic*t+fase))[:, None]+R*(.55*g*(1+np.cos(2*math.pi*cic*t+fase)))[:, None]; k.setdefault('n', 24)
        if sobe: Q[:, 2] += sobe*np.clip((t-.55)/.45, 0, 1)**2
        livre = solta*(k.get('mola', True) and 'perfil' not in k); k.setdefault('liso', .5)
        if livre and not onda:       # a mecha vai para um lado e volta, cada uma com a sua forca
            T = np.gradient(Q, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); R = Q-np.c_[0*t, 0*t, np.minimum(Q[:, 2], .5)]; R /= np.linalg.norm(R, axis=1, keepdims=True); L = np.cross(T, R)
            cp = np.linalg.norm(np.diff(Q, axis=0), axis=1).sum(); Q = Q+L*(livre*w*min(1, (cp/2.2)**1.5)*(.55 if abs((b[0]+180) % 360-180) < 50 else 1)*s.rng.uniform(.35, .75)*s.rng.choice([-1, 1])*np.sin(math.pi*1.3*t**1.2)*np.minimum(1, 2.5*t))[:, None]
        k.setdefault('nome', 'franja' if abs((b[0]+180) % 360-180) < 50 else 'mecha'); m = s.fio(Q, w, **k)
        if livre and w > .165 and s.rng.random() < .62 and abs((b[0]+180) % 360-180) > 48:      # ponta dividida: uma mecha menor nasce no meio desta e abre para o lado
            i0 = int(len(Q)*s.rng.uniform(.36, .54)); q = Q[i0:].copy(); u = np.linspace(0, 1, len(q)); T = np.gradient(q, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); R = q-np.c_[0*u, 0*u, np.minimum(q[:, 2], .5)]; R /= np.linalg.norm(R, axis=1, keepdims=True)
            q = q+np.cross(T, R)*(s.rng.choice([-1, 1])*w*(.15+.95*u))[:, None]+R*(w*(.30*np.minimum(1, 2.5*u)-.12))[:, None]; fim = int(len(q)*s.rng.uniform(.72, .95)); s.fio(q[:max(5, fim)], w*s.rng.uniform(.42, .60), cor=k.get('cor', 'N'), gros=.5, n=9, liso=.5, perfil=[(0, .05), (.35, .95), (.6, .9), (.85, .42), (1, 0)], corda=(m, [i0/len(Q), (i0+fim)/len(Q)]))
    def fita(s, pts, w, **k):        # mecha desenhada ponto a ponto: (az, v, h)
        Q = reparte(macia([P_(*p) for p in pts], 240), 140)
        for _ in range(3):
            Q = np.array([fora_da_roupa(q, .07+.25*w) for q in Q])
            for _ in range(8): Q[1:-1] = (Q[:-2]+2*Q[1:-1]+Q[2:])/4
        k.setdefault('nome', 'mecha'); k.setdefault('perfil', FITA); k.setdefault('gros', .34); k.setdefault('n', 50); k.setdefault('curvo', True); k.setdefault('NT', 7 if w > .2 else 5); k.setdefault('liso', .55); k.setdefault('fios', 0); return s.fio(Q, w, **k)
    def corrente(s, nome, Q): s.cad.append(dict(nome=nome, pontos=[Q[int(round(x*(len(Q)-1)))].tolist() for x in (.40, .62, .82, 1.)])); return len(s.cad)-1
    def espeto(s, a, v, L, tomba, w, lado_=0, **k):      # ponta em pe: nasce em (a, v), sobe L e tomba para longe do topo
        p = P_(a, v, -.03); n = p-_CC; n /= np.linalg.norm(n); d = P_(a, v+.05)-P_(a, max(.001, v-.05)); d /= np.linalg.norm(d); l = np.cross(n, d); g = np.array([n[0], n[1], 0.]); g = g/np.linalg.norm(g) if np.linalg.norm(g) > .45 else np.array([0, -1., 0])
        k.setdefault('gros', .75); k.setdefault('n', 9); k.setdefault('mola', False); k.setdefault('nome', 'topo'); s.fio(spline([p, p+n*L*.5+d*tomba*.2, p+n*L*.92+d*tomba+l*lado_], 12), w, guia=k.pop('guia', g+[0, 0, .35]), **k)
    def bola(s, p, n0, r, alt=.8, cor='N', giro=0., risco=True):        # cacho em bola, com um risco em espiral
        n0 = np.asarray(n0, float)/np.linalg.norm(n0); e1 = np.array([-n0[1], n0[0], 1e-6]); e1 /= np.linalg.norm(e1); e2 = np.cross(n0, e1); BN, BR = 14, 6; V, N, F, UV = [], [], [], []; k = s.LADO
        y, x = np.mgrid[0:k, 0:k]; X = (x+.5)/k*2-1; Y = (y+.5)/k*2-1; g = np.arctan2(Y, X); d = np.hypot(X, Y); im = np.tile(_hx(_co[cor][0]), (k, k, 1)); e_ = (g+math.pi)/(2*math.pi)
        im[np.hypot(X+.30, Y-.34) > 1.02] = _hx(_co[cor][1])
        if risco: im[(np.abs(d-(.26+.40*e_)) < .035*np.clip(3*np.sin(math.pi*np.clip((e_-.12)/.8, 0, 1)), 0, 1))] = _hx(_co[cor][2])
        cel = s.celula(cor, im.astype('f4'))
        for i in range(BR+1):
            for j in range(BN): t, a = math.pi*.68*i/BR, 2*math.pi*j/BN; m = e1*math.cos(a)*math.sin(t)+e2*math.sin(a)*math.sin(t)+n0*math.cos(t); V.append(p+r*(m+n0*(alt-1)*math.cos(t))); N.append(m)
        uv = lambda i, j: (cel, .5+.48*(i/BR)*math.cos(2*math.pi*j/BN+giro), .5-.48*(i/BR)*math.sin(2*math.pi*j/BN+giro))
        for i in range(BR):
            for j in range(BN): q = [(i, j), (i+1, j), (i+1, (j+1) % BN), (i, (j+1) % BN)]; q = q[:3] if i == 0 else q; F.append(tuple(a*BN+b for a, b in q)); UV.append([uv(a, b) for a, b in q])
        s.malha(cor, V, F, N, UV)
    def capa(s, h, borda, cor='N', escura=True, relevo=None, MA=16, MB=64):       # massa por baixo das mechas; borda = ate que v ela desce em cada az; relevo(ponto unitario) -> altura extra
        V, N, F = [], [], []
        for i in range(MA+2):
            for j in range(MB):
                az = 360*j/MB; b = I(abs((az+180) % 360-180), borda); v = b*min(1, max(.004, i/MA)); d = _dir(az, 90*(1-min(1, v))); f = min(1, 3.2*(1-min(1, i/MA))+.35) if relevo is None else 1
                x = h*f+(relevo(d if v <= 1 else np.array([d[0], d[1], -(v-1)*1.2])) if relevo else 0); p = P_(az, v, x if i <= MA else .012); V.append(p); n = p-np.array([0, 0, min(.5, p[2])]); N.append(n/np.linalg.norm(n) if i <= MA else np.array([0, 0, -1.]))
        for i in range(MA+1):
            for j in range(MB): F.append((i*MB+j, (i+1)*MB+j, (i+1)*MB+(j+1) % MB, i*MB+(j+1) % MB))
        s.malha(cor, V, F, N, [None if escura else 'base']*len(F))
    def raspado(s, linha, alto=.020, claro=.55):     # copia do cranio ate a linha do cabelo, em degrade: escuro em cima, quase pele embaixo
        falta = [600-400*v[2]-I(math.degrees(math.atan2(abs(v[0]), -v[1])), linha) for v in VB]; mant = [f for f in faces if any(falta[i] < 0 for i in f)]; usa = sorted({i for f in mant for i in f}); ix = {v: k for k, v in enumerate(usa)}; viz = {i: set() for i in usa}
        for f in mant:
            for a in f: viz[a].update(b for b in f if b != a)
        TV = {}
        for i in usa:
            if falta[i] < 0: TV[i] = np.array(verts[i])+N0[i]*alto
            else: k = min([q for q in viz[i] if falta[q] < 0], key=lambda q: np.linalg.norm(np.array(verts[q])-verts[i])); t = falta[i]/(falta[i]-falta[k]); TV[i] = (np.array(verts[i])+N0[i]*.010)*(1-t)+(np.array(verts[k])+N0[k]*alto)*t
        n = s.LADO; esc = _hx(_co['N'][1]) if PERS == 'b' or claro <= .1 else _hx(_co['M'][0]); g = np.linspace(0, 1, n)[:, None, None]; g = np.clip((g-.25)/.75, 0, 1); im = np.tile(esc*(1-claro*g)+_hx(PELE_CORES[1])*claro*g, (1, n, 1)); cel = s.celula('N', im.astype('f4'))
        F = [tuple(ix[i] for i in f) for f in mant]; zz = lambda i: (cel, .5, min(.98, max(.02, (600-400*TV[i][2]-300)/560))); s.malha('N', [TV[i] for i in usa], F, [N0[i] for i in usa], [[zz(i) for i in f] for f in mant])
    def pronto(s):
        global CADEIAS
        for o in [o for o in S.objects if o.name.startswith(('Cabelo_', 'Touca', 'Forro', 'Casco', 'Presilha'))]:
            for l in (objs, decs):
                if o in l: l.remove(o)
            bpy.data.objects.remove(o)
        for n in ('Cabelo', 'Mecha', 'Contorno_Cabelo'):
            if n in bpy.data.materials: bpy.data.materials[n].name = 'velho_'+n
        linha = base('Contorno_Cabelo', _co['N'][2], True)[0]; CADEIAS = s.cad; tot = 0
        for cor, mat in (('N', 'Cabelo'), ('M', 'Mecha')):
            K = [k for k in s.K if k[0] == cor]
            if not K: continue
            cel = s.cel[cor]; n = s.LADO; nc = len(cel)+2; rows = math.ceil(nc/s.COLS); A_ = np.zeros((rows*n, s.COLS*n, 3), 'f4'); A_[:] = _hx(_co[cor][0])
            for q, im in enumerate(cel+[np.tile(_hx(_co[cor][1]), (n, n, 1)), np.tile(_hx(_co[cor][0]), (n, n, 1))]): r, c = divmod(q, s.COLS); A_[r*n:(r+1)*n, c*n:(c+1)*n] = im
            uv = lambda q, x, y: ((q % s.COLS+.01+.98*x)/s.COLS, 1-(q//s.COLS+.01+.98*y)/rows)
            im = bpy.data.images.new(mat, A_.shape[1], A_.shape[0]); im.pixels.foreach_set(np.dstack([A_[::-1], np.ones(A_.shape[:2], 'f4')]).astype('f4').ravel()); im.pack()
            f = np.clip(_hx(_co[cor][1])/np.maximum(.02, _hx(_co[cor][0]))*1.12, .55, .95); m = pintado(mat, cor, ''.join('%02X' % int(255*x) for x in f)); next(x for x in m.node_tree.nodes if x.type == 'TEX_IMAGE').image = im
            for tipo in ('Mechas', 'Fixo'):
                Q = [k for k in K if (k[6] >= 0) == (tipo == 'Mechas')]
                if not Q: continue
                V, F, N, U, T, MI = [], [], [], [], [], []
                for k_ in Q:
                    _, v, fa, no, us, t, me = k_; tubo = any(k_ is s.K[i] for i in s.tubos)
                    if tubo and sum(np.dot(v[f[0]]-v[0], np.cross(v[f[i]]-v[0], v[f[i+1]]-v[0])) for f in fa for i in range(1, len(f)-1)) < 0: fa, us = [f[::-1] for f in fa], [u and u[::-1] for u in us]      # peca fechada: o volume diz qual lado e o de fora
                    b = sum(map(len, V)); V.append(v); N.append(no); T.append(np.zeros(len(v)) if t is None else t); MI.append(np.full(len(v), max(0, me)))
                    for fc, u in zip(fa, us):
                        p = v[list(fc)]; nf = sum((np.cross(p[i]-p[0], p[i+1]-p[0]) for i in range(1, len(fc)-1)), np.zeros(3)); cen = p.mean(0); u = [uv(len(cel)+(u == 'base'), .5, .5)]*len(fc) if u is None or u == 'base' else [uv(*x) for x in u]
                        fora = no[list(fc)].mean(0) if us[0] is not None or t is None else cen-v[(fc[0]//9)*9:(fc[0]//9)*9+9].mean(0)
                        if not tubo and np.dot(nf, fora) < 0 and np.linalg.norm(nf) > 1e-9: fc, u = fc[::-1], u[::-1]
                        F.append(tuple(int(b+i) for i in fc)); U += u
                ob = mkobj(f'Cabelo_{mat}_{tipo}', np.concatenate(V), F, [m, linha], False); L = ob.data.uv_layers.new(); L.data.foreach_set('uv', np.array(U, 'f4').ravel()); ob.data.attributes.new('sombra', 'FLOAT', 'POINT')
                if tipo == 'Mechas': ob.data.attributes.new('ao_longo', 'FLOAT', 'POINT').data.foreach_set('value', np.concatenate(T)); ob.data.attributes.new('mecha', 'INT', 'POINT').data.foreach_set('value', np.concatenate(MI).astype('i4'))
                ob.data.normals_split_custom_set_from_vertices([tuple(x) for x in np.concatenate(N)]); objs.append(ob); tot += sum(len(p.vertices)-2 for p in ob.data.polygons)
        print('CABELO', len(s.cad), 'cadeias', tot, 'triangulos'); return [o for o in objs if o.name.startswith('Cabelo_')]
def contorno(ob): m = ob.modifiers.new('Contorno', 'SOLIDIFY'); m.thickness = .014; m.offset = 1; m.use_flip_normals = True; m.material_offset = 1; m.use_rim = False
