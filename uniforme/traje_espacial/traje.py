"""Traje espacial dos tamers, pela prancha refs/cor.jpg e refs/argila.jpg. Peca UNICA: capacete de vidro, macacao, arnes, luvas, botas e mochila andam sempre juntos.
As medidas saem da prancha por marcos do corpo (pescoco, cinto, cavalo, joelho, tornozelo, sola), entao valem nos tres tamers.
Rumos: x negativo = lado direito da pessoa; y negativo = frente; z = alto. O capacete e um ovo em volta da cabeca: fi = angulo a partir da frente, psi = giro em volta (0 = alto, 90 = esquerda da pessoa)."""
import os, sys
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(AQ, '..', 'armaduras')]
from oficio import *
from forja import G, TINTA
AQ = os.path.dirname(os.path.abspath(__file__))        # os imports acima trazem o AQ das armaduras
COR = dict(branco=('F3F4FD', 'BFC5EA', 'FFFFFF'), marinho=('2C3452', '1A2039', '4A5680'), azul=('1450D2', '0D38A0', '4C82F2'), lima=('B4F00C', '7FBF08', 'E4FF7A'), poco=('17605F', '0F4648', '2C8480'), ciano=('2FD0EA', '1799C4', 'B6F6FF'), metal=('E2E4F0', 'A9AEC8', 'FFFFFF'), fundo=('58C4D8', '2E9DBC', '9BE6F0'), noite=('1A2039', '10142A', '2C3452'), gola=('F3F4FD', 'BFC5EA', 'FFFFFF'), pano=('F3F4FD', 'BFC5EA', 'FFFFFF'), elmo=('F3F4FD', 'BFC5EA', 'FFFFFF'), ouro=('F3F4FD', 'BFC5EA', 'FFFFFF'))
RISCO = '2A3154'
class Pinta(Tinta):
    LISO = dict(neve=('branco', -.30), marinho=('marinho', -.22, .95), azul=('azul', -.22, .96), lima=('lima', -.25, .93), poco=('poco', -.6), metal=('metal', -.2, .94), fundo=('fundo', 2.))
    def __init__(s, M): super().__init__(M, COR)
    def p_teal(s, T):                                    # macacao: branco com a costura do meio
        s.mat(T, 'branco', -.30); T.tinta(RISCO, abs(T.P[:, 0])-.85, (T.P[:, 2] < s.M.zy(s.M.yt+6))*1.)
    def p_manga(s, T):                                   # branco, com a axila marinho por baixo da ombreira
        a, b = [s.M.p('Right'+q) for q in ('UpperArm', 'LowerArm')]; P = T.P*[1, 1, 1]; P = np.c_[-abs(P[:, 0]), P[:, 1:]]; k = (P-a)@norma(b-a)/np.linalg.norm(b-a); L = np.linalg.norm(b-a); s.mat(T, 'branco', -.30); q = (k-.34)*L; T.tinta(TINTA, q-1.2); T.tinta(COR['marinho'][0], q); T.tinta(COR['marinho'][1], np.maximum(q, (T.n[:, 2]+.1)*13))
    def p_calca(s, T): s.mat(T, 'branco', -.30); T.tinta(RISCO, abs(T.P[:, 0])-.85)
    def p_perna(s, T): s.mat(T, 'branco', -.30)
    def p_sanfona(s, T): c = COR['marinho']; T.tinta(c[0], T.t*0-9); T.tinta(c[1], (T.n[:, 2]+.30)*9); T.tinta(c[2], (.62-T.n[:, 2])*14, (T.n[:, 1] < .2)*1.)       # sombra embaixo de cada gomo
    def giro(s, T, y):
        o, i, f, t = [z(y) for z in s.M.fp]; x = -abs(T.P[:, 0]); return np.degrees(np.arctan2((x+(o+i)/2)/((o-i)/2), -(T.P[:, 1]-s.M.yy((f+t)/2))/((t-f)/2))) % 360, x
    def p_bota(s, T):                                    # cano azul; lingua branca na frente e faixa branca em cima
        s.mat(T, 'azul', -.22, .96); y = s.M.D['sola']-T.P[:, 2]; a, _ = s.giro(T, y); a = np.minimum(a, 360-a); r = 25*s.M.g**.7; Y = s.Y
        w = np.interp(y, [Y(715), Y(735), Y(752), Y(790), Y(832)], [112, 78, 52, 32, 22]); lin = np.maximum((a-w)*r/57.3, y-Y(832)); cima = y-(Y(741)+7*np.cos(G(np.clip((a-150)*4, -180, 180)))*(a > 105)); d = np.minimum(lin, cima); T.tinta(RISCO, d-1.7); T.tinta(COR['branco'][0], d); T.tinta(COR['branco'][1], np.maximum(d, (T.n@norma([-.28, -.42, .86])+.30)*13))
    def p_pe(s, T):                                      # peito azul, bico e calcanhar brancos
        b = s.b; d = np.c_[-abs(T.P[:, 0]), T.P[:, 1]]-b.jz[:2]; c, n = np.cos(-b.gi), np.sin(-b.gi); yp = d[:, 0]*n+d[:, 1]*c+b.jz[1]; xp = d[:, 0]*c-d[:, 1]*n+b.jz[0]+s.M.D['pex']; L = b.t-b.f; k = (yp-s.M.yy(b.f))/L; y = s.M.D['sola']-T.P[:, 2]; al = b.so-y
        s.mat(T, 'azul', -.22, .96); bico = np.hypot((k-.23)*L/(L*.115), xp/(b.w*.60))-1; bico = np.where(T.n[:, 2] > .35, bico*L*.10, 9); cal = (.80-k)*L-al*.25; q = np.minimum(bico, cal); T.tinta(RISCO, q-1.6); T.tinta(COR['branco'][0], q); T.tinta(COR['branco'][1], np.maximum(q, (T.n@norma([-.28, -.42, .86])+.30)*13))
    def p_joia(s, T):
        k = np.floor(np.mod(T.s*6, 6)).astype(int); c = COR['ciano']; T.tinta(c[0], T.t*0-9)
        for j, q in ((0, c[2]), (1, '7FE9F7'), (3, c[1]), (4, '21B4D8')): T.tinta(q, np.where(k == j, -9., 9.))
        T.tinta('8DEEFA', (.62-T.t)*30)
    def p_luz(s, T): T.tinta('46E0F6', T.t*0-9); T.tinta('D8FDFF', abs(T.t-.72)*9-1.)
    def p_mochila(s, T):                                 # corpo branco com a base marinho
        s.mat(T, 'branco', -.30, None); z = s.zb-T.P[:, 2]; T.tinta(TINTA, -z-1.6); T.tinta(COR['marinho'][0], -z); T.tinta(COR['marinho'][1], np.maximum(-z, (T.n@norma([-.28, -.42, .86])+.22)*13))
    def p_tanque(s, T):
        s.mat(T, 'branco', -.30, None); z = T.P[:, 2]
        for a, b in s.zt: q = np.maximum(z-a, b-z); T.tinta(TINTA, q-1.6); T.tinta(COR['marinho'][0], q); T.tinta(COR['marinho'][1], np.maximum(q, (T.n@norma([-.28, -.42, .86])+.22)*13))
    def p_risco(s, T): T.tinta(COR['noite'][0], T.t*0-9)
# ---------------------------------------------------------------- medidas
class Medida:
    """leva as linhas da prancha para o corpo e pousa pontos na superficie do macacao"""
    def __init__(s, M):
        D = M.D; s.M = M; s.g = M.g; J = D['juntas']; s.Y = curva([150, 215, 393, 510, 665, 885, 995], [M.yt-60, M.yt, (M.yb+M.yb1)/2, D['cavalo'], J['joelho'][1], J['tornozelo'][1], D['sola']]); s.w = float(M.tronco(s.Y(300), 90)[0])/62; s.X = lambda x: x*.92*s.w; s.T = None
    def corpo(s, ps): s.TW = [(p.W[f[0]], p.W[f[a]], p.W[f[a+1]]) for p in ps for f in p.F for a in range(1, len(f)-1)]; s.T = np.array([[p.V[f[0]], p.V[f[a]], p.V[f[a+1]]] for p in ps for f in p.F for a in range(1, len(f)-1)])
    def pesos(s, V):
        """peso do tecido no ponto mais perto: a correia dobra exatamente como o que esta embaixo dela"""
        a, u, v = s.T[:, 0], s.T[:, 1]-s.T[:, 0], s.T[:, 2]-s.T[:, 0]; uu, uv, vv = (u*u).sum(1), (u*v).sum(1), (v*v).sum(1); dn = np.maximum(uu*vv-uv*uv, 1e-9); r = []
        for p in V:
            w = p-a; wu, wv = (w*u).sum(1), (w*v).sum(1); x = np.clip((vv*wu-uv*wv)/dn, 0, 1); y = np.clip((uu*wv-uv*wu)/dn, 0, 1); k = np.maximum(x+y, 1); x, y = x/k, y/k; i = int(np.argmin(((a+u*x[:, None]+v*y[:, None]-p)**2).sum(1))); r.append(mistura(*zip((1-x[i]-y[i], x[i], y[i]), s.TW[i])))
        return r
    def toca(s, c, d):
        """ponto mais de fora do corpo no rumo d a partir de c, e a normal dali"""
        c, d = np.asarray(c, float), norma(d); a, u, v = s.T[:, 0], s.T[:, 1]-s.T[:, 0], s.T[:, 2]-s.T[:, 0]; w = c-a; k = np.cross(w, u); vk = (v*k).sum(1); h = np.cross(d, v); q = (u*h).sum(1); q = np.where(abs(q) < 1e-9, 1e-9, q); x = (w*h).sum(1)/q; y = (k@d)/q; t = vk/q; b = np.nonzero((x > -1e-3) & (y > -1e-3) & (x+y < 1.002) & (t > 1.))[0]      # so para a frente: um raio que escapa por uma fresta nao pode achar a perna
        if not len(b): return None, d
        i = b[np.argmax(t[b])]; n = norma(np.cross(u[i], v[i])); return c+d*t[i], n*np.sign(n@d)
    def tronco(s, x, y, costas=False): return s.toca([x, 0, s.M.zy(y)], [0, 1. if costas else -1., 0])
    def coxa(s, y, a): c = (s.M.perna(y, 0)+s.M.perna(y, 180))/2; return s.toca(c, [np.sin(G(a)), -np.cos(G(a)), 0])
def fita(nome, tipo, PN, w, esp, W, m=12, dens=1.6, e=.4):
    """correia chata sobre a pele: PN = [(ponto, normal)]"""
    P = np.array([p for p, _ in PN]); N = np.array([n for _, n in PN]); C = linha(P, m); q = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; r = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; r = r/r[-1]*q[-1]; N = norma(np.stack([np.interp(r, q, N[:, k]) for k in range(3)], 1)); T = norma(np.gradient(C, axis=0)); N = norma(N-(N*T).sum(1, keepdims=True)*T); L = np.cross(T, N)
    A = np.stack([C-L*w-N*2, C-L*w+N*(e+esp*.6), C-L*w*.8+N*(e+esp), C+L*w*.8+N*(e+esp), C+L*w+N*(e+esp*.6), C+L*w-N*2], 1); V, F, U = anel(A, tampa0=True, tampa1=True); return cola(Peca(nome, tipo, 'uniforme', V, F, U, dens), W), C+N*(e+esp), T, N
def fivela(nome, c, t, n, a, b, W, r=2.6):
    """aro retangular: t = rumo da correia, n = para fora"""
    l = np.cross(t, n); q = [(-1, -.8), (-.8, -1), (.8, -1), (1, -.8), (1, .8), (.8, 1), (-.8, 1), (-1, .8)]; C = np.array([c+l*a*x+t*b*y+n*1. for x, y in q]); return cano(nome, 'metal', C, r, r, n, 6, W, 1.8, volta=True)
def caixa(nome, tipo, c, h, W, n=20, p=5., perf=((-1., .80), (-.90, .95), (-.75, 1.), (.75, 1.), (.90, .95), (1., .80)), eixos=None, dens=1.6):
    """caixa de quinas redondas; h = meias medidas (lado, fundo, alto); perf = [(altura, escala)]"""
    E = np.eye(3) if eixos is None else np.asarray(eixos); t = np.arange(n)*2*np.pi/n+np.pi/n; f = lambda v: np.sign(v)*abs(v)**(2/p); A = np.array([[c+E[0]*h[0]*k[0]*f(np.sin(x))+E[1]*(h[1]*k[0]*-f(np.cos(x))+(k[1] if len(k) > 1 else 0))+E[2]*h[2]*z for x in t] for z, *k in perf]); V, F, U = anel(A, tampa0=True, tampa1=True); return cola(Peca(nome, tipo, 'uniforme', V, F, U, dens), W)
def alvo(nome, c, n, r, W, up=UP, base=None, m=16):
    """botao redondo: aro lima e fundo verde escuro; base = aro branco por baixo"""
    o = []; n = norma(n); up = up if abs(n@up) < .9 else FR
    if base: o.append(torno(nome+'_b', base, c, n, up, [(-6, r*1.18), (1.5, r*1.22), (3.5, r*1.1), (3.6, r*.7)], W, m, dens=1.8)); c = c+n*2.4
    o.append(torno(nome, 'lima', c, n, up, [(-4, r*.96), (1.5, r), (4, r*.90), (4.2, r*.58), (1.6, r*.52)], W, m, dens=2., tampa=False)); o.append(torno(nome+'_p', 'poco', c, n, up, [(1.4, r*.56), (2.2, r*.3), (2.3, 2.)], W, m, dens=1.8)); return o
# ---------------------------------------------------------------- capacete
FUNDO = .87                                              # ate onde vai a janela de tras, quase plana
class Ovo:
    def __init__(s, M):
        D = M.D; R = D['rosto']; s.M = M; e0 = D['olho']['c'][1]; topo = R[0][0]; q = max(r[0] for r in R[9:18] if r[1] < R[17][1]+12); alto, baixo = topo-25, q+15; s.c = np.array([0, M.yy(np.mean([o[0] for o in D['orelha']])-17), M.zy((alto+baixo)/2)]); s.r = np.array([91., 98., (baixo-alto)/2]); s.queixo = q
        s.ff = curva([0, 20, 40, 63, 90, 120, 145, 165, 180], [63, 66, 77, 94, 107, 102, 86, 65, 57]); s.fb = curva([0, 60, 90, 180], [143, 135, 133, 138])
    def d(s, fi, psi): return np.array([np.sin(G(fi))*np.sin(G(psi)), -np.cos(G(fi)), np.sin(G(fi))*np.cos(G(psi))])
    def p(s, fi, psi, e=0.): return s.c+s.d(fi, psi)*(s.r+e)
    def f(s, psi): return float(s.ff(abs((psi+180) % 360-180)))
    def b(s, psi): return float(s.fb(abs((psi+180) % 360-180)))
def capacete(M, P):
    o = Ovo(M); W = {'Head': 1.}; L = []; ps = np.arange(36)*10.; ce = o.c
    A = np.array([[o.p(o.f(a)*(1-v)+o.b(a)*v, a, 0.) for a in ps] for v in np.linspace(0, 1, 9)]); I = np.array([[o.p(o.f(a)*(1-v)+o.b(a)*v, a, -4.5) for a in ps] for v in np.linspace(0, 1, 9)])
    V, F, U = anel(A, fora=lambda K: K-ce); L.append(cola(Peca('casco', 'neve', 'uniforme', V, F, U, 1.2), W)); V, F, U = anel(I, fora=lambda K: ce-K); L.append(cola(Peca('forro_c', 'fundo', 'uniforme', V, F, U, .5), W))
    for n, g, r in (('beira_f', o.f, 4.), ('beira_t', o.b, 3.6)): C = np.array([o.p(g(a), a, 1.2 if n == 'beira_f' else -2.6) for a in ps]); L.append(aro(n, 'neve', C, r, r, FR, W, 8))      # a beira da frente passa do vidro: de frente o aro branco aparece inteiro, mesmo onde a abertura recua ate a orelha
    # paineis azuis: um no alto e um de cada lado
    q = lambda f0, f1, p0, p1: (lambda u, v, e: o.p(f0+(f1-f0)*v, p0+(p1-p0)*u, e)); L.append(placa('painel', 'azul', q(82, 122, -12, 12), 5, 6, 2.4, W, fundo=-2., dens=1.6)); par(L, placa('painel_l', 'azul', q(99, 131, -28, -60), 6, 6, 2.4, W, fundo=-2., dens=1.6)); par(L, placa('haste_c', 'neve', q(109, 125, -62, -88), 4, 4, 5.5, W, fundo=-2., dens=1.6))
    # fones
    c = o.p(121, -101, 0.); n = norma(c-ce)*[1, .8, .7]; n = norma(n); r = 26.; L_ = [torno('fone', 'neve', c, n, UP, [(-5, r*.92), (0, r*1.08), (6, r*1.08), (10, r*.96), (10.4, r*.7)], W, 20, dens=1.8)]+alvo('fone_a', c+n*10., n, r*.80, W); par(L, L_)
    # anel branco do pescoco
    R = M.D['rosto'][-2]; g = M.g; nk = np.array([0, M.yy((R[1]+R[6])/2), ce[2]-o.r[2]+5]); C = np.array([nk+[np.sin(G(a))*(R[3]+15*g), -np.cos(G(a))*((R[6]-R[1])/2+13*g), 0] for a in np.arange(24)*15.]); L.append(aro('anel_p', 'neve', C, 7., 5.5, UP, W, 8)); return L
def vidro(M):
    """as duas janelas do capacete. Devolve a malha e os triangulos de fora (quase transparentes) e de dentro (azul do fundo). Textura: janela da frente na metade esquerda, a de tras na direita"""
    o = Ovo(M); V, N, U, T, B = [], [], [], [], 0; ps = np.arange(36)*10.; k = 9; te, td = [], []
    for lado, g in ((0, o.f), (1, o.b)):
        for e, sinal, lista in ((-1.6, 1, te), (-2.6, -1, td)):
            P, uv, nn = [], [], []
            for r in np.linspace(.0, 1, k):
                for a in ps:
                    l = g(a) if not lado else 180-g(a); f = l*r*(1.01 if not lado else .995); fi = f if not lado else 180-f; P.append(o.p(fi, a, e)); ye = o.p(g(a), a, e)[1]; P[-1][1] = P[-1][1] if not lado else ye+(o.c[1]+o.r[1]*FUNDO+e-ye)*(1-r*r); nn.append(norma(o.d(fi, a)/o.r)*sinal); x = np.sin(G(a))*f/110*(1 if not lado else 2.2); y = np.cos(G(a))*f/110*(1 if not lado else 2.2); uv.append([.25+.5*lado+x*.245, .5+y*.49])
            for r in range(k-1):
                for c in range(36):
                    d = (c+1) % 36; q = [B+r*36+c, B+r*36+d, B+(r+1)*36+d, B+(r+1)*36+c]
                    for t in ((q[0], q[1], q[2]), (q[0], q[2], q[3])):
                        p = [np.array(P[z-B]) for z in t]; n = np.cross(p[1]-p[0], p[2]-p[0])
                        if np.linalg.norm(n) < 1e-6: continue
                        t = t if n@(np.mean(p, 0)-o.c)*sinal > 0 else t[::-1]; lista.append(len(T)); T.append(t)
            V += P; U += uv; N += nn; B += len(P)
    V, U, T = np.array(V), np.array(U), np.array(T); return dict(V=V, N=np.array(N), T=T, TU=U[T], W=[{'Head': 1.}]*len(V)), np.array(te), np.array(td)
def textura_vidro(z=512):
    """RGBA de fora e de dentro"""
    y, x = np.mgrid[0:z//2, 0:z]/(z/2); lado = x >= 1; u = (x-np.where(lado, 1.5, .5))/.49; v = (.5-y)/.49; r = np.hypot(u, v)*110/np.where(lado, 2.2, 1); a, b = np.zeros((z//2, z, 4)), np.zeros((z//2, z, 4)); so = lambda d, w=.8: np.clip(.5-d/w, 0, 1)
    a[..., :3] = [150, 232, 244]; a[..., 3] = 9+38*suave(52, 100, r)
    def brilho(cx, cy, rx, ry, g): c, s = np.cos(G(g)), np.sin(G(g)); p, q = (u-cx)*c+(v-cy)*s, -(u-cx)*s+(v-cy)*c; return so((np.hypot(p/rx, q/ry)-1)*min(rx, ry)*z/4*.98, 1.6)*~lado
    for q in ((-.40, .30, .068, .135, -28), (-.535, .055, .024, .048, -8)): k = brilho(*q)[..., None]; a = a*(1-k)+np.array([255, 255, 255, 235.])*k
    b[..., :3] = np.array([88, 196, 216.])*(1-suave(-.9, .9, v)[..., None]*.0)+np.array([18, 22, 18.])*suave(-.2, .9, v)[..., None]; b[..., 3] = 205
    return a.clip(0, 255).astype(np.uint8), b.clip(0, 255).astype(np.uint8)
def cabelo(M, m):
    """o cabelo do tamer acomodado dentro do vidro: o que cabe fica como esta, o que passaria e apertado aos poucos; tudo preso a cabeca"""
    o = Ovo(M); tp = np.array([m['tipos'][i] for i in m['TP']]); k = np.unique(m['T'][np.isin(tp, CABELO)]); a = m['V'][k]-o.c; l = np.linalg.norm(a, axis=1); u = a/l[:, None]; un = np.linalg.norm(a/o.r, axis=1); pe = raio(m['V'][m['T'][tp == 'pele']], o.c, u)/l*un; pe = np.where(np.isfinite(pe), pe, 0); s = np.maximum(.70, pe+.015); lim = np.maximum(.90-.09*suave(.35, .68, u[:, 1]), s+.03); d = np.where(un > s, s+(lim-s)*(1-np.exp(-np.maximum(un-s, 0)/(lim-s))), un); V = m['V'].copy(); a = a*(d/un)[:, None]; ym = o.r[1]*(FUNDO-.17*np.minimum((a[:, 0]/62)**2+(a[:, 2]/64)**2, 1.2))-5; a[:, 1] = np.where(a[:, 1] > 0, ym-4*np.log1p(np.exp((ym-a[:, 1])/4)), a[:, 1]); V[k] = o.c+a; W = list(m['W'])
    for i in k: W[i] = {'Head': 1.}
    return V, W
def gomos(sup, ys, e0, e1, n):
    """sanfona: n gomos entre as linhas ys"""
    a, b = ys; R = []; k = np.linspace(0, n, n*4+1)
    for q in k: R.append((a+(b-a)*q/n, e0+(e1-e0)*abs(np.sin(np.pi*q))**.6))
    return np.array([sup(y, e) for y, e in R])
def macacao(M, P, m):
    D = M.D; g = M.g; r = g**.5; Y, X = m.Y, m.X; L = malha_tronco(M)
    for p in L: p.tipo = 'manga' if p.nome.startswith('manga') else p.tipo
    q = [infla(M.org['bacia'], 0, 'calca', grupo='calca'), infla(M.org['perna'], 0, 'perna', grupo='calca')]; q[0].dens = q[1].dens = 1.2; q.append(q[1].espelho('perna_e')); L += q; m.corpo(L)
    l = Luva(M); L += punho(M, 'neve', None); par(L, l.mao('neve'))
    # cotovelo sanfonado
    J = l.J; tc = l.tt(0.); sb = lambda t, e: np.array([M.braco(t, a, e) for a in l.an]); A = gomos(sb, (tc-.13, tc+.12), .6, 4.6*r, 3); V, F, U = anel(np.vstack([[sb(tc-.13, -3)], A, [sb(tc+.12, -3)]])); par(L, cola(Peca('cotovelo', 'sanfona', 'uniforme', V, F, U, 1.5), l.W))
    # pulseira
    A = np.array([l.m(1., z, e) for z, e in ((-15*r, -2), (-14*r, 4.), (-11*r, 6.), (9*r, 6.), (12*r, 4.), (13*r, -3))]+[l.m(.5, 11*r, 0)]); V, F, U = anel(A); par(L, cola(Peca('pulseira', 'neve', 'uniforme', V, F, U, 1.6), l.WL)); k = l.m(1., -1*r, 5.4); c = k[1]; n = norma(c-k.mean(0)); par(L, torno('visor', 'lima', c, n, l.dw, [(-3, 10.5*r), (1.4, 10.5*r), (2.6, 8*r), (2.8, .4)], l.WL, 14, dens=1.8))
    # joelho: barra fofa da coxa, sanfona e joelheira redonda
    pr = lambda y, e, dy=None: np.array([M.perna(y+(dy(a) if dy else 0), a, e) for a in np.arange(20)*18.]); dy = lambda a: (-13*max(np.cos(G(a)), 0)**2+5*max(-np.cos(G(a)), 0))*r; A = np.array([pr(Y(585), -.6), pr(Y(596), 1.6), pr(Y(618), 5.4*r, lambda a: dy(a)*.5), pr(Y(636), 6.4*r, dy), pr(Y(645), 4.6*r, dy), pr(Y(645), -2., dy)]); V, F, U = anel(A); par(L, cola(Peca('barra', 'neve', 'uniforme', V, F, U, 1.3), M.w_perna))
    A = gomos(pr, (Y(634), Y(726)), 1.6, 4.2*r, 5); V, F, U = anel(A); par(L, cola(Peca('sanfona', 'sanfona', 'uniforme', V, F, U, 1.4), M.w_perna))
    yk = Y(660); c = M.perna(yk, 354, 3.); n = norma([-.10, -1, .05]); rr = min(23*r, (M.fp[0](yk)-M.fp[1](yk))/2*1.02); par(L, torno('joelheira', 'marinho', c, n, UP, [(-9, rr), (0, rr), (4.5, rr*.86), (6.5, rr*.55), (6.8, 4)], {'RightUpperLeg': .5, 'RightLowerLeg': .5}, 16, .95, 1.6))
    # gola: pescoco marinho, gola branca aberta e as duas pedras
    R = D['rosto']; yq = max(q[0] for q in R[9:15]); an = np.arange(20)*18.; vo = lambda q, y, e: np.array([[np.sin(G(a))*(q[3]+e), M.yy((q[1]+q[6])/2)-np.cos(G(a))*((q[6]-q[1])/2+e), M.zy(y)] for a in an]); A = np.array([vo(R[-2], R[-2][0]-6, .8), vo(R[-2], R[-2][0]-5, 2.6), vo(R[-1], R[-1][0]-2, 3.4), vo(R[-1], R[-1][0]+7, 8*g), vo(R[-1], R[-1][0]+20, 20*g)]); V, F, U = anel(A); WP = lambda V: [mistura((k, {'Neck': 1.}), (1-k, {'Chest': 1.})) for v in V for k in [float(suave(M.zy(R[-1][0]+14), M.zy(R[-2][0]), v[2]))]]; L.append(cola(Peca('pescoco', 'marinho', 'uniforme', V, F, U, 1.4), WP)); L += gola(M, P, -5, 20, 24., False)
    for x in (-1,): c, n = m.tronco(X(-19.5) if M.n != 'robusto' else -27., Y(241)); n = norma([n[0]*.5-.12, -1, .12]); par(L, torno('pedra_b', 'marinho', c, n, UP, [(-6, 15.6*r), (2, 15.6*r), (4.5, 12.5*r), (4.6, .4)], {'Chest': 1.}, 12, dens=1.4)); par(L, torno('pedra', 'joia', c+n*3.6*r, n, UP, [(-2, 12.8*r), (3*r, 12.8*r), (8.*r, 6.8*r), (8.7*r, .4)], {'Chest': 1.}, 6, dens=2.4))
    # correias do peito: do cinto, por cima do ombro, ate a mochila
    wt = M.w_tronco; k = g**.6; pc = [(-19, 382), (-27, 340), (-38, 290), (-43, 250)]; zo = M.yy(D['ym']); yy_ = np.r_[np.linspace((M.yb-3 if M.n == 'robusto' else Y(382)), Y(340), 5)[:-1], np.linspace(Y(340), Y(250), 7)]; yp_ = [Y(q[1]) for q in pc]; PN = [m.tronco(X(float(np.interp(y, yp_[::-1], [q[0] for q in pc][::-1]))), y) for y in yy_]+[m.toca([X(-43), zo, M.zy(Y(250))], [0, -np.cos(G(q)), np.sin(G(q))]) for q in (25, 45, 65, 88, 115, 135, 155)]; PN = [z for z in PN if z[0] is not None]+[m.tronco(X(-43), Y(y), True) for y in (246, 275)]; q, C, T, N = fita('correia', 'marinho', PN, 10.5*k, 3., m.pesos, 30, e=1.6); par(L, q); i = int(np.argmin(abs(C[:14, 2]-M.zy(Y(290))))); par(L, fivela('fivela', C[i], T[i], N[i], 13.5*k, 9.5*k, wt(np.array([C[i]]))[0]))
    # correia da coxa: uma volta so, do cinto na frente, por fora da coxa, ate o cinto atras
    wp = M.w_perna; fr_ = [m.tronco(X(x), Y(y)) for x, y in ((-17, 402), (-34, 434), (-54, 466))]; me_ = [m.coxa(Y(y), a) for y, a in ((500, 316), (526, 300), (548, 286), (557, 270), (548, 254), (526, 240), (500, 226))]; tr_ = [m.tronco(X(x), Y(y), True) for x, y in ((-55, 466), (-42, 434), (-28, 402))]; PN = [z for z in fr_+me_+tr_ if z[0] is not None]; q, C, T, N = fita('perneira', 'marinho', PN, 10*k, 2.8, m.pesos, 34, e=1.4); par(L, q)
    for nm, b in (('f', C[:, 1] < zo), ('t', C[:, 1] >= zo)): i = int(np.nonzero(b)[0][np.argmin(abs(C[b][:, 2]-M.zy(Y(462))))]); par(L, fivela('fivela_'+nm, C[i], T[i], N[i], 13*k, 8.5*k, m.pesos(C[i:i+1])[0]))
    # cinto, fecho redondo e bolsas
    y0, y1 = M.yb+1, M.yb1-1; an = np.arange(28)*360/28; f = lambda y, e: np.array([M.tronco(y, a, e) for a in an]); A = np.array([f(y0, -1), f(y0+.5, 3.6), f(y0+3, 5.4), f(y1-3, 5.4), f(y1-.5, 3.6), f(y1, -2)]); V, F, U = anel(A); L.append(cola(Peca('cinto', 'marinho', 'uniforme', V, F, U, 1.4), wt)); yc = (y0+y1)/2; L += alvo('fecho', M.tronco(yc, 0, 6.5), [0, -1, 0], 16.5*k, wt(np.array([M.tronco(yc, 0)]))[0])
    c, n = m.toca([0, zo, M.zy(Y(410))], [-np.sin(G(112)), -np.cos(G(112)), 0]); n = norma(n*[1, 1, 0]); par(L, caixa('bolsa', 'marinho', c+n*9*k, (15*k, 8*k, 17*k), {'Hips': 1.}, 16, 6., eixos=[np.cross(n, UP), n, UP])); c, n = m.coxa(Y(482), 262); n = norma(n*[1, 1, .3]); par(L, caixa('bolsa_c', 'marinho', c+n*3*k, (11*k, 5*k, 13*k), wp(np.array([c]))[0], 14, 6., eixos=[norma(np.cross(n, UP)), n, UP]))
    # faixa lima, so na coxa esquerda
    dy = lambda a: 5*np.sin(G(a)); A = np.array([pr(Y(y), e, dy) for y, e in ((558, -1), (558.5, 3.4), (560, 4.4), (577, 4.4), (578.5, 3.4), (579, -1))]); V, F, U = anel(A); q = [cola(Peca('faixa', 'lima', 'uniforme', V, F, U, 1.5), wp)]; c = M.perna(Y(566), 292, 6.); q += alvo('faixa_a', c, [-1, -.45, 0], 15*k, wp(np.array([c]))[0])
    for z in q: z = z.espelho(z.nome+'_e'); z.uvde = None; z.grupo = z.nome; L.append(z)
    return L
def ombreira(M, P):
    r = M.g**.5; an = np.arange(24)*15.; O, I = M.braco(0, 0), M.braco(0, 180); h = norma(O-I); n = norma(np.cross([0, 1., 0], h)); n = n*np.sign(n[0]); hem = lambda a: .012+.41*((1+np.cos(G(a)))/2)**2; R = [np.array([M.braco(0, a, e)+n*s for a in an]) for s, e in ((34*r, -3), (30*r, 3.), (18*r, 7.2*r), (5*r, 8.6*r))]
    for v, e in ((.4, 8.8*r), (.75, 8.6*r), (1., 8.4*r), (1., 1.5)): R.append(np.array([M.braco(max(hem(a)*v, .012), a, e) for a in an]))
    d = norma(M.p('RightLowerArm')-M.p('RightUpperArm')); q = lambda V: [mistura((1-k, {'RightShoulder': .55, 'RightUpperArm': .45}), (k, {'RightUpperArm': 1.})) for v in V for k in [float(suave(-10, 45, (v-M.p('RightUpperArm'))@d))]]; V, F, U = anel(np.array(R)); L = [cola(Peca('ombreira', 'azul', 'uniforme', V, F, U, 1.5), q)]; c = M.braco(.17, 8, 8.6*r); nn = norma([-1, -.32, .12]); L += alvo('ombro_a', c, nn, 13.5*r, q(np.array([c]))[0]); o = []; par(o, L); return o
def botas(M, P, m):
    b = Bota(M); P.b = b; r = M.g**.5; Y = m.Y; L = []; g = M.g; a = b.pe('pe', 'marinho')[0]; par(L, a); q = b.cano('bota', [(Y(720), 9.5*r), (Y(725), 11*r), (Y(745), 9.6*r), (Y(790), 5*r), (Y(830), 2.8), (Y(862), 2.4), (b.yf-15, 2.4)]); par(L, q)
    WC = {'RightLowerLeg': 1.}; an = np.linspace(-58, 58, 9); C = [(x, Y(692)+4*(x/58)**2) for x in an]+[(x*.98, Y(y)) for x, y in ((56, 715), (44, 738), (24, 751), (0, 754), (-24, 751), (-44, 738), (-56, 715))]; q = chapa('canela', 'neve', M.perna, C, 12.8*r, WC, fundo=3., dens=1.8, fr=FR); par(L, q)
    # tornozelo: duas faixas brancas em arco e um alvo de cada lado
    dy = lambda k: (lambda a: -k*max(np.cos(G(a)), 0)**1.5); yn = Y(883); A = np.array([b.volta(yn+y, e, dy(13*r)) for y, e in ((-10, 0), (-9.5, 4.6), (-7, 6.4), (6, 6.8), (9, 5.4), (9.5, 0))]); V, F, U = anel(A); par(L, cola(Peca('tornozelo', 'neve', 'uniforme', V, F, U, 1.5), b.W)); par(L, b.aro('tornozelo_c', 'neve', yn-6, 5., 3.6, 3.6, dy(27*r)))
    for i, (x, nn) in enumerate(((270, -1.), (90, 1.))): c = M.perna(yn-1, x, 6.2); par(L, alvo(f'torno{i}', c, [nn, 0, 0], 13.5*r, b.W(np.array([c]))[0], base='neve'))
    # sola: entressola branca e solado marinho com o vao do arco
    x = G(np.arange(28)*360/28); mi, me = (b.f+b.t)/2, (b.t-b.f)/2; so = b.so
    def volta(y, e, k=1., f0=-1e9, f1=1e9): return [b.pt((b.w+e)*k*np.sign(np.sin(z))*abs(np.sin(z))**.8, float(np.clip(mi-(me+e)*k*np.sign(np.cos(z))*abs(np.cos(z))**.8, f0, f1)), y) for z in x]
    A = np.array([volta(so-24, -1), volta(so-23.5, 3.), volta(so-20, 5.6), volta(so-13, 6.6), volta(so-11, 5.4), volta(so-10.5, 3., .8)]); V, F, U = anel(A, tampa1=True); par(L, cola(Peca('entressola', 'neve', 'uniforme', V, F, U, 1.4), b.W)); l = b.t-b.f
    for nm, f0, f1 in (('sola_f', -1e9, b.f+l*.56), ('sola_t', b.f+l*.72, 1e9)): A = np.array([volta(so-13, 4.5, 1., f0, f1), volta(so-12, 6.8, 1., f0, f1), volta(so-2, 6.6, 1., f0, f1), volta(so, 4., 1., f0, f1)]); V, F, U = anel(A, tampa0=True, tampa1=True); F, U = orienta(V, F, U, lambda K, V=V: K-V.mean(0)); par(L, cola(Peca(nm, 'marinho', 'uniforme', V, F, U, 1.2), b.W))
    return L
def mochila(M, P, m):
    k = dict(masculino=1., feminino=.96, robusto=1.2)[M.n]; u = .92*k; W = {'Chest': 1.}; Y = m.Y; L = []; zm = M.zy(Y(302)); z = lambda y: zm-(y-302)*u; yb = max(m.tronco(0, Y(y), True)[0][1] for y in (260, 300, 340))-2; hz = (383-222)/2*u; c = np.array([0, yb+27*u, z(302.5)]); pf = ((-1, .74), (-.93, .92), (-.8, 1.), (.1, 1.), (.5, .95), (.82, .84), (.95, .74), (1., .58)); P.zb = z(347); L.append(caixa('corpo_m', 'mochila', c, (35*u, 27*u, hz), W, 24, 5., pf)); fundo = lambda y: c[1]+27*u*float(np.interp((z(y)-c[2])/hz, [q[0] for q in pf], [q[1] for q in pf]))
    par(L, caixa('asa_m', 'neve', np.array([-49*u, yb+13*u, z(252)]), (20*u, 16*u, 42*u), W, 18, 4., ((-1, .8), (-.8, 1), (.6, 1.), (.88, .86), (1, .55)))); ct = np.array([-55*u, yb+33*u, z(317)]); P.zt = [(z(270), z(319)), (z(361), -1e9)]; par(L, caixa('tanque', 'tanque', ct, (20.5*u, 20.5*u, 61*u), W, 16, 2., ((-1, .42), (-.95, .72), (-.85, .94), (-.74, 1), (.74, 1.), (.85, .94), (.95, .72), (1, .42)))); n = norma([-.55, 1, 0]); par(L, alvo('tanque_a', ct*[1, 1, 0]+[0, 0, z(295)]+n*19.5*u, n, 13.5*u, W))
    L.append(caixa('luz', 'luz', np.array([0, fundo(246), z(246)]), (17*u, 3.5*u, 4.6*u), W, 12, 6.)); L.append(caixa('fenda', 'risco', np.array([0, fundo(258), z(258)]), (21*u, 1.6*u, 2.4*u), W, 10, 6.)); L.append(caixa('tampa_m', 'neve', np.array([0, c[1]+26*u, z(334)]), (25*u, 5*u, 13*u), W, 14, 7.)); L.append(fivela('alca', np.array([0, c[1]+27.5*u, z(312)]), UP, np.array([0, 1., 0]), 13*u, 7*u, W, 2.4*u)); return L
def traje(M, P):
    m = P.m = Medida(M); P.Y = m.Y; return macacao(M, P, m)+ombreira(M, P)+botas(M, P, m)+mochila(M, P, m)+capacete(M, P)
