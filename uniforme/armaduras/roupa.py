"""Pecas de roupa comum, para os sets de pano (Rabbito Retalho, Noveloz, Lanico, Fedim): pele a mostra, calca larga, barras dobradas, camisa, tenis com cadarco, luva sem dedos, faixa de cabelo, laco e remendo.
Linhas (y) e larguras (x) sao as da prancha do masculino, como em placas.py."""
from placas import *
import pickle
PRETO = '14131A'
def pele_(M): c = M.D['cor']; return (c['pele'], c['pele_s'], c['pele'])
class Pano(Tinta2):
    """tinta comum das roupas: a pele usa as cores do rosto do tamer"""
    def __init__(s, M, C): super().__init__(M, dict(C, pele=pele_(M)))
    VINCO = (.86, .73, .62); ONDA = .07
    def p_pele(s, T): s.mat(T, 'pele', -9.)
    def p_noite(s, T): s.mat(T, 'noite', 2.)
    def p_gola(s, T): s.mat(T, 'gola', -.3); T.tinta(s.C['pele'][1] if getattr(s, 'gola_pele', True) else s.C['noite'][0], (s.fg-T.t)*T.ext[1])
    def p_mao(s, T):
        """luva sem dedos: do meio do dedo em diante, pele"""
        M = s.M; h = M.D['mao']; W0 = np.array([-h['W'][0], M.p('RightHand')[1], M.zy(h['W'][1])]); d = norma([-h['dir'][0], 0, h['dir'][1]]); q = T.P*[1, 1, 1]-W0; a = q@d; L = h['L']; s.mat(T, 'luva', -.2); J = M.p('RightThumbProximal'); D = M.p('RightThumbDistal'); u = norma(D-J); r = T.P-J; pol = np.linalg.norm(r-(r@u)[:, None]*u, axis=1)-h['raio']*2.1; dd = L*.66-a; p = np.where(pol < 0, np.linalg.norm(D-J)*.62-r@u, 9.); e = np.where((pol < 0) & (a < L*.62), p, dd); T.tinta(TINTA, e-1.1); T.tinta(s.C['pele'][0], e); getattr(s, 'luva_', lambda *k: 0)(T, a/L, e)
    def pe_xy(s, T):
        """X = para os lados, Y = do bico para o calcanhar, H = altura acima do chao"""
        b = s.bota; q = T.P-b.pt(0, b.f, b.so); g = -b.gi; c, n = np.cos(g), np.sin(g); return q[:, 0]*c-q[:, 1]*n, q[:, 0]*n+q[:, 1]*c, q[:, 2], b.t-b.f
    def fio(s, T, d, c, passo=7., onde=1., w=.8): d = np.nan_to_num(d, nan=99.); s_ = (np.mod(T.t*T.ext[1]+T.s*T.ext[0], passo) < passo*.6)*1.; T.tinta(c, abs(d)-w, s_*onde)
def solto(P, nome, pinta): P.geo[nome] = (pinta,)+(np.array([0, 1.]),)*4+(np.ones(2), 1.)
# ---------------- pele
def nu_perna(M): k = dict(masculino=6.4, feminino=6.2, robusto=10.5)[M.n]; return lambda y: -k*float(np.interp(M_r(M).I(y), [600, 712, 770, 850, 900], [.6, 1., .95, .95, .7]))
def M_r(M): M._r = getattr(M, '_r', None) or Regua(M); return M._r
def nu_braco(M): return dict(masculino=-5.4, feminino=-5.0, robusto=-8.6)[M.n]
def canela(M, y0, y1, n=9):
    """perna de pele, entre a barra da calca e o cano do sapato"""
    R = M_r(M); f = nu_perna(M); an = np.arange(14)*360/14; A = np.array([[M.perna(y, a, f(y)+1.4*M.g*max(-np.cos(G(a)), 0)*np.exp(-((R.I(y)-775)/34)**2)) for a in an] for y in np.linspace(R.Y(y0), R.Y(y1), n)]); V, F, U = anel(A); return cola(Peca('canela', 'pele', 'uniforme', V, F, U, 1.1), M.w_perna)
def braco_(M, t, a, e=0.):
    """como M.braco, mas segue alem do fim da manga ate o pulso (t = 1.16)"""
    if t <= 1: return M.braco(t, a, e)
    c = (M.braco(1., 0)+M.braco(1., 180))/2; h = M.D['mao']['W']; w = np.array([-h[0], M.p('RightHand')[1], M.zy(h[1])]); return M.braco(1., a, e)+(w-c)*(t-1)/.16
def antebraco(M, t0, t1=1.12):
    e = nu_braco(M); an = np.arange(12)*30.; A = np.array([[braco_(M, t, a, e*(1+.35*float(suave(.8, 1.1, t)))) for a in an] for t in np.linspace(t0, t1, 9)]); V, F, U = anel(A, tampa1=True); return cola(Peca('antebraco', 'pele', 'uniforme', V, F, U, 1.2), M.w_braco)
# ---------------- calca
A16 = np.r_[np.linspace(195, 345, 13), [25, 90, 155]]
def calcao(M, P, tipo, L, bacia=1.5, rug=0., dens=1.25):
    """calca larga: L = [(linha, folga)] da coxa a barra. rug = altura das dobras do pano"""
    R = P.R; k = R.r; b = infla(M.org['bacia'], bacia, tipo, grupo='calca'); b.dens = dens; N = 24; Q = b.V.reshape(-1, N, 3)[-1]; top = [Q[c % N] for c in range(12, 25)]; A, B = top[-1], top[0]; yc, yb = M.D['cavalo'], M.D['bacia'][-1][0]; R0 = np.array(top+[A+(B-A)*t+[0, 0, -(yc-yb)-9*np.sin(np.pi*t)] for t in (.25, .5, .75)]); RG = [R0]
    for i, (y, e) in enumerate(L):
        q = []
        for a in A16: c = np.sin(G(a)); z = e*k*(1-.30*max(c, 0))+rug*k*np.sin(G(a*3)+y*.075+.8*np.sin(y*.03))*min(1, i/2); p = M.perna(R.Y(y), a, z); p[0] = min(p[0], -1.4); q.append(p)
        RG.append(q)
    q = RG[-1]; y, e = L[-1]; f = nu_perna(M)(R.Y(y)); RG.append([M.perna(R.Y(y)-3, a, f) for a in A16]); RG = np.array(RG); V, F, U = anel(RG); n = len(A16); cw, bw = M.w_perna(V), M.c.peso_bacia(V); J = [M.p('RightUpperLeg'), M.p('RightLowerLeg'), M.p('RightFoot')]; cw = cadeia(V, J, ['RightUpperLeg', 'RightLowerLeg'], [0, 24, 0]); W = [mistura((1-t, bw[i]), (t, cw[i])) for i in range(len(V)) for t in [[0, .60, .90][i//n] if i//n < 3 else 1]]; p = Peca('perna', tipo, 'uniforme', V, F, U, dens, W, grupo='calca'); return [b, p, p.espelho('perna_e')]
def barra(M, P, nome, tipo, y0, y1, e, inc=0., gomo=0., n=18, dens=1.5, W=None):
    """barra dobrada em volta da perna, fechada ate a pele dos dois lados. gomo = la"""
    R = P.R; k = R.r; f = nu_perna(M); a_ = np.arange(n)*360/n; h = y1-y0; A = [[M.perna(R.Y(y)+inc*np.cos(G(a)), a, f(R.Y(y)) if z is None else z*k+gomo*k*(np.sin(G(a*6)+i*1.9)*.6+(i % 2)*.0)) for a in a_] for i, (y, z) in enumerate(((y0+2, None), (y0, e*.78), (y0+h*.16, e), (y0+h*.5, e+.6+gomo*.8), (y1-h*.16, e), (y1, e*.78), (y1-2, None)))]; V, F, U = anel(np.array(A), fora=None); F, U = orienta(V, F, U, lambda K: K-np.array([M.perna(M.D['sola']-z[2], 0, 0)*.5+M.perna(M.D['sola']-z[2], 180, 0)*.5 for z in K])); return cola(Peca(nome, tipo, 'uniforme', V, F, U, dens), W or M.w_perna)
def barra_braco(M, P, nome, tipo, t0, t1, e, gomo=0., n=16, dens=1.5):
    """barra da manga curta ou punho largo: fecha ate a pele"""
    f = nu_braco(M); k = P.R.r; h = t1-t0; A = [[braco_(M, t, a, f if z is None else z*k+gomo*k*np.sin(G(a*5)+i*1.9)*.6) for a in np.arange(n)*360/n] for i, (t, z) in enumerate(((t0+.01, None), (t0, e*.75), (t0+h*.18, e), (t0+h*.5, e+.5+gomo*.8), (t1-h*.18, e), (t1, e*.75), (t1-.01, None)))]; V, F, U = anel(np.array(A)); return cola(Peca(nome, tipo, 'uniforme', V, F, U, dens), M.w_braco)
# ---------------- camisa
def camisa(M, P, tipo, barra_=None, folga=0., corte=None, manga=None, solta=2.):
    """tronco com mangas. barra_ = linha da barra (sem ela, a camisa termina por dentro da calca); folga = quanto o pano estufa na cintura; corte = linhas da manga que ficam (3 = curta, 9 = inteira)"""
    D = copy.deepcopy(M.D); R = P.R; y1 = M.yb1; s0 = D['saia'][0]; k = R.r
    if barra_:
        yh = R.Y(barra_); at = lambda y, e: (y, *[float(g(y))+s*e for g, s in zip(M.c.fT, (1, -1, 1))]); D['saia'] = [s0]+[at(y1+(yh-y1)*t, folga*k*q) for t, q in ((.5, 1.), (1., .72))]; D['barra'] = (yh, yh); c = D['cinto']; c['w'] = tuple(x+folga*k+2.5 for x in c['w']); c['f'] = tuple(x-folga*k-2.5 for x in c['f']); c['t'] = tuple(x+folga*k+2.5 for x in c['t']); T = D['tronco']; D['tronco'] = [t if t[0] < R.Y(396) else (t[0], t[1]+folga*k*.7, t[2]-folga*k*.7, t[3]+folga*k*.7) for t in T]
    else: D['saia'] = [s0]+[(y1+q, s0[1]-e, s0[2]+e, s0[3]-e) for q, e in ((9, 1.), (18, 3.))]; D['barra'] = (y1+18, y1+18)
    D['fenda'] = (9999, 0, 0); D['fita'] = (None, None); c = object.__new__(corpo.Corpo); c.D = D; c.pecas = []; c.zy, c.yy = M.zy, M.yy; c.J, c.p = M.J, M.p; c.casaco(); o = []; Wt = lambda V: [a if M.D['sola']-v[2] < M.yb1 else b for v, a, b in zip(V, M.w_tronco(V), w_saia(M, V))] if barra_ else M.w_tronco(V)
    for p in c.pecas:
        if p.nome.startswith('punho'): continue
        if p.nome in ('casaco', 'forro'): p.W = Wt(p.V)
        else:
            n = len(p.V)//11
            if corte:
                sx = p.V[:, 0].mean(); r = p.V.reshape(11, n, 3); cen = r.mean(1, keepdims=True); f = np.interp(np.arange(11), [0, 1, corte, 11], [0, .2, 1, 1])[:, None, None]; r = r+norma(r-cen)*solta*k*f; p.V = r.reshape(-1, 3); fi = [i for i, q in enumerate(p.F) if max(q) < (corte+1)*n]; p.F = [p.F[i] for i in fi]; p.U = [p.U[i] for i in fi]; m = (corte+1)*n; p.V = p.V[:m]; p.W = p.W[:m]
        p.tipo = 'noite' if p.nome == 'forro' else (manga or tipo) if p.nome.startswith('manga') else tipo; p.dens = .7 if p.nome == 'forro' else 1.3; p.nome = {'casaco': 'tronco'}.get(p.nome, p.nome); o.append(p)
    q = [p for p in o if p.nome.startswith('manga')]
    if len(q) == 2: q[1].uvde = q[0]
    return o
def rolo(M, P, nome, tipo, dy, k, ra, rb, W=None, amp=0., inc=0., n=26, ab=0.):
    """rolo de pano em volta do pescoco; ab = abertura na frente (graus)"""
    D = M.D; tb = D['gola']['alto']; cs = [curva([t[0] for t in tb], [t[i] for t in tb]) for i in (1, 2)]; w = D['gola']['w']; ny = M.yy(float(cs[0](90))+2); r = P.R.r; an = np.linspace(ab, 360-ab, n, endpoint=ab > 0)
    def cen(a): q = min(a % 360, 360-a % 360); p = np.array([w*.93*np.sign(np.sin(G(a)))*abs(np.sin(G(a)))**.9, M.yy(cs[0](q)), M.zy(cs[1](q)+dy*r+inc*np.cos(G(a)))]); p[:2] = [0, ny]+(p[:2]-[0, ny])*k; return p
    C = np.array([cen(a)+[0, 0, amp*r*np.sin(G(a*3+40))] for a in an]); m = 1+.10*np.sin(G(an*4)); return cano(nome, tipo, C, ra*r*m, rb*r, norma((C-[0, ny, 0])*[1, 1, 0]), 9, W or {'Chest': .8, 'Neck': .2}, 1.5, volta=ab == 0)
def cinta(M, P, nome, tipo, L, r, W, chata=.36, n=26, dens=1.4, lado=1):
    """tira chata sobre o tronco: L = [(angulo, linha, folga)]"""
    R = P.R; q = linha([(a, y*2, e*4) for a, y, e in L], n); C = np.array([M.tronco(R.Y(y/2), a, e/4*R.r) for a, y, e in q]); I = np.array([M.tronco(R.Y(y/2), a, e/4*R.r-9) for a, y, e in q]); T = norma(np.gradient(C, axis=0)); k = np.array([float(suave(314, 284, y/2)) for a, y, e in q])[:, None]; return cano(nome, tipo, C-UP*k*2, r*R.r, r*chata*R.r, norma(np.cross(T, norma(C-I)*(1-k)+UP*k)), 8, W, dens)
def cinto_(M, P, nome, tipo, y, e, r, W, voltas=0, inc=0.):
    """cordao em volta da cintura; voltas > 0 = torcido"""
    T = T_(M); R = P.R; C = np.array([T(R.Y(y), a, e) for a in np.linspace(0, 360, 49)]); return tranca(nome, tipo, C, r*R.r, W, voltas, 1.4, 6) if voltas else aro(nome, tipo, C[:-1:2], r*R.r, r*R.r, UP, W, 7)
def laco(nome, tipo, c, fr, up, r, W, cauda=1.6, grosso=.17, abre=.42, ponta=None, k=1.):
    """laco de cordao: dois elos, no e duas pontas. Devolve pecas e o fim das pontas"""
    fr = norma(fr); up = norma(np.asarray(up, float)-fr*(np.asarray(up, float)@fr)); la = np.cross(up, fr); c = np.asarray(c, float); o = []; fim = []; x = G(np.arange(10)*36.); 
    for s in (1, -1):
        e = c+la*s*r*.62+up*r*.16; d = norma(la*s+up*.34); q = np.cross(fr, d); o.append(cano(f'{nome}{s}', tipo, np.array([e+d*np.cos(t)*r*.56+q*np.sin(t)*r*.36*(1+.3*np.cos(t))+fr*r*.10*np.cos(t) for t in x]), r*grosso, r*grosso, fr, 6, W, 1.7, volta=True)); P_ = [c, c+la*s*r*abre*.55-up*r*cauda*.35+fr*r*.12, c+la*s*r*abre-up*r*cauda]; o.append(cano(f'{nome}p{s}', tipo, linha(P_, 6), r*grosso, r*grosso, fr, 6, W, 1.7)); fim.append(P_[-1])
    o.append(bola(nome+'n', tipo, c+fr*r*.08, r*.30, W, 8)); return o, fim
def borla(nome, tipo, c, r, h, W, no=None):
    """pingente de fios"""
    return [torno(nome, tipo, np.asarray(c, float), -UP, FR, [(-r*.5, r*.5), (0, r*.95), (r*.7, r*.95), (r*1.0, r*.72), (r*1.4, r*.9), (h, r*1.25), (h+r*.1, r*.9), (h, .6)], W, 9, dens=1.8)]
def fita(P, nome, tipo, C, w, fora, W, cor=None):
    """fita solta de ponta em V"""
    C = linha(C, 8); T = norma(np.gradient(C, axis=0)); S = norma(np.cross(T, np.broadcast_to(np.asarray(fora, float), C.shape))); G_ = np.array([[c+s*x*w/2 for x in (-1, -.33, .33, 1)] for c, s in zip(C, S)]); d = T[-1]*w*.45; G_[-1, 1:3] -= d*.8; return folha(nome, tipo, G_, fora, W, 1.7)
def remendo(P, nome, sup, C, W, cor='remendo', fio='costura', e=(-3., 1.2, 2.6), dens=2.4, gira=0.):
    """retalho costurado: sup(x, y, afastamento) em pixels; C = quadrado meio torto"""
    q = laje(nome, nome, sup, C, W, e, .90, dens, segue=True); C = np.asarray(C, float); c = np.array(sup(*C.mean(0), e[2])); ex, ey = [np.array(sup(*(C.mean(0)+d), e[2]))-c for d in np.eye(2)]
    lado = np.linalg.norm(ex)*np.ptp(C[:, 0]); h = min(lado*.17, 4.6)
    def pinta(T, g): P.mat(T, cor, -.3); v = T.P-c; X = np.stack([v@norma(ex)/np.linalg.norm(ex), v@norma(ey)/np.linalg.norm(ey)], 1)+C.mean(0); d = -sdf(X, C); i = np.argmin([dseg(X, [p, q]) for p, q in zip(C, np.roll(C, -1, 0))], 0); e_ = np.roll(C, -1, 0)-C; u = ((X-C[i])*e_[i]).sum(1)/(e_[i]**2).sum(1); T.tinta(P.C[fio][0], np.maximum(np.maximum(abs(np.mod(u*4, 1)-.5)*lado/4-.9, d-h), .4-d))
    solto(P, nome, pinta); return q
# ---------------- tenis
def triangulos(ps): return np.concatenate([np.array([[p.V[f[0]], p.V[f[i]], p.V[f[i+1]]] for f in p.F for i in range(1, len(f)-1)]) for p in ps])
def cadarco(b, ps, tipo, el, w, r, W, laco_=1., cl=None):
    """cadarco cruzado no peito do pe: el = rumos (graus acima do bico), medidos na malha do proprio sapato"""
    TE = triangulos(ps); M = b.M; k = Regua(M).r; el = [x*(.80 if M.n == 'robusto' else 1.) for x in el]; o0 = b.pt(0, (b.f+b.t)/2+6, b.so-44*k); f = norma((b.pt(0, b.f, b.so)-b.pt(0, b.t, b.so))); la = norma(np.cross(UP, f)); d_ = lambda e: f*np.cos(G(e))+UP*np.sin(G(e)); pe_ = lambda x, e: (lambda z: o0+la*x*k+d_(e)*(z if np.isfinite(z) else 40*k))(raio(TE, o0+la*x*k, [d_(e)])[0]); o = []
    for i, (e0, e1) in enumerate(zip(el, el[1:])):
        for s in (1, -1): o.append(cano(f'cad{i}{s}', tipo, np.array([pe_(x*s, e0+(e1-e0)*t)+d_(e0)*(r*.35+(s > 0)*r*.5) for x, t in ((-w, 0), (-w*.4, .3), (w*.4, .7), (w, 1.))]), r*k, r*k, UP, 5, W, 1.8))
    e = el[-1]; c = pe_(0, e)+d_(e)*r*1.6; q, _ = laco('laco', cl or tipo, c, norma(d_(e)*.8+UP*.2+f*.4), UP, 21*k*laco_, W, 1.05, .15, .62); return o+q
def desvira(p):
    """a tampa de baixo do solado2 nasce virada para dentro: numa sola clara apareceria um buraco"""
    z = p.V[:, 2].min()+12
    for i, f in enumerate(p.F):
        q = p.V[list(f)]
        if q[:, 2].max() < z and sum(np.cross(a, b)[2] for a, b in zip(q-q.mean(0), np.roll(q-q.mean(0), -1, 0))) > 0: p.F[i], p.U[i] = p.F[i][::-1], p.U[i][::-1]
    return p
def tenis(M, P, y0, corpo_='bota', sola_='sola', alto=20, e=3., cano_=4., bico=4, gola_=None):
    """sapato cheio: pe do uniforme engordado, cano curto ate a linha y0, boca acolchoada, sola grossa"""
    b = P.bota = Bota(M); R = P.R; k = R.r; o = b.pe('pe', sola_, e)[:1]; o += [desvira(solado2(b, sola_, alto, e+2.5, bico, 5.))]; yn = b.yf-6; Y0 = R.Y(y0); f = nu_perna(M); c = b.cano(corpo_, [(Y0, cano_*k), (Y0+(yn-Y0)*.5, (cano_-.6)*k), (yn, (cano_+.4)*k), (yn+12, 1.)]); o.append(c); C = b.volta(Y0, (cano_-1.2)*k); o.append(aro('boca', gola_ or corpo_, C, 6.2*k, 5.4*k, fora_de(C), b.W, 8)); return b, o
# ---------------- luva
def luvinha(M, P, tipo='punhol', e=1.6, gomo=0., infl=1.6, t0=.97, t1=1.10):
    """luva sem dedos com punho estreito, justo ao braco: o punho do uniforme continua no lugar (ver ESCONDE do set)"""
    l = Luva(M); L = []; par(L, l.mao('mao', infl)); par(L, barra_braco(M, P, 'punho', tipo, t0, t1, e, gomo, 16, 1.8)); return L, l
SO_A_MAO = dict(luvas=('Maos',))                         # luva curta: a manga do uniforme fica com o punho dele
# ---------------- cabeca
def pelo_(M):
    if not hasattr(M, '_m'): M._m = pickle.load(open(f'{UN}/_dados/{M.n}.pkl', 'rb'))
    m = M._m; tp = np.array([m['tipos'][i] for i in m['TP']]); return m['V'][m['T'][np.isin(tp, CABELO)]], m['V'][m['T'][tp == 'pele']]
class Tiara:
    """faixa de cabelo de orelha a orelha: assenta no cabelo do tamer. incl = quanto o alto vai para a frente (graus)"""
    def __init__(s, M, incl, larg, esp=4., mn=9, mx=24, fim=104, sobe=0):
        s.M = M; s.c = centro(M)+UP*sobe; s.i = G(incl); s.w = larg; s.e = esp; ca, pe = pelo_(M); s.fim = fim; ph = np.linspace(-fim, fim, 33); d = np.array([s.d(a) for a in ph]); rp, rc = raio(pe, s.c, d), raio(ca, s.c, d); rp = np.where(np.isfinite(rp), rp, np.nanmax(np.where(np.isfinite(rp), rp, np.nan))); rc = np.where(np.isfinite(rc), rc, rp+mn); r = np.clip(rc, rp+mn, rp+mx); r = (r+r[::-1])/2; k = np.exp(-np.linspace(-1.6, 1.6, 9)**2); r = np.convolve(np.pad(r, 4, 'edge'), k/k.sum(), 'valid'); s.r = lambda a: float(np.interp(a, ph, r)); s.nv = norma(np.cross([1., 0, 0], s.d(0)))
    def d(s, a): return np.array([np.sin(G(a)), -np.sin(s.i)*np.cos(G(a)), np.cos(s.i)*np.cos(G(a))])
    def pt(s, a, v=0., e=0.): return s.c+s.d(a)*(s.r(a)+e)+s.nv*v
    def faixa(s, tipo, nome='tiara'):
        L = []; w = s.w/2
        for a in np.linspace(-s.fim, s.fim, 33): k = min(1, .55+.45*(s.fim-abs(a))/18); L.append([s.pt(a, v*w*k, e) for v, e in ((-1, -5), (-1, .5), (-.8, s.e), (0, s.e+1.2), (.8, s.e), (1, .5), (1, -5), (0, -6))])
        V, F, U = anel(np.array(L), tampa0=True, tampa1=True); return cola(Peca(nome, tipo, 'uniforme', V, F, U, 1.8), {'Head': 1.})
    def cabelo(s, m):
        """o cabelo por baixo da faixa fica preso a ela; o resto continua solto"""
        tp = np.array([m['tipos'][i] for i in m['TP']]); V = m['V'].copy(); W = list(m['W'])
        for i in np.unique(m['T'][np.isin(tp, CABELO)]):
            q = V[i]-s.c; v = q@s.nv; p = q-s.nv*v; a = np.degrees(np.arctan2(p[0], p@s.d(0))); r = np.linalg.norm(p); k = max(0, 1-max(abs(v)-s.w*.42, 0)/(s.w*.55))
            if abs(a) < s.fim and k > 0: L = s.r(a)-1.5; V[i] = s.c+s.nv*v+p/max(r, 1e-6)*(r-k*max(r-L, 0)); W[i] = mistura((k, {'Head': 1.}), (1-k, W[i])) if k < 1 else {'Head': 1.}
        return V, W
def gorro_cabelo(M, m, TE, beira, folga=5., solta=1.1, topo=True):
    """cabelo sob gorro ou capuz: dentro da casca (triangulos TE) ele encolhe e fica preso a cabeca; abaixo da beira (anel de pontos) sai solto, aos poucos"""
    c0 = centro(M); tp = np.array([m['tipos'][i] for i in m['TP']]); k = np.unique(m['T'][np.isin(tp, CABELO)]); V = m['V'].copy(); W = list(m['W']); q = V[k]-c0; d = np.linalg.norm(q, axis=1); r = q/d[:, None]; az = np.degrees(np.arctan2(r[:, 0], -r[:, 1])); el = np.arcsin(np.clip(r[:, 2], -1, 1)); b = beira-c0; l = np.linalg.norm(b, axis=1); z = np.degrees(np.arctan2(b[:, 0], -b[:, 1])); o = np.argsort(z); eb = np.interp(az, z[o], np.arcsin(b[o, 2]/l[o]), period=360); rb = np.interp(az, z[o], l[o], period=360); ro = raio(TE, c0, r); L = np.where(np.isfinite(ro) & (el > eb), ro, rb)-folga+np.maximum(eb-el, 0)*rb*solta; pele = raio(pelo_(M)[1], c0, r); L = np.maximum(L, np.where(np.isfinite(pele), pele+1.5, 0)); V[k] = c0+r*np.minimum(d, L)[:, None]; w = suave(-.45, .1, el-eb)
    for i, j in enumerate(k): W[j] = mistura((float(w[i]), {'Head': 1.}), (1-float(w[i]), W[j])) if w[i] < 1 else {'Head': 1.}
    return V, W
def prisma(P, nome, tipo, c, fr, up, C, W, esp=7., crista=6., k=.80, dens=1.8, tras=True, meio=None):
    """placa grossa de contorno livre com a face em piramide baixa, dos dois lados"""
    fr = norma(fr); up = norma(np.asarray(up, float)-fr*(np.asarray(up, float)@fr)); la = np.cross(up, fr); C = np.asarray(C, float); m = C.mean(0) if meio is None else np.asarray(meio, float); q = lambda z, x: [np.asarray(c)+la*(m+(p-m)*z)[0]+up*(m+(p-m)*z)[1]+fr*x for p in C]; A = np.array([q(.03, -esp/2-crista*.6), q(1., -esp/2), q(1., esp/2), q(.03, esp/2+crista)]); V, F, U = anel(A, tampa0=True, tampa1=True, fora=None); cm = np.asarray(c)+la*m[0]+up*m[1]; F, U = orienta(V, F, U, lambda K: K-cm); p = cola(Peca(nome, tipo, 'uniforme', V, F, U, dens), W); p.local = lambda Q: np.stack([(Q-c)@la, (Q-c)@up, (Q-c)@fr], 1); return p
